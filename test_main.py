"""Tests for main.py: exact line, gate length, determinism, byte-exact write."""

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import main

EXPECTED = (
    "Formula: [Result] for [Company] \u2014 [Proof] in [Timeframe]\n"
    "Example: 30% more demos for Halcyon \u2014 14 booked in 3 weeks"
)


class TestEntry(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_gate_length(self):
        # Gate: 1 to 280 characters, not only white space.
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 280)
        self.assertTrue(main.LINE.strip())

    def test_under_40_words(self):
        self.assertLess(len(main.LINE.split()), 40)

    def test_validate_accepts(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_deterministic_over_3_runs(self):
        digests = []
        for _ in range(3):
            with tempfile.TemporaryDirectory() as tmp:
                rc = subprocess.run(
                    [sys.executable, "-P", "-s", str(Path(__file__).parent / "main.py"), tmp],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(rc.returncode, 0, rc.stderr)
                data = (Path(tmp) / "entry.txt").read_bytes()
                digests.append(hashlib.sha256(data).hexdigest())
                self.assertEqual(data.decode("utf-8"), EXPECTED)
        self.assertEqual(len(set(digests)), 1)

    def test_byte_exact_write_and_sha256(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main.main([tmp]), 0)
            data = (Path(tmp) / "entry.txt").read_bytes()
            self.assertEqual(data, EXPECTED.encode("utf-8"))
            self.assertEqual(
                hashlib.sha256(data).hexdigest(),
                hashlib.sha256(EXPECTED.encode("utf-8")).hexdigest(),
            )


if __name__ == "__main__":
    unittest.main()
