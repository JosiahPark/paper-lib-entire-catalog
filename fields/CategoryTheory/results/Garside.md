# Garside

Area `PaperLib.CategoryTheory.Garside` of DeepMind's PaperLib: 8 modules, 599 public theorems, 206 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Complemented` | 51 | Right-Complemented Presentations and Word Reversing |
| `CyclicSystem` | 100 | Weak RC-, Co-RC-, LC-, and RLC-Systems, Unital Completions, and Path Grid Extensions |
| `Divisibility` | 122 | Categorical Divisibility, LCMs, Complementation, Noetherianity, Presentations, and Ore Criterion |
| `Family` | 112 | Garside Families, Perfection, Symmetric Normal Decompositions, and Quadratic Isoperimetry |
| `LeftComplemented` | 53 | Left-Complemented Presentations and Opposite-Category Duality |
| `RCCalculus` | 87 | Co-Initial RC-Calculus and Co-Terminal LC-Calculus via Opposite Duality |
| `StructureCategory` | 31 | Structure Categories of Unital Weak RC-Systems and Presentations with Units |
| `StructureCategoryGarside` | 43 | Unit-Free Presentations and Garside Properties of Structure Categories |

### Right-Complemented Presentations and Word Reversing

`PaperLib.CategoryTheory.Garside.Complemented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/Complemented.lean) · 51 public theorems · 20 definitions · 1,153 lines

Syntactic right-complemented category presentations `(V, R, θ)`, unique partial path extension `varthetaStar` (`ϑ*`), triple extension `varthetaStar3` and the sharp `ϑ`-cube condition, left-cancellativity and unique conditional right-LCMs for short right-complemented presentations satisfying the sharp arrow-cube condition (Dehornoy et al., Chapter II §4), and positive/negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`RightComplFn`, `IsRightComplemented`, `isRightComplemented_def`, `isRightComplemented_iff`, `IsShortRightComplemented`, `isShortRightComplemented_def`, `isShortRightComplemented_iff`, `IsShortRightComplMap`, `isShortRightComplMap_def`, `isShortRightComplMap_iff`, `IsShortRightComplemented.toIsRightComplemented`, `IsRightComplemented.hasNoEpsRel`, `IsShortRightComplemented.toIsShortRightComplMap`, `IsRightComplemented.rel_cases`, `varthetaAtom`, `varthetaAtom_nil`, `varthetaStep`, `varthetaStep_nil`, `varthetaStep_length_le_one`, `varthetaGrid`, `varthetaGrid_nil_right`, `varthetaGrid_nil_left`, `varthetaGrid_toPath_right`, `varthetaGrid_comp_right`, `varthetaStep_comp`, `varthetaGrid_comp_left`, `varthetaGrid_symm`, `varthetaStar`, `varthetaStar_def`, `varthetaStar_nil_right`, `varthetaStar_nil_left`, `varthetaStar_toPath_toPath`, `varthetaStar_self_toPath`, `varthetaStar_symm_target`, `varthetaStar_isSome_symm`, `varthetaGrid_eq_some_iff`, `varthetaStar_comp_left`, `varthetaStar_comp_right_eq_none`, `varthetaStar_comp_right_eq_some`, `varthetaStar_self` …

**Literature-linked results**

- *theorem, exact match* — Proves that the sharp arrow-cube condition implies the full sharp cube condition, characterizes equality and left-divisibility in the presented category via ϑ*, proves absence of nontrivial isomorphisms, left-cancellativity, and unique conditional right-LCMs, and gives a sharpness counterexample when the cube condition fails. (7 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy 2002](https://doi.org/10.1016/s0012-9593(02)01090-x), *Groupes de Garside*


### Weak RC-, Co-RC-, LC-, and RLC-Systems, Unital Completions, and Path Grid Extensions

`PaperLib.CategoryTheory.Garside.CyclicSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/CyclicSystem.lean) · 100 public theorems · 36 definitions · 1,491 lines

Foundational theory of partial right-cyclic, co-right-cyclic, left-cyclic, and combined RLC-systems on quivers, unit families, unital completions, and inductive path-grid extensions (Dehornoy et al., Chapter XIV).

**Main declarations**

- `IsWeakRC`, `IsLeftInjectiveWeakRC`, `IsLeftNondegenerateWeakRC`
- `IsWeakCoRC`, `IsLeftInjectiveWeakCoRC`, `IsLeftNondegenerateWeakCoRC`, `bulletOp`, `starOp`, `isWeakCoRC_iff_isWeakRC_op`, `isWeakRC_iff_isWeakCoRC_op`, `lstarToBullet`, `IsWeakLC`, `IsWeakRLC`
- `IsUnitFamily`, `IsUnitFamily.unique`, `IsUnitEdge`, `IsUnitalWeakRC`
- `UnitCompletion`, `UnitCompletion.unit`, `UnitCompletion.isUnit`, `UnitCompletion.star`, `UnitCompletion.isUnitalWeakRC`, `UnitCompletion.bullet`, `UnitCompletion.instIsWeakCoRC`
- `pathStep`, `pathGrid`, `pathStar`, `pathsStar`, `pathsStar_isWeakRC`, `QuiverPathAll`, `IsUnitPath`, `pathStar_unitPath_left`, `pathStar_unitPath_right`
- `codiscreteBoolXorStar`, `codiscreteBoolXorLStar`, `witness_codiscreteBoolXorStar`, `witness_codiscreteBoolXorRLC`, `zmod3NonInjStar`, `witness_zmod3NonInjStar_completion_fails`

**Literature-linked results**

- *theorem, exact match* — Proves opposite-quiver duality between RC and co-RC/LC systems, uniqueness of unit families, validity of the unital completion for left-injective weak RC-systems (with a non-injective ℤ/3ℤ counterexample), and the cube and weak RC laws on paths. (8 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy 2009](https://doi.org/10.5802/ambp.263), *Left-Garside categories, self-distributivity, and braids*


### Categorical Divisibility, LCMs, Complementation, Noetherianity, Presentations, and Ore Criterion

`PaperLib.CategoryTheory.Garside.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/Divisibility.lean) · 122 public theorems · 51 definitions · 1,464 lines

Foundational categorical divisibility, complementation, Noetherianity, presentation, and Ore theory underlying Garside categories and groupoids (Dehornoy et al., Chapter II).

**Main declarations**

- `LeftDiv`, `RightDiv`, `IsFactor`, `ProperLeftDiv`, `ProperRightDiv`, `ProperFactor`, `IsCommonRightMultiple`, `IsCommonLeftMultiple`, `IsRightLcm`, `IsLeftLcm`, `IsFinsetRightLcm`, `IsFinsetLeftLcm`, `HasCondRightLcms`, `HasUniqueCondRightLcms`, `HasRightLcms`, `HasCondLeftLcms`, `HasUniqueCondLeftLcms`, `HasLeftLcms`
- `IsLeftCancellative`, `IsRightCancellative`, `IsCancellative`, `HasNoNontrivialIso`, `RightIsoEquiv`, `LeftIsoEquiv`, `IsRightLcm.rightIsoEquiv`, `IsLeftLcm.leftIsoEquiv`, `hasUniqueCondRightLcms_iff_hasCondRightLcms_and_hasNoNontrivialIso`, `hasUniqueCondLeftLcms_iff_hasCondLeftLcms_and_hasNoNontrivialIso`
- `IsRightCompl`, `IsLeftCompl`, `IsRightCompl.unique`, `existsUnique_isRightCompl`, `isRightCompl_comp_left`, `isRightCompl_rightLcm`, `isRightCompl_finsetRightLcm`, and duals
- `IsAtom`, `pathNonIsoCount`, `isAtom_iff_forall_composePath`, `IsLeftNoetherian`, `IsRightNoetherian`, `IsNoetherian`, and `Cᵒᵖ` duality transport
- `HasNoEpsRel`, `hasNoNontrivialIso_quotient_of_hasNoEpsRel`, `IsHomogeneousRel`, `quotientLength`, `isNoetherian_quotient_of_isHomogeneousRel`, `isAtom_quotient_iff_length_eq_one`
- `PresentedGroupoidRel`, `PresentedGroupoid`, `PresentedGroupoid.of`, `PresentedGroupoid.lift`, `PresentedGroupoid.toFreeGroupoidQuotient`, `PresentedGroupoid.ofFreeGroupoidQuotient`, `PresentedGroupoid.map`, `PresentedGroupoid.toFreeGroupoidQuotient_naturality`
- `IsLeftOre`, `IsRightOre`, `IsOre`, `IsLeftOre.hasRightCalculusOfFractions_top`, `IsRightOre.hasLeftCalculusOfFractions_top`, `isLeftOre_iff_freeGroupoid`, `isRightOre_iff_freeGroupoid`

**Literature-linked results**

- *theorem, exact match* — Characterizes unique conditional LCMs via absence of nontrivial isomorphisms, proves existence and uniqueness of complements, proves Noetherianity of homogeneous presentations, and proves the Ore criterion for embedding into the enveloping groupoid. (6 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Digne & Michel 2006](https://arxiv.org/abs/math/0612652), *Garside and locally Garside categories*


### Garside Families, Perfection, Symmetric Normal Decompositions, and Quadratic Isoperimetry

`PaperLib.CategoryTheory.Garside.Family` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/Family.lean) · 112 public theorems · 24 definitions · 1,470 lines

Garside families on `MorphismProperty C`, closure under right-lcms and right complements (Dehornoy et al., Corollary IV.2.41), left-lcm witnesses and perfect Garside families, symmetric normal decompositions in enveloping groupoids `FreeGroupoid C`, and quadratic isoperimetric inequalities for presented categories `Quotient R`.

**Main declarations**

- `sharp`, `IsRightIsoClosed`, `PathAll`, `IsGenerating`, `IsGreedyPair`, `IsGreedyPath`, `IsNormalPath`, `IsGarsideFamily`
- `IsClosedUnderRightLcm`, `IsClosedUnderRightCompl`, `rightLcmComplClosure`, `rightLcmClosure`, `rightLcmComplClosure_le`, `isGarsideFamily_rightLcmComplClosure`, `isClosedUnderRightCompl_rightLcmClosure`, `rightLcmComplClosure_eq_rightLcmClosure`, `isGarsideFamily_rightLcmClosure`, `rightLcmClosure_le`
- `IsLeftLcmWitness`, `IsShortLeftLcmWitness`, `IsPerfectGarsideFamily`, `isPerfectGarsideFamily_of_leftCompl`
- `LeftCoprime`, `RightCoprime`, `exists_leftCoprime_factorization`, `exists_rightCoprime_factorization`, `exists_leftCoprime_normal_freeGroupoid`, `exists_rightCoprime_normal_div_freeGroupoid`
- `ElemStep`, `ElemStepN`, `Quotient.functor_map_eq_iff_exists_elemStepN`, `HasQuadraticIsoperimetric`, `hasQuadraticIsoperimetric_iff_quiverPath`

**Literature-linked results**

- *theorem, exact match* — Proves Dehornoy et al. Corollary IV.2.41 (the right-LCM closure of a generating family is closed under right complements and forms the smallest Garside family containing it), perfection from left complements, and symmetric coprime normal decompositions in the enveloping groupoid. (6 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Bessis 2006](https://arxiv.org/abs/math/0610778), *Garside categories, periodic loops and cyclic sets*


### Left-Complemented Presentations and Opposite-Category Duality

`PaperLib.CategoryTheory.Garside.LeftComplemented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/LeftComplemented.lean) · 53 public theorems · 22 definitions · 899 lines

Syntactic left-complemented category presentations `(V, R, θ)`, opposite-category duality transporting `(V, R, θ)` to `(Vᵒᵖ, homRelOp R, rightComplOp θ)`, dual partial path extension `varthetaStarLeft` (`ϑ_L*`), dual triple extension `varthetaStarLeft3` and the dual sharp `ϑ`-cube condition, right-cancellativity and unique conditional left-LCMs for short left-complemented presentations satisfying the dual sharp arrow-cube condition (Dehornoy et al., Chapter II §4), and positive/negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`pathOp`, `pathUnop`, `pathOp_nil`, `pathOp_toPath`, `pathOp_comp`, `pathOp_length`, `pathUnop_nil`, `pathUnop_toPath`, `pathUnop_comp`, `pathUnop_length`, `pathUnop_pathOp`, `pathOp_pathUnop`, `homRelOp`, `homRelOp_iff`, `homRelOp_pathOp_iff`, `hasNoEpsRel_homRelOp_iff`, `LeftComplFn`, `IsLeftComplemented`, `isLeftComplemented_def`, `isLeftComplemented_iff`, `IsShortLeftComplemented`, `isShortLeftComplemented_def`, `isShortLeftComplemented_iff`, `IsShortLeftComplMap`, `isShortLeftComplMap_def`, `isShortLeftComplMap_iff`, `IsShortLeftComplemented.toIsLeftComplemented`, `IsLeftComplemented.hasNoEpsRel`, `rightComplOp`, `rightComplOp_def`, `isRightComplemented_homRelOp_iff`, `isShortRightComplemented_homRelOp_iff`, `isShortRightComplMap_rightComplOp_iff`, `IsShortLeftComplemented.toIsShortLeftComplMap`, `varthetaStarLeft`, `varthetaStarLeft_def`, `varthetaStarLeft_nil_right`, `varthetaStarLeft_nil_left`, `varthetaStarLeft_toPath_toPath`, `varthetaStarLeft_self_toPath` …

**Literature-linked results**

- *theorem, exact match* — Transports right-complemented results via opposite duality to prove the dual sharp arrow-cube theorem, right-divisibility characterization via ϑ_L*, right-cancellativity, and unique conditional left-LCMs. (6 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy 2009](https://doi.org/10.5802/ambp.263), *Left-Garside categories, self-distributivity, and braids*


### Co-Initial RC-Calculus and Co-Terminal LC-Calculus via Opposite Duality

`PaperLib.CategoryTheory.Garside.RCCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/RCCalculus.lean) · 87 public theorems · 26 definitions · 1,292 lines

Formalization of Dehornoy's co-initial RC-calculus (`Ω`, `Δ`) and dual co-terminal LC-calculus (`Ω̃`, `Δ̃`) via opposite-quiver duality (`bulletOp (lstarToBullet lstar)`), permutation invariance of `omega`/`deltaPath`/`tildeOmega`/`tildeDeltaPath`, finset-LCM realizations `finsetDelta` and `finsetTildeDelta`, and vertex-cardinal length evaluations (Dehornoy et al., Chapter XIII §2.2).

**Main declarations**

- `extendPerm`, `extendStartPerm`, `dropPenult`, `dropSecond`, `moveToEndFun`, `moveToStartFun`, `prefixTuple`, `suffixTuple`, `equivFin_inj`, `finset_enum_perm_eq`, `finset_univ_image_equivFin`, `IsSomeOnDistinct`, `IsSomeOnDistinctCo`, `isSomeOnDistinct_bulletOp_iff`
- `omega`, `deltaPath`, `deltaPath_length`, `omega_isSome_iff_deltaPath_isSome`, `omega_eq_of_deltaPath_init`, `deltaPath_eq_some_of_omega`, `deltaPath_isSome_of_injective`, `omega_isSome_of_injective`, `omega_ne_of_snoc`, `omega_perm`, `deltaPath_quotient_perm`, `finsetDeltaTarget`, `finsetDelta`, `finsetDelta_eq_of_injective`, `quotientLength_finsetDelta`, `finsetDelta_empty`, `isFinsetRightLcm_finsetDelta`
- `costarEquivStarOp`, `costarRevOp`, `tildeOmega`, `tildeOmega_eq_op_omega`, `pathLStar`, `tildeDeltaPath`, `tildeDeltaPath_eq_pathUnop_deltaPath`, `tildeDeltaPath_length`, `tildeDeltaPath_isSome_of_injective`, `tildeOmega_isSome_of_injective`, `tildeDeltaPath_eq_some_of_tildeOmega`, `tildeOmega_perm`, `tildeDeltaPath_quotient_perm`, `finsetTildeDeltaSource`, `finsetTildeDelta`, `finsetTildeDelta_eq_of_injective`, `quotientLength_finsetTildeDelta`, `finsetTildeDelta_empty`, `isFinsetLeftLcm_finsetTildeDelta`

**Literature-linked results**

- *theorem, exact match* — Proves permutation invariance of Ω, Δ, Ω̃, and Δ̃, evaluates their quotient lengths as finset cardinalities, and proves that finsetDelta / finsetTildeDelta realize finset right- and left-LCMs. (8 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy 2009](https://doi.org/10.5802/ambp.263), *Left-Garside categories, self-distributivity, and braids*


### Structure Categories of Unital Weak RC-Systems and Presentations with Units

`PaperLib.CategoryTheory.Garside.StructureCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/StructureCategory.lean) · 31 public theorems · 8 definitions · 825 lines

Unit-grid congruence `unitEquiv` on the free path category `Paths V` of a unital weak RC-system `(V, star, ε)`, the structure category `StructureCategory star ε` with canonical prefunctor `StructureCategory.iota`, the presentation with units `StructPresWithUnitsRel`, the categorical equivalence `structureCategoryEquivWithUnitsPres`, and the quadratic isoperimetric inequality (`K = 2`) for `StructPresWithUnitsRel` (Dehornoy et al., Chapter XIV §2).

**Main declarations**

- `unitEquiv`, `unitEquiv_def`, `unitEquiv_refl`, `unitEquiv_symm`, `unitEquiv_trans`, `unitEquiv_comp_left`, `unitEquiv_comp_right`, `unitEquivRel`, `unitEquiv_iff_quotient_eq`
- `StructureCategory`, `StructureCategory.iota`, `StructureCategory.iota_map_eq_id_iff`, `StructureCategory.iota_star_mk_eq_id_iff`, `StructureCategory.iota_map_injective_of_isUnitalWeakRC`, `StructureCategory.iota_star_mk_injective_of_isUnitalWeakRC`
- `StructPresWithUnitsRel`, `structPresWithUnitsRel_sound_unitEquiv`, `elemStepN_structPresWithUnitsRel_of_unitEquiv`, `structPresWithUnitsRel_quotient_map_eq_iff`, `structureCategoryEquivWithUnitsPres`, `hasQuadraticIsoperimetric_structPresWithUnitsRel`

**Literature-linked results**

- *theorem, exact match* — Characterizes arrows mapping to identities as unit edges, proves injectivity of iota on non-unit arrows and stars, and proves the explicit quadratic isoperimetric bound for the presentation with units. (6 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy 2009](https://doi.org/10.5802/ambp.263), *Left-Garside categories, self-distributivity, and braids*


### Unit-Free Presentations and Garside Properties of Structure Categories

`PaperLib.CategoryTheory.Garside.StructureCategoryGarside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Garside/StructureCategoryGarside.lean) · 43 public theorems · 19 definitions · 1,383 lines

Unit-free subquiver `NonUnitQuiver V ε`, unit-free right-cyclic condition `HasUnitFreeStarCond`, induced short right-complement map `nonUnitStar`, unit-free presentation `unitFreeStructRel`, agreement of `varthetaStar (nonUnitStar star hUF)` with unit-stripped `pathStar star`, sharp cube property, categorical equivalence `structureCategoryEquivUnitFreePres`, and Garside properties (iii)–(vi) for `StructureCategory star ε`: absence of nontrivial isomorphisms, left-cancellativity, unique conditional right-LCMs, Noetherianity, atom characterization, and Garside family generation by right-LCM closure of non-unit morphisms (Dehornoy et al., Chapter XIV §2).

**Main declarations**

- `NonUnitQuiver`, `HasUnitFreeStarCond`, `hasUnitFreeStarCond_def`, `hasUnitFreeStarCond_iff`, `nonUnitStar`, `nonUnitStar_self`, `nonUnitStar_eq_some_iff`, `nonUnitStar_eq_none_iff`
- `unitFreeStructRel`, `isHomogeneousRel_unitFreeStructRel`, `isShortRightComplemented_unitFreeStructRel`
- `embedNonUnitPath`, `stripUnitsPath`, `varthetaStar_nonUnitStar_eq`, `varthetaStar_nonUnitStar_stripUnitsPath`, `hasSharpCube_nonUnitStar`, `hasSharpArrowCube_nonUnitStar`, `structureCategoryEquivUnitFreePres`
- `hasNoNontrivialIso_structureCategory`, `isLeftCancellative_structureCategory`, `hasCondRightLcms_structureCategory`, `hasUniqueCondRightLcms_structureCategory`, `isRightCompl_structureCategory_of_pathStar`, `isRightCompl_iota_map_of_star`, `isNoetherian_structureCategory`, `StructureCategory.isAtom_iff`, `StructureCategory.isAtom_iff_nonUnitMorphism`, `NonUnitMorphism`, `isGenerating_nonUnitMorphism`, `isGarsideFamily_rightLcmClosure_nonUnitMorphism`, `rightLcmClosure_nonUnitMorphism_le`
- `UnitCompletion.hasUnitFreeStarCond`, `witness_structureCategory_unitCompletion_codiscreteBoolXor`

**Literature-linked results**

- *theorem, exact match* — Proves the sharp cube property for the unit-free presentation, absence of nontrivial isomorphisms, left-cancellativity, unique conditional right-LCMs, Noetherianity, identification of atoms with non-unit morphisms, and minimality of the right-LCM closure as a Garside family. (8 declarations; Dehornoy, Digne, Godelle et al. 2015)

**Sources**: [Dehornoy, Digne, Godelle et al. 2015](https://doi.org/10.4171/139), *Foundations of Garside Theory*; [Dehornoy 2009](https://doi.org/10.5802/ambp.263), *Left-Garside categories, self-distributivity, and braids*


