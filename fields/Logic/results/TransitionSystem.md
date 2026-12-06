# Transition System

Area `PaperLib.Logic.TransitionSystem` of DeepMind's PaperLib: 14 modules, 916 public theorems, 154 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingSimulation` | 52 | Alternating Simulation Relations and Controller Refinement |
| `Defs` | 59 | Labeled Transition Systems, Simulations, and Labeled Bisimulations |
| `InternalPi/AlphaEquiv` | 40 | Polyadic Internal π-Calculus: α-Equivalence |
| `InternalPi/Congruence` | 42 | Polyadic Internal π-Calculus: Preorder, Equivalence, and Precongruence |
| `InternalPi/LTS` | 106 | Polyadic Internal π-Calculus: Standard Labeled Transition System and Metatheory |
| `InternalPi/OutputPrioritised` | 91 | Polyadic Internal π-Calculus: Output-Prioritised Labeled Transition System |
| `InternalPi/SemanticInteraction` | 91 | Polyadic Internal π-Calculus: Nested Static Contexts and Semantic Non-Interaction |
| `InternalPi/StaticContext` | 88 | Polyadic Internal π-Calculus: Static Contexts, Polarities, and Non-Interaction |
| `InternalPi/StructuralLaws` | 10 | Polyadic Internal π-Calculus: Structural Laws and Strict Inclusion |
| `InternalPi/Syntax` | 157 | Polyadic Internal π-Calculus: Actions, Traces, Processes, and Environments |
| `InternalPi/UpTo` | 17 | Polyadic Internal π-Calculus: Bisimulation Up-To Techniques |
| `InternalPi/UpToContext` | 9 | Polyadic Internal π-Calculus: Up-To Context and `(contr, ≈)` with Non-Interaction |
| `RegularSafety` | 100 | Regular Safety Properties, Product Transition Systems, and Reachability |
| `SimulationLogic` | 54 | Infinitary Simulation Logic and Extended Simulation Logic |

### Alternating Simulation Relations and Controller Refinement

`PaperLib.Logic.TransitionSystem.AlternatingSimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/AlternatingSimulation.lean) · 52 public theorems · 6 definitions · 870 lines

Flags: 4 formalization caveats

This module develops alternating simulation relations, approximate alternating simulations, controller refinement, and closed-loop trajectory preservation on action-labeled transition systems `T : A → SetRel P P` equipped with state-dependent enabled control-input sets `E : P → Set A`, supporting heterogeneous input alphabets `A₁ : Type v₁` and `A₂ : Type v₂`:

- Exact alternating simulations (`SetRel.IsAltSimulation`), full alternating simulations (`SetRel.IsFullAltSimulation`), and the alternating simulation preorder (`SetRel.AltSimulates`), together with identity, relational composition, and binary/set-theoretic/indexed union closure, preorder reflexivity and transitivity, and bridges to plain simulations (`SetRel.IsSimulation`).
- Pseudometric $\varepsilon$-approximate alternating simulations (`SetRel.IsApproxAltSimulation` and `SetRel.ApproxAltSimulates`) into an output space `Y` with `[PseudoMetricSpace Y]`, including exact reduction, identity, triangle-inequality composition, union closure, and precision monotonicity.
- Closed-loop runs (`SetRel.IsClosedLoopRun`), state-feedback and augmented-state controller refinement (`SetRel.IsAltSimulation.exists_refined_controller`, `SetRel.IsAltSimulation.exists_product_refined_controller`), and closed-loop trajectory preservation for both exact and approximate alternating simulations (`SetRel.IsAltSimulation.exists_closedLoopRun_of_refined`, `SetRel.IsApproxAltSimulation.exists_closedLoopRun_of_refined`).
- Concrete non-vacuity, asymmetric controllability separation, and refinement-uniqueness sharpness witnesses on the infinite state carrier `ℤ`.

**Main declarations**

- `SetRel.IsAltSimulation`, `SetRel.isAltSimulation_def`, `SetRel.isAltSimulation_iff`, `SetRel.IsAltSimulation.step`, `SetRel.isAltSimulation_id`, `SetRel.IsAltSimulation.comp`, `SetRel.IsAltSimulation.union`, `SetRel.isAltSimulation_sUnion`, `SetRel.isAltSimulation_iUnion`.
- `SetRel.IsFullAltSimulation`, `SetRel.isFullAltSimulation_def`, `SetRel.isFullAltSimulation_iff`, `SetRel.IsFullAltSimulation.step`, `SetRel.isFullAltSimulation_id`, `SetRel.IsFullAltSimulation.comp`, `SetRel.AltSimulates`, `SetRel.altSimulates_def`, `SetRel.altSimulates_iff`, `SetRel.AltSimulates.refl`, `SetRel.AltSimulates.trans`.
- `SetRel.IsApproxAltSimulation`, `SetRel.isApproxAltSimulation_def`, `SetRel.isApproxAltSimulation_iff`, `SetRel.IsApproxAltSimulation.dist_le`, `SetRel.IsApproxAltSimulation.step`, `SetRel.isAltSimulation_of_isApproxAltSimulation`, `SetRel.isApproxAltSimulation_id`, `SetRel.IsApproxAltSimulation.comp`, `SetRel.ApproxAltSimulates`, `SetRel.approxAltSimulates_def`, `SetRel.approxAltSimulates_iff`, `SetRel.altSimulates_of_approxAltSimulates`, `SetRel.ApproxAltSimulates.refl`, `SetRel.ApproxAltSimulates.trans`.
- `SetRel.IsClosedLoopRun`, `SetRel.isClosedLoopRun_def`, `SetRel.isClosedLoopRun_iff`, `SetRel.IsClosedLoopRun.step`, `SetRel.IsAltSimulation.exists_refined_controller`, `SetRel.IsAltSimulation.exists_refined_controller_of_map`, `SetRel.IsAltSimulation.exists_product_refined_controller`, `SetRel.IsAltSimulation.exists_closedLoopRun_of_refined`, `SetRel.IsAltSimulation.exists_closedLoopRun_of_product_refined`, `SetRel.IsApproxAltSimulation.exists_refined_controller`, `SetRel.IsApproxAltSimulation.exists_closedLoopRun_of_refined`.
- `SetRel.isAltSimulation_unit_iff_isSimulation_inv`, `SetRel.IsSimulation.isAltSimulation_of_deterministic`.
- `SetRel.exists_nontrivial_approxAltSimulates`, `SetRel.exists_nontrivial_altSimulates`, `SetRel.exists_nontrivial_altSimulates_not_symm`, `SetRel.not_exists_state_refined_controller_of_nonfunctional`.

**Sources**: [Tabuada 2009](https://doi.org/10.1007/978-1-4419-0224-5), *Verification and Control of Hybrid Systems: A Symbolic Approach*; Baier & Katoen 2008, *Principles of Model Checking*; [Alur, Henzinger, Kupferman & Vardi 1998](https://doi.org/10.1007/bfb0055622), *Alternating refinement relations*; [Pola & Tabuada 2009](https://doi.org/10.1137/070698580), *Symbolic Models for Nonlinear Control Systems: Alternating Approximate Bisimulations*


### Labeled Transition Systems, Simulations, and Labeled Bisimulations

`PaperLib.Logic.TransitionSystem.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/Defs.lean) · 59 public theorems · 9 definitions · 550 lines

This module develops action-labeled transition systems directly on Mathlib's binary-relation carrier `SetRel` as action-indexed families `T : A → SetRel P P` over an arbitrary action alphabet $A$ and process state space $P$:

- Enabled initial actions (`SetRel.initActions`), image-finite / finitary transition systems (`SetRel.IsFinitary`), disjoint unions (`SetRel.labeledDisjUnion`), CCS action prefix (`SetRel.prefixRel`), and CCS binary nondeterministic choice (`SetRel.choiceRel`).
- Plain (covariant) simulations (`SetRel.IsSimulation`) and the simulation preorder (`SetRel.Simulates`), together with closure under identity, relational composition, arbitrary unions, greatest-simulation characterization, initial-action monotonicity, and prefix/choice congruence laws.
- Action-labeled bisimulations (`SetRel.IsLabeledBisimulation`) and labeled bisimilarity (`SetRel.LabeledBisimilar`), with closure under converse, composition, unions, and symmetric embedding into the simulation preorder.
- Non-vacuity and separation witnesses on infinite nontrivial carriers.

**Main declarations**

- `SetRel.initActions`, `SetRel.IsFinitary`, `SetRel.labeledDisjUnion`, `SetRel.prefixRel`, `SetRel.choiceRel`: initial-action sets, finitary LTSs, and structural LTS combinators.
- `SetRel.IsSimulation`, `SetRel.Simulates`, `SetRel.isSimulation_id`, `SetRel.IsSimulation.comp`, `SetRel.IsSimulation.union`, `SetRel.isSimulation_sUnion`, `SetRel.isSimulation_iUnion`, `SetRel.Simulates.refl`, `SetRel.Simulates.trans`, `SetRel.isSimulation_simulates`, `SetRel.Simulates.initActions_subset`: plain simulation relations and simulation preorder.
- `SetRel.IsLabeledBisimulation`, `SetRel.LabeledBisimilar`, `SetRel.isLabeledBisimulation_id`, `SetRel.IsLabeledBisimulation.inv`, `SetRel.IsLabeledBisimulation.comp`, `SetRel.LabeledBisimilar.refl`, `SetRel.LabeledBisimilar.symm`, `SetRel.LabeledBisimilar.trans`, `SetRel.LabeledBisimilar.simulates`: labeled bisimulations and bisimilarity.

**Sources**: Milner 1989, *Communication and Concurrency*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*; Baier & Katoen 2008, *Principles of Model Checking*


### Polyadic Internal π-Calculus: α-Equivalence

`PaperLib.Logic.TransitionSystem.InternalPi.AlphaEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/AlphaEquiv.lean) · 40 public theorems · 3 definitions · 635 lines

This module formalizes α-equivalence for processes and name-parametrized abstractions of the polyadic internal π-calculus (πI) via nominal permutations:

- `InternalPi.BindAlpha`: generic binder-equivalence combinator relating list-abstracted processes `(bs₁) P₁` and `(bs₂) P₂` modulo an underlying process relation `R`.
- `InternalPi.Proc.EquivAlpha`: inductive α-equivalence relation `P₁ ≡_α P₂` on processes, proved to be an equivariant equivalence relation preserving structural size (`Proc.size`) and free names (`Proc.fn`), together with fresh-name swap and inversion characterizations.
- `InternalPi.AbsEquivAlpha`: α-equivalence `(xs) P ≡_α (ys) Q` for list-abstracted processes, proved to be an equivariant equivalence preserving arity, duplicate-freeness, structural size, and free names, together with fresh-binder witness characterizations over infinite name types.

**Public declarations** (extracted from source; the module docstring lists none)

`BindAlpha`, `bindAlpha_iff`, `mono`, `length_eq`, `nodup_iff`, `Proc.EquivAlpha`, `size_eq`, `fn_eq`, `perm`, `perm_iff`, `refl`, `symm`, `trans`, `equivalence`, `perm_of_eqOn_fn`, `res_swap_fresh'`, `res_swap_fresh`, `resList`, `nil_iff`, `inp_iff`, `bout_iff`, `rep_iff`, `res_iff`, `par_iff`, `conApp_iff`, `res_iff_exists_fresh`, `AbsEquivAlpha`, `iff`, `length_eq`, `nodup_iff`, `fn_eq`, `size_eq`, `refl`, `of_equivAlpha`, `of_perm_fresh`, `symm`, `trans`, `equivalence_prod`, `perm`, `perm_iff` …

**Sources**: Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*; [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*


### Polyadic Internal π-Calculus: Preorder, Equivalence, and Precongruence

`PaperLib.Logic.TransitionSystem.InternalPi.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/Congruence.lean) · 42 public theorems · 0 definitions · 1,104 lines

This module develops the behavioural preorder, equivalence, inclusion hierarchy, and static-context precongruence theory for the polyadic internal π-calculus (πI) over the Barendregt fresh-binder behavioural relations from `PaperLib.Logic.TransitionSystem.InternalPi.LTS`:

- **Preorder, equivalence, and inclusion hierarchy**: reflexivity, symmetry, transitivity, and inclusions `PiStrongBisim → PiExpands → PiWeakBisim → PiTraceEquiv`, `PiDivWeakBisim → PiWeakBisim`, and `PiContracts` duality, together with weak-transition lifting lemmas for `IsPiWeakBisimulation` and `IsPiExpansion`.
- **Precongruence under static constructors**: precongruence under parallel composition (`par`), name restriction (`res`, `resList`), and static contexts (`StaticCtx.plug`) for all four relations `PiStrongBisim`, `PiExpands`, `PiContracts`, and `PiWeakBisim`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPiWeakBisimulation.tauStar`, `IsPiWeakBisimulation.weakStep`, `IsPiWeakBisimulation.strictWeakStep`, `IsPiWeakBisimulation.weakWordStep`, `IsPiExpansion.tauStar_left`, `IsPiExpansion.strictWeakStep_left`, `IsPiExpansion.optStep_right`, `PiStrongBisim.refl`, `PiStrongBisim.symm`, `PiStrongBisim.trans`, `IsPiStrongBisimulation.isPiExpansion`, `PiStrongBisim.piExpands`, `PiStrongBisim.piContracts`, `IsPiExpansion.isPiWeakBisimulation_union_inv`, `PiExpands.refl`, `PiExpands.piWeakBisim`, `PiExpands.trans`, `PiContracts.refl`, `PiContracts.trans`, `PiContracts.piWeakBisim`, `PiWeakBisim.refl`, `PiWeakBisim.symm`, `PiWeakBisim.trans`, `PiStrongBisim.piWeakBisim`, `PiDivWeakBisim.piWeakBisim`, `PiWeakBisim.piTraceEquiv`, `PiStrongBisim.par`, `PiStrongBisim.res`, `PiStrongBisim.resList`, `PiStrongBisim.staticCtx`, `PiExpands.par`, `PiExpands.res`, `PiExpands.resList`, `PiExpands.staticCtx`, `PiContracts.par`, `PiContracts.res`, `PiContracts.resList`, `PiContracts.staticCtx`, `PiWeakBisim.par`, `PiWeakBisim.res` …

**Sources**: [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*; [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*


### Polyadic Internal π-Calculus: Standard Labeled Transition System and Metatheory

`PaperLib.Logic.TransitionSystem.InternalPi.LTS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/LTS.lean) · 106 public theorems · 22 definitions · 1,321 lines

This module formalizes the standard labeled transition system (LTS) of the polyadic internal π-calculus (πI), together with its core metatheory and Barendregt fresh-binder behavioural relations built on `PaperLib.Logic.Bisimulation.Expansion`:

- `InternalPi.Step`: standard process transitions `P --μ--> P'` enforcing bound-name freshness (bound names of `μ` are pairwise distinct and do not occur free in `P`), with source α-conversion, input/bound-output prefixes, parallel composition, restriction, bound synchronization, replicated input, and constant unfolding.
- `InternalPi.AgentStep`: extension of `Step` to agents (`Proc ⊕ Abs`) via ground abstraction instantiation `(b̃)`, with constructor inversion lemmas and free-name functions `Abs.fn` and `Agent.fn`.
- `InternalPi.procLTS`, `InternalPi.agentLTS`, and Barendregt fresh-binder behavioural relations (`PiStrongBisim`, `PiWeakBisim`, `PiDivWeakBisim`, `PiExpands`, `PiContracts`, `PiTraceEquiv`, `AgentWeakBisim`, `AgentExpands`, `AgentContracts`, `AgentTraceEquiv`).
- Core metatheory: `Step.not_abs`, `Step.isWellFormed`, `Step.fn_action_subset`, `Step.fn_subset`, `Step.perm`/`perm_iff`, `Step.resList`, `Step.exists_fresh_bn`, α-equivalence as a strong bisimulation, equivariance of behavioural relations, and process-to-agent embedding equivalences.
- Structural inversions for all process constructors (`not_nil`, `inp_inv`, `bout_inv`, `rep_inv`, `conApp_inv`, `par_inv`, `res_inv`, `res_inv_of_notMem`, `resList_inv_of_notMem`).
- Subject-polarity and non-interaction invariance (`hasFreeIn_of_inp`, `hasFreeOut_of_bout`, `hasFreeIn_subset`, `hasFreeOut_subset`, `cannotInteractProc_tau`, `cannotInteractProc_tauStar`, `par_tau_of_cannotInteractProc`, `staticCtx_tau_of_cannotInteractCtx`, `tauStar_staticCtx_of_cannotInteractCtx`).

**Public declarations** (extracted from source; the module docstring lists none)

`Step`, `AgentStep`, `inl_iff`, `inr_lam_iff`, `inr_const_iff`, `Abs.fn`, `Abs.fn_lam`, `Abs.fn_const`, `Agent.fn`, `Agent.fn_inl`, `Agent.fn_inr`, `procLTS`, `mem_procLTS_iff`, `agentLTS`, `mem_agentLTS_iff`, `IsPiStrongBisimulation`, `isPiStrongBisimulation_iff`, `PiStrongBisim`, `piStrongBisim_iff`, `IsPiWeakBisimulation`, `isPiWeakBisimulation_iff`, `PiWeakBisim`, `piWeakBisim_iff`, `IsPiDivWeakBisimulation`, `isPiDivWeakBisimulation_iff`, `PiDivWeakBisim`, `piDivWeakBisim_iff`, `IsPiExpansion`, `isPiExpansion_iff`, `PiExpands`, `piExpands_iff`, `PiContracts`, `piContracts_iff`, `PiTraceEquiv`, `piTraceEquiv_iff`, `IsAgentWeakBisimulation`, `isAgentWeakBisimulation_iff`, `AgentWeakBisim`, `agentWeakBisim_iff`, `IsAgentExpansion` …

**Sources**: [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*; [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*


### Polyadic Internal π-Calculus: Output-Prioritised Labeled Transition System

`PaperLib.Logic.TransitionSystem.InternalPi.OutputPrioritised` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/OutputPrioritised.lean) · 91 public theorems · 17 definitions · 973 lines

This module formalizes the output-prioritised labeled transition system for the polyadic internal π-calculus (πI), in which bound input transitions are enabled only when the source process is input-reactive (no silent or bound-output transition is available):

- `InternalPi.IsInputReactive`: predicate asserting that every standard transition of a process is a bound input, together with α-invariance, equivariance, and constructor closure/refutation laws.
- `InternalPi.OpStep`: output-prioritised process transitions `P --μ-->_op P'`, restricting `InternalPi.Step` to silent actions, bound outputs, or transitions from input-reactive sources, with action-kind characterizations, α-invariance, and permutation equivariance.
- `InternalPi.OpAgentStep`: lifting of `OpStep` to agents (`Proc ⊕ Abs`) with ground abstraction instantiation, constructor inversions, and inclusion into `InternalPi.AgentStep`.
- `InternalPi.opProcLTS`, `InternalPi.opAgentLTS`, and Barendregt fresh-binder behavioural relations (`IsPiOpWeakBisimulation`, `PiOpWeakBisim`, `IsPiOpExpansion`, `PiOpExpands`, `PiOpContracts`, `PiOpTraceEquiv`, `IsAgentOpWeakBisimulation`, `AgentOpWeakBisim`, `IsAgentOpExpansion`, `AgentOpExpands`, `AgentOpContracts`, `AgentOpTraceEquiv`), together with reflexivity, symmetry, α-preservation, equivariance, agent-embedding equivalence, and positive/negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsInputReactive`, `isInputReactive_iff`, `equivAlpha`, `perm`, `perm_iff`, `nil`, `inp`, `rep`, `not_bout`, `par`, `res`, `OpStep`, `opStep_iff`, `toStep`, `of_inputReactive`, `of_output`, `of_tau`, `tau_iff`, `bout_iff`, `inp_iff`, `alpha`, `perm`, `perm_iff`, `not_abs`, `OpAgentStep`, `inl_iff`, `inr_lam_iff`, `inr_const_iff`, `toAgentStep`, `opProcLTS`, `mem_opProcLTS_iff`, `opAgentLTS`, `mem_opAgentLTS_iff`, `IsPiOpWeakBisimulation`, `isPiOpWeakBisimulation_iff`, `PiOpWeakBisim`, `piOpWeakBisim_iff`, `IsPiOpExpansion`, `isPiOpExpansion_iff`, `PiOpExpands` …

**Sources**: Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*; Milner 1989, *Communication and Concurrency*


### Polyadic Internal π-Calculus: Nested Static Contexts and Semantic Non-Interaction

`PaperLib.Logic.TransitionSystem.InternalPi.SemanticInteraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/SemanticInteraction.lean) · 91 public theorems · 13 definitions · 1,476 lines

This module develops nested static contexts and semantic input/output reachability and non-interaction predicates for the polyadic internal π-calculus (πI):

- **Nested static contexts**: `NestedStaticCtx` with plugging (`plug`), composition (`comp`), embedding of `StaticCtx` (`ofStaticCtx`), permutation (`perm`), free names (`fn`), hole-enclosing restriction names (`resNames`), all bound restriction names (`boundNames`), α-congruence, and precongruence under `PiStrongBisim`, `PiExpands`, `PiContracts`, and `PiWeakBisim`.
- **Semantic non-interaction and transition decomposition**: `StepPath`, `CanReachIn`, `CanReachOut`, `SemCannotInteractProc`, and `SemCannotInteractNestedCtx` with weak-bisimulation invariance, composition, and transition decomposition for silent and visible steps.

**Public declarations** (extracted from source; the module docstring lists none)

`NestedStaticCtx`, `plug`, `plug_hole`, `plug_parL`, `plug_res`, `comp`, `comp_hole_left`, `comp_parL`, `comp_res`, `comp_hole_right`, `plug_comp`, `ofStaticCtx`, `plug_ofStaticCtx`, `perm`, `perm_hole`, `perm_parL`, `perm_res`, `plug_perm`, `fn`, `fn_hole`, `fn_parL`, `fn_res`, `resNames`, `resNames_hole`, `resNames_parL`, `resNames_res`, `boundNames`, `boundNames_hole`, `boundNames_parL`, `boundNames_res`, `fn_plug`, `plug_equivAlpha`, `PiStrongBisim.nestedStaticCtx`, `PiExpands.nestedStaticCtx`, `PiContracts.nestedStaticCtx`, `PiWeakBisim.nestedStaticCtx`, `StepPath`, `nil_iff`, `cons_iff`, `trans` …

**Sources**: [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*; [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*


### Polyadic Internal π-Calculus: Static Contexts, Polarities, and Non-Interaction

`PaperLib.Logic.TransitionSystem.InternalPi.StaticContext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/StaticContext.lean) · 88 public theorems · 10 definitions · 792 lines

This module formalizes static process contexts, free input/output subject polarities, and non-interaction predicates for the polyadic internal π-calculus (πI):

- `InternalPi.StaticCtx`: static contexts `(ν resNames)(proc | [·])` with plugging (`plug`), identity (`id`), composition (`comp`), nominal permutation (`perm`), and free names (`fn`), together with equivariance, free-name, and α-congruence laws.
- `InternalPi.HasFreeIn`, `InternalPi.HasFreeOut`: inductive predicates recording when a name occurs free in input or output subject position in a process (including through constant unfolding), proved to be contained in `Proc.fn`, equivariant, invariant under α-equivalence, and stable across α-equivalent constant unfoldings under closed constant environments.
- `InternalPi.CannotInteractProc`, `InternalPi.CannotInteractCtx`: non-interaction predicates for processes and static contexts, with symmetry, composition, restriction monotonicity, disjoint-support criteria, equivariance, and α-invariance.

**Public declarations** (extracted from source; the module docstring lists none)

`StaticCtx`, `plug`, `plug_def`, `id`, `id_resNames`, `id_proc`, `comp`, `comp_resNames`, `comp_proc`, `perm`, `perm_resNames`, `perm_proc`, `fn`, `fn_def`, `fn_id`, `fn_perm`, `fn_comp`, `fn_comp_subset`, `plug_id`, `plug_perm`, `fn_plug`, `perm_one`, `perm_mul`, `perm_inv_perm`, `perm_perm_inv`, `perm_id`, `perm_comp`, `plug_equivAlpha`, `plug_equivAlpha_congr`, `HasFreeIn`, `HasFreeOut`, `nil_iff`, `inp_iff`, `bout_iff`, `res_iff`, `resList_iff`, `par_iff`, `rep_iff`, `conApp_iff`, `plug_iff` …

**Sources**: [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*; [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*


### Polyadic Internal π-Calculus: Structural Laws and Strict Inclusion

`PaperLib.Logic.TransitionSystem.InternalPi.StructuralLaws` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/StructuralLaws.lean) · 10 public theorems · 0 definitions · 1,229 lines

This module establishes the structural strong bisimilarities and strict inclusion separating expansion from weak bisimilarity in the polyadic internal π-calculus (πI):

- **Structural strong bisimilarities**: monoid laws for parallel composition (`par_nil_left`, `par_nil_right`, `par_comm`, `par_assoc`), restriction laws (`res_nil`, `res_swap`, `res_unused`), and scope extrusion (`res_par_left`, `res_par_right`).
- **Strict inclusion**: explicit counterexample `exists_piWeakBisim_not_piExpands` separating `PiExpands` from `PiWeakBisim`.

**Public declarations** (extracted from source; the module docstring lists none)

`PiStrongBisim.par_nil_left`, `PiStrongBisim.par_nil_right`, `PiStrongBisim.par_comm`, `PiStrongBisim.res_nil`, `PiStrongBisim.res_swap`, `PiStrongBisim.res_par_left`, `PiStrongBisim.res_par_right`, `PiStrongBisim.res_unused`, `PiStrongBisim.par_assoc`, `exists_piWeakBisim_not_piExpands`

**Sources**: [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*; [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*


### Polyadic Internal π-Calculus: Actions, Traces, Processes, and Environments

`PaperLib.Logic.TransitionSystem.InternalPi.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/Syntax.lean) · 157 public theorems · 27 definitions · 868 lines

This module formalizes the core syntactic objects of the polyadic internal π-calculus (πI), in which all output actions are bound and tuples of names are exchanged in communication steps:

- `InternalPi.Action`: labeled transition actions (silent `τ`, bound input `a(b̃)`, bound output `ā(b̃)`, and abstraction instantiation `(b̃)`), with bound/free names, complement, permutation, and bound-name well-formedness `Action.IsWellFormed`.
- `InternalPi.Trace`: finite sequences of actions, with bound/free names, visibility (`Trace.IsVisible`), and bound-name freshness `Trace.IsWellFormed` across prefixes and state free names.
- `InternalPi.Proc`, `InternalPi.Abs`, `InternalPi.Agent`, `InternalPi.ConstDef`, `InternalPi.ConstEnv`: normalized processes, abstractions, agents, and constant environments, with `Proc.resList`, `Proc.fn`, `Proc.size`, `Proc.perm`, and `ConstEnv.IsClosed`.
- Fresh-name list and support-fixing permutation existence lemmas over infinite name types.

**Public declarations** (extracted from source; the module docstring lists none)

`Action`, `isVisible`, `isVisible_iff`, `isVisible_tau`, `isVisible_inp`, `isVisible_bout`, `isVisible_abs`, `isInput`, `isInput_iff`, `isInput_tau`, `isInput_inp`, `isInput_bout`, `isInput_abs`, `isOutput`, `isOutput_iff`, `isOutput_tau`, `isOutput_inp`, `isOutput_bout`, `isOutput_abs`, `isIO`, `isIO_iff`, `isIO_tau`, `isIO_inp`, `isIO_bout`, `isIO_abs`, `isIO.isVisible`, `bn`, `bn_tau`, `bn_inp`, `bn_bout`, `bn_abs`, `fn`, `fn_tau`, `fn_inp`, `fn_bout`, `fn_abs`, `names`, `names_def`, `names_tau`, `names_inp` …

**Sources**: [Sangiorgi 1996](https://doi.org/10.1016/0304-3975(96)00075-8), *pi-calculus, internal mobility, and agent-passing calculi*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*


### Polyadic Internal π-Calculus: Bisimulation Up-To Techniques

`PaperLib.Logic.TransitionSystem.InternalPi.UpTo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/UpTo.lean) · 17 public theorems · 4 definitions · 873 lines

This module develops two coinductive up-to proof techniques for fresh-binder weak bisimilarity (`InternalPi.PiWeakBisim`) in the polyadic internal π-calculus (πI):

- **Bisimulation up-to context and up-to expansion (`InternalPi.IsPiBisimUpToContextExpansion`)**: Sangiorgi's up-to static context and up-to contraction (`PiContracts`) technique, proving multi-step lifting along well-formed transition paths (`StepSeqWellFormed`, `IsPiBisimUpToContextExpansion.step_seq`, `IsPiBisimUpToContextExpansion.step_seq_of_staticCtx`), soundness (`IsPiBisimUpToContextExpansion.subset_piWeakBisim`), and inclusion of fresh-binder strong bisimulations (`IsPiStrongBisimulation.isPiBisimUpToContextExpansion`).
- **Bisimulation up-to weak bisimilarity (`InternalPi.IsPiBisimUpToWeakBisim`)**: Milner's up-to weak bisimilarity technique (`PiWeakBisim`), proving soundness (`IsPiBisimUpToWeakBisim.subset_piWeakBisim`) and inclusion of fresh-binder weak bisimulations (`IsPiWeakBisimulation.isPiBisimUpToWeakBisim`).

**Public declarations** (extracted from source; the module docstring lists none)

`StepSeqWellFormed`, `stepSeqWellFormed_nil`, `stepSeqWellFormed_cons`, `StepSeqWellFormed.mono`, `Trace.IsWellFormed.stepSeqWellFormed`, `IsPiBisimUpToContextExpansion`, `isPiBisimUpToContextExpansion_iff`, `IsPiStrongBisimulation.isPiBisimUpToContextExpansion`, `IsPiBisimUpToContextExpansion.step_seq`, `IsPiBisimUpToContextExpansion.step_seq_of_staticCtx`, `IsPiBisimUpToContextExpansion.subset_piWeakBisim`, `IsPiBisimUpToContextExpansion.piWeakBisim`, `IsPiBisimUpToWeakBisim`, `isPiBisimUpToWeakBisim_iff`, `IsPiWeakBisimulation.isPiBisimUpToWeakBisim`, `IsPiBisimUpToWeakBisim.subset_piWeakBisim`, `IsPiBisimUpToWeakBisim.piWeakBisim`

**Sources**: [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*; Milner 1989, *Communication and Concurrency*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*


### Polyadic Internal π-Calculus: Up-To Context and `(contr, ≈)` with Non-Interaction

`PaperLib.Logic.TransitionSystem.InternalPi.UpToContext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/InternalPi/UpToContext.lean) · 9 public theorems · 1 definitions · 926 lines

This module formalizes the repaired bisimulation up-to static context and up-to `(contr, ≈)` technique with syntactic non-interaction (`InternalPi.IsPiBisimUpToContextExpansionWeakBisim`) for fresh-binder weak bisimilarity (`InternalPi.PiWeakBisim`) in the polyadic internal π-calculus (πI):

- **Definition (`InternalPi.IsPiBisimUpToContextExpansionWeakBisim`)**: silent transitions are closed up to contraction (`PiContracts`) and visible transitions up to weak bisimilarity (`PiWeakBisim`), with both clauses requiring syntactic static-context non-interaction `CannotInteractCtx env C P' ∧ CannotInteractCtx env C Q'` on the target hole-fillers `P', Q'`.
- **Strong bisimulation inclusion**: `InternalPi.IsPiStrongBisimulation.isPiBisimUpToContextExpansionWeakBisim`.
- **Closure under silent reductions and visible transitions**: `InternalPi.IsPiBisimUpToContextExpansionWeakBisim.tauStar_closed`, `InternalPi.IsPiBisimUpToContextExpansionWeakBisim.tauStar_of_staticCtx`, `InternalPi.IsPiBisimUpToContextExpansionWeakBisim.visible_closed`, and `InternalPi.IsPiBisimUpToContextExpansionWeakBisim.visible_of_staticCtx`.
- **Soundness**: `InternalPi.IsPiBisimUpToContextExpansionWeakBisim.subset_piWeakBisim` and `InternalPi.IsPiBisimUpToContextExpansionWeakBisim.piWeakBisim`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPiBisimUpToContextExpansionWeakBisim`, `isPiBisimUpToContextExpansionWeakBisim_iff`, `IsPiStrongBisimulation.isPiBisimUpToContextExpansionWeakBisim`, `IsPiBisimUpToContextExpansionWeakBisim.tauStar_closed`, `IsPiBisimUpToContextExpansionWeakBisim.tauStar_of_staticCtx`, `IsPiBisimUpToContextExpansionWeakBisim.visible_closed`, `IsPiBisimUpToContextExpansionWeakBisim.visible_of_staticCtx`, `IsPiBisimUpToContextExpansionWeakBisim.subset_piWeakBisim`, `IsPiBisimUpToContextExpansionWeakBisim.piWeakBisim`

**Sources**: [Sangiorgi 1998](https://doi.org/10.1017/s0960129598002527), *On the bisimulation proof method*; Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*; Sangiorgi & Walker 2001, *The pi-calculus: A Theory of Mobile Processes*


### Regular Safety Properties, Product Transition Systems, and Reachability

`PaperLib.Logic.TransitionSystem.RegularSafety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/RegularSafety.lean) · 100 public theorems · 27 definitions · 1,421 lines

This module develops state- and action-labeled transition systems (`LabelledTS`), finite paths and traces, synchronous products with nondeterministic finite automata (`LabelledTS.prodNFA`), reachability reduction for regular safety verification, two-state invariant-violation automata (`NFA.invariantViolation`, `NFA.invariantFirstViolation`) with propositional LTL state invariants (`LTL.Formula.always`), and a sound and complete computable finite-state forward depth-first search (`LabelledTS.dfsFindPath`).

**Main declarations**

- `LabelledTS`, `LabelledTS.Path`, `LabelledTS.Path.trace`, `LabelledTS.Path.states`, `LabelledTS.Path.append`, `LabelledTS.Path.take`, `LabelledTS.tracesFin`, `LabelledTS.Reachable`.
- `LabelledTS.prodNFA`, `LabelledTS.prodNFAPathEquiv`, `LabelledTS.prodNFA_path_iff`, `LabelledTS.exists_prodNFA_path_iff`, `LabelledTS.prodNFA_reachable_iff`, `LabelledTS.exists_trace_mem_accepts_iff_reachable_accept`, `LabelledTS.disjoint_tracesFin_accepts_iff`.
- `NFA.invariantViolation`, `NFA.mem_accepts_invariantViolation_iff`, `NFA.invariantFirstViolation`, `NFA.mem_accepts_invariantFirstViolation_iff`, `LabelledTS.exists_trace_mem_invariantFirstViolation_iff`.
- `LTL.Formula.IsStateFormula`, `LTL.Formula.IsStateFormula.satisfiesSet_iff`, `LTL.Formula.IsStateFormula.satisfiesSet_always_iff`, `LTL.Formula.IsStateFormula.forall_concat_not_satisfiesSet_always_iff`, `LabelledTS.IsInfRun`, `LabelledTS.IsInfRun.satisfiesSet_always_of_disjoint_invariantViolation`, `LabelledTS.forall_isInfRun_satisfiesSet_always_iff`.
- `LabelledTS.dfsFindPath`, `LabelledTS.dfsFindPath_sound`, `LabelledTS.dfsFindPath_sound_of_target_false`, `LabelledTS.dfsFindPath_complete`, `LabelledTS.dfsFindPath_isSome_iff`, `LabelledTS.dfsFindPath_eq_none_iff`, `LabelledTS.prodInvariantSucc`, `LabelledTS.mem_prodInvariantSucc_iff`, `LabelledTS.prodInvariantInits`, `LabelledTS.mem_prodInvariantInits_iff`, `LabelledTS.dfsFindPath_prodInvariant_sound`, `LabelledTS.dfsFindPath_prodInvariant_eq_none_iff`.

**Sources**: Baier & Katoen 2008, *Principles of Model Checking*


### Infinitary Simulation Logic and Extended Simulation Logic

`PaperLib.Logic.TransitionSystem.SimulationLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TransitionSystem/SimulationLogic.lean) · 54 public theorems · 15 definitions · 544 lines

This module formalizes the positive infinitary modal simulation logic $\mathcal{L}_S$ (`SimFormula`) and its extended variant $\bar{\mathcal{L}}_S$ (`ExtSimFormula`) with $\bot$ and arbitrary disjunctions over an action alphabet $A$, interpreted on action-labeled transition systems `T : A → SetRel P P`:

- Syntax, Tarskian satisfaction (`SimFormula.Satisfies`, `ExtSimFormula.Satisfies`), truth sets, satisfied-formula theories (`satisfiedFormulas`), and logical preorders (`SimFormula.SimPreorder`, `ExtSimFormula.ExtSimPreorder`).
- Embedding `SimFormula.toExtSimFormula` ($\mathcal{L}_S \hookrightarrow \bar{\mathcal{L}}_S$), modal-disjunction distribution ($\langle a \rangle \bigvee_{i \in I} \varphi_i \equiv \bigvee_{i \in I} \langle a \rangle \varphi_i$), and equivalence of the induced logical preorders.
- Soundness and completeness (Hennessy–Milner characterization without finitary assumptions) for both $\mathcal{L}_S$ and $\bar{\mathcal{L}}_S$: $p \lesssim_S q \iff p \preceq_S q$ (`SetRel.simulates_iff_simPreorder`, `SetRel.simulates_iff_extSimPreorder`).
- Finitary fragment `FinSimFormula` ($\top$, $\varphi \land \psi$, $\langle a \rangle \varphi$) and characterization `SetRel.IsFinitary.simulates_iff_finSimPreorder` for finitary target LTSs.

**Main declarations**

- `SimFormula`, `SimFormula.Satisfies`, `SimFormula.truthSet`, `SimFormula.satisfiedFormulas`, `SimFormula.SimPreorder`: positive infinitary simulation logic $\mathcal{L}_S$.
- `ExtSimFormula`, `ExtSimFormula.Satisfies`, `ExtSimFormula.truthSet`, `ExtSimFormula.satisfiedFormulas`, `ExtSimFormula.ExtSimPreorder`, `SimFormula.toExtSimFormula`, `ExtSimFormula.satisfies_dia_disj_iff`: extended simulation logic $\bar{\mathcal{L}}_S$ with falsum and arbitrary disjunctions.
- `SetRel.Simulates.simPreorder`, `SimFormula.isSimulation_simPreorder`, `SetRel.simulates_iff_simPreorder`, `SetRel.Simulates.extSimPreorder`, `ExtSimFormula.isSimulation_extSimPreorder`, `SetRel.simulates_iff_extSimPreorder`, `ExtSimFormula.extSimPreorder_iff_simPreorder`: soundness and completeness theorems.
- `FinSimFormula`, `FinSimFormula.Satisfies`, `FinSimFormula.FinSimPreorder`, `SetRel.IsFinitary.simulates_iff_finSimPreorder`: finitary simulation logic characterization.

**Sources**: Sangiorgi 2012, *Introduction to Bisimulation and Coinduction*; Stirling 2001, *Modal and Temporal Properties of Processes*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Hennessy & Milner 1985](https://doi.org/10.1145/2455.2460), *Algebraic laws for nondeterminism and concurrency*


