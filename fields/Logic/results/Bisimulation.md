# Bisimulation

Area `PaperLib.Logic.Bisimulation` of DeepMind's PaperLib: 15 modules, 834 public theorems, 182 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedGame` | 24 | Finite-Branching and Finite-State Bounds in Reachability Games |
| `Branching` | 62 | Branching Bisimulation and Branching Apartness on Labelled Transition Systems |
| `BranchingGame` | 29 | Branching Bisimulation Game and Branching Apartness Correspondence |
| `Defs` | 54 | Strong Bisimulation and Apartness on Labelled Transition Systems |
| `Expansion` | 95 | Expansion, Weak Traces, Divergence, and Bisimulation Up-To Weak Bisimilarity |
| `GuardedChartBridge` | 70 | Weakly Guarded 1-Charts, Silent-Cycle Condensation, and Branching Bisimulation Interop |
| `LoopElimination` | 48 | Loop Existence and Elimination (LEE / LLEE) on Rooted 1-Charts |
| `OneChart` | 60 | Rooted 1-Charts, Weak Guardedness, and 1-Bisimilarity |
| `ReachabilityGame` | 83 | Turn-Based Two-Player Reachability/Safety Games and Modal Fixed Points |
| `RecursionCongruence` | 41 | Strong Bisimilarity, Congruence, and Fixed-Point Laws for Recursion Expressions |
| `RecursionLTS` | 47 | Operational Semantics and Finite-State Charts for Regular Recursion Expressions |
| `RecursionSyntax` | 91 | Regular Recursion Process Expressions: Syntax, Substitution, and Guardedness |
| `SpectrumBridge` | 53 | Strong, Branching, Expansion, Weak Bisimulation, and Weak Trace Spectrum Bridge |
| `StrongGame` | 23 | Stirling Strong Bisimulation Game and Apartness Correspondence |
| `Weak` | 54 | Weak Bisimulation, Saturated Word Transitions, and Game Reduction |

### Finite-Branching and Finite-State Bounds in Reachability Games

`PaperLib.Logic.Bisimulation.BoundedGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/BoundedGame.lean) · 24 public theorems · 12 definitions · 1,070 lines

Flags: 1 formalization caveat

This module develops bounded-depth Spoiler winning regions for turn-based reachability games (`ReachabilityGame`) under finite Duplicator branching (`ReachabilityGame.IsDuplicatorImageFinite`) and finite state spaces:

- **Finite Duplicator branching (`ReachabilityGame.IsDuplicatorImageFinite`)**: finiteness of outgoing Duplicator move sets `step.succ (Sum.inr d)`, automatically satisfied on finite state spaces (`ReachabilityGame.IsDuplicatorImageFinite.of_finite`) and characterized for alternating (`ReachabilityGame.isDuplicatorImageFinite_altGameStep_iff`) and two-step games (`ReachabilityGame.isDuplicatorImageFinite_twoStepGameStep_iff`).
- **König bounded-depth theorem (`ReachabilityGame.winningConfigsS_eq_iUnion_boundedLength`)**: using `TauCeti.exists_forall_map_succ_eq_of_finite`, every Spoiler winning position in a Duplicator-image-finite game admits a uniform bound on the length of all legal plays consistent with a winning strategy, yielding a purely `ℕ`-inductive proof of the least-pre-fixed-point property for `spoilerStepOp`.
- **Alternating and two-step Spoiler-count bounds (`ReachabilityGame.winningRegionS_altGame_eq_iUnion_bounded`, `ReachabilityGame.twoStepWinningRegionS_eq_iUnion_bounded`)**: stratification by Spoiler configuration count `Play.spoilerCount ≤ n` with elementary inductive proofs of `altSpoilerOp` and `twoStepSpoilerOp` minimality.
- **Constructive finite-state bound (`ReachabilityGame.boundedAltWinningRegionS_of_finite`)**: under `[Finite S]`, a positional Spoiler winning strategy cannot repeat a Spoiler state along a legal play, bounding `Play.spoilerCount` directly by `Nat.card S` without König's lemma.
- **Sharpness witness (`ReachabilityGame.exists_winningRegionS_not_bounded`)**: an infinite-branching reachability game with a Spoiler-winning position admitting plays of arbitrarily large finite length.

**Main declarations**

- `ReachabilityGame.IsDuplicatorImageFinite`: pointwise finiteness of Duplicator moves.
- `ReachabilityGame.IsBoundedLengthSpoilerFrom`, `ReachabilityGame.boundedLengthWinningConfigsS`, `ReachabilityGame.winningConfigsS_eq_iUnion_boundedLength`: length-bounded Spoiler winning strategies and König characterization.
- `ReachabilityGame.IsBoundedSpoilerFrom`, `ReachabilityGame.boundedAltWinningRegionS`, `ReachabilityGame.winningRegionS_altGame_eq_iUnion_bounded`, `ReachabilityGame.boundedTwoStepWinningRegionS`, `ReachabilityGame.twoStepWinningRegionS_eq_iUnion_bounded`: Spoiler-count bounded regions for alternating and two-step games.
- `ReachabilityGame.boundedAltWinningRegionS_of_finite`: constructive finite-state Spoiler bound.
- `ReachabilityGame.exists_winningRegionS_not_bounded`: sharpness counterexample without finite Duplicator branching.

**Literature-linked results**

- *theorem, close match* — Finite-branching König bounded-depth stratification (ω-closure of attractor iteration) and finite-state cardinality bounds for Spoiler winning regions in reachability games. (10 declarations; Automata, Logics, and Infinite Games: A  2002)

**Sources**: [Automata, Logics, and Infinite Games: A  2002](https://doi.org/10.1007/3-540-36387-4), *Automata, Logics, and Infinite Games: A Guide to Current Research*; Stirling 2001, *Modal and Temporal Properties of Processes*


### Branching Bisimulation and Branching Apartness on Labelled Transition Systems

`PaperLib.Logic.Bisimulation.Branching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/Branching.lean) · 62 public theorems · 8 definitions · 632 lines

This module develops branching bisimulations, branching bisimilarity, branching apartness relations, and complement duality on arbitrary $A$-labelled transition systems `T : A → SetRel X X` with a distinguished silent action $\tau \in A$:

- **Silent reachability and optional transitions (`SetRel.tauStar`, `SetRel.optStep`)**: reflexive-transitive closure $x \Longrightarrow x'$ of silent $\tau$-steps and optional single steps $x \xrightarrow{(\alpha)} x'$ (either $(x, x') \in T(\alpha)$ or $\alpha = \tau$ and $x = x'$), including finiteness of reachable silent states when `[Finite X]`.
- **Branching bisimulation and bisimilarity (`SetRel.IsBranchingBisimulation`, `SetRel.BranchingBisim`, `SetRel.branchingBisimRel`)**: symmetric branching transfer relations, zig-zag equivalence, closure under diagonal, converse, and arbitrary unions, greatest-relation characterization (`SetRel.isGreatest_isBranchingBisimulation`), and inclusion of strong bisimilarity (`SetRel.StrongBisim.branchingBisim`).
- **Branching apartness (`SetRel.IsBranchingApartness`, `SetRel.BranchingApart`, `SetRel.branchingApartRel`)**: symmetric relations closed under the branching apartness rule, closure under arbitrary intersections, least-relation characterization (`SetRel.isLeast_isBranchingApartness`), induction principle (`SetRel.BranchingApart.induction`), and inclusion into strong apartness (`SetRel.BranchingApart.apart`).
- **Complement duality (`SetRel.branchingApart_iff_not_branchingBisim`, `SetRel.branchingApartRel_eq_compl_branchingBisimRel`)**: exact complement correspondence between branching bisimilarity and branching apartness, together with nontrivial witnesses separating branching bisimilarity from strong bisimilarity.

**Main declarations**

- `SetRel.tauStar`, `SetRel.optStep`: reflexive-transitive $\tau$-reachability and optional steps.
- `SetRel.IsBranchingBisimulation`, `SetRel.BranchingBisim`, `SetRel.branchingBisimRel`, `SetRel.isGreatest_isBranchingBisimulation`, `SetRel.StrongBisim.branchingBisim`: branching bisimulations and greatest branching bisimilarity.
- `SetRel.IsBranchingApartness`, `SetRel.BranchingApart`, `SetRel.branchingApartRel`, `SetRel.isLeast_isBranchingApartness`, `SetRel.BranchingApart.induction`: branching apartness and its induction principle.
- `SetRel.isBranchingApartness_compl_iff_isBranchingBisimulation`, `SetRel.branchingApart_iff_not_branchingBisim`, `SetRel.branchingApartRel_eq_compl_branchingBisimRel`: complement duality for branching bisimilarity and branching apartness.

**Literature-linked results**

- *theorem, exact match* — Geuvers–Jacobs inductive branching apartness and complement duality between branching apartness and branching bisimilarity. (7 declarations; Geuvers & Jacobs 2021)

**Sources**: [van Glabbeek & Weijland 1996](https://zbmath.org/?q=an:0882.68085), *Branching time and abstraction in bisimulation semantics*; [Geuvers & Jacobs 2021](https://doi.org/10.46298/lmcs-17(3:15)2021), *Relating Apartness and Bisimulation*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*


### Branching Bisimulation Game and Branching Apartness Correspondence

`PaperLib.Logic.Bisimulation.BranchingGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/BranchingGame.lean) · 29 public theorems · 6 definitions · 457 lines

This module formalizes the branching bisimulation game of Yin--Fu--He--Huang--Tao and Rot--Junges--Beohar as a two-step Spoiler reachability game (`ReachabilityGame.twoStepGameStep`) over an arbitrary labelled transition system `T : A → SetRel X X` with silent action `τ : A`, establishing the fixed-point and apartness correspondence, complement determinacy, finite-state boundedness, and image-finiteness sharpness counterexamples. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.SetRel.branchingSpoilerStep1`, `PaperLib.SetRel.branchingDuplicatorStep`, `PaperLib.SetRel.branchingSpoilerStep2`, `PaperLib.SetRel.branchingGameStep`: transition relations of the two-step branching bisimulation game on `((X × X) ⊕ (X × X × X × X × X)) ⊕ (X × A × X × X)`.
- `PaperLib.SetRel.branchingWinningRegionS`, `PaperLib.SetRel.branchingWinningRegionD`: Spoiler and Duplicator winning regions in the branching bisimulation game.

**Main results**

- `PaperLib.SetRel.lfp_twoStepSpoilerOp_branchingGame_eq_branchingApartRel`, `PaperLib.SetRel.branchingWinningRegionS_eq_branchingApartRel`, `PaperLib.SetRel.branchingApart_iff_mem_branchingWinningRegionS`: least fixed point of $\lozenge_{S,1} \Box_D \lozenge_{S,2}$ and equivalence between branching apartness and Spoiler's winning region.
- `PaperLib.SetRel.branchingWinningRegionS_eq_compl_branchingWinningRegionD`, `PaperLib.SetRel.branchingBisim_iff_mem_branchingWinningRegionD`: complement determinacy and equivalence between branching bisimilarity and Duplicator's winning region.
- `PaperLib.SetRel.isDuplicatorImageFinite_branchingGameStep_of_finite`, `PaperLib.SetRel.branchingWinningRegionS_eq_iUnion_bounded_of_finite`, `PaperLib.SetRel.branchingWinningRegionS_eq_bounded_of_finite`: finite-state boundedness of the branching bisimulation game.
- `PaperLib.SetRel.exists_nontrivial_branchingWinningRegionS`, `PaperLib.SetRel.exists_nontrivial_branchingWinningRegionD`, `PaperLib.SetRel.exists_isImageFiniteLTS_not_isDuplicatorImageFinite_branchingGame`: non-vacuity on `ℤ`, separation from strong bisimulation winning regions on `Fin 3`, and sharpness counterexample showing image-finiteness of `T` alone does not ensure finite Duplicator branching in the branching game.

**Literature-linked results**

- *theorem, exact match* — Yin–Fu–He–Huang–Tao two-step branching bisimulation game and Duplicator winning-region characterization of branching bisimilarity. (7 declarations; Yin, Fu, He et al. 2014)
- *theorem, exact match* — Rot–Junges–Beohar fixed-point correspondence between branching apartness and Spoiler winning regions in the branching bisimulation game, finite-state boundedness, and failure under image-finiteness alone. (6 declarations; Rot, Junges & Beohar 2024)

**Sources**: [Yin, Fu, He et al. 2014](https://doi.org/10.1007/978-3-662-43951-7_31), *Branching Bisimilarity Checking for PRS*; [Rot, Junges & Beohar 2024](https://doi.org/10.1007/978-3-031-61716-4_13), *Relating Apartness and Branching Bisimulation Games*; Stirling 2001, *Modal and Temporal Properties of Processes*


### Strong Bisimulation and Apartness on Labelled Transition Systems

`PaperLib.Logic.Bisimulation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/Defs.lean) · 54 public theorems · 8 definitions · 508 lines

This module develops strong bisimulations, strong bisimilarity, strong apartness relations, and Geuvers--Jacobs duality on arbitrary $A$-labelled transition systems `T : A → SetRel X X` over a state type `X : Type u` and an action type `A : Type v` (using Mathlib's `SetRel` and reusing `SetRel.IsImageFinite` from `PaperLib.Logic.Modal.Saturation`):

- **Image-finite labelled transition systems (`SetRel.IsImageFiniteLTS`)**: pointwise image-finiteness across all action labels `a : A`, including automatic satisfaction on finite state spaces (`SetRel.IsImageFiniteLTS.of_finite`).
- **Strong bisimulation and bisimilarity (`SetRel.IsStrongBisimulation`, `SetRel.StrongBisim`, `SetRel.strongBisimRel`)**: symmetric transfer relations, equivalence with two-sided zig-zag bisimulations, closure under diagonal, converse, arbitrary unions, and relational composition, equivalence-relation structure (`SetRel.equivalence_strongBisim`), and the greatest-bisimulation theorem (`SetRel.isGreatest_isStrongBisimulation`).
- **Strong apartness (`SetRel.IsApartness`, `SetRel.Apart`, `SetRel.apartRel`, `SetRel.ApartInd`)**: symmetric relations closed under the inductive separation rule, closure under arbitrary intersections, the least-apartness characterization (`SetRel.isLeast_isApartness`), and equivalence with inductive derivation trees (`SetRel.apart_iff_apartInd`).
- **Geuvers--Jacobs duality (`SetRel.apart_iff_not_strongBisim`, `SetRel.apartRel_eq_compl_strongBisimRel`)**: complement correspondence between strong bisimulations and strong apartness relations, establishing $\# = (X \times X) \setminus \leftrightarroweq$.

**Main declarations**

- `SetRel.IsImageFiniteLTS`, `SetRel.IsImageFiniteLTS.of_finite`: image-finiteness for labelled transition systems.
- `SetRel.IsStrongBisimulation`, `SetRel.isStrongBisimulation_iff_zigzag`, `SetRel.StrongBisim`, `SetRel.strongBisimRel`, `SetRel.equivalence_strongBisim`, `SetRel.isGreatest_isStrongBisimulation`: strong bisimulations and greatest bisimilarity.
- `SetRel.IsApartness`, `SetRel.Apart`, `SetRel.apartRel`, `SetRel.ApartInd`, `SetRel.isLeast_isApartness`, `SetRel.apart_iff_apartInd`: apartness relations, least apartness, and inductive derivation trees.
- `SetRel.isApartness_compl_iff_isStrongBisimulation`, `SetRel.apart_iff_not_strongBisim`, `SetRel.apartRel_eq_compl_strongBisimRel`: Geuvers--Jacobs complement duality.

**Literature-linked results**

- *theorem, exact match* — Geuvers–Jacobs inductive strong apartness and complement duality with strong bisimilarity. (8 declarations; Geuvers & Jacobs 2021)

**Sources**: Milner 1989, *Communication and Concurrency*; [Geuvers & Jacobs 2021](https://doi.org/10.46298/lmcs-17(3:15)2021), *Relating Apartness and Bisimulation*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*


### Expansion, Weak Traces, Divergence, and Bisimulation Up-To Weak Bisimilarity

`PaperLib.Logic.Bisimulation.Expansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/Expansion.lean) · 95 public theorems · 13 definitions · 988 lines

This module extends the weak bisimulation library (`PaperLib.Logic.Bisimulation.Weak`) on arbitrary $A$-labelled transition systems `T : A → SetRel X X` with silent action `τ : A`, working strictly under standard Lean axioms:

- **Strict weak transitions (`SetRel.strictWeakStep`)**: $x \xRightarrow{\alpha}_{\mathrm{strict}} y$ requiring at least one $\alpha$-transition sandwiched between silent $\tau^*$-paths, coinciding with `SetRel.weakStep` on visible actions $\alpha \ne \tau$ and separating non-empty silent paths from reflexive stays when $\alpha = \tau$.
- **Weak traces and trace equivalence (`SetRel.HasWeakTrace`, `SetRel.WeakTraceEquiv`)**: reachability along word-saturated transitions `SetRel.weakWordStep` and equivalence on visible action words, implied by weak bisimilarity (`SetRel.WeakBisim.weakTraceEquiv`).
- **Bisimulation up-to weak bisimilarity (`SetRel.IsWeakBisimUpTo`)**: Milner's soundness theorem (`SetRel.IsWeakBisimUpTo.subset_weakBisimRel`) for symmetric relations whose strict weak challenges are matched up to $\approx \circ R \circ \approx$, together with a 3-state counterexample (`SetRel.exists_strongChallenge_upTo_not_weakBisim`) showing that restricting challenges to single steps is unsound for $\tau$.
- **Divergence and divergence-respecting weak bisimilarity (`SetRel.Diverges`, `SetRel.IsDivWeakBisimulation`, `SetRel.DivWeakBisim`)**: existence of infinite silent computations, greatest-relation characterization (`SetRel.isGreatest_isDivWeakBisimulation`), equivalence-relation properties, and separation from weak bisimilarity.
- **Expansion preorder (`SetRel.tauSteps`, `SetRel.IsExpansion`, `SetRel.Expands`, `SetRel.Contracts`)**: Sangiorgi–Walker's asymmetric efficiency preorder where `Expands T τ x y` ($x \lesssim y$) means $y$ simulates $x$ with at least as many silent transitions, proving reflexivity, transitivity via relation composition (`SetRel.IsExpansion.comp`), greatest-relation characterization, inclusions `StrongBisim → Expands → WeakBisim`, bounded $\tau$-step simulation (`SetRel.Expands.tauSteps_le`), divergence preservation (`SetRel.Expands.diverges`), and strict inclusion inside weak bisimilarity (`SetRel.exists_nontrivial_weakBisim_not_expands`).

**Main declarations**

- `SetRel.strictWeakStep`, `SetRel.strictWeakStep_subset_weakStep`, `SetRel.strictWeakStep_eq_weakStep_of_ne`, `SetRel.mem_weakStep_iff_strictWeakStep_or_eq_tau`.
- `SetRel.HasWeakTrace`, `SetRel.WeakTraceEquiv`, `SetRel.WeakBisim.weakTraceEquiv`.
- `SetRel.IsWeakBisimUpTo`, `SetRel.IsWeakBisimUpTo.subset_weakBisimRel`, `SetRel.exists_strongChallenge_upTo_not_weakBisim`.
- `SetRel.Diverges`, `SetRel.IsDivWeakBisimulation`, `SetRel.DivWeakBisim`, `SetRel.divWeakBisimRel`, `SetRel.isGreatest_isDivWeakBisimulation`, `SetRel.exists_nontrivial_weakBisim_not_divWeakBisim`.
- `SetRel.tauSteps`, `SetRel.mem_tauStar_iff_exists_tauSteps`, `SetRel.IsExpansion`, `SetRel.Expands`, `SetRel.expandsRel`, `SetRel.Contracts`, `SetRel.IsExpansion.comp`, `SetRel.isGreatest_isExpansion`, `SetRel.StrongBisim.expands`, `SetRel.Expands.weakBisim`, `SetRel.Expands.tauSteps_le`, `SetRel.Expands.diverges`, `SetRel.exists_nontrivial_weakBisim_not_expands`.

**Literature-linked results**

- *theorem, exact match* — Weak trace equivalence, Milner's soundness theorem for weak bisimulation up-to weak bisimilarity under strict weak challenges, and the 3-state counterexample to single-step up-to for τ. (7 declarations; Milner 1989)
- *theorem, exact match* — Sangiorgi–Walker expansion preorder refining weak bisimilarity by counting silent τ-steps. (9 declarations; Sangiorgi & Walker 2001)

**Sources**: Milner 1989, *Communication and Concurrency*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*


### Weakly Guarded 1-Charts, Silent-Cycle Condensation, and Branching Bisimulation Interop

`PaperLib.Logic.Bisimulation.GuardedChartBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/GuardedChartBridge.lean) · 70 public theorems · 9 definitions · 1,383 lines

Bridges finite rooted $1$-charts (`Bisimulation.OneChart`) and guarded layered loop elimination (`Bisimulation.OneChart.HasGuardedLLEE`) with the labelled transition system bisimulation hierarchy (`SetRel.IsStrongBisimulation`, `SetRel.BranchingBisim`, `SetRel.tauStar`, `SetRel.strictWeakStep`, `SetRel.Diverges`) strictly under standard Lean axioms, building on `PaperLib.Logic.Bisimulation.OneChart`, `Expansion`, and `LoopElimination`. Specifically, it develops:

- **Raw and disjoint LTS embeddings (`chartRawLTS`, `disjChartRawLTS`)**: exact characterizations of `tauStar`, `strictWeakStep`, `InducedTrans`, `InducedTerminates`, weak guardedness via divergence freedom (`isWeaklyGuarded_iff_not_diverges`, `isWeaklyGuarded_iff_not_strictWeakStep_self`), and guarded LLEE divergence freedom (`hasGuardedLLEE_not_diverges_tau`).
- **Guarded proper-step decomposition (`oneChart_isWeaklyGuarded_properStep_decomp`)**: unique fixed-point equation for `InducedTrans` and existence of $1$-irreducible normal forms under weak guardedness, with an unguarded $2$-state counterexample.
- **Branching/strong bisimulation transfer (`branchingBisim_disjChartRawLTS_implies_oneBisimilar`)**: branching (hence strong) bisimilarity on `disjChartRawLTS` implies $1$-bisimilarity across distinct vertex universes.
- **Loop unfolding, silent-cycle condensation, and factor-chart congruence (`unfoldAt`, `unfoldRoot`, `tauSCCSetoid`, `condenseSilentCycles`, `factorChart_oneBisimilar_congruence`, `oneChart_bisimCongruence_loopUnfolding`)** plus explicit `Fin 2` examples.

**Main definitions**

- `PaperLib.Logic.BisimulationSpectrumInterop.chartRawLTS`, `PaperLib.Logic.BisimulationSpectrumInterop.disjChartRawLTS`: raw and disjoint-union LTS embeddings of $1$-charts.
- `PaperLib.Logic.BisimulationSpectrumInterop.unfoldAt`, `PaperLib.Logic.BisimulationSpectrumInterop.unfoldRoot`: single-step vertex and root loop unfolding constructions.
- `PaperLib.Logic.BisimulationSpectrumInterop.tauSCCSetoid`, `PaperLib.Logic.BisimulationSpectrumInterop.condenseSilentCycles`: silent strongly connected component setoid and silent-cycle condensation chart.

**Main results**

- `PaperLib.Logic.BisimulationSpectrumInterop.isWeaklyGuarded_iff_not_diverges`, `PaperLib.Logic.BisimulationSpectrumInterop.hasGuardedLLEE_not_diverges_tau`: characterization of weak guardedness and guarded LLEE via divergence freedom.
- `PaperLib.Logic.BisimulationSpectrumInterop.oneChart_isWeaklyGuarded_properStep_decomp`: unique fixed-point equation for `InducedTrans` and normal-form reachability under weak guardedness.
- `PaperLib.Logic.BisimulationSpectrumInterop.branchingBisim_disjChartRawLTS_implies_oneBisimilar`, `PaperLib.Logic.BisimulationSpectrumInterop.strongBisim_disjChartRawLTS_implies_oneBisimilar`: transfer from branching and strong bisimilarity to $1$-bisimilarity.
- `PaperLib.Logic.BisimulationSpectrumInterop.condenseSilentCycles_isWeaklyGuarded`, `PaperLib.Logic.BisimulationSpectrumInterop.condenseSilentCycles_branchingBisim`, `PaperLib.Logic.BisimulationSpectrumInterop.factorChart_oneBisimilar_congruence`, `PaperLib.Logic.BisimulationSpectrumInterop.oneChart_bisimCongruence_loopUnfolding`: weak guardedness, branching bisimilarity, and congruence for unfolding and condensation.

**Sources**: [Grabmayer 2022](https://doi.org/10.48550/arxiv.2209.12188), *Milner's Proof System for Regular Expressions Modulo Bisimilarity is Complete (Crystallization: Near-Collapsing Process Graph Interpretations of Regular Expressions)*; [Grabmayer & Fokkink 2020](https://doi.org/10.48550/arxiv.2004.12740), *A Complete Proof System for 1-Free Regular Expressions Modulo Bisimilarity*; [van Glabbeek, Luttik & Trčka 2009](https://doi.org/10.3233/fi-2009-109), *Branching Bisimilarity with Explicit Divergence*


### Loop Existence and Elimination (LEE / LLEE) on Rooted 1-Charts

`PaperLib.Logic.Bisimulation.LoopElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/LoopElimination.lean) · 48 public theorems · 36 definitions · 1,468 lines

This module formalizes loop $1$-charts, loop sub-$1$-charts, single-step and multi-step loop elimination (`→_elim`, `⇒_elim`), layered loop existence and elimination (`LEE` / `LLEE`), entry-body labelings and LLEE-witnesses, guardedness, the loop-descent order `v ↷ w`, and the well-foundedness of body steps and loop-descent steps on LLEE-witnesses:

- **Loop $1$-charts and loop sub-$1$-charts (`PaperLib.Bisimulation.OneChart.IsLoopOneChart`, `PaperLib.Bisimulation.OneChart.LoopSubOneChart`)**: conditions (L1)–(L3) for loop $1$-charts, body vertices `BodyVert`, and induced loop sub-$1$-charts from a start vertex.
- **Single-step and multi-step loop elimination (`PaperLib.Bisimulation.OneChart.elimEdges`, `PaperLib.Bisimulation.OneChart.LoopElimStep`, `PaperLib.Bisimulation.OneChart.LoopElimMultiStep`)**: edge removal with unreachable-vertex garbage collection, (ms-1)–(ms-2), compositionality of `elimEdges`, and ${\to_{\mathrm{elim}}} \subseteq {\Rightarrow_{\mathrm{elim}}} \subseteq {\to_{\mathrm{elim}}}^+$ (`PaperLib.Bisimulation.OneChart.loopElimMultiStep_subset_transGen_loopElimStep`).
- **LLEE-witnesses and well-foundedness (`PaperLib.Bisimulation.OneChart.EntryBodyLabeling`, `PaperLib.Bisimulation.OneChart.ElimTrace`, `PaperLib.Bisimulation.OneChart.IsLLEEWitness`, `PaperLib.Bisimulation.OneChart.HasGuardedLLEE`, `PaperLib.Bisimulation.OneChart.DescendsInLoopTo`)**: natural-number markings, weak guardedness for guarded LLEE, well-foundedness of reverse body and loop-descent steps (`PaperLib.Bisimulation.OneChart.IsLLEEWitness.bodyStep_wf`, `PaperLib.Bisimulation.OneChart.IsLLEEWitness.descendsInLoopTo_wf`), and finite witnesses.

**Main definitions**

- `PaperLib.Bisimulation.OneChart.IsLoopOneChart`, `PaperLib.Bisimulation.OneChart.BodyVert`, `PaperLib.Bisimulation.OneChart.LoopSubOneChart`: loop $1$-charts and sub-$1$-charts.
- `PaperLib.Bisimulation.OneChart.elimEdges`, `PaperLib.Bisimulation.OneChart.LoopElimStep`, `PaperLib.Bisimulation.OneChart.MultiStepElim`, `PaperLib.Bisimulation.OneChart.LoopElimMultiStep`: loop elimination reductions.
- `PaperLib.Bisimulation.OneChart.EntryBodyLabeling`, `PaperLib.Bisimulation.OneChart.ElimTrace`, `PaperLib.Bisimulation.OneChart.HasLEE`, `PaperLib.Bisimulation.OneChart.HasLLEE`, `PaperLib.Bisimulation.OneChart.IsLLEEWitness`, `PaperLib.Bisimulation.OneChart.HasGuardedLLEE`, `PaperLib.Bisimulation.OneChart.DescendsInLoopTo`: LEE/LLEE witnesses and descent order.

**Main results**

- `PaperLib.Bisimulation.OneChart.loopElimStep_reflTransGen_iff_loopElimMultiStep`: equivalence of single-step and multi-step loop elimination closures.
- `PaperLib.Bisimulation.OneChart.hasLEE_iff_nonempty_elimTrace`: characterization of `HasLEE` via finite elimination traces.
- `PaperLib.Bisimulation.OneChart.IsLLEEWitness.bodyStep_wf`, `PaperLib.Bisimulation.OneChart.IsLLEEWitness.descendsInLoopTo_wf`: well-foundedness of reverse body and loop-descent relations on LLEE-witnesses.
- `PaperLib.Bisimulation.OneChart.IsGuardedLLEEWitness.isWeaklyGuarded`: guarded LLEE witnesses imply weak guardedness.

**Literature-linked results**

- *theorem, exact match* — Grabmayer–Fokkink loop charts, single-step and multi-step loop elimination, and layered loop existence and elimination (LEE / LLEE). (10 declarations; Grabmayer & Fokkink 2020)
- *theorem, exact match* — Guarded LLEE-witnesses on rooted 1-charts, entry-body labelings, loop-descent well-foundedness, and weak guardedness. (8 declarations; Grabmayer 2021)

**Sources**: [Grabmayer & Fokkink 2020](https://doi.org/10.48550/arxiv.2004.12740), *A Complete Proof System for 1-Free Regular Expressions Modulo Bisimilarity*; [Grabmayer 2021](https://doi.org/10.4230/lipics.calco.2021.16), *A Coinductive Version of Milner's Proof System for Regular Expressions Modulo Bisimilarity*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*


### Rooted 1-Charts, Weak Guardedness, and 1-Bisimilarity

`PaperLib.Logic.Bisimulation.OneChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/OneChart.lean) · 60 public theorems · 18 definitions · 870 lines

This module develops finite rooted transition systems with empty-step (`1`) transitions, called *1-charts* (`PaperLib.Bisimulation.OneChart`), together with weak guardedness, induced transitions, ($1$-)bisimilarity (`PaperLib.Bisimulation.OneChart.IsOneBisimulation`, `PaperLib.Bisimulation.OneChart.OneBisimilar`), functional $1$-bisimulations, induced $1$-free charts, and factor (quotient) charts:

- **1-Charts and weak guardedness (`PaperLib.Bisimulation.OneChart`, `PaperLib.Bisimulation.OneChart.IsWeaklyGuarded`, `PaperLib.Bisimulation.OneChart.IsOneFree`)**: finite vertex types `V : Type u` with distinguished `start : V`, transition relation `trans : V → Option A → V → Prop` distinguishing empty steps (`none`) from proper actions (`some a`), immediate termination `terminates : V → Prop`, and finiteness of transitions; characterization of weak guardedness as well-foundedness of reverse $1$-steps (`PaperLib.Bisimulation.OneChart.isWeaklyGuarded_iff_wf`).
- **Induced transitions and ($1$-)bisimilarity (`PaperLib.Bisimulation.OneChart.InducedTrans`, `PaperLib.Bisimulation.OneChart.InducedTerminates`, `PaperLib.Bisimulation.OneChart.IsOneBisimulation`, `PaperLib.Bisimulation.OneChart.OneBisimilar`, `PaperLib.Bisimulation.OneChart.FunOneBisimilar`)**: equivalence properties across distinct vertex universes, specialization to $1$-free charts, and bridge (`PaperLib.Bisimulation.OneChart.isOneBisimulation_self_iff_isStrongBisimulation`) to `SetRel.IsStrongBisimulation`.
- **Induced charts and factor charts (`PaperLib.Bisimulation.OneChart.inducedChart`, `PaperLib.Bisimulation.OneChart.factorChart`)**: construction of the $1$-free induced chart preserving functional $1$-bisimilarity in both directions, and quotient charts with functional bisimilarity under bisimulation congruences (`PaperLib.Bisimulation.OneChart.factorChart_funOneBisimilar`).

**Main definitions**

- `PaperLib.Bisimulation.OneChart`, `PaperLib.Bisimulation.OneChart.oneStep`, `PaperLib.Bisimulation.OneChart.properStep`: finite rooted $1$-charts and single-step predicates.
- `PaperLib.Bisimulation.OneChart.IsWeaklyGuarded`, `PaperLib.Bisimulation.OneChart.IsOneFree`, `PaperLib.Bisimulation.OneChart.HasInfinitePath`, `PaperLib.Bisimulation.OneChart.NoInfinitePath`: path, termination, and guardedness properties.
- `PaperLib.Bisimulation.OneChart.InducedTrans`, `PaperLib.Bisimulation.OneChart.InducedTerminates`, `PaperLib.Bisimulation.OneChart.IsOneBisimulation`, `PaperLib.Bisimulation.OneChart.OneBisimilar`, `PaperLib.Bisimulation.OneChart.IsFunOneBisimulation`, `PaperLib.Bisimulation.OneChart.FunOneBisimilar`: induced behavior and bisimilarity relations.
- `PaperLib.Bisimulation.OneChart.inducedActionLTS`: encoding of induced transitions and termination as an `Option A`-labelled transition system.
- `PaperLib.Bisimulation.OneChart.inducedChart`, `PaperLib.Bisimulation.OneChart.factorChart`: induced $1$-free chart and quotient chart constructions.

**Main results**

- `PaperLib.Bisimulation.OneChart.isWeaklyGuarded_iff_wf`, `PaperLib.Bisimulation.OneChart.IsOneFree.isWeaklyGuarded`, `PaperLib.Bisimulation.OneChart.NoInfinitePath.isWeaklyGuarded`: characterizations and sufficient conditions for weak guardedness.
- `PaperLib.Bisimulation.OneChart.IsOneFree.inducedTrans_iff`, `PaperLib.Bisimulation.OneChart.IsOneFree.inducedTerminates_iff`, `PaperLib.Bisimulation.OneChart.IsOneBisimulation.of_isOneFree`: simplification of induced behavior and $1$-bisimulation on $1$-free charts.
- `PaperLib.Bisimulation.OneChart.OneBisimilar.refl`, `PaperLib.Bisimulation.OneChart.OneBisimilar.symm`, `PaperLib.Bisimulation.OneChart.OneBisimilar.trans`, `PaperLib.Bisimulation.OneChart.FunOneBisimilar.oneBisimilar`: equivalence properties and functional $1$-bisimilarity.
- `PaperLib.Bisimulation.OneChart.isOneBisimulation_self_iff_isStrongBisimulation`: correspondence with `SetRel.IsStrongBisimulation` on `inducedActionLTS`.
- `PaperLib.Bisimulation.OneChart.inducedChart_funOneBisimilar`, `PaperLib.Bisimulation.OneChart.funOneBisimilar_inducedChart`, `PaperLib.Bisimulation.OneChart.factorChart_funOneBisimilar`: bisimilarity preservation for induced and quotient charts.

**Sources**: [Grabmayer 2021](https://doi.org/10.4230/lipics.calco.2021.16), *A Coinductive Version of Milner's Proof System for Regular Expressions Modulo Bisimilarity*; [Grabmayer & Fokkink 2020](https://doi.org/10.48550/arxiv.2004.12740), *A Complete Proof System for 1-Free Regular Expressions Modulo Bisimilarity*; Milner 1989, *Communication and Concurrency*


### Turn-Based Two-Player Reachability/Safety Games and Modal Fixed Points

`PaperLib.Logic.Bisimulation.ReachabilityGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/ReachabilityGame.lean) · 83 public theorems · 29 definitions · 1,200 lines

Flags: 1 formalization caveat

This module develops turn-based two-player reachability/safety games on a disjoint configuration carrier `S ⊕ D` equipped with an arbitrary move relation `step : SetRel (S ⊕ D) (S ⊕ D)`, where Spoiler owns `S` (`Sum.inl`) and wins finite maximal plays terminating in `D` (`Sum.inr`), while Duplicator owns `D` and wins all infinite plays as well as finite maximal plays terminating in `S`:

- **Relational modal operators (`SetRel.diamondHom`, `SetRel.boxHom`)**: bundled monotone maps `Set β →o Set α` for existential ($\Diamond_R$) and universal ($\Box_R$) step modalities.
- **Plays, positional strategies, and winning regions (`ReachabilityGame.Play`, `ReachabilityGame.IsWinningSpoilerStrategyFrom`, `ReachabilityGame.IsWinningDuplicatorStrategyFrom`, `ReachabilityGame.winningConfigsS`, `ReachabilityGame.winningConfigsD`, `ReachabilityGame.winningRegionS`, `ReachabilityGame.winningRegionD`)**.
- **Knaster--Tarski fixed-point characterizations and determinacy**: general winning-region identities (`ReachabilityGame.winningConfigsS_eq_lfp`, `ReachabilityGame.winningConfigsD_eq_gfp`, `ReachabilityGame.winningConfigsS_eq_compl_winningConfigsD`) together with exact specializations to alternating two-player games (`ReachabilityGame.winningRegionS_altGame_eq_lfp`, `ReachabilityGame.winningRegionD_altGame_eq_gfp`, `ReachabilityGame.winningRegionS_altGame_eq_compl_winningRegionD`) and two-step Spoiler games (`ReachabilityGame.twoStepWinningRegionS_eq_lfp`).

**Main declarations**

- `SetRel.diamondHom`, `SetRel.boxHom`: monotone existential and universal relational modalities.
- `ReachabilityGame.Play`, `ReachabilityGame.Play.IsLegal`, `ReachabilityGame.Play.IsMaximal`, `ReachabilityGame.Play.SpoilerWins`, `ReachabilityGame.Play.DuplicatorWins`, `ReachabilityGame.Play.spoilerCount`, `ReachabilityGame.Play.cons`.
- `ReachabilityGame.IsLegalSpoilerStrategy`, `ReachabilityGame.IsLegalDuplicatorStrategy`, `ReachabilityGame.Play.ConsistentWithS`, `ReachabilityGame.Play.ConsistentWithD`, `ReachabilityGame.winningConfigsS`, `ReachabilityGame.winningConfigsD`, `ReachabilityGame.winningRegionS`, `ReachabilityGame.winningRegionD`.
- `ReachabilityGame.winningConfigsS_eq_lfp`, `ReachabilityGame.winningConfigsD_eq_gfp`, `ReachabilityGame.winningConfigsS_eq_compl_winningConfigsD`, `ReachabilityGame.altGameStep`, `ReachabilityGame.winningRegionS_altGame_eq_lfp`, `ReachabilityGame.winningRegionD_altGame_eq_gfp`,
- `ReachabilityGame.twoStepGameStep`, `ReachabilityGame.twoStepWinningRegionS_eq_lfp`.

**Literature-linked results**

- *theorem, exact match* — Turn-based two-player reachability/safety games, modal step operators, Knaster–Tarski lfp/gfp winning-region characterizations, positional determinacy, and alternating/two-step specializations. (13 declarations; Automata, Logics, and Infinite Games: A  2002)
- *theorem, broader than source* — Knaster–Tarski least and greatest fixed-point characterizations of Spoiler and Duplicator winning regions. (4 declarations; Tarski 1955)

**Sources**: [Automata, Logics, and Infinite Games: A  2002](https://doi.org/10.1007/3-540-36387-4), *Automata, Logics, and Infinite Games: A Guide to Current Research*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; Stirling 2001, *Modal and Temporal Properties of Processes*


### Strong Bisimilarity, Congruence, and Fixed-Point Laws for Recursion Expressions

`PaperLib.Logic.Bisimulation.RecursionCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/RecursionCongruence.lean) · 41 public theorems · 4 definitions · 785 lines

This module develops closed and open strong bisimilarity (`ClosedBisim`, `OpenBisim`) on regular recursion process expressions (`PaperLib.RecursionExpr.RecExpr`), proves equivalence and chart bisimilarity correspondence, establishes full congruence of `OpenBisim` for all operators including recursion `μ` and one-hole contexts (`RecContext`), and proves Milner's ACI+0 laws, `μ`-unfolding, guarded unique fixed-point principles, and unguarded loop elimination.

**Main definitions**

- `PaperLib.RecursionExpr.ClosedBisim`, `PaperLib.RecursionExpr.OpenBisim`: closed and open strong bisimilarity on `RecExpr A`.
- `PaperLib.RecursionExpr.RecContext`, `PaperLib.RecursionExpr.RecContext.plug`: one-hole process contexts and syntactic plugging.

**Main results**

- `PaperLib.RecursionExpr.equivalence_closedBisim`, `PaperLib.RecursionExpr.equivalence_openBisim`, `PaperLib.RecursionExpr.openBisim_iff_closedBisim_of_isClosed`, `PaperLib.RecursionExpr.closedBisim_iff_chartOf_labeledBisimilar`, `PaperLib.RecursionExpr.closedBisim_iff_chartOf_oneBisimilar`: equivalence properties and chart bisimulation correspondence.
- `PaperLib.RecursionExpr.ClosedBisim.pre`, `PaperLib.RecursionExpr.ClosedBisim.sum`, `PaperLib.RecursionExpr.OpenBisim.pre`, `PaperLib.RecursionExpr.OpenBisim.sum`, `PaperLib.RecursionExpr.OpenBisim.subst`, `PaperLib.RecursionExpr.OpenBisim.mu`, `PaperLib.RecursionExpr.OpenBisim.plug`: congruence of closed and open strong bisimilarity.
- `PaperLib.RecursionExpr.openBisim_sum_assoc`, `PaperLib.RecursionExpr.openBisim_sum_comm`, `PaperLib.RecursionExpr.openBisim_sum_idem`, `PaperLib.RecursionExpr.openBisim_sum_nil`, `PaperLib.RecursionExpr.closedBisim_mu_unfold`, `PaperLib.RecursionExpr.openBisim_mu_unfold`: ACI+0 and recursion unfolding laws.
- `PaperLib.RecursionExpr.closedBisim_unique_fix_of_isGuardedAt`, `PaperLib.RecursionExpr.openBisim_unique_fix_of_isGuardedAt`, `PaperLib.RecursionExpr.openBisim_unique_fix_eq_of_isGuardedAt`: guarded unique fixed points.
- `PaperLib.RecursionExpr.closedBisim_mu_sum_var_zero`, `PaperLib.RecursionExpr.openBisim_mu_sum_var_zero`, `PaperLib.RecursionExpr.openBisim_mu_var_zero_nil`: unguarded loop elimination.

**Literature-linked results**

- *theorem, exact match* — Congruence of open strong bisimilarity under recursion, guarded unique fixed-point principle, and unguarded loop elimination. (3 declarations; Milner 1984)

**Sources**: [Milner 1984](https://doi.org/10.1016/0022-0000(84)90023-0), *A complete inference system for a class of regular behaviours*


### Operational Semantics and Finite-State Charts for Regular Recursion Expressions

`PaperLib.Logic.Bisimulation.RecursionLTS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/RecursionLTS.lean) · 47 public theorems · 9 definitions · 810 lines

This module defines Milner's structural operational semantics (`Step`) and labelled transition system (`stepLTS`) for regular recursion process expressions (`PaperLib.RecursionExpr.RecExpr`), proves exact transition characterizations under substitution and `μ`-recursion, constructs computable derivative lists (`RecExpr.stepDerivs`) and finite reachability closures (`RecExpr.reachBound`), and builds a finite-state rooted chart (`Chart`, `chartOf`) strongly bisimilar to every expression.

**Main definitions**

- `PaperLib.RecursionExpr.Step`, `PaperLib.RecursionExpr.stepLTS`: single-step operational transition relation and induced labelled transition system.
- `PaperLib.RecursionExpr.RecExpr.stepDerivs`, `PaperLib.RecursionExpr.Reachable`, `PaperLib.RecursionExpr.RecExpr.reachBound`, `PaperLib.RecursionExpr.ReachableVert`: computable derivatives and finite syntactic reachability closure.
- `PaperLib.RecursionExpr.Chart`, `PaperLib.RecursionExpr.Chart.toOneChart`, `PaperLib.RecursionExpr.chartOf`: finite rooted charts, embedding into $1$-free `OneChart`s, and chart generation for regular recursion expressions.

**Main results**

- `PaperLib.RecursionExpr.step_subst_iff`, `PaperLib.RecursionExpr.step_subst0_iff`, `PaperLib.RecursionExpr.step_mu_iff`: exact transition inversion laws for substitution and recursion (both guarded and unguarded).
- `PaperLib.RecursionExpr.RecExpr.mem_stepDerivs_iff`, `PaperLib.RecursionExpr.isImageFiniteLTS_stepLTS`: completeness of `stepDerivs` and image-finiteness of `stepLTS`.
- `PaperLib.RecursionExpr.mem_reachBound_of_reachable`, `PaperLib.RecursionExpr.reachable_finite`: finiteness of reachable states for every expression.
- `PaperLib.RecursionExpr.Chart.labeledBisimilar_iff_oneBisimilar`, `PaperLib.RecursionExpr.chartOf_labeledBisimilar`: bisimulation correspondence with `OneChart` and adequacy of `chartOf`.

**Literature-linked results**

- *theorem, exact match* — Finiteness of reachable states, exact mu-transition characterization, and chart generation adequacy. (3 declarations; Milner 1984)

**Sources**: [Milner 1984](https://doi.org/10.1016/0022-0000(84)90023-0), *A complete inference system for a class of regular behaviours*


### Regular Recursion Process Expressions: Syntax, Substitution, and Guardedness

`PaperLib.Logic.Bisimulation.RecursionSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/RecursionSyntax.lean) · 91 public theorems · 12 definitions · 721 lines

This module defines the syntax of regular recursion process expressions (`RecExpr A`) over an arbitrary action alphabet `A : Type u` in de Bruijn representation (`nil` for `0`, `var k` for process variables, `pre a e` for action prefix `a.e`, `sum e₁ e₂` for nondeterministic sum `e₁ + e₂`, and `mu e` for recursion `μ. e`), together with:

- Structural size (`RecExpr.size`) and head height (`RecExpr.headHeight`).
- Parallel renaming (`RecExpr.rename`), capture-avoiding parallel substitution (`RecExpr.subst`), zero-index unfolding substitution (`RecExpr.subst0`), and complete composition laws.
- Syntactic closedness (`RecExpr.IsClosedAt`, `RecExpr.IsClosed`), decidability, and closedness preservation under renaming and substitution.
- Variable and expression guardedness (`RecExpr.IsGuardedAt`, `RecExpr.IsGuarded`), decidability, guardedness preservation under unfolding, and strict head-height decrease under guarded `μ`-unfolding (`RecExpr.headHeight_subst0_mu_lt`).

**Main definitions**

- `PaperLib.RecursionExpr.RecExpr`, `PaperLib.RecursionExpr.RecExpr.size`, `PaperLib.RecursionExpr.RecExpr.headHeight`: expression syntax and structural measures.
- `PaperLib.RecursionExpr.liftRen`, `PaperLib.RecursionExpr.RecExpr.rename`, `PaperLib.RecursionExpr.liftSubst`, `PaperLib.RecursionExpr.RecExpr.subst`, `PaperLib.RecursionExpr.RecExpr.subst0`: parallel renaming, substitution, and unfolding.
- `PaperLib.RecursionExpr.RecExpr.IsClosedAt`, `PaperLib.RecursionExpr.RecExpr.IsClosed`: closedness predicates.
- `PaperLib.RecursionExpr.RecExpr.IsGuardedAt`, `PaperLib.RecursionExpr.RecExpr.IsGuarded`: guardedness predicates.

**Main results**

- `PaperLib.RecursionExpr.RecExpr.rename_id`, `PaperLib.RecursionExpr.RecExpr.rename_rename`, `PaperLib.RecursionExpr.RecExpr.subst_var`, `PaperLib.RecursionExpr.RecExpr.rename_subst`, `PaperLib.RecursionExpr.RecExpr.subst_rename`, `PaperLib.RecursionExpr.RecExpr.subst_subst`, `PaperLib.RecursionExpr.RecExpr.subst0_rename_succ`, `PaperLib.RecursionExpr.RecExpr.subst_subst0`: renaming and substitution calculus.
- `PaperLib.RecursionExpr.RecExpr.isClosedAt_subst`, `PaperLib.RecursionExpr.RecExpr.isClosed_subst`: closedness preservation and invariance.
- `PaperLib.RecursionExpr.RecExpr.isGuardedAt_subst0_mu`, `PaperLib.RecursionExpr.RecExpr.isGuarded_subst0`, `PaperLib.RecursionExpr.RecExpr.headHeight_subst0_mu_lt`: guardedness preservation and head-height decrease on unfolding.

**Sources**: [Milner 1984](https://doi.org/10.1016/0022-0000(84)90023-0), *A complete inference system for a class of regular behaviours*; Milner 1989, *Communication and Concurrency*


### Strong, Branching, Expansion, Weak Bisimulation, and Weak Trace Spectrum Bridge

`PaperLib.Logic.Bisimulation.SpectrumBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/SpectrumBridge.lean) · 53 public theorems · 5 definitions · 994 lines

This module unifies the linear-time/branching-time spectrum on arbitrary $A$-labelled transition systems `T : A → SetRel X X` over universe-polymorphic state spaces `X : Type u` and action alphabets `A : Type v` with a distinguished silent action `τ : A`, working strictly under standard Lean axioms:

- **Silent-action-free transition systems (`IsTauFree`)**: systems with no $\tau$-transitions, characterizing collapse of silent reachability (`tauStar`), optional steps (`optStep`), strict weak steps (`strictWeakStep`), weak steps (`weakStep`), and absence of divergence.
- **Finite-depth strong bisimulation approximants (`BoundedStrongBisim`, `boundedStrongBisimRel`)**: Milner's inductive stratification $\sim_n$ over $n \in \mathbb{N}$, forming a decreasing family of equivalence relations (`equivalence_boundedStrongBisim`, `boundedStrongBisimRel_antitone`).
- **Strong-to-branching step compatibility (`isStrongBisim_implies_branchingStep_compat`)**: every strong bisimulation is a branching bisimulation, an expansion, and a weak bisimulation, and directly simulates both $\tau^*$ and optional steps.
- **Stuttering closure and branching bisimilarity transitivity (`stutterClosure`, `isBranchingBisimulation_stutterClosure`, `isBranchingBisimulation_comp_union_swap`, `branchingBisim_trans`, `equivalence_branchingBisim`, `branching_stutteringLemma_tauStar_intermediate`)**: closure of branching bisimulations under symmetrized stuttering along $\tau^*$-paths and symmetrized relational composition, yielding transitivity, equivalence, and the van Glabbeek--Weijland stuttering lemma on intermediate states.
- **Branching-to-weak simulation and full spectrum inclusion chains (`branchingStep_implies_strictWeakStep_simul`, `spectrum_inclusion_chain`, `apartness_dual_inclusion_chain`)**: every branching bisimulation simulates strict weak steps, establishing `StrongBisim → BranchingBisim → WeakBisim → WeakTraceEquiv`, `StrongBisim → Expands → WeakBisim`, and the dual apartness chain `WeakApart → BranchingApart → Apart`.
- **Coincidence on silent-action-free systems (`tauFree_strongBranchingWeak_coincide_iff`, `tauFree_isStrong_iff_isBranching_iff_isWeak`, `tauFree_apart_coincide_iff`)**: when no $\tau$-transitions exist, strong bisimilarity, branching bisimilarity, weak bisimilarity, and expansion coincide (and symmetrically for all three apartness notions).
- **Hennessy--Milner $\omega$-approximant collapse (`imageFiniteLTS_strongBisim_omegaIntersection`, `imageFiniteLTS_strongBisim_iff_forall_bounded`, `imageFiniteLTS_boundedAltWinningRegionS_eq_compl_iInter`)**: on image-finite transition systems, strong bisimilarity equals $\bigcap_{n \in \mathbb{N}} {\sim_n}$, bridged to bounded alternating game winning regions, together with a non-image-finite counterexample (`exists_not_imageFiniteLTS_omegaIntersection_strict`) proving strict inclusion without image-finiteness.
- **Strict spectrum separations (`vanGlabbeekThreeState_strictSep`, `exists_branchingBisim_not_strongBisim`, `exists_weakTraceEquiv_not_weakBisim`)**: explicit finite counterexamples establishing strict separation at every link of the spectrum.

**Main declarations**

- `PaperLib.Logic.Bisimulation.SpectrumBridge.IsTauFree`, `IsTauFree.tauStar_iff`, `IsTauFree.strictWeakStep_eq`, `IsTauFree.weakStep_of_ne`, `IsTauFree.weakStep_tau_eq_id`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.BoundedStrongBisim`, `boundedStrongBisimRel`, `equivalence_boundedStrongBisim`, `BoundedStrongBisim.mono`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.isStrongBisim_implies_branchingStep_compat`, `strongBisim_implies_branching_and_expands`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.stutterClosure`, `isBranchingBisimulation_stutterClosure`, `isBranchingBisimulation_comp_union_swap`, `branchingBisim_trans`, `equivalence_branchingBisim`, `branching_stutteringLemma_tauStar_intermediate`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.branchingStep_implies_strictWeakStep_simul`, `spectrum_inclusion_chain`, `apartness_dual_inclusion_chain`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.tauFree_strongBranchingWeak_coincide_iff`, `tauFree_isStrong_iff_isBranching_iff_isWeak`, `tauFree_apart_coincide_iff`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.imageFiniteLTS_strongBisim_omegaIntersection`, `exists_not_imageFiniteLTS_omegaIntersection_strict`.
- `PaperLib.Logic.Bisimulation.SpectrumBridge.vanGlabbeekThreeStateLTS`, `vanGlabbeekThreeState_strictSep`, `exists_branchingBisim_not_strongBisim`, `exists_weakTraceEquiv_not_weakBisim`.

**Sources**: [van Glabbeek, Luttik & Trčka 2009](https://doi.org/10.3233/fi-2009-109), *Branching Bisimilarity with Explicit Divergence*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*


### Stirling Strong Bisimulation Game and Apartness Correspondence

`PaperLib.Logic.Bisimulation.StrongGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/StrongGame.lean) · 23 public theorems · 5 definitions · 360 lines

This module formalizes Stirling's strong bisimulation game on arbitrary $A$-labelled transition systems `T : A → SetRel X X` as an alternating two-player reachability game (`ReachabilityGame.altGameStep`), establishing the exact equivalence between:

- **Spoiler winning regions (`SetRel.strongWinningRegionS`)** and **strong apartness (`SetRel.Apart`)**, via both the general Knaster--Tarski least fixed-point theorem (`ReachabilityGame.winningRegionS_altGame_eq_lfp`) and König/finite-state bounded-depth stratifications (`ReachabilityGame.winningRegionS_altGame_eq_iUnion_bounded`, `ReachabilityGame.boundedAltWinningRegionS_of_finite`) under `SetRel.IsImageFiniteLTS` and `[Finite X]`;
- **Duplicator winning regions (`SetRel.strongWinningRegionD`)** and **strong bisimilarity (`SetRel.StrongBisim`)**, together with complement determinacy of the strong bisimulation game.

**Main declarations**

- `SetRel.strongSpoilerStep`, `SetRel.strongDuplicatorStep`, `SetRel.strongGameStep`: transition relations of Stirling's strong bisimulation game on `(X × X) ⊕ (X × A × X × X)`.
- `SetRel.strongWinningRegionS`, `SetRel.strongWinningRegionD`: Spoiler and Duplicator winning regions in the strong bisimulation game.
- `SetRel.strongWinningRegionS_eq_apartRel`, `SetRel.apart_iff_mem_strongWinningRegionS`: equivalence between strong apartness and Spoiler winning positions.
- `SetRel.strongWinningRegionD_eq_strongBisimRel`, `SetRel.strongBisim_iff_mem_strongWinningRegionD`: equivalence between strong bisimilarity and Duplicator winning positions.
- `SetRel.strongWinningRegionS_eq_compl_strongWinningRegionD`: determinacy of the strong bisimulation game.
- `SetRel.strongWinningRegionS_eq_iUnion_bounded`, `SetRel.strongWinningRegionS_eq_bounded_of_finite`: König and finite-state bounded-depth characterizations.

**Literature-linked results**

- *theorem, exact match* — Stirling's strong bisimulation game, determinacy, Duplicator winning-region equivalence with strong bisimilarity, and image-finite / finite-state bounded-depth stratifications. (10 declarations; Stirling 2001)
- *theorem, exact match* — Equivalence between Spoiler's winning region in Stirling's strong bisimulation game and Geuvers–Jacobs strong apartness. (3 declarations; Geuvers & Jacobs 2021)

**Sources**: Stirling 2001, *Modal and Temporal Properties of Processes*; [Geuvers & Jacobs 2021](https://doi.org/10.46298/lmcs-17(3:15)2021), *Relating Apartness and Bisimulation*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*


### Weak Bisimulation, Saturated Word Transitions, and Game Reduction

`PaperLib.Logic.Bisimulation.Weak` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Bisimulation/Weak.lean) · 54 public theorems · 8 definitions · 723 lines

This module develops weak bisimilarity (`SetRel.WeakBisim`), weak apartness (`SetRel.WeakApart`), and saturated multi-action transitions $\twoheadrightarrow \subseteq X \times A^* \times X$ (`SetRel.weakWordStep`) on arbitrary $A$-labelled transition systems `T : A → SetRel X X` with silent label `τ : A`:

- **Single-action and word-saturated weak transitions (`SetRel.weakStep`, `SetRel.weakWordStep`)**: $x \stackrel{\alpha}{\Longrightarrow} x'$ (`tauStar T τ ○ optStep T τ α ○ tauStar T τ`) and word saturation $x \stackrel{w}{\twoheadrightarrow} x'$ for $w \in A^*$ with $\tau$-steps interspersed around each action.
- **Weak bisimulation and weak apartness (`SetRel.IsWeakBisimulation`, `SetRel.WeakBisim`, `SetRel.IsWeakApartness`, `SetRel.WeakApart`)**: greatest-relation and least-relation characterizations, complement duality (`SetRel.weakApart_iff_not_weakBisim`), and inclusion of branching bisimilarity (`SetRel.BranchingBisim.weakBisim`).
- **Exact reduction to strong bisimulation and Stirling's game**: weak bisimilarity (`SetRel.weakBisim_iff_strongBisim_weakWordStep`), weak apartness (`SetRel.weakApart_iff_apart_weakWordStep`), and Spoiler/Duplicator winning regions (`SetRel.weakApart_iff_mem_strongWinningRegionS_weakWordStep`, `SetRel.weakBisim_iff_mem_strongWinningRegionD_weakWordStep`) coincide identically with those of strong bisimilarity on the saturated LTS `SetRel.weakWordStep T τ` (and on `SetRel.weakStep T τ`), yielding automatic image-finiteness and finite-state boundedness whenever `[Finite X]`.
- **Separation witness (`SetRel.exists_nontrivial_weakBisim_not_branchingBisim`)**: a 5-state LTS on `Fin 5` exhibiting states that are weakly bisimilar while failing to be branching bisimilar.

**Main declarations**

- `SetRel.weakStep`, `SetRel.weakWordStep`: single-action and word-saturated weak transitions.
- `SetRel.IsWeakBisimulation`, `SetRel.WeakBisim`, `SetRel.weakBisimRel`, `SetRel.isGreatest_isWeakBisimulation`, `SetRel.BranchingBisim.weakBisim`: weak bisimulations and weak bisimilarity.
- `SetRel.IsWeakApartness`, `SetRel.WeakApart`, `SetRel.weakApartRel`, `SetRel.isLeast_isWeakApartness`, `SetRel.weakApart_iff_not_weakBisim`: weak apartness and complement duality.
- `SetRel.weakBisim_iff_strongBisim_weakWordStep`, `SetRel.weakApart_iff_apart_weakWordStep`, `SetRel.weakApart_iff_mem_strongWinningRegionS_weakWordStep`, `SetRel.weakBisim_iff_mem_strongWinningRegionD_weakWordStep`, `SetRel.strongWinningRegionS_weakWordStep_eq_bounded_of_finite`: saturated strong reduction and finite-state game boundedness.
- `SetRel.exists_nontrivial_weakBisim_not_branchingBisim`, `SetRel.exists_nontrivial_weakApart`: separation and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Milner's weak bisimulation and observational equivalence via single-action and word-saturated weak transitions, reduced to strong bisimilarity on the saturated LTS. (8 declarations; Milner 1989)
- *theorem, exact match* — Strict refinement of weak bisimilarity by branching bisimilarity. (3 declarations; van Glabbeek & Weijland 1996)
- *theorem, exact match* — Weak apartness, complement duality with weak bisimilarity, and reduction to strong apartness on the saturated LTS. (6 declarations; Geuvers & Jacobs 2021)
- *theorem, close match* — Game characterization of weak bisimilarity and weak apartness via Stirling's game on the saturated LTS. (3 declarations; Stirling 2001)

**Sources**: Milner 1989, *Communication and Concurrency*; [van Glabbeek & Weijland 1996](https://zbmath.org/?q=an:0882.68085), *Branching time and abstraction in bisimulation semantics*; [Geuvers & Jacobs 2021](https://doi.org/10.46298/lmcs-17(3:15)2021), *Relating Apartness and Bisimulation*; Stirling 2001, *Modal and Temporal Properties of Processes*


