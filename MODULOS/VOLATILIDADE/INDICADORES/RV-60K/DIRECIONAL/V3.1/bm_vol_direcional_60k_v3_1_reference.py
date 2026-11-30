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
    energy_rms_short: Optional[float]
    energy_rms_long: Optional[float]
    energy_ewma: Optional[float]
    drift: Optional[float]
    efficiency_ratio: Optional[float]
    directional_pressure: Optional[float]
    effective_pressure: Optional[float]
    volatility_ratio: Optional[float]


def _as_finite_float(value: object) -> Optional[float]:
    if value is None:
        return None
    try:
        converted = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return converted if isfinite(converted) else None


def _valid_window(values: Sequence[Optional[float]], start: int, end: int,
                  sessions: Optional[Sequence[object]]) -> Optional[list[float]]:
    if start < 0 or end > len(values) or end <= start:
        return None
    raw = values[start:end]
    converted = [_as_finite_float(value) for value in raw]
    if any(value is None for value in converted):
        return None
    if sessions is not None:
        if len(sessions) < end or any(
            sessions[index] != sessions[start] for index in range(start + 1, end)
        ):
            return None
    return [float(value) for value in converted]


def log_return_pct(now: object, previous: object,
                   same_session: bool = True) -> Optional[float]:
    """Stable log return; invalid prices and session boundaries are unavailable."""
    current = _as_finite_float(now)
    prior = _as_finite_float(previous)
    if not same_session or current is None or prior is None or current <= 0 or prior <= 0:
        return None
    # log(a) - log(b) avoids overflow in a / b for finite extreme prices.
    result = 100.0 * (log(current) - log(prior))
    return result if isfinite(result) else None


def _mad(sample: Sequence[float]) -> float:
    center = median(sample)
    return 1.4826 * median([abs(value - center) for value in sample])


def _rms(sample: Sequence[float]) -> float:
    return sqrt(mean([value * value for value in sample]))


def _er(sample: Sequence[float]) -> float:
    path = sum(abs(value) for value in sample)
    return 0.0 if path == 0.0 else abs(sum(sample)) / path


def _prior_ewma(values: Sequence[Optional[float]], period: int,
                sessions: Sequence[object]) -> list[Optional[float]]:
    if period < 2:
        raise ValueError("ewma_period must be >= 2")
    if len(values) != len(sessions):
        raise ValueError("sessions and values must have equal length")
    alpha = 2.0 / (period + 1.0)
    state: Optional[float] = None
    seed: list[float] = []
    output: list[Optional[float]] = []
    previous_session: object = object()
    for index, value in enumerate(values):
        if index and sessions[index] != previous_session:
            state, seed = None, []
        observation = _as_finite_float(value)
        if observation is None:
            state, seed = None, []
            output.append(None)
        else:
            output.append(sqrt(state) if state is not None else None)
            squared = observation * observation
            if state is None:
                seed.append(squared)
                if len(seed) == period:
                    state = mean(seed)
                    seed = []
            else:
                state = alpha * squared + (1.0 - alpha) * state
        previous_session = sessions[index]
    return output


def calculate(closes: Sequence[object], sessions: Sequence[object],
              mad_window: int = 20, drift_window: int = 10, er_window: int = 10,
              ewma_period: int = 20, short_window: int = 5, long_window: int = 20
              ) -> list[Metrics]:
    """Calculate causal metrics from closed bars; windows are exact and session-bounded."""
    if len(closes) != len(sessions):
        raise ValueError("closes and sessions must have equal length")
    windows = (mad_window, drift_window, er_window, short_window, long_window)
    if any(not isinstance(window, int) or isinstance(window, bool) or window < 1
           for window in windows):
        raise ValueError("all windows must be positive integers")
    if not isinstance(ewma_period, int) or isinstance(ewma_period, bool) or ewma_period < 2:
        raise ValueError("ewma_period must be an integer >= 2")
    if short_window > long_window:
        raise ValueError("short_window must not exceed long_window")

    returns: list[Optional[float]] = [None]
    for index in range(1, len(closes)):
        returns.append(log_return_pct(
            closes[index], closes[index - 1],
            sessions[index] == sessions[index - 1]
        ))

    ewma = _prior_ewma(returns, ewma_period, sessions)
    result: list[Metrics] = []
    for index, current_return in enumerate(returns):
        mad_sample = _valid_window(returns, index - mad_window, index, sessions)
        short_sample = _valid_window(returns, index - short_window, index, sessions)
        long_sample = _valid_window(returns, index - long_window, index, sessions)
        drift_sample = (
            _valid_window(returns, index - drift_window + 1, index + 1, sessions)
            if current_return is not None else None
        )
        er_sample = (
            _valid_window(returns, index - er_window + 1, index + 1, sessions)
            if current_return is not None else None
        )

        dispersion = _mad(mad_sample) if mad_sample is not None else None
        rms_short = _rms(short_sample) if short_sample is not None else None
        rms_long = _rms(long_sample) if long_sample is not None else None
        drift = mean(drift_sample) if drift_sample is not None else None
        efficiency = _er(er_sample) if er_sample is not None else None
        pressure = (
            drift / dispersion
            if drift is not None and dispersion is not None and dispersion > 0
            else None
        )
        effective = (
            pressure * efficiency
            if pressure is not None and efficiency is not None else None
        )
        ratio = (
            rms_short / rms_long
            if rms_short is not None and rms_long is not None and rms_long > 0
            else None
        )
        result.append(Metrics(
            current_return, dispersion, rms_short, rms_long, ewma[index], drift,
            efficiency, pressure, effective, ratio
        ))
    return result
