# Simple Ring

Area `PaperLib.RingTheory.SimpleRing` of DeepMind's PaperLib: 19 modules, 629 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Azumaya` | 48 | Azumaya Algebras over Commutative Rings: Ideal Correspondence and Fiber Simplicity |
| `Centroid` | 79 | Product Ideals, Non-Unital Simple Ring Dichotomy, and Schur's Centroid Theorem |
| `Corner` | 46 | Idempotent Corners, Birkhoff–Morita Invariance, and Directed Colimits of Simple Rings |
| `ElementaryGeneration` | 3 | Elementary-Diagonal Generation of General Linear Groups over Purely Infinite Simple Rings |
| `GlimmClassification` | 5 | Glimm's Classification of Countable-Rank Locally Matrix Algebras |
| `Herstein` | 69 | Herstein's Lie and Jordan Structure Theorems for Simple Associative Rings |
| `JordanPrime` | 69 | Fixed-Product Preservers, Annihilator Rigidity, and Jordan–Prime Structure Theorems |
| `JordanPrimeExt` | 16 | Herstein's Theorem on Jordan Homomorphisms onto Prime Rings |
| `LocallyMatrix` | 21 | Locally Matrix Algebras, Steinitz Numbers, and Centralizer Factorizations |
| `LocallyMatrix/Basic` | 42 | Unital Locally Matrix Algebras, Matrix Order Spectra, and Unique Normalized Traces |
| `LocallyMatrix/InfiniteTensor` | 64 | Directed Infinite Tensor Products of Algebras and Locally Matrix Stage Structure |
| `LocallyMatrix/SparseDerivation` | 36 | Sparse Set Systems and Bezushchak's Derivation Theorem for Infinite Tensor Products |
| `LocallyMatrixInvariants` | 20 | Normalized Rank and Normalized Determinant on Locally Matrix Algebras |
| `NonUnitalHerstein` | 29 | Non-Unital Herstein Lie Structure and Double-Commutator Generation |
| `NonunitalLocallyMatrix` | 22 | Non-Unital Locally Matrix Algebras, Countable-Rank Realization, and Corners |
| `Primitive` | 27 | Left and Right Primitive Rings, Artinian Collapse, and Endomorphism Separation |
| `PurelyInfinite` | 18 | Purely Infinite Simple Rings and $\mathrm{GE}$-Rings |
| `PurelyInfiniteK1` | 13 | `GE`-Ring Property and `K₁` of Purely Infinite Simple Rings (Ara–Goodearl–Pardo) |
| `WhiteheadKernel` | 2 | Whitehead Commutator Kernel and Unit Abelianization Isomorphism for Purely Infinite Simple Rings |

### Azumaya Algebras over Commutative Rings: Ideal Correspondence and Fiber Simplicity

`PaperLib.RingTheory.SimpleRing.Azumaya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/Azumaya.lean) · 48 public theorems · 7 definitions · 764 lines

This module develops the ideal-theoretic and fiberwise structure of Azumaya algebras (`IsAzumaya`) over arbitrary commutative rings without assuming projectivity is free (`Module.Free`):

1. **Scalar extension and contraction of ideals**: for any commutative ring `R` and associative unital `R`-algebra `A`, `Ideal.twoSidedMap A` sends `I : Ideal R` to the two-sided ideal `TwoSidedIdeal.span (algebraMap R A '' I)` (whose underlying set coincides with the `R`-submodule `I • ⊤` and whose underlying left ideal is `I.map (algebraMap R A)`), and `TwoSidedIdeal.scalarComap R` sends `J : TwoSidedIdeal A` to `J.asIdeal.comap (algebraMap R A)`, forming a monotone Galois connection `Ideal.gc_twoSidedMap_scalarComap`.
2. **`R`-linear retraction and center ring isomorphism**: building on `Module.traceIdeal`, `Module.Projective.traceIdeal_eq_top`, `IsAzumaya.isCentral` (`PaperLib.Algebra.BrauerGroup.Azumaya`), and `IsAzumaya.linearForm` (`PaperLib.RingTheory.RegularLocalRing.AzumayaGlobalDimension`), `algebraMap R A` admits an explicit `R`-linear retraction `IsAzumaya.retractionOfDualSum` / `IsAzumaya.linearForm R A`, every central element `c` satisfies `c = algebraMap R A (IsAzumaya.linearForm R A c)` without `[Module.Free R A]`, and `IsAzumaya.centerRingEquiv R A : R ≃+* Subring.center A` identifies `R` with the center of `A`.
3. **Endomorphism stability and Auslander–Goldman ideal correspondence**: every `R`-linear endomorphism `f : Module.End R A` leaves every two-sided ideal `J : TwoSidedIdeal A` invariant, making `Ideal.twoSidedMap A` and `TwoSidedIdeal.scalarComap R` mutually inverse order isomorphisms (`IsAzumaya.idealOrderIso R A : Ideal R ≃o TwoSidedIdeal A`) that preserve ideal products (hence `J₁ * J₂ = J₂ * J₁` in `TwoSidedIdeal A`), maximal ideals, and prime ideals.
4. **Simplicity criterion, quotient base change, maximal fibers, and concrete witnesses**: an Azumaya `R`-algebra `A` is simple iff `R` is a field; `(R ⧸ I) ⊗[R] A` is canonically `(R ⧸ I)`-algebra isomorphic to `A ⧸ I.twoSidedMap A` (`IsAzumaya.quotientBaseChangeAlgEquiv`), endowing `A ⧸ I.twoSidedMap A` with an Azumaya `(R ⧸ I)`-algebra structure; maximal fibers are central simple `(R ⧸ m)`-algebras; and concrete `[Nontrivial]` witnesses are proved on `Matrix (Fin 2) (Fin 2) ℤ`, `Matrix (Fin 2) (Fin 2) ℚ`, `DualNumber ℚ`, and `ℚ[X] ⧸ Ideal.span {Polynomial.X ^ 2}`.

**Main declarations**

- `Ideal.twoSidedMap`, `TwoSidedIdeal.scalarComap`, `Ideal.gc_twoSidedMap_scalarComap`, `Ideal.twoSidedMap_mul`: scalar extension and contraction between `Ideal R` and `TwoSidedIdeal A`, Galois connection, submodule characterization, and multiplicativity.
- `IsAzumaya.linearForm_algebraMap`, `IsAzumaya.linearForm_comp_algebraLinearMap`, `IsAzumaya.retractionOfDualSum`, `IsAzumaya.eq_algebraMap_linearForm_of_mem_center`, `IsAzumaya.eq_algebraMap_linearForm_of_mem_subring_center`, `IsAzumaya.centerRingEquiv`: `R`-linear retractions of `algebraMap R A` and canonical ring isomorphism `R ≃+* Subring.center A` without assuming `A` is free over `R`.
- `IsAzumaya.end_apply_mem_twoSidedIdeal`, `IsAzumaya.scalarComap_twoSidedMap`, `IsAzumaya.twoSidedMap_scalarComap`, `IsAzumaya.idealOrderIso`, `IsAzumaya.twoSidedIdeal_mul_comm`, `IsAzumaya.isMaximal_twoSidedMap_iff`, `IsAzumaya.isMaximal_scalarComap_iff`, `IsAzumaya.isPrime_twoSidedMap_iff`, `IsAzumaya.isPrime_scalarComap_iff`: Auslander–Goldman lattice isomorphism and preservation of products, maximal ideals, and prime ideals.
- `IsAzumaya.isSimpleRing_iff_isField`, `IsAzumaya.isSimpleRing_of_field`, `Ideal.quotientBaseChangeToQuotient`, `Ideal.quotientToQuotientBaseChange`, `IsAzumaya.quotientBaseChangeAlgEquiv`, `IsAzumaya.quotientTwoSidedMap`, `IsAzumaya.instIsSimpleRingBaseChangeMaximal`, `IsAzumaya.instIsSimpleRingQuotientMaximal`: simplicity characterization, quotient base-change isomorphism, and central simple maximal fibers.
- `IsAzumaya.matrix_fin_two_int_witness`, `IsAzumaya.matrix_fin_two_rat_witness`, `DualNumber.not_isAzumaya_rat`, `IsAzumaya.dualNumber_rat_non_azumaya_witness`, `IsAzumaya.rat_quotient_X_sq_non_azumaya_witness`: concrete `[Nontrivial]` witnesses.

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; Jacobson 1989, *Basic algebra. II*


### Product Ideals, Non-Unital Simple Ring Dichotomy, and Schur's Centroid Theorem

`PaperLib.RingTheory.SimpleRing.Centroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/Centroid.lean) · 79 public theorems · 11 definitions · 1,033 lines

This module develops the product-ideal dichotomy for (possibly non-unital, possibly non-associative) simple rings, classifies zero-multiplication simple rings as prime-order cyclic abelian groups equipped with identically zero multiplication, establishes vanishing total annihilators, principal double-multiplication generation, and zero-ideal primality for idempotent associative simple rings, and proves Schur's theorem that the centroid `CentroidHom R` of *any* simple ring `R` is a field.

**Main declarations**

- `TwoSidedIdeal.productIdeal`: the two-sided product ideal `R²` generated as an additive subgroup by all pairwise products `{z : R | ∃ x y : R, x * y = z}`, with `productIdeal_eq_top_mul_top`, `productIdeal_eq_bot_iff`, and `productIdeal_ne_bot_iff`.
- `CentroidHom.ker`, `CentroidHom.range`: kernel and image of a centroid homomorphism bundled as two-sided ideals of `R`, with `ker_eq_bot_iff` and `range_eq_top_iff`.
- `IsSimpleRing.productIdeal_eq_bot_or_eq_top`, `IsSimpleRing.forall_mul_eq_zero_or_productIdeal_eq_top`, `IsSimpleRing.productIdeal_eq_top_iff_exists_mul_ne_zero`: fundamental product dichotomy for possibly non-unital, possibly non-associative simple rings.
- `TwoSidedIdeal.addSubgroupOrderIsoOfMulEqZero`, `isSimpleAddGroup_iff_exists_prime_addEquiv_zmod`, `TwoSidedIdeal.isSimpleRing_iff_isSimpleAddGroup_of_mul_eq_zero`, `TwoSidedIdeal.isSimpleRing_iff_exists_prime_addEquiv_zmod_of_mul_eq_zero`: lattice isomorphism `AddSubgroup R ≃o TwoSidedIdeal R` and prime-cyclic classification of zero-multiplication simple rings.
- `IsSimpleRing.eq_zero_of_forall_mul_right_eq_zero`, `IsSimpleRing.eq_zero_of_forall_mul_left_eq_zero`, `IsSimpleRing.closure_mul_mul_eq_top_iff_ne_zero`, `IsSimpleRing.isPrime_bot_of_exists_mul_ne_zero`, `IsSimpleRing.isPrimeRing_of_exists_mul_ne_zero`, `IsSimpleRing.eq_zero_or_eq_zero_of_forall_mul_mul_eq_zero`: vanishing left/right total annihilators, double-sided additive generation `⟨R a R⟩₊ = R`, and primality of `⊥` in idempotent associative simple rings (together with `productIdeal R = ⊤` counterparts).
- `ZeroMul`, `ZeroMul.instNonUnitalCommRing`, `ZeroMul.toAddEquiv`, `ZeroMul.instModule`, `ZeroMul.toLinearEquiv`, `ZeroMul.isSimpleRing_zmod_two`, `ZeroMul.not_isPrimeRing_zmod_two`, `IsSimpleRing.productIdeal_rat`, `IsSimpleRing.isPrimeRing_rat`: zero-multiplication ring and module carrier, canonical additive and linear equivalences, and `[Nontrivial]` separating witnesses (`ZeroMul (ZMod 2)` vs `ℚ`).
- `CentroidHom.mul_apply_mul`, `CentroidHom.mul_apply_mul_comm`, `CentroidHom.mul_comm_of_productIdeal_eq_top`, `CentroidHom.commRingOfProductIdealEqTop`, `CentroidHom.subringCenterRingEquiv`: commutativity of `CentroidHom R` on idempotent rings and explicit ring isomorphism `Subring.center R ≃+* CentroidHom R` for unital associative rings.
- `CentroidHom.zero_ne_one`, `CentroidHom.instNontrivial`, `CentroidHom.bijective_of_ne_zero`, `CentroidHom.invOfBijective`, `CentroidHom.mul_comm_of_isSimpleRing`, `CentroidHom.instCommRingOfIsSimpleRing`, `CentroidHom.isField`, `CentroidHom.instFieldOfIsSimpleRing`: Schur's theorem that the centroid of every simple ring is a field.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Idempotent Corners, Birkhoff–Morita Invariance, and Directed Colimits of Simple Rings

`PaperLib.RingTheory.SimpleRing.Corner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/Corner.lean) · 46 public theorems · 12 definitions · 967 lines

This module develops the ideal-theoretic, Morita-theoretic, and directed-colimit theory of simple rings and idempotent corner rings:

- **Corner ideal compression and expansion**: for an idempotent `e` in a unital ring `R`, `IsIdempotentElem.compressTwoSidedIdeal` and `IsIdempotentElem.expandTwoSidedIdeal` form an order isomorphism `IsIdempotentElem.twoSidedIdealCornerOrderIso` when `TwoSidedIdeal.span {e} = ⊤`, giving `IsIdempotentElem.isSimpleRing_corner_iff`.
- **Corners and minimal left ideals in simple rings**: every nonzero idempotent `e ≠ 0` in a simple unital ring `R` is full (`IsIdempotentElem.twoSidedIdeal_span_singleton_eq_top`), making `he.Corner` simple and Morita equivalent to `R`, with `Ideal.span {e}` simple as an `R`-module iff every nonzero element of `he.Corner` is a unit (`IsIdempotentElem.isSimpleModule_span_singleton_iff_forall_isUnit`).
- **Birkhoff–Morita invariance of two-sided ideals and simplicity**: two-sided ideals of `A` correspond anti-isomorphically to Birkhoff classes (`ModuleCat.IsBirkhoffClass`) in `ModuleCat.{max u w} A` (`ModuleCat.twoSidedIdealBirkhoffOrderIso`), yielding an explicit order isomorphism `MoritaEquivalence.twoSidedIdealOrderIso : TwoSidedIdeal A ≃o TwoSidedIdeal B` across any `MoritaEquivalence R₀ A B` and proving `IsMoritaEquivalent.isSimpleRing_iff`.
- **Directed colimits and directed unions of simple rings**: directed colimits of simple possibly non-unital, possibly non-associative rings along injective transition homomorphisms are simple (`DirectLimit.isSimpleRing_of_injective`); unital transition homomorphisms out of simple unital rings are automatically injective (`DirectLimit.transition_injective`), equipping unital directed colimits (`DirectLimit.instIsSimpleRing`) and directed unions of simple unital subrings (`Subring.isSimpleRing_of_directed_iUnion_eq_univ`) with simplicity; and the block-diagonal `2^n × 2^n` rational matrix colimit (`DyadicMatrixDirectLimit`) furnishes an explicit simple unital ring that is not left Artinian (`not_isArtinianRing_dyadicMatrixDirectLimit`), accompanied by positive and negative `[Nontrivial]` witnesses.

**Main declarations**

- `IsIdempotentElem.compressTwoSidedIdeal`, `IsIdempotentElem.expandTwoSidedIdeal`, `IsIdempotentElem.twoSidedIdealCornerOrderIso`, `IsIdempotentElem.isSimpleRing_corner_iff`.
- `IsIdempotentElem.twoSidedIdeal_span_singleton_eq_top`, `IsIdempotentElem.isSimpleRing_corner`, `IsIdempotentElem.isMoritaEquivalent_corner_of_isSimpleRing`, `IsIdempotentElem.isSimpleModule_span_singleton_iff_forall_isUnit`, `IsIdempotentElem.isSimpleModule_span_singleton_iff_nontrivial_and_forall_isUnit`.
- `ModuleCat.IsBirkhoffClass`, `ModuleCat.birkhoffClassOfTwoSidedIdeal`, `ModuleCat.twoSidedIdealOfBirkhoffClass`, `ModuleCat.twoSidedIdealBirkhoffOrderIso`, `ModuleCat.birkhoffEquivalenceOrderIso`, `MoritaEquivalence.twoSidedIdealOrderIso`, `MoritaEquivalence.isSimpleRing_iff`, `IsMoritaEquivalent.isSimpleRing_iff`.
- `DirectLimit.isSimpleRing_of_injective`, `DirectLimit.transition_injective`, `DirectLimit.Ring.of_injective`, `DirectLimit.instIsSimpleRing`, `Subring.isSimpleRing_of_directed_iUnion_eq_univ`.
- `dyadicMatrixHom`, `DyadicMatrixDirectLimit`, `DirectLimit.instIsSimpleRingDyadicMatrixDirectLimit`, `not_isArtinianRing_dyadicMatrixDirectLimit`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*


### Elementary-Diagonal Generation of General Linear Groups over Purely Infinite Simple Rings

`PaperLib.RingTheory.SimpleRing.ElementaryGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/ElementaryGeneration.lean) · 3 public theorems · 0 definitions · 598 lines

For any unital purely infinite simple ring `R` and any matrix size `n ≥ 2`, every invertible matrix `A ∈ GL (Fin n) R` decomposes under standard Lean axioms as the product of an elementary matrix in `TauCeti.elementarySubgroup (Fin n) R` and a `1 × 1`-stabilized unit matrix `stabilizeGL R (1 ≤ n) (scalar (Fin 1) u)` (`u ∈ Rˣ`). In particular, `R` is a `GE`-ring (`Ring.IsGERing R`) and the `1 × 1` unit stabilization homomorphism `TauCeti.AlgebraicK1.ofUnits R : Rˣ →* K₁(R)` is surjective.

**Main results**

- `PaperLib.Ring.IsPurelyInfiniteSimple.exists_mem_elementarySubgroup_mul_stabilizeGL`: canonical factorization `A = E * stabilizeGL R _ (scalar (Fin 1) u)` in `GL (Fin n) R` for `n ≥ 2`.
- `PaperLib.Ring.IsPurelyInfiniteSimple.isGERing`: every purely infinite simple ring is a `GE`-ring (Ara–Goodearl–Pardo 2002, Theorem 2.4, first part).
- `PaperLib.Ring.IsPurelyInfiniteSimple.surjective_ofUnits`: surjectivity of `TauCeti.AlgebraicK1.ofUnits R` for purely infinite simple rings.

**Literature-linked results**

- *theorem, exact match* — First conclusion of Ara-Goodearl-Pardo (2002) Theorem 2.4: every unital purely infinite simple ring is a GE-ring. (1 declaration; Ara, Goodearl & Pardo 2002)
- *theorem, close match* — Elementary-times-stabilized-unit matrix decomposition GL_n(R) = E_n(R) * diag(R^x, 1, ..., 1) (n >= 2) and consequent surjectivity of R^x -> K_1(R) over purely infinite simple rings. (2 declarations; Ara, Goodearl & Pardo 2002; Weibel 2013)

**Sources**: [Ara, Goodearl & Pardo 2002](https://doi.org/10.1023/a:1016358107918), *K0 of Purely Infinite Simple Regular Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*


### Glimm's Classification of Countable-Rank Locally Matrix Algebras

`PaperLib.RingTheory.SimpleRing.GlimmClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/GlimmClassification.lean) · 5 public theorems · 7 definitions · 739 lines

We prove Glimm's classification theorem (1960) for associative unital locally matrix algebras of countable dimension over an arbitrary field `F`:

1. **Conjugation uniqueness and extension of matrix algebra embeddings**: Any two unital `F`-algebra homomorphisms `M_n(F) →ₐ[F] M_m(F)` (`0 < n`, `0 < m`) are conjugate by a unit of `M_m(F)` (`Matrix.exists_conj_of_algHom_eq`), and any unital `F`-algebra homomorphism between matrix subalgebras extends across divisibility of matrix degrees (`Algebra.IsLocallyMatrix.exists_algHom_extend_of_dvd`).
2. **Ascending matrix chains**: Every locally matrix `F`-algebra of rank `ℵ₀` is the directed union of an ascending chain `B 0 ≤ B 1 ≤ ⋯` of matrix subalgebras `B k ≃ₐ[F] M_{d k}(F)` with `(d k : ℕ) ∣ (d (k + 1) : ℕ)` (`Algebra.IsLocallyMatrix.exists_ascendingChain_of_countable_rank`).
3. **Existence of anti-automorphisms**: Every locally matrix `F`-algebra `A` of rank `ℵ₀` is isomorphic to its opposite algebra `Aᵐᵒᵖ` (`Algebra.IsLocallyMatrix.exists_antiAlgEquiv_of_countable_rank`).
4. **Glimm's classification theorem**: Two locally matrix `F`-algebras `A` and `B` of rank `ℵ₀` are isomorphic as `F`-algebras if and only if they have the same Steinitz number (`Algebra.isLocallyMatrix_algEquiv_of_countable_rank`).

**Main declarations**

- `Matrix.exists_conj_of_algHom_eq`
- `Algebra.IsLocallyMatrix.exists_algHom_extend_of_dvd`
- `Algebra.IsLocallyMatrix.exists_ascendingChain_of_countable_rank`
- `Algebra.IsLocallyMatrix.exists_antiAlgEquiv_of_countable_rank`
- `Algebra.isLocallyMatrix_algEquiv_of_countable_rank`

**Sources**: [Glimm 1960](https://doi.org/10.1090/s0002-9947-1960-0112057-5), *On a Certain Class of Operator Algebras*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Herstein's Lie and Jordan Structure Theorems for Simple Associative Rings

`PaperLib.RingTheory.SimpleRing.Herstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/Herstein.lean) · 69 public theorems · 8 definitions · 964 lines

This module develops I. N. Herstein's structure theory of Lie ideals, commutator generation, and additive Jordan ideals in associative, prime, and simple rings, with characteristic-`2` sharpness:

- **Lie ideals, commutator normalizers, and additive Jordan ideals (`AddSubgroup`)**: `AddSubgroup.IsLieIdeal`, its order isomorphism `AddSubgroup.isLieIdealOrderIsoLieIdeal` with `LieIdeal ℤ R`, the commutator subgroup `AddSubgroup.lieCommutator` bridged to `TauCeti.commutatorSubmodule ℤ R`, Herstein's normalizer `AddSubgroup.commutatorNormalizer` and `AddSubgroup.IsLieIdeal.normalizerSubring`, and `AddSubgroup.IsAddJordanIdeal`.
- **Herstein's Lie ideal dichotomy and commutator generation**: characteristic-free normalizer and ideal-containment properties, double-commutator centrality in `2`-torsion-free prime rings, the Lie ideal dichotomy over simple unital rings with `(2 : R) ≠ 0`, perfectness of `[R, R]`, full non-unital subring generation `NonUnitalSubring.closure {⁅x, y⁆} = ⊤`, projective Lie simplicity of `[R, R]`, and active characteristic-`0` witnesses on `Matrix (Fin 2) (Fin 2) ℚ`.
- **Herstein's Jordan ideal simplicity and characteristic-`2` sharpness**: universal `2`-multiples in additive Jordan ideals over `[NonUnitalRing R]`, simplicity (`U = ⊥ ∨ U = ⊤`) over simple unital rings with `(2 : R) ≠ 0`, and the simultaneous counterexample `Matrix.charTwoBisymmetricSubgroup` in `Matrix (Fin 2) (Fin 2) (ZMod 2)`.

**Main declarations**

- `AddSubgroup`: `IsLieIdeal`, `isLieIdealOrderIsoLieIdeal`, `lieCommutator`, `lieCommutator_top_top_eq_commutatorSubmodule`, `commutatorNormalizer`, `IsLieIdeal.normalizerSubring`, `IsAddJordanIdeal`; `TwoSidedIdeal.isAddJordanIdeal`.
- `AddSubgroup.IsLieIdeal`: `le_normalizerSubring`, `center_le_normalizerSubring`, `span_lie_normalizerSubring_subset`, `le_center_or_lieCommutator_top_le`, `subset_center_or_lieCommutator_top_le`; `LieIdeal.le_center_or_lieCommutator_top_le`.
- `Ring`: `mem_center_of_forall_lie_lie_eq_zero`, `mem_center_of_forall_lie_lie_eq_zero_nsmul`.
- `AddSubgroup`: `not_lieCommutator_top_subset_center`, `lieCommutator_lieCommutator_top_eq_self`, `le_inf_center_or_eq_lieCommutator_top`; `NonUnitalSubring.closure_commutators_eq_top`.
- `AddSubgroup.IsAddJordanIdeal`: `two_nsmul_mul_mul_self_mem`, `two_nsmul_mul_mul_add_mem`, `two_nsmul_mul_assoc_add_mem`, `two_nsmul_lie_mul_mem`, `two_nsmul_mul_lie_mem`, `eq_bot_or_eq_top`.
- `Matrix`: `charTwoBisymmetricSubgroup`, `charTwoBisymmetricSubgroup_isLieIdeal`, `not_charTwoBisymmetricSubgroup_subset_center`, `not_lieCommutator_top_le_charTwoBisymmetricSubgroup`, `charTwoBisymmetricSubgroup_isAddJordanIdeal`, `charTwoBisymmetricSubgroup_ne_bot`, `charTwoBisymmetricSubgroup_ne_top`, `closure_commutators_fin_two_rat_eq_top`.

**Sources**: [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Fixed-Product Preservers, Annihilator Rigidity, and Jordan–Prime Structure Theorems

`PaperLib.RingTheory.SimpleRing.JordanPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/JordanPrime.lean) · 69 public theorems · 7 definitions · 967 lines

Fixed-product, zero-product, and strong invertibility preservers; element annihilator submodules and fixed-product unit extraction; the Herstein–Smiley theorem for surjective Jordan homomorphisms onto `2`-torsion-free prime rings; Brešar's multiplicative factorization theorem on algebras with a nonzero idempotent-spanned two-sided ideal; and standard Lean axioms positive and sharpness witnesses.

**Main declarations**

- `IsFixedProductPreserving`, `IsZeroProductPreserving`, `IsStrongInvertibilityPreserving`, `isZeroProductPreserving_iff_isFixedProductPreserving`, `isStrongInvertibilityPreserving_iff_ringInverse`, `isStrongInvertibilityPreserving_iff_isUnit_ringInverse`, `IsJordanRingHom.isStrongInvertibilityPreserving`.
- `Ring.leftAnnihilatorSubmodule`, `Ring.rightAnnihilatorSubmodule`, `Ring.leftAnnihilatorSubmodule_eq_bot_iff`, `Ring.rightAnnihilatorSubmodule_eq_bot_iff`, `Ring.isUnit_of_isLeftRegular`, `Ring.isUnit_of_isRightRegular`, `AddMonoidHom.isLeftRegular_of_isFixedProductPreserving_of_isLeftUnit`, `AddMonoidHom.isRightRegular_of_isFixedProductPreserving_of_isRightUnit`, `AddMonoidHom.isUnit_of_isFixedProductPreserving_of_isUnit`, `Ring.two_torsion_free_of_isUnit_two`, `IsJordanRingHom.of_map_sq`, `IsPrimeRing.eq_zero_or_eq_zero_of_forall_mul_mul_add_eq_zero`, `IsJordanRingHom.mul_or_mul_swap_of_surjective_of_isPrimeRing`, `LinearMap.algEquiv_or_mulOpposite_of_bijective_isJordanRingHom`, `LinearMap.algEquiv_or_mulOpposite_of_bijective_map_sq`, `LinearMap.map_one_mul_map_mul_of_isZeroProductPreserving`, `LinearMap.isUnit_map_one_and_mem_center_and_algEquiv_of_isZeroProductPreserving`.
- Witnesses: `Matrix.exists_bijective_isJordanRingHom_algEquiv_rat`, `Matrix.transpose_isJordanRingHom_and_not_map_mul_rat`, `Matrix.exists_bijective_isZeroProductPreserving_algEquiv_rat`, `RatFunc.algebraMap_isFixedProductPreserving_X_not_isUnit`, `Matrix.exists_bijective_isJordanRingHom_prod_neither_mul_nor_swap_rat`, `Polynomial.not_exists_idempotent_twoSidedIdeal_rat`, `Polynomial.exists_bijective_isZeroProductPreserving_not_algEquiv_rat`.

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Herstein 1956](https://doi.org/10.1090/s0002-9947-1956-0076751-6), *Jordan Homomorphisms*; [Smiley 1957](https://doi.org/10.1090/s0002-9947-1957-0083484-x), *Jordan Homomorphisms Onto Prime Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Herstein's Theorem on Jordan Homomorphisms onto Prime Rings

`PaperLib.RingTheory.SimpleRing.JordanPrimeExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/JordanPrimeExt.lean) · 16 public theorems · 0 definitions · 560 lines

This module formalizes I. N. Herstein's classical theorem (Trans. Amer. Math. Soc. 81, 1956, 331–341) that every surjective Jordan homomorphism onto a `2`-torsion-free prime ring is either a ring homomorphism or a ring anti-homomorphism, together with its algebra-equivalence form and non-vacuity and sharpness witnesses on matrix rings.

**Main declarations**

- `IsPrimeRing.eq_zero_or_eq_zero_of_forall_mul_add_mul_eq_zero`: in a `2`-torsion-free prime ring `S`, if `a * x * b + b * x * a = 0` for all `x : S`, then `a = 0` or `b = 0`.
- `AddMonoidHom.map_mul_add_mul_of_map_sq`, `AddMonoidHom.map_mul_self_of_map_mul_add_mul`, `AddMonoidHom.map_sq_of_map_mul_add_mul`, `AddMonoidHom.map_mul_mul_self_of_map_mul_add_mul`, `AddMonoidHom.map_mul_mul_add_mul_mul_of_map_mul_add_mul`: fundamental identities for additive Jordan homomorphisms (`φ (a * b * a) = φ a * φ b * φ a` and its polarization).
- `AddMonoidHom.isRingHom_or_isAntiRingHom_of_isPrimeRing`: Herstein's theorem for surjective Jordan homomorphisms `φ : R →+ S` onto a `2`-torsion-free prime ring `S`.
- `AddMonoidHom.isRingHom_or_isAntiRingHom_of_map_sq_of_isPrimeRing`: square-preserving variant for unital rings.
- `AddMonoidHom.map_one_of_isPrimeRing`: every surjective Jordan homomorphism between unital rings onto a `2`-torsion-free prime ring automatically preserves `1`.
- `AddEquiv.exists_ringEquiv_or_ringEquivMulOpposite_of_map_sq`: every square-preserving additive equivalence onto a `2`-torsion-free prime ring is a ring isomorphism or anti-isomorphism.
- `LinearMap.mul_or_mul_swap_of_isPrimeRing`: `K`-linear form when `IsUnit (2 : K)`.
- `LinearEquiv.exists_algEquiv_or_algEquivMulOpposite_of_map_sq`: every unital square-preserving `K`-linear equivalence onto a prime `K`-algebra (with `IsUnit (2 : K)`) upgrades to an `AlgEquiv` to `B` or to `Bᵐᵒᵖ`.
- `Matrix.idLinearEquiv_jordan_hom_not_anti`, `Matrix.transposeLinearEquiv_jordan_anti_not_hom`, `Matrix.prodTranspose_jordan_neither_hom_nor_anti`, `Matrix.blockTranspose_jordan_neither_hom_nor_anti`: non-vacuity and sharpness witnesses on `2 × 2` and `4 × 4` rational matrix rings.

**Sources**: [Herstein 1956](https://doi.org/10.1090/s0002-9947-1956-0076751-6), *Jordan Homomorphisms*; [Smiley 1957](https://doi.org/10.1090/s0002-9947-1957-0083484-x), *Jordan Homomorphisms Onto Prime Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Locally Matrix Algebras, Steinitz Numbers, and Centralizer Factorizations

`PaperLib.RingTheory.SimpleRing.LocallyMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/LocallyMatrix.lean) · 21 public theorems · 11 definitions · 1,209 lines

Let `F` be a field and `A` be an associative unital `F`-algebra. We say `A` is **locally matrix** over `F` (`Algebra.IsLocallyMatrix F A`) if every finite subset of `A` is contained in a unital `F`-subalgebra isomorphic to a full matrix algebra `Matrix (Fin n) (Fin n) F` (`0 < n`).

**Main declarations**

- `Algebra.IsLocallyMatrix`, `Algebra.isLocallyMatrix_def`, `Algebra.isLocallyMatrix_iff`, `Algebra.isLocallyMatrix_matrix`, `Algebra.isLocallyMatrix_of_algEquiv`, `Algebra.isLocallyMatrix_of_nonunital`
- `Matrix.exists_conj_kronecker_one_of_algHom`, `Matrix.rank_algHom_mul_eq`, `Matrix.det_algHom_eq_pow`
- `Algebra.matrixDegreeSet`, `Algebra.matrixDegreeSet_def`, `Algebra.mem_matrixDegreeSet`, `Algebra.steinitzNumber`, `Algebra.steinitzNumber_def`, `Algebra.IsLocallyMatrix.exists_common_matrixSubalgebra`, `Algebra.IsLocallyMatrix.matrixDegreeSet_directed`, `Algebra.steinitzNumber_matrix`, `Algebra.IsLocallyMatrix.steinitzNumber_subalgebra_le`, `Algebra.IsLocallyMatrix.steinitzNumber_subalgebra_dvd`, `Algebra.IsLocallyMatrix.isSimpleRing`, `Algebra.IsLocallyMatrix.algEquivMatrixCentralizer`, `Algebra.IsLocallyMatrix.isLocallyMatrix_centralizer`, `Algebra.IsLocallyMatrix.steinitzNumber_centralizer`, `Algebra.IsLocallyMatrix.isLocallyMatrix_corner`, `Algebra.IsLocallyMatrix.steinitzNumber_corner`

**Sources**: [Glimm 1960](https://doi.org/10.1090/s0002-9947-1960-0112057-5), *On a Certain Class of Operator Algebras*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Unital Locally Matrix Algebras, Matrix Order Spectra, and Unique Normalized Traces

`PaperLib.RingTheory.SimpleRing.LocallyMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/LocallyMatrix/Basic.lean) · 42 public theorems · 5 definitions · 752 lines

This module develops foundational structure theory for unital locally matrix algebras over arbitrary fields `F`: unital `F`-algebras `A` in which every finite subset is contained in a unital matrix subalgebra `B ≃ₐ[F] Matrix (Fin n) (Fin n) F` (`n ≥ 1`).

**Main definitions**

- `PaperLib.Algebra.IsUnitalLocallyMatrix`: predicate characterizing unital locally matrix algebras over a field `F`.
- `PaperLib.Algebra.matrixOrderSet`: the matrix-order spectrum `D(A)` of positive integers `n` for which `A` embeds `Matrix (Fin n) (Fin n) F` unitally.
- `PaperLib.Matrix.algHomOfDvd`: Kronecker block-replication unital algebra embedding `Matrix (Fin d) (Fin d) F →ₐ[F] Matrix (Fin m) (Fin m) F` for `0 < d` and `d ∣ m`.
- `PaperLib.Algebra.IsUnitalLocallyMatrix.normalizedTrace`: canonical normalized trace `A →ₗ[F] F` under the characteristic guard `∀ n ∈ matrixOrderSet F A, (n : F) ≠ 0`.

**Main results**

- `PaperLib.Algebra.pos_of_mem_matrixOrderSet`, `PaperLib.Algebra.one_mem_matrixOrderSet_of_nontrivial`, `PaperLib.Algebra.natCast_ne_zero_iff_ringChar_zero_or_coprime`, `PaperLib.Algebra.matrixOrderSet_congr`, `PaperLib.Algebra.IsUnitalLocallyMatrix.algEquiv`: basic properties and isomorphism invariance of unital locally matrix algebras and their matrix-order spectra.
- `PaperLib.Matrix.eq_smul_trace_of_cyclic`, `PaperLib.Matrix.trace_of_isIdempotentElem`, `PaperLib.Matrix.isInternal_range_mulVecLin`, `PaperLib.Matrix.trace_algHom_eq_mul_trace`, `PaperLib.Matrix.dvd_of_algHom`, `PaperLib.Matrix.normalizedTrace_algHom`, `PaperLib.Matrix.matrixOrderSet_eq_divisors`: cyclic linear functional factorization, idempotent trace-rank identity, divisibility for unital matrix algebra homomorphisms, and determination of `matrixOrderSet F (Matrix (Fin n) (Fin n) F)`.
- `PaperLib.Algebra.IsUnitalLocallyMatrix.exists_algEquiv_sup`, `PaperLib.Algebra.IsUnitalLocallyMatrix.normalizedTrace_eq_of_algEquiv`, `PaperLib.Algebra.IsUnitalLocallyMatrix.normalizedTrace_one`, `PaperLib.Algebra.IsUnitalLocallyMatrix.normalizedTrace_mul_comm`, `PaperLib.Algebra.IsUnitalLocallyMatrix.eq_normalizedTrace`, `PaperLib.Algebra.IsUnitalLocallyMatrix.existsUnique_normalizedTrace`: existence and uniqueness of the normalized trace under characteristic coprimality.
- `PaperLib.Matrix.finTwoRat_existsUnique_normalizedTrace`, `PaperLib.Matrix.finTwoZModTwo_not_exists_normalizedTrace`, `PaperLib.Matrix.finTwo_charTwo_infinite_cyclic_linearMaps`: characteristic-`0` existence and characteristic-`2` sharpness results.

**Literature-linked results**

- *theorem, close match* — Unital locally matrix algebras over a field, their matrix-order spectrum D(A), and the unique normalized trace under characteristic coprimality. (3 declarations; Bezushchak & Oliynyk 2019; Glimm 1960)
- *theorem, close match* — Divisibility of matrix sizes along unital embeddings, existence and uniqueness of the normalized trace when char(F) does not divide orders in D(A), and characteristic-2 failure on M_2(F_2). (4 declarations; Bezushchak & Oliynyk 2019; Glimm 1960)

**Sources**: [Bezushchak & Oliynyk 2019](https://doi.org/10.1142/s0219498820501807), *Unital locally matrix algebras and Steinitz numbers*; [Glimm 1960](https://doi.org/10.1090/s0002-9947-1960-0112057-5), *On a Certain Class of Operator Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Directed Infinite Tensor Products of Algebras and Locally Matrix Stage Structure

`PaperLib.RingTheory.SimpleRing.LocallyMatrix.InfiniteTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/LocallyMatrix/InfiniteTensor.lean) · 64 public theorems · 21 definitions · 1,329 lines

This module constructs directed infinite tensor products of unital associative algebras over a commutative semiring, proves their universal property and isomorphism criterion for commuting families of algebra homomorphisms, and establishes matrix tensor flattening, stage centralizer identifications, and local matrix structure over fields.

**Main definitions**

- `PaperLib.Algebra.InfiniteTensorProduct.stageTransition`, `PaperLib.Algebra.InfiniteTensorProduct.instDirectedSystem`: directed system of finite-subset tensor products of `R`-algebras along unit insertions.
- `PaperLib.Algebra.InfiniteTensorProduct`, `PaperLib.Algebra.InfiniteTensorProduct.instSemiring`, `PaperLib.Algebra.InfiniteTensorProduct.instRing`, `PaperLib.Algebra.InfiniteTensorProduct.instAlgebra`: directed colimit infinite tensor product and its ring and `R`-algebra instances.
- `PaperLib.Algebra.InfiniteTensorProduct.stageAlgHom`, `PaperLib.Algebra.InfiniteTensorProduct.singleAlgHom`: stage and single-factor embeddings.
- `PaperLib.Algebra.InfiniteTensorProduct.stageLift`, `PaperLib.Algebra.InfiniteTensorProduct.liftOfCommuting`, `PaperLib.Algebra.InfiniteTensorProduct.algEquivOfCommuting`, `PaperLib.Algebra.InfiniteTensorProduct.algEquivOfCommutingNat`, `PaperLib.Algebra.InfiniteTensorProduct.mapAlgHom`, `PaperLib.Algebra.InfiniteTensorProduct.congrAlgEquiv`: universal property lifts, isomorphisms from commuting families, and functoriality.
- `PaperLib.Matrix.tensorLeftAlgEquiv`, `PaperLib.Matrix.tensorProdAlgEquiv`, `PaperLib.PiTensorProduct.tmulAlgEquivDep`, `PaperLib.PiTensorProduct.sdiffAlgEquiv`, `PaperLib.PiTensorProduct.matrixFinsetAlgEquiv`, `PaperLib.Algebra.InfiniteTensorProduct.finsetTensorProdAlgEquiv`, `PaperLib.Algebra.InfiniteTensorProduct.finsetTensorProdAlgEquivGen`: matrix tensor flattening and finite-stage complement splittings.

**Main results**

- `PaperLib.Algebra.InfiniteTensorProduct.stageAlgHom_comp_stageTransition`, `PaperLib.Algebra.InfiniteTensorProduct.commute_singleAlgHom`, `PaperLib.Algebra.InfiniteTensorProduct.exists_mem_range_stageAlgHom`, `PaperLib.Algebra.InfiniteTensorProduct.exists_finset_subset_range_stageAlgHom`, `PaperLib.Algebra.InfiniteTensorProduct.exists_mem_range_stageAlgHom_range`: stage compatibility, factor commutativity, and finite-stage exhaustion.
- `PaperLib.Algebra.InfiniteTensorProduct.algHom_ext`, `PaperLib.Matrix.centralizer_tensorLeft_eq`, `PaperLib.Algebra.InfiniteTensorProduct.centralizer_stageTransition_eq`: uniqueness of colimit homomorphisms and complementary-stage centralizer identifications.
- `PaperLib.Algebra.isUnitalLocallyMatrix_iff_exists_algHom`, `PaperLib.Algebra.IsUnitalLocallyMatrix.isSimpleRing`, `PaperLib.Algebra.IsUnitalLocallyMatrix.isCentral`, `PaperLib.Algebra.InfiniteTensorProduct.nontrivial_of_matrixEquiv`, `PaperLib.Algebra.InfiniteTensorProduct.isUnitalLocallyMatrix`, `PaperLib.Algebra.InfiniteTensorProduct.isSimpleRing_of_matrixEquiv`, `PaperLib.Algebra.InfiniteTensorProduct.isCentral_of_matrixEquiv`, `PaperLib.Algebra.InfiniteTensorProduct.existsUnique_normalizedTrace_of_charZero`: central simplicity of unital locally matrix algebras, locally matrix structure on infinite tensor products of matrix algebras, and unique normalized trace in characteristic zero.

**Literature-linked results**

- *theorem, close match* — Directed infinite tensor products of unital associative algebras and their universal property for pairwise-commuting families of algebra homomorphisms. (4 declarations; Bourbaki 1998; Bezushchak & Oliynyk 2019)
- *theorem, close match* — Complementary-stage centralizer identification, central simplicity of unital locally matrix algebras, and unital locally matrix structure on infinite tensor products of matrix algebras over a field. (4 declarations; Bezushchak & Oliynyk 2019; Glimm 1960)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Bezushchak & Oliynyk 2019](https://doi.org/10.1142/s0219498820501807), *Unital locally matrix algebras and Steinitz numbers*; [Glimm 1960](https://doi.org/10.1090/s0002-9947-1960-0112057-5), *On a Certain Class of Operator Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Sparse Set Systems and Bezushchak's Derivation Theorem for Infinite Tensor Products

`PaperLib.RingTheory.SimpleRing.LocallyMatrix.SparseDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/LocallyMatrix/SparseDerivation.lean) · 36 public theorems · 6 definitions · 1,319 lines

This module develops sparse set systems on `ℕ`, pointwise-finite adjoint derivation sums on countable infinite tensor products of algebras, and Bezushchak's (2021) characterization of derivations of countable infinite tensor products of finite-dimensional matrix algebras over a field `F`.

**Main definitions**

- `PaperLib.Finset.IsSparseSystem`, `PaperLib.Finset.sparseClosure`: sparse set systems on `ℕ` and downward sparse closures.
- `PaperLib.Algebra.InfiniteTensorProduct.finsetSubalgebra`: finite-stage subalgebras `A_S`.
- `PaperLib.Algebra.InfiniteTensorProduct.IsSparseAdSum`, `PaperLib.Algebra.InfiniteTensorProduct.sparseDerivationSubmodule`: pointwise-finite sparse adjoint sums and derivation submodules `D_℘`.
- `PaperLib.Algebra.InfiniteTensorProduct.matrixSubalgebraInnerGen`: explicit matrix-unit inner derivation generator on finite-dimensional unital matrix subalgebras.

**Main results**

- `PaperLib.Finset.isSparseSystem_empty`, `PaperLib.Finset.IsSparseSystem.union`, `PaperLib.Finset.isSparseSystem_sparseClosure`, `PaperLib.Finset.isSparseSystem_sparseClosure_Ico`: closure properties of sparse set systems.
- `PaperLib.Algebra.InfiniteTensorProduct.stageAlgHom_injective`, `PaperLib.Algebra.InfiniteTensorProduct.commute_stageAlgHom_of_disjoint`, `PaperLib.Algebra.InfiniteTensorProduct.commute_of_mem_finsetSubalgebra_of_disjoint`: finite-stage injectivity and disjoint-stage commutativity.
- `PaperLib.Algebra.InfiniteTensorProduct.isSparseAdSum_iff_tendsto`, `PaperLib.Algebra.InfiniteTensorProduct.exists_derivation_of_sparseAdSum`: discrete-topology `Filter.Tendsto` equivalence and unique derivation realization of sparse adjoint sums.
- `PaperLib.Algebra.InfiniteTensorProduct.apply_eq_commutator_matrixSubalgebraInnerGen`, `PaperLib.Algebra.InfiniteTensorProduct.exists_isSparseSystem_mem_sparseDerivationSubmodule`, `PaperLib.Algebra.InfiniteTensorProduct.derivation_eq_iSup_sparseDerivationSubmodule`, `PaperLib.Algebra.InfiniteTensorProduct.derivation_eq_biSup_sparseDerivationSubmodule`: matrix-unit inner realization and Bezushchak's sparse derivation decomposition theorem.

**Literature-linked results**

- *theorem, exact match* — Bezushchak's sparse set systems on N, pointwise-finite adjoint derivation sums, and sparse derivation subspaces D_P on countable infinite tensor products of algebras. (3 declarations; Bezushchak 2021)
- *theorem, exact match* — Bezushchak's (2021) theorem decomposing Der(bigotimes_{i in N} A_i) as the union of sparse adjoint-sum subspaces D_P for countable infinite tensor products of finite-dimensional matrix algebras. (3 declarations; Bezushchak 2021)

**Sources**: [Bezushchak 2021](https://arxiv.org/abs/2007.15716), *Derivations and automorphisms of locally matrix algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Normalized Rank and Normalized Determinant on Locally Matrix Algebras

`PaperLib.RingTheory.SimpleRing.LocallyMatrixInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/LocallyMatrixInvariants.lean) · 20 public theorems · 2 definitions · 417 lines

For an associative unital locally matrix algebra `A` over a field `F`, every element `a : A` lies in a unital matrix subalgebra `B ≃ₐ[F] Matrix (Fin n) (Fin n) F` (`0 < n`), giving a canonical choice-independent **normalized rank** `Algebra.normalizedRank F hA a := rank(e(a)) / n : ℚ` and, when `F` is `ℝ` or `ℂ` (`[RCLike F]`), a canonical choice-independent **normalized determinant** `Algebra.normalizedDet F hA a := ‖det(e(a))‖ ^ (1 / n) : ℝ`.

**Main declarations**

- `Algebra.normalizedRank`, `Algebra.normalizedRank_def`, `Algebra.normalizedRank_eq_of_mem_matrixSubalgebra`, `Algebra.normalizedRank_zero`, `Algebra.normalizedRank_one`, `Algebra.normalizedRank_nonneg`, `Algebra.normalizedRank_le_one`, `Algebra.normalizedRank_eq_zero_iff`, `Algebra.normalizedRank_eq_one_iff_isUnit`, `Algebra.normalizedRank_mul_unit_left`, `Algebra.normalizedRank_mul_unit_right`, `Algebra.normalizedRank_isIdempotentElem_add_one_sub`, `Algebra.normalizedRank_algHom`, `Algebra.normalizedRank_antiAlgHom`
- `Algebra.normalizedDet`, `Algebra.normalizedDet_def`, `Algebra.normalizedDet_eq_of_mem_matrixSubalgebra`, `Algebra.normalizedDet_zero`, `Algebra.normalizedDet_one`, `Algebra.normalizedDet_nonneg`, `Algebra.normalizedDet_mul`, `Algebra.normalizedDet_eq_zero_iff_not_isUnit`

**Sources**: [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Glimm 1960](https://doi.org/10.1090/s0002-9947-1960-0112057-5), *On a Certain Class of Operator Algebras*; [Kaplansky 1956](https://openalex.org/W1533684288), *Rings of operators*


### Non-Unital Herstein Lie Structure and Double-Commutator Generation

`PaperLib.RingTheory.SimpleRing.NonUnitalHerstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/NonUnitalHerstein.lean) · 29 public theorems · 4 definitions · 634 lines

Extends Herstein's Lie structure theory to arbitrary associative (possibly non-unital) simple rings `[NonUnitalRing R] [IsSimpleRing R]` and proves double-commutator generation:

- **Primality and double-commutator centrality**: `isPrimeRing_iff_forall_mul_mul_eq_zero`, `mem_center_of_forall_lie_lie_eq_zero`, and `IsSimpleRing.isPrimeRing_of_exists_mul_ne_comm`.
- **Normalizer, Lie ideal dichotomy, and perfectness**: `IsLieIdeal.normalizerNonUnitalSubring`, `span_lie_normalizerNonUnitalSubring_subset`, `subset_center_or_lieCommutator_top_le_of_nonUnital`, and `lieCommutator_lieCommutator_top_eq_self_of_nonUnital` (via primality without `1`).
- **Commutator and double-commutator generation**: `closure_commutators_eq_top_of_nonUnital`, `closure_doubleCommutators_eq_top_of_nonUnital`, and `adjoin_doubleCommutators_eq_top_of_isSimpleRing` (plus `IsUnit (2 : k)`, `[Invertible (2 : k)]`, and `[Field F]` corollaries).
- **Finite-rank operators and witnesses**: `Module.End.isSimpleRing_finiteRankIdeal` and `not_exists_left_id_finiteRankIdeal` on `ℕ →₀ ℚ`, plus `Matrix (Fin 2) (Fin 2) ℚ`, `ℚ`, and `Matrix (Fin 2) (Fin 2) (ZMod 2)`.

**Main declarations**

- `NonUnitalRing`: `eq_zero_or_eq_zero_of_forall_mul_mul_eq_zero`, `isPrimeRing_iff_forall_mul_mul_eq_zero`, `mem_center_of_forall_lie_lie_eq_zero`; `IsSimpleRing`: `productIdeal_eq_top_of_exists_mul_ne_comm`, `isPrimeRing_of_exists_mul_ne_comm`.
- `AddSubgroup.IsLieIdeal`: `normalizerNonUnitalSubring`, `span_lie_normalizerNonUnitalSubring_subset`, `subset_center_or_lieCommutator_top_le_of_nonUnital`; `AddSubgroup`: `not_lieCommutator_top_subset_center_of_nonUnital`, `lieCommutator_lieCommutator_top_eq_self_of_nonUnital`, `le_inf_center_or_eq_lieCommutator_top_of_nonUnital`.
- `NonUnitalSubring`: `eq_top_of_lieCommutator_top_le`, `closure_commutators_eq_top_of_nonUnital`, `closure_doubleCommutators_eq_top_of_nonUnital`; `NonUnitalSubalgebra`: `adjoin_doubleCommutators_eq_top_of_isSimpleRing` (`_of_isUnit_two`, `_of_invertible_two`, `_of_two_ne_zero`).
- `Module.End`: `isSimpleRing_finiteRankIdeal`, `not_exists_left_id_finiteRankIdeal`, `closure_doubleCommutators_finiteRankIdeal_finsupp_rat_eq_top`; `Matrix`: `closure_doubleCommutators_fin_two_rat_eq_top`, `adjoin_doubleCommutators_fin_two_rat_eq_top`, `not_two_torsion_free_fin_two_zmod_two`, `closure_doubleCommutators_fin_two_zmod_two_ne_top`; `Rat.closure_doubleCommutators_ne_top`.

**Sources**: [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Non-Unital Locally Matrix Algebras, Countable-Rank Realization, and Corners

`PaperLib.RingTheory.SimpleRing.NonunitalLocallyMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/NonunitalLocallyMatrix.lean) · 22 public theorems · 16 definitions · 1,304 lines

This module extends the structure theory of locally matrix algebras over a field `F` to possibly non-unital associative `F`-algebras:

1. **Non-unital locally matrix algebras** (`Algebra.IsNonUnitalLocallyMatrix`): every finite subset of `A` lies in a non-unital `F`-subalgebra isomorphic to `Matrix (Fin n) (Fin n) F` (`0 < n`), agreeing with `Algebra.IsLocallyMatrix` in the unital setting.
2. **Idempotent corners and finitely supported matrix algebras**: every nonzero idempotent corner `he.Corner` of a non-unital locally matrix algebra is unital locally matrix (`Algebra.IsNonUnitalLocallyMatrix.isLocallyMatrix_corner`), and for any unital locally matrix algebra `A` and nonempty index type `Λ`, `Matrix.FinSuppMatrix Λ A` is non-unital locally matrix (`Algebra.IsLocallyMatrix.isNonUnitalLocallyMatrix_finSuppMatrix`).
3. **Full countable-rank Glimm classification and Steinitz realization**: Glimm's classification extends to `Module.rank F A ≤ Cardinal.aleph0` (covering finite matrix algebras as well as `ℵ₀`-dimensional ones, `Algebra.isLocallyMatrix_algEquiv_of_rank_le_aleph0`), and every supernatural number `s : TauCeti.Supernatural` is realized as the Steinitz number of an explicit block-diagonal matrix direct limit `Algebra.steinitzLocallyMatrixAlgebra F s` of countable dimension (`Algebra.IsLocallyMatrix.exists_of_steinitzNumber`), illustrated by the dyadic CAR algebra `Algebra.dyadicLocallyMatrixAlgebra F`.

**Main declarations**

- `Algebra.IsNonUnitalLocallyMatrix`, `Algebra.isNonUnitalLocallyMatrix_def`, `Algebra.isNonUnitalLocallyMatrix_iff`, `Algebra.isNonUnitalLocallyMatrix_of_nonUnitalAlgEquiv`, `Algebra.IsNonUnitalLocallyMatrix.nontrivial`, `Algebra.IsNonUnitalLocallyMatrix.exists_nonzero_isIdempotentElem`, `Algebra.IsNonUnitalLocallyMatrix.exists_common_nonUnitalMatrixSubalgebra`, `Algebra.IsLocallyMatrix.isNonUnitalLocallyMatrix`, `Algebra.IsNonUnitalLocallyMatrix.isLocallyMatrix_of_ring`, `Algebra.IsNonUnitalLocallyMatrix.isLocallyMatrix_corner`
- `Algebra.IsLocallyMatrix.isNonUnitalLocallyMatrix_finSuppMatrix`, `Matrix.FinSuppMatrix.rank_le_aleph0`
- `Algebra.isLocallyMatrix_algEquiv_of_rank_le_aleph0`, `Algebra.IsLocallyMatrix.algEquiv_matrix_of_rank_lt_aleph0`, `Algebra.IsLocallyMatrix.algEquiv_matrix_of_steinitzNumber_ofNat`, `Algebra.steinitzLocallyMatrixAlgebra`, `Algebra.isLocallyMatrix_steinitzLocallyMatrixAlgebra`, `Algebra.rank_steinitzLocallyMatrixAlgebra_le_aleph0`, `Algebra.rank_steinitzLocallyMatrixAlgebra_eq_aleph0`, `Algebra.steinitzNumber_steinitzLocallyMatrixAlgebra`, `Algebra.IsLocallyMatrix.exists_of_steinitzNumber`, `Algebra.dyadicLocallyMatrixAlgebra`, `Algebra.isLocallyMatrix_dyadicLocallyMatrixAlgebra`, `Algebra.rank_dyadicLocallyMatrixAlgebra_eq_aleph0`, `Algebra.steinitzNumber_dyadicLocallyMatrixAlgebra`

**Sources**: [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Glimm 1960](https://doi.org/10.1090/s0002-9947-1960-0112057-5), *On a Certain Class of Operator Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Left and Right Primitive Rings, Artinian Collapse, and Endomorphism Separation

`PaperLib.RingTheory.SimpleRing.Primitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/Primitive.lean) · 27 public theorems · 3 definitions · 654 lines

This module develops the structure theory of left and right primitive unital rings, their equivalent ideal- and module-theoretic characterizations, their position in the noncommutative ring hierarchy, collapse theorems in the commutative and left Artinian settings, matrix Morita invariance, and the infinite-dimensional endomorphism ring separation witness:

- **Left and right primitive rings (`IsLeftPrimitiveRing`, `IsRightPrimitiveRing`)**: defined via existence of a universe-small faithful simple left module (resp. on `Rᵐᵒᵖ`), bridged to arbitrary universe faithful simple modules, primitive ideals (`Ideal.IsPrimitive`), maximal left ideals containing no nonzero two-sided ideal (`(∀ x : R, r * x ∈ M) → r = 0`), four-way `List.TFAE` equivalence `isLeftPrimitiveRing_tfae`, and quotient characterization `Ideal.Quotient.isLeftPrimitiveRing_iff_isPrimitive` / `TwoSidedIdeal.isLeftPrimitiveRing_quotient_iff_isPrimitive`.
- **Hierarchy and collapse theorems**: every simple unital ring is both left and right primitive; every left or right primitive ring is nontrivial, has zero Jacobson radical (`Ring.jacobson R = ⊥`), and is a prime ring (`IsPrimeRing R`); over a commutative ring, left primitivity, simplicity, and being a field coincide; over a left Artinian ring, left primitivity coincides with simplicity; and for any nonempty finite index type `n`, `Matrix n n R` is left primitive iff `R` is.
- **Infinite-dimensional endomorphism ring separation (`Module.End.finiteRankIdeal`)**: for any division ring `D` and non-finitely-generated left `D`-vector space `V` (instantiated concretely by `ℕ →₀ ℚ`), `V` is a faithful simple left `Module.End D V`-module making `Module.End D V` left primitive, whereas the finite-rank operators form a proper nonzero two-sided ideal (`Module.End.finiteRankIdeal D V ≠ ⊥` and `≠ ⊤`), proving `¬ IsSimpleRing (Module.End D V)`. Meanwhile `ℤ` is a prime ring with `Ring.jacobson ℤ = ⊥` that is not left primitive.

**Main declarations**

- `IsLeftPrimitiveRing`, `isLeftPrimitiveRing_iff`, `IsRightPrimitiveRing`, `isRightPrimitiveRing_iff`, `RingEquiv.isLeftPrimitiveRing_iff`, `RingEquiv.isRightPrimitiveRing_iff`.
- `isLeftPrimitiveRing_iff_isPrimitive_bot`, `isLeftPrimitiveRing_iff_exists_isMaximal_forall_mul_mem`, `IsLeftPrimitiveRing.of_faithful_simple_module`, `isLeftPrimitiveRing_iff_exists_faithful_simple_ulift`, `isLeftPrimitiveRing_tfae`, `Ideal.Quotient.isLeftPrimitiveRing_iff_isPrimitive`, `TwoSidedIdeal.isLeftPrimitiveRing_quotient_iff_isPrimitive`.
- `IsSimpleRing.instIsLeftPrimitiveRing`, `IsSimpleRing.instIsRightPrimitiveRing`, `IsLeftPrimitiveRing.instNontrivial`, `IsLeftPrimitiveRing.jacobson_eq_bot`, `IsLeftPrimitiveRing.instIsPrimeRing`, `IsRightPrimitiveRing.instNontrivial`, `IsRightPrimitiveRing.jacobson_eq_bot`, `IsRightPrimitiveRing.instIsPrimeRing`.
- `CommRing.isLeftPrimitiveRing_iff_isSimpleRing`, `CommRing.isLeftPrimitiveRing_iff_isField`, `IsArtinianRing.isLeftPrimitiveRing_iff_isSimpleRing`, `Matrix.isLeftPrimitiveRing_iff`.
- `Module.End.instIsLeftPrimitiveRing`, `Module.End.finiteRankIdeal`, `Module.End.finiteRankIdeal_ne_bot`, `Module.End.finiteRankIdeal_ne_top`, `Module.End.not_isSimpleRing_of_not_finite`, `Module.End.isLeftPrimitiveRing_and_not_isSimpleRing_finsupp_rat`, `Int.jacobson_eq_bot`, `Int.not_isLeftPrimitiveRing`, `Int.isPrimeRing_and_jacobson_eq_bot_and_not_isLeftPrimitiveRing`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Purely Infinite Simple Rings and $\mathrm{GE}$-Rings

`PaperLib.RingTheory.SimpleRing.PurelyInfinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/PurelyInfinite.lean) · 18 public theorems · 4 definitions · 631 lines

An associative unital ring `R` is a **$\mathrm{GE}$-ring** (`Ring.IsGERing R`, following P. M. Cohn) if for every matrix size `n ≥ 2`, the general linear group `GL (Fin n) R` is generated by its elementary subgroup `TauCeti.elementarySubgroup (Fin n) R` together with the diagonal torus `TauCeti.diagonalTorus R n`.

**Main declarations**

- `Ring.IsGERing`, `Ring.isGERing_def`, `Ring.isGERing_iff`, `Ring.IsGERing.of_ringEquiv`, `Ring.isGERing_iff_of_ringEquiv`: the $\mathrm{GE}$-ring property and ring-isomorphism invariance.
- `Ring.IsGERing.of_isLocalRing`, `Ring.isGERing_of_field`, `Ring.isGERing_rat`: every commutative local ring (and in particular every field) is a $\mathrm{GE}$-ring.
- `Ring.IsPurelyInfiniteSimple`, `Ring.isPurelyInfiniteSimple_iff`, `Ring.IsPurelyInfiniteSimple.of_ringEquiv`, `Ring.isPurelyInfiniteSimple_iff_of_ringEquiv`: unital purely infinite simple rings and ring-isomorphism invariance.
- `Ring.IsPurelyInfiniteSimple.twoSidedIdeal_eq_bot_or_top`, `Ring.IsPurelyInfiniteSimple.exists_nontrivial_idempotent`, `Ring.IsPurelyInfiniteSimple.exists_orthogonal_isometries`, `Ring.IsPurelyInfiniteSimple.infinite`: two-sided simplicity, existence of nontrivial idempotents and Cuntz--Toeplitz orthogonal isometries, and infinitude.
- `Ring.not_isPurelyInfiniteSimple_of_finite`, `Ring.not_isPurelyInfiniteSimple_of_divisionRing`: separation from finite rings and division rings.
- `Ring.isPurelyInfiniteSimple_leavittAlgebra`, `Ring.isPurelyInfiniteSimple_leavittAlgebra_rat`: for every field `K` and `2 ≤ d`, Leavitt's algebra `TauCeti.leavittAlgebra K d` ($L_K(1, d)$) is purely infinite simple.

**Sources**: [Ara, Goodearl & Pardo 2002](https://doi.org/10.1023/a:1016358107918), *K0 of Purely Infinite Simple Regular Rings*; [Ara 2004](https://doi.org/10.1090/s0002-9939-04-07369-1), *The exchange property for purely infinite simple rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### `GE`-Ring Property and `K₁` of Purely Infinite Simple Rings (Ara–Goodearl–Pardo)

`PaperLib.RingTheory.SimpleRing.PurelyInfiniteK1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/PurelyInfiniteK1.lean) · 13 public theorems · 4 definitions · 383 lines

For every purely infinite simple unital ring `R`, Theorem 2.4 of Ara, Goodearl, and Pardo (2002) establishes under standard Lean axioms two foundational matrix and `K`-theoretic properties:

1. `R` is a `GE`-ring (`Ring.IsGERing R`): for every `n ≥ 2`, `GL (Fin n) R` is generated by elementary transvections together with invertible diagonal matrices;
2. the canonical stabilization homomorphism `Rˣ →* K₁(R)` descends to a group isomorphism `Abelianization Rˣ ≃* TauCeti.AlgebraicK1 R` (`Rˣ / [Rˣ, Rˣ] ≅ K₁(R)`).

**Main definitions**

- `Ring.unitsAbelianizationToK1`: canonical homomorphism `Abelianization Rˣ →* AlgebraicK1 R` induced by `TauCeti.AlgebraicK1.ofUnits R`.
- `Ring.IsPurelyInfiniteSimple.unitsAbelianizationEquiv`: canonical group isomorphism `Abelianization Rˣ ≃* TauCeti.AlgebraicK1 R` for a purely infinite simple ring `R`.
- `Ring.unitsAbelianizationEquivLeavittAlgebra`: specialization of `unitsAbelianizationEquiv` to Leavitt's algebra `L_K(1, d)` (`d ≥ 2`).

**Main results**

- `Ring.unitsAbelianizationToK1_def`, `Ring.unitsAbelianizationToK1_of`: explicit unfolding and generator evaluation of `Ring.unitsAbelianizationToK1`.
- `Ring.IsPurelyInfiniteSimple.isGERing`: every purely infinite simple ring is a `GE`-ring (Ara–Goodearl–Pardo 2002, Theorem 2.4).
- `Ring.IsPurelyInfiniteSimple.bijective_unitsAbelianizationToK1`: `unitsAbelianizationToK1 R` is bijective for every purely infinite simple ring `R` (Ara–Goodearl–Pardo 2002, Theorem 2.4).
- `Ring.IsPurelyInfiniteSimple.unitsAbelianizationEquiv_of`, `Ring.IsPurelyInfiniteSimple.unitsAbelianizationEquiv_symm_ofUnits`, `Ring.IsPurelyInfiniteSimple.surjective_ofUnits`, `Ring.IsPurelyInfiniteSimple.ker_ofUnits_eq_commutator`, `Ring.isGERing_leavittAlgebra`, `Ring.unitsAbelianizationEquivLeavittAlgebra_of`: consequences for general purely infinite simple rings and Leavitt's algebra `L_K(1, d)` (`d ≥ 2`).
- `Ring.bijective_unitsAbelianizationToK1_of_isLocalRing`, `Ring.isGERing_and_bijective_unitsAbelianizationToK1_and_not_isPurelyInfiniteSimple_rat`, `Ring.isSimpleRing_and_not_injective_unitsAbelianizationToK1_matrix_two_zmod_two`: base-case, converse-sharpness, and hypothesis-sharpness counterexamples under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Ara-Goodearl-Pardo (2002) Theorem 2.4 establishing the GE-ring property and R^x / [R^x, R^x] ~=* K_1(R) for all purely infinite simple unital rings, alongside determinant K_1 bijectivity over commutative local rings. (5 declarations; Ara, Goodearl & Pardo 2002; Weibel 2013)
- *theorem, narrower than source* — Generator-evaluation simp lemmas, specialization of Ara-Goodearl-Pardo Theorem 2.4 to Leavitt algebras L_K(1, d) (d >= 2), and converse/hypothesis-sharpness examples (Q and M_2(F_2)). (8 declarations; Ara, Goodearl & Pardo 2002; Weibel 2013)

**Sources**: [Ara, Goodearl & Pardo 2002](https://doi.org/10.1023/a:1016358107918), *K0 of Purely Infinite Simple Regular Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*


### Whitehead Commutator Kernel and Unit Abelianization Isomorphism for Purely Infinite Simple Rings

`PaperLib.RingTheory.SimpleRing.WhiteheadKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleRing/WhiteheadKernel.lean) · 2 public theorems · 3 definitions · 1,174 lines

For any unital purely infinite simple ring `R`, this module proves under standard Lean axioms the second half of Theorem 2.4 of Ara, Goodearl, and Pardo (2002): the kernel of the `1 × 1` unit stabilization homomorphism `TauCeti.AlgebraicK1.ofUnits R : Rˣ →* K₁(R)` coincides with the commutator subgroup `commutator Rˣ`, and hence the induced homomorphism `Group.Abelianization.lift (TauCeti.AlgebraicK1.ofUnits R) : Abelianization Rˣ →* K₁(R)` is bijective.

**Main results**

- `PaperLib.Ring.IsPurelyInfiniteSimple.ker_ofUnits_eq_commutator`: the kernel of `TauCeti.AlgebraicK1.ofUnits R` equals `commutator Rˣ`.
- `PaperLib.Ring.IsPurelyInfiniteSimple.bijective_lift_ofUnits`: the canonical homomorphism `Group.Abelianization Rˣ →* TauCeti.AlgebraicK1 R` is bijective.

**Literature-linked results**

- *theorem, exact match* — Second conclusion of Ara-Goodearl-Pardo (2002) Theorem 2.4: for any unital purely infinite simple ring R, ker(R^x -> K_1(R)) = [R^x, R^x], so the induced map R^x / [R^x, R^x] -> K_1(R) is bijective. (2 declarations; Ara, Goodearl & Pardo 2002; Weibel 2013)

**Sources**: [Ara, Goodearl & Pardo 2002](https://doi.org/10.1023/a:1016358107918), *K0 of Purely Infinite Simple Regular Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*


