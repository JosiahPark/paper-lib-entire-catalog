# Solid

Area `PaperLib.Condensed.Solid` of DeepMind's PaperLib: 12 modules, 277 public theorems, 256 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SolidMeasureNullSeqDual/MeasureDualTensor` | 9 | Specker's Theorem and Internal Hom Duality for Countable Products of `ℤ_disc` |
| `SolidMeasureNullSeqDual/NullSequenceEvaluation` | 31 | Light-Solid Evaluation and Block-Map Approximations |
| `SolidMeasureNullSeqDual/NullSequenceIdempotence` | 0 | Null-Sequence Tensor Idempotence in Light Condensed Abelian Groups |
| `SolidMeasureNullSeqDual/NullSequenceShift` | 9 | Extensions of the Null-Sequence Solidity Criterion to General Discrete Modules |
| `SolidMeasureNullSeqDual/NullSequenceSolidification` | 4 | Null-Sequence Solidification and Completed Solid Tensor Products |
| `SolidMeasureNullSeqDual/ProfiniteMeasureTensor` | 14 | Solid Profinite Free Modules, Discrete Abelian Duals, and Reflective Solidification |
| `SolidNullSequenceTensor/SolidCompletedTensor` | 46 | Universal Solid Completed Tensor Product, Distributivity, and Solidity Witnesses |
| `SolidNullSequenceTensor/SolidIntMeasures` | 73 | Solid Integer Measure Spaces, Solidity Closure, and Nöbeling–Specker Duality |
| `SolidificationDerivedTensor/SolidificationTensorExactness` | 38 | Solidification Left Adjoint, Completed Tensor Product, and Exact Abelian Subcategory |
| `Stability/CategoricalClosure` | 29 | Solid Condensed Modules: Universal Property and Categorical Closure |
| `Stability/DiscreteSolid` | 8 | Solid Condensed Modules: Nöbeling Decomposition and Discrete Solidness |
| `Stability/NullSequence` | 16 | Solid Condensed Abelian Groups: Concrete Witnesses and Null-Sequence Extensions |

### Specker's Theorem and Internal Hom Duality for Countable Products of `ℤ_disc`

`PaperLib.Condensed.Solid.SolidMeasureNullSeqDual.MeasureDualTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidMeasureNullSeqDual/MeasureDualTensor.lean) · 9 public theorems · 29 definitions · 1,401 lines

This module formalizes Specker's theorem and internal hom duality in `LightCondAb` on the canonical `Condensed.NuclearLiquidSolid` carriers (`lightDiscreteInt`, `lightPiDiscreteInt`) under standard Lean axioms:

- **Specker's theorem**: `Condensed.SixFuncSolidMeasures.speckerHomEquivDirectSum` identifying `Hom_ℤ(∏_{i : I} ℤ, ℤ) ≃+ (I →₀ ℤ)` for every countable index type `I`.
- **Finite-support factorization**: `Condensed.SixFuncSolidMeasures.hom_lightProdInt_discrete_eq_sum_finset` showing every morphism `∏_{i : I} ℤ_disc ⟶ M_disc` in `LightCondAb` evaluates on `*`-sections as a finite linear combination over a finite subset of `I`, by compactness of the Cantor cube `I → Bool`.
- **Additive Hom duality**: `Condensed.SixFuncSolidMeasures.homLightProdIntDiscreteEquiv` giving `(lightPiDiscreteInt I ⟶ lightDiscrete M) ≃+ (I →₀ M)`.
- **Internal hom duality**: `PaperLib.Condensed.Solid.solidInternalHomProdToDiscreteDirectSumIso` proving `(ihom (lightPiDiscreteInt I)).obj (lightDiscrete M) ≅` `lightDiscrete (ModuleCat.of ℤ (I →₀ M))` in `LightCondAb`.

**Public declarations** (extracted from source; the module docstring lists none)

`speckerHomEquivDirectSum`, `hom_lightProdInt_discrete_eq_sum_finset`, `homLightProdIntDiscreteEquiv`, `homLightProdIntDiscreteEquiv_symm_single`, `homLightProdIntDiscreteEquiv_pi`, `homLightProdIntDiscreteEquiv_comp_right`, `homLightProdIntDiscreteEquiv_apply_single`, `homLightProdIntDiscreteEquiv_app_unit`, `ihomFreeLightDiscreteIso`, `solidInternalHomProdToDiscreteDirectSumIso`

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


### Light-Solid Evaluation and Block-Map Approximations

`PaperLib.Condensed.Solid.SolidMeasureNullSeqDual.NullSequenceEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidMeasureNullSeqDual/NullSequenceEvaluation.lean) · 31 public theorems · 19 definitions · 1,380 lines

This module provides the sheaf-theoretic and light-solid evaluation machinery underlying the null-sequence presentation of `∏_ℕ ℤ_disc` in `LightCondAb` under standard Lean axioms:

- **Null-sequence hom representation**: `Condensed.SixFuncSolidMeasures.nullSeqPHomEquiv` identifying morphisms `lightNullSeqGenerator ⟶ M` with sections on `ℕ∪{∞}` vanishing at `∞`.
- **Light-solid evaluation**: `Condensed.SixFuncSolidMeasures.evalShift`, `Condensed.SixFuncSolidMeasures.evalShift_natural`, `Condensed.SixFuncSolidMeasures.evalShift_disjoint_add`, `Condensed.SixFuncSolidMeasures.evalShift_compress`, and `Condensed.SixFuncSolidMeasures.evalShift_map`.
- **Block-decomposition evaluation**: `Condensed.SixFuncSolidMeasures.blockPsi`, `Condensed.SixFuncSolidMeasures.evalBlockD`, `Condensed.SixFuncSolidMeasures.evalBlockD_eq_of_le`, `Condensed.SixFuncSolidMeasures.evalBlockD_add`, and `Condensed.SixFuncSolidMeasures.evalBlockD_cancel`.
- **Sheaf helpers**: `Condensed.SixFuncSolidMeasures.sheaf_map_comp` and closed-cover uniqueness `Condensed.SixFuncSolidMeasures.sheaf_eq_of_two_closed_cover`.

**Public declarations** (extracted from source; the module docstring lists none)

`zSpanHom`, `nullSeqPHomEquiv`, `inftyProdMap`, `shiftProdMap`, `zeroSliceMap`, `evalShift`, `sumPrefix`, `idxBlock`, `posPartLC`, `negPartLC`, `lcNatMax`, `boundOfZ`, `blockPsi`, `evalBlockD`

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


### Null-Sequence Tensor Idempotence in Light Condensed Abelian Groups

`PaperLib.Condensed.Solid.SolidMeasureNullSeqDual.NullSequenceIdempotence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidMeasureNullSeqDual/NullSequenceIdempotence.lean) · 0 public theorems · 15 definitions · 672 lines

This module establishes the Clausen–Scholze tensor idempotence `lightNullSeqGenerator ⊗ lightNullSeqGenerator ≅ lightNullSeqGenerator` for the null-sequence generator `P = ker(ℤ[ℕ ∪ {∞}] → ℤ[*])` in `LightCondAb`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) via the continuous surjection `(ℕ ∪ {∞}) × (ℕ ∪ {∞}) ↠ ℕ ∪ {∞}` built from `Nat.pair` and the regular-topology equalizer condition.

**Main results**

- `PaperLib.Condensed.Solid.nullSeqPTensorNullSeqPIso`: canonical isomorphism `P ⊗ P ≅ P` in `LightCondAb`.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


### Extensions of the Null-Sequence Solidity Criterion to General Discrete Modules

`PaperLib.Condensed.Solid.SolidMeasureNullSeqDual.NullSequenceShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidMeasureNullSeqDual/NullSequenceShift.lean) · 9 public theorems · 9 definitions · 556 lines

This module extends the canonical light-solid framework `Condensed.NuclearLiquidSolid` (`SolidIntMeasures` and `SolidCompletedTensor`) without duplicating carriers, proving retract shift identities, the bijective precomposition criterion for light solidity, and light solidity of discrete condensed abelian groups `lightDiscrete M` for arbitrary `M : ModuleCat.{0} ℤ`, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Condensed.Solid.natUnionInftyInftyHom`: the continuous inclusion `* ⟶ ℕ∪{∞}` picking out `∞`.
- `PaperLib.Condensed.Solid.lightDiscrete`: discrete light condensed abelian group associated to a `ℤ`-module `M`.
- `PaperLib.Condensed.Solid.lightDiscreteIntEquivLC`: canonical additive equivalence between sections of `lightDiscreteInt` over `T` and `LocallyConstant T ℤ`.

**Main results**

- `PaperLib.Condensed.Solid.lightNullSeqInftySection_eq_hom`, `PaperLib.Condensed.Solid.lightNullSeqGeneratorRetract_r_comp_i`, `PaperLib.Condensed.Solid.lightNullSeqInftySection_comp_retract_r`, `PaperLib.Condensed.Solid.lightNullSeqGeneratorRetract_r_comp_shift`: compatibility identities for the infinity section, retract projection, and shift operator on `lightNullSeqGenerator`.
- `PaperLib.Condensed.Solid.isSolid_iff_bijective_precomp`: characterization of `IsSolid M` via bijectivity of precomposition with `oneSubNullSeqShift ▷ (LightCondensed.free ℤ).obj S`.
- `PaperLib.Condensed.Solid.lightDiscrete_int_eq`, `PaperLib.Condensed.Solid.lightDiscreteIntEquivLC_natural`: identification and naturality of `lightDiscrete (ModuleCat.of ℤ ℤ)` with `lightDiscreteInt`.
- `PaperLib.Condensed.Solid.isSolid_lightDiscrete`: `IsSolid (lightDiscrete M)` for every `M : ModuleCat.{0} ℤ`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


### Null-Sequence Solidification and Completed Solid Tensor Products

`PaperLib.Condensed.Solid.SolidMeasureNullSeqDual.NullSequenceSolidification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidMeasureNullSeqDual/NullSequenceSolidification.lean) · 4 public theorems · 17 definitions · 1,074 lines

This module establishes the Clausen--Scholze null-sequence presentation of `∏_ℕ ℤ_disc` and the completed solid tensor product formula for countable products of discrete integers on the canonical `Condensed.NuclearLiquidSolid` carriers under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.Solid.nullSeqToProdNat`: canonical morphism `lightNullSeqGenerator ⟶ lightPiDiscreteInt ℕ` whose `k`-th coordinate evaluates on `ℕ∪{∞}` to the indicator `1_{{k}}`.
- `PaperLib.Condensed.Solid.nullSeqProdIntHomEquiv`: additive isomorphism `(lightPiDiscreteInt ℕ ⟶ M) ≃+ (lightNullSeqGenerator ⟶ M)` induced by precomposition with `nullSeqToProdNat` for every light-solid condensed abelian group `M`.
- `PaperLib.Condensed.Solid.solidifyNullSeqPIsoProdInt`: solidification isomorphism `P^■ ≅ ∏_ℕ ℤ_disc` in `LightCondAb`.
- `PaperLib.Condensed.Solid.solidTensorProductProdIntCompletedProdIso`: completed solid tensor product isomorphism `(∏_I ℤ_disc) ⊗^■ (∏_J ℤ_disc) ≅ ∏_{I × J} ℤ_disc` for all countable index types `I` and `J`.

**Main results**

- `PaperLib.Condensed.Solid.nullSeqProdIntHomEquiv_apply`, `PaperLib.Condensed.Solid.nullSeqToProdNat_comp_nullSeqProdIntHomEquiv_symm`: forward and universal extension formulas for `nullSeqProdIntHomEquiv`.
- `PaperLib.Condensed.Solid.solidifyUnit_comp_solidifyNullSeqPIsoProdInt_hom`, `PaperLib.Condensed.Solid.nullSeqToProdNat_comp_solidifyNullSeqPIsoProdInt_inv`: factorization identities for `solidifyNullSeqPIsoProdInt`.

**Sources**: Bhatt & Scholze 2015, *The pro-étale topology for schemes*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Solid Profinite Free Modules, Discrete Abelian Duals, and Reflective Solidification

`PaperLib.Condensed.Solid.SolidMeasureNullSeqDual.ProfiniteMeasureTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidMeasureNullSeqDual/ProfiniteMeasureTensor.lean) · 14 public theorems · 30 definitions · 1,062 lines

This module develops the dual-measure presentation and product decompositions of solidified profinite free abelian groups together with the reflective solidification functor and solid tensor product on `LightCondAb`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main definitions**

- `PaperLib.Condensed.Solid.discreteAbDual`, `PaperLib.Condensed.Solid.discreteAbDualSectionEquiv`, `PaperLib.Condensed.Solid.discreteAbDualIsoOfAddEquiv`: the dual condensed abelian group `T ↦ Hom_ℤ(M, C(T, ℤ))`, its sectionwise identification, and invariance under `M ≃+ N`.
- `PaperLib.Condensed.Solid.profiniteSolidIsoDiscreteAbDual` and `PaperLib.Condensed.Solid.lightProfiniteSolidIsoDiscreteAbDual`: dual presentation of `ℤ[X]^\solid` as `discreteAbDual (LocallyConstant X ℤ)` for profinite and light profinite spaces.
- `PaperLib.Condensed.Solid.solidFreeProfiniteIsoInfiniteIntProduct` and `PaperLib.Condensed.Solid.solidFreeProfiniteIsoFiniteIntProduct`: product decompositions of `ℤ[S]^\solid` for light profinite spaces `S` into `∏_ℕ ℤ_disc` (when `Infinite S`) and `∏_S ℤ_disc` (when `Finite S`).
- `PaperLib.Condensed.Solid.solidOrthogonalClass`, `PaperLib.Condensed.Solid.SolidLightAb`, `PaperLib.Condensed.Solid.solidify`, `PaperLib.Condensed.Solid.solidifyAdjunction`, `PaperLib.Condensed.Solid.solidifyUnit`, `PaperLib.Condensed.Solid.solidTensorProduct`, `PaperLib.Condensed.Solid.solidTensorProductMapIso`, `PaperLib.Condensed.Solid.solidifyHomEquiv`, and `PaperLib.Condensed.Solid.solidifyIsoOfIsSolid`: genuine left-adjoint solidification and completed solid tensor product in `LightCondAb`.

**Main results**

- `PaperLib.Condensed.Solid.countable_locallyConstant_int`, `PaperLib.Condensed.Solid.countable_chooseBasisIndex_locallyConstant`, `PaperLib.Condensed.Solid.infinite_chooseBasisIndex_locallyConstant`, and `PaperLib.Condensed.Solid.nonempty_chooseBasisIndex_equiv_nat`: countability and enumeration of the Nöbeling basis index of `LocallyConstant S ℤ` for light profinite spaces `S`.
- `PaperLib.Condensed.Solid.sheafToPresheaf_preservesFilteredColimits`, `PaperLib.Condensed.Solid.isCardinalPresentable_freeLight`, and `PaperLib.Condensed.Solid.isCardinalPresentable_nullSeqPTensorFree`: filtered colimits and `ℵ₀`-presentability in `LightCondAb`.
- `PaperLib.Condensed.Solid.solidOrthogonalClass_isLocal_iff_isSolid`, `PaperLib.Condensed.Solid.isSolid_solidifyObj`, and `PaperLib.Condensed.Solid.isSolid_solidTensorProduct`: equivalence between `solidOrthogonalClass`-locality and light solidity, and solidity of solidified tensor products.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


### Universal Solid Completed Tensor Product, Distributivity, and Solidity Witnesses

`PaperLib.Condensed.Solid.SolidNullSequenceTensor.SolidCompletedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidNullSequenceTensor/SolidCompletedTensor.lean) · 46 public theorems · 22 definitions · 1,319 lines

Develops the universal solid completed tensor product `M ⊗^■ N` in `LightCondAb` (`IsLightSolidTensorProduct`), symmetry, solidification invariance, associativity, profinite product tensor identifications (`locallyConstantProdTensorEquiv`, `solidIntMeasureProdEquiv`), condensed solid tensor distributivity over profinite products and products of `ℤ` (`profiniteSolidProdIsoPiDiscrete`, `profiniteSolid_prod_distributive_universal`, `finsuppTensorDualEquiv`), and concrete nonzero positive and negative witnesses for both condensed and light solidity, all proved under standard Lean axioms.

**Main results**

- `Condensed.NuclearLiquidSolid.IsLightSolidification`, `.IsLightSolidTensorProduct`, `.isoAssocOfIsLightSolidTensorProduct`: universal solidification and solid completed tensor product in `LightCondAb`, with symmetry, solidification invariance, associativity, and unit laws.
- `Condensed.NuclearLiquidSolid.locallyConstantProdTensorEquiv`, `.solidIntMeasureProdEquiv`: `LC(S, ℤ) ⊗_ℤ LC(T, ℤ) ≃ₗ[ℤ] LC(S × T, ℤ)` and dual solid measure product equivalence.
- `Condensed.NuclearLiquidSolid.profiniteSolidProdIsoPiDiscrete`, `.profiniteSolid_prod_distributive_universal`, `.lightPiDiscreteIntTensorIso`, `.solidCompletedTensor_prod_distributive`, `.finsuppTensorDualEquiv`: solid tensor distributivity over finite/profinite products and dual free-module products.
- `Condensed.NuclearLiquidSolid.solid_positive_witnesses`, `.lightSolid_positive_and_negative_witnesses`, `.not_isSolid_lightNullSeqGenerator`: positive and negative witnesses for condensed and light solidity.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


### Solid Integer Measure Spaces, Solidity Closure, and Nöbeling–Specker Duality

`PaperLib.Condensed.Solid.SolidNullSequenceTensor.SolidIntMeasures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidNullSequenceTensor/SolidIntMeasures.lean) · 73 public theorems · 33 definitions · 988 lines

Develops the Clausen–Scholze theory of profinite integer measure spaces `ℤ[S]■ = lim_q ℤ[S_q]`, light and condensed solidity with full abelian and internal-hom closure, Nöbeling–Specker duality for `ℕ ∪ {∞}`, and universal null-sequence extension for solid and discrete abelian groups, all proved under standard Lean axioms.

**Main results**

- `Condensed.NuclearLiquidSolid.SolidIntMeasureSpace`, `.evalLCEquiv`: compatible integer measures over `DiscreteQuotient S` for compact `S`, canonically `≃+` to `LocallyConstant S ℤ →+ ℤ`.
- `Condensed.NuclearLiquidSolid.IsSolid`, `.isSolid_ihom`: light solidity in `LightCondAb`, closed under isomorphisms, limits, products, retracts, kernels, extensions, cokernels, and `ihom`.
- `Condensed.NuclearLiquidSolid.IsCondensedSolid`, `.natUnionInftySolidIsoPiNat`: condensed solidity in `CondensedAb`, explicit `speckerStepBasis`, and `ℤ[ℕ ∪ {∞}]■ ≅ ∏_ℕ ℤ`.
- `Condensed.NuclearLiquidSolid.discrete_nullSeq_extends_uniquely_to_prodNat`: universal extension of null sequences into discrete abelian groups to continuous homomorphisms `(ℕ → ℤ) →+ M`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


### Solidification Left Adjoint, Completed Tensor Product, and Exact Abelian Subcategory

`PaperLib.Condensed.Solid.SolidificationDerivedTensor.SolidificationTensorExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidificationDerivedTensor/SolidificationTensorExactness.lean) · 38 public theorems · 35 definitions · 1,447 lines

Constructs the idempotent solidification left adjoint (`PaperLib.Condensed.Solid.solidification_leftAdjoint_idempotent`), completed solid tensor product (`PaperLib.Condensed.Solid.solidProfiniteMeasure_prod_completedTensor`), and exact abelian structure (`PaperLib.Condensed.Solid.solidModule_exactAbelian_internalHomClosed`) on `PaperLib.Condensed.Solid.SolidLightMod R ⊆ LightCondMod.{0} R`, together with the separation results `PaperLib.Condensed.Solid.discreteMod_isLightSolid`, `PaperLib.Condensed.Solid.discreteIntLight_isLightSolid_and_nonzero`, and `PaperLib.Condensed.Solid.realsTopLightCond_solidification_eq_zero`.

**Main definitions**

- `PaperLib.Condensed.Solid.idSubShift`: the null-sequence test operator `1 - shift` on `nullSeqGenerator R`.
- `PaperLib.Condensed.Solid.isLightSolidProperty`, `PaperLib.Condensed.Solid.SolidLightMod`: orthogonality-characterized light solid `R`-modules and their full subcategory.
- `PaperLib.Condensed.Solid.lightSolidification`, `PaperLib.Condensed.Solid.lightSolidificationAdj`: the reflective solidification left adjoint and adjunction.
- `PaperLib.Condensed.Solid.solidTensor`: the completed solid tensor product `L(ιM ⊗ ιN)`.
- `PaperLib.Condensed.Solid.realsTopLightCond`: the light condensed abelian group `S ↦ C(S, ℝ)`.

**Main results**

- `PaperLib.Condensed.Solid.solidification_leftAdjoint_idempotent`: reflectivity, local finite presentability, and idempotence of light solidification.
- `PaperLib.Condensed.Solid.solidProfiniteMeasure_prod_completedTensor`: symmetric monoidal closed structure on `SolidLightMod R`, colimit preservation, and profinite product compatibility.
- `PaperLib.Condensed.Solid.solidModule_exactAbelian_internalHomClosed`: exact abelian structure on `SolidLightMod R` and closure under small limits, small colimits, extensions, and internal homs.
- `PaperLib.Condensed.Solid.discreteMod_isLightSolid`, `PaperLib.Condensed.Solid.realsTopLightCond_solidification_eq_zero`: solidity of discrete modules and vanishing of `lightSolidification ℤ` on `realsTopLightCond`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Solid Condensed Modules: Universal Property and Categorical Closure

`PaperLib.Condensed.Solid.Stability.CategoricalClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/Stability/CategoricalClosure.lean) · 29 public theorems · 5 definitions · 348 lines

This module develops the universal-property API and categorical closure theorems for solid condensed `R`-modules (`CondensedMod.IsSolid R`) on top of Mathlib's solidification right Kan extension `Condensed.profiniteSolid`.

**Main results**

- **Universal property & localization API**: `Condensed.SolidStability.isSolid_iff_bijective`, `Condensed.SolidStability.isSolid_iff_existsUnique`, `Condensed.SolidStability.solidLift`, `Condensed.SolidStability.solidLiftEquiv`, `Condensed.SolidStability.solidLiftAddEquiv`, and `Condensed.SolidStability.solidSectionEquiv`.
- **Categorical closure**: invariance under isomorphism (`isSolid_of_iso`, `isSolid_iff_of_iso`), closure under retracts (`isSolid_retract`), zero objects (`isSolid_of_isZero`, `isSolid_zero`), arbitrary limits (`isSolid_of_isLimit`, `isSolid_limit`), arbitrary products (`isSolid_prod`, `isSolid_binProd`, `isSolid_biprod`), kernels (`isSolid_kernel`), equalizers (`isSolid_equalizer`), and pullbacks (`isSolid_pullback`).

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Solid Condensed Modules: Nöbeling Decomposition and Discrete Solidness

`PaperLib.Condensed.Solid.Stability.DiscreteSolid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/Stability/DiscreteSolid.lean) · 8 public theorems · 31 definitions · 1,418 lines

This module proves Scholze's product decomposition `R[X]^\solid ≅ ∏_I R_disc` for profinite spaces `X` via Nöbeling's theorem (`LocallyConstant.freeOfProfinite`) and establishes that every discrete condensed `R`-module, every solidified free profinite module `R[X]^\solid`, and every small limit of discrete condensed `R`-modules is solid.

**Main results**

- `Condensed.SolidStability.discreteRingMod` and `Condensed.SolidStability.discreteFinFree`: the discrete condensed `R`-module `R_disc` and finite free discrete functor.
- `Condensed.SolidStability.finFreeIsoDiscrete`: natural isomorphism identifying `R[S]` on a finite set `S` with the discrete condensed `R`-module `LocallyConstant(-, ULift S →₀ R)`.
- `Condensed.SolidStability.profiniteSolidIsoPiDiscrete`: Scholze's product decomposition `R[X]^\solid ≅ ∏_I R_disc` indexed by a Nöbeling basis of `LocallyConstant X ℤ`.
- `Condensed.SolidStability.isSolid_discrete_bridge` and `Condensed.SolidStability.isSolid_constantSheaf_discrete`: every discrete condensed `R`-module is solid.
- `Condensed.SolidStability.isSolid_profiniteSolid` and `Condensed.SolidStability.isSolid_cofilteredLimit_discrete`: every `R[X]^\solid` and every small (in particular cofiltered) limit of discrete condensed `R`-modules is solid.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Bhatt & Scholze 2015, *The pro-etale topology for schemes*


### Solid Condensed Abelian Groups: Concrete Witnesses and Null-Sequence Extensions

`PaperLib.Condensed.Solid.Stability.NullSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/Stability/NullSequence.lean) · 16 public theorems · 11 definitions · 305 lines

This module constructs concrete, non-zero solid condensed abelian groups (`ℤ`, `ℤ/nℤ`, `ℤ_p = lim_n ℤ/p^nℤ`, and `∏_ℕ ℤ`) and establishes unique extension and vanishing lemmas for solidification on the convergent-sequence profinite space `ℕ∪{∞}`.

**Main results**

- **Concrete solid abelian groups & non-vacuity witnesses**: discrete `ℤ` (`discreteInt`), finite cyclic groups `ℤ/nℤ` (`discreteZMod`), `p`-adic integers `ℤ_p = lim_n ℤ/p^nℤ` (`pAdicCondensedInt`), and `∏_ℕ ℤ` (`prodNatDiscreteInt`), each proved solid and non-zero.
- **Null-sequence map extensions**: unique solid extension of maps and sections on the convergent sequence profinite space `ℕ∪{∞}` (`nullSeqMap_extends_uniquely_to_solid`, `nullSeqSection_extends_uniquely_to_solid`, `nullSeqSolidExtend_comp_infty`, `isSolid_nullSeqSolid`).

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


