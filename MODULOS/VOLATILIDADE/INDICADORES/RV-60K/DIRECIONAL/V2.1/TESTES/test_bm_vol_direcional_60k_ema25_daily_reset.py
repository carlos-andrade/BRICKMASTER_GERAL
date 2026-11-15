"""Synthetic tests for the V2.1 daily-reset EMA(25) contract."""
import unittest

ALPHA = 2.0 / 26.0

def ema_daily(values, sessions):
    if len(values) != len(sessions):
        raise ValueError("values and sessions must have equal length")
    out = []
    for i, value in enumerate(values):
        if i == 0 or sessions[i] != sessions[i - 1]:
            out.append(value)
        else:
            out.append(ALPHA * value + (1.0 - ALPHA) * out[i - 1])
    return out

class DailyEMA25Tests(unittest.TestCase):
    def test_alpha_is_2_over_26(self):
        self.assertAlmostEqual(ALPHA, 2.0 / 26.0)

    def test_first_value_of_each_session_seeds_new_ema(self):
        out = ema_daily([4.0, 8.0, 100.0, 50.0], ["A", "A", "B", "B"])
        self.assertEqual(out[0], 4.0)
        self.assertEqual(out[2], 100.0)

    def test_no_carry_from_previous_session(self):
        out = ema_daily([10.0, 10.0, -5.0], ["A", "A", "B"])
        self.assertEqual(out[2], -5.0)

    def test_recursive_smoothing_within_session(self):
        out = ema_daily([0.0, 26.0], ["A", "A"])
        self.assertAlmostEqual(out[1], 2.0)

    def test_constant_series_is_constant(self):
        out = ema_daily([3.5] * 30, ["A"] * 30)
        self.assertTrue(all(abs(x - 3.5) < 1e-12 for x in out))

    def test_invalid_length_rejected(self):
        with self.assertRaises(ValueError):
            ema_daily([1.0, 2.0], ["A"])

if __name__ == "__main__":
    unittest.main()
