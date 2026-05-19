"""CLI: price a single European call option via Monte Carlo and compare to Black-Scholes.

Example:
    python -m scripts.run --S0 100 --K 100 --T 1 --r 0.05 --sigma 0.2 --N 100000 --seed 42
"""

from __future__ import annotations

import argparse

from src.black_scholes import bs_call_price
from src.pricer import price_call


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Monte Carlo European call option pricer (vs. Black-Scholes)"
    )
    parser.add_argument("--S0", type=float, default=100.0, help="Current stock price")
    parser.add_argument("--K", type=float, default=100.0, help="Strike price")
    parser.add_argument("--T", type=float, default=1.0, help="Time to maturity in years")
    parser.add_argument("--r", type=float, default=0.05, help="Risk-free interest rate")
    parser.add_argument("--sigma", type=float, default=0.2, help="Volatility (std. dev.)")
    parser.add_argument("--N", type=int, default=100_000, help="Number of simulations")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (for reproducibility)")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    mc = price_call(
        S0=args.S0, K=args.K, T=args.T, r=args.r, sigma=args.sigma, N=args.N, seed=args.seed
    )
    bs = bs_call_price(S0=args.S0, K=args.K, T=args.T, r=args.r, sigma=args.sigma)

    abs_err = abs(mc["price"] - bs)
    pct_err = 100.0 * abs_err / bs if bs > 0 else float("nan")

    print()
    print("Monte Carlo European Call Option Pricer")
    print("=" * 56)
    print(f"  Inputs:    S0={args.S0}  K={args.K}  T={args.T}  r={args.r}  sigma={args.sigma}")
    print(f"             N={args.N:,}  seed={args.seed}")
    print("-" * 56)
    print(f"  MC price        : {mc['price']:.6f}")
    print(f"  MC std. error   : {mc['std_error']:.6f}")
    print(f"  MC 95% CI       : ({mc['ci_95'][0]:.6f}, {mc['ci_95'][1]:.6f})")
    print(f"  Black-Scholes   : {bs:.6f}")
    print(f"  Absolute error  : {abs_err:.6f}")
    print(f"  Percent error   : {pct_err:.4f}%")
    print(f"  Runtime         : {mc['runtime_ms']:.2f} ms")
    print("=" * 56)


if __name__ == "__main__":
    main()
