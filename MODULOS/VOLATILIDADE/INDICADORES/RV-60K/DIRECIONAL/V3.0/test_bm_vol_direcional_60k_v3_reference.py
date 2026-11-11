"""Synthetic unit tests for the V3 independent research reference."""
import math
import unittest

from bm_vol_direcional_60k_v3_reference import (
    build_metrics, consensus_scale, efficiency_ratio, ewma_prior_scales,
    log_return_pct, scale_mad, scale_rms, semivariances,
)


class TestV3Reference(unittest.TestCase):
    def test_positive_and_negative_returns_keep_sign(self):
        self.assertGreater(log_return_pct(101, 100), 0)
        self.assertLess(log_return_pct(99, 100), 0)

    def test_scale_invariance(self):
        self.assertAlmostEqual(log_return_pct(101, 100),
                               log_return_pct(10100, 10000), places=12)

    def test_invalid_price_is_missing_not_zero(self):
        self.assertIsNone(log_return_pct(0, 100))
        self.assertIsNone(log_return_pct(float("nan"), 100))

    def test_session_boundary_is_missing_not_zero(self):
        self.assertIsNone(log_return_pct(105, 100, same_session=False))

    def test_rms_is_root_mean_square(self):
        values = [1.0, -1.0, 2.0]
        self.assertAlmostEqual(scale_rms(values, 3, 3), math.sqrt(2.0))

    def test_mad_is_robust_to_single_extreme(self):
        baseline = [1.0, 1.0, 1.0, 1.0, 1.0]
        contaminated = [1.0, 1.0, 1.0, 1.0, 100.0]
        self.assertEqual(scale_mad(baseline, 5, 5), 0.0)
        self.assertEqual(scale_mad(contaminated, 5, 5), 0.0)

    def test_ewma_resets_after_missing_observation(self):
        scales = ewma_prior_scales([1.0, 2.0, None, 3.0, 4.0, 5.0], period=2)
        self.assertIsNone(scales[0])
        self.assertIsNone(scales[1])
        self.assertIsNone(scales[2])
        self.assertIsNone(scales[3])
        self.assertIsNone(scales[4])
        self.assertAlmostEqual(scales[5], math.sqrt((9.0 + 16.0) / 2.0))

    def test_ewma_resets_at_session_boundary(self):
        values = [1.0, 2.0, None, 10.0, 20.0, 30.0]
        sessions = ["D1", "D1", "D2", "D2", "D2", "D2"]
        scales = ewma_prior_scales(values, period=2, sessions=sessions)
        self.assertIsNone(scales[2])
        self.assertIsNone(scales[3])
        self.assertIsNone(scales[4])
        self.assertAlmostEqual(scales[5], math.sqrt((100.0 + 400.0) / 2.0))

    def test_trailing_rms_does_not_skip_missing_values(self):
        self.assertIsNone(scale_rms([1.0, None, 100.0], 3, 2))
        self.assertAlmostEqual(scale_rms([1.0, 2.0, 3.0], 3, 2),
                               math.sqrt((4.0 + 9.0) / 2.0))

    def test_trailing_scale_rejects_non_finite_values(self):
        self.assertIsNone(scale_rms([1.0, float("nan"), 3.0], 3, 2))

    def test_trailing_scale_does_not_cross_session(self):
        values = [1.0, 2.0, 3.0]
        sessions = ["D1", "D2", "D2"]
        self.assertIsNone(scale_rms(values, 3, 2, sessions))

    def test_consensus_requires_all_three_estimators(self):
        self.assertIsNone(consensus_scale((1.0, None, 2.0)))
        self.assertEqual(consensus_scale((1.0, 3.0, 2.0)), 2.0)
        self.assertEqual(consensus_scale((0.0, 2.0, 3.0)), 2.0)

    def test_efficiency_monotonic_path(self):
        self.assertAlmostEqual(efficiency_ratio([1, 1, 1], 2, 3), 1.0)

    def test_efficiency_choppy_path(self):
        self.assertAlmostEqual(efficiency_ratio([1, -1, 1, -1], 3, 4), 0.0)

    def test_efficiency_does_not_bridge_sessions_or_gaps(self):
        values = [1.0, 1.0, None, -1.0]
        sessions = ["D1", "D1", "D2", "D2"]
        self.assertIsNone(efficiency_ratio(values, 3, 2, sessions))
        self.assertIsNone(efficiency_ratio([1.0, None, -1.0], 2, 2))

    def test_zero_path_efficiency_is_zero(self):
        self.assertEqual(efficiency_ratio([0, 0], 1, 2), 0.0)

    def test_semivariance_separates_up_and_down(self):
        down, up = semivariances([-2.0, 1.0, -1.0, 2.0], 3, 4)
        self.assertAlmostEqual(down, 1.25)
        self.assertAlmostEqual(up, 1.25)

    def test_metrics_do_not_reuse_prior_session_scales(self):
        rows = build_metrics(
            [100, 101, 102, 200, 201, 202, 203, 204],
            ["D1", "D1", "D1", "D2", "D2", "D2", "D2", "D2"],
            mad_window=2, rms_window=2, ewma_period=2, er_window=2,
            short_window=2, long_window=2,
        )
        self.assertIsNone(rows[3].return_pct)
        self.assertIsNone(rows[4].sigma_mad)
        self.assertIsNone(rows[4].sigma_rms)
        self.assertIsNone(rows[4].sigma_ewma)

    def test_metrics_do_not_create_overnight_return(self):
        rows = build_metrics(
            [100, 101, 150, 151],
            ["D1", "D1", "D2", "D2"],
            mad_window=2, rms_window=2, ewma_period=2, er_window=2,
            short_window=2, long_window=2,
        )
        self.assertIsNone(rows[2].return_pct)

    def test_directional_score_preserves_current_return_sign(self):
        rows = build_metrics(
            [100, 101, 100, 102, 101, 103, 102, 104, 103, 105, 104, 106],
            ["D1"] * 12, mad_window=3, rms_window=3, ewma_period=3,
            er_window=3, short_window=2, long_window=3,
        )
        for row in rows:
            if row.directional_efficiency is not None and row.return_pct != 0:
                self.assertEqual(math.copysign(1, row.directional_efficiency),
                                 math.copysign(1, row.return_pct))

    def test_parameter_validation(self):
        with self.assertRaises(ValueError):
            ewma_prior_scales([1.0, 2.0], period=1)


if __name__ == "__main__":
    unittest.main()
