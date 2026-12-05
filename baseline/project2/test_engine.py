"""Regression checks for the decision and its information boundary."""
import unittest

from engine import Inputs, assess
from portfolio import CORRELATIONS, SLEEVES, benchmark, build_covariance, portfolio_volatility


class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = assess(Inputs())

    def test_lab14_known_answer_includes_cross_terms(self):
        covariance = build_covariance(SLEEVES, CORRELATIONS)
        self.assertAlmostEqual(portfolio_volatility(benchmark(SLEEVES), covariance), .1046, places=4)

    def test_default_verdicts_and_mix(self):
        portfolios = self.report["portfolios"]
        self.assertEqual(portfolios["Equal weight"]["failures"], ["Estimated net return floor"])
        self.assertEqual(portfolios["Inverse volatility"]["failures"], ["Estimated net return floor"])
        self.assertEqual(portfolios["Policy benchmark"]["failures"], ["SGOV reserve minimum"])
        self.assertEqual(portfolios["Constrained"]["failures"], [])
        self.assertEqual(portfolios["Constrained"]["weights"]["VT"], .35)
        self.assertAlmostEqual(portfolios["Constrained"]["net"], .06224, places=5)

    def test_window_triggers_stop(self):
        self.assertEqual(self.report["deployment"], "STOP")
        stops = [scenario for scenario in self.report["stresses"] if scenario["stop"]]
        self.assertEqual([scenario["scenario"] for scenario in stops], ["Alternate return window"])
        self.assertAlmostEqual(stops[0]["max_weight_change"], .25)

    def test_infeasible_floor(self):
        report = assess(Inputs(net_floor=.50))
        self.assertIsNone(report["portfolios"]["Constrained"])
        self.assertEqual(report["deployment"], "STOP")

    def test_vintage_is_available_on_decision_date(self):
        reading = self.report["signal"]
        self.assertLessEqual(reading["observed"], reading["vintage"])
        self.assertLessEqual(reading["vintage"], self.report["as_of"])
        self.assertEqual(reading["yield_pct"], "5.26")


if __name__ == "__main__":
    unittest.main()
