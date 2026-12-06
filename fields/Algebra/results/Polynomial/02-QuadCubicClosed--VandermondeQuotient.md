# Polynomial — QuadCubicClosed – VandermondeQuotient

Area `PaperLib.Algebra.Polynomial` of DeepMind's PaperLib: 114 modules, 4,643 public theorems, 539 definitions. This file is part 2 of 2 (28 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `QuadCubicClosed` | 113 | Quadratically and Cubically Closed Fields and Quadratic Root Classifications |
| `QuadraticPair` | 22 | Common Root Cardinalities of Pairs of Quadratic Polynomials Across All Characteristics |
| `QuarticDiscriminant` | 100 | Quartic Polynomial Discriminants, Invariants, and Root-Multiplicity Partitions |
| `QuarticHalfLine` | 6 | Half-Line Nonnegativity Criteria for Real Quartic Polynomials |
| `QuarticPositivity` | 12 | Positivity and Nonnegativity Criteria for Real Quartic Polynomials |
| `QuarticResolvent` | 18 | Quartic Resolvent Cubics, Euler–Cayley Pairings, and Ferrari Quadratic Factorization |
| `RealCubic` | 22 | Real Cubic Polynomials: Factorization, Root Multiplicities, and Sign Criteria |
| `RealNonnegative` | 86 | Real Non-Negative and Strictly Positive Quadratic Polynomial Factorizations |
| `RealRootParity` | 7 | Root-Count Parity on Open Intervals over Real Closed Fields |
| `ReciprocalIrreducibility` | 24 | Resultant Reduction, Chebyshev Trace Representation, and Cafure--Cesaratto Irreducibility |
| `ReciprocalSeries` | 74 | Fixed-Degree Reciprocal Polynomials, Graded Reciprocity, and Nilpotent Perturbation Series |
| `ResultantDivision` | 4 | Resultants, Discriminants, and Frobenius Trinomial Expansions |
| `RightDivision` | 66 | Monic Remainder Rigidity and Noncommutative Right Polynomial Division |
| `RouthHurwitz` | 30 | Hurwitz Stability, Routh--Hurwitz Criteria, and Univariate Slope Bounds |
| `RuleOfSigns` | 50 | Exact Descartes' Rule of Signs and Derivative Sign Variations for Split Polynomials |
| `SchinzelComposition` | 7 | Schinzel Composition Reducibility for Integer Polynomials |
| `SchurCohn` | 26 | Schur--Cohn Stability Criteria for Low-Degree Real Polynomials |
| `SchurCohnCriterion` | 16 | General Schur--Cohn Stability Criterion for Real Polynomials |
| `SchurCohnExt` | 34 | The Schur–Cohn Transformation and Root-Counting Test |
| `SelfReciprocal` | 63 | Self-Reciprocal Polynomials and the Joukowsky Reciprocal Lift and Trace |
| `SkewReciprocal` | 98 | Skew-Reciprocal Polynomials, Integer Newton Power Sums, and Perron Polynomials |
| `StandardPairs` | 29 | Dickson Composition Law and Bilu--Tichy Standard Polynomial Pairs |
| `SturmInterval` | 46 | Computable Bounded-Interval Sturm Root Counting and Sign Certification |
| `SubproductTree` | 67 | Subproduct Trees and Fast Multipoint Evaluation over Commutative Rings |
| `SymmetricLaurent` | 64 | Symmetric Laurent Polynomials and Unit-Equivalence Rigidity |
| `TropicalDescartes` | 23 | Binomial-Weighted Tropical Polynomials and Tropical Descartes Bounds |
| `UmbralAlgebra` | 65 | Rota's Umbral Algebra, Heisenberg-Weyl Conjugate, and Basic Polynomials |
| `VandermondeQuotient` | 20 | Polynomial Vandermonde Quotients and Block Elimination |

### Quadratically and Cubically Closed Fields and Quadratic Root Classifications

`PaperLib.Algebra.Polynomial.QuadCubicClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/QuadCubicClosed.lean) · 113 public theorems · 11 definitions · 910 lines

This module defines quadratically closed (`IsQuadClosedField`), cubically closed (`IsCubicClosedField`), and quadratically-and-cubically closed (`IsQuadCubicClosedField`) fields, establishes their degree-at-most-$3$ polynomial characterization, algebraic-closure instances, infinitude, and non-vacuity/non-tautology witnesses, introduces evaluation maps, polynomial constructors, discriminants, and root sets for degree-at-most-$2$, paired quadratic, and degree-at-most-$3$ polynomials (`Polynomial.evalQuad`, `Polynomial.quadPoly`, `Polynomial.quadRootSet`, `Polynomial.quadPairRootSet`, `Polynomial.evalCubic`, `Polynomial.cubicPoly`, `Polynomial.cubicDisc`, `Polynomial.cubicRootSet`), proves the depressed cubic syzygy, critical-point product identity, and root-set finiteness bounds, and classifies quadratic root-set cardinalities across all characteristics.

**Main declarations**

- `IsQuadClosedField`, `IsCubicClosedField`, `IsQuadCubicClosedField`, `isQuadCubicClosedField_iff_forall_natDegree_le_three`, `IsAlgClosed.isQuadCubicClosedField`, `IsQuadClosedField.infinite`
- `Polynomial.evalQuad`, `Polynomial.quadPoly`, `Polynomial.quadRootSet`, `Polynomial.quadPairRootSet`, `Polynomial.evalCubic`, `Polynomial.cubicPoly`, `Polynomial.cubicDisc`, `Polynomial.cubicRootSet`
- `Polynomial.depressed_cubic_syzygy`, `Polynomial.mul_evalCubic_critical_points`
- `Polynomial.quadRootSet_eq_empty_iff`, `Polynomial.encard_quadRootSet_eq_zero_iff`, `Polynomial.quadRootSet_infinite_iff_of_quadClosed`, `Polynomial.encard_quadRootSet_eq_top_iff_of_quadClosed`, `Polynomial.encard_quadRootSet_eq_one_iff_of_two_ne_zero`, `Polynomial.encard_quadRootSet_eq_two_iff_of_two_ne_zero`, `Polynomial.encard_quadRootSet_eq_one_iff_of_two_eq_zero`, `Polynomial.encard_quadRootSet_eq_two_iff_of_two_eq_zero`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*


### Common Root Cardinalities of Pairs of Quadratic Polynomials Across All Characteristics

`PaperLib.Algebra.Polynomial.QuadraticPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/QuadraticPair.lean) · 22 public theorems · 0 definitions · 763 lines

Building on `PaperLib.Algebra.Polynomial.QuadCubicClosed` (`IsQuadClosedField`, `Polynomial.evalQuad`, `Polynomial.quadRootSet`, and `Polynomial.quadPairRootSet`), this module classifies the exact cardinality (`0`, `1`, `2`, and `∞`) of the common root set `Polynomial.quadPairRootSet` of two degree-at-most-`2` polynomials `p₁(y) = a₁ y ^ 2 + b₁ y + c₁` and `p₂(y) = a₂ y ^ 2 + b₂ y + c₂` over a quadratically closed field (`IsQuadClosedField`) in both characteristic `≠ 2` and characteristic `2`, together with finite `Set.ncard` corollaries and specialized forms for the subtracted-constant-term system `a₁ y ^ 2 + b₁ y - c₁ = 0`, `a₂ y ^ 2 + b₂ y - c₂ = 0`.

**Main declarations**

- `Polynomial.quadPairRootSet_infinite_iff_of_quadClosed`, `Polynomial.encard_quadPairRootSet_eq_top_iff_of_quadClosed`: infinitude and `encard = ⊤` characterization in arbitrary characteristic.
- `Polynomial.quadPairRootSet_eq_empty_iff_of_two_ne_zero`, `Polynomial.encard_quadPairRootSet_eq_zero_iff_of_two_ne_zero`, `Polynomial.encard_quadPairRootSet_eq_one_iff_of_two_ne_zero`, `Polynomial.encard_quadPairRootSet_eq_two_iff_of_two_ne_zero`: complete extended-cardinality classification (`0`, `1`, `2`) in characteristic `≠ 2`.
- `Polynomial.quadPairRootSet_eq_empty_iff_of_two_eq_zero`, `Polynomial.encard_quadPairRootSet_eq_zero_iff_of_two_eq_zero`, `Polynomial.encard_quadPairRootSet_eq_one_iff_of_two_eq_zero`, `Polynomial.encard_quadPairRootSet_eq_two_iff_of_two_eq_zero`: complete extended-cardinality classification (`0`, `1`, `2`) in characteristic `2`.
- `Polynomial.finite_and_ncard_quadPairRootSet_eq_zero_iff_of_two_ne_zero`, `Polynomial.finite_and_ncard_quadPairRootSet_eq_one_iff_of_two_ne_zero`, `Polynomial.finite_and_ncard_quadPairRootSet_eq_two_iff_of_two_ne_zero`, `Polynomial.finite_and_ncard_quadPairRootSet_eq_zero_iff_of_two_eq_zero`, `Polynomial.finite_and_ncard_quadPairRootSet_eq_one_iff_of_two_eq_zero`, `Polynomial.finite_and_ncard_quadPairRootSet_eq_two_iff_of_two_eq_zero`: finite `Set.ncard` classifications across all characteristics.
- `Polynomial.encard_quadPairRootSet_neg_eq_zero_iff_of_two_ne_zero`, `Polynomial.encard_quadPairRootSet_neg_eq_one_iff_of_two_ne_zero`, `Polynomial.encard_quadPairRootSet_neg_eq_two_iff_of_two_ne_zero`, `Polynomial.encard_quadPairRootSet_neg_eq_zero_iff_of_two_eq_zero`, `Polynomial.encard_quadPairRootSet_neg_eq_one_iff_of_two_eq_zero`, `Polynomial.encard_quadPairRootSet_neg_eq_two_iff_of_two_eq_zero`: subtracted-constant-term quadric pair classifications across all characteristics.

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Quartic Polynomial Discriminants, Invariants, and Root-Multiplicity Partitions

`PaperLib.Algebra.Polynomial.QuarticDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/QuarticDiscriminant.lean) · 100 public theorems · 7 definitions · 1,022 lines

This module develops the classical invariant theory, discriminant identities, and root-multiplicity partitions of degree-$4$ polynomials over commutative rings and fields. We define the homogeneous degree-$6$ quartic discriminant `Polynomial.quarticDisc`, the classical $\mathrm{SL}_2$-invariants `Polynomial.quarticI` and `Polynomial.quarticJ`, and their polynomial wrappers `Polynomial.quarticPoly`, `Polynomial.quarticPolyDisc`, `Polynomial.quarticPolyI`, and `Polynomial.quarticPolyJ`, and prove the fundamental syzygy $27 \Delta = 4 I^3 - J^2$, scaling homogeneity, reversal symmetry, invariance under affine translations $X \mapsto X + c$, the Vandermonde squared root-difference identity, the separability criterion over arbitrary fields, the syzygy criterion for monic quartics that are squares of monic quadratics, and the five-type root-multiplicity partition classification of split quartics.

**Main declarations**

- `Polynomial.quarticDisc`, `Polynomial.quarticI`, `Polynomial.quarticJ`, `Polynomial.twenty_seven_mul_quarticDisc`
- `Polynomial.quarticPoly`, `Polynomial.quarticPolyDisc`, `Polynomial.quarticPolyI`, `Polynomial.quarticPolyJ`, `Polynomial.quarticPolyDisc_comp_X_add_C`, `Polynomial.quarticDisc_swap`, `Polynomial.quarticPolyDisc_reverse`
- `Polynomial.quarticPolyDisc_C_mul_prod_X_sub_C`, `Polynomial.quarticPolyDisc_ne_zero_tfae_of_splits`, `Polynomial.quarticPolyDisc_ne_zero_iff_separable`, `Polynomial.quarticPolyDisc_ne_zero_iff_nodup_roots`, `Polynomial.quarticPolyDisc_ne_zero_iff_card_roots_toFinset`
- `Polynomial.monic_quartic_eq_sq_quadratic_iff`, `Polynomial.exists_eq_sq_monic_quadratic_iff`, `Polynomial.two_double_roots_iff_eq_C_mul_sq_quadratic_of_splits`, `Polynomial.two_double_roots_iff_eq_C_mul_sq_quadratic`, `Polynomial.quartic_root_partition_of_splits`, `Polynomial.quartic_root_partition_pairwise_not_and`, `Polynomial.existsUnique_quartic_root_partition_of_splits`, `Polynomial.separable_or_two_double_roots_of_quarticPolyDisc_eq_zero_imp`

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*


### Half-Line Nonnegativity Criteria for Real Quartic Polynomials

`PaperLib.Algebra.Polynomial.QuarticHalfLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/QuarticHalfLine.lean) · 6 public theorems · 0 definitions · 782 lines

This module establishes explicit radical and discriminant necessary and sufficient conditions for half-line nonnegativity of degree-$4$ real univariate polynomials $a t^4 + b t^3 + c t^2 + d t + e$ with $a > 0$ and $e > 0$ on $(0, \infty)$ and $[0, \infty)$ (following Ulrich and Watson, *SIAM J. Numer. Anal.* 31(3), 728–741, 1994, and Qi, Song, and Zhang, *Comput. Appl. Math.* 41, 80, 2022). All results are proved under standard Lean axioms.

**Main declarations**

- `Polynomial.quartic_nonneg_on_Ioi_iff`, `Polynomial.quartic_nonneg_on_Ici_iff`
- `Polynomial.quarticPoly_nonneg_on_Ioi_iff`, `Polynomial.quarticPoly_nonneg_on_Ici_iff`
- `Polynomial.exists_quartic_nonneg_Ioi_cayleyDisc_neg`, `Polynomial.exists_quartic_nonneg_Ioi_not_global`

**Sources**: [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Ulrich & Watson 1994](https://doi.org/10.1137/0915035), *Positivity Conditions for Quartic Polynomials*; [Powers & Reznick 2000](https://doi.org/10.1090/s0002-9947-00-02595-2), *Polynomials that are positive on an interval*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*


### Positivity and Nonnegativity Criteria for Real Quartic Polynomials

`PaperLib.Algebra.Polynomial.QuarticPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/QuarticPositivity.lean) · 12 public theorems · 1 definitions · 1,008 lines

This module establishes explicit radical and discriminant necessary and sufficient conditions for half-line positivity and nonnegativity of real quadratic polynomials on $[0, \infty)$ and for global positivity and nonnegativity of degree-$4$ real univariate polynomials $a t^4 + b t^3 + c t^2 + d t + e$ with $a > 0$ and $e > 0$ (following the classical Sturm and discriminant literature and the explicit formulation of Qi, Song, and Zhang, *Comput. Appl. Math.* 41, 80, 2022). All results are proved under standard Lean axioms.

**Main declarations**

- `Polynomial.quadratic_pos_on_Ici_iff`, `Polynomial.quadratic_nonneg_on_Ici_iff`
- `Polynomial.quarticCayleyDisc`, `Polynomial.quarticCayleyDisc_def`, `Polynomial.quarticCayleyDisc_eq_four_quarticI_cube_sub_quarticJ_sq`, `Polynomial.quarticCayleyDisc_eq_twenty_seven_mul_quarticDisc`
- `Polynomial.quartic_nonneg_iff`, `Polynomial.quartic_pos_iff`
- `Polynomial.isNonnegRealPoly_quarticPoly_iff`, `Polynomial.isPosRealPoly_quarticPoly_iff`
- `Polynomial.exists_quartic_pos_cayleyDisc_eq_zero`, `Polynomial.exists_quartic_pos_cayleyDisc_pos`, `Polynomial.exists_quartic_nonneg_not_pos`

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Ulrich & Watson 1994](https://doi.org/10.1137/0915035), *Positivity Conditions for Quartic Polynomials*; [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*


### Quartic Resolvent Cubics, Euler–Cayley Pairings, and Ferrari Quadratic Factorization

`PaperLib.Algebra.Polynomial.QuarticResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/QuarticResolvent.lean) · 18 public theorems · 3 definitions · 280 lines

Building on `PaperLib.Algebra.Polynomial.QuarticDiscriminant`, this module defines the classical $(I, J)$ invariant resolvent cubic (`Polynomial.quarticResolventCubic`, `Polynomial.quarticPolyResolventCubic`) and the depressed Ferrari--Euler resolvent cubic (`Polynomial.ferrariResolventCubic`), proves their cubic discriminant formulas, affine change-of-variable equivalence, and Euler--Cayley root-pairing factorizations, and establishes Tschirnhaus depression and Ferrari's factorization of depressed monic quartics into pairs of monic quadratics.

**Main declarations**

- `Polynomial.quarticResolventCubic`, `Polynomial.quarticPolyResolventCubic`, `Polynomial.ferrariResolventCubic`
- `Polynomial.discr_quarticResolventCubic`, `Polynomial.discr_quarticPolyResolventCubic`, `Polynomial.discr_ferrariResolventCubic`, `Polynomial.comp_toPoly_quarticResolventCubic_depressed`
- `Polynomial.toPoly_quarticResolventCubic_of_roots`, `Polynomial.toPoly_quarticPolyResolventCubic_C_mul_prod_X_sub_C`, `Polynomial.toPoly_quarticPolyResolventCubic_prod_X_sub_C`
- `Polynomial.mul_four_sq_depressed_quartic_eq`, `Polynomial.monic_quartic_comp_X_sub_C_quarter`, `Polynomial.depressed_quartic_eq_mul_quadratics_of_ferrari_root`, `Polynomial.exists_ne_zero_eval_sq_ferrariResolventCubic_eq_zero`, `Polynomial.exists_depressed_quartic_eq_mul_monic_quadratics`

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*


### Real Cubic Polynomials: Factorization, Root Multiplicities, and Sign Criteria

`PaperLib.Algebra.Polynomial.RealCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/RealCubic.lean) · 22 public theorems · 0 definitions · 759 lines

This module develops real-cubic root existence, complex-conjugate versus split-real factorization, discriminant-sign root cardinality classifications, critical-point interleaving, positive-root sign criteria, and repeated-root factorizations on `PaperLib.Algebra.Polynomial.CubicRoot` and `PaperLib.Algebra.Polynomial.QuadCubicClosed`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- **Existence and complex–real factorization**: `Polynomial.cubicRootSet_real_nonempty`, `Polynomial.cubicDisc_eq_of_conj_roots`, `Polynomial.cubicPoly_factorization_dichotomy`.
- **Root cardinality classification by discriminant sign**: `Polynomial.ncard_cubicRootSet_real_eq_three_iff`, `Polynomial.ncard_cubicRootSet_real_eq_two_iff`, `Polynomial.ncard_cubicRootSet_real_eq_one_iff`, `Polynomial.existsUnique_mem_cubicRootSet_of_cubicDisc_neg`.
- **Ordered roots and critical-point separation**: `Polynomial.exists_ordered_roots_of_cubicDisc_pos`, `Polynomial.b_sq_sub_three_mul_pos_of_cubicDisc_pos`, `Polynomial.critical_points_sep_of_ordered_roots`, `Polynomial.exists_ordered_roots_and_critical_points_of_cubicDisc_pos`.
- **Positivity criteria and repeated-root factorizations**: `Polynomial.exists_pos_mem_cubicRootSet_of_pos_of_neg`, `Polynomial.pos_of_mem_cubicRootSet_of_cubicDisc_neg`, `Polynomial.pos_of_mem_cubicRootSet_of_alternating`, `Polynomial.cubicPoly_eq_double_root_of_cubicDisc_eq_zero`, `Polynomial.double_root_simple_pos_of_pos_of_neg`, `Polynomial.cubicPoly_eq_triple_root_of_eq_zero`.
- **Concrete multiplicity and sign witnesses**: `Polynomial.real_cubic_witness_three_roots`, `Polynomial.real_cubic_witness_neg_disc`, `Polynomial.real_cubic_witness_double_root`, `Polynomial.real_cubic_witness_triple_root`, `Polynomial.real_cubic_witness_pos_root`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Real Non-Negative and Strictly Positive Quadratic Polynomial Factorizations

`PaperLib.Algebra.Polynomial.RealNonnegative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/RealNonnegative.lean) · 86 public theorems · 5 definitions · 918 lines

Flags: 1 formalization caveat

This module develops the existence and multiset uniqueness theory for quadratic factorizations of monic pointwise non-negative and monic strictly positive real polynomials in `ℝ[X]`:

1. **Pointwise Non-Negative and Strictly Positive Real Polynomials**: `Polynomial.IsNonnegRealPoly` and `Polynomial.IsPosRealPoly`, their algebraic closure under addition, multiplication, powers, and multiset products, positivity of the leading coefficient, evenness of `natDegree` and of every real `rootMultiplicity`, and factor-cancellation rules.
2. **Monic Non-Negative and Monic Irreducible Real Quadratics**: `Polynomial.IsMonicNonnegQuadratic` and `Polynomial.IsMonicIrreducibleQuadratic`, completed-square and discriminant `TFAE` characterizations, and the dichotomy into monic irreducible quadratics versus squared linear factors `(X - C r) ^ 2`.
3. **Unique Multiset Quadratic Factorizations**: existence and multiset uniqueness of factorizations into monic non-negative real quadratics (`Polynomial.monic_and_isNonnegRealPoly_iff_exists_multiset_quadratic`, `Polynomial.existsUnique_multiset_monic_nonneg_quadratic`, `Polynomial.monicNonnegQuadraticFactors`) and into monic irreducible real quadratics for strictly positive monic polynomials.

**Main declarations**

- `Polynomial.IsNonnegRealPoly`, `Polynomial.IsPosRealPoly`: pointwise non-negative and strictly positive real polynomials.
- `Polynomial.IsNonnegRealPoly.even_natDegree`, `Polynomial.IsNonnegRealPoly.even_rootMultiplicity`: even degree and even real-root multiplicity of pointwise non-negative real polynomials.
- `Polynomial.IsMonicNonnegQuadratic`, `Polynomial.IsMonicIrreducibleQuadratic`, `Polynomial.isMonicNonnegQuadratic_tfae`, `Polynomial.isMonicIrreducibleQuadratic_tfae`, `Polynomial.IsMonicNonnegQuadratic.irreducible_or_existsUnique_eq_X_sub_C_sq`: characterizations and dichotomy for monic real quadratics.
- `Polynomial.monic_and_isNonnegRealPoly_iff_exists_multiset_quadratic`, `Polynomial.existsUnique_multiset_monic_nonneg_quadratic`, `Polynomial.monic_and_isPosRealPoly_iff_exists_multiset_irreducible_quadratic`, `Polynomial.existsUnique_multiset_monic_irreducible_quadratic`, `Polynomial.monicNonnegQuadraticFactors`: unique multiset quadratic factorizations for monic non-negative and monic strictly positive real polynomials.

**Sources**: [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Powers & Reznick 2000](https://doi.org/10.1090/s0002-9947-00-02595-2), *Polynomials that are positive on an interval*


### Root-Count Parity on Open Intervals over Real Closed Fields

`PaperLib.Algebra.Polynomial.RealRootParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/RealRootParity.lean) · 7 public theorems · 1 definitions · 187 lines

This module defines the multiplicity-counted root count of a univariate polynomial on an open interval `(a, b)` over an ordered real closed field and proves under standard Lean axioms that when `p.eval a * p.eval b ≠ 0`, the number of roots of `p` in `(a, b)` counted with multiplicity is even if and only if `0 < p.eval a * p.eval b` (and odd if and only if `p.eval a * p.eval b < 0`).

**Main definitions**

- `PaperLib.Polynomial.rootCountIoo`: number of roots of `p : R[X]` strictly inside `(a, b)`, counted with multiplicity (`p.roots.countP (fun x ↦ a < x ∧ x < b)`).

**Main results**

- `PaperLib.Polynomial.rootCountIoo_mul`: additivity of `rootCountIoo` on nonzero products.
- `PaperLib.Polynomial.rootCountIoo_eq_zero_iff`: `rootCountIoo p a b = 0` for `p ≠ 0` iff `p` has no roots in `Set.Ioo a b`.
- `PaperLib.Polynomial.even_rootCountIoo_iff_mul_pos`: for `a < b` and `p.eval a * p.eval b ≠ 0`, `Even (rootCountIoo p a b) ↔ 0 < p.eval a * p.eval b`.
- `PaperLib.Polynomial.odd_rootCountIoo_iff_mul_neg`: for `a < b` and `p.eval a * p.eval b ≠ 0`, `Odd (rootCountIoo p a b) ↔ p.eval a * p.eval b < 0`.

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*


### Resultant Reduction, Chebyshev Trace Representation, and Cafure--Cesaratto Irreducibility

`PaperLib.Algebra.Polynomial.ReciprocalIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/ReciprocalIrreducibility.lean) · 24 public theorems · 1 definitions · 845 lines

This module extends `PaperLib.Algebra.Polynomial.SelfReciprocal` and `PaperLib.Algebra.Polynomial.JoukowskyLift` with Euclidean resultant reduction, symmetric Chebyshev / Vieta--Lucas representations of the Joukowsky reciprocal trace, the Cafure--Cesaratto irreducibility criterion for general (possibly non-monic) primitive self-reciprocal integer polynomials, and the reversed Eisenstein irreducibility criterion.

**Main declarations**

- `Polynomial.resultant_add_mul_of_natDegree_le`, `Polynomial.resultant_add_mul_field`: Euclidean reduction formulas for `Polynomial.resultant` over commutative rings and fields, with positive non-vacuity witnesses `Polynomial.resultant_add_mul_witness_int` and `Polynomial.resultant_add_mul_field_witness_rat`.
- `Polynomial.reciprocalLift_one_eq_X_pow`, `Polynomial.reciprocalLift_chebyshevC`, `Polynomial.reciprocalTrace_eq_sum_chebyshevC`, `Polynomial.reciprocalTrace_eq_sum_chebyshevT`, `Polynomial.reciprocalTrace_eq_sum_chebyshevT_rat`: Vieta--Lucas `Chebyshev.C` and Chebyshev `Chebyshev.T` representations of `Polynomial.reciprocalLift` and `Polynomial.reciprocalTrace`.
- `Polynomial.IsPrimitive.reciprocalTrace`, `Polynomial.IsSelfReciprocal.irreducible_of_irreducible_reciprocalTrace`, `Polynomial.IsSelfReciprocal.irreducible_map_rat_of_irreducible_reciprocalTrace`: preservation of primitivity under `Polynomial.reciprocalTrace` and the Cafure--Cesaratto irreducibility criterion over `ℤ` and `ℚ`.
- `Polynomial.IsReversedEisensteinAt`, `Polynomial.isReversedEisensteinAt_def`, `Polynomial.isReversedEisensteinAt_iff`, `Polynomial.IsReversedEisensteinAt.reverse_isEisensteinAt`, `Polynomial.isReversedEisensteinAt_iff_reverse_isEisensteinAt`, `Polynomial.IsReversedEisensteinAt.irreducible`, `Polynomial.irreducible_map_rat_of_reversed_eisenstein`: reversed Eisenstein predicate, reversal bridge to `Polynomial.IsEisensteinAt`, and irreducibility over domains and `ℚ`.
- `Polynomial.irreducible_three_X_sq_add_two_X_add_three_rat`, `Polynomial.not_irreducible_two_X_sq_add_five_X_add_two_witness`: non-monic positive witness and square-obstruction sharpness negative witness.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Meyn 1990](https://doi.org/10.1007/bf01810846), *On the construction of irreducible self-reciprocal polynomials over finite fields*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*


### Fixed-Degree Reciprocal Polynomials, Graded Reciprocity, and Nilpotent Perturbation Series

`PaperLib.Algebra.Polynomial.ReciprocalSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/ReciprocalSeries.lean) · 74 public theorems · 4 definitions · 770 lines

This module develops fixed-degree palindromic polynomials `Polynomial.IsReciprocalAt`, graded-reciprocal bivariate polynomials `Polynomial.IsGradedReciprocal`, and the nilpotent-perturbation denominator-clearing polynomial `Polynomial.nilpotentNum` for power series `∑_{n ≥ 1} [s^g](h(s)^n) t^n`.

**Main declarations**

- `Polynomial.IsReciprocalAt`: fixed-degree palindromic predicate `f.natDegree ≤ d ∧ ∀ k ≤ d, f.coeff k = f.coeff (d - k)`, with `_def`, `_iff`, `isReciprocalAt_iff_reflect`, `isReciprocalAt_iff_coeff_eq_ite`, bridge to `Polynomial.IsSelfReciprocal`, algebraic closure under `+`, `-`, `•`, `*`, `^`, `∏`, `map`, monomial shifts, `divX`, and functional equations on units and semifields.
- `Polynomial.IsGradedReciprocal`: graded-reciprocal predicate on `(Polynomial R)[X]` of weight `w : ℕ` (`∀ j, (P.coeff j).IsReciprocalAt (w * j)`), closed under ring operations, powers, finite products, and `divX` extraction.
- `Polynomial.nilpotentNum`: explicit numerator polynomial of degree `≤ g - 1` clearing the denominator `(1 - χ t)^(g + 1)` of `∑_{n ≥ 1} [s^g](h(s)^n) t^n` for `1 ≤ g`, via `Polynomial.one_sub_const_mul_X_pow_mul_powCoeffSeries`.
- `Polynomial.isReciprocalAt_coeff_nilpotentNum`: graded reciprocity preservation through `Polynomial.nilpotentNum` over `PowerSeries R[X]`.
- Non-vacuity, non-tautology, and sharpness witnesses over nontrivial semirings, rings, and `ℤ`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*


### Resultants, Discriminants, and Frobenius Trinomial Expansions

`PaperLib.Algebra.Polynomial.ResultantDivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/ResultantDivision.lean) · 4 public theorems · 0 definitions · 161 lines

This module develops general polynomial resultant identities under Euclidean division and polynomial splitting, relates the discriminant of a monic polynomial to the resultant with its derivative, and establishes a Frobenius-type prime-power binomial expansion for integer trinomials.

**Main results**

- `Polynomial.resultant_eq_pow_mul_resultant_rem`: reduction of a Sylvester resultant under Euclidean division `f = g * q + r`.
- `Polynomial.resultant_eq_pow_mul_prod_eval`: root-product formula for `f.resultant g` when `g` splits over an integral domain.
- `Polynomial.discr_eq_neg_one_pow_mul_resultant_deriv`: discriminant of a monic polynomial in terms of the resultant of its derivative.
- `Polynomial.trinomial_comp_X_pow_prime_pow`: Frobenius prime-power expansion for integer trinomials.
- All results are proved under standard Lean axioms.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, Varieties, and Algorithms: An Introduction to Computational Algebraic Geometry and Commutative Algebra*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Monic Remainder Rigidity and Noncommutative Right Polynomial Division

`PaperLib.Algebra.Polynomial.RightDivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/RightDivision.lean) · 66 public theorems · 4 definitions · 708 lines

This module develops two foundational polynomial division structures over general (possibly noncommutative or zero-divisor) rings, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Monic Remainder Rigidity and Truncated Polynomials**: low-degree remainder uniqueness and quotient–remainder rigidity modulo an arbitrary monic polynomial `E : R[X]`, order-`d` truncated polynomials `PaperLib.Polynomial.truncRemainder`, order-`d` monic polynomials with prescribed lower coefficients `PaperLib.Polynomial.monicOfLowerCoeff`, and their Euclidean modular reductions.
2. **Opposite Polynomial Ring Isomorphism, Noncommutative Evaluation, and Right Monic Division**: degree and monicity transport across the canonical opposite-ring isomorphism `Polynomial.opRingEquiv` (`R[X]ᵐᵒᵖ ≃+* Rᵐᵒᵖ[X]`), noncommutative product evaluation rules for commuting/central right factors (`eval_mul_of_commute`, `eval_mul_map_algebraMap`) and unique linear roots, right Euclidean division `PaperLib.Polynomial.divByMonicRight` and `PaperLib.Polynomial.modByMonicRight`, and the noncommutative right Bézout remainder and right root-factor theorems modulo `X - C a`.

**Main definitions**

- `PaperLib.Polynomial.truncRemainder`, `PaperLib.Polynomial.monicOfLowerCoeff`: order-`d` truncated polynomials and monic degree-`d` polynomials with prescribed lower-order coefficients.
- `PaperLib.Polynomial.divByMonicRight`, `PaperLib.Polynomial.modByMonicRight`: right Euclidean quotient and remainder by a monic polynomial over an arbitrary associative ring.

**Main results**

- `PaperLib.Polynomial.Monic.eq_zero_of_mul_left_degree_lt`, `PaperLib.Polynomial.Monic.eq_zero_of_mul_right_degree_lt`, `PaperLib.Polynomial.Monic.eq_zero_of_sub_eq_mul_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_of_sub_eq_mul_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_zero_of_sub_eq_mul_right_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_of_sub_eq_mul_right_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_zero_of_sub_eq_mul_of_natDegree_lt`, `PaperLib.Polynomial.Monic.eq_of_sub_eq_mul_of_natDegree_lt`, `PaperLib.Polynomial.Monic.eq_left_of_mul_add_eq_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_right_of_mul_add_eq_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_left_of_mul_right_add_eq_of_degree_lt`, `PaperLib.Polynomial.Monic.eq_right_of_mul_right_add_eq_of_degree_lt`: low-degree vanishing and quotient–remainder uniqueness modulo a monic polynomial.
- `PaperLib.Polynomial.truncRemainder_eq_modByMonic_X_pow`, `PaperLib.Polynomial.X_pow_modByMonic_monicOfLowerCoeff`, `PaperLib.Polynomial.truncRemainder_modByMonic_monicOfLowerCoeff`: modular reduction identities for truncated remainders and `monicOfLowerCoeff`.
- `PaperLib.Polynomial.coeff_opRingEquiv_symm`, `PaperLib.Polynomial.degree_opRingEquiv`, `PaperLib.Polynomial.monic_opRingEquiv_iff`: inverse coefficient, degree, and monicity lemmas for `Polynomial.opRingEquiv` (`R[X]ᵐᵒᵖ ≃+* Rᵐᵒᵖ[X]`).
- `PaperLib.Polynomial.eval_linear_unit_eq_zero_iff`, `PaperLib.Polynomial.existsUnique_eval_linear_eq_zero`, `PaperLib.Polynomial.eval_mul_of_commute`, `PaperLib.Polynomial.eval_mul_map_algebraMap`: noncommutative linear root uniqueness and product rules for `Polynomial.eval` with commuting or central right factors.
- `PaperLib.Polynomial.divByMonicRight_mul_add_modByMonicRight`, `PaperLib.Polynomial.modByMonicRight_eq_zero_iff_exists_mul`, `PaperLib.Polynomial.modByMonicRight_X_sub_C`, `PaperLib.Polynomial.existsUnique_mul_X_sub_C_add_C`, `PaperLib.Polynomial.exists_mul_X_sub_C_iff_eval_eq_zero`: right monic Euclidean division, the right Bézout remainder theorem, unique linear right division, and the noncommutative right factor theorem.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*


### Hurwitz Stability, Routh--Hurwitz Criteria, and Univariate Slope Bounds

`PaperLib.Algebra.Polynomial.RouthHurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/RouthHurwitz.lean) · 30 public theorems · 2 definitions · 1,419 lines

Flags: 1 formalization caveat

This module defines univariate Hurwitz stability `PaperLib.Polynomial.IsHurwitz` for polynomials `p : 𝕜[X]` over an arbitrary commutative `ℂ`-algebra `𝕜` (meaning `p ≠ 0` and every root of `p.map (algebraMap 𝕜 ℂ)` lies in the open left half-plane `{z : ℂ | z.re < 0}`), establishes scaling, multiplicative, and Gauss--Lucas derivative closure, proves strict coefficient positivity for real Hurwitz polynomials, proves the classical Routh--Hurwitz coefficient criteria in degrees $1$ through $4$, and proves Gurvits's univariate real-rooted derivative-to-slope inequality and its sharp equality characterization (`PaperLib.Polynomial.posRaySlopeInf`).

**Main definitions**

- `PaperLib.Polynomial.IsHurwitz`: Hurwitz stability for `p : 𝕜[X]` over a `ℂ`-algebra `𝕜`.
- `PaperLib.Polynomial.posRaySlopeInf`: infimum $\inf_{t > 0} Q(t) / t$ along the positive real ray.

**Main results**

- `PaperLib.Polynomial.isHurwitz_iff`, `PaperLib.Polynomial.isHurwitz_iff_forall_eval_ne_zero`, `PaperLib.Polynomial.isHurwitz_complex_iff`, `PaperLib.Polynomial.isHurwitz_map_complex_iff`, `PaperLib.Polynomial.isHurwitz_iff_roots_re_neg`: characterizations of Hurwitz stability.
- `PaperLib.Polynomial.isHurwitz_C`, `PaperLib.Polynomial.isHurwitz_C_mul`, `PaperLib.Polynomial.IsHurwitz.mul`, `PaperLib.Polynomial.isHurwitz_mul_iff`, `PaperLib.Polynomial.IsHurwitz.pow`: algebraic closure properties.
- `PaperLib.Polynomial.IsHurwitz.derivative`, `PaperLib.Polynomial.IsHurwitz.derivative_eq_zero_or_isHurwitz`, `PaperLib.Polynomial.IsHurwitz.coeff_pos`, `PaperLib.Polynomial.IsHurwitz.coeff_pos_of_map_real`: Gauss--Lucas derivative closure and strict coefficient positivity of real Hurwitz polynomials.
- `PaperLib.Polynomial.isHurwitz_X_add_C_iff`, `PaperLib.Polynomial.isHurwitz_linear_iff`, `PaperLib.Polynomial.isHurwitz_quadratic_iff`, `PaperLib.Polynomial.isHurwitz_cubic_iff`, `PaperLib.Polynomial.isHurwitz_quartic_iff`: classical Routh--Hurwitz stability criteria in degrees $1$, $2$, $3$, and $4$.
- `PaperLib.Polynomial.coeff_one_ge_pow_mul_posRaySlopeInf`, `PaperLib.Polynomial.coeff_one_eq_pow_mul_posRaySlopeInf_iff`, `PaperLib.Polynomial.coeff_one_eq_pow_mul_posRaySlopeInf_iff_of_pos`: Gurvits's univariate real-rooted derivative-to-slope inequality and equality characterization.

**Literature-linked results**

- *theorem, exact match* — Gauss–Lucas derivative closure for Hurwitz polynomials, strict coefficient positivity, and Gurvits's univariate derivative-to-slope inequality with sharp equality characterization. (11 declarations; Marden 1949; Gurvits 2006)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*; [Hurwitz 1895](https://doi.org/10.1007/bf01446812), *Ueber die Bedingungen, unter welchen eine Gleichung nur Wurzeln mit negativen reellen Theilen besitzt*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*


### Exact Descartes' Rule of Signs and Derivative Sign Variations for Split Polynomials

`PaperLib.Algebra.Polynomial.RuleOfSigns` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/RuleOfSigns.lean) · 50 public theorems · 1 definitions · 942 lines

This module extends `Mathlib.Algebra.Polynomial.RuleOfSigns`, `TauCeti.Data.List.SignVariations`, and `TauCeti.Algebra.Polynomial.Taylor` with the variation–reflection bound, exact Descartes' rule of signs for split univariate polynomials, the ascending coefficient-list and leading-zero-count root-signature formula, and exact shifted root counting via iterated derivatives over linearly ordered strict ordered commutative rings.

**Main declarations**

- `List.leadingZeroCount`, `List.leadingZeroCount_def`, `List.leadingZeroCount_nil`, `List.leadingZeroCount_zero_cons`, `List.leadingZeroCount_cons_of_ne_zero`, `List.leadingZeroCount_map_sign`: number of leading zeros of a list in a linearly ordered type with zero (without requiring `DecidableEq`).
- `Polynomial.signVariations_add_signVariations_comp_neg_X_le`, `Polynomial.signVariations_add_signVariations_comp_neg_X_le_natDegree`: the variation–reflection bound `P.signVariations + (P.comp (-X)).signVariations ≤ P.natDegree - P.natTrailingDegree`.
- `Polynomial.roots_countP_neg_eq_pos_comp_neg_X`, `Polynomial.roots_countP_neg_le_signVariations_comp_neg_X`: negative-root count identity and Descartes' upper bound for negative roots.
- `Polynomial.roots_countP_pos_eq_signVariations_of_card_roots`, `Polynomial.roots_countP_neg_eq_signVariations_comp_neg_X_of_card_roots`, `Polynomial.roots_countP_pos_eq_signVariations_of_splits`, `Polynomial.roots_countP_neg_eq_signVariations_comp_neg_X_of_splits`: exact Descartes' rule of signs for positive and negative roots of split polynomials.
- `Polynomial.signVariations_eq_signVariations_ofFn_append_one`, `Polynomial.leadingZeroCount_ofFn_append_one`, `Polynomial.roots_countP_pos_sub_countP_neg_eq_of_card_roots`, `Polynomial.roots_countP_pos_sub_countP_neg_eq_of_splits`: ascending coefficient-sign list, leading-zero multiplicity at `0`, and monic split root-signature identity.
- `Polynomial.roots_taylor`, `Polynomial.splits_taylor_iff`, `Polynomial.sign_eval_iterate_derivative_eq_sign_coeff_taylor`, `Polynomial.roots_countP_gt_eq_signVariations_of_card_roots`, `Polynomial.roots_countP_gt_eq_signVariations_of_splits`, `Polynomial.roots_countP_lt_eq_signVariations_of_card_roots`, `Polynomial.roots_countP_lt_eq_signVariations_of_splits`, `Polynomial.leadingZeroCount_iterate_derivative_eq_count_roots`: exact shifted root counting and root-multiplicity extraction via iterated formal derivatives.
- `Polynomial.split_quartic_witness_int`, `Polynomial.split_quartic_deriv_signVariations_witness_int`, `Polynomial.not_splits_quadratic_signVariations_witness`, `Polynomial.strict_signVariations_reflection_bound_witness`: concrete split polynomial witnesses and sharpness counterexamples.

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*


### Schinzel Composition Reducibility for Integer Polynomials

`PaperLib.Algebra.Polynomial.SchinzelComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SchinzelComposition.lean) · 7 public theorems · 0 definitions · 827 lines

This module proves Schinzel's composition reducibility theorem for integer polynomials of degree larger than two completely under standard Lean axioms, together with Taylor coefficient-positivity translations, an explicit universal cubic identity, and sharpness counterexamples at degrees two and one.

**Main declarations**

- `Polynomial.schinzel_lemma_ten`: Schinzel's composition reducibility theorem for integer polynomials of degree $d > 2$ with strictly positive coefficients.
- `Polynomial.exists_pos_coeff_comp_X_add_C`: any integer polynomial with positive leading coefficient has strictly positive coefficients after translating by $X + m$ for all sufficiently large $m \in \mathbb{N}$.
- `Polynomial.exists_comp_dvd_of_two_lt_natDegree`: constructive extension of Schinzel's composition reducibility to arbitrary $f \in \mathbb{Z}[X]$ of degree $d > 2$ with positive leading coefficient.
- `Polynomial.exists_proper_factor_comp_of_two_lt_natDegree`: existence of a proper nonconstant factor $g \mid f(h(X))$ in $\mathbb{Z}[X]$ whenever $\deg f > 2$ and the leading coefficient of $f$ is positive.
- `Polynomial.exists_comp_dvd_of_natDegree_eq_three`: explicit universal cubic factorization for every $f \in \mathbb{Z}[X]$ with `f.natDegree = 3` and `0 < f.leadingCoeff`.
- `Polynomial.not_exists_proper_factor_comp_X_sq_add_X_add_one`: sharpness counterexample at $d = 2$ showing that $f = X^2 + X + 1$ has strictly positive coefficients yet $(X^2 + X + 1) \circ h$ has no proper nonconstant factor in $\mathbb{Z}[X]$ for any linear $h \in \mathbb{Z}[X]$.
- `Polynomial.not_exists_comp_dvd_X_add_one`: sharpness counterexample at $d = 1$ showing that $f = X + 1$ has strictly positive coefficients yet admits no degree-$0$ polynomial $h \in \mathbb{Z}[X]$ with positive leading coefficient and degree-$1$ divisor of $(X + 1) \circ h$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Ritt 1922](https://doi.org/10.1090/s0002-9947-1922-1501189-9), *Prime and Composite Polynomials*


### Schur--Cohn Stability Criteria for Low-Degree Real Polynomials

`PaperLib.Algebra.Polynomial.SchurCohn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SchurCohn.lean) · 26 public theorems · 6 definitions · 775 lines

This module defines Schur stability `Polynomial.IsSchur` for univariate polynomials over `ℝ` (meaning `p ≠ 0` and every complex root of `p.map (algebraMap ℝ ℂ)` lies in the open unit disk `{z : ℂ | ‖z‖ < 1}`), constructs the Cayley/Möbius transform `Polynomial.hurwitzCayleyTransform` mapping the open unit disk onto the open left half-plane, defines the Schur--Cohn triangular and Hankel matrices and determinants (`Polynomial.schurCohnUpperMatrix`, `Polynomial.schurCohnHankelMatrix`, `Polynomial.schurCohnDetPlus`, `Polynomial.schurCohnDetMinus`), proves the explicit Schur--Cohn coefficient criteria for monic polynomials of degrees $1, 2, 3, 4$, and connects discrete-time matrix Schur stability (`Matrix.IsSchurStable`) to the Schur stability of characteristic polynomials.

**Main declarations**

- `Polynomial.IsSchur`, `Polynomial.isSchur_iff`
- `Polynomial.hurwitzCayleyTransform`, `Polynomial.hurwitzCayleyTransform_def`, `Polynomial.eval_map_hurwitzCayleyTransform`, `Polynomial.eval_hurwitzCayleyTransform_one`, `Polynomial.coeff_hurwitzCayleyTransform_self`, `Polynomial.isSchur_iff_isHurwitz_hurwitzCayleyTransform`
- `Polynomial.schurCohnUpperMatrix`, `Polynomial.schurCohnUpperMatrix_def`, `Polynomial.schurCohnUpperMatrix_apply`, `Polynomial.schurCohnHankelMatrix`, `Polynomial.schurCohnHankelMatrix_def`, `Polynomial.schurCohnHankelMatrix_apply`, `Polynomial.schurCohnDetPlus`, `Polynomial.schurCohnDetPlus_def`, `Polynomial.schurCohnDetMinus`, `Polynomial.schurCohnDetMinus_def`, `Polynomial.schurCohnDetPlus_one`, `Polynomial.schurCohnDetMinus_one`, `Polynomial.schurCohnDetPlus_two`, `Polynomial.schurCohnDetMinus_two`, `Polynomial.schurCohnDetPlus_three`, `Polynomial.schurCohnDetMinus_three`
- `Polynomial.schurCohn_deg1_iff`, `Polynomial.schurCohn_deg2_iff`, `Polynomial.schurCohn_deg3_iff`, `Polynomial.schurCohn_deg4_iff`
- `Matrix.isSchurStable_iff_forall_charpoly_root_norm_lt_one`, `Matrix.isSchurStable_iff_isSchur_charpoly`, `Matrix.isSchurStable_fin3_iff_charpoly`, `Matrix.isSchurStable_fin4_iff_charpoly`

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Schur 1917](https://doi.org/10.1515/crll.1917.147.205), *Über Potenzreihen, die im Innern des Einheitskreises beschränkt sind.*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*


### General Schur--Cohn Stability Criterion for Real Polynomials

`PaperLib.Algebra.Polynomial.SchurCohnCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SchurCohnCriterion.lean) · 16 public theorems · 3 definitions · 1,183 lines

This module proves the general degree-$n$ Schur--Cohn stability criterion for monic real polynomials (`Polynomial.schurCohn_criterion`, `Polynomial.schurCohn_even_iff`, `Polynomial.schurCohn_odd_iff`) via the degree-reducing Schur--Cohn step transformation `Polynomial.schurCohnStep`, links the general determinant criteria to the explicit degree-$1$ through degree-$4$ criteria (`Polynomial.schurCohn_deg1_iff_det` through `Polynomial.schurCohn_deg4_iff_det`), and characterizes Schur stability of arbitrary $n \times n$ real matrices via the Schur--Cohn determinants of their characteristic polynomials (`Matrix.isSchurStable_iff_schurCohn`).

**Main declarations**

- `Polynomial.schurCohnStep`, `Polynomial.schurCohnStep_def`, `Polynomial.isSchur_iff_schurCohnStep`, `Polynomial.schurCohnDetPlus_schurCohnStep`, `Polynomial.schurCohnDetMinus_schurCohnStep`
- `Polynomial.schurCohn_criterion`, `Polynomial.schurCohn_even_iff`, `Polynomial.schurCohn_odd_iff`
- `Polynomial.schurCohnDetPlus_deg3`, `Polynomial.schurCohnDetMinus_deg3`, `Polynomial.schurCohnDetPlus_deg4`, `Polynomial.schurCohnDetMinus_deg4`, `Polynomial.schurCohn_deg1_iff_det`, `Polynomial.schurCohn_deg2_iff_det`, `Polynomial.schurCohn_deg3_iff_det`, `Polynomial.schurCohn_deg4_iff_det`
- `Matrix.isSchurStable_iff_schurCohn`

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Schur 1917](https://doi.org/10.1515/crll.1917.147.205), *Über Potenzreihen, die im Innern des Einheitskreises beschränkt sind.*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*


### The Schur–Cohn Transformation and Root-Counting Test

`PaperLib.Algebra.Polynomial.SchurCohnExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SchurCohnExt.lean) · 34 public theorems · 4 definitions · 836 lines

This module formalizes the classical Schur–Cohn reciprocal adjoint transformation and the four-part Schur–Cohn root-counting test for complex polynomials `p : ℂ[X]`, following I. Schur (*J. Reine Angew. Math.* 147 (1917), 205–232) and M. Marden (*The Geometry of the Zeros of a Polynomial in a Complex Variable*, AMS Mathematical Surveys No. 3, 1949), under standard Lean axioms.

**Main definitions**

- `Polynomial.conjReciprocal`: the degree-`n` conjugate-reciprocal polynomial `p^*`.
- `Polynomial.schurTransform`: the degree-`n` Schur–Cohn transform `T_n(p)`.
- `Polynomial.cardRootsInUnitDisk`: multiplicity-counted number of roots of `p` with `‖z‖ < 1`.
- `Polynomial.cardRootsOutsideUnitDisk`: multiplicity-counted number of roots in `{z | 1 < ‖z‖}`.

**Main results**

- `Polynomial.eval_conjReciprocal_eq_zero_iff`, `Polynomial.cardRootsInUnitDisk_conjReciprocal`, `Polynomial.cardRootsOutsideUnitDisk_conjReciprocal`: Part 1 (unit-circle inversion bijection between roots of `p` and roots of `p^*`, preserving multiplicities).
- `Polynomial.eval_conjReciprocal_eq_zero_iff_of_norm_eq_one`, `Polynomial.eval_schurTransform_eq_zero_iff_of_norm_eq_one`: Part 2 (agreement of unit-circle zeros of `p`, `p^*`, and `T_n(p)` when `T_n(p)(0) ≠ 0`).
- `Polynomial.cardRootsInUnitDisk_schurTransform_of_pos`: Part 3 (when `‖p.coeff n‖ < ‖p.eval 0‖`, `T_n(p)` is nonzero and has the same number of roots inside the open unit disk as `p`).
- `Polynomial.cardRootsInUnitDisk_schurTransform_of_neg`, `Polynomial.cardRootsInUnitDisk_schurTransform_of_neg_eq_outside`: Part 4 (when `‖p.eval 0‖ < ‖p.coeff n‖`, `T_n(p)` is nonzero and has the same number of roots inside the open unit disk as `p^*`, which equals the number of roots of `p` outside the closed unit disk when `p.natDegree = n`).
- Concrete degree-2 example and sharpness witness `2 * X - 1` demonstrating why Part 4 counts roots inside the unit disk rather than outside.

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Heinig & Rost 1984](https://doi.org/10.1007/978-3-0348-6241-7), *Algebraic Methods for Toeplitz-like Matrices and Operators*; [Schur 1917](https://doi.org/10.1515/crll.1917.147.205), *Über Potenzreihen, die im Innern des Einheitskreises beschränkt sind.*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*


### Self-Reciprocal Polynomials and the Joukowsky Reciprocal Lift and Trace

`PaperLib.Algebra.Polynomial.SelfReciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SelfReciprocal.lean) · 63 public theorems · 4 definitions · 823 lines

This module develops the algebraic theory of self-reciprocal (palindromic) univariate polynomials built on `Polynomial.reverse` (complementing `TauCeti.Algebra.Polynomial.Reverse` and `TauCeti.Algebra.Polynomial.DivX`) together with the `R`-linear Joukowsky reciprocal lift and trace bijection between degree-`m` polynomials and even-degree-`2 * m` self-reciprocal polynomials.

**Main declarations**

- `Polynomial.IsSelfReciprocal`: predicate `p.reverse = p` for self-reciprocal polynomials, with `Polynomial.isSelfReciprocal_iff`, `Polynomial.isSelfReciprocal_iff_coeff`, unit root duality, odd-degree factorization by `X + 1`, and `[Nontrivial R]` positive and negative witnesses.
- `Polynomial.reciprocalLift`: `R`-linear Joukowsky lift sending `Q` to `∑ j ∈ range (m + 1), C (Q.coeff j) * X ^ (m - j) * (X ^ 2 + 1) ^ j`.
- `Polynomial.divXLinearMap`: `R`-linear shift-division map sending `P` to `P.divX`, bridging to `TauCeti.Algebra.Polynomial.DivX` via `Polynomial.divXLinearMap_pow_apply`.
- `Polynomial.reciprocalTrace`: `R`-linear inverse extracting the unique degree-`m` trace polynomial of a degree-`2 * m` self-reciprocal polynomial.
- `Polynomial.reciprocalLift_mul`, `Polynomial.reciprocalLift_pow`: multiplicativity and power compatibility of `Polynomial.reciprocalLift`.
- `Polynomial.reciprocalTrace_reciprocalLift`, `Polynomial.reciprocalLift_reciprocalTrace`, `Polynomial.existsUnique_reciprocalLift_eq`: left/right inversion and uniqueness for the Joukowsky trace bijection.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Meyn 1990](https://doi.org/10.1007/bf01810846), *On the construction of irreducible self-reciprocal polynomials over finite fields*; [Miller 1978](https://doi.org/10.1016/0012-365x(78)90043-2), *Necklaces, symmetries and self-reciprocal polynomials*


### Skew-Reciprocal Polynomials, Integer Newton Power Sums, and Perron Polynomials

`PaperLib.Algebra.Polynomial.SkewReciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SkewReciprocal.lean) · 98 public theorems · 10 definitions · 1,410 lines

Flags: 1 formalization caveat

This module develops four reusable algebraic and analytic tools for univariate polynomials:

1. **Skew-reciprocal polynomials and the skew-Joukowsky lift**: `Polynomial.IsSkewReciprocal n P` encodes $P(x) = (-1)^n x^{2n} P(-x^{-1})$. We prove closure properties, unit-root duality, multiset pairing `(P.map f).roots.map (fun z ↦ -z⁻¹) = (P.map f).roots`, and the lift `Polynomial.skewReciprocalLift` satisfying $P(z) = z^n Q(z - z^{-1})$.
2. **Computable integer Newton power sums**: `Polynomial.intPowerSum` and `Polynomial.coeffPowerSum` / `Polynomial.coeffPowerSums` compute $p_k(P) \in \mathbb{Z}$ in $O(k \cdot \deg P)$ operations and agree with complex root power sums for monic $P$.
3. **Liechti–Strenner power-sum bounds**: $|p_k(P)| \le n (R^k - R^{-k})$ for odd $k$ and $|p_k(P)| \le n (R^k + R^{-k})$ for even $k$ when all roots lie in $\{|z| \le R\}$ ($R \ge 1$).
4. **Polynomial spectral radius and Perron polynomials**: `Polynomial.spectralRadius` and `Polynomial.IsPerronPoly`, with attainment, multiplicativity, IVT lower bounds, and the bridge to `Real.IsPerron` (`PaperLib.NumberTheory.AlgebraicIntegers.PisotSalem`).

**Main declarations**

- `Polynomial.IsSkewReciprocal`, `Polynomial.IsSkewReciprocal.roots_map_neg_inv`, `Polynomial.skewReciprocalLift`, `Polynomial.aeval_skewReciprocalLift`
- `Polynomial.intListDot`, `Polynomial.coeffPowerSumsRev`, `Polynomial.coeffPowerSums`, `Polynomial.coeffPowerSum`, `Polynomial.subLeadingCoeffs`, `Polynomial.intPowerSum`, `Polynomial.intPowerSum_eq_coeffPowerSum`, `Polynomial.rootPowerSum_map_intCast`, `Polynomial.intPowerSum_mul`, `Polynomial.intPowerSum_pow`
- `Polynomial.abs_intPowerSum_le_of_odd`, `Polynomial.abs_intPowerSum_le_of_even`, `Polynomial.abs_intPowerSum_lt_of_odd`, `Polynomial.abs_intPowerSum_lt_of_even`
- `Polynomial.spectralRadius`, `Polynomial.IsPerronPoly`, `Polynomial.IsPerronPoly.isPerron_spectralRadius`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Boyd 1980](https://doi.org/10.4153/cmb-1981-069-5), *Speculations Concerning the Range of Mahler's Measure*


### Dickson Composition Law and Bilu--Tichy Standard Polynomial Pairs

`PaperLib.Algebra.Polynomial.StandardPairs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/StandardPairs.lean) · 29 public theorems · 7 definitions · 489 lines

This module establishes the general multiplicative composition identity $D_{mn}(X, a) = D_m(D_n(X, a), a^n)$ and commuting power-parameter law $D_m(D_n(X, a), a^n) = D_n(D_m(X, a), a^m)$ for first-kind Dickson polynomials over arbitrary commutative rings, and formalizes the five kinds of **Bilu--Tichy standard pairs** over a field $K$ together with symmetry, parametric rational solution identities, low-degree parity and degree obstructions at degrees $2$ and $3$, and concrete $\mathbb{Q}$-witnesses for all five kinds. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Polynomial.IsStandardPairFirstKind`, `Polynomial.IsStandardPairSecondKind`, `Polynomial.IsStandardPairThirdKind`, `Polynomial.IsStandardPairFourthKind`, `Polynomial.IsStandardPairFifthKind`: the five Bilu--Tichy standard-pair predicates over a field $K$.
- `Polynomial.IsBiluTichyStandardPair`: disjunction of the five Bilu--Tichy standard-pair families.
- `Polynomial.standardPairDegree`: maximum degree `max f.natDegree g.natDegree` of a polynomial pair $(f, g) \in K[X]^2$.

**Main results**

- `Polynomial.dickson_one_four`, `Polynomial.dickson_one_mul`, `Polynomial.dickson_one_comp_comm_pow`: explicit quartic expansion, multiplicative composition identity `dickson 1 a (m * n) = (dickson 1 (a ^ n) m).comp (dickson 1 a n)`, and power-parameter commutation for first-kind Dickson polynomials over any commutative ring.
- `Polynomial.eval_thirdKind_parametric`: universal parametric solution identity `D_m(D_n(t, a), a^n) = D_n(D_m(t, a), a^m)` for third-kind pairs.
- `Polynomial.IsStandardPairFirstKind.symm`, `Polynomial.IsStandardPairSecondKind.symm`, `Polynomial.IsStandardPairThirdKind.symm`, `Polynomial.IsStandardPairFourthKind.symm`, `Polynomial.IsStandardPairFifthKind.symm`, `Polynomial.IsBiluTichyStandardPair.symm`, `Polynomial.standardPairDegree_comm`: symmetry of every standard-pair class and degree under swapping `(f, g)`.
- `Polynomial.even_standardPairDegree_of_secondKind`, `Polynomial.even_natDegree_of_fourthKind`, `Polynomial.standardPairDegree_eq_six_of_fifthKind`, `Polynomial.not_standardPair_degree_three_second_fourth_fifth`: degree and parity obstructions ruling out fifth-kind pairs in degrees $2, 3$ and second- and fourth-kind pairs in degree $3$.
- `Polynomial.exists_standardPair_all_five_kinds_rat`: concrete $\mathbb{Q}[X]$ witnesses for all five Bilu--Tichy standard-pair families.

**Sources**: [Lidl, Mullen & Turnwald 1993](https://openalex.org/W7018247461), *Dickson polynomials*


### Computable Bounded-Interval Sturm Root Counting and Sign Certification

`PaperLib.Algebra.Polynomial.SturmInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SturmInterval.lean) · 46 public theorems · 20 definitions · 714 lines

Flags: 4 formalization caveats

Computable `List ℚ` left-hand sign engine (`Polynomial.polyDerivSignLeft`, `Polynomial.polySignVarLeft`) complementing `Polynomial.polyDerivSignRight` and `Polynomial.polySignVarRight` from `PaperLib.NumberTheory.AlgebraicIntegers.RealSturm`, together with exact Sturm distinct-real-root counters and kernel-decidable emptiness, uniqueness, and strict sign certifiers over `ℝ` on `(a, b)`, `(a, b]`, `[a, b)`, and `[a, b]`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Polynomial.polyDerivSignLeft`, `Polynomial.polySignVarLeft`: computable left-hand derivative sign and sign-variation engine for rational coefficient lists.
- `Polynomial.polyDistinctRootCountIoo`, `Polynomial.polyDistinctRootCountIoc`, `Polynomial.polyDistinctRootCountIco`, `Polynomial.polyDistinctRootCountIcc`: computable bounded-interval distinct real root counters.
- `Polynomial.polyNoRootIooBool`, `Polynomial.polyNoRootIocBool`, `Polynomial.polyNoRootIcoBool`, `Polynomial.polyNoRootIccBool`: decidable interval non-vanishing certifiers over `ℝ`.
- `Polynomial.polyUniqueRootIooBool`, `Polynomial.polyUniqueRootIocBool`: decidable interval unique-root certifiers over `ℝ`.
- `Polynomial.polyPosOnIooBool`, `Polynomial.polyPosOnIocBool`, `Polynomial.polyPosOnIcoBool`, `Polynomial.polyPosOnIccBool`, `Polynomial.polyNegOnIooBool`, `Polynomial.polyNegOnIocBool`, `Polynomial.polyNegOnIcoBool`, `Polynomial.polyNegOnIccBool`: decidable strict sign certifiers over `ℝ`.

**Main results**

- `Polynomial.polyDerivSignLeft_eq`, `Polynomial.polySignVarLeft_eq`: agreement of the computable left-hand sign engine with `Polynomial.derivSignLeft` and `TauCeti.Sturm.signVariationsLeft`.
- `Polynomial.ratListToPoly_map_ratOfInt_real`, `Polynomial.eval_ratListToPoly_map_real`: `ℚ`-to-`ℝ` and `ℤ`-to-`ℝ` polynomial and evaluation bridges.
- `Polynomial.polyDistinctRootCountIoo_eq`, `Polynomial.polyDistinctRootCountIoc_eq`, `Polynomial.polyDistinctRootCountIco_eq`, `Polynomial.polyDistinctRootCountIcc_eq`: exact bounded-interval Sturm root counts over `ℝ`.
- `Polynomial.polyNoRootIooBool_eq_true_iff`, `Polynomial.polyNoRootIocBool_eq_true_iff`, `Polynomial.polyNoRootIcoBool_eq_true_iff`, `Polynomial.polyNoRootIccBool_eq_true_iff`, `Polynomial.polyUniqueRootIooBool_eq_true_iff`, `Polynomial.polyUniqueRootIocBool_eq_true_iff`, `Polynomial.polyPosOnIooBool_eq_true_iff`, `Polynomial.polyPosOnIocBool_eq_true_iff`, `Polynomial.polyPosOnIcoBool_eq_true_iff`, `Polynomial.polyPosOnIccBool_eq_true_iff`, `Polynomial.polyNegOnIooBool_eq_true_iff`, `Polynomial.polyNegOnIocBool_eq_true_iff`, `Polynomial.polyNegOnIcoBool_eq_true_iff`, `Polynomial.polyNegOnIccBool_eq_true_iff`: exact soundness and completeness of the Boolean interval certifiers over `ℝ`.
- Concrete `decide` witnesses for `X ^ 2 - 2` and `X ^ 2 - 1`.

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Subproduct Trees and Fast Multipoint Evaluation over Commutative Rings

`PaperLib.Algebra.Polynomial.SubproductTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SubproductTree.lean) · 67 public theorems · 12 definitions · 833 lines

This module formalizes balanced subproduct trees, top-down monic remainder tree traversal, fast multipoint polynomial evaluation, and fast bivariate difference products over an arbitrary commutative ring `R`, following Moenck and Borodin (1972) and von zur Gathen and Gerhard, *Modern Computer Algebra* (3rd edition, Chapter 10), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Polynomial.SubproductTree`: binary tree storing monic subproduct polynomials over a commutative ring `R`, with projections `rootPoly`, `points`, `depth`, functorial pushforward `map`, and multiplicative consistency invariant `IsMultiplicative`.
- `PaperLib.Polynomial.buildSubproductTree`: balanced divide-and-conquer subproduct tree construction over `pts : List R`.
- `PaperLib.Polynomial.remainderTreeEval`, `PaperLib.Polynomial.fastMultipointEval`: top-down monic remainder tree traversal and fast multipoint evaluation `[p.eval a | a ← pts]`.
- `PaperLib.Polynomial.fastBivariateDiffProd`: fast bivariate pairwise difference product `∏_{s ∈ sPts} ∏_{t ∈ tPts} (s - t)` via `buildSubproductTree` and `fastMultipointEval`.
- `PaperLib.Polynomial.buildSubproductTreeDegSum`, `PaperLib.Polynomial.remainderTreeDegSum`: total degree weights of internal multiplications and monic divisions across the tree.

**Main results**

- `PaperLib.Polynomial.monic_rootPoly_buildSubproductTree`, `PaperLib.Polynomial.rootPoly_buildSubproductTree_eq_prod`, `PaperLib.Polynomial.natDegree_rootPoly_buildSubproductTree`: monicity, product factorization, and exact degree of `(buildSubproductTree pts).rootPoly`.
- `PaperLib.Polynomial.fastMultipointEval_eq_map_eval`, `PaperLib.Polynomial.map_fastMultipointEval`: exact agreement of `fastMultipointEval pts p` with `pts.map p.eval` over every commutative ring `R` and naturality under ring homomorphisms.
- `PaperLib.Polynomial.fastBivariateDiffProd_eq_prod`, `PaperLib.Polynomial.fastBivariateDiffProd_eq_zero_of_mem`, `PaperLib.Polynomial.fastBivariateDiffProd_eq_zero_iff`: algebraic product identity and vanishing characterization for `fastBivariateDiffProd`.
- `PaperLib.Polynomial.depth_buildSubproductTree_le`, `PaperLib.Polynomial.buildSubproductTreeDegSum_le_mul_clog`, `PaperLib.Polynomial.remainderTreeDegSum_buildSubproductTree_le_mul_clog`, `PaperLib.Polynomial.buildSubproductTreeDegSum_eq_of_length_eq_pow`: logarithmic tree depth and sharp `|pts| * ⌈log₂ (max |pts| 1)⌉` degree-weight bounds.

**Sources**: [Moenck & Borodin 1972](https://doi.org/10.1109/swat.1972.5), *Fast modular transforms via division*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*


### Symmetric Laurent Polynomials and Unit-Equivalence Rigidity

`PaperLib.Algebra.Polynomial.SymmetricLaurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/SymmetricLaurent.lean) · 64 public theorems · 2 definitions · 638 lines

This module develops evaluation at `T = 1` (`LaurentPolynomial.evalOne`) and inversion symmetry (`LaurentPolynomial.IsSymmetric`, i.e. `invert p = p`) for univariate Laurent polynomials over commutative semirings and commutative rings, together with integral-domain and integer unit-equivalence rigidity (`LaurentPolynomial.LaurentUnitEquiv`) for symmetric Laurent polynomials.

**Main declarations**

- `LaurentPolynomial.evalOne`, `LaurentPolynomial.evalOne_def`, `LaurentPolynomial.evalOne_C`, `LaurentPolynomial.evalOne_T`, `LaurentPolynomial.evalOne_invert`, `LaurentPolynomial.evalOne_eq_sum`: evaluation at `T = 1` as a ring homomorphism `R[T;T⁻¹] →+* R` over a commutative semiring `R`.
- `LaurentPolynomial.IsSymmetric`, `LaurentPolynomial.isSymmetric_iff`, `LaurentPolynomial.coeff_neg_of_isSymmetric`, `LaurentPolynomial.isSymmetric_iff_coeff`, `LaurentPolynomial.isSymmetric_T_iff`: inversion symmetry `invert p = p`, coefficient characterization, closure under ring operations and coefficient maps, Chebyshev/Conway presentations over commutative rings, and symmetric half-sum decomposition.
- `LaurentPolynomial.eq_zero_of_isSymmetric_of_eq_C_mul_T`, `LaurentPolynomial.associated_iff_exists_isUnit_mul_of_isSymmetric`: integral-domain exponent cancellation `k = 0` and unit-scalar characterization of `Associated` for symmetric Laurent polynomials.
- `LaurentPolynomial.LaurentUnitEquiv.of_eq`, `LaurentPolynomial.LaurentUnitEquiv.prod`, `LaurentPolynomial.LaurentUnitEquiv.mul_cancel_left`, `LaurentPolynomial.LaurentUnitEquiv.mul_cancel_right`, `LaurentPolynomial.laurentUnitEquiv_iff_eq_or_eq_neg_of_isSymmetric`, `LaurentPolynomial.laurentUnitEquiv_iff_eq_of_isSymmetric_of_evalOne`, `LaurentPolynomial.laurentUnitEquiv_iff_eq_of_isSymmetric_of_evalOne_eq_one`: unit-equivalence cancellation and normalization rigidity in `ℤ[T;T⁻¹]`.
- `LaurentPolynomial.isSymmetric_trefoilLaurent`, `LaurentPolynomial.evalOne_trefoilLaurent`, `LaurentPolynomial.not_isSymmetric_T_one`, `LaurentPolynomial.exists_isSymmetric_laurentUnitEquiv_neg_ne`, `LaurentPolynomial.exists_isSymmetric_evalOne_zero_laurentUnitEquiv_ne`, `LaurentPolynomial.exists_not_isSymmetric_evalOne_eq_one_laurentUnitEquiv_ne`: nontriviality and hypothesis-sharpness witnesses on `ℤ[T;T⁻¹]`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*; [Goodman, Micchelli, Rodriguez & Seatzu 1997](https://doi.org/10.1023/a:1018915407202), *Spectral factorization of Laurent polynomials*


### Binomial-Weighted Tropical Polynomials and Tropical Descartes Bounds

`PaperLib.Algebra.Polynomial.TropicalDescartes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/TropicalDescartes.lean) · 23 public theorems · 6 definitions · 748 lines

Flags: 1 formalization caveat

This module defines the binomial-weighted tropical polynomial of a real univariate polynomial and its corner locus (weighted tropical variety), establishes continuity, the active-index characterization, finiteness, and corner-count bounds, proves the degree-`n` tropical corner-count inequality `PaperLib.Polynomial.TropicalDescartesAt n` unconditionally for `deg ≤ 2` (with equality and strict-inequality examples), and proves that `PaperLib.Polynomial.TropicalDescartesAt 10` (and hence `∀ n, PaperLib.Polynomial.TropicalDescartesAt n`) fails in general, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Binomial-weighted tropical polynomial (`PaperLib.Polynomial.weightedTropicalPoly`)**: for `n : ℕ` and `P : ℝ[X]`, the piecewise-affine convex function `t ↦ ⨆ k : Fin (n + 1), (Real.log (P.coeff k) + (k : ℝ) * t + Real.log (n.choose k : ℝ))` and its global continuity (`PaperLib.Polynomial.continuous_weightedTropicalPoly`).
2. **Weighted tropical variety (`PaperLib.Polynomial.weightedTropicalVariety`)**: defined analytically as the set of real points where `PaperLib.Polynomial.weightedTropicalPoly n P` fails to be differentiable, characterized combinatorially as the locus where at least two tropical monomial terms simultaneously attain the maximum (`PaperLib.Polynomial.mem_weightedTropicalVariety_iff`), and proved finite of cardinality at most `n` (`PaperLib.Polynomial.finite_weightedTropicalVariety`, `PaperLib.Polynomial.ncard_weightedTropicalVariety_le`, and the sharper excluded-index bound `PaperLib.Polynomial.ncard_weightedTropicalVariety_le_of_not_attained`).
3. **Degree-`n` corner-count inequality (`PaperLib.Polynomial.TropicalDescartesAt`)**: the condition `P.roots.card ≤ (weightedTropicalVariety n P).ncard` for every degree-`n` polynomial `P : ℝ[X]` with strictly positive coefficients `P.coeff k` (`0 ≤ k ≤ n`).
4. **Low-degree validity (`deg ≤ 2`) and degree-`10` refutation**: unconditional proofs of `PaperLib.Polynomial.tropicalDescartesAt_zero`, `PaperLib.Polynomial.tropicalDescartesAt_one`, `PaperLib.Polynomial.tropicalDescartesAt_two`, and `PaperLib.Polynomial.tropicalDescartes_deg_le_two`, paired with equality examples `1 : ℝ[X]`, `X + 1 : ℝ[X]`, `(X + 1 : ℝ[X]) ^ 2` and strict-inequality example `X ^ 2 + X + 1 : ℝ[X]`, followed by the degree-`10` counterexample `(X + 1) ^ 8 * (50 * X ^ 2 - 77 * X + 50)` proving `PaperLib.Polynomial.not_tropicalDescartesAt_ten` and `PaperLib.Polynomial.not_forall_tropicalDescartesAt`.

**Main definitions**

- `PaperLib.Polynomial.weightedTropicalPoly`: binomial-weighted tropical polynomial `t ↦ ⨆ k : Fin (n + 1), (Real.log (P.coeff k) + (k : ℝ) * t + Real.log (n.choose k : ℝ))`.
- `PaperLib.Polynomial.weightedTropicalVariety`: corner locus of `weightedTropicalPoly n P` defined as the non-differentiability locus on `ℝ`.
- `PaperLib.Polynomial.TropicalDescartesAt`: property asserting `P.roots.card ≤ (weightedTropicalVariety n P).ncard` for all degree-`n` real polynomials `P` with strictly positive coefficients.

**Main results**

- `PaperLib.Polynomial.continuous_weightedTropicalPoly`: continuity of `weightedTropicalPoly n P` on `ℝ`.
- `PaperLib.Polynomial.mem_weightedTropicalVariety_iff`, `PaperLib.Polynomial.finite_weightedTropicalVariety`, `PaperLib.Polynomial.ncard_weightedTropicalVariety_le_of_not_attained`, `PaperLib.Polynomial.ncard_weightedTropicalVariety_le`: active-index characterization, finiteness, excluded-index bound, and upper bound `(weightedTropicalVariety n P).ncard ≤ n`.
- `PaperLib.Polynomial.weightedTropicalVariety_zero`, `PaperLib.Polynomial.ncard_weightedTropicalVariety_zero`, `PaperLib.Polynomial.weightedTropicalVariety_one`, `PaperLib.Polynomial.ncard_weightedTropicalVariety_one`, `PaperLib.Polynomial.ncard_weightedTropicalVariety_two_of_lt`: explicit corner-locus evaluations in degrees `0`, `1`, and `2`.
- `PaperLib.Polynomial.tropicalDescartesAt_zero`, `PaperLib.Polynomial.tropicalDescartesAt_one`, `PaperLib.Polynomial.tropicalDescartesAt_two`, `PaperLib.Polynomial.tropicalDescartes_deg_le_two`: unconditional low-degree cases (`deg ≤ 2`).
- `PaperLib.Polynomial.tropicalDescartes_one_poly`, `PaperLib.Polynomial.tropicalDescartes_X_add_one`, `PaperLib.Polynomial.tropicalDescartes_X_add_one_sq`, `PaperLib.Polynomial.tropicalDescartes_X_sq_add_X_add_one`: sharpness and strict-inequality examples in degrees `0`, `1`, and `2`.
- `PaperLib.Polynomial.not_tropicalDescartesAt_ten`, `PaperLib.Polynomial.not_forall_tropicalDescartesAt`: refutation of the binomial-weighted corner-count bound at degree `10`.

**Literature-linked results**

- *theorem, related* — Continuity, active-index characterization, corner-count bounds, unconditional degree &lt;= 2 validity and examples, and the degree-10 refutation (X + 1)^8 (50 X^2 - 77 X + 50). (23 declarations; Forsgård, Kostov & Shapiro 2015; Maclagan & Sturmfels 2015)

**Sources**: [Basu, Pollack & Roy 2003](https://doi.org/10.1007/978-3-662-05355-3), *Algorithms in Real Algebraic Geometry*; [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Forsgård, Kostov & Shapiro 2015](https://doi.org/10.1080/10586458.2015.1030051), *Could René Descartes Have Known This?*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Rota's Umbral Algebra, Heisenberg-Weyl Conjugate, and Basic Polynomials

`PaperLib.Algebra.Polynomial.UmbralAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/UmbralAlgebra.lean) · 65 public theorems · 8 definitions · 878 lines

This module develops the inverse shift-invariant operator calculus and Rota's umbral algebra on univariate polynomials over a field `K` of characteristic zero:

1. *Neumann-series inversion in `𝒜_h`*: every `h`-shift-invariant operator `T` with `(T 1).eval 0 ≠ 0` admits a unique two-sided shift-invariant inverse `invShiftInvariant` constructed via the locally nilpotent Neumann series `(1 - c⁻¹ T)^k`.
2. *Pincherle conjugate and Heisenberg-Weyl relation*: for any delta operator `Q`, its Pincherle derivative `Q'` has `(Q' 1).eval 0 ≠ 0`, yielding the unique conjugate operator `betaOp = (Q')⁻¹` satisfying `[Q, X β] = 1`, together with explicit formulas for `D`, `fwdDiffOp`, and `bwdDiffOp`.
3. *Basic polynomial sequences*: existence and uniqueness of the basic polynomial sequence `basicPoly` via `(X β)^n · 1`, degree preservation `natDegree (basicPoly n) = n`, and identifications with `X^n`, `fallingStepPoly h n`, and `risingStepPoly h n`.
4. *Umbral equivalence, Rota `*`-product, and formal power series bridge*: the `K`-linear umbral transfer equivalence `umbralEquiv` sending `X^n ↦ p_n(X)`, the associative commutative Rota product `rotaMul` satisfying `p_m *_Q p_n = p_{m+n}` and the Leibniz rule `Q (f *_Q g) = (Q f) *_Q g + f *_Q (Q g)`, truncation of `PowerSeries` to `K[X]` commuting with derivatives, and explicit rational sharpness witnesses.

**Main declarations**

- `Polynomial.Rota.invShiftInvariant`, `Polynomial.Rota.comp_invShiftInvariant`, `Polynomial.Rota.invShiftInvariant_comp`, `Polynomial.Rota.invShiftInvariant_unique`: Neumann-series inverse of shift-invariant operators with nonzero constant evaluation.
- `Polynomial.Rota.betaOp`, `Polynomial.Rota.heisenbergWeyl_commutator`: the conjugate operator `β = (Q')⁻¹` and the Heisenberg-Weyl commutation relation `[Q, X β] = 1`.
- `Polynomial.Rota.IsBasicPolySeq`, `Polynomial.Rota.basicPoly`, `Polynomial.Rota.isBasicPolySeq_basicPoly`, `Polynomial.Rota.eq_basicPoly_of_isBasicPolySeq`: existence and uniqueness of basic polynomial sequences.
- `Polynomial.Rota.umbralEquiv`, `Polynomial.Rota.rotaMul`, `Polynomial.Rota.apply_rotaMul_leibniz`, `Polynomial.Rota.truncUmbral`, `Polynomial.Rota.truncUmbral_derivative`: Rota's umbral transfer equivalence, `*`-product Leibniz rule, and `PowerSeries` truncation bridge.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Rota 1975](https://openalex.org/W587894314), *Finite operator calculus*; [Rota, Kahaner & Odlyzko 1973](https://doi.org/10.1016/0022-247x(73)90172-8), *On the foundations of combinatorial theory. VIII. Finite operator calculus*; [Rota & Taylor 1994](https://doi.org/10.1137/s0036141093245616), *The Classical Umbral Calculus*; [Doubilet, Rota & Stanley 1972](https://doi.org/10.1525/9780520423671-020), *On the foundations of combinatorial theory. VI. The idea of generating function*


### Polynomial Vandermonde Quotients and Block Elimination

`PaperLib.Algebra.Polynomial.VandermondeQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Polynomial/VandermondeQuotient.lean) · 20 public theorems · 4 definitions · 503 lines

This module establishes regularity of the generic Vandermonde determinant over arbitrary commutative rings, defines the ascending-order polynomial Vandermonde quotient on top of `TauCeti.bialternantMatrix` and `TauCeti.bialternantQuotient`, proves its uniqueness, symmetry, base-change functoriality, degree vanishing, and specialization properties, and proves the block-column Vandermonde row-elimination determinant identity.

**Main declarations**

- `Matrix.isRegular_det_vandermonde_X`: the generic Vandermonde determinant `\det(X_c^r)` is a regular element (non-zero-divisor) in `B[X_0, \dots, X_{n - 1}]` for every commutative ring `B` and `n : ℕ`.
- `Matrix.blockVandermondeMatrix`, `Matrix.blockVandermondeMatrix_def`, `Matrix.blockVandermondeMatrix_apply`, `Matrix.elimVandermondeMatrix`, `Matrix.elimVandermondeMatrix_def`, `Matrix.elimVandermondeMatrix_apply`, `Matrix.det_blockVandermondeMatrix`: block-column Vandermonde matrices and the determinant-preserving row-elimination identity reducing an `(m + k + 1) × (m + k + 1)` Vandermonde-column-bordered matrix to an `(m + k) × (m + k)` matrix.
- `Polynomial.vandermondeQuot`, `Polynomial.vandermondeQuot_def`: the polynomial Vandermonde quotient `Q(p) \in B[X_0, \dots, X_{n - 1}]` obtained from `TauCeti.bialternantQuotient p` by the reversal permutation sign converting the staircase alternant to `\det(X_c^r)`.
- `Polynomial.vandermondeQuot_mul_det_vandermonde`, `Polynomial.eq_vandermondeQuot_of_mul_det_vandermonde_eq`: universal divisibility identity `Q(p) \cdot V(X) = \det(\mathrm{bialternantMatrix}\ p)` and uniqueness of `Q(p)` over any commutative ring `B`.
- `Polynomial.isSymmetric_vandermondeQuot`, `Polynomial.vandermondeQuot_comp_perm`: symmetry of `Q(p)` in the variables `X_i` and alternating sign law under permuting `p`.
- `Polynomial.map_vandermondeQuot`: compatibility of `Q(p)` with arbitrary ring homomorphisms `B →+* C`.
- `Polynomial.vandermondeQuot_eq_zero_of_eq_zero`, `Polynomial.vandermondeQuot_eq_zero_of_degree_lt`, `Polynomial.vandermondeQuot_eq_zero_of_natDegree_lt`: vanishing of `Q(p)` when a row vanishes or all entries have degree strictly less than `n - 1` (`1 ≤ n`).
- `Polynomial.eval_vandermondeQuot_comp_perm`, `Polynomial.eval_vandermondeQuot_mul_det_vandermonde`: specialization of `Q(p)` to `B^n`.
- `Polynomial.vandermondeQuot_int_witness_pos`, `Polynomial.vandermondeQuot_int_witness_pos_ne_zero`, `Polynomial.vandermondeQuot_int_witness_zero`: explicit integer witnesses for `n = 2`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lancaster 1969](https://openalex.org/W2013348732), *Theory of matrices*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


