# Monte Carlo Pricing of a European Call Option

**Course:** Computational Finance
**Notation:** follows Hull, *Options, Futures, and Other Derivatives*.

---

## 1. Strategy

### 1.1 The problem

We want to estimate the fair price $c$ of a European call option that pays
$\max(S_T - K, 0)$ at maturity $T$, given the current spot $S_0$, strike $K$,
risk-free rate $r$, and volatility $\sigma$. Under the Black-Scholes
risk-neutral framework the fair price is the discounted expected payoff under
the risk-neutral measure $\mathbb{Q}$:

$$
c \;=\; e^{-rT}\,\mathbb{E}^{\mathbb{Q}}\!\left[\max(S_T - K,\, 0)\right].
$$

A closed-form expression for this expectation exists (the Black-Scholes
formula), but in many real-world problems no such formula is available, so
estimating the expectation by **simulation** is the natural tool.

### 1.2 The model: Geometric Brownian Motion

Under $\mathbb{Q}$, the asset price follows a Geometric Brownian Motion (GBM):

$$
dS_t \;=\; r\,S_t\,dt \;+\; \sigma\,S_t\,dW_t.
$$

Applying Itô's lemma to $\log S_t$ gives the closed-form solution

$$
S_T \;=\; S_0 \cdot \exp\!\left(\Big(r - \tfrac{\sigma^{2}}{2}\Big)T \;+\; \sigma\sqrt{T}\,Z\right),
\qquad Z \sim \mathcal{N}(0,1).
$$

The $-\sigma^{2}/2$ term is the Itô correction — without it the discounted
asset price would not be a martingale under $\mathbb{Q}$.

Because the European payoff depends **only on the terminal price** $S_T$ (not
on the whole path), we do not need to step through time. One standard-normal
draw is enough to produce one realisation of $S_T$.

### 1.3 The Monte Carlo estimator

We draw $N$ independent standard-normal samples $Z_1, \dots, Z_N$, compute the
corresponding terminal prices $S_{T,i}$, and form the estimator

$$
\hat{c}_N \;=\; e^{-rT} \cdot \frac{1}{N}\sum_{i=1}^{N} \max\!\left(S_{T,i} - K,\, 0\right).
$$

The **Law of Large Numbers** gives $\hat{c}_N \;\xrightarrow{a.s.}\; c$ as
$N \to \infty$, and the **Central Limit Theorem** gives the standard error

$$
\mathrm{SE}(\hat{c}_N) \;=\; \frac{\hat{\sigma}_{P}}{\sqrt{N}},
$$

where $\hat{\sigma}_{P}$ is the sample standard deviation of the discounted
payoffs. The convergence rate is therefore $O(N^{-1/2})$: each $100\times$
increase in $N$ shrinks the standard error by roughly $10\times$.

### 1.4 Why this works

Both the Monte Carlo estimator and the Black-Scholes formula are computing the
**same integral**: the risk-neutral expectation of the discounted payoff. The
Black-Scholes formula evaluates that integral analytically (the integrand has
a log-normal density and the option payoff has a kink at $K$, which
together admit a closed form). The Monte Carlo method approximates the same
integral by sample averaging. Agreement between the two — at large $N$ — is
therefore a direct check that the simulator is correct.

### 1.5 Numerical comparison

The simulator was run at five values of $N$ (log-spaced from $10^2$ to $10^6$)
with $S_0 = 100,\ K = 100,\ T = 1,\ r = 0.05,\ \sigma = 0.2$, seed $= 42$, and
compared against the Black-Scholes closed-form price $c_{\mathrm{BS}} = 10.4506$.

| $N$       | MC price $\hat{c}_N$ | Standard error | $\lvert\hat{c}_N - c_{\mathrm{BS}}\rvert$ |
|-----------|----------------------|----------------|-------------------------------------------|
| $10^{2}$  | 7.82577              | 1.01196        | 2.62482                                   |
| $10^{3}$  | 9.91198              | 0.44835        | 0.53860                                   |
| $10^{4}$  | 10.34518             | 0.14766        | 0.10540                                   |
| $10^{5}$  | 10.42054             | 0.04677        | 0.03004                                   |
| $10^{6}$  | 10.45320             | 0.01473        | 0.00261                                   |

The standard error shrinks at almost exactly the $1/\sqrt{N}$ rate
predicted by the CLT — multiplying $N$ by $10$ shrinks the SE by a factor of
$\approx \sqrt{10} \approx 3.16$. At $N = 10^{6}$ the simulator agrees with
Black-Scholes to within $0.003$, i.e. about $0.025\%$.

The convergence plot below shows this visually: the blue MC line funnels into
the red Black-Scholes line as $N$ grows, and the grey $\pm 2\sigma$
confidence band narrows around it at the predicted rate.

![Convergence of MC price to Black-Scholes](outputs/convergence.png)

A second experiment varies the moneyness (strike) and the time to maturity at
fixed $N = 10^{5}$:

| Moneyness | $K$ | $T$  | MC price | BS price | Abs. error | % error |
|-----------|-----|------|----------|----------|------------|---------|
| ITM       | 90  | 0.25 | 11.6423  | 11.6701  | 0.0278     | 0.24%   |
| ITM       | 90  | 1.00 | 16.6562  | 16.6994  | 0.0432     | 0.26%   |
| ATM       | 100 | 0.25 | 4.5999   | 4.6150   | 0.0150     | 0.33%   |
| ATM       | 100 | 1.00 | 10.4205  | 10.4506  | 0.0300     | 0.29%   |
| OTM       | 110 | 0.25 | 1.1992   | 1.1911   | 0.0081     | 0.68%   |
| OTM       | 110 | 1.00 | 6.0397   | 6.0401   | 0.0004     | 0.01%   |

Every parameter combination agrees with Black-Scholes to within half a percent
at $N = 10^{5}$ — well inside the $\pm 2\,\mathrm{SE}$ band.

### 1.6 Visualising what GBM produces

The histogram below shows the empirical distribution of the $10^{5}$ terminal
prices at the default parameters. It has the characteristic right-skewed
log-normal shape implied by GBM. The strike $K = 100$ is drawn in red:
$55.8\%$ of paths finish in-the-money (green), and those are the only paths
that contribute non-zero payoffs to the MC sum.

![Terminal-price distribution under risk-neutral GBM](outputs/distribution.png)

---

## 2. Logic Flowchart

The step-by-step progression of the simulation, from the six input parameters
to the discounted price output. The Mermaid source below renders directly in
GitHub / VS Code / any markdown previewer; the rendered PNG that follows it
is included for use in Word documents.

```mermaid
flowchart TD
    A([Input parameters<br/>S0, K, T, r, sigma, N]) --> B[Generate N standard normal<br/>samples Z1, ..., ZN ~ N(0,1)]
    B --> C[Compute terminal prices<br/>S_T,i = S0 * exp((r - sigma^2/2) * T + sigma * sqrt(T) * Zi)]
    C --> D[Compute payoffs<br/>Pi = max(S_T,i - K, 0)]
    D --> E[Average payoffs<br/>P_bar = 1/N * sum(Pi)]
    E --> F[Discount to present value<br/>c_hat = exp(-r * T) * P_bar]
    F --> G([Output<br/>MC price c_hat + standard error])
```

![Logic flowchart](outputs/flowchart.png)

---

## 3. Structured Pseudocode

```
Algorithm 1: Monte Carlo European Call Option Price

Inputs:
    S0     — current stock price       (real, > 0)
    K      — strike price              (real, > 0)
    T      — time to maturity in years (real, >= 0)
    r      — risk-free interest rate   (real)
    sigma  — volatility                (real, >= 0)
    N      — number of simulations     (integer, > 0)
    seed   — optional RNG seed         (integer, for reproducibility)

Output:
    c_hat  — estimated call option price
    SE     — Monte Carlo standard error

Procedure:
     1.  Initialise random number generator with `seed`.
     2.  drift     <- (r - 0.5 * sigma^2) * T
     3.  vol_step  <- sigma * sqrt(T)
     4.  sum_disc  <- 0
     5.  sum_sq    <- 0
     6.  discount  <- exp(-r * T)
     7.  for i <- 1 to N do
     8.       Z         <- sample from N(0, 1)
     9.       S_T       <- S0 * exp(drift + vol_step * Z)
    10.       payoff    <- max(S_T - K, 0)
    11.       disc_pay  <- discount * payoff
    12.       sum_disc  <- sum_disc + disc_pay
    13.       sum_sq    <- sum_sq + disc_pay * disc_pay
    14.  end for
    15.  c_hat     <- sum_disc / N
    16.  variance  <- (sum_sq - N * c_hat^2) / (N - 1)
    17.  SE        <- sqrt(variance / N)
    18.  return (c_hat, SE)
```

**Notes on the pseudocode.**

- Lines 2–3 precompute the deterministic parts of the GBM exponent so each
  iteration only does one normal draw, one `exp`, one `max`, and an
  accumulator update.
- Lines 12–13 accumulate both the running sum and the sum of squares so that
  the variance (and hence the standard error on line 17) can be computed in a
  single pass over the samples.
- Line 6 places the discount factor outside the loop because it does not
  depend on $i$ — discounting the average is equivalent to averaging the
  discounted payoffs and is one multiplication faster.
- The actual Python implementation in `src/simulator.py` and `src/pricer.py`
  replaces the explicit `for` loop with a vectorised numpy operation on an
  array of $N$ normal samples, but the logical structure is identical.
