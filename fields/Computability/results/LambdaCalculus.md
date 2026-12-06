# Lambda Calculus

Area `PaperLib.Computability.LambdaCalculus` of DeepMind's PaperLib: 42 modules, 3,456 public theorems, 690 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbstractMachine` | 62 | Abstract Machines, Labelled Execution Runs, and Simulation Distillation |
| `Basic` | 225 | Untyped $\lambda$-Calculus: De Bruijn Syntax, Reduction, and Church Arithmetic |
| `CallByValue` | 98 | Untyped Call-by-Value Lambda Calculus: Syntax and Alpha-Equivalence |
| `CallByValue/Reduction` | 62 | Untyped Call-by-Value Lambda Calculus: Substitution and Operational Semantics |
| `ConcurrentGV/Conf` | 109 | Concurrent GV Markers, Buffered Messages, Configurations, and Structural Congruence |
| `ConcurrentGV/ConfStep` | 3 | Concurrent GV Configuration Reduction Semantics |
| `ConcurrentGV/Subst` | 52 | Concurrent GV Fresh Names, Alpha-Equivalence, and Capture-Avoiding Substitution |
| `ConcurrentGV/Term` | 75 | Concurrent GV Terms, Size, Free Names, and Permutations |
| `ConcurrentGV/TermStep` | 62 | Concurrent GV Reduction Contexts, Structural Congruence, and Term Reduction |
| `ConcurrentGV/Translation` | 100 | Translation from Concurrent GV to APCP |
| `ConcurrentGV/Types` | 8 | Concurrent GV Value and Session Types |
| `ConcurrentGV/Typing` | 57 | Concurrent GV Linear Typing Environments, Term, Buffer, and Configuration Typing |
| `ConfluenceNormalization/TakahashiChurchRosserTaitSN` | 140 | Takahashi's Church–Rosser Theorem, Standardization, and Tait Strong Normalization |
| `EnfBisimulation` | 60 | Eager Normal-Form Bisimulation for Call-by-Value Lambda Calculus |
| `IdealizedParallelAlgol/Operational` | 46 | Operational Semantics, Subject Reduction, and Observational Equivalence |
| `IdealizedParallelAlgol/Syntax` | 175 | Syntax, Fragments, Substitution, and Contexts for Idealized Parallel Algol |
| `IdealizedParallelAlgol/Typing` | 48 | Type System, Metatheory, and Typed Contexts for Idealized Parallel Algol |
| `IntersectionType` | 62 | Non-Idempotent Intersection Types, Multiset Typing Environments, and Triple Lexicographic Order |
| `LambdaRho` | 102 | Untyped Call-by-Value Lambda Calculus with Local Higher-Order Store ($\lambda_\rho$) |
| `LinearSubstitutionContextVars` | 160 | Context Embeddings, Free-Variable Bounds, and Value Preservation in the LSC |
| `LinearSubstitutionContexts` | 231 | Evaluation and Structural Contexts for the Linear Substitution Calculus |
| `LinearSubstitutionSyntax` | 97 | Nominal Syntax and α-Equivalence for the Linear Substitution Calculus |
| `LinearSubstitutionTerm` | 122 | α-Equivalence Classes of Linear Substitution Calculus Terms |
| `MultiTypes` | 61 | Non-Idempotent Intersection Types (Multi Types) |
| `NodeReplication/AlphaSubst` | 39 | $\alpha$-Equivalence, Substitution Laws, and Context Invariance for Node Replication |
| `NodeReplication/Reduction` | 135 | Reduction Relations, Cut Measures, Grammars, and Strategies for Node Replication |
| `NodeReplication/Syntax` | 244 | Syntax, Substitution, Contexts, and Levels for the Node Replication Calculus |
| `NodeReplication/Typing` | 81 | Quantitative Intersection Type System for the Node Replication Calculus |
| `PartrecDefinability` | 95 | Lambda-Definability of Partial Recursive Functions |
| `SillyAbstractMachine` | 69 | The Silly Milner Abstract Machine (Silly MAM) |
| `SillyMachineImpl` | 6 | Implementation Theorems and Structural-Reduction Sharpness for the Silly MAM |
| `SillyMultiTypes` | 52 | Silly Multi Type System for the Weak Silly Substitution Calculus |
| `SillyStrategy` | 202 | Call-by-Silly Strategy |
| `SillyStrategyDiamond` | 11 | Call-by-Silly Strategy: Answer Normalization and GC Diamond Property |
| `SillyStrategyMaximality` | 4 | Normalization and Maximality of the Call-by-Silly Strategy |
| `SillyStrategyPostponement` | 9 | Call-by-Silly Strategy: Backward Deformation and Linear GC Postponement |
| `SillyStructuralBisim` | 35 | Strong Bisimulation for Structural Reductions of the Weak Silly Calculus |
| `SillyStructuralReduction` | 90 | Structural Reductions for the Weak Silly Calculus |
| `TightMultiTypes` | 13 | Tight Multi Types, Tight Subject Reduction, and Tight Correctness for Call-by-Silly |
| `WeakSillyCalculus` | 129 | Weak Silly Substitution Calculus: Rewriting, Normal Forms, and Local Termination |
| `WeakSillyConfluence` | 9 | Diamond Properties and Local Confluence for the Weak Silly Calculus |
| `WeakSillyPostponement` | 16 | Garbage Collection Postponement and Confluence for the Weak Silly Calculus |

### Abstract Machines, Labelled Execution Runs, and Simulation Distillation

`PaperLib.Computability.LambdaCalculus.AbstractMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/AbstractMachine.lean) · 62 public theorems · 15 definitions · 697 lines

This module develops an abstract, universe-polymorphic framework for labelled abstract machines executing programs (`Code : Type u`) over configurations (`State : Type v`) via transition labels (`Label : Type w`) partitioned into principal (computational) and search (structural/administrative) steps:

1. **Abstract machine specification (`AbstractMachine`)**: transition relation `step : Label → State → State → Prop`, principal-label classifier `isPrincipal : Label → Bool`, initial-state relation `init : Code → State → Prop`, and readback map `readback : State → Code` satisfying the readback consistency invariant `init c s → readback s = c`.
2. **Step classification, reachability, and finality (`anyStep`, `principalStep`, `searchStep`, `IsInitial`, `IsReachableFrom`, `IsReachable`, `IsFinal`)**: unlabelled single-step reduction, principal and search subrelations, initial configurations, reachability from a code or from arbitrary initial codes, and finality as `Relation.IsNormalForm M.anyStep`.
3. **Proof-relevant execution runs (`AbstractMachine.Run`)**: inductive transition sequences from `s₁` to `s₂`, path concatenation `append`, total length `length`, principal and search step counters `principalCount` and `searchCount` with `principalCount + searchCount = length`, decidable label multiplicities `labelCount`, embeddings into `Relation.ReflTransGen` and `Relation.NStep`, and endpoint reachability preservation.
4. **Abstract distillation / simulation theorem (`Run.exists_nStep_of_reachable`, `Run.exists_nStep_of_init`, `Run.exists_reflTransGen_of_init`)**: whenever principal steps from reachable states simulate a calculus relation `calcStep` up to a reflexive, transitive structural equivalence `streq` that simulates `calcStep`, while reachable search steps preserve `readback`, every run from an initial state for `c` distills into an `r.principalCount`-step `calcStep`-derivation from `c` up to `streq`.
5. **Non-vacuity witnesses**: concrete machine witnessing both principal and search transitions reaching a final state, together with an explicit unreachable state witness.

**Main declarations**

- `AbstractMachine`: universe-polymorphic structure for labelled abstract machines with principal and search transitions, initialization, and readback.
- `AbstractMachine.anyStep`, `AbstractMachine.principalStep`, `AbstractMachine.searchStep`: unlabelled, principal, and search transition relations.
- `AbstractMachine.IsInitial`, `AbstractMachine.IsReachableFrom`, `AbstractMachine.IsReachable`, `AbstractMachine.IsFinal`: initiality, reachability, and finality predicates.
- `AbstractMachine.Run`, `AbstractMachine.Run.length`, `AbstractMachine.Run.append`, `AbstractMachine.Run.principalCount`, `AbstractMachine.Run.searchCount`, `AbstractMachine.Run.labelCount`, `AbstractMachine.Run.principalCount_add_searchCount`, `AbstractMachine.Run.toReflTransGen`, `AbstractMachine.Run.toNStep`, `AbstractMachine.Run.isReachable_end`, `AbstractMachine.Run.isReachableFrom_end`: proof-relevant execution runs and quantitative step counters.
- `AbstractMachine.Run.exists_nStep_of_reachable`, `AbstractMachine.Run.exists_nStep_of_init`, `AbstractMachine.Run.exists_reflTransGen_of_init`: abstract simulation / distillation theorems.
- `AbstractMachine.exists_run_to_isFinal`, `AbstractMachine.exists_not_isReachable`: positive and negative non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Step-count decomposition and reachability-run simulation theorems in the abstract machine distillation methodology. (4 declarations; Accattoli, Barenbaum & Mazza 2014)

**Sources**: [Accattoli, Barenbaum & Mazza 2014](https://arxiv.org/abs/1406.2370), *Distilling Abstract Machines (Long Version)*; [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*


### Untyped $\lambda$-Calculus: De Bruijn Syntax, Reduction, and Church Arithmetic

`PaperLib.Computability.LambdaCalculus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/Basic.lean) · 225 public theorems · 38 definitions · 1,422 lines

This module develops the untyped $\lambda$-calculus in nameless de Bruijn representation on `LambdaCalculus.Term` under standard Lean axioms, together with variable closedness (`LambdaCalculus.Term.ClosedAt`, `LambdaCalculus.Term.Closed`), shifting (`LambdaCalculus.Term.shift`), capture-avoiding substitution (`LambdaCalculus.Term.subst`), full $\beta$-reduction (`LambdaCalculus.BetaStep`, `LambdaCalculus.BetaSteps`), $\beta$-equivalence (`LambdaCalculus.BetaEquiv`), deterministic weak head reduction (`LambdaCalculus.WhnfStep`, `LambdaCalculus.WhnfSteps`), weak head normal forms (`LambdaCalculus.Term.IsWhnf`), failure to weak-head reduce to an abstraction (`LambdaCalculus.Term.NoWhnf`, coinciding with divergence on closed terms), standard combinators ($I, K, S, Y, \Omega$), Church numerals (`LambdaCalculus.church`), and arithmetic and call-by-name branching combinators.

**Main declarations**

- `LambdaCalculus.Term`, `LambdaCalculus.Term.ClosedAt`, `LambdaCalculus.Term.Closed`, `LambdaCalculus.Term.shift`, `LambdaCalculus.Term.subst`: de Bruijn syntax and operations.
- `LambdaCalculus.BetaStep`, `LambdaCalculus.BetaSteps`, `LambdaCalculus.BetaEquiv`: full $\beta$-reduction and $\beta$-equivalence.
- `LambdaCalculus.WhnfStep`, `LambdaCalculus.WhnfSteps`, `LambdaCalculus.Term.IsWhnf`, `LambdaCalculus.Term.NoWhnf`: deterministic weak head reduction, weak head normal forms, and divergence on closed terms.
- `LambdaCalculus.combI`, `LambdaCalculus.combK`, `LambdaCalculus.combKI`, `LambdaCalculus.combS`, `LambdaCalculus.combY`, `LambdaCalculus.omega`: combinators and Curry's fixed-point combinator.
- `LambdaCalculus.church`, `LambdaCalculus.succTerm`, `LambdaCalculus.zeroTest`, `LambdaCalculus.doubleTerm`, `LambdaCalculus.succDoubleTerm`, `LambdaCalculus.evenTest`, `LambdaCalculus.halfTerm`, `LambdaCalculus.addTerm`, `LambdaCalculus.mulTerm`, `LambdaCalculus.pairTerm`, `LambdaCalculus.fstTerm`, `LambdaCalculus.sndTerm`, `LambdaCalculus.predTerm`, `LambdaCalculus.subTerm`: Church numerals and arithmetic combinators.

**Literature-linked results**

- *theorem, close match* — Equivalence properties of β-conversion, determinism of weak head reduction, and correctness of Church arithmetic combinators. (7 declarations; Barendregt 1984)

**Sources**: [de Bruijn 1972](https://doi.org/10.1016/1385-7258(72)90034-0), *Lambda calculus notation with nameless dummies, a tool for automatic formula manipulation, with application to the Church-Rosser theorem*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*


### Untyped Call-by-Value Lambda Calculus: Syntax and Alpha-Equivalence

`PaperLib.Computability.LambdaCalculus.CallByValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/CallByValue.lean) · 98 public theorems · 21 definitions · 973 lines

This module formalizes the syntax, call-by-value values, evaluation and general contexts, free variables, structural size, bijective variable permutations, and cofinite $\alpha$-equivalence of the untyped $\lambda$-calculus.

**Main declarations**

- `LambdaCalculus.CBV.Term`, `LambdaCalculus.CBV.Val`, `LambdaCalculus.CBV.EvalCtx`, `LambdaCalculus.CBV.Ctx`: terms, values, left-to-right call-by-value evaluation contexts, and general single-hole contexts, together with `Val.toTerm`, `Term.IsVal`, `EvalCtx.plug`, `EvalCtx.comp`, `Ctx.plug`, and `EvalCtx.toCtx`.
- `LambdaCalculus.CBV.Term.fv`, `LambdaCalculus.CBV.Val.fv`, `LambdaCalculus.CBV.EvalCtx.fv`, `LambdaCalculus.CBV.Ctx.fv`, `LambdaCalculus.CBV.Term.size`: free-variable sets and structural term size.
- `LambdaCalculus.CBV.Term.perm`, `LambdaCalculus.CBV.Val.perm`, `LambdaCalculus.CBV.EvalCtx.perm`: bijective variable permutations and their interaction with size, free variables, and context plugging.
- `LambdaCalculus.CBV.Term.EquivAlpha`, `LambdaCalculus.CBV.Val.EquivAlpha`, `LambdaCalculus.CBV.EvalCtx.EquivAlpha`: cofinite $\alpha$-equivalence on terms, values, and evaluation contexts, equivalence-relation properties, permutation equivariance, preservation of size and free variables, and inversion through evaluation-context plugging.
- All proofs use only standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Equivalence, permutation equivariance, free-variable invariance, and context-plugging inversion for nominal α-equivalence. (6 declarations; Gabbay & Pitts 2002)

**Sources**: [Plotkin 1975](https://doi.org/10.1016/0304-3975(75)90017-1), *Call-by-name, call-by-value and the λ-calculus*; [Gabbay & Pitts 2002](https://doi.org/10.1007/s001650200016), *A New Approach to Abstract Syntax with Variable Binding*; [Urban & Kaliszyk 2012](https://doi.org/10.2168/lmcs-8(2:14)2012), *General Bindings and Alpha-Equivalence in Nominal Isabelle*


### Untyped Call-by-Value Lambda Calculus: Substitution and Operational Semantics

`PaperLib.Computability.LambdaCalculus.CallByValue.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/CallByValue/Reduction.lean) · 62 public theorems · 10 definitions · 963 lines

This module extends `PaperLib.Computability.LambdaCalculus.CallByValue` with capture-avoiding substitution, left-to-right small-step call-by-value ($\mathrm{CBV}$) reduction, eager normal forms, convergence, divergence, unique evaluation-context decomposition, determinism, $\alpha$-invariance, permutation equivariance, and canonical convergent/divergent examples.

**Main declarations**

- `LambdaCalculus.CBV.Term.subst`: capture-avoiding substitution defined by well-founded recursion on `Term.size`, with unfolding equations, free-variable upper bound (`Term.fv_subst_subset`), vacuous substitution (`Term.subst_notMem_fv_alpha`), $\alpha$-congruence (`Term.EquivAlpha.subst`, `Term.EquivAlpha.subst_lam`), and permutation equivariance (`Term.subst_perm_alpha`).
- `LambdaCalculus.CBV.Step`, `LambdaCalculus.CBV.Steps`: one-step and multi-step left-to-right call-by-value $\beta_v$-reduction.
- `LambdaCalculus.CBV.Term.IsStuck`, `LambdaCalculus.CBV.Term.IsEnf`, `LambdaCalculus.CBV.ConvergesTo`, `LambdaCalculus.CBV.Diverges`: stuck terms, eager normal forms, convergence, and divergence.
- `LambdaCalculus.CBV.Term.decomp_cases`, `LambdaCalculus.CBV.EvalCtx.plug_app_val_unique`, `LambdaCalculus.CBV.Step.deterministic`, `LambdaCalculus.CBV.ConvergesTo.deterministic`, `LambdaCalculus.CBV.diverges_iff_not_exists_convergesTo`: unique evaluation-context decomposition, determinism of evaluation, and convergence/divergence dichotomy.
- `LambdaCalculus.CBV.Step.alpha_step`, `LambdaCalculus.CBV.Steps.alpha_steps`, `LambdaCalculus.CBV.ConvergesTo.alpha`, `LambdaCalculus.CBV.Diverges.alpha`, `LambdaCalculus.CBV.Step.perm`, `LambdaCalculus.CBV.ConvergesTo.perm`, `LambdaCalculus.CBV.Diverges.perm`: $\alpha$-invariance and permutation equivariance of operational semantics.
- `LambdaCalculus.CBV.idTerm`, `LambdaCalculus.CBV.convergesTo_id_app`, `LambdaCalculus.CBV.selfApp`, `LambdaCalculus.CBV.omega`, `LambdaCalculus.CBV.omega_diverges`: canonical convergent and divergent examples.
- All proofs use only standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Unique evaluation-context decomposition, determinism of left-to-right CBV evaluation, convergence/divergence dichotomy, and divergence of Ω. (6 declarations; Plotkin 1975)

**Sources**: [Plotkin 1975](https://doi.org/10.1016/0304-3975(75)90017-1), *Call-by-name, call-by-value and the λ-calculus*; [Lassen & Levy 2007](https://doi.org/10.1007/978-3-540-74915-8_23), *Typed Normal Form Bisimulation*; [Guerrieri, Paolini & Della Rocca 2017](https://doi.org/10.23638/lmcs-13(4:29)2017), *Standardization and Conservativity of a Refined Call-by-Value lambda-Calculus*


### Concurrent GV Markers, Buffered Messages, Configurations, and Structural Congruence

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.Conf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/Conf.lean) · 109 public theorems · 28 definitions · 1,198 lines

This module formalizes thread markers (`ConcurrentGV.Marker` and `Marker.add?`/`Marker.Add`), buffered messages (`ConcurrentGV.Msg`), Concurrent GV configurations (`ConcurrentGV.Conf`), thread and configuration evaluation contexts (`ConcurrentGV.ThreadCtx`, `ConcurrentGV.ConfCtx`), and configuration structural congruence (`ConcurrentGV.ConfStructCong`).

**Main declarations**

- `ConcurrentGV.Marker`: thread markers `main` (`◆`) and `child` (`◇`), with `instInhabited`, `instNontrivial`, partial addition `Marker.add?`, and relational composition `Marker.Add` characterized by `Marker.add_iff`.
- `ConcurrentGV.Msg`: buffered messages carrying either a term or a branch label, with `Msg.fn`, `Msg.perm`, `Msg.substTerm`, and `Msg.substName`.
- `ConcurrentGV.Conf`: Concurrent GV configurations (`thread`, `par`, `res`, `esub`), with `instInhabited`, `instNontrivial`, `Conf.size`, `Conf.size_pos`, `Conf.size_rec`, `Conf.fn`, `Conf.perm`, `Conf.substTerm`, and `Conf.substName`.
- `ConcurrentGV.ThreadCtx`, `ConcurrentGV.ConfCtx`: thread and configuration evaluation contexts with `fill`, `fn`, `perm`, `holeBinders`, `HoleNotUnderSub`, and `fn_fill_eq`.
- `ConcurrentGV.ConfStructCong`: configuration structural congruence `≡C` with `equivalence`, `fill` (closure under `ConfCtx`), and `fn_eq` (free-name invariance).

**Literature-linked results**

- *theorem, related* — Equivalence, context congruence, and free-name invariance of configuration structural congruence in GV-style session-typed concurrency. (3 declarations; Wadler 2014)

**Sources**: [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*; [Wadler 2014](https://doi.org/10.1017/s095679681400001x), *Propositions as sessions*


### Concurrent GV Configuration Reduction Semantics

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.ConfStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/ConfStep.lean) · 3 public theorems · 4 definitions · 310 lines

This module formalizes single-step, multi-step, nonempty-transitive, and indexed `k`-step reduction on Concurrent GV configurations (`ConcurrentGV.ConfStep`, `ConcurrentGV.ConfMultiStep`, `ConcurrentGV.ConfPlusStep`, `ConcurrentGV.ConfStepN`), together with conversion lemmas and a concrete multi-thread channel communication witness.

**Main declarations**

- `ConcurrentGV.ConfStep`: single-step configuration reduction `C ⟶C D` (`newChan`, `spawn`, `recv`, `case`, `liftC`, `liftM`, `liftSC`).
- `ConcurrentGV.ConfMultiStep`, `ConcurrentGV.ConfPlusStep`, `ConcurrentGV.ConfStepN`: reflexive-transitive, transitive, and indexed `k`-step configuration reduction.
- `ConcurrentGV.confStepN_to_multiStep`, `ConcurrentGV.confStepN_to_plusStep`: conversions from `ConfStepN` to `ConfMultiStep` and `ConfPlusStep`.
- `ConcurrentGV.exists_confStep`: concrete non-vacuity witness spawning a child thread, transmitting `()` across a fresh channel, and reducing to `◆ ()`.

**Literature-linked results**

- *theorem, related* — Step-relation conversions and concrete multi-thread asynchronous channel communication witness. (3 declarations; Gay & Vasconcelos 2010)

**Sources**: [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*; [Wadler 2014](https://doi.org/10.1017/s095679681400001x), *Propositions as sessions*


### Concurrent GV Fresh Names, Alpha-Equivalence, and Capture-Avoiding Substitution

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.Subst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/Subst.lean) · 52 public theorems · 3 definitions · 1,445 lines

This module formalizes canonical fresh-name selection over infinite name types, cofinite alpha-equivalence (`ConcurrentGV.AlphaEq` and `ConcurrentGV.AlphaEqBranches`) with equivalence, equivariance, free-name invariance, and source-term preservation, together with capture-avoiding term substitution (`Term.substTerm`) and name substitution (`Term.substName`).

**Main declarations**

- `ConcurrentGV.freshName`, `ConcurrentGV.freshName_notMem`, `ConcurrentGV.freshName_congr`: canonical fresh-name selection avoiding a finite set of names.
- `ConcurrentGV.AlphaEq`, `ConcurrentGV.AlphaEqBranches`: cofinite alpha-equivalence over runtime terms and `case` branch lists, with `refl`, `symm`, `trans`, `equivalence`, `perm`, `fn_eq`, `isSourceTerm_iff`, and `exists_alphaEq_nontrivial`.
- `ConcurrentGV.Term.substTerm`, `ConcurrentGV.Term.substName`: capture-avoiding term and name substitution, unfolding API, identity substitution `substTerm_id`, `substName_id`, free-name inclusions `fn_substTerm_subset`, `fn_substName_subset`, and source-term preservation `isSourceTerm_substTerm`, `isSourceTerm_substName`.

**Literature-linked results**

- *theorem, close match* — Equivalence, permutation equivariance, and free-name invariants for nominal α-equivalence and capture-avoiding substitution. (5 declarations; Gabbay & Pitts 2002)

**Sources**: [Gabbay & Pitts 2002](https://doi.org/10.1007/s001650200016), *A New Approach to Abstract Syntax with Variable Binding*; [Urban & Kaliszyk 2012](https://doi.org/10.2168/lmcs-8(2:14)2012), *General Bindings and Alpha-Equivalence in Nominal Isabelle*


### Concurrent GV Terms, Size, Free Names, and Permutations

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.Term` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/Term.lean) · 75 public theorems · 2 definitions · 657 lines

This module formalizes source and runtime terms of Concurrent GV over an arbitrary variable-name type `Name : Type u` and label alphabet `Label : Type v`, together with the source-term predicate, derived `let`-binding, structural AST size, strong size induction, free-name finsets, and bijective name permutations.

**Main declarations**

- `ConcurrentGV.Term`: inductive source and runtime terms (including explicit substitutions `esub` and runtime `sendp`), with `instInhabited` and `instNontrivial`.
- `ConcurrentGV.Term.IsSourceTerm`: predicate characterizing source terms free of runtime nodes, with `@[simp]` congruence rules.
- `ConcurrentGV.Term.letIn`, `ConcurrentGV.Term.letIn_def`, `ConcurrentGV.Term.isSourceTerm_letIn`: derived sequential `let`-binding.
- `ConcurrentGV.Term.size`, `ConcurrentGV.Term.size_pos`, `ConcurrentGV.Term.size_lt_case_of_mem`, `ConcurrentGV.Term.size_rec`: strictly positive AST size and strong induction principle.
- `ConcurrentGV.Term.fn`, `ConcurrentGV.Term.fn_def`, `ConcurrentGV.Term.mem_foldr_fn_iff`: free-name finset and membership characterization over `case` branches.
- `ConcurrentGV.Term.perm`, `ConcurrentGV.Term.perm_one`, `ConcurrentGV.Term.perm_mul`, `ConcurrentGV.Term.perm_inv_perm`, `ConcurrentGV.Term.perm_perm_inv`, `ConcurrentGV.Term.size_perm`, `ConcurrentGV.Term.fn_perm`, `ConcurrentGV.Term.mem_fn_perm`, `ConcurrentGV.Term.perm_swap_conj`: bijective name permutations and equivariance laws.

**Literature-linked results**

- *theorem, close match* — Group-action and equivariance laws for bijective name permutations on Concurrent GV terms. (5 declarations; Gabbay & Pitts 2002)

**Sources**: [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*; [Gabbay & Pitts 2002](https://doi.org/10.1007/s001650200016), *A New Approach to Abstract Syntax with Variable Binding*; [Wadler 2014](https://doi.org/10.1017/s095679681400001x), *Propositions as sessions*


### Concurrent GV Reduction Contexts, Structural Congruence, and Term Reduction

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.TermStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/TermStep.lean) · 62 public theorems · 9 definitions · 675 lines

This module formalizes evaluation reduction contexts (`ConcurrentGV.RedCtx`), hole-filling, free names, name permutations, hole-binding tracking, term structural congruence (`ConcurrentGV.TermStructCong` and `ConcurrentGV.TermStructCongBranches`), single-step and multi-step term reduction (`ConcurrentGV.TermStep`, `ConcurrentGV.TermMultiStep`, `ConcurrentGV.TermStepN`), and a concrete non-vacuity reduction witness.

**Main declarations**

- `ConcurrentGV.RedCtx`: non-blocking reduction contexts of Concurrent GV (`instInhabited`, `instNontrivial`).
- `ConcurrentGV.RedCtx.fill`, `ConcurrentGV.RedCtx.fn`, `ConcurrentGV.RedCtx.perm`, `ConcurrentGV.RedCtx.holeBinders`, `ConcurrentGV.RedCtx.HoleNotUnderSub`: context filling, free names `fn(R[()])`, bijective name permutations, binders enclosing the hole, and the substitution-body-free predicate `HoleNotUnderSub`.
- `ConcurrentGV.TermStructCong`, `ConcurrentGV.TermStructCongBranches`: equivalence and structural congruence generated by substitution scope extrusion `SC-SubExt`, with `TermStructCong.equivalence`, `TermStructCong.fill`, and `TermStructCong.fn_eq`.
- `ConcurrentGV.TermStep`, `ConcurrentGV.TermMultiStep`, `ConcurrentGV.TermStepN`: single-step, reflexive-transitive, and `k`-step term reduction relations, together with `exists_termStep`.

**Literature-linked results**

- *theorem, related* — Equivalence, context closure, free-name preservation of term structural congruence, and term-reduction step witness. (5 declarations; Gay & Vasconcelos 2010)

**Sources**: [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*; [Kesner 2009](https://doi.org/10.2168/lmcs-5(3:1)2009), *A Theory of Explicit Substitutions with Safe and Full Composition*


### Translation from Concurrent GV to APCP

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.Translation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/Translation.lean) · 100 public theorems · 7 definitions · 1,241 lines

This module formalizes the type, environment, term, buffer, and configuration translations from Concurrent GV (`ConcurrentGV`) into Asynchronous Priority-based Classical Processes (`APCP`), together with all-names finsets, sequential fresh-binder selection, session duality preservation, and unfolding equations for each translation.

**Main definitions**

- `ConcurrentGV.Term.allNames`, `ConcurrentGV.Msg.allNames`, `ConcurrentGV.Conf.allNames`: finsets of all free and bound names occurring in terms, messages, and configurations.
- `ConcurrentGV.encType`, `ConcurrentGV.encSessionType`: value and session type translations assigning priority `0` throughout.
- `ConcurrentGV.encEnv`: pointwise environment translation to `SessionType.LinCtx`.
- `ConcurrentGV.freshFinset`, `ConcurrentGV.freshAt`: sequential `PaperLib.APCP.freshName` generator.
- `ConcurrentGV.encTerm`, `ConcurrentGV.encCaseBranches`, `ConcurrentGV.encBuf`, `ConcurrentGV.encConf`: derivation-indexed term, branch, buffer, and configuration translations.

**Main results**

- `ConcurrentGV.Term.fn_subset_allNames`, `ConcurrentGV.Msg.fn_subset_allNames`, `ConcurrentGV.Conf.fn_subset_allNames`: free-name containment in all-names finsets.
- `ConcurrentGV.encSessionType_dual`: session type translation commutes with duality.
- `ConcurrentGV.freshAt_notMem`, `ConcurrentGV.freshAt_inj`: freshness and injectivity of sequential binder selection.
- Constructorwise `@[simp]` and unfolding equations (`*_def`) for all translations, together with `encEnv` algebraic laws and `encTerm_cast`/`encConf_cast`.
- `ConcurrentGV.exists_encConf_nontrivial`, `ConcurrentGV.exists_encSessionType_dual_ne`: examples of nontrivial translated configurations and non-self-dual translated session types.

**Literature-linked results**

- *theorem, related* — Duality preservation of the session-type encoding and non-vacuity of the GV-to-process translation. (4 declarations; Wadler 2014)

**Sources**: [Wadler 2014](https://doi.org/10.1017/s095679681400001x), *Propositions as sessions*; [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*


### Concurrent GV Value and Session Types

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.Types` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/Types.lean) · 8 public theorems · 0 definitions · 193 lines

This module formalizes the mutually inductive value and session types of Concurrent GV over an arbitrary branch-label alphabet `Label : Type v`, together with involutive session duality and nontriviality results.

**Main declarations**

- `ConcurrentGV.GVType`, `ConcurrentGV.GVSessionType`: mutually inductive value and session types of Concurrent GV.
- `ConcurrentGV.GVType.instInhabited`, `ConcurrentGV.GVType.instNontrivial`, `ConcurrentGV.GVSessionType.instInhabited`, `ConcurrentGV.GVSessionType.instNontrivial`: canonical inhabitedness and nontriviality instances.
- `ConcurrentGV.GVSessionType.dual`, `ConcurrentGV.GVSessionType.dual_def`, `ConcurrentGV.GVSessionType.dual_dual`: involutive session duality.
- `ConcurrentGV.exists_gvType_nontrivial`: existence of distinct value types and a non-self-dual session type with involutive duality.

**Literature-linked results**

- *theorem, close match* — Involutivity of session-type duality and nontriviality witness. (2 declarations; Gay & Vasconcelos 2010)

**Sources**: [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*; [Wadler 2014](https://doi.org/10.1017/s095679681400001x), *Propositions as sessions*; [Bravetti, Carbone & Zavattaro 2017](https://doi.org/10.1016/j.ic.2017.07.010), *Undecidability of asynchronous session subtyping*


### Concurrent GV Linear Typing Environments, Term, Buffer, and Configuration Typing

`PaperLib.Computability.LambdaCalculus.ConcurrentGV.Typing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConcurrentGV/Typing.lean) · 57 public theorems · 7 definitions · 944 lines

This module formalizes the Concurrent GV type system (`f:gvType`): linear typing environments `ConcurrentGV.GVEnv` and pointwise mapping `ConcurrentGV.mapGVEnv` with its unfolding API, proof-relevant derivation families for terms (`ConcurrentGV.TermDeriv`, `ConcurrentGV.CaseDerivs`), directed buffers (`ConcurrentGV.BufDeriv`), and configurations (`ConcurrentGV.ConfDeriv`), the corresponding propositional typing judgments (`ConcurrentGV.HasTermType`, `ConcurrentGV.HasBufType`, `ConcurrentGV.HasConfType`) with constructor lemmas, `List.Forall₂` branch equivalence, single-motive induction principles, and positive and negative non-vacuity witnesses under standard Lean axioms.

**Main declarations**

- `ConcurrentGV.GVEnv`, `ConcurrentGV.mapGVEnv`: finite-map linear typing environments and pointwise mapping, with `mapGVEnv_def` and `@[simp]` lemmas.
- `ConcurrentGV.TermDeriv`, `ConcurrentGV.CaseDerivs`, `ConcurrentGV.HasTermType`: term typing derivations `Γ ⊢M M : T` and propositional judgment, `nonempty_caseDerivs_iff_forall₂`, `TermDeriv.ind`, `HasTermType` constructor lemmas, and `HasTermType.ind`.
- `ConcurrentGV.BufDeriv`, `ConcurrentGV.HasBufType`: buffer typing derivations `Γ ⊢B [m⃗] : S' > S`, `HasBufType` constructor lemmas, `HasBufType.ind`, and `hasBufType_nil_iff`.
- `ConcurrentGV.ConfDeriv`, `ConcurrentGV.HasConfType`: marker-tracked configuration typing derivations `Γ ⊢C^φ C : T`, `HasConfType` constructor lemmas, `HasConfType.ind`, `ConfDeriv.thread_marker_eq`, `HasConfType.thread_marker_eq`, and `HasConfType.not_par_main_main`.
- `ConcurrentGV.exists_hasConfType_nontrivial`, `ConcurrentGV.exists_hasConfType_buffered_res`, `ConcurrentGV.exists_not_hasConfType_two_main`: constructive positive and negative witnesses.

**Literature-linked results**

- *theorem, related* — Thread-marker uniqueness (forbidding two main threads in parallel) and buffered-channel configuration typing soundness witnesses. (4 declarations; Gay & Vasconcelos 2010)

**Sources**: [Gay & Vasconcelos 2010](https://doi.org/10.1017/s0956796809990268), *Linear type theory for asynchronous session types*; [Wadler 2014](https://doi.org/10.1017/s095679681400001x), *Propositions as sessions*


### Takahashi's Church–Rosser Theorem, Standardization, and Tait Strong Normalization

`PaperLib.Computability.LambdaCalculus.ConfluenceNormalization.TakahashiChurchRosserTaitSN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/ConfluenceNormalization/TakahashiChurchRosserTaitSN.lean) · 140 public theorems · 36 definitions · 1,481 lines

Develops the metatheory of the de Bruijn λ-calculus with unit and product types (`→, ×, 1`) in `namespace Computability.RewritingLambda` using standard Lean axioms:

1. **Syntax and de Bruijn substitution algebra**: `LambdaTerm`, the pure fragment `isPure`, parallel renaming (`rename`, `shift`, `upRename`), and parallel substitution (`subst`, `upSubst`, `consSubst`, `subst0`) with full composition and commutation identities.
2. **Church–Rosser via Takahashi's complete development**: one-step `β`-reduction `BetaStep`, parallel reduction `parallelBeta`, complete development `completeDev`, Takahashi's triangle property `parallelBeta_completeDev`, diamond property, confluence, Church–Rosser (`takahashi_completeDev_churchRosser`), and normal-form uniqueness.
3. **Standardization via marked developments**: weak-head reduction `WeakHeadStep`, internal parallel reduction `InternalPar`, inductive standard reduction `StandardRed`, redex-marked terms `MarkedTerm` with de Vrijer's decreasing substitution weight `norm`, Takahashi factorization `parallelBeta_factor_weakHead_internal`, `InternalPar`–`WeakHeadStep` postponement, full standardization (`standardization_of_reflTransGen`), and weak-head normalization corollaries.
4. **Simply-typed λ-calculus and Tait strong normalization**: `SimpleType`, `HasType`, subject reduction, logical relations (`Red`, Girard–Tait CR1–CR3), the fundamental lemma, Tait's strong normalization theorem (`simplyTyped_tait_strongNormalization`), normal-form existence and uniqueness, and concrete witnesses including untypability of the `Ω` combinator.

**Public declarations** (extracted from source; the module docstring lists none)

`LambdaTerm`, `LambdaTerm.isPure`, `LambdaTerm.isPure_var`, `LambdaTerm.isPure_lam`, `LambdaTerm.isPure_app`, `LambdaTerm.isPure_unit`, `LambdaTerm.isPure_pair`, `LambdaTerm.isPure_fst`, `LambdaTerm.isPure_snd`, `upRename`, `upRename_zero`, `upRename_succ`, `upRename_id`, `upRename_comp`, `LambdaTerm.rename`, `rename_var`, `rename_lam`, `rename_app`, `rename_unit`, `rename_pair`, `rename_fst`, `rename_snd`, `LambdaTerm.shift`, `LambdaTerm.shift_def`, `rename_ext`, `rename_id`, `rename_rename`, `upSubst`, `upSubst_zero`, `upSubst_succ`, `LambdaTerm.subst`, `subst_var_apply`, `subst_lam`, `subst_app`, `subst_unit`, `subst_pair`, `subst_fst`, `subst_snd`, `consSubst`, `consSubst_zero` …

**Literature-linked results**

- *theorem, exact match* — Takahashi's triangle property, diamond property of parallel reduction, weak-head/internal factorization, and standardization theorem. (6 declarations; Takahashi 1989)
- *theorem, exact match* — Confluence of β-reduction, the Church–Rosser theorem, and uniqueness of β-normal forms. (3 declarations; Church & Rosser 1936)
- *theorem, exact match* — Subject reduction, Girard–Tait reducibility properties (CR1–CR3), fundamental lemma, and strong normalization of the simply typed λ-calculus. (7 declarations; Tait 1967)

**Sources**: [de Bruijn 1972](https://doi.org/10.1016/1385-7258(72)90034-0), *Lambda calculus notation with nameless dummies, a tool for automatic formula manipulation, with application to the Church-Rosser theorem*; [Takahashi 1989](https://doi.org/10.1016/s0747-7171(89)80045-8), *Parallel reductions in λ-calculus*; [Church & Rosser 1936](https://doi.org/10.1090/s0002-9947-1936-1501858-0), *Some properties of conversion*; [Tait 1967](https://doi.org/10.2307/2271658), *Intensional interpretations of functionals of finite type I*; Girard, Lafont & Taylor 1989, *Proofs and Types*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*


### Eager Normal-Form Bisimulation for Call-by-Value Lambda Calculus

`PaperLib.Computability.LambdaCalculus.EnfBisimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/EnfBisimulation.lean) · 60 public theorems · 7 definitions · 795 lines

This module formalizes Lassen's eager normal-form ($\mathrm{enf}$) bisimulation and $\mathrm{enf}$-bisimilarity on the untyped call-by-value $\lambda$-calculus over an arbitrary infinite variable type `Var : Type u` with decidable equality. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `LambdaCalculus.CBV.IsEnfBisimulation`: predicate asserting that a triple `(R_M, R_V, R_K)` of binary relations on terms, values, and evaluation contexts is an eager normal-form bisimulation.
- `LambdaCalculus.CBV.EnfBisimM`, `LambdaCalculus.CBV.EnfBisimV`, `LambdaCalculus.CBV.EnfBisimK`: coinductive eager normal-form bisimilarity on terms, values, and evaluation contexts.
- `LambdaCalculus.CBV.enfBisimRelM`, `LambdaCalculus.CBV.enfBisimRelV`, `LambdaCalculus.CBV.enfBisimRelK`: eager normal-form bisimilarity packaged as `SetRel`s.

**Main results**

- `LambdaCalculus.CBV.isEnfBisimulation_id`, `LambdaCalculus.CBV.IsEnfBisimulation.inv`, `LambdaCalculus.CBV.IsEnfBisimulation.union`, `LambdaCalculus.CBV.isEnfBisimulation_iUnion`, `LambdaCalculus.CBV.IsEnfBisimulation.permAlphaClosure`: closure of `IsEnfBisimulation` under identity, inversion, binary and indexed unions, and simultaneous permutation and $\alpha$-equivalence closure.
- `LambdaCalculus.CBV.isEnfBisimulation_enfBisim`, `LambdaCalculus.CBV.IsEnfBisimulation.subset_enfBisim`, `LambdaCalculus.CBV.isGreatest_isEnfBisimulation`: coinduction principle and greatest $\mathrm{enf}$-bisimulation characterization.
- `LambdaCalculus.CBV.EnfBisimM.perm`, `LambdaCalculus.CBV.EnfBisimM.alpha_congr`, `LambdaCalculus.CBV.EnfBisimV.iff_forall_fresh`, `LambdaCalculus.CBV.EnfBisimK.iff_forall_fresh`: permutation equivariance, $\alpha$-compatibility, and equivalence of existential and universal freshness.
- `LambdaCalculus.CBV.equivalence_enfBisimM`, `LambdaCalculus.CBV.equivalence_enfBisimV`, `LambdaCalculus.CBV.equivalence_enfBisimK`, `LambdaCalculus.CBV.Term.EquivAlpha.enfBisimM`: equivalence-relation structure and inclusion of cofinite $\alpha$-equivalence.
- `LambdaCalculus.CBV.EnfBisimM.diverges_iff`, `LambdaCalculus.CBV.EnfBisimM.of_steps_left`, `LambdaCalculus.CBV.EnfBisimM.val_iff`, `LambdaCalculus.CBV.EnfBisimM.stuck_iff`, `LambdaCalculus.CBV.omega_enfBisimM`, `LambdaCalculus.CBV.idTerm_enfBisimM_etaBeta`, `LambdaCalculus.CBV.not_enfBisimM_idTerm_omega`: semantic invariance, inversion laws, and canonical positive and negative witnesses.

**Literature-linked results**

- *theorem, related* — Greatest-bisimulation characterization, α-congruence, equivalence-relation properties, CBV-reduction invariance, and value/stuck inversions of enf-bisimilarity. (9 declarations; Lassen & Levy 2007)

**Sources**: [Lassen & Levy 2007](https://doi.org/10.1007/978-3-540-74915-8_23), *Typed Normal Form Bisimulation*; [Sangiorgi, Kobayashi & Sumii 2007](https://doi.org/10.1007/978-3-540-75698-9_24), *Logical Bisimulations and Functional Languages*


### Operational Semantics, Subject Reduction, and Observational Equivalence

`PaperLib.Computability.LambdaCalculus.IdealizedParallelAlgol.Operational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/IdealizedParallelAlgol/Operational.lean) · 46 public theorems · 10 definitions · 841 lines

This module defines the small-step operational semantics for Idealized Parallel Algol ($\mathsf{IA}_{\parallel}$) and its fragments ($\mathsf{PCF}$, $\mathsf{PCF}_{\parallel}$, and $\mathsf{IA}$), together with store agreement, well-typed runtime configurations, subject reduction, fragment closure, determinism of $\mathsf{PCF}$, divergence of $\bot_A$, observational equivalence, and the full abstraction predicate.

**Main definitions**

- `IdealizedParallelAlgol.Store`, `IdealizedParallelAlgol.Config`, `IdealizedParallelAlgol.StoreAgree`, `IdealizedParallelAlgol.WellTypedConfig`: runtime stores, configurations, domain agreement with store typings, and well-typed configurations.
- `IdealizedParallelAlgol.Step`, `IdealizedParallelAlgol.StepStar`, `IdealizedParallelAlgol.Converges`: small-step reduction, its reflexive-transitive closure, and ground-value convergence from the empty store.
- `IdealizedParallelAlgol.ObsEquiv`, `IdealizedParallelAlgol.IsFullyAbstract`: contextual observational equivalence and full abstraction.

**Main results**

- `IdealizedParallelAlgol.Step.keys_eq`, `IdealizedParallelAlgol.StepStar.keys_eq`, `IdealizedParallelAlgol.Step.not_of_isValue`, `IdealizedParallelAlgol.StepStar.eq_of_isValue`: domain invariance and value irreducibility.
- `IdealizedParallelAlgol.Step.preservation`, `IdealizedParallelAlgol.StepStar.preservation`: subject reduction for single and multi-step execution.
- `IdealizedParallelAlgol.Step.inRuntimeFragment`, `IdealizedParallelAlgol.Step.pure_store_empty`, `IdealizedParallelAlgol.Step.deterministic_of_pcf`, `IdealizedParallelAlgol.StepStar.eq_value_of_pcf`, `IdealizedParallelAlgol.not_converges_bot`: fragment closure, store purity, determinism of the pure sequential fragment, and non-termination of `Term.bot`.
- `IdealizedParallelAlgol.obsEquiv_equivalence`, `IdealizedParallelAlgol.ObsEquiv.congruence`, `IdealizedParallelAlgol.ObsEquiv.anti_mono`: equivalence, congruence, and fragment anti-monotonicity of observational equivalence.

**Literature-linked results**

- *theorem, close match* — Store-domain invariance, subject reduction, fragment closure, determinism of PCF, divergence of ⊥, and congruence of observational equivalence. (8 declarations; Ghica & Murawski 2007)

**Sources**: [Ghica & Murawski 2007](https://doi.org/10.1016/j.apal.2007.10.005), *Angelic semantics of fine-grained concurrency*; [Brookes 2002](https://doi.org/10.1006/inco.2002.2995), *The Essence of Parallel Algol*


### Syntax, Fragments, Substitution, and Contexts for Idealized Parallel Algol

`PaperLib.Computability.LambdaCalculus.IdealizedParallelAlgol.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/IdealizedParallelAlgol/Syntax.lean) · 175 public theorems · 43 definitions · 1,307 lines

This module defines the syntax, type system vocabulary, language fragments, ground values, de Bruijn renaming and parallel substitution, syntactic sugar, and variable-capturing program contexts for Idealized Parallel Algol ($\mathsf{IA}_{\parallel}$) and its three standard fragments $\mathsf{PCF}$, $\mathsf{PCF}_{\parallel}$, and Idealized Algol ($\mathsf{IA}$).

**Main declarations**

- `IdealizedParallelAlgol.Fragment`: the four language fragments (`pcf`, `pcfPar`, `ia`, `ipa`) with their feature flags and inclusion partial order.
- `IdealizedParallelAlgol.GroundTy`, `IdealizedParallelAlgol.LocTy`, `IdealizedParallelAlgol.Ty`: ground types, store-location types, and full simple types with fragment membership.
- `IdealizedParallelAlgol.Term`, `IdealizedParallelAlgol.Value`: de Bruijn terms with explicit runtime memory locations, ground values, location sets, renaming, and parallel substitution.
- `IdealizedParallelAlgol.Term.InFragment`, `IdealizedParallelAlgol.Term.InRuntimeFragment`: surface and runtime fragment membership predicates.
- `IdealizedParallelAlgol.Term.bot`, `IdealizedParallelAlgol.Term.iteRef`, `IdealizedParallelAlgol.Term.eqUnit`, `IdealizedParallelAlgol.Term.eqBool`, `IdealizedParallelAlgol.Term.eqNat`, `IdealizedParallelAlgol.Term.eqGround`, `IdealizedParallelAlgol.Term.caseOf`, `IdealizedParallelAlgol.Term.par`, `IdealizedParallelAlgol.Term.pletViaState`: derived syntactic sugar.
- `IdealizedParallelAlgol.TermCtx`: variable-capturing program contexts with hole plugging and composition.

**Literature-linked results**

- *theorem, close match* — Fragment ordering and preservation of language fragments under substitution and context plugging. (6 declarations; Ghica & Murawski 2007)

**Sources**: [Ghica & Murawski 2007](https://doi.org/10.1016/j.apal.2007.10.005), *Angelic semantics of fine-grained concurrency*; [Brookes 2002](https://doi.org/10.1006/inco.2002.2995), *The Essence of Parallel Algol*


### Type System, Metatheory, and Typed Contexts for Idealized Parallel Algol

`PaperLib.Computability.LambdaCalculus.IdealizedParallelAlgol.Typing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/IdealizedParallelAlgol/Typing.lean) · 48 public theorems · 9 definitions · 781 lines

This module defines typing contexts, runtime store typings, the typing relation for Idealized Parallel Algol ($\mathsf{IA}_{\parallel}$) and its fragments ($\mathsf{PCF}$, $\mathsf{PCF}_{\parallel}$, and $\mathsf{IA}$), structural metatheory, derived syntactic-sugar typing rules, and typed variable-capturing program contexts.

**Main declarations**

- `IdealizedParallelAlgol.Ctx`, `IdealizedParallelAlgol.StoreCtx`, `IdealizedParallelAlgol.Ctx.InFragment`: variable typing contexts, finite store typings, and fragment membership for contexts.
- `IdealizedParallelAlgol.HasType`: inductive typing judgment `HasType S Γ M A` covering all core syntax and runtime store locations.
- `IdealizedParallelAlgol.HasType.unique`, `IdealizedParallelAlgol.HasType.rename`, `IdealizedParallelAlgol.HasType.weaken`, `IdealizedParallelAlgol.HasType.exchange`, `IdealizedParallelAlgol.HasType.weaken_store`, `IdealizedParallelAlgol.HasType.insert_store`, `IdealizedParallelAlgol.HasType.subst`, `IdealizedParallelAlgol.HasType.subst0`, `IdealizedParallelAlgol.HasType.subst01`, `IdealizedParallelAlgol.HasType.locs_subset_keys`, `IdealizedParallelAlgol.HasType.closeLocAt`, `IdealizedParallelAlgol.HasType.closeLoc`: uniqueness of typing, structural rules, substitution, location containment, and location abstraction.
- `IdealizedParallelAlgol.HasType.of_value`, `IdealizedParallelAlgol.HasType.isGround_of_isValue`, `IdealizedParallelAlgol.HasType.eq_skip_of_unit_value`, `IdealizedParallelAlgol.HasType.eq_bool_of_bool_value`, `IdealizedParallelAlgol.HasType.eq_natLit_of_nat_value`: canonical forms for ground values.
- `IdealizedParallelAlgol.HasRuntimeFragmentType`, `IdealizedParallelAlgol.HasFragmentType`: runtime and surface fragment typing predicates with monotonicity under fragment inclusion.
- `IdealizedParallelAlgol.CtxHasType`: typed variable-capturing program contexts with fragment inclusion, renaming, plugging, and composition.

**Literature-linked results**

- *theorem, close match* — Uniqueness of typing, structural weakening/exchange/substitution metatheory, store-location containment, and typed context plugging. (6 declarations; Ghica & Murawski 2007)

**Sources**: [Ghica & Murawski 2007](https://doi.org/10.1016/j.apal.2007.10.005), *Angelic semantics of fine-grained concurrency*; [Brookes 2002](https://doi.org/10.1006/inco.2002.2995), *The Essence of Parallel Algol*


### Non-Idempotent Intersection Types, Multiset Typing Environments, and Triple Lexicographic Order

`PaperLib.Computability.LambdaCalculus.IntersectionType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/IntersectionType.lean) · 62 public theorems · 17 definitions · 847 lines

This module develops general, universe-polymorphic foundations for quantitative (non-idempotent) intersection type systems in the lambda calculus:

1. **Non-idempotent intersection types** (`IntersectionType.IType B`) over a ground type `B : Type u`, constructed as a quotient of finite ordered trees by multiset-permutation equivalence on argument lists, together with multi-types `IntersectionType.MultiType B`, constructor disjointness and injectivity, structural size `IntersectionType.IType.size`, case analysis `IntersectionType.IType.cases`, and structural induction `IntersectionType.IType.induction`.
2. **Finite-support multiset typing environments** (`IntersectionType.TypeEnv V B`) mapping variables `V : Type v` to multi-types over `B : Type u`, with support domain `IntersectionType.TypeEnv.dom`, support disjointness `IntersectionType.TypeEnv.Disjoint`, variable-permutation renaming `IntersectionType.TypeEnv.rename`, and environment algebra (addition, singleton updates, erasure, and domain laws).
3. **Strict and non-strict lexicographic orderings on triples of natural numbers** (`IntersectionType.Lex3LT` and `IntersectionType.Lex3LE` on `ℕ × ℕ × ℕ`), proved well-founded and monotone with respect to Mathlib's pointwise addition on `ℕ × ℕ × ℕ`.

**Main declarations**

- `IntersectionType.IType`, `IntersectionType.MultiType`, `IntersectionType.IType.ans`, `IntersectionType.IType.base`, `IntersectionType.IType.arrow`, `IntersectionType.IType.size`, `IntersectionType.IType.cases`, `IntersectionType.IType.induction`, `IntersectionType.IType.instNontrivial`: quotient construction and structural API for non-idempotent intersection types.
- `IntersectionType.TypeEnv`, `IntersectionType.TypeEnv.dom`, `IntersectionType.TypeEnv.Disjoint`, `IntersectionType.TypeEnv.rename`: finite-support multiset typing environments with disjointness, renaming, addition, and erasure laws.
- `IntersectionType.Lex3LT`, `IntersectionType.Lex3LE`, `IntersectionType.wellFounded_lex3LT`: well-founded lexicographic ordering on `ℕ × ℕ × ℕ` with pointwise-addition monotonicity.
- `IntersectionType.exists_nontrivial_iType`, `IntersectionType.exists_typeEnv_disjoint_union`, `IntersectionType.exists_lex3LT`, `IntersectionType.exists_not_lex3LT`: non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Structural injectivity/induction for non-idempotent intersection types, environment domain algebra, and well-foundedness of triple lexicographic measures. (4 declarations; Bernadet & Lengrand 2013)

**Sources**: [Bernadet & Lengrand 2013](https://doi.org/10.2168/lmcs-9(4:3)2013), *Non-idempotent intersection types and strong normalisation*; [de Carvalho 2018](https://doi.org/10.1017/s0960129516000396), *Execution time of λ-terms via denotational semantics and intersection types*; [Coppo & Dezani-Ciancaglini 1980](https://doi.org/10.1305/ndjfl/1093883253), *An extension of the basic functionality theory for the λ-calculus*; [Barendregt, Coppo & Dezani-Ciancaglini 1983](https://doi.org/10.2307/2273659), *A filter lambda model and the completeness of type assignment*


### Untyped Call-by-Value Lambda Calculus with Local Higher-Order Store ($\lambda_\rho$)

`PaperLib.Computability.LambdaCalculus.LambdaRho` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/LambdaRho.lean) · 102 public theorems · 21 definitions · 1,026 lines

This module formalizes the syntax, finite higher-order stores, free variables, free locations, capture-avoiding value substitution, call-by-value evaluation contexts, general contexts, small-step operational semantics, determinism, well-scopedness, and contextual equivalence for the $\lambda_\rho$-calculus (untyped call-by-value $\lambda$-calculus with local ground-free higher-order store of values). All results are proved using only standard Lean axioms.

**Main definitions**

- `PaperLib.LambdaCalculus.LambdaRho.Val`, `Term`, `Store`: values, terms, and finite stores.
- `PaperLib.LambdaCalculus.LambdaRho.Store.dom`, `Store.lookup`, `Store.update`, `Store.append`: finite partial-map operations on stores.
- `PaperLib.LambdaCalculus.LambdaRho.Val.fv`, `Term.fv`, `Store.fv`, `Val.locs`, `Term.locs`, `Store.valLocs`, `Val.subst`, `Term.subst`, `Store.subst`: free variables, free locations, and capture-avoiding value substitution.
- `PaperLib.LambdaCalculus.LambdaRho.EvalCtx`, `Ctx`: call-by-value evaluation contexts and general single-hole contexts with plugging, locations, bound variables, and composition.
- `PaperLib.LambdaCalculus.LambdaRho.Step`, `Steps`, `IsNormalForm`, `Terminates`, `WellScoped`, `CtxEquiv`: operational semantics, well-scopedness, and contextual equivalence.

**Main results**

- `PaperLib.LambdaCalculus.LambdaRho.Store.mem_dom_iff_exists_lookup`, `Store.lookup_update_self`, `Store.lookup_update_ne`, `Store.dom_update`, `Store.dom_append`, `Store.dom_subst`: partial-map and domain laws for finite stores.
- `PaperLib.LambdaCalculus.LambdaRho.Ctx.plug_comp`, `Ctx.boundVars_comp`: composition laws for general contexts.
- `PaperLib.LambdaCalculus.LambdaRho.Step.deterministic`, `isNormalForm_val`, `terminates_val`, `not_terminates_of_step_self`, `terminates_iff_of_step`: determinism and termination results.
- `PaperLib.LambdaCalculus.LambdaRho.CtxEquiv.equivalence`, `CtxEquiv.mono`, `CtxEquiv.congr`: equivalence, monotonicity, and congruence of contextual equivalence.
- `PaperLib.LambdaCalculus.LambdaRho.terminates_storeExample`, `not_terminates_omegaTerm`, `not_ctxEquiv_idVal_omegaTerm`, `not_ctxEquiv_assign_store`: canonical stateful evaluation and contextual-equivalence separation witnesses.

**Literature-linked results**

- *theorem, related* — Determinism of stateful CBV reduction, equivalence and congruence of contextual equivalence, and stateful separation witnesses. (5 declarations; Schwinghammer, Birkedal, Reus & Yang 2011)

**Sources**: [Schwinghammer, Birkedal, Reus & Yang 2011](https://doi.org/10.2168/lmcs-7(3:21)2011), *Nested Hoare Triples and Frame Rules for Higher-order Store*; [Sangiorgi, Kobayashi & Sumii 2007](https://doi.org/10.1007/978-3-540-75698-9_24), *Logical Bisimulations and Functional Languages*; [Plotkin 1975](https://doi.org/10.1016/0304-3975(75)90017-1), *Call-by-name, call-by-value and the λ-calculus*


### Context Embeddings, Free-Variable Bounds, and Value Preservation in the LSC

`PaperLib.Computability.LambdaCalculus.LinearSubstitutionContextVars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/LinearSubstitutionContextVars.lean) · 160 public theorems · 14 definitions · 1,126 lines

This module develops embeddings, variable-occurrence laws, and value preservation for the five one-hole context grammars defined in `PaperLib.Computability.LambdaCalculus.LinearSubstitutionContexts`:

1. **Canonical injective context embeddings**: `SubCtx.toWeakCtx`, `SubCtx.toNameCtx`, `NameCtx.toWeakCtx`, `CbVCtx.toWeakCtx`, and `WeakCtx.toFullCtx`, commuting with hole plugging, captured variables, composition, permutations, and variable swapping.
2. **Free and shallow free variables on contexts**: `fv` on all five context classes (`SubCtx`, `WeakCtx`, `NameCtx`, `CbVCtx`, `FullCtx`) and `ofv` on `SubCtx`, `WeakCtx`, `NameCtx`, and `CbVCtx`, together with upper bounds `(C.plug t).fv ⊆ t.fv ∪ C.fv`, lower bounds `t.fv \ C.capturedVars ⊆ (C.plug t).fv`, and exact equalities under binder disjointness.
3. **Value characterization under plugging**: `(E.plug t).IsValue ↔ E = .hole ∧ t.IsValue` for call-by-value applicative contexts `E : CbVCtx V`.
4. **Non-vacuity witnesses**: variable capture versus capture-disjoint plugging and value preservation on `V = ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`SubCtx.toWeakCtx`, `SubCtx.toWeakCtx_def`, `SubCtx.toWeakCtx_hole`, `SubCtx.toWeakCtx_esub`, `SubCtx.plug_toWeakCtx`, `SubCtx.capturedVars_toWeakCtx`, `SubCtx.toWeakCtx_comp`, `SubCtx.toWeakCtx_perm`, `SubCtx.toWeakCtx_swapVar`, `SubCtx.toWeakCtx_injective`, `SubCtx.toNameCtx`, `SubCtx.toNameCtx_def`, `SubCtx.toNameCtx_hole`, `SubCtx.toNameCtx_esub`, `SubCtx.plug_toNameCtx`, `SubCtx.capturedVars_toNameCtx`, `SubCtx.toNameCtx_comp`, `SubCtx.toNameCtx_perm`, `SubCtx.toNameCtx_swapVar`, `SubCtx.toNameCtx_injective`, `NameCtx.toWeakCtx`, `NameCtx.toWeakCtx_def`, `NameCtx.toWeakCtx_hole`, `NameCtx.toWeakCtx_appL`, `NameCtx.toWeakCtx_esubL`, `NameCtx.plug_toWeakCtx`, `NameCtx.capturedVars_toWeakCtx`, `NameCtx.toWeakCtx_comp`, `NameCtx.toWeakCtx_perm`, `NameCtx.toWeakCtx_swapVar`, `NameCtx.toWeakCtx_injective`, `NameCtx.toWeakCtx_toNameCtx`, `CbVCtx.toWeakCtx`, `CbVCtx.toWeakCtx_def`, `CbVCtx.toWeakCtx_hole`, `CbVCtx.toWeakCtx_appL`, `CbVCtx.toWeakCtx_appR`, `CbVCtx.plug_toWeakCtx`, `CbVCtx.capturedVars_toWeakCtx`, `CbVCtx.toWeakCtx_comp` …

**Literature-linked results**

- *theorem, close match* — Injectivity and plugging compatibility of LSC context embeddings together with free-variable bounds under context plugging. (6 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*


### Evaluation and Structural Contexts for the Linear Substitution Calculus

`PaperLib.Computability.LambdaCalculus.LinearSubstitutionContexts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/LinearSubstitutionContexts.lean) · 231 public theorems · 30 definitions · 1,316 lines

This module defines the five canonical one-hole context grammars over α-equivalence classes `Term V` of Linear Substitution Calculus (LSC) terms:

1. **Substitution contexts** (`LinearSubstitutionCalculus.SubCtx`): `L ::= ⟨·⟩ | L[x ← u]`.
2. **Weak contexts** (`LinearSubstitutionCalculus.WeakCtx`): `W ::= ⟨·⟩ | W u | t W | W[x ← u] | t[x ← W]`.
3. **Call-by-name contexts** (`LinearSubstitutionCalculus.NameCtx`): `N ::= ⟨·⟩ | N u | N[x ← u]`.
4. **Call-by-value applicative contexts** (`LinearSubstitutionCalculus.CbVCtx`): `E ::= ⟨·⟩ | E u | t E`.
5. **Full contexts** (`LinearSubstitutionCalculus.FullCtx`): `C ::= ⟨·⟩ | λx. C | C u | t C | C[x ← u] | t[x ← C]`.

**Main Declarations**

- Hole plugging (`plug`), captured binder sets (`capturedVars`), context composition (`comp`), and equivariant variable permutation and swapping actions (`perm`, `swapVar`) for all five context classes, together with monoid, group-action, and distributivity laws.
- Positive and negative non-vacuity witnesses on `V = ℕ` for hole plugging, composition, and variable capture.

**Literature-linked results**

- *theorem, close match* — Associativity of context composition and permutation equivariance of hole plugging across LSC context grammars. (6 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*


### Nominal Syntax and α-Equivalence for the Linear Substitution Calculus

`PaperLib.Computability.LambdaCalculus.LinearSubstitutionSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/LinearSubstitutionSyntax.lean) · 97 public theorems · 15 definitions · 828 lines

This module develops the universe-polymorphic nominal pre-term syntax of the Linear Substitution Calculus (LSC), together with variable operations, syntactic predicates, permutation and swapping equivariance, and cofinite nominal α-equivalence.

**Main Definitions**

- `LinearSubstitutionCalculus.PreTerm`: raw terms with variables, λ-abstractions, applications, and explicit substitutions `t[x ← u]`.
- `LinearSubstitutionCalculus.PreTerm.size`, `PreTerm.perm`, `PreTerm.swapVar`: structural size, permutation action, and variable transposition on pre-terms.
- `LinearSubstitutionCalculus.PreTerm.fv`, `PreTerm.ofv`, `PreTerm.boundVarList`, `PreTerm.bv`, and `PreTerm.allVars`: free variables, shallow free variables, bound variable lists, bound variable sets, and all occurring variables.
- `LinearSubstitutionCalculus.PreTerm.isLambdaTerm`, `PreTerm.IsValue`, `PreTerm.IsClosed`, and `PreTerm.WellBound`: standard syntactic predicates.
- `LinearSubstitutionCalculus.AlphaEq` and `AlphaEq.setoid`: cofinite nominal α-equivalence and its induced setoid on pre-terms.

**Main Results**

- Group-action laws and equivariance of size, variable sets, syntactic predicates, and `AlphaEq`.
- `AlphaEq.equivalence`, `AlphaEq.size_eq`, `AlphaEq.fv_eq`, `AlphaEq.ofv_eq`, `AlphaEq.isLambdaTerm_iff`, `AlphaEq.isValue_iff`, `AlphaEq.isClosed_iff`.
- `alphaEq_perm_of_eqOn_fv`, `alphaEq_perm_of_idOn_fv`, `AlphaEq.lam_swap`, `AlphaEq.esub_swap`, `AlphaEq.lam_inv`, `AlphaEq.esub_inv`, `AlphaEq.lam_same_iff`, `AlphaEq.esub_same_iff`, and `exists_wellBound_alphaEq`.

**Literature-linked results**

- *theorem, close match* — Equivalence, permutation equivariance, free-variable invariance, and Barendregt-convention well-bound representatives for nominal α-equivalence. (5 declarations; Gabbay & Pitts 2002)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Gabbay & Pitts 2002](https://doi.org/10.1007/s001650200016), *A New Approach to Abstract Syntax with Variable Binding*; [Urban & Kaliszyk 2012](https://doi.org/10.2168/lmcs-8(2:14)2012), *General Bindings and Alpha-Equivalence in Nominal Isabelle*


### α-Equivalence Classes of Linear Substitution Calculus Terms

`PaperLib.Computability.LambdaCalculus.LinearSubstitutionTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/LinearSubstitutionTerm.lean) · 122 public theorems · 17 definitions · 943 lines

This module lifts the nominal pre-term syntax of `PaperLib.Computability.LambdaCalculus.LinearSubstitutionSyntax` to α-equivalence classes `Term V := Quotient (AlphaEq.setoid V)`.

**Main Definitions & Results**

- `LinearSubstitutionCalculus.Term`, `Term.mk`, `Term.var`, `Term.lam`, `Term.app`, `Term.esub`, `Term.perm`, `Term.swapVar`: quotient carrier, constructors, and permutation/swapping actions.
- `Term.size`, `Term.fv`, `Term.ofv`, `Term.isLambdaTerm`, `Term.IsValue`, `Term.IsClosed`: lifted invariants and syntactic predicates.
- Disjointness, injectivity, exact α-renaming (`Term.lam_eq_lam_iff`, `Term.esub_eq_esub_iff`), well-bound representatives (`Term.exists_wellBound_rep`), Barendregt nominal induction (`Term.induction_avoid`, `Term.casesOn_avoid`), and capture-avoiding meta-substitution (`Term.subst`) with its full equational and equivariance API.

**Literature-linked results**

- *theorem, close match* — Exact α-renaming equations, Barendregt nominal induction avoiding a finite variable set, and equivariance of capture-avoiding substitution. (6 declarations; Gabbay & Pitts 2002)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Gabbay & Pitts 2002](https://doi.org/10.1007/s001650200016), *A New Approach to Abstract Syntax with Variable Binding*; [Urban & Kaliszyk 2012](https://doi.org/10.2168/lmcs-8(2:14)2012), *General Bindings and Alpha-Equivalence in Nominal Isabelle*


### Non-Idempotent Intersection Types (Multi Types)

`PaperLib.Computability.LambdaCalculus.MultiTypes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/MultiTypes.lean) · 61 public theorems · 14 definitions · 642 lines

Non-idempotent intersection types (multi types) over a ground constant `norm`, using Mathlib's `Multiset` for multi types and `V →₀ MultiType` for type contexts, proved under standard Lean axioms.

**Main declarations**

- `MultiTypes.PreLinearType`, `MultiTypes.PreLinearType.Equiv`, `MultiTypes.PreLinearType.setoid`, `MultiTypes.PreLinearType.depth`: list-based pre-linear types, permutation equivalence, and depth.
- `MultiTypes.LinearType`, `MultiTypes.MultiType`, `MultiTypes.LinearType.norm`, `MultiTypes.LinearType.arrow`, `MultiTypes.LinearType.depth`: canonical linear/multi types, constructor API (`norm_ne_arrow`, `arrow_inj`), depth bounds, `cases`, `casesOn`, `induction`.
- `MultiTypes.GenericType`, `MultiTypes.GenericType.IsTight`: generic types and tightness.
- `MultiTypes.TypeCtx`, `MultiTypes.TypeCtx.perm`, `MultiTypes.TypeCtx.swapVar`: finitely supported type contexts with permutation, swap, freshness-erasure, and support laws.
- `MultiTypes.exists_distinct_linearTypes`, `MultiTypes.exists_arrow_perm_eq`, `MultiTypes.exists_isTight_and_not_isTight`, `MultiTypes.exists_typeCtx_sum_support`: non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence of pre-linear type permutations, constructor injectivity, structural induction, and additive support algebra for multi-type contexts. (4 declarations; Accattoli, Graham-Lengrand & Kesner 2018)

**Sources**: [Accattoli, Graham-Lengrand & Kesner 2018](https://doi.org/10.1145/3236789), *Tight typings and split bounds*; [de Carvalho 2018](https://doi.org/10.1017/s0960129516000396), *Execution time of λ-terms via denotational semantics and intersection types*; [Bernadet & Lengrand 2013](https://doi.org/10.2168/lmcs-9(4:3)2013), *Non-idempotent intersection types and strong normalisation*


### $\alpha$-Equivalence, Substitution Laws, and Context Invariance for Node Replication

`PaperLib.Computability.LambdaCalculus.NodeReplication.AlphaSubst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/NodeReplication/AlphaSubst.lean) · 39 public theorems · 3 definitions · 1,282 lines

This module develops the $\alpha$-equivalence, capture-avoiding substitution, unfolding, and context-invariance infrastructure on top of `PaperLib.Computability.LambdaCalculus.NodeReplication.Syntax`.

**Main declarations**

- **Free variables, occurrence counts, and permutations**: `NodeReplication.Term.occCount_pos_iff`, `NodeReplication.Term.fv_perm`, `NodeReplication.Term.mem_fv_perm_iff`, `NodeReplication.Term.occCount_perm`, `NodeReplication.Term.level_perm`.
- **$\alpha$-equivalence and quotient terms**: `NodeReplication.AlphaEq.perm`, `NodeReplication.AlphaEq.swapVar`, `NodeReplication.AlphaEq.trans`, `NodeReplication.AlphaEq.equivalence`, `NodeReplication.AlphaEq.lam_congr`, `NodeReplication.AlphaEq.cut_congr`, `NodeReplication.AlphaEq.perm_of_eqOn_fv`, `NodeReplication.AlphaEq.lam_swap`, `NodeReplication.AlphaEq.cut_swap`, `NodeReplication.AlphaEq.size_eq`, `NodeReplication.AlphaEq.fv_eq`, `NodeReplication.AlphaEq.occCount_eq`, `NodeReplication.AlphaEq.isLam_eq`, `NodeReplication.AlphaEq.isPure_iff`, `NodeReplication.AlphaEq.isRTerm_iff`, `NodeReplication.AlphaEq.level_eq`, `NodeReplication.alphaSetoid`, `NodeReplication.AlphaTerm`.
- **Substitution and unfolding**: `NodeReplication.Term.fv_subst`, `NodeReplication.Term.subst_of_notMem_fv`, `NodeReplication.Term.subst_var_eq_self`, `NodeReplication.Term.isRTerm_subst`, `NodeReplication.Term.alphaEq_perm_subst`, `NodeReplication.AlphaEq.subst_congr`, `NodeReplication.Term.alphaEq_subst_lam_of_fresh`, `NodeReplication.Term.alphaEq_subst_cut_of_fresh`, `NodeReplication.Term.alphaEq_subst_comm`, `NodeReplication.Term.alphaEq_subst_swapVar`, `NodeReplication.Term.alphaEq_perm_unfold`, `NodeReplication.AlphaEq.unfold_congr`, `NodeReplication.AlphaTerm.unfold`.
- **Context structural lemmas**: `NodeReplication.Ctx.level_le_level_var`, `NodeReplication.ListCtx.fv_apply`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Equivalence, equivariance, free-variable laws, substitution commutation, and unfolding congruence up to nominal α-equivalence. (7 declarations; Gabbay & Pitts 2002)

**Sources**: [Gabbay & Pitts 2002](https://doi.org/10.1007/s001650200016), *A New Approach to Abstract Syntax with Variable Binding*; [Kesner 2009](https://doi.org/10.2168/lmcs-5(3:1)2009), *A Theory of Explicit Substitutions with Safe and Full Composition*


### Reduction Relations, Cut Measures, Grammars, and Strategies for Node Replication

`PaperLib.Computability.LambdaCalculus.NodeReplication.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/NodeReplication/Reduction.lean) · 135 public theorems · 79 definitions · 1,491 lines

This module defines the operational semantics, termination-measure objects, restricted grammars, skeleton-extraction relations, evaluation strategies, and observational equivalence for the node replication $\lambda$-calculus ($\lambda_R$).

**Main declarations**

- **Contextual closure and $\alpha$-lifting**: `NodeReplication.CtxStep`, `NodeReplication.PreCtxClosure`, `NodeReplication.ctxStep_iff_preCtxClosure`, `NodeReplication.AlphaStep`, `NodeReplication.AlphaTerm.applyCtx`, `NodeReplication.quotRel_alphaSetoid_mk_iff`, `NodeReplication.reflTransGen_quotRel_alphaSetoid_mk_iff`, `NodeReplication.isNormalForm_quotRel_alphaSetoid_mk_iff`.
- **Standard $\lambda$-calculus reductions**: `NodeReplication.RootBeta`, `NodeReplication.StepBeta`, `NodeReplication.StepBetaAlpha`, `NodeReplication.StepWHR`, `NodeReplication.StepWHRAlpha`.
- **Structural permutations and $\lambda_R$ reductions**: `NodeReplication.RootPerm`, `NodeReplication.StepPerm`, `NodeReplication.StepPermAlpha`, `NodeReplication.StepPermStar`, `NodeReplication.RootDB`, `NodeReplication.RootApp`, `NodeReplication.RootDist`, `NodeReplication.RootAbs`, `NodeReplication.RootVar`, `NodeReplication.RootSub`, `NodeReplication.RootR`, `NodeReplication.StepDB`, `NodeReplication.StepSub`, `NodeReplication.StepR`, `NodeReplication.RootPureDB`, `NodeReplication.RootPureApp`, `NodeReplication.RootPureDist`, `NodeReplication.RootPureAbs`, `NodeReplication.RootPureVar`, `NodeReplication.RootPureSub`, `NodeReplication.RootPureR`, `NodeReplication.StepPureSub`, `NodeReplication.StepPureR`, `NodeReplication.StepRestrictedR`.
- **Cut-level measure**: `NodeReplication.CutObj`, `NodeReplication.CutObj.level`, `NodeReplication.CutObj.shift`, `NodeReplication.CutObj.lt`, `NodeReplication.CutObj.esubElems`, `NodeReplication.CutObj.distElems`, `NodeReplication.CutObj.leLevel`, `NodeReplication.CutObj.gtLevel`, `NodeReplication.CutObj.shiftMultiset`, `NodeReplication.Term.cutMeasure`.
- **Restricted grammars, needed variables, and normal forms**: `NodeReplication.Term.IsValue`, `NodeReplication.IsLinearCutValue`, `NodeReplication.IsCommList`, `NodeReplication.IsRestricted`, `NodeReplication.Term.ndv`, `NodeReplication.IsNameNeutral`, `NodeReplication.IsNameNF`, `NodeReplication.IsNeedNeutral`, `NodeReplication.IsNeedNF`.
- **Evaluation strategies, skeletons, and observational equivalence**: `NodeReplication.StepNameDB`, `NodeReplication.StepNameSub`, `NodeReplication.StepName`, `NodeReplication.NaryPureCtx`, `NodeReplication.thetaSkeleton`, `NodeReplication.mfeList`, `NodeReplication.BigStepSkel`, `NodeReplication.RootSkelSS`, `NodeReplication.StepSkelSS`, `NodeReplication.HasSkelSSNF`, `NodeReplication.RootNeedDB`, `NodeReplication.RootNeedSpl`, `NodeReplication.RootNeedSub`, `NodeReplication.RootNeed`, `NodeReplication.StepNeed`, `NodeReplication.ObsEquivR`, `NodeReplication.ObsEquivRTerm`, `NodeReplication.ObsEquivAlpha`.
- **Non-vacuity witnesses**: `NodeReplication.exists_stepDB`, `NodeReplication.exists_stepPerm`, `NodeReplication.exists_isLinearCutValue_and_not`, `NodeReplication.exists_cutObj_lt`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, related* — Strict-order properties of cut-level measures and skeleton-decomposition identities for explicit-substitution sharing terms. (4 declarations; Kesner 2009)

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Kesner 2009](https://doi.org/10.2168/lmcs-5(3:1)2009), *A Theory of Explicit Substitutions with Safe and Full Composition*; [Ariola & Felleisen 1997](https://doi.org/10.1017/s0956796897002724), *The call-by-need lambda calculus*; [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*


### Syntax, Substitution, Contexts, and Levels for the Node Replication Calculus

`PaperLib.Computability.LambdaCalculus.NodeReplication.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/NodeReplication/Syntax.lean) · 244 public theorems · 52 definitions · 1,421 lines

This module defines the syntactic foundations of the node replication $\lambda$-calculus ($\lambda_R$), an explicit-substitution calculus separating sharing (`esub`) from abstraction duplication (`dist`).

**Main declarations**

- **Terms and cut kinds**: `NodeReplication.CutKind`, `NodeReplication.CutKind.isES`, `NodeReplication.Term`, `NodeReplication.Term.esub`, `NodeReplication.Term.dist`, `NodeReplication.Term.idTerm`, `NodeReplication.Term.isLam`, `NodeReplication.Term.isPure`, `NodeReplication.Term.IsPure`, `NodeReplication.Term.isRTerm`, `NodeReplication.Term.IsRTerm`.
- **Variables, size, and levels**: `NodeReplication.Term.fv`, `NodeReplication.Term.bv`, `NodeReplication.Term.occCount`, `NodeReplication.Term.size`, `NodeReplication.Term.level`.
- **Renaming, $\alpha$-equivalence, substitution, and unfolding**: `NodeReplication.freshVar`, `NodeReplication.Term.perm`, `NodeReplication.Term.swapVar`, `NodeReplication.AlphaEq`, `NodeReplication.Term.subst`, `NodeReplication.Term.unfold`.
- **Contexts**: `NodeReplication.PreCtx`, `NodeReplication.Ctx`, `NodeReplication.ListCtx`, `NodeReplication.NeedCtx`, together with hole-filling, capture avoidance, composition, domains, levels, and list-context unfolding.
- **Non-vacuity**: `NodeReplication.exists_isRTerm_not_isPure`, `NodeReplication.exists_not_isRTerm`, `NodeReplication.exists_alphaEq_ne`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, related* — Pure-term unfolding laws and context composition identities. (5 declarations; Kesner 2009)

**Sources**: [Kesner 2009](https://doi.org/10.2168/lmcs-5(3:1)2009), *A Theory of Explicit Substitutions with Safe and Full Composition*; [Ariola & Felleisen 1997](https://doi.org/10.1017/s0956796897002724), *The call-by-need lambda calculus*; [Chang & Felleisen 2012](https://doi.org/10.1007/978-3-642-28869-2_7), *The Call-by-Need Lambda Calculus, Revisited*


### Quantitative Intersection Type System for the Node Replication Calculus

`PaperLib.Computability.LambdaCalculus.NodeReplication.Typing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/NodeReplication/Typing.lean) · 81 public theorems · 15 definitions · 876 lines

This module develops the quantitative (non-idempotent) intersection type system for the node replication calculus (`NodeReplication.Term`), working universe-polymorphically over an arbitrary ground type `B : Type u`:

1. **Typing derivations** (`TypingDeriv`, `MultiTypingDeriv`): proof-relevant inductive trees for `Γ ⊢ t : σ` (`ax`, `abs`, `app`, `ans`, `cut`) and `Γ ⊢ t : M` (`nil`, `cons`), with index transports, `single`/`append`, and zero-multiset inversion.
2. **Typability predicates** (`IsTypableWith`, `IsMultiTypableWith`, `IsTypable`).
3. **Derivation size** (`TypingDeriv.size`, `MultiTypingDeriv.size`): counts `abs`, `app`, `ans`.
4. **Weighted derivation measure** (`measureAux`, `measure`): triple measure `M(Φ, m)` with base measure `D(Φ) = M(Φ, 1)` and first-component identity `(d.measureAux m).1 = d.size`.
5. **Variable renaming** (`rename`, `swapVar`): equivariant permutation and swapping actions preserving derivation size and weighted measure.
6. **Non-vacuity witnesses**: explicit derivations for variables, `λ0. 0`, `0 [0 / 1 2]` and its reduced form, plus untypability witnesses including `(λ0. 0 0) (λ0. 0 0)`.

**Public declarations** (extracted from source; the module docstring lists none)

`castEnv`, `castEnv_def`, `castEnv_rfl`, `castTerm`, `castTerm_def`, `castTerm_rfl`, `castType`, `castType_def`, `castType_rfl`, `castEnv`, `castEnv_def`, `castEnv_rfl`, `castTerm`, `castTerm_def`, `castTerm_rfl`, `castMultiType`, `castMultiType_def`, `castMultiType_rfl`, `single`, `single_def`, `append`, `append_nil_left`, `append_cons_left`, `env_eq_zero_of_zero`, `IsTypableWith`, `isTypableWith_def`, `isTypableWith_iff`, `IsMultiTypableWith`, `isMultiTypableWith_def`, `isMultiTypableWith_iff`, `IsTypable`, `isTypable_def`, `isTypable_iff`, `IsTypableWith.isTypable`, `size_ax`, `size_abs`, `size_app`, `size_ans`, `size_cut`, `size_castEnv` …

**Literature-linked results**

- *theorem, related* — Renaming invariance of derivation size and weighted measures, and untypability of Ω in the quantitative intersection type system. (5 declarations; Bernadet & Lengrand 2013)

**Sources**: [Bernadet & Lengrand 2013](https://doi.org/10.2168/lmcs-9(4:3)2013), *Non-idempotent intersection types and strong normalisation*; [de Carvalho 2018](https://doi.org/10.1017/s0960129516000396), *Execution time of λ-terms via denotational semantics and intersection types*; [Accattoli, Graham-Lengrand & Kesner 2018](https://doi.org/10.1145/3236789), *Tight typings and split bounds*


### Lambda-Definability of Partial Recursive Functions

`PaperLib.Computability.LambdaCalculus.PartrecDefinability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/PartrecDefinability.lean) · 95 public theorems · 42 definitions · 1,416 lines

This module proves under standard Lean axioms that every partial recursive function `f : ℕ →. ℕ` (and every total `Computable` function `f : ℕ → ℕ`) is $\lambda$-definable on Church numerals with strict weak-head non-termination behavior: when `f n` is undefined, the application `t · church n` has no weak head normal form (`Term.NoWhnf`).

**Main declarations**

- `LambdaCalculus.WhnfN`: exact $n$-step weak head reduction with deterministic step dropping.
- `LambdaCalculus.fixApp`: weak-head unfolding fixpoint combinator `W_H · W_H`.
- `LambdaCalculus.scottZero`, `LambdaCalculus.scottSucc`, `LambdaCalculus.scott`, `LambdaCalculus.IsScottWhnf`: Scott numerals and weak head evaluation predicate.
- `LambdaCalculus.churchToScott`, `LambdaCalculus.scottToChurch`: Church–Scott conversions.
- `LambdaCalculus.scottForce`, `LambdaCalculus.strictScott1`, `LambdaCalculus.strictScott2`: strict call-by-name CPS evaluation wrappers.
- `LambdaCalculus.addScott`, `LambdaCalculus.subScott`, `LambdaCalculus.ltScott`, `LambdaCalculus.mulScott`, `LambdaCalculus.natPairScott`, `LambdaCalculus.sqrtScott`, `LambdaCalculus.unpairLeftScott`, `LambdaCalculus.unpairRightScott`: strict arithmetic and Cantor pairing combinators on Scott numerals.
- `LambdaCalculus.partrecCode_scott_definable`: strict Scott-level definability for `Nat.Partrec.Code`.
- `LambdaCalculus.partrecCode_lambda_definable_strict`, `LambdaCalculus.nat_partrec_lambda_definable_strict`, `LambdaCalculus.nat_partrec_lambda_definable`, `LambdaCalculus.computable_lambda_definable`: strict and equational $\lambda$-definability of partial recursive and computable functions on Church numerals.
- `LambdaCalculus.exists_lambda_definable_succ`, `LambdaCalculus.exists_lambda_definable_none_noWhnf`: concrete positive and diverging witnesses.

**Literature-linked results**

- *theorem, exact match* — Every partial recursive (and computable) function on ℕ is λ-definable on Church numerals with strict weak-head non-termination on undefined inputs (Hindley–Seldin, Theorem 4.23). (5 declarations; Hindley & Seldin 2008)
- *theorem, close match* — Kleene's classic theorem establishing λ-definability of all recursive functions. (2 declarations; Kleene 1936)

**Sources**: Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*; [Kleene 1936](https://doi.org/10.1215/s0012-7094-36-00227-2), *λ-definability and recursiveness*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*


### The Silly Milner Abstract Machine (Silly MAM)

`PaperLib.Computability.LambdaCalculus.SillyAbstractMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyAbstractMachine.lean) · 69 public theorems · 18 definitions · 1,185 lines

This module formalizes the Silly Milner Abstract Machine (Silly MAM) for the weak Silly Substitution Calculus (SSC), its read-back into explicit-substitution terms, its qualitative and contextual invariants, and its key machine properties including refined principal projection into the call-by-silly strategy.

**Main Definitions & Results**

- **Machine specification & read-back**: `SillyMAMState`, `SillyMAMLabel`, `envVars`, `pansVars`, `decodeStack`, `decodeEnv`, `decodePansTerm`, `decodePansWeakCtx`, `decodeState`, `SillyMAMState.allBinders`, `SillyMAMState.allVars`, `SillyMAMState.termsOfState`, `SillyMAMStep`, `SillyMAMInit`, and `sillyMAM : AbstractMachine (Term V) (SillyMAMState V) SillyMAMLabel`.
- **Qualitative invariants**: `SillyMAMInvariant`, `sillyMAM_invariant_of_reachable`, `sillyMAM_closure_invariant`, and `sillyMAM_wellBound_invariant`.
- **Contextual read-back invariant**: `isAnswer_decodePansTerm`, `decodePansAuxCtx`, `isAuxWeakCtx_decodePans`, `isAuxWeakCtx_decodeEnv_decodePans`, `isSillyWeakCtx_decodePans_decodeStack`, and `isSillyWeakCtx_decodeEnv_decodePans_decodeStack`.
- **Key machine properties & refined projection**: `sillyMAM_refined_projection_m`, `sillyMAM_refined_projection_e`, `sillyMAM_projection_m`, `sillyMAM_projection_e`, `sillyMAM_search_transparency`, `sillyMAM_search_terminating`, and `sillyMAM_halt`.

**Literature-linked results**

- *theorem, related* — Reachability invariants, principal step projection, search transparency, search termination, and halting property following the abstract-machine distillation recipe. (8 declarations; Accattoli, Barenbaum & Mazza 2014)

**Sources**: [Accattoli, Barenbaum & Mazza 2014](https://arxiv.org/abs/1406.2370), *Distilling Abstract Machines (Long Version)*; [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*


### Implementation Theorems and Structural-Reduction Sharpness for the Silly MAM

`PaperLib.Computability.LambdaCalculus.SillyMachineImpl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyMachineImpl.lean) · 6 public theorems · 12 definitions · 505 lines

This module proves under standard Lean axioms that the Silly Milner Abstract Machine (`sillyMAM`) implements the weak non-erasing Silly Substitution Calculus (`StepWeakNonGC`) up to the reflexive-transitive closure `StredStar` of structural reduction, establishes a concrete counterexample showing that `StredStar` cannot be tightened to single-step `Stred`, and provides positive and negative non-vacuity witnesses over `V = ℕ`.

**Main results**

- `LinearSubstitutionCalculus.sillyMAM_runs_to_evals`: every Silly MAM run from an initial state for `t` distills to a `StepWeakNonGC`-evaluation of exact length `r.principalCount` up to `StredStar`.
- `LinearSubstitutionCalculus.sillyMAM_runs_to_evals_reflTransGen`: reflexive-transitive corollary of `sillyMAM_runs_to_evals`.
- `LinearSubstitutionCalculus.sillyMAM_evals_to_runs`: every big-step `StepWeakNonGC`-evaluation from a closed pure λ-term `t` to an answer `a` is implemented by a terminating Silly MAM run whose final state reads back to a `StredStar`-reduct of `a`.
- `LinearSubstitutionCalculus.not_sillyMAM_runs_to_evals_single_stred`: sharpness counterexample over `V = ℕ` proving that `StredStar` cannot be weakened to single-step `Stred`.
- `LinearSubstitutionCalculus.exists_sillyMAM_final_run_witness`, `LinearSubstitutionCalculus.exists_sillyMAM_not_reachable`: concrete positive and negative reachability witnesses over `V = ℕ`.

**Literature-linked results**

- *theorem, related* — Bi-directional implementation correspondence between Milner-style abstract machine runs and explicit-substitution evaluations up to structural equivalence, plus sharpness witness. (4 declarations; Accattoli, Barenbaum & Mazza 2014)

**Sources**: [Accattoli, Barenbaum & Mazza 2014](https://arxiv.org/abs/1406.2370), *Distilling Abstract Machines (Long Version)*; [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*


### Silly Multi Type System for the Weak Silly Substitution Calculus

`PaperLib.Computability.LambdaCalculus.SillyMultiTypes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyMultiTypes.lean) · 52 public theorems · 16 definitions · 1,335 lines

Quantitative intersection type derivations (`SillyMultiDerivation`) for the weak Silly Substitution Calculus (`WeakSillyCalculus`), using standard Lean axioms: `SillyMultiDerivation`, `HasSillyMultiType`, `Typable`, `cast`, `size`, `IsTight`, `size_ge_add`, `perm`, `swapVar`, multiset splitting/extraction (`many_inv`, `mkSingleton`, `extractSingleton`, `mergeMulti`, `split_multi`, `ax_inv`, `app_inv`), relevance (`support_subset_fv`, `ofv_subset_support`, `ofv_subset_support_linear`, `eq_zero_of_isClosed`, `lam_inv`, `esub_inv`), weak-context linear substitution (`weakCtx_linear_subst`, `weakCtx_anti_linear_subst`), quantitative subject reduction (`rootMult_subject_reduction_exact`, `weak_subject_reduction_mult`, `weak_subject_reduction_exp`, `weak_subject_reduction_gcVal`), correctness (`weak_correctness`, `weak_correctness_non_gcv`), normal-form typability (`weak_normal_forms_typable`, `isAnswer_typable_zero`), subject expansion (`weak_subject_expansion`), open completeness (`weak_completeness`), uniform normalization (`weak_uniform_normalization`), and witnesses on `V = ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`SillyMultiDerivation`, `HasSillyMultiType`, `hasSillyMultiType_def`, `hasSillyMultiType_iff`, `Typable`, `typable_def`, `typable_iff`, `cast`, `cast_def`, `cast_rfl`, `size`, `size_def`, `size_ax`, `size_many`, `size_axLam`, `size_app`, `size_lam`, `size_esub`, `size_cast`, `size_pos`, `IsTight`, `isTight_def`, `isTight_iff`, `size_ge_add`, `perm`, `size_perm`, `swapVar`, `swapVar_def`, `size_swapVar`, `many_inv`, `mkSingleton`, `size_mkSingleton`, `extractSingleton`, `size_extractSingleton`, `mergeMulti`, `split_multi`, `ax_inv`, `app_inv`, `support_subset_fv`, `ofv_subset_support` …

**Literature-linked results**

- *theorem, related* — Quantitative subject reduction, step-count correctness bounds, normal-form typability, subject expansion, completeness, and uniform normalization via non-idempotent multi types. (9 declarations; Accattoli, Graham-Lengrand & Kesner 2018)

**Sources**: [Accattoli, Graham-Lengrand & Kesner 2018](https://doi.org/10.1145/3236789), *Tight typings and split bounds*; [de Carvalho 2018](https://doi.org/10.1017/s0960129516000396), *Execution time of λ-terms via denotational semantics and intersection types*; [Bernadet & Lengrand 2013](https://doi.org/10.2168/lmcs-9(4:3)2013), *Non-idempotent intersection types and strong normalisation*


### Call-by-Silly Strategy

`PaperLib.Computability.LambdaCalculus.SillyStrategy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyStrategy.lean) · 202 public theorems · 37 definitions · 1,465 lines

This module defines auxiliary contexts (`AuxCtx`), silly contexts (`SillyCtx`), the call-by-name and call-by-silly reduction strategies on weak linear substitution terms (`StepNameMult`, `StepNameExp`, `StepCbSMult`, `StepCbSEaa`, `StepCbSEyn`, `StepCbSNonGC`, `StepCbSGCVal`, `StepCbS`), labeled call-by-silly reduction sequences (`CbSLabel`, `StepCbSLabeled`, `CbSSeq`), normal-form characterizations, unique variable-occurrence decomposition, and determinism of all non-erasing call-by-silly and call-by-name rules.

**Public declarations** (extracted from source; the module docstring lists none)

`AuxCtx`, `plug`, `plug_def`, `plug_hole`, `plug_ansEsub`, `plug_esubL`, `capturedVars`, `capturedVars_def`, `capturedVars_hole`, `capturedVars_ansEsub`, `capturedVars_esubL`, `comp`, `comp_def`, `hole_comp`, `ansEsub_comp`, `esubL_comp`, `comp_hole`, `comp_assoc`, `plug_comp`, `capturedVars_comp`, `toWeakCtx`, `toWeakCtx_def`, `toWeakCtx_hole`, `toWeakCtx_ansEsub`, `toWeakCtx_esubL`, `plug_toWeakCtx`, `capturedVars_toWeakCtx`, `toWeakCtx_comp`, `toWeakCtx_injective`, `perm`, `perm_hole`, `perm_ansEsub`, `perm_esubL`, `toWeakCtx_perm`, `plug_perm`, `capturedVars_perm`, `perm_one`, `perm_mul`, `swapVar`, `swapVar_def` …

**Literature-linked results**

- *theorem, related* — Normal-form characterizations and determinism of non-erasing linear substitution strategy rules. (7 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Nakata & Hasegawa 2009](https://doi.org/10.1017/s0956796809990219), *Small-step and big-step semantics for call-by-need*; [Chang & Felleisen 2012](https://doi.org/10.1007/978-3-642-28869-2_7), *The Call-by-Need Lambda Calculus, Revisited*


### Call-by-Silly Strategy: Answer Normalization and GC Diamond Property

`PaperLib.Computability.LambdaCalculus.SillyStrategyDiamond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyStrategyDiamond.lean) · 11 public theorems · 0 definitions · 500 lines

This module establishes the rewriting properties of call-by-silly garbage collection by value (`StepCbSGCVal`) and call-by-name garbage collection by value (`NameClosure RootGCVal`):

1. **Answer invariance and strict-answer normalization**: `IsAnswer.stepCbSGCVal_inv`, `IsAnswer.stepCbSGCVal`, `IsAnswer.stepWeakGCVal_iff_stepCbSGCVal`, and `IsAnswer.exists_stepCbSGCVal_to_isStrictAnswer`.
2. **Context-closure inversion lemmas**: `NameClosure.app_iff`, `NameClosure.esub_iff`, `AuxClosure.esub_iff`, `SillyClosure.app_iff`, and `SillyClosure.esub_iff`.
3. **Diamond property**: `isDiamond_stepNameGCVal` and `isDiamond_stepCbSGCVal`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAnswer.stepCbSGCVal_inv`, `IsAnswer.stepCbSGCVal`, `IsAnswer.stepWeakGCVal_iff_stepCbSGCVal`, `IsAnswer.exists_stepCbSGCVal_to_isStrictAnswer`, `NameClosure.app_iff`, `NameClosure.esub_iff`, `AuxClosure.esub_iff`, `SillyClosure.app_iff`, `SillyClosure.esub_iff`, `isDiamond_stepNameGCVal`, `isDiamond_stepCbSGCVal`

**Literature-linked results**

- *theorem, related* — Answer invariance, strict-answer normalization, and diamond properties for garbage-collection-by-value steps in linear substitution strategies. (5 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*


### Normalization and Maximality of the Call-by-Silly Strategy

`PaperLib.Computability.LambdaCalculus.SillyStrategyMaximality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyStrategyMaximality.lean) · 4 public theorems · 0 definitions · 292 lines

This module establishes that on closed terms of the weak linear substitution calculus, the call-by-silly strategy (`LinearSubstitutionCalculus.StepCbS`) is both normalizing and maximal (longest) among all weak silly substitution calculus (`LinearSubstitutionCalculus.StepWeakSSC`) evaluations to strict answers, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `LinearSubstitutionCalculus.exists_relPow_stepCbS_of_relPow_stepWeakSSC`: whenever a closed term `t` reduces under `StepWeakSSC` in `h` steps to a strict answer `s`, `t` also reduces to `s` under `StepCbS` in some finite number `k` of steps.
- `LinearSubstitutionCalculus.le_length_of_relPow_stepCbS_of_relPow_stepWeakSSC`: whenever a closed term `t` reduces to a strict answer `s` in `h` `StepWeakSSC` steps and `k` `StepCbS` steps, `h ≤ k`.
- `LinearSubstitutionCalculus.cbs_normalizing_and_maximal`: combined normalization and length maximality of `StepCbS` over all weak evaluations to `s`.
- `LinearSubstitutionCalculus.exists_cbs_maximal_witness`: concrete closed terms on `V = ℕ` witnessing both equality (`h = k = 3`) and strict inequality (`h = 3 < 4 = k`).

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*


### Call-by-Silly Strategy: Backward Deformation and Linear GC Postponement

`PaperLib.Computability.LambdaCalculus.SillyStrategyPostponement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyStrategyPostponement.lean) · 9 public theorems · 1 definitions · 1,476 lines

This module establishes the backward context deformation lemmas and linear postponement of garbage collection by value (`StepCbSGCVal`) for the call-by-silly strategy (`StepCbSMult`, `StepCbSEaa`, `StepCbSEyn`, `StepCbSNonGC`, and `StepCbS`):

1. **Backward deformation lemmas**: `nameCtx_plug_var_of_stepNameGCVal` and `sillyCtx_plug_var_of_stepCbSGCVal`.
2. **Local linear postponement**: `local_postponement_stepCbSGCVal_stepCbSMult`, `local_postponement_stepCbSGCVal_stepCbSEaa`, `local_postponement_stepCbSGCVal_stepCbSEyn`, and `local_postponement_stepCbSGCVal_stepCbSNonGC`.
3. **Global linear postponement**: `gc_postponement_cbs` (for labeled `CbSSeq` sequences) and `gc_postponement_cbs_relPow` (for `Relation.RelPow StepCbS`).
4. **Non-vacuity and linearity witnesses** on `V = ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`nameCtx_plug_var_of_stepNameGCVal`, `sillyCtx_plug_var_of_stepCbSGCVal`, `local_postponement_stepCbSGCVal_stepCbSMult`, `local_postponement_stepCbSGCVal_stepCbSEaa`, `local_postponement_stepCbSGCVal_stepCbSEyn`, `local_postponement_stepCbSGCVal_stepCbSNonGC`, `gc_postponement_cbs`, `gc_postponement_cbs_relPow`, `exists_cbsSeq_linear_postponement_witness`

**Literature-linked results**

- *theorem, related* — Backward context deformation and length-preserving local and global postponement of garbage collection over non-erasing linear substitution steps. (8 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Ariola & Felleisen 1997](https://doi.org/10.1017/s0956796897002724), *The call-by-need lambda calculus*


### Strong Bisimulation for Structural Reductions of the Weak Silly Calculus

`PaperLib.Computability.LambdaCalculus.SillyStructuralBisim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyStructuralBisim.lean) · 35 public theorems · 0 definitions · 1,441 lines

This module proves that the applicative structural reduction `StredApp` (`→_{@l}*`), the answer structural reduction `StredAns` (`→_{ans}?`), their sequential composition `Stred` (`→_{@l}* · →_{ans}?`), and its reflexive-transitive closure `StredStar` (`→_{str}*`) are strong bisimulations with respect to weak multiplicative reduction (`StepWeakMult`), weak exponential reduction (`StepWeakExp`), and their union (`StepWeakNonGC`), using standard Lean axioms:

1. **Strong bisimulation for `StredApp`**: `StredApp.bisim_stepWeakMult_left`, `StredApp.bisim_stepWeakMult_right`, `StredApp.bisim_stepWeakExp_left`, `StredApp.bisim_stepWeakExp_right`, and packaged `Relation.IsStrongBisimulation` witnesses.
2. **Strong bisimulation for `StredAns`**: `StredAns.bisim_stepWeakMult_left`, `StredAns.bisim_stepWeakMult_right`, `StredAns.bisim_stepWeakExp_left`, `StredAns.bisim_stepWeakExp_right`, and packaged `Relation.IsStrongBisimulation` witnesses.
3. **Combined bisimulation, postponement, and answer invariance**: `Stred` and `StredStar` strong bisimulations for `StepWeakMult`, `StepWeakExp`, and `StepWeakNonGC`, exact-length `RelPow` and `ReflTransGen` postponement of `StredStar` over `StepWeakNonGC`, and `StredStar.isAnswer_iff`.
4. **Non-vacuity witnesses**: concrete commuting diagrams on `V = ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`StredApp.bisim_stepWeakMult_left`, `StredApp.bisim_stepWeakMult_right`, `isStrongBisimulation_stredApp_stepWeakMult`, `StredApp.bisim_stepWeakExp_left`, `StredApp.bisim_stepWeakExp_right`, `isStrongBisimulation_stredApp_stepWeakExp`, `StredAns.bisim_stepWeakMult_left`, `StredAns.bisim_stepWeakMult_right`, `isStrongBisimulation_stredAns_stepWeakMult`, `StredAns.bisim_stepWeakExp_left`, `StredAns.bisim_stepWeakExp_right`, `isStrongBisimulation_stredAns_stepWeakExp`, `isStrongBisimulation_stred_stepWeakMult`, `isStrongBisimulation_stred_stepWeakExp`, `isStrongBisimulation_stred_stepWeakNonGC`, `Stred.bisim_stepWeakMult_left`, `Stred.bisim_stepWeakMult_right`, `Stred.bisim_stepWeakExp_left`, `Stred.bisim_stepWeakExp_right`, `Stred.bisim_stepWeakNonGC_left`, `Stred.bisim_stepWeakNonGC_right`, `isStrongBisimulation_stredStar_stepWeakMult`, `isStrongBisimulation_stredStar_stepWeakExp`, `isStrongBisimulation_stredStar_stepWeakNonGC`, `StredStar.bisim_stepWeakMult_left`, `StredStar.bisim_stepWeakMult_right`, `StredStar.bisim_stepWeakExp_left`, `StredStar.bisim_stepWeakExp_right`, `StredStar.bisim_stepWeakNonGC_left`, `StredStar.bisim_stepWeakNonGC_right`, `StredStar.postpone_relPow_stepWeakNonGC`, `StredStar.postpone_reflTransGen_stepWeakNonGC`, `StredStar.isAnswer_iff`, `exists_stredApp_stepWeakMult_bisim_witness`, `exists_stredAns_stepWeakExp_bisim_witness`

**Literature-linked results**

- *theorem, related* — Strong bisimulation and exact-length postponement of structural reductions with respect to multiplicative and exponential steps in explicit-substitution calculi. (8 declarations; Accattoli & Kesner 2012)

**Sources**: [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*; [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*


### Structural Reductions for the Weak Silly Calculus

`PaperLib.Computability.LambdaCalculus.SillyStructuralReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/SillyStructuralReduction.lean) · 90 public theorems · 9 definitions · 560 lines

This module develops the two structural reductions `StredApp` (`→_{@l}*`) and `StredAns` (`→_{ans}?`), their concatenation `Stred` (`→_{@l}* · →_{ans}?`), and its reflexive-transitive closure `StredStar` (`→_{str}*`) for the weak Silly Substitution Calculus (`WeakSillyCalculus`), using standard Lean axioms:

1. **Substitution-context closure**: `SubClosure` with context plugging, weak-context embedding, permutation equivariance, and free-variable preservation.
2. **Applicative structural reduction**: `RootStredApp`, `StepStredApp`, and `StredApp`, with equivariance, weak/substitution context plugging, exact free-variable and shallow free-variable invariance, and spine-pulling `StredApp.pull_esub_out_of_apps`.
3. **Answer structural reduction and combined structural reduction**: `RootStredAns`, `StepStredAns`, `StredAns`, `Stred`, and `StredStar`, with equivariance, substitution-context plugging, and exact free-variable and shallow free-variable invariance.
4. **Non-vacuity witnesses**: positive and negative witnesses on `V = ℕ` (`exists_rootStredApp_and_not_rootStredApp`, `exists_rootStredAns_and_not_rootStredAns`).

**Public declarations** (extracted from source; the module docstring lists none)

`SubClosure`, `subClosure_def`, `subClosure_iff`, `SubClosure.of_root`, `SubClosure.plug`, `SubClosure.esub`, `SubClosure.weakClosure`, `SubClosure.perm`, `SubClosure.fv_subset`, `RootStredApp`, `rootStredApp_def`, `rootStredApp_iff`, `RootStredApp.perm`, `RootStredApp.fv_eq`, `RootStredApp.fv_subset`, `RootStredApp.ofv_eq`, `StepStredApp`, `stepStredApp_def`, `stepStredApp_iff`, `StepStredApp.of_root`, `StepStredApp.plug`, `StepStredApp.appL`, `StepStredApp.appR`, `StepStredApp.esubL`, `StepStredApp.esubR`, `StepStredApp.perm`, `StepStredApp.fv_eq`, `StepStredApp.fv_subset`, `StepStredApp.ofv_eq`, `StredApp`, `stredApp_def`, `stredApp_iff`, `StredApp.refl`, `StredApp.trans`, `StredApp.of_root`, `StredApp.of_step`, `StredApp.weakCtx_plug`, `StredApp.subCtx_plug`, `StredApp.appL`, `StredApp.appR` …

**Literature-linked results**

- *theorem, related* — Exact free-variable and shallow free-variable invariance under structural explicit-substitution reductions. (6 declarations; Accattoli & Kesner 2012)

**Sources**: [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*; [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*


### Tight Multi Types, Tight Subject Reduction, and Tight Correctness for Call-by-Silly

`PaperLib.Computability.LambdaCalculus.TightMultiTypes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/TightMultiTypes.lean) · 13 public theorems · 0 definitions · 676 lines

This module develops tight derivations for the quantitative silly multi type system (`MultiTypes.SillyMultiDerivation`) and the call-by-silly evaluation strategy (`LinearSubstitutionCalculus.StepCbS`), using standard Lean axioms:

1. **Tight typing of answers**: `MultiTypes.SillyMultiDerivation.tight_of_isAnswer` shows that any derivation of `Γ ⊢^(m, e) a : norm` for an answer `a` satisfies `Γ = 0`, `m = 0`, and `e = 0`.
2. **Linear substitution in call-by-name and silly contexts**: `MultiTypes.SillyMultiDerivation.nameCtx_linear_subst` and `MultiTypes.SillyMultiDerivation.sillyCtx_linear_subst` refine linear substitution to extract a single linear occurrence `{L'}` and exact exponential decrement `e + e₂ - 1`.
3. **Exact quantitative subject reduction**: `MultiTypes.SillyMultiDerivation.name_subject_reduction_mult`, `MultiTypes.SillyMultiDerivation.name_subject_reduction_exp`, `MultiTypes.SillyMultiDerivation.silly_subject_reduction_mult`, `MultiTypes.SillyMultiDerivation.silly_subject_reduction_eaa`, `MultiTypes.SillyMultiDerivation.silly_subject_reduction_eyn`, and `MultiTypes.SillyMultiDerivation.silly_subject_reduction_exp` prove that every non-erasing call-by-name or call-by-silly step decreases the corresponding resource index by `1`.
4. **Tight correctness for call-by-silly**: `MultiTypes.SillyMultiDerivation.tight_correctness_non_gcv` and `MultiTypes.SillyMultiDerivation.tight_correctness` show that every closed term admitting a tight derivation `0 ⊢^(m, e) t : norm` evaluates via `CbSSeq` to an answer (and via trailing call-by-silly garbage-collection-by-value steps to a weak-normal strict answer) using precisely `m` multiplicative steps and `e` exponential steps.
5. **Non-vacuity witnesses**: positive witness on `V = ℕ` for `(λ0. 0) (λ1. 1)` with indices `(1, 1)` and negative sharpness witness ruling out indices `(1, 0)` for the answer `λ0. 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`tight_of_isAnswer`, `nameCtx_linear_subst`, `sillyCtx_linear_subst`, `name_subject_reduction_mult`, `name_subject_reduction_exp`, `silly_subject_reduction_mult`, `silly_subject_reduction_eaa`, `silly_subject_reduction_eyn`, `silly_subject_reduction_exp`, `tight_correctness_non_gcv`, `tight_correctness`, `exists_tight_correctness_witness`, `not_hasSillyMultiType_lam_one_zero`

**Literature-linked results**

- *theorem, related* — Tight typing of answers, linear substitution extraction, exact resource-decrement subject reduction, and tight correctness bounds following Accattoli, Graham-Lengrand, and Kesner (2018). (11 declarations; Accattoli, Graham-Lengrand & Kesner 2018)

**Sources**: [Accattoli, Graham-Lengrand & Kesner 2018](https://doi.org/10.1145/3236789), *Tight typings and split bounds*; [de Carvalho 2018](https://doi.org/10.1017/s0960129516000396), *Execution time of λ-terms via denotational semantics and intersection types*


### Weak Silly Substitution Calculus: Rewriting, Normal Forms, and Local Termination

`PaperLib.Computability.LambdaCalculus.WeakSillyCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/WeakSillyCalculus.lean) · 129 public theorems · 21 definitions · 1,444 lines

This module develops the weak Silly Substitution Calculus (SSC) over α-equivalence classes `Term V` of Linear Substitution Calculus terms, using standard Lean axioms:

1. **Context and shallow free-variable helpers**: `SubCtx.plug_lam_ne_app`, `SubCtx.plug_lam_ne_var`, `SubCtx.fv_subset_plug`, `WeakCtx.fv_subset_plug`, `SubCtx.exists_disjoint_plug`, `Term.exists_weakCtx_disjoint_of_mem_ofv`, and `Term.mem_ofv_iff_exists_weakCtx`.
2. **Capture-avoiding root and weak reduction relations**: `WeakClosure`, `RootMult`, `RootExp`, `RootGCVal`, `RootGCName`, `StepWeakMult`, `StepWeakExp`, `StepWeakNonGC`, `StepWeakGCVal`, `StepWeakSSC`, `WeakSSCLabel`, `StepWeakSSCLabeled`, and `WeakSSCSeq`, with permutation equivariance, inversion, and free-variable/closedness preservation.
3. **Answers, strict answers, and weak normal forms**: `IsAnswer`, `IsStrictAnswer`, `IsWeakAnswer`, `IsInert`, `IsWeakNormal`, `isNormalForm_stepWeakNonGC_iff_isAnswer`, `isNormalForm_stepWeakSSC_iff_isWeakNormal`, and `IsAnswer.exists_stepWeakGCVal_to_isStrictAnswer`.
4. **Local termination**: `Relation.IsTerminating` for `StepWeakMult` and `StepWeakGCVal` via `Term.size`, and for `StepWeakExp` via `PreTerm.expWeight` and `Term.expWeight`.
5. **Non-vacuity witnesses**: positive and negative witnesses on `V = ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`SubCtx.plug_lam_ne_app`, `SubCtx.plug_lam_ne_var`, `SubCtx.fv_subset_plug`, `WeakCtx.fv_subset_plug`, `SubCtx.exists_disjoint_plug`, `Term.exists_weakCtx_disjoint_of_mem_ofv`, `Term.mem_ofv_iff_exists_weakCtx`, `WeakClosure`, `weakClosure_def`, `weakClosure_iff`, `WeakClosure.of_root`, `WeakClosure.plug`, `WeakClosure.appL`, `WeakClosure.appR`, `WeakClosure.esubL`, `WeakClosure.esubR`, `WeakClosure.perm`, `WeakClosure.not_var`, `WeakClosure.not_lam`, `WeakClosure.app_iff`, `WeakClosure.fv_subset`, `WeakClosure.size_lt`, `WeakClosure.esub_iff`, `RootMult`, `rootMult_def`, `rootMult_iff`, `RootMult.perm`, `RootMult.fv_subset`, `RootMult.size_lt`, `exists_rootMult_app_iff`, `RootExp`, `rootExp_def`, `rootExp_iff`, `RootExp.perm`, `RootExp.fv_subset`, `exists_rootExp_esub_iff`, `RootGCVal`, `rootGCVal_def`, `rootGCVal_iff`, `RootGCVal.perm` …

**Literature-linked results**

- *theorem, related* — Weak normal-form characterization and local termination of multiplicative, garbage-collection, and exponential linear substitution sub-relations. (5 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*; [Guerrieri, Paolini & Della Rocca 2017](https://doi.org/10.23638/lmcs-13(4:29)2017), *Standardization and Conservativity of a Refined Call-by-Value lambda-Calculus*


### Diamond Properties and Local Confluence for the Weak Silly Calculus

`PaperLib.Computability.LambdaCalculus.WeakSillyConfluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/WeakSillyConfluence.lean) · 9 public theorems · 7 definitions · 1,497 lines

This module establishes the foundational confluence properties of the weak silly linear substitution calculus (`StepWeakMult`, `StepWeakExp`, and `StepWeakGCVal`):

1. **Diamond properties**: `RootMult.unique`, `RootGCVal.unique`, `isDiamond_stepWeakMult`, and `isDiamond_stepWeakGCVal`.
2. **Local confluence of weak exponential steps**: via multi-hole weak contexts `MultiWeakCtx`, `esub_multiWeakCtx_stepWeakExp`, and `multiWeakCtx_stepWeakExp`, establishing `isLocallyConfluent_stepWeakExp`.
3. **Substitution-context inversion helpers**: `subCtx_plug_eq_weakCtx_plug_var` and `subCtx_plug_stepWeakExp_inv` for analyzing weak exponential and variable-plugging interactions with substitution contexts.

**Public declarations** (extracted from source; the module docstring lists none)

`RootMult.unique`, `RootGCVal.unique`, `isDiamond_stepWeakMult`, `isDiamond_stepWeakGCVal`, `MultiWeakCtx`, `MultiWeakCtx.hasHole`, `MultiWeakCtx.plug`, `MultiWeakCtx.capturedVars`, `WeakCtx.toMultiWeakCtx`, `esub_multiWeakCtx_stepWeakExp`, `multiWeakCtx_stepWeakExp`, `isLocallyConfluent_stepWeakExp`, `subCtx_plug_eq_weakCtx_plug_var`, `subCtx_plug_stepWeakExp_inv`

**Literature-linked results**

- *theorem, related* — Diamond properties for weak multiplicative and garbage-collection steps and local confluence of weak exponential steps. (5 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Accattoli & Kesner 2012](https://doi.org/10.2168/lmcs-8(1:28)2012), *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*


### Garbage Collection Postponement and Confluence for the Weak Silly Calculus

`PaperLib.Computability.LambdaCalculus.WeakSillyPostponement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/LambdaCalculus/WeakSillyPostponement.lean) · 16 public theorems · 1 definitions · 1,497 lines

This module establishes the global rewriting properties of the weak silly linear substitution calculus (`StepWeakMult`, `StepWeakExp`, `StepWeakGCVal`, `StepWeakNonGC`, and `StepWeakSSC`):

1. **Local and global postponement of garbage collection by value**: `local_postponement_stepWeakGCVal_stepWeakMult`, `local_postponement_stepWeakGCVal_stepWeakExp`, and `gc_postponement_weak`.
2. **Strict strong local commutations and normal-form reflection**: `strictlyStronglyCommutes_stepWeakGCVal_stepWeakMult`, `strictlyStronglyCommutes_stepWeakExp_stepWeakMult`, `strictlyStronglyCommutes_stepWeakExp_stepWeakGCVal`, `isNormalForm_stepWeakNonGC_of_stepWeakGCVal`, `isNormalForm_stepWeakNonGC_of_relPow_stepWeakGCVal`, and `isNormalForm_stepWeakNonGC_of_reflTransGen_stepWeakGCVal`.
3. **Confluence**: `isConfluent_stepWeakMult`, `isConfluent_stepWeakGCVal`, `isConfluent_stepWeakExp`, `isConfluent_stepWeakNonGC`, and `isConfluent_stepWeakSSC`.
4. **Non-vacuity witnesses** on `V = ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`local_postponement_stepWeakGCVal_stepWeakMult`, `local_postponement_stepWeakGCVal_stepWeakExp`, `gc_postponement_weak`, `strictlyStronglyCommutes_stepWeakGCVal_stepWeakMult`, `strictlyStronglyCommutes_stepWeakExp_stepWeakMult`, `strictlyStronglyCommutes_stepWeakExp_stepWeakGCVal`, `isNormalForm_stepWeakNonGC_of_stepWeakGCVal`, `isNormalForm_stepWeakNonGC_of_relPow_stepWeakGCVal`, `isNormalForm_stepWeakNonGC_of_reflTransGen_stepWeakGCVal`, `isConfluent_stepWeakMult`, `isConfluent_stepWeakGCVal`, `isConfluent_stepWeakExp`, `isConfluent_stepWeakNonGC`, `isConfluent_stepWeakSSC`, `exists_weakSSCSeq_gc_postponement_duplication`, `exists_stepWeakSSC_confluence_diamond`

**Literature-linked results**

- *theorem, related* — Local and global garbage-collection postponement, strict strong commutations, normal-form reflection, and Hindley–Rosen confluence for weak linear substitution rewriting. (12 declarations; Accattoli 2018)

**Sources**: [Accattoli 2018](https://doi.org/10.1007/978-3-030-02508-3_3), *Proof Nets and the Linear Substitution Calculus*; [Church & Rosser 1936](https://doi.org/10.1090/s0002-9947-1936-1501858-0), *Some properties of conversion*; [Ariola & Felleisen 1997](https://doi.org/10.1017/s0956796897002724), *The call-by-need lambda calculus*


