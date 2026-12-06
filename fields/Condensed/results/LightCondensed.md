# Light Condensed

Area `PaperLib.Condensed.LightCondensed` of DeepMind's PaperLib: 4 modules, 205 public theorems, 124 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CantorTowerInternalHom/LightProfiniteHom` | 21 | Light Profinite Towers, Cantor Surjections, and Cartesian-Closed Internal Hom |
| `LightProfiniteInternProj/CantorInternalProjective` | 84 | Light Profinite Cantor Presentations, Metrizability, and Internal Projectivity |
| `MetrizableFrechetEmbed/MetrizableLightEmbed` | 46 | Convergent Sequences, Sequential Spaces, Countable Products, and the Cantor Surjection |
| `SequentialConvergenceEmbed/SequentialLightEmbed` | 54 | Light Condensed Sequential Embeddings and Countable Product Exactness |

### Light Profinite Towers, Cantor Surjections, and Cartesian-Closed Internal Hom

`PaperLib.Condensed.LightCondensed.CantorTowerInternalHom.LightProfiniteHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/LightCondensed/CantorTowerInternalHom/LightProfiniteHom.lean) · 21 public theorems · 26 definitions · 944 lines

This module develops three interconnected foundational ingredients for light condensed sets and metrizable topology, proved unconditionally under standard Lean axioms:

1. **Sequential inverse towers of finite discrete sets**: packaging a countable inverse system of finite discrete types with its compact, Hausdorff, totally disconnected, second-countable, and metrizable inverse limit, presenting every `LightProfinite` object as a limit of a surjective tower, deducing metrizability of every light profinite space, and proving projection surjectivity.
2. **Cantor surjections onto light profinite and compact metrizable spaces**: constructing a continuous quotient map from the Cantor space `ℕ → Bool` onto every nonempty light profinite space via fiberwise surjections, pairing binary expansion onto `[0, 1]` with the Hilbert cube map, and deriving the Hausdorff–Alexandroff quotient theorem for nonempty compact metrizable spaces.
3. **Cartesian-closed internal Hom on `LightCondSet` and Yoneda recovery on metrizable spaces**: transporting the monoidal closed structure from sheaves on a small model of `LightProfinite` without declaring orphan global instances, establishing the product–Hom adjunction and `S`-section formula, and identifying sections between metrizable spaces with `C(X × S, Y)`.

**Main definitions**

- `PaperLib.Condensed.StoneanLightKakutani.LightProfiniteTower`: sequential inverse system of finite types.
- `PaperLib.Condensed.StoneanLightKakutani.LightProfiniteTower.Limit`, `PaperLib.Condensed.StoneanLightKakutani.LightProfiniteTower.toLightProfinite`, `PaperLib.Condensed.StoneanLightKakutani.LightProfiniteTower.proj`: inverse limit space, light profinite object, and stage projections.
- `PaperLib.Condensed.StoneanLightKakutani.LightProfiniteTower.ofLightProfinite`, `PaperLib.Condensed.StoneanLightKakutani.LightProfiniteTower.ofLightProfiniteIso`: canonical surjective tower of a light profinite space and isomorphism with its inverse limit.
- `PaperLib.Condensed.StoneanLightKakutani.cantorTower`, `PaperLib.Condensed.StoneanLightKakutani.cantorTowerLimitHomeomorph`, `PaperLib.Condensed.StoneanLightKakutani.emptyTower`: canonical Cantor tower and empty tower examples.
- `PaperLib.Condensed.StoneanLightKakutani.binaryExpansion`, `PaperLib.Condensed.StoneanLightKakutani.cantorToHilbertCube`: continuous binary expansion map onto `[0, 1]` and coordinatewise product map onto the Hilbert cube `[0, 1]^ℕ`.
- `PaperLib.Condensed.StoneanLightKakutani.lightCondInternalHomFunctor`, `PaperLib.Condensed.StoneanLightKakutani.lightCondInternalHom`, `PaperLib.Condensed.LightCondensed.lightCondensedCartesianClosedAdjunction`, `PaperLib.Condensed.StoneanLightKakutani.lightCondInternalHomSectionsEquiv`: cartesian-closed internal Hom on `LightCondSet`, its product–Hom adjunction, and `S`-section representation.
- `PaperLib.Condensed.StoneanLightKakutani.metrizableYonedaHomEquiv`, `PaperLib.Condensed.StoneanLightKakutani.lightCondInternalHomMetrizableSectionsEquiv`, `PaperLib.Condensed.StoneanLightKakutani.lightCondInternalHomMetrizablePUnitEquiv`: Yoneda recovery and internal Hom sections between metrizable topological spaces.

**Main results**

- `LightProfiniteTower.surjective_proj_of_surjective_transition`, `LightProfiniteTower.nonempty_limit_of_surjective_transition`: surjectivity of stage projections and nonemptiness under surjective transition maps.
- `PaperLib.Condensed.StoneanLightKakutani.lightProfinite_metrizable`: every light profinite space is metrizable.
- `PaperLib.Condensed.StoneanLightKakutani.cantorSpace_surjects_lightProfinite`: every nonempty light profinite space is a continuous quotient of `ℕ → Bool`.
- `PaperLib.Condensed.StoneanLightKakutani.binaryExpansion_surjective`, `PaperLib.Condensed.StoneanLightKakutani.cantorToHilbertCube_surjective`: surjectivity of the binary expansion and Hilbert cube maps.
- `PaperLib.Condensed.StoneanLightKakutani.cantorSpace_surjects_compactMetrizable`, `PaperLib.Condensed.StoneanLightKakutani.cantorSpace_surjects_unitInterval`, `PaperLib.Condensed.StoneanLightKakutani.not_exists_continuous_surjection_cantor_nat`: Hausdorff–Alexandroff Cantor quotient theorem onto nonempty compact metrizable spaces, `[0, 1]` witness, and sharpness counterexample showing compactness cannot be dropped.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Riehl 2017, *Category theory in context*


### Light Profinite Cantor Presentations, Metrizability, and Internal Projectivity

`PaperLib.Condensed.LightCondensed.LightProfiniteInternProj.CantorInternalProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/LightCondensed/LightProfiniteInternProj/CantorInternalProjective.lean) · 84 public theorems · 40 definitions · 1,276 lines

This file develops core foundations of Clausen--Scholze's light condensed mathematics over the site `LightProfinite` of countable inverse limits of finite discrete sets:

1. **Sequential inverse limits, metrizability, and full faithfulness**: Every light profinite space `S : LightProfinite.{u}` is a sequential inverse limit of finite discrete spaces with surjective transition maps and projections (`lightProfinite_sequentialInverseLimit_metrizable`, `lightProfinite_transitionMapLE_surjective`), and is metrizable (`lightProfinite_metrizableSpace`). Conversely, a compact Hausdorff space is second-countable if and only if it is metrizable (`compactHausdorff_secondCountable_iff_metrizable`). Furthermore, `topCatToLightCondSet.{u}` is fully faithful on sequential spaces and compact metrizable spaces, reflecting homeomorphisms (`compactMetrizable_lightCondSet_iso_iff_nonempty_homeo`).
2. **Cantor presentations**: The Cantor space `ℕ → Bool` (`cantorLightProfinite`) continuously surjects onto every nonempty light profinite space (`cantorSpace_quotientMap_lightProfinite`) and every nonempty compact metrizable space (`cantorSpace_quotientMap_compactMetrizable`) as a topological quotient map, yielding regular and effective epimorphisms in `LightProfinite.{0}` and epimorphisms in `LightCondSet.{0}`.
3. **Internal projectivity and null-sequence splitting**: Over any commutative ring `R : Type`, `(LightCondensed.free R).obj (ℕ∪{∞}).toCondensed` (`freeNatUnionInfty_internallyProjective`, `convergentSequence_internallyProjective_light`) and its null-sequence direct summand `nullSequenceFreeModule R` are internally projective in `LightCondMod R`. For any discrete ring `R`, continuity on `OnePoint ℕ` is eventual constancy (`continuous_onePointNat_iff_eventually_const`), so `C(OnePoint ℕ, R)` splits explicitly as `R × (ℕ →₀ R)` and `ℕ →₀ R`, specializing to `C(ℕ∪{∞}, ℤ) ≃+ (ℕ →₀ ℤ)` and identifying the kernel of evaluation at `∞` with `C₀(ℕ, ℤ) ≃+ (ℕ →₀ ℤ)`.
4. **Non-vacuity and sharpness witnesses**: Concrete examples showing that `ℕ∪{∞}` is a nonempty, nontrivial, infinite, metrizable light profinite quotient of Cantor space, `nullSequenceFreeAb` is internally projective and nonzero, and `C(OnePoint ℕ, ℤ) ≃+ (ℕ →₀ ℤ)` decomposes nontrivially into constant and finitely supported null-sequence components.

**Public declarations** (extracted from source; the module docstring lists none)

`lightProfinite_metrizableSpace`, `compactHausdorff_secondCountable_iff_metrizable`, `lightProfiniteOfSequentialFintypeDiagram`, `lightProfiniteOfSequentialFintypeDiagram_def`, `metrizableSpace_lightProfiniteOfSequentialFintypeDiagram`, `lightProfiniteIsoSequentialLimit`, `lightProfinite_sequentialInverseLimit_metrizable`, `lightProfiniteEquivLightDiagram`, `lightProfiniteEquivLightDiagram_def`, `lightProfinite_transitionMapLE_surjective`, `lightProfinite_proj_comp_transitionMap`, `lightProfinite_proj_comp_transitionMapLE`, `onePointNatULift`, `onePointNatULiftHomeo`, `onePointNatULiftHomeo_apply`, `onePointNatULiftHomeo_symm_apply`, `sequentialAdjunctionHomeoULift`, `sequentialAdjunctionCounitIsoULift`, `fullyFaithfulSequentialToLightCondSetULift`, `compactMetrizableTopCatProperty`, `compactMetrizableTopCatProperty_iff`, `compactMetrizableToLightCondSet`, `compactMetrizableToLightCondSet_def`, `compactMetrizableToLightCondSetFullyFaithful`, `metrizableYonedaHomEquivULift`, `topCatToLightCondSet_map_bijective_of_metrizable`, `metrizableYonedaHomEquivULift_apply`, `metrizableYonedaHomEquivULift_id`, `metrizableYonedaHomEquivULift_comp`, `metrizableYonedaHomEquivULift_symm_id`, `metrizableYonedaHomEquivULift_symm_comp`, `metrizableYonedaHomEquivULift_symm_apply_punit`, `compactMetrizableLightCondSetIsoEquivHomeo`, `compactMetrizableToLightCondSet_iso_iff`, `compactMetrizable_lightCondSet_iso_iff_nonempty_homeo`, `isIso_topCatToLightCondSet_map_iff_bijective`, `lightProfiniteToCondensedHomEquiv`, `lightProfiniteToCondensedHomEquiv_apply`, `lightProfiniteToCondensedHomEquiv_id`, `lightProfiniteToCondensedHomEquiv_comp` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*


### Convergent Sequences, Sequential Spaces, Countable Products, and the Cantor Surjection

`PaperLib.Condensed.LightCondensed.MetrizableFrechetEmbed.MetrizableLightEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/LightCondensed/MetrizableFrechetEmbed/MetrizableLightEmbed.lean) · 46 public theorems · 33 definitions · 1,208 lines

This module develops foundational results for light condensed sets and light condensed modules (`LightProfinite`, `LightCondSet`, `LightCondMod`) under standard Lean axioms:

- Characterization of the convergent-sequence light profinite space `ℕ ∪ {∞}` at all universe levels as the sequential limit `lim_n Fin (n + 1)` and as the classifying object for convergent sequences in any topological space.
- Universe-polymorphic full faithfulness of the embedding of sequential, first-countable, pseudometric/metrizable, and countably-seminormed locally convex spaces (including Fréchet spaces) into `LightCondSet`.
- Exactness of countable products in `LightProfinite`, `LightCondSet` (epimorphism preservation), and `LightCondMod R` (short exact sequences).
- Construction of the binary expansion surjection from Cantor space `ℕ → Bool` onto `[0, 1]` via `Real.fromBinary`, exhibiting an effective epimorphism in `LightCondSet` from a light profinite set onto a non-totally-disconnected compact Hausdorff space.

**Main definitions**

- `PaperLib.Condensed.LightCondensed.finTruncDiagram`: inverse system `n ↦ Fin (n + 1)` in `LightProfinite.{u}`.
- `PaperLib.Condensed.LightCondensed.natUnionInftyObj`, `PaperLib.Condensed.LightCondensed.natUnionInftyCone`, `PaperLib.Condensed.LightCondensed.natUnionInftyIsLimit`: universe-polymorphic `ℕ ∪ {∞}` as the inverse limit of `finTruncDiagram`.
- `PaperLib.Condensed.LightCondensed.natUnionInftyConvergentSeqEquiv`, `PaperLib.Condensed.LightCondensed.natUnionInftyConvergentSeqEquivT2`: canonical classification of morphisms `natUnionInftyObj.{u}.toCondensed ⟶ X.toLightCondSet` as convergent sequences.
- `PaperLib.Condensed.LightCondensed.FirstCountableTop`, `PaperLib.Condensed.LightCondensed.firstCountableTopToLightCondSet`, `PaperLib.Condensed.LightCondensed.sequentialToLightCondSetHomEquiv`, `PaperLib.Condensed.LightCondensed.pseudoMetricSpaceToLightCondSetHomEquiv`, `PaperLib.Condensed.LightCondensed.withSeminormsCountableToLightCondSetHomEquiv`: full faithfulness embeddings and morphism bijections on sequential, first-countable, pseudometric, and countably-seminormed spaces.
- `PaperLib.Condensed.LightCondensed.lightProfinitePiObj`, `PaperLib.Condensed.LightCondensed.lightProfinitePiCone`, `PaperLib.Condensed.LightCondensed.lightProfinitePiIso`: explicit countable product model in `LightProfinite.{u}`.
- `PaperLib.Condensed.LightCondensed.cantorSpace`, `PaperLib.Condensed.LightCondensed.cantorSpaceIsoPiBool`, `PaperLib.Condensed.LightCondensed.cantorToUnitInterval`: universe-polymorphic Cantor space and its binary expansion morphism onto the unit interval.

**Main results**

- `PaperLib.Condensed.LightCondensed.onePointNat_lightProfinite_convergentSeqRep`: bijection between condensed maps out of `natUnionInftyObj.{u}` and convergent pairs in any space `X`.
- `PaperLib.Condensed.LightCondensed.fullyFaithfulSequentialToLightCondSetUniv`, `PaperLib.Condensed.LightCondensed.firstCountableTop_toLightCondensed_fullyFaithful`: universe-polymorphic full faithfulness on sequential and first-countable spaces.
- `PaperLib.Condensed.LightCondensed.lightProfinite_pi_map_epi`, `PaperLib.Condensed.LightCondensed.lightProfiniteToLightCondSet_preservesCountableProducts`, `PaperLib.Condensed.LightCondensed.lightCondSet_pi_map_epi`, `PaperLib.Condensed.LightCondensed.lightCondSet_lim_preservesEpimorphisms`, `PaperLib.Condensed.LightCondensed.lightCondMod_hasExactCountableProducts`, `PaperLib.Condensed.LightCondensed.lightCondensed_countableProduct_exactness`, `PaperLib.Condensed.LightCondensed.lightCondMod_lim_shortExact`: exactness of countable products in `LightProfinite`, `LightCondSet`, and `LightCondMod`.
- `PaperLib.Condensed.LightCondensed.epi_and_effectiveEpi_cantorToUnitInterval`, `PaperLib.Condensed.LightCondensed.unitInterval_not_totallyDisconnected`: effective epimorphism from `cantorSpace.{u}` onto the non-totally-disconnected unit interval.

**Sources**: Engelking 1989, *General Topology*; Rudin 1991, *Functional Analysis*; Bhatt & Scholze 2015, *The pro-étale topology for schemes*


### Light Condensed Sequential Embeddings and Countable Product Exactness

`PaperLib.Condensed.LightCondensed.SequentialConvergenceEmbed.SequentialLightEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/LightCondensed/SequentialConvergenceEmbed/SequentialLightEmbed.lean) · 54 public theorems · 25 definitions · 1,048 lines

This module develops three foundational properties of the category `LightCondSet.{u}` of light condensed sets at an arbitrary universe level `u`, working entirely under standard Lean axioms:

1. **The convergent-sequence probe `ℕ_∞` at arbitrary universe level `u`**: We construct the universe-polymorphic light profinite set `natUnionInfty.{u} : LightProfinite.{u}` modeled on `ULift.{u} (OnePoint ℕ)`, prove its identification `natUnionInftyIso : natUnionInfty.{0} ≅ LightProfinite.NatUnionInfty`, and establish the natural equivalence `onePointNatConvergentSequenceProbe` identifying continuous maps `C(OnePoint ℕ, X)` into an arbitrary topological space `X` with pairs `(u, x)` consisting of a sequence `u : ℕ → X` and a limit `x : X` with `Filter.Tendsto u Filter.atTop (𝓝 x)`. We derive the corresponding light condensed evaluation equivalence on `X.toLightCondSet` and the simplified Hausdorff (`T2Space`) equivalence dropping the unique limit.
2. **Universe-polymorphic fully faithful embedding of sequential spaces**: Mathlib's `LightCondSet.fullyFaithfulSequentialToLightCondSet` is restricted to universe `0` because `LightProfinite.NatUnionInfty` lives in `LightProfinite.{0}`. Using `natUnionInfty.{u}` and the unit of `LightCondSet.topCatAdjunction`, we prove that the counit `lightCondSetToTopCat.obj X.toLightCondSet ⟶ X` is a homeomorphism for every sequential space `X : TopCat.{u}` (`sequentialSpaceCounitHomeo`), that `LightCondSet.sequentialAdjunction.{u}` has an isomorphism counit (`sequentialSpace_counit_isIso`), and that `LightCondSet.sequentialToLightCondSet.{u}` is fully faithful at all universes `u` (`sequentialSpaceLightYonedaFullyFaithful`). We deduce full faithfulness on first-countable, Fréchet–Urysohn, and `T1Space` sequential spaces, together with a morphism equivalence `C(X, Y) ≃ (X.toLightCondSet ⟶ Y.toLightCondSet)` for sequential `X` and arbitrary `Y`.
3. **Exactness of countable products of epimorphisms in `LightCondSet.{u}`**: We show that epimorphisms and effective epimorphisms coincide in `LightCondSet.{u}` (`lightCondensed_effectiveEpi_iff_epi`) and match locally surjective morphisms on `LightProfinite.{u}` (`lightCondensed_effectiveEpi_iff_locallySurjective`), that binary products preserve epimorphisms in `LightCondSet.{u}`, and that sequential inverse limits of epimorphisms have epimorphic projections (`lightCondensed_sequentialLimit_epi`). Combining this with the sequential-product tower `CategoryTheory.Limits.SequentialProduct`, we prove that countable products of epimorphisms (and effective epimorphisms) in `LightCondSet.{u}` are epimorphisms (and effective epimorphisms) (`lightCondensed_countableProduct_exact`), deduce the `Countable`-index version, the `lim`-preservation statement, and the `LightCondMod` / `LightCondAb` countable `AB4*` corollaries, along with concrete non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`natUnionInfty`, `natUnionInftyHomeo`, `natUnionInftyPt`, `natUnionInftyInfty`, `natUnionInftyHomeo_pt`, `natUnionInftyHomeo_infty`, `natUnionInftyHomeo_symm_coe`, `natUnionInftyHomeo_symm_infty`, `natUnionInftyIso`, `natUnionInftyIso_hom_pt`, `natUnionInftyIso_hom_infty`, `natUnionInftyIso_inv_coe`, `natUnionInftyIso_inv_infty`, `onePointNatConvergentSequenceProbe`, `onePointNat_convergentSequence_probe_apply_fst`, `onePointNat_convergentSequence_probe_apply_snd`, `onePointNat_convergentSequence_probe_symm_coe`, `onePointNat_convergentSequence_probe_symm_infty`, `onePointNat_convergentSequence_probe_naturality`, `onePointNat_convergentSequence_probe_symm_naturality`, `onePointNatLightCondSetEvalEquiv`, `onePointNat_lightCondSet_eval_equiv_apply_fst`, `onePointNat_lightCondSet_eval_equiv_apply_snd`, `onePointNat_lightCondSet_eval_equiv_symm_pt`, `onePointNat_lightCondSet_eval_equiv_symm_infty`, `onePointNat_lightCondSet_eval_equiv_naturality`, `onePointNat_ext_of_t2`, `onePointNatConvergentSequenceT2Equiv`, `onePointNat_convergentSequence_t2_equiv_apply`, `onePointNat_convergentSequence_t2_equiv_symm_coe`, `onePointNatLightCondSetEvalT2Equiv`, `onePointNatConstSequenceProbe`, `onePointNat_const_sequence_probe_apply`, `onePointNatReciprocalSequenceProbe`, `onePointNat_reciprocal_sequence_probe_eq_embedding`, `onePointNat_reciprocal_sequence_probe_nonconst`, `sequentialSpace_counit_symm_seqContinuous`, `sequentialSpace_counit_image_isSeqClosed`, `sequentialSpaceCounitHomeo`, `sequentialSpace_counit_homeo_apply` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Engelking 1989, *General Topology*


