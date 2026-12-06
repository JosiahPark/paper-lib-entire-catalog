# Bernoulli

Area `PaperLib.NumberTheory.Bernoulli` of DeepMind's PaperLib: 15 modules, 589 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Degenerate/Defs` | 76 | Degenerate Bernoulli Numbers, Repunit Polynomials, and Generalized Factorial Sums |
| `Degenerate/Gessel` | 30 | Classical Limit, Universal Polynomiality, and Gessel's Formula for Degenerate Bernoulli Numbers |
| `EulerMaclaurinStaudt` | 48 | Bernoulli Polynomials, Euler–Maclaurin Summation, Faulhaber's Formula, and von Staudt–Clausen |
| `FrobeniusEuler/Basic` | 61 | Frobenius–Euler Numbers, Polynomials, and Twisted Difference Operators |
| `FrobeniusEuler/Generating` | 59 | Generating Series, Symmetry Identities, and Complex Kernel for Frobenius–Euler Polynomials |
| `FrobeniusEuler/PadicIntegral` | 51 | Bivariate Fermionic $p$-adic $q$-Integrals and Witt–Shiratani–Yamamoto Moments |
| `FullyDegenerate` | 30 | Fully Degenerate Bernoulli Numbers and Generating Series |
| `HigherOrder` | 23 | Higher-Order Nörlund Bernoulli Numbers and Stirling Convolutions |
| `Hyperharmonic/Analytic` | 58 | Analytic Harmonic Function, Oriented Odd Harmonic Sums, and Complex Hyperharmonic Continuation |
| `Hyperharmonic/Basic` | 23 | Discrete Hyperharmonic Weighted Sums, Generating Series, and Half-Integer Binomials |
| `Norlund` | 47 | Nörlund–Bernoulli Polynomials of Higher Order |
| `QHyperharmonic/Basic` | 11 | Identities for Hyperharmonic and $q$-Hyperharmonic Numbers |
| `QHyperharmonic/Defs` | 28 | Hyperharmonic and $q$-Hyperharmonic Numbers |
| `QHyperharmonic/GeneratingSeries` | 13 | Generating Series for Hyperharmonic and $q$-Hyperharmonic Numbers |
| `StaudtKummerVoronoi` | 31 | von Staudt–Clausen, Voronoi, Kummer, and Carlitz–Adams Congruences for Bernoulli Numbers |

### Degenerate Bernoulli Numbers, Repunit Polynomials, and Generalized Factorial Sums

`PaperLib.NumberTheory.Bernoulli.Degenerate.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/Degenerate/Defs.lean) · 76 public theorems · 8 definitions · 937 lines

This module develops the algebraic and formal power-series foundations for Carlitz's degenerate Bernoulli numbers and polynomials, repunit geometric-sum polynomials, and Young's generalized factorial power sums under standard Lean axioms:

1. **Repunit geometric-sum polynomials (`PaperLib.Polynomial.repunitPoly`)**: polymorphic definition $\Psi_m(X) = \sum_{j=0}^{m-1} X^j \in R[X]$ over any semiring $R$, coefficients, evaluations, base-change compatibility, monicity and degree, formal derivative identities, cyclotomic factorizations $(X - 1)\Psi_m(X) = X^m - 1$ and $(1 - X)\Psi_m(X) = 1 - X^m$, logarithmic derivative relation $X \Psi_m'(X)(X - 1) + X \Psi_m(X) = m X^m$, and the exact Euclidean monomial remainder formula $X^j \bmod \Psi_m(X)$ over commutative rings for $m \ge 2$.
2. **Generalized factorial power sums and Young's generating identity**: reciprocal field scaling `PaperLib.Ring.pow_mul_degenerateDescFactorial_inv` of `degenerateDescFactorial`, Pochhammer reflection `PaperLib.Polynomial.descPochhammer_eval_neg_eq_ascPochhammer`, integer-exponent specializations `PaperLib.PowerSeries.degExp_natCast` and `PaperLib.PowerSeries.degExp_natCast_mul` of `PowerSeries.degExp`, degenerate and scaled factorial power sums `PaperLib.Ring.degFactorialSum` and `PaperLib.Ring.scaledDegFactorialSum`, Young's exponential generating identity `PaperLib.PowerSeries.degExp_sub_one_mul_mk_degFactorialSum`, and the repunit Taylor expansion `PaperLib.PowerSeries.coe_repunitPoly_comp_one_sub_X_pow`.
3. **Carlitz degenerate Bernoulli series, numbers, polynomials, and scaled variant**: the invertible divided-difference denominator `PaperLib.PowerSeries.degBernoulliDenom`, its inverse `PaperLib.PowerSeries.degBernoulliSeries`, Carlitz's degenerate Bernoulli numbers `PaperLib.Ring.degBernoulli` and polynomials `PaperLib.Ring.degBernoulliPoly` over arbitrary commutative $\mathbb{Q}$-algebras, the scaled rational numbers `PaperLib.Ring.scaledDegBernoulli`, initial and boundary evaluations, and the repunit rational generating series identities in $\mathbb{Q}\llbracket X \rrbracket$.

**Main definitions**

- `PaperLib.Polynomial.repunitPoly`: the $m$-th repunit geometric-sum polynomial $\Psi_m(X) = \sum_{j=0}^{m-1} X^j \in R[X]$ over any semiring $R$.
- `PaperLib.Ring.degFactorialSum`: generalized degenerate factorial power sum $\sigma_k(\lambda, a) = \sum_{i=0}^a (i)_{k, \lambda}$.
- `PaperLib.Ring.scaledDegFactorialSum`: scaled falling-factorial power sum $\widetilde{\sigma}_k(\lambda, a) = \sum_{i=0}^a (\lambda i)_k$.
- `PaperLib.PowerSeries.degBernoulliDenom`, `PaperLib.PowerSeries.degBernoulliSeries`: the divided-difference denominator series $\Delta_\lambda(X)$ and its formal inverse $\mathcal{B}_\lambda(X) = \Delta_\lambda(X)^{-1}$.
- `PaperLib.Ring.degBernoulli`, `PaperLib.Ring.degBernoulliPoly`: Carlitz's degenerate Bernoulli numbers $\beta_k(\lambda)$ and polynomials $\beta_k(\lambda, x)$ over any commutative $\mathbb{Q}$-algebra.
- `PaperLib.Ring.scaledDegBernoulli`: scaled rational degenerate Bernoulli numbers $\widetilde{\beta}_k(m) \in \mathbb{Q}$.

**Main results**

- `PaperLib.Polynomial.X_sub_one_mul_repunitPoly`, `PaperLib.Polynomial.one_sub_X_mul_repunitPoly`, `PaperLib.Polynomial.X_mul_derivative_repunitPoly_mul_X_sub_one`, `PaperLib.Polynomial.X_pow_modByMonic_repunitPoly`: cyclotomic factorizations, logarithmic derivative identity, and exact Euclidean monomial reduction modulo $\Psi_m(X)$.
- `PaperLib.Ring.pow_mul_degenerateDescFactorial_inv`, `PaperLib.Polynomial.descPochhammer_eval_neg_eq_ascPochhammer`, `PaperLib.PowerSeries.degExp_natCast`, `PaperLib.PowerSeries.degExp_natCast_mul`, `PaperLib.Ring.pow_mul_degFactorialSum_inv`, `PaperLib.PowerSeries.degExp_sub_one_mul_mk_degFactorialSum`, `PaperLib.PowerSeries.coe_repunitPoly_comp_one_sub_X_pow`: reciprocal scaling, Pochhammer reflection, Young's exponential generating function identity, and the repunit Taylor expansion.
- `PaperLib.PowerSeries.degExp_sub_one_mul_degBernoulliSeries`, `PaperLib.PowerSeries.coeff_degBernoulliSeries`, `PaperLib.Ring.degBernoulliPoly_eq_sum`, `PaperLib.PowerSeries.coe_repunitPoly_comp_one_add_X_mul_scaledDegBernoulli`, `PaperLib.PowerSeries.coe_repunitPoly_comp_one_sub_X_mul_scaledDegBernoulli`: Carlitz generating series equations, Cauchy binomial expansion, and repunit rational generating identities.

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*; [Young 2007](https://doi.org/10.1016/j.jnt.2007.02.007), *Degenerate Bernoulli polynomials, generalized factorial sums, and their applications*


### Classical Limit, Universal Polynomiality, and Gessel's Formula for Degenerate Bernoulli Numbers

`PaperLib.NumberTheory.Bernoulli.Degenerate.Gessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/Degenerate/Gessel.lean) · 30 public theorems · 2 definitions · 680 lines

This module establishes the classical $\lambda = 0$ limit, universal polynomiality in $\lambda$, and Gessel's explicit closed-form formula for scaled degenerate Bernoulli numbers under standard Lean axioms:

1. **Classical specialization, universal polynomiality, and real limit**: identification of `PaperLib.PowerSeries.degBernoulliSeries 0` with `bernoulliPowerSeries`, specialization `PaperLib.Ring.degBernoulli_zero_param` ($\beta_k(0) = B_k$), the canonical parameter polynomial `PaperLib.Polynomial.degBernoulliParamPoly` in $\mathbb{Q}[X]$ evaluating universally via `aeval` to `PaperLib.Ring.degBernoulli lam k` over every commutative $\mathbb{Q}$-algebra $R$, and continuous real convergence $\lim_{\lambda \to 0} \beta_k(\lambda) = B_k$ along both `nhds 0` and `nhdsWithin 0 {0}ᶜ`.
2. **Formal logarithmic Stirling expansion**: unsigned Stirling-first coefficient identity `PaperLib.PowerSeries.coeff_log_pow_eq_stirlingFirst` and its explicit alternating-series form `PaperLib.PowerSeries.coeff_mk_log_pow_eq_stirlingFirst` in $\mathbb{Q}\llbracket X \rrbracket$.
3. **Gessel's explicit formula, interpolating polynomial, reflection, and benchmarks**: Gessel's closed-form formula `PaperLib.Ring.scaledDegBernoulli_eq_gessel` expressing $\widetilde{\beta}_k(m)$ for $m \ne 0$ and $k \ge 2$ in terms of $B_j$, `Nat.stirlingFirst (k - 1) (j - 1)`, and $m^j - 1$, the interpolating polynomial `PaperLib.Polynomial.scaledDegBernoulliPoly`, negative-parameter reflection `PaperLib.Ring.scaledDegBernoulli_neg`, and explicit benchmark evaluations including $\widetilde{\beta}_5(3) = 0$.

**Main definitions**

- `PaperLib.Polynomial.degBernoulliParamPoly`: universal parameter polynomial $P_k(T) = \beta_k(T) \in \mathbb{Q}[T]$ satisfying $P_k(\lambda) = \beta_k(\lambda)$ over every commutative $\mathbb{Q}$-algebra $R$.
- `PaperLib.Polynomial.scaledDegBernoulliPoly`: rational interpolating polynomial $\widetilde{P}_k(X) \in \mathbb{Q}[X]$ satisfying $\widetilde{P}_k(m) = \widetilde{\beta}_k(m)$ for every nonzero integer $m \in \mathbb{Z}$.

**Main results**

- `PaperLib.PowerSeries.degBernoulliSeries_zero`, `PaperLib.Ring.degBernoulli_zero_left`, `PaperLib.Ring.degBernoulli_zero_param`, `PaperLib.Polynomial.aeval_degBernoulliParamPoly`, `PaperLib.Polynomial.eval_degBernoulliParamPoly`, `PaperLib.Polynomial.eval_zero_degBernoulliParamPoly`, `PaperLib.Ring.exists_poly_degBernoulli`, `PaperLib.Real.tendsto_degBernoulli_zero`, `PaperLib.Real.tendsto_degBernoulli_nhdsWithin_zero`: classical $\lambda = 0$ specialization, universal polynomiality in $\lambda$, and real limits as $\lambda \to 0$.
- `PaperLib.PowerSeries.log_rat_eq_mk`, `PaperLib.PowerSeries.derivative_mk_log_mul_one_add_X`, `PaperLib.PowerSeries.coeff_log_pow_eq_stirlingFirst`, `PaperLib.PowerSeries.coeff_mk_log_pow_eq_stirlingFirst`: formal logarithmic derivative and unsigned Stirling-first power expansion in $\mathbb{Q}\llbracket X \rrbracket$.
- `PaperLib.Ring.pow_mul_degBernoulli_inv_eq_gessel`, `PaperLib.Ring.scaledDegBernoulli_eq_gessel`, `PaperLib.Polynomial.scaledDegBernoulliPoly_one`, `PaperLib.Polynomial.scaledDegBernoulliPoly_eq_gessel`, `PaperLib.Polynomial.eval_scaledDegBernoulliPoly`, `PaperLib.Polynomial.eval_one_scaledDegBernoulliPoly`, `PaperLib.Polynomial.coeff_scaledDegBernoulliPoly_self`: Gessel's explicit formula and interpolating polynomial.
- `PaperLib.Ring.scaledDegBernoulli_neg`, `PaperLib.Ring.scaledDegBernoulli_neg_one`, `PaperLib.Ring.scaledDegBernoulli_neg_of_ne_one`, `PaperLib.Ring.scaledDegBernoulli_two_one`, `PaperLib.Ring.scaledDegBernoulli_two_two`, `PaperLib.Ring.scaledDegBernoulli_three_two`, `PaperLib.Ring.scaledDegBernoulli_three_five`: negative-parameter reflection and explicit benchmark evaluations.

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*; [Young 2007](https://doi.org/10.1016/j.jnt.2007.02.007), *Degenerate Bernoulli polynomials, generalized factorial sums, and their applications*


### Bernoulli Polynomials, Euler–Maclaurin Summation, Faulhaber's Formula, and von Staudt–Clausen

`PaperLib.NumberTheory.Bernoulli.EulerMaclaurinStaudt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/EulerMaclaurinStaudt.lean) · 48 public theorems · 1 definitions · 1,139 lines

This module develops a unified core theory of Bernoulli numbers and Bernoulli polynomials, combining algebraic, analytic, asymptotic, and arithmetic facets under standard Lean axioms:

1. **Bernoulli polynomials and the 1-periodic Bernoulli kernel**: the periodic kernel $\tilde{B}_k(x) = B_k(\{x\})$, its continuity, piecewise differentiation, unit-interval vanishing, Appell differentiation $B_k' = k B_{k-1}$ (`polynomial_bernoulli_derivative`), forward difference identity, reflection symmetry (`polynomial_bernoulli_reflection`), and Raabe's multiplication theorem over $\mathbb{Q}$ and $\mathbb{R}$.
2. **Faulhaber's exact power-sum formula**: exact evaluation of $\sum_{n=1}^N n^p$ via Bernoulli polynomials and in expanded binomial form, together with low-degree checks.
3. **Fourier cosine expansion and Euler's even zeta formula**: the uniformly convergent cosine series for $\tilde{B}_{2k}$, Euler's closed form for $\zeta(2k)$, the alternating sign of $B_{2k}$, and the sharp uniform bound $|\tilde{B}_{2m}(x)| \le |B_{2m}|$.
4. **Order-$m$ Euler–Maclaurin summation and Stirling's asymptotic series**: the exact order-$m$ Euler–Maclaurin identity for $C^{2m}$ functions on $[a, b]$ with sharp remainder bound, applied to $\log$ to derive the full order-$m$ Stirling expansion for $\log(n!)$ and $\log \Gamma(n+1)$ with explicit error bound.
5. **von Staudt–Clausen exact denominator congruence**: the integrality of $B_{2k} + \sum_{(p-1) \mid 2k} 1/p$, the exact prime-product formula for the reduced denominator of $B_{2k}$, and its squarefreeness.

**Public declarations** (extracted from source; the module docstring lists none)

`periodicBernoulliKernel`, `periodicBernoulliKernel_def`, `periodicBernoulliKernel_eq_asymptotics`, `periodicBernoulliKernel_zero`, `periodicBernoulliKernel_one`, `periodicBernoulliKernel_two`, `periodicBernoulliKernel_intCast`, `periodicBernoulliKernel_add_intCast`, `periodicBernoulliKernel_add_one`, `periodic_periodicBernoulliKernel`, `continuous_periodicBernoulliKernel`, `not_continuous_periodicBernoulliKernel_one`, `hasDerivAt_periodicBernoulliKernel_succ`, `integral_periodicBernoulliKernel_unit`, `periodicBernoulliKernel_two_zero`, `periodicBernoulliKernel_two_half`, `periodicBernoulliKernel_one_half`, `polynomial_bernoulli_derivative`, `bernoulliFun_hasDerivAt`, `polynomial_bernoulli_diff`, `bernoulliFun_diff`, `polynomial_bernoulli_reflection`, `bernoulliFun_reflection`, `bernoulliPoly_raabe_multiplication`, `bernoulliFun_raabe_multiplication`, `faulhaber_powerSum_range_bernoulli`, `faulhaber_powerSum_bernoulli`, `faulhaber_powerSum_bernoulli_all`, `faulhaber_powerSum_bernoulli_expanded`, `faulhaber_powerSum_one`, `faulhaber_powerSum_two`, `faulhaber_powerSum_three`, `periodicBernoulliKernel_even_hasSum_cos`, `bernoulliPoly_fourierSeries_evenZeta`, `riemannZeta_two_from_bernoulli`, `riemannZeta_four_from_bernoulli`, `bernoulli_even_sign`, `abs_periodicBernoulliKernel_even_le`, `eulerMaclaurin_exact_remainder`, `eulerMaclaurin_exact_remainder_of_contDiff` …

**Literature-linked results**

- *theorem, exact match* — Establishes Appell differentiation, Raabe multiplication, Faulhaber power sums, Euler–Maclaurin summation with periodic Bernoulli remainder, even zeta values, and von Staudt–Clausen denominator properties. (48 declarations; Arakawa, Ibukiyama & Kaneko 2014; Washington 1997)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*


### Frobenius–Euler Numbers, Polynomials, and Twisted Difference Operators

`PaperLib.NumberTheory.Bernoulli.FrobeniusEuler.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/FrobeniusEuler/Basic.lean) · 61 public theorems · 4 definitions · 978 lines

Flags: 1 formalization caveat

Under standard Lean axioms, for a parameter $u \neq 1$ in a field $F$, the Frobenius–Euler numbers $H_n(u) \in F$ and Frobenius–Euler polynomials $H_n(u, X) \in F[X]$ generalize the classical Euler numbers and polynomials (recovered over $\mathbb{Q}$ at $u = -1$) by replacing the alternating sum equation $E_n(X + 1) + E_n(X) = 2 X^n$ with the twisted difference equation $$H_n(u, X + 1) - u H_n(u, X) = (1 - u) X^n.$$ Because the recursive and polynomial definitions involve dividing only by $u - 1$ (and never by nonzero natural numbers), the entire algebraic theory works over an arbitrary field $F$ of any characteristic whenever $u \neq 1$.

**Main definitions**

- Inside `namespace PaperLib`:
- `Polynomial.frobeniusEulerDiff`: $R$-linear twisted difference operator $P(X) \mapsto P(X + 1) - u P(X)$ on $R[X]$
- `frobeniusEuler`, `Polynomial.frobeniusEuler`: Frobenius–Euler numbers $H_n(u) \in F$ and polynomials $H_n(u, X) \in F[X]$ over a field $F$
- `alternatingQPowerSum`: alternating $q$-power sums $S_{k, q}(n) = \sum_{l=0}^n (-1)^l q^l l^k$ over a commutative ring

**Main results**

- Inside `namespace PaperLib`:
- `Polynomial.frobeniusEulerDiff_injective`, `Polynomial.not_injective_frobeniusEulerDiff_one`: injectivity of the twisted difference operator over a field for $u \neq 1$ and failure at $u = 1$
- `Polynomial.frobeniusEuler_comp_X_add_one_sub`, `Polynomial.eq_frobeniusEuler_of_comp_X_add_one_sub`: defining twisted difference equation and uniqueness of Frobenius–Euler polynomials for $u \neq 1$
- `Polynomial.frobeniusEuler_comp_X_add_C`, `Polynomial.derivative_frobeniusEuler_succ`, `Polynomial.frobeniusEuler_inv_comp_one_sub_X`, `Polynomial.frobeniusEuler_neg_one`: Appell addition, formal derivative, reflection symmetry, and classical Euler specialization
- `Polynomial.one_sub_mul_sum_pow_mul_pow`, `Polynomial.frobeniusEuler_comp_natCast_mul_X`, `Polynomial.qInt_neg_mul_eval_frobeniusEuler_odd`: geometric power-sum telescoping and Shiratani–Yamamoto multiplication identities

**Literature-linked results**

- *theorem, exact match* — Alternating q-power sum polynomials, q-integer reciprocity, and Frobenius-Euler distribution identities. (11 declarations; Kim 2009; Kim 2009; Kim 2011)
- *theorem, exact match* — Frobenius-Euler difference operator, numbers and polynomials, shift-reflection symmetry, and derivative formulas. (50 declarations; Carlitz 1959; Kim 2012; Shiratani & Yamamoto 1985)

**Sources**: [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Kim 2009](https://doi.org/10.1134/s1061920809040037), *Some identities on the q-Euler polynomials of higher order and q-Stirling numbers by the fermionic p-adic integral on Z_p*; [Kim 2009](https://doi.org/10.1134/s1061920809010063), *Symmetry of power sum polynomials and multivariate fermionic p-adic invariant integral on Z_p*; [Kim 2011](https://doi.org/10.1216/rmj-2011-41-1-239), *An identity of the symmetry for the Frobenius-Euler polynomials associated with the Fermionic p-adic invariant q-integrals on Z_p*; [Carlitz 1959](https://doi.org/10.1080/19300980.1959.12467624), *Eulerian Numbers and Polynomials*; [Kim 2012](https://doi.org/10.1016/j.jnt.2012.05.033), *Identities involving Frobenius–Euler polynomials arising from non-linear differential equations*; [Shiratani & Yamamoto 1985](https://doi.org/10.2206/kyushumfs.39.113), *On a p-adic interpolation function for the Euler numbers and its derivatives*


### Generating Series, Symmetry Identities, and Complex Kernel for Frobenius–Euler Polynomials

`PaperLib.NumberTheory.Bernoulli.FrobeniusEuler.Generating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/FrobeniusEuler/Generating.lean) · 59 public theorems · 5 definitions · 1,012 lines

Flags: 1 formalization caveat

Under standard Lean axioms, over a field $F$ of characteristic zero, every factorial $n!$ ($n \in \mathbb{N}$) is invertible, allowing the Frobenius–Euler numbers $H_n(u)$, the Frobenius–Euler polynomial values $H_n(u, x)$, and the alternating $q$-power sums $S_{k, q}(n) = \sum_{l=0}^n (-1)^l q^l l^k$ to be assembled into formal exponential generating series in $F\llbracket X \rrbracket$. Whenever $u \neq 1$, $\exp(X) - u$ has nonzero constant term $1 - u$ and is a unit in $F\llbracket X \rrbracket$; combining its inverse with the finite geometric generating series of $S_{k, q}(w - 1)$ for odd $w$ yields two-variable algebraic power-sum and shift symmetry identities across pairs of odd positive integers $(w_1, w_2)$. Over $\mathbb{C}$, the quotient $(1 - u) (e^z - u)^{-1} e^{x z}$ defines a holomorphic generating kernel around $z = 0$ whose Taylor series converges absolutely on open discs avoiding the poles $e^z = u$.

**Main definitions**

- Inside `namespace PaperLib`:
- `PaperLib.PowerSeries.frobeniusEuler`, `PaperLib.PowerSeries.frobeniusEulerPoly`, `PaperLib.PowerSeries.alternatingQPowerSumSeries`: formal exponential generating series in $F\llbracket X \rrbracket$
- `PaperLib.frobeniusEulerGenKernel`, `PaperLib.frobeniusEulerGenRadius`: complex exponential generating kernel $(1 - u) (e^z - u)^{-1} e^{x z}$ and its pole-free convergence radius $\log(1 + \frac{1}{2}\|1 - u\|)$

**Main results**

- Inside `namespace PaperLib`:
- `PaperLib.PowerSeries.frobeniusEulerPoly_eq_frobeniusEuler_mul_rescale_exp`, `PaperLib.PowerSeries.frobeniusEulerPoly_add_one_sub`, `PaperLib.PowerSeries.exp_sub_C_mul_frobeniusEuler`, `PaperLib.PowerSeries.exp_sub_C_mul_frobeniusEulerPoly`, `PaperLib.PowerSeries.alternatingQPowerSumSeries_eq_sum`, `PaperLib.PowerSeries.one_add_C_mul_exp_mul_alternatingQPowerSumSeries_odd`: formal functional equations
- `PaperLib.Polynomial.frobeniusEuler_alternatingQPowerSum_symm`, `PaperLib.frobeniusEuler_number_alternatingQPowerSum_symm`, `PaperLib.Polynomial.qInt_neg_mul_frobeniusEuler_eq_sum_alternatingQPowerSum`, `PaperLib.qInt_neg_mul_frobeniusEuler_sub_pow_mul`, `PaperLib.Polynomial.frobeniusEuler_shift_sum_symm`: algebraic power-sum and shift symmetry identities and recurrences
- `PaperLib.analyticAt_frobeniusEulerGenKernel`, `PaperLib.iteratedDeriv_frobeniusEulerGenKernel_zero`, `PaperLib.hasSum_eval_frobeniusEuler_div_factorial_of_norm_lt_radius`, `PaperLib.summable_norm_eval_frobeniusEuler_div_factorial_of_norm_lt_radius`, `PaperLib.hasSum_eval_frobeniusEuler_div_factorial`, `PaperLib.hasSum_frobeniusEuler_div_factorial`, `PaperLib.exists_pos_hasSum_eval_frobeniusEuler_div_factorial`: complex kernel analyticity and convergent Taylor series

**Literature-linked results**

- *theorem, exact match* — Analytic kernel (1 - u)/(exp z - u) * exp(x*z), pole-free convergence radii, iterated derivatives, and convergent Taylor expansions. (24 declarations; Kim 2012; Carlitz 1959; Shiratani & Yamamoto 1985)
- *theorem, exact match* — Formal exponential generating power series for Frobenius-Euler numbers, polynomials, and alternating q-power sums. (35 declarations; Carlitz 1959; Kim 2009; Kim 2011)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Kim 2012](https://doi.org/10.1016/j.jnt.2012.05.033), *Identities involving Frobenius–Euler polynomials arising from non-linear differential equations*; [Carlitz 1959](https://doi.org/10.1080/19300980.1959.12467624), *Eulerian Numbers and Polynomials*; [Shiratani & Yamamoto 1985](https://doi.org/10.2206/kyushumfs.39.113), *On a p-adic interpolation function for the Euler numbers and its derivatives*; [Kim 2009](https://doi.org/10.1134/s1061920809040037), *Some identities on the q-Euler polynomials of higher order and q-Stirling numbers by the fermionic p-adic integral on Z_p*; [Kim 2011](https://doi.org/10.1216/rmj-2011-41-1-239), *An identity of the symmetry for the Frobenius-Euler polynomials associated with the Fermionic p-adic invariant q-integrals on Z_p*


### Bivariate Fermionic $p$-adic $q$-Integrals and Witt–Shiratani–Yamamoto Moments

`PaperLib.NumberTheory.Bernoulli.FrobeniusEuler.PadicIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/FrobeniusEuler/PadicIntegral.lean) · 51 public theorems · 2 definitions · 924 lines

Under standard Lean axioms, for an odd prime $p \neq 2$, an ultrametric normed field extension $K / \mathbb{Q}_p$, and a parameter $q \in K$ in the open unit ball $\lVert q - 1 \rVert < 1$, Kim's fermionic $p$-adic $q$-integral $I_{-q} : C(\mathbb{Z}_p, E) \to E$ (`PadicInt.fermionicQIntegral`) integrates continuous functions on $\mathbb{Z}_p$ against the bounded measure $\mu_{-q}$ of norm at most $1$.

**Main definitions**

- `PaperLib.PadicInt.doubleFermionicQIntegral`: bivariate fermionic $p$-adic $q$-integral on $C(\mathbb{Z}_p \times \mathbb{Z}_p, E)$ as a continuous $K$-linear functional of norm $\le 1$
- `PaperLib.PadicInt.padicExpLinear`: continuous $p$-adic exponential $x \mapsto \exp(x c)$ in $C(\mathbb{Z}_p, K)$ for $\lVert c \rVert < r_p$

**Main results**

- `PaperLib.ContinuousLinearMap.map_fermionicQIntegral`, `PaperLib.PadicInt.hasSum_fermionicQIntegral`, `PaperLib.PadicInt.fermionicQIntegral_tsum`: commutation of `PadicInt.fermionicQIntegral` with continuous linear maps and convergent series in $C(\mathbb{Z}_p, E)$
- `PaperLib.PadicInt.doubleFermionicQIntegral_swap`, `PaperLib.PadicInt.doubleFermionicQIntegral_mul`: two-variable Fubini theorem and tensor-product factorization
- `PaperLib.PadicInt.hasSum_padicExpLinear`: uniform Taylor expansion of `PaperLib.PadicInt.padicExpLinear` for $\lVert c \rVert < r_p$
- `PaperLib.PadicInt.fermionicQIntegral_padicQPow_mul_padicExpLinear`, `PaperLib.PadicInt.fermionicQIntegral_padicExpLinear`, `PaperLib.PadicInt.fermionicQIntegral_padicExpLinear_eq_div_sub_neg_inv`: closed-form Kim integrals of $u^x \exp(x c)$ and $\exp(x c)$
- `PaperLib.PadicInt.fermionicQIntegral_pow`, `PaperLib.PadicInt.fermionicQIntegral_add_pow`, `PaperLib.PadicInt.norm_frobeniusEuler_neg_inv_le_one`: Witt–Shiratani–Yamamoto moment formulas and ultrametric integrality of Frobenius–Euler numbers at $-q^{-1}$
- `PaperLib.PadicInt.hasSum_frobeniusEuler_neg_inv_div_factorial`, `PaperLib.PadicInt.hasSum_eval_frobeniusEuler_neg_inv_div_factorial`: convergent $p$-adic exponential generating series for $H_n(-q^{-1})$ and $H_n(-q^{-1}, y)$

**Literature-linked results**

- *theorem, exact match* — Double fermionic p-adic integrals, Fubini swap symmetries, and p-adic exponential linear integrands. (24 declarations; Kim 2009; Kim 2011; Robert 2000)
- *theorem, exact match* — Fermionic integral representations and norm bounds for Frobenius-Euler numbers and polynomials over Z_p. (13 declarations; Kim 2009; Shiratani & Yamamoto 1985; Shiratani 1972; Tsumura 1987)
- *theorem, exact match* — Continuous linear maps under fermionic Z_p integration and Mahler-type norm-zero series representations. (14 declarations; Kim 2009; Shiratani & Yamamoto 1985; Robert 2000)

**Sources**: [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Kim 2009](https://doi.org/10.1134/s1061920809010063), *Symmetry of power sum polynomials and multivariate fermionic p-adic invariant integral on Z_p*; [Kim 2011](https://doi.org/10.1216/rmj-2011-41-1-239), *An identity of the symmetry for the Frobenius-Euler polynomials associated with the Fermionic p-adic invariant q-integrals on Z_p*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Kim 2009](https://doi.org/10.1134/s1061920809040037), *Some identities on the q-Euler polynomials of higher order and q-Stirling numbers by the fermionic p-adic integral on Z_p*; [Shiratani & Yamamoto 1985](https://doi.org/10.2206/kyushumfs.39.113), *On a p-adic interpolation function for the Euler numbers and its derivatives*; [Shiratani 1972](https://doi.org/10.2206/kyushumfs.26.119), *Kummer's congruence for generalized Bernoulli numbers and its application*; [Tsumura 1987](https://doi.org/10.3836/tjm/1270134514), *On a p-adic interpolation of the generalized Euler numbers and its applications*


### Fully Degenerate Bernoulli Numbers and Generating Series

`PaperLib.NumberTheory.Bernoulli.FullyDegenerate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/FullyDegenerate.lean) · 30 public theorems · 4 definitions · 480 lines

This module develops the fully degenerate Bernoulli numbers $\beta_{n, \lambda}$ over arbitrary commutative $\mathbb{Q}$-algebras under standard Lean axioms, defined algebraically via the formal exponential generating series $$ \frac{L_\lambda(X)}{e_\lambda^1(X) - 1} = \sum_{n=0}^{\infty} \beta_{n, \lambda} \frac{X^n}{n!} \in R\llbracket X \rrbracket, $$ where $e_\lambda^1(X) = \sum_{k=0}^\infty (1)_{k,\lambda} X^k / k!$ is the formal degenerate exponential and $L_\lambda(X) = \sum_{n=1}^\infty (-\lambda)^{n-1} X^n / n$ is the formal degenerate logarithm. Unlike Carlitz's degenerate Bernoulli numbers (whose generating numerator is $X$), the numerator $L_\lambda(X)$ yields an exact reflection symmetry and polynomiality in $\lambda$ specializing to the classical Bernoulli numbers $B_n$ at $\lambda = 0$.

**Main declarations**

- `PaperLib.PowerSeries.degExpSubOneDivX`, `PaperLib.PowerSeries.degLogDivX`: shifted formal power series $(e_\lambda^1(X) - 1) / X$ and $L_\lambda(X) / X$ with unit constant term $1$.
- `PaperLib.PowerSeries.fullyDegBernoulli`: formal exponential generating series $\sum_{n=0}^\infty \beta_{n,\lambda} X^n / n!$, together with its functional equation $(e_\lambda^1(X) - 1) \mathcal{B}_\lambda(X) = L_\lambda(X)$, functoriality under ring homomorphisms, $\lambda = 0$ specialization to `bernoulliPowerSeries`, and formal reflection identity $\mathcal{B}_\lambda(X) - \mathcal{B}_{-\lambda}(-X) = -L_\lambda(X)$.
- `PaperLib.Bernoulli.fullyDegBernoulli`: $n$-th fully degenerate Bernoulli number $\beta_{n, \lambda} \in R$ with functoriality, closed forms for $n = 0, 1, 2$, classical $\lambda = 0$ specialization to `bernoulli n`, algebraic reflection symmetry $-(n - 1)!(-\lambda)^{n - 1} = \beta_{n, \lambda} - (-1)^n \beta_{n, -\lambda}$ for $n \ge 1$, universal polynomial representation via `Polynomial.aeval`, continuity, and classical limit $\lim_{\lambda \to 0} \beta_{n, \lambda} = B_n$ in any topological commutative $\mathbb{Q}$-algebra.

**Literature-linked results**

- *theorem, close match* — Establishes generating-series recurrences, Stirling-number expansions, and specialization at lambda -> 0 to classical Bernoulli numbers. (30 declarations; Young 2007; Howard 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Young 2007](https://doi.org/10.1016/j.jnt.2007.02.007), *Degenerate Bernoulli polynomials, generalized factorial sums, and their applications*; [Howard 1996](https://doi.org/10.1016/0012-365x(95)00284-4), *Explicit formulas for degenerate Bernoulli numbers*


### Higher-Order Nörlund Bernoulli Numbers and Stirling Convolutions

`PaperLib.NumberTheory.Bernoulli.HigherOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/HigherOrder.lean) · 23 public theorems · 2 definitions · 554 lines

This module develops Nörlund's higher-order (generalized) Bernoulli numbers $B_n^{(r)} \in \mathbb{Q}$, their formal exponential generating series over arbitrary commutative $\mathbb{Q}$-algebras, their absolutely convergent complex and real Taylor expansions on the open disk $\|z\| < 2\pi$ and open interval $(-2\pi, 2\pi)$, and Nörlund's binomial convolution identity coupling higher-order Bernoulli numbers with Stirling numbers of the second kind, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- recursive binomial definition of `PaperLib.Bernoulli.higherOrder` ($B_n^{(r)}$), boundary specializations $B_n^{(0)} = \delta_{n, 0}$, $B_0^{(r)} = 1$, and $B_n^{(1)} = B_n$, and closed rational formulas $B_1^{(r)} = -r / 2$ and $B_2^{(r)} = r(3r - 1) / 12$;
- formal exponential generating series `PaperLib.Bernoulli.higherOrderSeries` in $A\llbracket X \rrbracket$, its identification with `bernoulliPowerSeries A ^ r`, the annihilation identity $\mathcal{B}^{(r)}_A(X) (\exp_A(X) - 1)^r = X^r$, multiplicative addition of orders, and the binomial order-addition law $B_n^{(r+s)} = \sum_{k=0}^n \binom{n}{k} B_k^{(r)} B_{n-k}^{(s)}$;
- absolute summability and convergent complex generating series $\sum_{n=0}^\infty B_n^{(r)} \frac{z^n}{n!} = g(0, z)^r$ on $\|z\| < 2\pi$, together with the real generating series on $|t| < 2\pi$;
- Nörlund's Stirling--Bernoulli convolution identity $\sum_{k=j}^n \binom{n+r}{k+r} \genfrac{\{}{\}}{0pt}{}{k+r}{j+r} B_{n-k}^{(r)} = \frac{\binom{n+r}{r}}{\binom{j+r}{r}} \genfrac{\{}{\}}{0pt}{}{n}{j}$ and its $r = 1$ classical Bernoulli specialization.

**Main definitions**

- `PaperLib.Bernoulli.higherOrder`: higher-order (Nörlund) Bernoulli numbers $B_n^{(r)} \in \mathbb{Q}$.
- `PaperLib.Bernoulli.higherOrderSeries`: formal exponential generating series $\mathcal{B}^{(r)}_A(X) \in A\llbracket X \rrbracket$ over any commutative $\mathbb{Q}$-algebra $A$.

**Main results**

- `PaperLib.Bernoulli.higherOrder_def`, `PaperLib.Bernoulli.higherOrder_succ`, `PaperLib.Bernoulli.higherOrder_zero_left`, `PaperLib.Bernoulli.higherOrder_zero_right`, `PaperLib.Bernoulli.higherOrder_one_left`, `PaperLib.Bernoulli.higherOrder_one_right`, `PaperLib.Bernoulli.higherOrder_two_right`: defining recurrence, boundary specializations, and low-degree closed forms.
- `PaperLib.Bernoulli.higherOrderSeries_def`, `PaperLib.Bernoulli.coeff_higherOrderSeries`, `PaperLib.Bernoulli.constantCoeff_higherOrderSeries`, `PaperLib.Bernoulli.map_higherOrderSeries`, `PaperLib.Bernoulli.higherOrderSeries_eq_pow`, `PaperLib.Bernoulli.higherOrderSeries_mul_exp_sub_one_pow`, `PaperLib.Bernoulli.higherOrderSeries_add`, `PaperLib.Bernoulli.higherOrder_add`: formal exponential generating series properties, power factorization, annihilation identity, and order-addition convolution law.
- `PaperLib.Bernoulli.summable_norm_higherOrder_complex`, `PaperLib.Bernoulli.hasSum_higherOrder_complex`, `PaperLib.Bernoulli.tsum_higherOrder_complex`, `PaperLib.Bernoulli.hasSum_higherOrder_real`, `PaperLib.Bernoulli.tsum_higherOrder_real`, `PaperLib.Bernoulli.tsum_higherOrder_real_of_ne_zero`: absolutely convergent complex and real exponential generating series on $\|z\| < 2\pi$ and $|t| < 2\pi$.
- `PaperLib.Bernoulli.sum_choose_stirlingSecond_higherOrder`, `PaperLib.Bernoulli.sum_choose_stirlingSecond_bernoulli`: Nörlund's Stirling--Bernoulli convolution identity and its classical $r = 1$ corollary.

**Literature-linked results**

- *theorem, close match* — Proves binomial order recurrences, analytic convergence on |z| &lt; 2 pi, and Nörlund's convolution identities with Stirling numbers. (23 declarations; Dilcher 1996; Srivastava 2000)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Dilcher 1996](https://doi.org/10.1006/jnth.1996.0110), *Sums of Products of Bernoulli Numbers*; [Srivastava 2000](https://doi.org/10.1017/s0305004100004412), *Some formulas for the Bernoulli and Euler polynomials at rational arguments*


### Analytic Harmonic Function, Oriented Odd Harmonic Sums, and Complex Hyperharmonic Continuation

`PaperLib.NumberTheory.Bernoulli.Hyperharmonic.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/Hyperharmonic/Analytic.lean) · 58 public theorems · 6 definitions · 968 lines

Flags: 1 formalization caveat

This module develops Euler's analytic harmonic function $H_z = \psi(z + 1) + \gamma$ on $\mathbb{C}$ and $\mathbb{R}$, Karr's oriented integer odd harmonic numbers $O_n$ ($n \in \mathbb{Z}$) together with all seven half-integer shift identities for $H_{n \pm 1/2}$, and the complex-order analytic continuation $H_{n,p}$ ($n \in \mathbb{Z}$, $p \in \mathbb{C}$) of the Conway–Guy hyperharmonic numbers, including its pole-free rising-factorial derivative representation on $\mathbb{C} \setminus \mathbb{Z}_{<0}$, complex-order step recurrence, telescoping and weighted summation formulas, sharpness counterexamples at negative integer orders, and closed-form evaluations at half-integer orders $p + 1/2$.

**Main definitions**

- `PaperLib.Real.analyticHarmonic`, `PaperLib.Complex.analyticHarmonic`: Euler's analytic harmonic function $H_z = \psi(z + 1) + \gamma$ on $\mathbb{R}$ and $\mathbb{C}$.
- `PaperLib.Harmonic.oddHarmonicInt`: Karr's oriented integer odd harmonic numbers $O_n$ for $n \in \mathbb{Z}$.
- `PaperLib.Complex.hyperharmonic`: complex-order analytic continuation $H_{n,p}$ of the Conway–Guy hyperharmonic numbers.

**Main results**

- `PaperLib.Complex.analyticHarmonic_def`, `PaperLib.Real.analyticHarmonic_def`, `PaperLib.Complex.analyticHarmonic_ofReal`, `PaperLib.Complex.analyticHarmonic_natCast`, `PaperLib.Real.analyticHarmonic_natCast`, `PaperLib.Complex.analyticHarmonic_zero`, `PaperLib.Real.analyticHarmonic_zero`, `PaperLib.Complex.analyticHarmonic_sub_analyticHarmonic_sub_one`, `PaperLib.Real.analyticHarmonic_sub_analyticHarmonic_sub_one`, `PaperLib.Complex.analyticHarmonic_add_one`, `PaperLib.Real.analyticHarmonic_add_one`, `PaperLib.Complex.analyticHarmonic_add_nat`, `PaperLib.Real.analyticHarmonic_add_nat`, `PaperLib.Complex.analyticHarmonic_neg_half`, `PaperLib.Real.analyticHarmonic_neg_half`, `PaperLib.Complex.analyticHarmonic_half`, `PaperLib.Real.analyticHarmonic_half`, `PaperLib.Complex.analyticHarmonic_neg_three_halves`, `PaperLib.Real.analyticHarmonic_neg_three_halves`: integer specializations, step/iterated recurrences, and exact evaluations at $-1/2$, $1/2$, and $-3/2$.
- `PaperLib.Harmonic.oddHarmonicInt_def`, `PaperLib.Harmonic.oddHarmonicInt_zero`, `PaperLib.Harmonic.oddHarmonicInt_one`, `PaperLib.Harmonic.oddHarmonicInt_natCast`, `PaperLib.Harmonic.oddHarmonicInt_add_one`, `PaperLib.Harmonic.oddHarmonicInt_neg`, `PaperLib.Harmonic.oddHarmonicInt_eq_oddHarmonic_natAbs`: universal step recurrence and even reflection for oriented odd harmonic numbers.
- `PaperLib.Real.analyticHarmonic_intCast_sub_half_sub_neg_half`, `PaperLib.Real.analyticHarmonic_intCast_sub_half_sub_half`, `PaperLib.Real.analyticHarmonic_intCast_add_half_sub_neg_half`, `PaperLib.Real.analyticHarmonic_intCast_add_half_sub_half`, `PaperLib.Real.analyticHarmonic_intCast_add_half_sub_sub_half`, `PaperLib.Real.analyticHarmonic_intCast_sub_half_sub_neg_three_halves`, `PaperLib.Real.analyticHarmonic_intCast_add_half_sub_neg_three_halves` (and matching `PaperLib.Complex.*` identities): all seven half-integer shift identities across $n \in \mathbb{Z}$.
- `PaperLib.Complex.hyperharmonic_def`, `PaperLib.Complex.hyperharmonic_of_nonpos`, `PaperLib.Complex.hyperharmonic_zero_left`, `PaperLib.Complex.hyperharmonic_neg_one_left`, `PaperLib.Complex.hyperharmonic_natCast_zero`, `PaperLib.Complex.hyperharmonic_natCast_of_ne_zero`, `PaperLib.Complex.hyperharmonic_natCast_natCast`: boundary specializations and agreement with discrete Conway–Guy hyperharmonic numbers.
- `PaperLib.Complex.deriv_prod_range_add_natCast`, `PaperLib.Complex.hyperharmonic_natCast_eq_sum_prod_erase`, `PaperLib.Complex.hyperharmonic_natCast_eq_inv_factorial_mul_deriv_prod`, `PaperLib.Complex.hyperharmonic_sub_pred_of_ne_neg_nat`, `PaperLib.Complex.sum_Icc_hyperharmonic`, `PaperLib.Complex.sum_Icc_mul_hyperharmonic`: Leibniz derivative of the rising factorial, pole-free sum-of-products and derivative formulas, step recurrence, telescoping sum, and weighted sum on $\mathbb{C} \setminus \mathbb{Z}_{<0}$.
- `PaperLib.Complex.hyperharmonic_add_half`: closed-form half-integer evaluation $H_{r,p+1/2}$.
- `PaperLib.Complex.hyperharmonic_one_left_of_ne_neg_nat`, `PaperLib.Complex.hyperharmonic_two_three_halves`, `PaperLib.Complex.hyperharmonic_two_neg_one`, `PaperLib.Complex.hyperharmonic_sub_pred_neg_one_ne`: positive evaluations and negative-integer sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Establishes digamma shift identities, half-integer harmonic evaluations, holomorphic rising-factorial derivative representations, telescoping sums, and negative-integer order counterexamples. (58 declarations; Mező 2009; Dil & Mező 2008; Spivey 2007; Dil & Boyadzhiev 2014)

**Sources**: [Conway & Guy 1996](https://doi.org/10.1007/978-1-4612-4072-3), *The Book of Numbers*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Mező 2009](https://doi.org/10.61091/ojac-401), *Analytic extension of hyperharmonic numbers*; [Dil & Mező 2008](https://doi.org/10.1016/j.amc.2008.10.013), *A symmetric algorithm for hyperharmonic and Fibonacci numbers*; [Spivey 2007](https://doi.org/10.1016/j.disc.2007.03.052), *Combinatorial sums and finite differences*; [Dil & Boyadzhiev 2014](https://doi.org/10.1016/j.jnt.2014.07.018), *Euler sums of hyperharmonic numbers*


### Discrete Hyperharmonic Weighted Sums, Generating Series, and Half-Integer Binomials

`PaperLib.NumberTheory.Bernoulli.Hyperharmonic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/Hyperharmonic/Basic.lean) · 23 public theorems · 1 definitions · 499 lines

Building on `PaperLib.Harmonic.hyperharmonic r n` ($H_n^{(r)} \in \mathbb{Q}$) from `PaperLib.NumberTheory.Bernoulli.QHyperharmonic.Defs`, this module develops discrete linearly weighted summation identities, formal ordinary generating series over arbitrary commutative $\mathbb{Q}$-algebras, convergent complex analytic generating series on the open unit disk, and the central-binomial factorization of the shifted half-integer binomial coefficient $\binom{r + p - 1/2}{r}$.

**Main definitions**

- `PaperLib.PowerSeries.hyperharmonicSeries`: formal ordinary generating series $\sum_{n=0}^{\infty} H_n^{(p)} X^n \in R\llbracket X \rrbracket$ over a commutative $\mathbb{Q}$-algebra $R$.

**Main results**

- `PaperLib.Harmonic.hyperharmonic_zero_left_of_one_le`, `PaperLib.Harmonic.hyperharmonic_succ_left_eq_sum_range`, `PaperLib.Harmonic.hyperharmonic_succ_sub_right`, `PaperLib.Harmonic.hyperharmonic_sub_pred_right`, `PaperLib.Harmonic.hyperharmonic_succ_left_eq_choose_mul_sub`: zero-based prefix sum, index-difference recurrences, and shifted Conway–Guy formula $H_n^{(p+1)} = \binom{n + p}{n}(H_{n+p} - H_p)$.
- `PaperLib.Harmonic.sum_Icc_succ_mul_hyperharmonic`, `PaperLib.Harmonic.sum_Icc_mul_hyperharmonic_of_one_le`, `PaperLib.Harmonic.sum_Icc_mul_hyperharmonic`: discrete weighted summation $\sum_{k=1}^n k H_k^{(p)} = n H_n^{(p+1)} - H_{n-1}^{(p+2)}$.
- `PaperLib.PowerSeries.hyperharmonicSeries_def`, `PaperLib.PowerSeries.coeff_hyperharmonicSeries`, `PaperLib.PowerSeries.constantCoeff_hyperharmonicSeries`, `PaperLib.PowerSeries.map_hyperharmonicSeries`, `PaperLib.PowerSeries.hyperharmonicSeries_zero_eq_neg_log_subst_neg_X`, `PaperLib.PowerSeries.one_sub_X_mul_hyperharmonicSeries_succ`, `PaperLib.PowerSeries.one_sub_X_pow_mul_hyperharmonicSeries`: formal ordinary generating series properties and logarithmic functional equations.
- `PaperLib.Complex.summable_norm_hyperharmonic_mul_pow`, `PaperLib.Complex.hasSum_hyperharmonic`, `PaperLib.Complex.hasSum_hyperharmonic_succ`: norm-summability and complex analytic generating series $\sum_{n=0}^{\infty} H_n^{(p+1)} z^n = \frac{-\log(1 - z)}{(1 - z)^{p+1}}$ on $\lVert z \rVert < 1$.
- `PaperLib.Ring.choose_add_sub_half_rat`, `PaperLib.Ring.choose_add_sub_half_real`, `PaperLib.Ring.choose_add_sub_half_complex`, `PaperLib.Real.gammaChoose_natCast_right`, `PaperLib.Real.gammaChoose_add_sub_half`: shifted half-integer binomial coefficient identities over $\mathbb{Q}$, $\mathbb{R}$, and $\mathbb{C}$, and via `Real.gammaChoose`.

**Literature-linked results**

- *theorem, close match* — Proves discrete recurrences, linearly weighted hyperharmonic summation formulas, generating-series identities on the unit disk, and central-binomial factorizations. (23 declarations; Spivey 2007; Dil & Mező 2008; Dil & Boyadzhiev 2014)

**Sources**: [Conway & Guy 1996](https://doi.org/10.1007/978-1-4612-4072-3), *The Book of Numbers*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Spivey 2007](https://doi.org/10.1016/j.disc.2007.03.052), *Combinatorial sums and finite differences*; [Dil & Mező 2008](https://doi.org/10.1016/j.amc.2008.10.013), *A symmetric algorithm for hyperharmonic and Fibonacci numbers*; [Dil & Boyadzhiev 2014](https://doi.org/10.1016/j.jnt.2014.07.018), *Euler sums of hyperharmonic numbers*


### Nörlund–Bernoulli Polynomials of Higher Order

`PaperLib.NumberTheory.Bernoulli.Norlund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/Norlund.lean) · 47 public theorems · 2 definitions · 1,082 lines

This module develops the algebraic and formal power-series theory of Nörlund's generalized Bernoulli polynomials $B_n^{(m)}(s, \mathbf{d})$ of higher order with parameters $\mathbf{d} = (d_i)_{i \in \iota}$ over arbitrary commutative $\mathbb{Q}$-algebras $R$:

- **Exponential generating series (`PaperLib.PowerSeries.norlundBernoulliSeries`)**: $G(s, \mathbf{d}; X) = \exp(s X) \prod_{i \in \iota} \mathcal{B}(d_i X)$ in $R\llbracket X \rrbracket$, satisfying $G(s, \mathbf{d}; X) \prod_{i \in \iota} (e^{d_i X} - 1) = (\prod_{i \in \iota} d_i) X^{|\iota|} e^{s X}$, scale equivariance, index permutation invariance, concatenation factorization, parameter-block sign reversal, reflection symmetry, and Nörlund's multiplication identity.
- **Nörlund–Bernoulli polynomials (`PaperLib.Polynomial.weightedNorlundBernoulli`)**: the polynomial $B_n^{(m)}(X, \mathbf{d}) \in R[X]$ of degree $n$ with generating series $\sum_{n \ge 0} B_n^{(m)}(s, \mathbf{d}) \frac{X^n}{n!} = G(s, \mathbf{d}; X)$, bridging to classical `Polynomial.bernoulli` when $|\iota| = 1$ with $d_0 = 1$ and to `PaperLib.FelPolynomial.bernoulliUmbraWave` at $s = \sum_i d_i$.
- **Fundamental structural identities**: Appell binomial addition $B_n^{(m)}(x + y, \mathbf{d}) = \sum_{k=0}^n \binom{n}{k} B_k^{(m)}(x, \mathbf{d}) y^{n-k}$, formal differentiation, umbral concatenation and single-step recursion, parameter-block reversal, reflection symmetry $B_n^{(|\iota|)}(\sum_i d_i - s, \mathbf{d}) = (-1)^n B_n^{(|\iota|)}(s, \mathbf{d})$, and Nörlund's multiplication theorem (both denominator-free and $m_i$-divided forms).

**Main declarations**

- `PaperLib.PowerSeries.norlundBernoulliSeries`: the formal exponential generating series $\exp(s X) \prod_{i \in \iota} \mathcal{B}(d_i X) \in R\llbracket X \rrbracket$.
- `PaperLib.PowerSeries.norlundBernoulliSeries_mul_prod_exp_sub_one`: the defining generating relation $G(s, \mathbf{d}; X) \prod_{i \in \iota} (e^{d_i X} - 1) = (\prod_{i \in \iota} d_i) X^{|\iota|} e^{s X}$.
- `PaperLib.PowerSeries.norlundBernoulliSeries_sumElim_neg`, `PaperLib.PowerSeries.norlundBernoulliSeries_sum_sub`: parameter-block sign reversal and reflection symmetry for `norlundBernoulliSeries`.
- `PaperLib.Polynomial.weightedNorlundBernoulli`: the higher-order Nörlund–Bernoulli polynomial $B_n^{(|\iota|)}(X, \mathbf{d}) \in R[X]$.
- `PaperLib.Polynomial.eval_weightedNorlundBernoulli`, `PaperLib.PowerSeries.coeff_norlundBernoulliSeries`: bidirectional bridge between polynomial evaluation and generating-series coefficients.
- `PaperLib.Polynomial.weightedNorlundBernoulli_comp_X_add_C`, `PaperLib.Polynomial.eval_weightedNorlundBernoulli_add`: Appell addition formula.
- `PaperLib.Polynomial.eval_weightedNorlundBernoulli_sum_elim_add`, `PaperLib.Polynomial.eval_weightedNorlundBernoulli_split_pred`, `PaperLib.Polynomial.eval_weightedNorlundBernoulli_option_elim`: concatenation and recursive expansion formulas.
- `PaperLib.Polynomial.eval_weightedNorlundBernoulli_sumElim_neg`, `PaperLib.Polynomial.eval_weightedNorlundBernoulli_sum_sub`: parameter-block sign reversal and reflection law for `weightedNorlundBernoulli`.
- `PaperLib.Polynomial.sum_eval_weightedNorlundBernoulli_add_mul`, `PaperLib.Polynomial.sum_eval_weightedNorlundBernoulli_add_ratInv`, `PaperLib.Polynomial.sum_eval_weightedNorlundBernoulli_add_div`: Nörlund's multiplication theorem.

**Literature-linked results**

- *theorem, close match* — Proves generating-function convolution, Appell translation, parameter-reversal and reflection identities, Sylvester-wave identities, and Raabe-type multiplication formulas for weighted Nörlund-Bernoulli polynomials. (10 declarations; Nörlund 1924; Srivastava & Todorov 1988; Eie 1996)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Nörlund 1924](https://doi.org/10.1007/978-3-642-50824-0), *Vorlesungen über Differenzenrechnung*; [Srivastava & Todorov 1988](https://doi.org/10.1016/0022-247x(88)90326-5), *An explicit formula for the generalized Bernoulli polynomials*; [Adelberg 2000](https://doi.org/10.1006/jnth.2000.2526), *Universal Higher Order Bernoulli Numbers and Kummer and Related Congruences*; [Eie 1996](https://doi.org/10.1090/s0002-9947-96-01479-1), *A Note on Bernoulli Numbers and Shintani Generalized Bernoulli Polynomials*


### Identities for Hyperharmonic and $q$-Hyperharmonic Numbers

`PaperLib.NumberTheory.Bernoulli.QHyperharmonic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/QHyperharmonic/Basic.lean) · 11 public theorems · 0 definitions · 435 lines

Algebraic and combinatorial identities of Conway--Guy, Benjamin--Gaebler--Gaebler, and Mansour--Shattuck for hyperharmonic numbers $H_n^{(r)}$ and $q$-hyperharmonic numbers $H_n^{(r)}(q)$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.QAnalogue.qHyperharmonic_eq_qBinom_mul_sub_qHarmonic`: $H_n^{(r)}(q) = \binom{n + r - 1}{r - 1}_q \bigl(H_{n + r - 1}(q) - H_{r - 1}(q)\bigr)$ for $r \ge 1$ under $q \ne 0$ and $[m]_q \ne 0$ for $m \ge 1$.
- `PaperLib.QAnalogue.qHyperharmonic_eq_sum_qBinom_mul_qHyperharmonic`: $H_n^{(r)}(q) = \sum_{j = 1}^n q^{j(r - m)} \binom{n + r - m - j - 1}{r - m - 1}_q H_j^{(m)}(q)$ for $m < r$.
- `PaperLib.QAnalogue.qHyperharmonic_eq_sum_qBinom`: $H_n^{(r)}(q) = \sum_{j = 1}^n \binom{n + r - j - 1}{r - 1}_q \frac{q^{r j - 1}}{[j]_q}$ for $r \ge 1$ and $q \ne 0$.
- `PaperLib.QAnalogue.qHyperharmonic_succ_eq_sub`, `PaperLib.QAnalogue.qInt_mul_qHyperharmonic_eq_sub`, `PaperLib.QAnalogue.qHyperharmonic_succ_pred_eq_sub`: order-shift and index-shift recurrences for $H_n^{(r)}(q)$.
- `PaperLib.Harmonic.hyperharmonic_eq_choose_mul_sub_harmonic`, `PaperLib.Harmonic.hyperharmonic_eq_sum_choose`, `PaperLib.Harmonic.hyperharmonic_succ_eq_sub`, `PaperLib.Harmonic.hyperharmonic_succ_pred_eq_sub`, `PaperLib.Harmonic.hyperharmonic_eq_sum_choose_mul_hyperharmonic`: classical ($q = 1$) Conway--Guy and Benjamin--Gaebler--Gaebler specializations over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Bernoulli.QHyperharmonic.Basic (Identities for Hyperharmonic and q-Hyperharmonic Numbers). (11 declarations; Conway & Guy 1996; Dil & Mező 2008; Mező & Dil 2009; Dil & Boyadzhiev 2014)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Conway & Guy 1996](https://doi.org/10.1007/978-1-4612-4072-3), *The Book of Numbers*; [Dil & Mező 2008](https://doi.org/10.1016/j.amc.2008.10.013), *A symmetric algorithm for hyperharmonic and Fibonacci numbers*; [Mező & Dil 2009](https://doi.org/10.1016/j.jnt.2009.08.005), *Hyperharmonic series involving Hurwitz zeta function*; [Dil & Boyadzhiev 2014](https://doi.org/10.1016/j.jnt.2014.07.018), *Euler sums of hyperharmonic numbers*


### Hyperharmonic and $q$-Hyperharmonic Numbers

`PaperLib.NumberTheory.Bernoulli.QHyperharmonic.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/QHyperharmonic/Defs.lean) · 28 public theorems · 3 definitions · 372 lines

Flags: 3 formalization caveats

Foundational definitions, basic recurrences, positivity, ring-homomorphism compatibility, classical specializations at $q = 1$, and analytic $q \uparrow 1$ limits for hyperharmonic numbers $H_n^{(r)}$, $q$-harmonic numbers $H_n(q)$, and $q$-hyperharmonic numbers $H_n^{(r)}(q)$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Harmonic.hyperharmonic`: the $r$-th order hyperharmonic number $H_n^{(r)} \in \mathbb{Q}$, defined recursively by $H_n^{(0)} = 1/n$ ($n \ge 1$) and $H_n^{(r+1)} = \sum_{j=1}^n H_j^{(r)}$.
- `PaperLib.QAnalogue.qHarmonic`: the $q$-harmonic number $H_n(q) = \sum_{j=1}^n q^{j-1} / [j]_q$ over a field `K`.
- `PaperLib.QAnalogue.qHyperharmonic`: the $r$-th order $q$-hyperharmonic number $H_n^{(r)}(q)$ over a field `K`, defined recursively by $H_n^{(0)}(q) = (q [n]_q)^{-1}$ ($n \ge 1$) and $H_n^{(r+1)}(q) = \sum_{j=1}^n q^j H_j^{(r)}(q)$.

**Main results**

- `PaperLib.Harmonic.hyperharmonic_def`, `PaperLib.Harmonic.hyperharmonic_zero_left`, `PaperLib.Harmonic.hyperharmonic_zero_right`, `PaperLib.Harmonic.hyperharmonic_succ_left`, `PaperLib.Harmonic.hyperharmonic_one_left`, `PaperLib.Harmonic.hyperharmonic_one_right`, `PaperLib.Harmonic.hyperharmonic_succ_right`, `PaperLib.Harmonic.hyperharmonic_nonneg`, `PaperLib.Harmonic.hyperharmonic_pos`, `PaperLib.Harmonic.hyperharmonic_three_two`, `PaperLib.Harmonic.hyperharmonic_two_three`: algebraic API, positivity, and concrete rational evaluations for `PaperLib.Harmonic.hyperharmonic`.
- `PaperLib.QAnalogue.qHarmonic_def`, `PaperLib.QAnalogue.qHarmonic_zero`, `PaperLib.QAnalogue.qHarmonic_succ`, `PaperLib.QAnalogue.qHarmonic_one_right`, `PaperLib.QAnalogue.qHarmonic_one_left`, `PaperLib.QAnalogue.map_qHarmonic`, `PaperLib.QAnalogue.qHyperharmonic_def`, `PaperLib.QAnalogue.qHyperharmonic_zero_left`, `PaperLib.QAnalogue.qHyperharmonic_zero_right`, `PaperLib.QAnalogue.qHyperharmonic_succ_left`, `PaperLib.QAnalogue.qHyperharmonic_succ_right`, `PaperLib.QAnalogue.qHyperharmonic_one_left_eq_qHarmonic`, `PaperLib.QAnalogue.qHyperharmonic_one_right`, `PaperLib.QAnalogue.qHyperharmonic_one_param`, `PaperLib.QAnalogue.map_qHyperharmonic`: algebraic API, classical specialization, and ring-homomorphism preservation for `PaperLib.QAnalogue.qHarmonic` and `PaperLib.QAnalogue.qHyperharmonic`.
- `PaperLib.QAnalogue.tendsto_qHarmonic_nhdsLT_one`, `PaperLib.QAnalogue.tendsto_qHyperharmonic_nhdsLT_one`: analytic $q \to 1^-$ limits on $\mathbb{C}$ recovering `harmonic n` and `PaperLib.Harmonic.hyperharmonic r n`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Bernoulli.QHyperharmonic.Defs (Hyperharmonic and q-Hyperharmonic Numbers). (15 declarations; Conway & Guy 1996; Dil & Mező 2008; Mező & Dil 2009; Dil & Boyadzhiev 2014)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Bernoulli.QHyperharmonic.Defs (Hyperharmonic and q-Hyperharmonic Numbers). (13 declarations; Conway & Guy 1996; Dil & Mező 2008; Mező & Dil 2009; Dil & Boyadzhiev 2014)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Conway & Guy 1996](https://doi.org/10.1007/978-1-4612-4072-3), *The Book of Numbers*; [Dil & Mező 2008](https://doi.org/10.1016/j.amc.2008.10.013), *A symmetric algorithm for hyperharmonic and Fibonacci numbers*; [Mező & Dil 2009](https://doi.org/10.1016/j.jnt.2009.08.005), *Hyperharmonic series involving Hurwitz zeta function*; [Dil & Boyadzhiev 2014](https://doi.org/10.1016/j.jnt.2014.07.018), *Euler sums of hyperharmonic numbers*


### Generating Series for Hyperharmonic and $q$-Hyperharmonic Numbers

`PaperLib.NumberTheory.Bernoulli.QHyperharmonic.GeneratingSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/QHyperharmonic/GeneratingSeries.lean) · 13 public theorems · 3 definitions · 242 lines

Flags: 1 formalization caveat

Formal power series generating functions for $q$-hyperharmonic numbers $H_n^{(r)}(q)$ (Mansour--Shattuck) and classical hyperharmonic numbers $H_n^{(r)}$ (Conway--Guy and Knuth), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.QAnalogue.qLogNegSeries`: the formal $q$-logarithm series $-\log_q(1 - X) = \sum_{m = 1}^\infty \frac{X^m}{[m]_q}$ over a field `K`.
- `PaperLib.QAnalogue.qHyperharmonicSeries`: the generating series $\sum_{n = 0}^\infty H_n^{(r)}(q) X^n \in K[\![X]\!]$.
- `PaperLib.Harmonic.hyperharmonicSeries`: the classical generating series $\sum_{n = 0}^\infty H_n^{(r)} X^n \in \mathbb{Q}[\![X]\!]$.

**Main results**

- `PaperLib.QAnalogue.qLogNegSeries_def`, `PaperLib.QAnalogue.coeff_qLogNegSeries`, `PaperLib.QAnalogue.coeff_qLogNegSeries_zero`, `PaperLib.QAnalogue.coeff_qLogNegSeries_succ`, `PaperLib.QAnalogue.map_qLogNegSeries`: coefficient and homomorphism API for `PaperLib.QAnalogue.qLogNegSeries`.
- `PaperLib.QAnalogue.qHyperharmonicSeries_def`, `PaperLib.QAnalogue.coeff_qHyperharmonicSeries`, `PaperLib.QAnalogue.map_qHyperharmonicSeries`: coefficient and homomorphism API for `PaperLib.QAnalogue.qHyperharmonicSeries`.
- `PaperLib.QAnalogue.qHyperharmonicSeries_mul_qPochhammer`: Mansour--Shattuck generating function identity $\bigl(\sum_{n = 0}^\infty H_n^{(r)}(q) X^n\bigr) \prod_{j = 0}^{r - 1} (1 - q^j X) = q^{-1} \bigl(-\log_q(1 - q^r X)\bigr)$ in $K[\![X]\!]$.
- `PaperLib.Harmonic.hyperharmonicSeries_def`, `PaperLib.Harmonic.coeff_hyperharmonicSeries`, `PaperLib.Harmonic.hyperharmonicSeries_mul_one_sub_pow`, `PaperLib.Harmonic.knuth_hyperharmonicSeries`: classical generating series and Knuth's shifted hyperharmonic generating identity over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Bernoulli.QHyperharmonic.GeneratingSeries (Generating Series for Hyperharmonic and q-Hyperharmonic Numbers). (13 declarations; Mansour & Shattuck 2012; Conway & Guy 1996; Mező & Dil 2009)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Mansour & Shattuck 2012](https://doi.org/10.1007/s13370-012-0106-6), *A q-analog of the hyperharmonic numbers*; [Conway & Guy 1996](https://doi.org/10.1007/978-1-4612-4072-3), *The Book of Numbers*; [Mező & Dil 2009](https://doi.org/10.1016/j.jnt.2009.08.005), *Hyperharmonic series involving Hurwitz zeta function*


### von Staudt–Clausen, Voronoi, Kummer, and Carlitz–Adams Congruences for Bernoulli Numbers

`PaperLib.NumberTheory.Bernoulli.StaudtKummerVoronoi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Bernoulli/StaudtKummerVoronoi.lean) · 31 public theorems · 2 definitions · 1,496 lines

This module develops classical and $p$-adic arithmetic properties of the Bernoulli numbers $B_n$ under standard Lean axioms:

1. **Complete von Staudt–Clausen theorem**: defines the finite set `vonStaudtPrimes k` of primes $p$ with $(p - 1) \mid 2k$, proves the exact denominator product formula, squarefreeness, prime divisibility criterion, the universal lower bound $\mathrm{ord}_p(B_n) \ge -1$, and the factorial denominator bound `bernoulli_den_dvd_factorial_succ`.
2. **Voronoi's congruence via Faulhaber's power-sum formula**: proves the modulo-$N^2$ and modulo-$p^3$ power-sum congruences (`faulhaber_powerSum_mod_sq`, `faulhaber_powerSum_mod_cube`), deduces the power-sum criteria `pow_dvd_num_bernoulli_iff_pow_dvd_powerSum` and `multiplicity_bernoulli_num_eq_one_of_powerSum`, and proves Voronoi's congruence `voronoiCongruence_almansiFaulhaber_bernoulli` for every $k \ge 1$, $N \ge 1$, and $\gcd(a, N) = 1$.
3. **Kummer's $p$-adic congruence**: deduces from Voronoi's congruence both the prime-power Euler-modified congruence `kummerCongruence_bernoulliOverN_modPrimePow` (in both $\mathbb{Q}_p$ and $\mathbb{Q}$) and the classical modulo-$p$ congruence `kummerCongruence_bernoulliOverN_modPrime`.
4. **Carlitz–Adams numerator theorems and irregular primes**: proves Adams's prime-power numerator divisibility theorem, its coprime-divisor generalization, the von Staudt–Clausen numerator residue modulo $p$, the exact evaluation $B_{12} = -691 / 2730$, and the irregularity valuation `bernoulli_thirtyTwo_irregular_thirtySeven` at $(37, 32)$, accompanied by private numerical and $\zeta(2, 1) = \zeta(3)$ witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`vonStaudtPrimes`, `vonStaudtPrimes_def`, `mem_vonStaudtPrimes_iff`, `vonStaudtPrimes_zero`, `prime_of_mem_vonStaudtPrimes`, `two_mem_vonStaudtPrimes`, `three_mem_vonStaudtPrimes`, `vonStaudtPrimes_mono_dvd`, `vonStaudtPrimes_one`, `vonStaudtPrimes_six`, `five_notMem_vonStaudtPrimes_one`, `eleven_notMem_vonStaudtPrimes_six`, `vonStaudtClausen_bernoulliDenominator_exact`, `bernoulli_even_add_sum_vonStaudtPrimes_int`, `bernoulli_even_den_eq_prod_vonStaudtPrimes`, `bernoulli_even_den_squarefree`, `prime_dvd_bernoulli_even_den_iff`, `bernoulli_padicValRat_ge_neg_one`, `bernoulli_den_dvd_factorial_succ`, `faulhaber_powerSum_mod_sq`, `faulhaber_powerSum_mod_cube`, `pow_dvd_num_bernoulli_iff_pow_dvd_powerSum`, `multiplicity_bernoulli_num_eq_one_of_powerSum`, `multiplicity_bernoulli_div_eq_one_of_powerSum`, `voronoiCongruence_almansiFaulhaber_bernoulli`, `kummerCongruence_bernoulliOverN_modPrimePow`, `kummerCongruence_bernoulliOverN_modPrime`, `adams_primePow_dvd_bernoulli_num`, `carlitzAdams_coprime_dvd_bernoulli_num`, `vonStaudtClausen_bernoulli_num_mod_prime`, `bernoulli_twelve_eq`, `bernoulli_thirtyTwo_irregular_thirtySeven`

**Literature-linked results**

- *theorem, exact match* — Proves the complete von Staudt–Clausen denominator formula and factorial bound, Voronoi's congruence and modulo-p^3 Faulhaber power-sum criteria, Kummer's congruences, and irregularity valuation of B_32 at 37. (27 declarations; Arakawa, Ibukiyama & Kaneko 2014; Robert 2000)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Arakawa, Ibukiyama & Kaneko 2014](https://doi.org/10.1007/978-4-431-54919-2), *Bernoulli Numbers and Zeta Functions*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*


