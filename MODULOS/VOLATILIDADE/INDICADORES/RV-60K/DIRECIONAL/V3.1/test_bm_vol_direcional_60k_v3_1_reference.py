import unittest
from bm_vol_direcional_60k_v3_1_reference import calculate, log_return_pct

class V31Tests(unittest.TestCase):
    def test_invalid_and_session_boundary_are_none(self):
        self.assertIsNone(log_return_pct(101, 100, False))
        self.assertIsNone(log_return_pct(0, 100))
    def test_constant_prices_have_zero_return_not_missing_after_first(self):
        out=calculate([100]*30, ["A"]*30, mad_window=3, drift_window=3, er_window=3, ewma_period=3, short_window=2, long_window=3)
        self.assertEqual(out[1].return_pct, 0.0)
        self.assertEqual(out[-1].drift, 0.0)
        self.assertEqual(out[-1].efficiency_ratio, 0.0)
        self.assertIsNone(out[-1].directional_pressure)  # MAD is zero
    def test_monotonic_path_has_positive_drift_and_unit_er(self):
        closes=[100+i for i in range(30)]
        out=calculate(closes, ["A"]*30, mad_window=4, drift_window=4, er_window=4, ewma_period=3, short_window=2, long_window=4)
        self.assertGreater(out[-1].drift, 0)
        self.assertAlmostEqual(out[-1].efficiency_ratio, 1.0)
    def test_alternating_path_has_low_efficiency(self):
        closes=[100.0]
        for i in range(1,31):
            closes.append(closes[-1]*(1.01 if i%2 else 1/1.01))
        out=calculate(closes, ["A"]*len(closes), mad_window=4, drift_window=6, er_window=6, ewma_period=3, short_window=2, long_window=4)
        self.assertLess(out[-1].efficiency_ratio, 0.2)
    def test_session_change_resets_windows_and_ewma(self):
        closes=[100+i for i in range(15)]
        sessions=["A"]*10+["B"]*5
        out=calculate(closes,sessions,mad_window=3,drift_window=3,er_window=3,ewma_period=3,short_window=2,long_window=3)
        self.assertIsNone(out[10].return_pct)
        self.assertIsNone(out[10].energy_ewma)
        self.assertIsNone(out[12].dispersion_mad)
    def test_missing_return_breaks_contiguous_window(self):
        closes=[100.0,101.0,float("nan"),103.0,104.0,105.0,106.0]
        out=calculate(closes,["A"]*len(closes),mad_window=2,drift_window=2,er_window=2,ewma_period=2,short_window=1,long_window=2)
        self.assertIsNone(out[2].return_pct)
        self.assertIsNone(out[4].dispersion_mad)
    def test_no_lookahead_prior_rms(self):
        a=calculate([100,101,102,103,104,105],["A"]*6,mad_window=2,drift_window=2,er_window=2,ewma_period=2,short_window=1,long_window=2)
        b=calculate([100,101,102,103,104,1000],["A"]*6,mad_window=2,drift_window=2,er_window=2,ewma_period=2,short_window=1,long_window=2)
        self.assertEqual(a[4].energy_rms,b[4].energy_rms)
    def test_invalid_windows_rejected(self):
        with self.assertRaises(ValueError):
            calculate([100,101],["A","A"],short_window=3,long_window=2)
    def test_volatility_ratio_requires_nonzero_denominator(self):
        out=calculate([100]*10,["A"]*10,mad_window=2,drift_window=2,er_window=2,ewma_period=2,short_window=1,long_window=2)
        self.assertIsNone(out[-1].volatility_ratio)

if __name__ == "__main__":
    unittest.main()
