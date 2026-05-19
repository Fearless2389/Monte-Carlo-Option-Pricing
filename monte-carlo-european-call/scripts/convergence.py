"""Convergence study: MC price vs. Black-Scholes across growing N, plus a parameter sweep.

Produces:
  outputs/convergence.png  — MC price vs. N with the BS reference line and a +/-2 sigma band
  outputs/results.csv      — MC vs. BS across ATM/ITM/OTM x short/long maturity at N=100,000
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.black_scholes import bs_call_price
from src.pricer import price_call

OUTPUTS = Path(__file__).resolve().parent.parent / "outputs"


def convergence_plot(seed: int = 42) -> None:
    S0, K, T, r, sigma = 100.0, 100.0, 1.0, 0.05, 0.2
    bs = bs_call_price(S0=S0, K=K, T=T, r=r, sigma=sigma)

    N_values = [10**2, 10**3, 10**4, 10**5, 10**6]
    prices, std_errors = [], []

    for N in N_values:
        result = price_call(S0=S0, K=K, T=T, r=r, sigma=sigma, N=N, seed=seed)
        prices.append(result["price"])
        std_errors.append(result["std_error"])
        print(
            f"  N={N:>9,}  MC={result['price']:.5f}  SE={result['std_error']:.5f}  "
            f"err={abs(result['price'] - bs):.5f}"
        )

    prices_arr = np.array(prices)
    se_arr = np.array(std_errors)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.fill_between(
        N_values,
        prices_arr - 2 * se_arr,
        prices_arr + 2 * se_arr,
        color="gray",
        alpha=0.25,
        label=r"MC $\pm 2\sigma$ (95% CI)",
    )
    ax.plot(N_values, prices_arr, color="tab:blue", marker="o", linewidth=2, label="Monte Carlo price")
    ax.axhline(bs, color="tab:red", linestyle="--", linewidth=2, label=f"Black-Scholes = {bs:.4f}")
    ax.set_xscale("log")
    ax.set_xlabel("Number of simulations  N  (log scale)")
    ax.set_ylabel("Call option price")
    ax.set_title(
        f"Monte Carlo convergence to Black-Scholes\n"
        f"S0={S0}, K={K}, T={T}, r={r}, σ={sigma}, seed={seed}"
    )
    ax.grid(True, which="both", linestyle=":", alpha=0.5)
    ax.legend(loc="upper right")

    out = OUTPUTS / "convergence.png"
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"  -> wrote {out}")


def parameter_sweep(N: int = 100_000, seed: int = 42) -> None:
    S0, r, sigma = 100.0, 0.05, 0.2
    strikes = [90.0, 100.0, 110.0]
    maturities = [0.25, 1.0]

    rows = []
    for K in strikes:
        for T in maturities:
            mc = price_call(S0=S0, K=K, T=T, r=r, sigma=sigma, N=N, seed=seed)
            bs = bs_call_price(S0=S0, K=K, T=T, r=r, sigma=sigma)
            moneyness = "ITM" if K < S0 else ("ATM" if K == S0 else "OTM")
            rows.append(
                {
                    "S0": S0,
                    "K": K,
                    "T": T,
                    "r": r,
                    "sigma": sigma,
                    "N": N,
                    "moneyness": moneyness,
                    "MC_price": round(mc["price"], 6),
                    "BS_price": round(bs, 6),
                    "abs_error": round(abs(mc["price"] - bs), 6),
                    "pct_error": round(100.0 * abs(mc["price"] - bs) / bs, 4),
                    "std_error": round(mc["std_error"], 6),
                }
            )

    df = pd.DataFrame(rows)
    out = OUTPUTS / "results.csv"
    df.to_csv(out, index=False)
    print()
    print("Parameter sweep results:")
    print(df.to_string(index=False))
    print(f"  -> wrote {out}")


def main() -> None:
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    print("Convergence study (log-spaced N):")
    convergence_plot()
    parameter_sweep()


if __name__ == "__main__":
    main()
