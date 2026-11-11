"""Independent synthetic tests for BM_VOL_DIRECIONAL_60K V2.0.

This script tests the documented mathematics, not Profit's proprietary EMA seed.
Run: python -m unittest -v test_bm_vol_direcional_60k_v2.py
"""
import math
import unittest

PERIOD = 20
ALPHA = 2.0 / (PERIOD + 1.0)


def log_return_pct(close_now: float, close_prev: float) -> float:
    if close_now <= 0 or close_prev <= 0:
        return 0.0
    return math.log(close_now / close_prev) * 100.0


def ema_step(previous: float, observation: float) -> float:
    return ALPHA * observation + (1.0 - ALPHA) * previous


class TestDirectionalVolatilityV2(unittest.TestCase):
    def test_positive_return(self):
        self.assertGreater(log_return_pct(101, 100), 0)

    def test_negative_return(self):
        self.assertLess(log_return_pct(99, 100), 0)

    def test_zero_return(self):
        self.assertEqual(log_return_pct(100, 100), 0)

    def test_scale_invariance(self):
        self.assertAlmostEqual(
            log_return_pct(101, 100),
            log_return_pct(10100, 10000),
            places=12,
        )

    def test_invalid_prices_guarded(self):
        self.assertEqual(log_return_pct(0, 100), 0)
        self.assertEqual(log_return_pct(100, 0), 0)

    def test_ema20_alpha(self):
        self.assertAlmostEqual(ALPHA, 2 / 21, places=15)

    def test_lagged_denominator_does_not_use_current_return(self):
        h_previous = 0.04
        current_return = 0.5
        z_lagged = current_return / math.sqrt(h_previous)
        h_including_current = ema_step(h_previous, current_return**2)
        z_including_current = current_return / math.sqrt(h_including_current)
        self.assertAlmostEqual(z_lagged, 2.5)
        self.assertNotAlmostEqual(z_lagged, z_including_current)

    def test_zero_observation_decays_variance_at_date_boundary(self):
        h_previous = 0.013908
        h_after_zero = ema_step(h_previous, 0.0)
        self.assertAlmostEqual(
            h_after_zero, h_previous * (1 - ALPHA), places=12
        )
        self.assertLess(h_after_zero, h_previous)
        self.assertAlmostEqual(
            math.sqrt(h_previous / h_after_zero),
            math.sqrt(1 / (1 - ALPHA)),
            places=12,
        )


if __name__ == "__main__":
    unittest.main()
