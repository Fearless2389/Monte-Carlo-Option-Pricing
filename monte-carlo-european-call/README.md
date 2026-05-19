# Monte Carlo European Call Option Pricer

A computational finance project that prices a European call option by Monte
Carlo simulation of risk-neutral Geometric Brownian Motion and compares the
result against the closed-form Black-Scholes price.

The full writeup — Strategy, Logic Flowchart, and Structured Pseudocode — is
in [`report.md`](report.md).

## Project layout

```
monte-carlo-european-call/
├── src/
│   ├── simulator.py        # GBM terminal-price generator
│   ├── pricer.py           # Monte Carlo call pricer
│   └── black_scholes.py    # Closed-form BS reference
├── scripts/
│   ├── run.py              # CLI: price one option
│   ├── convergence.py      # Convergence study + parameter sweep
│   ├── distribution.py     # Terminal-price histogram
│   └── flowchart.py        # Renders outputs/flowchart.png
├── outputs/                # Generated CSV + PNG artefacts
├── report.md
├── README.md
└── requirements.txt
```

## Setup

```
pip install -r requirements.txt
```

Requires Python 3.10+ (uses `int | None` PEP-604 unions). Dependencies: numpy,
matplotlib, scipy, pandas.

## Running

All commands are run from the project root.

### Price a single option

```
python -m scripts.run --S0 100 --K 100 --T 1 --r 0.05 --sigma 0.2 --N 100000 --seed 42
```

Expected output (seed=42):

```
  MC price        : 10.420541
  MC std. error   : 0.046770
  MC 95% CI       : (10.328872, 10.512210)
  Black-Scholes   : 10.450584
  Absolute error  : 0.030042
  Percent error   : 0.2875%
  Runtime         : ~4 ms
```

### Convergence study + parameter sweep

```
python -m scripts.convergence
```

Produces:

- `outputs/convergence.png` — MC price vs. N with the Black-Scholes reference
  and a ±2σ confidence band.
- `outputs/results.csv` — MC vs. BS at $N = 10^5$ across ITM / ATM / OTM
  strikes and short / long maturities.

### Terminal-price distribution

```
python -m scripts.distribution
```

Produces `outputs/distribution.png`: the log-normal histogram of $S_T$ with
the strike marked and the in-the-money region shaded.

### Logic flowchart

```
python -m scripts.flowchart
```

Produces `outputs/flowchart.png`. The `report.md` writeup also contains a
Mermaid source block that renders in GitHub / VS Code.

## Verification

The implementation passes the following sanity checks (see end of
`report.md` for the numerical evidence):

1. At $S_0 = K = 100,\ T = 1,\ r = 0.05,\ \sigma = 0.2,\ N = 10^5$, MC agrees
   with Black-Scholes to within ±0.05.
2. As $\sigma \to 0$, MC price collapses to the discounted intrinsic forward
   $\max(S_0 e^{rT} - K, 0)\,e^{-rT}$.
3. Standard error shrinks as $O(1/\sqrt{N})$ — $\mathrm{SE}\,\sqrt{N}$ is
   constant across $N$ to within Monte Carlo noise.
4. Same seed → identical output.
5. All six parameter combinations in `outputs/results.csv` show
   $\lvert\mathrm{MC} - \mathrm{BS}\rvert < 0.05$ at $N = 10^5$.
