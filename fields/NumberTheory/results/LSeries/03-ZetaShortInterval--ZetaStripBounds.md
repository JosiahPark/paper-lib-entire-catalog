# L Series — ZetaShortInterval – ZetaStripBounds

Area `PaperLib.NumberTheory.LSeries` of DeepMind's PaperLib: 202 modules, 3,886 public theorems, 546 definitions. This file is part 3 of 3 (17 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ZetaShortInterval/AlignedEulerProduct` | 7 | Aligned Finite Euler Products and Dominated Convergence Upper Bound |
| `ZetaShortInterval/BohrOrthogonality` | 23 | Bohr–Fejér Weight and Diophantine Orthogonality on $[U, 2U]$ |
| `ZetaShortInterval/FiniteEulerProd` | 11 | Finite Euler Product Expansion, Sieve Cancellation, and Derivative |
| `ZetaShortInterval/LowerBound` | 1 | Direct Short-Interval $L^1$ Lower Bound for $\∣\zeta(1 + i t)\∣$ |
| `ZetaShortInterval/LowerBoundRecip` | 6 | Reciprocal Short-Interval $L^1$ Lower Bound and Euler-Product Log Average |
| `ZetaShortInterval/MertensCubic` | 16 | Pole Integrability and Cubic-Logarithmic Mertens Estimates |
| `ZetaShortInterval/RoughEulerTail` | 7 | Rough Euler Tail $H^1$ Mean-Square Control on $\mathrm{Re}(s) = 1 + \sigma$ |
| `ZetaShortInterval/SincAbel` | 18 | Sine-Sign Kernel, Abel-Regularized Oscillatory Integral, and Wallis Limit |
| `ZetaShortInterval/SincDirichlet` | 3 | Dirichlet–Wallis–Sinc Integral Identity and Interior Vanishing |
| `ZetaShortInterval/SincMertens` | 6 | Sinc–Mertens Prime-Sum Asymptotics and Prime-Reciprocal Abel Summation |
| `ZetaShortInterval/SincPhaseBound` | 1 | Uniform Bound for the Oscillatory Sinc Phase-Kernel Integral |
| `ZetaShortInterval/SincPhaseSum` | 1 | Oscillatory Sinc-Phase Prime Sum via Abel Summation |
| `ZetaShortInterval/SobolevHatL2` | 8 | Sobolev, Lipschitz, and Triangular-Hat Dirichlet Polynomial Mean-Square Bounds |
| `ZetaShortInterval/UpperBound` | 5 | Matching Short-Interval $L^1$ Upper Bounds and Main Asymptotics |
| `ZetaShortInterval/UpperBoundHelpers` | 14 | Bohr Selection, Rough-Tail $L^2$ Limits, and Finite Euler Product Stability |
| `ZetaShortInterval/ZetaDiffL2` | 4 | Cauchy Derivative and Euler–Maclaurin Vertical-Shift $L^2$ Bounds for $\zeta(s)$ |
| `ZetaStripBounds` | 14 | Bourgain Strip Subconvexity and Odd Quadratic Convexity Bounds |

### Aligned Finite Euler Products and Dominated Convergence Upper Bound

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.AlignedEulerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/AlignedEulerProduct.lean) · 7 public theorems · 2 definitions · 1,389 lines

This module defines the aligned finite Euler products $F_X^+(v)$ and $F_X^-(v)$ used in the upper bound half of Andersson's short-interval $L^1$ asymptotics:

1. Prime-by-prime Taylor log expansion of $F_X^\pm(v)$ against `RiemannZeta.sincPhaseKernel` and the prime-log defects, combined with `RiemannZeta.exists_abs_sum_sincPhaseKernel_sub_integral_le` and `RiemannZeta.exists_abs_tsum_prime_abs_sinc_add_defect_sub_le`.
2. Dominated convergence on $(-1, 1)$ via `RiemannZeta.exists_abs_integral_sincPhaseKernel_le` and `RiemannZeta.tendsto_integral_sincPhaseKernel_zero`, yielding arbitrarily large cutoffs $X$ with $\frac{\delta}{2}\int_{-1}^{1} F_X^\pm(v)\,dv \le \mathcal{M}_\pm\,\delta^2 + C_{\mathrm{up}}\,\delta^4 + \varepsilon$.

**Main declarations**

- `RiemannZeta.alignedPhase`, `RiemannZeta.alignedEulerProd`
- `RiemannZeta.exists_alignedEulerProd_upper_bound`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*; [Montgomery 1977](https://doi.org/10.1007/bf02567383), *Extreme values of the Riemann zeta function*


### Bohr–Fejér Weight and Diophantine Orthogonality on $[U, 2U]$

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.BohrOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/BohrOrthogonality.lean) · 23 public theorems · 4 definitions · 855 lines

This module constructs the nonnegative Fejér–Bohr trigonometric polynomial weight $$W_M(t) = \prod_{p \in S} K_M(t \log p + \theta_p)$$ for a finite set $S$ of primes and unimodular real phases $\alpha_p \in \{-1, 1\}$, and establishes its three asymptotic orthogonality properties on $[U, 2U]$ as $U \to \infty$ via unique prime factorization (linear independence of $\{\log p\}$ over $\mathbb{Z}$):

1. Normalization: $U^{-1} \int_U^{2U} W_M(t)\,dt \to 1$.
2. Prime phase alignment: for every $p \in S$, $U^{-1} \int_U^{2U} W_M(t)\,\|p^{-i t} - \alpha_p\|^2\,dt \to \frac{2}{M + 1}$.
3. Orthogonality against $S$-rough Dirichlet polynomials: for any finite set $N$ of positive integers coprime to every $p \in S$ and complex coefficients $c_n$, $$U^{-1} \int_U^{2U} W_M(t)\,\Big\|\sum_{n \in N} c_n\,n^{-i t}\Big\|^2\,dt \longrightarrow \sum_{n \in N} \|c_n\|^2.$$

**Main declarations**

- `RiemannZeta.fejerKernel`, `RiemannZeta.fejerCoeff`, `RiemannZeta.bohrPhaseAngle`, `RiemannZeta.bohrWeight`
- `RiemannZeta.sum_int_mul_log_add_log_sub_log_eq_zero_iff`
- `RiemannZeta.tendsto_avg_bohrWeight`
- `RiemannZeta.tendsto_avg_bohrWeight_mul_prime_err`
- `RiemannZeta.tendsto_avg_bohrWeight_mul_rough_dirichlet_sq`

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*; [Montgomery 1977](https://doi.org/10.1007/bf02567383), *Extreme values of the Riemann zeta function*


### Finite Euler Product Expansion, Sieve Cancellation, and Derivative

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.FiniteEulerProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/FiniteEulerProd.lean) · 11 public theorems · 1 definitions · 505 lines

This module develops the algebraic and analytic properties of the finite Euler product $$P_S(s) := \prod_{p \in S} (1 - p^{-s})$$ over a finite set of primes $S$, used to isolate $S$-rough Dirichlet tails in Andersson's short-interval $L^1$ asymptotics for $\zeta(1 + i t)$:

1. **Uniform bounds** (`RiemannZeta.norm_eulerProdFin_le`, `RiemannZeta.norm_eulerProdFin_ge`, `RiemannZeta.prod_one_sub_inv_pos`): explicit upper and lower bounds on $\|P_S(s)\|$ for $\mathrm{Re}(s) \ge 1$.
2. **Powerset expansion and sieve convolution** (`RiemannZeta.eulerProdFin_eq_sum_powerset`, `RiemannZeta.sum_mul_eulerProdFin_eq`, `RiemannZeta.eulerProdFin_conv_coeff_props`): expanding $P_S(s) \sum_{n=1}^N n^{-s}$ cancels all multiples of primes $p \in S$ in $(1, N]$, leaving $1$, the exact $S$-rough sum on $(1, N]$, and a boundary band $(N, N D_S]$ with integer coefficients bounded by $2^{|S|}$.
3. **Complex derivative** (`RiemannZeta.hasDerivAt_eulerProdFin`, `RiemannZeta.neg_deriv_sum_mul_eulerProdFin_eq`, `RiemannZeta.norm_deriv_eulerProdFin_le`): exact derivative formula and sieve convolution for $-\frac{d}{ds}\bigl((\sum_{n=1}^N n^{-s}) P_S(s)\bigr)$.

**Public declarations** (extracted from source; the module docstring lists none)

`eulerProdFin`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*; [Molteni 2002](https://doi.org/10.1215/s0012-7094-02-11114-4), *Upper and lower bounds at s=1 for certain Dirichlet series with Euler product*


### Direct Short-Interval $L^1$ Lower Bound for $\|\zeta(1 + i t)\|$

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.LowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/LowerBound.lean) · 1 public theorems · 0 definitions · 1,093 lines

This module proves Andersson's unconditional short-interval $L^1$ lower bound for $\|\zeta(1 + i t)\|$ away from the pole $s = 1$), building on `PaperLib.NumberTheory.LSeries.ZetaShortInterval.LowerBoundRecip`.

**Main declarations**

- `RiemannZeta.exists_short_interval_integral_norm_ge`

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery 1977](https://doi.org/10.1007/bf02567383), *Extreme values of the Riemann zeta function*; [Bondarenko & Seip 2017](https://doi.org/10.1215/00127094-0000005x), *Large greatest common divisor sums and extreme values of the Riemann zeta function*


### Reciprocal Short-Interval $L^1$ Lower Bound and Euler-Product Log Average

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.LowerBoundRecip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/LowerBoundRecip.lean) · 6 public theorems · 0 definitions · 954 lines

This module proves Andersson's unconditional short-interval $L^1$ lower bounds for $\|\zeta(1 + i t)\|$ (when $0 \notin [T, T + \delta]$) and $\|\zeta(1 + i t)\|^{-1}$ (for all $T \in \mathbb{R}$) across $\delta \in (0, 1]$:

- using the Euler product on $\mathrm{Re}(s) = 1 + \sigma$ ($\sigma > 0$), Jensen's inequality for $\exp$, prime-by-prime comparison against `RiemannZeta.exists_abs_tsum_prime_abs_sinc_add_defect_sub_le`, $\zeta(2) = \pi^2 / 6$, and dominated convergence as $\sigma \to 0^+$.

**Main declarations**

- `RiemannZeta.log_norm_riemannZeta_eq_tsum_prime_pow`
- `RiemannZeta.exists_short_interval_integral_inv_norm_ge`

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*; [Montgomery 1977](https://doi.org/10.1007/bf02567383), *Extreme values of the Riemann zeta function*


### Pole Integrability and Cubic-Logarithmic Mertens Estimates

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.MertensCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/MertensCubic.lean) · 16 public theorems · 3 definitions · 779 lines

This module provides the first two building blocks for Andersson's short-interval $L^1$ asymptotics of $\zeta(1 + i t)$ and $\zeta(1 + i t)^{-1}$:

1. **Pole singularity, extended Lebesgue infimum, and reciprocal integrability**:
- when $0 \notin [T, T + \delta]$, $t \mapsto \|\zeta(1 + i t)\|$ is continuous and interval-integrable on $[T, T + \delta]$;
- when $0 \in [T, T + \delta]$ ($\delta > 0$), the simple pole at $s = 1$ forces $\int_{[T, T + \delta]}^{-} \|\zeta(1 + i t)\|\,dt = \infty$, so the $\mathbb{R}_{\ge 0}^\infty$ infimum over all $T \in \mathbb{R}$ projects to the real Bochner infimum over $\{T \in \mathbb{R} : 0 \notin [T, T + \delta]\}$;
- for every $T \in \mathbb{R}$ (even when $0 \in [T, T + \delta]$), $t \mapsto \|\zeta(1 + i t)\|^{-1}$ is interval-integrable on $[T, T + \delta]$ because $\{0\}$ has measure zero and $(s - 1)\zeta(s) \to 1$ implies $\|\zeta(1 + i t)\|^{-1} \to 0$ as $t \to 0$.
2. **Cubic-logarithmic Mertens estimates**:
- combining `Chebyshev.exists_abs_theta_sub_self_le` at $A = 3$ with Abel summation refines Mertens's second and third theorems to $O((\log x)^{-3})$ remainders.

**Main declarations**

- `RiemannZeta.shortIntervalDirectConst`, `RiemannZeta.shortIntervalRecipConst`, `RiemannZeta.shortIntervalDirectConst_pos`, `RiemannZeta.shortIntervalRecipConst_pos`, `RiemannZeta.shortIntervalDirectConst_div_recipConst`
- `RiemannZeta.intervalIntegrable_norm_one_add_mul_I`, `RiemannZeta.setLIntegral_norm_one_add_mul_I_eq_ofReal`, `RiemannZeta.setLIntegral_norm_one_add_mul_I_eq_top`, `RiemannZeta.not_intervalIntegrable_norm_one_add_mul_I_zero`, `RiemannZeta.iInf_setLIntegral_norm_one_add_mul_I_ne_top`, `RiemannZeta.toReal_iInf_setLIntegral_norm_one_add_mul_I`, `RiemannZeta.toReal_iInf_setLIntegral_norm_one_add_mul_I_eq_iInf_subtype`, `RiemannZeta.intervalIntegrable_inv_norm_one_add_mul_I`, `RiemannZeta.integral_inv_norm_one_add_mul_I_pos`
- `EulerProduct.exists_abs_mertensSecondSum_sub_log_log_sub_le_cube`, `EulerProduct.exists_abs_log_prod_prime_one_sub_one_div_add_le_cube`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Rough Euler Tail $H^1$ Mean-Square Control on $\mathrm{Re}(s) = 1 + \sigma$

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.RoughEulerTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/RoughEulerTail.lean) · 7 public theorems · 6 definitions · 1,340 lines

This module establishes the $H^1([U - 1, 2 U + 1])$ mean-square tail control for $$g_{S, \sigma}(t) := \zeta(1 + \sigma + i t) P_S(1 + \sigma + i t) - 1,$$ relative to the $\sigma$-independent $S$-rough prefix $$G_{S, Y}(t) := \sum_{1 &lt; m \le Y,\; S\text{-rough}} m^{-1 - i t}$$ and its derivative $G'_{S, Y}(t)$, used in the upper-bound half of Andersson's short-interval $L^1$ asymptotics.

**Main declarations**

- `RiemannZeta.roughFinset`, `RiemannZeta.roughPrefix`, `RiemannZeta.roughPrefixDeriv`: the $\sigma$-independent $S$-rough Dirichlet polynomial prefix and its $t$-derivative.
- `RiemannZeta.exists_roughEulerTail_L2_bound`: for any finite prime set $S$ and $Y \ge 2$, produces a constant $C_1(S, Y) > 0$ (independent of $\sigma$ and $U$) bounding the mean squares of $g_{S, \sigma} - G_{S, Y}$ and $g'_{S, \sigma} - G'_{S, Y}$ on $[U - 1, 2 U + 1]$.

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Sine-Sign Kernel, Abel-Regularized Oscillatory Integral, and Wallis Limit

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.SincAbel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/SincAbel.lean) · 18 public theorems · 3 definitions · 985 lines

Flags: 1 formalization caveat

This module supplies the foundational sine-sign definitions, the Abel-regularized oscillatory integral $H_{w, \varepsilon} = \int_0^\infty e^{-\varepsilon y}\mathrm{sgn}_{\sin}(y) \frac{\cos(w y) - 1}{y}\,dy$, and the Wallis alternating-harmonic limit $\lim_{Y \to \infty} \int_1^Y \mathrm{sgn}_{\sin}(y)\,\frac{dy}{y} = \log 2$ supporting `PaperLib.NumberTheory.LSeries.ZetaShortInterval.SincDirichlet`.

**Main declarations**

- `RiemannZeta.sinSign`, `RiemannZeta.sincPhaseKernel`
- `RiemannZeta.abelSincIntegral`, `RiemannZeta.tendsto_abelSincIntegral_zero`, `RiemannZeta.tendsto_abelSincIntegral_one`
- `RiemannZeta.tendsto_integral_sinSign_div_self`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Dirichlet–Wallis–Sinc Integral Identity and Interior Vanishing

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.SincDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/SincDirichlet.lean) · 3 public theorems · 0 definitions · 1,181 lines

This module proves the Dirichlet–Wallis–sinc integral identity and interior vanishing of the oscillatory phase-kernel integral:

1. $\int_0^1 \frac{1 - (\sin y) / y}{y}\,dy - \int_1^\infty \frac{|\sin y|}{y^2}\,dy = -\log 2$;
2. $\lim_{Y \to \infty} \int_0^Y \varphi_v(y)\,\frac{dy}{y} = 0$ for every $v \in (-1, 1)$.

**Main declarations**

- `RiemannZeta.integral_sinSign_mul_ibp`
- `RiemannZeta.integral_one_sub_sinc_sub_integral_abs_sin_div_sq`
- `RiemannZeta.tendsto_integral_sincPhaseKernel_zero`

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Sinc–Mertens Prime-Sum Asymptotics and Prime-Reciprocal Abel Summation

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.SincMertens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/SincMertens.lean) · 6 public theorems · 0 definitions · 1,147 lines

This module establishes the reusable prime-reciprocal Abel summation formula against the cubic-logarithmic Mertens error (`EulerProduct.exists_abs_mertensSecondSum_sub_log_log_sub_le_cube`) and proves the Sinc–Mertens prime-sum asymptotic: $$\sum_{p} \frac{|\sin(a \log p)|}{p \, a \log p} + \sum_{p} d_p = \gamma - \log\frac{a}{2} + O(a^2) \qquad (0 &lt; a \le 1 / 2).$$

**Main declarations**

- `RiemannZeta.prime_sum_Ioc_abel`, `RiemannZeta.prime_sum_Ioc_abel_err`
- `RiemannZeta.integral_comp_mul_log_div`
- `RiemannZeta.summable_prime_one_div_mul_log`, `RiemannZeta.summable_prime_abs_sinc`
- `RiemannZeta.exists_abs_tsum_prime_abs_sinc_add_defect_sub_le`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Uniform Bound for the Oscillatory Sinc Phase-Kernel Integral

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.SincPhaseBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/SincPhaseBound.lean) · 1 public theorems · 0 definitions · 955 lines

This module proves uniform boundedness of $\int_0^Y \varphi_v(y)\,\frac{dy}{y}$ over all $(v, Y) \in [-1, 1] \times (0, \infty)$, decomposing $\mathrm{sgn}_{\sin}(y) = \frac{4}{\pi}\sin y + r(y)$ so that the first Fourier harmonic reduces to the bounded sine integral while the remainder has a uniformly bounded antiderivative across $v \in [-1, 1]$.

**Main declarations**

- `RiemannZeta.exists_abs_integral_sincPhaseKernel_le`

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Oscillatory Sinc-Phase Prime Sum via Abel Summation

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.SincPhaseSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/SincPhaseSum.lean) · 1 public theorems · 0 definitions · 1,052 lines

This module proves the uniform $O(a^2)$ Abel-summation comparison between the prime sum $D_{a, X}(v) = \sum_{p \le X} \varphi_v(a \log p) / p$ and the continuous oscillatory integral $\int_{a \log 2}^{a \log X} \varphi_v(y)\,dy/y$ uniformly over $(v, X) \in [-1, 1] \times [e^{1/a}, \infty)$.

**Main declarations**

- `RiemannZeta.exists_abs_sum_sincPhaseKernel_sub_integral_le`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*


### Sobolev, Lipschitz, and Triangular-Hat Dirichlet Polynomial Mean-Square Bounds

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.SobolevHatL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/SobolevHatL2.lean) · 8 public theorems · 0 definitions · 1,164 lines

This module establishes the analytic $L^2$-to-$L^\infty$ and triangular-hat Dirichlet mean-square inequalities used in the upper-bound half of Andersson's short-interval $L^1$ asymptotics on $\mathrm{Re}(s) = 1$:

1. **One-dimensional Sobolev inequality on $[-a, a]$** (`RiemannZeta.norm_le_sobolev_Icc`): for $f \in C^1([-a, a], \mathbb{C})$, $$\|f(u)\| \le (2 a)^{-1/2} \Bigl(\int_{-a}^a \|f\|^2\Bigr)^{1/2} + (2 a)^{1/2} \Bigl(\int_{-a}^a \|f'\|^2\Bigr)^{1/2}.$$
2. **Lipschitz $L^2$-to-$L^\infty$ interpolation on $[-a, a]$** (`RiemannZeta.norm_le_of_lipschitz_integral_sq`): if $\|f(u) - f(v)\| \le L |u - v|$ on $[-a, a]$, then $$\|f(u)\| \le \max\!\Bigl(2 a^{-1/2} I^{1/2},\; 2 L^{1/3} I^{1/3}\Bigr), \qquad I := \int_{-a}^a \|f(t)\|^2\,dt.$$
3. **Triangular-hat mean-square inequality for Dirichlet polynomials** (`RiemannZeta.avg_integral_dirichlet_poly_sq_le` and `RiemannZeta.avg_integral_dirichlet_poly_sq_le_of_bound`): for $U \ge 2$ and $\|a_n\| \le B / n$ ($1 \le n \le N$), $$U^{-1} \int_{U - 1}^{2 U + 1} \Bigl\|\sum_{n = 1}^N a_n n^{-i t}\Bigr\|^2 dt \le 4 \sum_{n = 1}^N \|a_n\|^2 + \frac{200 B^2 (1 + \log N)^2}{U}.$$

**Public declarations** (extracted from source; the module docstring lists none)

`sq_integral_le_sub_mul_integral_sq`, `norm_le_sobolev_Icc`, `norm_le_of_lipschitz_integral_sq`, `norm_integral_hat_mul_exp_le`, `avg_integral_dirichlet_poly_sq_le`, `avg_integral_dirichlet_poly_sq_le_of_bound`

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*


### Matching Short-Interval $L^1$ Upper Bounds and Main Asymptotics

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.UpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/UpperBound.lean) · 5 public theorems · 0 definitions · 1,143 lines

This module completes the proof of Andersson's unconditional short-interval $L^1$ asymptotics for $\zeta(1 + i t)$ and $\zeta(1 + i t)^{-1}$, combining the lower bounds from `LowerBound` and `LowerBoundRecip` with the matching upper bounds obtained via Bohr–Fejér phase alignment (`BohrOrthogonality`, `AlignedEulerProduct`), rough Euler tail $H^1$ mean-square bounds (`RoughEulerTail`), Sobolev/Lipschitz interpolation (`SobolevHatL2`), and vertical-shift $L^2$ bounds (`ZetaDiffL2`).

**Main declarations**

- `RiemannZeta.exists_short_interval_integral_upper_bound`
- `RiemannZeta.exists_abs_sInf_integral_norm_one_add_mul_I_sub_le`
- `RiemannZeta.exists_abs_iInf_subtype_integral_norm_one_add_mul_I_sub_le`
- `RiemannZeta.exists_abs_toReal_iInf_setLIntegral_norm_one_add_mul_I_sub_le`
- `RiemannZeta.exists_abs_iInf_integral_inv_norm_one_add_mul_I_sub_le`

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery 1977](https://doi.org/10.1007/bf02567383), *Extreme values of the Riemann zeta function*; [Bondarenko & Seip 2017](https://doi.org/10.1215/00127094-0000005x), *Large greatest common divisor sums and extreme values of the Riemann zeta function*


### Bohr Selection, Rough-Tail $L^2$ Limits, and Finite Euler Product Stability

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.UpperBoundHelpers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/UpperBoundHelpers.lean) · 14 public theorems · 0 definitions · 1,041 lines

This module provides the auxiliary analytic estimates feeding into the short-interval $L^1$ upper bound (`PaperLib.NumberTheory.LSeries.ZetaShortInterval.UpperBound`):

1. **Weighted Markov / pigeonhole selection** (`RiemannZeta.exists_point_of_weighted_averages_le`): simultaneously bounding four nonnegative continuous observables on $[U, 2U]$ under a nonnegative weight with average $\ge 1/2$.
2. **Shifted $L^2([-a, a])$ Bohr limits** (`RiemannZeta.tendsto_avg_bohrWeight_mul_integral_roughPrefix_sq`, `RiemannZeta.tendsto_avg_bohrWeight_mul_integral_roughPrefixDeriv_sq`): Fubini plus dominated convergence applied to `RiemannZeta.tendsto_avg_bohrWeight_mul_rough_dirichlet_sq`.
3. **Finite Euler product phase-and-shift stability** (`RiemannZeta.abs_eulerProdFin_pow_sub_alignedEulerProd_le`): uniform comparison of $\|P_S(1 + \sigma + i(T_0 + u))\|^{\mp 1}$ against `RiemannZeta.alignedEulerProd`.
4. **Uniform $S$-rough tail bounds and logarithm growth** (`RiemannZeta.roughFinset_primesLE_sums_le`, `RiemannZeta.one_add_log_pow_six_le`).

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Bohr & Jessen 1932](https://doi.org/10.1007/bf02547773), *Über die Werteverteilung der Riemannschen Zetafunktion*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Cauchy Derivative and Euler–Maclaurin Vertical-Shift $L^2$ Bounds for $\zeta(s)$

`PaperLib.NumberTheory.LSeries.ZetaShortInterval.ZetaDiffL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaShortInterval/ZetaDiffL2.lean) · 4 public theorems · 0 definitions · 609 lines

This module combines `RiemannZeta.norm_riemannZeta_sub_sum_le` with Cauchy's derivative estimate and the triangular-hat Dirichlet mean-square bound from `SobolevHatL2` to obtain:

1. **Cauchy derivative bound for Euler–Maclaurin remainder and $\zeta'(s)$** (`RiemannZeta.norm_deriv_riemannZeta_sub_sum_le` and `RiemannZeta.norm_deriv_riemannZeta_le_of_re_ge_one`): for $N \ge 3$, $t \ge 4$, and $\tau \in [0, 1]$, $$\|\zeta'(1 + \tau + i t) + \sum_{n = 1}^N (\log n) n^{-(1 + \tau + i t)}\| \le (2 \log N) \Bigl(\frac{4}{t} + \frac{8 (t + 3)}{N}\Bigr),$$ and $\|\zeta'(1 + \tau + i t)\| \le 100 (\log t)^2$.
2. **Euler–Maclaurin vertical-shift $L^2$ average bound** (`RiemannZeta.avg_integral_zeta_shift_diff_sq_le`): for $\sigma \in (0, 1 / 2]$ and $U \ge 4$, $$U^{-1} \int_{U - 1}^{2 U + 1} \|\zeta(1 + i t) - \zeta(1 + \sigma + i t)\|^2\,dt \le 384 \sigma^2 + \frac{6000 (1 + \log U)^2}{U}.$$

**Public declarations** (extracted from source; the module docstring lists none)

`norm_deriv_riemannZeta_sub_sum_le`, `norm_deriv_riemannZeta_le_of_re_ge_one`, `avg_integral_zeta_shift_diff_sq_le`

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Bourgain Strip Subconvexity and Odd Quadratic Convexity Bounds

`PaperLib.NumberTheory.LSeries.ZetaStripBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LSeries/ZetaStripBounds.lean) · 14 public theorems · 2 definitions · 907 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

This module develops vertical-strip growth bounds for the Riemann zeta function `riemannZeta` and for odd quadratic Dirichlet $L$-functions attached to negative fundamental discriminants, proved under standard Lean axioms together with Bourgain's critical-line subconvexity pillar `PaperLib.RiemannZeta.bourgain_criticalLine_subconvexity`:

1. **Pole-canceled zeta auxiliary (`PaperLib.RiemannZeta.poleCanceledZeta`)**: analytic on `Re z > -3 / 2`, bounded polynomially on `-1 / 2 ≤ Re z ≤ 7 / 2` (`PaperLib.RiemannZeta.exists_norm_poleCanceledZeta_le_on_strip`), and satisfying `‖poleCanceledZeta z‖ ≤ ‖ζ z‖` and `‖ζ z‖ ≤ 6 * ‖poleCanceledZeta z‖` away from `z = 1`.
2. **Bourgain's critical-line subconvexity pillar and strip interpolation** (`PaperLib.RiemannZeta.bourgain_criticalLine_subconvexity`, `PaperLib.RiemannZeta.bourgain_strip_subconvexity`): states Bourgain's decoupling subconvexity bound `‖ζ(1/2 + i t)‖ ≤ C * (1 + |t|) ^ (13/84 + ε)` as a canonical `megatheorem` and derives the interpolated critical-strip bound `‖ζ(σ + i t)‖ ≤ C * (1 + |t|) ^ (max ((13/42) * (1 - σ)) 0 + ε)` (`1/2 ≤ σ ≤ 1 + ε`, `1 ≤ |t|`) via the Phragmén–Lindelöf maximum principle, complemented under standard Lean axioms by the right-half-plane base case `PaperLib.RiemannZeta.norm_riemannZeta_add_mul_I_le_two_of_two_le` and the polar sharpness refutation `PaperLib.RiemannZeta.not_exists_uniform_strip_bound_without_im_gap`.
3. **Critical-strip convexity for odd negative fundamental discriminants** (`PaperLib.DirichletCharacter.exists_norm_LFunction_strip_le_of_neg_fundamentalDiscr`, `PaperLib.DirichletCharacter.pos_re_LFunction_one_of_neg_fundamentalDiscr`, `PaperLib.DirichletCharacter.nonneg_LFunction_one_of_neg_fundamentalDiscr`, `PaperLib.DirichletCharacter.im_LFunction_one_of_neg_fundamentalDiscr`): proved under standard Lean axioms using the odd functional equation `DirichletCharacter.LFunction_one_sub_eq_of_odd`, Stirling bounds, and Phragmén–Lindelöf interpolation.

**Megatheorems (literature results taken as axioms)**

- `bourgain_criticalLine_subconvexity` — Bourgain's decoupling subconvexity bound [Bourgain 2016]

**Main definitions**

- `PaperLib.RiemannZeta.poleCanceledZeta`
- `PaperLib.RiemannZeta.BourgainCriticalLineSubconvexity`

**Main results**

- `PaperLib.RiemannZeta.differentiableOn_poleCanceledZeta`, `PaperLib.RiemannZeta.continuous_poleCanceledZeta_line`, `PaperLib.RiemannZeta.norm_poleCanceledZeta_le_norm_riemannZeta`, `PaperLib.RiemannZeta.norm_riemannZeta_le_six_mul_norm_poleCanceledZeta`, `PaperLib.RiemannZeta.exists_norm_poleCanceledZeta_le_on_strip`
- `PaperLib.RiemannZeta.bourgain_criticalLine_subconvexity` (`megatheorem`), `PaperLib.RiemannZeta.bourgain_strip_subconvexity` (`@[megatheorem_corollary]`)
- `PaperLib.RiemannZeta.norm_riemannZeta_add_mul_I_le_two_of_two_le`, `PaperLib.RiemannZeta.not_exists_uniform_strip_bound_without_im_gap`
- `PaperLib.DirichletCharacter.odd_fundamentalDiscriminantChar_complex`, `PaperLib.DirichletCharacter.im_LFunction_one_of_neg_fundamentalDiscr`, `PaperLib.DirichletCharacter.pos_re_LFunction_one_of_neg_fundamentalDiscr`, `PaperLib.DirichletCharacter.nonneg_LFunction_one_of_neg_fundamentalDiscr`, `PaperLib.DirichletCharacter.exists_norm_LFunction_half_add_mul_I_le_of_odd`, `PaperLib.DirichletCharacter.exists_norm_LFunction_strip_le_of_neg_fundamentalDiscr`

**Sources**: [Bourgain 2016](https://doi.org/10.1090/jams/860), *Decoupling, exponential sums and the Riemann zeta function*; [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


