# Reducible GMA Ribet Extension

Area `PaperLib.NumberTheory.ReducibleGMARibetExtension` of DeepMind's PaperLib: 14 modules, 240 public theorems, 124 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DVRLatticeSaturation` | 13 | DVR Lattice Saturation, Quotient Lengths, and Lattice Representations |
| `DVRQuotientDuality` | 28 | DVR Fitting–Length Duality, Quotient Self-Duality, and Pontryagin Length Bounds |
| `DivisibleSelmerDuality` | 15 | Divisible-Quotient Adjoint Cohomology, Schur Vanishing, and Quotient-Dual Embeddings |
| `EisensteinLatticeExtraction` | 19 | Block-GMA Determinants, Sah's Lemma, and Eisenstein-Congruence Finite Lattice Extraction |
| `ExtensionCocycleMap` | 23 | Off-Diagonal Extension Extraction, Schur Adjoint Vanishing, and Continuous Cohomology |
| `ExtensionExtRealization` | 13 | Categorical `Ext¹` Realization of Multi-Block GMA Off-Diagonal Extension Classes |
| `IwasawaSelmerLattice` | 5 | Krull Height-One Localizations and Iwasawa Selmer Lattice Bounds |
| `MultiBlockGMA` | 40 | Multi-Block Generalized Matrix Algebras, Composite Submodules, and Burnside–Nakayama Lifting |
| `PadicSemidirectCharacters` | 13 | Continuous $p$-adic Power Characters and Legendre Semidirect Profinite Groups |
| `PartitionCondensation` | 27 | Multi-Block GMA Partition Theorem, SCC Condensation Ordering, and `3`-Adic Witness |
| `ProfiniteGMAWitness` | 3 | Irreducible Profinite Semidirect GMA Witnesses |
| `ProfinitePartitionExtraction` | 27 | Profinite Cohomology Extraction and Bellaïche–Chenevier `R`-Factoring Isomorphism |
| `RibetCongruenceClass` | 11 | Ribet's Lemma, Congruence-Level Lattice Extensions, and `H¹`/`Ext¹` Classes |
| `RibetExtensionLattice` | 3 | Ribet Cohomology Transport for Block GMA Adjoint Modules |

### DVR Lattice Saturation, Quotient Lengths, and Lattice Representations

`PaperLib.NumberTheory.ReducibleGMARibetExtension.DVRLatticeSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/DVRLatticeSaturation.lean) · 13 public theorems · 4 definitions · 296 lines

This module develops discrete valuation ring (DVR) lattice tools and basic representation constructions on stable submodules and quotients, proved under standard Lean axioms:

- `GaloisDeformation.dvrSaturatedSubmodule`: DVR saturation `Λ ∩ W` of a `K`-subspace `W ≤ V` inside an `R`-lattice `Λ`, with torsion-free and free quotient over any PID.
- `GaloisDeformation.length_quotient_pow_maximalIdeal_of_free` and `GaloisDeformation.isFiniteLength_lattice_quotient`: exact length formula `n * finrank R L` for `L ⧸ (𝔪^n • ⊤)` and finite length for arbitrary DVR lattice quotients.
- `GaloisDeformation.latticeSubmoduleRep`, `GaloisDeformation.latticeQuotientRep`, `GaloisDeformation.pow_maximalIdeal_smul_stable`, `GaloisDeformation.ideal_pow_smul_le_self`: induced `R[G]`-representations on `G`-stable submodules and quotients, and `𝔪^m`-stability.

**Main declarations**

- `GaloisDeformation.dvrSaturatedSubmodule`, `GaloisDeformation.dvrSaturatedSubmodule_def`, `GaloisDeformation.mem_dvrSaturatedSubmodule_iff`, `GaloisDeformation.dvrSaturatedSubmodule_isTorsionFree_quotient`, `GaloisDeformation.free_quotient_dvrSaturatedSubmodule`, `GaloisDeformation.isLattice_dvrSaturatedSubmodule`, `GaloisDeformation.isFullLattice_dvrSaturatedSubmodule`.
- `GaloisDeformation.isFiniteLength_quotient_pow_maximalIdeal_of_free`, `GaloisDeformation.length_quotient_pow_maximalIdeal_of_free`, `GaloisDeformation.isFiniteLength_lattice_quotient`.
- `GaloisDeformation.latticeSubmoduleRep`, `GaloisDeformation.latticeSubmoduleRep_apply`, `GaloisDeformation.latticeQuotientRep`, `GaloisDeformation.latticeQuotientRep_apply_mk`, `GaloisDeformation.pow_maximalIdeal_smul_stable`, `GaloisDeformation.ideal_pow_smul_le_self`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Skinner & Wiles 1999](https://doi.org/10.1007/bf02698855), *Residually reducible representations and modular forms*


### DVR Fitting–Length Duality, Quotient Self-Duality, and Pontryagin Length Bounds

`PaperLib.NumberTheory.ReducibleGMARibetExtension.DVRQuotientDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/DVRQuotientDuality.lean) · 28 public theorems · 4 definitions · 918 lines

Discrete valuation ring (DVR) Fitting-ideal/length duality, faithful quotient Fitting bounds, cyclic and finitely generated DVR-quotient self-duality `N ≃ₗ[Q] (N →ₗ[Q] Q)`, adjoint tensor-Hom identifications, and Pontryagin dual length lower bounds, proved under standard Lean axioms.

**Main declarations**

- `GaloisDeformation.isFiniteLength_of_isTorsion_dvr`, `GaloisDeformation.length_ne_top_of_isTorsion_dvr`, `GaloisDeformation.natCast_toNat_length_of_isTorsion_dvr`, `GaloisDeformation.fittingIdeal_zero_eq_pow_maximalIdeal_of_isTorsion`, `GaloisDeformation.length_eq_top_of_not_isTorsion_dvr`, `GaloisDeformation.fittingIdeal_zero_eq_bot_of_not_isTorsion_dvr`, `GaloisDeformation.fittingIdeal_zero_le_pow_maximalIdeal_iff_le_length`, `GaloisDeformation.le_length_of_fittingIdeal_zero_le_pow_maximalIdeal`, `GaloisDeformation.le_length_of_fittingIdeal_zero_le_span_pow`.
- `GaloisDeformation.fittingIdeal_zero_eq_bot_of_moduleAnnihilator`, `GaloisDeformation.fittingIdeal_zero_eq_bot_of_faithfulModule`, `GaloisDeformation.fittingIdeal_zero_baseChange_eq_bot_of_faithfulSMul`, `GaloisDeformation.homAlgebraQuotientEquivDualTensor`, `GaloisDeformation.quotientModuleEquivTensor`, `GaloisDeformation.fittingIdeal_zero_dvr_le_pow_of_faithful_quotient`, `GaloisDeformation.fittingIdeal_zero_dvr_le_pow_of_faithful_quotient_factor`, `GaloisDeformation.fittingIdeal_zero_le_pow_of_surjective_to_faithful_quotient`, `GaloisDeformation.fittingIdeal_zero_dvr_le_pow_of_quotient_submodule`, `GaloisDeformation.not_baer_trivSqZeroExt_zmod2`.
- `GaloisDeformation.dvrQuotient_quotient_linearEquiv_dual`, `GaloisDeformation.dvrQuotient_linearEquiv_dual_of_cyclic`, `GaloisDeformation.dvrQuotient_linearEquiv_dual_of_finite`, `GaloisDeformation.dvrQuotient_fittingIdeal_and_length_dual_eq`.
- `GaloisDeformation.length_le_length_pontryaginDual`, `GaloisDeformation.length_le_length_pontryaginDual_of_injective`, `GaloisDeformation.le_length_pontryaginDual_of_dvrQuotient_embedding`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Divisible-Quotient Adjoint Cohomology, Schur Vanishing, and Quotient-Dual Embeddings

`PaperLib.NumberTheory.ReducibleGMARibetExtension.DivisibleSelmerDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/DivisibleSelmerDuality.lean) · 15 public theorems · 12 definitions · 1,038 lines

Injectivity of passing from mod-`ϖ^m` adjoint coefficients `Ad(O ⧸ ϖ^m)` to divisible coefficients `Ad(K_O ⧸ O)` across `FirstCohomology`, `TauCeti.ContCohomology.H1`, and `continuousCohomology 1`, DVR-quotient and divisible Schur `H^0` vanishing, and composite injective `O`-linear embeddings `(Q ⊗[T] B) ↪ H¹(G, Ad(K_O ⧸ O))` for two-block and multi-block GMAs, proved under standard Lean axioms.

**Main declarations**

- `GaloisDeformation.dvrModRep`, `GaloisDeformation.dvrDivisibleQuotient`, `GaloisDeformation.dvrQuotientToDivisibleQuotient`, `GaloisDeformation.dvrQuotientToDivisibleQuotient_def`, `GaloisDeformation.dvrQuotientToDivisibleQuotient_mk`, `GaloisDeformation.dvrQuotientToDivisibleQuotient_injective`, `GaloisDeformation.mem_range_dvrQuotientToDivisibleQuotient_iff`.
- `GaloisDeformation.subsingleton_fixedPoints_blockGMAAdjoint_of_char_ne`, `GaloisDeformation.blockGMAAdjointCoeffMap`, `GaloisDeformation.blockGMAAdjointCoeffMap_toMatrix`, `GaloisDeformation.subsingleton_fixedPoints_blockGMAAdjoint_dvrQuotient`, `GaloisDeformation.subsingleton_fixedPoints_blockGMAAdjoint_divisibleQuotient`.
- `GaloisDeformation.firstCohomologyQuotientToDivisible`, `GaloisDeformation.firstCohomologyQuotientToDivisible_apply`, `GaloisDeformation.firstCohomologyQuotientToDivisible_injective`, `GaloisDeformation.contH1QuotientToDivisible`, `GaloisDeformation.contH1QuotientToDivisible_injective`, `GaloisDeformation.continuousCohomologyQuotientToDivisible`, `GaloisDeformation.continuousCohomologyQuotientToDivisible_injective`.
- `GaloisDeformation.blockGMAAdjointCongrOfEq`, `GaloisDeformation.firstCohomologyBlockAdjointCongrOfEq`, `GaloisDeformation.blockGMAQuotientDualEmbedding`, `GaloisDeformation.multiBlockGMAQuotientDualEmbedding`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Mazur & Rubin 2004](https://doi.org/10.1090/memo/0799), *Kolyvagin systems*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Block-GMA Determinants, Sah's Lemma, and Eisenstein-Congruence Finite Lattice Extraction

`PaperLib.NumberTheory.ReducibleGMARibetExtension.EisensteinLatticeExtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/EisensteinLatticeExtraction.lean) · 19 public theorems · 2 definitions · 1,255 lines

Determinant congruence modulo the reducibility ideal for block GMAs, Sah's lemma in group, profinite, and condensed cohomology, unconditional minimal-prime faithfulness/finiteness, and the mod-`ϖ^m` Eisenstein-congruence finite Selmer lattice theorem (for two-block and multi-block GMAs, cyclic quotients, Selmer structures, profinite/condensed cohomology, Pontryagin duals, and dual-Selmer direction asymmetry), proved under standard Lean axioms.

**Main declarations**

- `GaloisDeformation.blockGMA_det_sub_mul_mem_mul`, `GaloisDeformation.blockGMA_det_mem_range`, `GaloisDeformation.blockGMADet`, `GaloisDeformation.algebraMap_blockGMADet`, `GaloisDeformation.blockGMADet_sub_mul_mem_reducibilityIdeal`, `GaloisDeformation.blockGMAMk_det_sub_mul_mem_reducibilityIdeal`, `GaloisDeformation.quotientMk_blockGMADet_eq_mul`.
- `GaloisDeformation.subsingleton_firstCohomology_of_central_smul`, `GaloisDeformation.subsingleton_contH1_of_central_smul`, `GaloisDeformation.isZero_continuousCohomology_one_of_central_smul`, `GaloisDeformation.subsingleton_firstCohomology_blockGMAAdjoint_of_central_scalar`, `GaloisDeformation.firstCohomologyRes`.
- `GaloisDeformation.blockGMA_faithful_and_finite_of_minimalPrimes`, `GaloisDeformation.blockGMA_eisenstein_finite_lattice`, `GaloisDeformation.blockGMA_eisenstein_cyclic_lattice`, `GaloisDeformation.blockGMA_eisenstein_pontryagin_length`, `GaloisDeformation.blockGMA_eisenstein_selmer_lattice`, `GaloisDeformation.blockGMA_eisenstein_profinite_contH1_lattice`, `GaloisDeformation.blockGMA_eisenstein_continuousCohomology_lattice`, `GaloisDeformation.multiBlockGMA_eisenstein_finite_lattice`, `GaloisDeformation.blockGMA_dual_selmer_asymmetry`.

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*


### Off-Diagonal Extension Extraction, Schur Adjoint Vanishing, and Continuous Cohomology

`PaperLib.NumberTheory.ReducibleGMARibetExtension.ExtensionCocycleMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/ExtensionCocycleMap.lean) · 23 public theorems · 16 definitions · 1,339 lines

This module builds the off-diagonal Bellaïche–Chenevier extension extraction map for multi-block generalized matrix algebras `multiBlockGMA d Aij hdiag hmul` (`MultiBlockGMA.lean`), proves Schur `H^0` vanishing and the `Hom` dictionary for `BlockGMAAdjoint`, bridges the extracted cohomology classes into `TauCeti.ContCohomology`, and verifies a non-degenerate `Fin 3` `(1, 1, 1)` order-`6` witness alongside its trivial-quotient contrast.

**Main declarations**

- `GaloisDeformation.multiBlockGMACocycle`, `GaloisDeformation.isOneCocycle_multiBlockGMACocycle`, `GaloisDeformation.multiBlockGMACocycleLinearMap`, `GaloisDeformation.multiBlockGMACocycleClass`, `GaloisDeformation.multiBlockGMACocycleClass_injective_of_single_mem_range`, `GaloisDeformation.multiBlockGMACocycleClass_injective`, `GaloisDeformation.multiBlockGMACocycle_col_eq_zero_of_offDiag_col_eq_zero`, `GaloisDeformation.multiBlockGMACocycle_col_eq_zero_of_diagRep_col_eq_zero`.
- `GaloisDeformation.matrixGLRep`, `GaloisDeformation.uliftRep`, `GaloisDeformation.matrixRepTensor`, `GaloisDeformation.subsingleton_fixedPoints_blockGMAAdjoint_of_isEmpty_equiv`, `GaloisDeformation.blockGMAAdjointEquivHomTensor`, `GaloisDeformation.blockGMAAdjointEquivHom`, `GaloisDeformation.blockGMAAdjointEquivHomTensor_smul_group`.
- `GaloisDeformation.multiBlockGMACocycleToContH1`, `GaloisDeformation.multiBlockGMACocycleToContH1_injective`, `GaloisDeformation.multiBlockGMACocycleToContinuousCohomology`, `GaloisDeformation.multiBlockGMACocycleToContinuousCohomology_injective`.
- `GaloisDeformation.threeBlockSubmodules`, `GaloisDeformation.threeBlock_cocycle_nonzero_orderSix`, `GaloisDeformation.threeBlockNeg_quotient_subsingleton`.

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*


### Categorical `Ext¹` Realization of Multi-Block GMA Off-Diagonal Extension Classes

`PaperLib.NumberTheory.ReducibleGMARibetExtension.ExtensionExtRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/ExtensionExtRealization.lean) · 13 public theorems · 5 definitions · 1,109 lines

This module identifies the explicit 1-cocycle cohomology group `FirstCohomology G (BlockGMAAdjoint ρ₁ ρ₂ M)` for matrix representations `ρ₁, ρ₂` with the derived-category extension group `Ext¹(ρ₂, ρ₁ ⊗ M)` in `Rep S G`, and lifts `multiBlockGMACocycleClass` to `multiBlockGMACocycleExtClass`.

**Main declarations**

- `GaloisDeformation.extensionRep`, `GaloisDeformation.extensionShortComplex`, `GaloisDeformation.extensionShortComplex_shortExact`, `GaloisDeformation.nonempty_splitting_extensionShortComplex_iff_eq_zero`, `GaloisDeformation.extClass_extensionShortComplex_eq_zero_iff_nonempty_splitting`, `GaloisDeformation.extClass_extensionShortComplex_eq_zero_iff`, `GaloisDeformation.extClass_extensionShortComplex_add`, `GaloisDeformation.extClass_extensionShortComplex_smul`, `GaloisDeformation.firstCohomologyToExt`, `GaloisDeformation.firstCohomologyToExt_injective`, `GaloisDeformation.firstCohomologyEquivExt`, `GaloisDeformation.multiBlockGMACocycleExtClass`, `GaloisDeformation.multiBlockGMACocycleExtClass_injective`.

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Krull Height-One Localizations and Iwasawa Selmer Lattice Bounds

`PaperLib.NumberTheory.ReducibleGMARibetExtension.IwasawaSelmerLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/IwasawaSelmerLattice.lean) · 5 public theorems · 0 definitions · 349 lines

This module connects the DVR Eisenstein-congruence finite lattice extraction machinery (`PaperLib.NumberTheory.ReducibleGMARibetExtension.EisensteinLatticeExtraction`) to height-one prime localizations of Krull domains (`PaperLib.RingTheory.Krull.HeightOneLocalization`) and Noetherian unique factorization domains (`PaperLib.RingTheory.UniqueFactorizationDomain.HeightOneFitting`), establishing decoupled surjection-transfer bounds, single-prime block and multi-block GMA finite lattice bounds, and global Iwasawa characteristic-ideal and zeroth Fitting-ideal divisibility theorems under standard Lean axioms.

**Main results**

- `PaperLib.GaloisDeformation.heightOne_localizedModule_length_and_fittingIdeal_of_surjective`: transfers a module-length lower bound across a surjective `O`-linear map from a finite localization `LocalizedModule P.primeCompl X` at a height-one prime `P` of a Krull domain, yielding both `(m : ℕ∞) ≤ Module.length O X_P` and `Fitt_0^O(X_P) ≤ maximalIdeal O ^ m`.
- `PaperLib.GaloisDeformation.iwasawa_heightOne_blockGMA_lattice_bound`, `PaperLib.GaloisDeformation.iwasawa_heightOne_multiBlockGMA_lattice_bound`: single height-one prime finite lattice extraction in `H¹(G, Ad(ρ₁, ρ₂; K_O ⧸ O))` over a Krull domain for two-block and multi-block GMAs.
- `PaperLib.GaloisDeformation.iwasawa_charIdeal_le_of_heightOne_blockGMA`, `PaperLib.GaloisDeformation.iwasawa_charIdeal_le_of_heightOne_multiBlockGMA`: global `charIdeal Λ X ≤ Ideal.span {f}` and `TauCeti.fittingIdeal Λ X 0 ≤ Ideal.span {f}` divisibility over a Noetherian UFD `Λ` from height-one block or multi-block GMA congruences and surjections onto Pontryagin duals of adjoint cohomology.

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*; [Skinner & Wiles 1999](https://doi.org/10.1007/bf02698855), *Residually reducible representations and modular forms*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Multi-Block Generalized Matrix Algebras, Composite Submodules, and Burnside–Nakayama Lifting

`PaperLib.NumberTheory.ReducibleGMARibetExtension.MultiBlockGMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/MultiBlockGMA.lean) · 40 public theorems · 16 definitions · 1,045 lines

This module generalizes two-block generalized matrix algebras (`GaloisDeformation.blockGMA`) to arbitrary finite block index types `d : ι → Type*` and develops the algebraic infrastructure used to extract off-diagonal Galois extensions:

1. **Multi-block GMAs (`multiBlockGMA`)**: the `A`-subalgebra of `Matrix (Σ i, d i) (Σ i, d i) K` whose diagonal `(i, i)` blocks have entries in `Set.range (algebraMap A K)` and whose off-diagonal `(i, j)` blocks have entries in `Aij i j ≤ K`, together with constructors `multiBlockGMAMk` and `multiBlockSingle`, orthogonal block idempotents `multiBlockIdem`, block extractions `multiBlockGMADiag` and `multiBlockGMAOffDiag`, the trace form `multiBlockGMATrace`, and the two-block equivalence `multiBlockGMAEquivBlockGMA`.
2. **Reducibility ideals and composite submodules**: `blockReducibilityIdeal Aij i`, `totalReducibilityIdeal Aij`, and the Bellaïche–Chenevier composite submodule `compositeSubmodule Aij i j := (⨆ k ≠ i, k ≠ j, Aij i k * Aij k j).comap (Aij i j).subtype`, together with mod-`I` diagonal block algebra homomorphisms `multiBlockGMADiagMod` and Galois representations `multiBlockGMADiagRep`.
3. **Burnside surjectivity and Nakayama lifting**: multi-block Burnside surjectivity `monoidAlgebra_pi_end_surjective_of_pairwise_noniso` (and its `[IsAlgClosed k]` specialization) for finite families of pairwise non-isomorphic irreducible representations, and Nakayama lifting `surjective_of_mod_maximalIdeal` / `surjective_monoidAlgebraLift_of_mod_maximalIdeal` over local rings.

**Main declarations**

- `GaloisDeformation.multiBlockGMA`, `GaloisDeformation.multiBlockGMAMk`, `GaloisDeformation.multiBlockSingle`, `GaloisDeformation.multiBlockIdem`, `GaloisDeformation.multiBlockGMADiag`, `GaloisDeformation.multiBlockGMAOffDiag`, `GaloisDeformation.multiBlockGMATrace`, `GaloisDeformation.multiBlockGMAEquivBlockGMA`.
- `GaloisDeformation.blockReducibilityIdeal`, `GaloisDeformation.totalReducibilityIdeal`, `GaloisDeformation.compositeSubmodule`, `GaloisDeformation.multiBlockGMADiagMod`, `GaloisDeformation.multiBlockGMADiagRep`.
- `GaloisDeformation.monoidAlgebra_pi_end_surjective_of_pairwise_noniso`, `GaloisDeformation.monoidAlgebra_pi_end_surjective_of_isAlgClosed`, `GaloisDeformation.surjective_of_mod_maximalIdeal`, `GaloisDeformation.surjective_monoidAlgebraLift_of_mod_maximalIdeal`.

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*


### Continuous $p$-adic Power Characters and Legendre Semidirect Profinite Groups

`PaperLib.NumberTheory.ReducibleGMARibetExtension.PadicSemidirectCharacters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/PadicSemidirectCharacters.lean) · 13 public theorems · 5 definitions · 405 lines

Continuous multiplicative homomorphisms `padicUnitPow : Multiplicative ℤ_[p] →ₜ* ℤ_[p]ˣ` built from `PadicInt.padicQPow` and `PadicInt.padicQBracket`, congruence modulo `p ^ m`, Legendre-character automorphisms `legendrePadicMulAut : (ZMod ℓ)ˣ →* MulAut (Multiplicative ℤ_[p])`, and the associated profinite topological semidirect product group `PadicLegendreSemidirect p ℓ`.

**Main declarations**

- `GaloisDeformation.padicUnitPow`, `GaloisDeformation.padicUnitPow_apply`, `GaloisDeformation.padicUnitPow_one`, `GaloisDeformation.padicUnitPow_ofAdd_one`, `GaloisDeformation.padicUnitPow_sub_one_mem_span_pow`, `GaloisDeformation.padicUnitPow_mod_eq_of_toZModPow_eq`.
- `GaloisDeformation.legendrePadicMulAut`, `GaloisDeformation.legendrePadicMulAut_apply`.
- `GaloisDeformation.PadicLegendreSemidirect`, `GaloisDeformation.padicLegendreSemidirectHomeoProd`, `GaloisDeformation.padicLegendreSemidirectMulEquiv`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*


### Multi-Block GMA Partition Theorem, SCC Condensation Ordering, and `3`-Adic Witness

`PaperLib.NumberTheory.ReducibleGMARibetExtension.PartitionCondensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/PartitionCondensation.lean) · 27 public theorems · 11 definitions · 988 lines

Develops block-partition and acyclic-condensation theory for `multiBlockGMA d Aij hdiag hmul`:

1. **GMA partition theorem and dynamic SCC ordering (`PartitionAndDynamicOrdering`)**: defines `nonCompositeEdge` and `multiBlockGMARep`, shows closed-walk products lie in `blockReducibilityIdeal`, proves `exists_nonCompositeEdge_of_partition`, and proves acyclicity and topological ordering `exists_dynamicSCCOrder` of SCC condensation.
2. **Worked `3`-adic irreducible and multi-SCC witnesses (`ThreeAdicIrredWitness`)**: constructs `ThreeAdicDVR := ℤ_{(3)} ⊂ ℚ`, proves irreducibility of `threeAdicSubmodules` with `J_{0,2} = A_{0,2}` while `A_{0,1}/J_{0,1}` and `A_{1,2}/J_{1,2}` are nontrivial, builds an order-`3` mod-`3` cocycle witness, and instantiates `exists_nonCompositeEdge_of_partition` and `exists_dynamicSCCOrder` (both on `threeAdicSubmodules` and `3`-SCC `threeBlockSubmodules`).

**Main declarations**

- `GaloisDeformation.nonCompositeEdge`, `GaloisDeformation.closedWalk_mul_le_blockReducibilityIdeal`, `GaloisDeformation.multiBlockGMARep`, `GaloisDeformation.exists_nonCompositeEdge_of_partition`, `GaloisDeformation.exists_topologicalOrder_of_acyclic`, `GaloisDeformation.SameSCC`, `GaloisDeformation.sameSCCSetoid`, `GaloisDeformation.CondensationAdj`, `GaloisDeformation.sameSCC_condensation_acyclic`, `GaloisDeformation.exists_dynamicSCCOrder`.
- `GaloisDeformation.threePrimeIdeal`, `GaloisDeformation.ThreeAdicDVR`, `GaloisDeformation.threeAdic_inj`, `GaloisDeformation.threeAdic_isDVR`, `GaloisDeformation.threeAdicSubmodules`, `GaloisDeformation.threeAdic_irred`, `GaloisDeformation.threeAdicModSubmodules`, `GaloisDeformation.threeAdicMod_02_order_three`, `GaloisDeformation.irredThreeBlockWitness`, `GaloisDeformation.threeAdic_partition_nonCompositeEdge`, `GaloisDeformation.threeAdic_dynamicSCCOrder`, `GaloisDeformation.threeBlock_multiSCC_dynamicOrder`.

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Irreducible Profinite Semidirect GMA Witnesses

`PaperLib.NumberTheory.ReducibleGMARibetExtension.ProfiniteGMAWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/ProfiniteGMAWitness.lean) · 3 public theorems · 21 definitions · 1,479 lines

Constructive family of irreducible `2`-dimensional continuous profinite semidirect representations `G ≃* (Multiplicative ℤ_[p] ⋊[legendrePadicMulAut p ℓ] (ZMod ℓ)ˣ)` with surjective `ℤ_[p][G] ↠ blockGMA (Fin 1) (Fin 1) B C`, mod-`p^m` Eisenstein congruence to `(1, legendreSym ℓ)`, and simultaneous injective embeddings `ZMod (p ^ m) →+ H¹` in `FirstCohomology`, `TauCeti.ContCohomology.H1`, and condensed `continuousCohomology 1`, instantiated at `(3, 1, 7)` and `(5, 1, 11)`.

**Main declarations**

- `GaloisDeformation.profiniteSemidirectGMA_witness`, `GaloisDeformation.profiniteSemidirectGMA_witness_three_seven`, `GaloisDeformation.profiniteSemidirectGMA_witness_five_eleven`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Profinite Cohomology Extraction and Bellaïche–Chenevier `R`-Factoring Isomorphism

`PaperLib.NumberTheory.ReducibleGMARibetExtension.ProfinitePartitionExtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/ProfinitePartitionExtraction.lean) · 27 public theorems · 15 definitions · 1,484 lines

Develops profinite continuous-cohomology extraction and the Bellaïche–Chenevier `R`-factoring isomorphism for multi-block generalized matrix algebras over `ExtensionExtRealization`:

1. **Profinite continuous cohomology extraction (`ProfiniteCohomology`)**: locally constant and discrete-target continuous representations into `(multiBlockGMA d Aij hdiag hmul)ˣ` yield continuous `1`-cocycles and injective additive homomorphisms into `TauCeti.ContCohomology.H1` and Mathlib's `continuousCohomology 1`.
2. **Burnside–Nakayama injectivity and `R`-factoring (`BurnsideNakayamaAndRFactoring`)**: modulo-maximal-ideal surjectivity over a local ring implies injectivity in `H¹` and `Ext¹`, and the image of `multiBlockGMACocycleClass` coincides with the `R`-factoring submodule.

**Main declarations**

- `GaloisDeformation.continuous_multiBlockGMACocycle_of_locallyConstant`, `GaloisDeformation.continuous_multiBlockGMACocycle_of_continuous_discrete`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContH1`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContH1_injective`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContinuousCohomology`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContinuousCohomology_apply`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContinuousCohomology_injective`, `GaloisDeformation.isLocallyConstant_multiBlockGMACocycle_of_locallyConstant_mod`, `GaloisDeformation.continuous_multiBlockGMACocycle_of_locallyConstant_mod`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContH1OfMod`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContH1OfMod_injective`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContinuousCohomologyOfMod`, `GaloisDeformation.multiBlockGMACocycleToProfiniteContinuousCohomologyOfMod_injective`.
- `GaloisDeformation.multiBlockGMACocycleClass_injective_of_mod_maximalIdeal`, `GaloisDeformation.multiBlockGMACocycleExtClass_injective_of_mod_maximalIdeal`, `GaloisDeformation.FactorsThroughMultiBlockGMACocycle`, `GaloisDeformation.FactorsThroughMultiBlockGMA`, `GaloisDeformation.FactorsThroughMultiBlockGMAExt`, `GaloisDeformation.factorsThroughMultiBlockGMACocycle_multiBlockGMACocycle`, `GaloisDeformation.exists_multiBlockGMACocycle_of_factorsThrough`, `GaloisDeformation.mem_range_multiBlockGMACocycleClass_iff_factorsThrough`, `GaloisDeformation.factorsThroughMultiBlockGMASubmodule`, `GaloisDeformation.multiBlockGMACocycleEquivFactorsThrough`, `GaloisDeformation.multiBlockGMACocycleEquivFactorsThrough_apply`, `GaloisDeformation.multiBlockGMACocycleEquivFactorsThrough_symm_apply`, `GaloisDeformation.mem_range_firstCohomologyToExt_multiBlockGMACocycleClass_iff_factorsThrough`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Skinner & Wiles 1999](https://doi.org/10.1007/bf02698855), *Residually reducible representations and modular forms*


### Ribet's Lemma, Congruence-Level Lattice Extensions, and `H¹`/`Ext¹` Classes

`PaperLib.NumberTheory.ReducibleGMARibetExtension.RibetCongruenceClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/RibetCongruenceClass.lean) · 11 public theorems · 9 definitions · 1,491 lines

Building on `DVRLatticeSaturation` (`dvrSaturatedSubmodule`, quotient lengths, and `latticeQuotientRep`), this module proves Ribet's lattice extension lemma at arbitrary congruence level `𝔪^m` over a complete discrete valuation ring `R`, constructs an injective `R`-linear homomorphism `(R ⧸ maximalIdeal R) →ₗ[R] H¹`, extracts nonzero `H¹` and `Ext¹` classes under standard Lean axioms, and provides unconditional `3`-adic non-vacuity witnesses.

**Main declarations**

- `GaloisDeformation.maximalIdeal_smul_stable`, `GaloisDeformation.exists_nonsplit_lattice_extension_of_isIrreducible`, `GaloisDeformation.exists_nonsplit_mod_maximalIdeal_extension_of_isIrreducible`, `GaloisDeformation.exists_nonsplit_mod_maximalIdeal_extension_of_semisimplification`, `GaloisDeformation.exists_nonzero_firstCohomology_of_isIrreducible_lattice`, `GaloisDeformation.exists_nonzero_firstCohomology_of_semisimplification`, `GaloisDeformation.exists_nonzero_hom_firstCohomology_of_semisimplification`, `GaloisDeformation.exists_nonzero_extClass_of_isIrreducible_lattice`, `GaloisDeformation.exists_nonzero_extClass_of_semisimplification`, `GaloisDeformation.ribet_padic_lattice_witness`, `GaloisDeformation.ribet_padic_semisimplification_witness`.

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*; [Skinner & Wiles 1999](https://doi.org/10.1007/bf02698855), *Residually reducible representations and modular forms*


### Ribet Cohomology Transport for Block GMA Adjoint Modules

`PaperLib.NumberTheory.ReducibleGMARibetExtension.RibetExtensionLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ReducibleGMARibetExtension/RibetExtensionLattice.lean) · 3 public theorems · 4 definitions · 268 lines

Functorial transport of algebraic first cohomology `H¹(G, -)` for block generalized matrix algebra adjoint modules `BlockGMAAdjoint ρ₁ ρ₂`, proved under standard Lean axioms:

1. **Functorial `H¹(G, -)` equivalence**: any `G`-equivariant `R`-linear equivalence `M₁ ≃ₗ[R] M₂` induces an `R`-linear isomorphism `FirstCohomology G M₁ ≃ₗ[R] FirstCohomology G M₂`.
2. **`Hom_S(ρ₂, ρ₁)` identification**: identifies `BlockGMAAdjoint ρ₁ ρ₂ S` with `(d₂ → S) →ₗ[S] (d₁ → S)` equivariantly with respect to `Representation.linHom`, inducing `H¹(G, BlockGMAAdjoint ρ₁ ρ₂ k) ≃ₗ[k] H¹(G, Hom_k(ρ₂, ρ₁))` over a field `k`.
3. **Ribet extension class in `H¹(G, Hom_k(ρbar₂, ρbar₁))`**: transports the nonzero cohomology class arising from an irreducible `K[G]`-representation with a `G`-stable full `R`-lattice whose residual semisimplification has constituents `ρbar₁` and `ρbar₂` to a nonzero injective `k`-linear embedding `k →ₗ[k] H¹(G, Hom_k(ρbar₂, ρbar₁))`.

**Main definitions**

- `PaperLib.NumberTheory.GaloisDeformation.firstCohomologyEquivOfLinearEquiv`: functorial `R`-linear isomorphism on `FirstCohomology G` induced by a `G`-equivariant `R`-linear equivalence.
- `PaperLib.NumberTheory.GaloisDeformation.blockGMAAdjointLinHomEquiv`: `S`-linear equivalence `BlockGMAAdjoint ρ₁ ρ₂ S ≃ₗ[S] ((d₂ → S) →ₗ[S] (d₁ → S))`.
- `PaperLib.NumberTheory.GaloisDeformation.firstCohomologyBlockGMAAdjointEquivHom`: canonical `k`-linear equivalence `H¹(G, BlockGMAAdjoint ρ₁ ρ₂ k) ≃ₗ[k] H¹(G, Hom_k(ρ₂, ρ₁))`.

**Main results**

- `PaperLib.NumberTheory.GaloisDeformation.blockGMAAdjointLinHomEquiv_apply`: evaluation formula for `blockGMAAdjointLinHomEquiv`.
- `PaperLib.NumberTheory.GaloisDeformation.blockGMAAdjointLinHomEquiv_linHom`: `G`-equivariance of `blockGMAAdjointLinHomEquiv` with respect to `Representation.linHom`.
- `exists_nonzero_firstCohomology_linHom_of_semisimplification` (in `PaperLib.NumberTheory.GaloisDeformation`): nonzero injective `k`-linear embedding `k →ₗ[k] H¹(G, Hom_k(ρbar₂, ρbar₁))` from Ribet's lemma.

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


