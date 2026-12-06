# Frame Presentation

Area `PaperLib.Order.FramePresentation` of DeepMind's PaperLib: 5 modules, 378 public theorems, 140 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 103 | Universal Frame Presentations, Suplattice Presentations, and Suplattice Coverage |
| `DcpoCoverage` | 87 | Dcpo Presentations and the Vickers–Townsend Dcpo Coverage Theorem |
| `Preframe` | 105 | Preframes, Scott-Continuous Morphisms, and Preframe Homomorphisms |
| `PreframeCoverage` | 73 | Preframe Presentations and Johnstone's Preframe Coverage Theorem |
| `QuasiPolish` | 10 | Quasi-Polish Spaces and Countably Presented Frames |

### Universal Frame Presentations, Suplattice Presentations, and Suplattice Coverage

`PaperLib.Order.FramePresentation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FramePresentation/Basic.lean) · 103 public theorems · 49 definitions · 1,326 lines

Develops universal presentations of frames and suplattices (complete join-semilattices) by generators and relations in the same universe `Type u` as the generator type `G : Type u`, structured relation sets encoding poset, meet-semilattice, join-semilattice, and bounded-lattice data, countably presented frames, and the **Abramsky–Vickers Suplattice Coverage Theorem** identifying the frame presented by a meet-semilattice with top modulo meet-stable suplattice relations with the presented suplattice of `R`-closed lower sets.

**Main declarations**

- `Order.FrameExpr`, `Order.FrameExpr.eval`, `FrameHom.comp_eval`: formal frame expressions over `G : Type u`, evaluation in any complete lattice, and naturality along frame homomorphisms.
- `Order.FrameRel`, `Order.FrameRel.Holds`, `Order.FrameRel.AllHold`: formal inequality and equality relations between frame expressions and their satisfaction predicates.
- `Order.FreeInfWord`, `Order.freeFrameGen`, `Order.freeFrameLift`, `Order.quotientSublocale`: small-carrier free frame `LowerSet (FreeInfWord G)` and universal sublocale quotient of a frame.
- `Order.PresentedFrame`, `Order.PresentedFrame.instFrame`, `Order.PresentedFrame.gen`, `Order.PresentedFrame.allHold_gen`, `Order.PresentedFrame.lift`, `Order.PresentedFrame.hom_ext`, `Order.PresentedFrame.liftEquiv`, `Order.PresentedFrame.orderIsoOfAllHoldIff`: universal presented frame in `Type u` and presentation equivalence criterion.
- `Order.posetFrameRels`, `Order.infTopFrameRels`, `Order.supBotFrameRels`, `Order.bddLatticeFrameRels`, `Order.IsCountablyPresentedFrame`: canonical relation sets preserving order/semilattice/lattice operations and the countably presented frame predicate.
- `Order.SupRel`, `Order.SupRel.Holds`, `Order.SupRel.AllHold`, `Order.SupRel.toFrameRel`, `Order.SupRel.toFrameRels`: formal suplattice relations and translation into frame relations.
- `Order.PresentedSuplattice`, `Order.PresentedSuplattice.gen`, `Order.PresentedSuplattice.lift`, `Order.PresentedSuplattice.liftEquiv`, `Order.PresentedSuplattice.eq_iSup_gen`: universal suplattice presented by `R : Set (SupRel G)` realized on `R`-closed lower sets of `G`.
- `Order.IsSupTypeRel`, `Order.IsSupCongruenceStable`, `Order.PresentedSuplattice.toNucleus`, `Order.PresentedSuplattice.frameOfStable`, `Order.supCoverageOrderIsoOfStable`, `Order.supCoverageOrderIso`: meet-stability conditions, nuclearity of suplattice closure, and the Abramsky–Vickers Suplattice Coverage Theorem.
- `Order.nonMeetStableSupRels`, `Order.not_isSupTypeRel_nonMeetStableSupRels`, `Order.isEmpty_presentedFrame_orderIso_presentedSuplattice_nonMeetStableSupRels`: `[Nontrivial]` hypothesis-sharpness counterexample on `Bool × Bool`.

**Literature-linked results**

- *theorem, exact match* — Abramsky–Vickers suplattice coverage theorem identifying a meet-semilattice frame presentation with a presented suplattice. (3 declarations; Abramsky & Vickers 1993)

**Sources**: [Abramsky & Vickers 1993](https://doi.org/10.1017/s0960129500000189), *Quantales, observational logic and process semantics*; Vickers 1989, *Topology via Logic*


### Dcpo Presentations and the Vickers–Townsend Dcpo Coverage Theorem

`PaperLib.Order.FramePresentation.DcpoCoverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FramePresentation/DcpoCoverage.lean) · 87 public theorems · 33 definitions · 1,489 lines

Develops formal directed-complete poset (dcpo) relations (`Order.DcpoRel`), universal dcpo presentations (`Order.PresentedDcpo`) in the same universe `Type u` as the generator preorder `G : Type u` via the smallest sub-dcpo of a presented frame and the principal Scott-open filter embedding (`Order.ScottOpenUpperSet`), the **Vickers–Townsend Dcpo Coverage Theorem** identifying the frame presented by a bounded distributive lattice modulo meet- and join-stable dcpo relations with the presented dcpo, and a `[Nontrivial]` hypothesis-sharpness counterexample on `Bool × Bool`.

**Main declarations**

- `Order.DcpoRel`, `Order.DcpoRel.Holds`, `Order.DcpoRel.AllHold`, `Order.DcpoRel.IsDirected`, `Order.DcpoRel.toFrameRel`, `Order.DcpoRel.toFrameRels`, `Order.DcpoRel.countable_toFrameRels`: formal dcpo relations `(A, B)` representing `⨆↑_{a ∈ A} f a ≤ ⨆↑_{b ∈ B} f b` and their frame-relation translation.
- `Order.IsDcpoTypeRel`, `Order.IsDcpoCongruenceStable`: syntactic and congruence-level stability of a directed dcpo relation set under `(· ⊓ c)` and `(· ⊔ c)`.
- `Order.IsSubDcpo`, `Order.dcpoClosure`, `Order.ScottOpenUpperSet`, `Order.principalScottFilter`: sub-dcpo closure and principal Scott-open filters.
- `Order.PresentedDcpo`, `Order.PresentedDcpo.gen`, `Order.PresentedDcpo.allHold_gen`, `Order.PresentedDcpo.lift`, `Order.PresentedDcpo.hom_ext`, `Order.PresentedDcpo.liftEquiv`: universal dcpo presented by a preorder `G : Type u` and `R : Set (DcpoRel G)`.
- `Order.dcpoCoverageOrderIsoOfStable`, `Order.dcpoCoverageOrderIso`, `Order.dcpoCoverageOrderIso_gen`, `Order.dcpoCoverageOrderIso_symm_gen`: the Vickers–Townsend Dcpo Coverage Theorem.
- `Order.nonStableDcpoRels`, `Order.not_isDcpoTypeRel_nonStableDcpoRels`, `Order.isEmpty_presentedFrame_orderIso_presentedDcpo_nonStableDcpoRels`: `[Nontrivial]` hypothesis-sharpness counterexample on `Bool × Bool`.

**Literature-linked results**

- *theorem, exact match* — Vickers–Townsend dcpo coverage theorem identifying the frame presented by a distributive lattice with meet- and join-stable dcpo relations with the presented dcpo. (3 declarations; Vickers & Townsend 2004)

**Sources**: [Vickers & Townsend 2004](https://doi.org/10.1016/j.tcs.2004.01.034), *A universal characterization of the double powerlocale*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Preframes, Scott-Continuous Morphisms, and Preframe Homomorphisms

`PaperLib.Order.FramePresentation.Preframe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FramePresentation/Preframe.lean) · 105 public theorems · 18 definitions · 875 lines

This module develops API for bundled Scott-continuous morphisms (`Order.ScottContinuousHom`), preframes (`Order.IsPreframe`), bundled preframe homomorphisms (`Order.PreframeHom`), fixed-point sub-preframes and retractions along idempotent preframe endomorphisms, and the domain-authentic `[Nontrivial]` negative witness `Order.NonPreframeDcpo` separating directed-complete meet-semilattices with top from preframes.

**Main declarations**

- `Order.ScottContinuousHom.instOrderHomClass`, `Order.ScottContinuousHom.mk'`, `Order.ScottContinuousHom.const`, `Order.ScottContinuousHom.instPartialOrder`, `Order.ScottContinuousHom.instOrderTop`, `Order.ScottContinuousHom.map_directedSup`, `sSupHom.toScottContinuousHom`, `FrameHom.toScottContinuousHom`, `OrderIso.toScottContinuousHom`: algebraic and order-theoretic API for `Order.ScottContinuousHom`.
- `Order.IsPreframe`: `Prop`-valued mixin on a directed-complete meet-semilattice with top `P` asserting joint Scott-continuity of binary meet (`Order.isPreframe_iff`, `Order.inf_directedSup_eq`, `Order.directedSup_inf_eq`, `Order.instIsPreframeOfFrame`, `Order.instIsPreframePUnit`, `Order.instIsPreframeProd`, `Order.IsPreframe.of_orderIso`).
- `Order.PreframeHom`: bundled Scott-continuous `InfTopHom` morphisms (`FunLike`, `InfTopHomClass`, `OrderHomClass`, `@[ext]`, `Order.PreframeHom.mk'`, `Order.PreframeHom.toScottContinuousHom`, `Order.PreframeHom.id`, `Order.PreframeHom.comp`, `PartialOrder`, `OrderTop`, `SemilatticeInf`, `Order.PreframeHom.map_directedSup`, `Order.PreframeHom.map_finset_inf`, `FrameHom.toPreframeHom`, `OrderIso.toPreframeHom`).
- `Order.PreframeHom.instSemilatticeInfFixedPoints`, `Order.PreframeHom.instOrderTopFixedPoints`, `Order.PreframeHom.instIsDirectedCompleteFixedPoints`, `Order.PreframeHom.instIsPreframeFixedPoints`, `Order.PreframeHom.fixedPointsSubtype`, `Order.PreframeHom.fixedPointsRetract`: fixed-point sub-preframe on `Function.fixedPoints p` and retraction for idempotent `p : Order.PreframeHom P P`.
- `Order.NonPreframeDcpo`, `Order.NonPreframeDcpo.not_isPreframe`: `[Nontrivial]` directed-complete meet-semilattice with top (`bot`, `side`, `chain n`, `top`) failing `Order.IsPreframe`.

**Literature-linked results**

- *theorem, close match* — Single-variable distributivity characterization of preframes, idempotent retracts, and separation from arbitrary meet-semilattice dcpos. (5 declarations; Johnstone & Vickers 1991)

**Sources**: [Johnstone & Vickers 1991](https://doi.org/10.1007/bfb0084221), *Preframe presentations present*; [Erné 2006](https://doi.org/10.1007/s10485-006-9029-4), *Choiceless, Pointless, but not Useless: Dualities for Preframes*; [Townsend 2005](https://doi.org/10.1016/j.apal.2005.05.027), *On the parallel between the suplattice and preframe approaches to locale theory*


### Preframe Presentations and Johnstone's Preframe Coverage Theorem

`PaperLib.Order.FramePresentation.PreframeCoverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FramePresentation/PreframeCoverage.lean) · 73 public theorems · 36 definitions · 1,486 lines

Develops formal preframe relations (`Order.PreframeRel`) over a generator type `G : Type u`, satisfaction in meet-semilattices with top (`Order.PreframeRel.Holds`, `Order.PreframeRel.AllHold`), translation into formal frame relations (`Order.PreframeRel.toFrameRel`, `Order.PreframeRel.toFrameRels`), universal presented preframes in `Type u` constructed as generated sub-preframes (`Order.PresentedPreframe`) via Johnstone's embedding of any preframe into its frame of Scott-closed lower sets, **Johnstone's Preframe Coverage Theorem** (`Order.prefrmCoverageOrderIso`, `Order.prefrmCoverageOrderIsoOfStable`) identifying the frame presented by a join-semilattice with bottom modulo join-stable preframe relations with the presented preframe, and a hypothesis-sharpness counterexample on `Bool × Bool`.

**Main declarations**

- `Order.PreframeRel`, `Order.PreframeRel.Holds`, `Order.PreframeRel.AllHold`, `Order.PreframeRel.toFrameRel`, `Order.PreframeRel.toFrameRels`, `Order.PreframeRel.countable_toFrameRels`: formal preframe relations and translation to frame relations.
- `Order.PreframeRel.IsSmythDirected`, `Order.PreframeRel.IsDirected`, `Order.IsPreframeTypeRel`, `Order.IsPreframeCongruenceStable`: Smyth directedness and join-stability over a join-semilattice `G`.
- `Order.ScottClosedLowerSet`, `Order.ScottClosedLowerSet.instFrame`, `Order.ScottClosedLowerSet.principalHom`: frame of Scott-closed lower sets and principal-ideal embedding.
- `Order.PresentedPreframe`, `Order.PresentedPreframe.gen`, `Order.PresentedPreframe.allHold_gen`, `Order.PresentedPreframe.lift`, `Order.PresentedPreframe.hom_ext`, `Order.PresentedPreframe.liftEquiv`: universal presented preframe in `Type u`.
- `Order.PresentedPreframe.frameOfStable`, `Order.prefrmCoverageOrderIsoOfStable`, `Order.prefrmCoverageOrderIso`: frame structure under join-stability and Johnstone's Preframe Coverage Theorem.
- `Order.nonJoinStablePreframeRels`, `Order.not_isPreframeTypeRel_nonJoinStablePreframeRels`, `Order.not_isPreframeCongruenceStable_nonJoinStablePreframeRels`, `Order.isEmpty_presentedFrame_orderIso_presentedPreframe_nonJoinStablePreframeRels`: hypothesis-sharpness counterexample on `Bool × Bool`.

**Literature-linked results**

- *theorem, exact match* — Johnstone's preframe coverage theorem identifying the frame presented by a join-semilattice with bottom modulo join-stable preframe relations with the presented preframe. (3 declarations; Johnstone & Vickers 1991)

**Sources**: [Johnstone & Vickers 1991](https://doi.org/10.1007/bfb0084221), *Preframe presentations present*; [Townsend 2005](https://doi.org/10.1016/j.apal.2005.05.027), *On the parallel between the suplattice and preframe approaches to locale theory*


### Quasi-Polish Spaces and Countably Presented Frames

`PaperLib.Order.FramePresentation.QuasiPolish` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FramePresentation/QuasiPolish.lean) · 10 public theorems · 4 definitions · 538 lines

Develops the order-theoretic and point-free duality characterization of quasi-Polish topological spaces:

- Every quasi-Polish space is quasi-sober (`TopologicalSpace.IsQuasiPolishSpace.quasiSober`), hence sober together with `TopologicalSpace.IsQuasiPolishSpace.t0Space`.
- The frame of open subsets `TopologicalSpace.Opens X` of any quasi-Polish space `X` is countably presented (`TopologicalSpace.IsQuasiPolishSpace.isCountablyPresentedFrame_opens`).
- Conversely, for any countable generator type `G` and countable relation set `R`, the localic spectrum `Locale.PT (Order.PresentedFrame R)` embeds as a $\boldsymbol{\Pi}^0_2$ subspace of `G → Prop` (and hence of the Sierpiński cube `ℕ → Prop`), so every sober (`T₀` and quasi-sober) topological space with countably presented frame of opens is quasi-Polish (`TopologicalSpace.IsQuasiPolishSpace.of_t0Space_quasiSober_isCountablyPresentedFrame`).
- Combining both directions yields the equivalence `TopologicalSpace.isQuasiPolishSpace_iff_t0Space_quasiSober_isCountablyPresentedFrame`, illustrated on Sierpiński space `Prop`, discrete `ℕ`, and `ℚ` (which is `T₀`, quasi-sober, and second-countable, yet neither quasi-Polish nor countably presented in its frame of opens).

**Main declarations**

- `Locale.PT.homeomorphOfOrderIso`: functorial homeomorphism `Locale.PT L ≃ₜ Locale.PT M` induced by an order isomorphism `L ≃o M` between complete lattices.
- `TopologicalSpace.IsQuasiPolishSpace.quasiSober`: sobriety (`QuasiSober X`) of every quasi-Polish space `X`.
- `TopologicalSpace.IsQuasiPolishSpace.isCountablyPresentedFrame_opens`: countable frame presentation of `TopologicalSpace.Opens X` for every quasi-Polish space `X`.
- `TopologicalSpace.isQuasiPolishSpace_fun_prop_of_countable`: every countable power `G → Prop` of Sierpiński space is quasi-Polish.
- `TopologicalSpace.isQuasiPolishSpace_pt_presentedFrame`: the localic spectrum `Locale.PT (Order.PresentedFrame R)` of a countably presented frame is quasi-Polish.
- `TopologicalSpace.IsQuasiPolishSpace.of_t0Space_quasiSober_isCountablyPresentedFrame`: sufficiency of `T₀`, quasi-sobriety, and countable presentability of `Opens X` for `IsQuasiPolishSpace X`.
- `TopologicalSpace.isQuasiPolishSpace_iff_t0Space_quasiSober_isCountablyPresentedFrame`: full characterization `IsQuasiPolishSpace X ↔ T0Space X ∧ QuasiSober X ∧ Order.IsCountablyPresentedFrame (Opens X)`.
- `TopologicalSpace.instIsQuasiPolishSpaceNat`, `TopologicalSpace.isCountablyPresentedFrame_opens_prop`, `TopologicalSpace.isCountablyPresentedFrame_opens_nat`, `TopologicalSpace.not_isCountablyPresentedFrame_opens_rat`: examples and non-example (`ℚ`).

**Literature-linked results**

- *theorem, exact match* — Sobriety of quasi-Polish spaces and countable presentability of their open-set frames. (2 declarations; de Brecht 2012)
- *theorem, exact match* — de Brecht–Heckmann characterization: a space is quasi-Polish iff it is sober and its frame of opens is countably presented. (2 declarations; Heckmann 2014)

**Sources**: [de Brecht 2012](https://doi.org/10.1016/j.apal.2012.11.001), *Quasi-Polish spaces*; [Heckmann 2014](https://doi.org/10.1017/s0960129513000418), *Spatiality of countably presentable locales (proved with the Baire category theorem)*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


