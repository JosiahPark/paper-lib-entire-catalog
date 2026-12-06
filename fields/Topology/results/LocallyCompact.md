# Locally Compact

Area `PaperLib.Topology.LocallyCompact` of DeepMind's PaperLib: 3 modules, 208 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CechEffectiveGroupoidInterop/CechEffectiveGroupoid` | 64 | Čech Open-Cover Diagrams and Effective Action Groupoids |
| `ExhaustionProper/SigmaCompactAlexandroff` | 49 | Locally Compact Exhaustions, Proper Maps, and Alexandroff Extensions |
| `ZeroAtInftyStoneCechInterop/C0EvaluationMatrixStoneCechQuotientBridge` | 95 | Evaluation Characters, Matrix Bridges, and Stone--Čech Quotient Interoperability for `C₀` |

### Čech Open-Cover Diagrams and Effective Action Groupoids

`PaperLib.Topology.LocallyCompact.CechEffectiveGroupoidInterop.CechEffectiveGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LocallyCompact/CechEffectiveGroupoidInterop/CechEffectiveGroupoid.lean) · 64 public theorems · 11 definitions · 1,065 lines

This module bridges Čech open-cover diagrams (`TauCeti.TopCat.cechOpenDiagram` and `TauCeti.TopCat.cechRefinement`) with the effective quotient of topological action groupoids (`TauCeti.ActionGroupoid.Effective` and `TauCeti.ActionGroupoid.toEffective`).

**Main definitions**

- `PaperLib.Topology.LocallyCompact.toEffectiveStrictInv`: explicit strict inverse functor `Effective G X ⥤ ActionCategory G X` when no nontrivial group element fixes a nonempty open set.
- `PaperLib.Topology.LocallyCompact.faithfulActionToEffectiveIso`, `PaperLib.Topology.LocallyCompact.faithfulActionToEffectiveEquivalence`: strict isomorphism in `CategoryTheory.Cat` and categorical equivalence `ActionCategory G X ≌ Effective G X`.
- `PaperLib.Topology.LocallyCompact.TrivialActionSpace`: wrapper type equipping any topological space with the trivial group action.
- `PaperLib.Topology.LocallyCompact.unitsIntMulEquivZMod2`: group isomorphism `ℤˣ ≃* Multiplicative (ZMod 2)`.
- `PaperLib.Topology.LocallyCompact.reflectionGroupoidToEffectiveIso`: categorical isomorphism `ActionCategory ℤˣ ℝ ≅ Effective ℤˣ ℝ` for the reflection action.
- `PaperLib.Topology.LocallyCompact.puncturedRealSubMulAction`, `PaperLib.Topology.LocallyCompact.puncturedRealTopSubMulAction`, `PaperLib.Topology.LocallyCompact.puncturedRealCover`: invariant subsets and two-member open cover of `ℝ \ {0}`.

**Main results**

- `PaperLib.Topology.LocallyCompact.germRel_iff_exists_open_le_cechSingleton`, `PaperLib.Topology.LocallyCompact.germRel_iff_forall_cechSingleton_exists_open`, `PaperLib.Topology.LocallyCompact.mem_germKernel_iff_exists_open_le_cechSingleton`: Čech open-cover characterizations of `TauCeti.ActionGroupoid.germRel` and `TauCeti.MulAction.germKernel`.
- `PaperLib.Topology.LocallyCompact.cechRefinement_germRel_compat`, `PaperLib.Topology.LocallyCompact.cechRefinement_mem_germKernel_compat`, `PaperLib.Topology.LocallyCompact.cechRefinement_germRel_iff`: compatibility of germ locality under `TauCeti.TopCat.cechRefinement`.
- `PaperLib.Topology.LocallyCompact.toEffective_kernel_eq_ineffectiveGermRel`, `PaperLib.Topology.LocallyCompact.toEffective_kernel_eq_etaleGermRel`, `PaperLib.Topology.LocallyCompact.ker_mapAut_toEffective_eq_ineffectiveKernel`, `PaperLib.Topology.LocallyCompact.card_ker_mapAut_toEffective_eq_card_germKernel`: functor congruence and vertex-group kernel identities for `toEffective`.
- `PaperLib.Topology.LocallyCompact.toEffective_faithful_iff_eq_one_of_fixes_nonempty_open`, `PaperLib.Topology.LocallyCompact.toEffective_isEquivalence_iff_eq_one_of_fixes_nonempty_open`, `PaperLib.Topology.LocallyCompact.toEffective_faithful_iff_cechOpenCover`, `PaperLib.Topology.LocallyCompact.toEffective_isEquivalence_iff_cechOpenCover`: necessary and sufficient topological and Čech-cover criteria for `toEffective` to be faithful or an equivalence.
- `PaperLib.Topology.LocallyCompact.faithful_toEffective_unitsInt_real`, `PaperLib.Topology.LocallyCompact.not_faithful_toEffective_trivialActionSpace_real`, `PaperLib.Topology.LocallyCompact.puncturedRealCover_isOpenCover`: separation results contrasting the reflection action of `ℤˣ` on `ℝ` against the trivial action on `TrivialActionSpace ℝ`, plus trivial stabilizers on the two-member cover of `ℝ \ {0}`.

**Literature-linked results**

- *theorem, close match* — Effective-quotient equivalence witness for faithful reflection action versus failure for trivial actions, together with an invariant open cover. (3 declarations; Moerdijk & Mrčun 2003)

**Sources**: [Moerdijk & Mrčun 2003](https://doi.org/10.1017/cbo9780511615450), *Introduction to Foliations and Lie Groupoids*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Locally Compact Exhaustions, Proper Maps, and Alexandroff Extensions

`PaperLib.Topology.LocallyCompact.ExhaustionProper.SigmaCompactAlexandroff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LocallyCompact/ExhaustionProper/SigmaCompactAlexandroff.lean) · 49 public theorems · 9 definitions · 880 lines

This module develops the structural theory connecting nested compact exhaustions of σ-compact weakly locally compact spaces, proper continuous maps, pointed continuous extensions to Alexandroff one-point compactifications, and the vanishing-at-infinity algebra $C_0(X, \mathbb{R})$, reusing upstream `CompactExhaustion`, `OnePoint`, `IsProperMap`, and `ZeroAtInftyContinuousMap` APIs from Mathlib and TauCeti.

**Main definitions**

- `PaperLib.Topology.LocallyCompact.compactExhaustionProd`: coordinatewise product of compact exhaustions on `X × Y`.
- `PaperLib.Topology.LocallyCompact.compactExhaustionPreimage`: pullback of a compact exhaustion along a proper map.
- `PaperLib.Topology.LocallyCompact.properToOnePointContinuousMap`: pointed continuous extension `C(OnePoint X, OnePoint Y)` associated to a proper map.
- `PaperLib.Topology.LocallyCompact.vanishingAtInftySubalgebra`: the closed non-unital `ℝ`-subalgebra of `C(OnePoint X, ℝ)` consisting of functions vanishing at `OnePoint.infty`.
- `PaperLib.Topology.LocallyCompact.zeroAtInftyEquivVanishingAtInfty`: isometric non-unital `ℝ`-algebra isomorphism `ZeroAtInftyContinuousMap X ℝ ≃ₙₐ[ℝ] vanishingAtInftySubalgebra X` for Hausdorff `X`.
- `PaperLib.Topology.LocallyCompact.pullbackZeroAtInfty`, `PaperLib.Topology.LocallyCompact.pullbackVanishingAtInfty`: contravariant pullbacks along proper maps on `C₀(-, ℝ)` and `vanishingAtInftySubalgebra`.
- `PaperLib.Topology.LocallyCompact.realCompactExhaustion`: explicit compact exhaustion `n ↦ Set.Icc (-(n : ℝ)) (n : ℝ)` of `ℝ`.

**Main results**

- `PaperLib.Topology.LocallyCompact.exists_compactExhaustion_of_locallyCompact_sigmaCompact`, `PaperLib.Topology.LocallyCompact.exists_compactExhaustion_struct`, `PaperLib.Topology.LocallyCompact.exists_precompactOpenExhaustion_of_locallyCompact_sigmaCompact`: existence of compact exhaustions and precompact open exhaustions.
- `PaperLib.Topology.LocallyCompact.exists_subset_interior_of_isCompact`, `PaperLib.Topology.LocallyCompact.exists_subset_interior_of_isCompact_seq`, `PaperLib.Topology.LocallyCompact.hasBasis_cocompact_of_exhaustion`, `PaperLib.Topology.LocallyCompact.isCountablyGenerated_cocompact_of_exhaustion`, `PaperLib.Topology.LocallyCompact.tendsto_cocompact_iff_of_exhaustion`, `PaperLib.Topology.LocallyCompact.exists_countable_subcover_of_exhaustion`: compact absorption, countable filter basis for `Filter.cocompact X`, and countable open subcovers.
- `PaperLib.Topology.LocallyCompact.exists_compactExhaustion_iff`, `PaperLib.Topology.LocallyCompact.exists_compactExhaustion_iff_locallyCompact_of_t2`, `PaperLib.Topology.LocallyCompact.exists_compactExhaustion_of_locallyCompact_secondCountable`, `PaperLib.Topology.LocallyCompact.exists_compactExhaustion_of_isProperMap`, `PaperLib.Topology.LocallyCompact.weaklyLocallyCompact_and_sigmaCompact_of_isProperMap`: characterizations of spaces admitting compact exhaustions and pullback along proper maps.
- `PaperLib.Topology.LocallyCompact.eq_onePointMap_of_pointed_eq`, `PaperLib.Topology.LocallyCompact.onePointMap_surjective_iff`, `PaperLib.Topology.LocallyCompact.tendsto_cocompact_of_isProperMap`, `PaperLib.Topology.LocallyCompact.isProperMap_iff_continuous_onePointMap`, `PaperLib.Topology.LocallyCompact.isProperMap_iff_extendsToOnePoint`, `PaperLib.Topology.LocallyCompact.isProperMap_tfae_of_locallyCompact_t2`: six-way characterization of proper maps into weakly locally compact Hausdorff spaces and functoriality of `properToOnePointContinuousMap`.
- `PaperLib.Topology.LocallyCompact.isClosed_vanishingAtInftySubalgebra`, `PaperLib.Topology.LocallyCompact.norm_zeroAtInftyEquivVanishingAtInfty`, `PaperLib.Topology.LocallyCompact.norm_pullbackZeroAtInfty_le`, `PaperLib.Topology.LocallyCompact.norm_pullbackZeroAtInfty_eq_of_surjective`, `PaperLib.Topology.LocallyCompact.toOnePoint_pullbackZeroAtInfty`, `PaperLib.Topology.LocallyCompact.zeroAtInftyEquivVanishingAtInfty_naturality`, `PaperLib.Topology.LocallyCompact.zeroAtInftyEquivVanishingAtInfty_naturality_hom`: closedness, norm preservation, and naturality of the isomorphism between `C₀(X, ℝ)` and `vanishingAtInftySubalgebra X`.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Engelking 1989, *General Topology*; Rudin 1987, *Real and Complex Analysis*


### Evaluation Characters, Matrix Bridges, and Stone--Čech Quotient Interoperability for `C₀`

`PaperLib.Topology.LocallyCompact.ZeroAtInftyStoneCechInterop.C0EvaluationMatrixStoneCechQuotientBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LocallyCompact/ZeroAtInftyStoneCechInterop/C0EvaluationMatrixStoneCechQuotientBridge.lean) · 95 public theorems · 15 definitions · 1,398 lines

Developed under standard Lean axioms, this module bridges point-evaluation characters, finite-support coordinate spans, matrix operators and `⋆`-algebras, Stone--Čech remainder ideals, and proper supported quotients on `ZeroAtInftyContinuousMap`:

- §1: `evalCLM_norm_le_one_character`, `consLinearIsometryEquiv`, and `compLeft`/`congrLeft`.
- §2: `discreteSingleSpan`, `discreteC0_singleSpan_dense`, and explicit `ε`-approximation.
- §3: `matrixToZeroAtInftyCLM_linearIsometryEquiv`, `matrixC0LinearIsometryEquiv`, `matrixC0StarAlgEquiv`, norm equivalences, and `Matrix.toZeroAtInftySMulCLM` interoperability.
- §4: `c0_embedsIn_stoneCechRemainderIdeal` and `onePointPullback_range_eq_constOn_stoneCechRemainder`.
- §5: `isProperMap_quotientMk_of_isSupportedOn_finite` and `properMap_compLeft_stoneCechQuotient`.
- §6: Concrete non-vacuity witnesses on `ℕ`, `Fin 2` (`ℚ_[2]`, `ℝ`), `ℝ`, and `collapseSetoid`.

**Public declarations** (extracted from source; the module docstring lists none)

`evalNonUnitalStarAlgHom`, `evalNonUnitalStarAlgHom_def`, `evalNonUnitalStarAlgHom_apply`, `norm_evalCLM_apply_le`, `opNorm_evalCLM_le_one`, `opNorm_evalCLM_eq_one_of_discrete`, `opNorm_evalCLM_eq_one_of_locallyCompact`, `evalCLM_mul`, `evalCLM_norm_le_one_character`, `evalCLM_star`, `evalCLM_comp_compLeft`, `evalCLM_comp_congrLeft`, `evalCLM_cons_zero`, `evalCLM_cons_succ`, `compLeft_cons`, `consLinearIsometryEquiv`, `consLinearIsometryEquiv_def`, `consLinearIsometryEquiv_apply`, `consLinearIsometryEquiv_symm_fst`, `consLinearIsometryEquiv_symm_snd_apply`, `norm_cons_eq_prod_norm`, `discreteSingleSpan`, `discreteSingleSpan_def`, `coe_discreteSingleSpan`, `discreteC0_singleSpan_dense`, `topologicalClosure_discreteSingleSpan_eq_top`, `single_mem_discreteSingleSpan`, `mem_discreteSingleSpan_iff_finite_support`, `mkOfDiscrete_mem_discreteSingleSpan_of_finite_support`, `norm_sub_sum_single_le_of_forall_norm_le`, `exists_finset_norm_sub_sum_single_lt`, `instSeminormedAddCommGroupZeroAtInftyMatrix`, `instModuleZeroAtInftyMatrix`, `matrixToZeroAtInftyCLM_linearIsometryEquiv`, `matrixToZeroAtInftyCLM_linearIsometryEquiv_apply`, `matrixToZeroAtInftyCLM_linearIsometryEquiv_symm_apply`, `norm_toZeroAtInftyCLM_of_fintype`, `matrixC0LinearIsometryEquiv`, `matrixC0LinearIsometryEquiv_apply`, `matrixC0LinearIsometryEquiv_symm_apply` …

**Literature-linked results**

- *theorem, exact match* — Properness of finitely supported quotient maps, preservation of weak local compactness, and compatibility of C₀(X) pullback with Stone–Čech extension. (3 declarations; Walker 1974; Folland 2016; Pedersen 1989)

**Sources**: [Walker 1974](https://doi.org/10.1007/978-3-642-61935-9), *The Stone-Čech Compactification*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Pedersen 1989](https://doi.org/10.1007/978-1-4612-1007-8), *Analysis Now*


