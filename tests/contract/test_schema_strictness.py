"""KCI-SENSE-04: what the JSON Schemas in contract/ express, checked against the fixtures. Standard library only.

Each schema is a structural subset of its contract: schema validation alone is not sufficient, and a consumer must
also run the reference implementation. These tests keep that statement and the schemas honest:

1. every valid fixture and every generated document passes its schema, so a schema is never stricter than its contract;
2. every invalid fixture fails its schema, except those in SEMANTIC_ONLY, whose rule JSON Schema cannot express. The
   list is exact: a schema that becomes stricter must shrink it, and one that becomes looser fails;
3. every case in schema_negative_cases.json fails its schema and the reference implementation;
4. each schema description says that the reference implementation is required.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from kritva_sense import frame_graph as FG  # noqa: E402
from kritva_sense import generator as G  # noqa: E402
from kritva_sense import stream as S  # noqa: E402
from kritva_sense import validator as V  # noqa: E402
from schema_subset import Evaluator, UnsupportedKeyword, json_equal  # noqa: E402

SAMPLE, GRAPH, STREAM = "sense-sample.schema.json", "frame-transform.schema.json", "stream.schema.json"
SCHEMAS = {n: json.loads((ROOT / "contract" / n).read_text(encoding="utf-8")) for n in (SAMPLE, GRAPH, STREAM)}
FIXTURES = {SAMPLE: (ROOT / "tests/contract/fixtures", "sample"), GRAPH: (ROOT / "tests/frame_graph/fixtures", "graph"),
            STREAM: (ROOT / "tests/stream/fixtures", None)}

NOT_JSON = "NaN and infinity are not JSON; a lenient parser turns them into numbers that no portable bound rejects"
CONTEXT = "needs the previous sample or the stream identity: a comparison between records"
INDEX = "the record index rule compares each index with its position"
# Invalid fixtures that only the reference implementation rejects, with the reason JSON Schema cannot express the rule.
SEMANTIC_ONLY = {
    SAMPLE: {"value_nan": NOT_JSON},
    GRAPH: {
        "cycle_three_frames": "a cycle is a property of the whole graph",
        "cycle_two_frames": "a cycle is a property of the whole graph",
        "cycle_with_a_tail": "a cycle is a property of the whole graph",
        "duplicate_edge": "two records with the same parent and child but different values: a comparison between records",
        "multiple_parents": "a comparison between records",
        "quaternion_zero": "the unit norm is arithmetic over four components",
        "self_link": "parent equal to child is a comparison between two fields",
        "translation_infinite": NOT_JSON,
    },
    STREAM: {
        "clock_mismatch": CONTEXT, "conformant_samples_stream_defects": CONTEXT,
        "duplicate_regression_gap_together": CONTEXT, "duplicate_then_gap_from_generator": CONTEXT,
        "first_sequence_unmet": CONTEXT,
        "gap_from_generator": CONTEXT, "index_duplicated": INDEX, "index_mismatch": INDEX, "kind_change": CONTEXT,
        "last_sequence_unmet": CONTEXT,
        "regression_below_start": CONTEXT, "regression_then_continue": CONTEXT,
        "sample_after_close": "the close record must be last; the schema counts close records but cannot place one",
        "sensor_change": CONTEXT, "timestamp_regression": CONTEXT, "worked_example_gap": CONTEXT,
    },
}


def reference_accepts(name, doc):
    if name == SAMPLE:
        return V.validate_sample(doc) == []
    if name == GRAPH:
        return FG.validate_graph(doc) == []
    result = S.check_stream(doc)
    return not result.stream and not result.samples


def fixtures(name, group):
    folder, key = FIXTURES[name]
    out = []
    for p in sorted((folder / group).glob("*.json")):
        raw = json.loads(p.read_text(encoding="utf-8"))
        out.append((p.stem, raw[key] if key else raw))
    return out


def apply_change(doc, case):
    doc = copy.deepcopy(doc)

    def walk(path):
        *head, last = path.split(".")
        node = doc
        for part in head:
            node = node[int(part)] if isinstance(node, list) else node[part]
        return node, (int(last) if isinstance(node, list) else last)

    for path, value in case.get("set", {}).items():
        node, last = walk(path)
        if isinstance(node, list) and last == len(node):
            node.append(value)
        else:
            node[last] = value
    for path in case.get("delete", []):
        node, last = walk(path)
        del node[last]
    return doc


class SchemaStrictness(unittest.TestCase):
    def setUp(self):
        self.ev = Evaluator(SCHEMAS)

    def test_every_valid_fixture_passes_its_schema(self):
        for name in SCHEMAS:
            for stem, doc in fixtures(name, "valid"):
                with self.subTest(schema=name, fixture=stem):
                    self.assertTrue(self.ev.is_valid(name, doc))

    def test_every_invalid_fixture_fails_its_schema_unless_the_rule_is_semantic_only(self):
        for name in SCHEMAS:
            stems = set()
            for stem, doc in fixtures(name, "invalid"):
                stems.add(stem)
                with self.subTest(schema=name, fixture=stem):
                    self.assertFalse(reference_accepts(name, doc), "an invalid fixture must fail the reference")
                    if stem in SEMANTIC_ONLY[name]:
                        self.assertTrue(self.ev.is_valid(name, doc), "the schema now rejects it: remove it from "
                                        "SEMANTIC_ONLY")
                    else:
                        self.assertFalse(self.ev.is_valid(name, doc), "the schema accepts an invalid fixture")
            self.assertLessEqual(set(SEMANTIC_ONLY[name]), stems, "SEMANTIC_ONLY names a fixture that does not exist")

    def test_negative_cases_fail_the_schema_and_the_reference(self):
        cases = json.loads((HERE / "schema_negative_cases.json").read_text(encoding="utf-8"))["cases"]
        self.assertGreaterEqual(len({c["schema"] for c in cases}), 3)
        for case in cases:
            raw = json.loads((ROOT / case["base"]).read_text(encoding="utf-8"))
            base = raw[case["key"]] if case["key"] else raw
            with self.subTest(case=case["id"]):
                self.assertTrue(self.ev.is_valid(case["schema"], base), "the base must be a valid document")
                doc = apply_change(base, case)
                self.assertFalse(self.ev.is_valid(case["schema"], doc))
                self.assertFalse(reference_accepts(case["schema"], doc))

    def test_generated_documents_pass_their_schema(self):
        """The schema is never stricter than the reference: every document the reference accepts passes it."""
        for kind in V.KINDS:
            for seed in range(3):
                for sample in G.generate_samples(kind, "gen.%s" % kind, 25, seed)["samples"]:
                    self.assertTrue(V.validate_sample(sample) == [] and self.ev.is_valid(SAMPLE, sample), sample)
        for seed in range(20):
            graph = G.generate_graph(seed, extra_frames=seed % 5)["graph"]
            self.assertTrue(FG.validate_graph(graph) == [] and self.ev.is_valid(GRAPH, graph), seed)

    def test_rotation_bound_never_rejects_a_unit_quaternion_within_tolerance(self):
        base = dict(fixtures(GRAPH, "valid"))["single_edge"]
        for value in (1.000000001, 1.0000000009, -1.000000001, 1.0000000011, -1.0000000011, 1.5):
            for comp in "wxyz":
                graph = copy.deepcopy(base)
                graph["transforms"][0]["rotation"] = dict({"w": 0, "x": 0, "y": 0, "z": 0}, **{comp: value})
                with self.subTest(value=value, component=comp):
                    if not self.ev.is_valid(GRAPH, graph):
                        self.assertNotEqual(FG.validate_graph(graph), [], "schema stricter than the contract")

    def test_each_schema_says_the_reference_implementation_is_required(self):
        for name, schema in SCHEMAS.items():
            with self.subTest(schema=name):
                self.assertIn("Structural subset", schema["description"])
                self.assertIn("Schema validation alone is not sufficient", schema["description"])
                self.assertIn("src/kritva_sense/", schema["description"])

    def test_per_kind_measurement_rules_mirror_the_validator(self):
        defs = SCHEMAS[SAMPLE]["$defs"]
        for kind, spec in V.KINDS.items():
            d = defs["%s_measurements" % kind]
            self.assertEqual((sorted(d["required"]), d["additionalProperties"]), (sorted(spec), False))
            self.assertEqual({m: p["properties"]["unit"]["const"] for m, p in d["properties"].items()}, spec)


class SchemaSubsetHelper(unittest.TestCase):
    def test_an_unknown_keyword_is_refused_not_ignored(self):
        with self.assertRaises(UnsupportedKeyword):
            Evaluator({"s": {"exclusiveMaximum": 1}}).is_valid("s", 2)

    def test_json_equality_and_types(self):
        self.assertTrue(json_equal(1, 1.0))
        self.assertFalse(json_equal(True, 1))
        ev = Evaluator({"i": {"type": "integer"}, "n": {"type": "number"}})
        self.assertEqual([ev.is_valid("i", v) for v in (1, 1.0, 1.5, True)], [True, True, False, False])
        self.assertEqual([ev.is_valid("n", v) for v in (1, 1.5, True, "1")], [True, True, False, False])


if __name__ == "__main__":
    unittest.main()
