"""Geometric Brownian Motion terminal-price simulator under the risk-neutral measure."""

from __future__ import annotations

import numpy as np


def simulate_terminal_prices(
    S0: float,
    r: float,
    sigma: float,
    T: float,
    N: int,
    seed: int | None = None,
) -> np.ndarray:
    """Draw N terminal asset prices S_T under risk-neutral GBM.

    Uses the closed-form solution
        S_T = S0 * exp((r - sigma^2 / 2) * T + sigma * sqrt(T) * Z),  Z ~ N(0, 1)
    so only one normal draw per simulation is needed (the European payoff is
    path-independent).
    """
    if N <= 0:
        raise ValueError("N must be a positive integer")
    if S0 <= 0:
        raise ValueError("S0 must be positive")
    if sigma < 0:
        raise ValueError("sigma must be non-negative")
    if T < 0:
        raise ValueError("T must be non-negative")

    rng = np.random.default_rng(seed)
    Z = rng.standard_normal(N)
    drift = (r - 0.5 * sigma * sigma) * T
    diffusion = sigma * np.sqrt(T) * Z
    return S0 * np.exp(drift + diffusion)
