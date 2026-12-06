# Formal Topology

Area `PaperLib.Order.FormalTopology` of DeepMind's PaperLib: 5 modules, 508 public theorems, 154 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasicCover` | 164 | Basic Covers, Binary-Relation Calculus, and Suplattice Duality |
| `ConvergentCover` | 93 | Convergent Covers, Frames, and Locales |
| `InductiveCover` | 64 | Inductively Generated Basic Covers, Coinductive Positivity, and Quotient Presentations |
| `Neighborhood` | 79 | Neighborhood Presentations and Join-Axiomatized Suplattices |
| `PositiveTopology` | 108 | Positivity, Overtness, Formal Points, and Positive Topologies |

### Basic Covers, Binary-Relation Calculus, and Suplattice Duality

`PaperLib.Order.FormalTopology.BasicCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FormalTopology/BasicCover.lean) · 164 public theorems · 47 definitions · 1,101 lines

Develops basic covers (predicative presentations of suplattices), their quotient complete lattices, the binary-relation calculus with its unconditional universal right adjoint `relUniversalPreimage`, the categories `BCov` and `SupLat`, and the categorical duality `BCov ≌ SupLatᵒᵖ`.

**Main declarations**

- **Part 1**: `IsBasicCover`, `BasicCover`, `BasicCover.of`, `memCover`, `BasicCover.discrete`, `IsSuplatticeBase`, `baseCover`, `BasicCover.ofBase`.
- **Part 2**: `SubsetCovers`, `SubsetEquiv`, `BasicCover.subsetSetoid`, `CoverQuotient`, `CoverQuotient.mk`, `CoverQuotient.le`, `CoverQuotient.instPartialOrder`, `CoverQuotient.instCompleteLattice`, `CoverQuotient.mkSingleton`, `CoverQuotient.canonicalBase`, `CoverQuotient.isSuplatticeBase_canonicalBase`, `baseCoverQuotientOrderIso`, `completeLatticeCoverQuotientOrderIso`.
- **Part 3**: `relPreimage`, `relImage`, `relUniversalPreimage`, `relInv`, `relId`, `relComp`, `funRel`, `funRel_comp`, `IsTotalRel`, `IsSingleValuedRel`, `galoisConnection_relImage_relUniversalPreimage`, `galoisConnection_relImage_relPreimage_iff`, `relUniversalPreimage_eq_relPreimage_iff`.
- **Part 4**: `RespectsCovers`, `CoverRelEquiv`, `BCov`, `BCov.Hom`, `BCov.mkHom`, `SupLat`, `SupLat.Hom`, `BCov.toSupHom`, `BCov.ofSupHom`, `BCov.homEquivSupHom`, `BCov.toSupLatOp`, `SupLat.opToBCov`, `BCov.equivSupLatOp`, `BCov.canonicalBaseIso`, `BCov.baseIsoOfIsSuplatticeBase`.
- **Part 5**: Nontrivial positive and negative witnesses on `Fin 2` and `Set (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Categorical duality BCov ≌ SupLatᵒᵖ between basic covers and complete join-semilattices. (3 declarations; Battilotti & Sambin 2005)

**Sources**: [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Battilotti & Sambin 2005](https://doi.org/10.1016/j.apal.2005.05.017), *Pretopologies and a uniform presentation of sup-lattices, quantales and frames*; [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*


### Convergent Covers, Frames, and Locales

`PaperLib.Order.FormalTopology.ConvergentCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FormalTopology/ConvergentCover.lean) · 93 public theorems · 36 definitions · 944 lines

Convergent basic covers (predicative presentations of frames / locales), concrete neighborhood presentations, the frame distributive law on `CoverQuotient`, the category `CCov`, the duality `CCov ≌ Frmᵒᵖ`, the equivalence `CCov ≌ Locale`, and the category `FuncCCov` of functional maps.

**Main declarations**

- **Part 1**: `IsJoinSuplatticeOp.isBasicCover_joinElemCovers`, `IsJoinSuplatticeOp.toBasicCover`.
- **Part 2**: `coverDown`, `IsConvergentCover`, `ConvergentCover`, `ConvergentCover.of`, `ConvergentCover.discrete`, `nbhdCover`, `isBasicCover_nbhdCover`, `IsNeighborhoodPresentation.isConvergentCover_nbhdCover`, `IsNeighborhoodPresentation.toConvergentCover`, `IsNeighborhoodPresentation.coverQuotientOrderIsoOpens`, `iciIntCCov`.
- **Part 3**: `CoverQuotient.mk_coverDown_le_left`, `CoverQuotient.mk_coverDown_le_right`, `CoverQuotient.le_mk_coverDown`, `CoverQuotient.mk_coverDown_eq_inf`, `instFrameCoverQuotient`, `BasicCover.isConvergentCover_iff_isFrame`, `BasicCover.isConvergentCover_iff_exists_frame`, `isConvergentCover_baseCover`, `ConvergentCover.ofBase`, `frameBaseQuotientOrderIso`, `frameCoverQuotientOrderIso`.
- **Part 4**: `IsConvergentRel`, `isConvergentRel_iff_toSupHom_map_top_inf`, `CCov`, `CCov.Hom`, `CCov.mkHom`, `CCov.forgetToBCov`, `CCov.toFrameHom`, `CCov.ofFrameHom`, `CCov.homEquivFrameHom`, `CCov.exists_hom_of_bcovHom_iff`, `CCov.toFrmOp`, `Frm.opToCCov`, `CCov.equivFrmOp`, `CCov.equivLocale`.
- **Part 5**: `IsConvergentCoverMap`, `ConvergentCoverMap`, `FuncCCov`, `FuncCCov.toCCov`.
- **Part 6**: Nontrivial positive and negative witnesses on `ℤ`, `Fin 2`, and `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Frame distributivity characterization of convergent covers and categorical duality CCov ≌ Frmᵒᵖ ≌ Locale. (3 declarations; Battilotti & Sambin 2005)

**Sources**: [Sambin 1987](https://doi.org/10.1007/978-1-4613-0897-3_12), *Intuitionistic Formal Spaces — A First Communication*; [Battilotti & Sambin 2005](https://doi.org/10.1016/j.apal.2005.05.017), *Pretopologies and a uniform presentation of sup-lattices, quantales and frames*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Inductively Generated Basic Covers, Coinductive Positivity, and Quotient Presentations

`PaperLib.Order.FormalTopology.InductiveCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FormalTopology/InductiveCover.lean) · 64 public theorems · 18 definitions · 716 lines

Develops Martin-L\"of--Sambin axiom-sets (`FormalTopology.AxiomSet`), inductively generated basic covers (`FormalTopology.IndCov`), coinductively generated positivity relations (`FormalTopology.CoindPos`), complete lattices of formal opens (`FormalTopology.IndOpen`) and formal closed subsets (`FormalTopology.CoindClosed`), and suplattice / order isomorphisms for quotient-base and setoid-support presentations (`FormalTopology.AxiomSet.quotientLift`, `FormalTopology.AxiomSet.setoidLift`).

**Main declarations**

- **Part 1**: `AxiomSet`, `AxiomSet.discrete`, `IndCov`, `indCov_def`, `isBasicCover_indCov`, `AxiomSet.toBasicCover`, `indCovOp`, `indCovOp_eq_self_iff`, `IndOpen`, `IndOpen.instCompleteLattice`.
- **Part 2**: `IsAxSplitting`, `CoindPos`, `coindPos_iff`, `CoindPos.mem`, `CoindPos.step`, `CoindPos.coind`, `isPositivityRel_coindPos`, `isCompatiblePositivity_indCov_coindPos`, `coindPos_iff_maxPositivityRel`, `AxiomSet.toBasicTopology`, `coindPosOp`, `coindPosOp_eq_self_iff`, `CoindClosed`, `CoindClosed.instCompleteLattice`.
- **Part 3**: `quotientRestrict`, `quotientExtend`, `AxiomSet.quotientLift`, `indCov_quotientLift_quotientRestrict_iff`, `indOpenQuotientOrderIso`, `coindPos_quotientLift_quotientRestrict_iff`, `coindClosedQuotientOrderIso`, `AxiomSet.setoidLift`.
- **Part 4**: Nontrivial witnesses on `Fin 2` and `ℤ`, including an asymmetry sharpness witness showing symmetry of the quotient relation is necessary for the fixpoint isomorphism.

**Literature-linked results**

- *theorem, exact match* — Soundness of inductively generated covers and coinductive characterization of the maximal compatible positivity relation. (4 declarations; Coquand, Sambin, Smith & Valentini 2003)

**Sources**: [Coquand, Sambin, Smith & Valentini 2003](https://doi.org/10.1016/s0168-0072(03)00052-6), *Inductively generated formal topologies*; [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*


### Neighborhood Presentations and Join-Axiomatized Suplattices

`PaperLib.Order.FormalTopology.Neighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FormalTopology/Neighborhood.lean) · 79 public theorems · 15 definitions · 703 lines

This module develops two foundational constructions of formal topology in the predicative framework of Sambin and Battilotti--Sambin:

1. **Concrete neighborhood presentations**: a family `N : S → Set X` (or equivalently a forcing relation `R : X → S → Prop` via `FormalTopology.nbhdEquivRel`) satisfies covering `(B₁)` and intersection refinement `(B₂)` (`IsNeighborhoodPresentation N`) if and only if `Set.range N` is a topological basis for `neighborhoodTopology N`.
2. **Join-axiomatized suplattices**: an infinitary join `join : Set L → L` satisfying the singleton law `join {x} = x` and arbitrary associativity `join (join '' ℱ) = join (⋃₀ ℱ)` (`IsJoinSuplatticeOp join`) uniquely determines a `CompleteLattice L`, yielding `completeLatticeEquivJoinSuplatticeOp`.

**Main declarations**

- `ForcesSet`, `extOfRel`, `extSetOfRel`, `relOfNbhd`, `nbhdEquivRel`, `nbhdDown`: forcing, extensions, equivalence `(S → Set X) ≃ (X → S → Prop)`, and downward refinement $a \downarrow b$.
- `IsNeighborhoodPresentation`, `isNeighborhoodPresentation_iff_sUnion`, `isNeighborhoodPresentation_iff_nbhdDown`, `isNeighborhoodPresentation_extOfRel_iff`: neighborhood presentation predicate and its union/relational reformulations.
- `neighborhoodTopology`, `IsNeighborhoodPresentation.isTopologicalBasis_range`, `isNeighborhoodPresentation_iff_isTopologicalBasis_range`, `isOpen_nbhd`, `isOpen_extSetOfRel`, `isOpen_iff_exists_extSetOfRel`: generated topology, basis equivalence, and open sets.
- `IsJoinSuplatticeOp`, `isJoinSuplatticeOp_iff_indexed`, `JoinLe`, `JoinSubsetLe`, `JoinElemCovers`: Battilotti--Sambin join axioms and induced orders and cover relation.
- `IsJoinSuplatticeOp.toPartialOrder`, `IsJoinSuplatticeOp.isLUB_join`, `IsJoinSuplatticeOp.toCompleteLattice`, `isJoinSuplatticeOp_sSup`, `completeLatticeEquivJoinSuplatticeOp`: equivalence with `CompleteLattice L`.
- Nontrivial witnesses: `isNeighborhoodPresentation_ici_int`, `not_isNeighborhoodPresentation_missing_point`, `covering_two_intervals_fin_three`, `not_isNeighborhoodPresentation_two_intervals_fin_three`, `isJoinSuplatticeOp_sSup_fin_two`, `isJoinSuplatticeOp_sSup_set_int`, `sUnion_const_fin_two`, `not_isJoinSuplatticeOp_const_fin_two`, `exists_singleton_not_isJoinSuplatticeOp_fin_three`.

**Literature-linked results**

- *theorem, close match* — Equivalence between neighborhood presentations and topological bases, and join-axiomatized suplattices. (3 declarations; Battilotti & Sambin 2005)

**Sources**: [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Battilotti & Sambin 2005](https://doi.org/10.1016/j.apal.2005.05.017), *Pretopologies and a uniform presentation of sup-lattices, quantales and frames*; Vickers 1989, *Topology via Logic*


### Positivity, Overtness, Formal Points, and Positive Topologies

`PaperLib.Order.FormalTopology.PositiveTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FormalTopology/PositiveTopology.lean) · 108 public theorems · 38 definitions · 944 lines

Positivity predicates, overt covers, the terminal convergent cover `(PUnit, ∈)`, the overt Galois adjunction and Frobenius reciprocity, formal points (with canonical bijections to morphisms from the terminal cover and `FrameHom`s into `Prop`), splitting subsets, positivity relations, basic and positive topologies, maximal compatible positivity, and concrete neighborhood positive topologies.

**Main declarations**

- **Part 1**: `SetOverlaps`, `IsPositiveFrameElem`, `isPositiveFrameElem_iff_ne_bot`, `IsCoverPositiveElem`, `isCoverPositiveElem_iff_not_cov_empty`, `coverPosSet`, `IsCoverPositiveSet`, `IsOvertCover`, `IsBasicCover.isOvertCover`, `CoverQuotient.mk_eq_sSup_mkSingleton_image`, `CoverQuotient.isPositiveFrameElem_mkSingleton_iff`, `CoverQuotient.isOvertCover_iff_mk_eq_mk_inter_coverPosSet`, `CoverQuotient.isPositiveFrameElem_mk_iff_of_overt`, `CoverQuotient.isPositiveFrameElem_mk_iff`.
- **Part 2**: `CCov.terminal`, `CCov.terminalPt`, `CCov.terminalRel`, `CCov.toTerminal`, `CCov.eq_toTerminal`, `CCov.terminalIsTerminal`, `CCov.propEquivCoverQuotientTerminal`, `CCov.propToTerminalFrameHom`, `CCov.terminalToPropFrameHom`, `CCov.propToQuotientFrameHom`, `CoverQuotient.quotientPosPred`, `gc_quotientPosPred_propToQuotientFrameHom`, `leftAdjoint_propToQuotientFrameHom_iff`, `isOvertCover_iff_exists_leftAdjoint_propToQuotientFrameHom`, `quotientPosPred_inf_propToQuotientFrameHom`, `IsFormalPoint`, `FormalPoint`, `FormalPoint.equivHomFromTerminal`, `FormalPoint.equivFrameHomProp`.
- **Part 3**: `IsSplittingSubset`, `isSplittingSubset_sUnion`, `isSplittingSubset_iUnion`, `IsPositivityRel`, `posRest`, `isPositivityRel_iff_interior_op`, `IsCompatiblePositivity`, `isCompatiblePositivity_iff_isSplittingSubset_posRest`, `BasicTopology`, `PositiveTopology`, `PositiveTopology.toBasicTopology`, `maxPositivityRel`, `le_maxPositivityRel`, `maxPositivityRel_univ_iff_of_overt`, `maxPositivityRel_univ_iff`, `BasicCover.toMaxBasicTopology`, `ConvergentCover.toMaxPositiveTopology`, `nbhdFilterSet`, `nbhdPosRel`, `IsNeighborhoodPresentation.formalPointOfPoint`, `IsNeighborhoodPresentation.toPositiveTopology`.
- **Part 4**: Nontrivial positive and negative witnesses on `ℤ`, `Bool`, and `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Overtness as existence of left adjoint to the unique frame map from Ω, Frobenius reciprocity, and maximal compatible positivity. (3 declarations; Sambin 2003)

**Sources**: [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; Johnstone 1982, *Stone Spaces*


