"""Deterministic fuzz test of number handling (audit finding KCI-SENSE-01, regression case REG-17).

The Sense, frame graph and stream checks must never raise on a JSON number, however large, and must call a number
conformant only when it is a finite IEEE 754 double (SENSE_CONTRACT section 4, FRAME_GRAPH_CONTRACT section 5).
Fixed seeds, standard library only, synthetic data only: every run checks the same inputs.
"""
import copy
import json
import math
import random
import struct
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from kritva_sense import frame_graph as FG  # noqa: E402
from kritva_sense import stream as S  # noqa: E402
from kritva_sense import validator as V  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures"
SEEDS = (0, 1, 7, 2026, 83)
PER_SEED = 300
# The smallest integer magnitude that no longer rounds to a finite double: 2**1024 - 2**970.
OVERFLOW_AT = 2 ** 1024 - 2 ** 970


def is_finite_double(v):
    """The oracle, written independently of the code under test: exact integer bound, IEEE test for floats."""
    if isinstance(v, int):
        return abs(v) < OVERFLOW_AT
    return math.isfinite(v)


def numbers(seed):
    """Integers of every magnitude up to 10**700, integers at the overflow edge, and floats from random bit patterns
    (these include NaN, infinities, subnormals and -0.0)."""
    rng = random.Random(seed)
    out = [OVERFLOW_AT - 1, OVERFLOW_AT, -OVERFLOW_AT, -(OVERFLOW_AT - 1), int(sys.float_info.max), 10 ** 308, 10 ** 309,
           10 ** 400, -(10 ** 400), float("nan"), float("inf"), float("-inf"), 0, -0.0]
    for _ in range(PER_SEED):
        pick = rng.randrange(4)
        if pick == 0:
            v = rng.randrange(10 ** rng.randrange(1, 700))
        elif pick == 1:
            v = OVERFLOW_AT + rng.randrange(-2 ** 980, 2 ** 980)
        elif pick == 2:
            v = struct.unpack("<d", struct.pack("<Q", rng.getrandbits(64)))[0]
        else:
            v = rng.uniform(-1e3, 1e3)
        out.append(-v if rng.random() < 0.5 else v)
    return out


def sample_with(value):
    doc = json.loads((FIX / "valid" / "range_valid.json").read_text(encoding="utf-8"))["sample"]
    doc["measurements"]["distance"]["value"] = value
    return doc


def graph_with(field, value):
    t = {"parent": "base", "child": "cam", "translation": {"x": 0, "y": 0, "z": 0}, "translation_unit": "m",
         "rotation": {"w": 1, "x": 0, "y": 0, "z": 0}}
    part, key = field.split(".")
    t[part][key] = value
    return {"contract_version": FG.FRAME_GRAPH_VERSION, "transforms": [t]}


def stream_with(value):
    return {"stream_version": "0.1.0", "records": [
        {"record": "open", "index": 0, "stream_id": "s1", "sensor_id": "range.front", "kind": "range",
         "clock": "monotonic"},
        {"record": "sample", "index": 1, "sample": sample_with(value)},
        {"record": "close", "index": 2}]}


class NumberFuzz(unittest.TestCase):
    def each(self):
        for seed in SEEDS:
            for i, v in enumerate(numbers(seed)):
                yield seed, i, v

    def test_sample_values(self):
        for seed, i, v in self.each():
            with self.subTest(seed=seed, case=i):
                got = V.validate_sample(sample_with(v))
                if is_finite_double(v):
                    self.assertEqual(got, [])
                else:
                    self.assertEqual([(x.code, x.path) for x in got], [("NON_FINITE_VALUE", "measurements.distance.value")])

    def test_frame_graph_translation_and_rotation(self):
        for seed, i, v in self.each():
            for field in ("translation.x", "rotation.w", "rotation.z"):
                with self.subTest(seed=seed, case=i, field=field):
                    doc = graph_with(field, v)
                    got = FG.validate_graph(doc)
                    codes = {x.code for x in got}
                    if not is_finite_double(v):
                        self.assertEqual([(x.code, x.path) for x in got], [("FG_NON_FINITE", "transforms[0].%s" % field)])
                    elif field == "translation.x":
                        self.assertEqual(got, [])
                    else:
                        self.assertLessEqual(codes, {"FG_NOT_UNIT_QUATERNION"})
                    result, violations = FG.resolve(copy.deepcopy(doc), "cam", "base")
                    self.assertEqual(result is None, bool(violations))
                    self.assertEqual(violations, got)

    def test_stream_samples(self):
        for seed, i, v in self.each():
            with self.subTest(seed=seed, case=i):
                res = S.check_stream(stream_with(v))
                self.assertEqual(res.stream, [])
                expected = [] if is_finite_double(v) else [(1, "NON_FINITE_VALUE", "measurements.distance.value")]
                self.assertEqual([(x.position, x.code, x.path) for x in res.samples], expected)

    def test_the_inputs_are_fixed_and_cover_both_outcomes(self):
        first = [numbers(s) for s in SEEDS]
        again = [numbers(s) for s in SEEDS]
        self.assertEqual([[repr(v) for v in n] for n in first], [[repr(v) for v in n] for n in again])
        flat = [v for n in first for v in n]
        self.assertTrue(any(isinstance(v, int) and not is_finite_double(v) for v in flat))
        self.assertTrue(any(isinstance(v, int) and is_finite_double(v) and abs(v) > 10 ** 300 for v in flat))
        self.assertTrue(any(isinstance(v, float) and math.isnan(v) for v in flat))
        # The oracle agrees with float() at the edge, so the bound above is the real IEEE 754 limit.
        float(OVERFLOW_AT - 1)
        with self.assertRaises(OverflowError):
            float(OVERFLOW_AT)


if __name__ == "__main__":
    unittest.main()
