import unittest
from domain import EXAMPLE, analyse


class CoverageTests(unittest.TestCase):
    def test_outcome_absent_from_average(self):
        result = analyse(EXAMPLE)
        self.assertAlmostEqual(result["overall"]["mean_seconds_observed"], 85 / 3)
        self.assertEqual(result["overall"]["median_seconds_observed"], 30)
        self.assertEqual(result["by_outcome"]["success"]["median_seconds_observed"], 20)
        self.assertIsNone(result["by_outcome"]["failure"]["mean_seconds_observed"])
        self.assertIn("entire outcome", result["next"])

    def test_zero_is_observed(self):
        result = analyse({"sessions": [
            {"outcome": "partial", "sec_to_target": 0}, {"outcome": "partial"},
        ]})
        self.assertEqual(result["overall"]["timed_fraction"], 0.5)
        self.assertEqual(result["overall"]["mean_seconds_observed"], 0)
        self.assertIn("denominators", result["next"])

    def test_none_timed(self):
        result = analyse({"sessions": [{"outcome": "success"}]})
        self.assertIsNone(result["overall"]["median_seconds_observed"])
        self.assertIn("counts alone", result["next"])

    def test_full_coverage(self):
        result = analyse({"sessions": [{"outcome": "success", "sec_to_target": 45}]})
        self.assertEqual(result["overall"]["missing"], 0)
        self.assertEqual(list(result["by_outcome"]), ["success"])
