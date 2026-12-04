"""Offline tests: no database or Gemini calls."""
import sys
import unittest
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / p) for p in ("app", "src/assistant")]
from dashboard import metric_value

class MetricTests(unittest.TestCase):
    def test_missing(self):
        for value in (None, float("nan"), "invalid"):
            self.assertEqual(metric_value(value, "%"), "N/A")
    def test_zero(self):
        self.assertEqual(metric_value(0, "%"), "0.00%")
    def test_numeric(self):
        self.assertEqual(metric_value("6.77", "%"), "6.77%")

if __name__ == "__main__":
    unittest.main()
