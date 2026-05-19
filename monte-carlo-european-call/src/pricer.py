"""Monte Carlo European call option pricer."""

from __future__ import annotations

import time
from typing import TypedDict

import numpy as np

from .simulator import simulate_terminal_prices


class PricingResult(TypedDict):
    price: float
    std_error: float
    ci_95: tuple[float, float]
    runtime_ms: float


def price_call(
    S0: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    N: int,
    seed: int | None = None,
) -> PricingResult:
    """Estimate the European call price via Monte Carlo.

        c_hat = exp(-r T) * mean( max(S_T - K, 0) )
        SE    = std(discounted payoffs) / sqrt(N)
    """
    start = time.perf_counter()

    S_T = simulate_terminal_prices(S0=S0, r=r, sigma=sigma, T=T, N=N, seed=seed)
    payoffs = np.maximum(S_T - K, 0.0)
    discount = float(np.exp(-r * T))
    discounted = discount * payoffs

    price = float(discounted.mean())
    std_error = float(discounted.std(ddof=1) / np.sqrt(N)) if N > 1 else float("nan")
    ci_95 = (price - 1.96 * std_error, price + 1.96 * std_error)

    runtime_ms = (time.perf_counter() - start) * 1000.0

    return PricingResult(
        price=price,
        std_error=std_error,
        ci_95=ci_95,
        runtime_ms=runtime_ms,
    )
