"""Closed-form Black-Scholes European call option price (Hull, Ch. 15)."""

from __future__ import annotations

import math

from scipy.stats import norm


def bs_call_price(S0: float, K: float, T: float, r: float, sigma: float) -> float:
    """Black-Scholes price of a European call option.

        c = S0 * N(d1) - K * exp(-r T) * N(d2)
        d1 = (ln(S0/K) + (r + sigma^2 / 2) * T) / (sigma * sqrt(T))
        d2 = d1 - sigma * sqrt(T)
    """
    if T == 0 or sigma == 0:
        return max(S0 - K * math.exp(-r * T), 0.0)

    sqrt_T = math.sqrt(T)
    d1 = (math.log(S0 / K) + (r + 0.5 * sigma * sigma) * T) / (sigma * sqrt_T)
    d2 = d1 - sigma * sqrt_T
    return S0 * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
