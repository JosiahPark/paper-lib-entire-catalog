# Group Homology

Area `PaperLib.GroupTheory.GroupHomology` of DeepMind's PaperLib: 9 modules, 312 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DimensionShift` | 76 | Free Acyclicity, Downward Dimension Shifting, and Sylow Transfer in Group Homology |
| `FiveTerm/Coinvariants` | 43 | Induced Coinvariants, Coinflation, and the Coinvariant Connecting Sequence |
| `FiveTerm/ExactSequence` | 29 | Five-Term Exact Sequence in Group Homology, Corollaries, and Sharpness Witnesses |
| `FiveTerm/Transgression` | 12 | Algebraic Homological Transgression and Change-of-Groups Naturality |
| `HopfFormula/Examples` | 11 | Concrete Hopf Formula Calculations |
| `HopfFormula/FreeGroup` | 31 | Fox Free Resolution and Homology of Free Groups |
| `HopfFormula/MutualCommutator` | 14 | Mutual Commutator Quotients, Hopf Functoriality, and Integral Conjugation Coinvariants |
| `HopfFormula/Theorem` | 16 | Presentation Five-Term Sequence, Hopf's Formula, and Lift Naturality |
| `InnerConjugation` | 80 | Conjugation Functoriality and Triviality of Inner Automorphisms in Group Homology |

### Free Acyclicity, Downward Dimension Shifting, and Sylow Transfer in Group Homology

`PaperLib.GroupTheory.GroupHomology.DimensionShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/DimensionShift.lean) · 76 public theorems · 34 definitions · 930 lines

Free group-ring module acyclicity, downward and augmentation dimension shifting, and coprime-index and Sylow transfer injectivity and vanishing for `groupHomology` over any commutative ring `k` and group `G`, building on `Mathlib` and `TauCeti`.

**Main declarations**

- `Rep.freeIsoIndBot`, `Rep.indBotTensorIso`, `Rep.freeTensorIsoIndBot`, `Rep.tensorFreeIsoIndBot`.
- `groupHomology.dimensionShiftDownIso`, `groupHomology.dimensionShiftDownResIso`, `groupHomology.augmentationShiftIso`, `groupHomology.augmentationShiftResIso`, `groupHomology.augmentationShiftZeroIso`, `groupHomology.abelianizationTensorEquivAugmentationCoinvariants`.
- `groupHomology.transferRetractionOfIsUnitIndex`, `groupHomology.coresSectionOfIsUnitIndex`, `groupHomology.eq_zero_iff_forall_prime_exists_transfer_sylow_eq_zero`, `groupHomology.isZero_of_isZero_sylow`, `groupHomology.SymThree`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### Induced Coinvariants, Coinflation, and the Coinvariant Connecting Sequence

`PaperLib.GroupTheory.GroupHomology.FiveTerm.Coinvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/FiveTerm/Coinvariants.lean) · 43 public theorems · 22 definitions · 625 lines

Coinflation, quotient coinvariants of induced modules, transitivity of coinvariants, and the four-term `(G ⧸ N)`-equivariant coinvariant connecting sequence (split into two functorial short exact sequences in `Rep k (G ⧸ N)`) underlying the homological five-term exact sequence.

**Main declarations**

- `Rep.indBotMk`, `Rep.quotientToCoinvariantsIndBotTo`, `Rep.indBotToQuotientToCoinvariants`, `Rep.quotientToCoinvariantsIndBotIso`, `Rep.quotientToCoinvariantsMap`, `Rep.quotientCoinvariantsEquiv`, `Rep.indBotCoinvariantsToQuotientEquiv`.
- `groupHomology.isZero_quotientToCoinvariants_indBot_succ`, `groupHomology.coinf`, `groupHomology.coinf_naturality`, `groupHomology.isIso_coinf_zero`, `groupHomology.epi_coinf_one`, `groupHomology.coinf_one_surjective`, `groupHomology.shiftSES`, `groupHomology.range_eq_ker_of_linearEquiv`, `groupHomology.map_zero_comp_H0Iso_hom`.
- `groupHomology.coinvariantConnectingHom`, `groupHomology.mono_coinvariantConnectingHom`, `groupHomology.coinvariantFourTermLeftShortComplex_exact`, `groupHomology.coinvariantFourTermRightShortComplex_exact`, `groupHomology.coinvariantIndBotKer`, `groupHomology.coinvariantIndBotShortComplex_shortExact`, `groupHomology.coinvariantShiftShortComplex_shortExact`, `groupHomology.coinvariantIndBotShortComplexMap`, `groupHomology.coinvariantShiftShortComplexMap`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hilton & Stammbach 1997](https://doi.org/10.1007/978-1-4419-8566-8), *A Course in Homological Algebra*


### Five-Term Exact Sequence in Group Homology, Corollaries, and Sharpness Witnesses

`PaperLib.GroupTheory.GroupHomology.FiveTerm.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/FiveTerm/ExactSequence.lean) · 29 public theorems · 11 definitions · 596 lines

Exactness of the five-term homology sequence `H₂(G, A) ⟶ H₂(G ⧸ N, A_N) ⟶ H₁(N, A)_{G ⧸ N} ⟶ H₁(G, A) ⟶ H₁(G ⧸ N, A_N) ⟶ 0` at every term, injectivity/surjectivity/isomorphism criteria for transgression and coinflation, unconditional `Nat.card` and field `Module.finrank` identities, and concrete `C₄` and `C₃ ⋊ C₂` sharpness witnesses.

**Main declarations**

- `groupHomology.fiveTermH1ShortComplex`, `groupHomology.fiveTermH1ShortComplex_exact`, `groupHomology.fiveTermConjCoinvariantsShortComplex`, `groupHomology.fiveTermConjCoinvariantsShortComplex_exact`, `groupHomology.fiveTermH2QuotientShortComplex`, `groupHomology.fiveTermH2QuotientShortComplex_exact`.
- `groupHomology.epi_transgression_iff`, `groupHomology.epi_transgression_iff_isIso_coinf_one`, `groupHomology.epi_coinf_two_iff_transgression_eq_zero`, `groupHomology.epi_coinf_two_iff_mono_coresFromConjCoinvariants`, `groupHomology.mono_transgression_iff`, `groupHomology.transgressionIsoOfIsZero`, `groupHomology.transgressionKerLinearEquivOfIsZero`.
- `groupHomology.natCard_H2_quotient_mul_natCard_H1`, `groupHomology.natCard_H2_quotient_mul_natCard_H1_of_subsingleton`, `groupHomology.finrank_H2_quotient_add_finrank_H1`.
- `groupHomology.CyclicFour.isIso_transgression`, `groupHomology.CyclicFour.transgression_ne_zero`, `groupHomology.DihedralThree.not_isZero_H1_and_epi_coinf_two`, `groupHomology.exists_transgression_ne_zero`, `groupHomology.exists_epi_coinf_two_of_not_isZero_H1`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hilton & Stammbach 1997](https://doi.org/10.1007/978-1-4419-8566-8), *A Course in Homological Algebra*


### Algebraic Homological Transgression and Change-of-Groups Naturality

`PaperLib.GroupTheory.GroupHomology.FiveTerm.Transgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/FiveTerm/Transgression.lean) · 12 public theorems · 11 definitions · 394 lines

Construction of the algebraic homological transgression homomorphism `τ_{A, N} : H₂(G ⧸ N, A_N) ⟶ H₁(N, A)_{G ⧸ N}` via downward dimension shifting, together with its naturality in `G`-equivariant coefficient morphisms and full change-of-groups naturality.

**Main declarations**

- `groupHomology.transgressionUpperIso`, `groupHomology.transgressionLower`, `groupHomology.transgression`, `groupHomology.transgression_def`.
- `groupHomology.transgressionUpperIso_hom_naturality`, `groupHomology.transgressionLower_naturality`, `groupHomology.transgression_naturality`.
- `groupHomology.normalSubgroupMap`, `groupHomology.normalSubgroupResHom`, `groupHomology.quotientToCoinvariantsResHom`, `groupHomology.quotientHomologyRepResHom`, `groupHomology.conjCoinvariantsChangeOfGroups`, `groupHomology.transgression_changeOfGroups`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Hilton & Stammbach 1997](https://doi.org/10.1007/978-1-4419-8566-8), *A Course in Homological Algebra*


### Concrete Hopf Formula Calculations

`PaperLib.GroupTheory.GroupHomology.HopfFormula.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/HopfFormula/Examples.lean) · 11 public theorems · 14 definitions · 376 lines

Explicit calculations of second integral homology via Hopf's formula and Heisenberg central extensions: `H₂(ℤ × ℤ, ℤ) ≃+ ℤ`, `H₂(C₂ × C₂, ℤ) ≃+ ZMod 2` (cardinality `2`, nontrivial), and `H₂(C₂, ℤ) = 0`.

**Main declarations**

- `groupHomology.basic_commutator_notMem_mutualCommutator`, `groupHomology.commutatorFreeTwoQuotientMulEquiv`, `groupHomology.H2AbelianizationFreeTwoAddEquiv`.
- `groupHomology.freeAbelianTwoPres`, `groupHomology.freeAbelianTwoPres_surjective`, `groupHomology.H2FreeAbelianTwoAddEquiv`, `groupHomology.nontrivial_H2_freeAbelianTwo`.
- `groupHomology.KleinFour`, `groupHomology.kleinFourPres`, `groupHomology.kleinFourPres_surjective`, `groupHomology.kleinFourHopfAddEquiv`, `groupHomology.H2KleinFourAddEquiv`, `groupHomology.natCard_H2_kleinFour`, `groupHomology.nontrivial_H2_kleinFour`, `groupHomology.isZero_H2_cyclicTwo`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Hopf 1941](https://doi.org/10.1007/bf02565622), *Fundamentalgruppe und zweite Bettische Gruppe*


### Fox Free Resolution and Homology of Free Groups

`PaperLib.GroupTheory.GroupHomology.HopfFormula.FreeGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/HopfFormula/FreeGroup.lean) · 31 public theorems · 8 definitions · 437 lines

Fox free-module isomorphism `F_k[F(α)](α) ≅ I_{F(α)}` of the free-group augmentation ideal over any commutative ring `k` and arbitrary generator type `α`, short exactness of the tensored augmentation sequence, vanishing of free-group and subgroup homology in degrees `≥ 2`, and the `k`-linear identification `H₁(F(α), A) ≃ₗ[k] (α →₀ A.V)` for trivial coefficients `A`.

**Main declarations**

- `Rep.foxFreeToAugmentationIdeal`, `Rep.wordTotalFoxDeriv`, `Rep.totalFoxDeriv`, `Rep.totalFoxDeriv_single_one_mul`, `Rep.augmentationIdealToFoxFree`, `Rep.augmentationι_foxFreeToAugmentationIdeal_totalFoxDeriv`, `Rep.foxAugmentationIdealIso`.
- `Rep.shortExact_augmentationSES_tensorRight`, `Rep.shortExact_res_augmentationSES_tensorRight`.
- `groupHomology.isZero_freeGroup_add_two`, `groupHomology.subsingleton_freeGroup_add_two`, `groupHomology.isZero_res_freeGroup_add_two`.
- `groupHomology.finsuppToH1FreeGroup`, `groupHomology.finsuppToH1FreeGroup_bijective`, `groupHomology.H1FreeGroupLinearEquiv`, `groupHomology.nontrivial_H1_freeGroup`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*


### Mutual Commutator Quotients, Hopf Functoriality, and Integral Conjugation Coinvariants

`PaperLib.GroupTheory.GroupHomology.HopfFormula.MutualCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/HopfFormula/MutualCommutator.lean) · 14 public theorems · 9 definitions · 353 lines

Group-theoretic infrastructure for Hopf's second integral homology formula: normality and commutativity of the mutual commutator quotient `R ⧸ [F, R]` and the Hopf commutator quotient `(R ⊓ [F, F]) ⧸ [F, R]`, identification of the Hopf quotient with `ker(R ⧸ [F, R] → Fᵃᵇ)`, functoriality of the Hopf quotient along subgroup-preserving homomorphisms and presentation lifts, and the canonical integral conjugation-coinvariants isomorphism `H₁(R, ℤ)_{F ⧸ R} ≃+ Additive (R ⧸ [F, R])`.

**Main declarations**

- `groupHomology.instNormalMutualCommutatorSubgroupOf`, `groupHomology.commutator_le_mutualCommutatorSubgroupOf`, `groupHomology.mutualCommutator_le_inf_commutator`, `groupHomology.instCommGroupRelatorQuotient`, `groupHomology.instNormalMutualCommutatorInf`, `groupHomology.instCommGroupHopfQuotient`.
- `groupHomology.relatorQuotToAbelianization`, `groupHomology.hopfSubgroupAddEquivKer`.
- `groupHomology.map_mutualCommutator_le_of_le_comap`, `groupHomology.map_inf_commutator_le_of_le_comap`, `groupHomology.hopfQuotientMapOfLeComap`, `groupHomology.hopfQuotientMap`.
- `groupHomology.conjCoinvariantsTrivialIntAddEquiv`, `groupHomology.relatorQuotToAbelianization_conjCoinvariantsTrivialIntAddEquiv`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hopf 1941](https://doi.org/10.1007/bf02565622), *Fundamentalgruppe und zweite Bettische Gruppe*; [Janelidze 2007](https://doi.org/10.1007/s10485-007-9107-2), *Galois Groups, Abstract Commutators, and Hopf Formula*


### Presentation Five-Term Sequence, Hopf's Formula, and Lift Naturality

`PaperLib.GroupTheory.GroupHomology.HopfFormula.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/HopfFormula/Theorem.lean) · 16 public theorems · 8 definitions · 413 lines

The integral presentation five-term exact sequence `H₂(F, ℤ) ⟶ H₂(G, ℤ) ⟶ R ⧸ [F, R] ⟶ Fᵃᵇ ⟶ Gᵃᵇ ⟶ 0` for any surjective group homomorphism `p : F →* G` with `R = p.ker`, Hopf's second integral homology isomorphism `H₂(G, ℤ) ≃+ Additive ((R ⊓ [F, F]) ⧸ [F, R])` whenever `H₂(F, ℤ) = 0` (and unconditionally for free presentations `p : FreeGroup α →* G`), and naturality and lift-independence across presentation lifts.

**Main declarations**

- `groupHomology.presentationH2Iso`, `groupHomology.map_trivial_two_eq_coinf_comp_presentationH2Iso`, `groupHomology.presentationTransgression`.
- `groupHomology.range_map_H2_eq_ker_presentationTransgression`, `groupHomology.range_presentationTransgression_eq_ker_relatorQuotToAbelianization`, `groupHomology.range_relatorQuotToAbelianization_eq_ker_abelianizationMap`, `groupHomology.abelianizationMap_toAdditive_surjective`.
- `groupHomology.hopfAddEquiv`, `groupHomology.hopfSubgroupAddEquivKer_hopfAddEquiv`, `groupHomology.hopfFreeAddEquiv`.
- `groupHomology.relatorQuotMap`, `groupHomology.presentationTransgression_naturality`, `groupHomology.hopfAddEquiv_naturality`, `groupHomology.hopfFreeAddEquiv_naturality`, `groupHomology.exists_presentation_lift`, `groupHomology.hopfQuotientMap_eq_comp_hopfAddEquiv_symm`, `groupHomology.hopfQuotientMap_eq_of_id`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hilton & Stammbach 1997](https://doi.org/10.1007/978-1-4419-8566-8), *A Course in Homological Algebra*; [Hopf 1941](https://doi.org/10.1007/bf02565622), *Fundamentalgruppe und zweite Bettische Gruppe*; [Janelidze 2007](https://doi.org/10.1007/s10485-007-9107-2), *Galois Groups, Abstract Commutators, and Hopf Formula*


### Conjugation Functoriality and Triviality of Inner Automorphisms in Group Homology

`PaperLib.GroupTheory.GroupHomology.InnerConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupHomology/InnerConjugation.lean) · 80 public theorems · 24 definitions · 927 lines

Conjugation functoriality, triviality of inner automorphisms in every degree, and quotient-group conjugation actions on normal-subgroup homology for `groupHomology` (`Rep k G` over any commutative ring `k` and group `G`):

1. **Inner conjugation and bar right translation**: `innerConjResHom` and `conjResHom` form covariant conjugated compatible pairs. On `Rep.barComplex`, `barRightMul` preserves augmentation and is `k[G]`-chain-homotopic to `𝟙` (`barRightMulHomotopyId`), identifying on bar coinvariants with `MonoidHom.barCoinvariantsMap` (`barCoinvariantsMap_innerConj`, `innerConjBarCoinvariantsHomotopyId`) and giving `map_innerConj_eq_id`, `map_eq_of_conj`, and explicit low-degree boundary formulas (`innerConjResHom_sub_eq_d₁₀_single`, `innerConjChainHomotopy₁`, `chainsMap₁_innerConj_sub`, `coe_mapCycles₁_innerConj_sub`).
2. **Normal-subgroup conjugation and quotient coinvariants**: for normal `N : Subgroup G`, `conjActMap` and `conjActLinearEquiv` act trivially on `N` and descend to `quotientHomologyRep` with coinvariants `conjCoinvariants`, projection `conjCoinvariantsMk`, and corestriction `coresFromConjCoinvariants`.
3. **Concrete `C₃ ⋊ C₂` witness**: on `groupCohomology.DihedralThree`, `groupHomology.DihedralThree` proves `H₁(C₃, ZMod 3) ≃ₗ[ℤ] ZMod 3`, `α_{s, 1}(z₀) = -z₀ ≠ z₀`, `α_{r, 1}(z₀) = z₀`, and `Subsingleton (conjCoinvariants trivialRep normalSubgroup 1)`.

**Main declarations**

- `groupHomology.innerConjResHom`, `groupHomology.conjResHom`, `groupHomology.barRightMulHom`, `groupHomology.barRightMul`, `groupHomology.barRightMulHomotopyId`, `groupHomology.barCoinvariantsMap_innerConj`, `groupHomology.innerConjBarCoinvariantsHomotopyId`.
- `groupHomology.map_innerConj_eq_id`, `groupHomology.map_eq_of_conj`, `groupHomology.innerConjResHom_sub_eq_d₁₀_single`, `groupHomology.innerConjChainHomotopy₁`, `groupHomology.chainsMap₁_innerConj_sub`, `groupHomology.coe_mapCycles₁_innerConj_sub`.
- `groupHomology.normalConjHom`, `groupHomology.normalConjResHom`, `groupHomology.conjActMap`, `groupHomology.conjActLinearEquiv`, `groupHomology.quotientHomologyRep`, `groupHomology.conjCoinvariants`, `groupHomology.conjCoinvariantsMk`, `groupHomology.coresFromConjCoinvariants`, `groupHomology.conjCoinvariantsMap`, `groupHomology.DihedralThree.dihedralThreeH1LinearEquiv`.

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


