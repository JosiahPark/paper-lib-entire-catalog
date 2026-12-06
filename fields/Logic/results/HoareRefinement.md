# Hoare Refinement

Area `PaperLib.Logic.HoareRefinement` of DeepMind's PaperLib: 2 modules, 94 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GuardedCommand` | 43 | Guarded Command Language, Operational Semantics, and Total-Correctness Hoare Logic |
| `Refinement` | 51 | Correctness-by-Construction Refinement Calculus and Block Contracts |

### Guarded Command Language, Operational Semantics, and Total-Correctness Hoare Logic

`PaperLib.Logic.HoareRefinement.GuardedCommand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/HoareRefinement/GuardedCommand.lean) · 43 public theorems · 12 definitions · 739 lines

Flags: 2 formalization caveats

Defines Dijkstra's Guarded Command Language (GCL) extended with named specification blocks and procedure calls over an arbitrary state space `State`, together with big-step operational semantics, dynamic-logic diamond modalities, and total-correctness weakest preconditions.

**Main declarations**

- `HoareRefinement.Contract`, `HoareRefinement.MethodSpec`: pre- and postcondition contracts and sound operational method specifications over `State`.
- `HoareRefinement.Stmt`: GCL statements (`hole`, `skip`, `assign`, `seq`, `cond`, `loop`, `block`, `call`), variable-update helper `HoareRefinement.Stmt.varAssign`, and concreteness predicates `HoareRefinement.Stmt.IsConcrete` and `HoareRefinement.Stmt.IsHoleFree`.
- `HoareRefinement.BigStep`, `HoareRefinement.Diamond`: big-step terminating operational semantics and total-correctness dynamic-logic diamond modality `⟨S⟩ Q`.
- `HoareRefinement.WpHom`, `HoareRefinement.Wp`, `HoareRefinement.HoareValid`: Knaster--Tarski inductive loop weakest precondition, monotone weakest-precondition semantics, and total-correctness Hoare triple validity `{P} S {Q}`, with monotonicity (`HoareRefinement.Wp.mono`), soundness relative to operational execution (`HoareRefinement.hoareValid_imp_diamond`), and equivalence on deterministic statements (`HoareRefinement.diamond_iff_hoareValid_of_det`).

**Literature-linked results**

- *theorem, close match* — Defines Guarded Command Language syntax with abstract holes and contract blocks, big-step operational semantics, dynamic-logic diamond modality, and Knaster-Tarski total-correctness weakest preconditions (totalized to False on unrefined hole statements). (13 declarations; Apt & Olderog 2019; Abramsky, Gabbay & Maibaum 1994; Cousot & Cousot 1979)
- *theorem, close match* — Proves unfolding and induction principles for inductive loop weakest preconditions, monotonicity of Wp, big-step soundness of total-correctness Hoare triples, and equivalence with diamond validity on deterministic programs. (8 declarations; Apt & Olderog 2019; Wang 1976; Cousot & Cousot 1979)

**Sources**: Abramsky, Gabbay & Maibaum 1994, *Handbook of logic in computer science. Vol. 3: Semantic structures*; [Apt & Olderog 2019](https://doi.org/10.1007/s00165-019-00501-3), *Fifty years of Hoare’s logic*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Cousot & Cousot 1979, *Constructive Versions of Tarski's Fixed Point Theorems*; [Wang 1976](https://doi.org/10.1007/bf01940782), *An axiomatic basis for proving total correctness of goto-programs*


### Correctness-by-Construction Refinement Calculus and Block Contracts

`PaperLib.Logic.HoareRefinement.Refinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/HoareRefinement/Refinement.lean) · 51 public theorems · 7 definitions · 1,004 lines

Formalizes the eight classic Correctness-by-Construction (CbC) refinement rules (Skip, Assignment, Composition, Selection, Repetition, Weaken Precondition, Strengthen Postcondition, and Method Call) together with the CbC-Block refinement rules (Block-Introduction and Block-Instantiation), recursive block expansion, complete derivation trees, soundness theorems, an intended-domain derivation witness over integer variable states, and a loop-variant sharpness counterexample.

**Main declarations**

- `HoareRefinement.Wp.conj`: conjunction preservation for total-correctness weakest preconditions across all GCL statements.
- `HoareRefinement.hoareValid_skip_iff`, `HoareRefinement.hoareValid_assign_iff`, `HoareRefinement.hoareValid_varAssign_iff`, `HoareRefinement.hoareValid_seq_iff`, `HoareRefinement.hoareValid_cond_iff`, `HoareRefinement.hoareValid_loop_of_invariant`, `HoareRefinement.hoareValid_loop_iff_of_det`, `HoareRefinement.hoareValid_weakenPre`, `HoareRefinement.hoareValid_strengthenPost`, `HoareRefinement.hoareValid_call_iff`, `HoareRefinement.ProcSpec`, `HoareRefinement.hoareValid_procCall_iff`: soundness and exact characterization theorems for all eight classic CbC refinement rules.
- `HoareRefinement.hoareValid_block_iff`, `HoareRefinement.hoareValid_of_blockIntro`, `HoareRefinement.hoareValid_of_blockIntro_unary`, `HoareRefinement.hoareValid_of_blockInst`, `HoareRefinement.hoareValid_of_blockInst_unary`: soundness of Block-Introduction and Block-Instantiation.
- `HoareRefinement.Stmt.BlocksSatisfy`, `HoareRefinement.Stmt.substBlock`, `HoareRefinement.Stmt.substBlock_sound`, `HoareRefinement.Stmt.expandBlocks`, `HoareRefinement.Stmt.expandBlocks_isConcrete`, `HoareRefinement.Stmt.expandBlocks_sound`: occurrence-scoped recursive block instantiation and expansion soundness.
- `HoareRefinement.CbCDerivation`, `HoareRefinement.CbCDerivation.isConcrete`, `HoareRefinement.CbCDerivation.sound`, `HoareRefinement.CbCDerivation.diamond`: inductive stepwise CbC and CbC-Block derivation trees and end-to-end correctness by construction.
- `HoareRefinement.intSwapDerivation_sound`, `HoareRefinement.not_loop_valid_without_variant`: concrete intended-domain derivation over `String → Int` and loop-variant sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Defines parameterized procedure contracts, block expansion and instantiation operators, and inductive Correctness-by-Construction (CbC and CbC-Block) derivation trees. (6 declarations; Apt & Olderog 2019; Abramsky, Gabbay & Maibaum 1994)
- *theorem, close match* — Proves conjunction distribution of Wp, characterizations and soundness of all eight classic CbC rules and block contract rules, end-to-end soundness of CbC derivations, and sharpness of loop variants. (19 declarations; Apt & Olderog 2019; Wang 1976)

**Sources**: Abramsky, Gabbay & Maibaum 1994, *Handbook of logic in computer science. Vol. 3: Semantic structures*; [Apt & Olderog 2019](https://doi.org/10.1007/s00165-019-00501-3), *Fifty years of Hoare’s logic*; [Wang 1976](https://doi.org/10.1007/bf01940782), *An axiomatic basis for proving total correctness of goto-programs*


