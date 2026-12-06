# Linear Recurrence

Area `PaperLib.Algebra.LinearRecurrence` of DeepMind's PaperLib: 35 modules, 1,274 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineStep` | 36 | Non-Autonomous Affine Step Recurrences and Discrete Minimal Periods |
| `AntitonePoly` | 20 | Antitone Recurrence Polynomials and Positive Dominant Roots |
| `AsymptoticStability` | 40 | Asymptotic Stability and Qualitative Regimes of Real Second-Order Recurrences |
| `Basic` | 33 | Basic Theory of Linear Recurrences |
| `BiPeriodicFibonacci` | 19 | Bi-Periodic Generalized Fibonacci Sequences |
| `BinetOperator` | 101 | Spectral Binet Operators and Recurrence Derivatives |
| `BinomialConvolution` | 20 | Binomial Convolution of Linear Recurrence Sequences |
| `Casoratian` | 24 | Casoratian Determinants for Two-Sided Linear Difference Equations |
| `ChebyshevSection` | 71 | Chebyshev Multi-Sections, the Lucas Triangle, and Horadam Multi-Sections |
| `Closure` | 33 | Algebraic Closure Properties of C-Finite Sequences |
| `Companion` | 21 | Companion Endomorphism and Companion Matrix of a Linear Recurrence |
| `Decimation` | 15 | Arithmetic Subsequences and Reduction to Nondegenerate Recurrences |
| `DominantRoot` | 51 | Unique Simple Dominant Roots and Asymptotics of Linear Recurrences |
| `GeneratingFunction` | 23 | Rational Generating Functions of Linear Recurrences |
| `GirardWaring` | 20 | The Girard--Waring Formula, Dickson Polynomials, and Binomial Orthogonality |
| `GosperSummation/Algorithm` | 15 | Gosper's Indefinite Hypergeometric Summation Algorithm |
| `GosperSummation/Decomposition` | 35 | Existence and Construction of the Gosper Decomposition |
| `GosperSummation/Defs` | 66 | Translation Bridges, Shift-Coprime Polynomials, and Hypergeometric Sequences |
| `Horadam` | 52 | Horadam Sequences and Qualitative Classification of Real Second-Order Recurrences |
| `KalmanBinet` | 7 | Kalman's Generalized Binet Formula for Fundamental Recurrence Sequences |
| `Lucas` | 61 | Second-Order Linear Recurrences, Binet Formulas, and Lucas Sequences |
| `LucasBinomial` | 44 | Lucastorials and Lucasnomial (Fibonomial) Coefficients |
| `MetallicPell` | 58 | Associate Horadam Sequences, Metallic Sequences, and Richaud--Degert Pell Equations |
| `Minimal` | 26 | Annihilator Ideals and Minimal Linear Recurrences |
| `MultinacciMatrix` | 55 | Bidirectional Multinacci Sequences and Generalized Fibonacci Matrices |
| `NBonacci` | 58 | Generalized Fibonacci ($n$-bonacci) Sequences, Binet Formula, and Du--Dresden Rounding |
| `PadicInterpolation` | 33 | Skolem Zero Sets: Shifts, Chabauty Coset Traces, and Explicit $p$-Adic Interpolation |
| `Poincare` | 18 | Poincaré's Theorem for Second-Order Difference Equations |
| `SkolemMahlerLech` | 15 | The Skolem–Mahler–Lech Theorem |
| `Stability` | 14 | Oscillation and Schur--Cohn Stability of Real Second-Order Recurrences |
| `SymmetricTetranacci` | 52 | Symmetric Tetranacci Recurrences, Vieta--Fibonacci Polynomials, and Closed Forms |
| `ThreeTermDichotomy` | 14 | Three-Term Linear Recurrences, Casoratians, and Diagonal-Dominance Dichotomy |
| `TwoSidedDifference` | 62 | Two-Sided Linear Difference Equations |
| `TwoSidedLucas` | 53 | Oriented Integer Sums and Two-Sided Lucas Sequences |
| `WuZhang` | 9 | Wu–Zhang Unit-Disk Localization and Pisot Property |

### Non-Autonomous Affine Step Recurrences and Discrete Minimal Periods

`PaperLib.Algebra.LinearRecurrence.AffineStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/AffineStep.lean) · 36 public theorems · 2 definitions · 546 lines

This module develops two complementary pieces of discrete recurrence infrastructure:

1. **Non-autonomous `k`-step affine recurrences** (`namespace LinearRecurrence`): closed-form unrolling for recurrences `U (n + k) = Θ n * U n + Λ n` over an arbitrary commutative semiring, exact converse characterizations for `0 < k`, reduction of coupled alternating `m`-step affine systems to decoupled `2 * m`-step recurrences, constant-coefficient specializations (including the unit-multiplier case `θ = 1` and the alternating sign case `θ = -1` over commutative rings, together with triangular-exponent sign identities), and multiplicative `k`-step ratio iteration over commutative groups with zero.
2. **Discrete minimal positive periods on `ℕ`** (`namespace Function`): subtraction and greatest common divisor closure of periods on `ℕ`, the least positive period predicate `Function.IsLeastPosPeriod` built directly on Mathlib's `Function.Periodic`, divisibility of every period by the least positive period, existence of the least positive period from any positive period, proper-divisor and period-4 characterizations, and product-pair periodicity.

**Main declarations**

- `LinearRecurrence.affineStepClosedForm`, `LinearRecurrence.affineStepClosedForm_def`, `LinearRecurrence.affineStepClosedForm_zero`, `LinearRecurrence.affineStepClosedForm_succ`: closed-form unrolling of a non-autonomous `k`-step affine recurrence and its step equations.
- `LinearRecurrence.eq_affineStepClosedForm_of_recurrence`, `LinearRecurrence.forall_affineStep_iff_eq_affineStepClosedForm`, `LinearRecurrence.forall_affineStep_iff_eq_affineStepClosedForm_lt`: forward closed form and exact characterizations of `k`-step affine recurrences (globally and on residue classes `j < k`).
- `LinearRecurrence.step_two_mul_of_coupled_affine`, `LinearRecurrence.step_two_mul_snd_of_coupled_affine`: decoupling of alternating `m`-step affine systems into `2 * m`-step affine recurrences.
- `LinearRecurrence.affineStepClosedForm_const`, `LinearRecurrence.eq_const_affineStepClosedForm_of_recurrence`, `LinearRecurrence.affineStepClosedForm_one`, `LinearRecurrence.eq_add_mul_of_add_const_recurrence`, `LinearRecurrence.affineStepClosedForm_neg_one`, `LinearRecurrence.sum_range_neg_one_pow`, `LinearRecurrence.sum_range_succ_neg_one_pow`, `LinearRecurrence.prod_range_succ_neg_one_pow_succ`, `LinearRecurrence.neg_one_pow_tri_even`, `LinearRecurrence.neg_one_pow_tri_odd`: constant-coefficient specializations and alternating-sign / triangular-exponent identities.
- `LinearRecurrence.eq_mul_prod_div_of_ratio_recurrence`: multiplicative `k`-step ratio iteration over a commutative group with zero.
- `Function.Periodic.nat_sub`, `Function.Periodic.nat_gcd`: subtraction and GCD closure for periods on `ℕ`.
- `Function.IsLeastPosPeriod`, `Function.isLeastPosPeriod_def`, `Function.isLeastPosPeriod_iff`, `Function.IsLeastPosPeriod.pos`, `Function.IsLeastPosPeriod.periodic`, `Function.IsLeastPosPeriod.le_of_periodic`, `Function.IsLeastPosPeriod.unique`, `Function.IsLeastPosPeriod.dvd_of_periodic`, `Function.exists_isLeastPosPeriod_of_periodic`, `Function.isLeastPosPeriod_iff_periodic_and_not_proper_dvd`, `Function.isLeastPosPeriod_four_iff`, `Function.periodic_prodMk_iff`: minimal positive period API on `ℕ`.
- `LinearRecurrence.exists_affineStepClosedForm_witness_int`, `LinearRecurrence.exists_not_affineStepClosedForm_witness_int`, `Function.isLeastPosPeriod_mod_four`, `Function.not_isLeastPosPeriod_mod_two_four`: concrete nontrivial positive and negative witnesses on `ℤ` and `ℕ`.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Popa 2005](https://doi.org/10.1016/j.jmaa.2004.10.013), *Hyers–Ulam–Rassias stability of a linear recurrence*; [Petkovšek 1992](https://doi.org/10.1016/0747-7171(92)90038-6), *Hypergeometric solutions of linear recurrences with polynomial coefficients*


### Antitone Recurrence Polynomials and Positive Dominant Roots

`PaperLib.Algebra.LinearRecurrence.AntitonePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/AntitonePoly.lean) · 20 public theorems · 3 definitions · 476 lines

Flags: 1 formalization caveat

This module defines antitone recurrence polynomials `antitoneRecurrencePoly m a = X ^ m - ∑ j : Fin m, C (a j) * X ^ (m - 1 - j)` and establishes the real-root localization half of the Wu–Zhang (2013) theorem: for `2 ≤ m`, nonincreasing positive coefficients `a : Fin m → ℝ` (`a₀ ≥ a₁ ≥ ⋯ ≥ a_{m-1} > 0`), and `1 < ∑ j, a j`, the polynomial `antitoneRecurrencePoly m a` admits a unique positive real root `α = antitoneDominantRoot m a`, satisfying `max 1 (a 0) < α < a 0 + 1`.

**Main declarations**

- `Polynomial.antitoneRecurrencePoly`, `Polynomial.antitoneRecurrencePoly_def`, `Polynomial.monic_antitoneRecurrencePoly`, `Polynomial.antitoneRecurrencePoly_ne_zero`, `Polynomial.natDegree_antitoneRecurrencePoly`, `Polynomial.eval_antitoneRecurrencePoly`, `Polynomial.map_antitoneRecurrencePoly`, `Polynomial.eval_one_antitoneRecurrencePoly`, `Polynomial.eval_zero_antitoneRecurrencePoly`, `Polynomial.sub_one_mul_antitoneRecurrencePoly`: basic polynomial structure, evaluation, ring-homomorphism functoriality, and `(X - 1)` telescoping identity.
- `LinearRecurrence.antitoneRecurrence`, `LinearRecurrence.charPoly_antitoneRecurrence`: the order-`m` linear recurrence with characteristic polynomial `antitoneRecurrencePoly m a`.
- `Polynomial.one_lt_sum_of_antitone_of_one_le`, `Polynomial.existsUnique_pos_isRoot_antitoneRecurrencePoly`, `Polynomial.antitoneDominantRoot`, `Polynomial.antitoneDominantRoot_def`, `Polynomial.antitoneDominantRoot_of_not`, `Polynomial.antitoneDominantRoot_pos`, `Polynomial.isRoot_antitoneDominantRoot`, `Polynomial.antitoneDominantRoot_unique`, `Polynomial.one_lt_antitoneDominantRoot`, `Polynomial.lt_antitoneDominantRoot`, `Polynomial.antitoneDominantRoot_lt_add_one`: existence, uniqueness, and sharp interval bounds `max 1 (a 0) < α < a 0 + 1` for the unique positive real root.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Bergweiler & Eremenko 2015](https://doi.org/10.5186/aasfm.2015.4022), *Distribution of zeros of polynomials with positive coefficients*; [Wimp & Zeilberger 1985](https://doi.org/10.1016/0022-247x(85)90209-4), *Resurrecting the asymptotics of linear recurrences*


### Asymptotic Stability and Qualitative Regimes of Real Second-Order Recurrences

`PaperLib.Algebra.LinearRecurrence.AsymptoticStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/AsymptoticStability.lean) · 40 public theorems · 2 definitions · 1,001 lines

This module develops the complex characteristic-root API, Elaydi's asymptotic stability theorem, the Schur--Cohn stability criterion, and qualitative regime results (positive-root hyperbolic and parabolic regimes together with the elliptic regimes) for tail solutions `y (j + 2) + p₁ * y (j + 1) + p₂ * y j = 0` (`j ≥ j₀`) of real second-order linear recurrences, building on `LinearRecurrence.orderTwo` and `LinearRecurrence.horadam`.

**Main definitions**

- `LinearRecurrence.orderTwoRootPlus`, `LinearRecurrence.orderTwoRootMinus`: the complex characteristic roots of `r ^ 2 + p₁ * r + p₂ = 0`.

**Main results**

- `LinearRecurrence.orderTwoRootPlus_add_orderTwoRootMinus`, `LinearRecurrence.orderTwoRootPlus_mul_orderTwoRootMinus`, `LinearRecurrence.quadratic_eq_mul_orderTwoRoot`, `LinearRecurrence.norm_orderTwoRootPlus_of_neg`, `LinearRecurrence.norm_orderTwoRootMinus_of_neg`: Vieta identities, polynomial factorization, and elliptic modulus formulas.
- `LinearRecurrence.tendsto_zero_of_isSolution_orderTwo_of_norm_lt_one`, `LinearRecurrence.tendsto_zero_of_tail_orderTwo_of_norm_lt_one`, `LinearRecurrence.forall_isSolution_orderTwo_neg_tendsto_zero_iff`, `LinearRecurrence.norm_orderTwoRoots_lt_one_iff_schurCohn`, `LinearRecurrence.forall_isSolution_orderTwo_neg_tendsto_zero_iff_schurCohn`, `LinearRecurrence.tendsto_zero_of_tail_orderTwo_of_schurCohn`: Elaydi's asymptotic stability characterization and equivalence with the Schur--Cohn conditions `|p₂| < 1 ∧ |p₁| < 1 + p₂`.
- `LinearRecurrence.tendsto_zero_and_sign_of_tail_orderTwo_hyperbolic`, `LinearRecurrence.tendsto_abs_atTop_and_sign_of_tail_orderTwo_hyperbolic`: contractive and divergent positive-root hyperbolic regimes (`0 < p₁ ^ 2 - 4 * p₂`, `0 < r₂ < r₁`).
- `LinearRecurrence.tendsto_zero_and_sign_of_tail_orderTwo_parabolic`, `LinearRecurrence.tendsto_abs_atTop_and_sign_of_tail_orderTwo_parabolic`: contractive and divergent positive-root parabolic regimes (`p₁ ^ 2 - 4 * p₂ = 0`, `0 < -p₁ / 2`).
- `LinearRecurrence.frequently_pos_and_neg_of_tail_orderTwo_elliptic`, `LinearRecurrence.tendsto_zero_of_tail_orderTwo_elliptic`, `LinearRecurrence.bdd_and_not_tendsto_zero_of_tail_orderTwo_elliptic`, `LinearRecurrence.frequently_gt_and_lt_neg_of_tail_orderTwo_elliptic`: elliptic sign oscillation, decay (`p₂ < 1`), bounded non-convergence (`p₂ = 1`), and unbounded oscillation (`1 < p₂`) when `p₁ ^ 2 - 4 * p₂ < 0`.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Agarwal & Wong 1997](https://doi.org/10.1007/978-94-015-8899-7), *Advanced Topics in Difference Equations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Wimp & Zeilberger 1985](https://doi.org/10.1016/0022-247x(85)90209-4), *Resurrecting the asymptotics of linear recurrences*; [Popa 2005](https://doi.org/10.1016/j.jmaa.2004.10.013), *Hyers–Ulam–Rassias stability of a linear recurrence*


### Basic Theory of Linear Recurrences

`PaperLib.Algebra.LinearRecurrence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Basic.lean) · 33 public theorems · 3 definitions · 467 lines

This module develops foundational structural properties of homogeneous linear recurrences over commutative semirings, commutative rings, and characteristic-zero fields, extending `Mathlib.Algebra.LinearRecurrence` and `TauCeti.Algebra.LinearRecurrence.ClosedForm`.

**Main declarations**

- `LinearRecurrence.IsSolution.shift`, `LinearRecurrence.shift_mem_solSpace`: shift invariance of solutions and the solution submodule.
- `LinearRecurrence.toInit_apply`, `LinearRecurrence.toInit_symm_apply_coe`: evaluation simp API for `LinearRecurrence.toInit`.
- `LinearRecurrence.solSpace_fg`: finite generation of the solution submodule over any commutative semiring.
- `LinearRecurrence.map`, `LinearRecurrence.IsSolution.map`, `LinearRecurrence.charPoly_map`: pushforward of a linear recurrence along a ring homomorphism.
- `LinearRecurrence.charPoly_order_zero`, `LinearRecurrence.charPoly_coeff_of_lt`, `LinearRecurrence.charPoly_coeff_zero_of_order_pos`: degree-zero and coefficient formulas for the characteristic polynomial.
- `LinearRecurrence.ofMonic`, `LinearRecurrence.charPoly_ofMonic`, `LinearRecurrence.ofMonic_charPoly`, `LinearRecurrence.isSolution_ofMonic_iff`: canonical linear recurrence associated to a monic polynomial.
- `LinearRecurrence.IsSolution.of_charPoly_dvd`, `LinearRecurrence.solSpace_le_of_charPoly_dvd`, `LinearRecurrence.solSpace_eq_of_charPoly_eq`: monotonicity of solution spaces under divisibility of characteristic polynomials.
- `LinearRecurrence.isSolution_iff_shift_of_charPoly_eq_X_pow_mul`: characterization of solutions when `X ^ k` factors out of the characteristic polynomial.
- `LinearRecurrence.IsCFinite`, `LinearRecurrence.isCFinite_iff`, `LinearRecurrence.exists_isCFinite_int`, `LinearRecurrence.exists_not_isCFinite_int`: predicate for C-finite sequences and nontrivial positive and negative witnesses on `ℤ`.
- `LinearRecurrence.isSolution_iff_exists_eq_sum_eval_mul_pow_of_ge_rootMultiplicity_zero`: general closed form of solutions past the multiplicity of `0` as a characteristic root.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bousquet-Mélou & Petkovšek 2000](https://doi.org/10.1016/s0012-365x(00)00147-3), *Linear recurrences with constant coefficients: the multivariate case*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Kauers & Zimmermann 2008](https://doi.org/10.1016/j.jsc.2008.03.002), *Computing the algebraic relations of C-finite sequences and multisequences*


### Bi-Periodic Generalized Fibonacci Sequences

`PaperLib.Algebra.LinearRecurrence.BiPeriodicFibonacci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/BiPeriodicFibonacci.lean) · 19 public theorems · 1 definitions · 358 lines

This module develops the algebraic and analytic theory of bi-periodic generalized Fibonacci sequences `LinearRecurrence.biPeriodicFib a b c` over a semiring `R`, defined recursively by `q 0 = 0`, `q 1 = 1`, and `q (n + 2) = (if Even n then a else b) * q (n + 1) + c * q n`.

**Main definitions**

- `LinearRecurrence.biPeriodicFib`: the bi-periodic generalized Fibonacci sequence with parameters `a, b, c : R`.

**Main results**

- `LinearRecurrence.biPeriodicFib_def`, `LinearRecurrence.biPeriodicFib_zero`, `LinearRecurrence.biPeriodicFib_one`, `LinearRecurrence.biPeriodicFib_add_two`, `LinearRecurrence.biPeriodicFib_add_two_of_even`, `LinearRecurrence.biPeriodicFib_add_two_of_odd`, `LinearRecurrence.biPeriodicFib_two`, `LinearRecurrence.biPeriodicFib_three`, `LinearRecurrence.biPeriodicFib_four`: recurrence and small-index evaluations.
- `LinearRecurrence.biPeriodicFib_map`, `LinearRecurrence.biPeriodicFib_eq_horadam_self`, `LinearRecurrence.biPeriodicFib_one_one_one_eq_fib`: functoriality and constant-step specializations.
- `LinearRecurrence.biPeriodicFib_nonneg`, `LinearRecurrence.biPeriodicFib_pos`: nonnegativity and strict positivity over ordered semirings.
- `LinearRecurrence.pow_div_two_mul_biPeriodicFib_eq_horadam`, `LinearRecurrence.pow_mod_two_mul_pow_div_two_mul_biPeriodicFib_eq_horadam`: division-free Horadam intertwining identities.
- `LinearRecurrence.biPeriodicFib_eq_binet_of_ne_zero`, `LinearRecurrence.biPeriodicFib_eq_binet`, `LinearRecurrence.biPeriodicFib_sample_four`: real hyperbolic Binet formulas and explicit rational evaluation.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Edson & Yayenie 2009](https://doi.org/10.1515/integ.2009.051), *A New Generalization of Fibonacci Sequence & Extended Binet's Formula*; [Tan & Leung 2020](https://doi.org/10.1186/s13662-020-2507-4), *Some basic properties of the generalized bi-periodic Fibonacci and Lucas sequences*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*


### Spectral Binet Operators and Recurrence Derivatives

`PaperLib.Algebra.LinearRecurrence.BinetOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/BinetOperator.lean) · 101 public theorems · 17 definitions · 1,279 lines

This module develops the distinct-root Binet representation of linear recurrence sequences and the associated spectral Binet operators, recurrence derivatives, product rules, Leibniz defects, quotient rules, and Ward-regime local nilpotence on polynomial, Laurent-polynomial, and rational function algebras.

**Main declarations**

- `LinearRecurrence.binetSeq`, `LinearRecurrence.vandermonde_transpose_mulVec_binetCoeff`, `LinearRecurrence.isUnit_det_vandermonde_transpose_iff_forall_lt`, `LinearRecurrence.isUnit_det_vandermonde_transpose_iff`, `LinearRecurrence.binetCoeff_eq_inv_vandermonde_transpose_mulVec`, `LinearRecurrence.existsUnique_binetCoeff_of_charPoly_eq_prod`, `LinearRecurrence.isSolution_iff_exists_binetSeq`, `LinearRecurrence.charPoly_eval_zero_eq_neg_coeffs_zero`: distinct-root Binet representation and Vandermonde recovery of Binet coefficients.
- `LinearRecurrence.polyDilation`, `LinearRecurrence.toLaurent_polyDilation`, `LinearRecurrence.ratFuncDilation`: dilation endomorphisms on polynomials and rational functions.
- `LinearRecurrence.spectralBinetOp`, `LinearRecurrence.spectralRecurrenceDeriv`, `LinearRecurrence.spectralIncrement`, `LinearRecurrence.residualChannels`, `LinearRecurrence.leibnizDefect`, `LinearRecurrence.spectralBilinForm`, `LinearRecurrence.spectralRecurrenceDeriv_mul`, `LinearRecurrence.leibnizDefect_eq`, `LinearRecurrence.leibnizDefect_eq_zero_iff`, `LinearRecurrence.two_term_leibniz_iff`, `LinearRecurrence.leibnizDefect_eq_mul_spectralBilinForm`, `LinearRecurrence.spectralRecurrenceDeriv_mul_eq_of_mul_eq`, `LinearRecurrence.spectralRecurrenceDeriv_of_mul_eq`, `LinearRecurrence.spectralRecurrenceDeriv_of_mul_eq_of_leibnizDefect_eq_zero`, `LinearRecurrence.spectralRecurrenceDeriv_div`, `LinearRecurrence.spectralRecurrenceDeriv_div_of_leibnizDefect_eq_zero`: abstract spectral operator calculus, product rule, zero-defect criterion, and quotient rule.
- `LinearRecurrence.polyBinetOp`, `LinearRecurrence.polyRecurrenceDeriv`, `LinearRecurrence.laurentBinetOp`, `LinearRecurrence.laurentRecurrenceDeriv`, `LinearRecurrence.laurentRecurrenceDeriv_pow_T_nat`, `LinearRecurrence.ward_tfae`, `LinearRecurrence.wardPolyDeriv`, `LinearRecurrence.exists_wardPolyDeriv_pow_eq_zero`, `LinearRecurrence.ratFuncBinetOp`, `LinearRecurrence.ratFuncRecurrenceDeriv`, `LinearRecurrence.binetSeq_add`: polynomial, Laurent, and rational instantiations, iteration, Ward local nilpotence, and monomial addition identity.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Gould 1969](https://doi.org/10.1080/00150517.1969.12431177), *The Bracket Function and Fontené-Ward Generalized Binomial Coefficients With Application to Fibonomial Coefficients*


### Binomial Convolution of Linear Recurrence Sequences

`PaperLib.Algebra.LinearRecurrence.BinomialConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/BinomialConvolution.lean) · 20 public theorems · 1 definitions · 554 lines

This module defines the binomial (Hurwitz) convolution `(u ⋆_bin v) n = ∑ k ∈ Finset.range (n + 1), (Nat.choose n k : R) * u k * v (n - k)` of two sequences `u v : ℕ → R` over an arbitrary commutative semiring `R`, develops its algebraic and Binet-sum properties, and proves quantitative closure of linear recurrence solutions and C-finite sequences under binomial convolution over any commutative ring `R`.

**Main declarations**

- `LinearRecurrence.binomialConv`, `LinearRecurrence.binomialConv_def`, `LinearRecurrence.binomialConv_apply`: binomial convolution of two sequences `u, v : ℕ → R`.
- `LinearRecurrence.binomialConv_zero`, `LinearRecurrence.binomialConv_comm`, `LinearRecurrence.binomialConv_add`, `LinearRecurrence.add_binomialConv`, `LinearRecurrence.smul_binomialConv`, `LinearRecurrence.binomialConv_smul`, `LinearRecurrence.binomialConv_zero_left`, `LinearRecurrence.binomialConv_zero_right`, `LinearRecurrence.binomialConv_one_left`, `LinearRecurrence.binomialConv_one_right`: algebraic properties of binomial convolution over a commutative semiring.
- `LinearRecurrence.binomialConv_geom`, `LinearRecurrence.binomialConv_binetSeq`: binomial convolution of geometric sequences and Binet exponential sums.
- `LinearRecurrence.shift_binomialConv`: Pascal shift-derivation rule for `binomialConv`.
- `LinearRecurrence.exists_isSolution_binomialConv`, `LinearRecurrence.IsCFinite.binomialConv`, `LinearRecurrence.exists_isSolution_binomialConv_self`: quantitative C-finite closure under joint binomial convolution (order `≤ E₁.order * E₂.order`) and binomial self-convolution (order `≤ E.order * (E.order + 1) / 2`) over any commutative ring.
- `LinearRecurrence.exists_isCFinite_binomialConv_int`, `LinearRecurrence.exists_not_isCFinite_binomialConv_int`: positive and negative witnesses on `ℤ`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Kauers & Zimmermann 2008](https://doi.org/10.1016/j.jsc.2008.03.002), *Computing the algebraic relations of C-finite sequences and multisequences*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Bousquet-Mélou & Petkovšek 2000](https://doi.org/10.1016/s0012-365x(00)00147-3), *Linear recurrences with constant coefficients: the multivariate case*


### Casoratian Determinants for Two-Sided Linear Difference Equations

`PaperLib.Algebra.LinearRecurrence.Casoratian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Casoratian.lean) · 24 public theorems · 2 definitions · 487 lines

This module develops classical Casoratian determinants for a `d`-tuple of sequences `F : Fin d → (ℤ → K)` associated to two-sided linear difference equations of order `d` over `ℤ`:

- `LinearDifference.casoratianMatrix d F m` is the `d × d` window matrix `(F j (m + i))_{0 ≤ i, j < d}`;
- `LinearDifference.casoratian d F m` is its determinant `(casoratianMatrix d F m).det`.

**Main definitions**

- `LinearDifference.casoratianMatrix`: the `d × d` Casoratian window matrix of `F` at base index `m : ℤ`.
- `LinearDifference.casoratian`: the Casoratian determinant `(casoratianMatrix d F m).det`.

**Main results**

- `LinearDifference.casoratian_zero`, `LinearDifference.casoratian_one`, `LinearDifference.casoratian_two`: low-order determinant formulas at `d = 0, 1, 2`.
- `LinearDifference.casoratianMatrix_mul_matrix`, `LinearDifference.casoratian_mul_matrix`: matrix multiplication and determinant scaling under right matrix action on `F`.
- `LinearDifference.isHomSol_det_of_initRows_const`, `LinearDifference.not_isHomSol_det_zero`: last-row cofactor homogeneity for `1 ≤ d` and `d = 0` sharpness.
- `LinearDifference.mul_casoratian_add_one`, `LinearDifference.casoratian_add_one`: Abel's Casoratian identity over a commutative ring and explicit recurrence over a field.
- `LinearDifference.casoratianMatrix_canonBasis_zero`, `LinearDifference.casoratian_canonBasis_zero`: canonical-basis normalization `W(B; 0) = 1` and `C(B; 0) = 1`.
- `LinearDifference.casoratian_ne_zero_iff_linearIndependent_window`, `LinearDifference.casoratian_ne_zero_iff_linearIndependent`, `LinearDifference.casoratian_eq_zero_of_not_linearIndependent`: nonvanishing criteria over integral domains and fields.
- `LinearDifference.exists_basis_change_matrix`, `LinearDifference.casoratian_div_invariant`: invertible basis-change matrix existence and two-node Casoratian ratio invariance.
- `LinearDifference.casoratian_canonBasis_fibonacci`, `LinearDifference.casoratian_canonBasis_fibonacci_rat_ne_zero`, `LinearDifference.casoratian_canonBasis_quadVarCoeffs_one`, `LinearDifference.casoratian_canonBasis_quadVarCoeffs_ne_zero`, `LinearDifference.dependent_fibonacci_casoratian_zero`: Fibonacci `(-1) ^ m`, variable-coefficient, and linearly dependent zero-Casoratian witnesses.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Agarwal & Wong 1997](https://doi.org/10.1007/978-94-015-8899-7), *Advanced Topics in Difference Equations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [van Hoeij 1999](https://doi.org/10.1016/s0022-4049(99)00008-0), *Finite singularities and hypergeometric solutions of linear recurrence equations*


### Chebyshev Multi-Sections, the Lucas Triangle, and Horadam Multi-Sections

`PaperLib.Algebra.LinearRecurrence.ChebyshevSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/ChebyshevSection.lean) · 71 public theorems · 6 definitions · 1,345 lines

This module develops the Lucas--Chebyshev triangle (`Polynomial.lucasTriangle`, OEIS A034807), Elkins's binomial and factorial closed forms, Jovovic's row-polynomial ordinary generating function, multi-section and alternative bisection identities for the rescaled Chebyshev polynomials `Polynomial.Chebyshev.S` and `Polynomial.Chebyshev.C` (including unit sign-twist invariance and the complex branch-cut sign twist), and the general multi-section, generating-function, and bisection identities for Horadam sequences `LinearRecurrence.horadam`.

**Main declarations**

- `Polynomial.lucasTriangle`, `Polynomial.lucasTriangle_col_zero`, `Polynomial.lucasTriangle_eq_zero_of_lt`, `Polynomial.lucasTriangle_eq_choose_add`, `Polynomial.lucasTriangle_mul_factorial_eq`, `Polynomial.lucasTriangle_cast_eq_div`: the Lucas triangle, column-zero and support bounds, and Elkins's binomial and factorial closed forms.
- `Polynomial.lucasTrianglePoly`, `Polynomial.lucasTrianglePoly_add_two`, `Polynomial.ogf_lucasTrianglePoly`: row polynomials of the Lucas triangle and Jovovic's rational generating function.
- `Polynomial.Chebyshev.C_eq_S_sub_S_sub_two`, `Polynomial.Chebyshev.S_two_mul_sub_one`, `Polynomial.Chebyshev.S_two_mul_sub_two`, `Polynomial.Chebyshev.S_two_mul`, `Polynomial.Chebyshev.S_two_mul_eq_add_one`: difference relation and alternative bisections for rescaled Chebyshev polynomials.
- `Polynomial.Chebyshev.S_mul_add`, `Polynomial.Chebyshev.S_mul`, `Polynomial.Chebyshev.S_eval_units_mul`, `Polynomial.Chebyshev.S_mul_add_units`, `Polynomial.Chebyshev.S_mul_units`, `Polynomial.Chebyshev.signTwistUnit`, `Polynomial.Chebyshev.complexSignTwist`, `Polynomial.Chebyshev.S_mul_add_complex`, `Polynomial.Chebyshev.S_mul_complex`: multi-section formulas for `S` and unit sign-twist invariance.
- `Polynomial.Chebyshev.one_sub_C_mul_X_pow_add_X_pow_two_mul`, `Polynomial.Chebyshev.chebyshevSSeries`, `Polynomial.Chebyshev.one_sub_add_X_sq_mul_chebyshevSSeries`, `Polynomial.Chebyshev.chebyshevSSeries_multisection_eq`: polynomial factorization and formal power series `m`-section identities for `S`.
- `LinearRecurrence.horadamSum`, `LinearRecurrence.horadamSum_eq_pow_mul_eval`, `LinearRecurrence.horadamSum_eq_horadam`, `LinearRecurrence.horadamSum_succ_eq_horadam`, `LinearRecurrence.horadamSum_eq_lucasUZ`, `LinearRecurrence.pow_mul_chebyshevC_eq_horadamSum`, `LinearRecurrence.pow_mul_chebyshevC_div_eq_horadamSum`: the Horadam multi-section trace polynomial and its Horadam, two-sided Lucas, and Chebyshev representations.
- `LinearRecurrence.horadam_mul_add`, `LinearRecurrence.horadam_zero_one_mul_add`, `LinearRecurrence.horadam_zero_one_mul_add_lucasUZ`, `LinearRecurrence.horadam_zero_one_mul`, `LinearRecurrence.ogf_horadam_zero_one`, `LinearRecurrence.ogf_horadam`, `LinearRecurrence.ogf_horadam_multisection`, `LinearRecurrence.ogf_horadam_zero_one_multisection`: Horadam multi-section recurrences and rational generating functions.
- `LinearRecurrence.horadam_zero_one_two_mul_add_one`, `LinearRecurrence.horadam_zero_one_two_mul`, `LinearRecurrence.horadam_two_mul_add_one`, `LinearRecurrence.horadam_two_mul`: alternative Horadam bisection identities.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Falcón & Plaza 2006](https://doi.org/10.1016/j.chaos.2006.10.022), *The k-Fibonacci sequence and the Pascal 2-triangle*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*


### Algebraic Closure Properties of C-Finite Sequences

`PaperLib.Algebra.LinearRecurrence.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Closure.lean) · 33 public theorems · 1 definitions · 628 lines

This module establishes the shift-module criteria and quantitative algebraic closure properties of solutions of homogeneous linear recurrences and C-finite sequences over an arbitrary commutative ring `R`.

**Main declarations**

- `LinearRecurrence.isCFinite_iff_exists_monic_aeval_eq_zero`, `LinearRecurrence.isCFinite_iff_exists_isUnit_coeff_zero_mul_mk_eq`: operator and rational generating-function characterizations of `LinearRecurrence.IsCFinite`.
- `LinearRecurrence.exists_isSolution_of_mem_span_of_shift_mem`: quantitative Cayley–Hamilton construction of a common linear recurrence of order at most `m` on an `m`-generated shift-invariant submodule of `ℕ → R`.
- `LinearRecurrence.isCFinite_iff_exists_fg_shift_mem`, `LinearRecurrence.isCFinite_iff_fg_span_shift`: shift-invariant finitely generated submodule criterion over arbitrary and Noetherian commutative rings.
- `LinearRecurrence.isSolution_ofMonic_mul_smul_add_smul`, `LinearRecurrence.isSolution_ofMonic_mul_add`, `LinearRecurrence.exists_isSolution_mul`: quantitative closure under linear combinations and Hadamard products.
- `LinearRecurrence.isSolution_ofMonic_mul_cauchy`, `LinearRecurrence.isSolution_partialSum`, `LinearRecurrence.isSolution_periodic_iff`, `LinearRecurrence.eq_iff_forall_lt_add_order`: Cauchy convolution, partial sums, periodicity, and finite-horizon equality for recurrence solutions.
- `LinearRecurrence.cFiniteSubalgebra`, `LinearRecurrence.mem_cFiniteSubalgebra_iff`: the `R`-subalgebra of C-finite sequences inside `ℕ → R`, alongside `IsCFinite` closure lemmas.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Kauers & Zimmermann 2008](https://doi.org/10.1016/j.jsc.2008.03.002), *Computing the algebraic relations of C-finite sequences and multisequences*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Bousquet-Mélou & Petkovšek 2000](https://doi.org/10.1016/s0012-365x(00)00147-3), *Linear recurrences with constant coefficients: the multivariate case*


### Companion Endomorphism and Companion Matrix of a Linear Recurrence

`PaperLib.Algebra.LinearRecurrence.Companion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Companion.lean) · 21 public theorems · 1 definitions · 355 lines

This module studies the state-transition endomorphism `LinearRecurrence.tupleSucc` on `Fin E.order → R` and its standard-basis matrix representation `LinearRecurrence.companionMatrix`.

**Main declarations**

- `LinearRecurrence.tupleSucc_apply_of_lt`, `LinearRecurrence.tupleSucc_apply_of_not_lt`: coordinate simp API for `LinearRecurrence.tupleSucc`.
- `LinearRecurrence.tupleSucc_toInit`: `tupleSucc` intertwines `toInit` with shifting a solution by one step.
- `LinearRecurrence.IsSolution.tupleSucc_pow_apply`, `LinearRecurrence.mkSol_eq_tupleSucc_pow`: iteration of `tupleSucc` computes shifted windows of solutions and arbitrary terms of `mkSol`.
- `LinearRecurrence.companionMatrix`, `LinearRecurrence.toLin'_companionMatrix`, `LinearRecurrence.mulVec_companionMatrix`: the companion matrix of a linear recurrence.
- `LinearRecurrence.charpoly_tupleSucc`, `LinearRecurrence.charpoly_companionMatrix`: equality of the endomorphism and matrix characteristic polynomials with `E.charPoly`.
- `LinearRecurrence.det_tupleSucc`, `LinearRecurrence.det_companionMatrix`: determinant formulas in terms of `E.charPoly.coeff 0`.
- `LinearRecurrence.trace_tupleSucc`, `LinearRecurrence.trace_companionMatrix`: trace formulas for positive-order recurrences in terms of the top recurrence coefficient.
- `LinearRecurrence.isUnit_companionMatrix_iff`, `LinearRecurrence.isUnit_tupleSucc_iff`, `LinearRecurrence.bijective_tupleSucc_iff`: invertibility and bijectivity criteria in terms of `IsUnit (E.charPoly.coeff 0)`.
- `LinearRecurrence.exists_bijective_tupleSucc_int`, `LinearRecurrence.exists_not_bijective_tupleSucc_int`: concrete witnesses on `ℤ`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*


### Arithmetic Subsequences and Reduction to Nondegenerate Recurrences

`PaperLib.Algebra.LinearRecurrence.Decimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Decimation.lean) · 15 public theorems · 1 definitions · 494 lines

This module constructs the $k$-fold decimated recurrence $E^{(k)}$ associated to a linear recurrence $E$ over a commutative ring and proves the Lech–Mahler–Evertse reduction of arbitrary linear recurrences over fields to nondegenerate recurrences along arithmetic progressions.

**Main declarations**

- `LinearRecurrence.decimate`: the $k$-fold decimated linear recurrence of order `E.order` with characteristic polynomial `(E.tupleSucc ^ k).charpoly`.
- `LinearRecurrence.decimate_order`, `LinearRecurrence.decimate_coeffs`, `LinearRecurrence.charPoly_decimate`, `LinearRecurrence.decimate_one`: structural and characteristic-polynomial simp lemmas for `LinearRecurrence.decimate`.
- `LinearRecurrence.IsSolution.decimate`, `LinearRecurrence.decimate_mem_solSpace`, `LinearRecurrence.IsCFinite.decimate`: closure of recurrence solutions and C-finite sequences under arithmetic progressions $n \mapsto u(k n + r)$.
- `LinearRecurrence.map_charPoly_decimate_eq_prod`, `LinearRecurrence.rootSet_charPoly_decimate`: factorization and root set of `(E.decimate k).charPoly` over `AlgebraicClosure K`.
- `LinearRecurrence.IsNondegenerate.decimate`: decimation by a positive step $k > 0$ preserves nondegeneracy.
- `LinearRecurrence.exists_pos_decimate_isNondegenerate`, `LinearRecurrence.exists_pos_shift_decimate_isNondegenerate`: Lech–Mahler–Evertse reduction to nondegenerate recurrences along arithmetic progressions.
- `LinearRecurrence.exists_not_isNondegenerate_and_decimate_isNondegenerate_rat`, `LinearRecurrence.exists_not_decimate_isNondegenerate_rat`: concrete witnesses over `ℚ`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Lech 1953](https://doi.org/10.1007/bf02590997), *A note on recurring series*; [Hansel 1986](https://doi.org/10.1016/0304-3975(86)90168-4), *Une démonstration simple du théorème de Skolem-Mahler-Lech*; [Bell 2006](https://doi.org/10.1112/s002461070602268x), *A generalised Skolem–Mahler–Lech theorem for affine varieties*


### Unique Simple Dominant Roots and Asymptotics of Linear Recurrences

`PaperLib.Algebra.LinearRecurrence.DominantRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/DominantRoot.lean) · 51 public theorems · 6 definitions · 1,210 lines

Flags: 2 formalization caveats

This module develops the theory of unique simple dominant roots for polynomials over `ℂ` and `ℚ` and establishes generalized Binet asymptotics, nonvanishing of the dominant coefficient, uniform ratio estimates, and sign stability for C-finite rational sequences.

**Main declarations**

- `Polynomial.IsUniqueSimpleDominantRoot`, `Polynomial.subdominantNorm`: predicate for a complex polynomial having a unique simple root of strictly largest modulus, together with the maximum modulus among all remaining complex roots.
- `Polynomial.im_eq_zero_of_isUniqueSimpleDominantRoot_map`, `Polynomial.HasUniqueSimpleDominantRealRoot`, `Polynomial.exists_int_eq_of_hasUniqueSimpleDominantRealRoot_pow_eq_int`: realness of the unique dominant root of a rational polynomial, the real dominant-root predicate, and integrality of a unique simple dominant real root whose positive integer power is an integer.
- `LinearRecurrence.HasUniqueSimpleDominantRoot`, `LinearRecurrence.subdominantRootNorm`, `LinearRecurrence.dominantCoeff`: dominant-root predicate, subdominant root norm, and leading asymptotic coefficient for C-finite sequences `u : ℕ → ℚ`.
- `LinearRecurrence.dominantCoeff_ne_zero`, `LinearRecurrence.tendsto_div_pow_dominantCoeff`, `LinearRecurrence.exists_pos_abs_sub_dominantCoeff_mul_pow_le`: generalized Binet asymptotic expansion and nonvanishing of `dominantCoeff u α` via minimality of `minCharPoly u`.
- `LinearRecurrence.exists_ratio_sub_one_le`, `LinearRecurrence.exists_sign_eq_dominantCoeff_mul_pow`, `LinearRecurrence.exists_abs_ratio_bounds`: uniform ratio estimates, eventual sign stability, and multiplicative comparison bounds `|(u (m + k) : ℝ)| ≈ |α| ^ k * |(u m : ℝ)|`.
- `LinearRecurrence.minCharPoly_pow`, `LinearRecurrence.hasUniqueSimpleDominantRoot_pow`, `LinearRecurrence.dominantCoeff_pow`, `LinearRecurrence.minCharPoly_pow_add_const`, `LinearRecurrence.hasUniqueSimpleDominantRoot_pow_add_const`, `LinearRecurrence.dominantCoeff_pow_add_const`, `LinearRecurrence.minCharPoly_fib`, `LinearRecurrence.hasUniqueSimpleDominantRoot_fib`, `LinearRecurrence.not_hasUniqueSimpleDominantRoot_one_add_neg_one_pow`: explicit minimal characteristic polynomials, dominant-root constructors, and positive/negative witnesses.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Wimp & Zeilberger 1985](https://doi.org/10.1016/0022-247x(85)90209-4), *Resurrecting the asymptotics of linear recurrences*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Rational Generating Functions of Linear Recurrences

`PaperLib.Algebra.LinearRecurrence.GeneratingFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/GeneratingFunction.lean) · 23 public theorems · 2 definitions · 464 lines

This module characterizes solutions of homogeneous constant-coefficient linear recurrences over an arbitrary commutative ring `R` in terms of their formal power series generating functions in `R⟦X⟧`.

**Main declarations**

- `LinearRecurrence.denomPoly`: the reciprocal characteristic polynomial `1 - ∑ i : Fin E.order, Polynomial.monomial (E.order - i) (E.coeffs i)`.
- `LinearRecurrence.denomPoly_eq_reflect`: `E.denomPoly = Polynomial.reflect E.order E.charPoly`.
- `LinearRecurrence.isUnit_coe_denomPoly`: `(E.denomPoly : R⟦X⟧)` is a unit in `R⟦X⟧`.
- `LinearRecurrence.numeratorPoly`: the degree-`< E.order` truncation of `(E.denomPoly : R⟦X⟧) * PowerSeries.mk u`.
- `LinearRecurrence.degree_numeratorPoly_lt`: `(E.numeratorPoly u).degree < E.order`.
- `LinearRecurrence.coeff_coe_denomPoly_mul_mk_add_order`: coefficient formula at index `n + E.order` for `(E.denomPoly : R⟦X⟧) * PowerSeries.mk u`.
- `LinearRecurrence.isSolution_iff_coe_denomPoly_mul_mk_eq_coe_numeratorPoly`: `u` solves `E` iff `(E.denomPoly : R⟦X⟧) * PowerSeries.mk u = (E.numeratorPoly u : R⟦X⟧)`.
- `LinearRecurrence.isSolution_iff_exists_degree_lt_coe_denomPoly_mul_mk_eq`: `u` solves `E` iff `(E.denomPoly : R⟦X⟧) * PowerSeries.mk u` is a polynomial of degree strictly less than `E.order`.
- `LinearRecurrence.eq_numeratorPoly_of_degree_lt`: uniqueness of `E.numeratorPoly u` among polynomials of degree strictly less than `E.order`.
- `LinearRecurrence.mk_eq_coe_numeratorPoly_mul_inv`: explicit rational generating function formula `PowerSeries.mk u = (E.numeratorPoly u : R⟦X⟧) * ↑(E.isUnit_coe_denomPoly.unit⁻¹)`.
- `LinearRecurrence.isSolution_of_coe_mul_mk_eq_coe`: explicit recurrence satisfied by `u` when `(Q : R⟦X⟧) * PowerSeries.mk u = (P : R⟦X⟧)` with `Q.coeff 0 = 1`, `Q.natDegree ≤ d`, and `P.degree < d`.
- `LinearRecurrence.exists_isSolution_of_coe_mul_mk_eq_coe`: existence of a linear recurrence solved by `u` from `(Q : R⟦X⟧) * PowerSeries.mk u = (P : R⟦X⟧)` with `IsUnit (Q.coeff 0)`.
- `LinearRecurrence.exists_isSolution_iff_exists_isUnit_coeff_zero_mul_mk_eq`: equivalence between satisfying a linear recurrence over `R` and having a rational generating function with unit constant denominator coefficient.
- `LinearRecurrence.exists_isSolution_iff_exists_coeff_zero_eq_one_mul_mk_eq`: normalized rationality equivalence with `Q.coeff 0 = 1`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bousquet-Mélou & Petkovšek 2000](https://doi.org/10.1016/s0012-365x(00)00147-3), *Linear recurrences with constant coefficients: the multivariate case*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Kauers & Zimmermann 2008](https://doi.org/10.1016/j.jsc.2008.03.002), *Computing the algebraic relations of C-finite sequences and multisequences*


### The Girard--Waring Formula, Dickson Polynomials, and Binomial Orthogonality

`PaperLib.Algebra.LinearRecurrence.GirardWaring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/GirardWaring.lean) · 20 public theorems · 1 definitions · 537 lines

This module develops the Girard--Waring integer coefficients `PaperLib.Nat.waringCoeff`, the division-free Girard--Waring power-sum formula for Lucas sequences `LinearRecurrence.lucasV`, symmetric powers `x ^ k + y ^ k`, odd-degree differences `x ^ (2 * m + 1) - y ^ (2 * m + 1)`, and Dickson polynomials `Polynomial.dickson 1 a k` over arbitrary commutative rings, their characteristic-zero field division forms, and the binomial orthogonality identity over arbitrary rings.

**Main definitions**

- `PaperLib.Nat.waringCoeff`: the Girard--Waring integer coefficients `w(k, i)`.

**Main results**

- `PaperLib.Nat.waringCoeff_def`, `PaperLib.Nat.waringCoeff_zero_right`, `PaperLib.Nat.waringCoeff_eq_zero_of_lt`, `PaperLib.Nat.waringCoeff_succ_right_of_le`, `PaperLib.Nat.waringCoeff_one_right_of_le`, `PaperLib.Nat.waringCoeff_two_mul_of_pos`, `PaperLib.Nat.waringCoeff_add_two_succ`: boundary values and Pascal recurrence for `w(k, i)`.
- `PaperLib.Nat.sub_mul_waringCoeff_eq`, `PaperLib.Nat.waringCoeff_cast_eq_div`, `PaperLib.Nat.mul_waringCoeff_two_mul_add_one_sub`, `PaperLib.Nat.waringCoeff_two_mul_add_one_sub_cast_eq_div`: integer divisibility identities and characteristic-zero rational expressions for `PaperLib.Nat.waringCoeff`.
- `PaperLib.LinearRecurrence.lucasV_eq_sum_waringCoeff`: Girard--Waring formula for `lucasV p q k` (`1 ≤ k`) over any commutative ring `R`.
- `PaperLib.pow_add_pow_eq_sum_waringCoeff`, `PaperLib.pow_add_pow_eq_sum_div`: Girard--Waring power-sum formulas for `x ^ k + y ^ k` (`1 ≤ k`) over commutative rings and characteristic-zero fields.
- `PaperLib.pow_sub_pow_odd_eq_sum_waringCoeff`, `PaperLib.pow_sub_pow_odd_eq_sum_div`: odd-difference Girard--Waring formulas for `x ^ (2 * m + 1) - y ^ (2 * m + 1)` over commutative rings and characteristic-zero fields.
- `PaperLib.Polynomial.dickson_one_eq_lucasV`, `PaperLib.Polynomial.dickson_one_eq_sum_waringCoeff`: identification of Dickson polynomials of the first kind `Polynomial.dickson 1 a k` with `lucasV X (C a) k` and their explicit Girard--Waring polynomial expansion.
- `PaperLib.Finset.sum_Icc_neg_one_pow_mul_choose_mul_choose`, `PaperLib.Finset.sum_Icc_neg_one_pow_mul_choose_mul_choose_of_lt`: binomial orthogonality identity over any ring `R`.

**Literature-linked results**

- *theorem, exact match* — Proves the Girard–Waring two-variable power-sum and Lucas-sequence identities. (17 declarations; Gould 1999; Macdonald 1995)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.LinearRecurrence.GirardWaring` covering Girard–Waring integer coefficients, division-free power-sum formulas for Lucas sequences and symmetric powers, Dickson polynomials of the first kind, and alternating binomial orthogonality. (3 declarations; Gould 1999; Dobbertin, Felke, Helleseth & Rosendahl 2006; Charpin & Gong 2008; Macdonald 1995)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Gould 1999](https://doi.org/10.1080/00150517.1999.12428871), *The Girard-Waring Power Sum Formulas for Symmetric Functions, and Fibonacci Sequences*; [Dobbertin, Felke, Helleseth & Rosendahl 2006](https://doi.org/10.1109/tit.2005.862094), *Niho type cross-correlation functions via Dickson polynomials and Kloosterman sums*; [Charpin & Gong 2008](https://doi.org/10.1109/tit.2008.928273), *Hyperbent Functions, Kloosterman Sums, and Dickson Polynomials*


### Gosper's Indefinite Hypergeometric Summation Algorithm

`PaperLib.Algebra.LinearRecurrence.GosperSummation.Algorithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/GosperSummation/Algorithm.lean) · 15 public theorems · 2 definitions · 744 lines

This module completes the theory of Gosper's indefinite hypergeometric summation algorithm over fields, establishing Gosper's Polynomiality Theorem, the bidirectional Decision Theorem reducing existence of hypergeometric antidifferences to polynomial solutions of the Gosper equation, and explicit positive, negative, and characteristic-sharpness witnesses.

**Main definitions**

- `PaperLib.RatFunc.IsGosperEquationSolution`: rational-function solution predicate for the Gosper difference equation `q(X + 1) * f(X) - r(X) * f(X - 1) = p(X)`.
- `PaperLib.Polynomial.IsGosperPolySolution`: polynomial solution predicate for the Gosper difference equation.

**Main results**

- `PaperLib.RatFunc.isPolynomial_of_gosperEquation`: Gosper's Polynomiality Theorem over characteristic-zero fields.
- `PaperLib.Seq.antidifference_eq_of_gosperPoly`, `PaperLib.Seq.exists_hypergeometric_antidifference_of_gosperPoly`: sufficiency of polynomial Gosper solutions and explicit antidifference formula.
- `PaperLib.Seq.exists_gosperPoly_of_hypergeometric_antidifference`, `PaperLib.Seq.exists_gosperPoly_of_isHypergeometric`: necessity of polynomial Gosper solutions.
- `PaperLib.Seq.exists_hypergeometric_antidifference_iff_exists_gosperPoly`: bidirectional Gosper Decision Theorem.
- `PaperLib.Seq.not_exists_hypergeometric_antidifference_inv_nat`, `PaperLib.RatFunc.not_isPolynomial_gosperEquation_zmod_two`: harmonic obstruction and positive- characteristic sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves Gosper's Polynomiality Theorem and Decision Theorem for indefinite hypergeometric summation. (7 declarations; Gosper 1978; Kauers & Paule 2011)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.LinearRecurrence.GosperSummation.Algorithm` covering Gosper's indefinite hypergeometric summation algorithm over fields, Gosper's Polynomiality Theorem, and the bidirectional Gosper Decision Theorem. (8 declarations; Gosper 1978; Paule 1995; Kauers & Paule 2011; von zur Gathen & Gerhard 2013)

**Sources**: [Kauers & Paule 2011](https://doi.org/10.1007/978-3-7091-0445-3), *The Concrete Tetrahedron*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Gosper 1978](https://doi.org/10.1073/pnas.75.1.40), *Decision procedure for indefinite hypergeometric summation*; [Paule 1995](https://doi.org/10.1006/jsco.1995.1049), *Greatest Factorial Factorization and Symbolic Summation*


### Existence and Construction of the Gosper Decomposition

`PaperLib.Algebra.LinearRecurrence.GosperSummation.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/GosperSummation/Decomposition.lean) · 35 public theorems · 2 definitions · 590 lines

This module defines the Gosper decomposition predicate on polynomial pairs and rational functions over a field `K` and proves that every rational function admits a Gosper decomposition (including monic normalizations and nonzero-numerator guarantees), together with concrete decomposition witnesses.

**Main definitions**

- `PaperLib.Polynomial.IsGosperDecomposition`: Gosper decomposition predicate for polynomial ratios `a / b`.
- `PaperLib.RatFunc.IsGosperDecomposition`: Gosper decomposition predicate for rational functions `z : K(X)`.

**Main results**

- `PaperLib.Polynomial.exists_gosperDecomposition`, `PaperLib.Polynomial.exists_gosperDecomposition_of_ne_zero`: existence of Gosper decompositions for polynomial ratios over an arbitrary field.
- `PaperLib.RatFunc.exists_gosperDecomposition`, `PaperLib.RatFunc.exists_gosperDecomposition_of_ne_zero`, `PaperLib.RatFunc.exists_gosperDecomposition_monic`: existence and monic normalization of Gosper decompositions for rational functions.
- `PaperLib.RatFunc.IsGosperDecomposition.mul_eq`, `PaperLib.RatFunc.IsGosperDecomposition.ne_zero_iff_q_ne_zero`, `PaperLib.RatFunc.IsGosperDecomposition.monic`: algebraic API for Gosper decompositions.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.LinearRecurrence.GosperSummation.Decomposition` covering existence, monic normalization, and algorithmic construction of the Gosper shift-coprime rational decomposition (p * q) / (p(X - 1) * r). (35 declarations; Gosper 1978; Paule 1995; Kauers & Paule 2011; von zur Gathen & Gerhard 2013)

**Sources**: [Kauers & Paule 2011](https://doi.org/10.1007/978-3-7091-0445-3), *The Concrete Tetrahedron*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Gosper 1978](https://doi.org/10.1073/pnas.75.1.40), *Decision procedure for indefinite hypergeometric summation*; [Paule 1995](https://doi.org/10.1006/jsco.1995.1049), *Greatest Factorial Factorization and Symbolic Summation*


### Translation Bridges, Shift-Coprime Polynomials, and Hypergeometric Sequences

`PaperLib.Algebra.LinearRecurrence.GosperSummation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/GosperSummation/Defs.lean) · 66 public theorems · 4 definitions · 964 lines

This module provides foundational algebraic definitions and structural lemmas for Gosper's indefinite hypergeometric summation algorithm over fields:

1. **Rational function translation bridges** (`PaperLib.RatFunc`): action of `RatFunc.translationAut` on embedded polynomials (`PaperLib.RatFunc.translationAut_algebraMap`), group-theoretic laws (`PaperLib.RatFunc.translationAut_zero`, `PaperLib.RatFunc.translationAut_trans`, `PaperLib.RatFunc.translationAut_mul`, `PaperLib.RatFunc.translationAut_symm`), and eventual natural-number evaluation rigidity over characteristic-zero fields (`PaperLib.RatFunc.eq_zero_of_eventually_nat_eval_eq_zero`, `PaperLib.RatFunc.eq_of_eventually_nat_eval_eq`).
2. **Polynomial shift invariance and shift coprimality over characteristic zero** (`PaperLib.Polynomial`): degree-zero rigidity of shift-invariant polynomials (`PaperLib.Polynomial.comp_X_add_C_eq_self_natDegree_eq_zero`), shift non-divisibility and coprimality of irreducible polynomials (`PaperLib.Polynomial.not_dvd_comp_X_add_C_of_irreducible`, `PaperLib.Polynomial.isCoprime_comp_X_add_C_of_irreducible`, `PaperLib.Polynomial.isCoprime_comp_X_add_C_shifts`), and existence of maximal natural forward and backward shift divisors (`PaperLib.Polynomial.exists_max_nat_shift_dvd`, `PaperLib.Polynomial.exists_max_nat_sub_shift_dvd`).
3. **Shift-coprime polynomial pairs** (`PaperLib.Polynomial`): the predicate `PaperLib.Polynomial.IsShiftCoprime`, its unfolding API, unit/zero characterizations, multiplicative and divisibility closure, and the canonical characteristic-zero example `(X - 1, X)` alongside a negative witness `(X + 1, X)`.
4. **Hypergeometric sequences** (`PaperLib.Seq`): rational-ratio certificates `PaperLib.Seq.HasRationalRatioFrom`, the eventual-ratio predicates `PaperLib.Seq.IsHypergeometricFrom` and `PaperLib.Seq.IsHypergeometric`, uniqueness of the rational ratio in characteristic zero, and closure under scaling, products, reciprocals, quotients, shifts, eventual agreement, and backward differences `t n - t (n - 1)`.

**Main definitions**

- `PaperLib.Polynomial.IsShiftCoprime`: shift-coprimality of a polynomial pair `(q, r)`.
- `PaperLib.Seq.HasRationalRatioFrom`: eventual rational-ratio certificate for a sequence `t`.
- `PaperLib.Seq.IsHypergeometricFrom`, `PaperLib.Seq.IsHypergeometric`: hypergeometric sequences from an index `k₀` or eventually.

**Main results**

- `PaperLib.RatFunc.translationAut_algebraMap`, `PaperLib.RatFunc.translationAut_zero`, `PaperLib.RatFunc.translationAut_trans`, `PaperLib.RatFunc.translationAut_mul`, `PaperLib.RatFunc.translationAut_symm`, `PaperLib.RatFunc.eq_zero_of_eventually_nat_eval_eq_zero`, `PaperLib.RatFunc.eq_of_eventually_nat_eval_eq`: translation automorphism laws and eventual evaluation rigidity.
- `PaperLib.Polynomial.comp_X_add_C_eq_self_natDegree_eq_zero`, `PaperLib.Polynomial.not_dvd_comp_X_add_C_of_irreducible`, `PaperLib.Polynomial.isCoprime_comp_X_add_C_of_irreducible`, `PaperLib.Polynomial.isCoprime_comp_X_add_C_shifts`, `PaperLib.Polynomial.exists_max_nat_shift_dvd`, `PaperLib.Polynomial.exists_max_nat_sub_shift_dvd`: shift invariance and maximal shift divisors in characteristic zero.
- `PaperLib.Polynomial.isShiftCoprime_iff`, `PaperLib.Polynomial.isShiftCoprime_iff_isCoprime_sub`, `PaperLib.Polynomial.IsShiftCoprime.mul_left`, `PaperLib.Polynomial.IsShiftCoprime.mul_right`, `PaperLib.Polynomial.IsShiftCoprime.of_dvd_left`, `PaperLib.Polynomial.IsShiftCoprime.of_dvd_right`: structural API for shift-coprime pairs.
- `PaperLib.Seq.HasRationalRatioFrom.unique`, `PaperLib.Seq.HasRationalRatioFrom.diff_sub_prev`, `PaperLib.Seq.IsHypergeometric.mul`, `PaperLib.Seq.IsHypergeometric.div`, `PaperLib.Seq.IsHypergeometric.diff_sub_prev_of_not_eventually_eq`: uniqueness and closure of hypergeometric sequences.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.LinearRecurrence.GosperSummation.Defs` covering rational-function shift automorphisms, dispersion and shift-coprime polynomials, and hypergeometric sequences over fields. (66 declarations; Gosper 1978; Paule 1995; Kauers & Paule 2011; von zur Gathen & Gerhard 2013)

**Sources**: [Kauers & Paule 2011](https://doi.org/10.1007/978-3-7091-0445-3), *The Concrete Tetrahedron*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Gosper 1978](https://doi.org/10.1073/pnas.75.1.40), *Decision procedure for indefinite hypergeometric summation*; [Paule 1995](https://doi.org/10.1006/jsco.1995.1049), *Greatest Factorial Factorization and Symbolic Summation*


### Horadam Sequences and Qualitative Classification of Real Second-Order Recurrences

`PaperLib.Algebra.LinearRecurrence.Horadam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Horadam.lean) · 52 public theorems · 5 definitions · 774 lines

Flags: 3 formalization caveats

This file develops the algebraic and analytic theory of Horadam sequences `W (n + 2) = s * W (n + 1) + t * W n` with arbitrary initial conditions `W 0 = a`, `W 1 = b`, building on `PaperLib.Algebra.LinearRecurrence.Lucas` via the identification with `LinearRecurrence.orderTwo s (-t)`.

**Main declarations**

- `LinearRecurrence.horadam`, `LinearRecurrence.isSolution_orderTwo_horadam`, `LinearRecurrence.horadam_eq_of_isSolution`, `LinearRecurrence.horadam_zero_one_eq_lucasU`, `LinearRecurrence.horadam_two_eq_lucasV`, `LinearRecurrence.horadam_succ_eq_lucasU`, `LinearRecurrence.horadam_map`: Horadam sequences and their relation to `orderTwo`, `lucasU`, and `lucasV`.
- `LinearRecurrence.sub_mul_horadam_eq`, `LinearRecurrence.sub_mul_horadam_eq'`, `LinearRecurrence.horadam_eq_div_of_ne`, `LinearRecurrence.horadam_eq_div_of_ne'`, `LinearRecurrence.horadam_zero_one_eq_pow_mul_geom_div`: distinct-root algebraic Binet formulas.
- `LinearRecurrence.horadam_parabolic_succ`, `LinearRecurrence.horadam_parabolic_zero_one_succ`, `LinearRecurrence.horadam_parabolic_zero_one_one`, `LinearRecurrence.horadam_parabolic_of_mul_eq`, `LinearRecurrence.horadam_parabolic_eq`, `LinearRecurrence.horadam_parabolic_eq_zero_iff`, `LinearRecurrence.horadam_parabolic_eq_zero_iff_eq_div`: repeated-root (parabolic) formulas and zero characterizations.
- `LinearRecurrence.horadamRootPlus`, `LinearRecurrence.horadamRootMinus`, `LinearRecurrence.horadam_real_hyperbolic`, `LinearRecurrence.horadam_real_hyperbolic_zero_one`: real hyperbolic regime (`0 < s ^ 2 + 4 * t`).
- `LinearRecurrence.horadam_real_parabolic_succ`, `LinearRecurrence.horadam_real_parabolic_zero_one_succ`, `LinearRecurrence.horadam_real_parabolic_eq`, `LinearRecurrence.tendsto_horadam_parabolic_zero_one_of_abs_lt_one`: real parabolic regime (`s ^ 2 + 4 * t = 0`).
- `LinearRecurrence.sin_mul_horadam_trig_zero_one_succ`, `LinearRecurrence.horadam_trig_zero_one_succ`, `LinearRecurrence.sin_mul_horadam_trig_succ`, `LinearRecurrence.horadam_trig_succ`, `LinearRecurrence.horadam_trig_eq_zero_iff`, `LinearRecurrence.horadam_trig_eq_zero_iff_expanded`, `LinearRecurrence.horadam_trig_eq_zero_iff_tan`, `LinearRecurrence.horadam_trig_eq_zero_iff_exists_arctan`: exact trigonometric formulas and zero criteria.
- `LinearRecurrence.horadamEllipticModulus`, `LinearRecurrence.horadamEllipticAngle`, `LinearRecurrence.horadam_real_elliptic_succ`, `LinearRecurrence.horadam_real_elliptic_zero_one_succ`, `LinearRecurrence.exists_pos_horadam_trig_zero_one_eq_zero_iff_exists_rat`, `LinearRecurrence.exists_pos_horadam_zero_one_eq_zero_iff_exists_rat`: elliptic parameter extraction and rational-angle singularity characterization.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*


### Kalman's Generalized Binet Formula for Fundamental Recurrence Sequences

`PaperLib.Algebra.LinearRecurrence.KalmanBinet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/KalmanBinet.lean) · 7 public theorems · 2 definitions · 415 lines

This module develops Kalman's (1982) generalized Binet formula for the fundamental solution sequence of a homogeneous constant-coefficient linear recurrence `E : LinearRecurrence K` over any field `K`: if `E` has positive order `k = E.order` and its characteristic polynomial `E.charPoly` splits into `k` distinct linear factors `∏ i : Fin k, (X - C (α i))`, then the unique solution `u = E.fundamentalSeq h` with initial values `u 0 = ⋯ = u (k - 2) = 0` and `u (k - 1) = 1` satisfies `u n = ∑ i : Fin k, (α i) ^ n / E.charPoly.derivative.eval (α i)` for every `n : ℕ`.

**Main declarations**

- `LinearRecurrence.fundamentalInit`: standard fundamental initial vector `Pi.single ⟨E.order - 1, _⟩ 1 : Fin E.order → R`.
- `LinearRecurrence.fundamentalSeq`: unique fundamental solution `E.mkSol (E.fundamentalInit h)`.
- `LinearRecurrence.charPoly_eq_nodal_of_eq_prod`, `LinearRecurrence.eval_derivative_charPoly_eq_prod_sub`, `LinearRecurrence.eval_derivative_charPoly_ne_zero`: nodal polynomial identification and nonvanishing of `E.charPoly.derivative` at distinct characteristic roots.
- `LinearRecurrence.sum_pow_div_eval_derivative_charPoly`: Euler–Lagrange partial-fraction identity for `d < E.order`.
- `LinearRecurrence.fundamentalSeq_eq_sum_pow_div_derivative`, `LinearRecurrence.fundamentalSeq_eq_binetSeq`, `LinearRecurrence.fundamentalSeq_eq_sum_roots_div_derivative`: Kalman's generalized Binet formula over arbitrary fields, both for an indexed root tuple and for `Splits`/`Separable` characteristic polynomials.
- `LinearRecurrence.fundamentalSeq_eq_sum_zpow_div_derivative`, `LinearRecurrence.sum_zpow_div_eval_derivative_recurrence`: integer-indexed extension when `E.charPoly.eval 0 ≠ 0`.
- `LinearRecurrence.fundamentalSeq_fib_real`, `LinearRecurrence.not_exists_coeff_fundamentalSeq_double_one`: Fibonacci example and repeated-root counterexample.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*


### Second-Order Linear Recurrences, Binet Formulas, and Lucas Sequences

`PaperLib.Algebra.LinearRecurrence.Lucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Lucas.lean) · 61 public theorems · 3 definitions · 874 lines

This file develops the algebraic theory of homogeneous second-order linear recurrences `u (n + 2) = p * u (n + 1) - q * u n` and the associated Lucas sequences `lucasU p q` and `lucasV p q` over an arbitrary commutative ring `R` (and over a field `K` where division appears), working under standard Lean axioms. Topics covered include:

1. **Second-order recurrences and Binet formulas**: `LinearRecurrence.orderTwo`, its characteristic polynomial, and division-free, field-valued, and repeated-root Binet formulas.
2. **Lucas sequences and polynomial realizations**: `LinearRecurrence.lucasU` and `LinearRecurrence.lucasV`, ring-homomorphism compatibility, agreement with `lucasSeqInt` over `ℤ`, Dickson polynomial realizations `V_n(p, q) = D_1(n, q)(p)` and `U_{n + 1}(p, q) = D_2(n, q)(p)`, rescaled Chebyshev identification `V_n(p, 1) = C_n(p)`, and monicity and degree of `D_1(n, a)`.
3. **Ring identities, composition, and divisibility**: Cassini--Simson and discriminant identities, companion relations, addition, subtraction, and duplication laws, the Clebsch--Gordan product expansion, multiple recurrence and divisibility `d ∣ k → U_d ∣ U_k`, homogeneous scaling, Dickson and Lucas composition laws, quadratic parameter-shift identities, and specialization to `Nat.fib`.

**Main definitions**

- `LinearRecurrence.orderTwo`: the second-order recurrence `u (n + 2) = p * u (n + 1) - q * u n` with coefficient tuple `![-q, p]` and characteristic polynomial `X ^ 2 - C p * X + C q`.
- `LinearRecurrence.lucasU`, `LinearRecurrence.lucasV`: the Lucas sequences of the first and second kinds with parameters `(p, q)`.

**Main results**

- `LinearRecurrence.sub_mul_eq_of_isSolution_orderTwo`, `LinearRecurrence.eq_div_of_isSolution_orderTwo`, `LinearRecurrence.succ_eq_of_isSolution_orderTwo_sq`, `LinearRecurrence.mul_eq_of_isSolution_orderTwo_sq`: division-free, field-valued, and repeated-root Binet formulas for solutions of `orderTwo`.
- `LinearRecurrence.map_lucasU`, `LinearRecurrence.map_lucasV`, `LinearRecurrence.lucasU_int_eq_lucasSeqInt`: ring-homomorphism compatibility and agreement with `lucasSeqInt`.
- `LinearRecurrence.lucasV_eq_dickson`, `LinearRecurrence.lucasU_succ_eq_dickson`, `LinearRecurrence.lucasV_one_eq_chebyshev_C`, `LinearRecurrence.monic_dickson_one`, `LinearRecurrence.natDegree_dickson_one`: Dickson and Chebyshev polynomial realizations.
- `LinearRecurrence.sub_mul_lucasU_eq_sub_pow`, `LinearRecurrence.lucasV_eq_add_pow`, `LinearRecurrence.lucasU_eq_of_repeated_root`, `LinearRecurrence.lucasV_eq_of_repeated_root`: symmetric-root and repeated-root closed forms for Lucas sequences.
- `LinearRecurrence.lucasU_sq_sub_mul`, `LinearRecurrence.lucasV_sq_sub_discriminant_mul_lucasU_sq`: the Cassini--Simson and discriminant identities.
- `LinearRecurrence.lucasU_add_add_mul_sub`, `LinearRecurrence.lucasV_add_add_mul_sub`, `LinearRecurrence.lucasU_add_sub_mul_sub`, `LinearRecurrence.lucasV_add_sub_mul_sub`, `LinearRecurrence.lucasU_add_one`, `LinearRecurrence.lucasU_two_mul`, `LinearRecurrence.lucasV_two_mul`, `LinearRecurrence.lucasV_two_mul_add_one`, `LinearRecurrence.lucasU_succ_mul_lucasU_succ`, `LinearRecurrence.lucasU_mul_add_two`, `LinearRecurrence.lucasU_dvd_lucasU_mul`, `LinearRecurrence.lucasU_dvd_of_dvd`: addition, subtraction, duplication, Clebsch--Gordan product expansion, and divisibility along multiples.
- `LinearRecurrence.lucasV_sq_mul`, `LinearRecurrence.dickson_one_mul`, `LinearRecurrence.lucasV_mul`, `LinearRecurrence.lucasV_two_mul_self_eq`, `LinearRecurrence.lucasV_two_mul_self_div_eq`, `LinearRecurrence.lucasU_one_neg_one_eq_fib`: scaling, Dickson and Lucas composition, quadratic parameter shift, and Fibonacci specialization.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Falcón & Plaza 2006](https://doi.org/10.1016/j.chaos.2006.10.022), *The k-Fibonacci sequence and the Pascal 2-triangle*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*; [Lehmer 1930](https://doi.org/10.2307/1968235), *An Extended Theory of Lucas' Functions*; [Ribenboim & McDaniel 1996](https://doi.org/10.1006/jnth.1996.0068), *The Square Terms in Lucas Sequences*


### Lucastorials and Lucasnomial (Fibonomial) Coefficients

`PaperLib.Algebra.LinearRecurrence.LucasBinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/LucasBinomial.lean) · 44 public theorems · 3 definitions · 854 lines

Flags: 1 formalization caveat

This file develops Lucastorials `lucasFactorial p q n = ∏ i ∈ Icc 1 n, lucasU p q i` and Lucasnomial (generalized Fibonomial) coefficients over commutative semirings, commutative rings, ordered rings, and fields on top of `LinearRecurrence.lucasU` and `QAnalogue`.

**Main declarations**

- `LinearRecurrence.lucasFactorial`, `LinearRecurrence.lucasU_eq_sum_pow_mul_pow`, `LinearRecurrence.lucasU_eq_pow_mul_qInt`, `LinearRecurrence.lucasFactorial_eq_pow_mul_qFactorial`.
- `LinearRecurrence.lucasBinomRoots`, `LinearRecurrence.lucasBinomRoots_succ_succ`, `LinearRecurrence.lucasBinomRoots_succ_succ'`, `LinearRecurrence.lucasBinomRoots_symm`, `LinearRecurrence.lucasBinomRoots_sub_self`, `LinearRecurrence.lucasBinomRoots_mul_lucasFactorial`, `LinearRecurrence.lucasBinomRoots_succ_mul_lucasU`, `LinearRecurrence.lucasBinomRoots_eq_pow_mul_qBinom`.
- `LinearRecurrence.lucasBinom`, `LinearRecurrence.lucasBinom_eq_lucasBinomRoots`, `LinearRecurrence.lucasBinom_succ_succ`, `LinearRecurrence.lucasBinom_succ_succ'`, `LinearRecurrence.lucasBinom_succ_mul_lucasU`.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Gould 1969](https://doi.org/10.1080/00150517.1969.12431177), *The Bracket Function and Fontené-Ward Generalized Binomial Coefficients With Application to Fibonomial Coefficients*; [Amdeberhan, Chen, Moll & Sagan 2014](https://doi.org/10.1007/s00026-014-0242-9), *Generalized Fibonacci Polynomials and Fibonomial Coefficients*; [Trojovský 2007](https://doi.org/10.1016/j.dam.2007.05.003), *On some identities for the Fibonomial coefficients via generating function*


### Associate Horadam Sequences, Metallic Sequences, and Richaud--Degert Pell Equations

`PaperLib.Algebra.LinearRecurrence.MetallicPell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/MetallicPell.lean) · 58 public theorems · 3 definitions · 845 lines

This module develops the associate companion sequence `LinearRecurrence.horadamAssoc` of a general Horadam sequence `LinearRecurrence.horadam` over a commutative ring, specializes the theory to the metallic (`k`-Fibonacci and `k`-Lucas) sequences `LinearRecurrence.kFib` and `LinearRecurrence.kLucas`, and establishes via elementary Fermat descent the complete parameterization of integer solutions to the Richaud--Degert signed `±4` Pell equations `Y ^ 2 - (k ^ 2 + 4) * X ^ 2 = ±4` for every integer `k ≥ 1` (without squarefreeness assumptions on `k ^ 2 + 4`).

**Main declarations**

- `LinearRecurrence.horadamAssoc`: the associate Horadam sequence `horadam (2 * b - s * a) (s * b + 2 * t * a) s t`, with companion relations `LinearRecurrence.two_mul_horadam_succ` and `LinearRecurrence.two_mul_horadamAssoc_succ`, generalized Cassini identity `LinearRecurrence.horadam_cassini`, and generalized Horadam--Pell norm identity `LinearRecurrence.horadamAssoc_sq_sub_discriminant_mul_horadam_sq`.
- `LinearRecurrence.kFib`, `LinearRecurrence.kLucas`: the `k`-Fibonacci and `k`-Lucas metallic sequences `lucasU k (-1)` and `lucasV k (-1)`, with specializations to `Nat.fib` and `Nat.lucas`, companion, norm, addition, duplication, symmetric-shift, and parameter-negation identities, and positivity bounds over `ℤ` (including `LinearRecurrence.kLucas_even_pos` for arbitrary `k : ℤ`).
- `LinearRecurrence.sq_sub_mul_sq_eq_four_of_nonneg_iff`, `LinearRecurrence.sq_sub_mul_sq_eq_neg_four_of_nonneg_iff`, `LinearRecurrence.sq_sub_mul_sq_eq_four_mul_neg_one_pow_of_nonneg_iff`, `LinearRecurrence.sq_sub_mul_sq_eq_four_mul_neg_one_pow_iff`, `LinearRecurrence.isPosSignedPellFourSol_kFib_kLucas_iff`, `LinearRecurrence.isNegSignedPellFourSol_kFib_kLucas_iff`, `LinearRecurrence.isSignedPellFourSol_kFib_kLucas_iff`: complete parameterizations of nonnegative and signed integer solutions to `Y ^ 2 - (k ^ 2 + 4) * X ^ 2 = ±4` for `1 ≤ k`.
- `LinearRecurrence.not_exists_kFib_kLucas_neg_one_eq_one`, `LinearRecurrence.not_exists_kFib_kLucas_neg_one_eq_one_three`: sharpness witnesses showing that `1 ≤ k` cannot be omitted in the nonnegative Richaud--Degert Pell parameterizations.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Falcón & Plaza 2006](https://doi.org/10.1016/j.chaos.2006.10.022), *The k-Fibonacci sequence and the Pascal 2-triangle*; [Falcón & Plaza 2007](https://doi.org/10.1016/j.chaos.2007.03.007), *On k-Fibonacci sequences and polynomials and their derivatives*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*


### Annihilator Ideals and Minimal Linear Recurrences

`PaperLib.Algebra.LinearRecurrence.Minimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Minimal.lean) · 26 public theorems · 5 definitions · 440 lines

Flags: 1 formalization caveat

This module develops the polynomial annihilator ideal of a sequence under the forward shift operator over a commutative ring and constructs the canonical minimal polynomial and minimal linear recurrence of a sequence over a field.

**Main declarations**

- `LinearRecurrence.annihilatorIdeal`: the ideal of polynomials in `R[X]` annihilating `u` via the forward shift operator.
- `LinearRecurrence.mem_annihilatorIdeal_iff`, `LinearRecurrence.charPoly_mem_annihilatorIdeal_iff`: membership characterizations for `annihilatorIdeal`.
- `LinearRecurrence.minCharPoly`, `LinearRecurrence.minRecurrence`: the normalized generator of `annihilatorIdeal u` over a field `K` and its associated minimal linear recurrence.
- `LinearRecurrence.minCharPoly_dvd_iff_mem_annihilatorIdeal`, `LinearRecurrence.minCharPoly_dvd_charPoly_iff`, `LinearRecurrence.isSolution_minRecurrence`, `LinearRecurrence.isSolution_minRecurrence_iff`: universal divisibility and solution properties.
- `LinearRecurrence.minRecurrence_order_le`, `LinearRecurrence.minRecurrence_order_eq_iff`: order minimality and uniqueness of `minRecurrence u`.
- `LinearRecurrence.IsNondegenerate.minRecurrence`: transfer of nondegeneracy from any annihilating recurrence to `minRecurrence u`.
- `LinearRecurrence.finite_span_shift`, `LinearRecurrence.minRecurrence_order_eq_finrank`: finite-dimensionality of the shift span of a C-finite sequence and equality of its `finrank` with `(minRecurrence u).order`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Kauers & Zimmermann 2008](https://doi.org/10.1016/j.jsc.2008.03.002), *Computing the algebraic relations of C-finite sequences and multisequences*; [Zeilberger 2012](https://doi.org/10.1007/s11139-012-9406-6), *The C-finite ansatz*; [Bousquet-Mélou & Petkovšek 2000](https://doi.org/10.1016/s0012-365x(00)00147-3), *Linear recurrences with constant coefficients: the multivariate case*


### Bidirectional Multinacci Sequences and Generalized Fibonacci Matrices

`PaperLib.Algebra.LinearRecurrence.MultinacciMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/MultinacciMatrix.lean) · 55 public theorems · 6 definitions · 1,024 lines

Flags: 1 formalization caveat

This module develops the general theory of order-$n$ multinacci (generalized Fibonacci) sequences $(t_k)_{k \in \mathbb{Z}}$ and their associated $n \times n$ generalized Fibonacci matrices $F_n^k$ over an arbitrary commutative ring $R$.

**Main declarations**

- `LinearRecurrence.multinacciInitMatrix`: the initial $n \times n$ generalized Fibonacci matrix $F_n$ over a commutative ring $R$, with $1$s along the top row and subdiagonal.
- `LinearRecurrence.multinacciInitMatrixInv`: the explicit two-sided inverse $F_n^{-1}$.
- `LinearRecurrence.multinacciInitGL`: $F_n$ bundled as an element of $\mathrm{GL}_n(R)$.
- `LinearRecurrence.det_multinacciInitMatrix`: determinant formula $\det(F_n) = (-1)^{n-1}$ for $n > 0$.
- `LinearRecurrence.multinacci`: the bidirectional generalized Fibonacci sequence $(t_k)_{k \in \mathbb{Z}}$ of order $n$, together with initial values `multinacci_of_lt_pred` and `multinacci_pred`, forward recurrence `multinacci_add_order`, backward recurrence `multinacci_neg_recurrence`, bidirectional uniqueness `multinacci_unique`, and Fibonacci ($n = 2$) and tribonacci ($n = 3$) specializations.
- `LinearRecurrence.multinacciMatrix`: the explicit entry-sum matrix $F_n^k$ for $k \in \mathbb{Z}$ over $R$, column formulas (`multinacciMatrix_col_zero`, `multinacciMatrix_col_one`, `multinacciMatrix_col_last`), $2 \times 2$ specialization `multinacciMatrix_two`, equality with integer powers $(F_n)^k$ in $\mathrm{GL}_n(R)$ (`multinacciMatrix_eq_multinacciInitGL_zpow`), exponent addition `multinacciMatrix_add`, direct inversion `inv_multinacciMatrix`, determinant formulas (`det_multinacciMatrix`, `det_multinacciMatrix_natCast`, `isUnit_det_multinacciMatrix`, `det_multinacciMatrix_ne_zero`), and the general linear group element `multinacciGL`.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*


### Generalized Fibonacci ($n$-bonacci) Sequences, Binet Formula, and Du--Dresden Rounding

`PaperLib.Algebra.LinearRecurrence.NBonacci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/NBonacci.lean) · 58 public theorems · 5 definitions · 1,465 lines

Flags: 2 formalization caveats

This module develops the theory of generalized Fibonacci ($n$-bonacci) sequences `nBonacci n` for `n : ℕ` over `ℕ`, `ℤ`, `ℚ`, `ℝ`, and `ℂ`, bridging algebraic linear recurrences, partial geometric-sum roots (`Real.geomSumRoot`), and unique simple dominant-root asymptotics.

**Main declarations**

- `LinearRecurrence.nBonacci`: the $n$-bonacci sequence on `ℕ`.
- `LinearRecurrence.nBonacciRecurrence`, `LinearRecurrence.isSolution_nBonacci`: canonical order-`n` linear recurrence for `nBonacci n`.
- `LinearRecurrence.nBonacciCharPoly`, `LinearRecurrence.X_sub_one_mul_nBonacciCharPoly`, `LinearRecurrence.separable_nBonacciCharPoly`: characteristic polynomial and separability over characteristic-zero fields.
- `LinearRecurrence.nBonacciConstant`, `LinearRecurrence.norm_lt_one_of_mem_rootSet_nBonacciCharPoly`, `LinearRecurrence.isUniqueSimpleDominantRoot_nBonacciCharPoly`, `LinearRecurrence.minCharPoly_nBonacci`, `LinearRecurrence.hasUniqueSimpleDominantRoot_nBonacci`: dominant root, subdominant unit-disc bound `‖w‖ < 1`, minimal polynomial, and dominant-root membership.
- `LinearRecurrence.nBonacciBinetCoeff`, `LinearRecurrence.nBonacci_eq_sum_binet_of_injective`, `LinearRecurrence.nBonacci_eq_sum_binet_complex`, `LinearRecurrence.vandermonde_transpose_mulVec_nBonacciBinetCoeff`: generalized Vandermonde--Binet formulas.
- `LinearRecurrence.dominantCoeff_nBonacci`, `LinearRecurrence.tendsto_nBonacci_div_pow`, `LinearRecurrence.tendsto_nBonacci_succ_div`: exact dominant coefficient and ratio limits.
- `LinearRecurrence.abs_nBonacci_sub_binet_lt_half`, `LinearRecurrence.nBonacci_eq_round`: uniform `< 1 / 2` error bound and Du--Dresden nearest-integer formula.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*; [Dresden & Du 2009](https://doi.org/10.48550/arxiv.0905.0304), *A simplified Binet formula for k-generalized Fibonacci numbers*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*


### Skolem Zero Sets: Shifts, Chabauty Coset Traces, and Explicit $p$-Adic Interpolation

`PaperLib.Algebra.LinearRecurrence.PadicInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/PadicInterpolation.lean) · 33 public theorems · 2 definitions · 685 lines

This module extends `PaperLib.Algebra.LinearRecurrence.SkolemMahlerLech` with structural closure properties of Skolem zero sets (`LinearRecurrence.IsSkolemZeroSet`), Chabauty's cyclic subgroup coset trace (`LinearRecurrence.intCosetTrace`), the Strassmann zero-set dichotomy for sequences interpolated by restricted power series over complete ultrametric characteristic-zero fields, explicit $p$-adic unit congruences (including the sharp $p = 2$ case), and explicit restricted power-series interpolation (`LinearRecurrence.expPolySliceSeries`) for $p$-adic exponential polynomials and linear recurrences over $\mathbb{Q}_p$.

**Main declarations**

- `LinearRecurrence.self_mem_arithProg`, `LinearRecurrence.arithProg_zero`, `LinearRecurrence.arithProg_zero_one`, `LinearRecurrence.infinite_arithProg_of_pos`: arithmetic-progression helper API.
- `LinearRecurrence.isSkolemZeroSet_empty`, `LinearRecurrence.isSkolemZeroSet_univ`, `LinearRecurrence.IsSkolemZeroSet.image_add`, `LinearRecurrence.isSkolemZeroSet_preimage_add_iff`, `LinearRecurrence.isSkolemZeroSet_of_forall_mod_finite_or_univ`, `LinearRecurrence.IsSkolemZeroSet.exists_pos_arithProg_subset_of_infinite`, `LinearRecurrence.IsSkolemZeroSet.exists_arithProg_subset_of_infinite`: closure under shifts and residue-class decompositions, and arithmetic-progression extraction.
- `LinearRecurrence.intCosetTrace`, `LinearRecurrence.intCosetTrace_def`, `LinearRecurrence.mem_intCosetTrace_iff`, `LinearRecurrence.mem_intCosetTrace_iff_neg_add`, `LinearRecurrence.intCosetTrace_eq_empty_or_arithProg`, `LinearRecurrence.isSkolemZeroSet_intCosetTrace`, `LinearRecurrence.isSkolemZeroSet_biUnion_intCosetTrace`: Chabauty's return-time trace of a cyclic semigroup in a coset of an additive subgroup.
- `LinearRecurrence.finite_or_univ_zeroSet_of_isRestricted_evalAt`, `LinearRecurrence.isSkolemZeroSet_zeroSet_of_piecewise_isRestricted`: Strassmann dichotomy and piecewise restricted-series criterion over any complete ultrametric normed field of characteristic zero.
- `LinearRecurrence.norm_pow_sub_one_le_inv_of_norm_eq_one`, `LinearRecurrence.norm_sq_sub_one_le_inv_four_of_norm_eq_one`, `LinearRecurrence.isLogExpConvergent_pow_sub_one_of_norm_eq_one`: $p$-adic unit congruences into the sharp logarithm-exponential convergence disc.
- `LinearRecurrence.expPolySliceSeries`, `LinearRecurrence.expPolySliceSeries_def`, `LinearRecurrence.isRestricted_one_expPolySliceSeries`, `LinearRecurrence.evalAt_expPolySliceSeries_natCast`, `LinearRecurrence.isSkolemZeroSet_zeroSet_expPoly_padic`, `LinearRecurrence.IsSolution.isSkolemZeroSet_zeroSet_padic`, `LinearRecurrence.IsSolution.exists_arithProg_zero_of_infinite_padic`, `LinearRecurrence.IsSolution.isSkolemZeroSet_zeroSet_of_injective_padic`: explicit $p$-adic exponential-polynomial interpolation and Skolem–Mahler–Lech transfer along injective ring homomorphisms into $\mathbb{Q}_p$.
- `LinearRecurrence.not_isSkolemZeroSet_squares`, `LinearRecurrence.norm_three_sub_one_padicTwo`, `LinearRecurrence.not_isLogExpConvergent_three_sub_one_padicTwo`, `LinearRecurrence.isLogExpConvergent_three_sq_sub_one_padicTwo`: negative example and $p = 2$ sharpness results.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Lech 1953](https://doi.org/10.1007/bf02590997), *A note on recurring series*; [Hansel 1986](https://doi.org/10.1016/0304-3975(86)90168-4), *Une démonstration simple du théorème de Skolem-Mahler-Lech*; [Bell 2006](https://doi.org/10.1112/s002461070602268x), *A generalised Skolem–Mahler–Lech theorem for affine varieties*


### Poincaré's Theorem for Second-Order Difference Equations

`PaperLib.Algebra.LinearRecurrence.Poincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Poincare.lean) · 18 public theorems · 3 definitions · 969 lines

This module develops the asymptotic ratio theory of second-order linear difference equations of Poincaré type over arbitrary normed fields `K`, together with backward nonvanishing criteria, real sign-definiteness for positive distinct characteristic roots, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- `LinearRecurrence.IsPoincareTypeTwo`, `LinearRecurrence.isPoincareTypeTwo_def`, `LinearRecurrence.isPoincareTypeTwo_iff`, `LinearRecurrence.IsPoincareTypeTwo.tendsto_fst`, `LinearRecurrence.IsPoincareTypeTwo.tendsto_snd`, `LinearRecurrence.isPoincareTypeTwo_const`, `LinearRecurrence.IsPoincareTypeTwo.shift`: Poincaré-type convergence predicate for second-order difference equations.
- `LinearRecurrence.forall_eq_zero_of_eventually_eq_zero`, `LinearRecurrence.not_eventually_eq_zero_of_nontrivial`: backward propagation of vanishing under `∀ n, 1 ≤ n → γ n ≠ 0` over an integral domain.
- `LinearRecurrence.tendsto_div_of_isPoincareTypeTwo`: Poincaré's second-order theorem over an arbitrary normed field `K` (without assuming `lam₁ ≠ 0` or `γ n ≠ 0`).
- `LinearRecurrence.tendsto_div_of_isPoincareTypeTwo_of_nontrivial`, `LinearRecurrence.eventually_ne_zero_of_nontrivial`: nontriviality corollaries when `∀ n, 1 ≤ n → γ n ≠ 0`.
- `LinearRecurrence.tendsto_div_real_of_isPoincareTypeTwo`, `LinearRecurrence.isEventuallySignDefinite_of_isPoincareTypeTwo`: real positive distinct-root ratio convergence and eventual sign-definiteness.
- `LinearRecurrence.poincare_witness_zero_root`, `LinearRecurrence.poincare_witness_zero_coeff_eventually_zero`, `LinearRecurrence.poincare_witness_nonconst_positive`, `LinearRecurrence.poincare_witness_equal_moduli_real`, `LinearRecurrence.poincare_witness_equal_moduli_complex`: non-vacuity and sharpness witnesses.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Agarwal & Wong 1997](https://doi.org/10.1007/978-94-015-8899-7), *Advanced Topics in Difference Equations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Wimp & Zeilberger 1985](https://doi.org/10.1016/0022-247x(85)90209-4), *Resurrecting the asymptotics of linear recurrences*


### The Skolem–Mahler–Lech Theorem

`PaperLib.Algebra.LinearRecurrence.SkolemMahlerLech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/SkolemMahlerLech.lean) · 15 public theorems · 2 definitions · 629 lines

This module proves the **Skolem–Mahler–Lech theorem** over arbitrary fields of characteristic zero: for every C-finite sequence $u : \mathbb{N} \to K$ (equivalently, every solution of a homogeneous constant-coefficient linear recurrence over $K$), the zero set $\{n \in \mathbb{N} : u(n) = 0\}$ is the union of a finite set and finitely many infinite arithmetic progressions (`LinearRecurrence.IsSkolemZeroSet`).

**Main declarations**

- `LinearRecurrence.arithProg`, `LinearRecurrence.arithProg_def`, `LinearRecurrence.mem_arithProg_iff`: infinite arithmetic progression $\{a + d k : k \in \mathbb{N}\}$.
- `LinearRecurrence.IsSkolemZeroSet`, `LinearRecurrence.isSkolemZeroSet_iff`, `LinearRecurrence.isSkolemZeroSet_finite`, `LinearRecurrence.isSkolemZeroSet_arithProg`, `LinearRecurrence.IsSkolemZeroSet.union`, `LinearRecurrence.IsSkolemZeroSet.of_eventually_eq`: Skolem zero-set predicate and structural API.
- `LinearRecurrence.IsSkolemZeroSet.exists_common_modulus_dichotomy`: common-modulus eventual periodicity dichotomy for Skolem zero sets.
- `LinearRecurrence.IsSolution.isSkolemZeroSet_zeroSet`, `LinearRecurrence.IsCFinite.isSkolemZeroSet_zeroSet`: the Skolem–Mahler–Lech theorem over any field of characteristic zero.
- `LinearRecurrence.IsCFinite.exists_common_modulus_dichotomy`: common-modulus dichotomy for the zero set of a C-finite sequence.
- `IsCFinite.exists_pos_modulus_eventually_one_add_mul_eq_zero_of_cofinite_odd_prime`: Dirichlet-progression corollary for C-finite sequences vanishing at all but finitely many odd primes.
- `LinearRecurrence.alternating_isCFinite_and_zeroSet_eq_arithProg`: positive witness over `ℚ`.
- `LinearRecurrence.exists_isCFinite_ratFunc_zmod_two_not_isSkolemZeroSet`: positive-characteristic sharpness counterexample over `(ZMod 2)⟮X⟯`.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Lech 1953](https://doi.org/10.1007/bf02590997), *A note on recurring series*; [Hansel 1986](https://doi.org/10.1016/0304-3975(86)90168-4), *Une démonstration simple du théorème de Skolem-Mahler-Lech*; [Bell 2006](https://doi.org/10.1112/s002461070602268x), *A generalised Skolem–Mahler–Lech theorem for affine varieties*; [Derksen 2007](https://doi.org/10.1007/s00222-006-0031-0), *A Skolem–Mahler–Lech theorem in positive characteristic and finite automata*


### Oscillation and Schur--Cohn Stability of Real Second-Order Recurrences

`PaperLib.Algebra.LinearRecurrence.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/Stability.lean) · 14 public theorems · 2 definitions · 850 lines

This module develops oscillation and global asymptotic stability criteria for real second-order constant-coefficient linear recurrences `W (n + 2) = s * W (n + 1) + t * W n` (modeled via `LinearRecurrence.horadam` and `LinearRecurrence.orderTwo s (-t)`), building on the algebraic and real trichotomy theory in `PaperLib.Algebra.LinearRecurrence.Horadam`.

**Main declarations**

- `Function.IsWeaklyOscillatory`, `Function.isWeaklyOscillatory_def`, `Function.isWeaklyOscillatory_iff`, `Function.IsWeaklyOscillatory.shift`, `Function.isWeaklyOscillatory_shift_iff`: weak oscillation predicate and shift invariance.
- `Function.IsStrictlyOscillatory`, `Function.isStrictlyOscillatory_def`, `Function.isStrictlyOscillatory_iff`, `Function.IsStrictlyOscillatory.isWeaklyOscillatory`, `Function.IsStrictlyOscillatory.shift`, `Function.isStrictlyOscillatory_shift_iff`: strict oscillation predicate, implication to weak oscillation, and shift invariance.
- `LinearRecurrence.forall_isWeaklyOscillatory_horadam_iff`, `LinearRecurrence.forall_isWeaklyOscillatory_orderTwo_iff`, `LinearRecurrence.forall_isStrictlyOscillatory_horadam_iff`, `LinearRecurrence.forall_isStrictlyOscillatory_orderTwo_iff`: oscillation criteria for real second-order linear recurrences.
- `LinearRecurrence.forall_tendsto_horadam_zero_iff`, `LinearRecurrence.forall_tendsto_orderTwo_zero_iff`, `LinearRecurrence.abs_lt_one_sub_and_neg_one_lt_iff_forall_root_norm_lt_one`, `LinearRecurrence.forall_tendsto_horadam_zero_iff_complex_roots`, `LinearRecurrence.forall_tendsto_horadam_zero_iff_max_real_root_lt_one`: Schur--Cohn / Jury global asymptotic stability characterizations.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Agarwal & Wong 1997](https://doi.org/10.1007/978-94-015-8899-7), *Advanced Topics in Difference Equations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Popa 2005](https://doi.org/10.1016/j.jmaa.2004.10.013), *Hyers–Ulam–Rassias stability of a linear recurrence*


### Symmetric Tetranacci Recurrences, Vieta--Fibonacci Polynomials, and Closed Forms

`PaperLib.Algebra.LinearRecurrence.SymmetricTetranacci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/SymmetricTetranacci.lean) · 52 public theorems · 3 definitions · 1,344 lines

This file develops the algebraic and complex-analytic closed-form theory of two-sided symmetric fourth-order linear recurrences `ξ (n + 4) = η * ξ (n + 3) - ζ * ξ (n + 2) + η * ξ (n + 1) - ξ n` (`n : ℤ`), whose palindromic characteristic polynomial `X^4 - η X^3 + ζ X^2 - η X + 1` factors over a splitting of its quadratic trace parameters as `(X^2 - s₁ X + 1)(X^2 - s₂ X + 1)` with `η = s₁ + s₂` and `ζ = s₁ * s₂ + 2`.

**Main declarations**

- `Polynomial.symmFibPoly`: shifted Vieta--Fibonacci / Chebyshev-second-kind evaluation `symmFibPoly R s n = (Polynomial.Chebyshev.S R (n - 1)).eval s` for `n : ℤ`, with initial values, two-sided recurrence, odd symmetry `symmFibPoly_neg`, parabolic specializations at `s = ±2`, and relation to `Polynomial.Chebyshev.U`.
- `LinearRecurrence.IsSymmTetranacciSeq`, `LinearRecurrence.isSymmTetranacciSeq_eq_of_init`, `LinearRecurrence.symmTetranacciSeq`: two-sided symmetric tetranacci sequences on `ℤ`, uniqueness from four consecutive initial values `(-2, -1, 0, 1)`, and explicit construction from arbitrary initial values.
- `LinearRecurrence.mul_sub_eq_symmTetranacci_closedForm`, `LinearRecurrence.symmTetranacci_closedForm_of_ne`: distinct-root closed form (`s₁ ≠ s₂`).
- `LinearRecurrence.mul_sq_sub_four_eq_symmTetranacci_closedForm`, `LinearRecurrence.symmTetranacci_closedForm_of_eq_of_sq_ne_four`: degenerate non-parabolic closed form (`s₁ = s₂ = s`, `s ^ 2 ≠ 4`).
- `LinearRecurrence.twelve_mul_eq_symmTetranacci_closedForm`, `LinearRecurrence.symmTetranacci_closedForm_of_eq_of_sq_eq_four`: doubly degenerate parabolic closed form (`s ^ 2 = 4`).
- `LinearRecurrence.exp_mul_sub_rec`, `LinearRecurrence.symmTetranacci_binet_isSymmTetranacciSeq`, `LinearRecurrence.existsUnique_symmTetranacci_binet`, `LinearRecurrence.exists_symmTetranacci_binet`: complex exponential / Binet representation and uniqueness.
- Concrete witnesses over `ℤ`, `ℚ`, and `ℂ` covering all three closed-form regimes.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Miles 1960](https://doi.org/10.1080/00029890.1960.11989593), *Generalized Fibonacci Numbers and Associated Matrices*; [Kalman 1982](https://doi.org/10.1080/00150517.1982.12430034), *Generalized Fibonacci Numbers by Matrix Methods*; [Wimp & Zeilberger 1985](https://doi.org/10.1016/0022-247x(85)90209-4), *Resurrecting the asymptotics of linear recurrences*


### Three-Term Linear Recurrences, Casoratians, and Diagonal-Dominance Dichotomy

`PaperLib.Algebra.LinearRecurrence.ThreeTermDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/ThreeTermDichotomy.lean) · 14 public theorems · 3 definitions · 422 lines

Non-autonomous three-term linear recurrences `y m = b m * y (m - 1) + a m * y (m - 2)` over general rings and normed fields, including their shifted `ℕ`-indexed form, the Casoratian (discrete Wronskian) evolution identity, and the sharp dominant/minimal branch dichotomy and super-exponential decay under the diagonal-dominance bound `2 * ‖a n‖ + 2 ≤ ‖b n‖`.

**Main declarations**

- `LinearRecurrence.IsThreeTermRec`, `LinearRecurrence.isThreeTermRec_def`, `LinearRecurrence.isThreeTermRec_iff`, `LinearRecurrence.IsShiftedRec`, `LinearRecurrence.isShiftedRec_def`, `LinearRecurrence.isShiftedRec_iff`, `LinearRecurrence.isShiftedRec_iff_isThreeTermRec`: `ℤ`-indexed and `ℕ`-indexed non-autonomous three-term linear recurrences and their shift equivalence.
- `LinearRecurrence.casoratian`, `LinearRecurrence.casoratian_def`, `LinearRecurrence.casoratian_apply`, `LinearRecurrence.casoratian_succ`, `LinearRecurrence.casoratian_eq_prod`: Casoratian (discrete Wronskian) and its closed-form product evolution.
- `LinearRecurrence.dichotomy_of_diag_dom`, `LinearRecurrence.tendsto_norm_atTop_of_branch_a`, `LinearRecurrence.norm_le_half_pow_of_branch_b`, `LinearRecurrence.superexp_decay_of_diag_dom`, `LinearRecurrence.not_both_branch_b_of_casoratian_ne_zero`: sharp growth/decay dichotomy under diagonal dominance, geometric and super-exponential decay along the minimal branch, and Casoratian exclusion of two independent minimal solutions.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Agarwal & Wong 1997](https://doi.org/10.1007/978-94-015-8899-7), *Advanced Topics in Difference Equations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*; [Petkovšek 1992](https://doi.org/10.1016/0747-7171(92)90038-6), *Hypergeometric solutions of linear recurrences with polynomial coefficients*; [van Hoeij 1999](https://doi.org/10.1016/s0022-4049(99)00008-0), *Finite singularities and hypergeometric solutions of linear recurrence equations*


### Two-Sided Linear Difference Equations

`PaperLib.Algebra.LinearRecurrence.TwoSidedDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/TwoSidedDifference.lean) · 62 public theorems · 13 definitions · 797 lines

This module develops the foundational theory of two-sided linear difference equations of order `d` over commutative semirings, commutative rings, and fields, indexed over `ℤ`: $$\sum_{k = 0}^{d} c_k(n)\, f(n - k) = r(n) \qquad (n \in \mathbb{Z}).$$

**Main declarations**

- `LinearDifference.evalOp`, `LinearDifference.linearOp`: evaluation of the linear difference operator on sequences `ℤ → K` and its bundling as a `K`-linear endomorphism.
- `LinearDifference.IsHomSol`, `LinearDifference.IsInhomSol`, `LinearDifference.homSolSpace`: homogeneous and inhomogeneous solution predicates and the kernel submodule of homogeneous solutions.
- `LinearDifference.solveFrom`, `LinearDifference.solveFrom_eq_init`, `LinearDifference.isInhomSol_solveFrom`, `LinearDifference.eq_solveFrom_of_isInhomSol`, `LinearDifference.eq_of_isInhomSol_eqOn`: two-sided existence and uniqueness from an initial window of `d` consecutive values.
- `LinearDifference.toWindowEquiv`, `LinearDifference.homSolSpace_finite`, `LinearDifference.homSolSpace_finrank`: canonical `K`-linear equivalence with `Fin d → K`, finite dimensionality, and `finrank = d`.
- `LinearDifference.linearIndependent_window_iff`, `LinearDifference.existsUnique_linearCombination_of_linearIndependent`, `LinearDifference.canonBasis`, `LinearDifference.complementarySol`, `LinearDifference.eq_complementarySol_add_particular`: window criterion for linear independence, canonical basis, complementary solution, and general inhomogeneous decomposition.
- `LinearDifference.constCoeffs`, `LinearDifference.IsHomSol.shift_constCoeffs`, `LinearDifference.canonBasis_constCoeffs_natCast`: constant-coefficient embedding, translation invariance, and agreement with `LinearRecurrence.mkSol` on `ℕ`.
- `LinearDifference.constCoeffs_fibonacci_witness`, `LinearDifference.quadVarCoeffs`, `LinearDifference.homSolSpace_finrank_quadVarCoeffs`, `LinearDifference.linearIndependent_canonBasis_quadVarCoeffs`, `LinearDifference.not_isHomSol_quadVarCoeffs_const_one`, `LinearDifference.not_isHomSol_quadVarCoeffs_shift_canonBasis`: constant- and variable-coefficient witnesses over `ℚ` under standard Lean axioms.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Agarwal & Wong 1997](https://doi.org/10.1007/978-94-015-8899-7), *Advanced Topics in Difference Equations*; [Petkovšek 1992](https://doi.org/10.1016/0747-7171(92)90038-6), *Hypergeometric solutions of linear recurrences with polynomial coefficients*; [van Hoeij 1999](https://doi.org/10.1016/s0022-4049(99)00008-0), *Finite singularities and hypergeometric solutions of linear recurrence equations*; [Pituk 2002](https://doi.org/10.1080/10236190211954), *More on Poincaré's and Perron's Theorems for Difference Equations*


### Oriented Integer Sums and Two-Sided Lucas Sequences

`PaperLib.Algebra.LinearRecurrence.TwoSidedLucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/TwoSidedLucas.lean) · 53 public theorems · 3 definitions · 889 lines

Flags: 2 formalization caveats

This file develops oriented finite sums over integer intervals together with their unconditional telescoping and interval-splitting laws, and extends the Lucas sequences `lucasU p q` and `lucasV p q` from `ℕ` to all integer indices `ℤ` over an arbitrary field `K`, working under standard Lean axioms.

**Main definitions**

- `Int.orientedSum`: oriented integer sum of `f : ℤ → M` from `c` to `n`, equal to `∑ k ∈ Finset.Icc c n, f k` when `c ≤ n` and `-∑ k ∈ Finset.Icc (n + 1) (c - 1), f k` otherwise.
- `LinearRecurrence.lucasUZ`, `LinearRecurrence.lucasVZ`: the two-sided Lucas sequences of the first and second kinds indexed by `ℤ` over a field `K`.

**Main results**

- `Finset.sum_Icc_succ_sub`, `Finset.sum_Icc_negOnePow_smul_succ_add`, `Finset.sum_Icc_neg_one_zpow_mul_succ_add`: closed-interval telescoping and alternating telescoping sums on `ℤ` for `c - 1 ≤ n`.
- `Int.orientedSum_add_orientedSum`, `Int.orientedSum_succ_sub`, `Int.orientedSum_negOnePow_smul_succ_add`, `Int.orientedSum_neg_one_zpow_mul_succ_add`: Chasles's interval-splitting relation and unconditional oriented telescoping identities on `ℤ`.
- `LinearRecurrence.lucasUZ_neg`, `LinearRecurrence.lucasVZ_neg`, `LinearRecurrence.lucasUZ_add_one`, `LinearRecurrence.lucasUZ_add_two`, `LinearRecurrence.lucasVZ_add_one`, `LinearRecurrence.lucasVZ_add_two`, `LinearRecurrence.lucasVZ_eq_sub`, `LinearRecurrence.lucasVZ_eq_mul_sub`, `LinearRecurrence.two_mul_lucasUZ_add_one`, `LinearRecurrence.discriminant_mul_lucasUZ_eq_sub`, `LinearRecurrence.discriminant_mul_lucasUZ_eq_mul_sub`, `LinearRecurrence.lucasVZ_sq_sub_discriminant_mul_lucasUZ_sq`: negative-index reflection, two-sided recurrences, companion relations, and discriminant identities.
- `LinearRecurrence.sub_mul_lucasUZ_eq_sub_zpow`, `LinearRecurrence.lucasUZ_eq_div_zpow`, `LinearRecurrence.lucasVZ_eq_add_zpow`: two-sided Binet formulas over a field.
- `LinearRecurrence.lucasUZ_add_add_zpow_mul_sub`, `LinearRecurrence.lucasVZ_add_add_zpow_mul_sub`, `LinearRecurrence.lucasUZ_add_sub_zpow_mul_sub`, `LinearRecurrence.lucasVZ_add_sub_zpow_mul_sub`: two-sided addition and subtraction laws on `ℤ`.
- `LinearRecurrence.lucasUZ_mul_eq`, `LinearRecurrence.lucasVZ_mul_eq`, `LinearRecurrence.lucasUZ_twist_sq_eq_neg_one`, `LinearRecurrence.lucasVZ_twist_sq_eq_neg_one`: index-multiplication and square-root-of-`-1` twist laws on `ℤ`.

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Falcón & Plaza 2006](https://doi.org/10.1016/j.chaos.2006.10.022), *The k-Fibonacci sequence and the Pascal 2-triangle*


### Wu–Zhang Unit-Disk Localization and Pisot Property

`PaperLib.Algebra.LinearRecurrence.WuZhang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LinearRecurrence/WuZhang.lean) · 9 public theorems · 0 definitions · 677 lines

This module completes the Wu–Zhang (2013) root-localization theorem for antitone recurrence polynomials `antitoneRecurrencePoly m a` (`2 ≤ m`, `a₀ ≥ a₁ ≥ ⋯ ≥ a_{m-1} > 0`, `1 < ∑ j, a j`):

1. Every complex root `z ≠ (antitoneDominantRoot m a : ℂ)` lies strictly inside the open unit disk (`‖z‖ < 1`), proved unconditionally under standard Lean axioms via Rouché's theorem (`TauCeti.rouche_add`) applied to `(z - 1) * f(z)` on circles `|z| = R` for `1 < R < antitoneDominantRoot m a`, followed by exclusion of the unit circle `|z| = 1`.
2. `antitoneDominantRoot m a` is a simple root (`rootMultiplicity = 1`), hence the unique simple dominant root (`Polynomial.IsUniqueSimpleDominantRoot`).
3. In the integer specialization `a₀ ≥ a₁ ≥ ⋯ ≥ a_{m-1} ≥ 1` (`a j : ℤ`), the dominant root is a Pisot number (`TauCeti.IsPisot`).

**Main declarations**

- `Polynomial.norm_lt_one_of_isRoot_antitoneRecurrencePoly`: open unit-disk bound `‖z‖ < 1` for all complex roots `z ≠ (antitoneDominantRoot m a : ℂ)`.
- `Polynomial.rootMultiplicity_antitoneDominantRoot_eq_one`, `Polynomial.isUniqueSimpleDominantRoot_antitoneRecurrencePoly`: simplicity of the dominant root and `Polynomial.IsUniqueSimpleDominantRoot` classification.
- `Polynomial.existsUnique_pos_isRoot_antitoneRecurrencePoly_int`, `Polynomial.norm_lt_one_of_isRoot_antitoneRecurrencePoly_int`, `Polynomial.isPisot_antitoneDominantRoot_int`: integer specialization and `TauCeti.IsPisot` bridge.
- `Polynomial.antitoneDominantRoot_fib_eq_goldenRatio`, `Polynomial.not_lt_antitoneDominantRoot_half_half`, `Polynomial.not_exists_pos_isRoot_one_neg_one`: positive golden-ratio witness and hypothesis sharpness witnesses when `1 < ∑ a j` or `0 < a (m - 1)` fails.

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Bergweiler & Eremenko 2015](https://doi.org/10.5186/aasfm.2015.4022), *Distribution of zeros of polynomials with positive coefficients*; [Wimp & Zeilberger 1985](https://doi.org/10.1016/0022-247x(85)90209-4), *Resurrecting the asymptotics of linear recurrences*


