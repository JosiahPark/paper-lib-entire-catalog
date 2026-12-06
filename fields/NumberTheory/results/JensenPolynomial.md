# Jensen Polynomial

Area `PaperLib.NumberTheory.JensenPolynomial` of DeepMind's PaperLib: 21 modules, 319 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AppellHermite` | 22 | Finite Differences, Appell Polynomials, and Scaled Hermite Polynomials |
| `Basic` | 42 | Univariate Hyperbolic Polynomials and Jensen Polynomials |
| `DifferentialOperator` | 11 | Hermite--Poulain Linear and Benz Quadratic Differential Operators |
| `HermiteLimit` | 10 | Appell--Hermite Scaling Limits and Eventual Hyperbolicity of Jensen Polynomials |
| `LaplaceSaddle` | 21 | One-Dimensional Gaussian Moments and Perturbed Laplace Saddle-Window Bounds |
| `ModularCumulants` | 5 | Modular-Form Cumulant Asymptotics, Hermite Limits, and Eventual Hyperbolicity |
| `ModularHankel` | 10 | All-Orders Hankel Saddle-Point Asymptotics for Weakly Holomorphic Modular Forms |
| `ModularSaddle` | 9 | Analytic Carrier and Minor-Arc Bounds for Weakly Holomorphic Modular Forms |
| `ModularShift` | 20 | Modular-Form Shift and Scale Sequences and Binomial Remainder Bounds |
| `PartitionJensen` | 16 | Partition Jensen Polynomials, Hardy--Ramanujan Asymptotics, and Modular Instantiations |
| `PolarGaussianSaddle` | 8 | Universal Polar Gaussian Saddle Integral and Hankel Coefficients |
| `PolyaCriterion` | 3 | Polya's Hyperbolicity Criterion for the Riemann Hypothesis |
| `PolyaEffective` | 4 | Polya's Hyperbolicity Criterion and Unconditional Hyperbolicity for $1 \le d \le 8$ |
| `SaddlePointXi` | 51 | Saddle-Point Parameters and Rational Asymptotic Coefficients for Riemann's $F(x)$ |
| `SectorOperator` | 17 | Low-Height Positivity of $\xi(s)$, Sector Differential Operators, and Hurwitz Closedness |
| `ThetaAsymptotics` | 4 | All-Orders Saddle-Point Asymptotics for Riemann's Theta Moment $F(x)$ |
| `ThetaWindow` | 9 | Saddle-Point Window Localization and Phase Taylor Expansion for $F(x)$ |
| `XiAsymptotics` | 21 | Saddle-Point and Stirling Asymptotics for Riemann Xi Moments |
| `XiHermiteLimit` | 4 | Hermite Convergence and Eventual Hyperbolicity for Riemann Xi Jensen Polynomials |
| `XiMoments` | 19 | Taylor Moments $\gamma(n)$ of the Completed Riemann Zeta Function at $s = 1/2$ |
| `XiSaddleSmooth` | 13 | Smooth Saddle-Point Derivative Calculus for Riemann Xi Moments |

### Finite Differences, Appell Polynomials, and Scaled Hermite Polynomials

`PaperLib.NumberTheory.JensenPolynomial.AppellHermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/AppellHermite.lean) · 22 public theorems · 3 definitions · 632 lines

This module develops the algebraic and generating-function foundations for Appell--Jensen polynomials $H_{F, m}(X)$ and the monic Gaussian-scaled Hermite polynomials $H_d(X)$:

1. **Finite-difference vanishing and leading factorial law (`sum_alternating_choose_add_pow_eq_zero`, `sum_alternating_choose_add_pow_self`)**: For every $k, m, i \in \mathbb{N}$, $$\sum_{r=0}^m (-1)^r \binom{m}{r} (k + r)^i = \begin{cases} 0 & \text{if } i &lt; m, \\ (-1)^m m! & \text{if } i = m. \end{cases}$$
2. **Appell polynomials (`Polynomial.appellJensenPoly`)**: For $F(t) = \sum_{i \ge 0} c_i t^i \in R\llbracket t \rrbracket$, $H_{F, m}(X) = m! \sum_{k=0}^m (-1)^{m-k} c_{m-k} X^k / k!$ satisfies the formal generating identity $F(-t)\,e^{X t} = \sum_{m \ge 0} H_{F, m}(X) t^m / m!$.
3. **Scaled Hermite polynomials (`Polynomial.jensenHermite`)**: Specializing to $F(t) = e^{-t^2}$ gives the monic orthogonal polynomials $H_d(X) = (\sqrt{2})^d \mathrm{He}_d(X / \sqrt{2})$ with convergent generating series $\sum_{d=0}^\infty H_d(x) t^d / d! = e^{-t^2 + x t}$, degree $d$, separability, and hyperbolicity.

**Main declarations**

- `Polynomial.sum_alternating_choose_add_pow_eq_zero`, `Polynomial.sum_alternating_choose_add_pow_self`
- `Polynomial.appellJensenPoly`, `Polynomial.appellJensenPoly_def`, `Polynomial.powerSeries_mul_exp_eq_appellJensenPoly`
- `Polynomial.gaussianPowerSeries`, `Polynomial.jensenHermite`, `Polynomial.jensenHermite_def`, `Polynomial.appellJensenPoly_gaussianPowerSeries_eq_jensenHermite`
- `Polynomial.hasSum_jensenHermite_generating`, `Polynomial.isHyperbolic_jensenHermite`, `Polynomial.separable_jensenHermite`

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on Entire Functions*; [Appell 1880](https://doi.org/10.24033/asens.186), *Sur une classe de polynômes*; [Jensen 1913](https://doi.org/10.1007/bf02422380), *Recherches sur la théorie des équations*; [Pólya & Schur 1914](https://doi.org/10.1515/crll.1914.144.89), *Über zwei Arten von Faktorenfolgen in der Theorie der algebraischen Gleichungen*; [Craven & Csordas 1989](https://doi.org/10.2140/pjm.1989.136.241), *Jensen polynomials and the Turán and Laguerre inequalities*


### Univariate Hyperbolic Polynomials and Jensen Polynomials

`PaperLib.NumberTheory.JensenPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/Basic.lean) · 42 public theorems · 3 definitions · 840 lines

Flags: 1 formalization caveat

This module develops the foundational algebraic and analytic theory of univariate real-rooted (*hyperbolic*) polynomials and Jensen polynomials attached to sequences:

1. **Univariate hyperbolicity (`Polynomial.IsHyperbolic`)**: A nonzero real polynomial $P \in \mathbb{R}[X]$ is *hyperbolic* if all of its complex zeros lie on the real line (`z.im = 0`), equivalently if $P \ne 0$ and `P.Splits` over $\mathbb{R}$. We prove closure under nonzero scalar multiplication, negation, affine variable substitution, differentiation (Rolle / Gauss--Lucas), polynomial reversal (`Polynomial.reflect`), and sign alternation across $d + 1$ ordered real sample points (`isHyperbolic_of_sign_alternation`), together with eventual hyperbolicity under coefficient convergence to a separable hyperbolic limit (`eventually_isHyperbolic_of_tendsto_coeff`).
2. **Jensen polynomials (`Polynomial.jensenPoly`, `Polynomial.renormalizedJensenPoly`)**: For any semiring-valued sequence $\alpha : \mathbb{N} \to R$, degree $d \in \mathbb{N}$, and shift $n \in \mathbb{N}$, $$J_\alpha^{d, n}(X) = \sum_{j=0}^d \binom{d}{j} \alpha(n + j) X^j.$$ We establish its coefficient, evaluation, derivative ($\frac{d}{dX} J_\alpha^{d+1, n}(X) = (d+1) \, J_\alpha^{d, n+1}(X)$), and reflected derivative ($\frac{d}{dX} \mathrm{reflect}_{d+1}(J_\alpha^{d+1, n})(X) = (d+1) \, \mathrm{reflect}_d(J_\alpha^{d, n})(X)$) identities, downward degree descent of hyperbolicity at fixed shift $n$, and the centered affine renormalization $\widehat{J}_\alpha^{d, n}(X)$.

**Main declarations**

- `Polynomial.IsHyperbolic`, `Polynomial.isHyperbolic_def`, `Polynomial.isHyperbolic_iff_ne_zero_and_splits`
- `Polynomial.IsHyperbolic.derivative`, `Polynomial.IsHyperbolic.comp_affine`, `Polynomial.IsHyperbolic.reflect`
- `Polynomial.isHyperbolic_of_sign_alternation`, `Polynomial.eventually_isHyperbolic_of_tendsto_coeff`
- `Polynomial.jensenPoly`, `Polynomial.jensenPoly_def`, `Polynomial.derivative_jensenPoly`, `Polynomial.derivative_reflect_jensenPoly`, `Polynomial.IsHyperbolic.jensenPoly_of_le`
- `Polynomial.renormalizedJensenPoly`, `Polynomial.renormalizedJensenPoly_def`

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Jensen 1913](https://doi.org/10.1007/bf02422380), *Recherches sur la théorie des équations*; [Pólya & Schur 1914](https://doi.org/10.1515/crll.1914.144.89), *Über zwei Arten von Faktorenfolgen in der Theorie der algebraischen Gleichungen*; [Craven & Csordas 1989](https://doi.org/10.2140/pjm.1989.136.241), *Jensen polynomials and the Turán and Laguerre inequalities*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*


### Hermite--Poulain Linear and Benz Quadratic Differential Operators

`PaperLib.NumberTheory.JensenPolynomial.DifferentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/DifferentialOperator.lean) · 11 public theorems · 2 definitions · 526 lines

This module proves real-rootedness preservation for first-order Hermite--Poulain operators $(1 + r \frac{d}{dX}) P$ and second-order Benz--Chasse operators $(1 + 2 r c \frac{d}{dX} + r^2 \frac{d^2}{dX^2}) P$ on univariate hyperbolic polynomials:

1. **First-order preservation (`Polynomial.IsHyperbolic.linDiffOp`)**: For every $r \in \mathbb{R}$, if $P \in \mathbb{R}[X]$ is hyperbolic, then $P + r P'$ is hyperbolic of the same degree.
2. **Benz's 1934 quadratic operator theorem (`Polynomial.IsHyperbolic.quadDiffOp`)**: If $P \in \mathbb{R}[X]$ is hyperbolic of degree at most $d$ and $c^2 \ge 1 - 1 / d$, then $P + 2 r c P' + r^2 P''$ is hyperbolic for every $r \in \mathbb{R}$.
3. **Sharpness of $c^2 \ge 1 - 1 / d$ (`Polynomial.not_isHyperbolic_quadDiffOp_X_pow`)**: For every $d \ge 2$ and $c^2 < 1 - 1 / d$, applying $1 + 2 c \frac{d}{dX} + \frac{d^2}{dX^2}$ to $X^d$ produces a strictly non-real conjugate pair of roots.

**Main declarations**

- `Polynomial.linDiffOp`, `Polynomial.linDiffOp_def`, `Polynomial.IsHyperbolic.linDiffOp`
- `Polynomial.quadDiffOp`, `Polynomial.quadDiffOp_def`, `Polynomial.IsHyperbolic.quadDiffOp`
- `Polynomial.not_isHyperbolic_quadDiffOp_X_pow`

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on Entire Functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Benz 1934](https://doi.org/10.1007/bf01292721), *Über lineare, verschiebungstreue Funktionaloperationen und die Nullstellen ganzer Funktionen*; [Pólya & Schur 1914](https://doi.org/10.1515/crll.1914.144.89), *Über zwei Arten von Faktorenfolgen in der Theorie der algebraischen Gleichungen*; [Jensen 1913](https://doi.org/10.1007/bf02422380), *Recherches sur la théorie des équations*; [Craven & Csordas 1983](https://doi.org/10.1090/s0002-9947-1983-0697085-9), *The Gauss-Lucas Theorem and Jensen Polynomials*


### Appell--Hermite Scaling Limits and Eventual Hyperbolicity of Jensen Polynomials

`PaperLib.NumberTheory.JensenPolynomial.HermiteLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/HermiteLimit.lean) · 10 public theorems · 0 definitions · 1,076 lines

This module proves the general Appell scaling limit, the Gaussian log-ratio Hermite limit (in both higher-cumulant and pure quadratic forms), and the resulting eventual hyperbolicity criterion for Jensen polynomials:

1. **General Appell Scaling Limit (`tendstoUniformlyOn_renormalizedJensenPoly_appell`)**: Whenever $\frac{\alpha(n+j)}{\alpha(n)} E(n)^{-j} = \sum_{i=0}^d C_i(n) \delta(n)^i j^i + o(\delta(n)^d)$ with $\delta(n) \to 0$ and $C_i(n) \to c_i$, the renormalized Jensen polynomials converge coefficientwise and uniformly on compact subsets of $\mathbb{R}$ to $H_{F, d}(X)$.
2. **Gaussian Log-Ratio Hermite Limit and Eventual Hyperbolicity (`tendstoUniformlyOn_renormalizedJensenPoly_jensenHermite_of_log_shift`, `tendstoUniformlyOn_renormalizedJensenPoly_jensenHermite`, `eventually_isHyperbolic_jensenPoly`)**: Proved both in the generalized higher-cumulant form $\log(\alpha(n+j)/\alpha(n)) = A(n) j - \delta(n)^2 j^2 + \sum_{i=3}^d g_i(n) j^i + o(\delta(n)^d)$ with $g_i(n) = o(\delta(n)^i)$ and in the pure quadratic $g_i \equiv 0$ specialization.

**Main declarations**

- `Polynomial.coeff_renormalizedJensenPoly`
- `Polynomial.tendsto_coeff_renormalizedJensenPoly_appell`, `Polynomial.tendstoUniformlyOn_renormalizedJensenPoly_appell`
- `Polynomial.tendsto_coeff_renormalizedJensenPoly_jensenHermite_of_log_shift`, `Polynomial.tendstoUniformlyOn_renormalizedJensenPoly_jensenHermite_of_log_shift`, `Polynomial.tendstoUniformlyOn_renormalizedJensenPoly_jensenHermite`
- `Polynomial.eventually_isHyperbolic_jensenPoly_of_log_shift`, `Polynomial.eventually_isHyperbolic_jensenPoly`

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on Entire Functions*; [Appell 1880](https://doi.org/10.24033/asens.186), *Sur une classe de polynômes*; [Craven & Csordas 1989](https://doi.org/10.2140/pjm.1989.136.241), *Jensen polynomials and the Turán and Laguerre inequalities*; [Chen, Jia & Wang 2018](https://doi.org/10.1090/tran/7707), *Higher order Turán inequalities for the partition function*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### One-Dimensional Gaussian Moments and Perturbed Laplace Saddle-Window Bounds

`PaperLib.NumberTheory.JensenPolynomial.LaplaceSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/LaplaceSaddle.lean) · 21 public theorems · 4 definitions · 554 lines

Building on the Gaussian integrability, moment, and tail bounds in `PaperLib.Analysis.SpecialFunctions.LogCosine`, this module packages normalized even Gaussian moments, truncated exponential polynomial approximations, and perturbed Gaussian window expansion bounds over both `ℝ` and `ℂ` for saddle-point asymptotics of Mellin/theta moments and modular Fourier coefficients.

**Main Definitions**

- `Real.gaussianEvenMoment`: normalized even standard-Gaussian moments `gaussianEvenMoment k = (2 * k)! / (2 ^ k * k!)` (`= (2k - 1)!!` for `k ≥ 1`, `1` at `k = 0`), written without natural-number subtraction.
- `Real.gaussianAbsMoment`: absolute standard-Gaussian moments `∫ v : ℝ, |v| ^ m * exp (-(v ^ 2 / 2))`.
- `Real.gaussianTailConst`: quarter-variance Gaussian tail majorants `∫ v : ℝ, |v| ^ m * exp (-(v^2 / 4))`.
- `Polynomial.truncExpPoly`: truncated exponential composition polynomial `∑ m ∈ Finset.range (N + 1), C ((m! : 𝕜)⁻¹) * P ^ m`.

**Main Results**

- `Real.integral_pow_two_mul_exp_neg_half_sq`: `∫ v : ℝ, v ^ (2 * k) * exp (-(v ^ 2 / 2)) = √(2 * π) * gaussianEvenMoment k`.
- `Real.abs_intervalIntegral_poly_eval_mul_exp_neg_half_sq_sub_le` and `Complex.norm_intervalIntegral_poly_eval_mul_exp_neg_half_sq_sub_le`: explicit error bounds comparing `∫ u in (-η)..η, P.eval u * exp (-(C * u ^ 2 / 2))` against the even-index Gaussian asymptotic sum `√(2 * π / C) * ∑ i ∈ range (K + 1), gaussianEvenMoment i * (P.coeff (2 * i) / C ^ i)` when `P.natDegree ≤ 2 * K + 1`.
- `Complex.norm_exp_add_sub_eval_truncExpPoly_le` and `Real.abs_exp_add_sub_eval_truncExpPoly_le`: quantitative remainder bounds for `exp (P.eval u + r) - (truncExpPoly N P).eval u` whenever `‖P.eval u‖ ≤ 1` and `‖r‖ ≤ 1`.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulae in Combinatory Analysis*; [Rademacher 1938](https://doi.org/10.1112/plms/s2-43.4.241), *On the Partition Function p(n)*; [Craven & Csordas 1989](https://doi.org/10.2140/pjm.1989.136.241), *Jensen polynomials and the Turán and Laguerre inequalities*


### Modular-Form Cumulant Asymptotics, Hermite Limits, and Eventual Hyperbolicity

`PaperLib.NumberTheory.JensenPolynomial.ModularCumulants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/ModularCumulants.lean) · 5 public theorems · 7 definitions · 1,064 lines

This module derives the all-orders logarithmic shift expansion for the Fourier coefficients of weakly holomorphic modular forms on $\mathrm{SL}_2(\mathbb{Z})$ with unitary multiplier system and real Fourier coefficients, establishes universal Hermite polynomial convergence under the canonical two-term renormalization, and proves eventual hyperbolicity of their associated Jensen polynomials for every degree $d \ge 1$.

**Main declarations**

- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.eventually_isHyperbolic_jensenPoly`.
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.tendsto_coeff_renormalizedJensenPoly`.
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.tendstoUniformlyOn_renormalizedJensenPoly`.
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.eventually_fourier_coeff_ne_zero`.
- `ModularForm.eventually_isHyperbolic_jensenPoly_yauZaslowNat`.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Rademacher 1938](https://doi.org/10.2307/2371313), *The Fourier Coefficients of the Modular Invariant J(tau)*; [Chen, Jia & Wang 2018](https://doi.org/10.1090/tran/7707), *Higher order Turán inequalities for the partition function*; [Larson & Wagner 2019](https://doi.org/10.1007/s40993-019-0157-y), *Hyperbolicity of the partition Jensen polynomials*


### All-Orders Hankel Saddle-Point Asymptotics for Weakly Holomorphic Modular Forms

`PaperLib.NumberTheory.JensenPolynomial.ModularHankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/ModularHankel.lean) · 10 public theorems · 2 definitions · 914 lines

This module combines the fundamental-domain minor-arc and cusp-remainder bounds of `PaperLib.NumberTheory.JensenPolynomial.ModularSaddle` with the universal one-parameter polar Gaussian saddle expansion of `PaperLib.NumberTheory.JensenPolynomial.PolarGaussianSaddle` to establish the all-orders Rademacher--Petersson--Brisebarre--Philibert asymptotic expansion for the Fourier coefficients $c(n)$ of any weakly holomorphic modular form `UpperHalfPlane.IsWeaklyHolomorphicSL2Z f k m c` of real weight $k \in \mathbb{R}$ and polar order $m > 0$ on $\mathrm{SL}_2(\mathbb{Z})$.

**Main Definitions**

- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.sMultiplierSign`: canonical sign $s_S \in \{1, -1\}$ of the unitary $S$-transformation multiplier.
- `UpperHalfPlane.modularSaddlePrefactor`: leading saddle-point prefactor $$P_{k, m}(s_S, c_0; n) = s_S \, c_0 \, \frac{m^{(1 - 2k)/4}}{\sqrt{2}} \, (n - m)^{(2k - 3)/4} \, \exp\!\left(4\pi\sqrt{m(n - m)}\right).$$

**Main Results**

- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.isBigO_fourier_coeff_hankel_asymp`: for every $M \in \mathbb{N}$, $$\frac{c(n)}{P_{k, m}(s_S, c(0); n)}
- \sum_{w=0}^M \beta_w(k) \left(4\pi\sqrt{m(n - m)}\right)^{-w} = O\!\left((n - m)^{-(M + 1)/2}\right).$$
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.tendsto_div_modularSaddlePrefactor`: leading asymptotic equivalence $c(n) / P_{k, m}(s_S, c(0); n) \to 1$ as $n \to \infty$.
- `ModularForm.tendsto_yauZaslowNat_div_modularSaddlePrefactor`: concrete intended-domain instantiation on $\Delta(\tau)^{-1}$.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Rademacher 1938](https://doi.org/10.2307/2371313), *The Fourier Coefficients of the Modular Invariant J(tau)*; [Rademacher 1938](https://doi.org/10.1112/plms/s2-43.4.241), *On the Partition Function p(n)*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulae in Combinatory Analysis*; [Lehmer 1939](https://doi.org/10.1090/s0002-9947-1939-0000410-9), *On the Remainders and Convergence of the Series for the Partition Function*


### Analytic Carrier and Minor-Arc Bounds for Weakly Holomorphic Modular Forms

`PaperLib.NumberTheory.JensenPolynomial.ModularSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/ModularSaddle.lean) · 9 public theorems · 2 definitions · 655 lines

This module defines the analytic carrier `UpperHalfPlane.IsWeaklyHolomorphicSL2Z` of weakly holomorphic modular forms of real weight $k \in \mathbb{R}$ and polar order $m > 0$ on $\mathrm{SL}_2(\mathbb{Z})$ with unitary multiplier system and real Fourier coefficients, proves the cusp-remainder bound, the reality $\varepsilon_S \in \{1, -1\}$ of the $S$-multiplier, the horizontal Cauchy--Fourier integral representation, and the fundamental-domain minor-arc bound, and instantiates the carrier on the reciprocal Ramanujan discriminant $\Delta(\tau)^{-1}$.

**Main Definitions**

- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z`: weakly holomorphic modular forms of real weight $k$ and polar order $m > 0$ on $\mathrm{SL}_2(\mathbb{Z})$ with unitary multiplier system and real Fourier expansion $f(\tau) = \sum_{n=0}^\infty c(n) e^{2\pi i (n - m)\tau}$ ($c(0) \neq 0$).
- `UpperHalfPlane.mkReIm`: constructive point $x + i y \in \mathbb{H}$ for $y > 0$.

**Main Results**

- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.exists_norm_cusp_rem_le`: rapid exponential decay of the non-polar tail $f(\tau) - c(0) e^{-2\pi i m \tau}$ for $\mathrm{Im}(\tau) \ge 2$.
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.exists_real_S_mul`: reality $\varepsilon_S \in \{1, -1\}$ of the $S$-transformation multiplier.
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.fourier_coeff_eq_intervalIntegral`: horizontal-line Fourier coefficient integral on $[-1/2, 1/2] + i y$.
- `UpperHalfPlane.IsWeaklyHolomorphicSL2Z.exists_norm_minor_arc_le`: exponential minor-arc bound $\|f(x + i y)\| \le C_{\mathcal{D}} \, y^{-|k|} \, e^{\pi m / y}$ on $y \le |x| \le 1/2$.
- `ModularForm.isWeaklyHolomorphicSL2Z_inv_discriminant`: concrete instantiation for $\Delta(\tau)^{-1}$ ($k = -12$, $m = 1$, $c = N_{\mathrm{YZ}}$).

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Rademacher 1938](https://doi.org/10.2307/2371313), *The Fourier Coefficients of the Modular Invariant J(tau)*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulae in Combinatory Analysis*; [Lehmer 1939](https://doi.org/10.1090/s0002-9947-1939-0000410-9), *On the Remainders and Convergence of the Series for the Partition Function*


### Modular-Form Shift and Scale Sequences and Binomial Remainder Bounds

`PaperLib.NumberTheory.JensenPolynomial.ModularShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/ModularShift.lean) · 20 public theorems · 6 definitions · 510 lines

This module defines generalized real binomial coefficients `UpperHalfPlane.realBinom`, proves uniform Taylor remainder bounds on $[-1/2, 1/2]$ for $(1 + t)^p$ and $\log(1 + y)$, and constructs the canonical two-term and one-term modular shift and Gaussian scale sequences `UpperHalfPlane.modularShiftA`, `UpperHalfPlane.modularDelta`, `UpperHalfPlane.modularShiftALead`, and `UpperHalfPlane.modularDeltaLead`.

**Main declarations**

- `Polynomial.isHyperbolic_jensenPoly_smul_iff`, `Polynomial.renormalizedJensenPoly_smul`.
- `UpperHalfPlane.realBinom`, `UpperHalfPlane.realBinom_succ`, `UpperHalfPlane.exists_abs_one_add_rpow_sub_sum_le`.
- `UpperHalfPlane.abs_log_one_add_sub_sum_le`.
- `UpperHalfPlane.modularShiftA`, `UpperHalfPlane.modularDelta`.
- `UpperHalfPlane.modularShiftALead`, `UpperHalfPlane.modularDeltaLead`.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Rademacher 1938](https://doi.org/10.2307/2371313), *The Fourier Coefficients of the Modular Invariant J(tau)*; [Larson & Wagner 2019](https://doi.org/10.1007/s40993-019-0157-y), *Hyperbolicity of the partition Jensen polynomials*; [Chen, Jia & Wang 2018](https://doi.org/10.1090/tran/7707), *Higher order Turán inequalities for the partition function*


### Partition Jensen Polynomials, Hardy--Ramanujan Asymptotics, and Modular Instantiations

`PaperLib.NumberTheory.JensenPolynomial.PartitionJensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/PartitionJensen.lean) · 16 public theorems · 2 definitions · 582 lines

This module instantiates the weakly holomorphic modular-form saddle-point and Jensen-polynomial framework on the reciprocal Dedekind eta function $\eta(\tau)^{-1}$ of weight $-1/2$ and polar order $1/24$ (whose Fourier coefficients are the integer partition numbers $p(n) = \mathrm{card}(\mathrm{Partition}\,n)$) and on the weight-$(-2)$ modular form $E_4(\tau) E_6(\tau) / \Delta(\tau)$ (which exhibits $s_S = -1$ and eventually negative Fourier coefficients).

**Main Definitions**

- `partitionShiftA`: canonical two-term logarithmic shift sequence $A_p(n) = \frac{2\pi}{\sqrt{24n - 1}} - \frac{24}{24n - 1}$ for $p(n)$.
- `partitionDelta`: canonical two-term Gaussian scale sequence $\delta_p(n) = \sqrt{\frac{12\pi}{(24n - 1)^{3/2}} - \frac{288}{(24n - 1)^2}}$ for $p(n)$.

**Main Results**

- `ModularForm.inv_eta_smul_S`, `ModularForm.isWeaklyHolomorphicSL2Z_inv_eta`, `ModularForm.sMultiplierSign_inv_eta`: Dedekind's $S$-transformation $\eta(-1/\tau)^{-1} = (-i\tau)^{-1/2} \eta(\tau)^{-1}$ and `IsWeaklyHolomorphicSL2Z` structure with $k = -1/2$, $m = 1/24$, and $s_S = 1$.
- `tendsto_card_partition_div_hardyRamanujan`: the Hardy--Ramanujan asymptotic equivalence $p(n) \sim \frac{1}{4 n \sqrt{3}} \exp(\pi \sqrt{2 n / 3})$.
- `eventually_isHyperbolic_jensenPoly_partition`: eventual hyperbolicity of the partition Jensen polynomials $J_p^{d, n}(X)$ for every degree $d \ge 1$.
- `partitionShiftA_eq_modularShiftA`, `partitionDelta_eq_modularDelta`, `tendstoUniformlyOn_renormalizedJensenPoly_partition`: locally uniform convergence $\widehat{J}_p^{d, n}(X) \to H_d(X)$ on compact subsets of $\mathbb{R}$.
- `ModularForm.isWeaklyHolomorphicSL2Z_e4MulE6DivDiscriminant`, `ModularForm.sMultiplierSign_e4MulE6DivDiscriminant`, `ModularForm.eventually_isHyperbolic_jensenPoly_e4MulE6DivDeltaCoeff`: weight-$(-2)$ modular instantiation with $s_S = -1$.

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulae in Combinatory Analysis*; [Rademacher 1938](https://doi.org/10.1112/plms/s2-43.4.241), *On the Partition Function p(n)*; [Lehmer 1939](https://doi.org/10.1090/s0002-9947-1939-0000410-9), *On the Remainders and Convergence of the Series for the Partition Function*; [Chen, Jia & Wang 2018](https://doi.org/10.1090/tran/7707), *Higher order Turán inequalities for the partition function*; [Larson & Wagner 2019](https://doi.org/10.1007/s40993-019-0157-y), *Hyperbolicity of the partition Jensen polynomials*


### Universal Polar Gaussian Saddle Integral and Hankel Coefficients

`PaperLib.NumberTheory.JensenPolynomial.PolarGaussianSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/PolarGaussianSaddle.lean) · 8 public theorems · 10 definitions · 1,485 lines

Flags: 1 formalization caveat

This module constructs and analyzes the universal one-parameter polar Gaussian saddle integral $$J_k(\varepsilon) = \frac{1}{\sqrt{2\pi}} \int_{-1/\varepsilon}^{1/\varepsilon} (1 - i \varepsilon u)^{-k} \exp\!\left(-\frac{u^2}{2(1 - i \varepsilon u)}\right) du$$ arising from the $S$-transformation major arc of weakly holomorphic modular forms of real weight $k$ on $\mathrm{SL}_2(\mathbb{Z})$, together with its universal real Hankel asymptotic coefficients $\beta_w(k)$ (`UpperHalfPlane.modularHankelCoeff`).

**Main Definitions**

- `UpperHalfPlane.modularHankelCoeff`: universal real Hankel / saddle-point coefficients $\beta_w(k)$.
- `UpperHalfPlane.polarGaussianIntegrand`: integrand $(1 - i \varepsilon u)^{-k} \exp(-u^2 / (2(1 - i \varepsilon u)))$ of $J_k(\varepsilon)$.
- `UpperHalfPlane.polarGaussianInt`: normalized integral $J_k(\varepsilon)$ on $[-1/\varepsilon, 1/\varepsilon]$.

**Main Results**

- `UpperHalfPlane.modularHankelCoeff_zero`: $\beta_0(k) = 1$.
- `UpperHalfPlane.modularHankelCoeff_one`: $\beta_1(k) = -\frac{4(k - 1)^2 - 1}{8}$.
- `UpperHalfPlane.modularHankelCoeff_one_neg_half`: $\beta_1(-1/2) = -1$ (Lehmer's subleading partition coefficient).
- `UpperHalfPlane.exists_polarGaussianInt_asymp`: for every $M \in \mathbb{N}$, $J_k(\varepsilon) = \sum_{w=0}^M \beta_w(k) \varepsilon^{2 w} + O(\varepsilon^{2 M + 2})$ as $\varepsilon \to 0^+$.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulae in Combinatory Analysis*; [Rademacher 1938](https://doi.org/10.1112/plms/s2-43.4.241), *On the Partition Function p(n)*; [Rademacher 1938](https://doi.org/10.2307/2371313), *The Fourier Coefficients of the Modular Invariant J(tau)*


### Polya's Hyperbolicity Criterion for the Riemann Hypothesis

`PaperLib.NumberTheory.JensenPolynomial.PolyaCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/PolyaCriterion.lean) · 3 public theorems · 0 definitions · 415 lines

This module proves the converse direction of Polya's hyperbolicity criterion via locally uniform convergence of $J_\gamma^{d, 0}(-\tau^2 / d)$ to $8\,\xi(1/2 + i\tau)$ and Hurwitz's theorem on the upper half-plane, assembling both forms of Polya's equivalence.

**Main declarations**

- `riemannHypothesis_of_forall_isHyperbolic_jensenPoly_zero`.
- `riemannHypothesis_iff_forall_isHyperbolic_jensenPoly`.
- `riemannHypothesis_iff_forall_isHyperbolic_jensenPoly_zero`.

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Jensen 1913](https://doi.org/10.1007/bf02422380), *Recherches sur la théorie des équations*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Csordas & Varga 1990](https://doi.org/10.1016/0196-8858(90)90013-o), *Necessary and sufficient conditions and the Riemann hypothesis*


### Polya's Hyperbolicity Criterion and Unconditional Hyperbolicity for $1 \le d \le 8$

`PaperLib.NumberTheory.JensenPolynomial.PolyaEffective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/PolyaEffective.lean) · 4 public theorems · 4 definitions · 1,152 lines

This module establishes the symmetric Hadamard product of $\xi(1/2 + z)$, Polya's equivalence between `RiemannHypothesis` and hyperbolicity of all Jensen polynomials $J_\gamma^{d, n}(X)$ of `riemannXiGamma`, and the unconditional hyperbolicity of $J_\gamma^{d, n}(X)$ for $1 \le d \le 8$ and all $n \in \mathbb{N}$:

1. **Symmetric Hadamard Product (`riemannXi_half_add_eq_tprod_upper`)**: $$\xi\!\left(\frac{1}{2} + z\right) = \xi\!\left(\frac{1}{2}\right) \prod_{\mathrm{Im}\,\rho > 0} \left(1 - \frac{z^2}{(\rho - 1/2)^2}\right).$$
2. **Polya's Criterion (`riemannHypothesis_iff_forall_isHyperbolic_jensenPoly`, `riemannHypothesis_iff_forall_isHyperbolic_jensenPoly_zero`)**: `RiemannHypothesis` holds if and only if $J_\gamma^{d, n}(X)$ is hyperbolic for all $d, n \in \mathbb{N}$, and equivalently if and only if $J_\gamma^{d, 0}(X)$ is hyperbolic for all $d \ge 1$.
3. **Unconditional Hyperbolicity for $1 \le d \le 8$ (`isHyperbolic_jensenPoly_riemannXiGamma_of_le_eight`)**: Combining `four_lt_abs_im_zetaZeroVal` with `Polynomial.isHyperbolic_polyDiffOp_of_sector_roots` at cone slope $\kappa = 16 / 63$ and Hurwitz closedness gives hyperbolicity of $J_\gamma^{d, n}(X)$ for all $1 \le d \le 8$ and all $n \in \mathbb{N}$.

**Main declarations**

- `riemannXi_half_add_eq_tprod_upper`.
- `isHyperbolic_jensenPoly_riemannXiGamma_of_le_eight`.
- `isHyperbolic_jensenPoly_riemannXiGamma_of_riemannHypothesis`.
- `riemannHypothesis_iff_criticalStrip`.

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on Entire Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Jensen 1913](https://doi.org/10.1007/bf02422380), *Recherches sur la théorie des équations*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Craven & Csordas 1989](https://doi.org/10.2140/pjm.1989.136.241), *Jensen polynomials and the Turán and Laguerre inequalities*


### Saddle-Point Parameters and Rational Asymptotic Coefficients for Riemann's $F(x)$

`PaperLib.NumberTheory.JensenPolynomial.SaddlePointXi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/SaddlePointXi.lean) · 51 public theorems · 15 definitions · 1,396 lines

Flags: 5 formalization caveats

This module constructs the saddle-point root function $L(x)$, normalized curvature $K(x)$, saddle-point prefactor, and the constructive rational function sequence $b_k \in \mathbb{Q}(L)$ appearing in the all-orders saddle-point asymptotic expansion of Riemann's theta moment integral $$F(x) = \int_1^\infty (\log t)^x\,t^{-3/4}\,\psi(t)\,dt \qquad (x > 0),$$ where $L = L(x)$ is the unique positive root of $x = L(\pi e^L + \frac{3}{4})$ and each $b_k \in \mathbb{Q}(L)$ is a rational function with denominator $(L + 1)^{3 k}$ and explicit first coefficient $$b_1(L) = \frac{2 L^4 + 9 L^3 + 16 L^2 + 6 L + 2}{24 (L + 1)^3}.$$

**Main Definitions**

- `riemannThetaSaddleMap`: the strictly increasing map $L \mapsto L(\pi e^L + 3/4)$ on $[0, \infty)$.
- `riemannThetaSaddleL`: the unique positive solution $L = L(x)$ of $L(\pi e^L + 3/4) = x$ for $x > 0$ (and `0` for $x \le 0$).
- `riemannThetaSaddleK`: the normalized saddle curvature $K(x) = (L(x)^{-1} + L(x)^{-2}) x - \frac{3}{4} = \frac{(1 + L) x - \frac{3}{4} L^2}{L^2}$.
- `riemannThetaPrefactor`: the saddle-point main-term prefactor $\sqrt{2\pi}\,\frac{L^{x + 1}}{\sqrt{(1 + L) x - \frac{3}{4} L^2}}\,e^{L/4 - x/L + 3/4}$.
- `riemannThetaAsympNum`, `riemannThetaAsympRat`, `riemannThetaAsympCoeff`: the numerator polynomial $P_k \in \mathbb{Q}[X]$ of degree $\le 4 k$, rational function $b_k = P_k(X)/(X + 1)^{3 k} \in \mathbb{Q}(X)$, and real evaluation $b_k(L) = P_k(L)/(L + 1)^{3 k}$.

**Main Results**

- `existsUnique_riemannThetaSaddleL`, `contDiffOn_riemannThetaSaddleL`, `hasDerivAt_riemannThetaSaddleL`, `tendsto_riemannThetaSaddleL_div_log_div_log`: existence, uniqueness, $C^\infty$ smoothness, exact derivative $L'(x) = (L(x) K(x))^{-1}$, and logarithmic asymptotic $L(x) \sim \log(x / \log x)$.
- `riemannThetaAsympCoeff_zero`, `riemannThetaAsympCoeff_one`, `riemannThetaAsympRat_one`: $b_0(L) = 1$ and $b_1(L) = \frac{2 L^4 + 9 L^3 + 16 L^2 + 6 L + 2}{24 (L + 1)^3}$.
- `exists_abs_riemannThetaAsympCoeff_le` and `truncExpPoly_saddlePhasePolyR_coeff_eq`: degree bound $\deg P_k \le 4 k$ (`|b_k(L)| \le C_k (L + 1)^k`) and polynomial coefficient correspondence for the truncated saddle exponential.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on Entire Functions*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### Low-Height Positivity of $\xi(s)$, Sector Differential Operators, and Hurwitz Closedness

`PaperLib.NumberTheory.JensenPolynomial.SectorOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/SectorOperator.lean) · 17 public theorems · 2 definitions · 1,069 lines

This module establishes the low-height strip positivity of the Riemann $\xi$-function and the sector-rooted polynomial differential operator machinery underlying unconditional hyperbolicity of Jensen polynomials:

1. **Unconditional Low-Height Strip Positivity (`re_riemannXi_pos_of_strip_low_height`, `four_lt_abs_im_zetaZeroVal`)**: Using $\xi(2) = \pi / 6$, $\xi(1) = 1 / 2$, and the convexity bound $(\log x)^2 \le x + x^{-2} - 1 - x^{-1}$ ($x \ge 1$), we prove $\mathrm{Re}\,\xi(s) > 0$ for all $s \in \mathbb{C}$ with $0 \le \mathrm{Re}\,s \le 1$ and $|\mathrm{Im}\,s| \le 4$. Hence every nontrivial zero $\rho$ of $\zeta(s)$ satisfies $|\mathrm{Im}\,\rho| > 4$ unconditionally.
2. **Sector-Rooted Differential Operators (`Polynomial.polyDiffOp`, `Polynomial.isHyperbolic_polyDiffOp_of_sector_roots`)**: Combining Gauss--Lucas on the convex cone $C_\kappa = \{w \in \mathbb{C} \mid \mathrm{Re}\,w < 0 \wedge |\mathrm{Im}\,w| \le \kappa (-\mathrm{Re}\,w)\}$ with real linear and conjugate-quadratic factorization, the Hermite--Poulain operator (`IsHyperbolic.linDiffOp`), and Benz's theorem (`IsHyperbolic.quadDiffOp`), we prove that $P^{(n)}(d/dX) X^d$ is hyperbolic whenever all complex roots of $P \in \mathbb{R}[X]$ lie in $C_\kappa$ with $(1 + \kappa^2)^{-1} \ge 1 - 1/d$.
3. **Closedness of `IsHyperbolic` (`Polynomial.isHyperbolic_of_tendsto_coeff`)**: Via Hurwitz's theorem on the upper half-plane, coefficientwise limits of hyperbolic polynomials of bounded degree that remain nonzero are hyperbolic.

**Main declarations**

- `riemannXi_two_eq_pi_div_six`, `integral_log_sq_mul_riemannXiKernel_le`, `re_riemannXi_pos_of_strip_low_height`, `four_lt_abs_im_zetaZeroVal`.
- `Polynomial.derivEnd`, `Polynomial.polyDiffOp`, `Polynomial.polyDiffOp_derivative_iterate_X_pow`, `Polynomial.isHyperbolic_polyDiffOp_of_sector_roots`, `Polynomial.derivative_iterate_ne_zero_of_le_natDegree`, `Polynomial.sector_roots_derivative_iterate`, `Polynomial.isHyperbolic_of_tendsto_coeff`.

**Sources**: [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Benz 1934](https://doi.org/10.1007/bf01292721), *Über lineare, verschiebungstreue Funktionaloperationen und die Nullstellen ganzer Funktionen*; [Pólya & Schur 1914](https://doi.org/10.1515/crll.1914.144.89), *Über zwei Arten von Faktorenfolgen in der Theorie der algebraischen Gleichungen*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Craven & Csordas 1983](https://doi.org/10.1090/s0002-9947-1983-0697085-9), *The Gauss-Lucas Theorem and Jensen Polynomials*


### All-Orders Saddle-Point Asymptotics for Riemann's Theta Moment $F(x)$

`PaperLib.NumberTheory.JensenPolynomial.ThetaAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/ThetaAsymptotics.lean) · 4 public theorems · 2 definitions · 1,308 lines

This module establishes the complete all-orders saddle-point asymptotic expansion for Riemann's theta moment integral $$F(x) = \int_1^\infty (\log t)^x\,t^{-3/4}\,\psi(t)\,dt \qquad (x \to +\infty)$$ in terms of the unique positive root $L = L(x)$ of $L(\pi e^L + 3/4) = x$, the saddle-point prefactor `riemannThetaPrefactor x`, and the constructive rational functions $b_k \in \mathbb{Q}(L)$ (`riemannThetaAsympRat k` / `riemannThetaAsympCoeff k`): $$\frac{F(x)}{\mathrm{riemannThetaPrefactor}(x)} = \sum_{k = 0}^M \frac{b_k(L(x))}{x^k} + O\!\left(\frac{(L(x) + 1)^{M + 1}}{x^{M + 1}}\right) \qquad (\forall M \in \mathbb{N}).$$

**Main Results**

- `isBigO_riemannThetaMoment_asymp`: sharp polylogarithmic all-orders remainder bound $O\bigl((L(x) + 1)^{M + 1} / x^{M + 1}\bigr)$ for every $M \in \mathbb{N}$.
- `isLittleO_riemannThetaMoment_asymp`: little-$o$ asymptotic form $o\bigl((L(x) + 1)^M / x^M\bigr)$ for every $M \in \mathbb{N}$.
- `isBigO_riemannThetaMoment_asymp_rpow`: power-saving remainder form $O\bigl(x^{-(M + 1 - \varepsilon)}\bigr)$ for every $M \in \mathbb{N}$ and $\varepsilon > 0$.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### Saddle-Point Window Localization and Phase Taylor Expansion for $F(x)$

`PaperLib.NumberTheory.JensenPolynomial.ThetaWindow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/ThetaWindow.lean) · 9 public theorems · 4 definitions · 1,418 lines

This module localizes Riemann's theta moment integral $$F(x) = \int_1^\infty (\log t)^x\,t^{-3/4}\,\psi(t)\,dt$$ to the saddle-point neighborhood $t = e^{L(x)}(1 + u)$ ($|u| \le x^{-2/5}$, where $L(x) = \mathrm{riemannThetaSaddleL}(x)$) and proves all-orders polynomial Taylor bounds for the shifted logarithmic saddle phase `saddlePhaseFun` and its truncated exponential polynomial.

**Main Definitions**

- `riemannThetaLeadMoment`: the single-exponential moment integral $F_1(x) = \int_1^\infty (\log t)^x\,t^{-3/4}\,e^{-\pi t}\,dt$.
- `saddlePhaseFun`: the normalized logarithmic saddle phase around $t = e^{L(x)}$.

**Main Results**

- `riemannThetaLeadIntegrand_mono_antitone`: unimodality and global peak bound of `riemannThetaLeadIntegrand x` at $e^{L(x)}$.
- `isBigO_riemannThetaMoment_sub_leadMoment`: super-polynomial exponential smallness of $(F(x) - F_1(x)) / \mathrm{riemannThetaPrefactor}(x)$.
- `exists_abs_saddlePhaseFun_sub_le`: uniform Taylor approximation of `saddlePhaseFun` to arbitrary order $D \ge 3$ on $|u| \le 1 / 4$.
- `isBigO_leadMoment_sub_saddleWindow`: localization of $F_1(x)$ to $|u| \le x^{-2/5}$ up to $O(x^{-(N + 1)})$ for every $N \in \mathbb{N}$.
- `exists_truncExpPoly_saddlePhasePolyR_coeff_bound`: polynomial growth bound in $x^{\lfloor i / 3 \rfloor}$ for the coefficients of `truncExpPoly J (saddlePhasePolyR D x ε)`.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### Saddle-Point and Stirling Asymptotics for Riemann Xi Moments

`PaperLib.NumberTheory.JensenPolynomial.XiAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/XiAsymptotics.lean) · 21 public theorems · 6 definitions · 1,062 lines

Flags: 5 formalization caveats

This module combines the exact integral representation of the Riemann $\xi$-Taylor coefficients `riemannXiGamma`, the all-orders saddle-point expansion of `riemannThetaMoment`, the smooth derivative calculus of `XiSaddleSmooth`, and the shifted Appell--Stirling expansion of $\log \Gamma$ to establish:

- Exact Gamma--saddle factorization `riemannXiGamma_eq_comb_mul_prefactor` and all-orders saddle-ratio truncation `isBigO_xiSaddleRatioComb_sub_xiCombSmooth`.
- Two-term saddle-point and Stirling approximations `riemannXiGammaHat` and `riemannXiStirlingExpr` for `riemannXiGamma` with $O\bigl((L(2n - 2) + 1)^2 / n^2\bigr)$ and $O(n^{-(2 - \varepsilon)})$ relative error.
- Sign and asymptotic properties of the normalization parameters `riemannXiDeltaSq`, `riemannXiDelta`, and `riemannXiShiftA`, including `riemannXiDeltaSq 6 < 0` and `0 < riemannXiDelta n` for all $n \ge 7$.

**Main Definitions**

- `riemannThetaMomentHat`: two-term saddle-point approximation to `riemannThetaMoment`.
- `riemannXiGammaHat`: two-term saddle-point approximation to `riemannXiGamma`.
- `riemannXiStirlingExpr`: explicit Stirling--saddle approximation to `riemannXiGamma`.
- `riemannXiDeltaSq`, `riemannXiDelta`, `riemannXiShiftA`: renormalization parameters for the Jensen polynomials of `riemannXiGamma`.

**Main Results**

- `isBigO_riemannXiGamma_div_hat`, `isBigO_riemannXiGamma_div_hat_rpow`: relative error of `riemannXiGammaHat`.
- `isBigO_riemannXiGamma_div_stirling`, `isBigO_riemannXiGamma_div_stirling_rpow`: relative error of `riemannXiStirlingExpr`.
- `riemannXiDeltaSq_six_lt_zero`, `riemannXiDeltaSq_pos`, `riemannXiDelta_pos`: exact sign transition of `riemannXiDeltaSq` between $n = 6$ and $n \ge 7$.
- `tendsto_two_mul_mul_riemannXiDelta_sq`, `tendsto_riemannXiDelta_zero`: asymptotic scale of `riemannXiDelta`.

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Dimitrov & Lucas 2010](https://doi.org/10.1090/s0002-9939-2010-10515-4), *Higher order Turán inequalities for the Riemann xi-function*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### Hermite Convergence and Eventual Hyperbolicity for Riemann Xi Jensen Polynomials

`PaperLib.NumberTheory.JensenPolynomial.XiHermiteLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/XiHermiteLimit.lean) · 4 public theorems · 6 definitions · 1,400 lines

This module establishes the all-orders cumulant expansion of $\log\bigl(\mathrm{riemannXiGamma}(n + j) / \mathrm{riemannXiGamma}(n)\bigr)$ for every shift order $d \ge 1$, proves an affine-perturbation invariance principle for `Polynomial.renormalizedJensenPoly`, and deduces both uniform convergence on compact sets to `Polynomial.jensenHermite d` (under the explicit normalization parameters `riemannXiShiftA` and `riemannXiDelta`) and eventual hyperbolicity of `Polynomial.jensenPoly riemannXiGamma d n` for every degree $d \ge 1$.

**Main Results**

- `Polynomial.tendsto_coeff_renormalizedJensenPoly_of_perturbation`: coefficientwise convergence of `renormalizedJensenPoly` is preserved under $o(\delta)$ perturbations of $A$ and $1 + o(1)$ multiplicative perturbations of $\delta$.
- `tendsto_coeff_renormalizedJensenPoly_riemannXiGamma`: coefficientwise convergence of the renormalized Jensen polynomials of `riemannXiGamma` to `Polynomial.jensenHermite d` for all $d \ge 1$.
- `tendstoUniformlyOn_renormalizedJensenPoly_riemannXiGamma`: uniform convergence on compact subsets of $\mathbb{R}$ to `Polynomial.jensenHermite d` for all $d \ge 1$.
- `eventually_isHyperbolic_jensenPoly_riemannXiGamma`: eventual hyperbolicity of `Polynomial.jensenPoly riemannXiGamma d n` as $n \to \infty$ for every $d \ge 1$.

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Dimitrov 1998](https://doi.org/10.1090/s0002-9939-98-04438-4), *Higher order Turán inequalities*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### Taylor Moments $\gamma(n)$ of the Completed Riemann Zeta Function at $s = 1/2$

`PaperLib.NumberTheory.JensenPolynomial.XiMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/XiMoments.lean) · 19 public theorems · 2 definitions · 1,160 lines

This module establishes the integral representations, strict positivity, entire/local power-series identities, and exact theta-moment formulas for the central Taylor coefficients $\gamma(n)$ of the Riemann $\xi$-function:

1. **Kernel-Moment Definition and Positivity (`riemannXiGamma`, `riemannXiGamma_pos`)**: $$\gamma(n) := \frac{16\,n!}{(2n)!} \int_1^\infty (\log x)^{2n}\, x^{-1/2}\, \Phi(x)\,dx > 0,$$ where $\Phi(x) = \mathrm{riemannXiKernel}(x) = 4 x^4 \psi''(x^2) + 6 x^2 \psi'(x^2) > 0$.
2. **Entire Taylor Expansion (`hasSum_riemannXiGamma`)**: For every $z \in \mathbb{C}$, $$\sum_{n=0}^\infty \frac{\gamma(n)}{n!}\, z^{2n} = 8\,\xi\!\left(\frac{1}{2} + z\right),$$ which equals $(-1 + 4 z^2)\,\Lambda(1/2 + z)$ whenever $z \ne \pm 1/2$.
3. **Jacobi Theta Moment $F(u)$ and Derivatives $\Lambda^{(k)}(1/2)$ (`riemannThetaMoment`, `iteratedDeriv_completedRiemannZeta_half_even`, `riemannXiGamma_eq_riemannThetaMoment`)**: With $F(u) := \int_1^\infty (\log t)^u t^{-3/4} \psi(t)\,dt > 0$ ($u \ge 0$), all odd derivatives $\Lambda^{(2m+1)}(1/2)$ vanish, even derivatives satisfy $$\Lambda^{(2m)}\!\left(\frac{1}{2}\right) = -2^{2m+2}(2m)! + \frac{F(2m)}{2^{2m-1}} \qquad (m \ge 0),$$ and for every $n \ge 1$, $$\gamma(n) = \frac{n!}{(2n)!}\,\frac{32\binom{2n}{2} F(2n - 2) - F(2n)}{2^{2n - 1}}.$$

**Main declarations**

- `riemannXiGamma`, `riemannXiGamma_pos`, `hasSum_riemannXiGamma`, `hasSum_riemannXiGamma_completedRiemannZeta`.
- `riemannThetaMoment`, `riemannThetaMoment_pos`, `riemannThetaMoment_one_lt_one`.
- `iteratedDeriv_completedRiemannZeta_half_odd`, `iteratedDeriv_completedRiemannZeta_half_even`, `iteratedDeriv_completedRiemannZeta_half_of_even_pos`.
- `riemannXiGamma_eq_completedRiemannZeta_iteratedDeriv`, `riemannXiGamma_eq_riemannThetaMoment`.

**Sources**: [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Csordas, Norfolk & Varga 1986](https://doi.org/10.1090/s0002-9947-1986-0846596-4), *The Riemann hypothesis and the Turán inequalities*; [Csordas & Varga 1990](https://doi.org/10.1016/0196-8858(90)90013-o), *Necessary and sufficient conditions and the Riemann hypothesis*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


### Smooth Saddle-Point Derivative Calculus for Riemann Xi Moments

`PaperLib.NumberTheory.JensenPolynomial.XiSaddleSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/JensenPolynomial/XiSaddleSmooth.lean) · 13 public theorems · 5 definitions · 1,472 lines

This module develops an eventual $C^\infty$ polylogarithmic derivative algebra for expressions in $(x, L(x), K(x))$ as $x \to +\infty$, computes the exact first and second derivatives of $\log \mathrm{riemannThetaPrefactor}(x)$, establishes all-orders polylogarithmic derivative bounds for the combined saddle-point series factor `xiCombSmooth M`, and proves a general Taylor expansion bound with polylogarithmic remainder on compact shift windows $[x, x + U]$.

**Main Definitions**

- `xiLogPrefactorSlope`: exact logarithmic derivative of `riemannThetaPrefactor`.
- `xiThetaSeriesTrunc`: truncated saddle-point series $\sum_{k = 0}^M b_k(L(x)) / x^k$.
- `xiPrefactorRatioTwo`: secondary ratio for the shifted saddle-point series.
- `xiCombSmooth`: combined smooth factor entering the all-orders expansion of $\gamma(n)$.

**Main Results**

- `hasDerivAt_log_riemannThetaPrefactor`: exact derivative formula for $\log \mathrm{riemannThetaPrefactor}$.
- `exists_isBigO_deriv2_log_riemannThetaPrefactor`: second-derivative asymptotic for $\log \mathrm{riemannThetaPrefactor}$.
- `exists_taylor_log_riemannThetaPrefactor`: all-orders Taylor expansion of $\log \mathrm{riemannThetaPrefactor}(x + u) - \log \mathrm{riemannThetaPrefactor}(x)$.
- `exists_taylor_log_xiCombSmooth`: all-orders Taylor expansion of $\log \mathrm{xiCombSmooth}\,M\,(x + u) - \log \mathrm{xiCombSmooth}\,M\,x$.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Pólya 1926](https://doi.org/10.1007/bf02565336), *Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion*; [Dimitrov & Lucas 2010](https://doi.org/10.1090/s0002-9939-2010-10515-4), *Higher order Turán inequalities for the Riemann xi-function*; [Griffin, Ono, Rolen et al. 2022](https://doi.org/10.1016/j.aim.2022.108186), *Jensen polynomials for the Riemann xi-function*


