# Polynomial Identity

Area `PaperLib.Algebra.PolynomialIdentity` of DeepMind's PaperLib: 31 modules, 1,098 public theorems, 258 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmitsurLevitzki` | 35 | Newton Trace Nilpotence, Rosset Exterior Supertraces, and the Amitsur--Levitzki Theorem |
| `CharZeroMultilinear` | 22 | Characteristic-Zero Multilinearization of $T$-Ideals |
| `Defs/FreePoly` | 51 | Free Associative Polynomials, Word Coefficients, and Multilinear Polynomials |
| `Defs/TIdeal` | 33 | Verbal $T$-Ideals, Quotient Reciprocity, and Relatively Free Algebras |
| `Defs/Variety` | 30 | Polynomial Satisfaction, PI-Algebras, and Birkhoff Variety Permanence |
| `Formanek` | 44 | Central Polynomials and Formanek's Central Polynomial for Matrix Algebras |
| `Graded` | 84 | Graded Polynomial Identities and $T_G$-Ideals |
| `GradedLie` | 71 | Graded Lie Polynomial Identities and $T_G$-Ideals |
| `GradedLieMultilinear` | 41 | Multilinear Graded Lie Polynomials and Rank-One Reduction |
| `GroupAction/Basic` | 60 | Free $G$-Algebras, Associative-Lie $G$-Pairs, and Weak $G$-Identities |
| `GroupAction/Duality` | 63 | Duality Between Finite Abelian Group Actions and Gradings on Algebras and Pairs |
| `JacobsonPrime` | 9 | Levitzki's Nil-Ideal Lemma, Prime Extensions, and Polynomial Jacobson Vanishing |
| `Kaplansky` | 8 | Kaplansky's Structure Theorem for Primitive and Simple PI-Algebras |
| `LieTIdeal` | 38 | Lie Polynomials, Lie Ideals of Polynomial Values, and Double-Commutator Generation |
| `LocallyAGraded` | 44 | Locally A-Graded Algebras and the Standard Identity $S_{2n^2 - n + 1} = 0$ |
| `Malcev` | 12 | Mal'tsev's Theorem for Upper Triangular Matrix Algebras $UT_n(F)$ |
| `MinimalDegree` | 42 | Monic Noncommutative Polynomials, Minimal PI Degrees, and Central Generation |
| `Multilinearization` | 49 | Variable Degree, Partial Linearization, and Kaplansky's Multilinearization Theorem |
| `NonUnital` | 93 | Non-Unital Polynomial Identities and Ordinary Codimensions |
| `NonUnitalHomogeneous` | 45 | Multihomogeneous Decomposition and Non-Unital $T$-Ideal Reciprocity |
| `PartialLinearization` | 36 | Partial Linearizations, Multidegree Gradings, and Brešar--Zelmanov $T$-Ideal Comparison |
| `Posner` | 25 | Posner's Theorem, PI-Degree Base-Change Invariance, and Simple Modules |
| `Regev` | 8 | Non-Unital Multilinearization and Regev's Exponential Codimension Theorem |
| `Rowen` | 8 | Formanek's Central Polynomial on Central Simple Algebras and Rowen's Theorem |
| `RowenCenter` | 6 | Amitsur's Polynomial Radical Theorem and Rowen's Center Theorem for PI-Rings |
| `StandardIdentity` | 45 | Standard Alternating Identities, Grassmann Algebras, and Staircase Lower Bounds |
| `UpperTriangular/Basic` | 39 | Upper Triangular Matrix Algebras: Filtration, Basis, Embeddings, and Commutator Powers |
| `UpperTriangular/Conjectures` | 7 | Open Conjectures on Images of Polynomials on Matrix Algebras |
| `UpperTriangular/Drensky` | 5 | Drensky's Theorem for Upper Triangular Matrix Algebras |
| `UpperTriangular/Koszul` | 4 | Degree-2 Koszul Exactness for Polynomials over Additive Abelian Groups |
| `WaringMatrix` | 41 | Cyclic Equivalence, Scalar-Valued Polynomials, and Matrix Waring Obstructions |

### Newton Trace Nilpotence, Rosset Exterior Supertraces, and the Amitsur--Levitzki Theorem

`PaperLib.Algebra.PolynomialIdentity.AmitsurLevitzki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/AmitsurLevitzki.lean) · 35 public theorems · 3 definitions · 1,086 lines

This module proves the general Amitsur--Levitzki theorem asserting that `Matrix (Fin n) (Fin n) R` (and more generally `Matrix ι ι R` for any finite type `ι` of cardinality `n`) over any commutative ring `R` satisfies the standard alternating polynomial identity `S_{2n} = 0`, following Shmuel Rosset's exterior-algebra proof via Newton's identities and supertrace vanishing under standard Lean axioms:

1. **Diagonalizability from separability and Newton trace nilpotence**: any matrix over an algebraically closed field with separable characteristic polynomial is conjugate to a diagonal matrix with distinct diagonal entries (`PaperLib.Matrix.exists_conj_diagonal_of_separable_charpoly`). Applying this to the universal generic matrix yields Newton's identities (`PaperLib.Matrix.newton_identity_charpoly_coeff` and `PaperLib.Matrix.newton_identity_charpoly_coeff_of_fintype`) over every commutative ring `C`, and hence `B.charpoly = Polynomial.X ^ n` and `B ^ n = 0` whenever `C` is `ℤ`-torsion-free and `(B ^ r).trace = 0` for `1 ≤ r ≤ n`.
2. **Even exterior subalgebra and Rosset's supertrace identities**: the even subalgebra `PaperLib.ExteriorAlgebra.evenSubalgebra R M` is a commutative central `R`-subalgebra of `ExteriorAlgebra R M`. For `A = PaperLib.Matrix.rossetMatrix X` (`X : Fin (2 * n) → Matrix (Fin n) (Fin n) R`), `A ^ (2 * n)` isolates `Algebra.standardIdentity (2 * n) X` against the top wedge product, `B = PaperLib.Matrix.rossetSqMatrix X` lies in matrices over the commutative even subalgebra, and `2 • (B ^ r).trace = 0` for every `r ≥ 1`.
3. **Amitsur--Levitzki theorem, embeddable algebras, and sharpness**: specializing from generic matrices over `ℤ` establishes `S_{2n} = 0` and `S_m = 0` (`m ≥ 2 * n`) on `Matrix (Fin n) (Fin n) R` and `Matrix ι ι R`, PI inheritance for any `R`-algebra embedding into matrices over a commutative `R`-algebra (including endomorphisms of finite-rank free modules), exact minimal degree `2 * n` over nontrivial commutative rings, and a concrete `3 × 3` example over `ℤ`.

**Main declarations**

- `PaperLib.Matrix.exists_conj_diagonal_of_separable_charpoly`, `PaperLib.Matrix.separable_charpoly_mvPolynomialX`: diagonalizability of matrices with separable characteristic polynomial over algebraically closed fields and separability of the generic matrix characteristic polynomial.
- `PaperLib.Matrix.newton_identity_charpoly_coeff`, `PaperLib.Matrix.newton_identity_charpoly_coeff_of_fintype`, `PaperLib.Matrix.charpoly_eq_X_pow_of_trace_pow_eq_zero`, `PaperLib.Matrix.pow_eq_zero_of_trace_pow_eq_zero`, `PaperLib.Matrix.charpoly_eq_X_pow_of_trace_pow_eq_zero_of_fintype`, `PaperLib.Matrix.pow_eq_zero_of_trace_pow_eq_zero_of_fintype`: Newton identities and trace nilpotence over `ℤ`-torsion-free commutative rings.
- `PaperLib.ExteriorAlgebra.evenSubalgebra`, `PaperLib.ExteriorAlgebra.evenSubalgebra_le_center`, `PaperLib.Matrix.rossetMatrix`, `PaperLib.Matrix.rossetMatrix_pow_two_mul`, `PaperLib.Matrix.rossetSqMatrix`, `PaperLib.Matrix.two_nsmul_trace_rossetSqMatrix_pow`: Rosset's exterior-matrix power and supertrace identities.
- `PaperLib.Matrix.standardIdentity_two_mul`, `PaperLib.Matrix.satisfiesPoly_standardPoly_two_mul`, `PaperLib.Matrix.standardIdentity_eq_zero_of_two_mul_le`, `PaperLib.Matrix.standardIdentity_two_mul_of_fintype`, `PaperLib.Matrix.standardIdentity_eq_zero_of_two_mul_card_le`, `PaperLib.Matrix.satisfiesPoly_standardPoly_of_two_mul_card_le`, `PaperLib.FreeAlgebra.hasUnitWordCoeff_standardPoly`, `PaperLib.Algebra.standardIdentity_two_mul_of_injective_matrix`, `PaperLib.Algebra.satisfiesPoly_standardPoly_two_mul_of_injective_matrix`, `PaperLib.Algebra.isPI_of_injective_matrix`, `PaperLib.Matrix.instIsPI`, `PaperLib.Matrix.instIsPIOfFintype`, `PaperLib.Module.End.standardIdentity_two_mul_of_free`, `PaperLib.Module.End.isPI_of_free`, `PaperLib.Matrix.forall_standardIdentity_eq_zero_iff_two_mul_le`, `PaperLib.Matrix.satisfiesPoly_standardPoly_iff_two_mul_le`, `PaperLib.Matrix.isLeast_standardPoly_degree`.

**Sources**: [Rosset 1976](https://doi.org/10.1007/bf02756797), *A new proof of the Amitsur-Levitzki identity*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Characteristic-Zero Multilinearization of $T$-Ideals

`PaperLib.Algebra.PolynomialIdentity.CharZeroMultilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/CharZeroMultilinear.lean) · 22 public theorems · 4 definitions · 511 lines

This module develops multilinear noncommutative polynomials in `FreeAlgebra R X` and proves two fundamental results on $T$-ideals:

1. **Vandermonde multihomogeneous closure**: over any infinite field `F`, every $T$-ideal `I` of `FreeAlgebra F X` is multihomogeneous (`FreeAlgebra.isMultihomogeneous_of_isTIdeal`).
2. **Characteristic-zero multilinearization**: over any field `F` of characteristic zero and any infinite variable type `X`, every $T$-ideal `I` of `FreeAlgebra F X` (and in particular every verbal $T$-ideal `Algebra.tIdeal F X A`) is generated as a $T$-ideal by its multilinear identities (`FreeAlgebra.isTIdeal_eq_tIdealSpan_multilinear`, `Algebra.tIdeal_eq_tIdealSpan_multilinear`).

**Main declarations**

- `FreeAlgebra.IsMultilinearOn`, `FreeAlgebra.IsMultilinear`, `FreeAlgebra.isMultilinearOn_iff_varDegree`, `FreeAlgebra.IsMultilinear.nodup`, `FreeAlgebra.not_isMultilinear_ι_sq`, `FreeAlgebra.not_isMultilinear_ι_add_ι`.
- `FreeAlgebra.isMultihomogeneous_of_isTIdeal`, `FreeAlgebra.isTIdeal_eq_tIdealSpan_multilinear`, `Algebra.tIdeal_eq_tIdealSpan_multilinear`.

**Sources**: [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Kaplansky 1948](https://doi.org/10.1090/s0002-9904-1948-09049-8), *Rings with a polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*


### Free Associative Polynomials, Word Coefficients, and Multilinear Polynomials

`PaperLib.Algebra.PolynomialIdentity.Defs.FreePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Defs/FreePoly.lean) · 51 public theorems · 6 definitions · 671 lines

This module develops word-level coordinate extraction, functorial variable renaming, disjoint-alphabet multiplication, word-reversing opposite duality, homogeneous multilinear polynomials, and the degree-`2` commutator polynomial in `FreeAlgebra R X`:

1. **Word coefficients and unit-coefficient polynomials (`FreeAlgebra.wordCoeff`, `FreeAlgebra.HasUnitWordCoeff`)**: word-level coordinate extraction via `FreeAlgebra.equivMonoidAlgebraFreeMonoid`, extensionality, and unit-coefficient non-degeneracy (with equivalence to `f ≠ 0` over fields).
2. **Variable renaming and disjoint-alphabet products (`FreeAlgebra.rename`)**: functorial renaming `FreeAlgebra R X →ₐ[R] FreeAlgebra R Y`, preservation of word coefficients under injective renaming, and coefficient factorization for disjoint-alphabet products `rename (Fin.castAdd n) f * rename (Fin.natAdd m) g`.
3. **Opposite equivalence, multilinear, and commutator polynomials (`FreeAlgebra.reverseOpEquiv`, `FreeAlgebra.multilinearPoly`, `FreeAlgebra.commutatorPoly`)**: canonical word-reversing isomorphism `FreeAlgebra R X ≃ₐ[R] (FreeAlgebra R X)ᵐᵒᵖ`, permutation multilinear polynomials of degree `d`, and the degree-`2` commutator polynomial $X_0 X_1 - X_1 X_0$.

**Main declarations**

- `FreeAlgebra.wordCoeff`, `FreeAlgebra.HasUnitWordCoeff`, `FreeAlgebra.hasUnitWordCoeff_iff_ne_zero`, `FreeAlgebra.not_hasUnitWordCoeff_two_smul_ι_int`.
- `FreeAlgebra.rename`, `FreeAlgebra.wordCoeff_rename_of_injective`, `FreeAlgebra.wordCoeff_rename_castAdd_mul_rename_natAdd`, `FreeAlgebra.HasUnitWordCoeff.rename_castAdd_mul_rename_natAdd`.
- `FreeAlgebra.reverseOpEquiv`, `FreeAlgebra.wordCoeff_unop_reverseOpEquiv`, `FreeAlgebra.hasUnitWordCoeff_unop_reverseOpEquiv_iff`.
- `FreeAlgebra.multilinearPoly`, `FreeAlgebra.wordCoeff_multilinearPoly_ofFn`, `FreeAlgebra.hasUnitWordCoeff_multilinearPoly_iff`, `FreeAlgebra.commutatorPoly`, `FreeAlgebra.hasUnitWordCoeff_commutatorPoly`.

**Sources**: [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Verbal $T$-Ideals, Quotient Reciprocity, and Relatively Free Algebras

`PaperLib.Algebra.PolynomialIdentity.Defs.TIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Defs/TIdeal.lean) · 33 public theorems · 8 definitions · 384 lines

This module develops verbal $T$-ideals of associative algebras, endomorphism-invariant $T$-ideals of `FreeAlgebra R X`, quotient reciprocity, and relatively free algebras `Algebra.RelFreeAlgebra`:

1. **Verbal ideals and $T$-ideals (`Algebra.tIdeal`, `FreeAlgebra.IsTIdeal`)**: the two-sided verbal ideal `Algebra.tIdeal R X A` of all identities satisfied by `A`, endomorphism invariance `FreeAlgebra.IsTIdeal`, complete-lattice `sInf`/`iInf` closure, and separating witnesses (`Algebra.tIdeal_freeAlgebra_self`, `FreeAlgebra.not_isTIdeal_span_ι_fin_two`).
2. **Quotient reciprocity (`Algebra.isTIdeal_iff_tIdeal_quotient_eq`)**: Galois reciprocity characterizing $T$-ideals by `tIdeal R X (FreeAlgebra R X ⧸ I.asIdeal) = I`.
3. **Relatively free algebras (`Algebra.RelFreeAlgebra`)**: quotient projection `mkAlgHom`, generators `ι`, universal lifting equivalence `liftEquiv`, injective residual evaluation `residualAlgHom` into `(X → A) → A`, and inheritance of `SatisfiesPoly` and `IsPI`.

**Main declarations**

- `Algebra.tIdeal`, `Algebra.mem_tIdeal_iff`, `Algebra.tIdeal_freeAlgebra_self`.
- `FreeAlgebra.IsTIdeal`, `FreeAlgebra.IsTIdeal.sInf`, `FreeAlgebra.IsTIdeal.iInf`, `FreeAlgebra.not_isTIdeal_span_ι_fin_two`.
- `Algebra.isTIdeal_tIdeal`, `Algebra.tIdeal_quotient_le`, `Algebra.tIdeal_quotient_eq_self_of_isTIdeal`, `Algebra.isTIdeal_iff_tIdeal_quotient_eq`.
- `Algebra.RelFreeAlgebra`, `Algebra.RelFreeAlgebra.mkAlgHom`, `Algebra.RelFreeAlgebra.ι`, `Algebra.RelFreeAlgebra.tIdeal_relFreeAlgebra_eq`, `Algebra.RelFreeAlgebra.lift`, `Algebra.RelFreeAlgebra.liftEquiv`, `Algebra.RelFreeAlgebra.residualAlgHom`, `Algebra.RelFreeAlgebra.residualAlgHom_injective`, `Algebra.RelFreeAlgebra.satisfiesPoly_of_satisfiesPoly`, `Algebra.RelFreeAlgebra.instIsPI`.

**Sources**: [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*


### Polynomial Satisfaction, PI-Algebras, and Birkhoff Variety Permanence

`PaperLib.Algebra.PolynomialIdentity.Defs.Variety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Defs/Variety.lean) · 30 public theorems · 2 definitions · 449 lines

This module develops polynomial satisfaction (`Algebra.SatisfiesPoly`), polynomial identity (`PI`) algebras (`Algebra.IsPI`), finite- and arbitrary-alphabet reductions, field nonzero-polynomial equivalence, and Birkhoff variety permanence over commutative semirings and commutative rings:

1. **Polynomial satisfaction and variety closure (`Algebra.SatisfiesPoly`)**: universal vanishing under `FreeAlgebra.lift`, closure under algebraic operations and arbitrary endomorphism substitution, surjective pushforward, injective reflection, subalgebra inheritance, `AlgEquiv` invariance, opposite-algebra duality, binary and indexed product characterizations, and the commutator characterization of commutative rings.
2. **PI-algebras, alphabet reductions, and permanence (`Algebra.IsPI`)**: finite-alphabet (`Fin d`) and universe-polymorphic arbitrary-alphabet reductions via finite generator-support compression, nonzero-polynomial equivalence over fields, Birkhoff variety permanence (subalgebras, injective reflection, surjective pushforward, isomorphisms, opposite algebras `Aᵐᵒᵖ`, binary products `A × B`, finite indexed products `∀ i : ι, C i`, commutative rings, and subsingletons), and separating positive/negative witnesses (`Algebra.isPI_int_self` and `Algebra.not_isPI_freeAlgebra_nat`).

**Main declarations**

- `Algebra.SatisfiesPoly`, `Algebra.SatisfiesPoly.comp_algHom`, `Algebra.SatisfiesPoly.of_injective`, `Algebra.SatisfiesPoly.of_surjective`, `Algebra.SatisfiesPoly.subalgebra`, `AlgEquiv.satisfiesPoly_iff`, `Algebra.satisfiesPoly_mulOpposite_iff`, `Algebra.satisfiesPoly_prod_iff`, `Algebra.satisfiesPoly_pi_iff`, `Algebra.satisfiesPoly_commutatorPoly_iff`.
- `Algebra.IsPI`, `Algebra.IsPI.of_satisfiesPoly_fin`, `Algebra.IsPI.of_satisfiesPoly`, `Algebra.isPI_iff_exists_fin`, `Algebra.isPI_iff_exists_ne_zero`.
- `Algebra.IsPI.of_surjective`, `Algebra.IsPI.of_injective`, `Algebra.instIsPISubalgebra`, `AlgEquiv.isPI_iff`, `Algebra.isPI_mulOpposite_iff`, `Algebra.instIsPIMulOpposite`, `Algebra.instIsPISubsingleton`, `Algebra.instIsPIProd`, `Algebra.instIsPIPi`, `Algebra.instIsPICommRing`, `Algebra.not_isPI_freeAlgebra_nat`, `Algebra.isPI_int_self`.

**Sources**: [Kaplansky 1948](https://doi.org/10.1090/s0002-9904-1948-09049-8), *Rings with a polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Central Polynomials and Formanek's Central Polynomial for Matrix Algebras

`PaperLib.Algebra.PolynomialIdentity.Formanek` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Formanek.lean) · 44 public theorems · 14 definitions · 1,481 lines

This module defines central polynomials for associative algebras over commutative semirings and constructs Edward Formanek's explicit universal central polynomial `FreeAlgebra.formanekPoly n` for `n × n` matrix algebras (`n ≥ 1`):

1. **Central polynomials (`Algebra.IsCentralPoly`)**: zero constant term, evaluation into `Subalgebra.center R A`, and non-vanishing on `A`, with isomorphism invariance and `[Nontrivial]` positive and negative witnesses.
2. **Coefficient base-ring change (`FreeAlgebra.mapRingHom`)**: ring homomorphism pushing coefficients of `FreeAlgebra R X` along `φ : R →+* S`, preserving generators and word coefficients.
3. **Formanek's commutative and noncommutative polynomials**: `MvPolynomial.formanekCommPoly n`, `FreeAlgebra.formanekShiftPoly n k`, `FreeAlgebra.formanekPoly n`, and `Algebra.formanekEval n`, with zero constant term, degree `n ^ 2 - n` in variable `0`, and multilinearity in `y_0, ..., y_{n-1}`.
4. **Centrality, lower-rank vanishing, and field surjectivity**: diagonal-matrix evaluation, generic-matrix specialization proving `∃ c, formanekEval n X Y = c • 1` on `Matrix (Fin n) (Fin n) R` and vanishing on `Matrix (Fin k) (Fin k) R` (`k < n`) over every commutative ring `R`, and nonvanishing/surjectivity onto `K • 1` over every field `K` (finite or infinite).

**Main declarations**

- `Algebra.IsCentralPoly`, `Algebra.isCentralPoly_def`, `Algebra.isCentralPoly_iff`, `AlgEquiv.isCentralPoly_iff`, `Algebra.isCentralPoly_ι_int_self`, `Algebra.not_isCentralPoly_one`, `Algebra.not_isCentralPoly_zero`, `Algebra.not_isCentralPoly_commutatorPoly_int`.
- `FreeAlgebra.mapRingHom`, `FreeAlgebra.mapRingHom_def`, `FreeAlgebra.mapRingHom_ι`, `FreeAlgebra.mapRingHom_algebraMap`, `FreeAlgebra.wordCoeff_mapRingHom`, `FreeAlgebra.lift_mapRingHom_intCast`.
- `MvPolynomial.formanekCommPoly`, `MvPolynomial.formanekCommPoly_def`, `MvPolynomial.isHomogeneous_formanekCommPoly`, `FreeAlgebra.formanekShiftPoly`, `FreeAlgebra.formanekPoly`, `FreeAlgebra.formanekPoly_def`, `FreeAlgebra.formanekPoly_zero`, `FreeAlgebra.formanekPoly_one`, `FreeAlgebra.wordCoeff_one_formanekPoly`, `FreeAlgebra.wordCoeff_formanekPoly_degree_zero`, `FreeAlgebra.wordCoeff_formanekPoly_count_succ`, `Algebra.formanekEval`, `Algebra.formanekEval_def`, `Algebra.formanekMultilinearMap`, `RingHom.map_formanekEval`.
- `Matrix.formanekEval_diagonal_cycle`, `Matrix.formanekEval_diagonal_single_of_lt`, `Matrix.exists_formanekEval_eq_smul_one`, `Matrix.formanekEval_mem_center`, `Matrix.formanekEval_eq_zero_of_lt`, `Matrix.satisfiesPoly_formanekPoly_of_lt`, `Matrix.exists_separable_charpoly_field`, `Matrix.exists_formanekEval_ne_zero`, `Matrix.range_formanekEval_eq_range_smul_one`, `Matrix.isCentralPoly_formanekPoly`.

**Sources**: [Formanek 1972](https://doi.org/10.1016/0021-8693(72)90050-6), *Central polynomials for matrix rings*; [Razmyslov 1973](https://doi.org/10.1070/im1973v007n03abeh001952), *On a problem of Kaplansky*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Graded Polynomial Identities and $T_G$-Ideals

`PaperLib.Algebra.PolynomialIdentity.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Graded.lean) · 84 public theorems · 11 definitions · 1,361 lines

This module develops the general theory of $G$-graded polynomial identities and $T_G$-ideals for internally `Additive G`-graded associative `R`-algebras over arbitrary commutative semirings and commutative rings `R`, extending `PaperLib.Algebra.PolynomialIdentity.Defs`:

1. **Free $G$-graded associative algebra (`FreeMonoid.gradedWordDeg`, `FreeAlgebra.gradedGrading`, `FreeAlgebra.liftGradedAlgHom`)**: the word-degree monoid homomorphism `FreeMonoid (X × G) →* G`, the internal `Additive G`-grading on `FreeAlgebra R (X × G)` with its `GradedAlgebra` instance, and the universal lifting of graded valuations (`GradedAlgebra.IsGradedValuation`) to `GradedAlgHom`s.
2. **Graded polynomial satisfaction and $T_G$-ideals (`GradedAlgebra.SatisfiesGradedPoly`, `GradedAlgebra.gradedTIdeal`, `FreeAlgebra.IsGradedTIdeal`)**: closure under homogeneous decomposition and graded endomorphisms, invariance under `GradedAlgEquiv`, and characterization of grading support via vanishing of graded variables `FreeAlgebra.ι R (x, g)`.
3. **Bridges to ordinary polynomial identities and product formulas (`FreeAlgebra.embedNeutral`, `FreeAlgebra.sumOverFinset`)**: exact equivalence between neutral-variable graded identities and ordinary identities of `𝒜 0`, descent from equal graded $T_G$-ideals to equal ordinary $T$-ideals of the underlying algebras (unconditionally for arbitrary alphabets and supports), direct-product and `AlgEquiv` formulas for `Algebra.tIdeal`, and general graded substitution helpers for evaluating neutral polynomials alongside a fresh homogeneous variable.
4. **Trivial `Unit`-grading and `[Nontrivial]` witnesses**: `GradedAlgebra.unitGrading`, positive and negative witnesses on `ℤ`, `Matrix (Fin 2) (Fin 2) ℤ`, `FreeAlgebra ℤ (Fin 2 × Unit)`, and `FreeAlgebra ℤ (Fin 2 × Multiplicative ℤ)`.

**Main declarations**

- `FreeMonoid.gradedWordDeg`, `FreeAlgebra.gradedGrading`, `FreeAlgebra.instGradedAlgebraGradedGrading`, `FreeAlgebra.ι_mem_gradedGrading`, `GradedAlgebra.IsGradedValuation`, `FreeAlgebra.liftGradedAlgHom`.
- `GradedAlgebra.SatisfiesGradedPoly`, `GradedAlgebra.gradedTIdeal`, `FreeAlgebra.IsGradedTIdeal`, `GradedAlgebra.isGradedTIdeal_gradedTIdeal`, `GradedAlgEquiv.satisfiesGradedPoly_iff`, `GradedAlgEquiv.gradedTIdeal_eq`, `GradedAlgebra.grade_eq_bot_iff_ι_mem_gradedTIdeal`, `GradedAlgebra.grade_eq_bot_iff_of_gradedTIdeal_eq`.
- `FreeAlgebra.embedNeutral`, `GradedAlgebra.satisfiesGradedPoly_embedNeutral_iff`, `GradedAlgebra.tIdeal_gradeZero_eq_of_gradedTIdeal_eq`, `FreeAlgebra.sumOverFinset`, `GradedAlgebra.satisfiesGradedPoly_sumOverFinset_iff`, `GradedAlgebra.tIdeal_le_of_gradedTIdeal_le`, `GradedAlgebra.tIdeal_eq_of_gradedTIdeal_eq`.
- `Algebra.tIdeal_pi_eq_iInf`, `Algebra.tIdeal_prod_eq_inf`, `Algebra.tIdeal_eq_of_algEquiv`, `GradedAlgebra.exists_isGradedValuation_of_injective`, `GradedAlgebra.exists_isGradedValuation_neutral_and_var`, `GradedAlgebra.satisfiesGradedPoly_lift_pair_rename_neutral_ι_iff`, `GradedAlgebra.satisfiesGradedPoly_rename_neutral_mul_ι_iff`, `GradedAlgebra.satisfiesGradedPoly_commutator_rename_neutral_ι_iff`.
- `GradedAlgebra.unitGrading`, `GradedAlgebra.instGradedAlgebraUnitGrading`, `GradedAlgebra.satisfiesGradedPoly_commutator_int`, `GradedAlgebra.isGradedTIdeal_gradedTIdeal_int`, `GradedAlgebra.not_satisfiesGradedPoly_commutator_matrix_fin_two`, `FreeAlgebra.not_isGradedTIdeal_span_ι_fin_two_unit`, `GradedAlgebra.isGradedValuation_ι_int`, `GradedAlgebra.not_isGradedValuation_const_one_multiplicative_int`.

**Sources**: [Bahturin & Zaicev 2002](https://doi.org/10.4153/cmb-2002-051-x), *Group Gradings on Matrix Algebras*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*


### Graded Lie Polynomial Identities and $T_G$-Ideals

`PaperLib.Algebra.PolynomialIdentity.GradedLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/GradedLie.lean) · 71 public theorems · 19 definitions · 1,086 lines

This module develops the foundational theory of $G$-graded polynomial identities and $T_G$-ideals for internally `G`-graded Lie algebras (`GradedLieAlgebra ℒ`) over arbitrary commutative rings:

1. **Free $G$-graded Lie algebra (`FreeLieAlgebra.gradedWordDeg`, `FreeLieAlgebra.gradedGrading`, `FreeLieAlgebra.instGradedLieAlgebraGradedGrading`)**: for an additive commutative monoid `G`, each generator `(x, g) : X × G` has degree `g`, yielding an internal `GradedLieAlgebra` decomposition on `FreeLieAlgebra R (X × G)` and multidegree decomposition `FreeLieAlgebra.multihomSubmodule`.
2. **Graded valuations, identities, and $T_G$-ideals (`GradedLieAlgebra.IsGradedValuation`, `GradedLieAlgebra.IsGradedLieHom`, `GradedLieAlgebra.SatisfiesGradedLiePoly`, `GradedLieAlgebra.gradedTIdeal`, `FreeLieAlgebra.IsGradedTIdeal`, `FreeLieAlgebra.tIdealSpan`)**: closure under ideals and graded endomorphisms, universal characterization of `tIdealSpan`, compactness, monomial equivalence modulo a Lie ideal, support detection, independence, and minimal bases.
3. **Concrete `[Nontrivial]` witnesses over `ℚ`**: positive and negative graded-identity witnesses.

**Main declarations**

- `FreeLieAlgebra.gradedWordDeg`, `FreeLieAlgebra.gradedGrading`, `FreeLieAlgebra.instGradedLieAlgebraGradedGrading`, `FreeLieAlgebra.of_mem_gradedGrading`.
- `FreeLieAlgebra.wordMultideg`, `FreeLieAlgebra.multihomSubmodule`, `FreeLieAlgebra.instGradedLieAlgebraMultihomSubmodule`.
- `GradedLieAlgebra.IsGradedValuation`, `GradedLieAlgebra.IsGradedLieHom`, `GradedLieAlgebra.renameGraded`, `GradedLieAlgebra.renameGradedEquiv`, `GradedLieAlgebra.SatisfiesGradedLiePoly`, `GradedLieAlgebra.gradedTIdeal`.
- `FreeLieAlgebra.IsGradedTIdeal`, `FreeLieAlgebra.tIdealSpan`, `FreeLieAlgebra.IsIndependentSet`, `FreeLieAlgebra.IsMinimalBasis`, `FreeLieAlgebra.MonomialEquiv`.

**Sources**: [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Kac 1968](https://doi.org/10.1070/im1968v002n06abeh000729), *Simple irreducible graded Lie algebras of finite growth*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Multilinear Graded Lie Polynomials and Rank-One Reduction

`PaperLib.Algebra.PolynomialIdentity.GradedLieMultilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/GradedLieMultilinear.lean) · 41 public theorems · 14 definitions · 1,349 lines

This module builds on `PaperLib.Algebra.PolynomialIdentity.GradedLie` to establish the multilinear theory of $G$-graded Lie polynomial identities, especially for graded Lie algebras whose homogeneous components all have dimension at most $1$ (`Module.rank K (ℒ g) ≤ 1`):

1. **Left-normed commutators and multilinear spaces (`FreeLieAlgebra.leftNormed`, `FreeLieAlgebra.gradedMonomial`, `FreeLieAlgebra.multilinearSpace`, `FreeLieAlgebra.permMonomial`)**: left-normed Lie monomials `[x_0, x_1, ..., x_n]`, the multilinear subspace $P_n^{\mathbf{g}}$ for a degree tuple `g : Fin n → G`, and the standard spanning family $\{N_\sigma \mid \sigma \in S_{n-1}\}$ fixing the first variable.
2. **Good, bad, and standard tuples (`GradedLieAlgebra.isGoodTuple`, `GradedLieAlgebra.isBadTuple`, `GradedLieAlgebra.isStandardTuple`)**: characterization of nonvanishing multilinear subspaces and standard monomials for a graded Lie algebra `(L, ℒ)`.
3. **Multihomogeneous decomposition and rank-one multilinear reduction**: over an infinite field `K`, every graded identity decomposes into its multihomogeneous components; when `∀ g, Module.rank K (ℒ g) ≤ 1`, a multihomogeneous polynomial is a graded identity if and only if it vanishes on a fixed generator family, and the entire $T_G$-ideal `gradedTIdeal K ℕ ℒ` is generated by its multilinear polynomials (and reduced to checking `stdMultilinearSpace`).
4. **Concrete `[Nontrivial]` witness over `ℚ`**: verification on an abelian rank-one graded Lie algebra.

**Main declarations**

- `FreeLieAlgebra.leftNormedList`, `FreeLieAlgebra.leftNormed`, `FreeLieAlgebra.gradedMonomial`, `FreeLieAlgebra.stdMonomial`, `FreeLieAlgebra.permMonomial`.
- `FreeLieAlgebra.tupleMultideg`, `FreeLieAlgebra.multilinearSpace`, `FreeLieAlgebra.stdMultilinearSpace`, `FreeLieAlgebra.span_permMonomial_eq_stdMultilinearSpace`.
- `GradedLieAlgebra.isGoodTuple`, `GradedLieAlgebra.isBadTuple`, `GradedLieAlgebra.isStandardTuple`, `GradedLieAlgebra.isGoodTuple_iff_exists_permMonomial`.
- `GradedLieAlgebra.mem_gradedTIdeal_multihom_decompose`, `GradedLieAlgebra.exists_generator_family_of_rank_le_one`, `GradedLieAlgebra.gradedMonomial_mem_gradedTIdeal_iff_of_rank_le_one`, `GradedLieAlgebra.gradedTIdeal_eq_tIdealSpan_multilinear_of_rank_le_one`, `GradedLieAlgebra.eq_gradedTIdeal_of_stdMultilinear_le`.

**Sources**: [Bahturin, Mikhalev, Petrogradsky & Zaicev 1992](https://doi.org/10.1515/9783110851205), *Infinite Dimensional Lie Superalgebras*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Free $G$-Algebras, Associative-Lie $G$-Pairs, and Weak $G$-Identities

`PaperLib.Algebra.PolynomialIdentity.GroupAction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/GroupAction/Basic.lean) · 60 public theorems · 14 definitions · 925 lines

This module develops the general theory of group actions on associative algebras and associative-Lie pairs, free associative $G$-algebras `FreeAlgebra R (X × G)`, free Lie $G$-subalgebras, group-algebra operator representations, $G$-polynomial identities, weak $G$-polynomial identities, generated weak $G$-ideals, normal-form basis criteria, faithful quotient reductions, and conjugation invariance:

1. **Free associative $G$-algebra and group-algebra operators (`FreeAlgebra.groupActionHom`, `Algebra.groupAlgebraRep`, `FreeAlgebra.freeLieGSubalgebra`, `FreeAlgebra.liftG`)**: the natural left `G`-action on `FreeAlgebra R (X × G)` shifting generator indices `(x, h) ↦ (x, g * h)`, the induced `R`-algebra representation `MonoidAlgebra R G →ₐ[R] Module.End R A` of any `G`-action, the free Lie $G$-subalgebra generated by `Set.range (FreeAlgebra.ι R)` and its `G`- and `MonoidAlgebra R G`-invariance, and the universal equivariant lift `FreeAlgebra.liftG`.
2. **Associative-Lie $G$-pairs, weak $G$-identities, and weak $G$-ideals (`Algebra.IsGInvariantLieSubalgebra`, `Algebra.SatisfiesGPoly`, `Algebra.gTIdeal`, `Algebra.SatisfiesWeakGPoly`, `Algebra.weakGTIdeal`, `FreeAlgebra.IsGPairEnd`, `FreeAlgebra.IsWeakGTIdeal`, `FreeAlgebra.weakGTIdealSpan`)**: $G$-identities and weak $G$-identities for $(A, L)$, endomorphisms of the free $G$-pair, generated weak $G$-ideals, one-step `liftG` substitution closure, and normal-form basis criteria (`Algebra.weakGTIdeal_eq_weakGTIdealSpan_of_span_quotient`, `Algebra.weakGTIdeal_eq_weakGTIdealSpan_of_submodule_span`).
3. **Faithful quotient reduction and conjugation invariance (`Algebra.mem_weakGTIdeal_iff_map_quotient`, `Algebra.mem_gTIdeal_iff_map_quotient`, `Algebra.weakGTIdeal_eq_of_conj`, `Algebra.gTIdeal_eq_of_conj`)**: descent of weak and ordinary $G$-identities modulo a normal subgroup contained in `φ.ker`, and invariance of weak and ordinary $G$-ideals under conjugate automorphism actions.
4. **Separating matrix witness**: concrete faithful `Multiplicative (ZMod 2)` conjugation action on `Matrix (Fin 2) (Fin 2) ℚ` and `LieAlgebra.SpecialLinear.sl (Fin 2) ℚ` separating weak $G$-identities from ordinary $G$-identities and non-identities.

**Main declarations**

- `FreeAlgebra.groupActionHom`, `Algebra.groupAlgebraRep`, `FreeAlgebra.freeLieGSubalgebra`, `FreeAlgebra.liftG`, `FreeAlgebra.eq_liftG_of_equivariant`.
- `Algebra.IsGInvariantLieSubalgebra`, `Algebra.SatisfiesGPoly`, `Algebra.gTIdeal`, `Algebra.SatisfiesWeakGPoly`, `Algebra.weakGTIdeal`, `Algebra.weakGTIdeal_top_eq_gTIdeal`.
- `FreeAlgebra.IsGPairEnd`, `FreeAlgebra.isGPairEnd_liftG`, `FreeAlgebra.IsWeakGTIdeal`, `FreeAlgebra.weakGTIdealSpan`, `FreeAlgebra.isWeakGTIdeal_weakGTIdealSpan`, `FreeAlgebra.liftG_mem_weakGTIdealSpan`, `Algebra.isWeakGTIdeal_weakGTIdeal`.
- `Algebra.weakGTIdeal_eq_weakGTIdealSpan_of_span_quotient`, `Algebra.weakGTIdeal_eq_weakGTIdealSpan_of_submodule_span`.
- `Algebra.mem_weakGTIdeal_iff_map_quotient`, `Algebra.mem_gTIdeal_iff_map_quotient`, `Algebra.weakGTIdeal_eq_of_conj`, `Algebra.gTIdeal_eq_of_conj`.
- `Algebra.z2MatrixActionRat`, `Algebra.z2MatrixActionRat_weakGTIdeal_witness`.

**Sources**: [Kharchenko 1975](https://doi.org/10.1007/bf01668425), *Generalized identities with automorphisms*; [Giambruno, Mishchenko & Zaicev 2002](https://doi.org/10.1112/s0024610702003435), *Group Actions and Asymptotic Behavior of Graded Polynomial Identities*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*


### Duality Between Finite Abelian Group Actions and Gradings on Algebras and Pairs

`PaperLib.Algebra.PolynomialIdentity.GroupAction.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/GroupAction/Duality.lean) · 63 public theorems · 11 definitions · 1,425 lines

This module develops the Pontryagin--Fourier duality between automorphic actions of a finite abelian group `G` over a splitting field `K` (`[HasEnoughRootsOfUnity K (Monoid.exponent G)]`) and internal gradings by its character group `G →* Kˣ`, together with its consequences for equivariant maps, free $G$-algebras, ordinary $G$-polynomial identities, and weak $G$-polynomial identities of associative-Lie $G$-pairs:

1. **Action-to-character-grading (`Algebra.charGrading`)**: for any action `φ : G →* (A ≃ₐ[K] A)`, the eigenspace submodules `Algebra.charGrading K φ χ`, idempotent characterization via `MonoidAlgebra.charIdem` (`Algebra.mem_charGrading_iff_charIdem`), the decomposition linear map `Algebra.charGradingDecomposeHom`, internal `GradedAlgebra` instance `Algebra.instGradedAlgebraCharGrading`, and complex root-of-unity availability `Algebra.hasEnoughRootsOfUnity_complex`.
2. **Grading-to-character-action (`GradedAlgebra.charAction`) and duality characterizations**: the dual character action `(G →* Kˣ) →* (A ≃ₐ[K] A)` scaling `𝒜 (Additive.ofMul g)` by `χ g`, equivalence between graded submodules/Lie subalgebras and invariant submodules/Lie subalgebras (`GradedAlgebra.isHomogeneous_submodule_iff_invariant`, `Algebra.isHomogeneous_submodule_charGrading_iff`), and both sharp common-eigenvector characterizations of homogeneous elements (`GradedAlgebra.isHomogeneous_elem_iff_exists_char_eigenvector`, `GradedAlgebra.isHomogeneous_elem_iff_common_eigenvector`, `Algebra.mem_charGrading_iff_eigenvector`, `Algebra.isHomogeneousElem_charGrading_iff_common_eigenvector`).
3. **Equivariant vs. graded homomorphisms (`FreeAlgebra.isGEquivariant_iff_isGradedHom`)**: an algebra homomorphism out of `FreeAlgebra K (X × G)` is `G`-equivariant if and only if it is homogeneous for `Algebra.charGrading`.
4. **Weak graded identities and free $G$-algebra / free $\widehat{G}$-graded algebra isomorphism**: weak graded identities and ideals (`GradedAlgebra.SatisfiesWeakGradedPoly`, `GradedAlgebra.weakGradedTIdeal`, `FreeAlgebra.IsWeakGradedPairEnd`, `FreeAlgebra.IsWeakGradedTIdeal`, `FreeAlgebra.weakGradedTIdealSpan`), the explicit graded algebra isomorphism `FreeAlgebra.freeGAlgEquivGraded` identifying `FreeAlgebra K (X × G)` (and `FreeAlgebra.freeLieGSubalgebra K X G`) with `FreeAlgebra K (X × (G →* Kˣ))` generated by `x^{e_χ}`, and exact transport of ordinary $G$-ideals, weak $G$-ideals, and generated weak $G$-ideals (`Algebra.gTIdeal_eq_comap_gradedTIdeal`, `Algebra.weakGTIdeal_eq_comap_weakGradedTIdeal`, `FreeAlgebra.mem_weakGTIdealSpan_iff_graded`).
5. **Concrete `ZMod 2` matrix witnesses**: diagonal/off-diagonal decomposition of `Algebra.charGrading ℚ Algebra.z2MatrixActionRat`, sharpness counterexample showing that an eigenvector for *some* character need not be homogeneous, and weak `ZMod 2`-identity transfer on `(Matrix (Fin 2) (Fin 2) ℚ, LieAlgebra.SpecialLinear.sl (Fin 2) ℚ)`.

**Main declarations**

- `Algebra.hasEnoughRootsOfUnity_complex`, `Algebra.charGrading`, `Algebra.mem_charGrading_iff`, `Algebra.mem_charGrading_iff_eigenvector`, `Algebra.mem_charGrading_iff_charIdem`, `Algebra.instSetLikeGradedMonoidCharGrading`, `Algebra.charGradingDecomposeHom`, `Algebra.instGradedAlgebraCharGrading`, `Algebra.coe_decompose_charGrading`, `Algebra.isHomogeneous_submodule_charGrading_iff`, `Algebra.isHomogeneous_lieSubalgebra_charGrading_iff`, `Algebra.isHomogeneousElem_charGrading_iff_common_eigenvector`.
- `GradedAlgebra.charActionAlgHom`, `GradedAlgebra.charAction`, `GradedAlgebra.charAction_apply_of_mem`, `GradedAlgebra.coe_decompose_charAction`, `GradedAlgebra.isHomogeneous_submodule_iff_invariant`, `GradedAlgebra.isHomogeneous_lieSubalgebra_iff_invariant`, `GradedAlgebra.isHomogeneous_elem_iff_exists_char_eigenvector`, `GradedAlgebra.isHomogeneous_elem_iff_common_eigenvector`, `GradedAlgebra.isHomogeneous_elem_tfae`.
- `FreeAlgebra.isGEquivariant_iff_isGradedHom`.
- `GradedAlgebra.SatisfiesWeakGradedPoly`, `GradedAlgebra.weakGradedTIdeal`, `FreeAlgebra.IsWeakGradedPairEnd`, `FreeAlgebra.IsWeakGradedTIdeal`, `FreeAlgebra.weakGradedTIdealSpan`, `GradedAlgebra.isWeakGradedTIdeal_weakGradedTIdeal`, `GradedAlgebra.weakGradedTIdeal_eq_weakGradedTIdealSpan_of_span_quotient`, `GradedAlgebra.weakGradedTIdeal_eq_weakGradedTIdealSpan_of_submodule_span`.
- `FreeAlgebra.freeGAlgEquivGraded`, `FreeAlgebra.freeGAlgEquivGraded_ι`, `FreeAlgebra.freeGAlgEquivGraded_symm_ι`, `FreeAlgebra.freeGAlgEquivGraded_charIdem_ι`, `FreeAlgebra.freeGAlgEquivGraded_mem_freeLie_iff`, `Algebra.gTIdeal_eq_comap_gradedTIdeal`, `Algebra.weakGTIdeal_eq_comap_weakGradedTIdeal`, `FreeAlgebra.mem_weakGTIdealSpan_iff_graded`, `Algebra.weakGTIdeal_eq_weakGTIdealSpan_of_graded`.
- `Algebra.z2SignCharRat`, `Algebra.mem_charGrading_z2MatrixActionRat_zero_iff`, `Algebra.mem_charGrading_z2MatrixActionRat_sign_iff`, `Algebra.z2MatrixActionRat_not_homogeneous_of_some_eigenvector`, `Algebra.z2MatrixActionRat_duality_weakIdentity_witness`.

**Sources**: [Bergen & Cohen 1986](https://doi.org/10.1112/blms/18.2.159), *Actions of Commutative Hopf Algebras*; [Giambruno, Mishchenko & Zaicev 2002](https://doi.org/10.1112/s0024610702003435), *Group Actions and Asymptotic Behavior of Graded Polynomial Identities*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*


### Levitzki's Nil-Ideal Lemma, Prime Extensions, and Polynomial Jacobson Vanishing

`PaperLib.Algebra.PolynomialIdentity.JacobsonPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/JacobsonPrime.lean) · 9 public theorems · 2 definitions · 788 lines

This module establishes the noncommutative prime-ring and Jacobson-radical prerequisites for Rowen's central ideal intersection theorem over associative unital rings:

1. **Levitzki's nil-ideal vanishing lemma**: in a prime `K`-algebra `C` over a field `K` satisfying a nonzero homogeneous multilinear polynomial identity (or `[Algebra.IsPI K C]`), every nil two-sided ideal vanishes (`TwoSidedIdeal.eq_bot_of_isNil_of_satisfiesPoly_multilinear`, `TwoSidedIdeal.eq_bot_of_isNil_of_isPI`).
2. **Primality permanence under polynomial, Laurent, and central regular Ore extensions**: `Polynomial.isPrimeRing`, `LaurentPolynomial.isPrimeRing`, and `OreLocalization.isPrimeRing_of_isCentralSubmonoid`.
3. **Amitsur's polynomial Jacobson radical vanishing**: multilinear polynomial satisfaction lifts from `A` to `LaurentPolynomial A` and `A[X]`, forcing `Ring.jacobson (LaurentPolynomial A)[X] = ⊥` whenever `A` is a prime multilinear `PI`-algebra over a field `K` (`Ring.jacobson_polynomial_laurent_eq_bot`, `Ring.jacobson_polynomial_laurent_eq_bot_of_isPI`).

**Main declarations**

- `TwoSidedIdeal.eq_bot_of_isNil_of_satisfiesPoly_multilinear`, `TwoSidedIdeal.eq_bot_of_isNil_of_isPI`, `Polynomial.isPrimeRing`, `LaurentPolynomial.isPrimeRing`, `OreLocalization.isPrimeRing_of_isCentralSubmonoid`.
- `Algebra.SatisfiesPoly.laurentPolynomial_of_multilinear`, `Algebra.SatisfiesPoly.polynomial_of_multilinear`, `Ring.jacobson_polynomial_laurent_eq_bot`, `Ring.jacobson_polynomial_laurent_eq_bot_of_isPI`.

**Sources**: [Amitsur 1956](https://doi.org/10.4153/cjm-1956-040-9), *Radicals of Polynomial Rings*; [Rowen 1973](https://doi.org/10.1090/s0002-9904-1973-13162-3), *Some results on the center of a ring with polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*


### Kaplansky's Structure Theorem for Primitive and Simple PI-Algebras

`PaperLib.Algebra.PolynomialIdentity.Kaplansky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Kaplansky.lean) · 8 public theorems · 1 definitions · 526 lines

This module proves Kaplansky's structure theorems for left primitive and simple polynomial identity (`PI`) algebras using multilinearization and scalar-extension invariance (`PaperLib.Algebra.PolynomialIdentity.Multilinearization`), the matrix-unit staircase obstruction (`PaperLib.Algebra.PolynomialIdentity.StandardIdentity`), Jacobson--Chevalley density (`TauCeti.RingTheory.Semisimple.DoubleCentralizer`), and maximal-subfield splitting (`TauCeti.Algebra.CentralSimple.Subfield`, `TauCeti.Algebra.CentralSimple.Degree`):

1. **Left primitive `PI`-algebras**:
- `Algebra.finrank_end_op_and_algEquiv_matrix_of_multilinear` and `Algebra.finrank_end_op_and_algEquiv_matrix_of_satisfiesPoly`: any algebra admitting a faithful simple left module `M` and satisfying a nonzero polynomial identity of degree `≤ d` (or a multilinear identity of degree `1 ≤ m₀ ≤ d` with a coefficient acting non-trivially on `M`) has `Module.Finite E M`, `1 ≤ Module.finrank E M`, `2 * Module.finrank E M ≤ d`, `A ≃ₐ Module.End E M`, and `A ≃ₐ Matrix (Fin (Module.finrank E M)) (Fin (Module.finrank E M)) Eᵐᵒᵖ` (simple Artinian), where `E = Module.End A M`.
- `IsLeftPrimitiveRing.exists_algEquiv_matrix_divisionRing_of_satisfiesPoly`: every left primitive `K`-algebra satisfying a nonzero polynomial of degree `≤ d` is simple Artinian and isomorphic over `K` to `Matrix (Fin m) (Fin m) D` for a division `K`-algebra `D` with `1 ≤ m` and `2 * m ≤ d`.
2. **Central division and simple `PI`-rings**:
- `DivisionRing.finiteDimensional_center_of_satisfiesPoly` and `IsSimpleRing.finiteDimensional_center_of_satisfiesPoly`: every central division `K`-algebra (and more generally every simple unital ring `A` over its center `Z = Subring.center A`) satisfying a nonzero polynomial of degree `≤ d` is finite-dimensional of dimension `n ^ 2` with `1 ≤ n`, `2 * n ≤ d`, and splits as `Matrix (Fin n) (Fin n) (AlgebraicClosure _)` over the algebraic closure.
- `IsSimpleRing.nonempty_algEquiv_matrix_algebraicClosure_of_algEquiv_matrix`: splitting corollary over `AlgebraicClosure K` for `A ≃ₐ[K] Matrix (Fin m) (Fin m) D`.
3. **Concrete `[Nontrivial]` witnesses**:
- `Matrix.satisfiesPoly_fin_two_rat_kaplansky_witness`: `Matrix (Fin 2) (Fin 2) ℚ` satisfies `S_4` and no nonzero polynomial identity of degree `≤ 3`.
- `Module.End.not_isPI_finsupp_rat`: `Module.End ℚ (ℕ →₀ ℚ)` is nontrivial and left primitive, yet is not a `PI`-algebra.

**Main declarations**

- `Algebra.finrank_end_op_and_algEquiv_matrix_of_multilinear`, `Algebra.finrank_end_op_and_algEquiv_matrix_of_satisfiesPoly`, `IsLeftPrimitiveRing.exists_algEquiv_matrix_divisionRing_of_satisfiesPoly`, `DivisionRing.finiteDimensional_center_of_satisfiesPoly`, `IsSimpleRing.finiteDimensional_center_of_satisfiesPoly`, `IsSimpleRing.nonempty_algEquiv_matrix_algebraicClosure_of_algEquiv_matrix`.
- `Matrix.satisfiesPoly_fin_two_rat_kaplansky_witness`, `Module.End.not_isPI_finsupp_rat`.

**Sources**: [Kaplansky 1948](https://doi.org/10.1090/s0002-9904-1948-09049-8), *Rings with a polynomial identity*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Lie Polynomials, Lie Ideals of Polynomial Values, and Double-Commutator Generation

`PaperLib.Algebra.PolynomialIdentity.LieTIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/LieTIdeal.lean) · 38 public theorems · 7 definitions · 1,092 lines

This module develops Lie polynomials in `FreeAlgebra R X`, the `R`-linear span `L_p(A)` of values of a noncommutative polynomial on an `R`-algebra `A`, Lie-ideal structure of `L_p(A)` for multilinear polynomials, square generation `A = L + L²` from commutator-ideal generation, and the generation theorem for multilinear Lie polynomials that are not `2 × 2` matrix identities:

1. **Lie polynomials (`FreeAlgebra.IsLiePoly`)**: membership in the `R`-Lie subalgebra of `FreeAlgebra R X` generated by the indeterminates `Set.range (FreeAlgebra.ι R)`, functoriality under variable renaming, and containment in `TauCeti.commutatorSubmodule` and the commutator $T$-ideal when degree-`1` word coefficients vanish.
2. **Value spans and Lie ideals (`Algebra.evalSpan`, `NonUnitalAlgebra.evalMultilinearSpan`, `NonUnitalAlgebra.isLieIdeal_evalMultilinearSpan`, `Algebra.isLieIdeal_evalSpan_multilinearPoly`, `AddSubgroup.IsLieIdeal.sup_closure_mul_eq_top`, `Submodule.sup_sq_eq_top_of_isLieIdeal`)**: the `R`-submodule `L_p(A)` spanned by evaluations of `p` on `A`, its Lie-ideal property when `p` is multilinear (for arbitrary possibly non-unital associative `R`-algebras in degree `m + 1` and unital `R`-algebras in all degrees `m`), and the characteristic-free identity `A = L + L²` whenever `([L, L]) = A`.
3. **Generation by nonmatrix multilinear Lie polynomials (`Algebra.evalSpan_sup_sq_eq_top_of_isLiePoly`, `Algebra.doubleCommutatorSpan_sup_sq_eq_top`, `Algebra.commutator_eq_top_tfae`)**: over a field `F` with `(2 : F) ≠ 0`, any multilinear Lie polynomial `p` in `m ≥ 2` variables that does not vanish identically on `M₂(F)` satisfies `A = L_p(A) + L_p(A)²` on every unital `F`-algebra `A` with `TwoSidedIdeal.commutator A = ⊤`, yielding the `List.TFAE` equivalence for the double commutator `[[x₀, x₁], [x₂, x₃]]` together with characteristic-`0` matrix witnesses and sharpness of the Lie-polynomial hypothesis.

**Main declarations**

- `FreeAlgebra.IsLiePoly`, `FreeAlgebra.isLiePoly_ι`, `FreeAlgebra.IsLiePoly.lie`, `FreeAlgebra.IsLiePoly.rename`, `FreeAlgebra.IsLiePoly.mem_commutatorSubmodule_of_varDegree`, `FreeAlgebra.IsLiePoly.mem_tIdealSpan_commutatorPolyNat`.
- `Algebra.evalSpan`, `NonUnitalAlgebra.multilinearEval`, `NonUnitalAlgebra.evalMultilinearSpan`, `NonUnitalAlgebra.multilinearEval_eq_lift`, `NonUnitalAlgebra.evalMultilinearSpan_eq_evalSpan`, `NonUnitalAlgebra.isLieIdeal_evalMultilinearSpan`, `Algebra.isLieIdeal_evalSpan_multilinearPoly`, `AddSubgroup.IsLieIdeal.sup_closure_mul_eq_top`, `Submodule.sup_sq_eq_top_of_isLieIdeal`.
- `Algebra.evalSpan_sup_sq_eq_top_of_isLiePoly`, `FreeAlgebra.doubleCommutatorPoly`, `Algebra.doubleCommutatorSpan`, `Algebra.doubleCommutatorSpan_sup_sq_eq_top`, `Algebra.commutator_eq_top_tfae`, `Matrix.doubleCommutatorSpan_fin_two_rat_witness`, `Matrix.nonLie_central_multilinear_fin_two_rat_witness`.

**Sources**: [Herstein 1961](https://doi.org/10.1090/s0002-9904-1961-10666-6), *Lie and Jordan structures in simple associative rings*; [Brešar, Chebotar & Martindale 2007](https://doi.org/10.1007/978-3-7643-7796-0), *Functional Identities*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Locally A-Graded Algebras and the Standard Identity $S_{2n^2 - n + 1} = 0$

`PaperLib.Algebra.PolynomialIdentity.LocallyAGraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/LocallyAGraded.lean) · 44 public theorems · 15 definitions · 1,165 lines

This module formalizes **locally A-graded algebras** of size `n` over an arbitrary commutative ring `R`, proves closure under algebra isomorphisms, homogeneous subalgebras, and homogeneous two-sided quotients, establishes canonical matrix and quiver path-algebra families, and proves via sign-reversing involutions that every locally A-graded algebra of size `n` satisfies $S_{2n^2 - n + 1} = 0$ and is therefore a `PI`-algebra.

**Main declarations**

- `Algebra.LocallyAGradedBasis`, `Algebra.IsLocallyAGraded`, `Algebra.isLocallyAGraded_iff`, `Algebra.LocallyAGradedBasis.gradedPiece`, `Algebra.LocallyAGradedBasis.iSup_gradedPiece_eq_top`, `Algebra.LocallyAGradedBasis.iSupIndep_gradedPiece`.
- `Algebra.LocallyAGradedBasis.map`, `AlgEquiv.isLocallyAGraded_iff`, `Algebra.LocallyAGradedBasis.subalgebra`, `Algebra.IsLocallyAGraded.subalgebra`, `Algebra.LocallyAGradedBasis.quotient`, `Algebra.IsLocallyAGraded.quotient`.
- `Algebra.LocallyAGradedBasis.commute_basis_of_diag`, `Algebra.LocallyAGradedBasis.prod_map_basis_eq_zero_or_basis`, `Algebra.LocallyAGradedBasis.standardIdentity_eq_zero_of_two_diag`, `Algebra.LocallyAGradedBasis.standardIdentity_eq_zero_of_three_offDiag`, `Algebra.IsLocallyAGraded.standardIdentity_eq_zero`, `Algebra.IsLocallyAGraded.satisfiesPoly_standardPoly`, `Algebra.IsLocallyAGraded.isPI`, `Algebra.IsLocallyAGraded.mul_comm_of_one`, `Algebra.IsLocallyAGraded.commRingOfOne`, `Algebra.isLocallyAGraded_self_one`, `Algebra.isLocallyAGraded_one_sharp`.
- `Matrix.locallyAGradedBasis`, `Matrix.isLocallyAGraded`, `Matrix.isLocallyAGraded_blockTriangularSubalgebra`, `Algebra.LocallyAGradedBasis.pathAlgebra`, `Algebra.isLocallyAGraded_pathAlgebra`, `Algebra.isLocallyAGraded_pathAlgebra_lineQuiver`, `Algebra.isLocallyAGraded_pathAlgebra_cyclicQuiver`, `Algebra.isLocallyAGraded_pathAlgebra_quotient`, `Algebra.not_isPI_freeAlgebra_fin_two`, `Algebra.not_isLocallyAGraded_freeAlgebra_fin_two`.

**Sources**: [Bahturin & Zaicev 2002](https://doi.org/10.4153/cmb-2002-051-x), *Group Gradings on Matrix Algebras*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Swan 1963](https://doi.org/10.1090/s0002-9939-1963-0149468-6), *An application of graph theory to algebra*; [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*


### Mal'tsev's Theorem for Upper Triangular Matrix Algebras $UT_n(F)$

`PaperLib.Algebra.PolynomialIdentity.Malcev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Malcev.lean) · 12 public theorems · 19 definitions · 1,089 lines

This module formalizes Mal'tsev's theorem characterizing the polynomial identities of upper triangular matrix algebras over fields of characteristic zero:

- The commutator-product polynomial $u_n = [x_0, x_1]\cdots[x_{2n-2}, x_{2n-1}]$ (`FreeAlgebra.commutatorProdPoly`), together with multilinearity on `Finset.range (2 * n)` and evaluation lemmas.
- Universal satisfaction of $u_n$ by $UT_n(R)$ over any commutative ring `R` (`Algebra.satisfiesPoly_commutatorProdPoly_blockTriangularSubalgebra`).
- Mal'tsev's theorem (`Algebra.tIdeal_blockTriangularSubalgebra`): over any field `F` of characteristic zero, $\mathrm{Id}_{\mathbb{N}}(UT_n(F)) = \langle u_n \rangle_T$.
- Base cases (`n = 0`, `n = 1`) and exact sharpness for every `k < n` over any nontrivial commutative ring (`Algebra.not_satisfiesPoly_commutatorProdPoly_blockTriangularSubalgebra_of_lt`).

**Main declarations**

- `FreeAlgebra.commutatorProdPoly`, `FreeAlgebra.commutatorProdPoly_zero`, `FreeAlgebra.commutatorProdPoly_succ`, `FreeAlgebra.lift_commutatorProdPoly`, `FreeAlgebra.isMultilinearOn_commutatorProdPoly`, `FreeAlgebra.isMultilinear_commutatorProdPoly`.
- `Algebra.satisfiesPoly_commutatorProdPoly_blockTriangularSubalgebra`, `Algebra.tIdeal_blockTriangularSubalgebra`, `Algebra.tIdeal_blockTriangularSubalgebra_zero`, `Algebra.tIdeal_blockTriangularSubalgebra_one`, `Algebra.not_satisfiesPoly_commutatorProdPoly_blockTriangularSubalgebra_of_lt`, `Algebra.commutatorProdPoly_one_not_mem_tIdeal_blockTriangular_two_rat`.

**Sources**: [Mal'tsev 1971](https://doi.org/10.1007/bf02219811), *Basis for identities of the algebra of upper triangular matrices*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Di Vincenzo, Koshlukov & La Scala 2006](https://doi.org/10.1016/j.aam.2005.07.004), *Involutions for upper triangular matrix algebras*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Monic Noncommutative Polynomials, Minimal PI Degrees, and Central Generation

`PaperLib.Algebra.PolynomialIdentity.MinimalDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/MinimalDegree.lean) · 42 public theorems · 4 definitions · 460 lines

Flags: 2 formalization caveats

This module develops monic noncommutative polynomials over commutative semirings and rings, defines the minimal polynomial-identity degree `Algebra.minPIDegree` and PI degree `Algebra.piDegree` over `ℤ`, computes their exact values on commutative rings (`2` and `1`), matrix rings (`2 * n` and `n`), and free algebras (`0`), establishes functorial monotonicity under injective/surjective ring homomorphisms and invariance under ring isomorphisms and opposite rings (`Aᵐᵒᵖ`), and deduces standard polynomial identities from finite generation over a central subring:

1. **Monic noncommutative polynomials (`FreeAlgebra.IsMonic`)**: existence of a maximal-length word of length `f.totalDegree` with word coefficient `1`, specialization to `FreeAlgebra.multilinearPoly`, `FreeAlgebra.standardPoly`, and `FreeAlgebra.commutatorPoly`, and preservation under word reversal `FreeAlgebra.reverseOpEquiv`.
2. **Minimal PI degree and PI degree (`Algebra.minPIDegree`, `Algebra.piDegree`)**: degree-`1` obstruction over nontrivial rings, exact values on nontrivial commutative rings and `Matrix (Fin n) (Fin n) R`, vanishing on `FreeAlgebra ℚ ℕ`, homomorphism monotonicity, `RingEquiv` invariance, and `MulOpposite` invariance `minPIDegree Aᵐᵒᵖ = minPIDegree A` and `piDegree Aᵐᵒᵖ = piDegree A`.
3. **Finite central module criterion**: rings finitely spanned over a central subring satisfy standard alternating identities and are `PI`-algebras.

**Main declarations**

- `FreeAlgebra.IsMonic`, `FreeAlgebra.isMonic_def`, `FreeAlgebra.isMonic_iff`, `FreeAlgebra.IsMonic.hasUnitWordCoeff`, `FreeAlgebra.IsMonic.ne_zero`, `FreeAlgebra.totalDegree_multilinearPoly_of_one`, `FreeAlgebra.isMonic_multilinearPoly`, `FreeAlgebra.standardPoly_eq_multilinearPoly`, `FreeAlgebra.standardPoly_two`, `FreeAlgebra.isMonic_standardPoly`, `FreeAlgebra.isMonic_commutatorPoly`, `FreeAlgebra.totalDegree_unop_reverseOpEquiv`, `FreeAlgebra.isMonic_unop_reverseOpEquiv_iff`.
- `Algebra.monicPIDegreeSet`, `Algebra.minPIDegree`, `Algebra.piDegree`, `Algebra.minPIDegree_le_of_satisfiesPoly`, `Algebra.not_satisfiesPoly_of_isMonic_of_totalDegree_eq_one`, `Algebra.minPIDegree_of_commRing`, `Algebra.piDegree_of_commRing`, `Algebra.minPIDegree_and_piDegree_int`, `Algebra.minPIDegree_and_piDegree_freeAlgebra_nat`, `Algebra.minPIDegree_and_piDegree_le_of_injective`, `Algebra.minPIDegree_and_piDegree_le_of_surjective`, `RingEquiv.minPIDegree_eq`, `RingEquiv.piDegree_eq`, `Algebra.minPIDegree_mulOpposite`, `Algebra.piDegree_mulOpposite`.
- `Algebra.satisfiesPoly_standardPoly_of_span_subring_le_center`, `Algebra.isPI_of_finite_subring_le_center`, `Algebra.isPI_of_finite_center`, `Matrix.minPIDegree_eq_two_mul`, `Matrix.piDegree_eq`, `Matrix.minPIDegree_and_piDegree_fin_two_int`.

**Sources**: [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*


### Variable Degree, Partial Linearization, and Kaplansky's Multilinearization Theorem

`PaperLib.Algebra.PolynomialIdentity.Multilinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Multilinearization.lean) · 49 public theorems · 14 definitions · 1,209 lines

This module develops Kaplansky's multilinearization procedure for noncommutative polynomial identities and scalar-extension invariance of homogeneous multilinear identities:

1. **Variable degree, total degree, partial linearization, and multilinear evaluation (`FreeMonoid.varDegree`, `FreeAlgebra.totalDegree`, `FreeAlgebra.varDegree`, `FreeAlgebra.IsLinearIn`, `FreeAlgebra.IsIndependentOf`, `FreeAlgebra.zeroSubst`, `FreeAlgebra.partialLinearize`, `Algebra.multilinearEval`)**: variable-occurrence counts and total word lengths in `FreeAlgebra R X`, coordinate zero-substitution projections $\pi_{x \mapsto 0}$, partial difference operators $\Delta_x^{y_1, y_2}$ into `FreeAlgebra R (Option (Option {z : X // z ≠ x}))`, and bundled `R`-multilinear evaluation maps `(Fin d → A) →ₘₗ[R] A`.
2. **Kaplansky's multilinearization theorem and scalar-extension invariance (`Algebra.exists_multilinear_satisfiesPoly_of_satisfiesPoly`, `Algebra.exists_multilinear_satisfiesPoly_of_ne_zero`, `Algebra.SatisfiesPoly.baseChange_of_multilinear`, `Algebra.SatisfiesPoly.baseChange_algebra_of_multilinear`)**: eliminating higher variable powers while preserving upper degree bounds and unit leading coefficients (yielding a monic homogeneous multilinear identity `FreeAlgebra.multilinearPoly R c` of degree `m ≤ d` with `c 1 = 1`), and invariance of multilinear polynomial satisfaction under tensor-product base change `S ⊗[R] A`.

**Main declarations**

- `FreeMonoid.varDegree`, `FreeAlgebra.totalDegree`, `FreeAlgebra.varDegree`, `FreeAlgebra.IsLinearIn`, `FreeAlgebra.IsIndependentOf`, `FreeAlgebra.zeroSubst`, `FreeAlgebra.partialLinearize`, `Algebra.multilinearEval`.
- `Algebra.exists_multilinear_satisfiesPoly_of_satisfiesPoly`, `Algebra.exists_multilinear_satisfiesPoly_of_ne_zero`, `Algebra.SatisfiesPoly.baseChange_of_multilinear`, `Algebra.SatisfiesPoly.baseChange_algebra_of_multilinear`.

**Sources**: [Kaplansky 1948](https://doi.org/10.1090/s0002-9904-1948-09049-8), *Rings with a polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Non-Unital Polynomial Identities and Ordinary Codimensions

`PaperLib.Algebra.PolynomialIdentity.NonUnital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/NonUnital.lean) · 93 public theorems · 14 definitions · 1,040 lines

This module develops the foundations of polynomial identities for non-unital associative algebras over commutative semirings and rings, ordinary verbal $T$-ideals, the multilinear space $P_n$, and the ordinary codimension sequence $c_n(A)$:

1. **Non-unital free associative algebras (`NonUnitalFreeAlgebra`)**: realized directly as `MonoidAlgebra R (FreeSemigroup X)` with generator insertion `NonUnitalFreeAlgebra.of`, universal evaluation `NonUnitalFreeAlgebra.eval`, functorial variable renaming `NonUnitalFreeAlgebra.rename`, and coefficient preservation under injective renaming.
2. **Non-unital polynomial satisfaction, `PI`-algebras, and ordinary $T$-ideals**: `NonUnitalAlgebra.SatisfiesPoly`, `NonUnitalAlgebra.HasUnitWordCoeff`, `NonUnitalAlgebra.IsPI`, closure under algebraic operations, endomorphisms, surjective pushforward, and injective reflection, the unital-to-non-unital bridge `NonUnitalAlgebra.isPI_of_algebra_isPI`, `PI` theorems for commutative, nilpotent, and subsingleton non-unital algebras, and `NonUnitalAlgebra.ordinaryTIdeal`.
3. **Ordinary multilinear spaces and codimensions**: `FreeSemigroup.ofFin`, permutation words `NonUnitalFreeAlgebra.permWord`, permutation monomials `NonUnitalFreeAlgebra.permMonomial`, the multilinear submodule `NonUnitalFreeAlgebra.multilinearSubmodule` with canonical basis `NonUnitalFreeAlgebra.multilinearBasis` of rank `n!`, `NonUnitalAlgebra.codim` with the upper bound `codim F A n ≤ n!`, and separating `[Nontrivial]` witnesses over `ℚ`.

**Main declarations**

- `NonUnitalFreeAlgebra`, `NonUnitalFreeAlgebra.of`, `NonUnitalFreeAlgebra.hom_ext`, `NonUnitalFreeAlgebra.eval`, `NonUnitalFreeAlgebra.comp_eval`, `NonUnitalFreeAlgebra.rename`, `NonUnitalFreeAlgebra.coeff_rename_of_injective`.
- `NonUnitalAlgebra.SatisfiesPoly`, `NonUnitalAlgebra.HasUnitWordCoeff`, `NonUnitalAlgebra.hasUnitWordCoeff_iff_ne_zero`, `NonUnitalAlgebra.IsPI`, `NonUnitalAlgebra.isPI_of_algebra_isPI`, `NonUnitalAlgebra.isPI_iff_exists_ne_zero`, `NonUnitalAlgebra.isPI_of_nonUnitalCommRing`, `NonUnitalAlgebra.isPI_of_subsingleton`, `NonUnitalAlgebra.isPI_of_nilpotent`, `NonUnitalAlgebra.ordinaryTIdeal`.
- `FreeSemigroup.ofFin`, `NonUnitalFreeAlgebra.permWord`, `NonUnitalFreeAlgebra.permMonomial`, `NonUnitalFreeAlgebra.multilinearSubmodule`, `NonUnitalFreeAlgebra.multilinearBasis`, `NonUnitalFreeAlgebra.finrank_multilinearSubmodule`, `NonUnitalAlgebra.codim`, `NonUnitalAlgebra.codim_zero`, `NonUnitalAlgebra.codim_le_factorial`.
- `NonUnitalAlgebra.isPI_rat`, `NonUnitalAlgebra.not_isPI_nonUnitalFreeAlgebra`, `NonUnitalAlgebra.not_isPI_nonUnitalFreeAlgebra_rat`, `NonUnitalAlgebra.codim_rat_eq_one`, `NonUnitalAlgebra.codim_nonUnitalFreeAlgebra_eq_factorial`.

**Sources**: [Regev 1972](https://doi.org/10.1007/bf02762615), *Existence of identities in A ⊗ B*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*


### Multihomogeneous Decomposition and Non-Unital $T$-Ideal Reciprocity

`PaperLib.Algebra.PolynomialIdentity.NonUnitalHomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/NonUnitalHomogeneous.lean) · 45 public theorems · 7 definitions · 849 lines

This module develops variable degrees, multihomogeneous decompositions, finite-dimensionality of multihomogeneous components, infinite-field multihomogeneity of non-unital polynomial identities (Giambruno–Zaicev Theorem 1.3.2), and non-unital quotient reciprocity for `NonUnitalFreeAlgebra`:

1. **Free-semigroup variable degrees and multidegrees (`FreeSemigroup.varDegree`, `FreeSemigroup.wordMultidegree`)**: letter-occurrence counts, additivity under word concatenation, and finiteness of `{w : FreeSemigroup X // w.wordMultidegree = d}`.
2. **Homogeneous and multihomogeneous parts (`NonUnitalFreeAlgebra.varDegreePart`, `NonUnitalFreeAlgebra.multidegreePart`, `NonUnitalFreeAlgebra.multidegreeSubmodule`)**: linear projection onto fixed variable degree or multidegree, finite support decomposition `sum_multidegreePart_support`, and `[Module.Finite R]` for `multidegreeSubmodule R X d`.
3. **Non-unital $T$-ideal reciprocity and infinite-field multihomogeneity**: `NonUnitalFreeAlgebra.IsTIdeal`, `NonUnitalAlgebra.ordinaryTwoSidedIdeal`, `NonUnitalAlgebra.ordinaryTIdeal_quotient_eq`, `NonUnitalAlgebra.isPI_iff_ordinaryTIdeal_ne_bot`, `NonUnitalAlgebra.SatisfiesPoly.multidegreePart_of_infinite`, and a `ZMod 2` finite-field counterexample (`NonUnitalAlgebra.not_satisfiesPoly_multidegreePart_zmod_two`).

**Main declarations**

- `FreeSemigroup.varDegree`, `FreeSemigroup.wordMultidegree`, `FreeSemigroup.finite_wordMultidegree_eq`.
- `NonUnitalFreeAlgebra.varDegreePart`, `NonUnitalFreeAlgebra.multidegreePart`, `NonUnitalFreeAlgebra.sum_multidegreePart_support`, `NonUnitalFreeAlgebra.multidegreeSubmodule`, `NonUnitalFreeAlgebra.instModuleFiniteMultidegreeSubmodule`.
- `NonUnitalFreeAlgebra.IsTIdeal`, `NonUnitalAlgebra.ordinaryTwoSidedIdeal`, `NonUnitalAlgebra.ordinaryTIdeal_quotient_eq`, `NonUnitalAlgebra.isPI_iff_ordinaryTIdeal_ne_bot`, `NonUnitalAlgebra.SatisfiesPoly.varDegreePart_of_infinite`, `NonUnitalAlgebra.SatisfiesPoly.multidegreePart_of_infinite`, `NonUnitalAlgebra.ordinaryTIdeal_multidegreePart_mem`, `NonUnitalAlgebra.not_satisfiesPoly_multidegreePart_zmod_two`.

**Sources**: [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*


### Partial Linearizations, Multidegree Gradings, and Brešar--Zelmanov $T$-Ideal Comparison

`PaperLib.Algebra.PolynomialIdentity.PartialLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/PartialLinearization.lean) · 36 public theorems · 10 definitions · 943 lines

This module develops verbal $T$-ideal spans, evaluation ideals, the `(X →₀ ℕ)`-multidegree grading and partial linearizations of $T$-ideals on `FreeAlgebra R X`, tensor-product base-change invariance for $T$-ideals closed under partial linearizations, and the Brešar--Zelmanov comparison theorem:

1. **$T$-ideal spans and verbal evaluation ideals**: `FreeAlgebra.tIdealSpan`, `Algebra.evalTwoSidedIdeal`, and `Algebra.evalTwoSidedIdeal_tIdealSpan_commutatorPolyNat`.
2. **Multidegree grading and partial linearizations**: `FreeMonoid.wordMultidegree`, `FreeAlgebra.multidegreeGrading`, `FreeAlgebra.multidegreePart`, `FreeAlgebra.multiVarProj`, `FreeAlgebra.substSumVars`, `FreeAlgebra.IsMultihomogeneous`, `FreeAlgebra.IsClosedUnderPartialLinearizations`, multihomogeneity of multilinear $T$-ideals, and `Algebra.SatisfiesPoly.baseChange_of_isClosedUnderPartialLinearizations`.
3. **Brešar--Zelmanov comparison theorem**: `Algebra.commutator_eq_top_imp_evalTwoSidedIdeal_eq_top` and `Algebra.evalTwoSidedIdeal_eq_top_iff_of_nonmatrix_commutator`.

**Main declarations**

- `FreeAlgebra.tIdealSpan`, `FreeAlgebra.isTIdeal_tIdealSpan`, `Algebra.evalTwoSidedIdeal`, `Algebra.evalTwoSidedIdeal_tIdealSpan_commutatorPolyNat`.
- `FreeMonoid.wordMultidegree`, `FreeAlgebra.multidegreeGrading`, `FreeAlgebra.multidegreePart`, `FreeAlgebra.multiVarProj`, `FreeAlgebra.IsMultihomogeneous`, `FreeAlgebra.IsClosedUnderPartialLinearizations`, `FreeAlgebra.isMultihomogeneous_iff_isClosedUnderPartialLinearizations`, `FreeAlgebra.isClosedUnderPartialLinearizations_tIdealSpan_of_multilinear`, `Algebra.SatisfiesPoly.baseChange_of_isClosedUnderPartialLinearizations`.
- `Algebra.commutator_eq_top_imp_evalTwoSidedIdeal_eq_top`, `Algebra.evalTwoSidedIdeal_eq_top_iff_of_nonmatrix_commutator`.

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Brešar, Chebotar & Martindale 2007](https://doi.org/10.1007/978-3-7643-7796-0), *Functional Identities*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*


### Posner's Theorem, PI-Degree Base-Change Invariance, and Simple Modules

`PaperLib.Algebra.PolynomialIdentity.Posner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Posner.lean) · 25 public theorems · 6 definitions · 971 lines

Constructs the Posner quotient of a prime ring and proves Posner's theorem, base-change invariance of `Algebra.piDegree`, and affine prime `PI` simple-module bounds and attainment.

**Public declarations** (extracted from source; the module docstring lists none)

`centerNonZero`, `coe_centerNonZero`, `centerNonZero_def`, `mem_centerNonZero_iff`, `isCentralSubmonoid_centerNonZero`, `isRegularSubmonoid_centerNonZero`, `zero_notMem_centerNonZero`, `PosnerQuotient`, `numeratorRingHom_centerNonZero_injective`, `oreDiv_mem_center_posnerQuotient_iff`, `oreDiv_ne_zero_posnerQuotient_iff`, `isSimpleRing_posnerQuotient`, `isField_center_posnerQuotient`, `centerPosnerQuotientRingEquivFractionRing`, `centerPosnerQuotientRingEquivFractionRing_apply_oreDiv`, `centerPosnerQuotientRingEquivFractionRing_symm_algebraMap`, `satisfiesPoly_posnerQuotient_of_multilinear`, `minPIDegree_posnerQuotient`, `piDegree_posnerQuotient`, `piDegree_eq_deg`, `posner_theorem`, `isPI_int_iff_isPI_field`, `minPIDegree_baseChange`, `piDegree_baseChange`, `finrank_le_piDegree_of_isPrimeRing_of_finiteType`, `finrank_le_piDegree_mulOpposite_of_isPrimeRing_of_finiteType`, `exists_isSimpleModule_finrank_eq_piDegree`, `exists_isSimpleRightModule_finrank_eq_piDegree`

**Sources**: [Posner 1960](https://doi.org/10.1090/s0002-9939-1960-0111765-5), *Prime Rings Satisfying a Polynomial Identity*; [Rowen 1973](https://doi.org/10.1090/s0002-9904-1973-13162-3), *Some results on the center of a ring with polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Non-Unital Multilinearization and Regev's Exponential Codimension Theorem

`PaperLib.Algebra.PolynomialIdentity.Regev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Regev.lean) · 8 public theorems · 14 definitions · 1,350 lines

This module proves the non-unital Kaplansky multilinearization theorem and Regev's exponential codimension bound for non-unital and unital `PI`-algebras over arbitrary fields:

1. **Non-unital Kaplansky multilinearization**: via zero-substitution projections and difference linearizations `partialLinearizeNU`, every non-unital `PI`-algebra `A` over a field `F` satisfies a monic homogeneous multilinear polynomial of positive degree (`NonUnitalAlgebra.exists_monic_multilinear_satisfiesPoly_of_isPI`).
2. **Latyshev's decreasing-subsequence rewriting and Erdős--Szekeres coloring**: every permutation containing a decreasing subsequence of length `d` is reduced modulo the ordinary $T$-ideal to a linear combination of lexicographically smaller permutations, while permutations avoiding decreasing subsequences of length `d` are injectively colored into `(Fin n → Fin (d - 1)) × (Fin n → Fin (d - 1))`, giving at most `((d - 1) ^ 2) ^ n` generators.
3. **Regev's exponential codimension theorem and witnesses**: `NonUnitalAlgebra.codim_le_pow_of_satisfiesPoly_multilinear`, `NonUnitalAlgebra.exists_nat_codim_le_pow_of_isPI`, `NonUnitalAlgebra.exists_codim_le_pow_of_isPI`, the unital bridge `Algebra.exists_codim_le_pow_of_isPI`, and separating `[Nontrivial]` witnesses on `Matrix (Fin 2) (Fin 2) ℚ` and `NonUnitalFreeAlgebra ℚ ℕ`.

**Main declarations**

- `NonUnitalAlgebra.exists_monic_multilinear_satisfiesPoly_of_isPI`: non-unital Kaplansky multilinearization over an arbitrary field `F`.
- `NonUnitalAlgebra.codim_le_pow_of_satisfiesPoly_multilinear`: explicit exponential codimension bound `codim F A n ≤ ((d - 1) ^ 2) ^ n` from a monic degree-`d` multilinear identity.
- `NonUnitalAlgebra.exists_nat_codim_le_pow_of_isPI`, `NonUnitalAlgebra.exists_codim_le_pow_of_isPI`: Regev's exponential codimension theorem over `ℕ` and `ℝ`.
- `Algebra.exists_codim_le_pow_of_isPI`: unital `PI`-algebra corollary via `NonUnitalAlgebra.isPI_of_algebra_isPI`.
- `NonUnitalAlgebra.codim_matrix_fin_two_rat_le`, `NonUnitalAlgebra.exists_codim_le_pow_matrix_fin_two_rat`, `NonUnitalAlgebra.not_exists_codim_le_pow_nonUnitalFreeAlgebra_rat`: separating `[Nontrivial]` positive and negative witnesses.

**Sources**: [Regev 1972](https://doi.org/10.1007/bf02762615), *Existence of identities in A ⊗ B*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*


### Formanek's Central Polynomial on Central Simple Algebras and Rowen's Theorem

`PaperLib.Algebra.PolynomialIdentity.Rowen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/Rowen.lean) · 8 public theorems · 1 definitions · 750 lines

This module transfers Formanek's central polynomial from matrix algebras to arbitrary finite-dimensional central simple algebras via Wedderburn's finite-field theorem and Zariski density over infinite base fields, and proves Rowen's central ideal intersection theorem for prime polynomial-identity (`PI`) rings without characteristic or base-field restrictions:

1. **Formanek's central polynomial on central simple algebras**: for any finite-dimensional central simple `Z`-algebra `S`, Formanek's degree-`n` polynomial vanishes identically when `TauCeti.Algebra.deg Z S < n` (`IsSimpleRing.formanekEval_eq_zero_of_lt`), takes values in `Subring.center S` when `TauCeti.Algebra.deg Z S = n` (`IsSimpleRing.formanekEval_mem_center`), and takes at least one nonzero value on `S` (`IsSimpleRing.exists_formanekEval_ne_zero`).
2. **Regularity of nonzero central elements in prime rings**: every nonzero central element of a prime ring is a two-sided non-zero-divisor (`IsPrimeRing.mem_nonZeroDivisors_of_mem_center_of_ne_zero`), making `Subring.center A` an integral domain (`IsPrimeRing.instIsDomainCenter`).
3. **Rowen's central ideal intersection theorem**: in every prime `PI`-ring `A` (both over an arbitrary field `K` and unconditionally over `ℤ`), every nonzero two-sided ideal `I ≠ ⊥` contains a nonzero central element `z ∈ Subring.center A` (`IsPrimeRing.exists_mem_center_ne_zero_mem_of_isPI_field`, `IsPrimeRing.exists_mem_center_ne_zero_mem_of_isPI`, `IsPrimeRing.inf_center_ne_bot_of_isPI`, `IsPrimeRing.inf_center_ne_bot_of_isPI_field`).

**Main declarations**

- `IsSimpleRing.formanekEval_eq_zero_of_lt`, `IsSimpleRing.formanekEval_mem_center`, `IsSimpleRing.exists_formanekEval_ne_zero`.
- `IsPrimeRing.mem_nonZeroDivisors_of_mem_center_of_ne_zero`, `IsPrimeRing.instIsDomainCenter`.
- `IsPrimeRing.exists_mem_center_ne_zero_mem_of_isPI_field`, `IsPrimeRing.exists_mem_center_ne_zero_mem_of_isPI`, `IsPrimeRing.inf_center_ne_bot_of_isPI`, `IsPrimeRing.inf_center_ne_bot_of_isPI_field`.

**Sources**: [Rowen 1973](https://doi.org/10.1090/s0002-9904-1973-13162-3), *Some results on the center of a ring with polynomial identity*; [Formanek 1972](https://doi.org/10.1016/0021-8693(72)90050-6), *Central polynomials for matrix rings*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*


### Amitsur's Polynomial Radical Theorem and Rowen's Center Theorem for PI-Rings

`PaperLib.Algebra.PolynomialIdentity.RowenCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/RowenCenter.lean) · 6 public theorems · 0 definitions · 1,434 lines

We establish two foundational theorems in the structure theory of noncommutative rings and polynomial identity (PI) rings, both completely unconditional under standard Lean axioms:

1. **Quotient by Kőthe's upper nilradical and Amitsur's polynomial radical theorem**:
- `Ring.upperNilradical_quotient_eq_bot`: the quotient `R ⧸ Ring.upperNilradical R` has trivial upper nilradical.
- `Ring.jacobson_polynomial_eq_bot_of_upperNilradical_eq_bot`: Amitsur's theorem (1956) that if a ring `R` has no nonzero two-sided nil ideals (`Ring.upperNilradical R = ⊥`), then the polynomial ring `R[X]` is Jacobson semisimple (`Ring.jacobson R[X] = ⊥`).
2. **Rowen's Center Theorem**:
- `Algebra.IsPI.exists_mem_center_ne_zero_of_upperNilradical_eq_bot` (and its `TwoSidedIdeal` variant `Algebra.IsPI.exists_mem_center_ne_zero_of_upperNilradical_eq_bot'`): Rowen's theorem (1973; Rowen 1980, Theorem 1.6.14) that in any ring `R` satisfying a proper integer polynomial identity (`Algebra.IsPI ℤ R`) with `Ring.upperNilradical R = ⊥`, every nonzero two-sided ideal `I` of `R` contains a nonzero central element (`∃ c ∈ I, c ∈ Subring.center R ∧ c ≠ 0`).
3. **Concrete `[Nontrivial]` witnesses**:
- `Matrix.exists_mem_center_ne_zero_fin_two_rat`: noncommutative PI witness on `Matrix (Fin 2) (Fin 2) ℚ`.
- `Int.exists_mem_center_ne_zero`: commutative PI witness on `ℤ`.

**Main declarations**

- `Ring.upperNilradical_quotient_eq_bot`: `Ring.upperNilradical (R ⧸ Ring.upperNilradical R) = ⊥`.
- `Ring.jacobson_polynomial_eq_bot_of_upperNilradical_eq_bot`: Amitsur's theorem `Ring.upperNilradical R = ⊥ → Ring.jacobson R[X] = ⊥`.
- `Algebra.IsPI.exists_mem_center_ne_zero_of_upperNilradical_eq_bot`: Rowen's center theorem for two-sided `Ideal R`.
- `Algebra.IsPI.exists_mem_center_ne_zero_of_upperNilradical_eq_bot'`: Rowen's center theorem for `TwoSidedIdeal R`.
- `Matrix.exists_mem_center_ne_zero_fin_two_rat`, `Int.exists_mem_center_ne_zero`: concrete `[Nontrivial]` witnesses.

**Sources**: [Amitsur 1956](https://doi.org/10.4153/cjm-1956-040-9), *Radicals of Polynomial Rings*; [Rowen 1973](https://doi.org/10.1090/s0002-9904-1973-13162-3), *Some results on the center of a ring with polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*


### Standard Alternating Identities, Grassmann Algebras, and Staircase Lower Bounds

`PaperLib.Algebra.PolynomialIdentity.StandardIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/StandardIdentity.lean) · 45 public theorems · 6 definitions · 906 lines

This module develops the multilinear and alternating calculus of the standard polynomial identity $S_d(x_0, \dots, x_{d-1}) = \sum_{\sigma \in \mathfrak{S}_d} \mathrm{sgn}(\sigma)\, x_{\sigma(0)} \cdots x_{\sigma(d-1)}$ over associative rings and algebras, together with three foundational applications in polynomial-identity (PI) ring theory:

1. **Standard identities and Laplace calculus**: `Algebra.standardIdentity`, bundled multilinear maps `Algebra.standardMultilinearMap`, and universal polynomials `FreeAlgebra.standardPoly`; homomorphism pushforward, permutation skew-symmetry, characteristic-free alternation, pigeonhole rank vanishing, even-degree central vanishing, first-factor Laplace expansion, upward degree monotonicity, and opposite-ring parity.
2. **Krakowski--Regev Grassmann identities**: in `ExteriorAlgebra R M` over any commutative ring `R`, degree-two generator products and all additive commutators `⁅x, y⁆` are central, yielding the triple-commutator identity `⁅⁅x, y⁆, z⁆ = 0`, whereas `ExteriorAlgebra R (ℕ →₀ R)` over any nontrivial characteristic-zero commutative ring satisfies no standard identity `S_d = 0`.
3. **Staircase lower bounds and `2 × 2` matrix identities**: the matrix-unit staircase `Matrix.staircaseSeq` (`1 ≤ d < 2 * n`) isolates the identity permutation in `Matrix (Fin n) (Fin n) R`, ruling out nonzero multilinear identities of degree `< 2 * n`. In size `2 × 2`, Cayley--Hamilton and trace cyclicity yield Hall's identity `⁅⁅X, Y⁆ ^ 2, Z⁆ = 0` alongside `S_4 = 0`.

**Main declarations**

- `Algebra.standardIdentity`, `Algebra.standardMultilinearMap`, `FreeAlgebra.standardPoly`: ring-level, bundled multilinear, and universal free-algebra standard alternating polynomials.
- `Algebra.standardIdentity_comp_perm`, `Algebra.standardIdentity_eq_zero_of_eq`, `Algebra.standardIdentity_eq_zero_of_mem_span_finset_card_lt`, `Algebra.standardIdentity_eq_zero_of_finrank_lt`, `Algebra.standardIdentity_even_of_commute`: skew-symmetry, characteristic-free alternation, finite-rank vanishing, and even central vanishing.
- `Algebra.standardIdentity_succ`, `Algebra.standardIdentity_eq_zero_of_le`, `Algebra.unop_standardIdentity_op`: Laplace expansion, upward monotonicity, and `Aᵐᵒᵖ` parity.
- `ExteriorAlgebra.ι_mul_ι_mem_center`, `ExteriorAlgebra.mem_center_sup_span_center_mul_ι`, `ExteriorAlgebra.lie_mem_center`, `ExteriorAlgebra.lie_lie_eq_zero`, `ExteriorAlgebra.standardIdentity_ι_single`, `ExteriorAlgebra.exists_standardIdentity_ne_zero`: Krakowski--Regev Grassmann commutator centrality and failure of `S_d = 0` in characteristic zero.
- `Matrix.staircaseSeq`, `Matrix.prod_ofFn_staircaseSeq`, `Matrix.multilinear_eq_zero_imp_coeff_eq_zero`, `Matrix.standardIdentity_staircaseSeq`, `Matrix.exists_standardIdentity_ne_zero_of_lt_two_mul`: `< 2 * n` staircase lower bounds.
- `Matrix.sq_lie_eq_neg_det_smul_one_fin_two`, `Matrix.lie_sq_lie_fin_two`, `Matrix.exists_sq_lie_ne_zero_fin_two_int`, `Matrix.standardIdentity_four_fin_two`: `2 × 2` Hall and degree-four standard identities.

**Sources**: [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Krakowski & Regev 1973](https://doi.org/10.1090/s0002-9947-1973-0325658-5), *The polynomial identities of the Grassmann algebra*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Upper Triangular Matrix Algebras: Filtration, Basis, Embeddings, and Commutator Powers

`PaperLib.Algebra.PolynomialIdentity.UpperTriangular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/UpperTriangular/Basic.lean) · 39 public theorems · 8 definitions · 873 lines

This module develops the structural foundations for polynomial identities of the algebra $T_m(R) = \mathrm{Matrix.blockTriangularSubalgebra}\;R\;R\;(\mathrm{id} : \mathrm{Fin}\;m \to \mathrm{Fin}\;m)$ of $m \times m$ upper triangular matrices over a commutative ring $R$:

1. **Filtration ideals (`Matrix.upperTriangularFilter`)**: the descending chain of two-sided ideals of $T_m(R)$ consisting of matrices vanishing on `(i, j)` whenever `j ≤ i + t`, multiplicative shift `filter t₁ * filter t₂ ⊆ filter (t₁ + t₂ + 1)`, commutator containment in `filter 0`, and nilpotency `filter (m - 1) = ⊥`.
2. **Matrix-unit basis and rank (`Matrix.upperTriangularBasis`, `Matrix.finrank_blockTriangularSubalgebra_id`)**: explicit `R`-basis indexed by `{ p : Fin m × Fin m // p.1 ≤ p.2 }`, yielding `finrank R (T_m R) = Fintype.card { p // p.1 ≤ p.2 }`.
3. **Chain embeddings (`Matrix.upperTriangularCastSuccNonUnital`, `Matrix.upperTriangularCastLENonUnital`, `Matrix.upperTriangularSuccHom`)**: injective zero-padded non-unital embeddings $T_k(R) \hookrightarrow T_m(R)$ (`k ≤ m`) preserving identities with `FreeAlgebra.wordCoeff p 1 = 0`, and injective unital diagonal-repeating embeddings $T_{m+1}(R) \hookrightarrow T_{m+2}(R)$ yielding `Algebra.tIdeal R X (T_{m+2} R) ≤ Algebra.tIdeal R X (T_{m+1} R)`.
4. **Commutator ideal powers (`FreeAlgebra.commutatorTwoSidedIdeal`, `FreeAlgebra.commutatorTwoSidedIdealPow`, `FreeAlgebra.commutatorTwoSidedIdealPow_le_tIdeal`, `FreeAlgebra.commutatorTwoSidedIdealPow_nat_eq_tIdealSpan`)**: characteristic-free containment `C^m ≤ Id_R(T_m(R))` and single-generator $T$-ideal presentation on `ℕ` via `((List.range m).map ...).prod`.

**Main declarations**

- `Matrix.upperTriangularFilter`, `Matrix.mem_upperTriangularFilter_iff`, `Matrix.upperTriangularFilter_antitone`, `Matrix.mul_mem_upperTriangularFilter`, `Matrix.sub_mul_mem_upperTriangularFilter_zero`, `Matrix.upperTriangularFilter_eq_bot`.
- `Matrix.upperTriangularBasis`, `Matrix.finrank_blockTriangularSubalgebra_id`.
- `Matrix.upperTriangularCastLENonUnital`, `Matrix.upperTriangularCastSuccNonUnital`, `Matrix.satisfiesPoly_upperTriangular_of_le`, `Matrix.upperTriangularSuccHom`, `Algebra.tIdeal_upperTriangular_succ_succ_le`.
- `FreeAlgebra.commutatorTwoSidedIdeal`, `FreeAlgebra.commutatorTwoSidedIdealPow`, `FreeAlgebra.commutatorTwoSidedIdealPow_le_tIdeal`, `FreeAlgebra.commutatorTwoSidedIdealPow_nat_eq_tIdealSpan`.

**Sources**: [Mal'tsev 1971](https://doi.org/10.1007/bf02219811), *Basis for identities of the algebra of upper triangular matrices*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Di Vincenzo, Koshlukov & La Scala 2006](https://doi.org/10.1016/j.aam.2005.07.004), *Involutions for upper triangular matrix algebras*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Open Conjectures on Images of Polynomials on Matrix Algebras

`PaperLib.Algebra.PolynomialIdentity.UpperTriangular.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/UpperTriangular/Conjectures.lean) · 7 public theorems · 3 definitions · 259 lines

This module defines canonical `Prop` formulations of three conjectures on the evaluation images of noncommutative polynomials on matrix and upper triangular matrix algebras:

1. **L'vov–Kaplansky Conjecture (`Algebra.LvovKaplanskyConjecture`)**: for every field `k`, `m ≥ 1`, `n : ℕ`, and multilinear noncommutative polynomial `p` in `m` variables, the image of `p` on `Matrix (Fin n) (Fin n) k` is `{0}`, the scalar matrices `{a • 1}`, the traceless matrices `{M | M.trace = 0}`, or all of `Matrix (Fin n) (Fin n) k`.
2. **Fagundes–de Mello Conjecture (`Algebra.FagundesDeMelloConjecture`)**: for every field `K`, `m : ℕ`, `d ≥ 1`, and multilinear noncommutative polynomial `p` in `d` variables, the image of `p` on the upper-triangular matrix algebra `T_m(K)` is a `K`-linear subspace of `T_m(K)`.
3. **Upper-Triangular Waring-Two Conjecture (`Algebra.UpperTriangularWaringTwoConjecture`)**: for every algebraically closed field `K`, `1 < t` and `t + 1 < m`, and every polynomial `p` of upper-triangular order `t`, every matrix in `T_m(K)^{(t-1)}` is the sum of two elements in `p(T_m(K))`.

**Main declarations**

- `Algebra.LvovKaplanskyConjecture`
- `Algebra.lvovKaplanskyConjecture_def`
- `Algebra.lvovKaplanskyConjecture_iff`
- `Algebra.lvovKaplanskyConjecture_fin_one`
- `Algebra.FagundesDeMelloConjecture`
- `Algebra.fagundesDeMelloConjecture_def`
- `Algebra.fagundesDeMelloConjecture_iff`
- `Algebra.UpperTriangularWaringTwoConjecture`
- `Algebra.upperTriangularWaringTwoConjecture_def`
- `Algebra.upperTriangularWaringTwoConjecture_iff`

**Sources**: [Kanel-Belov, Malev & Rowen 2012](https://doi.org/10.1090/s0002-9939-2011-10963-8), *The images of non-commutative polynomials evaluated on 2 × 2 matrices*; [Brešar 2020](https://doi.org/10.1016/j.aim.2020.107346), *Commutators and images of noncommutative polynomials*; [Fagundes & de Mello 2019](https://doi.org/10.7153/oam-2019-13-18), *Images of multilinear polynomials of degree up to four on upper triangular matrices*; [Gargate & de Mello 2022](https://doi.org/10.1007/s11856-022-2350-2), *Images of multilinear polynomials on n × n upper triangular matrices over infinite fields*; [Panja & Prasad 2023](https://doi.org/10.1016/j.jalgebra.2023.04.027), *The image of polynomials and Waring type problems on upper triangular matrix algebras*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Drensky's Theorem for Upper Triangular Matrix Algebras

`PaperLib.Algebra.PolynomialIdentity.UpperTriangular.Drensky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/UpperTriangular/Drensky.lean) · 5 public theorems · 13 definitions · 1,480 lines

This module completes the proof of Drensky's theorem characterizing the verbal $T$-ideal of the upper triangular matrix algebra $T_m(K) = \mathrm{Matrix.blockTriangularSubalgebra}\;K\;K\;(\mathrm{id} : \mathrm{Fin}\;m \to \mathrm{Fin}\;m)$ over an infinite field $K$:

- `Algebra.tIdeal_upperTriangular_eq_commutatorPow`: for any infinite field `K`, alphabet `X`, and matrix size `m`, `Algebra.tIdeal K X (T_m K) = FreeAlgebra.commutatorTwoSidedIdealPow K X m`.
- `Algebra.tIdeal_upperTriangular_nat_eq_tIdealSpan`: in `FreeAlgebra K ℕ`, `Algebra.tIdeal K ℕ (T_m K)` is generated as a $T$-ideal by the single multilinear product of `m` disjoint two-variable commutators.
- Explicit positive and negative witnesses: non-commutativity of `T_2(ℚ)`, vanishing of `[x_0, x_1][x_2, x_3]` on `T_2(R)` over every commutative ring `R`, and sharpness of `[Infinite K]` via `x_0^2 - x_0` on `T_1(ZMod 2)`.

**Main declarations**

- `Algebra.tIdeal_upperTriangular_eq_commutatorPow`
- `Algebra.tIdeal_upperTriangular_nat_eq_tIdealSpan`
- `Matrix.not_satisfiesPoly_commutator_upperTriangular_fin_two`
- `Matrix.satisfiesPoly_commutator_sq_upperTriangular_fin_two`
- `Matrix.exists_mem_tIdeal_upperTriangular_fin_one_zmod_two_notMem_commutator`

**Sources**: [Mal'tsev 1971](https://doi.org/10.1007/bf02219811), *Basis for identities of the algebra of upper triangular matrices*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Di Vincenzo, Koshlukov & La Scala 2006](https://doi.org/10.1016/j.aam.2005.07.004), *Involutions for upper triangular matrix algebras*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Degree-2 Koszul Exactness for Polynomials over Additive Abelian Groups

`PaperLib.Algebra.PolynomialIdentity.UpperTriangular.Koszul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/UpperTriangular/Koszul.lean) · 4 public theorems · 4 definitions · 286 lines

This module proves degree-`2` Koszul exactness for finitely supported polynomials `(Fin n →₀ ℕ) →₀ W` over an arbitrary additive abelian group `W`: if an alternating matrix `A : Fin n → Fin n → ((Fin n →₀ ℕ) →₀ W)` satisfies `∑ i : Fin n, Finsupp.shiftAdd i (A i q) = 0` for all `q : Fin n`, then there exists an alternating `3`-tensor `B : Fin n → Fin n → Fin n → ((Fin n →₀ ℕ) →₀ W)` with `A i j = ∑ k : Fin n, Finsupp.shiftAdd k (B i j k)`.

**Main declarations**

- `Finsupp.shiftAdd`: shift-by-indeterminate additive endomorphism on `(Fin n →₀ ℕ) →₀ W`.
- `Finsupp.koszul_exact_deg_two`: characteristic-free degree-`2` Koszul exactness over `Fin n` for any `AddCommGroup W`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*


### Cyclic Equivalence, Scalar-Valued Polynomials, and Matrix Waring Obstructions

`PaperLib.Algebra.PolynomialIdentity.WaringMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/PolynomialIdentity/WaringMatrix.lean) · 41 public theorems · 4 definitions · 793 lines

This module develops cyclic equivalence (`FreeAlgebra.commutatorSpan`, `FreeAlgebra.IsCyclicallyEquivalent`) and scalar-valued polynomials on matrix algebras (`Matrix.IsScalarValuedPoly`), proves scalar-extension descent for non-scalar and non-PI-cyclically-equivalent polynomials, and establishes elementary matrix Waring decompositions and hypothesis-sharpness counterexamples under standard Lean axioms:

1. **Cyclic equivalence and scalar-valued polynomials**:
- `FreeAlgebra.commutatorSpan`, `FreeAlgebra.mem_commutatorSpan_iff`, and equivalence with `TauCeti.commutatorSubmodule`.
- `FreeAlgebra.IsCyclicallyEquivalent` (with `.refl`, `.symm`, `.trans`, and congruence under `AlgHom` and `FreeAlgebra.rename`), and trace invariance `Matrix.trace_lift_eq_of_isCyclicallyEquivalent`.
- `Matrix.IsScalarValuedPoly` (`_def`, `_iff`), universal scalar-valuedness in sizes `0` and `1`, and scalar-extension preservation (`Matrix.not_isScalarValuedPoly_mapRingHom_algebraMap` and `Matrix.not_isCyclicallyEquivalent_pi_mapRingHom_algebraMap`).
2. **Elementary matrix Waring cases and sharpness counterexamples**:
- `Matrix.exists_linear_comb_one_iota` and `Matrix.exists_linear_comb_five_iota`: linear-generator polynomial `FreeAlgebra.ι K j` (every matrix is a `1`-term, hence `5`-term, combination), with hypothesis verification for `2 ≤ n`.
- `Matrix.exists_linear_comb_four_sq_fin_two` and `Matrix.exists_linear_comb_five_sq_fin_two`: every `2 × 2` matrix over a commutative ring is a linear combination of `4` (hence `5`) squares, with hypothesis verification over characteristic-zero fields.
- Sharpness of `¬ Matrix.IsScalarValuedPoly`: over `ℂ` (`n = 2`), `FreeAlgebra.commutatorPoly ℂ ^ 2` is not cyclically equivalent to any PI of `M₂(ℂ)` (via trace `-8 ≠ 0`), yet is scalar-valued on `M₂(ℂ)` and cannot span `Matrix.single 0 1 1`.
- Sharpness of non-cyclic-equivalence to a PI: over `ℂ` (`n = 2`), `FreeAlgebra.commutatorPoly ℂ` is not scalar-valued on `M₂(ℂ)`, yet is cyclically equivalent to `0` and cannot span `1 : Matrix (Fin 2) (Fin 2) ℂ`.

**Main declarations**

- `FreeAlgebra.commutatorSpan`, `FreeAlgebra.commutatorSpan_def`, `FreeAlgebra.mem_commutatorSpan_iff`, `FreeAlgebra.commutatorSpan_eq_commutatorSubmodule`.
- `FreeAlgebra.IsCyclicallyEquivalent`, `FreeAlgebra.isCyclicallyEquivalent_def`, `FreeAlgebra.isCyclicallyEquivalent_iff`, `FreeAlgebra.IsCyclicallyEquivalent.refl`, `FreeAlgebra.IsCyclicallyEquivalent.symm`, `FreeAlgebra.IsCyclicallyEquivalent.trans`.
- `Matrix.trace_lift_eq_of_isCyclicallyEquivalent`, `Matrix.IsScalarValuedPoly`, `Matrix.isScalarValuedPoly_def`, `Matrix.isScalarValuedPoly_iff`, `Matrix.not_isScalarValuedPoly_mapRingHom_algebraMap`, `Matrix.not_isCyclicallyEquivalent_pi_mapRingHom_algebraMap`.
- `Matrix.exists_linear_comb_one_iota`, `Matrix.exists_linear_comb_five_iota`, `Matrix.exists_linear_comb_four_sq_fin_two`, `Matrix.exists_linear_comb_five_sq_fin_two`, `Matrix.isScalarValuedPoly_commutatorPoly_sq_fin_two`, `Matrix.not_isCyclicallyEquivalent_pi_commutatorPoly_sq_fin_two_complex`, `Matrix.not_exists_linear_comb_commutatorPoly_sq_fin_two_complex`, `Matrix.not_isScalarValuedPoly_commutatorPoly_fin_two`, `Matrix.isCyclicallyEquivalent_commutatorPoly_zero`, `Matrix.not_exists_linear_comb_commutatorPoly_fin_two_complex`.

**Sources**: [Brešar 2020](https://doi.org/10.1016/j.aim.2020.107346), *Commutators and images of noncommutative polynomials*; [Kanel-Belov, Malev & Rowen 2012](https://doi.org/10.1090/s0002-9939-2011-10963-8), *The images of non-commutative polynomials evaluated on 2 × 2 matrices*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*


