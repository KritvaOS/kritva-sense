"""REG-14 to REG-18: the fixed findings F-001, F-002 and F-003 of KOS-SENSE-008 and audit finding KCI-SENSE-01 stay
fixed (AC-1002).

The cases exercise documented command-line behaviour or the public validator API, not private helpers, so they stay
valid when the code is reorganised. The mutation record (MUTATION_RECORD.md) shows the pre-fix behaviour.
"""
import unittest

import regression_support as R

DEEP = {"array": "[" * 200000, "object": '{"a":' * 100000}
METHODS = ("decide_sample", "decide_stream", "decide_frame")


class Reg14DeepNesting(unittest.TestCase):
    """F-001: JSON nested thousands of levels deep is an unreadable document (exit 2), not a traceback (exit 1)."""
    REGRESSION = "REG-14"

    def test_the_three_commands_report_an_unreadable_document_with_exit_2(self):
        for module, prefix in (("kritva_sense", "cannot read sample"), ("kritva_sense.frame_graph", "cannot read frame graph"),
                               ("kritva_sense.stream", "cannot read stream")):
            for shape, text in DEEP.items():
                with self.subTest(command=module, shape=shape), R.TempDir() as d:
                    (d / "deep.json").write_text(text, encoding="utf-8")
                    r = R.run_module(module, ["deep.json"], d)
                    self.assertEqual(r.returncode, 2, r.stderr[-300:])
                    self.assertEqual(r.stdout, b"")
                    self.assertTrue(r.stderr.decode().startswith(prefix), r.stderr[:120])
                    self.assertNotIn(b"Traceback", r.stderr)


def consumer_source(body):
    return "import sys\n%s\n" % body


class Reg15ConsumerExit(unittest.TestCase):
    """F-002: a consumer that calls sys.exit cannot end the harness with a false pass."""
    REGRESSION = "REG-15"

    def run_consumer(self, source):
        with R.TempDir() as d:
            (d / "leaver.py").write_text(source, encoding="utf-8")
            return R.run_module("kritva_sense.conformance", ["--consumer", "leaver:consumer"], d, extra_path=d)

    def test_exit_zero_at_import_is_a_load_error_not_a_pass(self):
        r = self.run_consumer(consumer_source("sys.exit(0)"))
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, b"")
        self.assertNotIn(b"Traceback", r.stderr)

    def test_exit_zero_in_a_factory_is_a_load_error_not_a_pass(self):
        r = self.run_consumer(consumer_source("def consumer():\n    sys.exit(0)"))
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, b"")

    def test_exit_zero_when_invoked_fails_the_run_and_does_not_end_it(self):
        body = "class L:\n" + "".join("    def %s(self, *a, **k):\n        sys.exit(0)\n" % m for m in METHODS) + \
               "consumer = L()"
        r = self.run_consumer(consumer_source(body))
        self.assertEqual(r.returncode, 1, r.stderr[-300:])
        self.assertIn(b"NOT_CONFORMANT", r.stdout)
        self.assertNotIn(b"Traceback", r.stderr)


class Reg16GeneratorCountCap(unittest.TestCase):
    """F-003: --count has an upper bound, so a mistyped count is a usage error at once."""
    REGRESSION = "REG-16"
    ARGS = ["samples", "--kind", "range", "--sensor-id", "x", "--seed", "1", "--count"]

    def test_counts_above_the_cap_are_a_usage_error(self):
        from kritva_sense import generator
        self.assertEqual(generator.MAX_COUNT, 1_000_000)
        for count in (generator.MAX_COUNT + 1, 10 ** 9, 10 ** 18):
            with self.subTest(count=count), R.TempDir() as d:
                r = R.run_module("kritva_sense.generator", self.ARGS + [count], d, timeout=30)
                self.assertEqual(r.returncode, 2)
                self.assertEqual(r.stdout, b"")
                self.assertIn(b"count must be at most 1000000", r.stderr)
                self.assertNotIn(b"Traceback", r.stderr)

    def test_the_function_enforces_the_same_cap(self):
        from kritva_sense import generator
        with self.assertRaises(ValueError):
            generator.generate_samples("range", "x", generator.MAX_COUNT + 1, 1)

    def test_a_small_count_still_works(self):
        with R.TempDir() as d:
            r = R.run_module("kritva_sense.generator", self.ARGS + ["3"], d)
            self.assertEqual(r.returncode, 0)


HUGE = "1" + "0" * 400          # 10**400: a valid JSON number, an exact Python int, beyond every finite IEEE 754 double


def graph_text(x="0", w="1"):
    return ('{"contract_version": "0.1.0", "transforms": [{"parent": "base", "child": "cam", '
            '"translation": {"x": %s, "y": 0, "z": 0}, "translation_unit": "m", '
            '"rotation": {"w": %s, "x": 0, "y": 0, "z": 0}}]}' % (x, w))


def sample_text(value):
    return ('{"contract_version": "0.1.0", "sensor_id": "range.front", "kind": "range", "sequence": 10, '
            '"timestamp": {"clock": "monotonic", "unit": "ns", "value": 1000000000}, "frame_id": "sensor", '
            '"validity": "VALID", "measurements": {"distance": {"value": %s, "unit": "m"}}}' % value)


def stream_text(value):
    return ('{"stream_version": "0.1.0", "records": ['
            '{"record": "open", "index": 0, "stream_id": "s1", "sensor_id": "range.front", "kind": "range", '
            '"clock": "monotonic"}, {"record": "sample", "index": 1, "sample": %s}, '
            '{"record": "close", "index": 2}]}' % sample_text(value))


class Reg17HugeNumbers(unittest.TestCase):
    """KCI-SENSE-01: a JSON integer beyond the finite double range is a non-finite value (exit 1 with a diagnostic),
    not an OverflowError traceback, and it is never conformant."""
    REGRESSION = "REG-17"

    def check(self, module, text, args, code_line):
        with R.TempDir() as d:
            (d / "doc.json").write_text(text, encoding="utf-8")
            r = R.run_module(module, ["doc.json", *args], d)
            self.assertNotIn(b"Traceback", r.stderr)
            self.assertEqual(r.stderr, b"")
            self.assertEqual(r.returncode, 1, r.stdout[-300:])
            self.assertIn(code_line.encode(), r.stdout)
            self.assertTrue(r.stdout.endswith(b"not conformant\n"), r.stdout[-120:])

    def test_frame_graph_validation_reports_fg_non_finite(self):
        for sign in ("", "-"):
            for field, text in (("translation.x", graph_text(x=sign + HUGE)), ("rotation.w", graph_text(w=sign + HUGE))):
                with self.subTest(field=field, sign=sign):
                    self.check("kritva_sense.frame_graph", text, [], "FG_NON_FINITE transforms[0].%s:" % field)

    def test_frame_graph_resolution_reports_fg_non_finite(self):
        self.check("kritva_sense.frame_graph", graph_text(x=HUGE), ["cam", "base"], "FG_NON_FINITE transforms[0].translation.x:")

    def test_sample_with_a_huge_integer_is_not_conformant(self):
        for value in (HUGE, "-" + HUGE):
            with self.subTest(value=value[:3]):
                self.check("kritva_sense", sample_text(value), [], "NON_FINITE_VALUE measurements.distance.value:")

    def test_stream_with_a_huge_integer_sample_is_not_conformant(self):
        self.check("kritva_sense.stream", stream_text(HUGE), [], "NON_FINITE_VALUE")

    def test_the_largest_finite_integers_stay_conformant(self):
        import sys
        top = str(int(sys.float_info.max))
        for module, text in (("kritva_sense", sample_text(top)), ("kritva_sense", sample_text("-" + top))):
            with self.subTest(module=module), R.TempDir() as d:
                (d / "doc.json").write_text(text, encoding="utf-8")
                r = R.run_module(module, ["doc.json"], d)
                self.assertEqual((r.returncode, r.stdout, r.stderr), (0, b"conformant\n", b""))


class Reg18FreshnessWithoutContext(unittest.TestCase):
    """KCI-SENSE-02: missing consumer freshness context means not evaluated, not an exception or INVALID_TIMESTAMP."""
    REGRESSION = "REG-18"

    def test_any_absent_context_means_freshness_is_not_evaluated(self):
        sample = R.json.loads((R.ROOT / "tests/contract/fixtures/valid/imu_valid.json").read_text(encoding="utf-8"))["sample"]
        contexts = ((None, "monotonic", 500_000_000), (2_000_000_000, None, 500_000_000),
                    (2_000_000_000, "monotonic", None), (None, None, None))
        for context in contexts:
            with self.subTest(context=context):
                self.assertEqual(R.V.check_freshness(sample, *context), [])
                self.assertEqual(R.V.usability(sample, *context), (True, []))

    def test_structural_errors_and_declared_states_still_take_precedence(self):
        sample = R.json.loads((R.ROOT / "tests/contract/fixtures/valid/imu_valid.json").read_text(encoding="utf-8"))["sample"]
        malformed = dict(sample)
        malformed["frame_id"] = "map"
        self.assertEqual([v.code for v in R.V.check_freshness(malformed, None, None, None)], ["INVALID_DATA"])
        stale = R.json.loads((R.ROOT / "tests/contract/fixtures/valid/stale_declared.json").read_text(encoding="utf-8"))["sample"]
        self.assertEqual([v.code for v in R.V.usability(stale, None, None, None)[1]], ["STALE_DATA"])


if __name__ == "__main__":
    unittest.main()
