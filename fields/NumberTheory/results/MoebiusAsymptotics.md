# Moebius Asymptotics

Area `PaperLib.NumberTheory.MoebiusAsymptotics` of DeepMind's PaperLib: 7 modules, 66 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 13 | Mertens Asymptotics and Euler's Conditional Reciprocal Möbius Series |
| `DavenportSeries` | 4 | Davenport's Uniform Sawtooth Series for the Möbius Function |
| `ExpSum` | 22 | Vaughan's Identity for the Möbius Function and Minor-Arc Exponential Sums |
| `LittlewoodRH` | 5 | Littlewood's Equivalence Between the Riemann Hypothesis and the Mertens Bound |
| `SawtoothApproximation` | 10 | Fourier Approximation of $\widetilde{B}_1$ and Davenport's Dyadic Block Bound |
| `SiegelWalfisz` | 11 | The Siegel–Walfisz Theorem for the Möbius Function |
| `UniformExpSum` | 1 | Davenport's Uniform Bound for the Möbius Exponential Sum |

### Mertens Asymptotics and Euler's Conditional Reciprocal Möbius Series

`PaperLib.NumberTheory.MoebiusAsymptotics.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/Basic.lean) · 13 public theorems · 1 definitions · 1,410 lines

This module establishes the classical de la Vallée Poussin asymptotic bounds for the canonical Mertens summatory function `PaperLib.ArithmeticFunction.mertens` ($M(x) = \sum_{1 \le n \le x} \mu(n)$) and deduces Euler's conditional series convergence $\sum_{n=1}^{\infty} \mu(n)/n = 0$ with arbitrary polylogarithmic tail decay:

1. **Reciprocal Möbius partial sums**: defines `ArithmeticFunction.moebiusRecipPartialSum` together with unfolding, base values, and successor recursion (`moebiusRecipPartialSum 1 = 1`), reusing `PaperLib.ArithmeticFunction.mertens` from `PaperLib.NumberTheory.ArithmeticFunction.Mertens.Basic`.
2. **Bounded-function truncated Perron error**: proves `exists_perron_bounded_error_log`, giving an $O(y \log y / T)$ truncation bound at $y = N + 1 / 2$ and $c = 1 + 1 / \log y$ for any sequence $f : \mathbb{N} \to \mathbb{C}$ with $\lVert f(n) \rVert \le 1$.
3. **Logarithmic upper bound for $\zeta(s)^{-1}$ on the zero-free strip**: proves `exists_inv_riemannZeta_zeroFree_bound` via Landau's local log-derivative decomposition on a constant-radius disk of radius $1 / 2$ centered at $(1 + 1/16) + i t$, yielding $\lVert \zeta(s)^{-1} \rVert \ll \log(\lvert \mathrm{Im}(s) \rvert + 4) + 2$ inside the zero-free region (away from $s = 1$).
4. **Mertens asymptotic bounds**: shifts the truncated Perron contour into the zero-free strip to prove `exists_mertens_exp_bound` ($\lvert M(x) \rvert \le C\,x\,\exp(-c\sqrt{\log x})$) and `exists_mertens_poly_bound` ($\lvert M(x) \rvert \le C\,x / (\log x)^A$).
5. **Euler / PNT conditional series and tail decay**: uses the Cauchy condensation test for $\sum (n (\log n)^2)^{-1}$, discrete Abel summation for $\sum_{n \le N} \mu(n) n^{-\sigma}$ on $\sigma \in [1, 2]$, dominated convergence as $\sigma \to 1^+$, and tail estimation to prove `tendsto_moebiusRecipPartialSum` ($\sum_{n=1}^{\infty} \mu(n) / n = 0$) and `exists_moebiusRecipPartialSum_poly_bound` ($\lvert \sum_{n=1}^N \mu(n) / n \rvert \le C / (\log N)^A$).

**Main declarations**

- `ArithmeticFunction.moebiusRecipPartialSum`, `ArithmeticFunction.moebiusRecipPartialSum_def`, `ArithmeticFunction.moebiusRecipPartialSum_zero`, `ArithmeticFunction.moebiusRecipPartialSum_one`, `ArithmeticFunction.moebiusRecipPartialSum_succ`: partial sums of $\sum \mu(n) / n$.
- `ArithmeticFunction.exists_perron_bounded_error_log`: truncated Perron error $O(y \log y / T)$ for uniformly bounded sequences.
- `ArithmeticFunction.exists_inv_riemannZeta_zeroFree_bound`, `ArithmeticFunction.exists_norm_inv_riemannZeta_zeroFree_bound`: $O(\log(\lvert t \rvert + 4))$ bound for $\lVert (s - 1)\,\zeta_1(s)^{-1} \rVert$ and $\lVert \zeta(s)^{-1} \rVert$ in the zero-free region.
- `ArithmeticFunction.exists_mertens_exp_bound`, `ArithmeticFunction.exists_mertens_poly_bound`: de la Vallée Poussin exponential and polylogarithmic Mertens bounds on canonical `PaperLib.ArithmeticFunction.mertens`.
- `ArithmeticFunction.summable_one_div_mul_log_sq`, `ArithmeticFunction.exists_moebiusRecipPartialSum_poly_bound`, `ArithmeticFunction.tendsto_moebiusRecipPartialSum`, `ArithmeticFunction.tendsto_sum_Icc_moebius_div`: Euler's conditional series limit $\sum_{n=1}^{\infty} \mu(n) / n = 0$ and polylogarithmic tail decay.

**Sources**: [Walfisz 1936](https://doi.org/10.1007/bf01218882), *Zur additiven Zahlentheorie. II.*; [Ng 2004](https://doi.org/10.1112/s0024611504014741), *The distribution of the summatory function of the Möbius function*; [Odlyzko & te Riele 1985](https://doi.org/10.1515/crll.1985.357.138), *Disproof of the Mertens conjecture*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Jameson 2003](https://doi.org/10.1017/cbo9781139164986), *The Prime Number Theorem*


### Davenport's Uniform Sawtooth Series for the Möbius Function

`PaperLib.NumberTheory.MoebiusAsymptotics.DavenportSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/DavenportSeries.lean) · 4 public theorems · 2 definitions · 1,226 lines

This module completes the proof of Davenport's (1937) uniform convergence theorem for the Möbius sawtooth series $\sum_{k=1}^{\infty} (\mu(k) / k)\,\widetilde{B}_1(k\theta)$ on top of the uniform dyadic block bound in `PaperLib.NumberTheory.MoebiusAsymptotics.SawtoothApproximation`:

1. **Uniform Cauchy convergence**: chains dyadic blocks from `Real.exists_abs_sum_Ioc_moebius_div_periodicBernoulli_le` against $\sum j^{-2} < \infty$ to establish uniform convergence of the partial sums $\sum_{k=1}^N (\mu(k)/k)\,\widetilde{B}_1(k\theta)$ on $\mathbb{R}$ to a $1$-periodic limit function.
2. **Continuity of the limit**: proves continuity at irrational multiples and at every rational point $\theta_0 = a/q$ via splitting into $q \nmid k$ (continuous) and $q \mid k$ (controlled by `ArithmeticFunction.tendsto_sum_Icc_moebius_coprime_div`).
3. **Fourier limit identification**: computes the Fourier coefficients of the partial sums via divisor-sum Möbius cancellation, passes to the uniform limit, and applies `ContinuousMap.eq_zero_of_forall_fourierCoeff_eq_zero` to prove `Real.tendstoUniformly_moebius_div_periodicBernoulli_one`, `Real.tendsto_sum_Icc_moebius_div_periodicBernoulli_one`, and concrete evaluation witnesses at $\theta = 0$ and $\theta = 1/4$.

**Main declarations**

- `Real.tendstoUniformly_moebius_div_periodicBernoulli_one`: uniform convergence of $\sum_{k=1}^N (\mu(k)/k)\,\widetilde{B}_1(k\theta)$ to $-\sin(2\pi\theta)/\pi$ on $\mathbb{R}$.
- `Real.tendsto_sum_Icc_moebius_div_periodicBernoulli_one`: pointwise conditional convergence for every $\theta \in \mathbb{R}$.
- `Real.sum_Icc_moebius_div_periodicBernoulli_one_zero`, `Real.tendsto_sum_Icc_moebius_div_periodicBernoulli_one_quarter`: concrete evaluation witnesses at $\theta = 0$ and $\theta = 1/4$.

**Sources**: [Davenport 1937](https://doi.org/10.1093/qmath/os-8.1.8), *On Some Infinite Series Involving Arithmetical Functions*; [Davenport 1937](https://doi.org/10.1093/qmath/os-8.1.313), *On some infinite series involving arithmetical functions (II)*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*


### Vaughan's Identity for the Möbius Function and Minor-Arc Exponential Sums

`PaperLib.NumberTheory.MoebiusAsymptotics.ExpSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/ExpSum.lean) · 22 public theorems · 7 definitions · 1,421 lines

Flags: 5 formalization caveats

This module develops Vaughan's algebraic decomposition for the Möbius function $\mu$ and applies it to obtain unconditional rational-approximation and minor-arc cancellation estimates for the Möbius exponential sum $M(N; \alpha) = \sum_{1 \le n \le N} \mu(n)\,e(n\alpha)$:

1. **Vaughan's algebraic and summatory decomposition for $\mu$**: defines the Type I Vaughan convolution weight `ArithmeticFunction.moebiusVaughanA`, proves pointwise divisor-count and support bounds (`ArithmeticFunction.abs_moebiusVaughanA_le_card_divisors`, `ArithmeticFunction.moebiusVaughanA_eq_zero_of_gt`), establishes the algebraic ring identity `ArithmeticFunction.moebius_eq_vaughan_decomp_two` ($\mu = M_U + M_V - a^{\mu}_{U,V} * \mathbf{1} + b_V * R_U$), and derives the four-piece complex summatory decomposition `ArithmeticFunction.sum_Icc_moebius_mul_eq_vaughan`.
2. **Möbius exponential sum and basic API**: defines `CircleMethod.moebiusExpSum` together with unfolding, vanishing for $N < 1$, evaluation at $\alpha = 0$, $1$-periodicity, and continuity.
3. **Vaughan's rational-approximation estimate**: proves `CircleMethod.norm_moebiusExpSum_le_of_rat_approx` at $U = V = N^{1/3}$ via dyadic Cauchy--Schwarz dispersion for both Type I (using divisor mean-square bounds) and Type II (using $|\mu(r)| \le 1$) sums, giving the saving $O\bigl((1 + \log N)^4 (N q^{-1/2} + N^{5/6} + N^{1/2} q^{1/2})\bigr)$.
4. **Minor-arc cancellation and non-vacuity**: proves `CircleMethod.norm_moebiusExpSum_le_of_mem_minorArcs` on `CircleMethod.minorArcs Q K` and exhibits a concrete non-vacuity witness `CircleMethod.exists_mem_minorArcs_norm_moebiusExpSum_le` at $(N, Q, K, \alpha) = (2, 1, 3, 1/2)$.

**Main declarations**

- `ArithmeticFunction.moebiusVaughanA`, `ArithmeticFunction.moebiusVaughanA_def`, `ArithmeticFunction.moebiusVaughanA_apply`, `ArithmeticFunction.abs_moebiusVaughanA_le_card_divisors`, `ArithmeticFunction.moebiusVaughanA_eq_zero_of_gt`: Type I Vaughan weight $M_U * M_V$ for $\mu$.
- `ArithmeticFunction.moebius_eq_vaughan_decomp_two`: two-parameter Vaughan algebraic identity for `moebius` in `ArithmeticFunction ℝ`.
- `ArithmeticFunction.moebiusSumZero`, `ArithmeticFunction.moebiusSumTruncTwo`, `ArithmeticFunction.moebiusSumTypeI`, `ArithmeticFunction.moebiusSumTypeII`, `ArithmeticFunction.sum_Icc_moebius_mul_eq_vaughan`: four-piece complex summatory Vaughan identity for $\mu$.
- `CircleMethod.moebiusExpSum`, `CircleMethod.moebiusExpSum_def`, `CircleMethod.moebiusExpSum_of_lt_one`, `CircleMethod.moebiusExpSum_zero_freq`, `CircleMethod.moebiusExpSum_periodic`, `CircleMethod.continuous_moebiusExpSum`: Möbius exponential sum and basic analytical properties.
- `CircleMethod.norm_moebiusExpSum_le_of_rat_approx`: rational-approximation estimate for `CircleMethod.moebiusExpSum`.
- `CircleMethod.norm_moebiusExpSum_le_of_mem_minorArcs`, `CircleMethod.exists_mem_minorArcs_norm_moebiusExpSum_le`: unconditional minor-arc cancellation and non-vacuity witness.

**Sources**: [Vaughan 1975](https://doi.org/10.1112/jlms/s2-10.2.153), *Mean Value Theorems in Prime Number Theory*; [Davenport 1937](https://doi.org/10.1093/qmath/os-8.1.313), *On some infinite series involving arithmetical functions (II)*; [Green & Tao 2012](https://doi.org/10.4007/annals.2012.175.2.3), *The Möbius function is strongly orthogonal to nilsequences*; [Liu & Sarnak 2015](https://doi.org/10.1215/00127094-2916213), *The Möbius function and distal flows*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*


### Littlewood's Equivalence Between the Riemann Hypothesis and the Mertens Bound

`PaperLib.NumberTheory.MoebiusAsymptotics.LittlewoodRH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/LittlewoodRH.lean) · 5 public theorems · 0 definitions · 781 lines

This module establishes Littlewood's (1912) equivalence between `RiemannHypothesis` and the polynomial Mertens bound $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ for all $\varepsilon > 0$ on the canonical Mertens function `PaperLib.ArithmeticFunction.mertens`:

1. **Conditional reciprocal zeta growth under RH**: assuming `RiemannHypothesis`, constructs a holomorphic logarithm of $\zeta$ on disks centered at $10 + i t$ ($\lvert t \rvert \ge 20$), combines Landau-style local bounds on the unit disk with Borel–Carathéodory and Hadamard's three-lines theorem (`Complex.HadamardThreeLines.norm_le_interp_of_mem_verticalClosedStrip'`) followed by a convexity power absorption trick to prove $\lVert (s - 1)\,\zeta_1(s)^{-1} \rVert \le C_\eta (1 + \lvert \mathrm{Im}(s) \rvert)^{\eta / 4}$ uniformly on $1/2 + \eta/2 \le \mathrm{Re}(s) \le 2$ ($0 < \eta \le 1/4$).
2. **Forward implication ($\rightarrow$) and full equivalences**: shifts the truncated Perron contour (`exists_perron_bounded_error_log` and `norm_vertical_integral_shift_simple_pole_one`) to $\mathrm{Re}(s) = 1/2 + \eta/2$ with height $T = y^{1/2}$ and absorbs $\log y$ into $y^{3\eta/8}$ to establish `mertens_isBigO_of_riemannHypothesis`, and combines with `ArithmeticFunction.riemannHypothesis_of_forall_pos_mertens_isBigO` to obtain `riemannHypothesis_iff_mertens_isBigO` and `riemannHypothesis_iff_norm_mertens_le`.

**Main declarations**

- `ArithmeticFunction.exists_inv_riemannZeta_bound_of_riemannHypothesis` and `ArithmeticFunction.exists_norm_inv_riemannZeta_bound_of_riemannHypothesis`: conditional $O_\eta((1 + \lvert t \rvert)^{\eta / 4})$ bounds for $\zeta_1(s)^{-1}$ and $\zeta(s)^{-1}$ on vertical strips $1/2 + \eta / 2 \le \mathrm{Re}(s) \le 2$ under `RiemannHypothesis`.
- `ArithmeticFunction.mertens_isBigO_of_riemannHypothesis`: forward implication from `RiemannHypothesis` to `mertens =O[Filter.atTop] fun x ↦ x ^ (1 / 2 + ε)`.
- `ArithmeticFunction.riemannHypothesis_iff_mertens_isBigO` and `ArithmeticFunction.riemannHypothesis_iff_norm_mertens_le`: Littlewood's asymptotic and explicit-constant equivalences for `RiemannHypothesis`.

**Sources**: [Odlyzko & te Riele 1985](https://doi.org/10.1515/crll.1985.357.138), *Disproof of the Mertens conjecture*; [Ng 2004](https://doi.org/10.1112/s0024611504014741), *The distribution of the summatory function of the Möbius function*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Jameson 2003](https://doi.org/10.1017/cbo9781139164986), *The Prime Number Theorem*


### Fourier Approximation of $\widetilde{B}_1$ and Davenport's Dyadic Block Bound

`PaperLib.NumberTheory.MoebiusAsymptotics.SawtoothApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/SawtoothApproximation.lean) · 10 public theorems · 3 definitions · 1,343 lines

This module develops truncated Fourier approximations to the first periodic Bernoulli function $\widetilde{B}_1$ and proves Davenport's (1937) uniform dyadic block estimate for the Möbius sawtooth series:

1. **Truncated Fourier approximations to $\widetilde{B}_1$**: defines the odd $1$-periodic trigonometric polynomial `Real.sawtoothFourierPartial` and establishes both the Fejér–Dirichlet decay estimate $\lvert \widetilde{B}_1(t) - S_M(t) \rvert \le (2\,M\,\lVert t \rVert)^{-1}$ for $0 < \lVert t \rVert$ and the uniform Gibbs bound $\lvert \widetilde{B}_1(t) - S_M(t) \rvert \le 2$.
2. **Davenport's dyadic block estimate**: proves `Real.exists_abs_sum_Ioc_moebius_div_periodicBernoulli_le`, bounding dyadic blocks $\sum_{M < k \le N} (\mu(k)/k)\,\widetilde{B}_1(k\theta)$ by $O((\log K)^{-2})$ uniformly in $\theta \in \mathbb{R}$, treating minor arcs via Fourier smoothing, pigeonhole counting of small fractional parts, and `CircleMethod.exists_norm_moebiusExpSum_poly_bound`, and major arcs via piecewise affine Abel summation against `ArithmeticFunction.exists_moebius_ap_poly_bound`.

**Main declarations**

- `Real.sawtoothFourierPartial`, `Real.sawtoothFourierPartial_def`, `Real.sawtoothFourierPartial_zero`, `Real.sawtoothFourierPartial_neg`, `Real.sawtoothFourierPartial_add_intCast`, `Real.sawtoothFourierPartial_add_one`, `Real.sawtoothFourierPartial_periodic`, `Real.continuous_sawtoothFourierPartial`: Fourier partial sums of $\widetilde{B}_1$ and basic properties.
- `Real.abs_periodicBernoulli_one_sub_sawtoothFourierPartial_le_inv`, `Real.abs_periodicBernoulli_one_sub_sawtoothFourierPartial_le`: distance-dependent and uniform approximation estimates for $\widetilde{B}_1$.
- `Real.exists_abs_sum_Ioc_moebius_div_periodicBernoulli_le`: Davenport's uniform dyadic block estimate.

**Sources**: [Davenport 1937](https://doi.org/10.1093/qmath/os-8.1.313), *On some infinite series involving arithmetical functions (II)*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### The Siegel–Walfisz Theorem for the Möbius Function

`PaperLib.NumberTheory.MoebiusAsymptotics.SiegelWalfisz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/SiegelWalfisz.lean) · 11 public theorems · 1 definitions · 1,482 lines

Flags: 1 formalization caveat

This module proves the Siegel–Walfisz bounds for $\mu$ twisted by Dirichlet characters, on coprime integers, and in arithmetic progressions, plus $\sum_{\gcd(n, q) = 1} \mu(n) / n = 0$:

1. **Twisted Möbius sums**: `moebiusTwistSum`, unfolding, and norm bounds.
2. **Reciprocal $L$-function bound**: `exists_norm_inv_LFunction_zeroFree_siegel`.
3. **Twisted Siegel–Walfisz bound**: `exists_moebiusTwistSum_exp_bound`.
4. **Coprime, progression, and series limits**: `exists_moebiusCoprime_exp_bound`, `exists_moebius_ap_exp_bound`, polylogarithmic bounds, and `tendsto_sum_Icc_moebius_coprime_div`.

**Main declarations**

- `ArithmeticFunction.moebiusTwistSum`, `moebiusTwistSum_def`, `moebiusTwistSum_natCast`, `moebiusTwistSum_eq_zero_of_lt_one`, `norm_moebiusTwistSum_le_self`, `exists_norm_inv_LFunction_zeroFree_siegel`, `exists_moebiusTwistSum_exp_bound`, `exists_moebiusCoprime_exp_bound`, `exists_moebius_ap_exp_bound`, `exists_moebius_ap_poly_bound`, `exists_moebius_coprime_poly_bound`, `tendsto_sum_Icc_moebius_coprime_div`.

**Sources**: [Walfisz 1936](https://doi.org/10.1007/bf01218882), *Zur additiven Zahlentheorie. II.*; [Siegel 1935](https://doi.org/10.4064/aa-1-1-83-86), *Über die Classenzahl quadratischer Zahlkörper*; [Goldstein 1970](https://doi.org/10.1090/s0002-9947-1970-0274416-6), *A Generalization of the Siegel-Walfisz Theorem*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*


### Davenport's Uniform Bound for the Möbius Exponential Sum

`PaperLib.NumberTheory.MoebiusAsymptotics.UniformExpSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MoebiusAsymptotics/UniformExpSum.lean) · 1 public theorems · 0 definitions · 450 lines

This module formalizes Davenport's (1937) uniform polylogarithmic cancellation bound for the Möbius exponential sum $M(X; \alpha) = \sum_{1 \le n \le X} \mu(n)\,e(n\alpha)$ across all real frequencies $\alpha \in \mathbb{R}$. Combining Vaughan's bilinear minor-arc estimate `CircleMethod.norm_moebiusExpSum_le_of_rat_approx` with the Siegel–Walfisz theorem in arithmetic progressions (`ArithmeticFunction.exists_moebius_ap_poly_bound`) and discrete Abel summation on major arcs yields `CircleMethod.exists_norm_moebiusExpSum_poly_bound`: for every $A \in \mathbb{R}$, there exists $C > 0$ such that $\lVert M(X; \alpha) \rVert \le C\,X / (\log X)^A$ uniformly for all $X \ge 3$ and $\alpha \in \mathbb{R}$.

**Main declarations**

- `CircleMethod.exists_norm_moebiusExpSum_poly_bound`: uniform polylogarithmic saving for `CircleMethod.moebiusExpSum` across all frequencies $\alpha \in \mathbb{R}$.

**Sources**: [Davenport 1937](https://doi.org/10.1093/qmath/os-8.1.313), *On some infinite series involving arithmetical functions (II)*; [Vaughan 1975](https://doi.org/10.1112/jlms/s2-10.2.153), *Mean Value Theorems in Prime Number Theory*; [Green & Tao 2012](https://doi.org/10.4007/annals.2012.175.2.3), *The Möbius function is strongly orthogonal to nilsequences*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


