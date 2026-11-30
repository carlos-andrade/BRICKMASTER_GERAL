import unittest

from bm_vol_direcional_60k_v3_1_reference import calculate, log_return_pct


class V31Tests(unittest.TestCase):
    def test_invalid_prices_and_session_boundary_are_unavailable(self):
        self.assertIsNone(log_return_pct(101, 100, False))
        self.assertIsNone(log_return_pct(0, 100))
        self.assertIsNone(log_return_pct(None, 100))
        self.assertIsNone(log_return_pct(float("nan"), 100))

    def test_extreme_finite_prices_do_not_overflow_ratio(self):
        value = log_return_pct(1e308, 1e-308)
        self.assertIsNotNone(value)
        self.assertTrue(abs(value) < float("inf"))

    def test_constant_prices_have_zero_return_not_missing(self):
        out = calculate([100] * 30, ["A"] * 30, mad_window=3,
                        drift_window=3, er_window=3, ewma_period=3,
                        short_window=2, long_window=3)
        self.assertEqual(out[1].return_pct, 0.0)
        self.assertEqual(out[-1].drift, 0.0)
        self.assertEqual(out[-1].efficiency_ratio, 0.0)
        self.assertIsNone(out[-1].directional_pressure)

    def test_monotonic_path_has_positive_drift_and_unit_er(self):
        closes = [100 + i for i in range(30)]
        out = calculate(closes, ["A"] * 30, mad_window=4,
                         drift_window=4, er_window=4, ewma_period=3,
                         short_window=2, long_window=4)
        self.assertGreater(out[-1].drift, 0)
        self.assertAlmostEqual(out[-1].efficiency_ratio, 1.0)
        self.assertIsNotNone(out[-1].directional_pressure)
        self.assertGreater(out[-1].directional_pressure, 0)

    def test_alternating_path_has_low_efficiency(self):
        closes = [100.0]
        for i in range(1, 31):
            closes.append(closes[-1] * (1.01 if i % 2 else 1 / 1.01))
        out = calculate(closes, ["A"] * len(closes), mad_window=4,
                         drift_window=6, er_window=6, ewma_period=3,
                         short_window=2, long_window=4)
        self.assertLess(out[-1].efficiency_ratio, 0.2)

    def test_session_change_resets_windows_and_ewma(self):
        closes = [100 + i for i in range(15)]
        sessions = ["A"] * 10 + ["B"] * 5
        out = calculate(closes, sessions, mad_window=3, drift_window=3,
                        er_window=3, ewma_period=3, short_window=2,
                        long_window=3)
        self.assertIsNone(out[10].return_pct)
        self.assertIsNone(out[10].energy_ewma)
        self.assertIsNone(out[12].dispersion_mad)

    def test_missing_and_nonfinite_close_break_contiguous_windows(self):
        closes = [100.0, 101.0, None, 103.0, float("nan"), 105.0, 106.0]
        out = calculate(closes, ["A"] * len(closes), mad_window=2,
                         drift_window=2, er_window=2, ewma_period=2,
                         short_window=1, long_window=2)
        self.assertIsNone(out[2].return_pct)
        self.assertIsNone(out[3].return_pct)
        self.assertIsNone(out[4].return_pct)
        self.assertIsNone(out[5].dispersion_mad)

    def test_no_lookahead_prior_rms(self):
        a = calculate([100, 101, 102, 103, 104, 105], ["A"] * 6,
                      mad_window=2, drift_window=2, er_window=2,
                      ewma_period=2, short_window=1, long_window=2)
        b = calculate([100, 101, 102, 103, 104, 1000], ["A"] * 6,
                      mad_window=2, drift_window=2, er_window=2,
                      ewma_period=2, short_window=1, long_window=2)
        self.assertEqual(a[4].energy_rms_long, b[4].energy_rms_long)
        self.assertEqual(a[4].dispersion_mad, b[4].dispersion_mad)

    def test_invalid_windows_rejected(self):
        with self.assertRaises(ValueError):
            calculate([100, 101], ["A", "A"], short_window=3, long_window=2)
        with self.assertRaises(ValueError):
            calculate([100, 101], ["A", "A"], ewma_period=1)
        with self.assertRaises(ValueError):
            calculate([100, 101], ["A", "A"], mad_window=0)

    def test_short_and_long_rms_are_exposed_separately(self):
        out = calculate([100, 101, 103, 102, 105, 107, 106, 110],
                        ["A"] * 8, mad_window=3, drift_window=3,
                        er_window=3, ewma_period=3, short_window=2,
                        long_window=4)
        self.assertIsNotNone(out[-1].energy_rms_short)
        self.assertIsNotNone(out[-1].energy_rms_long)
        self.assertNotEqual(out[-1].energy_rms_short, out[-1].energy_rms_long)

    def test_zero_energy_denominator_makes_ratio_unavailable(self):
        out = calculate([100] * 10, ["A"] * 10, mad_window=2,
                        drift_window=2, er_window=2, ewma_period=2,
                        short_window=1, long_window=2)
        self.assertIsNone(out[-1].volatility_ratio)

    def test_outlier_changes_energy_but_does_not_rewrite_prior_rows(self):
        base = [100.0]
        for _ in range(12):
            base.append(base[-1] * 1.001)
        with_outlier = list(base)
        with_outlier[-1] *= 1.10
        a = calculate(base, ["A"] * len(base), mad_window=4,
                      drift_window=4, er_window=4, ewma_period=3,
                      short_window=2, long_window=4)
        b = calculate(with_outlier, ["A"] * len(with_outlier), mad_window=4,
                      drift_window=4, er_window=4, ewma_period=3,
                      short_window=2, long_window=4)
        self.assertEqual(a[-2].energy_rms_long, b[-2].energy_rms_long)
        self.assertNotEqual(a[-1].return_pct, b[-1].return_pct)

    def test_output_metrics_are_finite_or_unavailable(self):
        closes = [100.0 + i for i in range(50)]
        out = calculate(closes, ["A"] * len(closes), mad_window=5,
                        drift_window=5, er_window=5, ewma_period=4,
                        short_window=2, long_window=5)
        for row in out:
            for value in row.__dict__.values():
                self.assertTrue(value is None or (value == value and abs(value) < float("inf")))


if __name__ == "__main__":
    unittest.main()
