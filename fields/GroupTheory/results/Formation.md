# Formation

Area `PaperLib.GroupTheory.Formation` of DeepMind's PaperLib: 7 modules, 523 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 87 | Closure Properties of $p$-Solvable Groups, Simple-Subquotient Classes, and Formation Products |
| `ChiefSatellite` | 65 | Chief-Factor Satellites, Composition Multiplicities, and Finite Chief Extension Formations |
| `Defs` | 87 | Formations, Simple Subquotients, Simple-Subquotient Classes, and Minimal Non-Class Groups |
| `Projector` | 52 | $\mathfrak{F}$-Covering Subgroups, $\mathfrak{F}$-Projectors, and Gaschütz's Theorem |
| `ResiduallyInClass` | 54 | Residually-$\mathfrak{C}$ Groups, Finite Simple Classes, and Subdirect Criteria |
| `Saturated` | 66 | Saturated Formations, Huppert's Frattini Theorem, and Prime-Order Normal Extensions |
| `SecondMaximal` | 112 | Second Maximal Subgroups, Normal-Core Solvability Criteria, and Prime-Power Index Reductions |

### Closure Properties of $p$-Solvable Groups, Simple-Subquotient Classes, and Formation Products

`PaperLib.GroupTheory.Formation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/Basic.lean) · 87 public theorems · 5 definitions · 1,375 lines

This module develops the structural closure theory of `Group.IsPSolvable` (from `PaperLib.GroupTheory.Finite.UpperPSeries`), the simple-subquotient characterization of finite $p$-solvable groups, Burnside's normal $p$-complement and normal-Sylow bridges into $p$-nilpotency and $p$-length at most $1$, the extension-closed formation theorems for non-abelian simple-subquotient classes (`nonAbelianSimpleSubquotientClass`), simple-subquotient extension formations (`simpleSubquotientExtensionFormation`), `solvableFormation`, and `pSolvableFormation`, the theory of formation residuals and formation/extension products on finite groups, and concrete `[Nontrivial]` witnesses on $D_2$, $D_3$, and $A_5$.

**Main declarations**

- **Closure and structural API for `Group.IsPSolvable`**: `Subgroup.comap_upperPSeries_quotient_two_mul`, `Group.IsPSolvable.of_subsingleton`, `Group.IsPSolvable.of_isPiGroup`, `Group.IsPSolvable.of_not_dvd_card`, `Group.IsPSolvable.of_isPGroup`, `Group.IsPSolvable.of_mulEquiv`, `Group.IsPSolvable.subgroup`, `Group.IsPSolvable.of_injective`, `Group.IsPSolvable.of_surjective`, `Group.IsPSolvable.quotient`, `Group.IsPSolvable.extension`, `Group.IsPSolvable.prod`, `Group.isPSolvable_prod_iff`, `Group.IsPSolvable.pi`, `IsSimpleGroup.isPSolvable_iff`, `Group.isPSolvable_iff_forall_isSimpleSubquotient`, `Group.IsPSolvable.of_isSolvable`, `Group.not_isSolvable_and_dvd_card_of_not_isPSolvable`, `Group.IsMinimalNonSolvable.isPSolvable_or_isMinimalNonPSolvable`, `Group.isPNilpotent_of_normalizer_le_centralizer`, `Group.isPSolvable_of_normalizer_le_centralizer`, `Group.isPLengthAtMostOne_of_normal_sylow`, `Group.isPSolvable_of_normal_sylow`.
- **Fundamental formation theorems**: `isSubdirectClosed_of_isGroupClass_isSubgroupClosed_isExtensionClosed`, `IsExtensionClosed.prod`, `isGroupClass_nonAbelianSimpleSubquotientClass`, `isSubgroupClosed_nonAbelianSimpleSubquotientClass`, `isQuotientClosed_nonAbelianSimpleSubquotientClass`, `isExtensionClosed_nonAbelianSimpleSubquotientClass`, `isSubdirectClosed_nonAbelianSimpleSubquotientClass`, `isFormation_nonAbelianSimpleSubquotientClass`, `nonAbelianSimpleSubquotientClass_iff_of_normal`, `nonAbelianSimpleSubquotientFormation`, `simpleSubquotientExtensionFormation`, `le_simpleSubquotientExtensionClass`, `le_simpleSubquotientExtensionFormation`, `simpleSubquotientExtensionClass_mono`, `simpleSubquotientExtensionFormation_mono`, `isExtensionClosed_simpleSubquotientExtensionClass`, `isFormation_simpleSubquotientExtensionClass`, `solvableClass_le_nonAbelianSimpleSubquotientClass`, `solvableClass_le_simpleSubquotientExtensionClass`, `nonAbelianSimpleSubquotientClass_bot_iff_isSolvable`, `nonAbelianSimpleSubquotientClass_of_quotient_inf_eq_bot`, `isFormation_solvableClass`, `isExtensionClosed_solvableClass`, `solvableFormation`, `isFormation_pSolvableClass`, `isExtensionClosed_pSolvableClass`, `pSolvableFormation`, `pSolvableClass_iff_nonAbelianSimpleSubquotientClass_of_finite`, `solvableClass_le_pSolvableClass`, `pSolvableClass_le_simpleSubquotientExtensionClass_of_le`.
- **Formation residual and product theorems**: `formationResidual_map_equiv`, `formationResidual_comap_equiv`, `formationResidual_eq_bot_of_mem`, `IsFormation.mem_quotient_formationResidual`, `IsFormation.hasResidualQuotient`, `IsFormation.formationResidual_eq_bot_iff`, `IsFormation.formationResidual_le_iff_mem_quotient`, `isGroupClass_formationProduct`, `isGroupClass_extFormationProduct`, `formationProduct_mono_left`, `extFormationProduct_mono`, `le_formationProduct_right`, `le_extFormationProduct_left`, `le_extFormationProduct_right`, `extFormationProduct_le_formationProduct`, `formationProduct_iff_extFormationProduct_of_hasResidualQuotient`, `formationProduct_iff_extFormationProduct_of_finite`, `extFormationProduct_eq_right_of_le_of_isExtensionClosed`, `formationProduct_iff_right_of_hasResidualQuotient`, `formationProduct_iff_right_of_finite`.
- **Concrete `[Nontrivial]` witnesses**: `Group.isPSolvable_dihedralGroup_three`, `Group.isMinimalNonNilpotent_dihedralGroup_three`, `Group.isMinimalNonSolvable_alternatingGroup_fin_five`, `Group.isMinimalNonPSolvable_five_alternatingGroup_fin_five`, `witness_formationResidual_dihedralGroup_two`, `witness_formationResidual_alternatingGroup_fin_five`.

**Literature-linked results**

- *theorem, close match* — Closure and simple-subquotient characterizations of finite p-solvable groups and Burnside normal p-complement bridges. (6 declarations; Huppert 1967)
- *theorem, close match* — Universal quotient properties of Gaschütz formation residuals and agreement of formation and extension products on finite groups. (6 declarations; Gaschütz 1963)

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Ballester-Bolinches & Ezquerro 2006](https://doi.org/10.1007/1-4020-4719-3), *Classes of Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Gaschütz 1963](https://doi.org/10.1007/bf01162386), *Zur Theorie der endlichen auflösbaren Gruppen*


### Chief-Factor Satellites, Composition Multiplicities, and Finite Chief Extension Formations

`PaperLib.GroupTheory.Formation.ChiefSatellite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/ChiefSatellite.lean) · 65 public theorems · 9 definitions · 897 lines

This module develops normal-subgroup closure (`IsNormalSubgroupClosed`), the finite solvable formation (`finiteSolvableClass`, `finiteSolvableFormation`), chief-factor satellites (`chiefFactorSatellite`, `chiefFactorSatelliteFormation`), their Jordan–Hölder factor-multiplicity characterization via `Group.compositionMultiplicity`, unconditional formation and extension closure for arbitrary defining classes $s$, finite chief extension formations (`nonAbelianCompositionFactors`, `chiefExtensionClassOf`, `chiefExtensionFormationOf`), and the `[Nontrivial]` separation witness on $A_6$ separating `chiefFactorSatellite` from `nonAbelianSimpleSubquotientClass`.

**Main declarations**

- **Normal-subgroup closure and finite solvable formation**: `IsNormalSubgroupClosed`, `isNormalSubgroupClosed_def`, `isNormalSubgroupClosed_iff`, `IsSubgroupClosed.isNormalSubgroupClosed`, `IsNormalSubgroupClosed.inf`, `isNormalSubgroupClosed_top`, `IsExtensionClosed.isSubdirectClosed_of_isNormalSubgroupClosed`, `finiteSolvableClass`, `finiteSolvableClass_def`, `finiteSolvableClass_apply`, `isGroupClass_finiteSolvableClass`, `isSubgroupClosed_finiteSolvableClass`, `isNormalSubgroupClosed_finiteSolvableClass`, `isQuotientClosed_finiteSolvableClass`, `isExtensionClosed_finiteSolvableClass`, `isSubdirectClosed_finiteSolvableClass`, `isFormation_finiteSolvableClass`, `finiteSolvableFormation`, `finiteSolvableFormation_carrier`, `mem_finiteSolvableFormation_iff`, `finiteSolvableFormation_le_solvableFormation`.
- **Chief-factor satellites and multiplicity equivalence**: `chiefFactorSatellite`, `chiefFactorSatellite_def`, `chiefFactorSatellite_apply`, `chiefFactorSatellite_mono`, `chiefFactorSatellite.finite`, `chiefFactorSatellite_iff_forall_compositionMultiplicity_exists_mulEquiv`, `chiefFactorSatellite_iff_forall_compositionMultiplicity`, `isGroupClass_chiefFactorSatellite`, `isNormalSubgroupClosed_chiefFactorSatellite`, `isQuotientClosed_chiefFactorSatellite`, `isExtensionClosed_chiefFactorSatellite`, `isSubdirectClosed_chiefFactorSatellite`, `isFormation_chiefFactorSatellite`, `chiefFactorSatellite_normal_iff`, `chiefFactorSatellite.prod`, `chiefFactorSatellite.pi`, `chiefFactorSatellite_bot_iff`, `chiefFactorSatellite_bot_eq_finiteSolvableClass`, `finiteSolvableClass_le_chiefFactorSatellite`, `chiefFactorSatellite_of_nonAbelianSimpleSubquotientClass`, `chiefFactorSatelliteFormation`, `chiefFactorSatelliteFormation_carrier`, `mem_chiefFactorSatelliteFormation_iff`, `chiefFactorSatelliteFormation_mono`, `chiefFactorSatelliteFormation_bot_eq_finiteSolvableFormation`, `finiteSolvableFormation_le_chiefFactorSatelliteFormation`.
- **Non-abelian composition factors and finite chief extension formations**: `nonAbelianCompositionFactors`, `nonAbelianCompositionFactors_def`, `nonAbelianCompositionFactors_apply`, `nonAbelianCompositionFactors_mono`, `nonAbelianCompositionFactors_of_mulEquiv`, `chiefExtensionClassOf`, `chiefExtensionClassOf_def`, `chiefExtensionClassOf_apply`, `chiefExtensionClassOf_mono`, `chiefExtensionClassOf_iff_forall_compositionMultiplicity`, `isGroupClass_chiefExtensionClassOf`, `isNormalSubgroupClosed_chiefExtensionClassOf`, `isQuotientClosed_chiefExtensionClassOf`, `isExtensionClosed_chiefExtensionClassOf`, `isSubdirectClosed_chiefExtensionClassOf`, `isFormation_chiefExtensionClassOf`, `finiteSolvableClass_le_chiefExtensionClassOf`, `mem_chiefExtensionClassOf_of_mem`, `le_chiefExtensionClassOf_of_forall_finite`, `chiefExtensionFormationOf`, `chiefExtensionFormationOf_carrier`, `mem_chiefExtensionFormationOf_iff`, `chiefExtensionFormationOf_mono`, `finiteSolvableFormation_le_chiefExtensionFormationOf`.
- **Separation witness on $A_6$**: `chiefFactorSatellite_and_not_nonAbelianSimpleSubquotientClass_alternatingGroup_fin_six`, `not_isSubgroupClosed_chiefFactorSatellite_alternatingGroup_fin_six`.

**Literature-linked results**

- *theorem, close match* — Subdirect closure of normal-subgroup- and extension-closed classes, composition-multiplicity characterization, and formation closure of chief satellites. (6 declarations; Ballester-Bolinches & Ezquerro 2006)

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Ballester-Bolinches & Ezquerro 2006](https://doi.org/10.1007/1-4020-4719-3), *Classes of Finite Groups*; [Guo 2000](https://doi.org/10.1007/978-94-011-4054-6), *The Theory of Classes of Groups*


### Formations, Simple Subquotients, Simple-Subquotient Classes, and Minimal Non-Class Groups

`PaperLib.GroupTheory.Formation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/Defs.lean) · 87 public theorems · 31 definitions · 1,373 lines

This module establishes the foundational definitions and basic API for group classes, formations, formation functions and simple-group formation functions, simple subquotients, group classes defined by non-abelian simple subquotients (sections $H / K$ with $K \trianglelefteq H \le G$, as distinct from Jordan–Hölder composition factors), formation residuals and products, and minimal non-class groups, reusing `Group.IsPSolvable` and `Group.IsPNilpotent` from `PaperLib.GroupTheory.Finite.UpperPSeries`, under standard Lean axioms.

**Main declarations**

- `PaperLib.IsSimpleSubquotient`, `PaperLib.isSimpleSubquotient_iff_exists_surjective`, `PaperLib.IsSimpleSubquotient.or_of_normal`, `PaperLib.isSimpleSubquotient_iff_of_normal`, `PaperLib.exists_normal_isSimpleGroup_quotient`, `PaperLib.isSolvable_iff_forall_isSimpleSubquotient_isMulCommutative`: simple subquotients and the simple-subquotient characterization of finite solvable groups.
- `PaperLib.GroupClass`, `PaperLib.IsGroupClass`, `PaperLib.IsSubgroupClosed`, `PaperLib.IsQuotientClosed`, `PaperLib.IsSubdirectClosed`, `PaperLib.IsExtensionClosed`, `PaperLib.IsFormation`, `PaperLib.Formation`, `PaperLib.Formation.ofOption`, `PaperLib.FormationFunction`, `PaperLib.IsSimpleGroupFormationFunction`, `PaperLib.SimpleGroupFormationFunction`: group classes, closure predicates, the meet-semilattice with top of bundled formations, and local/simple-group formation functions (allowing empty classes via `Option Formation.{u}` and preserving the `Group` instance with isomorphism invariance).
- `PaperLib.nonAbelianSimpleSubquotientClass`, `PaperLib.nonAbelianSimpleSubquotients`, `PaperLib.simpleSubquotientExtensionClass`, `PaperLib.solvableClass`, `PaperLib.pSolvableClass`: group classes determined by non-abelian simple subquotients, together with the solvable and $p$-solvable group classes.
- `PaperLib.formationResidual`, `PaperLib.HasResidualQuotient`, `PaperLib.formationProduct`, `PaperLib.extFormationProduct`: formation residuals $G^{\mathfrak{C}}$ and formation/extension products.
- `PaperLib.Group.IsMinimalNonClass`, `PaperLib.Group.IsMinimalNonNilpotent`, `PaperLib.Group.IsMinimalNonSolvable`, `PaperLib.Group.IsMinimalNonPSolvable`: minimal non-$\mathfrak{C}$, minimal non-nilpotent, minimal non-solvable, and minimal non-$p$-solvable groups with `IsCoatom` characterizations and `MulEquiv` invariance.

**Literature-linked results**

- *theorem, close match* — Simple-subquotient solvability characterization, intersection closure of formations, residual Galois property, and coatom characterizations of minimal non-nilpotent and minimal non-solvable groups. (6 declarations; Huppert 1967)

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Ballester-Bolinches & Ezquerro 2006](https://doi.org/10.1007/1-4020-4719-3), *Classes of Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Gaschütz 1963](https://doi.org/10.1007/bf01162386), *Zur Theorie der endlichen auflösbaren Gruppen*


### $\mathfrak{F}$-Covering Subgroups, $\mathfrak{F}$-Projectors, and Gaschütz's Theorem

`PaperLib.GroupTheory.Formation.Projector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/Projector.lean) · 52 public theorems · 6 definitions · 1,492 lines

This module develops $\mathfrak{F}$-covering subgroups (`PaperLib.Subgroup.IsFormationCovering`), $\mathfrak{F}$-maximal subgroups (`PaperLib.Subgroup.IsFormationMaximal`), and $\mathfrak{F}$-projectors (`PaperLib.Subgroup.IsFormationProjector`) for `GroupClass.{u}`, proving the intermediate-projector characterization of covering subgroups, Gaschütz's existence, conjugacy, and covering–projector equivalence for saturated formations in finite solvable groups, and identifications with Carter subgroups and Hall $\pi$-subgroups.

**Main declarations**

- `PaperLib.Subgroup.IsFormationCovering`, `PaperLib.Subgroup.IsFormationMaximal`, `PaperLib.Subgroup.IsFormationProjector`: definitions and persistence properties.
- `PaperLib.Subgroup.isFormationCovering_iff_forall_subgroupOf_isFormationProjector`: covering subgroups as projectors in all intermediate subgroups.
- `PaperLib.Group.IsSolvable.exists_isFormationCovering`, `PaperLib.Subgroup.IsFormationCovering.exists_conj_eq`, `PaperLib.Subgroup.IsFormationProjector.isFormationCovering`, `PaperLib.Subgroup.isFormationCovering_iff_isFormationProjector`, `PaperLib.Group.IsSolvable.exists_isFormationProjector`, `PaperLib.Subgroup.IsFormationProjector.exists_conj_eq`: Gaschütz's theorem for saturated formations in finite solvable groups.
- `PaperLib.Subgroup.isFormationCovering_nilpotentClass_iff_isCarterSubgroup`, `PaperLib.Subgroup.isFormationCovering_piGroupClass_iff_isHallPiSubgroup`: Carter and Hall $\pi$-subgroup specializations.
- `PaperLib.Subgroup.isFormationCovering_zpowers_swap_perm_fin_three`, `PaperLib.Subgroup.not_isFormationCovering_alternatingGroup_fin_three`, `PaperLib.Group.not_exists_isFormationCovering_alternatingGroup_fin_five`: examples on $\mathrm{Sym}(3)$, $A_3$, and $A_5$.

**Literature-linked results**

- *theorem, exact match* — Equivalence of covering subgroups and projectors (in intermediate subgroups for quotient-closed classes, and globally for saturated formations in finite solvable groups), and Gaschütz's existence and conjugacy theorem. (6 declarations; Gaschütz 1963)
- *theorem, exact match* — Identification of covering subgroups and projectors for the nilpotent formation with Carter (nilpotent self-normalizing) subgroups. (3 declarations; Carter 1961)
- *theorem, close match* — Identification of covering subgroups and projectors for the pi-group formation with Hall pi-subgroups in finite solvable groups. (3 declarations; Hall 1928)

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Ballester-Bolinches & Ezquerro 2006](https://doi.org/10.1007/1-4020-4719-3), *Classes of Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Gaschütz 1963](https://doi.org/10.1007/bf01162386), *Zur Theorie der endlichen auflösbaren Gruppen*; [Carter 1961](https://doi.org/10.1007/bf01211016), *Nilpotent self-normalizing subgroups of soluble groups*; [Hall 1928](https://doi.org/10.1112/jlms/s1-3.2.98), *A Note on Soluble Groups*


### Residually-$\mathfrak{C}$ Groups, Finite Simple Classes, and Subdirect Criteria

`PaperLib.GroupTheory.Formation.ResiduallyInClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/ResiduallyInClass.lean) · 54 public theorems · 4 definitions · 648 lines

This module develops the theory of groups residually in a group class `ℭ : GroupClass.{u}` (`Group.IsResiduallyIn`), together with the classes of finite groups (`Group.finiteClass`), finite simple groups (`Group.finiteSimpleClass`), and nonabelian finite simple groups (`Group.nonabelianFiniteSimpleClass`), subdirect embedding criteria via `MonoidHom.IsSubdirectEmbedding`, permanence properties, and concrete `[Nontrivial]` separation witnesses.

**Main declarations**

- **Residually-$\mathfrak{C}$ groups**: `Group.IsResiduallyIn`, `Group.isResiduallyIn_def`, `Group.isResiduallyIn_iff`, `Group.isResiduallyIn_iff_formationResidual_eq_bot`, `Group.isResiduallyIn_iff_forall_exists_surjective_of_mulEquiv`, `Group.isResiduallyIn_iff_forall_exists_surjective`, `Group.isResiduallyIn_iff_forall_exists_hom_of_mulEquiv`, `Group.isResiduallyIn_iff_forall_exists_hom`.
- **Finite and finite simple group classes**: `Group.finiteClass`, `Group.finiteClass_def`, `Group.finiteClass_apply`, `Group.isGroupClass_finiteClass`, `Group.isSubgroupClosed_finiteClass`, `Group.isQuotientClosed_finiteClass`, `Group.isSubdirectClosed_finiteClass`, `Group.isFormation_finiteClass`, `Group.finiteSimpleClass`, `Group.finiteSimpleClass_def`, `Group.finiteSimpleClass_apply`, `Group.finiteSimpleClass_of_mulEquiv`, `Group.finiteSimpleClass_congr`, `Group.not_isGroupClass_finiteSimpleClass`, `Group.nonabelianFiniteSimpleClass`, `Group.nonabelianFiniteSimpleClass_def`, `Group.nonabelianFiniteSimpleClass_apply`, `Group.nonabelianFiniteSimpleClass_of_mulEquiv`, `Group.nonabelianFiniteSimpleClass_congr`, `Group.not_isGroupClass_nonabelianFiniteSimpleClass`, `Group.nonabelianFiniteSimpleClass_le_finiteSimpleClass`, `Group.finiteSimpleClass_le_finiteClass`, `Group.isResiduallyIn_finiteClass_iff_residuallyFinite`.
- **Subdirect embedding criteria**: `Group.IsResiduallyIn.of_isSubdirectEmbedding_of_mulEquiv`, `Group.IsResiduallyIn.of_isSubdirectEmbedding`, `Group.IsResiduallyIn.of_isSubdirectEmbedding_isResiduallyIn_of_mulEquiv`, `Group.IsResiduallyIn.of_isSubdirectEmbedding_isResiduallyIn`, `Group.isResiduallyIn_iff_exists_isSubdirectEmbedding_of_mulEquiv`, `Group.isResiduallyIn_iff_exists_isSubdirectEmbedding`.
- **Permanence properties**: `Group.IsResiduallyIn.of_subsingleton`, `Group.IsResiduallyIn.of_mem_of_mulEquiv`, `Group.IsResiduallyIn.of_mem`, `Group.IsResiduallyIn.of_mulEquiv_of_iso`, `Group.IsResiduallyIn.of_mulEquiv`, `Group.IsResiduallyIn.congr_of_mulEquiv`, `Group.IsResiduallyIn.congr`, `Group.IsResiduallyIn.mono`, `Group.IsResiduallyIn.of_injective_of_mulEquiv`, `Group.IsResiduallyIn.of_injective`, `Group.IsResiduallyIn.subgroup`, `Group.IsResiduallyIn.pi_of_mulEquiv`, `Group.IsResiduallyIn.pi`, `Group.IsResiduallyIn.prod_of_mulEquiv`, `Group.IsResiduallyIn.prod`.
- **Concrete `[Nontrivial]` witnesses**: `Group.isResiduallyIn_nonabelianFiniteSimpleClass_alternatingGroup_fin_five`, `Group.isResiduallyIn_finiteSimpleClass_alternatingGroup_fin_five`, `Group.isResiduallyIn_finiteSimpleClass_multiplicative_zmod_two`, `Group.not_isResiduallyIn_nonabelianFiniteSimpleClass_multiplicative_zmod_two`, `Group.not_isResiduallyIn_finiteSimpleClass_multiplicative_zmod_four`, `Group.witness_isResiduallyIn_separations`.

**Literature-linked results**

- *theorem, close match* — Subdirect embedding characterization, triviality of the C-residual, and subgroup/product permanence of residually-C groups. (6 declarations; Birkhoff 1944)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*; [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*


### Saturated Formations, Huppert's Frattini Theorem, and Prime-Order Normal Extensions

`PaperLib.GroupTheory.Formation.Saturated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/Saturated.lean) · 66 public theorems · 13 definitions · 1,076 lines

This module develops the formation of supersolvable groups (`Group.supersolvableClass`, `Group.supersolvableFormation`), saturated and finite formations (`Group.IsSaturated`, `Group.IsSaturatedFormation`, `Group.IsFiniteFormation`, `Group.IsFiniteSaturatedFormation`, `Group.SaturatedFormation`), Frattini-quotient lifting (`Group.IsSaturated.of_le_frattini`), solvable saturation (`Group.isSaturated_solvableClass`, `Group.solvableSaturatedFormation`), **Huppert's Frattini theorem** (1954) that a finite group $G$ is supersolvable whenever $G / \Phi(G)$ is supersolvable (`Group.isSupersolvable_of_isSupersolvable_quotient_frattini`, `Group.isSaturated_supersolvableClass`, `Group.supersolvableSaturatedFormation`), the prime-order normal subgroup extension theorem (`Group.IsFiniteSaturatedFormation.mem_of_normal_prime_card_of_supersolvable_le`), and `[Nontrivial]` witnesses on `QuaternionGroup 2`, `Equiv.Perm (Fin 3)`, and `alternatingGroup (Fin 4)`.

**Main declarations**

- `Group.supersolvableClass`, `Group.isFormation_supersolvableClass`, `Group.supersolvableFormation`, `Group.supersolvableClass_le_solvableClass`, `Group.supersolvableFormation_le_solvableFormation`.
- `Group.IsSaturated`, `Group.IsSaturated.of_le_frattini`, `Group.IsSaturatedFormation`, `Group.IsFiniteFormation`, `Group.isFiniteFormation_of_isFormation`, `Group.IsFiniteSaturatedFormation`, `Group.IsFiniteSaturatedFormation.of_le_frattini`, `Group.SaturatedFormation`, `Group.SaturatedFormation.toFiniteSaturatedFormation`.
- `Group.isSolvable_of_isSolvable_quotient_frattini`, `Group.isSaturated_solvableClass`, `Group.solvableSaturatedFormation`, `Group.isSupersolvable_of_isSupersolvable_quotient_frattini`, `Group.isSupersolvable_quotient_frattini_iff`, `Group.isSaturated_supersolvableClass`, `Group.supersolvableSaturatedFormation`, `Group.supersolvableSaturatedFormation_le_solvableSaturatedFormation`.
- `Group.IsFiniteSaturatedFormation.mem_of_normal_prime_card_of_supersolvable_le`, `Group.IsSaturatedFormation.mem_of_normal_prime_card_of_supersolvable_le`, `Group.SaturatedFormation.mem_of_normal_prime_card_of_supersolvable_le`, `Group.witness_supersolvableSaturatedFormation_quaternionGroup_two`, `Group.witness_supersolvableSaturatedFormation_perm_fin_three`, `Group.witness_solvable_not_supersolvable_alternatingGroup_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Huppert's Frattini theorem (1954): a finite group G is supersolvable if and only if G / Phi(G) is supersolvable, so the supersolvable formation is saturated. (5 declarations; Huppert 1954)
- *theorem, close match* — Prime-order normal subgroup extension closure for saturated formations containing the supersolvable groups. (3 declarations; Ballester-Bolinches & Ezquerro 2006)

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Ballester-Bolinches & Ezquerro 2006](https://doi.org/10.1007/1-4020-4719-3), *Classes of Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Gaschütz 1963](https://doi.org/10.1007/bf01162386), *Zur Theorie der endlichen auflösbaren Gruppen*; [Huppert 1954](https://doi.org/10.1007/bf01187387), *Normalteiler und maximale Untergruppen endlicher Gruppen*


### Second Maximal Subgroups, Normal-Core Solvability Criteria, and Prime-Power Index Reductions

`PaperLib.GroupTheory.Formation.SecondMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Formation/SecondMaximal.lean) · 112 public theorems · 19 definitions · 1,401 lines

This module develops the general theory of second maximal and strictly second maximal subgroups, powerset lattices of subgroup families, Dedekind modularity and the product identity $X = HN$, normal-core solvability criteria (Wang; Miao–Zhou–Gao–Liu), the minimal-counterexample Frattini reduction, and prime-power-index reductions in minimal normal subgroups leading to the Guralnick dichotomy.

**Main declarations**

- **Covering and coatoms**: `Subgroup.isCoatom_subgroupOf_iff_covBy`, `Subgroup.covBy_iff_le_and_isCoatom_subgroupOf`, `Subgroup.covBy_map_subtype_iff`, `Subgroup.isCoatom_comap_iff_of_surjective`, `Subgroup.isCoatom_map_equiv`, `Subgroup.covBy_comap_iff_of_surjective`, `Subgroup.covBy_map_equiv`, `Subgroup.covBy_comap_equiv`.
- **Second maximal and strictly second maximal subgroups**: `Subgroup.maximalSubgroups`, `Subgroup.IsSecondMaximal`, `Subgroup.secondMaximalSubgroups`, `Subgroup.maximalSubgroupSets`, `Subgroup.secondMaximalSubgroupSets`, `Subgroup.maximalOvergroups`, `Subgroup.maximalCoveringOvergroups`, `Subgroup.IsStrictlySecondMaximal`, `Subgroup.strictlySecondMaximalSubgroups`, `Subgroup.IsSecondMaximal.exists_le_isStrictlySecondMaximal`, `Lattice.exists_isLUB_and_isGLB_pair`, `exists_lattice_iff_forall_exists_isLUB_and_isGLB`, `Subgroup.instLatticeMaximalSubgroupSets`, `Subgroup.instLatticeSecondMaximalSubgroupSets`.
- **Normal modularity, normal core, and Frattini helpers**: `Subgroup.covBy_sup_eq_of_le_of_not_le`, `Subgroup.sup_inf_assoc_of_normal_of_le`, `Subgroup.sup_inf_assoc_of_le_of_normal`, `Subgroup.IsSecondMaximal.isCoatom_sup_of_normal`, `Subgroup.IsSecondMaximal.eq_sup_of_mem_maximalOvergroups`, `Subgroup.IsSecondMaximal.coe_eq_mul_of_mem_maximalOvergroups`, `Subgroup.isCoatom_sup_of_covBy_of_inf_le`, `Subgroup.not_le_of_covBy_of_inf_le_of_lt_lt_top`, `Subgroup.normalCore_comap_of_surjective`, `Subgroup.normalCore_comap_lt_normalCore_comap_iff_of_surjective`, `Subgroup.normalCore_map_mk'_normalCore_eq_bot`, `Subgroup.subgroupOf_le_frattini_of_forall_covBy`, `Subgroup.isSolvable_subgroupOf_of_forall_covBy`, `Group.isSolvable_of_isSolvable_quotient_inf_eq_bot`, `Subgroup.isPrimePow_index_of_isCoatom_of_isSolvable`, `Subgroup.isPrimePow_index_of_isCoatom_of_le_of_isSolvable_quotient`, `Subgroup.exists_isMinimalNormal_le_of_normal_ne_bot`, `Subgroup.eq_of_isMinimalNormal_of_isSolvable_quotient`.
- **Normal-core solvability criteria**: `Subgroup.HasSecondMaximalCoreIncrease`, `Subgroup.HasStrictlySecondMaximalCoreIncrease`, `Subgroup.HasSecondMaximalCoreIncrease.of_isSolvable`, `Subgroup.HasStrictlySecondMaximalCoreIncrease.of_isSolvable`, `IsSimpleGroup.isSolvable_of_hasStrictlySecondMaximalCoreIncrease`, `Subgroup.exists_unique_isMinimalNormal_not_isSolvable_of_forall_isSolvable_quotient`, `Subgroup.subgroupOf_le_frattini_of_hasStrictlySecondMaximalCoreIncrease`, `Subgroup.isNilpotent_inf_of_hasStrictlySecondMaximalCoreIncrease`, `Subgroup.isSolvable_inf_of_hasStrictlySecondMaximalCoreIncrease`, `Subgroup.SecondMaximalCoreSolvableConverse`, `Subgroup.StrictlySecondMaximalCoreSolvableConverse`, `Subgroup.isSolvable_iff_hasSecondMaximalCoreIncrease_of_converse`, `Subgroup.isSolvable_iff_hasStrictlySecondMaximalCoreIncrease_of_converse`.
- **Prime-power index and Guralnick bridge**: `Subgroup.relIndex_sup_of_normal_right`, `Subgroup.relIndex_eq_index_of_sup_eq_top`, `Subgroup.relIndex_eq_index_of_isCoatom_of_not_le`, `Subgroup.IsSecondMaximal.relIndex_eq_relIndex_of_mem_maximalOvergroups`, `Subgroup.IsSecondMaximal.isPrimePow_relIndex_iff_of_mem_maximalOvergroups`, `Subgroup.exists_isCoatom_le_and_index_eq_prime_pow_of_index_eq_prime_pow`, `Subgroup.exists_isCoatom_index_eq_prime_pow_of_mulEquiv_pi`, `Group.GuralnickTwoPrimePowerIndex`, `Subgroup.isMulCommutative_or_exists_finPi_psl2_seven_of_isMinimalNormal`.
- **Concrete witnesses**: `Subgroup.bot_isStrictlySecondMaximal_dihedralGroup_two`, `Subgroup.hasSecondMaximalCoreIncrease_dihedralGroup_two`, `Subgroup.not_hasStrictlySecondMaximalCoreIncrease_alternatingGroup_fin_five`, `Subgroup.not_hasSecondMaximalCoreIncrease_alternatingGroup_fin_five`.

**Literature-linked results**

- *theorem, close match* — Quotient inheritance, solvable necessity, minimal-counterexample unique minimal normal subgroup reduction, and Frattini nilpotency under second-maximal core increase. (6 declarations; Wang 1996)
- *theorem, close match* — Prime-power-index maximal overgroup reductions and the minimal-normal PSL(2, 7) dichotomy. (3 declarations; Guralnick 1983)

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Ballester-Bolinches & Ezquerro 2006](https://doi.org/10.1007/1-4020-4719-3), *Classes of Finite Groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Huppert 1954](https://doi.org/10.1007/bf01187387), *Normalteiler und maximale Untergruppen endlicher Gruppen*; [Wang 1996](https://doi.org/10.1006/jabr.1996.0103), *C-Normality of Groups and Its Properties*; [Guralnick 1983](https://doi.org/10.1016/0021-8693(83)90190-4), *Subgroups of prime power index in a simple group*


