# Harmonic

Area `PaperLib.NumberTheory.Harmonic` of DeepMind's PaperLib: 22 modules, 785 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AuYeung` | 23 | General Linear Euler Sums, Au-Yeung's Quadratic Series, and Consecutive Harmonic Products |
| `BernoulliAsymptotics` | 37 | All-Orders Harmonic Euler–Maclaurin Bernoulli Asymptotics |
| `ComplexHarmonic` | 50 | Complex Harmonic Numbers and Half-Integer Odd-Harmonic Evaluations |
| `Defs` | 55 | Generalized Harmonic Numbers, Power-Sum Partitions, and Faulhaber Polynomials |
| `EulerConstant` | 29 | Generalized Euler–Mascheroni Constants |
| `EulerMaclaurinBound` | 5 | Euler–Maclaurin Logarithmic Bounds for Harmonic Numbers |
| `EulerSum` | 20 | Odd-Weight Zeta Evaluations of Classical Linear Euler Sums |
| `GapWeightedSum` | 18 | Harmonic-Gap Weighted Sums and the Logarithmic Lower-Bound Conjecture |
| `GeneralizedGamma` | 15 | Generalized Gamma Functions and Gauss-Type Product Limit Formula |
| `HurwitzDoubleSum` | 13 | Two-Variable Hurwitz–Euler Double Series and Partial Fractions |
| `LinearEulerSum` | 43 | Linear Euler Sums, Depth-Two Multiple Zeta Bridges, and Dyadic Parity |
| `LogarithmicBound` | 45 | Harmonic Sums and Logarithmic Ratio Bounds |
| `OddEulerSum` | 37 | Level-Two Odd-Harmonic Linear Euler Sums and Zeta–Logarithm Evaluations |
| `OddHarmonic` | 72 | Odd Generalized Harmonic Series, Odd Zeta Values, and Quasi-Shuffle Identities |
| `OddZetaBound` | 72 | Telescoping Tail Bounds and Rational Enclosures for Zeta Values |
| `QHarmonic` | 63 | $q$-Harmonic Numbers, Parametric $q$-Harmonic Sums, and Shifted $q$-Pochhammer Derivatives |
| `QuadraticEulerSum` | 31 | Quadratic Odd-Harmonic Euler Sums and Closed-Form Evaluations |
| `SkewHarmonic` | 20 | Skew-Harmonic Numbers, Euler Integrals, and Alternating Euler Sums |
| `SquareDifference` | 32 | Even-Odd Square-Difference Series, Off-Diagonal Fubini, and Partial Fractions |
| `StieltjesConstant` | 36 | Weighted Logarithmic Harmonic Sums and the First Stieltjes Constant |
| `WeierstrassProduct` | 35 | Finite-Rank Canonical Weierstrass Products and Root-of-$(-1)$ Decompositions |
| `ZetaSubalgebra` | 34 | The Rational Zeta and Logarithm-Zeta Subalgebras |

### General Linear Euler Sums, Au-Yeung's Quadratic Series, and Consecutive Harmonic Products

`PaperLib.NumberTheory.Harmonic.AuYeung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/AuYeung.lean) · 23 public theorems · 1 definitions · 626 lines

Flags: 1 formalization caveat

This module extends the classical and quadratic Euler-sum theory in `PaperLib.NumberTheory.Harmonic` in three directions:

- **Euler's general linear Euler-sum formula**: proves `Harmonic.linearEulerSum_one_eq` evaluating $S_{1,n} = \sum_{k=1}^\infty \frac{H_k}{k^n}$ for **every** integer $n \ge 2$ (both even and odd $n$), specializes it to classical harmonic numbers (`Harmonic.tsum_harmonic_div_pow`) and weight $6$ (`Harmonic.linearEulerSum_one_five`), and proves membership $S_{1,n} \in \mathcal{Z}$ (`Harmonic.linearEulerSum_one_mem_zetaSubalgebra`);
- **Quadratic linear Euler sums and Au-Yeung's series**: defines `Harmonic.quadraticEulerSum` $Q_{p,q} = \sum_{k=1}^\infty \frac{H_{k,p}^2}{k^q}$, establishes sharp convergence and divergence thresholds, order-zero evaluations, strict positivity, and antitonicity, evaluates the strict-tail quadratic series $\sum_{k=0}^\infty \frac{H_{k,1}^2}{(k + 1)^2} = \frac{11}{4}\,\mathrm{Re}\, \zeta(4)$ via `MultipleZeta.multipleZeta_duality_of_two_le` ($\zeta(2, 1, 1) = \zeta(4)$), and deduces Au-Yeung's identity $Q_{1,2} = \sum_{k=1}^\infty (H_k / k)^2 = \frac{17}{4}\,\mathrm{Re}\, \zeta(4) \in \mathcal{Z}$;
- **Consecutive two-factor harmonic series**: proves summability and evaluates $\sum_{k=1}^\infty \frac{H_k H_{k+1}}{k(k + 1)} = \mathrm{Re}\,\zeta(2) + 2\,\mathrm{Re}\,\zeta(3)$ via partial fractions, telescoping, and $S_{1,2} = 2\,\mathrm{Re}\, \zeta(3)$.

**Main declarations**

- `Harmonic.linearEulerSum_one_eq`, `Harmonic.tsum_harmonic_div_pow`, `Harmonic.linearEulerSum_one_five`, `Harmonic.linearEulerSum_one_mem_zetaSubalgebra`: Euler's general linear Euler-sum evaluation for all $n \ge 2$, weight-$6$ specialization, and membership in `Harmonic.zetaSubalgebra`
- `Harmonic.quadraticEulerSum`, `Harmonic.quadraticEulerSum_def`, `Harmonic.summable_quadraticEulerSum`, `Harmonic.not_summable_quadraticEulerSum_of_lt_two`, `Harmonic.not_summable_quadraticEulerSum_zero_of_le_three`, `Harmonic.quadraticEulerSum_zero_left`, `Harmonic.quadraticEulerSum_zero_add_four`: quadratic linear Euler sums, convergence thresholds, and order-zero evaluations
- `Harmonic.one_lt_quadraticEulerSum`, `Harmonic.quadraticEulerSum_pos`, `Harmonic.quadraticEulerSum_nonneg`, `Harmonic.quadraticEulerSum_anti_left`, `Harmonic.quadraticEulerSum_anti_right`: strict positivity and monotonicity of `Harmonic.quadraticEulerSum`
- `Harmonic.tsum_genHarmonic_sub_one_sq_div_sq`, `Harmonic.quadraticEulerSum_one_two`, `Harmonic.tsum_harmonic_div_sq`, `Harmonic.quadraticEulerSum_one_two_mem_zetaSubalgebra`: strict-tail weight-$4$ evaluation via Nielsen duality and Au-Yeung's quadratic series evaluation
- `Harmonic.summable_harmonic_mul_succ_div`, `Harmonic.tsum_harmonic_mul_succ_div`, `Harmonic.tsum_harmonic_mul_succ_div_mem_zetaSubalgebra`: consecutive two-factor harmonic product series

**Literature-linked results**

- *theorem, exact match* — Euler's classical linear sum sum H_n / n^q and Au-Yeung's / Borwein-Borwein's evaluation sum_{n>=1} H_n^2 / n^2 = (17/4) zeta(4) = 17 pi^4 / 360. (5 declarations; Borwein & Borwein 1995; Borwein, Borwein & Girgensohn 1995; Flajolet & Salvy 1998)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Borwein & Borwein 1995](https://doi.org/10.1090/s0002-9939-1995-1231029-x), *On an intriguing integral and some series related to zeta(4)*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*


### All-Orders Harmonic Euler–Maclaurin Bernoulli Asymptotics

`PaperLib.NumberTheory.Harmonic.BernoulliAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/BernoulliAsymptotics.lean) · 37 public theorems · 2 definitions · 1,009 lines

Building on the periodic Bernoulli kernels and all-orders derivative-chain Euler–Maclaurin summation formulas of `PaperLib.Analysis.Asymptotics.EulerMaclaurin`, together with `Real.eulerMascheroniConstant` and `Real.tendsto_harmonic_sub_log` from `Mathlib.NumberTheory.Harmonic.EulerMascheroni`, this module establishes the exact improper-integral Euler–Maclaurin remainder identities, explicit uniform bounds, and all-orders Poincaré asymptotic expansions for classical harmonic numbers $H_N = \sum_{k=1}^N k^{-1}$ and second-order expansions for quadratic harmonic numbers $\sum_{k=1}^N k^{-2}$:

- `Real.harmonicBernoulliCoeff`: harmonic Bernoulli asymptotic coefficients $c_0 = \gamma$, $c_1 = \frac{1}{2}$, and $c_r = -\frac{B_r}{r}$ for $r \ge 2$, with exact small-index evaluations ($r = 0, 1, 2, 3, 4$) and parity vanishing at odd indices $r \ge 3$.
- `Real.harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_eq_integral`: exact order-$m$ ($m \ge 1$) improper-integral remainder representation $H_N - \log N - \sum_{r=0}^m c_r N^{-r} = \int_N^\infty \tilde{B}_m(x)\, x^{-(m+1)}\,\mathrm{d}x$ for all $N \ge 1$.
- `Real.abs_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_le`, `Real.abs_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_even_le`, and `Real.abs_harmonic_sub_log_sub_eulerMascheroni_sub_half_div_le`: explicit uniform remainder bounds at arbitrary truncation order $M$ ($O(N^{-(M+1)})$), even order $2q$ ($O(N^{-(2q+2)})$), and $M = 1$ ($\le \frac{1}{6 N^2}$).
- `Real.isBigO_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff`, `Real.isLittleO_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff`, `Real.isBigO_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_even`, `Real.isBigO_harmonic_sub_log_sub_eulerMascheroni_sub_half_div`, and `Real.isBigO_harmonic_sub_log_order_two`: all-orders Poincaré asymptotic expansions and ergonomic low-order specializations ($M = 1$ and $M = 2$).
- `Real.sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one`, `Real.sum_Icc_one_div_sq_sub_pi_sq_div_six_order_two`, `Real.isBigO_sum_Icc_one_div_sq_sub_pi_sq_div_six_add_inv`, `Real.isBigO_sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one`, `Real.isLittleO_sum_Icc_one_div_sq_sub_pi_sq_div_six_add_inv`, and `Real.isLittleO_sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one`: exact integral remainder identities, uniform bounds, and $O(N^{-2})$ / $O(N^{-3})$ Euler–Maclaurin expansions for $\sum_{k=1}^N k^{-2} - \pi^2 / 6$.

**Main declarations**

- `Real.harmonicBernoulliCoeff`, `Real.harmonicBernoulliCoeff_def`, `Real.harmonicBernoulliCoeff_zero`, `Real.harmonicBernoulliCoeff_one`, `Real.harmonicBernoulliCoeff_two`, `Real.harmonicBernoulliCoeff_three`, `Real.harmonicBernoulliCoeff_four`, `Real.harmonicBernoulliCoeff_two_mul_of_pos`, `Real.harmonicBernoulliCoeff_two_mul_add_one_of_pos`
- `Real.integrableOn_periodicBernoulli_div_pow_Ioi`, `Real.harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_eq_integral`
- `Real.abs_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_le_of_one_le`, `Real.abs_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_le`, `Real.abs_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_even_le`, `Real.abs_harmonic_sub_log_sub_eulerMascheroni_sub_half_div_le`
- `Real.isBigO_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff`, `Real.isLittleO_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff`, `Real.isBigO_harmonic_sub_log_sub_sum_harmonicBernoulliCoeff_even`, `Real.isBigO_harmonic_sub_log_sub_eulerMascheroni_sub_half_div`, `Real.isBigO_harmonic_sub_log_order_two`
- `Real.sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one`, `Real.sum_Icc_one_div_sq_sub_pi_sq_div_six_order_two`, `Real.abs_sum_Icc_one_div_sq_sub_pi_sq_div_six_add_inv_le`, `Real.abs_sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one_le`, `Real.isBigO_sum_Icc_one_div_sq_sub_pi_sq_div_six_add_inv`, `Real.isBigO_sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one`, `Real.isLittleO_sum_Icc_one_div_sq_sub_pi_sq_div_six_add_inv`, `Real.isLittleO_sum_Icc_one_div_sq_sub_pi_sq_div_six_order_one`

**Literature-linked results**

- *theorem, exact match* — Exact periodic-Bernoulli integral remainder and explicit O(n^{-2m}) error bounds for the Euler-Maclaurin expansion of H_n and Basel partial sums. (4 declarations; Whittaker & Watson 2021; Andrews, Askey & Roy 1999; Flajolet, Gourdon & Dumas 1995)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Complex Harmonic Numbers and Half-Integer Odd-Harmonic Evaluations

`PaperLib.NumberTheory.Harmonic.ComplexHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/ComplexHarmonic.lean) · 50 public theorems · 2 definitions · 563 lines

Flags: 2 formalization caveats

This module defines the complex harmonic numbers of orders one and two, `Complex.harmonicNumber` and `Complex.harmonicNumberTwo`, in terms of `Complex.digamma`, `Complex.polygamma`, `Real.eulerMascheroniConstant`, and $\pi^2 / 6$, and develops their algebraic, analytic, partial-fraction, and half-integer odd-harmonic theory.

**Main declarations**

- `Complex.harmonicNumber`, `Complex.harmonicNumberTwo`: complex harmonic numbers $H_x = \psi(x + 1) + \gamma$ and $H_x^{(2)} = \pi^2 / 6 - \psi^{(1)}(x + 1)$, with `Complex.harmonicNumber_def`, `Complex.harmonicNumberTwo_def`, `Complex.harmonicNumber_zero`, `Complex.harmonicNumberTwo_zero`, `Complex.harmonicNumber_natCast`, `Complex.harmonicNumberTwo_natCast`, and `Complex.harmonicNumberTwo_natCast_eq_sum`.
- `Complex.harmonicNumber_add_one`, `Complex.harmonicNumber_sub_one`, `Complex.harmonicNumberTwo_add_one`, `Complex.harmonicNumberTwo_sub_one`, `Complex.harmonicNumber_sub_harmonicNumber`, `Complex.harmonicNumberTwo_sub_harmonicNumberTwo`, `Complex.harmonicNumber_neg_one_pole_avoidance`, `Complex.harmonicNumberTwo_neg_one_pole_avoidance`: unit-shift recurrences, differences, and sharpness witnesses at the pole $x = -1$.
- `Complex.analyticAt_harmonicNumber`, `Complex.differentiableAt_harmonicNumber`, `Complex.hasDerivAt_harmonicNumber`, `Complex.hasDerivAt_harmonicNumberTwo`, `Complex.tendsto_harmonicNumber_div_self`, `Complex.harmonicNumber_eq_tsum`, `Complex.harmonicNumberTwo_eq_tsum`: holomorphy, complex derivatives, origin slope $\lim_{b \to 0} H_b / b = \pi^2 / 6$, and Gauss/Hurwitz partial-fraction series.
- `Complex.harmonicNumber_neg_one_half`, `Complex.harmonicNumber_one_half`, `Complex.harmonicNumber_neg_three_halves`, `Complex.harmonicNumber_nat_sub_half`, `Complex.harmonicNumber_nat_add_half`, `Complex.harmonicNumberTwo_neg_one_half`, `Complex.harmonicNumberTwo_nat_sub_half`, `Harmonic.harmonic_two_mul`, `Harmonic.harmonic_two_mul_sub_one`: half-integer evaluations in terms of `Harmonic.oddHarmonic`, logarithm-free half-integer difference identities, and dyadic parity formulas for classical harmonic numbers.

**Literature-linked results**

- *theorem, exact match* — Agreement at natural numbers, complex differentiability d/dx H_x = zeta(2) - H_x^{(2)}, series representation, and explicit half-integer evaluations. (6 declarations; Andrews, Askey & Roy 1999; Flajolet & Salvy 1998; Sofo & Srivastava 2010)

**Sources**: [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Sofo & Srivastava 2010](https://doi.org/10.1007/s11139-010-9228-3), *Identities for the harmonic numbers and binomial coefficients*


### Generalized Harmonic Numbers, Power-Sum Partitions, and Faulhaber Polynomials

`PaperLib.NumberTheory.Harmonic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/Defs.lean) · 55 public theorems · 2 definitions · 687 lines

This module establishes finite power-sum partition decompositions over finite index types and develops generalized harmonic numbers $H_{p,s} = \sum_{k=1}^p k^{-s}$ and odd generalized harmonic numbers $h_{p,s} = \sum_{k=1}^p (2k - 1)^{-s}$ for real exponents $s \in \mathbb{R}$, following:

- diagonal, off-diagonal, ordered-triangular, linear-quadratic, and cubic partition decompositions of finite sums;
- generalized harmonic numbers $H_{p,s}$ (`Harmonic.genHarmonic`), classical specialization $H_{p,1} = H_p$, closed-form Faulhaber polynomial evaluations at $s = -q$ for $q \in \{0, 1, 2, 3, 4\}$, and square decompositions of $H_{p,s}^2$;
- odd generalized harmonic numbers $h_{p,s}$ (`Harmonic.oddHarmonic`), positivity, monotonicity, and dyadic parity relations connecting $H_{2p,s}$, $H_{2p+1,s}$, and $H_{2p-1,s}$ to $h_{p,s}$ and $H_{p,s}$;
- logarithmic upper bounds $H_{p,1} \le 1 + \log p$ and $h_{p,1} \le 1 + \frac{1}{2}\log(2p - 1)$ for $p \ge 1$, the fractional-power majorant $H_{p,s} \le \frac{p^{1-s}}{1 - s}$ for $0 < s < 1$, and summability of harmonic and odd-harmonic Dirichlet series under $m \ge 2$ and $m + s > 2$.

**Main declarations**

- `Finset.sq_sum_eq_sum_sq_add_sum_ne`, `Finset.sum_filter_ne_eq_two_mul_sum_filter_lt`, `Finset.sq_sum_eq_sum_sq_add_two_mul_sum_lt`, `Finset.sum_mul_sum_sq_eq`, `Finset.cube_sum_eq`: finite power-sum partition decompositions
- `Harmonic.genHarmonic`, `Harmonic.genHarmonic_one`, `Harmonic.genHarmonic_neg_nat`, `Harmonic.genHarmonic_neg_one`, `Harmonic.genHarmonic_neg_two`, `Harmonic.genHarmonic_neg_three`, `Harmonic.genHarmonic_neg_four_factored`, `Harmonic.genHarmonic_neg_four`: generalized harmonic numbers $H_{p,s}$, classical specialization $H_{p,1} = H_p$, and Faulhaber evaluations
- `Harmonic.genHarmonic_sq_eq`, `Harmonic.genHarmonic_sq_eq_add_two_mul_sum_lt`: off-diagonal and ordered-triangular square decompositions of $H_{p,s}^2$
- `Harmonic.oddHarmonic`, `Harmonic.genHarmonic_two_mul`, `Harmonic.genHarmonic_two_mul_add_one`, `Harmonic.genHarmonic_two_mul_sub_one`: odd generalized harmonic numbers $h_{p,s}$ and dyadic parity decompositions
- `Harmonic.genHarmonic_one_le_one_add_log`, `Harmonic.oddHarmonic_one_le_one_add_half_log`, `Harmonic.summable_genHarmonic_div_pow_of_lt`, `Harmonic.summable_oddHarmonic_div_pow_of_lt`, `Harmonic.summable_genHarmonic_div_odd_pow_of_lt`, `Harmonic.summable_oddHarmonic_div_odd_pow_of_lt`: logarithmic bounds and Dirichlet summability

**Literature-linked results**

- *theorem, exact match* — Finite stuffle identities for squares and cubes of sums, growth bounds on H_n^{(p)} and O_n^{(p)}, and summability of harmonic and odd-harmonic Euler series. (5 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Hoffman 1992)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


### Generalized Euler–Mascheroni Constants

`PaperLib.NumberTheory.Harmonic.EulerConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/EulerConstant.lean) · 29 public theorems · 2 definitions · 351 lines

Flags: 1 formalization caveat

This module develops generalized Euler–Mascheroni constants $\gamma_\alpha$ ($\alpha > 0$) via the power-integral discrepancy sequence $E_\alpha(n) = H_{n,\alpha} - \int_1^n x^{-\alpha}\,\mathrm{d}x$, following:

- the generalized Euler–Mascheroni discrepancy sequence `Real.genEulerSeq` ($E_\alpha(n)$), its limit constant `Real.genEulerConstant` ($\gamma_\alpha$), and explicit integral evaluations at $\alpha = 1$ and $\alpha \ne 1$;
- antitonicity of $E_\alpha(n)$ on $\{n \in \mathbb{N} \mid n \ge 1\}$, convergence $E_\alpha(n) \to \gamma_\alpha$ for $\alpha > 0$, the sandwich bounds $n^{-\alpha} \le E_\alpha(n) \le 1$ and $0 \le \gamma_\alpha \le 1$, and the quantitative tail bound $0 \le E_\alpha(n) - \gamma_\alpha \le n^{-\alpha}$;
- $O(n^{-\alpha})$ and $o(1)$ asymptotic expansions for $E_\alpha(n) - \gamma_\alpha$, generalized harmonic numbers $H_{n,\alpha}$ ($\alpha > 0$, $\alpha \ne 1$), and classical harmonic numbers $H_n$;
- the classical specialization $\gamma_1 = \gamma$ (`Real.eulerMascheroniConstant`) and the convergent Dirichlet-series formula $\gamma_\alpha = \sum_{k=0}^\infty (k + 1)^{-\alpha} - \frac{1}{\alpha - 1}$ for $\alpha > 1$.

**Main declarations**

- `Real.genEulerSeq`, `Real.genEulerConstant`: generalized Euler–Mascheroni discrepancy sequence $E_\alpha(n)$ and limit constant $\gamma_\alpha$
- `Real.genEulerSeq_one_left`, `Real.genEulerSeq_of_ne_one`: explicit formulas for $E_\alpha(n)$ at $\alpha = 1$ and $\alpha \ne 1$ for $n \ge 1$
- `Real.antitoneOn_genEulerSeq`, `Real.tendsto_genEulerSeq`, `Real.genEulerSeq_sub_genEulerConstant_le`: antitonicity, convergence to $\gamma_\alpha$, and $n^{-\alpha}$ tail bound for $\alpha > 0$
- `Real.isBigO_genHarmonic_sub_of_ne_one`, `Real.isLittleO_genHarmonic_sub_of_ne_one`, `Real.isBigO_harmonic_sub_log_sub_eulerMascheroni`, `Real.isLittleO_harmonic_sub_log_sub_eulerMascheroni`: quantitative $O(n^{-\alpha})$ and $o(1)$ asymptotic expansions of $H_{n,\alpha}$ and $H_n$
- `Real.genEulerConstant_one`, `Real.hasSum_nat_add_one_rpow_neg_genEulerConstant`, `Real.genEulerConstant_eq_tsum_sub_of_one_lt`: classical specialization $\gamma_1 = \gamma$ and convergent Dirichlet-series representation for $\alpha > 1$

**Literature-linked results**

- *theorem, exact match* — Monotone convergence of the generalized Euler sequence for alpha > 0, explicit O(n^{-alpha}) remainder bound, specialization gamma(1) = gamma, and H_n = log n + gamma + O(1/n). (5 declarations; Apostol 1976; Flajolet, Gourdon & Dumas 1995; Patterson 1988)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Euler–Maclaurin Logarithmic Bounds for Harmonic Numbers

`PaperLib.NumberTheory.Harmonic.EulerMaclaurinBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/EulerMaclaurinBound.lean) · 5 public theorems · 0 definitions · 186 lines

This module establishes the strict first-order Euler–Maclaurin logarithmic bounds for the classical harmonic numbers $H_n = \sum_{k=1}^n \frac{1}{k}$ (`harmonic`) and the classical Euler–Mascheroni discrepancy sequence $E_1(n) = H_n - \log n$ (`Real.genEulerSeq 1`) for every integer $n \ge 1$: $$\log n + \gamma &lt; H_n &lt; \log n + \gamma + \frac{1}{2 n},$$ where $\gamma$ (`Real.eulerMascheroniConstant`) is the Euler–Mascheroni constant.

**Main declarations**

- `Real.strictAntiOn_genEulerSeq_one`: strict antitonicity of the classical discrepancy sequence $E_1(n) = H_n - \log n$ on $\{n \in \mathbb{N} \mid n \ge 1\}$.
- `Real.eulerMascheroniConstant_lt_genEulerSeq_one`: strict lower bound $\gamma < E_1(n)$ for all $n \ge 1$.
- `Real.log_add_eulerMascheroniConstant_lt_harmonic`: strict logarithmic lower bound $\log n + \gamma < H_n$ for all $n \ge 1$.
- `Real.genEulerSeq_one_sub_eulerMascheroniConstant_lt_half_inv`: strict Euler–Maclaurin upper tail bound $E_1(n) - \gamma < \frac{1}{2 n}$ for all $n \ge 1$.
- `Real.harmonic_lt_log_add_eulerMascheroniConstant_add_half_inv`: strict Euler–Maclaurin upper bound $H_n < \log n + \gamma + \frac{1}{2 n}$ for all $n \ge 1$.

**Literature-linked results**

- *theorem, exact match* — Strict two-sided inequalities log n + gamma &lt; H_n &lt; log n + gamma + 1/(2n) for all n >= 1. (4 declarations; Whittaker & Watson 2021; Andrews, Askey & Roy 1999)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Odd-Weight Zeta Evaluations of Classical Linear Euler Sums

`PaperLib.NumberTheory.Harmonic.EulerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/EulerSum.lean) · 20 public theorems · 0 definitions · 606 lines

Building on `PaperLib.NumberTheory.Harmonic.LinearEulerSum` and `PaperLib.NumberTheory.Harmonic.HurwitzDoubleSum`, this module establishes parity-filtering and reverse hockey-stick binomial identities, proves the specialization bridge $W_{j+1,r+1}(a, b) = S_{a,b} - \mathrm{Re}\,\zeta(a + b)$ together with weight-$4$ evaluations $S_{2,2}$ and $S_{1,3}$, proves Euler's formula for $S_{1,2q}$ ($q \ge 1$) in both full and paired even-odd forms, proves the Borwein–Borwein–Girgensohn closed-form evaluation theorem for $S_{p,q}$ at every odd weight $p + q$ ($p \ge 1$, $q \ge 2$), and derives explicit rational zeta evaluations through weight $9$, following.

**Main declarations**

- `Harmonic.sum_Icc_even_add_odd`, `Harmonic.sum_Icc_one_add_neg_one_pow_mul`, `Harmonic.sum_Icc_choose_sub_eq_choose`: parity filtering and reverse hockey-stick binomial identities
- `Harmonic.hurwitzDoubleSum_nat_add_one`, `Harmonic.linearEulerSum_two_two`, `Harmonic.linearEulerSum_one_three`: natural-sequence bridge from `Harmonic.hurwitzDoubleSum` to `Harmonic.linearEulerSum` and weight-$4$ evaluations
- `Harmonic.linearEulerSum_one_two_mul`, `Harmonic.linearEulerSum_one_two_mul_even_odd`: Euler's formula for $S_{1,2q}$
- `Harmonic.linearEulerSum_odd_weight`: Borwein–Borwein–Girgensohn odd-weight evaluation theorem for $S_{p,q}$
- `Harmonic.linearEulerSum_one_two`, `Harmonic.linearEulerSum_one_four`, `Harmonic.linearEulerSum_two_three`, `Harmonic.linearEulerSum_three_two`, `Harmonic.linearEulerSum_one_six`, `Harmonic.linearEulerSum_two_five`, `Harmonic.linearEulerSum_three_four`, `Harmonic.linearEulerSum_four_three`, `Harmonic.linearEulerSum_five_two`, `Harmonic.linearEulerSum_one_eight`: explicit odd-weight classical linear Euler sum evaluations

**Literature-linked results**

- *theorem, exact match* — Borwein-Borwein-Girgensohn / Flajolet-Salvy closed-form reduction of odd-weight linear Euler sums S_{p, q} (with p + q odd) into rational linear combinations of Riemann zeta values, plus low-weight evaluations. (6 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Bailey, Borwein & Girgensohn 1994; Hoffman 1992)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Bailey, Borwein & Girgensohn 1994](https://doi.org/10.1080/10586458.1994.10504573), *Experimental Evaluation of Euler Sums*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


### Harmonic-Gap Weighted Sums and the Logarithmic Lower-Bound Conjecture

`PaperLib.NumberTheory.Harmonic.GapWeightedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/GapWeightedSum.lean) · 18 public theorems · 2 definitions · 447 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the harmonic-gap weighted sum $$S_n := \sum_{i = 2}^{n} \frac{n}{i(H_n - H_{i - 1})},$$ where $H_k = \sum_{j = 1}^{k} \frac{1}{j}$ is the $k$-th harmonic number, together with its basic evaluations, positivity, elementary two-sided algebraic and logarithmic bounds $$n \log n \le n H_{n - 1} \le S_n \le \frac{2 n^2}{n + 1} H_n - n \le 2 n \log n + n$$ (for $n \ge 1$), and the canonical open conjecture of Darij Grinberg and Nadia Lafrenière (*Algebraic Combinatorics* 7 (2024), no. 2, 275–326) asserting that $n \log n + n \log(\log n) \le S_n$ for all $n \ge 2$. All theorems in this module are proved under standard Lean axioms.

**Main declarations**

- `Harmonic.harmonicGapWeightedSum`, `Harmonic.harmonicGapWeightedSum_def`: the harmonic-gap weighted sum $\sum_{i = 2}^{n} \frac{n}{i(H_n - H_{i - 1})}$.
- `Harmonic.harmonicGapWeightedSum_zero`, `Harmonic.harmonicGapWeightedSum_one`, `Harmonic.harmonicGapWeightedSum_two`, `Harmonic.harmonicGapWeightedSum_three`, `Harmonic.harmonicGapWeightedSum_nonneg`, `Harmonic.harmonicGapWeightedSum_pos`: exact values at $n \in \{0, 1, 2, 3\}$, nonnegativity for all $n$, and strict positivity for $n \ge 2$.
- `Harmonic.mul_harmonic_pred_le_harmonicGapWeightedSum`, `Harmonic.mul_log_le_harmonicGapWeightedSum`, `Harmonic.harmonicGapWeightedSum_le_two_mul_sq_div_add_one`, `Harmonic.harmonicGapWeightedSum_le_two_mul_harmonic_sub`, `Harmonic.harmonicGapWeightedSum_le_two_mul_log_add`: two-sided algebraic and logarithmic bounds on `Harmonic.harmonicGapWeightedSum`.
- `Harmonic.HarmonicGapLowerBoundConjecture`, `Harmonic.harmonicGapLowerBoundConjecture_def`, `Harmonic.harmonicGapLowerBoundConjecture_iff`: the open lower-bound conjecture $n \log n + n \log(\log n) \le S_n$ for all $n \ge 2$.
- `Harmonic.two_mul_log_two_add_le_harmonicGapWeightedSum_two`, `Harmonic.three_mul_log_three_add_le_harmonicGapWeightedSum_three`, `Harmonic.log_log_le_harmonicGapWeightedSum_div_sub_log`, `Harmonic.tendsto_harmonicGapWeightedSum_div_sub_log_atTop`: unconditional verifications at $n = 2$ and $n = 3$, and conditional divergence of $S_n / n - \log n$ to $+\infty$ under `Harmonic.HarmonicGapLowerBoundConjecture`.

**Literature-linked results**

- *conjecture, close match* — Open global lower-bound conjecture asserting n log n + n log(log n) &lt;= sum_{i=2}^n n / (i (H_n - H_{i-1})) for every integer n >= 2. (1 declaration; Flajolet, Gourdon & Dumas 1995; Spiess 1990)
- *theorem, close match* — Unconditional n log n lower bound, 2 n log n + O(n) upper bound, small-n verifications, and asymptotic divergence of (S(n)/n) - log n to +infty. (5 declarations; Flajolet, Gourdon & Dumas 1995; Spiess 1990; Sofo & Srivastava 2010)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*; [Spiess 1990](https://doi.org/10.1090/s0025-5718-1990-1023769-6), *Some identities involving harmonic numbers*; [Sofo & Srivastava 2010](https://doi.org/10.1007/s11139-010-9228-3), *Identities for the harmonic numbers and binomial coefficients*


### Generalized Gamma Functions and Gauss-Type Product Limit Formula

`PaperLib.NumberTheory.Harmonic.GeneralizedGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/GeneralizedGamma.lean) · 15 public theorems · 3 definitions · 440 lines

Flags: 2 formalization caveats

This module defines the generalized Euler–Mascheroni polynomial $Q_m(z)$, the rank-$m$ generalized Gamma function $\tilde{\Gamma}_m(z) = \exp(Q_m(z)) / (z \tilde{f}_m(z))$, and its $n$-th Gauss-type product approximant $G_{m,n}(z)$, proves the Gauss-type limit formula $\lim_{n \to \infty} G_{m,n}(z) = \tilde{\Gamma}_m(z)$ away from the non-positive fractional-power poles $\{-k^{1/m} \mid k \in \mathbb{N}\}$, and establishes the classical specializations $\tilde{\Gamma}_1(z) = \Gamma(z)$, $\tilde{f}_1(z) = e^{-\gamma z} / \Gamma(1 + z)$, and the conjugate-paired reciprocal Gamma product identity for $\prod_{k=1}^\infty (1 + k^{-q})$ at integer exponents $q > 1$.

**Main declarations**

- `Complex.genEulerPoly`, `Complex.genGamma`, `Complex.genGammaSeq`: generalized Euler–Mascheroni polynomial $Q_m(z)$, rank-$m$ generalized Gamma function $\tilde{\Gamma}_m(z)$, and Gauss-type product approximant $G_{m,n}(z)$
- `Complex.prod_weierstrassElemFactor_inv_eq`, `Complex.tendsto_genGammaSeq`: finite-$n$ algebraic factorization and Gauss-type limit formula $\lim_{n \to \infty} G_{m,n}(z) = \tilde{\Gamma}_m(z)$
- `Complex.genGamma_one_eq_Gamma`, `Complex.finiteRankWeierstrass_one_eq`: classical Gamma and reciprocal Gamma specializations at $m = 1$
- `Complex.weierstrassPowerProduct_nat_eq_prod_inv_Gamma`, `Complex.weierstrassPowerProduct_nat_eq_prod_norm_Gamma_sq_inv`, `Complex.weierstrassPowerProduct_nat_eq_ofReal_prod_norm_Gamma_sq_inv`: closed-form Gamma evaluations of $F_q(1) = \prod_{k=1}^\infty (1 + k^{-q})$ for integers $q > 1$

**Literature-linked results**

- *theorem, exact match* — Pointwise convergence of finite-product approximations, recovery of Euler's classical Gamma function at rank m = 1, and factorization of integer-exponent Weierstrass power products into shifted Gamma functions. (4 declarations; Whittaker & Watson 2021; Andrews, Askey & Roy 1999)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Two-Variable Hurwitz–Euler Double Series and Partial Fractions

`PaperLib.NumberTheory.Harmonic.HurwitzDoubleSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/HurwitzDoubleSum.lean) · 13 public theorems · 1 definitions · 478 lines

Flags: 1 formalization caveat

This module develops Fubini–Tonelli summation interchange and Cauchy shift reindexing identities for nonnegative double series, introduces the two-variable Hurwitz–Euler double series $W_{x,y}(a, b) = \sum_{j=0}^\infty \sum_{r=0}^\infty \frac{1}{x_j^a (x_j + y_r)^b}$ (`Harmonic.hurwitzDoubleSum`) for sequences $x, y : \mathbb{N} \to \mathbb{R}$, establishes row, column, and outer summability together with strict positivity under the linear growth bounds $x_j \ge j + 1$ and $y_r \ge r + 1$ for $a \ge 1$ and $b \ge 2$, and proves the product decomposition and binomial partial-fraction expansion of $W_{x,y}(a, b)$, following.

**Main declarations**

- `Harmonic.summable_tsum_fst_of_nonneg`, `Harmonic.tsum_comm_of_nonneg`, `Harmonic.tsum_mul_shift_eq_tsum_sum_range`, `Harmonic.tsum_mul_shift_succ_eq_tsum_sum_range`: Tonelli summation interchange and Cauchy shift identities for nonnegative series
- `Harmonic.hurwitzDoubleSum`, `Harmonic.hurwitzDoubleSum_const_mul`: two-variable Hurwitz–Euler double series $W_{x,y}(a, b)$ and its homogeneous scaling law
- `Harmonic.summable_inv_pow_of_nat_add_one_le`, `Harmonic.summable_hurwitzDoubleSum_right`, `Harmonic.summable_hurwitzDoubleSum_left`, `Harmonic.summable_hurwitzDoubleSum_outer`, `Harmonic.hurwitzDoubleSum_pos`: row, column, and outer summability and strict positivity under linear lower bounds
- `Harmonic.tsum_inv_pow_mul_tsum_inv_pow_eq`, `Harmonic.hurwitzDoubleSum_eq_head_add_sum`: product decomposition and binomial partial-fraction expansion of `Harmonic.hurwitzDoubleSum`

**Literature-linked results**

- *theorem, exact match* — Absolute convergence, positivity, stuffle decomposition of products of shifted zeta series, and partial-fraction reduction of H_{p, q}(a, b) to lower-weight sums. (4 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Hoffman 1992)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Mező & Dil 2009](https://doi.org/10.1016/j.jnt.2009.08.005), *Hyperharmonic series involving Hurwitz zeta function*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


### Linear Euler Sums, Depth-Two Multiple Zeta Bridges, and Dyadic Parity

`PaperLib.NumberTheory.Harmonic.LinearEulerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/LinearEulerSum.lean) · 43 public theorems · 4 definitions · 497 lines

Flags: 4 formalization caveats

This module defines the classical linear Euler sum $S_{n,m} = \sum_{k=1}^\infty \frac{H_{k,n}}{k^m}$ and its three level-$2$ odd-harmonic companions $T^1_{n,m}$, $O_{n,m}$, and $M_{n,m}$, following:

- canonical series definitions (`Harmonic.linearEulerSum`, `Harmonic.oddHarmonicEulerSum`, `Harmonic.oddEulerSum`, `Harmonic.genHarmonicOddEulerSum`) and convergent weight-reduction evaluations at numerator order $0$ for $m \ge 3$;
- summability for $n \ge 1, m \ge 2$, sharp divergence for $m < 2$ and at $(0, 2)$, nonnegativity, strict positivity ($S_{n,m} > 1 > 0$), and antitonicity in both exponents;
- strict-tail shift identities and bridges identifying $S_{n,m} = \zeta^\ast(m, n)$ (`MultipleZeta.multipleZetaStar`) and $\sum_{k=0}^\infty \frac{H_{k,n}}{(k + 1)^m} = \zeta(m, n)$ (`MultipleZeta.multipleZeta`);
- stuffle reflection, diagonal evaluations, and dyadic parity decompositions linking all four linear Euler sum families.

**Main declarations**

- `Harmonic.linearEulerSum`, `Harmonic.oddHarmonicEulerSum`, `Harmonic.oddEulerSum`, `Harmonic.genHarmonicOddEulerSum`: classical and level-$2$ odd-harmonic linear Euler sums
- `Harmonic.summable_linearEulerSum`, `Harmonic.not_summable_linearEulerSum_of_lt_two`, `Harmonic.not_summable_linearEulerSum_zero_two`, `Harmonic.one_lt_linearEulerSum`, `Harmonic.linearEulerSum_anti_left`, `Harmonic.linearEulerSum_anti_right`: sharp convergence thresholds, positivity, and monotonicity
- `Harmonic.linearEulerSum_eq_multipleZetaStar`, `Harmonic.tsum_genHarmonic_sub_one_div_pow_eq_multipleZeta`: bridges to `MultipleZeta.multipleZetaStar` and `MultipleZeta.multipleZeta`
- `Harmonic.linearEulerSum_add_symm`, `Harmonic.oddEulerSum_add_symm`, `Harmonic.linearEulerSum_dyadic_decomp`: stuffle reflection, diagonal identities, and dyadic parity decompositions

**Literature-linked results**

- *theorem, exact match* — Identification with depth-2 multiple zeta and zeta-star values, stuffle symmetry S_{p,q} + S_{q,p} = zeta(p) zeta(q) + zeta(p+q), diagonal evaluation, and dyadic parity decomposition. (6 declarations; Flajolet & Salvy 1998; Hoffman 1992; Zagier 1994)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*; [Zagier 1994](https://doi.org/10.1007/978-3-0348-9112-7_23), *Values of Zeta Functions and Their Applications*


### Harmonic Sums and Logarithmic Ratio Bounds

`PaperLib.NumberTheory.Harmonic.LogarithmicBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/LogarithmicBound.lean) · 45 public theorems · 0 definitions · 844 lines

This module develops telescoping logarithmic upper bounds for harmonic numbers and scaled harmonic sums, explicit rational lower bounds for $\log 4$ and $\log 8$, fourth-root majorization of the natural logarithm, quantitative decay estimates for $(2 + 2 \log x - 2 \log y) / y$ across the intermediate regime $\sqrt{x} \le y$, sharp linear and cubic rational enclosures for symmetric logarithmic ratios $\log\frac{1 + u}{1 - u}$ on $[0, 1)$, endpoint, midpoint-logarithmic, and logarithm-free rational sandwiches for shifted harmonic intervals $\sum_{n=A}^B \frac{1}{n}$, and exact evaluations for finite and infinite quadratic reciprocal telescoping sums $\sum_{n=M}^\infty \frac{2}{n (n - 1)} = \frac{2}{M - 1}$, following.

**Main declarations**

- `Finset.sum_Icc_sub'`: backward-difference telescoping $\sum_{n=A}^B (f(n) - f(n + 1)) = f(A) - f(B + 1)$ in any additive commutative group.
- `Real.one_div_add_one_lt_log_add_one_sub_log`, `Real.sum_Icc_inv_eq_harmonic`, `Real.sum_Icc_one_div_eq_harmonic`, `Real.sum_Icc_one_div_le_one_add_log`, `Real.sum_Icc_one_div_lt_one_add_log`, `Real.harmonic_lt_one_add_log`: logarithmic increment inequality, `@[simp]` bridge from $\sum_{k=1}^K \frac{1}{k}$ to `harmonic`, and non-strict ($K \ge 1$) and strict ($K \ge 2$) upper bounds $1 + \log K$.
- `Real.sum_Icc_two_div_mul_lt`, `Real.sum_Icc_two_div_mul_le`: logarithmic ratio bounds for scaled harmonic sums over $\{1, \dots, \lfloor n / m \rfloor\}$.
- `Real.thirteen_div_twelve_lt_log_four`, `Real.one_lt_one_sub_two_add_two_log_sub_div`, `Real.two_lt_log_eight`: explicit rational lower bounds $\frac{13}{12} < \log 4$ and $2 < \log 8$, together with linear-multiple excess positivity when $4 x \le y$.
- `Real.two_add_two_log_sub_div_le_two_add_log_div_sqrt`, `Real.two_add_two_log_sub_div_lt_two_mul_log_div_sqrt`, `Real.log_le_four_mul_sqrt_sqrt_sub_four`, `Real.two_mul_log_div_sqrt_lt_eight_div_sqrt_sqrt`, `Real.two_add_two_log_sub_div_lt_of_gt`: fourth-root majorization $\log x \le 4 x^{1/4} - 4$ and quantitative decay bounds for $(2 + 2 \log x - 2 \log y) / y$ when $\sqrt{x} \le y$.
- `Real.hasDerivAt_log_one_add_div_one_sub`, `Real.two_mul_lt_log_one_add_div_one_sub`, `Real.two_mul_le_log_one_add_div_one_sub`, `Real.log_one_add_div_one_sub_lt`, `Real.log_one_add_div_one_sub_le`: derivative and linear/cubic rational enclosures for $\log\frac{1 + u}{1 - u}$ on $[0, 1)$.
- `Real.log_div_lt_sum_Icc_one_div`, `Real.sum_Icc_one_div_lt_log_div`, `Real.sum_Icc_one_div_lt_log_two_mul_add_one_div`, `Real.log_two_mul_add_one_div_sub_lt_sum_Icc_one_div`, `Real.log_two_mul_add_one_div_sub_one_div_twelve_mul_sq_lt_sum_Icc_one_div`, `Real.log_two_mul_add_one_div_sub_one_div_eight_mul_sq_lt_sum_Icc_one_div`, `Real.sum_Icc_one_div_lt_two_mul_div_add`, `Real.two_mul_div_sub_lt_sum_Icc_one_div`, `Real.two_mul_div_sub_one_div_twelve_mul_sq_lt_sum_Icc_one_div`: endpoint, midpoint-logarithmic, and logarithm-free rational sandwiches for $\sum_{n=A}^B \frac{1}{n}$.
- `Real.sum_Icc_one_div_mul_sub_one`, `Real.sum_Icc_two_div_mul_sub_one`, `Real.hasSum_one_div_nat_add_mul_sub_one`, `Real.summable_one_div_nat_add_mul_sub_one`, `Real.tsum_one_div_nat_add_mul_sub_one`, `Real.hasSum_two_div_nat_add_mul_sub_one`, `Real.summable_two_div_nat_add_mul_sub_one`, `Real.tsum_two_div_nat_add_mul_sub_one`, `Real.hasSum_one_div_subtype_ge_mul_sub_one`, `Real.summable_one_div_subtype_ge_mul_sub_one`, `Real.tsum_one_div_subtype_ge_mul_sub_one`, `Real.hasSum_two_div_subtype_ge_mul_sub_one`, `Real.summable_two_div_subtype_ge_mul_sub_one`, `Real.tsum_two_div_subtype_ge_mul_sub_one`: finite and infinite quadratic reciprocal telescoping series over shifted indices and $\{n \in \mathbb{N} : M \le n\}$.

**Literature-linked results**

- *theorem, close match* — Sharp elementary logarithmic bounds on harmonic block sums sum_{k=m}^n 1/k via arctanh inequalities together with exact telescoping rational series evaluations. (5 declarations; Apostol 1976; Whittaker & Watson 2021; Andrews, Askey & Roy 1999)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Level-Two Odd-Harmonic Linear Euler Sums and Zeta–Logarithm Evaluations

`PaperLib.NumberTheory.Harmonic.OddEulerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/OddEulerSum.lean) · 37 public theorems · 0 definitions · 881 lines

This module develops closed-form evaluations for level-$2$ odd-harmonic linear Euler sums of first-order numerator weight, following:

- parity bridges between `Harmonic.hurwitzDoubleSum` on $(2j + 1, 2r + 1)$, $(2j + 1, 2(r + 1))$, and $(2(j + 1), 2r + 1)$ and `Harmonic.oddHarmonicEulerSum` ($T^1_{a,b}$), `Harmonic.oddEulerSum` ($O_{a,b}$), and $\sum_{k=0}^\infty \frac{H_{k,a}}{(2k + 1)^b}$, together with inner telescoping difference series;
- general closed-form formulas for $T^1_{1,2m}$, $\sum_{k=0}^\infty \frac{H_{k,1}}{(2k + 1)^{2m}}$, `Harmonic.genHarmonicOddEulerSum` ($M_{1,2m}$), $O_{1,2m}$, and $\sum_{k=0}^\infty \frac{h_{k,1}}{(2k + 1)^{2m}}$ for all $m \ge 1$ in terms of $\log 2$, odd zeta values $\lambda(s)$ (`Harmonic.oddZeta`), and $\mathrm{Re}\,\zeta(s)$;
- all $20$ explicit closed-form specializations across weights $3, 5, 7, 9$ ($2m = 2, 4, 6, 8$).

**Main declarations**

- `Harmonic.hurwitzDoubleSum_two_mul_add_one`, `Harmonic.hurwitzDoubleSum_two_mul_add_one_two_mul_add_two`, `Harmonic.hurwitzDoubleSum_two_mul_add_two_two_mul_add_one`: parity bridges from `Harmonic.hurwitzDoubleSum` to level-$2$ odd-harmonic linear Euler sums
- `Harmonic.oddHarmonicEulerSum_one_two_mul`, `Harmonic.oddHarmonicEulerSum_one_two_mul_riemannZeta`: closed-form evaluations of $T^1_{1,2m}$
- `Harmonic.tsum_genHarmonic_one_div_odd_pow_two_mul`, `Harmonic.genHarmonicOddEulerSum_one_two_mul`: closed-form evaluations of $\sum_{k=0}^\infty \frac{H_{k,1}}{(2k + 1)^{2m}}$ and $M_{1,2m}$
- `Harmonic.oddEulerSum_one_two_mul`, `Harmonic.tsum_oddHarmonic_one_div_odd_pow_two_mul`: closed-form evaluations of $O_{1,2m}$ and $\sum_{k=0}^\infty \frac{h_{k,1}}{(2k + 1)^{2m}}$
- `Harmonic.oddHarmonicEulerSum_one_two`, `Harmonic.oddEulerSum_one_two`, `Harmonic.tsum_oddHarmonic_one_div_odd_pow_two`, `Harmonic.tsum_genHarmonic_one_div_odd_pow_two`, `Harmonic.genHarmonicOddEulerSum_one_two`: explicit evaluations at $2m = 2, 4, 6, 8$

**Literature-linked results**

- *theorem, exact match* — Closed-form evaluations of odd-variant linear Euler sums (sum O_n / (2n-1)^{2m}, sum O_n / n^{2m}, sum H_n / (2n+1)^{2m}) in terms of Riemann zeta values and log 2. (6 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Bailey, Borwein & Girgensohn 1994)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Bailey, Borwein & Girgensohn 1994](https://doi.org/10.1080/10586458.1994.10504573), *Experimental Evaluation of Euler Sums*


### Odd Generalized Harmonic Series, Odd Zeta Values, and Quasi-Shuffle Identities

`PaperLib.NumberTheory.Harmonic.OddHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/OddHarmonic.lean) · 72 public theorems · 1 definitions · 913 lines

This module develops real Riemann zeta and odd Riemann zeta ($\lambda$-series) evaluations, dyadic $\log 2$ limits, shifted reciprocal telescoping series, binomial partial fractions for mixed reciprocal power series, and finite and infinite quasi-shuffle (stuffle) identities for $H_{p,s}$ (`Harmonic.genHarmonic`) and $h_{p,s}$ (`Harmonic.oddHarmonic`), following.

**Main declarations**

- `Harmonic.tsum_one_div_nat_add_one_pow`, `Harmonic.riemannZeta_two_mul_nat_re`, `Harmonic.tsum_one_div_two_mul_add_one_pow`, `Harmonic.oddZeta`, `Harmonic.tsum_one_div_nat_add_one_mul_two_mul_add_one`: real Riemann zeta series, odd zeta values $\lambda(n)$, even-zeta evaluations, and the $\log 2$ reciprocal series
- `Harmonic.tsum_one_div_nat_add_pow`, `Harmonic.tsum_one_div_two_mul_add_pow`, `Harmonic.tsum_one_div_nat_add_one_mul_add`, `Harmonic.tsum_one_div_two_mul_add_one_mul_add`, `Harmonic.tsum_one_div_nat_add_one_mul_two_mul_add`, `Harmonic.tsum_one_div_nat_add_mul_two_mul_add_one`: shifted reciprocal and telescoping series
- `Harmonic.one_div_pow_mul_pow_eq_of_sub_eq_one`, `Harmonic.one_div_pow_mul_two_mul_sub_one_pow`, `Harmonic.tsum_one_div_pow_mul_two_mul_add_one_pow`: binomial partial fractions and mixed reciprocal power series evaluations
- `Harmonic.sum_mul_sum_range_eq`, `Harmonic.sum_stuffle_range_eq`, `Harmonic.tsum_stuffle_eq`, `Harmonic.tsum_genHarmonic_stuffle`, `Harmonic.tsum_oddHarmonic_stuffle`, `Harmonic.tsum_oddHarmonic_add_tsum_genHarmonic_odd_pow`: finite and infinite stuffle identities

**Literature-linked results**

- *theorem, exact match* — Even-integer evaluations of zeta(2m) and oddZeta(2m) together with infinite stuffle product identities for generalized and odd harmonic series. (5 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Andrews, Askey & Roy 1999)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### Telescoping Tail Bounds and Rational Enclosures for Zeta Values

`PaperLib.NumberTheory.Harmonic.OddZetaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/OddZetaBound.lean) · 72 public theorems · 2 definitions · 826 lines

Flags: 1 formalization caveat

This module develops the tail series `Harmonic.oddZetaTail` of the odd Riemann zeta series $\lambda(s) = \sum_{k=0}^\infty (2k + 1)^{-s}$, general telescoping comparison theorems for convergent real series and their tails, general first-order reciprocal power bounds on `Harmonic.oddZetaTail` for all $s \ge 2$, twelfth- and fourteenth-order midpoint Euler–Maclaurin rational enclosures of `Harmonic.oddZetaTail` at odd weights $s \in \{3, 5, 7, 9\}$ for all $N \ge 1$, and certified $10^{-20}$ and $10^{-19}$ rational lower and upper bounds for $\lambda(s)$ and $\mathrm{Re}\,\zeta(s)$ across even and odd weights, following.

**Main declarations**

- `Harmonic.oddZetaTail`, `Harmonic.oddZeta_eq_sum_range_add_oddZetaTail`, `Harmonic.oddZeta_eq_oddHarmonic_add_oddZetaTail`: tail series $\sum_{k=0}^\infty (2(k + N) + 1)^{-s}$ of `Harmonic.oddZeta`, with convergence, divergence for $s < 2$, splitting, positivity, strict antitonicity, and vanishing limit
- `Harmonic.le_tsum_nat_add_of_tendsto_zero_of_sub_le`, `Harmonic.tsum_nat_add_le_of_tendsto_zero_of_le_sub`, `Harmonic.sum_range_add_le_tsum_of_tendsto_zero_of_sub_le`, `Harmonic.tsum_le_sum_range_add_of_tendsto_zero_of_le_sub`, `Harmonic.le_tsum_of_tendsto_zero_of_sub_le`, `Harmonic.tsum_le_of_tendsto_zero_of_le_sub`: general telescoping comparison theorems for convergent series and their tails
- `Harmonic.one_div_two_mul_sub_one_mul_pow_le_oddZetaTail`, `Harmonic.oddZetaTail_le_one_div_two_mul_sub_one_mul_pow`: first-order reciprocal power bounds on `Harmonic.oddZetaTail` for all $s \ge 2$
- `Harmonic.le_oddZetaTail_three`, `Harmonic.oddZetaTail_three_le`, `Harmonic.le_oddZetaTail_five`, `Harmonic.oddZetaTail_five_le`, `Harmonic.le_oddZetaTail_seven`, `Harmonic.oddZetaTail_seven_le`, `Harmonic.le_oddZetaTail_nine`, `Harmonic.oddZetaTail_nine_le`: midpoint rational bounds on `Harmonic.oddZetaTail` for all $N \ge 1$
- `Harmonic.riemannZeta_three_re_gt_d20`, `Harmonic.riemannZeta_three_re_lt_d20`, `Harmonic.riemannZeta_five_re_gt_d20`, `Harmonic.riemannZeta_five_re_lt_d20`, `Harmonic.riemannZeta_seven_re_gt_d20`, `Harmonic.riemannZeta_seven_re_lt_d20`, `Harmonic.riemannZeta_nine_re_gt_d20`, `Harmonic.riemannZeta_nine_re_lt_d20`, `Harmonic.riemannZeta_two_re_gt_d20`, `Harmonic.riemannZeta_two_re_lt_d20`, `Harmonic.riemannZeta_four_re_gt_d20`, `Harmonic.riemannZeta_four_re_lt_d20`: certified $10^{-20}$ rational enclosures of real Riemann zeta values

**Literature-linked results**

- *theorem, close match* — Integral tail bounds for oddZeta(s) yielding certified 20-decimal-digit enclosures for Apéry's constant zeta(3), zeta(2), zeta(4), and oddZeta values. (5 declarations; Andrews, Askey & Roy 1999; Whittaker & Watson 2021; Bailey, Borwein & Girgensohn 1994)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Bailey, Borwein & Girgensohn 1994](https://doi.org/10.1080/10586458.1994.10504573), *Experimental Evaluation of Euler Sums*


### $q$-Harmonic Numbers, Parametric $q$-Harmonic Sums, and Shifted $q$-Pochhammer Derivatives

`PaperLib.NumberTheory.Harmonic.QHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/QHarmonic.lean) · 63 public theorems · 4 definitions · 869 lines

Flags: 2 formalization caveats

This module develops finite $q$-harmonic numbers $\mathcal{H}_n(q) = \sum_{k=1}^n [k]_q^{-1}$, parametric $q$-harmonic sums $\mathcal{H}_{n, q}(x) = \sum_{i=1}^n \frac{q^i}{1 - x q^i}$, reciprocal sums and products over geometric interpolation nodes $\{1, q^{-1}, \dots, q^{-n}\}$, shifted $q$-Pochhammer ratio and reversal identities, and logarithmic derivatives of polynomial $q$-shifted factorials in $R[X]$ and $K[X]$, following:

- $q$-harmonic numbers `Harmonic.qHarmonic`, parametric $q$-harmonic sums `Harmonic.paramQHarmonic`, step recurrences, shift-difference formulas, field-homomorphism invariance, classical $q = 1$ specialization $\mathcal{H}_n(1) = H_n$ in characteristic zero, and base-inversion identities relating $\mathcal{H}_n(q^{-1})$ to $\mathcal{H}_n(q)$ and $\mathcal{H}_{n, q}(1)$;
- reciprocal geometric node sums $\sum_{i \neq j} (1 - q^{j - i})^{-1}$ and full and punctured node products $\prod_{i=0}^n (x - q^{-i})$ and $\prod_{i \neq j} (q^{-j} - q^{-i})$;
- shifted $q$-Pochhammer ratio and reversal identities for $(y q^j; q)_n$, $(q^{j+1}; q)_n$, and $(q / (x q^i); q)_n$;
- polynomial $q$-shifted factorials `Harmonic.polyQPochhammerLinear` and `Harmonic.polyShiftedRootProd`, their exact degrees, monicity, and logarithmic derivatives.

**Main declarations**

- `Harmonic.qHarmonic`, `Harmonic.paramQHarmonic`, `Harmonic.qHarmonic_one_right`, `Harmonic.qHarmonic_div_one_sub`, `Harmonic.qHarmonic_inv`, `Harmonic.qHarmonic_sub_mul_qHarmonic_inv`, `Harmonic.paramQHarmonic_one_right_eq`: $q$-harmonic numbers, parametric $q$-harmonic sums, classical specialization, and base-inversion formulas
- `Harmonic.sum_one_div_one_sub_zpow_sub`, `Harmonic.sum_one_div_inv_pow_sub`, `Harmonic.mul_sum_pow_div_one_sub_zpow_sub`, `Harmonic.mul_sum_one_div_inv_pow_sub`, `Harmonic.prod_sub_inv_pow`, `Harmonic.prod_inv_pow_sub_inv_pow`: reciprocal sums and products over geometric nodes $q^{-i}$
- `Harmonic.qPochhammer_mul_pow_mul`, `Harmonic.qPochhammer_mul_pow_eq_div`, `Harmonic.qPochhammer_pow_succ_eq`, `Harmonic.qPochhammer_div_mul_pow_eq`, `Harmonic.qPochhammer_inv_pow_add_eq`: shifted $q$-Pochhammer ratio and reversal identities
- `Harmonic.polyQPochhammerLinear`, `Harmonic.polyShiftedRootProd`, `Harmonic.eval_derivative_polyQPochhammerLinear`, `Harmonic.eval_derivative_polyShiftedRootProd`: polynomial $q$-shifted factorials and logarithmic derivatives

**Literature-linked results**

- *theorem, close match* — Degeneration of q-harmonic numbers to classical harmonic numbers at q = 1, q-inversion identities, and logarithmic-derivative identities for q-Pochhammer polynomials. (5 declarations; Gasper & Rahman 2004; Shi & Pan 2007)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Shi & Pan 2007](https://doi.org/10.1080/00029890.2007.11920441), *A q-Analogue of Wolstenholme's Harmonic Series Congruence*


### Quadratic Odd-Harmonic Euler Sums and Closed-Form Evaluations

`PaperLib.NumberTheory.Harmonic.QuadraticEulerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/QuadraticEulerSum.lean) · 31 public theorems · 1 definitions · 913 lines

Flags: 1 formalization caveat

This module introduces the two-parameter family of quadratic odd-harmonic Euler sums $Q^{\mathrm{odd}}_{p,q} = \sum_{k=1}^\infty \frac{h_{k,p}^2}{k^q}$ (`Harmonic.quadraticOddEulerSum`), establishes its sharp divergence thresholds and convergent order-zero evaluations, proves uniform `Harmonic.oddZeta` majorization, sharp summability for $q \ge 2$ and $q + 2s > 3$, strict positivity ($Q^{\mathrm{odd}}_{p,q} > 1 > 0$), antitonicity, and chained upper bounds via `Harmonic.oddHarmonicEulerSum`, evaluates the quadratic inner even-odd square-difference series, and proves the closed-form evaluation of $Q^{\mathrm{odd}}_{1,2m}$ ($m \ge 2$) together with explicit formulas in weights $6$ and $8$, following.

**Main declarations**

- `Harmonic.quadraticOddEulerSum`, `Harmonic.not_summable_oddHarmonic_sq_div_pow_of_lt_two`, `Harmonic.not_summable_oddHarmonic_zero_sq_div_pow_of_le_three`, `Harmonic.hasSum_oddHarmonic_zero_sq_div_pow`, `Harmonic.quadraticOddEulerSum_zero_left`, `Harmonic.quadraticOddEulerSum_zero_add_four`: quadratic odd-harmonic Euler sums, divergence thresholds, and order-zero evaluations.
- `Harmonic.oddHarmonic_le_oddZeta`, `Harmonic.summable_genHarmonic_sq_div_pow_of_lt`, `Harmonic.summable_oddHarmonic_sq_div_pow_of_lt`, `Harmonic.summable_oddHarmonic_sq_div_pow`, `Harmonic.one_lt_quadraticOddEulerSum`, `Harmonic.quadraticOddEulerSum_anti_left`, `Harmonic.quadraticOddEulerSum_anti_right`, `Harmonic.quadraticOddEulerSum_le_oddZeta_mul_oddHarmonicEulerSum`, `Harmonic.quadraticOddEulerSum_le_oddZeta_sq_mul_riemannZeta`: summability, positivity, monotonicity, and chained `Harmonic.oddZeta` bounds.
- `Harmonic.hasSum_inner_even_quad`, `Harmonic.tsum_inner_even_quad`, `Harmonic.quadraticOddEulerSum_one_two_mul`, `Harmonic.tsum_oddHarmonic_one_sq_div_pow_two_mul`, `Harmonic.quadraticOddEulerSum_one_four`, `Harmonic.tsum_oddHarmonic_one_sq_div_pow_four`, `Harmonic.quadraticOddEulerSum_one_six`, `Harmonic.tsum_oddHarmonic_one_sq_div_pow_six`: quadratic inner square-difference series and closed-form evaluations for $m \ge 2$ and $2m = 4, 6$.

**Literature-linked results**

- *theorem, close match* — Closed-form reduction of quadratic odd-harmonic Euler sums sum_{n>=1} O_n^2 / (2n)^{2m} for all m >= 1 into rational polynomials in zeta values, with explicit weight-6 and weight-8 formulas. (5 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Borwein & Girgensohn 1996; Adamchik 1997)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Bailey, Borwein & Girgensohn 1994](https://doi.org/10.1080/10586458.1994.10504573), *Experimental Evaluation of Euler Sums*; [Borwein & Girgensohn 1996](https://doi.org/10.37236/1247), *Evaluation of Triple Euler Sums*; [Adamchik 1997](https://doi.org/10.1016/s0377-0427(96)00167-7), *On Stirling numbers and Euler sums*


### Skew-Harmonic Numbers, Euler Integrals, and Alternating Euler Sums

`PaperLib.NumberTheory.Harmonic.SkewHarmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/SkewHarmonic.lean) · 20 public theorems · 2 definitions · 526 lines

Flags: 1 formalization caveat

This module develops skew-harmonic numbers $\widetilde{H}_n = \sum_{k=1}^n (-1)^{k-1}/k$, Euler integral representations for harmonic and skew-harmonic numbers, quantitative Riemann zeta tail bounds, level-two odd-numerator linear Euler sums of weight $5$, and alternating linear Euler sums $A_{p,q} = \sum_{k=0}^\infty (-1)^k H_{k+1,p} / (k + 1)^q$, following:

- skew-harmonic numbers (`Harmonic.skewHarmonic`), parity decompositions into classical harmonic differences $\widetilde{H}_{2n} = H_{2n} - H_n$ and $\widetilde{H}_{2n+1} = H_{2n+1} - H_n$, uniform bounds $0 \le \widetilde{H}_n \le 1$, positivity for $n \ge 1$, and convergence to $\log 2$;
- Euler finite integral representations (`Harmonic.harmonic_eq_integral`, `Harmonic.skewHarmonic_eq_integral`) and quantitative zeta tail estimates (`Harmonic.riemannZeta_two_re_le_genHarmonic_add_inv`, `Harmonic.genHarmonic_lt_riemannZeta_re`);
- weight-$5$ level-two odd-numerator Euler sums $T^1_{3,2}$ and $T^1_{2,3}$ via `Harmonic.hurwitzDoubleSum_eq_head_add_sum` and `Harmonic.tsum_inv_pow_mul_tsum_inv_pow_eq`;
- alternating linear Euler sums (`Harmonic.altEulerSum`), absolute summability for $p \ge 1$ and $q \ge 2$, the dyadic reduction formula expressing $A_{p,q}$ in terms of $S_{p,q}$ and $T^1_{p,q}$, and closed-form evaluations at weights $3$ and $5$.

**Main declarations**

- `Harmonic.skewHarmonic`, `Harmonic.skewHarmonic_two_mul`, `Harmonic.skewHarmonic_two_mul_add_one`, `Harmonic.skewHarmonic_nonneg`, `Harmonic.skewHarmonic_le_one`, `Harmonic.skewHarmonic_pos`, `Harmonic.tendsto_skewHarmonic_atTop`: skew-harmonic numbers, parity identities, bounds, and Mercator limit $\log 2$
- `Harmonic.harmonic_eq_integral`, `Harmonic.skewHarmonic_eq_integral`, `Harmonic.riemannZeta_two_re_le_genHarmonic_add_inv`, `Harmonic.genHarmonic_lt_riemannZeta_re`: Euler integral representations and Riemann zeta tail inequalities
- `Harmonic.oddHarmonicEulerSum_three_two`, `Harmonic.oddHarmonicEulerSum_two_three`: weight-$5$ level-two odd-numerator linear Euler sum evaluations
- `Harmonic.altEulerSum`, `Harmonic.summable_altEulerSum`, `Harmonic.altEulerSum_eq_dyadic`, `Harmonic.altEulerSum_one_two`, `Harmonic.altEulerSum_one_four`, `Harmonic.altEulerSum_two_three`, `Harmonic.altEulerSum_three_two`, `Harmonic.tsum_neg_one_pow_succ_mul_genHarmonic_div_pow`: alternating Euler sums, dyadic reduction, and closed-form weight-$3$ and weight-$5$ evaluations

**Literature-linked results**

- *theorem, exact match* — Mercator limit H_n^- -> log 2, integral representation of skew-harmonic numbers, dyadic decomposition of alternating Euler sums, and explicit weight-3 and weight-5 evaluations. (6 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Bailey, Borwein & Girgensohn 1994)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Sofo & Srivastava 2010](https://doi.org/10.1007/s11139-010-9228-3), *Identities for the harmonic numbers and binomial coefficients*; [Bailey, Borwein & Girgensohn 1994](https://doi.org/10.1080/10586458.1994.10504573), *Experimental Evaluation of Euler Sums*


### Even-Odd Square-Difference Series, Off-Diagonal Fubini, and Partial Fractions

`PaperLib.NumberTheory.Harmonic.SquareDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/SquareDifference.lean) · 32 public theorems · 2 definitions · 873 lines

This module establishes absolute Fubini summation-interchange theorems on product and sigma index types, off-diagonal sector criteria for absolute summability on $\mathbb{N} \times \mathbb{N}$, Cauchy product formulas for norm-summable and absolutely summable real families (specializing to products of odd zeta values $\lambda(a)\lambda(b)$), rational partial-fraction and divided-difference identities over arbitrary fields, and exact evaluations for first-order, squared, and even-power-weighted inner even-minus-odd square-difference series, following.

**Main declarations**

- `Harmonic.summable_abs_sigma_iff_prod`, `Harmonic.summable_right_of_prod_summable_abs`, `Harmonic.summable_left_of_prod_summable_abs`, `Harmonic.summable_tsum_snd_of_prod_summable_abs`, `Harmonic.summable_tsum_fst_of_prod_summable_abs`, `Harmonic.tsum_comm_of_prod_summable_abs`, `Harmonic.tsum_comm_of_summable_abs`: absolute summability slice projections and Fubini interchange over product and sigma types.
- `Harmonic.summable_abs_prod_of_diag_and_offDiag`, `Harmonic.summable_abs_prod_of_offDiag_zero`, `Harmonic.tsum_comm_of_offDiag_summable_abs`, `Harmonic.hasSum_prod_of_summable_abs`, `Harmonic.hasSum_prod_oddZeta`, `Harmonic.tsum_prod_oddZeta`: off-diagonal sector criteria on $\mathbb{N} \times \mathbb{N}$ and Cauchy products for absolutely summable series and odd zeta values $\lambda(a)\lambda(b)$.
- `Harmonic.one_div_pow_sub_sq_sub_one_div_pow_mul_sub_sq`, `Harmonic.one_div_pow_mul_sub_eq`, `Harmonic.one_div_pow_mul_sub_sq_eq`, `Harmonic.div_pow_sub_div_pow_div_sub`: rational partial-fraction and divided-difference identities over arbitrary fields.
- `Harmonic.even_sq_sub_odd_sq_ne_zero`, `Harmonic.summable_abs_one_div_odd_pow_mul_even_sq_sub_odd_sq`, `Harmonic.hasSum_one_div_two_mul_add_one_mul_even_sq_sub_odd_sq`, `Harmonic.tsum_one_div_two_mul_add_one_mul_even_sq_sub_odd_sq`, `Harmonic.hasSum_one_div_even_sq_sub_odd_sq`, `Harmonic.tsum_one_div_even_sq_sub_odd_sq`, `Harmonic.hasSum_one_div_even_sq_sub_odd_sq_sq`, `Harmonic.tsum_one_div_even_sq_sub_odd_sq_sq`, `Harmonic.hasSum_one_div_even_pow_mul_even_sq_sub_odd_sq`, `Harmonic.tsum_one_div_even_pow_mul_even_sq_sub_odd_sq`: absolute summability and exact sums for first-order, squared, and even-power-weighted inner even-odd square-difference series.

**Literature-linked results**

- *theorem, close match* — Double-series Fubini lemmas and closed-form evaluations of parity-separated square-difference double sums sum_{m>=1, n>=0} ((2m)^{2r} (2n+1)^s ((2m)^2 - (2n+1)^2))^{-1} in terms of odd-harmonic Euler sums and zeta values. (5 declarations; Flajolet & Salvy 1998; Borwein, Borwein & Girgensohn 1995; Spiess 1990)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*; [Borwein, Borwein & Girgensohn 1995](https://doi.org/10.1017/s0013091500019088), *Explicit evaluation of Euler sums*; [Spiess 1990](https://doi.org/10.1090/s0025-5718-1990-1023769-6), *Some identities involving harmonic numbers*


### Weighted Logarithmic Harmonic Sums and the First Stieltjes Constant

`PaperLib.NumberTheory.Harmonic.StieltjesConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/StieltjesConstant.lean) · 36 public theorems · 2 definitions · 816 lines

Flags: 1 formalization caveat

This module establishes explicit uniform discrepancy bounds and $O(1)$ asymptotics for real-cutoff, integer-cutoff, and floor-quotient harmonic sums, evaluates the logarithmic-reciprocal integral $\int_1^x \frac{\log t}{t}\,\mathrm{d}t = \frac{(\log x)^2}{2}$, defines the logarithm-weighted harmonic discrepancy sequence `Real.weightedLogHarmonicDiscrepancy` and the first Stieltjes constant $\gamma_1$ (`Real.firstStieltjesConstant`), proves convergence to $\gamma_1$ with explicit tail bound $\frac{\log N}{N}$ for $N \ge 3$ and uniform bound $\le 1$ for $N \ge 1$, proves strict negativity $\gamma_1 < 0$ together with non-$O(\log N / N)$ behavior of the unshifted discrepancy, and establishes summability and uniform $O(1)$ partial-sum bounds for quadratic reciprocal and logarithmic-moment quadratic reciprocal series $\sum_{r=1}^N \frac{(\log r)^k}{r^2}$, following.

**Main declarations**

- `Real.log_le_sum_Icc_floor_one_div`, `Real.sum_Icc_floor_one_div_le_one_add_log`, `Real.abs_sum_Icc_floor_one_div_sub_log_le`, `Real.abs_sum_Icc_one_div_sub_log_le_one`, `Real.isBigO_sum_Icc_floor_one_div_sub_log`, `Real.isBigO_sum_Icc_one_div_sub_log`, `Real.abs_sum_Icc_div_one_div_sub_log_div_le`: real-cutoff, integer-cutoff, and floor-quotient harmonic discrepancy bounds and $O(1)$ asymptotics.
- `Real.integral_log_div_eq_sq_log_div_two`, `Real.integral_log_div_natCast_eq_sq_log_div_two`, `Real.weightedLogHarmonicDiscrepancy`, `Real.firstStieltjesConstant`: integral evaluation $\int_1^x \frac{\log t}{t}\,\mathrm{d}t = \frac{(\log x)^2}{2}$, weighted harmonic discrepancy, and the first Stieltjes constant $\gamma_1$.
- `Real.strictAntiOn_log_div_Ici_three`, `Real.antitoneOn_log_div_Ici_three`, `Real.strictAntiOn_weightedLogHarmonicDiscrepancy`, `Real.tendsto_weightedLogHarmonicDiscrepancy`, `Real.firstStieltjesConstant_le_weightedLogHarmonicDiscrepancy`, `Real.sub_firstStieltjesConstant_nonneg`, `Real.weightedLogHarmonicDiscrepancy_sub_firstStieltjesConstant_le`, `Real.abs_weightedLogHarmonicDiscrepancy_sub_firstStieltjesConstant_le`, `Real.isBigO_sum_Icc_log_div_sub_sq_log_div_two_sub_firstStieltjesConstant`, `Real.isBigO_sum_Icc_log_div_sub_integral_sub_firstStieltjesConstant`, `Real.abs_weightedLogHarmonicDiscrepancy_le_one`, `Real.isBigO_sum_Icc_log_div_sub_sq_log_div_two`: monotonicity, convergence to $\gamma_1$, explicit $\frac{\log N}{N}$ tail bounds for $N \ge 3$, and uniform $O(1)$ bound for $N \ge 1$.
- `Real.firstStieltjesConstant_neg`, `Real.firstStieltjesConstant_ne_zero`, `Real.not_isBigO_sum_Icc_log_div_sub_sq_log_div_two`, `Real.not_isBigO_sum_Icc_log_div_sub_integral`: strict negativity $\gamma_1 < 0$ and refutation of $O(\log N / N)$ decay without subtracting $\gamma_1$.
- `Real.sum_Icc_one_div_sq_le_two`, `Real.isBigO_sum_Icc_one_div_sq`, `Real.summable_log_pow_div_sq`, `Real.summable_log_div_sq`, `Real.sum_Icc_log_pow_div_sq_le_tsum`, `Real.isBigO_sum_Icc_log_pow_div_sq`, `Real.sum_Icc_log_div_sq_le_one`, `Real.isBigO_sum_Icc_log_div_sq`: summability and explicit uniform $O(1)$ bounds for $\sum_{r=1}^N \frac{1}{r^2}$ and $\sum_{r=1}^N \frac{(\log r)^k}{r^2}$.

**Literature-linked results**

- *theorem, exact match* — Existence of the first Stieltjes constant gamma_1, explicit O((log N)/N) convergence rate in sum_{k&lt;=N} (log k)/k = (1/2)(log N)^2 + gamma_1 + O((log N)/N), and sharpness of the constant term. (5 declarations; Coffey 2005; Knessl & Coffey 2010; Flajolet, Gourdon & Dumas 1995)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Coffey 2005](https://doi.org/10.1016/j.jmaa.2005.06.048), *New results on the Stieltjes constants: Asymptotic and exact evaluation*; [Knessl & Coffey 2010](https://doi.org/10.1090/s0025-5718-2010-02390-7), *An effective asymptotic formula for the Stieltjes constants*; [Coffey 2014](https://doi.org/10.1216/rmj-2014-44-2-443), *Series representations for the Stieltjes constants*; [Flajolet, Gourdon & Dumas 1995](https://doi.org/10.1016/0304-3975(95)00002-e), *Mellin transforms and asymptotics: Harmonic sums*


### Finite-Rank Canonical Weierstrass Products and Root-of-$(-1)$ Decompositions

`PaperLib.NumberTheory.Harmonic.WeierstrassProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/WeierstrassProduct.lean) · 35 public theorems · 4 definitions · 755 lines

Flags: 4 formalization caveats

This module constructs the rank-$m$ canonical Weierstrass entire products $\tilde{f}_m(z)$ at negative fractional-power nodes $-k^{1/m}$ ($k \ge 1$) together with their locally uniform convergence, entireness, and zero characterizations, defines the complex $m_1$-th roots of $-1$ and the Dirichlet-node entire product $F_q(z) = \prod_{k=1}^\infty (1 + z k^{-q})$, and proves the root-of-$(-1)$ product decomposition $F_{m_1/m_2}(1) = \prod_{l=1}^{m_1} \tilde{f}_{m_2}(-\alpha_l(m_1))$ for rational exponents $m_1 / m_2 > 1$, following.

**Main declarations**

- `Complex.weierstrassElemFactor`, `Complex.finiteRankWeierstrass`: rank-$m$ Weierstrass elementary factor at $-k^{1/m}$ and canonical infinite product $\tilde{f}_m(z)$
- `Complex.differentiable_finiteRankWeierstrass`, `Complex.finiteRankWeierstrass_eq_zero_iff`, `Complex.finiteRankWeierstrass_neg_one`, `Complex.finiteRankWeierstrass_zero_ne_zero`: entireness, zero locus, and separation witnesses for $\tilde{f}_m(z)$
- `Complex.negOneRoot`, `Complex.weierstrassPowerProduct`: complex $m_1$-th roots of $-1$ and Dirichlet-node product $F_q(z) = \prod_{k=1}^\infty (1 + z k^{-q})$
- `Complex.weierstrassPowerProduct_one_eq_prod_finiteRankWeierstrass`, `Complex.weierstrassPowerProduct_one_eq_tprod_prod_negOneRoot`: root-of-$(-1)$ product decompositions for rational exponents $m_1 / m_2 > 1$

**Literature-linked results**

- *theorem, exact match* — Compactly uniform convergence, entire holomorphicity, exact zero-locus characterization, and factorization of integer-exponent power products into finite-rank Weierstrass factors. (5 declarations; Conway 1978; Andrews, Askey & Roy 1999)

**Sources**: [Whittaker & Watson 2021](https://doi.org/10.1017/9781009004091), *A course of modern analysis*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*


### The Rational Zeta and Logarithm-Zeta Subalgebras

`PaperLib.NumberTheory.Harmonic.ZetaSubalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Harmonic/ZetaSubalgebra.lean) · 34 public theorems · 2 definitions · 509 lines

This module defines the $\mathbb{Q}$-subalgebras $\mathcal{Z} = \mathbb{Q}[\mathrm{Re}\,\zeta(2), \mathrm{Re}\,\zeta(3), \dots]$ (`Harmonic.zetaSubalgebra`) and $\mathcal{Z}_{\log 2} = \mathbb{Q}[\log 2, \mathrm{Re}\,\zeta(2), \mathrm{Re}\,\zeta(3), \dots]$ (`Harmonic.zetaLogTwoSubalgebra`) of $\mathbb{R}$, following:

- generator membership for $\mathrm{Re}\,\zeta(s)$ ($s \ge 2$), odd zeta values $\lambda(s)$ (`Harmonic.oddZeta`), even powers $\pi^{2m}$, and $\log 2$, together with the inclusion $\mathcal{Z} \le \mathcal{Z}_{\log 2}$ and join characterization $\mathcal{Z}_{\log 2} = \mathbb{Q}[\log 2] \sqcup \mathcal{Z}$;
- countability of both subalgebras via cardinality bounds on countably generated $\mathbb{Q}$-subalgebras, yielding non-degeneracy witnesses $\exists x \in \mathbb{R}, x \notin \mathcal{Z}$ and $\mathcal{Z}, \mathcal{Z}_{\log 2} \neq \top$;
- subalgebra membership for classical odd-weight and diagonal linear Euler sums (`Harmonic.linearEulerSum`), level-$2$ odd-harmonic linear Euler sums (`Harmonic.oddHarmonicEulerSum`, `Harmonic.genHarmonicOddEulerSum`, `Harmonic.oddEulerSum`) including exact $\log 2$-stripped membership in $\mathcal{Z}$, mixed reciprocal series $\sum_{k=0}^\infty ((k + 1)^r (2k + 1)^s)^{-1}$, and quadratic odd-harmonic Euler sums (`Harmonic.quadraticOddEulerSum`) at even denominator exponents $2m \ge 4$.

**Main declarations**

- `Harmonic.zetaSubalgebra`, `Harmonic.zetaSubalgebra_def`, `Harmonic.zetaLogTwoSubalgebra`, `Harmonic.zetaLogTwoSubalgebra_def`: the rational zeta and logarithm-zeta subalgebras of $\mathbb{R}$
- `Harmonic.riemannZeta_add_two_re_mem_zetaSubalgebra`, `Harmonic.riemannZeta_re_mem_zetaSubalgebra`, `Harmonic.oddZeta_mem_zetaSubalgebra`, `Harmonic.pi_sq_mem_zetaSubalgebra`, `Harmonic.pi_pow_two_mul_mem_zetaSubalgebra`, `Harmonic.zetaSubalgebra_le_zetaLogTwoSubalgebra`, `Harmonic.log_two_mem_zetaLogTwoSubalgebra`: generator membership, even powers of $\pi$, and subalgebra inclusion
- `Harmonic.countable_zetaSubalgebra`, `Harmonic.countable_zetaLogTwoSubalgebra`, `Harmonic.exists_not_mem_zetaSubalgebra`, `Harmonic.exists_not_mem_zetaLogTwoSubalgebra`, `Harmonic.zetaSubalgebra_ne_top`, `Harmonic.zetaLogTwoSubalgebra_ne_top`: countability and properness witnesses
- `Harmonic.linearEulerSum_one_two_mul_mem_zetaSubalgebra`, `Harmonic.linearEulerSum_odd_weight_mem_zetaSubalgebra`, `Harmonic.linearEulerSum_diag_mem_zetaSubalgebra`, `Harmonic.oddEulerSum_diag_mem_zetaSubalgebra`, `Harmonic.oddHarmonicEulerSum_one_two_mul_mem_zetaSubalgebra`, `Harmonic.genHarmonicOddEulerSum_one_two_mul_add_log_two_mem_zetaSubalgebra`, `Harmonic.genHarmonicOddEulerSum_one_two_mul_mem_zetaLogTwoSubalgebra`, `Harmonic.oddEulerSum_one_two_mul_sub_log_two_mem_zetaSubalgebra`, `Harmonic.oddEulerSum_one_two_mul_mem_zetaLogTwoSubalgebra`, `Harmonic.quadraticOddEulerSum_one_two_mul_mem_zetaSubalgebra`: Euler-sum membership in $\mathcal{Z}$ and $\mathcal{Z}_{\log 2}$

**Literature-linked results**

- *theorem, exact match* — Countability and properness of Q[zeta(2), zeta(3), ...][log 2] in R together with algebraic closure of odd-weight linear, diagonal, odd-harmonic, and quadratic Euler sums inside the zeta and zeta-log-2 Q-algebras. (7 declarations; Hoffman 1997; Zagier 1994; Ihara, Kaneko & Zagier 2006; Flajolet & Salvy 1998)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Zagier 1994](https://doi.org/10.1007/978-3-0348-9112-7_23), *Values of Zeta Functions and Their Applications*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Flajolet & Salvy 1998](https://doi.org/10.1080/10586458.1998.10504356), *Euler Sums and Contour Integral Representations*


