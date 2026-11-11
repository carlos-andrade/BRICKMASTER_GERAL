"""Independent research reference for BM_VOL_DIRECIONAL_60K V3.0.

This is a mathematical reference model, not NTSL and not a Profit emulator.
Only closed-bar observations should be passed for confirmed outputs.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite, log, sqrt
from statistics import median
from typing import Optional, Sequence


@dataclass(frozen=True)
class BarMetrics:
    return_pct: Optional[float]
    sigma_mad: Optional[float]
    sigma_ewma: Optional[float]
    sigma_rms: Optional[float]
    sigma_consensus: Optional[float]
    z_consensus: Optional[float]
    efficiency_ratio: Optional[float]
    directional_efficiency: Optional[float]
    volatility_ratio: Optional[float]
    downside_semivariance: Optional[float]
    upside_semivariance: Optional[float]


def log_return_pct(close_now: float, close_prev: float,
                   same_session: bool = True) -> Optional[float]:
    """Return log percentage; None means invalid or session boundary."""
    if not same_session:
        return None
    if (not isfinite(close_now) or not isfinite(close_prev)
            or close_now <= 0.0 or close_prev <= 0.0):
        return None
    return 100.0 * log(close_now / close_prev)


def _trailing_valid(values: Sequence[Optional[float]], end: int,
                    window: int,
                    sessions: Optional[Sequence[object]] = None
                    ) -> Optional[list[float]]:
    """Return an exact contiguous window; never skip gaps or cross sessions."""
    if window < 1 or end < 0:
        raise ValueError("window must be positive and end non-negative")
    start = end - window
    if start < 0:
        return None
    sample = list(values[start:end])
    if len(sample) != window or any(
        v is None or not isfinite(float(v)) for v in sample
    ):
        return None
    if sessions is not None:
        if len(sessions) < end or len({sessions[i] for i in range(start, end)}) != 1:
            return None
    return [float(v) for v in sample]


def scale_rms(values: Sequence[Optional[float]], end: int,
              window: int,
              sessions: Optional[Sequence[object]] = None) -> Optional[float]:
    sample = _trailing_valid(values, end, window, sessions)
    if sample is None:
        return None
    return sqrt(sum(x * x for x in sample) / window)


def scale_mad(values: Sequence[Optional[float]], end: int,
              window: int,
              sessions: Optional[Sequence[object]] = None) -> Optional[float]:
    sample = _trailing_valid(values, end, window, sessions)
    if sample is None:
        return None
    center = median(sample)
    mad = median([abs(x - center) for x in sample])
    return 1.4826 * mad


def ewma_prior_scales(values: Sequence[Optional[float]],
                      period: int,
                      sessions: Optional[Sequence[object]] = None
                      ) -> list[Optional[float]]:
    """Prior EWMA scale, reset on session changes and missing observations.

    A missing return breaks the contiguous state: no stale estimate is carried
    across an invalid bar or session boundary. Seed is the arithmetic mean of
    the first period contiguous valid squared returns in the active session.
    This is a research convention, not a claim about Profit MediaExp.
    """
    if period < 2:
        raise ValueError("period must be >= 2")
    if sessions is not None and len(sessions) != len(values):
        raise ValueError("sessions and values must have equal length")
    alpha = 2.0 / (period + 1.0)
    state: Optional[float] = None
    seed: list[float] = []
    out: list[Optional[float]] = []
    previous_session: object = object()
    for i, value in enumerate(values):
        session = sessions[i] if sessions is not None else None
        if sessions is not None and i > 0 and session != previous_session:
            state = None
            seed = []
        if value is None or not isfinite(float(value)):
            state = None
            seed = []
            out.append(None)
            previous_session = session
            continue
        out.append(sqrt(state) if state is not None and state > 0 else None)
        squared = value * value
        if state is None:
            seed.append(squared)
            if len(seed) == period:
                state = sum(seed) / period
                seed = []
        else:
            state = alpha * squared + (1.0 - alpha) * state
        previous_session = session
    return out


def efficiency_ratio(values: Sequence[Optional[float]], end_inclusive: int,
                     window: int, sessions: Optional[Sequence[object]] = None
                     ) -> Optional[float]:
    """ER on the last N valid returns, restricted to the current session."""
    if window < 1 or end_inclusive < 0:
        raise ValueError("window must be positive and end index non-negative")
    end = end_inclusive + 1
    start = end - window
    if start < 0:
        return None
    sample_raw = list(values[start:end])
    if len(sample_raw) != window or any(
        v is None or not isfinite(float(v)) for v in sample_raw
    ):
        return None
    if sessions is not None:
        if len(sessions) < end or len({sessions[i] for i in range(start, end)}) != 1:
            return None
    sample = [float(v) for v in sample_raw]
    path = sum(abs(x) for x in sample)
    if path == 0.0:
        return 0.0
    return abs(sum(sample)) / path


def semivariances(values: Sequence[Optional[float]], end_inclusive: int,
                  window: int, sessions: Optional[Sequence[object]] = None
                  ) -> tuple[Optional[float], Optional[float]]:
    end = end_inclusive + 1
    start = end - window
    if start < 0:
        return None, None
    sample_raw = list(values[start:end])
    if len(sample_raw) != window or any(
        v is None or not isfinite(float(v)) for v in sample_raw
    ):
        return None, None
    if sessions is not None:
        if len(sessions) < end or len({sessions[i] for i in range(start, end)}) != 1:
            return None, None
    sample = [float(v) for v in sample_raw]
    downside = sum(min(x, 0.0) ** 2 for x in sample) / window
    upside = sum(max(x, 0.0) ** 2 for x in sample) / window
    return downside, upside


def consensus_scale(scales: Sequence[Optional[float]]) -> Optional[float]:
    valid = [x for x in scales if x is not None and isfinite(x) and x >= 0.0]
    # Require all three estimators; zero is a valid estimate, not missing data.
    if len(valid) != 3:
        return None
    return median(valid)


def build_metrics(closes: Sequence[float], sessions: Sequence[object],
                  mad_window: int = 20, rms_window: int = 20,
                  ewma_period: int = 20, er_window: int = 10,
                  short_window: int = 5, long_window: int = 20
                  ) -> list[BarMetrics]:
    """Calculate metrics from close/session arrays, without synthetic zero returns."""
    if len(closes) != len(sessions):
        raise ValueError("closes and sessions must have equal length")
    returns: list[Optional[float]] = []
    for i, close in enumerate(closes):
        if i == 0:
            returns.append(None)
        else:
            returns.append(log_return_pct(
                close, closes[i - 1], sessions[i] == sessions[i - 1]
            ))

    ewma = ewma_prior_scales(returns, ewma_period, sessions)
    output: list[BarMetrics] = []
    for i, ret in enumerate(returns):
        mad = scale_mad(returns, i, mad_window, sessions)
        rms = scale_rms(returns, i, rms_window, sessions)
        ewma_scale = ewma[i]
        consensus = consensus_scale((mad, ewma_scale, rms))
        z = ret / consensus if ret is not None and consensus else None
        er = efficiency_ratio(returns, i, er_window, sessions) if ret is not None else None
        directional = z * er if z is not None and er is not None else None
        short = scale_rms(returns, i, short_window, sessions)
        long = scale_rms(returns, i, long_window, sessions)
        vol_ratio = short / long if short is not None and long else None
        down, up = semivariances(returns, i, er_window, sessions) if ret is not None else (None, None)
        output.append(BarMetrics(
            ret, mad, ewma_scale, rms, consensus, z, er, directional,
            vol_ratio, down, up
        ))
    return output
