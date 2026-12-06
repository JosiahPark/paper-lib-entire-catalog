# Matrix Ring

Area `PaperLib.RingTheory.MatrixRing` of DeepMind's PaperLib: 12 modules, 458 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FittingIdealsMcCoyRank/FittingRankNullity` | 50 | Minor Ideals of Matrix Presentations, Block Stabilization, and McCoy Rank |
| `FormalMatrix/BlockStructure` | 48 | Block Canonical Form and Multiplier Structure for `(01)`- and `(s1)`-Formal Matrix Rings |
| `FormalMatrix/Defs` | 68 | Formal Matrix Rings over a Ring |
| `FormalMatrix/IndecomposableProd` | 16 | Indecomposable Rings, Products, and Matrix-Size Invariance |
| `FormalMatrix/Isomorphism` | 9 | Isomorphism Classification of `(01)`- and `(s1)`-Formal Matrix Rings |
| `FormalMatrix/PrimeRadical` | 30 | Prime Radicals of `(01)`- and `(s1)`-Formal Matrix Rings |
| `GeneralizedMatrixRing/Basic` | 92 | Generalized Matrix Pairings, Associativity, Block Calculus, and Realizations |
| `GeneralizedMatrixRing/Center` | 25 | Faithfulness, Centers, Connecting Isomorphisms, and Annihilators of Generalized Matrix Rings |
| `JordanMatrix/CentralSplitting` | 4 | Jacobson–Rickart Central Splitting for Jordan Homomorphisms of Matrix Algebras |
| `JordanMatrix/IdempotentMap` | 5 | Idempotent Characterization in Matrix Algebras and Brešar–Šemrl Theorem |
| `KrasnerMNHyperringInterop/SubhyperringBridge` | 68 | Interoperability Bridge: $n$-ary Hyperring Morphisms, Subhyperrings, and Quotients |
| `MoritaAmitsurLevitzki/MoritaAmitsurLevitzki` | 43 | Matrix Ideal Lattice, Center, Morita Invariance, and the Amitsur–Levitzki Theorem |

### Minor Ideals of Matrix Presentations, Block Stabilization, and McCoy Rank

`PaperLib.RingTheory.MatrixRing.FittingIdealsMcCoyRank.FittingRankNullity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/FittingIdealsMcCoyRank/FittingRankNullity.lean) · 50 public theorems · 1 definitions · 1,070 lines

Flags: 1 formalization caveat

This module extends canonical `Submodule.minorsIdeal` (`(LinearMap.range A.mulVecLin).minorsIdeal k`) and `TauCeti.fittingIdeal` over arbitrary commutative rings (proved under standard Lean axioms), developing elementary matrix and block stabilization moves, presentation independence, base-change annihilator bounds, constant-rank projective refinements, and McCoy's classical annihilator-based rank-nullity theory.

**Main definitions**

- `PaperLib.Matrix.mccoyRank`: the classical annihilator-based McCoy rank of a finite matrix over an arbitrary commutative ring (distinct from the unit-minor rank `Matrix.mcCoyRank` in `PaperLib.InformationTheory.Coding.FrobeniusDual`).

**Main results**

- `PaperLib.Matrix.minorsIdeal_range_transpose`, `PaperLib.Matrix.minorsIdeal_range_map`, `PaperLib.Matrix.minorsIdeal_range_submatrix_le`, `PaperLib.Matrix.minorsIdeal_range_submatrix_equiv`, `PaperLib.Matrix.minorsIdeal_range_reindex`, `PaperLib.Matrix.minorsIdeal_range_eq_bot_of_card_lt_left`, `PaperLib.Matrix.minorsIdeal_range_eq_bot_of_card_lt_right`, `PaperLib.Matrix.minorsIdeal_range_zero`, `PaperLib.Matrix.minorsIdeal_range_one`: functorial, dimension-vanishing, and basic evaluations of matrix minor ideals.
- `PaperLib.Matrix.minorsIdeal_range_mul_le_left`, `PaperLib.Matrix.minorsIdeal_range_mul_le_right`, `PaperLib.Matrix.minorsIdeal_range_mul_units_left`, `PaperLib.Matrix.minorsIdeal_range_mul_units_right`, `PaperLib.Matrix.minorsIdeal_range_units_mul_mul`, `PaperLib.Matrix.minorsIdeal_range_swap_mul`, `PaperLib.Matrix.minorsIdeal_range_mul_swap`, `PaperLib.Matrix.minorsIdeal_range_submatrix_swap_left`, `PaperLib.Matrix.minorsIdeal_range_submatrix_swap_right`, `PaperLib.Matrix.minorsIdeal_range_rowScale_mul`, `PaperLib.Matrix.minorsIdeal_range_mul_rowScale`, `PaperLib.Matrix.minorsIdeal_range_transvection_mul`, `PaperLib.Matrix.minorsIdeal_range_mul_transvection`: rectangular Cauchy–Binet shrinkage and invariance under `GL`, swaps, unit scalings, and transvections.
- `PaperLib.Matrix.minorsIdeal_range_fromBlocks_one`, `PaperLib.Matrix.minorsIdeal_range_fromBlocks_upper_one`, `PaperLib.Matrix.minorsIdeal_range_fromBlocks_lower_one`, `PaperLib.Matrix.minorsIdeal_range_independentOfPresentation`: block stabilization and presentation independence of determinantal Fitting ideals.
- `PaperLib.Module.fittingIdeal_baseChange_annihilatorBounds`, `PaperLib.Module.projective_and_rankAtStalk_eq_iff_fittingIdeal_of_pos`, `PaperLib.Module.projective_and_rankAtStalk_zero_iff_fittingIdeal`: base-change annihilator sandwich bounds and sharp positive-rank / zero-rank constant-rank projective characterizations.
- `PaperLib.Matrix.le_mccoyRank_iff`, `PaperLib.Matrix.mccoyRank_eq_iff`, `PaperLib.Matrix.mccoyRank_eq_iff_injective`, `PaperLib.Matrix.mccoyRank_eq_left_iff_vecMul_injective`, `PaperLib.Matrix.mccoyRank_eq_rank`: threshold characterization, McCoy injectivity criteria, `GL`/transpose/submultiplicativity invariance, and field rank coincidence.

**Sources**: [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [McCoy 1942](https://doi.org/10.1080/00029890.1942.11991226), *Remarks on Divisors of Zero*; [Fitting 1936](https://openalex.org/W2297449762), *Die Determinantenideale eines Moduls*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Block Canonical Form and Multiplier Structure for `(01)`- and `(s1)`-Formal Matrix Rings

`PaperLib.RingTheory.MatrixRing.FormalMatrix.BlockStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/FormalMatrix/BlockStructure.lean) · 48 public theorems · 10 definitions · 1,419 lines

This module develops the block-partition, canonical-form, realization, and cyclic-order classification theory for `(01)`- and `(s1)`-formal matrix rings over a unital associative ring `R`, building on `PaperLib.RingTheory.MatrixRing.FormalMatrix.Defs`:

1. **`(01)`-multiplier trichotomy, principal equivalence relation, and canonical form**: For any `(01)`-multiplier family `s`, any three pairwise distinct indices satisfy the `(1,1,1)` / `(1,0,0)` / `(0,0,0)` trichotomy (`PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.principal_trichotomy`), so `s.principalMatrix` satisfies `PaperLib.Matrix.IsPrincipalMultiplier`. Every abstract principal multiplier matrix induces an equivalence relation `T i j = 1` (`PaperLib.Matrix.IsPrincipalMultiplier.rel_equivalence`) and can be permuted into block-diagonal canonical form (`PaperLib.Matrix.IsBlockCanonicalForm`, `PaperLib.Matrix.IsPrincipalMultiplier.exists_perm_isBlockCanonicalForm`), unique up to block permutation (`PaperLib.Matrix.SameCanonicalForm`, `PaperLib.Matrix.IsBlockCanonicalForm.unique_blocks`).
2. **`K₀` realization**: Every abstract principal multiplier matrix `T` is realized by an explicit `K₀`-form `(01)`-multiplier family `PaperLib.Matrix.IsPrincipalMultiplier.kZeroMultipliers`, and two `K₀`-form `(01)`-multiplier families with equal principal matrices coincide (`PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.eq_of_isFormKZero_of_principalMatrix_eq`).
3. **`(s1)`-multiplier structure and cyclic-order classification**: For any `(s1)`-multiplier family `s` with parameter `c`, the relation `s i j i = 1` is an equivalence relation (`PaperLib.Ring.FormalMatrixMultipliers.IsSOne.rel_equivalence`) compatible with all three indices (`coeff_congr`), yielding `IsSOne.exists_perm_isBlockCanonicalForm`. We construct the universal ordered-block multiplier family `PaperLib.Ring.FormalMatrixMultipliers.ofBlockOrder`, show that every `(s1)`-family arises from a linear order on its block quotient (`IsSOne.exists_linearOrder_eq_ofBlockOrder`), and prove that preserving the immediate cyclic successor characterizes cyclic-triple preservation on finite blocks (`PaperLib.Ring.FormalMatrixMultipliers.isCyclicTriple_preserved_of_cycSucc`).

**Main declarations**

- `PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.principal_trichotomy`, `PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.isPrincipalMultiplier`, `PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.eq_of_isFormKZero_of_principalMatrix_eq`.
- `PaperLib.Matrix.IsPrincipalMultiplier.rel_equivalence`, `PaperLib.Matrix.IsPrincipalMultiplier.kZeroMultipliers`, `PaperLib.Matrix.IsBlockCanonicalForm`, `PaperLib.Matrix.SameCanonicalForm`, `PaperLib.Matrix.IsPrincipalMultiplier.exists_perm_isBlockCanonicalForm`, `PaperLib.Matrix.IsBlockCanonicalForm.unique_blocks`, `PaperLib.Matrix.sameCanonicalForm_iff_exists_perm`.
- `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.rel_equivalence`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.coeff_congr`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.cyclic_shift`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.mul_swap_eq`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.blockCoeff`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.exists_perm_isBlockCanonicalForm`.
- `PaperLib.Ring.FormalMatrixMultipliers.IsCyclicTriple`, `PaperLib.Ring.FormalMatrixMultipliers.ofBlockOrder`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne.exists_linearOrder_eq_ofBlockOrder`, `PaperLib.Ring.FormalMatrixMultipliers.isCyclicTriple_preserved_of_cycSucc`.

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Tang & Zhou 2013](https://doi.org/10.1016/j.laa.2013.02.019), *A class of formal matrix rings*; [Krylov & Tuganbaev 2010](https://doi.org/10.1007/s10958-010-0133-5), *Modules over formal matrix rings*


### Formal Matrix Rings over a Ring

`PaperLib.RingTheory.MatrixRing.FormalMatrix.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/FormalMatrix/Defs.lean) · 68 public theorems · 15 definitions · 812 lines

Given a finite index type `ι`, a unital associative ring `R`, and a *multiplier family* `s : ι → ι → ι → R` of central elements of `R` satisfying `s i i k = 1 = s i k k` and `s i j k * s i k l = s i j l * s j k l`, the formal matrix ring `PaperLib.Ring.MultiplierFormalMatrix s` equips `Matrix ι ι R` with entrywise addition and twisted multiplication `(A * B) i j = ∑ k, s i k j * (A i k * B k j)`.

**Main declarations**

- `PaperLib.Ring.FormalMatrixMultipliers`: central multiplier families satisfying the unit and cocycle axioms.
- `PaperLib.Ring.FormalMatrixMultipliers.principalMatrix`, `PaperLib.Ring.FormalMatrixMultipliers.sliceMatrix`: the principal multiplier matrix `(s i j i)` and slice matrices `(s i k j)`.
- `PaperLib.Ring.FormalMatrixMultipliers.ones`, `PaperLib.Ring.FormalMatrixMultipliers.reindex`: the trivial unit-multiplier family and index reindexing.
- `PaperLib.Ring.MultiplierFormalMatrix`, `PaperLib.Ring.MultiplierFormalMatrix.instRing`: the formal matrix ring `M(ι, R, s)`.
- `PaperLib.Ring.MultiplierFormalMatrix.single`, `PaperLib.Ring.MultiplierFormalMatrix.reindexRingEquiv`, `PaperLib.Ring.MultiplierFormalMatrix.onesRingEquiv`: matrix units, permutation ring isomorphisms, and identification with `Matrix ι ι R` when all multipliers equal `1`.
- `PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne`, `PaperLib.Ring.FormalMatrixMultipliers.IsFormKZero`, `PaperLib.Ring.FormalMatrixMultipliers.IsSOne`, `PaperLib.Matrix.IsPrincipalMultiplier`: structural classes of formal matrix multipliers and abstract principal multiplier matrices.

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Krylov & Tuganbaev 2010](https://doi.org/10.1007/s10958-010-0133-5), *Modules over formal matrix rings*; [Tang & Zhou 2013](https://doi.org/10.1016/j.laa.2013.02.019), *A class of formal matrix rings*


### Indecomposable Rings, Products, and Matrix-Size Invariance

`PaperLib.RingTheory.MatrixRing.FormalMatrix.IndecomposableProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/FormalMatrix/IndecomposableProd.lean) · 16 public theorems · 11 definitions · 1,015 lines

This module develops two foundational tools for decomposing rings into products of matrix rings:

1. **Centrally indecomposable rings and their arbitrary direct products**: A ring `S` is *indecomposable* (`PaperLib.Ring.IsIndecomposable S`) if it is nontrivial and its only central idempotents are `0` and `1` (`TauCeti.centralIdempotents S = {0, 1}`). Matrix rings over nonempty finite index types preserve indecomposability (`PaperLib.Ring.isIndecomposable_matrix_iff`), and any ring isomorphism between arbitrary products of indecomposable rings acts coordinatewise through an equivalence of index sets and matched factor isomorphisms (`PaperLib.RingEquiv.exists_equiv_factors_of_isIndecomposable`).
2. **The `(n, m)`-condition (`PaperLib.Ring.IsMatrixSizeInvariant`)**: A semiring `R` satisfies matrix-size invariance if `Matrix (Fin n) (Fin n) R ≃+* Matrix (Fin m) (Fin m) R` for positive `n, m` forces `m = n`. We prove that nontrivial commutative rings, noncommutative local rings, and left or right principal ideal domains all satisfy matrix-size invariance.

**Main declarations**

- `PaperLib.Ring.IsIndecomposable`, `PaperLib.Ring.isIndecomposable_iff`, `PaperLib.Ring.isIndecomposable_matrix_iff`.
- `PaperLib.RingEquiv.exists_equiv_factors_of_isIndecomposable`, `PaperLib.RingEquiv.card_eq_of_pi_of_isIndecomposable`, `PaperLib.RingEquiv.blocks_unique_of_isIndecomposable_of_isMatrixSizeInvariant`.
- `PaperLib.Ring.IsMatrixSizeInvariant`, `PaperLib.Ring.isMatrixSizeInvariant_iff`, `PaperLib.Ring.isMatrixSizeInvariant_of_commRing`, `PaperLib.Ring.isMatrixSizeInvariant_of_isLocalRing`, `PaperLib.Ring.isMatrixSizeInvariant_of_isPrincipalIdealRing`, `PaperLib.Ring.isMatrixSizeInvariant_of_isPrincipalIdealRing_op`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Krylov 2008](https://doi.org/10.1007/s10469-008-9016-y), *Isomorphism of generalized matrix rings*


### Isomorphism Classification of `(01)`- and `(s1)`-Formal Matrix Rings

`PaperLib.RingTheory.MatrixRing.FormalMatrix.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/FormalMatrix/Isomorphism.lean) · 9 public theorems · 1 definitions · 773 lines

This module establishes the isomorphism classifications for `(01)`- and `(s1)`-formal matrix rings over a unital associative ring `R`, building on `PaperLib.RingTheory.MatrixRing.FormalMatrix.PrimeRadical`:

1. **Isomorphism classification of `(01)`-formal matrix rings**: When `R ⧸ P(R)` is indecomposable and satisfies the `(n, m)`-condition, we prove that `K₁ ⧸ P(K₁) ≃+* K₂ ⧸ P(K₂)` iff `S` and `T` share the same `(0, 1)`-canonical form (`PaperLib.Ring.MultiplierFormalMatrix.quotient_primeRadical_ringEquiv_iff_sameCanonicalForm`), `K₁ ≃+* K₂` implies matched canonical forms (`PaperLib.Ring.MultiplierFormalMatrix.sameCanonicalForm_of_ringEquiv`), and matched canonical forms suffice for `K₀`-form rings over any ring `R` (`PaperLib.Ring.MultiplierFormalMatrix.ringEquiv_of_isFormKZero_of_sameCanonicalForm`).
2. **`P(K)²` invariant and cyclic-order classification of `(s1)`-formal matrix rings**: For an `(s1)`-formal matrix ring with `c ∈ P(R)`, the `P(K)²` block-product condition between distinct blocks `u ≠ w` characterizes the existence of an intermediate block `v` with `hs.blockCoeff u v w = 1` (`PaperLib.Ring.MultiplierFormalMatrix.blockIdem_mul_primeRadical_sq_iff`). Combined with cyclic recovery from `BlockStructure`, we prove the sharp classification `Nonempty (MultiplierFormalMatrix s₁ ≃+* MultiplierFormalMatrix s₂) ↔ ∃ τ, s₂.reindex τ = s₁` (`PaperLib.Ring.MultiplierFormalMatrix.ringEquiv_iff_exists_perm_of_isSOne`), necessity of matched `(c, 1)`-canonical forms (`PaperLib.Ring.MultiplierFormalMatrix.sameCanonicalForm_of_ringEquiv_of_isSOne`), and sufficiency when there are at most two diagonal blocks (`PaperLib.Ring.MultiplierFormalMatrix.ringEquiv_of_sameCanonicalForm_of_isSOne_of_card_le_two`).

**Main declarations**

- `PaperLib.Ring.MultiplierFormalMatrix.sameCanonicalForm_of_quotient_primeRadical_ringEquiv`, `PaperLib.Ring.MultiplierFormalMatrix.quotient_primeRadical_ringEquiv_of_sameCanonicalForm`, `PaperLib.Ring.MultiplierFormalMatrix.quotient_primeRadical_ringEquiv_iff_sameCanonicalForm`, `PaperLib.Ring.MultiplierFormalMatrix.sameCanonicalForm_of_ringEquiv`, `PaperLib.Ring.MultiplierFormalMatrix.ringEquiv_of_isFormKZero_of_sameCanonicalForm`.
- `PaperLib.Ring.MultiplierFormalMatrix.blockIdem`, `PaperLib.Ring.MultiplierFormalMatrix.blockIdem_mul_primeRadical_sq_iff`, `PaperLib.Ring.MultiplierFormalMatrix.ringEquiv_iff_exists_perm_of_isSOne`, `PaperLib.Ring.MultiplierFormalMatrix.sameCanonicalForm_of_ringEquiv_of_isSOne`, `PaperLib.Ring.MultiplierFormalMatrix.ringEquiv_of_sameCanonicalForm_of_isSOne_of_card_le_two`.

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Krylov 2008](https://doi.org/10.1007/s10469-008-9016-y), *Isomorphism of generalized matrix rings*; [Tang & Zhou 2013](https://doi.org/10.1016/j.laa.2013.02.019), *A class of formal matrix rings*


### Prime Radicals of `(01)`- and `(s1)`-Formal Matrix Rings

`PaperLib.RingTheory.MatrixRing.FormalMatrix.PrimeRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/FormalMatrix/PrimeRadical.lean) · 30 public theorems · 16 definitions · 1,107 lines

This module computes the Baer–McCoy prime radical `(⊥ : TwoSidedIdeal (MultiplierFormalMatrix s)).primeRadical` for `(01)`- and `(s1)`-formal matrix rings over an arbitrary unital associative ring `R` and establishes the block-matrix quotient decomposition of `MultiplierFormalMatrix s ⧸ P(K)`:

1. **General prime-radical kernel and quotient compatibility**: For any multiplier family `s` over `[Ring R]` and finite `[Fintype ι]`, the entrywise ideal `PaperLib.Ring.MultiplierFormalMatrix.entrywiseIdeal s (⊥ : TwoSidedIdeal R).primeRadical` is contained in `(⊥ : TwoSidedIdeal (MultiplierFormalMatrix s)).primeRadical` (`PaperLib.Ring.MultiplierFormalMatrix.entrywiseIdeal_primeRadical_le`), and surjective ring homomorphisms whose kernel lies in `(⊥ : TwoSidedIdeal A).primeRadical` pull back `(⊥).primeRadical` strictly (`PaperLib.TwoSidedIdeal.primeRadical_bot_eq_comap_of_surjective`).
2. **`(01)`-prime radical and block-matrix quotient**: Over a semiprime ring `R'`, the prime radical of `MultiplierFormalMatrix s'` for a `(01)`-multiplier family `s'` equals `PaperLib.Ring.MultiplierFormalMatrix.offBlockIdeal hs'` (`PaperLib.Ring.MultiplierFormalMatrix.primeRadical_bot_eq_offBlockIdeal`), proved via semiprimality of the block-diagonal quotient `PaperLib.Ring.MultiplierFormalMatrix.quotientOffBlockIdealEquiv` and nilpotence `PaperLib.Ring.MultiplierFormalMatrix.offBlockIdeal_pow_card_add_one_eq_bot`. Descending along `R →+* R ⧸ P(R)` yields `PaperLib.Ring.MultiplierFormalMatrix.mem_primeRadical_bot_iff_of_reduce`, `PaperLib.Ring.MultiplierFormalMatrix.mem_primeRadical_bot_iff_of_isZeroOne`, `PaperLib.Ring.MultiplierFormalMatrix.mem_primeRadical_bot_iff_of_isSOne`, and the product-of-matrix-rings quotient isomorphism `PaperLib.Ring.MultiplierFormalMatrix.quotientPrimeRadicalEquivPiMatrixOfSetoid`.

**Main declarations**

- `PaperLib.TwoSidedIdeal.primeRadical_map_ringEquiv`, `PaperLib.TwoSidedIdeal.primeRadical_bot_eq_comap_of_surjective`, `PaperLib.RingEquiv.primeRadicalQuotientEquiv`, `PaperLib.Ring.isSemiprimeRing_pi`.
- `PaperLib.Ring.FormalMatrixMultipliers.map`, `PaperLib.Ring.FormalMatrixMultipliers.mapOfSurjective`, `PaperLib.Ring.MultiplierFormalMatrix.mapRingHom`, `PaperLib.Ring.MultiplierFormalMatrix.entrywiseIdeal`, `PaperLib.Ring.MultiplierFormalMatrix.entrywiseIdeal_primeRadical_le`.
- `PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.setoid`, `PaperLib.Ring.FormalMatrixMultipliers.IsZeroOne.coeff_congr`, `PaperLib.Ring.MultiplierFormalMatrix.offBlockIdeal`, `PaperLib.Ring.MultiplierFormalMatrix.quotientOffBlockIdealEquiv`, `PaperLib.Ring.MultiplierFormalMatrix.offBlockIdeal_pow_card_add_one_eq_bot`, `PaperLib.Ring.MultiplierFormalMatrix.primeRadical_bot_eq_offBlockIdeal`.
- `PaperLib.Ring.MultiplierFormalMatrix.mem_primeRadical_bot_iff_of_reduce`, `PaperLib.Ring.MultiplierFormalMatrix.mem_primeRadical_bot_iff_of_isZeroOne`, `PaperLib.Ring.MultiplierFormalMatrix.mem_primeRadical_bot_iff_of_isSOne`, `PaperLib.Ring.MultiplierFormalMatrix.quotientPrimeRadicalEquivPiMatrixOfSetoid`.

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Tang & Zhou 2013](https://doi.org/10.1016/j.laa.2013.02.019), *A class of formal matrix rings*


### Generalized Matrix Pairings, Associativity, Block Calculus, and Realizations

`PaperLib.RingTheory.MatrixRing.GeneralizedMatrixRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/GeneralizedMatrixRing/Basic.lean) · 92 public theorems · 27 definitions · 1,220 lines

This module develops generalized matrix rings over arbitrary (possibly non-unital) associative diagonal rings $R_i = M_{ii}$ and abelian groups $M_{ij}$ ($i \neq j$):

1. Generalized matrix prepairings (`PaperLib.Ring.GeneralizedMatrixPrepairing`), their non-associative matrix rings (`PaperLib.Ring.GeneralizedMatrixPrepairing.NonAssocMatrixRing`), and the exact equivalence showing that matrix multiplication is associative if and only if the underlying pairings satisfy $(a \circ b) \circ c = a \circ (b \circ c)$ across all index quadruples (`PaperLib.Ring.GeneralizedMatrixPrepairing.nonAssocMatrixRing_mul_assoc_iff`).
2. Associative generalized matrix pairings (`PaperLib.Ring.GeneralizedMatrixPairing`), their associative non-unital matrix rings (`PaperLib.Ring.GeneralizedMatrixPairing.MatrixRing`), and unitality (`PaperLib.Ring.GeneralizedMatrixPairing.IsUnital`, `PaperLib.Ring.GeneralizedMatrixPairing.MatrixRing.instRing`).
3. Elementary block embeddings `single` ($\mathfrak{G}_{ij}$), block subgroups `blockAddSubgroup`, diagonal subring `diagSubring`, off-diagonal subgroup `offDiagAddSubgroup`, the canonical decomposition $x = x_{\mathrm{diag}} + x_{\mathrm{off}}$, and `single` laws.
4. Concrete realizations: square matrices $M_\iota(R)$ via `PaperLib.Ring.GeneralizedMatrixPairing.ofMatrix` (`matrixRingEquivMatrix`) and $2 \times 2$ Morita context algebras via `PaperLib.Ring.GeneralizedMatrixPairing.ofMoritaPairing` (`matrixRingEquivMorita`).

**Main definitions**

- `PaperLib.Ring.GeneralizedMatrixPrepairing`, `PaperLib.Ring.GeneralizedMatrixPrepairing.NonAssocMatrixRing`
- `PaperLib.Ring.GeneralizedMatrixPairing`, `PaperLib.Ring.GeneralizedMatrixPairing.MatrixRing`, `PaperLib.Ring.GeneralizedMatrixPairing.IsUnital`
- `PaperLib.Ring.GeneralizedMatrixPairing.single`, `PaperLib.Ring.GeneralizedMatrixPairing.blockAddSubgroup`, `PaperLib.Ring.GeneralizedMatrixPairing.diag`, `PaperLib.Ring.GeneralizedMatrixPairing.diagSubring`, `PaperLib.Ring.GeneralizedMatrixPairing.offDiagAddSubgroup`, `PaperLib.Ring.GeneralizedMatrixPairing.diagPart`, `PaperLib.Ring.GeneralizedMatrixPairing.offDiagPart`
- `PaperLib.Ring.GeneralizedMatrixPairing.ofMatrix`, `PaperLib.Ring.GeneralizedMatrixPairing.matrixRingEquivMatrix`, `PaperLib.Ring.GeneralizedMatrixPairing.MoritaBlock`, `PaperLib.Ring.GeneralizedMatrixPairing.ofMoritaPairing`, `PaperLib.Ring.GeneralizedMatrixPairing.matrixRingEquivMorita`

**Main results**

- `PaperLib.Ring.GeneralizedMatrixPrepairing.nonAssocMatrixRing_mul_assoc_iff`
- `PaperLib.Ring.GeneralizedMatrixPairing.single_mul_mul_single`
- `PaperLib.Ring.GeneralizedMatrixPairing.diagPart_add_offDiagPart`

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Amitsur 1971](https://doi.org/10.1016/0021-8693(71)90034-2), *Rings of quotients and Morita contexts*; [Sands 1973](https://doi.org/10.1016/0021-8693(73)90143-9), *Radicals and Morita contexts*


### Faithfulness, Centers, Connecting Isomorphisms, and Annihilators of Generalized Matrix Rings

`PaperLib.RingTheory.MatrixRing.GeneralizedMatrixRing.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/GeneralizedMatrixRing/Center.lean) · 25 public theorems · 9 definitions · 584 lines

This module develops the center and annihilator theory of faithful generalized matrix pairings `PaperLib.Ring.GeneralizedMatrixPairing`:

1. Faithfulness (`PaperLib.Ring.GeneralizedMatrixPairing.IsFaithful`) requiring left/right faithfulness and absence of two-sidedly annihilated off-diagonal elements.
2. Automatic one-sided diagonal cancellation over nontrivial index types (`IsFaithful.eq_zero_of_mul_left_diag`, `IsFaithful.eq_zero_of_mul_right_diag`).
3. Characterization of `NonUnitalSubring.center P.MatrixRing` (`mem_center_iff`), diagonal center inclusions (`center_entry_mem_center`, `centerProj_le_center`), and the canonical connecting ring isomorphisms `PaperLib.Ring.GeneralizedMatrixPairing.tau` (`tau_mul_left`, `tau_unique`).
4. Triviality of total left and right annihilators (`leftAnnihilator_univ_eq_bot`, `rightAnnihilator_univ_eq_bot`).
5. Faithful and non-faithful witnesses: `M_ι(R)`, the non-unital matrix ring `M_ι(2ℤ)`, the asymmetric Morita pairing `twoIntMoritaPairing`, and the upper-triangular negative witness `upperTriangular2IntPairing`.

**Main definitions**

- `PaperLib.Ring.GeneralizedMatrixPairing.IsFaithful`
- `PaperLib.Ring.GeneralizedMatrixPairing.centerDiagProjHom`, `PaperLib.Ring.GeneralizedMatrixPairing.centerProj`, `PaperLib.Ring.GeneralizedMatrixPairing.centerDiagProjEquiv`, `PaperLib.Ring.GeneralizedMatrixPairing.tau`
- `PaperLib.Ring.GeneralizedMatrixPairing.upperTriangular2IntPairing`

**Main results**

- `PaperLib.Ring.GeneralizedMatrixPairing.IsFaithful.eq_zero_of_mul_left_diag`, `PaperLib.Ring.GeneralizedMatrixPairing.IsFaithful.eq_zero_of_mul_right_diag`
- `PaperLib.Ring.GeneralizedMatrixPairing.mem_center_iff`, `PaperLib.Ring.GeneralizedMatrixPairing.center_entry_mem_center`, `PaperLib.Ring.GeneralizedMatrixPairing.tau_mul_left`, `PaperLib.Ring.GeneralizedMatrixPairing.tau_unique`
- `PaperLib.Ring.GeneralizedMatrixPairing.eq_zero_of_mul_right_eq_zero`, `PaperLib.Ring.GeneralizedMatrixPairing.eq_zero_of_mul_left_eq_zero`, `PaperLib.Ring.GeneralizedMatrixPairing.leftAnnihilator_univ_eq_bot`, `PaperLib.Ring.GeneralizedMatrixPairing.rightAnnihilator_univ_eq_bot`
- `PaperLib.Ring.GeneralizedMatrixPairing.isFaithful_ofMatrix`, `PaperLib.Ring.GeneralizedMatrixPairing.isFaithful_ofMatrix_evenInt`, `PaperLib.Ring.GeneralizedMatrixPairing.isFaithful_ofMoritaPairing_twoIntMoritaPairing`, `PaperLib.Ring.GeneralizedMatrixPairing.centerProj_twoIntMoritaPairing_false`, `PaperLib.Ring.GeneralizedMatrixPairing.tau_twoIntMoritaPairing`, `PaperLib.Ring.GeneralizedMatrixPairing.not_isFaithful_upperTriangular2IntPairing`

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Krylov 2008](https://doi.org/10.1007/s10469-008-9016-y), *Isomorphism of generalized matrix rings*; [Amitsur 1971](https://doi.org/10.1016/0021-8693(71)90034-2), *Rings of quotients and Morita contexts*


### Jacobson–Rickart Central Splitting for Jordan Homomorphisms of Matrix Algebras

`PaperLib.RingTheory.MatrixRing.JordanMatrix.CentralSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/JordanMatrix/CentralSplitting.lean) · 4 public theorems · 3 definitions · 1,208 lines

Proves the Jacobson–Rickart central splitting theorem (1950) for Jordan ring homomorphisms on matrix rings and algebras containing a system of matrix units `e : I → I → A`:

1. Relative to any system of matrix units `e : I → I → A` (`2 ≤ Fintype.card I`) in an associative unital ring `A`, if `B` is additively `2`-torsion-free (`∀ x : B, (2 : ℕ) • x = 0 → x = 0`), then every Jordan ring homomorphism `φ : A → B` into an associative unital ring `B` decomposes along orthogonal idempotents `e₁, e₂ : B` summing to `1` and commuting with `φ A`, such that `a ↦ φ a * e₁` is multiplicative and `a ↦ φ a * e₂` is anti-multiplicative.
2. More generally, the matrix-unit splitting operates uniformly whenever the diagonal corner cross-products `(φ (e t t) * φ (e r t) * φ (e r r)) * φ z * (φ (e r r) * φ (e r t) * φ (e t t))` and `(φ (e t t) * φ (e t r) * φ (e r r)) * φ z * (φ (e r r) * φ (e t r) * φ (e t t))` vanish for `e r r * z * e r r = z`. In particular, for any `F`-linear Jordan ring homomorphism `φ : Matrix n n F →ₗ[F] B` over **any** commutative ring `F` (in arbitrary characteristic, including `ZMod 2`) and any finite index type `n` (including `IsEmpty n` and `Fintype.card n = 1`), `φ` splits unconditionally along orthogonal idempotents `e₁, e₂ : B` (`e₁ + e₂ = 1`, commuting with `φ A`) into an `F`-algebra homomorphism `φ₁ : Matrix n n F →ₐ[F] he₁.Corner` and an `F`-algebra anti-homomorphism `φ₂ : Matrix n n F →ₐ[F] (he₂.Corner)ᵐᵒᵖ` satisfying `φ A = (φ₁ A : B) + ((φ₂ A).unop : B)`.
3. Positive witness on `M₂(ℚ) → M₂(ℚ) × M₂(ℚ)` with both components nonzero (`PaperLib.Matrix.exists_isJordanRingHom_split_non_trivial_rat`) and sharpness witness (`PaperLib.Matrix.not_exists_central_splitting_of_normalizedRank_map_zmod_two`) showing that unital normalized-rank-preserving (and idempotent-preserving) maps in characteristic `2` fail to split.

**Main declarations**

- `PaperLib.Ring.IsMatrixUnits.exists_central_splitting_of_isJordanRingHom`: Jacobson–Rickart central splitting relative to a matrix-unit system `e : I → I → A` (`2 ≤ Fintype.card I`) when `B` is `2`-torsion-free.
- `PaperLib.Matrix.exists_central_splitting_of_isJordanRingHom`: characteristic-free unital `F`-algebra central splitting for any `φ : Matrix n n F →ₗ[F] B` satisfying `IsJordanRingHom φ`.
- `PaperLib.Matrix.exists_isJordanRingHom_split_non_trivial_rat`: genuine `M₂(ℚ) → M₂(ℚ) × M₂(ℚ)` Jordan homomorphism with both `e₁ ≠ 0` and `e₂ ≠ 0`.
- `PaperLib.Matrix.not_exists_central_splitting_of_normalizedRank_map_zmod_two`: unital rank-doubling map `M₂(ZMod 2) →ₗ[ZMod 2] M₄(ZMod 2)` preserving normalized rank and idempotents that cannot admit a multiplicative/anti-multiplicative central splitting.

**Literature-linked results**

- *theorem, exact match* — Proves Jacobson–Rickart central splitting for Jordan ring homomorphisms on rings with matrix units (|I| ≥ 2) and on M_n(R) when the codomain is 2-torsion-free, plus non-trivial split and characteristic-2 sharpness witnesses. (4 declarations; Jacobson & Rickart 1950; Brešar 2014)

**Sources**: [Jacobson & Rickart 1950](https://doi.org/10.1090/s0002-9947-1950-0038335-x), *Jordan homomorphisms of rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Idempotent Characterization in Matrix Algebras and Brešar–Šemrl Theorem

`PaperLib.RingTheory.MatrixRing.JordanMatrix.IdempotentMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/JordanMatrix/IdempotentMap.lean) · 5 public theorems · 4 definitions · 768 lines

Characterizes idempotents in finite matrix algebras over arbitrary fields via the rank identity `A.rank + (1 - A).rank = Fintype.card n`, proves Brešar–Šemrl's theorem that any unital linear map from `Matrix n n F` to an associative `F`-algebra preserving idempotents (when `2` is a unit in `F`) is a Jordan ring homomorphism, deduces the repaired normalized-rank Jordan-homomorphism lemma in characteristic `≠ 2`, and provides an explicit `M₂(𝔽₂) → M₄(𝔽₂)` characteristic-`2` sharpness counterexample.

**Main declarations**

- `PaperLib.Matrix.isIdempotentElem_iff_rank_add_one_sub`: idempotency of `A : Matrix n n F` is equivalent to `A.rank + (1 - A).rank = Fintype.card n` over any field `F`.
- `PaperLib.Matrix.maps_idempotent_of_rank_map`: a unital linear map between nontrivial matrix algebras over a field preserving normalized rank preserves idempotents in arbitrary characteristic.
- `PaperLib.Matrix.isJordanRingHom_of_maps_idempotents`: **Brešar–Šemrl Theorem** for unital linear maps `Matrix n n F →ₗ[F] B` preserving idempotents when `IsUnit (2 : F)`.
- `PaperLib.Matrix.isJordanRingHom_of_normalizedRank_preserving`: unital normalized-rank-preserving linear maps `Matrix n n F →ₗ[F] Matrix m m F` over a field of characteristic `≠ 2` are Jordan ring homomorphisms.
- `PaperLib.Matrix.exists_normalizedRank_map_not_isJordanRingHom_zmod_two`: sharpness witness over `ZMod 2` giving a unital linear map `M₂(ZMod 2) →ₗ[ZMod 2] M₄(ZMod 2)` doubling rank (hence preserving normalized rank) that is not a Jordan ring homomorphism.

**Literature-linked results**

- *theorem, exact match* — Proves rank(A) + rank(I - A) = n iff A² = A, Brešar–Šemrl's theorem that unital idempotent-preserving linear maps on M_n(F) (2 ∈ Fˣ) are Jordan ring homomorphisms, the normalized-rank corollary, and a characteristic-2 counterexample. (5 declarations; Brešar & Šemrl 1993; Brešar 2014)

**Sources**: [Brešar & Šemrl 1993](https://doi.org/10.4153/cjm-1993-025-4), *Mappings which Preserve Idempotents, Local Automorphisms, and Local Derivations*; [Jacobson & Rickart 1950](https://doi.org/10.1090/s0002-9947-1950-0038335-x), *Jordan homomorphisms of rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*


### Interoperability Bridge: $n$-ary Hyperring Morphisms, Subhyperrings, and Quotients

`PaperLib.RingTheory.MatrixRing.KrasnerMNHyperringInterop.SubhyperringBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/KrasnerMNHyperringInterop/SubhyperringBridge.lean) · 68 public theorems · 26 definitions · 1,387 lines

Bridges `_root_.CommKrasnerMNHyperring` and `NAryHyperstructure.CommKrasnerNAryHyperring` (`commKrasnerMNHyperringToCommKrasnerNAryHyperring` and `commKrasnerNAryHyperringToCommKrasnerMNHyperring`), aligns their homomorphisms and equivalences, proves invertibility preservation (`nAryHyperringHom_preserves_isInvertible`) and subhyperring Galois connections (`krasnerMNSubhyperring_comapRange_galois`), and constructs Krasner $(m, n)$-hyperrings from normal unit subgroups of division rings and matrix rings (`krasnerQuotientDivisionRingUnitGroup`, `krasnerQuotient_divisionRing_unitGroup`) along with multivalued (`ternaryRingSum_hyperringSilo_witness`), quaternionic, and matrix witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`commKrasnerMNHyperringToCommKrasnerNAryHyperring`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_zero`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_one`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_neg`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_haddN`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_mulN`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_add2`, `commKrasnerMNHyperringToCommKrasnerNAryHyperring_mul2`, `commKrasnerNAryHyperringToCommKrasnerMNHyperring`, `commKrasnerNAryHyperringTwoToCommKrasnerMNHyperring`, `commKrasnerNAryHyperringToCommKrasnerMNHyperring_hadd`, `commKrasnerNAryHyperringToCommKrasnerMNHyperring_hmul`, `commKrasnerNAryHyperringToCommKrasnerMNHyperring_haddTwo`, `commKrasnerNAryHyperringToCommKrasnerMNHyperring_mulTwo`, `nAryHyperringEquiv_map_zero`, `mnHyperringHomEquivUnitalZeroNAryHyperringHom`, `mnHyperringHomEquivUnitalZeroNAryHyperringHom_apply`, `mnHyperringHomEquivUnitalZeroNAryHyperringHom_symm_apply`, `mnHyperringEquivEquivUnitalNAryHyperringEquiv`, `mnHyperringEquivEquivUnitalNAryHyperringEquiv_apply`, `mnHyperringEquivEquivUnitalNAryHyperringEquiv_symm_apply`, `mnHyperringHom_equiv_id`, `mnHyperringHom_equiv_comp`, `mnHyperringHom_equiv_fst`, `mnHyperringHom_equiv_snd`, `mnHyperringHom_equiv_subtype`, `exists_nAryHyperringHom_not_mnHyperringHom`, `isInvertible_toCommKrasnerNAryHyperring_iff`, `nAryHyperringHom_preserves_isInvertible`, `nAryHyperringHom_inv_of_isInvertible_one`, `nAryHyperringHom_inv_of_map_one`, `nAryHyperringHom_id_inv`, `mnHyperringHom_preserves_isInvertible`, `mnHyperringHom_fst_preserves_isInvertible`, `mnHyperringHom_snd_preserves_isInvertible`, `isInvertible_prod_iff`, `mnSubhyperringMap`, `mem_mnSubhyperringMap_iff`, `mnSubhyperringMap_top_eq_range`, `mnHyperringHom_subtype_range` …

**Sources**: [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Matrix Ideal Lattice, Center, Morita Invariance, and the Amitsur–Levitzki Theorem

`PaperLib.RingTheory.MatrixRing.MoritaAmitsurLevitzki.MoritaAmitsurLevitzki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MatrixRing/MoritaAmitsurLevitzki/MoritaAmitsurLevitzki.lean) · 43 public theorems · 6 definitions · 1,277 lines

This module develops structural matrix-ring results for `Matrix ι ι R` over arbitrary nonempty finite index types `[Fintype ι] [DecidableEq ι] [Nonempty ι]`, together with a self-contained formalization of the Amitsur–Levitzki theorem and staircase sharpness:

1. **Two-sided ideal lattice, center, and structural permanence**:
- `mem_orderIsoMatrix_symm_iff`: characterization of membership in the inverse image `(TwoSidedIdeal.orderIsoMatrix).symm J` in terms of elementary matrices `Matrix.single i j r`.
- Structural permanence between `R` and `Matrix ι ι R`: simplicity (`isSimpleRing_matrix_iff`, `isSimpleRing_matrix_divisionRing`), left Noetherian permanence (`isNoetherianRing_matrix_iff`), and left Artinian permanence (`isArtinianRing_matrix_iff`).
- `matrixCenterRingEquiv`: explicit center ring isomorphism `Subring.center (Matrix ι ι R) ≃+* Subring.center R` via evaluation at `(i₀, i₀)` and `Matrix.scalar ι`, with no `[Small]` assumption.
2. **Matrix Morita equivalence and invariant preservation**:
- Preservation and reflection of categorical and module-theoretic projectivity, injectivity, and finite generation directly along Mathlib's `ModuleCat.matrixEquivalence R i₀` (`projective_matrixEquivalence_functor_iff`, `moduleProjective_matrixEquivalence_functor_iff`, `moduleProjective_matrixEquivalence_inverse_iff`, `injective_matrixEquivalence_functor_iff`, `moduleInjective_matrixEquivalence_functor_iff`, `moduleInjective_matrixEquivalence_inverse_iff`, `moduleFinite_matrixEquivalence_functor_iff`, `moduleFinite_matrixEquivalence_inverse_iff`).
- Subcategory pullbacks (`finiteProjectiveModules_inverseImage_matrixEquivalence`, `finiteModules_inverseImage_matrixEquivalence`) and Morita invariance of projective `K₀` and finite-module `G₀` (`matrixK0AddEquiv`, `matrixG0AddEquiv`, with `@[simp]` `_of` and `_symm_of` evaluation lemmas).
3. **Standard polynomial, Rosset's proof of Amitsur–Levitzki, and staircase sharpness**:
- `standardPolynomial` with algebraic API over arbitrary unital rings (including char 2), `amitsurLevitzki_matrixRing_vanishes` via Rosset's exterior algebra argument, and `amitsurLevitzki_fintype_matrixRing_vanishes` for arbitrary `[Fintype ι] [DecidableEq ι]`.
- Staircase sharpness over semirings (`staircaseMatrix`, `staircaseMatrix_prod_eq_zero_of_ne_one`, `staircaseMatrix_prod_one`, `exists_multilinear_ne_zero_of_lt_two_mul`), `standardPolynomial_staircase_ne_zero`, and the full characterization `amitsurLevitzki_iff_two_mul_card_le`, plus concrete `Fin 1`, `Fin 2`, and `Bool` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`mem_orderIsoMatrix_symm_iff`, `isSimpleRing_matrix_iff`, `isSimpleRing_matrix_divisionRing`, `isNoetherianRing_matrix_iff`, `isArtinianRing_matrix_iff`, `matrixCenterRingEquiv`, `matrixCenterRingEquiv_apply_val`, `matrixCenterRingEquiv_symm_apply_val`, `projective_matrixEquivalence_functor_iff`, `moduleProjective_matrixEquivalence_functor_iff`, `moduleProjective_matrixEquivalence_inverse_iff`, `injective_matrixEquivalence_functor_iff`, `moduleInjective_matrixEquivalence_functor_iff`, `moduleInjective_matrixEquivalence_inverse_iff`, `moduleFinite_matrixEquivalence_functor_iff`, `moduleFinite_matrixEquivalence_inverse_iff`, `finiteModules_inverseImage_matrixEquivalence`, `finiteProjectiveModules_inverseImage_matrixEquivalence`, `matrixK0AddEquiv`, `matrixK0AddEquiv_of`, `matrixK0AddEquiv_symm_of`, `matrixG0AddEquiv`, `matrixG0AddEquiv_of`, `matrixG0AddEquiv_symm_of`, `standardPolynomial`, `standardPolynomial_def`, `standardPolynomial_zero`, `standardPolynomial_one`, `standardPolynomial_two`, `standardPolynomial_map`, `standardPolynomial_comp_perm`, `standardPolynomial_succ`, `standardPolynomial_eq_zero_of_eq`, `amitsurLevitzki_matrixRing_vanishes`, `amitsurLevitzki_fintype_matrixRing_vanishes`, `staircaseMatrix`, `staircaseMatrix_apply`, `staircaseMatrix_prod_eq_zero_of_ne_one`, `staircaseMatrix_prod_one`, `standardPolynomial_staircase_ne_zero` …

**Sources**: [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Swan 1963](https://doi.org/10.1090/s0002-9939-1963-0149468-6), *An application of graph theory to algebra*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


