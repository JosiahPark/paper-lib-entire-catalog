# Bernoulli Polynomial

Area `PaperLib.NumberTheory.BernoulliPolynomial` of DeepMind's PaperLib: 34 modules, 1,511 public theorems, 152 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdamsCongruence` | 10 | Adams's Congruence for Bernoulli Numerators |
| `ApostolBernoulli` | 39 | Apostol–Bernoulli Numbers and Polynomials, and Mirimanoff Polynomials |
| `ApostolGenerating` | 12 | Analytic Exponential Generating Kernels for Apostol–Bernoulli and Apostol–Euler Polynomials |
| `ApostolGenocchi` | 96 | Higher-Order Apostol–Bernoulli, Apostol–Euler, and Apostol–Genocchi Polynomials |
| `ApostolPolynomial` | 67 | Umbral Evaluation Functionals and Apostol–Bernoulli and Apostol–Euler Polynomials |
| `BernoulliBarnes` | 41 | Bernoulli–Barnes Polynomials, Formal Logarithms, and Analytic Generating Kernel |
| `ChangheePolynomial` | 57 | Changhee Polynomials, Generating Series, and Stirling Relations |
| `DegenerateBernoulli` | 42 | Carlitz Degenerate Bernoulli Numbers and Polynomials |
| `DegenerateEuler` | 31 | Carlitz Degenerate Euler Polynomials and Reciprocal-Integer Taylor Identities |
| `DilcherConvolution` | 17 | Euler and Dilcher Binomial Convolutions for Bernoulli and Euler Polynomials |
| `DiscreteAntidifference` | 99 | Polynomial Discrete Antidifference Operators, Bernoulli Bases, and Positive-Cone Obstruction |
| `DoubleBernoulli` | 30 | Generalized Two-Period Bernoulli Polynomials and the Barnes Generating Kernel |
| `EulerGenerating` | 37 | Exponential Generating Series and Analytic Kernel for Euler Polynomials |
| `EulerMaclaurin` | 7 | Euler–Maclaurin Summation on the Unit Interval and Digamma Harmonic Differences |
| `EulerPolynomial` | 65 | Euler Polynomials, Umbral Evaluation Functionals, and Power-Sum Identities |
| `EvenBounds` | 25 | Two-Sided Zeta Bounds for Even Bernoulli Numbers and Sieved Zeta Log-Convexity |
| `FrobeniusEuler` | 31 | Frobenius--Euler Numbers, Polynomials, and Formal Exponential Generating Series |
| `GeneralizedBernoulli` | 31 | Generalized (Nörlund) Bernoulli Numbers |
| `GeneratingKernel` | 30 | Complex Bernoulli Exponential Generating Kernel and Uniform Factorial Decay |
| `Genocchi` | 39 | Classical Genocchi Numbers, Genocchi Polynomials, and Bernoulli Number Bridges |
| `GenocchiIntegrality` | 26 | Integrality and Odd-Part Divisibility of Genocchi Numbers |
| `HigherOrderBernoulli` | 61 | Higher-Order Bernoulli Polynomials, Formal Lagrange Inversion, and Volkenborn Moments |
| `HigherOrderBridge` | 7 | Higher-Order Bernoulli Bridges: Falling Factorials, Milne-Thomson Recurrence, and Stirling Sums |
| `HyperbolicGenerating` | 54 | Hyperbolic Generating Series, Euler and Bernoulli Recurrences, and Negative Zeta Values |
| `HypergeometricBernoulli` | 63 | Hypergeometric Bernoulli Numbers, Polynomials, and Howard's Zero-Free Disk |
| `LerchFourier` | 65 | Shifted Bilateral Lerch–Fourier Series and Periodic Bernoulli Fourier Analysis |
| `Multiple` | 76 | Generalized Multiple Bernoulli Polynomials and Reciprocal Difference Series |
| `NegativeOrder` | 71 | Integer-Order Poly-Bernoulli Numbers, Companion Series, and Duality |
| `PeriodicBernoulli` | 49 | Periodic Bernoulli Functions and Multivariable Todd Denominators |
| `PolyBernoulli` | 24 | Poly-Bernoulli Numbers and Polynomials |
| `QGenocchi` | 59 | Field and Real $q$-Brackets, Weighted $q$-Bernstein Operators, and Generalized $(h, q)$-Genocchi |
| `QuasiPeriodicEuler` | 61 | Quasi-Periodic Euler Functions and Half-Integer Fourier Series |
| `SunDuality` | 25 | Z.-W. Sun's Duality Identity, Integer Shifts, and Two-Sided Faulhaber Formulas |
| `ToddDenominator` | 64 | Generalized Binomials, von Staudt–Clausen Divisibility, and Multivariable Todd Denominators |

### Adams's Congruence for Bernoulli Numerators

`PaperLib.NumberTheory.BernoulliPolynomial.AdamsCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/AdamsCongruence.lean) · 10 public theorems · 1 definitions · 465 lines

This module proves **Adams's Congruence** (1878) for the numerators of even Bernoulli numbers using formal power series and Hurwitz coefficients in $\mathbb{Q}\llbracket X \rrbracket$, together with the prime-power factorization of $\gcd\bigl(p - 1, \lvert \mathrm{num}(B_{p-1}) \rvert\bigr)$ for odd primes $p \ge 3$:

1. **Hurwitz-regularized integrality**: for every integer $a \ge 1$, every $m \ge 1$, and every prime $q \nmid a$, expressing $(B(a X) - B(X))$ in terms of $U = \exp(X) - 1$ yields $q \nmid \mathrm{den}\bigl((a^m - 1) B_m / m\bigr)$ (`Bernoulli.not_dvd_den_pow_sub_one_mul_bernoulli_div`).
2. **Adams's Theorem (1878)**: using a generator of $(\mathbb{Z}/q\mathbb{Z})^\times$, if $q$ is prime, $k \ge 1$, and $(q - 1) \nmid 2 k$, then $q \nmid \mathrm{den}(B_{2k} / (2k))$, $v_q(B_{2k} / (2k)) \ge 0$, and $q^{v_q(2k)} \mid \lvert \mathrm{num}(B_{2k}) \rvert$ (`Bernoulli.not_dvd_den_bernoulli_div_nat`, `Bernoulli.padicValRat_bernoulli_div_nonneg`, `Bernoulli.prime_pow_dvd_num_bernoulli_of_not_dvd`).
3. **GCD criterion and prime-power factorization**: for every odd prime $p \ge 3$ and every prime $q$, $q^{v_q(\gcd(p - 1, \lvert \mathrm{num}(B_{p - 1}) \rvert))}$ equals $q^{v_q(p - 1)}$ when $(q - 1) \nmid (p - 1)$ and $1$ when $(q - 1) \mid (p - 1)$ (`Bernoulli.prime_dvd_gcd_sub_one_num_bernoulli_iff`, `Bernoulli.factorization_gcd_sub_one_num_bernoulli`), together with concrete witnesses at $B_{10}$ and $B_{22}$.

**Main declarations**

- `Bernoulli.not_dvd_den_pow_sub_one_mul_bernoulli_div`: $q$-integrality of $(a^m - 1) B_m / m$ for every $a \ge 1$, $m \ge 1$, and prime $q \nmid a$
- `Bernoulli.not_dvd_den_bernoulli_div_nat`: Adams's $q$-integrality of $B_{2k} / (2k)$ when $(q - 1) \nmid 2k$
- `Bernoulli.padicValRat_bernoulli_div_nonneg`: nonnegativity $0 \le v_q(B_{2k} / (2k))$ when $(q - 1) \nmid 2k$
- `Bernoulli.prime_pow_dvd_num_bernoulli_of_not_dvd`: Adams's congruence $q^{v_q(2k)} \mid \lvert \mathrm{num}(B_{2k}) \rvert$ when $(q - 1) \nmid 2k$
- `Bernoulli.prime_dvd_gcd_sub_one_num_bernoulli_iff`, `Bernoulli.factorization_gcd_sub_one_num_bernoulli`: exact prime divisibility and prime-power factorization of $\gcd(p - 1, \lvert \mathrm{num}(B_{p - 1}) \rvert)$ for primes $p \ge 3$
- `Bernoulli.five_dvd_bernoulli_ten_num_natAbs`, `Bernoulli.not_three_dvd_bernoulli_ten_num_natAbs`, `Bernoulli.eleven_dvd_bernoulli_twentytwo_num_natAbs`, `Bernoulli.gcd_ten_bernoulli_ten_num_natAbs`: concrete divisibility and non-divisibility witnesses

**Literature-linked results**

- *theorem, exact match* — Proves Adams's congruence p^e | num(B_m) when (p - 1) does not divide m and p^e | m together with exact gcd factorizations. (10 declarations; Arakawa, Ibukiyama & Kaneko 2014; Robert 2000)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*


### Apostol–Bernoulli Numbers and Polynomials, and Mirimanoff Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.ApostolBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/ApostolBernoulli.lean) · 39 public theorems · 5 definitions · 507 lines

This module develops Apostol's generalized Bernoulli numbers and polynomials over arbitrary fields of characteristic zero (Apostol, *Proc. Amer. Math. Soc.* 2 (1951), 557–564; Luo and Srivastava, *Comput. Math. Appl.* 50 (2005), 291–304) together with Mirimanoff polynomials over arbitrary semirings and the Apostol–Wang–Wang geometric power-sum formula (Mirimanoff, *J. Reine Angew. Math.* 128 (1905), 45–68; Wang and Wang, *Integral Transforms Spec. Funct.* 21 (2010), 307–318), following:

- the formal exponential generating series `PowerSeries.apostolBernoulli` over a characteristic-zero field $K$, unifying `bernoulliPowerSeries K` at $w = 1$ with $X (w \exp(X) - 1)^{-1}$ for $w \neq 1$, its universal generating equation $\mathcal{A}(w; X)(w \exp(X) - 1) = X$ and uniqueness, and the Apostol–Bernoulli numbers `apostolBernoulliNumber`;
- the Apostol–Bernoulli polynomials `Polynomial.apostolBernoulli` in $K[X]$, their two-variable exponential generating series `PowerSeries.apostolBernoulliPoly`, the factorization $\mathcal{A}(x, w; X) = \mathcal{A}(w; X) \exp(x X)$, the twisted forward difference equation $w\,\mathcal{B}_{m+1}(X + 1; w) - \mathcal{B}_{m+1}(X; w) = (m + 1) X^m$, and the Appell derivative identity $\frac{\mathrm{d}}{\mathrm{d}X}\mathcal{B}_{k+1}(X; w) = (k + 1)\,\mathcal{B}_k(X; w)$;
- the Mirimanoff polynomials `Polynomial.mirimanoff` $\Phi_{N, m}(X) = \sum_{k=0}^N k^m X^k \in R[X]$ over any semiring $R$, and the Apostol–Wang–Wang closed-form evaluation of weighted power sums $\sum_{k=0}^{b-1} k^m w^k$ and Mirimanoff values $\Phi_{b-1, m}(w)$ in terms of Apostol–Bernoulli polynomials (including the specialization at $b$-th roots of unity $w^b = 1$).

**Main declarations**

- `PowerSeries.apostolBernoulli`, `PowerSeries.apostolBernoulli_mul_exp_sub_one`, `PowerSeries.eq_apostolBernoulli_of_mul_exp_sub_one`, `apostolBernoulliNumber`, `PowerSeries.coeff_apostolBernoulli`, `apostolBernoulliNumber_one_right`, `apostolBernoulliNumber_zero`, `apostolBernoulliNumber_one_of_ne_one`, `apostolBernoulliNumber_one_one`: formal exponential generating series and Apostol–Bernoulli numbers over characteristic-zero fields
- `Polynomial.apostolBernoulli`, `Polynomial.eval_apostolBernoulli`, `Polynomial.eval_zero_apostolBernoulli`, `Polynomial.apostolBernoulli_zero`, `Polynomial.apostolBernoulli_one_right`, `Polynomial.eval_apostolBernoulli_one_right`, `PowerSeries.apostolBernoulliPoly`, `PowerSeries.apostolBernoulliPoly_eq_mul_exp`, `PowerSeries.apostolBernoulliPoly_mul_exp_sub_one`, `PowerSeries.eq_apostolBernoulliPoly_of_mul_exp_sub_one`: Apostol–Bernoulli polynomials and their two-variable formal exponential generating series
- `PowerSeries.apostolBernoulliPoly_add_one_sub`, `Polynomial.mul_eval_apostolBernoulli_add_one_sub`, `Polynomial.C_mul_apostolBernoulli_comp_X_add_one_sub`, `Polynomial.derivative_apostolBernoulli`: twisted forward difference equation and Appell derivative for Apostol–Bernoulli polynomials
- `Polynomial.mirimanoff`, `Polynomial.eval_mirimanoff`, `Polynomial.eval_mirimanoff_pred`, `Polynomial.eval_mirimanoff_pred_of_pos`, `sum_range_pow_mul_pow_eq_apostolBernoulli`, `Polynomial.eval_mirimanoff_pred_eq_apostolBernoulli`, `Polynomial.eval_mirimanoff_pred_of_pow_eq_one`: Mirimanoff polynomials and the Apostol–Wang–Wang geometric power-sum formula

**Literature-linked results**

- *theorem, exact match* — Proves Appell differentiation, difference equations, specialization at lambda = 1 to classical Bernoulli polynomials, and weighted geometric power-sum identities. (39 declarations; Apostol 1951; Luo & Srivastava 2005; Luo & Srivastava 2006)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Apostol 1951](https://doi.org/10.2140/pjm.1951.1.161), *On the Lerch zeta function*; [Luo & Srivastava 2005](https://doi.org/10.1016/j.jmaa.2005.01.020), *Some generalizations of the Apostol–Bernoulli and Apostol–Euler polynomials*; [Luo & Srivastava 2006](https://doi.org/10.1016/j.camwa.2005.04.018), *Some relationships between the Apostol-Bernoulli and Apostol-Euler polynomials*


### Analytic Exponential Generating Kernels for Apostol–Bernoulli and Apostol–Euler Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.ApostolGenerating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/ApostolGenerating.lean) · 12 public theorems · 2 definitions · 543 lines

This module develops the complex and real analytic exponential generating kernels of the Apostol–Bernoulli polynomials (`apostolBernoulliGenKernel`) and Apostol–Euler polynomials (`apostolEulerGenKernel`), proves Taylor-series convergence on pole-free open disks around $0$ via Cauchy power-series comparison against `PowerSeries.apostolBernoulliPoly` and `PowerSeries.apostolEulerPoly`, and establishes explicit positive-parameter real convergence disks.

**Main declarations**

- `apostolBernoulliGenKernel`, `apostolBernoulliGenKernel_def`, `apostolBernoulliGenKernel_zero`, `apostolBernoulliGenKernel_one_eq`: complex Apostol–Bernoulli exponential generating kernel
- `apostolEulerGenKernel`, `apostolEulerGenKernel_def`, `apostolEulerGenKernel_zero`, `apostolEulerGenKernel_one_eq`: complex Apostol–Euler exponential generating kernel
- `hasSum_apostolBernoulli_of_ne_one`, `exists_pos_hasSum_apostolBernoulli`, `hasSum_apostolBernoulliFun_of_pos`: complex and real convergent Apostol–Bernoulli generating series
- `hasSum_apostolEuler_of_forall_ne_zero`, `exists_pos_hasSum_apostolEuler`, `hasSum_apostolEulerFun_of_pos`: complex and real convergent Apostol–Euler generating series

**Literature-linked results**

- *theorem, close match* — Proves holomorphicity and convergent Taylor-series expansions of the Apostol–Bernoulli and Apostol–Euler generating kernels on pole-free disks around the origin. (12 declarations; Apostol 1951; Luo & Srivastava 2005; Luo 2009)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Apostol 1951](https://doi.org/10.2140/pjm.1951.1.161), *On the Lerch zeta function*; [Luo & Srivastava 2005](https://doi.org/10.1016/j.jmaa.2005.01.020), *Some generalizations of the Apostol–Bernoulli and Apostol–Euler polynomials*; [Luo 2009](https://doi.org/10.1090/s0025-5718-09-02230-3), *Fourier expansions and integral representations for the Apostol-Bernoulli and Apostol-Euler polynomials*


### Higher-Order Apostol–Bernoulli, Apostol–Euler, and Apostol–Genocchi Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.ApostolGenocchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/ApostolGenocchi.lean) · 96 public theorems · 19 definitions · 1,429 lines

This module develops generalized multinomial coefficients, Nörlund higher-order Bernoulli and Euler generating series, numbers, and polynomials over commutative $\mathbb{Q}$-algebras, and higher-order Apostol–Genocchi and Apostol–Bernoulli generating kernels, numbers, and Appell polynomials over characteristic-zero fields, together with the formal Riccati differential equation, lowering-order recurrence, and Raabe-type odd and even multiplication theorems, following.

**Main declarations**

- `Bernoulli.genMultinomial`, `Bernoulli.multiIndexBox`, `Bernoulli.multiIndexWeight`, `Bernoulli.one_add_sum_pow_eq_sum_multiIndexBox`: generalized multinomials, bounded multi-index simplex, weighted index sum, and bounded multinomial expansion
- `PowerSeries.norlundBernoulli`, `norlundBernoulliNumber`, `Polynomial.norlundBernoulli`, `PowerSeries.norlundBernoulliPoly`, `PowerSeries.norlundEuler`, `norlundEulerNumber`, `Polynomial.norlundEuler`, `PowerSeries.norlundEulerPoly`: Nörlund higher-order Bernoulli and Euler series, numbers, and polynomials over commutative $\mathbb{Q}$-algebras
- `PowerSeries.apostolGenocchiKernel`, `apostolGenocchiNumber`, `Polynomial.apostolGenocchi`, `PowerSeries.apostolGenocchiPoly`, `PowerSeries.apostolBernoulliKernel`, `higherOrderApostolBernoulliNumber`, `Polynomial.higherOrderApostolBernoulli`, `PowerSeries.higherOrderApostolBernoulliPoly`: higher-order Apostol–Genocchi and Apostol–Bernoulli kernels, numbers, and polynomials over characteristic-zero fields
- `PowerSeries.riccati_apostolGenocchiKernel`, `apostolGenocchiNumber_succ_order`: formal Riccati differential equation and lowering-order recurrence for higher-order Apostol–Genocchi numbers
- `PowerSeries.mul_apostolGenocchiKernel_of_odd`, `PowerSeries.mul_apostolGenocchiKernel_of_even`, `Polynomial.aeval_apostolGenocchi_mul_of_odd`, `Polynomial.aeval_apostolGenocchi_mul_of_odd_tsum`, `Polynomial.aeval_apostolGenocchi_mul_of_even`, `Polynomial.aeval_apostolGenocchi_mul_of_even_tsum`: Raabe-type odd and even multiplication theorems for higher-order Apostol–Genocchi polynomials

**Literature-linked results**

- *theorem, close match* — Establishes Appell differential and difference identities, Riccati order-lowering recurrences, and Raabe-type multiplication formulas for higher-order Apostol–Genocchi and Apostol–Bernoulli polynomials. (96 declarations; Luo & Srivastava 2005; Luo & Srivastava 2006; Kurt & Simsek 2013)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Luo & Srivastava 2005](https://doi.org/10.1016/j.jmaa.2005.01.020), *Some generalizations of the Apostol–Bernoulli and Apostol–Euler polynomials*; [Luo & Srivastava 2006](https://doi.org/10.1016/j.camwa.2005.04.018), *Some relationships between the Apostol-Bernoulli and Apostol-Euler polynomials*; [Kurt & Simsek 2013](https://doi.org/10.1186/1687-1847-2013-1), *On the generalized Apostol-type Frobenius-Euler polynomials*


### Umbral Evaluation Functionals and Apostol–Bernoulli and Apostol–Euler Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.ApostolPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/ApostolPolynomial.lean) · 67 public theorems · 11 definitions · 976 lines

This module develops general $R$-linear umbral evaluation functionals on univariate polynomial rings, together with the algebraic and formal power-series theory of the classical Apostol–Bernoulli polynomials $\mathfrak{B}_n(x; \lambda)$ and Apostol–Euler polynomials $\mathfrak{E}_n(x; \lambda)$ over characteristic-zero fields and over $\mathbb{R}$ and $\mathbb{C}$:

- `Polynomial.umbralEval`, the $R$-linear functional $R[X] \to R$ sending $X^n \mapsto a_n$ for an arbitrary sequence $a : \mathbb{N} \to R$ over a commutative ring $R$, generalizing `Polynomial.bernoulliUmbralEval`;
- Apostol–Bernoulli numbers `apostolBernoulliNumber`, polynomials `Polynomial.apostolBernoulli`, real evaluations `apostolBernoulliFun`, formal exponential generating power series `PowerSeries.apostolBernoulliPoly`, Appell translation, derivative, and difference equations, and specialization $\lambda = 1$ to `Polynomial.bernoulli` and `bernoulliFun`;
- Apostol–Euler numbers `apostolEulerNumber`, polynomials `Polynomial.apostolEuler`, real evaluations `apostolEulerFun`, formal exponential generating power series `PowerSeries.apostolEulerPoly` ($\lambda \ne -1$), Appell translation, derivative, and difference equations, and specialization $\lambda = 1$ to `Polynomial.euler` and `eulerFun`.

**Main declarations**

- `Polynomial.umbralEval`, `Polynomial.umbralEval_monomial`, `Polynomial.umbralEval_X_pow`, `Polynomial.umbralEval_C_add_X_pow`, `Polynomial.umbralEval_bernoulli_eq_bernoulliUmbralEval`: general $R$-linear umbral evaluation functional on $R[X]$
- `PowerSeries.apostolBernoulliNumberSeries`, `apostolBernoulliNumber`, `Polynomial.apostolBernoulli`, `apostolBernoulliFun`, `PowerSeries.apostolBernoulliPoly`, `PowerSeries.mul_apostolBernoulliPoly`, `Polynomial.apostolBernoulli_one`, `apostolBernoulliFun_one`, `Polynomial.apostolBernoulli_add`, `Polynomial.derivative_apostolBernoulli_add_one`: Apostol–Bernoulli numbers, polynomials, generating series, and Appell/derivative identities
- `PowerSeries.apostolEulerNumberSeries`, `apostolEulerNumber`, `Polynomial.apostolEuler`, `apostolEulerFun`, `PowerSeries.apostolEulerPoly`, `PowerSeries.mul_apostolEulerPoly`, `Polynomial.apostolEuler_one`, `apostolEulerFun_one`, `Polynomial.apostolEuler_add`, `Polynomial.derivative_apostolEuler_add_one`: Apostol–Euler numbers, polynomials, generating series, and Appell/derivative identities ($\lambda \ne -1$)

**Literature-linked results**

- *theorem, exact match* — Proves umbral binomial shift identities, Appell differentiation, cross-family relations between Apostol–Bernoulli and Apostol–Euler polynomials, and classical specializations. (67 declarations; Apostol 1951; Luo & Srivastava 2005; Luo & Srivastava 2006)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Apostol 1951](https://doi.org/10.2140/pjm.1951.1.161), *On the Lerch zeta function*; [Luo & Srivastava 2005](https://doi.org/10.1016/j.jmaa.2005.01.020), *Some generalizations of the Apostol–Bernoulli and Apostol–Euler polynomials*; [Luo & Srivastava 2006](https://doi.org/10.1016/j.camwa.2005.04.018), *Some relationships between the Apostol-Bernoulli and Apostol-Euler polynomials*


### Bernoulli–Barnes Polynomials, Formal Logarithms, and Analytic Generating Kernel

`PaperLib.NumberTheory.BernoulliPolynomial.BernoulliBarnes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/BernoulliBarnes.lean) · 41 public theorems · 3 definitions · 997 lines

This module develops the multivariable Bernoulli–Barnes exponential generating power series over arbitrary commutative $\mathbb{Q}$-algebras (bridged to `PaperLib.PowerSeries.norlundBernoulliSeries`), the Bernoulli–Barnes polynomials $B_n(x \mid \omega)$ (bridged to `PaperLib.Polynomial.weightedNorlundBernoulli`) together with their algebraic, differential, and low-degree formulas, formal logarithm identities for the classical Bernoulli generating series via `PaperLib.PowerSeries.dividedExp`, and the complex analytic generating kernel bridge via `TauCeti.taylorSeries` and `iteratedDeriv`.

**Main declarations**

- `PowerSeries.bernoulliBarnesSeries`, `PowerSeries.bernoulliBarnesSeries_eq_smul_norlundBernoulliSeries`, `PowerSeries.bernoulliBarnesSeries_def`, `PowerSeries.constantCoeff_bernoulliBarnesSeries`, `PowerSeries.map_bernoulliBarnesSeries`, `PowerSeries.bernoulliBarnesSeries_add`, `PowerSeries.bernoulliBarnesSeries_eq_rescale_mul_zero`, `PowerSeries.bernoulliBarnesSeries_empty`, `PowerSeries.bernoulliBarnesSeries_unique_one`, `PowerSeries.bernoulliBarnesSeries_mul_prod`: exponential generating power series of the Bernoulli–Barnes polynomials over commutative $\mathbb{Q}$-algebras
- `PowerSeries.logOf_rescale`, `PowerSeries.logOf_prod_bernoulli_barnes`, `PowerSeries.logOf_bernoulliPowerSeries`, `PowerSeries.logOf_exp_sub_one_div_X`: formal logarithm formulas for rescaled series, finite products, `_root_.bernoulliPowerSeries`, and `PaperLib.PowerSeries.dividedExp`
- `Polynomial.bernoulliBarnes`, `Polynomial.bernoulliBarnes_eq_C_mul_weightedNorlundBernoulli`, `Polynomial.bernoulliBarnes_def`, `Polynomial.coeff_bernoulliBarnes`, `Polynomial.eval_bernoulliBarnes`, `PowerSeries.coeff_bernoulliBarnesSeries`, `Polynomial.map_bernoulliBarnes`, `Polynomial.aeval_bernoulliBarnes`, `Polynomial.derivative_bernoulliBarnes_succ`, `Polynomial.eval_add_bernoulliBarnes`, `Polynomial.bernoulliBarnes_empty`, `Polynomial.bernoulliBarnes_unique_one`, `Polynomial.leadingCoeff_bernoulliBarnes`, `Polynomial.natDegree_bernoulliBarnes`, `Polynomial.bernoulliBarnes_ne_zero`: Bernoulli–Barnes polynomials and structural identities
- `Polynomial.bernoulliBarnes_zero`, `Polynomial.bernoulliBarnes_one`, `Polynomial.bernoulliBarnes_two`, `Polynomial.bernoulliBarnes_three`, `Polynomial.bernoulliBarnes_finTwo_two`, `Polynomial.bernoulliBarnes_finTwo_three_eval_one`: low-degree closed forms and concrete `Fin 2` witnesses
- `Bernoulli.bernoulliBarnesGenKernel`, `Bernoulli.bernoulliBarnesGenKernel_def`, `Bernoulli.bernoulliBarnesGenKernel_zero`, `Bernoulli.bernoulliBarnesGenKernel_of_ne_zero`, `Bernoulli.analyticAt_bernoulliBarnesGenKernel`, `Bernoulli.analyticAt_bernoulliBarnesGenKernel_zero`, `Bernoulli.taylorSeries_bernoulliBarnesGenKernel_zero`, `Bernoulli.iteratedDeriv_bernoulliBarnesGenKernel_zero`, `Bernoulli.bernoulliBarnesGenKernel_finTwo_one_ne_zero`: complex analytic generating kernel, Taylor series identification, iterated derivatives at $0$, and active-domain witness

**Literature-linked results**

- *theorem, close match* — Establishes rescaled Nörlund bridges, formal logarithmic product identities, differential/difference equations, and complex analytic generating-kernel Taylor expansions. (41 declarations; Dilcher 1996; Srivastava 2000)

**Sources**: [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Changhee Polynomials, Generating Series, and Stirling Relations

`PaperLib.NumberTheory.BernoulliPolynomial.ChangheePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/ChangheePolynomial.lean) · 57 public theorems · 6 definitions · 759 lines

This module develops the classical Changhee polynomials $Ch_n(X) \in \mathbb{Q}[X]$ and Changhee numbers $Ch_n = Ch_n(0) \in \mathbb{Q}$, their formal exponential generating power series `PowerSeries.changheePoly` over arbitrary commutative $\mathbb{Q}$-algebras, their formal iterated derivatives, their compositional and Stirling-inversion bridges to the classical Euler polynomials (`Polynomial.euler`, `PowerSeries.eulerPoly`), and their convergent real and complex analytic generating functions on the open unit disk.

**Main declarations**

- `Polynomial.changhee`, `Polynomial.changhee_def`, `changheeFun`, `changheeFun_def`, `changheeNumber`, `changheeNumber_def`, `Polynomial.aeval_changhee`, `Polynomial.eval_changhee`, `changheeFun_eq_sum`, `ofReal_changheeFun_eq_aeval`, `changheeNumber_eq`, `Polynomial.aeval_changhee_zero`, `Polynomial.changhee_zero`, `Polynomial.changhee_one`, `Polynomial.changhee_two`, `changheeFun_zero`, `changheeFun_one`, `changheeFun_two`, `changheeNumber_zero`, `changheeNumber_one`, `changheeNumber_two`, `Polynomial.changhee_comp_X_add_one_add`, `Polynomial.aeval_changhee_add_one_add`: Changhee polynomials, numbers, evaluations, closed form $Ch_n = (-1)^n n!/2^n$, and difference equation
- `PowerSeries.changheePoly`, `PowerSeries.changheePoly_def`, `PowerSeries.coeff_changheePoly`, `PowerSeries.constantCoeff_changheePoly`, `PowerSeries.map_changheePoly`, `PowerSeries.factorial_mul_coeff_changheePoly`, `PowerSeries.changheePoly_eq_rescale_mul_binomial`, `PowerSeries.two_add_X_mul_changheePoly`, `PowerSeries.coeff_iterate_derivative_changheePoly`, `PowerSeries.coeff_iterate_derivative_changheePoly_eq_descFactorial`, `PowerSeries.iterate_derivative_changheePoly`, `PowerSeries.changheePoly_ne_zero`, `PowerSeries.changheePoly_zero_ne_one`: formal EGF, functional equation, iterated derivatives, and non-vacuity witnesses
- `PowerSeries.subst_eulerPoly_log`, `PowerSeries.subst_changheePoly_exp_sub_one`, `Polynomial.changhee_eq_sum_signedStirlingFirst_euler`, `Polynomial.aeval_changhee_eq_sum_signedStirlingFirst_euler`, `changheeFun_eq_sum_signedStirlingFirst_eulerFun`, `Polynomial.euler_eq_sum_stirlingSecond_changhee`, `Polynomial.aeval_euler_eq_sum_stirlingSecond_changhee`, `eulerFun_eq_sum_stirlingSecond_changheeFun`: formal substitution and Stirling bridges
- `changheeGenKernel`, `changheeGenKernel_def`, `changheeGenKernel_zero`, `changheeGenFun`, `changheeGenFun_def`, `changheeGenFun_zero`, `hasSum_aeval_changhee_mul_pow_div_factorial`, `hasFPowerSeriesOnBall_changheeGenKernel_zero`, `hasSum_changheeFun_mul_pow_div_factorial`, `tsum_changheeFun_mul_pow_div_factorial`, `hasFPowerSeriesOnBall_changheeGenFun_zero`, `hasFPowerSeriesAt_changheeGenFun_zero`, `analyticAt_changheeGenFun_zero`, `iteratedDeriv_changheeGenFun_zero`, `changheeGenFun_eq_euler_log`, `hasSum_eulerFun_mul_log_pow_div_factorial`, `changheeGenFun_exp_sub_one`, `hasSum_changheeFun_mul_exp_sub_one_pow_div_factorial`, `hasSum_changheeFun_zero_half_div_factorial`: complex/real analytic generating functions, convergent Taylor series on the open unit disk, analytic substitution bridges, and active witness

**Literature-linked results**

- *theorem, exact match* — Proves explicit Stirling-inversion formulas relating Changhee polynomials and classical Euler polynomials together with unit-disk Taylor convergence. (57 declarations; Kim, Kim & Seo 2013)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Kim, Kim & Seo 2013](https://doi.org/10.12988/astp.2013.39117), *A note on Changhee polynomials and numbers*


### Carlitz Degenerate Bernoulli Numbers and Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.DegenerateBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/DegenerateBernoulli.lean) · 42 public theorems · 6 definitions · 783 lines

This module develops Carlitz's degenerate Bernoulli numbers $\beta_n(\lambda)$ and polynomials $\beta_n(\lambda, x)$ over commutative $\mathbb{Q}$-algebras and $\mathbb{R}$, following: the shifted formal degenerate exponential `PowerSeries.degExpShift` and its inverse `PowerSeries.degenerateBernoulliNumberSeries`, the generating series `PowerSeries.degenerateBernoulliSeries`, Carlitz's polynomials and numbers (`Bernoulli.degenerateBernoulli`, `Bernoulli.degenerateBernoulliNum`), Appell and triangular recurrences, $\lambda = 0$ classical specializations, real continuity and $\lambda \to 0$ limits, the real-analytic generating function `Real.degenerateBernoulliGenFun`, and concrete witnesses.

**Main declarations**

- `PowerSeries.degExpShift`, `PowerSeries.degExpShift_def`, `PowerSeries.coeff_degExpShift`, `PowerSeries.constantCoeff_degExpShift`, `PowerSeries.X_mul_degExpShift`, `PowerSeries.map_degExpShift`, `PowerSeries.degenerateBernoulliNumberSeries`, `PowerSeries.degenerateBernoulliNumberSeries_mul_degExpShift`, `PowerSeries.degenerateBernoulliNumberSeries_mul_degExp_sub_one`, `PowerSeries.degenerateBernoulliSeries`, `PowerSeries.degenerateBernoulliSeries_zero_right`, `PowerSeries.degenerateBernoulliSeries_mul_degExp_sub_one`, `PowerSeries.coeff_degenerateBernoulliSeries`: shifted degenerate exponential and formal Carlitz degenerate Bernoulli generating series
- `Bernoulli.degenerateBernoulli`, `Bernoulli.degenerateBernoulliNum`, `RingHom.map_degenerateBernoulli`, `RingHom.map_degenerateBernoulliNum`, `Bernoulli.degenerateBernoulli_zero`, `Bernoulli.degenerateBernoulli_one`, `Bernoulli.degenerateBernoulliNum_zero`, `Bernoulli.degenerateBernoulliNum_one`, `Bernoulli.degenerateBernoulliNum_two`, `Bernoulli.degenerateBernoulli_eq_sum_choose`, `Bernoulli.degenerateBernoulli_add`, `Bernoulli.degenerateBernoulli_eq_sub_sum`, `Bernoulli.sum_choose_degenerateDescFactorial_mul_degenerateBernoulli`, `Bernoulli.degenerateBernoulli_zero_left`, `Bernoulli.degenerateBernoulliNum_zero_left`: Carlitz polynomials/numbers, recurrences, and $\lambda = 0$ classical specializations
- `Real.continuous_degenerateBernoulli`, `Real.tendsto_degenerateBernoulli_zero`, `Real.tendsto_degenerateBernoulliNum_zero`, `Real.degenerateBernoulliGenFun`, `Real.analyticAt_degenerateBernoulliGenFun_zero`, `Real.eventually_hasSum_degenerateBernoulli`, `Real.eventually_hasSum_degenerateBernoulli_ne_zero`, `Bernoulli.exists_degenerateBernoulli_witness`: real continuity, $\lambda \to 0$ limits, real-analytic generating function, and witnesses

**Literature-linked results**

- *theorem, exact match* — Proves Appell-type degenerate difference identities, triangular recurrences, Stirling-number expansions, and specialization at lambda = 0 to classical Bernoulli polynomials. (42 declarations; Howard 1996; Young 2007)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*; [Young 2007](https://doi.org/10.1016/j.jnt.2007.02.007), *Degenerate Bernoulli polynomials, generalized factorial sums, and their applications*


### Carlitz Degenerate Euler Polynomials and Reciprocal-Integer Taylor Identities

`PaperLib.NumberTheory.BernoulliPolynomial.DegenerateEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/DegenerateEuler.lean) · 31 public theorems · 3 definitions · 509 lines

This module develops Carlitz's degenerate Euler generating series, numbers, and polynomials over arbitrary commutative $\mathbb{Q}$-algebras under standard Lean axioms, together with the exact binomial power identity and rescaled Taylor generating identities for both degenerate Bernoulli and degenerate Euler numbers at reciprocal-integer parameters $\lambda = 1 / m$ ($m \in \mathbb{N}$, $m > 0$). Given a commutative $\mathbb{Q}$-algebra $R$ and parameter $\lambda \in R$, the formal degenerate exponential $e_\lambda^x(X) = \sum_{k=0}^\infty (x)_{k,\lambda} X^k / k!$ defines $$ \frac{2}{e_\lambda^1(X) + 1}\, e_\lambda^x(X) = \sum_{n=0}^\infty \mathcal{E}_n(\lambda, x) \frac{X^n}{n!} \in R\llbracket X \rrbracket, $$ constructed algebraically via `PowerSeries.invOfUnit` without analytic inversion, and specializing at $\lambda = 0$ to `PowerSeries.eulerPoly` and `Polynomial.euler`.

**Main declarations**

- `PowerSeries.degenerateEulerPoly`: formal exponential generating series $\mathcal{E}_\lambda(x, X)$ with functional equation $(e_\lambda^1(X) + 1)\mathcal{E}_\lambda(x, X) = 2 e_\lambda^x(X)$, mean-difference law, ring-homomorphism functoriality, and $\lambda = 0$ specialization to `PowerSeries.eulerPoly`.
- `Bernoulli.degenerateEulerNumber`: Carlitz degenerate Euler numbers $\mathcal{E}_n(\lambda)$, coefficient extraction, functoriality, $\lambda = 0$ reduction, and closed forms for $n = 0, 1, 2$.
- `Polynomial.degenerateEuler`: Carlitz degenerate Euler polynomials $\mathcal{E}_n(\lambda, X)$ in $R[X]$, generating-series coefficient identities, $\lambda = 0$ specialization to `Polynomial.euler`, mean-difference equation, and Chu--Vandermonde addition formula.
- `PowerSeries.degExp_one_div_natCast`, `PowerSeries.degExp_one_div_zero_ne_one`, `PowerSeries.one_sub_one_sub_X_pow_mul_degenerateBernoulliNum`, `PowerSeries.one_add_one_sub_X_pow_mul_degenerateEuler`: exact binomial power formula $e_{1/m}^1(X) = (1 + \frac{1}{m} X)^m$ for $m > 0$ (with sharpness witness at $m = 0$) and rescaled Taylor generating series identities at $\lambda = 1 / m$.

**Literature-linked results**

- *theorem, close match* — Establishes shift functional equations, specialization at lambda = 0 to classical Euler polynomials, and reciprocal-integer Taylor generating identities. (31 declarations; Howard 1996; Young 2007)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*; [Young 2007](https://doi.org/10.1016/j.jnt.2007.02.007), *Degenerate Bernoulli polynomials, generalized factorial sums, and their applications*


### Euler and Dilcher Binomial Convolutions for Bernoulli and Euler Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.DilcherConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/DilcherConvolution.lean) · 17 public theorems · 2 definitions · 448 lines

This module develops Euler's quadratic differential identity and binomial convolution for classical Bernoulli numbers, together with Dilcher's binomial convolution identities for Bernoulli and Euler polynomials over arbitrary commutative $\mathbb{Q}$-algebras and over $\mathbb{R}$, following:

- the differential-algebraic identity $B(X)^2 = (1 - X) B(X) - X B'(X)$ for `bernoulliPowerSeries` in $R\llbracket X \rrbracket$ and Euler's Bernoulli number convolution $\sum_{j=0}^n \binom{n}{j} B_j B_{n-j} = -n B_{n-1} - (n - 1) B_n$;
- the Bernoulli polynomial exponential generating power series `PowerSeries.bernoulliPoly`, its factorization $B(X) \exp(z X)$, and Dilcher's Bernoulli polynomial convolution $\sum_{j=0}^n \binom{n}{j} B_j(v) B_{n-j}(w) = n(v + w - 1) B_{n-1}(v + w) - (n - 1) B_n(v + w)$ for $n \ge 1$;
- the shifted Euler polynomial `Polynomial.eulerShift` in $R[X]$ and Dilcher's Euler polynomial convolution $\sum_{j=0}^n \binom{n}{j} E_j(v) E_{n-j}(w) = 2(1 - w - v) E_n(v + w) + 2 E_{n+1}(v + w)$ for all $n \in \mathbb{N}$.

**Main declarations**

- `PowerSeries.bernoulliPowerSeries_sq`, `Bernoulli.sum_choose_bernoulli_mul_bernoulli`: quadratic differential relation for `bernoulliPowerSeries` and Euler's Bernoulli number convolution
- `PowerSeries.bernoulliPoly`, `PowerSeries.bernoulliPoly_eq_mul_exp`: exponential generating power series of Bernoulli polynomials and exponential factorization in $R\llbracket X \rrbracket$
- `Polynomial.sum_choose_aeval_bernoulli_mul_eq_sum_conv`, `Polynomial.dilcher_bernoulli_at_zero`, `Polynomial.aeval_dilcher_bernoulli_convolution`, `bernoulliFun_dilcher_convolution`: Dilcher's Bernoulli polynomial convolution over commutative $\mathbb{Q}$-algebras and on $\mathbb{R}$
- `Polynomial.eulerShift`, `Polynomial.dilcher_euler_poly_eq`, `Polynomial.aeval_dilcher_euler_convolution`, `eulerFun_dilcher_convolution`: shifted Euler polynomials and Dilcher's Euler polynomial convolution over commutative $\mathbb{Q}$-algebras and on $\mathbb{R}$

**Literature-linked results**

- *theorem, exact match* — Proves Euler's quadratic Bernoulli identity and Dilcher's binomial convolution identities for Bernoulli and Euler polynomials. (17 declarations; Dilcher 1996)

**Sources**: [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*


### Polynomial Discrete Antidifference Operators, Bernoulli Bases, and Positive-Cone Obstruction

`PaperLib.NumberTheory.BernoulliPolynomial.DiscreteAntidifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/DiscreteAntidifference.lean) · 99 public theorems · 12 definitions · 740 lines

This module develops the algebraic calculus of polynomial forward difference and discrete antidifference operators on polynomial rings, following:

- the $R$-linear forward difference operator $\Delta : R[X] \to R[X]$ (`Polynomial.fwdDiffLinearMap`) sending $P(X)$ to $P(X + 1) - P(X)$, and the Bernoulli discrete antidifference operators $\Sigma$ (`Polynomial.discreteAntidiff`), $\Sigma^+$ (`Polynomial.inclusiveDiscreteAntidiff`), and $\Sigma^{[k]}$ (`Polynomial.iterDiscreteAntidiff`) on $\mathbb{Q}[X]$;
- the Discrete Fundamental Theorem of Calculus (telescoping summation for polynomial evaluations), the degree-shift and leading-coefficient laws for $\Sigma$, degree-indexed polynomial families (`Polynomial.IsDegreeIndexedFamily`), and the Bernoulli and iterated-antidifference bases (`Polynomial.bernoulliBasis`, `Polynomial.iterDiscreteAntidiffOneBasis`) of $\mathbb{Q}[X]$;
- the positive-cone leading-coefficient obstruction (`Polynomial.IsInPositiveAntidiffCone`) without negation, contrasted with full additive-subgroup generation of $\mathbb{Q}[X]$ (`Polynomial.eq_top_of_one_mem_of_discreteAntidiff_mem`).

**Main declarations**

- `Polynomial.fwdDiffLinearMap`, `Polynomial.bernoulliAntidiffMonomial`, `Polynomial.discreteAntidiff`, `Polynomial.inclusiveDiscreteAntidiff`, `Polynomial.iterDiscreteAntidiff`: polynomial forward difference and discrete antidifference maps
- `Polynomial.sum_range_eval_eq_eval_discreteAntidiff`, `Polynomial.sum_range_succ_eval_eq_eval_inclusiveDiscreteAntidiff`, `Polynomial.sum_Iic_eval_eq_eval_inclusiveDiscreteAntidiff`: Discrete Fundamental Theorem of Calculus for polynomial evaluations
- `Polynomial.IsDegreeIndexedFamily`, `Polynomial.bernoulliBasis`, `Polynomial.iterDiscreteAntidiffOneBasis`: degree-indexed families and $\mathbb{Q}$-bases
- `Polynomial.ratScaleDiv`, `Polynomial.IsInPositiveAntidiffCone`, `Polynomial.eq_top_of_one_mem_of_discreteAntidiff_mem`: positive-cone obstruction and signed additive-subgroup generation of $\mathbb{Q}[X]$

**Literature-linked results**

- *theorem, close match* — Proves that discrete antidifference is a right inverse to forward difference, derives telescoping finite-sum identities and Faulhaber expansions, and characterizes positivity obstructions. (99 declarations; Arakawa, Ibukiyama & Kaneko 2014; Dilcher 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*


### Generalized Two-Period Bernoulli Polynomials and the Barnes Generating Kernel

`PaperLib.NumberTheory.BernoulliPolynomial.DoubleBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/DoubleBernoulli.lean) · 30 public theorems · 2 definitions · 720 lines

Flags: 1 formalization caveat

This module develops the algebraic and real-analytic theory of the generalized two-period (double) Bernoulli polynomials $B_n^{(2)}(\gamma \mid \alpha, \beta)$ and their smooth exponential generating kernel $\Phi(t; \gamma \mid \alpha, \beta)$ on $\mathbb{R}$, under standard Lean axioms, providing the analytic foundations for the meromorphic continuation of the two-dimensional Barnes zeta function:

- `Real.doubleBernoulli` defines the generalized two-period Bernoulli polynomials $B_n^{(2)}(\gamma \mid \alpha, \beta)$ for all $n \in \mathbb{N}$ and $\gamma, \alpha, \beta \in \mathbb{R}$ as the double binomial convolution against classical Bernoulli numbers $B_j$ (with $B_1 = -1 / 2$);
- `Real.barnesGeneratingKernel` defines the smooth generating kernel $\Phi(t; \gamma \mid \alpha, \beta)$ globally on $\mathbb{R}$ via `dslope Real.exp 0` for $\alpha > 0$ and $\beta > 0$ (guarded to `0` otherwise), taking the removable-singularity value $1 / (\alpha\beta)$ at $t = 0$ and $t^2 e^{-\gamma t} / ((1 - e^{-\alpha t})(1 - e^{-\beta t}))$ for $t \ne 0$;
- smooth regularity (`ContDiff ℝ m`), strict positivity, period symmetry, positive scaling, the complement reflection identity $\Phi(t; \alpha + \beta - \gamma \mid \alpha, \beta) = \Phi(-t; \gamma \mid \alpha, \beta)$, the exact $n$-th Taylor derivative $\Phi^{(n)}(0; \gamma \mid \alpha, \beta) = \frac{(-1)^n}{\alpha\beta} B_n^{(2)}(\gamma \mid \alpha, \beta)$, compact-interval Taylor remainder bounds on $[0, 1]$, and large-argument exponential bounds on $[1, \infty)$;
- global polynomial identities for $B_n^{(2)}(\gamma \mid \alpha, \beta)$ on $\mathbb{R}^3$ (period symmetry, scaling homogeneity, Appell derivative in $\gamma$, complement reflection symmetry via real-analytic continuation from $(0, \infty)^2$, odd-index complement cancellation, and midpoint vanishing), explicit closed forms for $n = 0, 1, 2, 3$, and an even-index non-cancellation sharpness witness.

**Main declarations**

- `Real.doubleBernoulli`, `Real.doubleBernoulli_def`: generalized two-period Bernoulli polynomials $B_n^{(2)}(\gamma \mid \alpha, \beta)$.
- `Real.barnesGeneratingKernel`, `Real.barnesGeneratingKernel_def`, `Real.barnesGeneratingKernel_of_pos`, `Real.barnesGeneratingKernel_of_not_pos`, `Real.barnesGeneratingKernel_zero`, `Real.barnesGeneratingKernel_of_ne_zero`, `Real.barnesGeneratingKernel_pos`, `Real.barnesGeneratingKernel_ne_zero`, `Real.barnesGeneratingKernel_swap`, `Real.barnesGeneratingKernel_smul`, `Real.contDiff_barnesGeneratingKernel`, `Real.continuous_barnesGeneratingKernel`: smooth two-period exponential generating kernel, domain guards, positivity, symmetries, and regularity.
- `Real.barnesGeneratingKernel_complement`, `Real.iteratedDeriv_inv_dslope_exp_zero`, `Real.iteratedDeriv_barnesGeneratingKernel_zero`, `Real.exists_abs_barnesGeneratingKernel_sub_sum_le`, `Real.barnesGeneratingKernel_le_of_one_le`: complement reflection identity, exact Taylor derivatives at $0$, compact-interval Taylor remainder bound on $[0, 1]$, and exponential growth bound for $t \ge 1$.
- `Real.doubleBernoulli_swap`, `Real.doubleBernoulli_smul`, `Real.hasDerivAt_doubleBernoulli`, `Real.deriv_doubleBernoulli`, `Real.doubleBernoulli_complement`, `Real.doubleBernoulli_odd_complement`, `Real.doubleBernoulli_odd_add_complement`, `Real.doubleBernoulli_odd_midpoint`: period symmetry, scaling homogeneity, Appell derivative, global complement symmetry, odd-index cancellation, and midpoint vanishing.
- `Real.doubleBernoulli_zero`, `Real.doubleBernoulli_one`, `Real.doubleBernoulli_two`, `Real.doubleBernoulli_three`, `Real.doubleBernoulli_two_add_complement_ne_zero`: explicit low-degree closed forms ($n = 0, 1, 2, 3$) and even-index sharpness witness.

**Literature-linked results**

- *theorem, close match* — Establishes period symmetry, scaling homogeneity, smoothness across t = 0, and Taylor coefficient identification for the double Bernoulli generating kernel. (30 declarations; Dilcher 1996; Srivastava 2000)

**Sources**: [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Exponential Generating Series and Analytic Kernel for Euler Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.EulerGenerating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/EulerGenerating.lean) · 37 public theorems · 2 definitions · 488 lines

This module develops the formal exponential generating power series `PowerSeries.eulerPoly` of Euler polynomials over commutative $\mathbb{Q}$-algebras and the analytic Euler generating kernel `eulerGenKernel` on $\mathbb{C} \times \{z \in \mathbb{C} : \|z\| < \pi\}$, following: formal identities, derivatives, bridge to `PowerSeries.euler`, zeros of $e^z + 1$, Bernoulli-kernel reduction, holomorphicity, and convergent Taylor expansions on $\|z\| < \pi$ and $\lvert t \rvert < \pi$.

**Main declarations**

- `PowerSeries.eulerPoly`, `PowerSeries.eulerPoly_def`, `PowerSeries.coeff_eulerPoly`, `PowerSeries.constantCoeff_eulerPoly`, `PowerSeries.map_eulerPoly`, `PowerSeries.eulerPoly_ne_zero`, `PowerSeries.eulerPoly_zero_ne_one`: formal EGF and witnesses
- `PowerSeries.eulerPoly_eq_eulerPoly_zero_mul_rescale_exp`, `PowerSeries.eulerPoly_add_one_add`, `PowerSeries.exp_add_one_mul_eulerPoly`, `PowerSeries.exp_add_one_mul_eulerPoly_zero`, `PowerSeries.coeff_derivative_eulerPoly`, `PowerSeries.derivative_eulerPoly`, `PowerSeries.exp_add_one_mul_derivative_eulerPoly`, `PowerSeries.derivative_eulerPoly_eq`, `PowerSeries.rescale_two_eulerPoly_half`: formal identities, derivatives, and Euler-number bridge
- `eulerGenKernel`, `eulerGenKernel_def`, `eulerGenKernel_zero`, `eulerGenKernel_eq_exp_mul_zero`, `eulerGenKernel_add_one_add`, `mul_eulerGenKernel_eq_two_mul_bernoulliGenKernel_sub`, `Complex.exp_add_one_eq_zero_iff`, `Complex.exp_add_one_ne_zero_of_norm_lt_pi`, `Complex.exists_norm_eq_pi_exp_add_one_eq_zero`: kernel, zero locus, and disk sharpness
- `differentiableAt_eulerGenKernel`, `differentiableOn_eulerGenKernel`, `analyticOnNhd_eulerGenKernel`, `differentiableAt_uncurry_eulerGenKernel`, `differentiableOn_uncurry_eulerGenKernel`, `continuousOn_uncurry_eulerGenKernel`, `hasSum_aeval_euler_mul_pow_div_factorial`, `tsum_aeval_euler_mul_pow_div_factorial`, `summable_norm_aeval_euler_mul_pow_div_factorial`, `iteratedDeriv_eulerGenKernel_zero`, `ofReal_eulerFun_eq_aeval`, `hasSum_eulerFun_mul_pow_div_factorial`, `tsum_eulerFun_mul_pow_div_factorial`, `hasSum_eulerFun_zero_div_factorial_one`: regularity, Taylor derivatives at $0$, and convergent complex/real series

**Literature-linked results**

- *theorem, exact match* — Proves Appell formal identities, pole location at |z| = pi, holomorphicity, and convergent complex and real Taylor expansions on |z| &lt; pi. (37 declarations; Arakawa, Ibukiyama & Kaneko 2014; Srivastava 2000)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Euler–Maclaurin Summation on the Unit Interval and Digamma Harmonic Differences

`PaperLib.NumberTheory.BernoulliPolynomial.EulerMaclaurin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/EulerMaclaurin.lean) · 7 public theorems · 1 definitions · 242 lines

This module formalizes subinterval integration by parts with midpoint-regularized periodic Bernoulli kernels (`Real.periodicBernoulli`), Lampret's Euler–Maclaurin summation formula on $[0, 1]$ (`Bernoulli.euler_maclaurin_sum_range`) with integral remainder (`Bernoulli.eulerMaclaurinRemainder`), and the finite shifted harmonic sum and Euler reflection identities for the complex digamma function (`Complex.sum_Ico_inv_add_eq_digamma_sub`, `Complex.digamma_one_sub_sub_digamma_one_add`).

**Main declarations**

- `Bernoulli.eulerMaclaurinRemainder`, `Bernoulli.eulerMaclaurinRemainder_def`: Euler–Maclaurin integral remainder $R_{p, n}(g)$ on $[0, 1]$.
- `Bernoulli.hasDerivAt_iteratedDerivWithin_Icc_of_mem_Ioo`, `Bernoulli.integral_periodicBernoulli_mul_eq_sum`, `Bernoulli.integral_periodicBernoulli_mul_deriv`: interior differentiability of iterated derivatives on $[0, 1]$ and subinterval integration by parts against $\widetilde{B}_k(-n x)$.
- `Bernoulli.euler_maclaurin_sum_range`: Lampret's Euler–Maclaurin summation formula on $[0, 1]$.
- `Complex.sum_Ico_inv_add_eq_digamma_sub`, `Complex.digamma_one_sub_sub_digamma_one_add`: finite shifted harmonic difference and shifted reflection identity for `Complex.digamma`.

**Literature-linked results**

- *theorem, close match* — Proves Euler–Maclaurin summation on finite ranges and derives finite harmonic-difference and reflection formulas for the complex digamma function. (7 declarations; Arakawa, Ibukiyama & Kaneko 2014; Srivastava 2000)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Euler Polynomials, Umbral Evaluation Functionals, and Power-Sum Identities

`PaperLib.NumberTheory.BernoulliPolynomial.EulerPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/EulerPolynomial.lean) · 65 public theorems · 5 definitions · 717 lines

This module develops linear umbral evaluation functionals on polynomial rings over commutative $\mathbb{Q}$-algebras, Gessel's umbral shift formula, generalized Faulhaber and Z.-H. Sun arithmetic-progression power sums, Appell addition and duplication identities for Bernoulli polynomials, and the algebraic and real theory of classical Euler polynomials and Euler numbers, following:

- $R$-linear Bernoulli and uniform umbral evaluation functionals `Polynomial.bernoulliUmbralEval` ($X^n \mapsto B_n$) and `Polynomial.uniformUmbralEval` ($X^n \mapsto \frac{1}{n + 1}$), together with the unit-interval integral representation on $\mathbb{R}[X]$;
- Gessel's umbral shift identity, generalized Faulhaber power sums over commutative $\mathbb{Q}$-algebras, and Z.-H. Sun's arithmetic-progression power-sum formula `Bernoulli.sum_filter_modEq_pow`;
- Appell translation, monomial expansion, real/complex evaluation bridges, low-degree formulas, and duplication identities for `Polynomial.bernoulli` and `bernoulliFun`;
- classical Euler polynomials `Polynomial.euler`, real Euler polynomial functions `eulerFun`, and classical Euler numbers `eulerNumber`, including their difference equation, formal derivative, reflection symmetry, Appell addition formula, endpoint values, odd-index vanishing, and explicit low-degree evaluations.

**Main declarations**

- `Polynomial.bernoulliUmbralEval`, `Polynomial.uniformUmbralEval`: $R$-linear Bernoulli and uniform umbral evaluation functionals on $R[X]$ over any commutative $\mathbb{Q}$-algebra $R$
- `Polynomial.bernoulliUmbralEval_comp_C_add_natCast_add_X`, `Polynomial.sum_range_add_pow`, `Bernoulli.sum_filter_modEq_pow`: Gessel's iterated umbral shift, generalized Faulhaber power sums, and Z.-H. Sun's arithmetic-progression power-sum formula
- `Polynomial.aeval_bernoulli_add`, `bernoulliFun_add`, `bernoulliFun_duplication`, `ofReal_bernoulliFun_eq_aeval`: Appell translation, duplication, and complex evaluation bridge for Bernoulli polynomials
- `Polynomial.euler`, `eulerFun`, `eulerNumber`: classical Euler polynomials $E_n(X) \in \mathbb{Q}[X]$, real evaluations $E_n(x)$, and classical Euler numbers $E_n = 2^n E_n(1/2)$
- `Polynomial.euler_comp_X_add_one_add`, `Polynomial.derivative_euler_add_one`, `Polynomial.euler_comp_one_sub_X`, `Polynomial.aeval_euler_add`, `eulerNumber_two_mul_add_one`: defining difference equation, formal derivative, reflection symmetry, Appell addition formula, and odd-index vanishing for Euler polynomials and numbers

**Literature-linked results**

- *theorem, close match* — Establishes umbral shift formulas, arithmetic-progression power sums, Appell addition/reflection/multiplication laws, and bridges between Euler and Bernoulli polynomials. (65 declarations; Arakawa, Ibukiyama & Kaneko 2014; Srivastava 2000; Sun 2003)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*; [Sun 2003](https://doi.org/10.1016/s0195-6698(03)00062-3), *Combinatorial identities in dual sequences*


### Two-Sided Zeta Bounds for Even Bernoulli Numbers and Sieved Zeta Log-Convexity

`PaperLib.NumberTheory.BernoulliPolynomial.EvenBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/EvenBounds.lean) · 25 public theorems · 1 definitions · 627 lines

This module develops Euler's zeta formula, strict sign alternation, half-point Bernoulli polynomial differences, Dilcher's specialized even-product binomial sum, two-sided Abramowitz–Stegun bounds for even Riemann zeta values and even Bernoulli numbers, and strict log-convexity of the sieved even zeta series $(1 - N^{-2r}) \zeta(2r)$, following:

- Euler's even-zeta identity expressing $B_{2n}$ and $|B_{2n}|$ via $\sum_{k=1}^\infty k^{-2n}$, strict positivity of $(-1)^{n+1} B_{2n}$ in $\mathbb{R}$ and $\mathbb{Q}$, the half-point difference $B_{2n}(1/2) - B_{2n}(0) = 2(2^{-2n} - 1) B_{2n}$, and the Dilcher specialization for $\sum_{j=0}^{k-1} \binom{2k+2}{2j+2} |(B_{2j+2}(1/2) - B_{2j+2}(0))(B_{2k-2j}(1/2) - B_{2k-2j}(0))|$;
- strict two-sided dyadic bounds $1 < \zeta(2n) < (1 - 2^{1-2n})^{-1}$ for $n \ge 1$, the resulting Abramowitz–Stegun inequalities for $|B_{2n}|$, sharpness at $n = 0$, and the $n = 1$ witness;
- the sieved even zeta series `Bernoulli.sievedEvenZeta` $(1 - N^{-2r}) \zeta(2r)$, its coprime-to-$N$ Dirichlet series `HasSum` representation, its bridge to $(N^{2r} - 1)|B_{2r}| / (2r)!$, strict log-convexity $S_N(r)^2 < S_N(r - 1) S_N(r + 1)$ for $N \ge 2$ and $r \ge 2$, strict monotonicity of consecutive ratios, and strict decrease of symmetric products $S_N(j + 1) S_N(k - j)$.

**Main declarations**

- `Bernoulli.bernoulli_two_mul_eq_zeta`, `Bernoulli.mul_bernoulli_two_mul_pos`, `Bernoulli.mul_bernoulli_two_mul_rat_pos`, `Bernoulli.abs_bernoulli_two_mul_eq_mul`, `Bernoulli.abs_bernoulli_two_mul_eq_zeta`: Euler's even-zeta representation and alternating sign of $B_{2n}$
- `Bernoulli.bernoulliFun_two_mul_half_sub_zero`, `Bernoulli.bernoulli_two_mul_eq_bernoulliFun_half_sub_zero_div`, `Bernoulli.sum_choose_abs_bernoulliFun_half_sub_zero`, `Bernoulli.sum_choose_abs_bernoulliFun_half_sub_zero_eq_abs`: half-point Bernoulli polynomial difference and Dilcher even-product binomial sum
- `Bernoulli.one_lt_tsum_one_div_nat_pow_even`, `Bernoulli.tsum_one_div_nat_pow_even_lt`, `Bernoulli.two_mul_factorial_div_two_pi_pow_lt_abs_bernoulli`, `Bernoulli.abs_bernoulli_lt_two_mul_factorial_div_two_pi_pow_mul`: two-sided Abramowitz–Stegun inequalities for $\zeta(2n)$ and $|B_{2n}|$
- `Bernoulli.sievedEvenZeta`, `Bernoulli.hasSum_sievedEvenZeta`, `Bernoulli.pow_sub_one_mul_abs_bernoulli_div_factorial`, `Bernoulli.sievedEvenZeta_sq_lt`, `Bernoulli.sievedEvenZeta_div_lt`, `Bernoulli.sievedEvenZeta_mul_lt`: sieved even zeta series, Bernoulli bridge, strict log-convexity, and symmetric-product monotonicity

**Literature-linked results**

- *theorem, exact match* — Proves Euler's even-zeta identity, strict sign alternation, two-sided factorial/two-pi bounds for |B_{2n}|, and strict log-convexity of sieved even zeta sequences. (25 declarations; Arakawa, Ibukiyama & Kaneko 2014; Dilcher 1996)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*


### Frobenius--Euler Numbers, Polynomials, and Formal Exponential Generating Series

`PaperLib.NumberTheory.BernoulliPolynomial.FrobeniusEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/FrobeniusEuler.lean) · 31 public theorems · 3 definitions · 629 lines

Flags: 1 formalization caveat

This module develops the classical Frobenius--Euler numbers $H_n(u) \in K$ and Frobenius--Euler polynomials $H_n(u, X) \in K[X]$ over a field $K$ for a parameter $u \ne 1$, together with their formal exponential generating power series $\mathcal{H}(u, x, X) \in K\llbracket X \rrbracket$, following:

- recursive definition of the Frobenius--Euler numbers $H_0(u) = 1$ and $H_{m+1}(u) = (u - 1)^{-1} \sum_{k=0}^m \binom{m+1}{k} H_k(u)$, umbral recurrence $\sum_{k=0}^n \binom{n}{k} H_k(u) - u H_n(u) = \delta_{n,0}(1 - u)$, uniqueness, field-homomorphism preservation, and specialization $H_n(-1) = E_n(0)$ to Euler polynomials;
- Frobenius--Euler polynomials $H_n(u, X) = \sum_{k=0}^n \binom{n}{k} H_k(u) X^{n-k} \in K[X]$, endpoint values $H_n(u, 0) = H_n(u)$ and $H_n(u, 1) = u H_n(u) + \delta_{n,0}(1 - u)$, difference equation $H_n(u, X + 1) - u H_n(u, X) = (1 - u) X^n$, two-step value $H_n(u, 2) = 1 - u + u^2 H_n(u)$ ($n \ge 1$), Appell addition formula $H_n(u, x + y) = \sum_{k=0}^n \binom{n}{k} H_k(u, x) y^{n-k}$, reflection symmetry $H_n(u, 1 - X) = (-1)^n H_n(u^{-1}, X)$ ($u \ne 0, 1$), and $H_n(-1, X) = E_n(X)$;
- formal exponential generating power series `Bernoulli.frobeniusEulerPolyEGF` over commutative $\mathbb{Q}$-algebra fields, multiplicative factorization $\mathcal{H}(u, x, X) = \mathcal{H}(u, 0, X)\exp(x X)$, and functional equation $(\exp(X) - C(u))\,\mathcal{H}(u, x, X) = (1 - u)\exp(x X)$.

**Main declarations**

- `Bernoulli.frobeniusEulerNumber`, `Bernoulli.frobeniusEulerNumber_def`, `Bernoulli.frobeniusEulerNumber_zero`, `Bernoulli.frobeniusEulerNumber_succ`, `Bernoulli.frobeniusEulerNumber_one`, `Bernoulli.frobeniusEulerNumber_two`, `Bernoulli.map_frobeniusEulerNumber`, `Bernoulli.sum_choose_frobeniusEulerNumber_sub_mul`, `Bernoulli.eq_frobeniusEulerNumber_of_umbral`, `Bernoulli.frobeniusEulerNumber_neg_one`: Frobenius--Euler numbers
- `Bernoulli.frobeniusEulerPoly`, `Bernoulli.frobeniusEulerPoly_def`, `Bernoulli.eval_frobeniusEulerPoly`, `Bernoulli.aeval_frobeniusEulerPoly`, `Bernoulli.frobeniusEulerPoly_zero`, `Bernoulli.frobeniusEulerPoly_one`, `Bernoulli.frobeniusEulerPoly_eval_zero`, `Bernoulli.frobeniusEulerPoly_eval_one`, `Bernoulli.frobeniusEulerPoly_comp_X_add_one_sub`, `Bernoulli.eval_frobeniusEulerPoly_add_one_sub`, `Bernoulli.eval_frobeniusEulerPoly_two`, `Bernoulli.eval_frobeniusEulerPoly_add`, `Bernoulli.frobeniusEulerPoly_comp_one_sub_X`, `Bernoulli.eval_frobeniusEulerPoly_one_sub`, `Bernoulli.frobeniusEulerPoly_neg_one`: Frobenius--Euler polynomials and identities
- `Bernoulli.frobeniusEulerPolyEGF`, `Bernoulli.frobeniusEulerPolyEGF_def`, `Bernoulli.coeff_frobeniusEulerPolyEGF`, `Bernoulli.constantCoeff_frobeniusEulerPolyEGF`, `Bernoulli.frobeniusEulerPolyEGF_eq_zero_mul_rescale_exp`, `Bernoulli.exp_sub_C_mul_frobeniusEulerPolyEGF`: formal exponential generating series

**Literature-linked results**

- *theorem, exact match* — Proves the umbral recurrence, Appell addition and differentiation laws, generating-series functional equation, and specialization at u = -1 to classical Euler polynomials. (31 declarations; Kurt & Simsek 2013; Kim 2012)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Kurt & Simsek 2013](https://doi.org/10.1186/1687-1847-2013-1), *On the generalized Apostol-type Frobenius-Euler polynomials*; [Kim 2012](https://doi.org/10.1016/j.jnt.2012.05.033), *Identities involving Frobenius–Euler polynomials arising from non-linear differential equations*


### Generalized (Nörlund) Bernoulli Numbers

`PaperLib.NumberTheory.BernoulliPolynomial.GeneralizedBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/GeneralizedBernoulli.lean) · 31 public theorems · 4 definitions · 552 lines

This module develops the generalized (Nörlund) Bernoulli numbers $B_n^{(m)} \in \mathbb{Q}$ of integer order $m \in \mathbb{Z}$, characterized over any commutative $\mathbb{Q}$-algebra $R$ by the formal exponential generating series $\bigl(\frac{X}{e^X - 1}\bigr)^m = \sum_{n=0}^{\infty} B_n^{(m)} \frac{X^n}{n!}$.

**Main declarations**

- `Bernoulli.expDivX`, `Bernoulli.expDivX_def`, `Bernoulli.coeff_expDivX`, `Bernoulli.constantCoeff_expDivX`, `Bernoulli.map_expDivX`, `Bernoulli.X_mul_expDivX`, `Bernoulli.expDivX_mul_bernoulliPowerSeries`, `Bernoulli.bernoulliPowerSeries_mul_expDivX`: divided exponential power series $\frac{e^X - 1}{X} = \sum_{n=0}^\infty \frac{X^n}{(n + 1)!}$ and its multiplicative inverse relation with `bernoulliPowerSeries`
- `PowerSeries.bernoulliPowerSeriesUnit`, `PowerSeries.bernoulliPowerSeriesUnit_def`, `PowerSeries.val_bernoulliPowerSeriesUnit`, `Bernoulli.expDivXUnit`, `Bernoulli.expDivXUnit_def`, `Bernoulli.val_expDivXUnit`, `Bernoulli.inv_bernoulliPowerSeriesUnit`, `Bernoulli.inv_expDivXUnit`: unit packaging of `bernoulliPowerSeries` and `Bernoulli.expDivX` in $(R\llbracket X \rrbracket)^\times$
- `Bernoulli.generalized`, `Bernoulli.generalized_def`, `Bernoulli.coeff_bernoulliPowerSeriesUnit_zpow`, `Bernoulli.coeff_expDivXUnit_neg_zpow`: generalized (Nörlund) Bernoulli numbers $B_n^{(m)} \in \mathbb{Q}$ and generating series bridges over arbitrary commutative $\mathbb{Q}$-algebras
- `Bernoulli.generalized_zero_right`, `Bernoulli.generalized_zero_left`, `Bernoulli.generalized_one_left`, `Bernoulli.generalized_neg_one_left`, `Bernoulli.generalized_one_right`: basic evaluations $B_0^{(m)} = 1$, $B_n^{(0)} = \delta_{n,0}$, $B_n^{(1)} = B_n$, $B_n^{(-1)} = \frac{1}{n+1}$, and $B_1^{(m)} = -\frac{m}{2}$
- `Bernoulli.generalized_add_left`: binomial convolution additivity in the order parameter $k + m$
- `PowerSeries.derivative_units_zpow`, `Bernoulli.intCast_smul_bernoulliPowerSeriesUnit_zpow_add_one`, `Bernoulli.generalized_succ_order`: differential equation for integer powers of `PowerSeries.bernoulliPowerSeriesUnit` and Nörlund's order-shift recurrence
- `Bernoulli.X_pow_mul_expDivX_pow`, `Bernoulli.choose_mul_generalized_neg_eq_stirlingSecond`: Stirling bridge $\binom{n + k}{k} B_n^{(-k)} = \genfrac{\{}{\}}{0pt}{}{n + k}{k}$
- `Bernoulli.generalized_two_two`, `Bernoulli.generalized_neg_two_two`, `Bernoulli.generalized_two_four`, `Bernoulli.generalized_two_two_ne_neg_two_two`: explicit rational evaluations and non-vacuity witnesses

**Literature-linked results**

- *theorem, close match* — Proves order-addition convolution identities, differential order-shift recurrences, and Stirling-number bridges for integer-order Nörlund Bernoulli numbers. (31 declarations; Dilcher 1996; Srivastava 2000)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Complex Bernoulli Exponential Generating Kernel and Uniform Factorial Decay

`PaperLib.NumberTheory.BernoulliPolynomial.GeneratingKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/GeneratingKernel.lean) · 30 public theorems · 1 definitions · 606 lines

This module develops the removable-singularity complex exponential generating kernel of the Bernoulli polynomials, its holomorphic and real-analytic regularity on $\{z \in \mathbb{C} : \|z\| < 2\pi\}$, its iterated complex derivatives and convergent Taylor series, uniform Cauchy coefficient estimates on compact subsets of $\mathbb{C}$, and sharp Fourier factorial decay bounds and uniform convergence on closed subdisks, following:

- the complex Bernoulli exponential generating kernel `Bernoulli.bernoulliGenKernel`, equal to $1$ at $z = 0$ and $\frac{z e^{x z}}{e^z - 1}$ for $z \ne 0$;
- characterization of the roots of $e^z - 1 = 0$, factorization via `dslope Complex.exp 0`, holomorphicity and analyticity in $z$ on $\|z\| < 2\pi$, and joint complex differentiability and continuity on $\mathbb{C} \times \{z \in \mathbb{C} : \|z\| < 2\pi\}$;
- identification of the $k$-th complex derivative at $z = 0$ with $B_k(x)$, absolute summability and Taylor convergence of $\sum_{k=0}^\infty B_k(x) \frac{z^k}{k!} = g(x, z)$ on $\|z\| < 2\pi$, and uniform Cauchy coefficient bounds on bounded sets $\|x\| \le M$ and on $[0, 1]$;
- the sharp Fourier factorial bound $|B_k(y) / k!| \le 4 / (2\pi)^k$ for $y \in [0, 1]$ and $y = \{x\}$, together with uniform convergence of the norm and complex partial sums on $\{z \in \mathbb{C} : \|z\| \le R\} \times [0, 1]$ and $\{z \in \mathbb{C} : \|z\| \le R\} \times \mathbb{R}$ for every $0 \le R < 2\pi$.

**Main declarations**

- `Bernoulli.bernoulliGenKernel`: removable-singularity complex exponential generating kernel $g(x, z)$ of the Bernoulli polynomials
- `Bernoulli.exp_sub_one_eq_zero_iff`, `Bernoulli.differentiableOn_bernoulliGenKernel`, `Bernoulli.analyticOnNhd_bernoulliGenKernel`, `Bernoulli.differentiableOn_uncurry_bernoulliGenKernel`: zero locus of $e^z - 1$, slicewise analyticity, and joint holomorphicity on $\mathbb{C} \times \{\|z\| < 2\pi\}$
- `Bernoulli.iteratedDeriv_bernoulliGenKernel_zero`, `Bernoulli.hasSum_aeval_bernoulli_mul_pow_div_factorial`, `Bernoulli.exists_norm_aeval_bernoulli_div_factorial_le_of_norm_le`: Taylor derivatives at $z = 0$, convergent exponential generating series on $\|z\| < 2\pi$, and uniform Cauchy bounds
- `Bernoulli.abs_bernoulliFun_div_factorial_le_of_mem_Icc`, `Bernoulli.tendstoUniformlyOn_bernoulliFun_gen`, `Bernoulli.tendstoUniformlyOn_bernoulliFun_fract_gen`: sharp $4 / (2\pi)^k$ factorial decay on $[0, 1]$ and uniform convergence on closed subdisks of radius $R < 2\pi$

**Literature-linked results**

- *theorem, exact match* — Establishes holomorphicity on |z| &lt; 2 pi, iterated derivative identification with Bernoulli polynomials, Cauchy coefficient bounds, and uniform Taylor convergence. (30 declarations; Arakawa, Ibukiyama & Kaneko 2014; Srivastava 2000)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Classical Genocchi Numbers, Genocchi Polynomials, and Bernoulli Number Bridges

`PaperLib.NumberTheory.BernoulliPolynomial.Genocchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/Genocchi.lean) · 39 public theorems · 4 definitions · 518 lines

This module develops the classical Genocchi numbers $G_n \in \mathbb{Q}$, the Genocchi polynomials $G_n(X) \in \mathbb{Q}[X]$, and their exponential generating power series over commutative $\mathbb{Q}$-algebras, following:

- recursive definition of `genocchiNumber` from the umbral recurrence $\sum_{k=0}^n \binom{n}{k} G_k + G_n = 2\delta_{n,1}$, and the Appell polynomial family `Polynomial.genocchi`;
- exponential generating series `PowerSeries.genocchi` and `PowerSeries.genocchiPoly`, their functional equations $(\exp(X) + 1)\,G(X) = 2X$, $G(x, X) = G(X)\exp(x X)$, and $G(x + 1, X) + G(x, X) = 2X\exp(x X)$, and the Bernoulli series identity $G(X) = 2(B(X) - B(2X))$;
- explicit Bernoulli bridge $G_n = 2(1 - 2^n)B_n$, odd vanishing $G_n = 0$ for odd $n > 1$, polynomial difference equation $G_n(X + 1) + G_n(X) = 2 n X^{n-1}$, and reflection symmetry $G_n(1 - X) = (-1)^{n+1} G_n(X)$.

**Main declarations**

- `genocchiNumber`, `sum_choose_genocchiNumber_add_genocchiNumber`, `genocchiNumber_eq_mul_bernoulli`, `genocchiNumber_eq_zero_of_odd`: Genocchi numbers, umbral recurrence, Bernoulli bridge, and odd vanishing
- `Polynomial.genocchi`, `Polynomial.genocchi_comp_X_add_one_add`, `Polynomial.genocchi_comp_one_sub_X`: Genocchi polynomials, difference equation, and reflection
- `PowerSeries.genocchi`, `PowerSeries.genocchiPoly`, `PowerSeries.exp_add_one_mul_genocchi`, `PowerSeries.genocchiPoly_eq_genocchi_mul_rescale_exp`, `PowerSeries.exp_add_one_mul_genocchiPoly`, `PowerSeries.genocchiPoly_add_one_add`, `PowerSeries.genocchi_eq_sub_rescale_bernoulliPowerSeries`: exponential generating series and functional identities over commutative $\mathbb{Q}$-algebras

**Literature-linked results**

- *theorem, close match* — Proves the umbral recurrence, Appell properties, odd-index vanishing above n = 1, and the exact identity G_n = 2(1 - 2^n) B_n. (39 declarations; Kim 2006; Srivastava 2000)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Kim 2006](https://doi.org/10.1016/j.jmaa.2006.03.037), *On the q-extension of Euler and Genocchi numbers*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Integrality and Odd-Part Divisibility of Genocchi Numbers

`PaperLib.NumberTheory.BernoulliPolynomial.GenocchiIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/GenocchiIntegrality.lean) · 26 public theorems · 1 definitions · 535 lines

This module establishes the classical arithmetic theory of the Genocchi numbers $G_n = 2(1 - 2^n) B_n$ (Genocchi, 1852; Comtet, 1974) and its consequences for the constant terms $E_n(0)$ of Euler polynomials:

1. **Euler–Genocchi origin bridge**: over every commutative $\mathbb{Q}$-algebra $R$, $(n + 1) E_n(0) = G_{n+1}$ and $E_n(0) = G_{n+1} / (n + 1)$, with rational and real specializations (`Polynomial.aeval_euler_zero_eq_genocchiNumber`, `Polynomial.aeval_euler_zero_div`, `Polynomial.eval_euler_zero_eq_genocchiNumber_div`, `Bernoulli.eulerFun_zero_eq_genocchiNumber_div`).
2. **Genocchi's integrality theorem (1852)**: every Genocchi number $G_n \in \mathbb{Q}$ has reduced denominator $1$ (`Bernoulli.genocchiNumber_den_eq_one`, `Bernoulli.exists_intCast_eq_genocchiNumber`), proved via the von Staudt–Clausen theorem and Fermat's little theorem. We package the canonical integer sequence `Bernoulli.intGenocchi` together with its cast lemmas and initial values through $n = 8$.
3. **Odd-part divisibility and dyadic denominators**: for every integer $n \ge 1$, the odd part $n_{\mathrm{odd}} = \mathrm{ordCompl}_2(n)$ divides $G_n$ in $\mathbb{Z}$ (`Bernoulli.ordCompl_two_dvd_natAbs_intGenocchi`, `Bernoulli.ordCompl_two_dvd_intGenocchi`), combining Adams's congruence when $(q - 1) \nmid 2k$ with an elementary $q$-adic lifting identity and von Staudt–Clausen squarefreeness when $(q - 1) \mid 2k$. Consequently, for every $n \in \mathbb{N}$, $\mathrm{den}(G_{n+1} / (n + 1)) \mid 2^{v_2(n + 1)}$ and $G_{n+1} / (n + 1) = a / 2^e$ with $a \in \mathbb{Z}$ and $e \le v_2(n + 1)$ (`Bernoulli.den_genocchiNumber_div_dvd_two_pow`, `Bernoulli.exists_dyadic_genocchiNumber_div`), with sharpness witnessed at $n = 6$ ($|G_6| = 3 = 6_{\mathrm{odd}}$) and $n = 7$ ($G_8 / 8 = 17 / 8$, $\mathrm{den} = 2^3 = 2^{v_2(8)}$).

**Main declarations**

- `Polynomial.aeval_euler_zero_eq_genocchiNumber`, `Polynomial.aeval_euler_zero_div`, `Polynomial.eval_euler_zero_eq_genocchiNumber_div`, `Bernoulli.eulerFun_zero_eq_genocchiNumber_div`: Euler polynomial evaluation at $0$ via $G_{n+1} / (n + 1)$
- `Bernoulli.genocchiNumber_den_eq_one`, `Bernoulli.exists_intCast_eq_genocchiNumber`: Genocchi's integrality theorem $G_n \in \mathbb{Z}$
- `Bernoulli.intGenocchi`, `Bernoulli.intGenocchi_def`, `Bernoulli.ratCast_intGenocchi`, `Bernoulli.cast_intGenocchi`: integer Genocchi sequence and $\mathbb{Q}$-algebra casts
- `Bernoulli.ordCompl_two_dvd_natAbs_intGenocchi`, `Bernoulli.ordCompl_two_dvd_intGenocchi`: divisibility of $G_n$ by the odd part $\mathrm{ordCompl}_2(n)$ for $n \ge 1$
- `Bernoulli.den_genocchiNumber_div_dvd_two_pow`, `Bernoulli.exists_dyadic_genocchiNumber_div`: dyadic denominator bound $\mathrm{den}(G_{n+1}/(n+1)) \mid 2^{v_2(n+1)}$ and dyadic representation

**Literature-linked results**

- *theorem, exact match* — Proves that every Genocchi number is an integer, relates E_n(0) to G_{n+1} / (n + 1), and establishes odd-part divisibility properties via Adams's congruence. (26 declarations; Comtet 1974; Arakawa, Ibukiyama & Kaneko 2014)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*


### Higher-Order Bernoulli Polynomials, Formal Lagrange Inversion, and Volkenborn Moments

`PaperLib.NumberTheory.BernoulliPolynomial.HigherOrderBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/HigherOrderBernoulli.lean) · 61 public theorems · 6 definitions · 1,055 lines

This module develops the general theory of higher-order Bernoulli (Nörlund) numbers $B_n^{(\alpha)} \in \mathbb{Q}$ and polynomials $B_n^{(\alpha)}(X) \in \mathbb{Q}[X]$ of order $\alpha \in \mathbb{N}$, their multinomial expansions and formal exponential generating series over arbitrary commutative $\mathbb{Q}$-algebras, formal Lagrange–Bürmann coefficient extraction along $\exp(X) - 1$ together with the Nörlund–Carlitz logarithmic power identity, and multivariate $p$-adic Volkenborn power-moment evaluations over $\mathbb{Z}_p^k$.

**Main declarations**

- `higherOrderBernoulli`, `higherOrderBernoulli_def`, `higherOrderBernoulli_div_factorial`, `Polynomial.higherOrderBernoulli`, `Polynomial.higherOrderBernoulli_def`, `Polynomial.higherOrderBernoulli_eq_sum_monomial`, `Polynomial.coeff_higherOrderBernoulli`, `Polynomial.aeval_higherOrderBernoulli`, `Polynomial.eval_higherOrderBernoulli`, `higherOrderBernoulliFun`, `higherOrderBernoulliFun_def`, `higherOrderBernoulliFun_eq_sum`: higher-order Bernoulli numbers, polynomials, algebra evaluations, and real functions
- `higherOrderBernoulli_zero_left`, `Polynomial.higherOrderBernoulli_zero_left`, `higherOrderBernoulli_one_left`, `Polynomial.higherOrderBernoulli_one_left`, `higherOrderBernoulli_zero_right`, `Polynomial.higherOrderBernoulli_zero_right`, `higherOrderBernoulli_one_right`, `Polynomial.higherOrderBernoulli_one_right`, `Polynomial.eval_zero_higherOrderBernoulli`, `Polynomial.aeval_higherOrderBernoulli_zero`, `higherOrderBernoulli_two_right`, `higherOrderBernoulli_three_right`, `higherOrderBernoulli_two_two`, `higherOrderBernoulli_three_two`, `higherOrderBernoulli_four_two`, `higherOrderBernoulli_two_three`, `higherOrderBernoulli_two_three_ne_zero`: classical specializations, low-degree closed forms, explicit values, and odd-index nonvanishing sharpness witness
- `PowerSeries.factorial_smul_coeff_pow_mk`, `higherOrderBernoulli_eq_sum_multinomial`: general exponential-generating multinomial power expansion and Bernoulli multinomial formula
- `PowerSeries.higherOrderBernoulli`, `PowerSeries.higherOrderBernoulli_def`, `PowerSeries.coeff_higherOrderBernoulli`, `PowerSeries.constantCoeff_higherOrderBernoulli`, `PowerSeries.higherOrderBernoulli_eq_pow`, `PowerSeries.map_higherOrderBernoulli`, `PowerSeries.higherOrderBernoulliPoly`, `PowerSeries.higherOrderBernoulliPoly_def`, `PowerSeries.coeff_higherOrderBernoulliPoly`, `PowerSeries.constantCoeff_higherOrderBernoulliPoly`, `PowerSeries.higherOrderBernoulliPoly_eq_pow_mul_rescale_exp`, `PowerSeries.higherOrderBernoulliPoly_zero`, `PowerSeries.map_higherOrderBernoulliPoly`: formal exponential generating series and factorizations in $R\llbracket X \rrbracket$
- `Polynomial.aeval_higherOrderBernoulli_add_order`, `higherOrderBernoulli_add_order`, `Polynomial.aeval_higherOrderBernoulli_add`, `Polynomial.higherOrderBernoulli_comp_X_add_C`, `Polynomial.aeval_higherOrderBernoulli_sub`, `Polynomial.higherOrderBernoulli_comp_C_sub_X`, `Polynomial.aeval_higherOrderBernoulli_add_natCast`, `Polynomial.higherOrderBernoulli_succ_comp_X_add_one_sub`, `Polynomial.aeval_higherOrderBernoulli_succ_add_one_sub`, `Polynomial.derivative_higherOrderBernoulli_succ`: order-addition convolution, Appell shift, reflection symmetry, forward difference, and formal derivative
- `PowerSeries.coeff_bernoulliPowerSeries_pow_succ_mul_exp`, `PowerSeries.coeff_eq_coeff_subst_exp_sub_one_mul`, `PowerSeries.logOverX`, `PowerSeries.logOverX_def`, `PowerSeries.coeff_logOverX`, `PowerSeries.constantCoeff_logOverX`, `PowerSeries.map_logOverX`, `PowerSeries.X_mul_logOverX`, `PowerSeries.subst_logOverX_exp_sub_one`, `PowerSeries.factorial_smul_coeff_logOverX_pow_mul_binomialSeries`, `PowerSeries.factorial_smul_coeff_logOverX_pow`: formal Lagrange–Bürmann inversion for $\exp(X) - 1$, divided logarithmic series, and Nörlund–Carlitz logarithmic power identity
- `PadicInt.iteratedVolkenbornIntegral_add_sum_pow_eq`, `PadicInt.iteratedVolkenbornIntegral_sum_pow_eq`: multivariate Volkenborn power-moment formulas

**Literature-linked results**

- *theorem, close match* — Proves multinomial expansions, Lagrange–Bürmann logarithmic power identities, and multivariate p-adic Volkenborn moment formulas for higher-order Bernoulli polynomials. (61 declarations; Arakawa, Ibukiyama & Kaneko 2014; Dilcher 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*


### Higher-Order Bernoulli Bridges: Falling Factorials, Milne-Thomson Recurrence, and Stirling Sums

`PaperLib.NumberTheory.BernoulliPolynomial.HigherOrderBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/HigherOrderBridge.lean) · 7 public theorems · 0 definitions · 364 lines

This module establishes algebraic and formal generating-series bridges connecting falling factorials, higher-order Bernoulli (Nörlund) polynomials $B_k^{(n)}(X)$ and numbers $B_k^{(n)}$, and signed Stirling numbers of the first kind $s(k, j)$ over arbitrary commutative $\mathbb{Q}$-algebras $R$:

1. **Falling-factorial bridge**: $(x)_k = B_k^{(k+1)}(x + 1)$ for all $k \in \mathbb{N}$ and $x \in R$, together with the polynomial identity $X^{\underline{k}} = B_k^{(k+1)}(X + 1)$ in $\mathbb{Q}[X]$.
2. **Milne-Thomson order-increment recurrence**: for all integers $n \ge 1$ and $k \ge 1$, $$B_k^{(n+1)}(X) = \left(1 - \frac{k}{n}\right) B_k^{(n)}(X) + k\left(\frac{X}{n} - 1\right) B_{k-1}^{(n)}(X)$$ in $\mathbb{Q}[X]$ and under evaluation at any $x \in R$.
3. **Lagrange–Bürmann Stirling–Bernoulli identities**: for $1 \le j \le k$, $$s(k, j) = \binom{k}{j} \frac{j}{k} B_{k-j}^{(k)},$$ and for $k \ge 1$, $$(x)_k = \sum_{j=0}^k \binom{k}{j} \frac{j}{k} B_{k-j}^{(k)} x^j.$$

**Main declarations**

- `Polynomial.descPochhammer_eq_higherOrderBernoulli_comp`, `Polynomial.descPochhammer_eval_eq_higherOrderBernoulli`: polynomial and $R$-algebra falling-factorial representation $(x)_k = B_k^{(k+1)}(x + 1)$.
- `Polynomial.higherOrderBernoulli_succ_order`, `Polynomial.aeval_higherOrderBernoulli_succ_order`: Milne-Thomson order-increment recurrence for higher-order Bernoulli polynomials.
- `Nat.signedStirlingFirst_eq_choose_mul_higherOrderBernoulli`, `Polynomial.descPochhammer_eval_eq_sum_higherOrderBernoulli`: Lagrange–Bürmann Stirling–Bernoulli closed form and falling-factorial expansion.
- `Polynomial.exists_bernoulliBridge_witness`: non-vacuity witness on $\mathbb{Q}$ and $k \ge 1$ guard sharpness witness at $k = 0$.

**Literature-linked results**

- *theorem, close match* — Proves the falling-factorial identity (x)_k = B_k^(k+1)(x + 1), Milne-Thomson's order-increment recurrence, and exact conversion formulas with signed Stirling numbers of the first kind. (7 declarations; Dilcher 1996; Howard 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*


### Hyperbolic Generating Series, Euler and Bernoulli Recurrences, and Negative Zeta Values

`PaperLib.NumberTheory.BernoulliPolynomial.HyperbolicGenerating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/HyperbolicGenerating.lean) · 54 public theorems · 4 definitions · 901 lines

This module develops formal exponential generating power series and convergent real hyperbolic Taylor series for the classical Euler numbers and rescaled even Bernoulli numbers, derives the even Euler and rescaled Bernoulli binomial recurrences over commutative $\mathbb{Q}$-algebras, and records the real and complex special values of `riemannZeta` at nonpositive integers, following:

- formal power series `PowerSeries.euler`, `PowerSeries.cosh`, `PowerSeries.sinh`, and `PowerSeries.rescaledBernoulli` in $R\llbracket X \rrbracket$, with $\cosh(X)\mathcal{E}(X) = 1$ and $\cosh(X)\mathcal{B}_{\mathrm{resc}}(X) = -\sinh(X)$;
- even Euler and rescaled Bernoulli factorial and binomial recurrences over $\mathbb{Q}$ and $R$;
- real hyperbolic Bernoulli identities, factorial bounds $|E_n| \le n!$ and $|B_{2m}| \le (2m)! / (2\pi)^{2m-1}$, convergent Taylor series for $1 / \cosh x$ and $-\tanh x$, and real and complex values of `riemannZeta` at $-k$ and $-1 - 2m$.

**Main declarations**

- `PowerSeries.euler`, `PowerSeries.cosh`, `PowerSeries.sinh`, `PowerSeries.rescaledBernoulli`, `PowerSeries.cosh_mul_euler`, `PowerSeries.cosh_mul_rescaledBernoulli`: formal generating series
- `sum_choose_two_mul_eulerNumber`, `Bernoulli.one_add_sum_bernoulli_four_sub_sixteen_factorial`, `Bernoulli.one_add_sum_choose_bernoulli_four_sub_sixteen`: Euler and Bernoulli recurrences
- `Real.exp_bernoulli_combination_eq_neg_tanh`, `Real.cosh_mul_exp_bernoulli_combination_eq_neg_sinh`, `hasSum_eulerNumber_div_factorial`, `Bernoulli.hasSum_rescaled_bernoulli_div_factorial`: real hyperbolic series and bounds
- `riemannZeta_neg_nat_im`, `riemannZeta_neg_nat_re`, `riemannZeta_neg_two_mul_sub_one`, `riemannZeta_neg_two_mul_sub_one_re`: negative-integer values of `riemannZeta`

**Literature-linked results**

- *theorem, exact match* — Establishes even Euler and rescaled Bernoulli binomial recurrences, convergent real hyperbolic Taylor series, and special values zeta(-n) = -B_{n+1} / (n + 1). (54 declarations; Arakawa, Ibukiyama & Kaneko 2014; Washington 1997)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*


### Hypergeometric Bernoulli Numbers, Polynomials, and Howard's Zero-Free Disk

`PaperLib.NumberTheory.BernoulliPolynomial.HypergeometricBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/HypergeometricBernoulli.lean) · 63 public theorems · 6 definitions · 1,062 lines

This module develops Howard's hypergeometric Bernoulli numbers $B_{N, n} \in \mathbb{Q}$ (`Bernoulli.bernoulliHypergeom`) and polynomials $B_{N, n}(X) \in \mathbb{Q}[X]$ (`Polynomial.bernoulliHypergeom`) via the reciprocal of $\mathcal{F}_N(X) = \sum_{m=0}^\infty \frac{N!}{(N + m)!} X^m = {}_1F_1(1; N + 1; X)$:

1. **Formal generating series**: `PowerSeries.hypergeomExpTail`, unitness, truncated-exponential identity, `Bernoulli.bernoulliHypergeom`, `Polynomial.bernoulliHypergeom`, `PowerSeries.hypergeomBernoulli`, and `PowerSeries.hypergeomBernoulliPoly`.
2. **Algebraic identities and recurrences**: specialization $N = 1$ to `bernoulli` / `Polynomial.bernoulli`, Appell addition, derivatives, unit-shift formulas, triangular recurrence, and closed forms for $n \le 4$ ($B_{2, 3} = 1 / 90$).
3. **Howard's zero-free disk and analytic kernel**: Kummer bridge `Complex.kummerM 1 (N + 1) z`, Howard's zero-free theorem on $\|z\| < 2\pi$ ($1 \le N$) with boundary zero at $N = 1$, $z = 2\pi i$, and holomorphicity, iterated derivatives at $0$, and convergent Taylor series of `Bernoulli.hypergeomBernoulliGenKernel`.

**Main declarations**

- `PowerSeries.hypergeomExpTail`, `PowerSeries.isUnit_hypergeomExpTail`, `PowerSeries.X_pow_mul_hypergeomExpTail`, `Bernoulli.bernoulliHypergeom`, `Polynomial.bernoulliHypergeom`, `PowerSeries.hypergeomBernoulli`, `PowerSeries.hypergeomBernoulliPoly`, `PowerSeries.hypergeomExpTail_mul_hypergeomBernoulli`, `PowerSeries.hypergeomExpTail_mul_hypergeomBernoulliPoly`
- `Bernoulli.bernoulliHypergeom_one`, `Polynomial.bernoulliHypergeom_one`, `Polynomial.aeval_bernoulliHypergeom_add`, `Polynomial.derivative_bernoulliHypergeom`, `Polynomial.aeval_bernoulliHypergeom_add_one`, `Polynomial.eval_one_bernoulliHypergeom`, `Polynomial.sum_choose_add_aeval_bernoulliHypergeom`, `Bernoulli.bernoulliHypergeom_eq_neg_sum`, `Bernoulli.bernoulliHypergeom_two_three`, `Bernoulli.bernoulliHypergeom_four_right`
- `Complex.hasSum_kummerM_one_add_one`, `Complex.pow_div_factorial_mul_kummerM_one_add_one`, `Complex.kummerM_one_add_one_ne_zero_of_norm_lt_two_pi`, `Complex.exists_norm_eq_two_pi_kummerM_one_two_eq_zero`, `Bernoulli.hypergeomBernoulliGenKernel`, `Bernoulli.analyticOnNhd_hypergeomBernoulliGenKernel`, `Bernoulli.iteratedDeriv_hypergeomBernoulliGenKernel_zero`, `Bernoulli.hasSum_aeval_bernoulliHypergeom_mul_pow_div_factorial`, `Bernoulli.summable_norm_aeval_bernoulliHypergeom_mul_pow_div_factorial`

**Literature-linked results**

- *theorem, exact match* — Proves Appell differentiation and binomial recurrences, specialization at N = 1 to classical Bernoulli polynomials, and analytic generating-kernel convergence on a zero-free disk. (63 declarations; Hassen & Nguyen 2008; Kamano 2010)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Hassen & Nguyen 2008](https://doi.org/10.1142/s1793042108001754), *Hypergeometric Bernoulli polynomials and Appell sequences*; [Kamano 2010](https://doi.org/10.1016/j.jnt.2010.04.005), *Sums of products of hypergeometric Bernoulli numbers*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*


### Shifted Bilateral Lerch–Fourier Series and Periodic Bernoulli Fourier Analysis

`PaperLib.NumberTheory.BernoulliPolynomial.LerchFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/LerchFourier.lean) · 65 public theorems · 6 definitions · 958 lines

Flags: 1 formalization caveat

Principal-branch complex power bounds on $\mathbb{R} \setminus \{0\}$, the shifted bilateral Lerch–Fourier series $L_s(x, c)$ (`Bernoulli.lerchFourier`) on $\{\mathrm{Re}(s) > 1\}$, Fourier kernel integrals, periodic Bernoulli Fourier expansions ($k \ge 2$) and $B_2$ convolution, and pointwise convergence of $k = 1$ symmetric partial sums (`Bernoulli.lerchFourierSymmSum`).

**Main declarations**

- `Bernoulli.neg_one_cpow_eq_exp`, `Bernoulli.neg_one_cpow_neg_eq_exp`, `Bernoulli.ofReal_neg_cpow_of_pos`, `Bernoulli.one_div_ofReal_neg_cpow_of_pos`, `Bernoulli.two_pi_I_cpow_ne_zero`, `Bernoulli.norm_one_div_ofReal_cpow_le`
- `Bernoulli.lerchFourierTerm`, `Bernoulli.lerchFourierSeries`, `Bernoulli.lerchFourier`, `Bernoulli.lerchFourierMajorant`, `Bernoulli.lerchFourierStripMajorant`, `Bernoulli.tendstoUniformly_lerchFourierTerm`, `Bernoulli.norm_lerchFourierTerm_intCast_le`, `Bernoulli.continuousOn_lerchFourierSeries`, `Bernoulli.differentiableOn_lerchFourierSeries`, `Bernoulli.continuousOn_lerchFourier`, `Bernoulli.differentiableOn_lerchFourier`, `Bernoulli.continuous_lerchFourier_mul_exp`
- `Bernoulli.integral_lerchFourier_mul_exp_eq_ite`, `Bernoulli.neg_cpow_div_gamma_mul_integral_lerchFourier`, `Bernoulli.integral_lerchFourier_mul_exp_of_add_ne_zero`, `Bernoulli.integral_lerchFourier_mul_exp_of_mem_int_add`, `Bernoulli.integral_lerchFourier_intCast`, `Bernoulli.integral_aeval_bernoulli_mul_exp`, `Bernoulli.integral_bernoulliFun_mul_exp`, `Bernoulli.neg_two_pi_I_mul_integral_aeval_bernoulli_one_mul_exp`
- `Bernoulli.hasSum_exp_div_intCast_pow`, `Bernoulli.lerchFourier_natCast_eq_bernoulliFun_fract`, `Bernoulli.lerchFourier_natCast_eq_periodicBernoulli`, `Bernoulli.lerchFourier_two_zero_zero`, `Bernoulli.lerchFourier_two_half_zero`, `Bernoulli.aeval_bernoulli_two_mul_one_sub`, `Bernoulli.integral_aeval_bernoulli_two_mul_one_sub`, `Bernoulli.integral_exp_mul_aeval_bernoulli_two_mul_one_sub`, `Bernoulli.scaled_integral_exp_mul_aeval_bernoulli_two_mul_one_sub`
- `Bernoulli.lerchFourierSymmSum`, `Bernoulli.lerchFourierSymmSum_eq_sin_sum`, `Bernoulli.tendsto_lerchFourierSymmSum`

**Literature-linked results**

- *theorem, exact match* — Proves absolute convergence on Re(s) > 1, Hurwitz–Fourier representations of periodic Bernoulli functions for k >= 2, and symmetric pointwise convergence at k = 1. (65 declarations; Apostol 1951; Luo 2009; Srivastava 2000)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Apostol 1951](https://doi.org/10.2140/pjm.1951.1.161), *On the Lerch zeta function*; [Luo 2009](https://doi.org/10.1090/s0025-5718-09-02230-3), *Fourier expansions and integral representations for the Apostol-Bernoulli and Apostol-Euler polynomials*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Generalized Multiple Bernoulli Polynomials and Reciprocal Difference Series

`PaperLib.NumberTheory.BernoulliPolynomial.Multiple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/Multiple.lean) · 76 public theorems · 5 definitions · 1,456 lines

This module develops generalized multiple (Barnes-type) Bernoulli polynomials $B_{r,n}(z \mid \omega_1, \dots, \omega_r)$ over arbitrary characteristic-zero fields $K$, their formal exponential generating power series `PowerSeries.multiBernoulliSeries` built from `PowerSeries.bernoulliFactor` and `PowerSeries.bernoulliPoly`, their complex analytic generating kernel `Bernoulli.multiBernoulliGenKernel` on $\bigcap_{i=1}^r \{\| \omega_i x \| < 2\pi\}$, and the second-order hyperbolic and trigonometric cotangent-derivative power series identities over $\mathbb{C}$, following:

- the single-parameter reciprocal exponential factor `PowerSeries.bernoulliFactor` ($w^{-1} B(w X)$), the multiple Bernoulli generating series `PowerSeries.multiBernoulliSeries`, and the generalized multiple Bernoulli coefficients `Bernoulli.multiBernoulli`;
- special values ($r = 0$, $n = 0$, $r = 1$, $r = n = 2$, $r = n = 3$), formal EGF product identity and uniqueness, shift difference recurrence, reflection symmetries, Appell translation, and algebraic/analytic $\mathrm{d}/\mathrm{d}z$ derivative formulas;
- complex analytic EGF convergence, holomorphicity, iterated derivatives at $0$, Cauchy bounds, and uniform geometric remainder bounds on compact subsets via `GeneratingKernel.lean`;
- second-order hyperbolic $(\exp(X) + \exp(-X) - 2)$ and trigonometric $(\exp(i X) + \exp(-i X)
- 2)$ reciprocal power series identities via `PowerSeries.bernoulliPowerSeries_sq`;
- `[Nontrivial]` non-vacuity and hypothesis-sharpness witnesses.

**Main declarations**

- `PowerSeries.bernoulliFactor`, `PowerSeries.multiBernoulliSeries`, `Bernoulli.multiBernoulli`, `Bernoulli.multiBernoulliPoly`: formal factors, multiple Bernoulli generating power series, coefficients $B_{r,n}(z \mid \underline{\omega})$, and polynomial lift in $z$
- `PowerSeries.exp_sub_one_mul_bernoulliFactor`, `PowerSeries.prod_exp_sub_one_mul_multiBernoulliSeries`, `Bernoulli.multiBernoulli_zero_rank`, `Bernoulli.multiBernoulli_zero_deg`, `Bernoulli.multiBernoulli_one`, `Bernoulli.multiBernoulli_two_two`, `Bernoulli.multiBernoulli_three_three`, `Bernoulli.multiBernoulli_succ_add_sub`, `Bernoulli.multiBernoulli_sum_sub`, `Bernoulli.multiBernoulli_neg`, `Bernoulli.derivative_multiBernoulliPoly`, `Bernoulli.hasDerivAt_multiBernoulli`: formal EGF, specializations, shift difference, reflections, and $\mathrm{d}/\mathrm{d}z$ derivatives
- `Bernoulli.multiBernoulliGenKernel`, `Bernoulli.differentiableOn_multiBernoulliGenKernel`, `Bernoulli.analyticOnNhd_multiBernoulliGenKernel`, `Bernoulli.hasSum_multiBernoulli_mul_pow_div_factorial`, `Bernoulli.tsum_multiBernoulli_mul_pow_div_factorial_of_ne_zero`, `Bernoulli.exists_norm_multiBernoulli_div_factorial_le`, `Bernoulli.exists_norm_multiBernoulliGenKernel_sub_sum_le`, `Bernoulli.tendstoUniformlyOn_multiBernoulli_gen`: analytic kernel, Taylor convergence, Cauchy bounds, and uniform remainder estimates on compact subsets
- `PowerSeries.exp_add_exp_neg_sub_two_mul_bernoulliQuot`, `PowerSeries.exp_add_exp_neg_sub_two_mul_bernoulliQuot_complex`, `PowerSeries.rescale_I_exp_add_neg_sub_two_mul_bernoulliQuot`: hyperbolic and trigonometric second-order reciprocal power series identities
- `Bernoulli.multiBernoulli_two_two_zero_ones_ne_zero`, `Bernoulli.not_exp_sub_one_mul_bernoulliFactor_zero`, `Bernoulli.not_multiBernoulli_succ_add_sub_of_zero`, `Bernoulli.not_multiBernoulli_sum_sub_eq_neg_one_pow_add_rank`: non-vacuity and sharpness witnesses

**Literature-linked results**

- *theorem, close match* — Establishes shift difference equations, Appell derivatives, multinomial product expansions, holomorphicity on polydisks, and cotangent-derivative power series identities. (76 declarations; Arakawa, Ibukiyama & Kaneko 2014; Dilcher 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*


### Integer-Order Poly-Bernoulli Numbers, Companion Series, and Duality

`PaperLib.NumberTheory.BernoulliPolynomial.NegativeOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/NegativeOrder.lean) · 71 public theorems · 7 definitions · 918 lines

This module develops Kaneko's poly-Bernoulli numbers $B_n^{(k)} \in \mathbb{Q}$ and the Arakawa–Kaneko companion poly-Bernoulli numbers $C_n^{(k)} \in \mathbb{Q}$ of integer order $k \in \mathbb{Z}$, their formal polylogarithm and exponential generating series in $\mathbb{Q}\llbracket X \rrbracket$, reciprocal binomial conversions, the step recurrence $B_{n+1}^{(k)} = C_{n+1}^{(k)} + C_n^{(k-1)}$, Kaneko's symmetric Stirling expansions and dualities $B_n^{(-m)} = B_m^{(-n)}$ and $C_n^{(-k-1)} = C_k^{(-n-1)}$, and the integer-valued lifts $B_n^{[-k]}, C_n^{[-k]} \in \mathbb{Z}$ culminating in the Arakawa–Kaneko alternating diagonal sum $\sum_{l=0}^n (-1)^l B_{n-l}^{(-l)} = 0$ ($n \ge 1$).

**Main declarations**

- `PowerSeries.polylogSeries`, `PowerSeries.intPolyBernoulliSeries`, `PowerSeries.intPolyBernoulliCSeries`, `PowerSeries.subst_one_sub_exp_neg_polylogSeries`, `PowerSeries.subst_one_sub_exp_neg_polylogSeries_eq_exp_sub_one_mul`: formal polylogarithm and exponential generating series in $\mathbb{Q}\llbracket X \rrbracket$.
- `Bernoulli.intPolyBernoulli`, `Bernoulli.intPolyBernoulliC`, `Bernoulli.intPolyBernoulli_eq_sum_intPolyBernoulliC`, `Bernoulli.intPolyBernoulliC_eq_sum_intPolyBernoulli`, `Bernoulli.intPolyBernoulli_succ_eq_add_intPolyBernoulliC`: integer-order poly-Bernoulli and companion poly-Bernoulli numbers, binomial conversions, and step recurrence.
- `Bernoulli.intPolyBernoulli_neg_natCast`, `Bernoulli.intPolyBernoulli_neg_natCast_symm`, `Bernoulli.intPolyBernoulliC_neg_succ_natCast`, `Bernoulli.intPolyBernoulliC_neg_succ_natCast_symm`, `Bernoulli.intPolyBernoulliC_neg_one_left`: Kaneko's symmetric Stirling expansions, positivity, and dualities.
- `Bernoulli.negPolyBernoulli`, `Bernoulli.negPolyBernoulliC`, `Bernoulli.cast_negPolyBernoulli`, `Bernoulli.cast_negPolyBernoulliC`, `Bernoulli.sum_alternating_negPolyBernoulli`, `Bernoulli.sum_alternating_intPolyBernoulli_neg_natCast`: integer-valued lifts in $\mathbb{Z}$ and the Arakawa–Kaneko alternating diagonal sum.

**Literature-linked results**

- *theorem, exact match* — Proves Kaneko's symmetric Stirling expansion and duality B_n^(-m) = B_m^(-n), the companion duality C_n^(-k-1) = C_k^(-n-1), and integrality at negative orders. (71 declarations; Kaneko 1997; Arakawa & Kaneko 1999)

**Sources**: [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Kaneko 1997](https://doi.org/10.5802/jtnb.197), *Poly-Bernoulli numbers*; [Arakawa & Kaneko 1999](https://doi.org/10.1017/s0027763000006954), *Multiple zeta values, poly-Bernoulli numbers, and related zeta functions*


### Periodic Bernoulli Functions and Multivariable Todd Denominators

`PaperLib.NumberTheory.BernoulliPolynomial.PeriodicBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/PeriodicBernoulli.lean) · 49 public theorems · 6 definitions · 551 lines

This module develops midpoint-regularized periodic Bernoulli functions $\widetilde{B}_k(t)$ on $\mathbb{Q}$ and $\mathbb{R}$ (built on `Polynomial.bernoulli`, `bernoulliFun`, and `TauCeti.bernoulliFun_ratCast`), Raabe's multiplication theorem across rational and real arguments, subinterval representations of reflected periodic Bernoulli kernels, and universal multivariable Todd denominators $d_{N, n} \in \mathbb{N}$ clearing the denominators of all weight-$N$ rational Todd coefficients in $n$ variables.

**Main declarations**

- `Int.fract_neg_eq_ite`: piecewise reflection formula for `Int.fract (-t)` over a linearly ordered floor ring.
- `Rat.periodicBernoulli`, `Real.periodicBernoulli`, `Real.periodicBernoulli_ratCast`: midpoint-regularized periodic Bernoulli functions on $\mathbb{Q}$ and $\mathbb{R}$ and their compatibility under $\mathbb{Q} \hookrightarrow \mathbb{R}$.
- `Polynomial.bernoulli_eval_raabe`, `Rat.periodicBernoulli_raabe`, `Real.periodicBernoulli_raabe`: Raabe's multiplication theorem for Bernoulli polynomial evaluations and periodic Bernoulli functions on $\mathbb{Q}$ and $\mathbb{R}$.
- `Real.periodicBernoulli_neg_mul_eq_of_mem_Ioo_nat`: subinterval representation of $\widetilde{B}_p(-n x)$ on $(j/n, (j + 1)/n)$.
- `Bernoulli.multiIndexFactorial`, `Bernoulli.multiIndexBernoulli`, `Bernoulli.multiIndexToddCoeff`, `Bernoulli.multiIndexToddCoeff_eq_zero_of_odd`, `Bernoulli.multiIndexToddDenom`: multi-index factorials, Bernoulli products, multivariable rational Todd coefficients (with odd vanishing), and universal weight-$N$ Todd denominators $d_{N, n}$.

**Literature-linked results**

- *theorem, close match* — Proves 1-periodicity, reflection symmetry, Raabe multiplication across Q and R, and denominator-clearing properties of multivariable Todd denominators. (49 declarations; Hirzebruch 1966; Arakawa, Ibukiyama & Kaneko 2014)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*


### Poly-Bernoulli Numbers and Polynomials

`PaperLib.NumberTheory.BernoulliPolynomial.PolyBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/PolyBernoulli.lean) · 24 public theorems · 4 definitions · 517 lines

This module develops the algebraic theory of Kaneko's poly-Bernoulli numbers, Arakawa–Kaneko companion poly-Bernoulli numbers, and their associated polynomial sequences via Stirling numbers of the second kind and exponential generating power series, establishing boundary evaluations, reciprocal binomial conversion identities, and the specialization at index $k = 1$ to classical Bernoulli numbers and Bernoulli polynomials.

**Main declarations**

- `Bernoulli.polyBernoulli`: the poly-Bernoulli number $B_n^{(k)} \in \mathbb{Q}$.
- `Bernoulli.polyBernoulliC`: the companion poly-Bernoulli number $C_n^{(k)} \in \mathbb{Q}$.
- `Polynomial.polyBernoulli`: the poly-Bernoulli polynomial $B_n^{(k)}(X) \in \mathbb{Q}[X]$.
- `Polynomial.polyBernoulliC`: the companion poly-Bernoulli polynomial $C_n^{(k)}(X) \in \mathbb{Q}[X]$.
- `Bernoulli.polyBernoulliC_eq_sum_polyBernoulli`, `Bernoulli.polyBernoulliC_eq_eval_polyBernoulli_neg_one`, `Bernoulli.polyBernoulli_eq_sum_polyBernoulliC`, `Bernoulli.polyBernoulli_eq_eval_polyBernoulliC_one`: reciprocal binomial conversion identities.
- `Bernoulli.polyBernoulliC_one_left`, `Bernoulli.polyBernoulli_one_left`, `Polynomial.polyBernoulliC_one_left`, `Polynomial.polyBernoulli_one_left`: specializations at $k = 1$ to `_root_.bernoulli`, `bernoulli'`, and `Polynomial.bernoulli`.

**Literature-linked results**

- *theorem, exact match* — Establishes Stirling-second-kind expansions, reciprocal binomial conversions between B_n^(k) and C_n^(k), and specialization at k = 1 to classical Bernoulli numbers and polynomials. (24 declarations; Kaneko 1997; Arakawa & Kaneko 1999)

**Sources**: [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Kaneko 1997](https://doi.org/10.5802/jtnb.197), *Poly-Bernoulli numbers*; [Arakawa & Kaneko 1999](https://doi.org/10.1017/s0027763000006954), *Multiple zeta values, poly-Bernoulli numbers, and related zeta functions*


### Field and Real $q$-Brackets, Weighted $q$-Bernstein Operators, and Generalized $(h, q)$-Genocchi

`PaperLib.NumberTheory.BernoulliPolynomial.QGenocchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/QGenocchi.lean) · 59 public theorems · 7 definitions · 660 lines

Flags: 1 formalization caveat

This module develops field-level $q$-brackets `qBracket` for integer arguments, real analytic $q$-brackets `Real.qBracket`, weighted $q$-Bernstein polynomials `Real.weightedQBernstein` and linear operators `Real.weightedQBernsteinOp` on $C([0, 1], \mathbb{R})$, and generalized $(h, q)$-Genocchi numbers `hqGenocchiNumber` and $q$-Genocchi numbers `qGenocchiNumber` over arbitrary fields, together with specialization bridges back to Mathlib's `bernsteinPolynomial` / `bernstein` and `genocchiNumber`:

- `qBracket`: signed $q$-bracket over any `[Field K]` extending `QAnalogue.qInt` to negative integers (matching `QAnalogue.signedQInt` for `q ≠ 0`), satisfying `[x]_1 = x` in every characteristic and `qBracket q⁻¹ (1 - x) = -q * qBracket q (x - 1)` without requiring `q ≠ 1`;
- `Real.qBracket`, `Real.weightedQBernstein`, `Real.weightedQBernsteinMap`, `Real.weightedQBernsteinOp`: real $q$-bracket, weighted $q$-Bernstein polynomials $B_{k,n}^{(\alpha)}(x \mid q) = \binom{n}{k}[x]_{q^\alpha}^k [1 - x]_{q^{-\alpha}}^{n-k}$, symmetry $B_{k,n}^{(\alpha)}(x \mid q) = B_{n-k,n}^{(\alpha)}(1 - x \mid q^{-1})$, partition of unity, and reduction to Mathlib's `bernsteinPolynomial` and `bernstein` at $q = 1$ and $\alpha = 0$;
- `hqGenocchiNumber`, `qGenocchiNumber`: recursive $(h, q)$-Genocchi numbers $G_{n,q}^{(h)}$ and $q$-Genocchi numbers $G_{n,q} = G_{n,q}^{(1)}$, umbral recurrence and uniqueness, specialization at $q = 1$ to `genocchiNumber`, and explicit positive and negative witnesses.

**Main declarations**

- `qBracket`, `qBracket_eq_signedQInt`, `qBracket_one_left`, `one_sub_mul_qBracket`, `qBracket_eq_div`, `qBracket_add`, `qBracket_neg`, `qBracket_inv_one_sub`, `map_qBracket`: field-level integer $q$-brackets and their algebraic identities
- `Real.qBracket`, `Real.qBracket_intCast`, `Real.qBracket_nonneg`, `Real.qBracket_add`, `Real.qBracket_one_sub_inv`, `Real.qBracket_inv_one_sub_rpow`, `Real.continuous_qBracket`: real $q$-brackets and analytic properties
- `Real.weightedQBernstein`, `Real.weightedQBernsteinMap`, `Real.weightedQBernsteinOp`, `Real.weightedQBernstein_nonneg`, `Real.weightedQBernstein_symm`, `Real.sum_weightedQBernstein`, `Real.weightedQBernstein_one_left`, `Real.weightedQBernstein_alpha_zero`, `Real.weightedQBernsteinMap_one_left`: weighted $q$-Bernstein polynomials, linear operators on $C([0, 1], \mathbb{R})$, symmetry, partition of unity, and classical Bernstein bridges
- `hqGenocchiNumber`, `qGenocchiNumber`, `hqGenocchiNumber_one`, `hqGenocchiNumber_umbral`, `eq_hqGenocchiNumber_of_umbral`, `qGenocchiNumber_umbral`, `hqGenocchiNumber_one_left`, `qGenocchiNumber_one_left`: generalized $(h, q)$-Genocchi and $q$-Genocchi numbers, umbral recurrence and uniqueness, and bridge to classical `genocchiNumber`

**Literature-linked results**

- *theorem, close match* — Proves q-bracket algebraic identities, partition-of-unity and classical q -> 1 limits of weighted q-Bernstein operators, and specialization of (h, q)-Genocchi numbers to classical Genocchi numbers. (59 declarations; Carlitz 1948; Kim 2006; Phillips 2000)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Carlitz 1948](https://doi.org/10.1215/s0012-7094-48-01588-9), *q-Bernoulli numbers and polynomials*; [Kim 2006](https://doi.org/10.1016/j.jmaa.2006.03.037), *On the q-extension of Euler and Genocchi numbers*; [Phillips 2000](https://doi.org/10.1017/s1446181100011615), *A generalization of the Bernstein polynomials based on the q-integers*


### Quasi-Periodic Euler Functions and Half-Integer Fourier Series

`PaperLib.NumberTheory.BernoulliPolynomial.QuasiPeriodicEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/QuasiPeriodicEuler.lean) · 61 public theorems · 2 definitions · 1,188 lines

Flags: 2 formalization caveats

This module develops the anti-periodic (quasi-periodic) Euler functions $\overline{E}_n(t)$ on $\mathbb{Q}$ and $\mathbb{R}$ (regularized to $0$ at $t \in \mathbb{Z}$ when $n = 0$), their exact bridges to midpoint-regularized periodic Bernoulli functions $\widetilde{B}_{n+1}$, integer shift anti-periodicity, parity reflection, alternating multiplication formulas for odd moduli, continuity and one-sided limits at integer jump points, unit-interval Fourier integrals of affine-modulated kernels $e^{\pi i (a x + y)} \overline{E}_n(a x + y)$, and bilateral half-integer Fourier series expansions (unconditional for $n \ge 1$ and via symmetric partial sums for all $n \in \mathbb{N}$).

**Main declarations**

- `Rat.quasiPeriodicEuler`, `Real.quasiPeriodicEuler`, `Real.quasiPeriodicEuler_ratCast`: quasi-periodic Euler functions on $\mathbb{Q}$ and $\mathbb{R}$ and compatibility under $\mathbb{Q} \hookrightarrow \mathbb{R}$.
- `Real.quasiPeriodicEuler_eq_periodicBernoulli_sub`, `Real.quasiPeriodicEuler_eq_neg_mul_periodicBernoulli_sub`: exact bridges expressing $\overline{E}_n(t)$ in terms of `Real.periodicBernoulli (n + 1)` for all $n \in \mathbb{N}$ and $t \in \mathbb{R}$.
- `Real.quasiPeriodicEuler_add_one`, `Real.quasiPeriodicEuler_add_intCast`, `Real.quasiPeriodicEuler_neg`, `Real.quasiPeriodicEuler_neg_eq_ite`, `Real.quasiPeriodicEuler_raabe_odd`: unit anti-periodicity, integer shift law, parity and piecewise reflection, and alternating multiplication formula for odd moduli $q$.
- `Real.continuous_quasiPeriodicEuler_of_one_le`, `Real.continuousAt_quasiPeriodicEuler_zero_of_fract_ne_zero`, `Real.tendsto_quasiPeriodicEuler_zero_nhdsGT_intCast`, `Real.tendsto_quasiPeriodicEuler_zero_nhdsLT_intCast`: continuity on $\mathbb{R}$ for $n \ge 1$, continuity off $\mathbb{Z}$ at $n = 0$, and one-sided limits at $k \in \mathbb{Z}$.
- `Bernoulli.periodic_exp_pi_mul_quasiPeriodicEuler`, `Bernoulli.ae_continuousAt_exp_pi_mul_quasiPeriodicEuler`, `Bernoulli.integral_exp_pi_mul_quasiPeriodicEuler_mul_exp`, `Bernoulli.integral_exp_pi_mul_affine_quasiPeriodicEuler_mul_exp`, `Bernoulli.hasSum_quasiPeriodicEuler_fourier`, `Bernoulli.tendsto_symmSum_quasiPeriodicEuler_fourier`: regularity and unit-interval Fourier coefficients of modulated quasi-periodic Euler kernels, together with bilateral half-integer Fourier expansions.

**Literature-linked results**

- *theorem, close match* — Proves integer-shift anti-periodicity, bridges to periodic Bernoulli functions, odd-modulus alternating multiplication formulas, and bilateral half-integer Fourier series expansions. (61 declarations; Srivastava 2000; Luo 2009; Apostol 1951)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*; [Luo 2009](https://doi.org/10.1090/s0025-5718-09-02230-3), *Fourier expansions and integral representations for the Apostol-Bernoulli and Apostol-Euler polynomials*; [Apostol 1951](https://doi.org/10.2140/pjm.1951.1.161), *On the Lerch zeta function*


### Z.-W. Sun's Duality Identity, Integer Shifts, and Two-Sided Faulhaber Formulas

`PaperLib.NumberTheory.BernoulliPolynomial.SunDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/SunDuality.lean) · 25 public theorems · 1 definitions · 1,438 lines

This module develops Z.-W. Sun's combinatorial duality identity for Bernoulli polynomials, signed integer-shift difference identities, Euler umbral evaluation functionals, and the two-sided Faulhaber–Bernoulli polynomial and power-sum identities over arbitrary commutative $\mathbb{Q}$-algebras $R$, following:

- polynomial integration of `Polynomial.uniformUmbralEval` on derivatives, constancy of polynomials with vanishing formal derivative over commutative $\mathbb{Q}$-algebras, and the algebraic Beta identity $\mathcal{L}_U(X^k (1 - X)^\ell) = \frac{1}{(k + \ell + 1) \binom{k + \ell}{k}}$;
- reflection, half-argument evaluation $B_n(1/2) = (2^{1-n} - 1) B_n$, and positive, negative, and signed integer-shift difference formulas $B_n(x + r) - B_n(x)$ for $r \in \mathbb{Z}$;
- Z.-W. Sun's duality identity `Polynomial.sun_bernoulli_duality` for $x + y + z = 1$ and its symmetric midpoint corollary `Polynomial.sum_choose_bernoulli_one_sub_div_two`;
- the Euler umbral evaluation functional `Polynomial.eulerUmbralEval` and the binomial-Euler midpoint identity `Polynomial.sum_choose_aeval_euler_zero`;
- the two-sided Bernoulli–Faulhaber polynomial identity `Polynomial.two_sided_bernoulli_identity`, integer two-sided power sums `Polynomial.sum_Icc_pow_mul_sub_eq_bernoulli`, and half-integer Euler-number evaluations `Polynomial.sum_choose_bernoulli_div_mul_two_pow_eq_euler`, together with concrete rational non-vacuity checks.

**Main declarations**

- `Polynomial.uniformUmbralEval_derivative`, `Polynomial.uniformUmbralEval_X_pow_mul_one_sub_X_pow`, `Polynomial.sum_choose_neg_one_pow_div`: uniform umbral derivative formula and algebraic Beta integral over commutative $\mathbb{Q}$-algebras
- `Polynomial.aeval_bernoulli_one_add`, `Polynomial.aeval_bernoulli_one_sub`, `Polynomial.aeval_bernoulli_half`, `Polynomial.aeval_bernoulli_add_natCast_sub`, `Polynomial.aeval_bernoulli_sub_natCast_sub`, `Polynomial.aeval_bernoulli_add_intCast_sub`: translation, reflection, half-argument, and signed integer-shift difference formulas
- `Polynomial.sun_bernoulli_duality`, `Polynomial.sum_choose_bernoulli_one_sub_div_two`: Z.-W. Sun's Bernoulli polynomial duality identity and its symmetric midpoint specialization
- `Polynomial.eulerUmbralEval`, `Polynomial.eulerUmbralEval_def`, `Polynomial.eulerUmbralEval_monomial`, `Polynomial.eulerUmbralEval_X_pow`, `Polynomial.eulerUmbralEval_X`, `Polynomial.eulerUmbralEval_C`, `Polynomial.eulerUmbralEval_one`, `Polynomial.eulerUmbralEval_C_add_X_pow`, `Polynomial.eulerUmbralEval_X_add_C_pow`, `Polynomial.sum_choose_aeval_euler_zero`: Euler umbral evaluation functional and binomial-Euler midpoint reduction
- `Polynomial.two_sided_bernoulli_identity`, `Polynomial.sum_Icc_pow_mul_sub_eq_bernoulli`, `Polynomial.sum_choose_bernoulli_div_mul_two_pow_eq_euler`, `Polynomial.two_sided_bernoulli_identity_neg_two_witness`, `Polynomial.sum_Icc_and_euler_bridge_witness`: general two-sided Bernoulli–Faulhaber identities, Euler-number bridge, and concrete non-vacuity witnesses

**Literature-linked results**

- *theorem, exact match* — Proves Z.-W. Sun's symmetric duality identity for Bernoulli polynomials together with signed integer-shift difference laws and two-sided Faulhaber identities. (25 declarations; Sun 2003; Dilcher 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Sun 2003](https://doi.org/10.1016/s0195-6698(03)00062-3), *Combinatorial identities in dual sequences*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*


### Generalized Binomials, von Staudt–Clausen Divisibility, and Multivariable Todd Denominators

`PaperLib.NumberTheory.BernoulliPolynomial.ToddDenominator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BernoulliPolynomial/ToddDenominator.lean) · 64 public theorems · 4 definitions · 1,128 lines

This module extends `PaperLib.NumberTheory.BernoulliPolynomial.PeriodicBernoulli` and Mathlib's von Staudt–Clausen theorem with generalized integer binomials (`Ring.choose`), multi-index monomial combinatorics in `Bernoulli`, exact prime-divisibility and squarefreeness of Bernoulli denominators, and universal divisibility, stabilization, and exact evaluations of the multivariable Todd denominators $d_{N, n}$.

**Main declarations**

- `Ring.succ_mul_choose_succ`, `Ring.choose_neg_eq`, `Ring.choose_neg_one`, `Ring.choose_neg_natCast_sub_one`, `Ring.choose_natCast_eq_zero_of_lt`, `Ring.choose_eq_prod_fin_div_factorial`, `Int.cast_ringChoose_eq_prod_div_factorial`, `Int.ringChoose_neg_three_two`, `Int.ringChoose_two_three`: algebraic and rational product identities for generalized binomial coefficients built on Mathlib's `Ring.choose` and `TauCeti.Ring.choose_intCast`.
- `Bernoulli.multiIndexOnes`, `Bernoulli.multiIndexDegree`, `Bernoulli.multiIndexPow`, `Bernoulli.apply_le_multiIndexDegree`, `Bernoulli.map_multiIndexPow`, `Bernoulli.multiIndexPow_nontrivial_witness`: multi-index all-ones vector, total degree, and coordinate monomials over commutative monoids, with `@[simp]` compatibility for `Bernoulli.multiIndexFactorial`, `Bernoulli.multiIndexBernoulli`, and `Bernoulli.multiIndexToddCoeff`.
- `Bernoulli.prime_dvd_den_bernoulli_two_mul_iff`, `Bernoulli.squarefree_den_bernoulli_two_mul`, `Bernoulli.den_bernoulli_two_mul_eq_prod_primes`, `Bernoulli.two_dvd_den_bernoulli_two_mul`, `Bernoulli.bernoulli_two_mul_ne_zero`, `Bernoulli.not_two_dvd_bernoulli_num`, `Bernoulli.not_two_dvd_multiIndexToddCoeff_num`: von Staudt–Clausen prime-divisibility characterization, squarefreeness of `(bernoulli (2 * k)).den`, and oddness of nonzero Bernoulli and multivariable Todd numerators.
- `Bernoulli.multiIndexToddDenom_dvd_of_le`, `Bernoulli.multiIndexToddDenom_dvd_toddDenominator`, `Bernoulli.multiIndexToddDenom_eq_toddDenominator`, `Bernoulli.multiIndexToddDenom_self`, `Bernoulli.pow_two_mul_multiIndexToddDenom_dvd_iff`, `Bernoulli.pow_two_mul_multiIndexToddDenom_dvd`, `Bernoulli.pow_two_mul_multiIndexToddDenom_dvd_of_lt_or_eq`, `Bernoulli.multiIndexToddDenom_dvd_iff_forall_den_eq_one`, `Bernoulli.multiIndexToddDenom_dvd_iff_forall_exists_intCast`: universal Todd-denominator divisibility $d_{N, n} \mid T_N$, stabilization $d_{N, n} = T_N$ ($N \le n$), sharp $2^k d_{N - k, n - k} \mid d_{N, n}$ characterization, exact low-dimensional evaluations (`Bernoulli.multiIndexToddDenom_two_two`, `Bernoulli.multiIndexToddDenom_four_four`, `Bernoulli.multiIndexToddDenom_six_six`, `Bernoulli.multiIndexToddDenom_eight_eight`, `Bernoulli.multiIndexToddDenom_ten_ten`, `Bernoulli.multiIndexToddDenom_twelve_three`, `Bernoulli.multiIndexToddDenom_twelve_three_factored`, `Bernoulli.multiIndexToddDenom_three_one`), and sharpness/non-vacuity witnesses (`Bernoulli.not_two_mul_multiIndexToddDenom_two_zero_dvd_three_one`, `Bernoulli.not_multiIndexToddDenom_two_two_dvd_six`, `Bernoulli.one_lt_multiIndexToddDenom`).

**Literature-linked results**

- *theorem, exact match* — Proves generalized ring-binomial identities, von Staudt–Clausen prime-divisibility characterizations, and Hirzebruch's theorem on the universal denominator of Todd polynomials. (64 declarations; Hirzebruch 1966; Arakawa, Ibukiyama & Kaneko 2014)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*


