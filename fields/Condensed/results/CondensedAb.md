# Condensed Ab

Area `PaperLib.Condensed.CondensedAb` of DeepMind's PaperLib: 5 modules, 305 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Exactness/GeneratorsInternalHom` | 47 | Condensed Abelian Groups: Stonean Exactness, Free Generators, and Internal Projectivity |
| `GrothendieckAB6InternHom/AbelianInternalHom` | 63 | Grothendieck AB6, Compact Projective Generators, Internal Hom, and Condensed Pontryagin Duals |
| `GrothendieckAxiomsExtOne/CompactProjectiveExactness` | 54 | Condensed Abelian Groups: Compact Projective Generators, AB3–AB6, and Discrete Homs |
| `HuberCauchyGroupInterop/LinearUniformCompletion` | 68 | Linear-Uniform Abelian Completion and Profinite Sheaf Bridge for Huber Localizations |
| `InternallyProjective/NullSequenceGenerators` | 73 | Grothendieck AB Axioms, Stonean Projective Generators, and Null-Sequence Free Modules |

### Condensed Abelian Groups: Stonean Exactness, Free Generators, and Internal Projectivity

`PaperLib.Condensed.CondensedAb.Exactness.GeneratorsInternalHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedAb/Exactness/GeneratorsInternalHom.lean) · 47 public theorems · 16 definitions · 1,115 lines

This module develops reusable exactness, generator, and internal projectivity API for condensed and light condensed `R`-modules (`CondensedMod R`, `CondensedAb`, `LightCondMod R`, `LightCondAb`) on top of Mathlib's sheaf-theoretic and monoidal-closed condensed infrastructure.

**Main results**

- `PaperLib.Condensed.AbExactness.evalStonean`: evaluation of a condensed `R`-module on an extremally disconnected (`Stonean`) test object `S`, proved to be additive and to preserve all small limits and small colimits (in particular finite limits and finite colimits, hence kernels, cokernels, and exact sequences).
- `PaperLib.Condensed.AbExactness.evalSectionAddMonoidHom`: the underlying additive group homomorphism on `S`-sections induced by a morphism of condensed `R`-modules.
- `PaperLib.Condensed.AbExactness.mono_iff_stonean_sections`, `PaperLib.Condensed.AbExactness.epi_iff_stonean_sections`, `PaperLib.Condensed.AbExactness.exact_iff_stonean_sections`, and `PaperLib.Condensed.AbExactness.shortExact_iff_stonean_sections`: sectionwise characterizations of monomorphisms, epimorphisms, exactness, and short exact sequences on `Stonean` test objects.
- Grothendieck `AB4`, `AB5`, and `AB4*` short-exactness packaging for products, coproducts, and filtered colimits in `CondensedMod R` (and countable products / `AB5` in `LightCondMod R`).
- `PaperLib.Condensed.AbExactness.freeCondensedModAdjunctionHomEquiv`: the canonical adjunction equivalence `((Condensed.free R).obj S.toCondensed ⟶ M) ≃ M.obj.obj ⟨S⟩` for every compact Hausdorff space `S`, together with its light-condensed counterpart and projectivity of free condensed modules `R[S]` for `S : Stonean`.
- `PaperLib.Condensed.AbExactness.discreteMod_exact_bridge`: exactness and exactness-reflection of the discrete (locally constant) condensed module functor.
- `PaperLib.Condensed.AbExactness.lightInternallyProjective_retract` and `PaperLib.Condensed.AbExactness.lightInternallyProjective_finiteBiproduct`: closure of internally projective light condensed modules under retracts and finite biproducts, together with the null-sequence generator witness `ker(R[ℕ∪{∞}] → R[*])`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


### Grothendieck AB6, Compact Projective Generators, Internal Hom, and Condensed Pontryagin Duals

`PaperLib.Condensed.CondensedAb.GrothendieckAB6InternHom.AbelianInternalHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedAb/GrothendieckAB6InternHom/AbelianInternalHom.lean) · 63 public theorems · 36 definitions · 1,403 lines

Foundations for condensed and light condensed abelian groups and modules under standard Lean axioms:

1. Grothendieck AB4/AB5/AB4*/AB6 and compact projective generators (`R[S]`, `S : Stonean`),
2. Closed symmetric monoidal tensor–internal-Hom adjunction and profinite probe evaluation,
3. Condensed descriptions of `PontryaginDual`: currying to `condContinuousHomToCircle` for locally compact abelian groups, light condensed `ihom` into `Circle` for discrete abelian groups, and discreteness of the condensed dual for compact abelian groups.

**Public declarations** (extracted from source; the module docstring lists none)

`ab6ProdDiagram`, `ab6ProdDiagram_obj`, `ab6ProdDiagram_map`, `ab6Comparison`, `ab6Comparison_ι_π`, `isFiltered_pi`, `isIso_ab6Comparison_moduleCat`, `isIso_ab6Comparison_condensedMod`, `isIso_ab6Comparison_condensedAb`, `freeStoneanCoyonedaIsoEval`, `freeStoneanCoyonedaIsoEval_hom_app`, `freeStoneanCoyonedaIsoEval_inv_app`, `freeStonean_preservesFilteredColimits_coyoneda`, `freeStonean_separating`, `freeStoneanCoverIndex`, `freeStoneanCover`, `freeStoneanCover_ι`, `epi_freeStoneanCover`, `condensedMod_freeStoneanCover_projective`, `condensedAb_pUnitFree_not_isZero`, `condensedAb_exactProdColim_compactProjectiveGen`, `lightCondTensorHomEquiv`, `lightCondTensorHomEquiv_apply`, `lightCondTensorHomEquiv_symm_apply`, `lightCondTensorHomEquiv_natural_left`, `lightCondTensorHomEquiv_natural_middle`, `lightCondTensorHomEquiv_natural_right`, `lightCondTensorHomEquiv_braiding`, `lightCondTensorHomAddEquiv`, `lightCondTensorHomAddEquiv_apply`, `lightCondTensorHomAddEquiv_symm_apply`, `lightCondTensorHomSwapEquiv`, `lightCondTensorHomSwapEquiv_apply`, `lightCondTensorHomSwapEquiv_symm_apply`, `lightCondIhomProbeEquiv`, `lightCondIhomProbeEquiv_apply`, `lightCondIhomProbeEquiv_symm_apply`, `lightCondIhomProbeEquiv_symm_curry`, `lightCondIhomProbeEquiv_curry_eq`, `lightCondIhomProbeEquiv_natural_left` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Morris 1977](https://doi.org/10.1017/cbo9780511600722), *Pontryagin Duality and the Structure of Locally Compact Abelian Groups*


### Condensed Abelian Groups: Compact Projective Generators, AB3–AB6, and Discrete Homs

`PaperLib.Condensed.CondensedAb.GrothendieckAxiomsExtOne.CompactProjectiveExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedAb/GrothendieckAxiomsExtOne/CompactProjectiveExactness.lean) · 54 public theorems · 23 definitions · 1,329 lines

This module establishes the foundational categorical and exactness properties of condensed `R`-modules `CondensedMod.{u} R` and condensed abelian groups `CondensedAb.{u}` under standard Lean axioms:

1. **Compact projective generators `R[S]` on `Stonean` spaces**: For every extremally disconnected compact Hausdorff space `S : Stonean.{u}`, the free condensed `R`-module `(Condensed.free R).obj S.toCondensed` is projective (`freeStonean_projective`), finitely presentable (`IsFinitelyPresentable.{u}` and `IsFinitelyPresentable.{u + 1}`), and preserves arbitrary coproducts via `preadditiveCoyoneda` (yielding `Hom(R[S], ∐ M_i) ≃+ ⨁_i Hom(R[S], M_i)` and finite-sum factorizations). The family `stoneanFreeObjProp R` is separating and detecting, yields explicit epimorphic presentations from coproducts of `R[S_i]`, and implies `EnoughProjectives (CondensedMod.{u} R)` (in particular `EnoughProjectives CondensedAb.{u}`).
2. **Simultaneous Grothendieck axioms `AB3`, `AB3*`, `AB4`, `AB4*`, `AB5`, and `AB6`**: We establish `IsIPC` (`AB6`, products commute with filtered colimits) in `Type v` (for small shapes), `ModuleCat.{u + 1} R`, extensive sheaves on `Stonean.{u}`, and `CondensedMod.{u} R`, packaging `AB3`, `AB3*`, `AB4`, `AB4*`, `AB5`, `AB6`, and exactness of products, coproducts, and filtered colimits on short exact sequences in `condensedAb_arbitraryProduct_colimit_exact`.
3. **Locally constant functions from discrete homs**: For `S : CompHaus.{u}` and `M : ModuleCat.{u + 1} R`, we construct canonical additive (and `ℤ`-linear) equivalences identifying `Hom(R[S], M_disc)` with `LocallyConstant S M`, together with `@[simp]` naturality and roundtrip rules (`condensedAb_discreteHom_localConstant_simp`).
4. **Non-vacuity witnesses**: We provide concrete non-zero compact projective generators `ℤ[Fin 2]` and `ℤ[*]`, an explicit rank-2 computation of `Hom(ℤ[Fin 2], ℤ_disc)`, and a non-trivial infinite-product filtered colimit witness for `AB6` in `CondensedAb.{u}`.

**Public declarations** (extracted from source; the module docstring lists none)

`freeStoneanHomEquiv`, `freeStoneanHomEquiv_comp_right`, `freeStoneanHomEquiv_comp_left`, `freeStoneanHomEquiv_symm_comp_right`, `freeStoneanHomEquiv_symm_comp_left`, `freeStonean_projective`, `freeAbStonean_projective`, `freeStonean_preservesColimitsOfShape_filtered`, `freeStonean_preservesFilteredColimitsOfSize`, `freeStonean_preservesFilteredColimits`, `freeStonean_preservesFilteredColimits_small`, `freeStonean_isFinitelyPresentable`, `freeStonean_isFinitelyPresentable_small`, `freeAbStonean_isFinitelyPresentable`, `freeAbStonean_isFinitelyPresentable_small`, `freeStonean_preadditiveCoyoneda_preservesColimitsOfShape`, `freeStonean_preadditiveCoyoneda_preservesCoproducts`, `freeStoneanCoproductHomEquiv`, `freeStoneanCoproductHomEquiv_symm_of`, `freeStoneanCoproductHomEquiv_comp_iota`, `freeStonean_hom_coproduct_factorization`, `stoneanFreeObjProp`, `stoneanFreeObjProp_mem_of_stonean`, `stoneanFreeObjProp_isSeparating`, `stoneanFreeObjProp_isDetecting`, `condensedMod_exists_epi_coproduct_freeStonean`, `condensedMod_enoughProjectives`, `condensedAb_enoughProjectives`, `condensedMod_freeExtrDisc_compactProjectiveGen`, `condensedAb_freeExtrDisc_compactProjectiveGen`, `isFiltered_pi`, `IsAB3`, `IsAB3Star`, `IsAB6`, `isAB3_iff`, `isAB3Star_iff`, `isAB6_iff_isIPC`, `ab6ProductColimitIso`, `isAB6_nonempty_iso`, `moduleCat_isIPC` …

**Literature-linked results**

- *theorem, broader than source* — Projectivity of free Stonean condensed modules from Gleason's theory. (1 declaration; Gleason 1958)

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*


### Linear-Uniform Abelian Completion and Profinite Sheaf Bridge for Huber Localizations

`PaperLib.Condensed.CondensedAb.HuberCauchyGroupInterop.LinearUniformCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedAb/HuberCauchyGroupInterop/LinearUniformCompletion.lean) · 68 public theorems · 11 definitions · 1,194 lines

This module develops the nonarchimedean linear-uniform abelian group structure, null-sequence convergent-sum duality, and profinite continuous-map sheaf exactness for Huber rational localizations `Aₛ` (equipped with `locUniformSpace`) and their separated completions `A⟨T/s⟩ = UniformSpace.Completion S` and `Presentation.completionLocObj`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.CondensedAb.locOpenAddSubgroupBasis`, `PaperLib.Condensed.CondensedAb.completionLocOpenAddSubgroupBasis`: antitone `ℕ`-indexed bases of open additive subgroups of `S` and `UniformSpace.Completion S` built from the localization ideal-image filtrations.
- `PaperLib.Condensed.CondensedAb.completionLocNullSeqSubgroup`, `PaperLib.Condensed.CondensedAb.completionLocNullSeqSmul`, `PaperLib.Condensed.CondensedAb.completionLocNullSeqDualityPairing`, `PaperLib.Condensed.CondensedAb.nullSeqDelta`: the subgroup `c₀(A⟨T/s⟩)` of null sequences, its `D̂`-action, the convergent-sum duality pairing `⟨c, u⟩ = ∑' n, c n * u n`, and Kronecker delta null sequences.
- `PaperLib.Condensed.CondensedAb.nullSeqOnePointExt`, `PaperLib.Condensed.CondensedAb.nullSeqOnePointProfinite`: extension of sequences `ℕ → G` to `OnePoint ℕ` sending `∞ ↦ 0` and the profinite object `OnePoint ℕ`.
- `PaperLib.Condensed.CondensedAb.profiniteContSumAddEquiv`, `PaperLib.Condensed.CondensedAb.profiniteContDiffHom`, `PaperLib.Condensed.CondensedAb.profiniteContRestrictionHomMap`: finite coproduct splitting, equalizer difference homomorphism `p₁^* - p₂^*`, and functorial restriction pushforward on spaces of continuous maps `C(X, G)`.

**Main results**

- `PaperLib.Condensed.CondensedAb.locUniformSpace_nonarchimedeanRing`, `PaperLib.Condensed.CondensedAb.locUniformSpace_hasBasis_nhds_zero`, `PaperLib.Condensed.CondensedAb.locUniformSpace_uniformity_hasBasis`, `PaperLib.Condensed.CondensedAb.completionLoc_nonarchimedeanRing`, `PaperLib.Condensed.CondensedAb.completionLoc_isClopen_idealImage`, `PaperLib.Condensed.CondensedAb.completionLoc_uniformity_hasBasis`, `PaperLib.Condensed.CondensedAb.completionLoc_cauchySeq_iff_tendsto_diff_zero`: nonarchimedean open-subgroup bases, clopenness, fundamental uniformity bases, `D̂`-linearity, and the consecutive-difference Cauchy sequence criterion on `S` and `A⟨T/s⟩`.
- `PaperLib.Condensed.CondensedAb.completionLoc_summable_iff_tendsto_zero`, `PaperLib.Condensed.CondensedAb.completionLoc_summable_ringOfDef_mul`, `PaperLib.Condensed.CondensedAb.completionLocNullSeqDualityPairing_eq_zero_of_forall_right`, `PaperLib.Condensed.CondensedAb.completionLocNullSeqDualityPairing_eq_zero_of_forall_left`, `PaperLib.Condensed.CondensedAb.completionLoc_tsum_mem_idealImage`, `PaperLib.Condensed.CondensedAb.completionLoc_map_tsum`, `PaperLib.Condensed.CondensedAb.nullSeq_iff_continuous_onePoint`: characterization of summability in `A⟨T/s⟩` as nullity, `D̂`-bilinear faithfulness and closed-subgroup stability of the duality pairing, continuous-homomorphism commutation, and the `OnePoint ℕ` bridge.
- `PaperLib.Condensed.CondensedAb.profiniteCont_pullback_injective`, `PaperLib.Condensed.CondensedAb.profiniteCont_equalizer_exact_iff`, `PaperLib.Condensed.CondensedAb.profiniteCont_sheaf_exact_sequence`, `PaperLib.Condensed.CondensedAb.profiniteCont_isLocallyConstant_mod_idealImage`, `PaperLib.Condensed.CondensedAb.profiniteCont_finite_range_mod_idealImage`, `PaperLib.Condensed.CondensedAb.condensedLoc_equalizerCondition`, `PaperLib.Condensed.CondensedAb.condensedLoc_completionLocObj_equalizerCondition`: surjective compact-Hausdorff cover equalizer exactness, local constancy and finiteness modulo `Îₙ`, and condensed Yoneda sheaf equalizer conditions.
- `PaperLib.Condensed.CondensedAb.locUniformSpace_discreteInt_nonarchimedeanAddGroup`: nonarchimedean localization uniformity on discrete `ℤ`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*; Engelking 1989, *General Topology*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley lectures on p-adic geometry*


### Grothendieck AB Axioms, Stonean Projective Generators, and Null-Sequence Free Modules

`PaperLib.Condensed.CondensedAb.InternallyProjective.NullSequenceGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedAb/InternallyProjective/NullSequenceGenerators.lean) · 73 public theorems · 33 definitions · 1,139 lines

This module develops four foundational pillars of condensed and light condensed abelian groups and modules under standard Lean axioms:

1. **Grothendieck AB Axioms (`AB3`, `AB3*`, `AB4`, `AB4*`, `AB5`) on `CondensedAb` and `CondensedMod R`**: we establish small coproducts and products, exactness of evaluation functors at extremally disconnected (`Stonean`) test objects, explicit preservation of epimorphisms by arbitrary small products via `Stonean` evaluations, preservation of monomorphisms by arbitrary small coproducts, and the unified package `condensedAb_ab5_exact_product` proving exactness of products and filtered colimits on short exact sequences.
2. **Projective Generators `ℤ[S]` for `S : Stonean`**: we characterize the free condensed `R`-module and free condensed abelian group on an extremally disconnected space via natural additive Yoneda equivalences, prove that each `ℤ[S]` is projective, show that the family `{ℤ[S]}` is separating, and construct an explicit epimorphism from a coproduct of copies of `ℤ[S]` onto any condensed abelian group (yielding `EnoughProjectives`).
3. **Internal-Hom Adjunction on `LightCondMod R`**: we package the symmetric monoidal closed adjunction `(A ⊗ B ⟶ C) ≃+ (A ⟶ (B ⟶[LightCondMod R] C))` as a natural additive equivalence in all three variables, prove the explicit `S`-sections characterization `(B ⟶[LightCondMod R] C)(S) ≃+ (B ⊗ R[S] ⟶ C)` with naturality, and establish the free-tensor compatibility isomorphism `R[S] ⊗ R[T] ≅ R[S × T]`.
4. **Convergent-Sequence Probes `ℕ ∪ {∞}` and Null-Sequence Free Generators `P = R[ℕ ∪ {∞}] / R[∞]`**: we construct the point-at-infinity inclusion and augmentation on `R[ℕ ∪ {∞}]`, define the quotient null-sequence free module `nullSequenceFreeModule R = cokernel (R[*] ⟶ R[ℕ ∪ {∞}])`, construct the canonical split short exact sequence, retract, kernel identification, and biproduct splitting `R[ℕ ∪ {∞}] ≅ R[*] ⊞ P`, prove `nullSequenceFreeModule_internallyProjective`, characterize morphisms out of `P` as null sequences in `M(ℕ ∪ {∞})`, and exhibit a non-zero null-sequence probe into discrete `ℤ` showing `nullSequenceFreeAb` is non-zero.

**Public declarations** (extracted from source; the module docstring lists none)

`condensedMod_hasCoproducts`, `condensedMod_hasProducts`, `condensedAb_hasCoproducts`, `condensedAb_hasProducts`, `condensedMod_ab4`, `condensedMod_ab4Star`, `condensedMod_ab5`, `condensedAb_ab4`, `condensedAb_ab4Star`, `condensedAb_ab5`, `condensedModStoneanEval`, `condensedAbStoneanEval`, `condensedModStoneanEval_obj`, `condensedModStoneanEval_map`, `condensedAbStoneanEval_obj`, `condensedAbStoneanEval_map`, `condensedModStoneanEval_preservesLimits`, `condensedModStoneanEval_preservesFiniteLimits`, `condensedModStoneanEval_preservesEpimorphisms`, `condensedModStoneanEval_additive`, `condensedModStoneanEval_preservesZeroMorphisms`, `condensedModStoneanEval_map_shortExact`, `condensedAbStoneanEval_map_shortExact`, `condensedMod_epi_pi_map_of_epi`, `condensedAb_epi_pi_map_of_epi`, `condensedMod_mono_sigma_map_of_mono`, `condensedAb_mono_sigma_map_of_mono`, `condensedMod_shortExact_pi`, `condensedMod_shortExact_filteredColim`, `condensedAb_ab5_exact_product`, `freeModStonean`, `freeAbStonean`, `freeModStoneanMap`, `freeAbStoneanMap`, `freeModStoneanHomEquiv`, `freeAbStoneanHomEquiv`, `freeModStoneanHomEquiv_comp`, `freeModStoneanHomEquiv_symm_comp`, `freeModStoneanHomEquiv_precomp`, `freeAbStoneanHomEquiv_comp` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


