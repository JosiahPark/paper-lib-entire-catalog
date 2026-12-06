# Formal Language

Area `PaperLib.Computability.FormalLanguage` of DeepMind's PaperLib: 17 modules, 943 public theorems, 262 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntimirovDFAGreibachInterop/AntimirovGreibachBridge` | 67 | Antimirov Partial Derivatives, Finite Automata, and Right-Linear Greibach Normal Form |
| `DTreeQBFGameSearchInterop/DecisionTreeSearchCNFRefutationQBFGameBridge` | 92 | Decision-Tree CNF Refutations, Quantifier-Prefix Duality, and QBF Game Strategies |
| `FactorizationForest` | 12 | Simon's Factorization Forest Theorem and Bojańczyk's Well-Typed Regular Expressions |
| `FactorizationTree` | 64 | Factorization Trees, Group Factorization Forests, and Green's Relations |
| `GraphGrammar/GraphLanguageOps` | 35 | Gluing Operations and Graph Language Constructors |
| `GraphGrammar/LabeledGraph` | 81 | Labeled Multigraphs, Disjoint Sums, and Canonical Realization on `ℕ` |
| `LanguageReachability` | 49 | Formal Language Reachability on Labeled Directed Graphs |
| `MazurkiewiczNormalForm` | 24 | Lexicographic Normal Forms and Predictive Membership for Mazurkiewicz Traces |
| `MazurkiewiczTrace` | 71 | Mazurkiewicz Traces over Concurrent Alphabets |
| `MonomialVarieties` | 5 | Language Varieties of $\mathbf{DA}$ and $\mathbf{DO}$ |
| `MyhillNerodeBrzozowski/SyntacticMonoidBrzozowski` | 113 | Myhill-Nerode Theorem, Syntactic Monoid, Brzozowski Derivatives, and Minimization |
| `ParikhGroup` | 35 | Parikh Images, Commutative Closure of Group Languages, and Relational Morphisms |
| `SchutzenbergerDecomposition` | 2 | Schützenberger Decomposition for Varieties $\mathbf{DA}$ and $\mathbf{DO}$ |
| `Shuffle` | 62 | Shuffle Product of Finite Words and Languages |
| `SimpleMaximalInterop/PostSimpleFriedbergMaximalDegreeBridge` | 60 | Post Simple Sets, Hyperhypersimple Sets, Friedberg Maximal Sets, and Sacks Splitting Degrees |
| `StarFreeRegex/GeneralizedExpressions` | 117 | Regular Expressions, Complemented Generalized Expressions, and Star-Free Fragment |
| `UnambiguousMonomials` | 54 | Unambiguous Monomials and District Group Monomials |

### Antimirov Partial Derivatives, Finite Automata, and Right-Linear Greibach Normal Form

`PaperLib.Computability.FormalLanguage.AntimirovDFAGreibachInterop.AntimirovGreibachBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/AntimirovDFAGreibachInterop/AntimirovGreibachBridge.lean) · 67 public theorems · 9 definitions · 1,450 lines

This module unifies Antimirov regular-expression partial-derivative systems (`AntimirovChart`), finite deterministic automata (`FinDFA`, `FinDFA.ofEquiv`, `FinDFA.boolFunEquivFin`), and right-linear Greibach normal form grammars (`IsGreibachNormalForm`, `IsGreibachTwoNormalForm`) under standard Lean axioms:

1. **Antimirov star height, finite sums, and partial-derivative semantics**: exact formulas for `PaperLib.RegularExpression.starHeight` over `PaperLib.RegularExpression.sumList` and `PaperLib.RegularExpression.sumExpr` (`antimirov_starHeight_sumExpr_max_simp`), monotonicity of star height under `PaperLib.RegularExpression.ExprStep` and `PaperLib.RegularExpression.pderivBound`, and the Antimirov language characterization linking `RegularExpression.matches'` to `PaperLib.RegularExpression.ExprTerminates` and `PaperLib.RegularExpression.ExprStep`.
2. **Exact `|w|`-step derivation lengths in Greibach normal form**: step-indexed derivations `DerivesN`, terminal-count invariance, and `greibachNormalForm_wordLen_derivBound` proving that every Greibach-normal-form derivation of a word `w` has length exactly `w.length`, with a concrete witness on `ContextFreeGrammar.sampleGNFGrammar`.
3. **Explicit translation from `ε`-free `FinDFA` and `FinDFA.ofEquiv` to right-linear Greibach 2-normal form**: `IsRightLinearGNF`, `finDFAToRightLinearGrammar`, exact language equality, and `finDFA_toRightLinear_isGreibachNormal`.
4. **Antimirov partial-derivative right-linear GNF grammar and powerset `FinDFA` determinization**: `antimirovToRightLinearGrammar`, `antimirovDeterminizeDFA`, and the resulting Hankel communication-matrix rank bound via `finDFA_communicationMatrix_rankBound`.
5. **Cross-stack parity witness**: `parityRegex`, `parityDFA_hankel_rank_eq_two`, `parityDFA_toRightLinear_derivesN_three`, and `parityRegex_antimirov_toRightLinear_bridge`, unifying `parityDFA`, `parityHankelMatrix` (rank and approximate rank `2`), right-linear Greibach normal form with exact `|w|`-step derivations, and an explicit Antimirov regular expression, together with a strict separation witness showing `sampleGNFGrammar` is in Greibach 2-normal form without being right-linear.

**Main definitions**

- `PaperLib.Computability.AntimirovGreibachRankInterop.DerivesN`: exact `n`-step derivation relation in a context-free grammar.
- `PaperLib.Computability.AntimirovGreibachRankInterop.terminalCount`: number of terminal symbols occurring in a sentential form.
- `PaperLib.Computability.AntimirovGreibachRankInterop.IsRightLinearGNF`: predicate selecting right-linear Greibach normal form grammars (`A → a` or `A → a B`).
- `PaperLib.Computability.AntimirovGreibachRankInterop.finDFAToRightLinearGrammar`: explicit right-linear Greibach 2-normal form grammar constructed from a `FinDFA`.
- `PaperLib.Computability.AntimirovGreibachRankInterop.antimirovToRightLinearGrammar`: direct right-linear Greibach 2-normal form grammar built from the Antimirov partial-derivative closure.
- `PaperLib.Computability.AntimirovGreibachRankInterop.antimirovDeterminizeDFA`: powerset determinization of the Antimirov partial-derivative system as a `FinDFA`.
- `PaperLib.Computability.AntimirovGreibachRankInterop.parityRegex`: explicit regular expression over `Bool` recognizing words with an odd number of `true` entries.

**Main results**

- `PaperLib.Computability.AntimirovGreibachRankInterop.starHeight_le_of_exprStep`, `PaperLib.Computability.AntimirovGreibachRankInterop.starHeight_le_of_mem_pderivBound`: star-height monotonicity under Antimirov partial-derivative steps and `pderivBound`.
- `PaperLib.Computability.AntimirovGreibachRankInterop.nil_mem_matches'_iff_exprTerminates`, `PaperLib.Computability.AntimirovGreibachRankInterop.cons_mem_matches'_iff_exists_exprStep`: Antimirov's partial-derivative language characterization.
- `PaperLib.Computability.AntimirovGreibachRankInterop.greibachNormalForm_wordLen_derivBound`, `PaperLib.Computability.AntimirovGreibachRankInterop.greibachNormalForm_language_derivBound`: exact `|w|`-step derivation-length theorem in Greibach normal form grammars.
- `PaperLib.Computability.AntimirovGreibachRankInterop.IsRightLinearGNF.isGreibachTwoNormalForm`, `PaperLib.Computability.AntimirovGreibachRankInterop.IsRightLinearGNF.isGreibachNormalForm`: inclusion of right-linear Greibach grammars in Greibach 2-normal and Greibach normal forms.
- `PaperLib.Computability.AntimirovGreibachRankInterop.finDFA_toRightLinear_isGreibachNormal`, `finDFA_ofEquiv_toRightLinear_isGreibachNormal`, `PaperLib.Computability.AntimirovGreibachRankInterop.finDFA_comap_toRightLinear_language`: language-preserving translation from `ε`-free `FinDFA`s to right-linear Greibach 2-normal form.
- `PaperLib.Computability.AntimirovGreibachRankInterop.antimirov_toRightLinear_isGreibachNormal`, `PaperLib.Computability.AntimirovGreibachRankInterop.antimirovDeterminizeDFA_accepts`, `PaperLib.Computability.AntimirovGreibachRankInterop.antimirov_hankelMatrix_rankBound`: Antimirov right-linear GNF translation, powerset determinization, and Hankel matrix rank bound.
- `PaperLib.Computability.AntimirovGreibachRankInterop.parityRegex_matches'_eq_parityDFA_accepts`, `PaperLib.Computability.AntimirovGreibachRankInterop.parityDFA_hankel_rank_eq_two`, `PaperLib.Computability.AntimirovGreibachRankInterop.parityDFA_toRightLinear_derivesN_three`, `PaperLib.Computability.AntimirovGreibachRankInterop.parityRegex_antimirov_toRightLinear_bridge`: cross-stack equivalence between `parityRegex`, `parityDFA`, Hankel rank `2`, and Greibach forms.

**Literature-linked results**

- *theorem, close match* — Star-height monotonicity under Antimirov partial-derivative steps and coalgebraic language characterization via nullability and partial derivatives. (4 declarations; Kozen 1994; Hopcroft & Ullman 1979)
- *theorem, exact match* — Exact word-length derivation-step bound for grammars in Greibach normal form (|w| steps to derive w) and right-linear GNF predicate. (5 declarations; Hopcroft & Ullman 1979)
- *theorem, close match* — Equivalence-preserving translations from finite DFAs and Antimirov partial-derivative charts to right-linear Greibach normal form grammars, subset determinization, and Hankel matrix rank bound. (9 declarations; Hopcroft & Ullman 1979; Eilenberg 1974)

**Sources**: Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*; [Kozen 1994](https://doi.org/10.1006/inco.1994.1037), *A Completeness Theorem for Kleene Algebras and the Algebra of Regular Events*


### Decision-Tree CNF Refutations, Quantifier-Prefix Duality, and QBF Game Strategies

`PaperLib.Computability.FormalLanguage.DTreeQBFGameSearchInterop.DecisionTreeSearchCNFRefutationQBFGameBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/DTreeQBFGameSearchInterop/DecisionTreeSearchCNFRefutationQBFGameBridge.lean) · 92 public theorems · 20 definitions · 1,384 lines

This module bridges Boolean query trees (`QueryComplexity.DTree`, `QueryComplexity.DTree.numEdges`, `QueryComplexity.DTree.ReadOnce`, `QueryComplexity.DTree.paths`) with prenex quantified Boolean formulas (`PaperLib.ProofComplexity.Quantifier`, `PaperLib.ProofComplexity.Quantifier.dual`, `PaperLib.ProofComplexity.QuantifierPrefix`, `PaperLib.ProofComplexity.Clause`, `PaperLib.ProofComplexity.CNF`, `PaperLib.ProofComplexity.QCNF`) and their two-player evaluation game semantics (`PaperLib.ProofComplexity.QCNF.evalFrom`, `PaperLib.ProofComplexity.QCNF.IsTrue`, `PaperLib.ProofComplexity.QCNF.IsFalse`, `ProofComplexity.IsForallStrategy`, `ProofComplexity.IsExistentialStrategy`).

**Main declarations**

- `Computability.DTreeQBFCookReckhowInterop.IsDTreeCNFRefutation`: false-clause Boolean decision-tree refutations of propositional CNFs, with structural restriction predicates (`IsDTreeCNFRefutationUnder`) and root-to-leaf path characterization (`isDTreeCNFRefutation_iff_paths`).
- `Computability.DTreeQBFCookReckhowInterop.dtree_leafFalsifiedClause_certifies_unsatCNF`: soundness of false-clause decision-tree refutations for CNF unsatisfiability.
- `Computability.DTreeQBFCookReckhowInterop.compileListTree`, `Computability.DTreeQBFCookReckhowInterop.pruneDTree`: universe-polymorphic read-once tree compilation and redundant-query pruning without increasing leaf count, edge count, or depth.
- `Computability.DTreeQBFCookReckhowInterop.isUnsatisfiable_iff_exists_readOnce_dtreeRefutation`: soundness and completeness of read-once decision-tree CNF refutations.
- `Computability.DTreeQBFCookReckhowInterop.dualQuantifierPrefix`, `Computability.DTreeQBFCookReckhowInterop.evalPrefixFrom`, `Computability.DTreeQBFCookReckhowInterop.qcnf_evalFrom_deMorgan_quantifierDual_simp`: quantifier-prefix dualization and exact De Morgan game duality for `QCNF.evalFrom`.
- `Computability.DTreeQBFCookReckhowInterop.qcnf_allForall_isTrue_iff_tautology` and `Computability.DTreeQBFCookReckhowInterop.qcnf_allExists_notIsTrue_iff_unsatCNF`: exact specializations of `QCNF.IsTrue` to purely universal tautologies and purely existential unsatisfiable CNFs.
- `Computability.DTreeQBFCookReckhowInterop.DTreeRespectsBlock`, `Computability.DTreeQBFCookReckhowInterop.IsReadOnceForallTreeStrategy`, `Computability.DTreeQBFCookReckhowInterop.IsReadOnceExistentialTreeStrategy`, `Computability.DTreeQBFCookReckhowInterop.qcnf_isFalse_iff_exists_readOnceForallTreeStrategy`: soundness and completeness of read-once block-respecting decision-tree strategies for QBF evaluation games.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Combinatorial size/depth bounds for Boolean decision trees and redundant-query pruning into read-once trees without increasing leaves, edges, or depth. (5 declarations; Jukna 2011; Arora & Barak 2009)
- *theorem, exact match* — Soundness and completeness of (read-once) decision-tree falsified-clause search trees as a propositional CNF refutation proof system (equivalent to tree-like resolution). (5 declarations; Cook & Reckhow 1979; Jukna 2011)
- *theorem, exact match* — Quantifier-prefix De Morgan duality and game-theoretic characterization of QBF falsity via block-respecting read-once universal decision-tree countermodel strategies. (8 declarations; Chandra, Kozen & Stockmeyer 1981; Giunchiglia, Narizzano & Tacchella 2006; Arora & Barak 2009)

**Sources**: [Cook & Reckhow 1979](https://doi.org/10.2307/2273702), *The relative efficiency of propositional proof systems*; [Giunchiglia, Narizzano & Tacchella 2006](https://doi.org/10.1613/jair.1959), *Clause/Term Resolution and Learning in the Evaluation of Quantified Boolean Formulas*; [Chandra, Kozen & Stockmeyer 1981](https://doi.org/10.1145/322234.322243), *Alternation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*


### Simon's Factorization Forest Theorem and Bojańczyk's Well-Typed Regular Expressions

`PaperLib.Computability.FormalLanguage.FactorizationForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/FactorizationForest.lean) · 12 public theorems · 8 definitions · 1,257 lines

This module formalizes Imre Simon's Factorization Forest Theorem for finite monoids and Mikołaj Bojańczyk's corollary on covering free monoids by finite unions of well-typed regular expressions, building on `PaperLib.Computability.FormalLanguage.FactorizationTree` under standard Lean axioms.

**Main definitions**

- `PaperLib.FormalLanguage.PlusRegex`: regular expressions built from letters, union, concatenation, and Kleene plus.
- `PaperLib.FormalLanguage.PlusRegex.lang`: language of nonempty words generated by a `PlusRegex`.
- `PaperLib.FormalLanguage.PlusRegex.IsWellTyped`: well-typedness of a `PlusRegex` with respect to `f : α → M`, requiring every subexpression to be monochromatic under `evalWord f`.

**Main results**

- `PaperLib.FormalLanguage.exists_factorizationTree_of_finite`: **Simon's Factorization Forest Theorem** — for any monoid homomorphism from `List α` into a finite monoid `M`, there is a uniform height bound `H` such that every nonempty word admits a valid factorization tree of height at most `H`.
- `PaperLib.FormalLanguage.exists_wellTyped_plusRegex_covering`: **Bojańczyk's Theorem** — for any finite alphabet `α` and homomorphism into a finite monoid `M`, there is a finite family of well-typed `PlusRegex` expressions covering all nonempty words in `List α`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Simon's Factorization Forest Theorem and Bojańczyk's Well-Typed Regular Expressions. (12 declarations; Simon 1990; Bojańczyk 2006)

**Sources**: Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*; [Simon 1990](https://doi.org/10.1016/0304-3975(90)90047-l), *Factorization forests of finite height*; [Bojańczyk 2006](https://doi.org/10.1007/bfb0013112), *Properties of factorization forests*


### Factorization Trees, Group Factorization Forests, and Green's Relations

`PaperLib.Computability.FormalLanguage.FactorizationTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/FactorizationTree.lean) · 64 public theorems · 16 definitions · 1,355 lines

This module defines word evaluation in monoids, factorization trees and their validity, and establishes the two foundational algebraic layers of Imre Simon's Factorization Forest Theorem: finite-group factorization forests (height at most `4 * r`) and Green's relations, stability, and Green's theorem in finite subsemigroups of a monoid.

**Main definitions**

- `PaperLib.FormalLanguage.evalWord`: evaluation of a word `List α` in a monoid `M` under `f : α → M`.
- `PaperLib.FormalLanguage.FactorizationTree`: unlabelled factorization trees with leaves, binary nodes, and multi-way idempotent nodes.
- `PaperLib.FormalLanguage.FactorizationTree.IsWellFormed`: validity of a factorization tree under `f : α → M`, requiring every idempotent node to have at least two children all evaluating to the same idempotent element of `M`.
- `PaperLib.FormalLanguage.GreenRLe`, `PaperLib.FormalLanguage.GreenLLe`, `PaperLib.FormalLanguage.GreenJLe`, `PaperLib.FormalLanguage.GreenREq`, `PaperLib.FormalLanguage.GreenLEq`, `PaperLib.FormalLanguage.GreenHEq`, `PaperLib.FormalLanguage.GreenJEq`: Green's preorders and equivalence relations relative to a finite multiplicative subset `S ⊆ M`.
- `PaperLib.FormalLanguage.GreenHClass`: the `H`-class of an element `x₀` in a finite subsemigroup `S`.

**Main results**

- `PaperLib.FormalLanguage.FactorizationTree.isWellFormed_subst_of_mul_map`: leaf substitution along any multiplicative map preserves factorization-tree validity.
- `PaperLib.FormalLanguage.exists_factorizationTree_group`: every nonempty word over a group `G` with at most `r` distinct prefix products admits a valid factorization tree of height `≤ 4 * r`.
- `PaperLib.FormalLanguage.greenREq_of_rLe_of_jEq` and `PaperLib.FormalLanguage.greenLEq_of_lLe_of_jEq`: finite-semigroup stability for Green's `R`- and `L`-relations.
- `PaperLib.FormalLanguage.exists_greenHClass_group_ops`: Green's Theorem — an `H`-class containing `x₀, y₀` with `x₀ * y₀` in the same `J`-class forms a group under the ambient monoid multiplication.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Factorization Trees, Group Factorization Forests, and Green's Relations. (64 declarations; Green 1951; Simon 1990; Bojańczyk 2006)

**Sources**: Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*; [Green 1951](https://doi.org/10.2307/1969317), *On the Structure of Semigroups*; [Simon 1990](https://doi.org/10.1016/0304-3975(90)90047-l), *Factorization forests of finite height*; [Bojańczyk 2006](https://doi.org/10.1007/bfb0013112), *Properties of factorization forests*


### Gluing Operations and Graph Language Constructors

`PaperLib.Computability.FormalLanguage.GraphGrammar.GraphLanguageOps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/GraphGrammar/GraphLanguageOps.lean) · 35 public theorems · 17 definitions · 758 lines

This module develops vertex-gluing and central-hub star-gluing operations on multigraphs (`joinTwoGraph`, `starJoinGraphs`) together with isomorphism-closed operations on labeled and unlabeled multigraph languages over `(ℕ, ℕ)` (`disjointSumLang`, `kleeneSumLang`, `kleeneSumPosLang`, `underlyingLang`, `chainConcatUnderlying`, `starConcatUnderlying`, `starConcatPosUnderlying`), as well as finite edge-list multigraph constructors.

**Main definitions**

- `PaperLib.GraphGrammar.joinTwoGraph`, `PaperLib.GraphGrammar.starJoinGraphs`: bridge-edge gluing of two multigraphs and central-hub star gluing of a finite list of multigraphs.
- `PaperLib.GraphGrammar.disjointSumLang`, `PaperLib.GraphGrammar.kleeneSumLang`, `PaperLib.GraphGrammar.kleeneSumPosLang`, `PaperLib.GraphGrammar.underlyingLang`, `PaperLib.GraphGrammar.chainConcatUnderlying`, `PaperLib.GraphGrammar.starConcatUnderlying`, `PaperLib.GraphGrammar.starConcatPosUnderlying`: isomorphism-closed graph language operations.
- `PaperLib.GraphGrammar.ofEdgeList`, `PaperLib.GraphGrammar.pathTwoGraph`: finite multigraph constructors from explicit edge lists on `(ℕ, ℕ)`.

**Main results**

- `PaperLib.GraphGrammar.listSumGraphIso`, `PaperLib.GraphGrammar.joinTwoGraphIso`, `PaperLib.GraphGrammar.starJoinGraphsIso`: isomorphism congruences for list sums, bridge-edge gluing, and central-hub star gluing.
- `PaperLib.GraphGrammar.underlyingLang_disjointSumLang`, `PaperLib.GraphGrammar.underlyingLang_kleeneSumLang`, `PaperLib.GraphGrammar.underlyingLang_kleeneSumPosLang`: commutation of the underlying-graph functor with disjoint sum and Kleene sums.

**Literature-linked results**

- *theorem, close match* — Finiteness preservation, isomorphism closure, and forgetful-functor compatibility of graph-language sum and Kleene closure constructors. (6 declarations; Courcelle & Engelfriet 2012)

**Sources**: [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*


### Labeled Multigraphs, Disjoint Sums, and Canonical Realization on `ℕ`

`PaperLib.Computability.FormalLanguage.GraphGrammar.LabeledGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/GraphGrammar/LabeledGraph.lean) · 81 public theorems · 23 definitions · 926 lines

Flags: 3 formalization caveats

This module develops finite vertex- and edge-labeled multigraphs built over Mathlib's `Graph V E` and TauCeti's multigraph isomorphisms `Graph.Iso`, together with relabeling, binary and iterated disjoint sums, and canonical embeddings into `(ℕ, ℕ)`.

**Main definitions**

- `PaperLib.Graph.IsFinite`: finiteness of an undirected multigraph (both vertex and edge sets are finite).
- `PaperLib.Graph.sumGraph`, `PaperLib.Graph.listSumGraph`: binary and list-indexed disjoint sums of multigraphs.
- `PaperLib.GraphGrammar.LabeledGraph`, `PaperLib.GraphGrammar.LabeledGraph.IsFinite`, `PaperLib.GraphGrammar.LabeledGraph.IsEmpty`, `PaperLib.GraphGrammar.LabeledGraph.empty`, `PaperLib.GraphGrammar.LabeledGraph.singleVertex`: `(VLab, ELab)`-labeled multigraphs, finiteness, emptiness, and canonical empty and single-vertex constructors on `(ℕ, ℕ)`.
- `PaperLib.GraphGrammar.LabeledGraph.IsIso`: label-preserving multigraph isomorphism.
- `PaperLib.GraphGrammar.LabeledGraph.relabel`, `PaperLib.GraphGrammar.LabeledGraph.relabelVertices`: alphabet and vertex relabelings.
- `PaperLib.GraphGrammar.LabeledGraph.sumGraph`, `PaperLib.GraphGrammar.LabeledGraph.listSumGraph`: binary and iterated disjoint sums of labeled multigraphs.

**Main results**

- `PaperLib.Graph.sumGraphCommIso`, `PaperLib.Graph.sumGraphAssocIso`, `PaperLib.Graph.sumGraphEmptyLeftIso`, `PaperLib.Graph.sumGraphEmptyRightIso`: commutative monoid laws up to isomorphism for binary multigraph disjoint sum.
- `PaperLib.Graph.IsFinite.exists_isIso_nat`, `PaperLib.GraphGrammar.LabeledGraph.IsFinite.exists_isIso_nat`: canonical realization of every finite (unlabeled or labeled) multigraph on `(ℕ, ℕ)`.
- `PaperLib.GraphGrammar.LabeledGraph.sumGraph_comm_isIso`, `PaperLib.GraphGrammar.LabeledGraph.sumGraph_assoc_isIso`, `PaperLib.GraphGrammar.LabeledGraph.listSumGraph_append_isIso`: isomorphism laws for binary and iterated disjoint sums of labeled multigraphs.

**Literature-linked results**

- *theorem, close match* — Commutative monoid laws (up to isomorphism) for disjoint union of multigraphs and labeled multigraphs, and canonical realization of every finite labeled multigraph on (ℕ, ℕ). (7 declarations; Courcelle & Engelfriet 2012; Diestel 2025)

**Sources**: [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Formal Language Reachability on Labeled Directed Graphs

`PaperLib.Computability.FormalLanguage.LanguageReachability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/LanguageReachability.lean) · 49 public theorems · 25 definitions · 1,119 lines

General language-theoretic and graph-reachability foundations under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite labeled directed graphs and language reachability (`PaperLib.FormalLanguage`)**: `PaperLib.FormalLanguage.FinLabeledDigraph`, `PaperLib.FormalLanguage.FinLabeledDigraph.Walk`, its bridge to `Cslib.LTS.MTr`, and `PaperLib.FormalLanguage.LanguageReachable`.
2. **Myhill–Nerode indistinguishability and $\alpha$-order-oblivious languages**: `PaperLib.FormalLanguage.Indistinguishable` (bridged to `Language.leftQuotient`), `PaperLib.FormalLanguage.IsOrderOblivious`, `PaperLib.FormalLanguage.IsAutomatonOrderOblivious` (over `Cslib.FLTS`), and `PaperLib.FormalLanguage.IsAlphaOrderOblivious`, together with the equivalence `1`-order-oblivious $\leftrightarrow$ order-oblivious and the hierarchy $\alpha_1\text{-OODT} \subseteq \alpha_2\text{-OODT}$ for $1 \le \alpha_1 \le \alpha_2$.
3. **Representative-pruning reachability on graded permutation-consistent DAGs**: `PaperLib.FormalLanguage.IsGradedPermDAG`, `PaperLib.FormalLanguage.repTable`, and `PaperLib.FormalLanguage.repReach_eq_true_iff`, proving that retaining at most one representative path per `(vertex, controlState)` pair decides `LanguageReachable` for any prefix-closed automaton-order-oblivious language.
4. **Chomsky Normal Form grammar reachability on graded DAGs**: `PaperLib.FormalLanguage.cnfRuleMul`, `PaperLib.FormalLanguage.oneStepMatrix`, `PaperLib.FormalLanguage.cykDagTable`, and `PaperLib.FormalLanguage.mem_cykDagTable_iff`, proving exact soundness and completeness of dynamic-programming CYK reachability over acyclic labeled graphs.

**Main definitions**

- `PaperLib.FormalLanguage.FinLabeledDigraph`: finite vertex and labeled-edge directed graph.
- `PaperLib.FormalLanguage.FinLabeledDigraph.Walk`: finite labeled walk `s ⇝ t`.
- `PaperLib.FormalLanguage.LanguageReachable`: existence of an `(s, t)`-walk with label in `L`.
- `PaperLib.FormalLanguage.Indistinguishable`: Myhill–Nerode right-extension equivalence.
- `PaperLib.FormalLanguage.IsPrefixClosed`: `[] ∈ L` and prefix closure of `L`.
- `PaperLib.FormalLanguage.IsOrderOblivious`, `PaperLib.FormalLanguage.IsAutomatonOrderOblivious`, `PaperLib.FormalLanguage.IsAlphaOrderOblivious`: permutation-invariant language classes.
- `PaperLib.FormalLanguage.IsGradedPermDAG`: graded DAG whose `(s, u)`-walks share a multiset.
- `PaperLib.FormalLanguage.repTable`, `PaperLib.FormalLanguage.repReach`: layered representative DP.
- `PaperLib.FormalLanguage.cnfRuleMul`, `PaperLib.FormalLanguage.oneStepMatrix`, `PaperLib.FormalLanguage.cykDagTable`, `PaperLib.FormalLanguage.cykDagReach`: CNF reachability DP.

**Main results**

- `PaperLib.FormalLanguage.FinLabeledDigraph.exists_walk_label_iff_mTr`: equivalence between `FinLabeledDigraph.Walk` labels and `Cslib.LTS.MTr`.
- `PaperLib.FormalLanguage.indistinguishable_of_deterministic_mTr_eq`: equal target states in a deterministic `Cslib.LTS` induce Myhill–Nerode indistinguishable traces.
- `PaperLib.FormalLanguage.isOrderOblivious_iff_one` and `PaperLib.FormalLanguage.IsAlphaOrderOblivious.mono`: the $\alpha$-order-oblivious hierarchy.
- `PaperLib.FormalLanguage.repReach_eq_true_iff`: soundness and completeness of layered representative-pruning reachability.
- `PaperLib.FormalLanguage.mem_cykDagTable_iff` and `PaperLib.FormalLanguage.cykDagReach_eq_true_iff`: soundness and completeness of CNF CYK reachability on graded DAGs.

**Sources**: [Yannakakis 1990](https://doi.org/10.1145/298514.298576), *Graph-theoretic methods in database theory*


### Lexicographic Normal Forms and Predictive Membership for Mazurkiewicz Traces

`PaperLib.Computability.FormalLanguage.MazurkiewiczNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/MazurkiewiczNormalForm.lean) · 24 public theorems · 9 definitions · 653 lines

This module builds on `PaperLib.Computability.FormalLanguage.MazurkiewiczTrace` to develop:

- Lexicographic normal forms of Mazurkiewicz traces, their forbidden-factor characterization, prefix closure, and the Diekert–Rozenberg DFA recognizing `lexNormalFormSet C` with `2 ^ |Σ| + 1` states.
- The Bertoni–Mauri–Sabadini predictive membership dynamic-programming reachability predicate characterizing membership in the trace closure `[L(A)]_I` of a regular language.

**Main definitions**

- `PaperLib.Computability.FormalLanguage.WordLexLt`: strict lexicographic order on words.
- `PaperLib.Computability.FormalLanguage.traceClassFinset`: the finite trace equivalence class of a word.
- `PaperLib.Computability.FormalLanguage.lexNormalForm`: lexicographically minimal representative of a trace equivalence class.
- `PaperLib.Computability.FormalLanguage.lexNormalFormSet`: language of all lexicographic normal forms over `C`.
- `PaperLib.Computability.FormalLanguage.lexNormalFormDFA`: recognizing DFA for `lexNormalFormSet C` with `2 ^ |Σ| + 1` states.
- `PaperLib.Computability.FormalLanguage.countVec`, `PaperLib.Computability.FormalLanguage.IsDAGPrefixCount`, `PaperLib.Computability.FormalLanguage.ReachableDAGPrefix`: letter-count vectors and the Bertoni–Mauri–Sabadini dynamic-programming reachability predicate.

**Main results**

- `PaperLib.Computability.FormalLanguage.mem_lexNormalFormSet_iff_no_forbidden_factor`: forbidden-factor characterization of lexicographic normal forms.
- `PaperLib.Computability.FormalLanguage.lexNormalFormSet_prefix_closed`: prefix closure of lexicographic normal forms.
- `PaperLib.Computability.FormalLanguage.language_lexNormalFormDFA`, `PaperLib.Computability.FormalLanguage.isRegular_lexNormalFormSet`: regularity of the lexicographic normal-form language (Diekert–Rozenberg).
- `PaperLib.Computability.FormalLanguage.reachableDAGPrefix_iff_exists_dagPrefix`, `PaperLib.Computability.FormalLanguage.mem_traceClosure_iff_reachableDAGPrefix`: correctness of the Bertoni–Mauri–Sabadini predictive membership dynamic program.

**Sources**: [Diekert & Rozenberg 1995](https://doi.org/10.1142/2563), *The Book Of Traces*


### Mazurkiewicz Traces over Concurrent Alphabets

`PaperLib.Computability.FormalLanguage.MazurkiewiczTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/MazurkiewiczTrace.lean) · 71 public theorems · 21 definitions · 1,194 lines

This module develops the foundational theory of Mazurkiewicz traces over a concurrent alphabet `(Σ, I)` under standard Lean axioms, including the Cori–Perrin projection characterization, cancellation laws in the trace monoid, and DAG-prefixes with their `(n + 1) ^ ω` and `ω n ^ ω` antichain and trace-cut cardinality bounds.

**Main definitions**

- `PaperLib.Computability.FormalLanguage.ConcurrentAlphabet`: a type `Σ` equipped with a symmetric, irreflexive independence relation `indep` and its complement `dep`.
- `PaperLib.Computability.FormalLanguage.ConcurrentAlphabet.width`: maximum size of a pairwise independent subset of `Σ`.
- `PaperLib.Computability.FormalLanguage.TraceEquiv`, `PaperLib.Computability.FormalLanguage.Trace`: Mazurkiewicz trace equivalence and the free partially commutative trace monoid.
- `PaperLib.Computability.FormalLanguage.DAGPrefix`: the trace-prefix relation `∃ r, u' ++ r ~ u`.

**Main results**

- `PaperLib.Computability.FormalLanguage.traceEquiv_iff_count_and_depProj`: the Cori–Perrin projection theorem characterizing trace equivalence via letter counts and dependent projections.
- `PaperLib.Computability.FormalLanguage.TraceEquiv.cancel_left`, `PaperLib.Computability.FormalLanguage.TraceEquiv.cancel_right`: left and right cancellation.
- `PaperLib.Computability.FormalLanguage.card_dagPrefixTraces_le`, `PaperLib.Computability.FormalLanguage.card_traceMul_ge`: the `(n + 1) ^ ω` bound on DAG-prefixes and the `|S₁| * |S₂| ≤ ω * n ^ ω * |S₁ · S₂|` trace-cut cardinality bound.

**Sources**: [Mazurkiewicz 1987](https://doi.org/10.1007/3-540-17906-2_30), *Trace theory*


### Language Varieties of $\mathbf{DA}$ and $\mathbf{DO}$

`PaperLib.Computability.FormalLanguage.MonomialVarieties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/MonomialVarieties.lean) · 5 public theorems · 5 definitions · 1,415 lines

This module proves the full algebraic characterizations of Schützenberger (1976) and Tesson and Thérien (2002, 2005) connecting unambiguous monomials and unambiguous district group monomials to recognition by finite monoids in the pseudovarieties $\mathbf{DA}$ and $\mathbf{DO}$, under standard Lean axioms.

**Main results**

- `PaperLib.Language.exists_isInDA_recognizedBy_iff_unambiguous_monomial`: Schützenberger (1976) and Tesson and Thérien (2002): over a finite alphabet, a language is recognized by a finite monoid in $\mathbf{DA}$ if and only if it is a finite union of unambiguous monomial languages.
- `PaperLib.Language.exists_isInDO_recognizedBy_iff_unambiguous_districtGroupMonomial`: Tesson and Thérien (2005): over a finite alphabet, a language is recognized by a finite monoid in $\mathbf{DO}$ if and only if it is a finite union of unambiguous district group monomial languages.

**Sources**: [Thierrin 1976](https://doi.org/10.1007/bf02194922), *Regular prefix codes and right power-bounded languages*; [Straubing 2002](https://doi.org/10.1142/9789812776884_0020), *FINITE SEMIGROUPS AND THE LOGICAL DESCRIPTION OF REGULAR LANGUAGES*


### Myhill-Nerode Theorem, Syntactic Monoid, Brzozowski Derivatives, and Minimization

`PaperLib.Computability.FormalLanguage.MyhillNerodeBrzozowski.SyntacticMonoidBrzozowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/MyhillNerodeBrzozowski/SyntacticMonoidBrzozowski.lean) · 113 public theorems · 29 definitions · 1,421 lines

This module develops the classical algebraic and coalgebraic theory of regular languages over an arbitrary alphabet `α : Type u` using standard Lean axioms only:

1. **Myhill-Nerode right congruence** (`myhillNerodeRightCongr`): the right-invariant equivalence relation `u ≡_L v ↔ ∀ w, u ++ w ∈ L ↔ v ++ w ∈ L` on `List α`, its identification with equality of left quotients `L.leftQuotient u = L.leftQuotient v`, and Boolean closure properties.
2. **Syntactic congruence and syntactic monoid** (`syntacticMonoidCongr`, `SyntacticMonoid`): the coarsest two-sided congruence on `FreeMonoid α` saturating `L`, the quotient monoid `SyntacticMonoid L` equipped with its canonical surjective `MonoidHom` (`syntacticHom`), language recognition (`RecognizesLanguage`), and the universal/minimality property among all recognizing monoids (`syntacticMonoid_universal`).
3. **Canonical minimal DFA, uniqueness, and Myhill-Nerode TFAE** (`myhillNerodeDFA`, `IsReachableDFA`, `IsReducedDFA`, `IsMinimalDFA`, `DFAIso`, `myhillNerode_tfae`, `myhillNerode_minimalDFA_uniqueness`, `myhillNerode_card_le`): the canonical quotient automaton, isomorphism with `Language.toDFA`, the four-way equivalence between regularity, finite Myhill-Nerode index, finite syntactic monoid, and finite monoid recognizability, state-count optimality, and uniqueness of minimal DFAs up to unique isomorphism.
4. **Brzozowski derivatives and double-reversal minimization** (`brzozowskiDeriv`, `brzozowskiWordDeriv`, `brzozowskiDerivative_finiteQuotient`, `reachableSubDFA`, `brzozowskiRevDet`, `brzozowskiMinimize`): the full calculus of left-quotient derivatives (`0`, `1`, `{[a]}`, `+`, `⊓`, `ᶜ`, `*` with nullability split, `∗`, words), Brzozowski's finiteness theorem, and Brzozowski's double-reversal minimization theorem proving that `brzozowskiMinimize M` is minimal, language-preserving, and uniquely isomorphic to `myhillNerodeDFA M.accepts`.
5. **Pumping lemma and concrete witnesses** (`pumping_lemma_regular`, `anbnLanguage`, `primeUnaryLanguage`, `evenParityLanguage`, `evenParityDFA`): the regular pumping lemma, non-regularity proofs for `{a^n b^n}` and `{a^p : p prime}`, and an explicit minimal 2-state even-parity automaton witnessing non-vacuity of all main definitions and theorems.

**Main declarations**

- `Computability.MyhillKernelLamport.myhillNerodeRightCongr`
- `Computability.MyhillKernelLamport.syntacticMonoidCongr`
- `Computability.MyhillKernelLamport.SyntacticMonoid`
- `Computability.MyhillKernelLamport.syntacticMonoid_universal`
- `Computability.MyhillKernelLamport.myhillNerodeDFA`
- `Computability.MyhillKernelLamport.IsReachableDFA`
- `Computability.MyhillKernelLamport.IsReducedDFA`
- `Computability.MyhillKernelLamport.IsMinimalDFA`
- `Computability.MyhillKernelLamport.DFAIso`
- `Computability.MyhillKernelLamport.myhillNerodeDFAIsoToDFA`
- `Computability.MyhillKernelLamport.myhillNerode_tfae`
- `Computability.MyhillKernelLamport.myhillNerode_minimalDFA_uniqueness`
- `Computability.MyhillKernelLamport.myhillNerode_card_le`
- `Computability.MyhillKernelLamport.brzozowskiDeriv`
- `Computability.MyhillKernelLamport.brzozowskiWordDeriv`
- `Computability.MyhillKernelLamport.brzozowskiDerivative_finiteQuotient`
- `Computability.MyhillKernelLamport.reachableSubDFA`
- `Computability.MyhillKernelLamport.brzozowskiRevDet`
- `Computability.MyhillKernelLamport.brzozowskiMinimize`
- `Computability.MyhillKernelLamport.pumping_lemma_regular`
- `Computability.MyhillKernelLamport.anbnLanguage`
- `Computability.MyhillKernelLamport.primeUnaryLanguage`
- `Computability.MyhillKernelLamport.evenParityLanguage`

**Literature-linked results**

- *theorem, exact match* — Universal property of the syntactic monoid, Myhill-Nerode equivalence (regularity ⇔ finite right-congruence index ⇔ finite syntactic monoid), and uniqueness of minimal DFAs up to isomorphism. (6 declarations; Nerode 1958; Eilenberg 1974; Hopcroft & Ullman 1979; Howie 1995)
- *theorem, exact match* — Brzozowski left-quotient derivatives (1964), finiteness of distinct derivatives for regular languages, and correctness of Brzozowski's double-reversal-determinization DFA minimization algorithm (1962). (10 declarations; Kozen 1994; Eilenberg 1974; Hopcroft & Ullman 1979)
- *theorem, exact match* — Pumping lemma for regular languages and classical non-regularity of {aⁿbⁿ} and unary primes {1ᵖ | p prime}. (4 declarations; Hopcroft & Ullman 1979; Eilenberg 1974)

**Sources**: [Nerode 1958](https://doi.org/10.1090/s0002-9939-1958-0135681-9), *Linear Automaton Transformations*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Kozen 1994](https://doi.org/10.1006/inco.1994.1037), *A Completeness Theorem for Kleene Algebras and the Algebra of Regular Events*


### Parikh Images, Commutative Closure of Group Languages, and Relational Morphisms

`PaperLib.Computability.FormalLanguage.ParikhGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/ParikhGroup.lean) · 35 public theorems · 14 definitions · 1,026 lines

This module formalizes Parikh images and commutative closures of formal languages, proves the theorem of Cano Gómez, Guaiana, and Pin that the commutative closure of every group language over a finite alphabet is regular (and recognized by a finite commutative monoid), and develops Eilenberg's relational morphisms from finite commutative monoids to finite groups, including constancy of image cardinality on fully recurrent elements, under standard Lean axioms.

**Main definitions**

- `PaperLib.Language.parikhWord`: the Parikh vector `a ↦ |w|_a` counting letter occurrences in `w`.
- `PaperLib.Language.parikhImage`: the set of Parikh vectors of words in a language `L`.
- `PaperLib.Language.commClosure`: the commutative closure `parikhWord ⁻¹' (parikhImage L)`.
- `PaperLib.Language.RecognizedBy`: recognition of a language `L` by a monoid morphism `FreeMonoid α →* M`.
- `PaperLib.Language.IsGroupLanguage`: languages recognized by a morphism into a finite group.
- `PaperLib.Monoid.IsIdempotentPower`: positive exponents `ω > 0` satisfying `x ^ (2 * ω) = x ^ ω` for all `x : M`.
- `PaperLib.Monoid.IsFullyRecurrent`: elements expressible as `∏ s ∈ S, s ^ (r s)` over a finite generating set `S` of a commutative monoid with `r s ≥ ω` for all `s ∈ S`.
- `PaperLib.Monoid.RelationalMorphism`: Eilenberg relational morphisms `τ : M → Set H` with nonempty images and submultiplicativity `τ m₁ * τ m₂ ⊆ τ (m₁ * m₂)`.

**Main results**

- `PaperLib.Language.IsRegular.of_recognizedBy`: every language recognized by a finite monoid is regular.
- `PaperLib.Language.exists_commMonoid_recognizing_commClosure_fibers`: for any finite alphabet `α`, finite group `H`, and morphism `μ : FreeMonoid α →* H`, there exists a finite commutative monoid `N` and surjective morphism `η : FreeMonoid α →* N` simultaneously recognizing `commClosure (μ ⁻¹' {g})` for every `g : H`.
- `PaperLib.Language.IsGroupLanguage.isRegular_commClosure`: the commutative closure of any group language over a finite alphabet is regular (Cano Gómez, Guaiana, and Pin, 2008, Theorem 3.1).
- `PaperLib.Monoid.exists_isIdempotentPower`: every finite monoid admits a positive idempotent power.
- `PaperLib.Monoid.RelationalMorphism.ncard_eq_of_isFullyRecurrent`: for any relational morphism from a commutative monoid to a finite group, all fully recurrent elements have images of the same cardinality.

**Sources**: [Gómez, Guaiana & Pin 2008](https://doi.org/10.1007/978-3-540-70583-3_18), *When Does Partial Commutative Closure Preserve Regularity?*; [Pin 1997](https://doi.org/10.1007/978-3-642-59136-5_10), *Syntactic Semigroups*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*


### Schützenberger Decomposition for Varieties $\mathbf{DA}$ and $\mathbf{DO}$

`PaperLib.Computability.FormalLanguage.SchutzenbergerDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/SchutzenbergerDecomposition.lean) · 2 public theorems · 2 definitions · 992 lines

This module proves the forward direction of the Schützenberger (1976) and Tesson--Thérien (2002, 2005) characterizations: over a finite alphabet, every fiber of a morphism into a finite monoid in $\mathbf{DA}$ is a finite union of unambiguous monomials, and every fiber of a morphism into a finite monoid in $\mathbf{DO}$ is a finite union of unambiguous district group monomials, under standard Lean axioms.

**Main results**

- `PaperLib.Language.fiber_unambiguous_dgm_of_isInDO`: for any finite monoid $M \in \mathbf{DO}$, morphism $\varphi : \alpha^* \to M$, and element $m \in M$, the fiber $\varphi^{-1}(m)$ is a finite union of unambiguous district group monomial languages.
- `PaperLib.Language.fiber_unambiguous_monomial_of_isInDA`: for any finite monoid $M \in \mathbf{DA}$, morphism $\varphi : \alpha^* \to M$, and element $m \in M$, the fiber $\varphi^{-1}(m)$ is a finite union of unambiguous monomial languages.

**Sources**: [Thierrin 1976](https://doi.org/10.1007/bf02194922), *Regular prefix codes and right power-bounded languages*; [Straubing 2002](https://doi.org/10.1142/9789812776884_0020), *FINITE SEMIGROUPS AND THE LOGICAL DESCRIPTION OF REGULAR LANGUAGES*


### Shuffle Product of Finite Words and Languages

`PaperLib.Computability.FormalLanguage.Shuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/Shuffle.lean) · 62 public theorems · 7 definitions · 838 lines

This module develops the shuffle (interleaving) operation on finite words, formal languages, and finite tuples of words over an arbitrary alphabet under standard Lean axioms.

**Main definitions**

- `PaperLib.Language.WordShuffle`: inductive interleaving relation on three words `u`, `v`, `w`.
- `PaperLib.Language.wordShuffle`: the set of all interleavings `u ⊔⊔ v` of two words `u` and `v`.
- `PaperLib.Language.shuffle`: the shuffle product of two formal languages `L₁` and `L₂`.
- `PaperLib.Language.tupleShuffle`: the iterated shuffle of a finite list of words.
- `PaperLib.Language.selectByMask`: the subword selected by matching a Boolean mask.
- `PaperLib.Language.subword`: the subword indexed by a `Finset (Fin w.length)` in increasing order.

**Main results**

- `PaperLib.Language.WordShuffle.comm`, `PaperLib.Language.wordShuffle_comm`: commutativity of binary word shuffle.
- `PaperLib.Language.wordShuffle_assoc`: associativity of binary word shuffle.
- `PaperLib.Language.mem_wordShuffle_iff_exists_mask`: Boolean-mask partition characterization.
- `PaperLib.Language.mem_wordShuffle_iff_finset_partition`: position-set partition characterization.
- `PaperLib.Language.WordShuffle.length_eq`, `PaperLib.Language.WordShuffle.countP_eq`, `PaperLib.Language.WordShuffle.count_eq`: length and letter-occurrence additivity.
- `PaperLib.Language.tupleShuffle_append`, `PaperLib.Language.tupleShuffle_concat`, `PaperLib.Language.tupleShuffle_perm`: algebraic laws for iterated tuple shuffle.

**Sources**: [Sakarovitch 2009](https://doi.org/10.1017/cbo9781139195218), *Elements of Automata Theory*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*


### Post Simple Sets, Hyperhypersimple Sets, Friedberg Maximal Sets, and Sacks Splitting Degrees

`PaperLib.Computability.FormalLanguage.SimpleMaximalInterop.PostSimpleFriedbergMaximalDegreeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/SimpleMaximalInterop/PostSimpleFriedbergMaximalDegreeBridge.lean) · 60 public theorems · 16 definitions · 1,398 lines

This module bridges simple sets, formal languages, disjoint weak arrays, hyperhypersimple sets, maximal c.e. sets, Friedberg--Muchnik priority state machines, and Sacks priority splitting in the Turing-degree upper semilattice, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Post's simple set and simple formal languages**: Connects `TauCeti.postSimpleSet` with complement immunity, noncomputability, failure of hypersimplicity and maximality, Turing-completeness (`postSimpleSet_turingDegree_eq_halting`), and immunity and noncomputability of complements of simple formal languages over primitive codable alphabets.
2. **Disjoint weak arrays, hyperhypersimple sets, and Friedberg's 1958 maximal set theorem**: Defines `IsDisjointWeakArray` and `IsHyperhypersimple`, characterizes disjoint weak arrays via computable sequences of program codes, proves finite-modification invariance, establishes the Post lattice hierarchy `maximal ⇒ hyperhypersimple ⇒ hypersimple ⇒ simple ⇒ noncomputable` (together with dense simplicity), and constructs a maximal c.e. set via Friedberg's $e$-state marker construction (`exists_isCEMaximal`), yielding unconditional inhabitance of both `Set.IsCEMaximal` and `IsHyperhypersimple`.
3. **Maximal set inseparability and lattice complementation**: Establishes computable inseparability of simple and maximal sets from infinite complements of supersets, the sharp dichotomy for c.e. supersets of maximal and $A$-maximal sets, lattice complementation in the lattice of c.e. supersets modulo finite sets, and impossibility of splitting the complement of a maximal set by disjoint c.e. supersets.
4. **Friedberg--Muchnik state-machine invariants and degree translation**: Exposes initialization, disjointness, monotonicity, and monitored-side preservation invariants of `TauCeti.FriedbergMuchnik.State`, and translates the Friedberg--Muchnik incomparable c.e. pair into strict intermediate degrees between `⊥` and `TuringDegree.ofSet ∅.jump`.
5. **Sacks priority routing invariants and maximal-degree splitting**: Formalizes finite-step and iterated limit disjointness, monotonicity, and coverage invariants of `TauCeti.SacksSplitting.step` and `TauCeti.SacksSplitting.route`, and proves that every maximal c.e. set splits into two disjoint noncomputable, non-simple, non-maximal c.e. sets whose Turing degrees are strictly between `⊥` and `TuringDegree.ofSet M`, pairwise incomparable, and join to `TuringDegree.ofSet M`.

**Public declarations** (extracted from source; the module docstring lists none)

`postSimpleSet_isImmune_complement`, `postSimpleSet_simple_noncomputable_notMaximal`, `postSimpleSet_turingDegree_eq_halting`, `simple_compl_isImmune_and_noncomputable`, `language_simple_compl_isImmune`, `language_simple_not_computablePred`, `IsDisjointWeakArray`, `isDisjointWeakArray_def`, `isDisjointWeakArray_iff`, `IsDisjointWeakArray.rePred`, `IsDisjointWeakArray.finite`, `IsDisjointWeakArray.nonempty`, `IsDisjointWeakArray.pairwise_disjoint`, `IsDisjointWeakArray.comp_injective`, `IsDisjointWeakArray.of_isDisjointStrongArray`, `isDisjointWeakArray_iff_exists_computable_code`, `isDisjointWeakArray_singleton_witness`, `not_isDisjointWeakArray_const_empty`, `not_isDisjointWeakArray_const_univ`, `IsHyperhypersimple`, `isHyperhypersimple_def`, `isHyperhypersimple_iff`, `IsHyperhypersimple.rePred`, `IsHyperhypersimple.infinite_compl`, `IsHyperhypersimple.exists_subset`, `IsHyperhypersimple.hypersimple`, `IsHyperhypersimple.simple`, `IsHyperhypersimple.immune_compl`, `IsHyperhypersimple.not_computablePred`, `IsHyperhypersimple.union_finite`, `IsHyperhypersimple.diff_finite`, `isHyperhypersimple_congr_symmDiff_finite`, `isCEMaximal_implies_isHyperhypersimple`, `isCEMaximal_implies_isSimple_coinfinite`, `postHierarchy_chain_of_isCEMaximal`, `not_isHyperhypersimple_postSimpleSet`, `not_isHyperhypersimple_empty`, `not_isHyperhypersimple_univ`, `exists_simple_and_not_isHyperhypersimple`, `exists_isCEMaximal` …

**Literature-linked results**

- *theorem, exact match* — Post's hierarchy implications (maximal ⇒ hyperhypersimple ⇒ hypersimple ⇒ simple ⇒ immune complement), Friedberg's existence of maximal sets (1958), and strict separation via Post's simple set. (8 declarations; Post 1944; Friedberg 1958; Soare 1987; Odifreddi 1989)
- *theorem, exact match* — Friedberg-Muchnik theorem (1956/1957): solution of Post's problem via a pair of c.e. sets of incomparable Turing degrees. (2 declarations; Friedberg 1957; Soare 1987; Odifreddi 1989)
- *theorem, exact match* — Sacks splitting construction partitioning a non-computable c.e. set into two disjoint c.e. sets of strictly smaller Turing degree below a maximal set. (2 declarations; Yates 1965; Soare 1987; Odifreddi 1989)

**Sources**: [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Friedberg 1957](https://doi.org/10.1073/pnas.43.2.236), *TWO RECURSIVELY ENUMERABLE SETS OF INCOMPARABLE DEGREES OF UNSOLVABILITY (SOLUTION OF POST'S PROBLEM, 1944)*; [Friedberg 1958](https://doi.org/10.2307/2964290), *Three theorems on recursive enumeration. I. Decomposition. II. Maximal set. III. Enumeration without duplication*; [Yates 1965](https://doi.org/10.1215/s0012-7094-65-03247-3), *Three theorems on the degrees of recursively enumerable sets*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*


### Regular Expressions, Complemented Generalized Expressions, and Star-Free Fragment

`PaperLib.Computability.FormalLanguage.StarFreeRegex.GeneralizedExpressions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/StarFreeRegex/GeneralizedExpressions.lean) · 117 public theorems · 13 definitions · 1,082 lines

This module defines syntactic complexity measures (`size` and `starCount`) on ordinary regular expressions (`RegularExpression α`) alongside comparison bounds with the imported star height (`PaperLib.RegularExpression.starHeight` from `PaperLib.Computability.Automata.AntimirovChart`), introduces generalized regular expressions (`PaperLib.GeneralizedRegularExpression α`) enriched with a syntactic complement constructor (`neg`) and derived intersection (`inter`), embeds ordinary regular expressions into generalized ones, and characterizes the star-free fragment (`IsStarFree`) as well as regular expressions over star-free subexpressions (`IsReOverStarFree`). On the semantic side, it defines star-free languages (`PaperLib.Language.IsStarFree`), proves closure under Boolean operations and concatenation, and develops basic properties of language separation (`PaperLib.Language.Separates`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.RegularExpression.size`, `PaperLib.RegularExpression.starCount`: structural size and total Kleene-star count of ordinary regular expressions.
- `PaperLib.GeneralizedRegularExpression`: regular expressions over an alphabet `α` extended with formal complement `neg`, together with derived intersection `PaperLib.GeneralizedRegularExpression.inter` and language semantics `PaperLib.GeneralizedRegularExpression.matches'`.
- `PaperLib.GeneralizedRegularExpression.size`, `PaperLib.GeneralizedRegularExpression.starCount`, `PaperLib.GeneralizedRegularExpression.starHeight`: structural size, total star count, and star height on generalized regular expressions.
- `PaperLib.GeneralizedRegularExpression.ofRegularExpression`: canonical embedding of ordinary regular expressions into generalized regular expressions.
- `PaperLib.GeneralizedRegularExpression.IsStarFree`: predicate selecting star-free generalized regular expressions (`starCount = 0`).
- `PaperLib.GeneralizedRegularExpression.IsReOverStarFree`: inductive closure of star-free generalized regular expressions under union, concatenation, and Kleene star.
- `PaperLib.Language.IsStarFree`: predicate asserting that a formal language is matched by some star-free generalized regular expression.
- `PaperLib.Language.Separates`: predicate `Separates L A B` stating `A ≤ L` and `L ≤ Bᶜ`.

**Main results**

- `PaperLib.RegularExpression.starCount_lt_size`, `PaperLib.RegularExpression.starHeight_le_starCount`, `PaperLib.RegularExpression.starHeight_lt_size`: comparison bounds `starHeight ≤ starCount < size` on ordinary regular expressions.
- `PaperLib.GeneralizedRegularExpression.matches'_inter`, `PaperLib.GeneralizedRegularExpression.size_inter`, `PaperLib.GeneralizedRegularExpression.starCount_inter`, `PaperLib.GeneralizedRegularExpression.starHeight_inter`: semantic and complexity formulas for derived intersection.
- `PaperLib.GeneralizedRegularExpression.starHeight_le_starCount`, `PaperLib.GeneralizedRegularExpression.starHeight_lt_size`: comparison bounds `starHeight ≤ starCount < size` on generalized regular expressions.
- `PaperLib.GeneralizedRegularExpression.matches'_ofRegularExpression`, `PaperLib.GeneralizedRegularExpression.size_ofRegularExpression`, `PaperLib.GeneralizedRegularExpression.starCount_ofRegularExpression`, `PaperLib.GeneralizedRegularExpression.starHeight_ofRegularExpression`: preservation of matched languages and structural measures under embedding.
- `PaperLib.GeneralizedRegularExpression.starHeight_eq_zero_iff_isStarFree`, `PaperLib.GeneralizedRegularExpression.isReOverStarFree_ofRegularExpression`: zero-star-height characterization of star-free expressions and structural characterization of `IsReOverStarFree`.
- `PaperLib.Language.IsStarFree.add`, `PaperLib.Language.IsStarFree.compl`, `PaperLib.Language.isStarFree_top`, `PaperLib.Language.isStarFree_compl_iff`, `PaperLib.Language.IsStarFree.inf`, `PaperLib.Language.IsStarFree.mul`, `PaperLib.Language.IsStarFree.sdiff`, `PaperLib.Language.isStarFree_ofRegularExpression`: Boolean, concatenation, and star-free ordinary-expression closure of star-free languages.
- `PaperLib.Language.separates_iff_le`, `PaperLib.Language.separates_compl_iff_eq`, `PaperLib.Language.Separates.mono`, `PaperLib.Language.separates_compl_left_iff`, `PaperLib.Language.Separates.disjoint`, `PaperLib.Language.Separates.add_left`, `PaperLib.Language.Separates.inf_right`: order, complement, disjointness, and Boolean combination properties of language separation.

**Sources**: [Kozen 1994](https://doi.org/10.1006/inco.1994.1037), *A Completeness Theorem for Kleene Algebras and the Algebra of Regular Events*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*


### Unambiguous Monomials and District Group Monomials

`PaperLib.Computability.FormalLanguage.UnambiguousMonomials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/FormalLanguage/UnambiguousMonomials.lean) · 54 public theorems · 28 definitions · 808 lines

This module defines subalphabet star languages $B^*$, group languages restricted to subalphabets, unambiguous monomial expressions $A_0^* a_1 A_1^* \cdots a_k A_k^*$, and unambiguous district group monomial expressions $K_0 a_1 K_1 \cdots a_k K_k$, together with their languages, unambiguity predicates, and pivoted concatenation combinators, under standard Lean axioms.

**Main definitions**

- `PaperLib.Language.subalphabetStar`: the language $B^* = \{w \in \alpha^* \mid \forall a \in w,\, a \in B\}$ of words over a subalphabet $B \subseteq \alpha$.
- `PaperLib.Language.IsGroupLanguageOn`: group languages supported on a subalphabet $B \subseteq \alpha$.
- `PaperLib.Language.DistrictGroupMonomial`: formal expressions $K_0 a_1 K_1 \cdots a_k K_k$ whose factors $K_i$ are group languages on subalphabets $A_i$, with `.language`, `.IsUnambiguous`, and `.concatPivot`.
- `PaperLib.Language.Monomial`: formal monomial expressions $A_0^* a_1 A_1^* \cdots a_k A_k^*$, with `.language`, `.IsUnambiguous`, `.concatPivot`, and embedding `.toDistrictGroupMonomial`.

**Main results**

- `PaperLib.Language.isGroupLanguageOn_subalphabetStar`: every subalphabet star $B^*$ is a group language on $B$.
- `PaperLib.Language.DistrictGroupMonomial.IsUnambiguous.concatPivot`: pivoted concatenation under a unique-split hypothesis preserves unambiguity of district group monomials.
- `PaperLib.Language.Monomial.toDistrictGroupMonomial_language` and `PaperLib.Language.Monomial.toDistrictGroupMonomial_isUnambiguous`: every (unambiguous) monomial embeds as an (unambiguous) district group monomial with the same language.

**Sources**: [Thierrin 1976](https://doi.org/10.1007/bf02194922), *Regular prefix codes and right power-bounded languages*; [Straubing 2002](https://doi.org/10.1142/9789812776884_0020), *FINITE SEMIGROUPS AND THE LOGICAL DESCRIPTION OF REGULAR LANGUAGES*


