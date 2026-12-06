# Geometric Hyperbolic

Area `PaperLib.GroupTheory.GeometricHyperbolic` of DeepMind's PaperLib: 10 modules, 273 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GroupEnds` | 12 | Intrinsic Group Ends and Hopf's $\{0, 1, 2, \infty\}$ Theorem |
| `HyperbolicDehnRips` | 21 | Elementary Hyperbolic Groups, Dehn Presentations, and Rips' Short Exact Sequence |
| `OuterSpace` | 50 | Culler–Vogtmann Outer Space $\mathcal{CV}_n$ and the $(3n - 4)$ Dimension Bound |
| `PropertyTRigidity` | 43 | Kazhdan's Property `(T)`, Fixed-Point Rigidity, and Classifying Spaces `E_ℱ G` |
| `QuasiIsometryGrowth` | 41 | Cayley $2$-Complexes, Finite Presentability, and the Metric Švarc–Milnor Lemma |
| `RipsComplexAcyclicity` | 20 | Rips Complexes and Simplicial Acyclicity for Hyperbolic Groups |
| `RipsConstruction` | 21 | Rips' Explicit $C'(\lambda)$ Small-Cancellation Relator Construction |
| `RipsHomology` | 16 | Homology at Infinity and Bestvina Boundary Duality |
| `TwoEndedGroups` | 9 | Classification of Two-Ended Groups (Hopf--Stallings--Wall) |
| `WordHyperbolic` | 40 | Gromov-Hyperbolic Groups, Boundary Invariance, and Word-Quasiconvex Subgroups |

### Intrinsic Group Ends and Hopf's $\{0, 1, 2, \infty\}$ Theorem

`PaperLib.GroupTheory.GeometricHyperbolic.GroupEnds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/GroupEnds.lean) · 12 public theorems · 3 definitions · 922 lines

Flags: 1 formalization caveat

This module develops intrinsic ends of finitely generated groups and Hopf's $\{0, 1, 2, \infty\}$ classification theorem under standard Lean axioms:

- `Group.groupEndCount`, `Group.groupEndCount_def`: intrinsic number of ends $e(G) \in \mathbb{N}_\infty$ defined as `Group.pairEndCount G ⊥`.
- `Group.groupEndCount_eq_endCount_rightCayley`, `Group.groupEndCount_eq_zero_of_not_fg`, `MulEquiv.groupEndCount_eq`: agreement with the combinatorial end count of `SimpleGraph.rightCayley S`, vanishing outside finitely generated groups, and isomorphism invariance.
- `Group.groupEndCount_eq_of_isQuasiIsometric_withWordDist`: quasi-isometry invariance of `Group.groupEndCount` over finite generating sets.
- `Group.groupEndCount_eq_zero_iff_finite`, `Group.groupEndCount_eq_top_of_three_le`, `Group.groupEndCount_mem_hopfSet`: Hopf's $\{0, 1, 2, \infty\}$ theorem.
- `Group.groupEndCount_zmod2`, `Group.groupEndCount_intProd`, `Group.groupEndCount_int`, `Group.groupEndCount_freeGroup_fin2`: concrete $0$-, $1$-, $2$-, and $\infty$-ended group witnesses.

**Main declarations**

- `Group.groupEndCount`, `Group.groupEndCount_def`, `Group.groupEndCount_eq_endCount_rightCayley`, `Group.groupEndCount_eq_zero_of_not_fg`, `MulEquiv.groupEndCount_eq`, `Group.groupEndCount_eq_of_isQuasiIsometric_withWordDist`, `Group.groupEndCount_eq_zero_iff_finite`, `Group.groupEndCount_eq_top_of_three_le`, `Group.groupEndCount_mem_hopfSet`, `Group.groupEndCount_zmod2`, `Group.groupEndCount_intProd`, `Group.groupEndCount_int`, `Group.groupEndCount_freeGroup_fin2`.

**Literature-linked results**

- *theorem, exact match* — Quasi-isometry invariance of e(G), Hopf's theorem e(G) ∈ {0, 1, 2, ∞}, and canonical 0-, 1-, 2-, and ∞-ended witnesses. (8 declarations; Hopf 1943; Bridson & Haefliger 1999; Geoghegan 2008)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Hopf 1943](https://doi.org/10.1007/bf02568567), *Enden offener Räume und unendliche diskontinuierliche Gruppen*


### Elementary Hyperbolic Groups, Dehn Presentations, and Rips' Short Exact Sequence

`PaperLib.GroupTheory.GeometricHyperbolic.HyperbolicDehnRips` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/HyperbolicDehnRips.lean) · 21 public theorems · 14 definitions · 1,482 lines

This module establishes the finite-subgroup, centralizer, elementary-classification, relative and acylindrical hyperbolicity bridge, Dehn-presentation, and Rips small-cancellation short exact sequence theorems under standard Lean axioms:

1. **Uniform finite subgroup bound, centralizers, elementary hyperbolic groups, and bridges**:
- Uniform cardinality bound $M \ge 1$ on all finite subgroups of a word-hyperbolic group (`Group.exists_natCard_le_of_isWordHyperbolicGroup`);
- Virtual cyclicity and word-quasiconvexity of centralizers of infinite-order elements (`Group.isVirtuallyCyclic_centralizer_of_isWordHyperbolicGroup`);
- Four-way equivalence (`Group.isVirtuallyCyclic_tfae_of_isWordHyperbolicGroup`) characterizing virtually cyclic word-hyperbolic groups via `#∂_∞(G, d_S) ≤ 2` (`Finite` + `Nat.card ≤ 2`), `Metric.IsElementarilyEmbeddable (G, d_S)`, and failure of `Metric.IsNonElementaryHyperbolic`;
- Bridges characterizing word-hyperbolic groups as finitely generated groups relatively hyperbolic with respect to an empty peripheral family (`Group.isWordHyperbolicGroup_iff_isRelativelyHyperbolic_of_isEmpty`) and embedding non-virtually-cyclic word-hyperbolic groups into `Group.IsAcylindricallyHyperbolic` (`Group.isAcylindricallyHyperbolic_of_isWordHyperbolicGroup`), plus Bowditch tight geodesics on trees (`SimpleGraph.IsTree.isFine_and_isRipsHyperbolic_iff_hasTightGeodesics`).
2. **Dehn presentations and decidable word problem**:
- `FreeGroup.IsDehnPresentation` on finite alphabets and finite relator lists, linear word-reduction bound ($\le |w|$ steps), decidable word-problem predicate, and `DecidableEq` on `PresentedGroup (R.toFinset : Set (FreeGroup α))` (`FreeGroup.IsDehnPresentation.decidableEqPresentedGroup`).
3. **Rips' $C'(\lambda)$ short exact sequence construction**:
- Using `FreeGroup.ripsRelatorList` over `α ⊕ Fin 2` (from `PaperLib.GroupTheory.GeometricHyperbolic.RipsConstruction`), defines `FreeGroup.RipsGroup`, `FreeGroup.ripsKernel`, and `FreeGroup.ripsQuotientHom` onto `PresentedGroup (R.toFinset : Set (FreeGroup α))`, proving normality of `ripsKernel`, surjectivity, exact kernel equality, and `FreeGroup.rips_shortExactSequence`.

**Main declarations**

- `Group.exists_natCard_le_of_isWordHyperbolicGroup`, `Group.isVirtuallyCyclic_centralizer_of_isWordHyperbolicGroup`, `Group.isVirtuallyCyclic_tfae_of_isWordHyperbolicGroup`, `Group.isWordHyperbolicGroup_iff_isRelativelyHyperbolic_of_isEmpty`, `Group.isAcylindricallyHyperbolic_of_isWordHyperbolicGroup`, `SimpleGraph.IsTree.isFine_and_isRipsHyperbolic_iff_hasTightGeodesics`
- `FreeGroup.IsDehnPresentation`, `FreeGroup.IsDehnPresentation.exists_linear_reduction`, `FreeGroup.IsDehnPresentation.decidableWordProblem`, `FreeGroup.IsDehnPresentation.decidableEqPresentedGroup`
- `FreeGroup.RipsGroup`, `FreeGroup.ripsKernel`, `FreeGroup.ripsQuotientHom`, `FreeGroup.normal_ripsKernel`, `FreeGroup.ripsQuotientHom_surjective`, `FreeGroup.ker_ripsQuotientHom`, `FreeGroup.rips_shortExactSequence`

**Literature-linked results**

- *theorem, exact match* — Dehn linear word-reduction lemma, fine-graph characterization, and exactness of Rips' short exact sequence. (3 declarations; Gromov 1987; Rips 1982; Bowditch 2012; Farb 1998)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Rips 1982](https://doi.org/10.1112/blms/14.1.45), *Subgroups of small cancellation groups*; [Bowditch 2012](https://doi.org/10.1142/s0218196712500166), *Relatively hyperbolic groups*; [Farb 1998](https://doi.org/10.1007/s000390050075), *Relatively Hyperbolic Groups*


### Culler–Vogtmann Outer Space $\mathcal{CV}_n$ and the $(3n - 4)$ Dimension Bound

`PaperLib.GroupTheory.GeometricHyperbolic.OuterSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/OuterSpace.lean) · 50 public theorems · 26 definitions · 986 lines

This module formalizes Culler–Vogtmann Outer space $\mathcal{CV}_n$ for $\mathrm{Out}(F_n)$ together with hyperbolic translation lengths and the sharp $(3n - 4)$ cell-dimension bound under standard Lean axioms:

1. **Metric Serre Graphs and Basepoint-Independent Free Loop Translation Length**: `FreeGroup.SerreMetricStructure`, `FreeGroup.SerreGraphIso`, `FreeGroup.serreConjPathEquiv`, and `FreeGroup.SerreMetricStructure.loopTranslationLength` (positive on nontrivial loops, zero on `1`, invariant under inversion, conjugacy, and metric graph isomorphisms).
2. **Culler–Vogtmann Outer Space $\mathcal{CV}_n$**: unit-volume marked metric graphs `FreeGroup.MarkedMetricGraph n` of valence $\ge 3$, quotient space `FreeGroup.OuterSpace n`, canonical right `Out(F_n)` action `FreeGroup.OuterSpace.instMulActionMulOppositeOutAut`, $n$-petal rose simplex (`Nonempty (FreeGroup.OuterSpace n)` for $n \ge 2$), and `Out(F_n)`-equivariant hyperbolic translation length `FreeGroup.OuterSpace.translationLength`.
3. **Sharp $(3n - 4)$ Cell Bound**: `FreeGroup.card_le_of_eulerRank_of_three_le_outDegree`, `FreeGroup.MarkedMetricGraph.card_bounds`, and explicit connected $3$-regular rank-$n$ witnesses `FreeGroup.trivalentRankGraph` attaining `2 * n - 2` vertices and `3 * n - 3` geometric edges.

**Main declarations**

- `MulAut.OutAut.instMulActionConjClasses`, `FreeGroup.serrePath_ext_darts`, `FreeGroup.SerreMetricStructure`, `FreeGroup.serreHomMapPathGroup`, `FreeGroup.SerreGraphIso`, `FreeGroup.serreConjPathEquiv`, `FreeGroup.SerreMetricStructure.loopTranslationLength`.
- `FreeGroup.MarkedMetricGraph`, `FreeGroup.OuterSpace`, `FreeGroup.OuterSpace.instMulActionMulOppositeOutAut`, `FreeGroup.OuterSpace.translationLength`, `FreeGroup.OuterSpace.translationLength_smul`, `FreeGroup.MarkedMetricGraph.rose`, `FreeGroup.OuterSpace.nonempty`.
- `FreeGroup.card_le_of_eulerRank_of_three_le_outDegree`, `FreeGroup.trivalentRankGraph`, `FreeGroup.connected_trivalentRankGraph`, `FreeGroup.isRegularOfDegree_trivalentRankGraph`, `FreeGroup.card_trivalentRankGraph`, `FreeGroup.MarkedMetricGraph.card_bounds`.

**Literature-linked results**

- *theorem, exact match* — Nonemptiness of CV_n, positivity of translation lengths of nontrivial elements, and Euler-characteristic edge bound |E| ≤ 3n − 3 (dimension 3n − 4). (5 declarations; Culler & Vogtmann 1986)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Culler & Vogtmann 1986](https://doi.org/10.1007/bf01388734), *Moduli of graphs and automorphisms of free groups*


### Kazhdan's Property `(T)`, Fixed-Point Rigidity, and Classifying Spaces `E_ℱ G`

`PaperLib.GroupTheory.GeometricHyperbolic.PropertyTRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/PropertyTRigidity.lean) · 43 public theorems · 4 definitions · 988 lines

This module develops Kazhdan's Property $(\mathrm{T})$ for discrete groups, its rigidity web with amenability, Haagerup's a-$\mathrm{T}$-menability, Serre's Property $(\mathrm{FH})$, Cornulier's Properties $(\mathrm{FW})$ and $(\mathrm{PW})$, and bounded cohomology, together with subgroup families and Lück–Weiermann relative classifying extensions under standard Lean axioms:

- `Subgroup.IsKazhdanPair.of_univ`, `Subgroup.RelativePropertyT.of_univ`: GNS isometric-embedding transfer of Kazhdan pairs and relative Property $(\mathrm{T})$ across arbitrary Hilbert-space universes.
- `Group.HasPropertyT`: Kazhdan's Property $(\mathrm{T})$ for discrete groups `G : Type u` via `(⊤ : Subgroup G).RelativePropertyT.{u}`, with Kazhdan-pair and Kazhdan-constant equivalences, quotient and isomorphism functoriality across universes, and the finite-group base case.
- `Group.hasHaagerupProperty_of_hasFoelnerSets`, `Group.hasHaagerupProperty_of_amenable`: Bekka–Cherix–Valette theorem that discrete amenable groups have the Haagerup property, yielding `Finite G ↔ HasHaagerupProperty G ∧ HasPropertyT G` and `Finite G ↔ Amenable G ∧ HasPropertyT G`.
- `Group.HasPropertyT.addMonoidHom_real_eq_zero`, `Group.HasPropertyT.monoidHom_multiplicative_int_eq_one`, `Group.HasPropertyT.finite_abelianization`: vanishing of homomorphisms into `ℝ` and `ℤ` under Property $(\mathrm{T})$, non-Property-$(\mathrm{T})$ of `Multiplicative ℤ`, and finiteness of `Abelianization G` for finitely generated Property-$(\mathrm{T})$ groups.
- `Group.HasPropertyT.hasPropertyFH`, `Group.HasPropertyFH.hasPropertyFW`, `Group.HasPropertyT.hasPropertyFW`, `Group.HasPropertyT.hasPropertyFA`, `Group.finite_iff_hasPropertyT_and_hasPropertyPW`: Delorme–Guichardet theorem `(T) ⟹ (FH)` via Schoenberg's theorem and GNS representations, Cornulier–Watatani theorem `(FH) ⟹ (FW)` via indicator cocycles in `ℓ²(S; ℝ)`, Serre's `(T) ⟹ (FA)`, and `Finite G ↔ (T) ∧ (PW)`.
- `Group.amenable_boundedCohomology_subsingleton_and_hqm_additive`, `Group.HasPropertyT.hqm_eq_zero_of_quasimorphismDefect_eq_zero`: bounded-cohomology and homogeneous-quasimorphism rigidity for amenable and Property-$(\mathrm{T})$ groups.
- `Subgroup.amenableSubgroupFamily`, `Subgroup.allSubgroupFamily`, `Subgroup.IsRelativeClassifyingExtension`: the hierarchy `trivialSubgroupFamily ⊆ finiteSubgroupFamily ⊆ virtuallyCyclicSubgroupFamily ⊆ amenableSubgroupFamily ⊆ allSubgroupFamily`, intersection closure, Lück–Weiermann relative classifying extensions, and the equivariant map obstruction when `ℱ ⊂ 𝒢`.

**Main declarations**

- `Group.HasPropertyT`, `Group.hasPropertyT_iff_exists_isKazhdanPair`, `Group.hasPropertyT_iff_exists_kazhdanConstant_pos`, `Group.HasPropertyT.of_surjective`, `Group.hasPropertyT_congr`, `Group.hasPropertyT_of_finite`.
- `Group.hasHaagerupProperty_of_amenable`, `Group.finite_iff_hasHaagerupProperty_and_hasPropertyT`, `Group.finite_iff_amenable_and_hasPropertyT`.
- `Group.HasPropertyT.addMonoidHom_real_eq_zero`, `Group.HasPropertyT.monoidHom_multiplicative_int_eq_one`, `Group.not_hasPropertyT_multiplicative_int`, `Group.HasPropertyT.finite_abelianization`.
- `Group.HasPropertyT.hasPropertyFH`, `Group.HasPropertyFH.hasPropertyFW`, `Group.HasPropertyT.hasPropertyFW`, `Group.HasPropertyT.hasPropertyFA`, `Group.finite_iff_hasPropertyT_and_hasPropertyPW`.
- `Group.amenable_boundedCohomology_subsingleton_and_hqm_additive`, `Group.HasPropertyT.hqm_eq_zero_of_quasimorphismDefect_eq_zero`.
- `Subgroup.amenableSubgroupFamily`, `Subgroup.allSubgroupFamily`, `Subgroup.isSubgroupFamily_amenableSubgroupFamily`, `Subgroup.isSubgroupFamily_sInter`, `Subgroup.subgroupFamily_inclusion_chain`, `Subgroup.IsRelativeClassifyingExtension`, `Subgroup.isRelativeClassifyingExtension_real_punit_multiplicative_int`, `Subgroup.not_exists_equivariant_of_ssubset_classifyingGSpace`.

**Literature-linked results**

- *theorem, exact match* — Inclusion chain of standard subgroup families, contractibility of E_All G, and non-existence of equivariant maps to strictly smaller family classifying spaces. (3 declarations; Bekka, de la Harpe & Valette 2008; Lück 2006; de Cornulier 2006)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Kazhdan 1967](https://doi.org/10.1007/bf01075866), *Connection of the dual space of a group with the structure of its closed subgroups*; [Lück 2006](https://doi.org/10.1007/3-7643-7447-0_7), *Survey on Classifying Spaces for Families of Subgroups*; [de Cornulier 2006](https://doi.org/10.1016/j.ansens.2005.12.006), *Relative Kazhdan property*


### Cayley $2$-Complexes, Finite Presentability, and the Metric Švarc–Milnor Lemma

`PaperLib.GroupTheory.GeometricHyperbolic.QuasiIsometryGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/QuasiIsometryGrowth.lean) · 41 public theorems · 17 definitions · 1,443 lines

This module develops large-scale geometric group theory foundations under standard Lean axioms:

1. **Directed Cayley Serre Graphs & Combinatorial Cayley $2$-Complexes**: `Group.cayleySerreGraph`, its free left `SerreGraph.Aut` action without inversions (`Group.cayleySerreAut`, `Group.cayleySerreAut_smul_ne_rev`), reduced-word Serre paths (`Group.cayleySerreWordPath`), and closed combinatorial Cayley $2$-cell boundary loops (`PresentedGroup.CayleyTwoCell`, `PresentedGroup.cayleyTwoCellPath`, `PresentedGroup.cayleyTwoCellOrbitEquiv`).
2. **Quasi-Isometry Invariance of Finite Presentability**: `Group.IsFinitelyPresented.of_isQuasiIsometric_withWordDist` and `Group.isFinitelyPresented_iff_of_isQuasiIsometric_withWordDist`.
3. **Metric Švarc–Milnor Lemma on Roughly Geodesic and Geodesic Spaces**: `MulAction.IsMetricallyProperSMul`, `MulAction.IsCoboundedSMul`, `MulAction.IsGeometricSMul`, the Švarc–Milnor generating set `MulAction.svarcMilnorGenSet`, finite symmetric generation, orbit quasi-isometry, coarse bridges (growth, hyperbolicity, finite presentability), plus positive (`Multiplicative ℤ` on `ℝ`) and sharpness (`Multiplicative ℚ` on `ℝ`) witnesses via `MulAction.addCastRealAction`.

**Main declarations**

- `Group.cayleySerreGraph`, `Group.cayleySerreAut`, `Group.cayleySerreWordPath`, `PresentedGroup.CayleyTwoCell`, `PresentedGroup.cayleyTwoCellPath`, `PresentedGroup.cayleyTwoCellOrbitEquiv`.
- `Group.IsFinitelyPresented.of_isQuasiIsometric_withWordDist`, `Group.isFinitelyPresented_iff_of_isQuasiIsometric_withWordDist`.
- `MulAction.IsMetricallyProperSMul`, `MulAction.IsCoboundedSMul`, `MulAction.IsGeometricSMul`, `MulAction.svarcMilnorGenSet`, `MulAction.isSymmetricGeneratingSet_svarcMilnorGenSet`, `MulAction.IsGeometricSMul.fg`, `MulAction.isQuasiIsometry_orbit_svarcMilnorGenSet`, `MulAction.IsGeometricSMul.isQuasiIsometric_withWordDist`, `MulAction.IsGeometricSMul.isQuasiIsometric_withWordDist_of_isGeodesicSpace`, `MulAction.IsGeometricSMul.isGromovHyperbolic_withWordDist`, `MulAction.IsGeometricSMul.coarse_invariants_iff`, `MulAction.addCastRealAction`, `MulAction.isGeometricSMul_int_real`, `MulAction.not_isGeometricSMul_rat_real`.

**Literature-linked results**

- *theorem, exact match* — Metric Švarc–Milnor lemma: a group acting geometrically on a proper geodesic space is finitely generated and quasi-isometric to the space. (5 declarations; Milnor 1968; Bridson & Haefliger 1999; Löh 2017)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Milnor 1968](https://doi.org/10.4310/jdg/1214501132), *A note on curvature and fundamental group*


### Rips Complexes and Simplicial Acyclicity for Hyperbolic Groups

`PaperLib.GroupTheory.GeometricHyperbolic.RipsComplexAcyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/RipsComplexAcyclicity.lean) · 20 public theorems · 18 definitions · 1,123 lines

This module formalizes reduced finite oriented simplicial homology and cohomology, the Rips complex $P_t(G, S)$ and its ball/sphere/exterior subcomplexes, local finiteness, and Gromov's simplicial Rips acyclicity theorem at scale $t > 4\delta + 4$ under standard Lean axioms.

**Main declarations**

- `AbstractSimplicialComplex.finiteOrientedAugmentation`, `AbstractSimplicialComplex.finiteOrientedChainEquivOrdered`, `AbstractSimplicialComplex.ReducedFiniteOrientedHomology`, `AbstractSimplicialComplex.ReducedFiniteOrientedCohomology`, `AbstractSimplicialComplex.FiniteOrientedChain.pushforward`.
- `Group.ripsComplex`, `Group.isLocallyFinite_ripsComplex`, `Group.ripsOpenBallSubcomplex`, `Group.ripsClosedBallSubcomplex`, `Group.ripsSphereSubcomplex`, `Group.ripsExteriorComplex`, `Group.isLocallyFinite_ripsExteriorComplex`.
- `Group.exists_ripsComplex_boundary_of_reducedCycle`, `Group.subsingleton_reducedFiniteOrientedHomology_ripsComplex`, `Group.subsingleton_finiteOrientedHomology_ripsComplex`.

**Literature-linked results**

- *theorem, exact match* — Local finiteness and Gromov's contractibility/acyclicity theorem for the Rips complex P_t(G, S) of a δ-hyperbolic group at large scale. (4 declarations; Gromov 1987; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Rips' Explicit $C'(\lambda)$ Small-Cancellation Relator Construction

`PaperLib.GroupTheory.GeometricHyperbolic.RipsConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/RipsConstruction.lean) · 21 public theorems · 8 definitions · 1,368 lines

This module formalizes Eliyahu Rips' explicit small-cancellation relator construction (Rips 1982, *Bull. London Math. Soc.* 14(1), 45–47; Bridson–Haefliger III.$\Gamma$.5.18) under standard Lean axioms:

**Main declarations**

- `FreeGroup.ripsSingleRun`, `FreeGroup.ripsRunList`, `FreeGroup.ripsBlockCount`, `FreeGroup.ripsMaxPrefixLen`, `FreeGroup.ripsPrefixWord`, `FreeGroup.ripsRelatorStart`, `FreeGroup.ripsRelatorWordList`, `FreeGroup.ripsRelatorList`
- `FreeGroup.isCyclicallyReduced_mem_ripsRelatorList`, `FreeGroup.not_isProperPower_mem_ripsRelatorList`, `FreeGroup.isMetricSmallCancellation_ripsRelatorList`

**Literature-linked results**

- *theorem, exact match* — Proof that Rips' explicit relators are cyclically reduced, not proper powers, and satisfy the C'(λ) metric small-cancellation condition. (3 declarations; Rips 1982; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rips 1982](https://doi.org/10.1112/blms/14.1.45), *Subgroups of small cancellation groups*


### Homology at Infinity and Bestvina Boundary Duality

`PaperLib.GroupTheory.GeometricHyperbolic.RipsHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/RipsHomology.lean) · 16 public theorems · 7 definitions · 1,407 lines

This module formalizes reduced homology and cohomology at infinity on exterior Rips complexes $P_t(G_{> n})$, finite-shell concentration, locally finite Rips homology vanishing over finite fields via Tychonoff compactness and Cantor diagonalization, and Bestvina--Mess boundary Steenrod duality.

**Main definitions**

- `Group.ripsExteriorHomologyBonding`, `Group.ReducedHomologyAtInfinity`, `Group.ripsExteriorCohomologyRestriction`, `Group.ReducedCohomologyAtInfinity`.

**Main results**

- `Group.finite_reducedFiniteOrientedHomology_ripsExteriorComplex`, `Group.subsingleton_reducedHomologyAtInfinity_of_cohomology`, `Group.subsingleton_locallyFiniteHomology_ripsComplex_of_vanishingAtInfinity`, `Group.subsingleton_locallyFiniteHomology_ripsComplex_of_cohomologyAtInfinity`.
- `Group.uniformContinuous_smul_gromovBoundary_visualDist`, `Group.bestvina_steenrod_locallyFinite_iso`, `Group.nonempty_bestvinaLinearEquiv_of_finite`, `Group.isEmpty_bestvinaLinearEquiv_int_scale_one`.

**Literature-linked results**

- *theorem, exact match* — Finite-shell concentration, vanishing of locally finite Rips homology from cohomology at infinity, and Bestvina–Mess boundary Steenrod duality. (4 declarations; Bestvina & Mess 1991; Bestvina 1996; Gromov 1987)

**Sources**: [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Bestvina & Mess 1991](https://doi.org/10.1090/s0894-0347-1991-1096169-1), *The Boundary of Negatively Curved Groups*; [Bestvina 1996](https://doi.org/10.1307/mmj/1029005393), *Local homology properties of boundaries of groups*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Classification of Two-Ended Groups (Hopf--Stallings--Wall)

`PaperLib.GroupTheory.GeometricHyperbolic.TwoEndedGroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/TwoEndedGroups.lean) · 9 public theorems · 11 definitions · 1,190 lines

This module proves the classification of two-ended groups under standard Lean axioms: a group with `Group.groupEndCount Γ = 2` has a finite normal subgroup `Δ` whose quotient `Γ ⧸ Δ` is isomorphic either to `Multiplicative ℤ` or to the infinite dihedral group `DihedralGroup 0`, and is therefore virtually cyclic (`Group.IsVirtuallyCyclic Γ`).

**Main declarations**

- `Group.groupEndCount_dihedralGroup_zero`: the infinite dihedral group `DihedralGroup 0` has two ends (`groupEndCount (DihedralGroup 0) = 2`).
- `Group.exists_finite_normal_quotient_int_or_dihedral_of_groupEndCount_eq_two`: every group with `groupEndCount Γ = 2` admits a finite normal subgroup `Δ : Subgroup Γ` such that `Γ ⧸ Δ ≃* Multiplicative ℤ` or `Γ ⧸ Δ ≃* DihedralGroup 0`.
- `Group.isVirtuallyCyclic_of_groupEndCount_eq_two`: every group with `groupEndCount Γ = 2` is virtually cyclic.
- Concrete witnesses: `Group.exists_finite_normal_quotient_int`, `Group.exists_finite_normal_quotient_dihedralGroup_zero`, `Group.isVirtuallyCyclic_dihedralGroup_zero`, `Group.groupEndCount_zmod2_ne_two`, `Group.groupEndCount_intProd_ne_two`, and `Group.not_isVirtuallyCyclic_intProd`.

**Literature-linked results**

- *theorem, exact match* — Hopf–Stallings–Wall classification of two-ended groups as finite-by-(ℤ or D_∞) and virtual cyclicity. (3 declarations; Hopf 1943; Wall 1967; Stallings 1968; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Geoghegan 2008](https://doi.org/10.1007/978-0-387-74614-2), *Topological Methods in Group Theory*; [Meier 2008](https://doi.org/10.1017/cbo9781139167505), *Groups, Graphs and Trees*; [Hopf 1943](https://doi.org/10.1007/bf02568567), *Enden offener Räume und unendliche diskontinuierliche Gruppen*; [Wall 1967](https://doi.org/10.2307/1970688), *Poincaré Complexes: I*; [Stallings 1968](https://doi.org/10.2307/1970577), *On Torsion-Free Groups with Infinitely Many Ends*


### Gromov-Hyperbolic Groups, Boundary Invariance, and Word-Quasiconvex Subgroups

`PaperLib.GroupTheory.GeometricHyperbolic.WordHyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GeometricHyperbolic/WordHyperbolic.lean) · 40 public theorems · 5 definitions · 1,328 lines

This module develops foundational results on Gromov-hyperbolic groups, sequential Gromov boundaries, and word-quasiconvex subgroups under standard Lean axioms:

1. **Quasi-isometry and generator invariance of sequential Gromov boundaries**: every $(L, C)$-quasi-isometric embedding between roughly geodesic Gromov-hyperbolic pseudometric spaces satisfies a two-sided linear Gromov-product bound and induces a topological embedding on sequential Gromov boundaries (a closed topological embedding when the domain is proper and roughly radially geodesic); for any word-hyperbolic group $G$ and any two finite symmetric generating sets $S_1, S_2 \ni 1$, the boundaries $\partial_\infty(G, d_{S_1})$ and $\partial_\infty(G, d_{S_2})$ are compact and canonically $G$-equivariantly homeomorphic.
2. **Word-quasiconvex subgroups, Short's intersection theorem, and limit set embeddings**: word-quasiconvexity forces finite generation and quasi-isometric embedding into $(G, d_S)$, is independent of the finite symmetric generating set in word-hyperbolic groups, transfers word-hyperbolicity to $H \le G$, is preserved under binary subgroup intersections (Short's intersection theorem) and satisfied by all finite and finite-index subgroups, and induces a closed topological embedding $\partial_\infty H \hookrightarrow \partial_\infty G$ with image equal to the orbital limit set $\Lambda(H)$.

**Main declarations**

- `Group.IsFiniteSymmGenSet.properSpace_wordMetricSpace`, `Group.IsFiniteSymmGenSet.isRoughlyGeodesicFromWith_one`, `Group.IsFiniteSymmGenSet.compactSpace_gromovCompactification`, `Group.IsFiniteSymmGenSet.compactSpace_gromovBoundary`, `Group.IsFiniteSymmGenSet.gromovBoundaryHomeomorph`, `Group.IsFiniteSymmGenSet.gromovBoundaryHomeomorph_smul`, `Group.IsFiniteSymmGenSet.gromovBoundaryHomeomorph_mk`, `Group.IsFiniteSymmGenSet.gromovBoundaryHomeomorph_symm`, `Group.IsFiniteSymmGenSet.gromovBoundaryHomeomorph_self`, `Group.IsFiniteSymmGenSet.gromovBoundaryHomeomorph_trans`
- `Metric.IsQuasiIsometricEmbedding.exists_gromovProduct_linear_upper_bound_at`, `Metric.gromovBoundaryMap_injective`, `Metric.isEmbedding_gromovBoundaryMap`, `Metric.isClosedEmbedding_gromovBoundaryMap`
- `Subgroup.IsWordQuasiconvexWith`, `Subgroup.IsWordQuasiconvex`, `Subgroup.quasiconvexGenBall`, `Subgroup.IsWordQuasiconvexWith.isFiniteSymmGenSet_quasiconvexGenBall`, `Subgroup.IsWordQuasiconvexWith.isQuasiIsometricEmbedding_quasiconvexGenBall`, `Subgroup.IsWordQuasiconvex.iff_of_isFiniteSymmGenSet`, `Subgroup.IsWordQuasiconvex.fg_and_exists_isQuasiIsometricEmbedding`, `Subgroup.IsWordQuasiconvex.isWordHyperbolicGroup`, `Subgroup.IsWordQuasiconvexWith.inf`, `Subgroup.IsWordQuasiconvex.inf`, `Subgroup.gromovBoundaryEmbeddingOfQIE`, `Subgroup.gromovBoundaryEmbeddingOfQIE_mk`, `Subgroup.isEmbedding_gromovBoundaryEmbeddingOfQIE`, `Subgroup.gromovBoundaryEmbeddingOfQIE_injective`, `Subgroup.isClosedEmbedding_and_range_gromovBoundaryEmbeddingOfQIE`

**Literature-linked results**

- *theorem, exact match* — Quasiconvex subgroups of hyperbolic groups are finitely generated, undistorted, hyperbolic, closed under finite intersections, and embed closedly into ∂_∞ G. (5 declarations; Gromov 1987; Bridson & Haefliger 1999)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ghys & de la Harpe 1990](https://doi.org/10.1007/978-1-4684-9167-8), *Sur les Groupes Hyperboliques d'après Mikhael Gromov*; [Löh 2017](https://doi.org/10.1007/978-3-319-72254-2), *Geometric Group Theory*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


