# Bushy Tree

Area `PaperLib.Computability.BushyTree` of DeepMind's PaperLib: 8 modules, 514 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 121 | Finite-String Prefix Trees and Bushy Trees |
| `Closure` | 43 | Bushy Closures and Bushy-Closed Sets |
| `Dnc` | 53 | Diagonally Non-Computable Functions and 2-Smallness |
| `KleeneTree` | 35 | The Kleene Binary Tree, Prefix-Tree Graphs, and Non-Computable Rays |
| `OraclePrefix` | 85 | Finite-Prefix Oracle Evaluation for Join and Sequence Oracles |
| `OrderFunction` | 48 | Order Functions, Computable Orders, and Power-of-Two Orders |
| `PrefixFunctional` | 61 | Direct Function-Oracle Prefix Evaluation, Functional Strings, and Code Transformations |
| `VariableBushy` | 68 | Variable-Branching Bushy Trees, Exact Thinning, and Tree-Path Compactness |

### Finite-String Prefix Trees and Bushy Trees

`PaperLib.Computability.BushyTree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/Basic.lean) · 121 public theorems · 18 definitions · 1,204 lines

Foundational combinatorics of finite-string prefix trees over $\mathbb{N}$, $h$-bounded strings and infinite sequences, stems, leaves, $k$-bushy trees, $k$-big sets, and $k$-small sets underlying bushy-tree forcing in computability theory.

**Main declarations**

- Prefix-order helpers & initial segments: `Computability.isPrefix_antisymm`, `Computability.isPrefix_or_isPrefix_of_isPrefix_right`, `Computability.isPrefix_append_singleton_iff`, `Computability.seqPrefix`, `Computability.IsSeqPrefix`, `Computability.isSeqPrefix_iff_eq_seqPrefix`.
- Bounded strings & sequences: `Computability.boundedStrings`, `Computability.boundedSeqs`, `Computability.IsLeBounded`, `Computability.boundedStringsLtLength`, `Computability.finite_boundedStringsLtLength`.
- Prefix trees, stems, leaves, & bushy trees: `Computability.IsPrefixTree`, `Computability.IsTreePath`, `Computability.prefixes`, `Computability.HasTreeStem`, `Computability.immediateChildren`, `Computability.IsTreeLeaf`, `Computability.treeLeaves`, `Computability.exists_mem_treeLeaves_of_mem`, `Computability.IsBushyAbove`, `Computability.isBushyAbove_iff_ncard_of_finite`, `Computability.subset_boundedStrings_of_treeLeaves_subset`, `Computability.heightOneTree`, `Computability.boundedExtTree`.
- Big/small sets & core forcing lemmas: `Computability.IsBigAbove`, `Computability.IsSmallAbove`, `Computability.IsBigAbove.concat`, `Computability.isBigAbove_biUnion`, `Computability.exists_subset_isBushyAbove_of_treeLeaves_subset_union`, `Computability.exists_subset_isBushyAbove_of_treeLeaves_subset_union_two_mul`, `Computability.IsSmallAbove.union`, `Computability.IsSmallAbove.biUnion`, `Computability.IsBigAbove.of_union`, `Computability.IsBigAbove.of_union_two_mul`.

**Literature-linked results**

- *theorem, exact match* — Core bushy-tree combinatorics: the Concatenation Lemma and Leaf-Splitting / smallness additivity theorems. (5 declarations; Kumabe & Lewis 2009; Khan & Miller 2017; Downey & Hirschfeldt 2010)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Kumabe & Lewis 2009](https://doi.org/10.1112/jlms/jdp049), *A fixed-point-free minimal degree*; [Khan & Miller 2017](https://doi.org/10.1017/bsl.2017.12), *Forcing with bushy trees*


### Bushy Closures and Bushy-Closed Sets

`PaperLib.Computability.BushyTree.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/Closure.lean) · 43 public theorems · 2 definitions · 361 lines

Develops the closure operator calculus for $k$-bushy forcing on finite strings $\mathbb{N}^{<\omega}$: the $k$-bushy closure `Computability.bushyClosure k B := {σ | IsBigAbove k σ B}` and the predicate `Computability.IsBushyClosed k B := ∀ ⦃σ⦄, IsBigAbove k σ B → σ ∈ B`.

**Main declarations**

- `Computability.bushyClosure`, `Computability.subset_bushyClosure`, `Computability.bushyClosure_mono_set`, `Computability.bushyClosure_anti_k`, `Computability.bushyClosure_empty`, `Computability.bushyClosure_univ`, `Computability.bushyClosure_zero`, `Computability.bushyClosure_subset_boundedStrings`: the $k$-bushy closure operator, monotonicity/antitonicity, extreme values, and preservation inside $h^{<\omega}$.
- `Computability.isBigAbove_bushyClosure_iff`, `Computability.isSmallAbove_bushyClosure_iff`, `Computability.isSmallAbove_bushyClosure`, `Computability.bushyClosure_bushyClosure`: the Small-Set Closure Lemma and idempotence of `bushyClosure`.
- `Computability.IsBushyClosed`, `Computability.bushyClosure_eq_self_iff`, `Computability.IsBushyClosed.isSmallAbove_of_notMem`, `Computability.IsBushyClosed.notMem_iff_isSmallAbove`, `Computability.isBushyClosed_bushyClosure`, `Computability.isBushyClosed_empty`, `Computability.isBushyClosed_univ`, `Computability.isBushyClosed_boundedStrings`, `Computability.IsBushyClosed.mono_k`, `Computability.IsBushyClosed.inter`, `Computability.IsBushyClosed.sInter`, `Computability.isBushyClosed_inter_boundedStrings`: characterization and closure properties of $k$-bushy-closed sets.
- `Computability.bushyClosure_union_subset`, `Computability.notMem_bushyClosure_union_of_isSmallAbove`, `Computability.exists_extension_isSmallAbove_of_isBigAbove`, `Computability.exists_extension_notMem_of_isBigAbove_and_isBushyClosed`, `Computability.exists_leaf_notMem_bushyClosure`, `Computability.exists_child_notMem_bushyClosure`: additivity of closure, forcing extensions outside a closed/small set, and upward extension lemmas inside $h^{<\omega}$.
- Examples and sharpness: `Computability.isBushyClosed_bushyClosure_two_pair_children`, `Computability.nil_mem_bushyClosure_two_pair_children`, `Computability.not_isBushyClosed_two_pair_children`, `Computability.bushyClosure_inter_boundedStrings_ne`.

**Literature-linked results**

- *theorem, exact match* — Small-Set Closure Lemma, idempotence of k-bushy closure, and forcing-extension lemmas avoiding k-bushy-closed sets. (7 declarations; Kumabe & Lewis 2009; Khan & Miller 2017; Downey & Hirschfeldt 2010)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Kumabe & Lewis 2009](https://doi.org/10.1112/jlms/jdp049), *A fixed-point-free minimal degree*; [Khan & Miller 2017](https://doi.org/10.1017/bsl.2017.12), *Forcing with bushy trees*


### Diagonally Non-Computable Functions and 2-Smallness

`PaperLib.Computability.BushyTree.Dnc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/Dnc.lean) · 53 public theorems · 2 definitions · 551 lines

This module develops relativized diagonally non-computable ($\mathrm{DNC}^X$) functions and their associated diagonal collision set $B_{\mathrm{DNC}}^X \subseteq \omega^{<\omega}$, linking the prefix-tree combinatorics of `PaperLib.Computability.BushyTree.Basic` with the finite-prefix oracle evaluation of `PaperLib.Computability.BushyTree.OraclePrefix`.

**Main declarations**

- Prefix-oracle bridges: `mem_eval_turingJoin_cantorGraph_of_isSeqPrefix`, `mem_eval_turingJoin_cantorGraph_iff_exists_isSeqPrefix`, `mem_eval_turingJoin_cantorGraph_iff_exists_seqPrefix`, `dom_eval_turingJoin_cantorGraph_iff_exists_isSeqPrefix`, `mem_eval_cantorGraph_of_isSeqPrefix`, `mem_eval_cantorGraph_iff_exists_isSeqPrefix`, `mem_eval_cantorGraph_iff_exists_seqPrefix`, `dom_eval_cantorGraph_iff_exists_isSeqPrefix`.
- Zero-index evaluation: `ofNatCode_zero_eq`, `eval_ofNatCode_zero`, `mem_eval_ofNatCode_zero_iff`, `zero_mem_eval_ofNatCode_zero_oracle`, `zero_mem_eval_ofNatCode_zero`.
- Relativized $\mathrm{DNC}^X$ functions: `IsDNCRelativeTo`, `isDNCRelativeTo_def`, `isDNCRelativeTo_iff`, `isDNCRelativeTo_iff_forall_code`, `IsDNCRelativeTo.ne_of_mem_eval`, `isDNCRelativeTo_iff_forall_ne`, `IsDNCRelativeTo.apply_zero_ne_zero`, `IsDNCRelativeTo.one_le_apply_zero`, `not_isDNCRelativeTo_of_apply_zero_eq_zero`, `IsDNCRelativeTo.apply_zero_eq_one_of_lt_two`, `not_isDNCRelativeTo_of_mem_boundedSeqs_of_le_one`, `boundedSeqs_inter_isDNCRelativeTo_eq_empty_of_le_one`, `not_computableIn_of_isDNCRelativeTo`, `not_computable_of_isDNCRelativeTo`, `exists_mem_boundedSeqs_and_isDNCRelativeTo`, `exists_isLeBounded_and_isDNCRelativeTo`, `exists_isDNCRelativeTo`.
- Bad strings & $2$-smallness: `dncBadStrings`, `dncBadStrings_def`, `mem_dncBadStrings_iff`, `nil_notMem_dncBadStrings`, `dncBadStrings_of_isPrefix`, `append_singleton_mem_dncBadStrings_iff`, `isDNCRelativeTo_iff_forall_isSeqPrefix_notMem`, `isDNCRelativeTo_iff_forall_seqPrefix_notMem`, `rePredIn_mem_dncBadStrings`, `isSigma_one_mem_dncBadStrings`, `mem_dncBadStrings_of_isBigAbove_two`, `isBigAbove_two_dncBadStrings_iff`, `isSmallAbove_two_dncBadStrings_iff`, `isSmallAbove_two_dncBadStrings_of_notMem`, `isSmallAbove_two_nil_dncBadStrings`, `exists_append_lt_notMem_dncBadStrings`.
- Witnesses & sharpness: `singleton_mem_dncBadStrings_iff`, `singleton_zero_mem_dncBadStrings`, `singleton_one_notMem_dncBadStrings`, `isBigAbove_one_nil_dncBadStrings`, `not_isSmallAbove_one_nil_dncBadStrings`, `not_isDNCRelativeTo_const_zero`, `exists_not_isDNCRelativeTo`, `exists_mem_dncBadStrings`, `exists_notMem_dncBadStrings`.

**Literature-linked results**

- *theorem, exact match* — Non-computability relative to X and existence of bounded DNC^X functions. (4 declarations; Jockusch 1989; Downey & Hirschfeldt 2010)
- *theorem, exact match* — 2-bushy closure and 2-smallness theorem for the Sigma^0_1(X) forbidden DNC^X string set. (5 declarations; Kumabe & Lewis 2009; Khan & Miller 2017)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Jockusch 1989](https://doi.org/10.1016/s0049-237x(08)70045-4), *Degrees of Functions with no Fixed Points*; [Kumabe & Lewis 2009](https://doi.org/10.1112/jlms/jdp049), *A fixed-point-free minimal degree*; [Khan & Miller 2017](https://doi.org/10.1017/bsl.2017.12), *Forcing with bushy trees*


### The Kleene Binary Tree, Prefix-Tree Graphs, and Non-Computable Rays

`PaperLib.Computability.BushyTree.KleeneTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/KleeneTree.lean) · 35 public theorems · 16 definitions · 805 lines

This module constructs the stagewise-pruned Kleene binary tree `Computability.kleeneTree` over `{0, 1}` together with the rooted prefix-tree graph `Computability.prefixTreeGraph` and its computable realization `Computability.kleeneTreeNatGraph : SimpleGraph ℕ`, establishing the effective failure of König's infinity lemma for highly computable locally finite trees under standard Lean axioms:

1. **Stagewise-pruned Kleene binary tree (`kleeneTree`)**: strings `σ ∈ {0, 1}^*` avoiding every diagonal halting value `y ∈ evaln |σ| c_e e` for `e < |σ|`, with primitive recursive decidability, prefix closure, characterization of infinite paths as `{0, 1}`-valued DNC functions, non-computability of all infinite paths, and classical path existence/infinitude.
2. **Rooted prefix-tree graphs (`prefixTreeGraph`)**: acyclicity, tree structure when `IsPrefixTree T` and `[] ∈ T`, local finiteness and the exact vertex-degree formula on bounded trees, and computable ray-to-path extraction (`exists_computable_isTreePath_of_computable_ray`).
3. **Kleene tree graph and computable tree on `ℕ`**: transporting `kleeneTreeGraph` along a computable bijection `kleeneTreeEnum : ℕ ≃ kleeneTree` yields `kleeneTreeNatGraph` on `ℕ` with computable adjacency, computable vertex degrees, an infinite ray, and zero computable rays.

**Main declarations**

- `Computability.kleeneTree`, `Computability.kleeneTreeBool`, `Computability.primrecPred_mem_kleeneTree`, `Computability.computablePred_mem_kleeneTree`, `Computability.isPrefixTree_kleeneTree`, `Computability.isTreePath_kleeneTree_iff`, `Computability.not_computable_of_isTreePath_kleeneTree`, `Computability.exists_isTreePath_kleeneTree`, `Computability.infinite_kleeneTree`.
- `Computability.prefixTreeGraph`, `Computability.isAcyclic_prefixTreeGraph`, `Computability.isTree_prefixTreeGraph`, `Computability.locallyFinitePrefixTreeGraph`, `Computability.degree_prefixTreeGraph`, `Computability.rayOfTreePath`, `Computability.exists_computable_isTreePath_of_computable_ray`, `Computability.exists_isTreePath_of_ray`.
- `Computability.kleeneTreeGraph`, `Computability.isTree_kleeneTreeGraph`, `Computability.degree_kleeneTreeGraph`, `Computability.nonempty_ray_kleeneTreeGraph`, `Computability.not_computable_ray_kleeneTreeGraph`.
- `Computability.kleeneTreeEnum`, `Computability.kleeneTreeNatGraph`, `Computability.kleeneTreeNatGraphIso`, `Computability.isTree_kleeneTreeNatGraph`, `Computability.computablePred_kleeneTreeNatGraph_adj`, `Computability.computable_degree_kleeneTreeNatGraph`, `Computability.nonempty_ray_kleeneTreeNatGraph`, `Computability.not_computable_ray_kleeneTreeNatGraph`.

**Literature-linked results**

- *theorem, exact match* — Effective failure of König's lemma: Kleene's primitive-recursive binary tree (and corresponding computable locally finite tree graph on N) is infinite and has infinite paths/rays, none of which is computable. (10 declarations; Jockusch & Soare 1972; Soare 1987; Odifreddi 1989; Simpson 2009)

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Simpson 2009](https://doi.org/10.1017/cbo9780511581007), *Subsystems of Second Order Arithmetic*; [Jockusch & Soare 1972](https://doi.org/10.1090/s0002-9947-1972-0316227-0), *Π⁰₁ classes and degrees of theories*


### Finite-Prefix Oracle Evaluation for Join and Sequence Oracles

`PaperLib.Computability.BushyTree.OraclePrefix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/OraclePrefix.lean) · 85 public theorems · 6 definitions · 883 lines

This module develops finite-prefix oracle answer tables and fuel-bounded single-oracle evaluation for total functions `f : ℕ → ℕ` (coded by `cantorGraph f`) and parity joins `X.turingJoin (cantorGraph f)` relative to an arbitrary set oracle `X : Set ℕ`. These primitives serve as the effective backbone for bushy-tree forcing and diagonalization over Baire space.

**Main declarations**

- Answer tables: `Computability.seqPrefixAnswers`, `Computability.joinPrefixAnswers`, `Computability.joinPrefixAnswersBool`, `Computability.joinPrefixAnswersEmpty`, with `_def`, `@[simp, grind =]` evaluators, `<+:` monotonicity, agreement with `Code.setAnswers`, and `Primrec` proofs (`primrec₂_seqPrefixAnswers`, `primrec₂_joinPrefixAnswersBool`, `primrec_joinPrefixAnswersBool`, `primrec₂_joinPrefixAnswersEmpty`).
- Bounded evaluation: `Computability.evalOnSeqPrefix`, `Computability.evalOnJoinSeqPrefix`, `evalOnSeqPrefix_mono`, `evalOnJoinSeqPrefix_mono`, `evalOnSeqPrefix_unique`, `evalOnJoinSeqPrefix_unique`.
- Agreement with `Code.eval`: `mem_eval_cantorGraph_of_evalOnSeqPrefix`, `mem_eval_cantorGraph_iff_exists_evalOnSeqPrefix`, `dom_eval_cantorGraph_iff_exists_evalOnSeqPrefix`, `mem_eval_turingJoin_cantorGraph_of_evalOnJoinSeqPrefix`, `mem_eval_turingJoin_cantorGraph_iff_exists_evalOnJoinSeqPrefix`, `dom_eval_turingJoin_cantorGraph_iff_exists_evalOnJoinSeqPrefix`.
- Computability & decidability: `primrec_evalOnSeqPrefix`, `primrec_evalOnJoinSeqPrefix_empty`, `primrec_evalOnJoinPrefixBool`, `computableIn_evalOnJoinSeqPrefix`, `computablePredIn_evalOnJoinSeqPrefix_eq_some`, `computablePredIn_evalOnJoinSeqPrefix_isSome`, `computablePredIn_evalOnSeqPrefix_eq_some`.
- `ComputablePredIn` closure: `computablePredIn_eq`, `computablePredIn_exists_lt`, `computablePredIn_forall_lt`, `computablePredIn_exists_le`, `computablePredIn_forall_le`, `computablePredIn_exists_lt_of_bound`, `computablePredIn_forall_lt_of_bound`, `computablePredIn_imp`, `computablePredIn_iff_pred`.
- Witnesses: `evalOnJoinSeqPrefix_singleton_zero_zero`, `evalOnJoinSeqPrefix_nil_zero_zero`, `evalOnSeqPrefix_singleton_zero_zero`, `evalOnSeqPrefix_nil_zero_zero`, `evalOnJoinSeqPrefix_oracle_zero`, `evalOnJoinSeqPrefix_oracle_zero_mem_vs_notMem`, `evalOnJoinSeqPrefix_oracle_one_eq_one`, `evalOnJoinSeqPrefix_oracle_one_eq_zero`, `evalOnSeqPrefix_oracle_zero_sep`.

**Literature-linked results**

- *theorem, exact match* — Use principle and prefix-monotonicity characterization of Turing oracle convergence over finite string prefixes. (6 declarations; Soare 1987; Odifreddi 1989)

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*


### Order Functions, Computable Orders, and Power-of-Two Orders

`PaperLib.Computability.BushyTree.OrderFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/OrderFunction.lean) · 48 public theorems · 4 definitions · 400 lines

Foundational theory of order functions $h : \mathbb{N} \to \mathbb{N}$ (monotone unbounded sequences), computable order functions, non-computable order separation via the halting indicator, and power-of-two computable order functions used to calibrate branching bounds in bushy-tree forcing.

**Main declarations**

- Order functions: `Computability.IsOrderFunction`, `Computability.isOrderFunction_def`, `Computability.isOrderFunction_iff`, `Computability.IsOrderFunction.monotone`, `Computability.IsOrderFunction.exists_ge`, `Computability.IsOrderFunction.exists_gt`, `Computability.IsOrderFunction.exists_forall_ge`, `Computability.IsOrderFunction.tendsto_atTop`, `Computability.isOrderFunction_iff_monotone_and_tendsto`, `Computability.isOrderFunction_iff_monotone_and_not_bddAbove`, `Computability.IsOrderFunction.add_const`, `Computability.IsOrderFunction.max_const`, `Computability.IsOrderFunction.exists_forall_max_eq`, `Computability.forall_ge_iff_apply_zero_of_monotone`, `Computability.IsOrderFunction.forall_ge_iff_apply_zero`, `Computability.IsOrderFunction.two_pow`, `Computability.IsOrderFunction.mul_const`, `Computability.isOrderFunction_id`, `Computability.isOrderFunction_succ`, `Computability.not_isOrderFunction_const`.
- Non-computable order separation: `Computability.haltingIndicator`, `Computability.haltingIndicator_def`, `Computability.haltingIndicator_apply`, `Computability.not_computable_haltingIndicator`, `Computability.isOrderFunction_add_haltingIndicator`.
- Computable order functions: `Computability.IsComputableOrder`, `Computability.isComputableOrder_def`, `Computability.isComputableOrder_iff`, `Computability.IsComputableOrder.isOrderFunction`, `Computability.IsComputableOrder.computable`, `Computability.IsComputableOrder.add_const`, `Computability.IsComputableOrder.max_const`, `Computability.IsComputableOrder.two_pow`, `Computability.IsComputableOrder.mul_const`, `Computability.isComputableOrder_id`, `Computability.isComputableOrder_succ`, `Computability.not_isComputableOrder_const`, `Computability.not_isComputableOrder_add_haltingIndicator`, `Computability.exists_isComputableOrder`, `Computability.exists_isOrderFunction_and_not_isComputableOrder`.
- Power-of-two computable orders: `Computability.IsPowTwoOrder`, `Computability.isPowTwoOrder_def`, `Computability.isPowTwoOrder_iff`, `Computability.IsPowTwoOrder.isComputableOrder`, `Computability.IsPowTwoOrder.pos`, `Computability.IsPowTwoOrder.one_le`, `Computability.IsComputableOrder.two_pow_isPowTwoOrder`, `Computability.IsPowTwoOrder.mul_two_pow`, `Computability.IsPowTwoOrder.max_div_two_pow_two`, `Computability.isPowTwoOrder_two_pow_succ`, `Computability.not_isPowTwoOrder_id`.

**Literature-linked results**

- *theorem, exact match* — Uncomputability of the halting-problem indicator function. (1 declaration; Soare 1987; Odifreddi 1989)
- *theorem, exact match* — Tendsto characterization of order functions, existence of non-computable order functions, and construction of power-of-two computable orders. (3 declarations; Downey & Hirschfeldt 2010; Nies 2009)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Khan & Miller 2017](https://doi.org/10.1017/bsl.2017.12), *Forcing with bushy trees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Direct Function-Oracle Prefix Evaluation, Functional Strings, and Code Transformations

`PaperLib.Computability.BushyTree.PrefixFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/PrefixFunctional.lean) · 61 public theorems · 7 definitions · 888 lines

Develops direct finite-prefix evaluation of single-oracle programs (`TauCeti.Oracle.Single.Code`) against total function oracles `f : ℕ → ℕ` and parity joins `X.oracle.turingJoin (f : ℕ →. ℕ)`, contiguous output prefix strings `prefixEvalString`, compactness uniformization, and effective `Code` transformations for avoiding computably enumerable bad-string sets and restricting outputs below computable bounds.

**Main declarations**

- Function-prefix evaluation: `Computability.funPrefixAnswers`, `Computability.funPrefixAnswers_mono`, `Computability.eqOn_funPrefixAnswers_partAnswers`, `Computability.evalOnFunPrefix`, `Computability.evalOnFunPrefix_mono`, `Computability.evalOnFunPrefix_unique`, `Computability.evalOnFunPrefix_bound`, `Computability.primrec_evalOnFunPrefix`, `Computability.mem_eval_coe_of_evalOnFunPrefix`, `Computability.mem_eval_coe_iff_exists_evalOnFunPrefix`.
- Join function-prefix evaluation: `Computability.joinFunPrefixAnswers`, `Computability.joinFunPrefixAnswers_mono`, `Computability.eqOn_joinFunPrefixAnswers_partAnswers`, `Computability.evalOnJoinFunPrefix`, `Computability.evalOnJoinFunPrefix_mono`, `Computability.evalOnJoinFunPrefix_unique`, `Computability.mem_eval_turingJoin_coe_iff_exists_evalOnJoinFunPrefix`, `Computability.computableIn_evalOnJoinFunPrefix`.
- Contiguous prefix strings: `Computability.prefixEvalStringAux`, `Computability.prefixEvalString`, `Computability.length_prefixEvalString_le`, `Computability.getElem_prefixEvalString_eq`, `Computability.length_prefixEvalString_ge_iff`, `Computability.prefixEvalString_mono`, `Computability.primrec₂_prefixEvalString`, `Computability.isSeqPrefix_prefixEvalString`, `Computability.exists_uniform_length_prefixEvalString_of_isCompact`.
- Code transformations & witnesses: `Computability.exists_code_total_avoiding_rePred`, `Computability.exists_code_restrict_lt`, `Computability.evalOnFunPrefix_nil_zero`, `Computability.evalOnFunPrefix_singleton_zero`, `Computability.evalOnFunPrefix_oracle_zero_sep`, `Computability.evalOnJoinFunPrefix_oracle_sep`, `Computability.prefixEvalString_oracle_witness`, `Computability.exists_code_restrict_lt_witness`, `Computability.exists_code_total_avoiding_rePred_witness`.

**Literature-linked results**

- *theorem, close match* — Use-principle equivalence for direct function oracles, compactness uniformization of Turing functionals, and effective code transformations. (5 declarations; Soare 1987; Odifreddi 1989; Khan & Miller 2017)

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Khan & Miller 2017](https://doi.org/10.1017/bsl.2017.12), *Forcing with bushy trees*


### Variable-Branching Bushy Trees, Exact Thinning, and Tree-Path Compactness

`PaperLib.Computability.BushyTree.VariableBushy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/BushyTree/VariableBushy.lean) · 68 public theorems · 7 definitions · 938 lines

Extends `PaperLib.Computability.BushyTree.Basic` and `PaperLib.Computability.BushyTree.Closure` with sharp `(k₁ + k₂ - 1)` constant-bushiness smallness preservation, function-valued (`h : ℕ → ℕ`) bushy trees, big/small sets, and closures, exact thinning (`1 ≤ h₁ n`), infinite tree paths on leafless trees, and Baire-space compactness for `b`-bounded prefix trees.

**Main declarations**

- Sharp `(k₁ + k₂ - 1)` constant splitting: `Computability.exists_subset_isBushyAbove_of_treeLeaves_subset_union_sub_one`, `Computability.IsBigAbove.of_union_sub_one`, `Computability.IsSmallAbove.union_sub_one`, `Computability.not_isSmallAbove_zero_add_two_sub_one_singleton`.
- Variable bushiness & closures: `Computability.IsFunBushyAbove`, `Computability.IsExactFunBushyAbove`, `Computability.HasNoLeaves`, `Computability.IsFunBigAbove`, `Computability.IsFunSmallAbove`, `Computability.funBushyClosure`, `Computability.IsFunBushyClosed`, `Computability.isFunBushyAbove_const_iff`, `Computability.isFunBigAbove_const_iff`, `Computability.isFunSmallAbove_const_iff`, `Computability.funBushyClosure_const`, `Computability.isFunBushyClosed_const_iff`, `Computability.IsExactFunBushyAbove.isFunBushyAbove`.
- Combinatorics & thinning: `Computability.IsFunBigAbove.mono`, `Computability.IsFunSmallAbove.mono`, `Computability.isFunBigAbove_of_mem`, `Computability.isFunSmallAbove_empty`, `Computability.IsFunBigAbove.concat`, `Computability.exists_subset_isFunBushyAbove_of_treeLeaves_subset_union`, `Computability.exists_subset_isFunBushyAbove_of_treeLeaves_subset_union_sub_one`, `Computability.IsFunBigAbove.of_union`, `Computability.IsFunSmallAbove.union`, `Computability.IsFunSmallAbove.union_sub_one`, `Computability.IsFunSmallAbove.biUnion`, `Computability.isFunBigAbove_funBushyClosure_iff`, `Computability.isFunSmallAbove_funBushyClosure`, `Computability.funBushyClosure_funBushyClosure`, `Computability.isFunBushyClosed_funBushyClosure`, `Computability.exists_extension_isFunSmallAbove_of_isFunBigAbove`, `Computability.isFunSmallAbove_union_of_not_isPrefix`, `Computability.exists_isExactFunBushyAbove_subset`.
- Tree paths & compactness: `Computability.exists_isTreePath_of_hasNoLeaves`, `Computability.isCompact_isTreePath_of_subset_boundedStrings`.

**Literature-linked results**

- *theorem, exact match* — Variable-bushiness concatenation, small-set closure, sharp (h1 + h2 - 1) and (k1 + k2 - 1) leaf-splitting theorems, and exact thinning. (8 declarations; Kumabe & Lewis 2009; Khan & Miller 2017)
- *theorem, exact match* — Existence of infinite paths in leafless prefix trees and compactness of path spaces of bounded prefix trees (König's lemma / bounded Baire compactness). (2 declarations; Soare 1987; Odifreddi 1989; Simpson 2009)

**Sources**: [Downey & Hirschfeldt 2010](https://doi.org/10.1007/978-0-387-68441-3), *Algorithmic Randomness and Complexity*; [Nies 2009](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001), *Computability and Randomness*; [Kumabe & Lewis 2009](https://doi.org/10.1112/jlms/jdp049), *A fixed-point-free minimal degree*; [Khan & Miller 2017](https://doi.org/10.1017/bsl.2017.12), *Forcing with bushy trees*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Simpson 2009](https://doi.org/10.1017/cbo9780511581007), *Subsystems of Second Order Arithmetic*


