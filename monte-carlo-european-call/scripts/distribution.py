"""Terminal price distribution histogram (log-normal under GBM)."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from src.simulator import simulate_terminal_prices

OUTPUTS = Path(__file__).resolve().parent.parent / "outputs"


def main() -> None:
    S0, K, T, r, sigma, N = 100.0, 100.0, 1.0, 0.05, 0.2, 100_000
    seed = 42

    S_T = simulate_terminal_prices(S0=S0, r=r, sigma=sigma, T=T, N=N, seed=seed)
    itm_fraction = float(np.mean(S_T > K))

    fig, ax = plt.subplots(figsize=(9, 5.5))

    counts, bins, _ = ax.hist(
        S_T, bins=80, color="tab:blue", alpha=0.55, edgecolor="white", label=f"Terminal prices  S_T  (N={N:,})"
    )

    # Shade the in-the-money region (S_T > K).
    itm_mask = bins[:-1] >= K
    if itm_mask.any():
        ax.bar(
            bins[:-1][itm_mask],
            counts[itm_mask],
            width=np.diff(bins)[itm_mask],
            color="tab:green",
            alpha=0.55,
            align="edge",
            edgecolor="white",
            label=f"In-the-money paths ({100 * itm_fraction:.1f}%)",
        )

    ax.axvline(K, color="tab:red", linestyle="--", linewidth=2, label=f"Strike K = {K}")
    ax.axvline(S0, color="black", linestyle=":", linewidth=1.5, label=f"Spot S0 = {S0}")

    ax.set_xlabel("Terminal price  S_T")
    ax.set_ylabel("Frequency")
    ax.set_title(
        f"Distribution of terminal prices under risk-neutral GBM\n"
        f"S0={S0}, K={K}, T={T}, r={r}, σ={sigma}"
    )
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="upper right")

    OUTPUTS.mkdir(parents=True, exist_ok=True)
    out = OUTPUTS / "distribution.png"
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"  -> wrote {out}")
    print(f"  ITM fraction (S_T > K): {100 * itm_fraction:.2f}%")


if __name__ == "__main__":
    main()
