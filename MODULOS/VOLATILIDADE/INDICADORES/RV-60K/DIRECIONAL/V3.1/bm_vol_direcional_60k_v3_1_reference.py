"""Independent research reference for BM_VOL_DIRECIONAL_60K V3.1.
Not NTSL, not a Profit emulator, not a trading strategy. Closed bars only.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import isfinite, log, sqrt
from statistics import mean, median
from typing import Optional, Sequence

@dataclass(frozen=True)
class Metrics:
    return_pct: Optional[float]
    dispersion_mad: Optional[float]
    energy_rms: Optional[float]
    energy_ewma: Optional[float]
    drift: Optional[float]
    efficiency_ratio: Optional[float]
    directional_pressure: Optional[float]
    effective_pressure: Optional[float]
    volatility_ratio: Optional[float]

def _valid_window(values: Sequence[Optional[float]], start: int, end: int,
                  sessions: Optional[Sequence[object]]) -> Optional[list[float]]:
    if start < 0 or end > len(values) or end <= start:
        return None
    raw = values[start:end]
    if any(v is None or not isfinite(float(v)) for v in raw):
        return None
    if sessions is not None:
        if len(sessions) < end or len(set(sessions[start:end])) != 1:
            return None
    return [float(v) for v in raw]

def log_return_pct(now: float, previous: float, same_session: bool = True) -> Optional[float]:
    if not same_session or not isfinite(now) or not isfinite(previous) or now <= 0 or previous <= 0:
        return None
    return 100.0 * log(now / previous)

def _mad(sample: Sequence[float]) -> float:
    center = median(sample)
    return 1.4826 * median([abs(x-center) for x in sample])

def _rms(sample: Sequence[float]) -> float:
    return sqrt(mean([x*x for x in sample]))

def _er(sample: Sequence[float]) -> float:
    path = sum(abs(x) for x in sample)
    return 0.0 if path == 0.0 else abs(sum(sample))/path

def _prior_ewma(values: Sequence[Optional[float]], period: int,
                sessions: Sequence[object]) -> list[Optional[float]]:
    if period < 2:
        raise ValueError("period must be >= 2")
    if len(values) != len(sessions):
        raise ValueError("sessions and values must have equal length")
    alpha = 2.0/(period+1.0)
    state: Optional[float] = None
    seed: list[float] = []
    out: list[Optional[float]] = []
    prev_session: object = object()
    for i, value in enumerate(values):
        if i and sessions[i] != prev_session:
            state, seed = None, []
        if value is None or not isfinite(float(value)):
            state, seed = None, []
            out.append(None)
        else:
            out.append(sqrt(state) if state is not None else None)
            square = float(value)**2
            if state is None:
                seed.append(square)
                if len(seed) == period:
                    state = mean(seed)
                    seed = []
            else:
                state = alpha*square + (1-alpha)*state
        prev_session = sessions[i]
    return out

def calculate(closes: Sequence[float], sessions: Sequence[object],
              mad_window: int = 20, drift_window: int = 10, er_window: int = 10,
              ewma_period: int = 20, short_window: int = 5, long_window: int = 20
              ) -> list[Metrics]:
    """Calculate metrics causally. All windows are exact and session-bounded."""
    if len(closes) != len(sessions):
        raise ValueError("closes and sessions must have equal length")
    for w in (mad_window, drift_window, er_window, short_window, long_window):
        if w < 1:
            raise ValueError("windows must be positive")
    if short_window > long_window:
        raise ValueError("short_window must not exceed long_window")
    returns: list[Optional[float]] = [None]
    for i in range(1, len(closes)):
        returns.append(log_return_pct(float(closes[i]), float(closes[i-1]), sessions[i] == sessions[i-1]))
    ewma = _prior_ewma(returns, ewma_period, sessions)
    result: list[Metrics] = []
    for i, ret in enumerate(returns):
        # Prior-only normalization and energy windows end at i (exclusive).
        mad_sample = _valid_window(returns, i-mad_window, i, sessions)
        short_sample = _valid_window(returns, i-short_window, i, sessions)
        long_sample = _valid_window(returns, i-long_window, i, sessions)
        # Drift and ER include the current closed-bar return.
        drift_sample = _valid_window(returns, i-drift_window+1, i+1, sessions) if ret is not None else None
        er_sample = _valid_window(returns, i-er_window+1, i+1, sessions) if ret is not None else None
        mad = _mad(mad_sample) if mad_sample is not None else None
        rms_short = _rms(short_sample) if short_sample is not None else None
        rms_long = _rms(long_sample) if long_sample is not None else None
        drift = mean(drift_sample) if drift_sample is not None else None
        er = _er(er_sample) if er_sample is not None else None
        pressure = drift/mad if drift is not None and mad is not None and mad > 0 else None
        effective = pressure*er if pressure is not None and er is not None else None
        ratio = rms_short/rms_long if rms_short is not None and rms_long is not None and rms_long > 0 else None
        result.append(Metrics(ret, mad, rms_long, ewma[i], drift, er, pressure, effective, ratio))
    return result
