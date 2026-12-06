# Mahler Measure

Area `PaperLib.NumberTheory.MahlerMeasure` of DeepMind's PaperLib: 17 modules, 334 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoydLawton` | 74 | Boyd–Lawton Limits and Generalized Multivariate Mahler Measures |
| `CantorStraus` | 3 | The Cantor–Straus Confluent Vandermonde Inequality for Mahler Measures |
| `CantorStrausVandermonde` | 5 | Prime Frobenius Resultants and the Cantor–Straus Confluent Vandermonde Inequality |
| `DobrowolskiLehmerBound` | 4 | Dobrowolski's Theorem on Lehmer's Problem |
| `DubickasSeparation/Separation` | 8 | Dubickas's Separation Theorem for Algebraic Numbers Near Unity |
| `DubickasSeparation/Sharpness` | 1 | Necessity of the Small-Measure Hypothesis in Dubickas's Separation Theorem |
| `DubickasSeparation/SineConvolution` | 8 | Fejér Convolution Weights and Unit-Disk Logarithmic Bounds |
| `Equidist` | 56 | Boyd Height, Continuous Torus Equidistribution, and Kronecker Substitution |
| `JensenMahlerHeight` | 37 | Jensen's Formula, Mahler Measure Invariance, Reciprocal Polynomials, and Weil Height |
| `KroneckerCyclotomicUnit` | 17 | Northcott Finiteness, Kronecker's Theorem, Galois Non-Conjugacy, and Low-Degree Mahler Bounds |
| `MahlerDiscriminant` | 32 | Mahler's Discriminant–Measure Inequality, Root Discriminants, and Generator Heights |
| `SmythMahlerBound` | 24 | Smyth's Theorem on Non-Reciprocal Mahler Measures and Lehmer's Reciprocal Witness |
| `SmythNonreciprocalDobrow/DobrowolskiVandermonde` | 2 | Confluent Vandermonde Prime Bounds and Logarithmic Monotonicity |
| `SmythNonreciprocalDobrow/SmythBlaschkeRatio` | 8 | Reciprocal Integer Polynomials and Smyth's Blaschke-Ratio Contradiction |
| `SmythNonreciprocalDobrow/SmythPlasticMahler` | 19 | Mahler Measure Pillars: Jensen, Landau, Kronecker, Dobrowolski, Smyth, and Lehmer |
| `SmythNonreciprocalDobrow/SmythSchurHardy` | 5 | Schur–Hardy Analytic Estimates and Boundary Orthogonality |
| `Sublevel` | 31 | Sparse Univariate Sublevel Measure Bounds and Uniform Logarithmic Integrability |

### Boyd–Lawton Limits and Generalized Multivariate Mahler Measures

`PaperLib.NumberTheory.MahlerMeasure.BoydLawton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/BoydLawton.lean) · 74 public theorems · 8 definitions · 1,179 lines

Cleared univariate Kronecker specializations $\widetilde{P}^{(r)}(X) \in \mathbb{C}[X]$ for signed exponent vectors $r \in \mathbb{Z}^\sigma$, multivariate transfer of Lawton's sparse sublevel measure bound and logarithmic $L^p$-integrability on `UnitAddTorus σ`, the classical Boyd–Lawton theorem, the Gon–Oyanagi generalized and Kurokawa–Lalín–Ochiai multiple higher Mahler measures with the Issa–Lalín integrability and Boyd–Lawton theorems, and sharpness counterexamples along $(k, k)$.

**Main declarations**

- `Polynomial.logMahlerMeasure_eq_integral_fourier`, `MvPolynomial.clearedKroneckerShift`, `MvPolynomial.clearedKroneckerSubst`, `MvPolynomial.norm_eval_fourier_clearedKroneckerSubst`, `MvPolynomial.card_support_clearedKroneckerSubst`, `MvPolynomial.supNorm_clearedKroneckerSubst`, `MvPolynomial.clearedKroneckerSubst_ne_zero`: circle-integral formula and cleared Kronecker specializations preserving circle norms, sparsity, and coefficient supremum norms.
- `MvPolynomial.volume_real_toUnitAddTorus_le`, `MvPolynomial.integrable_abs_log_norm_toUnitAddTorus_pow`, `MvPolynomial.integral_abs_log_norm_toUnitAddTorus_pow_le`: multivariate sparse sublevel transfer and uniform logarithmic $L^p$-moment bounds on `UnitAddTorus σ`.
- `MvPolynomial.tendsto_boydHeight_top_iff`, `MvPolynomial.tendsto_logMahlerMeasure_clearedKroneckerSubst`, `MvPolynomial.tendsto_mahlerMeasure_clearedKroneckerSubst`, `MvPolynomial.tendsto_logMahlerMeasure_kroneckerSubst`, `MvPolynomial.tendsto_mahlerMeasure_kroneckerSubst`: filter bridge and **Boyd–Lawton theorem**.
- `MvPolynomial.genLogMahlerMeasure`, `MvPolynomial.prodLogMahlerMeasure`, `Polynomial.genLogMahlerMeasure`, `Polynomial.prodLogMahlerMeasure`, `MvPolynomial.genLogMahlerMeasure_eq_integral_sup'_log`, `Polynomial.genLogMahlerMeasure_eq_integral_sup'_log`, `MvPolynomial.integrable_abs_log_sup_norm_toUnitAddTorus_pow`, `MvPolynomial.integrable_abs_prod_log_norm_toUnitAddTorus_pow`, `MvPolynomial.tendsto_genLogMahlerMeasure_clearedKroneckerSubst`, `MvPolynomial.tendsto_prodLogMahlerMeasure_clearedKroneckerSubst`: **Issa–Lalín theorems**.
- `MvPolynomial.boydHeight_pair_self`, `MvPolynomial.logMahlerMeasure_X_zero_sub_X_one`, `MvPolynomial.logMahlerMeasure_two_mul_X_zero_sub_X_one`: sharpness along $r_k = (k, k)$.

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Brunault & Zudilin 2020](https://doi.org/10.1017/9781108885553), *Many Variations of Mahler Measures*; [Boyd 1981](https://doi.org/10.1016/0022-314x(81)90033-0), *Kronecker's theorem and Lehmer's problem for polynomials in several variables*; [Lawton 1983](https://doi.org/10.1016/0022-314x(83)90063-x), *A problem of Boyd concerning geometric means of polynomials*; [Akatsuka 2009](https://doi.org/10.1016/j.jnt.2009.05.007), *Zeta Mahler measures*; [Lind, Schmidt & Ward 1990](https://doi.org/10.1007/bf01231517), *Mahler measure and entropy for commuting automorphisms of compact groups*


### The Cantor–Straus Confluent Vandermonde Inequality for Mahler Measures

`PaperLib.NumberTheory.MahlerMeasure.CantorStraus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/CantorStraus.lean) · 3 public theorems · 0 definitions · 1,493 lines

This module establishes the algebraic-analytic core of the Cantor–Straus confluent Vandermonde method for effective lower bounds on the Mahler measure of algebraic numbers, together with the Capelli prime-power degree-drop reduction and an explicit lower bound in degree two. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.log_mahlerMeasure_ge_log_three_halves_of_natDegree_eq_two`: every quadratic algebraic non-root-of-unity satisfies $\log(3/2) \le \log M(x)$.
- `PaperLib.exists_lower_degree_mahlerMeasure_le_of_prime_pow_degree_lt`: Capelli's degree-drop reduction when $[\mathbb{Q}(x^p) : \mathbb{Q}] < [\mathbb{Q}(x) : \mathbb{Q}]$ for a prime $p$.
- `PaperLib.cantorStraus_log_mahlerMeasure_ineq`: the Cantor–Straus confluent Vandermonde inequality relating $\log M(\alpha)$ to sums over a finite set of primes $\mathcal{P}$ and an auxiliary multiplicity parameter $m \ge 1$.

**Literature-linked results**

- *theorem, exact match* — Cantor-Straus confluent Vandermonde determinant inequality relating the Mahler measure of an algebraic integer to prime sums and multiplicity m. (1 declaration; Cantor & Straus 1982; Voutier 1996; Dobrowolski 1979)
- *theorem, close match* — Capelli prime-power degree-drop reduction producing a lower-degree non-root-of-unity algebraic number with non-increasing Mahler measure. (1 declaration; Dobrowolski 1979; Bombieri & Gubler 2001)
- *theorem, close match* — Explicit quadratic Mahler-measure lower bound log(3/2) &lt;= log M(x) for degree-2 algebraic non-roots-of-unity. (1 declaration; Voutier 1996; Lehmer 1933)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*; [Cantor & Straus 1982](https://doi.org/10.4064/aa-42-1-97-100), *On a conjecture of D. H. Lehmer*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*


### Prime Frobenius Resultants and the Cantor–Straus Confluent Vandermonde Inequality

`PaperLib.NumberTheory.MahlerMeasure.CantorStrausVandermonde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/CantorStrausVandermonde.lean) · 5 public theorems · 0 definitions · 1,090 lines

This module develops the arithmetic and determinant machinery underlying Dobrowolski's theorem on Lehmer's problem, proved unconditionally under standard Lean axioms.

**Main results**

- **Prime Frobenius resultant divisibility** (`namespace PaperLib.Polynomial`): `PaperLib.Polynomial.exists_comp_X_pow_eq_pow_add_prime_mul`, `PaperLib.Polynomial.prime_pow_dvd_resultant_comp_X_pow`, and `PaperLib.Polynomial.resultant_comp_X_pow_eq_prod_roots_sub`.
- **Prime-power degree reduction** (`namespace PaperLib.NumberField`): `PaperLib.NumberField.exists_degree_reduction_of_pow_natDegree_lt`.
- **Cantor–Straus confluent Vandermonde master inequality**: `PaperLib.NumberField.cantorStraus_master_inequality`, combining Hadamard's inequality (`TauCeti.Analysis.InnerProductSpace.Gram.Hadamard`), the confluent Vandermonde determinant formula (`TauCeti.LinearAlgebra.Matrix.ConfluentVandermonde`), and prime Frobenius resultant divisibility.

**Literature-linked results**

- *theorem, exact match* — Proves prime Frobenius resultant divisibility, prime-power degree reduction, and the Cantor-Straus confluent Vandermonde master inequality. (5 declarations; Cantor & Straus 1982; Dobrowolski 1979)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Cantor & Straus 1982](https://doi.org/10.4064/aa-42-1-97-100), *On a conjecture of D. H. Lehmer*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*


### Dobrowolski's Theorem on Lehmer's Problem

`PaperLib.NumberTheory.MahlerMeasure.DobrowolskiLehmerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/DobrowolskiLehmerBound.lean) · 4 public theorems · 0 definitions · 814 lines

This module proves Dobrowolski's asymptotic lower bound on the Mahler measure of nonzero non-cyclotomic algebraic integers of degree `d ≥ 3`, $$\log M(\alpha) \ge c \left(\frac{\log \log d}{\log d}\right)^3$$ with the explicit constant `c = 1 / 100000`, proved unconditionally under standard Lean axioms from `PaperLib.NumberTheory.MahlerMeasure.CantorStrausVandermonde` and Chebyshev prime estimates.

**Main results**

- **Single-prime bound and Dobrowolski's theorem**: `PaperLib.NumberField.dobrowolski_single_prime_bound`, `PaperLib.NumberField.dobrowolski_mahlerMeasure_lower_bound`, `PaperLib.Polynomial.dobrowolski_mahlerMeasure_lower_bound`, and `PaperLib.NumberField.dobrowolski_theorem`.
- Internal non-vacuity sanity checks for the plastic cubic and Lehmer's degree-10 reciprocal polynomial are also verified as private witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Dobrowolski's unconditional (log log d / log d)^3 lower bound on log M(alpha) for nonzero non-cyclotomic algebraic integers of degree d >= 3. (4 declarations; Dobrowolski 1979; Lehmer 1933; Boyd 1981)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Boyd 1981](https://doi.org/10.1016/0022-314x(81)90033-0), *Kronecker's theorem and Lehmer's problem for polynomials in several variables*


### Dubickas's Separation Theorem for Algebraic Numbers Near Unity

`PaperLib.NumberTheory.MahlerMeasure.DubickasSeparation.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/DubickasSeparation/Separation.lean) · 8 public theorems · 0 definitions · 1,311 lines

This module proves Dubickas's theorem (1995) giving a lower bound on `|z - 1|` for nonzero non-cyclotomic complex algebraic numbers `z` of degree `d = [ℚ(z) : ℚ]` in terms of `d` and the Mahler measure `M(z)`, together with unconditional Liouville and global bounds. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.NumberField.cyclotomic_pow_resultant_log_ineq`: cyclotomic-power resultant inequality relating `k * log M(z)`, `log k`, `log |z - 1|`, and `∑_{j=2}^d log |1 - β_j^k|` for unit-disk conjugates `β_j`.
- `PaperLib.NumberField.liouville_norm_sub_one_ge`: unconditional Liouville separation bound `2^{-(d - 1)} M(z)^{-1} ≤ |z - 1|`.
- `PaperLib.NumberField.log_mahlerMeasure_pos_of_isAlgebraic_not_rootOfUnity` and `PaperLib.NumberField.dobrowolski_mahlerMeasure_lower_bound_of_isAlgebraic`: extension of Kronecker positivity and Dobrowolski's lower bound to arbitrary nonzero non-cyclotomic algebraic numbers.
- `PaperLib.NumberField.dubickas_separation_small_mahlerMeasure`: Dubickas's separation theorem `|z - 1| > exp(-(π / 4 + ε) √(d log d log M(z)))` in the small-measure regime `log M(z) ≤ η_ε d log d`.
- `PaperLib.NumberField.dubickas_separation_linear_log_mahlerMeasure`, `PaperLib.NumberField.dubickas_separation_bounded_mahlerMeasure`, and `PaperLib.NumberField.dubickas_separation_global`: specializations to `log M(z) ≤ C d`, fixed `M(z) ≤ B`, and the global bound with `-log M(z)`.

**Literature-linked results**

- *theorem, close match* — Extension of Kronecker's positivity theorem and Dobrowolski's (log log d / log d)^3 Mahler-measure lower bound to arbitrary nonzero non-cyclotomic algebraic numbers (handling both monic algebraic integers and non-monic leading coefficients >= 2). (2 declarations; Dobrowolski 1979; Everest & Ward 1999)
- *theorem, related* — Main theorem and corollaries of A. Dubickas, 'On algebraic numbers of small measure', Lithuanian Mathematical Journal 35 (1995), 333-342, Theorem 1: asymptotic separation |z - 1| > exp(-(pi/4 + eps) sqrt(d log d log M(z))) in the small-measure regime log M(z) &lt;= eta d log d, specializations log M(z) &lt;= C d and M(z) &lt;= B, and the global bound with -log M(z). (4 declarations; Dobrowolski 1979; Bombieri & Gubler 2001; Waldschmidt 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*


### Necessity of the Small-Measure Hypothesis in Dubickas's Separation Theorem

`PaperLib.NumberTheory.MahlerMeasure.DubickasSeparation.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/DubickasSeparation/Sharpness.lean) · 1 public theorems · 0 definitions · 754 lines

This module proves that the small-measure hypothesis (or the additive `-log M(z)` term in the global Dubickas–Liouville bound) in Dubickas's separation theorem is essential: in every degree `d ≥ 3` and for every `ε > 0`, an explicit family of monic irreducible trinomial-perturbation integer polynomials `X^(d-2) (X - 1) (X - q) - 1` produces a nonzero real algebraic unit `z ∈ (0, 1)` of degree `d` violating `|z - 1| ≥ exp(-(π / 4 + ε) √(d log d log M(z)))`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.NumberField.dubickas_separation_sharpness_large_mahlerMeasure`: explicit algebraic unit counterexample family in every degree `d ≥ 3`.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lloyd 1979](https://doi.org/10.1112/jlms/s2-20.2.259), *Remarks on Generalising Rouché's Theorem*


### Fejér Convolution Weights and Unit-Disk Logarithmic Bounds

`PaperLib.NumberTheory.MahlerMeasure.DubickasSeparation.SineConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/DubickasSeparation/SineConvolution.lean) · 8 public theorems · 0 definitions · 1,396 lines

This module proves the trigonometric and complex-analytic weight bounds used in Dubickas's separation theorem for algebraic numbers near `1`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Real.fejer_convolution_cos_identity` and `PaperLib.Real.neg_half_sum_sq_le_convolution_cos`: Fejér cosine identity and lower bound for real convolution weights.
- `PaperLib.Complex.sum_convolution_log_norm_one_sub_pow_le`: unit-disk logarithmic bound for nonnegative integer convolution weights.
- `PaperLib.Real.sum_sin_sq_pi_div_succ`, `PaperLib.Real.sum_sin_pi_div_succ`, `PaperLib.Real.sum_abs_sub_mul_sin_pi_div_succ`, `PaperLib.Real.quantized_sine_convolution_identities`, and `PaperLib.Real.quantized_sine_convolution_bounds`: exact trigonometric identities and quantitative bounds for quantized sine convolution weights.

**Literature-linked results**

- *theorem, related* — Fejér nonnegativity for real convolution weights and upper bound on weighted sums of log |1 - w^k| on the closed unit disk via the maximum modulus principle and Taylor series of log(1 - z), following A. Dubickas, Lithuanian Math. J. 35 (1995), 333-342. (3 declarations; Conway 1978)
- *theorem, related* — Exact discrete sine summation identities and quantitative bounds on S, c0/(2S), and T/S for the quantized sine convolution weights floor(N sin(j pi / (N+1))) in A. Dubickas, Lithuanian Math. J. 35 (1995), 333-342. (5 declarations; Bombieri & Gubler 2001)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Boyd Height, Continuous Torus Equidistribution, and Kronecker Substitution

`PaperLib.NumberTheory.MahlerMeasure.Equidist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/Equidist.lean) · 56 public theorems · 9 definitions · 684 lines

Flags: 1 formalization caveat

Lattice Boyd height $\beta(r) \in \mathbb{N}_\infty$ of integer exponent vectors $r \in \mathbb{Z}^\sigma$, directed Boyd-height filters, Boyd's continuous torus equidistribution theorem along monomial curves $\theta \mapsto r \cdot \theta$ in `UnitAddTorus σ`, and univariate Kronecker / power substitutions $X_i \mapsto X^{r_i}$ preserving monomial supports and coefficient supremum norms above the exponent diameter threshold.

**Main declarations**

- `MvPolynomial.intVecSupNorm`, `MvPolynomial.boydHeight`, `MvPolynomial.geomIntVec`: $\ell^\infty$ lattice norm on $\mathbb{Z}^\sigma$, Boyd height $\beta(r)$, reindexing and absolute-value invariance, finiteness for $\lvert\sigma\rvert \ge 2$, and geometric base-$b$ witnesses `MvPolynomial.boydHeight_geomIntVec_eq` and `MvPolynomial.exists_pos_le_boydHeight`.
- `MvPolynomial.boydHeightFilter`, `MvPolynomial.boydHeightPosFilter`, `MvPolynomial.boydHeightNatPosFilter`: countable principal-infimum filters with `Filter.NeBot` instances and metric `Filter.Tendsto` characterizations.
- `MvPolynomial.unitAddCircleCurve`, `MvPolynomial.integral_mFourier_unitAddCircleCurve_eq_zero`, `MvPolynomial.tendsto_integral_unitAddCircle_of_continuous`, `MvPolynomial.tendsto_integral_unitAddCircle_of_continuous_real`: character vanishing below $\beta(r)$ and Boyd's continuous equidistribution theorem on `UnitAddTorus σ`.
- `MvPolynomial.kroneckerSubst`, `MvPolynomial.eval_fourier_kroneckerSubst`, `MvPolynomial.expDiameter`, `MvPolynomial.injOn_support_dot_of_boydHeight`, `MvPolynomial.card_support_kroneckerSubst`, `MvPolynomial.kroneckerSubst_ne_zero`, `MvPolynomial.sup_nnnorm_coeff_kroneckerSubst`: Kronecker substitution, circle evaluation, support bijection, non-vanishing, and coefficient supremum norm preservation.

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Boyd 1981](https://doi.org/10.1016/0022-314x(81)90033-0), *Kronecker's theorem and Lehmer's problem for polynomials in several variables*; [Lawton 1983](https://doi.org/10.1016/0022-314x(83)90063-x), *A problem of Boyd concerning geometric means of polynomials*; [Bilu 1997](https://doi.org/10.1215/s0012-7094-97-08921-3), *Limit distribution of small points on algebraic tori*


### Jensen's Formula, Mahler Measure Invariance, Reciprocal Polynomials, and Weil Height

`PaperLib.NumberTheory.MahlerMeasure.JensenMahlerHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/JensenMahlerHeight.lean) · 37 public theorems · 1 definitions · 622 lines

This module develops foundational properties of the Mahler measure of complex, integer, and algebraic-number polynomials directly on top of Mathlib's `Polynomial.mahlerMeasure`, TauCeti's `TauCeti.mahlerMeasure`, and `NumberField.absLogHeight₁`.

**Main definitions and results**

- `PaperLib.Polynomial.IsReciprocal`: predicate `p.reverse = p ∨ p.reverse = -p` for self-reciprocal and anti-reciprocal polynomials, with a complete simp API and the unit-circle root criterion `PaperLib.Polynomial.norm_ne_one_of_irreducible_not_isReciprocal`.
- `PaperLib.Polynomial.logMahlerMeasure_eq_jensen_integral` and `PaperLib.Polynomial.mahlerMeasure_eq_exp_jensen_integral`: explicit `[0, 2π]` exponential forms of Jensen's integral formula.
- `PaperLib.Polynomial.mahlerMeasure_int_le_sqrt_sum_sq`: Landau's `L²` upper bound for integer polynomials.
- `PaperLib.Polynomial.mahlerMeasure_reverse_eq`, `PaperLib.Polynomial.mahlerMeasure_reflect`, `PaperLib.Polynomial.mahlerMeasure_reverse_int`, `PaperLib.Polynomial.mahlerMeasure_comp_X_pow`: invariance of Mahler measure under polynomial reversal, reflection, complex conjugation, and monomial substitution `X ↦ X ^ k`.
- `PaperLib.NumberField.mahlerMeasure_eq_minpoly_int`, `PaperLib.NumberField.mahlerMeasure_inv_eq`, and `PaperLib.NumberField.log_mahlerMeasure_eq_finrank_mul_absLogHeight₁`: integer minimal-polynomial evaluation, reciprocal invariance `M(α⁻¹) = M(α)`, and exact Weil-height identity `log M(α) = [ℚ(α) : ℚ] * h(α)`.
- `PaperLib.NumberField.mahlerMeasure_pow_natDegree_eq` and `PaperLib.NumberField.mahlerMeasure_pow_eq_of_natDegree_eq`: exact power scaling of algebraic-number Mahler measure.

**Literature-linked results**

- *theorem, close match* — Establishes Jensen's formula for logarithmic Mahler measure, Landau L2 coefficient bounds, unit-circle root criteria for non-reciprocal irreducibles, and Weil-height bridges. (37 declarations; Smyth 1971; Lehmer 1933; Boyd 1981; Waldschmidt 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Smyth 1971](https://doi.org/10.1112/blms/3.2.169), *On the Product of the Conjugates outside the unit circle of an Algebraic Integer*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Boyd 1981](https://doi.org/10.1016/0022-314x(81)90033-0), *Kronecker's theorem and Lehmer's problem for polynomials in several variables*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*


### Northcott Finiteness, Kronecker's Theorem, Galois Non-Conjugacy, and Low-Degree Mahler Bounds

`PaperLib.NumberTheory.MahlerMeasure.KroneckerCyclotomicUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/KroneckerCyclotomicUnit.lean) · 17 public theorems · 0 definitions · 801 lines

This module collects the arithmetic foundations underlying the Smyth–Dobrowolski–Lehmer theory of Mahler measure, proved under standard Lean axioms on top of `Mathlib.NumberTheory.MahlerMeasure`, `Mathlib.Order.Northcott`, `TauCeti.NumberTheory.Height.MahlerMeasure`, and `PaperLib.NumberTheory.MahlerMeasure.JensenMahlerHeight`.

**Main results**

- **Northcott finiteness**: `PaperLib.Polynomial.finite_int_mahlerMeasure_le`, `PaperLib.NumberField.finite_algebraic_mahlerMeasure_le`, and `PaperLib.NumberField.northcott_mahlerMeasure_of_degree_le`.
- **Kronecker's theorem**: full equivalences characterizing algebraic integers of Mahler measure `1` via roots of unity (`PaperLib.NumberField.kronecker_mahlerMeasure_eq_one_iff`), primitive roots of unity (`PaperLib.NumberField.kronecker_mahlerMeasure_eq_one_iff_isPrimitiveRoot`), unit-disk conjugates (`PaperLib.NumberField.kronecker_mahlerMeasure_eq_one_iff_forall_conjugate_norm_le_one`), cyclotomic minimal polynomials (`PaperLib.NumberField.kronecker_mahlerMeasure_eq_one_iff_minpoly_eq_cyclotomic`), and monic integer polynomials (`PaperLib.Polynomial.kronecker_monic_mahlerMeasure_eq_one_iff`), together with strict positivity (`PaperLib.NumberField.one_lt_mahlerMeasure_of_not_rootOfUnity`, `PaperLib.NumberField.log_mahlerMeasure_pos_of_not_rootOfUnity`) and the degree-dependent Mahler gap (`PaperLib.NumberField.exists_degree_mahlerMeasure_gap`).
- **Galois non-conjugacy of powers**: `PaperLib.NumberField.not_pow_eq_pow_of_mem_rootSet_of_not_rootOfUnity` and `PaperLib.NumberField.minpoly_pow_ne_of_not_rootOfUnity`, showing that distinct positive powers of a nonzero non-cyclotomic algebraic number are never Galois conjugate.
- **Explicit low-degree lower bounds (`d ≤ 2`)**: `PaperLib.NumberField.mahlerMeasure_ge_goldenRatio_of_degree_le_two` (`(1 + √5) / 2 ≤ M(α)`) and `PaperLib.NumberField.log_mahlerMeasure_ge_two_fifths_of_degree_le_two` (`2 / 5 ≤ log M(α)`).

**Literature-linked results**

- *theorem, exact match* — Proves Northcott finiteness for bounded-degree bounded-Mahler-measure algebraic integers and Kronecker's theorem that M(alpha) = 1 characterizes roots of unity. (17 declarations; Lehmer 1933; Boyd 1981; Everest & Ward 1999)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Boyd 1981](https://doi.org/10.1016/0022-314x(81)90033-0), *Kronecker's theorem and Lehmer's problem for polynomials in several variables*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*


### Mahler's Discriminant–Measure Inequality, Root Discriminants, and Generator Heights

`PaperLib.NumberTheory.MahlerMeasure.MahlerDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/MahlerDiscriminant.lean) · 32 public theorems · 1 definitions · 746 lines

Flags: 1 formalization caveat

This module establishes unconditional archimedean and arithmetic inequalities connecting polynomial discriminants, Mahler measures, Weil heights of integral primitive elements, and root discriminants of algebraic number fields:

- scaled Vandermonde Hadamard bounds in $\mathbb{C}^d$ with sharpness at antipodal unit roots;
- Mahler's 1964 discriminant–measure inequality $|\mathrm{disc}(P)| \le d^d M(P)^{2 d - 2}$ over $\mathbb{C}$ and $\mathbb{Z}$, its Landau supremum-norm corollary, and minimal-polynomial bounds;
- Silverman's index-refined discriminant–measure–height bounds and explicit Weil height lower bounds for integral primitive elements $\theta \in \mathcal{O}_K$;
- Minkowski's root-discriminant lower bound `PaperLib.NumberField.minkowskiRootDiscrBound`, uniform lower bounds on `NumberField.rootDiscr`, and relative-discriminant tower monotonicity across $L / K$;
- explicit evaluations on $\mathbb{Q}(\sqrt{5})$ at the golden ratio.

**Main declarations**

- `PaperLib.Polynomial.prod_norm_sub_sq_le_pow_mul_prod_max_one_pow`, `PaperLib.Polynomial.norm_prod_sub_sq_le_pow_mul_prod_max_one_pow`, `PaperLib.Polynomial.prod_norm_sub_sq_antipodal_two`
- `PaperLib.Polynomial.abs_discr_le_natDegree_pow_mul_mahlerMeasure_pow`, `PaperLib.Polynomial.abs_discr_le_natDegree_pow_mul_supNorm_pow`
- `PaperLib.mahlerMeasure_pow_two_mul_sub_two_eq_absMulHeight₁_pow`, `PaperLib.abs_discr_primitiveMinpoly_le_mahlerMeasure`, `PaperLib.abs_discr_primitiveMinpoly_le_absMulHeight₁`, `PaperLib.abs_discr_minpoly_int_le_mahlerMeasure`, `PaperLib.abs_discr_minpoly_int_le_absMulHeight₁`
- `PaperLib.NumberField.IntegralPrimitiveElement.natDegree_minpoly_rat`, `PaperLib.NumberField.IntegralPrimitiveElement.index_sq_mul_abs_discr`, `PaperLib.NumberField.IntegralPrimitiveElement.index_sq_mul_abs_discr_le_mahlerMeasure`, `PaperLib.NumberField.IntegralPrimitiveElement.index_sq_mul_abs_discr_le_absMulHeight₁`, `PaperLib.NumberField.IntegralPrimitiveElement.abs_discr_le_mahlerMeasure`, `PaperLib.NumberField.IntegralPrimitiveElement.abs_discr_le_absMulHeight₁`, `PaperLib.NumberField.IntegralPrimitiveElement.abs_discr_le_two_mul_house_pow`, `PaperLib.NumberField.IntegralPrimitiveElement.rpow_div_le_absMulHeight₁`, `PaperLib.NumberField.IntegralPrimitiveElement.log_index_sq_mul_abs_discr_sub_le_absLogHeight₁`, `PaperLib.NumberField.IntegralPrimitiveElement.log_abs_discr_sub_le_logHeight₁`, `PaperLib.NumberField.IntegralPrimitiveElement.absLogHeight₁_pos_of_pow_lt_abs_discr`, `PaperLib.NumberField.IntegralPrimitiveElement.rpow_abs_discr_div_four_le_absMulHeight₁`, `PaperLib.NumberField.IntegralPrimitiveElement.log_abs_discr_div_four_le_absLogHeight₁`
- `PaperLib.NumberField.minkowskiRootDiscrBound`, `PaperLib.NumberField.minkowskiRootDiscrBound_le_rootDiscr`, `PaperLib.NumberField.rootDiscr_eq_mul_rpow_relDiscr`, `PaperLib.NumberField.rootDiscr_eq_and_relDiscr_self` (together with `NumberField.one_le_rootDiscr`, `NumberField.one_lt_rootDiscr_of_one_lt_finrank`, `NumberField.rootDiscr_pow_finrank`, `NumberField.rpow_four_div_nine_mul_le_rootDiscr`, `NumberField.natAbs_discr_eq_pow_mul_absNorm_relDiscr`, `NumberField.rootDiscr_le_of_tower`, `NumberField.rootDiscr_eq_iff_relDiscr_eq_top` from `PaperLib.NumberTheory.NumberField.RootDiscriminant`)
- `PaperLib.NumberField.Sqrt5.mahlerMeasure_eq_goldenRatio`, `PaperLib.NumberField.Sqrt5.mahler_bound_eq_six_add_two_sqrt_five`, `PaperLib.NumberField.Sqrt5.rootDiscr_eq_sqrt_five`

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Mahler 1964](https://doi.org/10.1307/mmj/1028999140), *An inequality for the discriminant of a polynomial.*; [Silverman 1984](https://doi.org/10.1215/s0012-7094-84-05118-4), *Lower bounds for height functions*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


### Smyth's Theorem on Non-Reciprocal Mahler Measures and Lehmer's Reciprocal Witness

`PaperLib.NumberTheory.MahlerMeasure.SmythMahlerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/SmythMahlerBound.lean) · 24 public theorems · 6 definitions · 1,480 lines

This module proves C. J. Smyth's 1971 sharp lower bound for the Mahler measure of non-reciprocal irreducible integer polynomials and algebraic integers, together with the sharpness witness given by Lehmer's irreducible degree-10 reciprocal polynomial, under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`smythPlasticConstant`, `smythPlasticConstant_cube`, `smythPlasticConstant_gt`, `smythPlasticConstant_lt`, `smythPlasticConstant_pos`, `one_lt_smythPlasticConstant`, `smythPlasticConstant_unique`, `inv_smythPlasticConstant_sq_add_cube`, `smythPlasticPoly`, `smythPlasticPoly_def`, `smythPlasticPoly_natDegree`, `smythPlasticPoly_monic`, `smythPlasticPoly_not_isReciprocal`, `smythPlasticPoly_ne_X`, `smythPlasticPoly_irreducible`, `smythPlasticPoly_mahlerMeasure_eq`, `smyth_mahlerMeasure_ge_plasticConstant`, `smyth_mahlerMeasure_attained`, `smyth_mahlerMeasure_ge_plasticConstant`, `lehmerPoly`, `lehmerPoly_def`, `lehmerPoly_natDegree`, `lehmerPoly_monic`, `lehmerPoly_isReciprocal`, `lehmerPoly_mahlerMeasure_gt_one`, `lehmerPoly_mahlerMeasure_lt_plasticConstant`, `lehmerPoly_irreducible`

**Literature-linked results**

- *theorem, exact match* — Proves Smyth's sharp plastic-constant lower bound on the Mahler measure of non-reciprocal algebraic integers and exhibits Lehmer's decic reciprocal witness below it. (24 declarations; Smyth 1971; Lehmer 1933)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Smyth 1971](https://doi.org/10.1112/blms/3.2.169), *On the Product of the Conjugates outside the unit circle of an Algebraic Integer*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*


### Confluent Vandermonde Prime Bounds and Logarithmic Monotonicity

`PaperLib.NumberTheory.MahlerMeasure.SmythNonreciprocalDobrow.DobrowolskiVandermonde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/SmythNonreciprocalDobrow/DobrowolskiVandermonde.lean) · 2 public theorems · 0 definitions · 1,075 lines

Algebraic-number-theoretic and analytic machinery for the Cantor–Straus proof of Dobrowolski's theorem on the Mahler measure of non-cyclotomic algebraic integers. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.NumberTheory.MahlerMeasure.log_log_div_log_antitoneOn`: antitoneness of `x ↦ Real.log (Real.log x) / Real.log x` on `[16, ∞)`.
- `PaperLib.NumberTheory.MahlerMeasure.dobrowolski_confluentVandermonde_inequality`: Galois-invariant squared confluent Vandermonde determinant, modulo-`p` Frobenius divisibility, and Hadamard–Hasse derivative norm bounds for the conjugate matrix at `α_i` (with multiplicity `t`) and `α_i^p` (for primes `p ∈ S` with `[ℚ(α^p) : ℚ] = [ℚ(α) : ℚ]`).

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Smyth 2008](https://doi.org/10.1017/cbo9780511721274.021), *The Mahler measure of algebraic numbers: a survey*


### Reciprocal Integer Polynomials and Smyth's Blaschke-Ratio Contradiction

`PaperLib.NumberTheory.MahlerMeasure.SmythNonreciprocalDobrow.SmythBlaschkeRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/SmythNonreciprocalDobrow/SmythBlaschkeRatio.lean) · 8 public theorems · 2 definitions · 1,392 lines

Reciprocal-polynomial predicates, invariance of the Mahler measure under coefficient reversal, and the Blaschke-factorization / power-series congruence engine proving Smyth's Case-2 reduction whenever `P : ℤ[X]` is nonreciprocal with `P(0) ≠ 0`, `M(P) < 2`, and `M(P)⁻³ + M(P)⁻² > 1`:

1. `IsReciprocalPoly` (`P.reverse = P ∨ P.reverse = -P`), closure under negation and multiplication, reciprocity of cyclotomic polynomials `Polynomial.cyclotomic m ℤ` (`m ≥ 1`), and invariance `mahlerMeasure_reverse`.
2. `smyth_blaschke_caseTwo_reduction`: given `P ≠ 0`, `P.coeff 0 ≠ 0`, `¬ IsReciprocalPoly P`, `M(P) < 2`, and `1 < c^3 + c^2` for `c = M(P)⁻¹`, constructs the holomorphic unit-disc Blaschke functions `f₁, f₂`, rules out Case 1 via `discTaylorAvg_exists_differentiableOn`, `schurTwoStep_bound_of_mapsTo_closedBall`, and `smythCaseOne_schur_contradiction`, and produces the Case-2 Möbius holomorphic functions `φ₁, φ₂` and gap indices `1 ≤ k < l < 2 * k`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsReciprocalPoly`, `isReciprocalPoly_def`, `isReciprocalPoly_zero`, `isReciprocalPoly_one`, `isReciprocalPoly_neg`, `isReciprocalPoly_mul`, `isReciprocalPoly_cyclotomic`, `mahlerMeasure_reverse`, `smyth_blaschke_caseTwo_reduction`

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Smyth 1971](https://doi.org/10.1112/blms/3.2.169), *On the Product of the Conjugates outside the unit circle of an Algebraic Integer*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Smyth 2008](https://doi.org/10.1017/cbo9780511721274.021), *The Mahler measure of algebraic numbers: a survey*


### Mahler Measure Pillars: Jensen, Landau, Kronecker, Dobrowolski, Smyth, and Lehmer

`PaperLib.NumberTheory.MahlerMeasure.SmythNonreciprocalDobrow.SmythPlasticMahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/SmythNonreciprocalDobrow/SmythPlasticMahler.lean) · 19 public theorems · 4 definitions · 1,383 lines

This module establishes the core Mahler measure pillars under standard Lean axioms:

1. `plasticConstant` and `plasticCubic` ($X^3 - X - 1$), bounds $1.3247 < \theta_0 < 1.3248$, non-reciprocity, and $M(X^3 - X - 1) = \theta_0$.
2. `mahlerMeasure_jensenLogIntegral_landauL2Bound`: Jensen's unit-interval integral and root-product formulas together with Landau's $L^2$ bound.
3. `kroneckerTheorem_intMahlerOne_iff_signed_cyclo` and `kroneckerTheorem_monicIntMahlerOne_iff_cyclo`.
4. `dobrowolski_mahlerMeasure_lower_bound`: unconditional Dobrowolski lower bound for $d \ge 3$.
5. `smythLowerBound_nonreciprocal_plasticRoot`, `plasticCubic_smyth_sharpness`, and `lehmerDegreeTen_salemMahler1176_witness` ($M(L) \in (1.17628, 1.17629) < \theta_0$).

**Public declarations** (extracted from source; the module docstring lists none)

`plasticConstant`, `plasticConstant_def`, `plasticCubic`, `plasticCubic_def`, `plasticCubic_eval`, `plasticConstant_cube`, `plasticConstant_eq_iff`, `plasticConstant_gt_13247`, `plasticConstant_lt_13248`, `plasticCubic_not_reciprocal`, `plasticCubic_mahlerMeasure_eq`, `mahlerMeasure_jensenLogIntegral_landauL2Bound`, `kroneckerTheorem_intMahlerOne_iff_signed_cyclo`, `kroneckerTheorem_monicIntMahlerOne_iff_cyclo`, `dobrowolski_mahlerMeasure_lower_bound`, `smythLowerBound_nonreciprocal_plasticRoot`, `plasticCubic_smyth_sharpness`, `lehmerPoly`, `lehmerPoly_def`, `lehmerPoly_eval`, `lehmerPoly_monic_natDegree_reciprocal`, `lehmerDegreeTen_salemMahler1176_witness`

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Smyth 1971](https://doi.org/10.1112/blms/3.2.169), *On the Product of the Conjugates outside the unit circle of an Algebraic Integer*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Boyd 1980](https://doi.org/10.4153/cmb-1981-069-5), *Speculations Concerning the Range of Mahler's Measure*; [Smyth 2008](https://doi.org/10.1017/cbo9780511721274.021), *The Mahler measure of algebraic numbers: a survey*


### Schur–Hardy Analytic Estimates and Boundary Orthogonality

`PaperLib.NumberTheory.MahlerMeasure.SmythNonreciprocalDobrow.SmythSchurHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/SmythNonreciprocalDobrow/SmythSchurHardy.lean) · 5 public theorems · 0 definitions · 930 lines

Complex-analytic unit-disc averaging, the two-step Schur coefficient estimate, boundary Fourier $L^2$-orthogonality, and the real-variable Case 1 and Case 2 contradiction inequalities supporting Smyth's lower bound on the Mahler measure of nonreciprocal integer polynomials. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.NumberTheory.MahlerMeasure.discTaylorAvg_exists_differentiableOn`: averaging a holomorphic self-map of the unit disc over $k$-th roots of unity yields a holomorphic map on `Metric.ball (0 : ℂ) 1` bounded by `1` whose $m$-th Taylor coefficient at `0` equals the $(mk)$-th Taylor coefficient of the original map.
- `PaperLib.NumberTheory.MahlerMeasure.schurTwoStep_bound_of_mapsTo_closedBall`: two-step Schur estimate `‖H''(0) / 2‖ ≤ 1 - ‖H'(0)‖ ^ 2` for holomorphic maps on `Metric.ball (0 : ℂ) 1` bounded by `1` with `H 0 = 0`.
- `PaperLib.NumberTheory.MahlerMeasure.smythCaseOne_schur_contradiction`: Case-1 algebraic obstruction ruling out vanishing intermediate coefficients when `c ^ 3 + c ^ 2 > 1`.
- `PaperLib.NumberTheory.MahlerMeasure.l2_orth_fourierMode_eq`: boundary $L^2(\mathbb{T})$ Fourier mode extraction from `Re (Φ * star H) = 0` a.e. in `Lp ℂ 2 haarAddCircle`.
- `PaperLib.NumberTheory.MahlerMeasure.smythCaseTwo_parseval_contradiction`: Case-2 quadratic Parseval–Cauchy–Schwarz contradiction for `c ^ 3 + c ^ 2 > 1`.

**Sources**: Rudin 1987, *Real and Complex Analysis*


### Sparse Univariate Sublevel Measure Bounds and Uniform Logarithmic Integrability

`PaperLib.NumberTheory.MahlerMeasure.Sublevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MahlerMeasure/Sublevel.lean) · 31 public theorems · 5 definitions · 826 lines

Flags: 3 formalization caveats

Univariate coefficient supremum norm complements on `Polynomial R`, Lawton's degree-independent sublevel measure bound on `UnitAddCircle` for complex polynomials with at most `K` nonzero terms, and uniform logarithmic $L^p$-integrability and small-sublevel tail decay on probability spaces satisfying power-law sublevel estimates.

**Main declarations**

- `Polynomial.supNorm_def`, `Polynomial.supNorm_one`, `Polynomial.supNorm_neg`, `Polynomial.supNorm_le_iff`, `Polynomial.supNorm_add_le`, `Polynomial.supNorm_sub_le`, `Polynomial.supNorm_C_mul`, `Polynomial.supNorm_pos_iff`, `Polynomial.norm_eval_fourier_le_card_mul_supNorm`: `Finset.sup` characterization, triangle and scalar-homogeneity laws, positivity characterization, and sparse Fourier evaluation bound for `Polynomial.supNorm`.
- `Polynomial.lawtonExp`, `Polynomial.lawtonConst`, `Polynomial.volume_real_eval_fourier_le`: Lawton's exponent $\alpha_K = 1 / (2^K - 1)$, explicit monotone constant $C_K \ge 1$, and **Lawton's sparse univariate sublevel measure bound** (Lawton 1983, Theorem 2).
- `MeasureTheory.sublevelLogLpBound`, `MeasureTheory.sublevelLogTailDelta`, `MeasureTheory.measure_eq_zero_of_sublevel`, `MeasureTheory.integrable_abs_log_pow_of_sublevel`, `MeasureTheory.integral_abs_log_pow_le_of_sublevel`, `MeasureTheory.exists_delta_setIntegral_abs_log_pow_lt`: zero-locus nullity, uniform $L^p$-integrability and moment bound, and uniform small-sublevel tail decay for $|\log f|^p$.

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Brunault & Zudilin 2020](https://doi.org/10.1017/9781108885553), *Many Variations of Mahler Measures*; [Lawton 1983](https://doi.org/10.1016/0022-314x(83)90063-x), *A problem of Boyd concerning geometric means of polynomials*; [Boyd 1981](https://doi.org/10.1016/0022-314x(81)90033-0), *Kronecker's theorem and Lehmer's problem for polynomials in several variables*; [Erdős & Turán 1950](https://doi.org/10.2307/1969500), *On the Distribution of Roots of Polynomials*


