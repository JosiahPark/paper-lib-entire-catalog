# Presentation

Area `PaperLib.GroupTheory.Presentation` of DeepMind's PaperLib: 44 modules, 1,560 public theorems, 538 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AndrewsCurtis` | 93 | Balanced Presentations, Andrews--Curtis Moves, and the Andrews--Curtis Conjecture |
| `BMWCayleyTree` | 27 | Burger--Mozes--Wise Groups and Cayley Graphs as Products of Trees |
| `BMWPresentation` | 56 | Burger--Mozes--Wise Presentations, Positive Presentations, and Reducibility |
| `BMWTorsionFree` | 8 | Torsion-Freeness of Positive Burger--Mozes--Wise Groups |
| `Basic` | 70 | Canonical Group Presentations, Multiplication Tables, and Quotient/Product Constructions |
| `BooneNovikov` | 12 | The Boone--Novikov Theorem on Unsolvability of the Word Problem |
| `CategorificationTopologyRepresentation/CrossedModule` | 45 | Brown–Spencer Strict Monoidal Groupoids of Crossed Modules |
| `ClaphamEmbedding/CenterRopeTrick` | 1 | Center-Preserving Word-Problem Embeddings via the Center Rope Trick |
| `ClaphamEmbedding/CountableReduction` | 19 | Center-Preserving Reduction to 4-Generator Groups with Solvable Word Problem |
| `ClaphamEmbedding/DecidableBenign` | 15 | Decidable Subgroups of Free Groups Are Strongly Benign |
| `ClaphamEmbedding/EffectiveAmalgProd` | 40 | Effective Amalgamated Free Products, Alternating Normal Forms, and Greedy Subgroup Joins |
| `ClaphamEmbedding/EffectiveHNN` | 26 | Effective HNN Extensions: Finite Presentability, Britton Reduction, and Center Preservation |
| `ClaphamEmbedding/EffectiveMem` | 21 | Decidable Membership and Computable Word Lifting in Finitely Generated Groups |
| `ClaphamEmbedding/HaltingBenign` | 9 | Strong Benignness of Register-Machine Halting Sets |
| `ClaphamEmbedding/HigmanBaseEffective` | 75 | Effective Normal Forms in `HigmanBase` and Binary-Doubling Ascending HNN Extensions |
| `ClaphamEmbedding/StrongBenign` | 18 | Strongly Benign Subgroups: Closure Properties and Partial-Automorphism Closure |
| `ClaphamEmbedding/TotalRegisterMachine` | 60 | Universally Terminating Register Machines and Decidable Halting Sets |
| `ClaphamEmbedding/TripleCentralProduct` | 26 | Triple Central Products, Reflexive HNN Double Copies, and Free-Product Centers |
| `FinitelyPresented/Basic` | 12 | Normal-Closure Compactness, B. H. Neumann's Theorem, and Wall's Retract Theorem |
| `FinitelyPresented/Extension` | 2 | P. Hall's Extension Lemma for Finitely Presented Groups |
| `FinitelyPresented/Lamplighter` | 6 | Two-Generated Non-Finitely-Presented Lamplighter Witness and `[F₂, F₂]` |
| `FinitelyPresented/Schreier` | 13 | Reidemeister--Schreier Coset Presentation and Finite-Index Invariance |
| `FuchsianGroup` | 102 | Presented Cocompact Fuchsian Groups, Triangle Bridges, and Generating Vectors |
| `FuchsianSignature` | 66 | Cocompact Fuchsian Signatures, Minimum Hyperbolic Area, and Hurwitz Bounds |
| `FuchsianSurfaceKernel` | 80 | Surface-Kernel Homomorphisms, Simultaneous Conjugacy Classes, and Nilpotent Obstructions |
| `HigmanEmbedding/Arithmetic` | 59 | Arithmetic of Benign Sets and Partial-Automorphism Closure for Higman's Embedding Theorem |
| `HigmanEmbedding/Benign` | 48 | Benign Subgroups, Amalgamated Free Products, and Higman's Rope Trick |
| `HigmanEmbedding/Main` | 27 | Higman's Embedding Theorem (1961) |
| `HigmanEmbedding/RegisterMachine` | 58 | Deterministic Register Machines and Recursively Enumerable Halting Sets |
| `HigmanEmbedding/TorsionFree` | 8 | Torsion-Free Higman Embedding Theorem |
| `HigmanEmbedding/TorsionFreeArithmetic` | 23 | Arithmetic of Torsion-Free Benign Sets for Higman's Embedding Theorem |
| `HigmanEmbedding/TorsionFreeBenign` | 16 | Torsion-Free Benign Subgroups and Torsion-Free Higman Rope Trick |
| `HigmanEmbedding/TorsionFreeTower` | 3 | Torsion-Free Partial-Automorphism Closure Theorem |
| `HigmanEmbedding/WordProblem` | 11 | Torsion-Free Finitely Presented Group with Unsolvable Word Problem |
| `Length` | 35 | Presentation Length of Finitely Presented Groups |
| `PowerConjugate/Basic` | 15 | Power-Conjugate Subnormal Divisibility, Consistency, and Finite Solvable Groups |
| `PowerConjugate/CoxeterSchreier` | 45 | Off-Diagonal Coxeter Relators and Index-Two Schreier Presentations |
| `PuncturedSurface` | 139 | Punctured Surface Group Presentations and Free-Rank Elimination |
| `Relative/Basic` | 26 | Relative Finite Presentations of Groups and Fibered Products |
| `Tietze/Abelianization` | 15 | Exponent Sums and Abelianizations of Free and Presented Groups |
| `Tietze/Deficiency` | 20 | Presentation Deficiency, Rational Abelianization Rank, and Baumslag's Theorem |
| `Tietze/Equivalence` | 23 | Elementary Tietze Moves and Tietze's Theorem |
| `WordEvaluation` | 73 | Word Evaluation Maps and Presented Group Fiber Equivalences |
| `WordProblemEmbedding` | 14 | Word-Problem and Center-Preserving Embeddings into Finitely Presented Groups |

### Balanced Presentations, Andrews--Curtis Moves, and the Andrews--Curtis Conjecture

`PaperLib.GroupTheory.Presentation.AndrewsCurtis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/AndrewsCurtis.lean) · 93 public theorems · 24 definitions · 1,288 lines

A **balanced finite group presentation** of rank $n$ consists of an $n$-tuple of relators $r_0, \dots, r_{n-1} \in F(\mathrm{Fin}\, n)$ on $n$ generators, presenting the quotient group $G(P) = \langle x_0, \dots, x_{n-1} \mid r_0, \dots, r_{n-1} \rangle$.

**Main declarations**

- `Group.BalancedPresentation`, `Group.BalancedPresentation.ofFn`, `Group.BalancedPresentation.relatorSet`, `Group.BalancedPresentation.Presented`, `Group.BalancedPresentation.toPresentation`, `Group.BalancedPresentation.length`, `Group.BalancedPresentation.trivial`, `Group.BalancedPresentation.subsingleton_presented_trivial`: balanced finite presentations of rank $n$, presented groups, total relator length, and trivial presentations.
- `Group.ACMove`, `Group.ACMove.equivSum`, `Group.ACMove.card`, `Group.ACMove.apply`, `Group.ACMove.applyList`, `Group.ACMove.normalClosure_apply`, `Group.ACMove.invMoves`, `Group.ACMove.applyList_invMoves`: elementary Andrews--Curtis moves, exact move count $3 n^2$, normal-closure invariance, and explicit inverse move lists.
- `Group.BalancedPresentation.ACStep`, `Group.BalancedPresentation.ACEquiv`, `Group.BalancedPresentation.acequiv_iff_exists_applyList`, `Group.BalancedPresentation.ACEquiv.normalClosure_eq`, `Group.BalancedPresentation.ACEquiv.presentedMulEquiv`, `Group.BalancedPresentation.ACEquiv.conj_word`, `Group.BalancedPresentation.ACEquiv.mul_normalClosure_other`, `Group.BalancedPresentation.ACEquiv.swap_inv`, `Group.BalancedPresentation.ACEquiv.swap`, `Group.BalancedPresentation.IsACTrivial`: Andrews--Curtis equivalence, group isomorphism invariance, combinatorial relator operations, and Andrews--Curtis triviality.
- `Group.BalancedPresentation.stabilize`, `Group.BalancedPresentation.length_stabilize`, `Group.BalancedPresentation.stabilizePresentedMulEquiv`, `Group.BalancedPresentation.StableACEquiv`, `Group.BalancedPresentation.StableACEquiv.nonempty_presentedMulEquiv`, `Group.BalancedPresentation.IsStablyACTrivial`: stabilization and stable Andrews--Curtis equivalence.
- `Group.BalancedPresentation.isACTrivial_of_subsingleton_zero`, `Group.BalancedPresentation.isACTrivial_of_subsingleton_one`, `Group.BalancedPresentation.zmodTwoPresentation`, `Group.BalancedPresentation.not_isStablyACTrivial_zmodTwoPresentation`: unconditional low-rank triviality theorems and a $\mathbb{Z}/2\mathbb{Z}$ obstruction witness.
- `Group.AndrewsCurtisConjecture`, `Group.StableAndrewsCurtisConjecture`, `Group.AndrewsCurtisConjecture.stable`: canonical statements of the Andrews--Curtis and Stable Andrews--Curtis conjectures and their implication.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Andrews & Curtis 1965](https://doi.org/10.1090/s0002-9939-1965-0173241-8), *Free groups and handlebodies*


### Burger--Mozes--Wise Groups and Cayley Graphs as Products of Trees

`PaperLib.GroupTheory.Presentation.BMWCayleyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/BMWCayleyTree.lean) · 27 public theorems · 33 definitions · 1,498 lines

Geometric characterization of Burger--Mozes--Wise (BMW) groups and their Cayley graphs (Caprace 2019, Prop. 4.2), proved under standard Lean axioms. Documented.

**Public declarations** (extracted from source; the module docstring lists none)

`IsBMWGroup`, `IsBMWGroup.of_mulEquiv`, `BMWReducedWord`, `nil`, `rev`, `consRed`, `consRed_inv_consRed`, `snocRed`, `snocRed_snocRed_inv`, `snocRed_injective`, `consRed_snocRed`, `bmwReducedWordTree`, `bmwReducedWordTree_adj`, `isTree_bmwReducedWordTree`, `bmwReducedWordTreeNeighborEquiv`, `locallyFiniteBMWReducedWordTree`, `card_neighborSet_bmwReducedWordTree`, `isRegularOfDegree_bmwReducedWordTree`, `IsBMWPresentation.cayleyGraph_iso_boxProd`, `IsBMWPresentation.isBMWGroup`, `IsBMWGroup.exists_bmwPresentation`, `isBMWGroup_iff_exists_bmwPresentation`, `isBMWGroup_presentedGroup_bmwCommRelators`, `isBMWGroup_presentedGroup_bmwZ2ProdZ2Relators`, `isBMWGroup_punit`, `not_adj_nil_two_bmwReducedWordTree`, `not_isBMWGroup_zmod_three`

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Burger & Mozes 2000](https://doi.org/10.1007/bf02698916), *Lattices in product of trees*; [Caprace 2019](https://doi.org/10.1017/9781108692397.003), *Finite and infinite quotients of discrete and indiscrete groups*


### Burger--Mozes--Wise Presentations, Positive Presentations, and Reducibility

`PaperLib.GroupTheory.Presentation.BMWPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/BMWPresentation.lean) · 56 public theorems · 23 definitions · 1,224 lines

Foundations of Burger--Mozes--Wise (BMW) group presentations on a bipartite generator alphabet `A ⊕ X` (Caprace 2019, Def. 4.1 & Prop. 4.2), positive and balanced positive presentations, relator cardinality, and virtual direct-product decompositions:

1. **Signed generator and square-relator words**: `Group.bmwSignedGenA`, `Group.bmwSignedGenX`, `Group.bmwSquareRel`, `Group.bmwOrderTwoGensA`, `Group.bmwOrderTwoGensX`, `Group.BMWSignedLetter`, `Group.BMWSignedLetter.inv`, `Group.BMWSignedLetter.card_eq`, and `Group.bmwSquareWord` on `FreeGroup (A ⊕ X)`.
2. **BMW, positive, and balanced positive presentations**: `Group.bmwOrderTwoRelators`, `Group.IsBMWPresentation`, `Group.IsPositivePresentation`, `Group.IsPositiveBMWPresentation`, and `Group.IsBalancedPositiveBMWPresentation`.
3. **Structural consequences of positivity**: `Group.not_sq_mem_of_isPositivePresentation`, `Group.bmwOrderTwoRelators_eq_empty_of_isPositive`, `Group.bmwOrderTwoRelators_eq_empty_of_isPositiveBMW`, `Group.bmwOrderTwoGensA_eq_empty_of_isPositive`, `Group.bmwOrderTwoGensX_eq_empty_of_isPositive`, `Group.positive_square_sign_constraints`, `Group.card_eq_mul_of_isPositiveBMWPresentation`, `Group.bmwSquareRel_eq_balanced_of_isBalancedPositiveBMWPresentation`, and `Group.bmwSquareRel_signs_ne_of_isBalancedPositiveBMWPresentation`.
4. **Reducibility and witnesses**: `Group.IsVirtuallyNontrivialDirectProduct`, balanced commutator witness `Group.bmwCommRelators` (`Group.isBalancedPositiveBMWPresentation_bmwCommRelators`, `Group.isPositiveBMWPresentation_bmwCommRelators`, `Group.isVirtuallyNontrivialDirectProduct_presentedGroup_bmwCommRelators`), order-two BMW witness `Group.bmwZ2ProdZ2Relators` (`Group.isBMWPresentation_bmwZ2ProdZ2Relators`, `Group.bmwOrderTwoRelators_bmwZ2ProdZ2Relators_nonempty`), Klein-bottle unbalanced positive BMW counterexample `Group.bmwKleinRelators` (`Group.isPositiveBMWPresentation_bmwKleinRelators`, `Group.exists_isPositiveBMWPresentation_not_balanced`, `Group.not_forall_balanced_of_isPositiveBMWPresentation`), and negative witnesses `Group.not_isBMWPresentation_empty`, `Group.not_isBMWPresentation_bmwNonUniqueCornerRelators₁`, and `Group.not_isBMWPresentation_bmwNonUniqueCornerRelators₂`.

**Main declarations**

- `Group.bmwSignedGenA`, `Group.bmwSignedGenX`, `Group.bmwSquareRel`
- `Group.bmwOrderTwoGensA`, `Group.bmwOrderTwoGensX`, `Group.BMWSignedLetter`, `Group.BMWSignedLetter.inv`, `Group.BMWSignedLetter.inv_inv`, `Group.BMWSignedLetter.card_eq`, `Group.bmwSquareWord`
- `Group.bmwOrderTwoRelators`, `Group.IsBMWPresentation`, `Group.IsPositivePresentation`, `Group.IsPositiveBMWPresentation`, `Group.IsBalancedPositiveBMWPresentation`
- `Group.not_sq_mem_of_isPositivePresentation`, `Group.bmwOrderTwoRelators_eq_empty_of_isPositive`, `Group.bmwOrderTwoRelators_eq_empty_of_isPositiveBMW`, `Group.bmwOrderTwoGensA_eq_empty_of_isPositive`, `Group.bmwOrderTwoGensX_eq_empty_of_isPositive`, `Group.positive_square_sign_constraints`, `Group.card_eq_mul_of_isPositiveBMWPresentation`, `Group.bmwSquareRel_eq_balanced_of_isBalancedPositiveBMWPresentation`, `Group.bmwSquareRel_signs_ne_of_isBalancedPositiveBMWPresentation`
- `Group.IsVirtuallyNontrivialDirectProduct`, `Group.bmwCommRelators`, `Group.isBalancedPositiveBMWPresentation_bmwCommRelators`, `Group.isPositiveBMWPresentation_bmwCommRelators`, `Group.isVirtuallyNontrivialDirectProduct_presentedGroup_bmwCommRelators`, `Group.bmwZ2ProdZ2Relators`, `Group.isBMWPresentation_bmwZ2ProdZ2Relators`, `Group.bmwOrderTwoRelators_bmwZ2ProdZ2Relators_nonempty`, `Group.bmwKleinRelators`, `Group.isPositiveBMWPresentation_bmwKleinRelators`, `Group.exists_isPositiveBMWPresentation_not_balanced`, `Group.not_forall_balanced_of_isPositiveBMWPresentation`, `Group.not_isBMWPresentation_empty`, `Group.bmwNonUniqueCornerRelators₁`, `Group.not_isBMWPresentation_bmwNonUniqueCornerRelators₁`, `Group.bmwNonUniqueCornerRelators₂`, `Group.not_isBMWPresentation_bmwNonUniqueCornerRelators₂`

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Burger & Mozes 2000](https://doi.org/10.1007/bf02698916), *Lattices in product of trees*; [Caprace 2019](https://doi.org/10.1017/9781108692397.003), *Finite and infinite quotients of discrete and indiscrete groups*


### Torsion-Freeness of Positive Burger--Mozes--Wise Groups

`PaperLib.GroupTheory.Presentation.BMWTorsionFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/BMWTorsionFree.lean) · 8 public theorems · 3 definitions · 921 lines

Simplicial-tree fixed-point/edge-inversion lemma for finite-order automorphisms and torsion-freeness of every group defined by a positive Burger--Mozes--Wise (BMW) presentation (Caprace 2019, Prop. 4.2(ii), generalized to all positive BMW presentations):

1. **Finite-order tree automorphisms**: `SimpleGraph.IsTree.exists_fixed_or_inverted_edge_of_finite` and `SimpleGraph.IsTree.exists_fixed_or_inverted_edge_of_isOfFinOrder` show that any automorphism of a finite tree, and hence any finite-order automorphism of an arbitrary simplicial tree, either fixes a vertex or inverts an edge.
2. **Torsion-freeness of positive BMW groups**: `Group.IsPositiveBMWPresentation.isTorsionFree` and `Group.IsPositiveBMWPresentation.isMulTorsionFree` prove that `PresentedGroup R` is torsion-free whenever `R` is a positive BMW presentation on `A ⊕ X`.
3. **Examples and necessity of positivity**: `Group.isTorsionFree_presentedGroup_bmwCommRelators` and `Group.isTorsionFree_presentedGroup_bmwKleinRelators` confirm torsion-freeness on both balanced and unbalanced positive BMW presentations, while `Group.exists_orderTwo_presentedGroup_bmwZ2ProdZ2Relators` and `Group.not_isTorsionFree_presentedGroup_bmwZ2ProdZ2Relators` demonstrate that positivity (absence of order-two relators) is necessary.

**Main declarations**

- `SimpleGraph.IsTree.exists_fixed_or_inverted_edge_of_finite`
- `SimpleGraph.IsTree.exists_fixed_or_inverted_edge_of_isOfFinOrder`
- `Group.IsPositiveBMWPresentation.isTorsionFree`
- `Group.IsPositiveBMWPresentation.isMulTorsionFree`
- `Group.isTorsionFree_presentedGroup_bmwCommRelators`
- `Group.isTorsionFree_presentedGroup_bmwKleinRelators`
- `Group.exists_orderTwo_presentedGroup_bmwZ2ProdZ2Relators`
- `Group.not_isTorsionFree_presentedGroup_bmwZ2ProdZ2Relators`

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Burger & Mozes 2000](https://doi.org/10.1007/bf02698916), *Lattices in product of trees*; [Caprace 2019](https://doi.org/10.1017/9781108692397.003), *Finite and infinite quotients of discrete and indiscrete groups*


### Canonical Group Presentations, Multiplication Tables, and Quotient/Product Constructions

`PaperLib.GroupTheory.Presentation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/Basic.lean) · 70 public theorems · 18 definitions · 1,122 lines

For a group $G$ and generator index type $\iota$, Mathlib's `Group.Presentation G ι` bundles a generating assignment `val : ι → G` whose range generates $G$ together with a relator set `rel : Set (FreeGroup ι)` whose normal closure equals the kernel of `P.lift : FreeGroup ι →* G`. This module supplies the missing evaluation API for `Group.Presentation`, constructs canonical presentations of presented groups, free groups, arbitrary groups via their multiplication tables, quotients (von Dyck's theorem), free products, and direct products, and bridges `TauCeti`'s compressed relator expressions (`TauCeti.GroupPresentation`) and straight-line normal-closure certificates (`TauCeti.NormalClosureProgram`) to `Group.Presentation` and `PresentedGroup`.

**Main declarations**

- `Group.Presentation.lift_of`, `Group.Presentation.presentedGroupEquiv_mk`, `Group.Presentation.presentedGroupEquiv_of`, `Group.Presentation.presentedGroupEquiv_symm_lift`, `Group.Presentation.presentedGroupEquiv_symm_val`, `Group.Presentation.eq_presentedGroupEquiv_iff`: evaluation and uniqueness lemmas for `PresentedGroup P.rel ≃* G`.
- `PresentedGroup.emptyRelatorsEquiv`, `Group.Presentation.presentedGroup`, `Group.Presentation.presentedGroup_presentedGroupEquiv`, `Group.Presentation.freeGroup`, `Group.Presentation.freeGroup_presentedGroupEquiv`, `Group.Presentation.ofMulEquiv`, `Group.Presentation.ofMulEquiv_presentedGroupEquiv`, `Group.Presentation.reindexEquiv`, `Group.Presentation.reindexEquiv_presentedGroupEquiv`: canonical presentations and transport across isomorphisms and generator bijections.
- `Group.mulTableRelators`, `Group.normalClosure_mulTableRelators`, `Group.Presentation.mulTable`, `Group.presentedGroupMulTableEquiv`, `Group.Presentation.mulTable_presentedGroupEquiv`, `Group.finite_mulTableRelators`, `Group.ncard_mulTableRelators`, `Group.ncard_mulTableRelators_le`: multiplication-table presentation $\langle G \mid g \cdot h \cdot (gh)^{-1}\rangle$, its exact cardinality $1 + (|G| - 1)\,|G|$, and its $|R| \le |G|^2$ bound.
- `PresentedGroup.exists_comp_mk_eq_iff`, `PresentedGroup.comap_mk_normalClosure_image`, `PresentedGroup.quotientNormalClosureEquiv`, `Group.Presentation.quotient`, `Group.Presentation.quotientOfNormalClosureEq`: von Dyck's quotient presentation theorem.
- `TauCeti.NormalClosureProgram.subsingleton_quotient_of_eval_eq`, `TauCeti.NormalClosureProgram.subsingleton_presentedGroup_insert`: normal-closure certificate criteria for triviality of single-relator quotients.
- `Group.Presentation.coprod`, `PresentedGroup.prodRelators`, `PresentedGroup.prodPresentations`, `Group.Presentation.prod`: presentations of free products and direct products.
- `TauCeti.GroupPresentation.totalLength_eq_sum_map_length`, `TauCeti.GroupPresentation.finite_relatorSet`, `TauCeti.GroupPresentation.ncard_relatorSet_le`, `TauCeti.GroupPresentation.ncard_relatorSet_le_expected`, `TauCeti.GroupPresentation.toPresentation`, `TauCeti.GroupPresentation.instIsFinitelyPresented`, `TauCeti.GroupPresentation.presentationOfMulEquiv`: bridge from auditable finite presentations to `Group.Presentation` and `Group.IsFinitelyPresented`.
- `PresentedGroup.nontrivial_prodPresentations_zmod_two_three`, `Group.nontrivial_presentedGroup_mulTable_perm_fin_three`: concrete `[Nontrivial]` witnesses.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*


### The Boone--Novikov Theorem on Unsolvability of the Word Problem

`PaperLib.GroupTheory.Presentation.BooneNovikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/BooneNovikov.lean) · 12 public theorems · 25 definitions · 594 lines

Complete proof in Lean with standard axioms of the **Boone--Novikov Theorem** (Novikov 1955; Boone 1959) via Higman's Embedding Theorem (Higman 1961): there exists a finitely presented group whose word problem is algorithmically unsolvable (and $\Sigma^0_1$ many-one complete).

**Main declarations**

- `FreeGroup.conjLiftFinTwo`, `FreeGroup.conjLiftFinTwo_def`, `FreeGroup.conjLiftFinTwo_of`, `FreeGroup.conjLiftFinTwo_injective`, `FreeGroup.not_injective_conjLiftFinTwo_self`: rank-`ℵ₀` conjugate free subgroup of `FreeGroup (Fin 2)` and sharpness of `x ≠ y`.
- `PresentedGroup.exists_three_gen_rePred_embedding`: effective Higman--Neumann--Neumann embedding of any c.e. presentation on `ℕ` into a 3-generator c.e. presentation on `Fin 3`.
- `PresentedGroup.exists_finite_presentation_embedding_of_rePred_nat`, `PresentedGroup.exists_finite_presentation_encode_rePred`: effective Higman embedding of any c.e. presentation on `ℕ` (and encoding of any c.e. set `A ⊆ ℕ`) into a finite presentation.
- `PresentedGroup.HasSolvableWordProblem.of_mulEquiv_fin`, `PresentedGroup.hasSolvableWordProblem_iff_of_mulEquiv_fin`: isomorphism invariance of solvable word problems across finite generating sets.
- `PresentedGroup.exists_finite_presentation_isManyOneComplete_wordProblem`, `PresentedGroup.exists_finite_presentation_unsolvable_wordProblem`, `Group.exists_isFinitelyPresented_unsolvable_wordProblem`: the Boone--Novikov Theorem in strong $\Sigma^0_1$ many-one complete, finite-presentation, and intrinsic `Group.IsFinitelyPresented` forms.
- * (`\label{sec:presentation-boone-novikov}`), synthesizing:
- P. S. Novikov, *On the algorithmic unsolvability of the word problem in group theory*, Trudy Mat. Inst. Steklov. 44 (1955), 1--143.
- W. W. Boone, *The word problem*, Ann. of Math. (2) 70 (1959), 207--265.
- G. Higman, B. H. Neumann, and H. Neumann, *Embedding theorems for groups*, J. London Math. Soc. 24 (1949), 247--254.
- G. Higman, *Subgroups of finitely presented groups*, Proc. Roy. Soc. Ser. A 262 (1961), 455--475.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*; [Boone 1959](https://doi.org/10.2307/1970103), *The Word Problem*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*


### Brown–Spencer Strict Monoidal Groupoids of Crossed Modules

`PaperLib.GroupTheory.Presentation.CategorificationTopologyRepresentation.CrossedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/CategorificationTopologyRepresentation/CrossedModule.lean) · 45 public theorems · 6 definitions · 572 lines

Building directly on the foundational theory of Whitehead precrossed and crossed modules in `PaperLib.GroupTheory.GroupAction.CrossedModule.Basic` (`IsPrecrossedModule`, `IsCrossedModule`, `IsPrecrossedModule.PiOne`) and `PaperLib.GroupTheory.Automorphism.Outer` (`MulAut.ker_conj_eq_center`, `MulAut.OutAut`), this module supplies:

- `ConjAct` crossed-module instances for `ConjAct.toConjAct.toMonoidHom` and its restriction to any normal subgroup (`PaperLib.ConjAct.instIsCrossedModuleToConjAct`, `PaperLib.ConjAct.instIsCrossedModuleToConjActCompSubtype`);
- explicit homotopy-group isomorphisms `PaperLib.MulAut.conjKerMulEquivCenter` and `PaperLib.MulAut.conjPiOneMulEquivOutAut` identifying $\pi_2(\mathrm{inn}_G) \simeq Z(G)$ and $\pi_1(\mathrm{inn}_G) \simeq \mathrm{Out}(G)$;
- the **Brown–Spencer strict monoidal groupoid** `PaperLib.MonoidHom.CrossedModuleGroupoid d` associated to any crossed module `d : M →* G`, with strict monoidal laws, strict object inverses, explicit decategorification isomorphisms `piZeroMulEquivPiOne` onto `IsPrecrossedModule.PiOne d` and `autUnitMulEquivPiTwo` onto `d.ker`, and `[Nontrivial]` witnesses on `Multiplicative ℤ`.

**Main definitions**

- `PaperLib.ConjAct.instIsCrossedModuleToConjAct`, `PaperLib.ConjAct.instIsCrossedModuleToConjActCompSubtype`: `IsCrossedModule` instances for `ConjAct.toConjAct` and its normal-subgroup restrictions.
- `PaperLib.MulAut.conjKerMulEquivCenter`, `PaperLib.MulAut.conjPiOneMulEquivOutAut`: explicit group isomorphisms `(MulAut.conj : G →* MulAut G).ker ≃* Subgroup.center G` and `IsPrecrossedModule.PiOne (MulAut.conj (G := G)) ≃* MulAut.OutAut G`.
- `PaperLib.MonoidHom.CrossedModuleGroupoid`, `PaperLib.MonoidHom.CrossedModuleGroupoid.Hom`, `PaperLib.MonoidHom.CrossedModuleGroupoid.instGroupoid`, `PaperLib.MonoidHom.CrossedModuleGroupoid.instMonoidalCategoryStruct`, `PaperLib.MonoidHom.CrossedModuleGroupoid.instMonoidalCategory`: the Brown–Spencer strict monoidal groupoid of a crossed module.
- `PaperLib.MonoidHom.CrossedModuleGroupoid.instGroupQuotientIsIsomorphic`, `PaperLib.MonoidHom.CrossedModuleGroupoid.piZeroMulEquivPiOne`, `PaperLib.MonoidHom.CrossedModuleGroupoid.autUnitMulEquivPiTwo`: group structure on isomorphism classes and explicit decategorification isomorphisms onto `IsPrecrossedModule.PiOne d` and `d.ker`.

**Main results**

- `PaperLib.MulAut.coe_conjKerMulEquivCenter_apply`, `PaperLib.MulAut.coe_conjKerMulEquivCenter_symm_apply`, `PaperLib.MulAut.conjPiOneMulEquivOutAut_mkPiOne`, `PaperLib.MulAut.conjPiOneMulEquivOutAut_symm_mk`: evaluation formulas for inner-automorphism homotopy-group isomorphisms.
- `PaperLib.MonoidHom.CrossedModuleGroupoid.hom_ext`, `PaperLib.MonoidHom.CrossedModuleGroupoid.nonempty_iso_iff_mul_inv_mem_range`, `PaperLib.MonoidHom.CrossedModuleGroupoid.nonempty_iso_iff_inv_mul_mem_range`, `PaperLib.MonoidHom.CrossedModuleGroupoid.nonempty_iso_iff_quotient_mk_eq`: morphism extensionality and isomorphism criteria in `CrossedModuleGroupoid d`.
- `PaperLib.MonoidHom.CrossedModuleGroupoid.tensorHom_id`, `PaperLib.MonoidHom.CrossedModuleGroupoid.id_tensorHom`, `PaperLib.MonoidHom.CrossedModuleGroupoid.tensorHom_assoc_hom`, `PaperLib.MonoidHom.CrossedModuleGroupoid.comp_tensorHom_comp`, `PaperLib.MonoidHom.CrossedModuleGroupoid.tensorObj_inv`, `PaperLib.MonoidHom.CrossedModuleGroupoid.inv_tensorObj`, `PaperLib.MonoidHom.CrossedModuleGroupoid.tensorUnit_tensorObj`, `PaperLib.MonoidHom.CrossedModuleGroupoid.tensorObj_tensorUnit`, `PaperLib.MonoidHom.CrossedModuleGroupoid.tensorObj_assoc`: strict monoidal laws and strict object inverses.
- `PaperLib.MonoidHom.CrossedModuleGroupoid.piZeroMulEquivPiOne_apply`, `PaperLib.MonoidHom.CrossedModuleGroupoid.piZeroMulEquivPiOne_symm_apply`, `PaperLib.MonoidHom.CrossedModuleGroupoid.coe_autUnitMulEquivPiTwo_apply`, `PaperLib.MonoidHom.CrossedModuleGroupoid.autUnitMulEquivPiTwo_symm_asIso_hom_hom`, `PaperLib.MonoidHom.CrossedModuleGroupoid.autUnitMulEquivPiTwo_symm_asIso_inv_hom`, `PaperLib.MonoidHom.CrossedModuleGroupoid.nontrivial_piZero_one_multiplicative_int`, `PaperLib.MonoidHom.CrossedModuleGroupoid.nontrivial_autUnit_one_multiplicative_int`: decategorification evaluation lemmas and nontriviality witnesses on `Multiplicative ℤ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; Riehl 2017, *Category Theory in Context*


### Center-Preserving Word-Problem Embeddings via the Center Rope Trick

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.CenterRopeTrick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/CenterRopeTrick.lean) · 1 public theorems · 4 definitions · 954 lines

Establishes Ould Houcine's center-preserving finitely presented embedding theorem (`exists_fp_embedding_preserving_center_of_stronglyBenign`) via a five-step HNN center-rope tower built on the triple central product and reflexive HNN double-copy subgroups from `PaperLib.GroupTheory.Presentation.ClaphamEmbedding.TripleCentralProduct`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_fp_embedding_preserving_center_of_stronglyBenign`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*


### Center-Preserving Reduction to 4-Generator Groups with Solvable Word Problem

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.CountableReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/CountableReduction.lean) · 19 public theorems · 15 definitions · 977 lines

This module proves Ould Houcine's countable-to-4-generator center-preserving embedding theorem (Theorem I of Ould Houcine, *Embeddings in finitely presented groups which preserve the center*, J. Algebra 307 (2007), 1--23): every countably presented group `PresentedGroup rels` over a `[Primcodable α]` generator alphabet with solvable word problem and decidable center embeds computably into a 4-generator presented group `PresentedGroup rels₁` with solvable word problem whose center is precisely the image of the center of `PresentedGroup rels`.

**Main declarations**

- `ClaphamEmbedding.oddConj`, `ClaphamEmbedding.evenConj`, `ClaphamEmbedding.oddHom`, `ClaphamEmbedding.evenHom`: odd and even conjugate free subgroups of rank $\aleph_0$ in `FreeGroup (Fin 3)`.
- `ClaphamEmbedding.oddDecode`, `ClaphamEmbedding.evenDecode`: computable partial inverses deciding membership in `oddHom.range` and `evenHom.range` and recovering preimages.
- `ClaphamEmbedding.exists_fin_four_embedding_preserving_center`: Ould Houcine's Theorem I, embedding any `[Primcodable α]`-presented group with solvable word problem and decidable center into a 4-generator group with solvable word problem while preserving the center.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*


### Decidable Subgroups of Free Groups Are Strongly Benign

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.DecidableBenign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/DecidableBenign.lean) · 15 public theorems · 16 definitions · 1,477 lines

Every subgroup `R ≤ FreeGroup (Fin n)` with `ComputablePred (· ∈ R)` is strongly benign (`ClaphamEmbedding.isStronglyBenign_of_computablePred`), building on `ClaphamEmbedding.isStronglyBenign_of_computablePred_nat` from `HaltingBenign`:

1. **Base-`(2n + 1)` word coding and word graph**: `wordCode`, primitive recursive partial inverse `decodeWordCode`, and `isStronglyBenign_wordGraph`.
2. **Amalgamated-product projection and main theorem**: effective membership for sup-subgroups in amalgamated products, yielding `isStronglyBenign_of_computablePred`.

**Public declarations** (extracted from source; the module docstring lists none)

`wordBase`, `wordBase_def`, `letterDigit`, `letterDigit_def`, `letterDigit_pos`, `letterDigit_lt_wordBase`, `letterDigit_injective`, `wordCode`, `wordCode_nil`, `wordCode_cons`, `wordCode_eq_add_iff`, `wordCode_injective`, `decodeWordCode`, `decodeWordCode_eq_some_iff`, `primrec_decodeWordCode`, `computablePred_range_wordCode`, `scaleHNN`, `wordGraphGen`, `wordGraphGen_def`, `isStronglyBenign_wordGraph`, `isStronglyBenign_of_computablePred`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Effective Amalgamated Free Products, Alternating Normal Forms, and Greedy Subgroup Joins

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.EffectiveAmalgProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/EffectiveAmalgProd.lean) · 40 public theorems · 21 definitions · 1,473 lines

Binary amalgamated free products `ClaphamEmbedding.AmalgProd` built on `Group.amalgamationRel` (`PaperLib.GroupTheory.Pushout.Amalgamated`), `Monoid.Coprod`, and `Mathlib.GroupTheory.PushoutI` (note: `PaperLib.GroupTheory.Presentation.HigmanEmbedding.Benign` currently fails to compile under Lean `v4.36.0` due to removed `Group.closure_finset_fg`, so `AmalgProd` and its normal-form API are provided directly on compiling `Group.amalgamationRel`), uniqueness of alternating reduced normal forms up to amalgamated-base cosets, finite-presentation closure, computable alternating normal-form reduction, word-problem and factor-membership decidability, and the greedy subgroup-join membership theorem.

**Main declarations**

- `AmalgProd`, `AmalgProd.{inl,inr,lift,hom_ext,induction_on,swap,inl_injective,inr_injective, inf_range_eq,IsAlternatingReduced,eval,eval_not_mem_base_range,exists_base_mul_alternatingReduced, alternatingReduced_unique}`, `isFinitelyPresented_{coprod,amalgProd}`.
- `amalgSurj`, `exists_computable_amalgReduce`, `hasSolvableWordProblem_{amalgProd,coprod}`, `hasDecidableMem_amalgProd_{base,inl,inr}_range`, `hasDecidableMem_coprod_{inl,inr}_range`.
- `inf_base_range_sup_amalgProd`, `hasDecidableMem_sup_amalgProd`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Effective HNN Extensions: Finite Presentability, Britton Reduction, and Center Preservation

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.EffectiveHNN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/EffectiveHNN.lean) · 26 public theorems · 12 definitions · 1,137 lines

This module establishes finite presentability, effective Britton reduction over arbitrary `[Primcodable α]` generating alphabets, center preservation, and reflexive HNN conjugate-coset membership decidability for HNN extensions `HNNExtension G A B e`:

1. **Finite presentability** (`ClaphamEmbedding.isFinitelyPresented_hnnExtension`): if `G` is finitely presented and `A ≤ G` is finitely generated, then `HNNExtension G A B e` is finitely presented.
2. **Effective Britton reduction** (`ClaphamEmbedding.exists_computable_hnnReduce`): for any `[Primcodable α]` alphabet and `φG : FreeGroup α →* G`, given computable membership tests for `A, B ≤ G` and computable word lifts for `e` and `e.symm`, there is a total computable function reducing every word in `FreeGroup (Option α)` to an equivalent pinch-free formal HNN word `FreeGroup α × List (Bool × FreeGroup α)`. Corollaries yield decidable base-group membership and solvable word problem for `HNNExtension G A B e`.
3. **Center preservation** (`ClaphamEmbedding.center_hnnExtension_eq_map_of`): if `e` fixes `Subgroup.center G ≤ A` pointwise and some `g ∈ G` has no conjugate in `A ∪ B`, then `Subgroup.center (HNNExtension G A B e) = (Subgroup.center G).map HNNExtension.of`.
4. **Reflexive HNN conjugate-coset membership** (`ClaphamEmbedding.hasDecidableMem_mul_conj_inv_t`, `ClaphamEmbedding.hasDecidableMem_mul_conj_t`): in `HNNExtension K L L (MulEquiv.refl L)` with `L` finitely generated and decidable, if `S ≤ G ≤ K` and `G`, `G * L`, and `S * (G ⊓ L)` have decidable membership in `K`, then `S * (t⁻¹ * G * t)` and `S * (t * G * t⁻¹)` have decidable membership in the HNN extension.

**Public declarations** (extracted from source; the module docstring lists none)

`hnnWordHom`, `hnnWordHom_def`, `hnnWordHom_of_none`, `hnnWordHom_of_some`, `hnnWordHom_map_some`, `hnnWordHom_surjective`, `hnnWordEval`, `hnnWordEval_def`, `hnnWordEval_nil`, `hnnWordEval_cons`, `IsHNNPinchFree`, `isHNNPinchFree_def`, `isHNNPinchFree_nil`, `isHNNPinchFree_singleton`, `isHNNPinchFree_cons_cons`, `hnnWordEval_map_fst_eq_of_eq`, `hnnWordEval_not_mem_of_range_of_isHNNPinchFree`, `hnnWordEval_ne_one_of_isHNNPinchFree`, `isFinitelyPresented_hnnExtension`, `exists_computable_hnnReduce`, `computablePred_hnnWordHom_mem_of_range`, `computablePred_hnnWordHom_eq_one`, `hasDecidableMem_of_range_hnnExtension_of_lifts`, `hasSolvableWordProblem_hnnExtension_of_lifts`, `hasDecidableMem_of_range_hnnExtension`, `hasSolvableWordProblem_hnnExtension`, `center_hnnExtension_eq_map_of`, `hasDecidableMem_mul_conj_inv_t`, `hasDecidableMem_mul_conj_t`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Britton 1963](https://doi.org/10.2307/1970200), *The Word Problem*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*


### Decidable Membership and Computable Word Lifting in Finitely Generated Groups

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.EffectiveMem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/EffectiveMem.lean) · 21 public theorems · 1 definitions · 409 lines

This module develops generating-set-invariant decidable subset membership (`Group.HasDecidableMem`) for finitely generated groups, together with computable word-lifting and factorization primitives needed for effective Britton reduction, effective amalgamated-product normal forms, and strongly benign subgroups:

1. **`Group.HasDecidableMem`**: a subset `S : Set G` of a group `G` has decidable membership if there exists a surjective homomorphism `φ : FreeGroup (Fin n) →* G` such that `ComputablePred (fun w ↦ φ w ∈ S)`. By `FreeGroup.computablePred_comp_iff_of_surjective`, this is independent of the choice of finite generating surjection (`Group.hasDecidableMem_iff_of_surjective`), generalizes `Group.HasSolvableWordProblem` (`Group.hasDecidableMem_singleton_one_iff`), and is closed under Boolean operations, preimages along group homomorphisms, left/right translates, inversion, subgroup-product commutation (`(A : Set G) * (B : Set G)` iff `(B : Set G) * (A : Set G)`), group isomorphisms, and direct products.
2. **Computable Word Lifting and Factorization**:
- `Group.exists_computable_lift_of_fg`: for any finitely generated subgroup `A ≤ G₁` with decidable membership in a finitely generated group `G₁` with solvable word problem, and any homomorphism `ψ : A →* G₂` into a finitely generated group `G₂`, there is a total computable word map lifting `ψ` on `φ₁⁻¹(A)`.
- `Group.exists_computable_factor_mul_fg`: whenever `S : Set G` and `S * (H : Set G)` have decidable membership with `H : Subgroup G` finitely generated, there is a total computable factorizer extracting `h ∈ H` with `g * h⁻¹ ∈ S` on every `g ∈ S * H`.

**Main declarations**

- `Group.HasDecidableMem`, `Group.hasDecidableMem_def`, `Group.hasDecidableMem_iff`, `Group.HasDecidableMem.fg`, `Group.hasDecidableMem_iff_of_surjective`, `Group.hasDecidableMem_singleton_one_iff`.
- `Group.HasDecidableMem.compl`, `Group.HasDecidableMem.inter`, `Group.HasDecidableMem.union`, `Group.HasDecidableMem.preimage`, `Group.HasDecidableMem.of_mulEquiv`, `Group.HasDecidableMem.inv_set`, `Group.hasDecidableMem_mul_subgroup_comm`, `Group.HasDecidableMem.prod_set`.
- `Group.exists_computable_lift_of_fg`, `Group.exists_computable_factor_mul_fg`, `Group.hasDecidableMem_freeGroup_fin_iff`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Sims 1994](https://doi.org/10.1017/cbo9780511574702), *Computation with Finitely Presented Groups*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Strong Benignness of Register-Machine Halting Sets

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.HaltingBenign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/HaltingBenign.lean) · 9 public theorems · 7 definitions · 464 lines

Every universally terminating register machine `M : RegisterMachine.Program m r` has a strongly benign halting-set subgroup `conjSubgroup (r + 1) (haltSet M)` in `HigmanBase (r + 1)` (`ClaphamEmbedding.isStronglyBenign_haltsAtZero`). Combining this with the total register-machine realization of computable predicates on `ℕ` yields strong benignness of the 1-dimensional integer conjugate subgroup attached to any `ComputablePred P` on `ℕ` (`ClaphamEmbedding.isStronglyBenign_of_computablePred_nat`).

**Public declarations** (extracted from source; the module docstring lists none)

`configVec`, `configVec_def`, `configVec_castSucc`, `configVec_last`, `configVec_injective`, `haltSet`, `haltSet_def`, `mem_haltSet_iff`, `configVec_mem_haltSet_iff`, `isStronglyBenign_haltsAtZero`, `isStronglyBenign_of_computablePred_nat`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive unsolvability of Post's problem of 'Tag' and other topics in theory of Turing machines*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Effective Normal Forms in `HigmanBase` and Binary-Doubling Ascending HNN Extensions

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.HigmanBaseEffective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/HigmanBaseEffective.lean) · 75 public theorems · 31 definitions · 1,482 lines

Base groups `HigmanBase m := Multiplicative ℤ ∗ Multiplicative (Fin m → ℤ)`, semidirect-product normal form `FreeGroup (Fin m → ℤ) ⋊ Multiplicative (Fin m → ℤ)`, free-group product splitting, general ascending HNN normal forms, binary-doubling box HNNs (`doubleHNN`), coordinate-box witnesses (`exists_strongBenign_box`), and word-scaling HNNs (`wordScaleHNN`). All proofs use only standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`freeGroup_toWord_map_of_injective`, `freeGroup_mem_closure_of_image_iff`, `freeGroup_mem_mul_closure_of_image_iff`, `computablePred_freeGroup_mul_closure_of_image_param`, `computablePred_freeGroup_mul_closure_of_image`, `computablePred_freeGroup_closure_of_image`, `HigmanBase`, `baseC`, `baseC_def`, `baseVec`, `baseVec_def`, `baseVec_zero`, `baseVec_add`, `baseVec_neg`, `conjC`, `conjC_def`, `conjC_zero`, `baseVec_mul_conjC_mul_inv`, `conjCHom`, `conjCHom_def`, `conjCHom_of`, `conjSubgroup`, `conjSubgroup_def`, `conjSubgroup_eq_map`, `shiftAct`, `shiftAct_apply_of`, `shiftAct_symm_apply_of`, `higmanBaseEquiv`, `higmanBaseEquiv_baseC`, `higmanBaseEquiv_baseVec`, `higmanBaseEquiv_conjC`, `higmanBaseEquiv_conjCHom`, `higmanBaseEquiv_symm_inl`, `higmanBaseEquiv_symm_inr`, `conjCHom_injective`, `mem_conjSubgroup_iff`, `conjC_mem_conjSubgroup_iff`, `conjSubgroup_inter`, `conjSubgroup_union`, `mem_mul_conjSubgroup_iff` …

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Strongly Benign Subgroups: Closure Properties and Partial-Automorphism Closure

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.StrongBenign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/StrongBenign.lean) · 18 public theorems · 12 definitions · 1,484 lines

Clapham's strong benignity theory (`ClaphamEmbedding.IsStronglyBenign`), the word-problem-preserving counterpart of Higman's benign subgroups:

1. **Definition and universe lowering**: `IsStronglyBenign`, `isStronglyBenign_iff_type0`.
2. **Basic and structural closure**: `IsStronglyBenign.{hasDecidableMem,of_fg,bot,top,of_mulEquiv, prod,comap_of_injective,map_of_injective}`.
3. **Strong intersection**: `IsStronglyBenign.inf`.
4. **Strong partial-automorphism closure**: `partialAutClosure`, `isStronglyBenign_partialAutClosure` (local copy since `HigmanEmbedding.Arithmetic` currently fails to build under Lean `v4.36.0` via `HigmanEmbedding.Benign:979`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsStronglyBenign`, `isStronglyBenign_def`, `isStronglyBenign_iff`, `isStronglyBenign_iff_type0`, `IsStronglyBenign.hasDecidableMem`, `IsStronglyBenign.of_fg`, `IsStronglyBenign.bot`, `IsStronglyBenign.top`, `IsStronglyBenign.of_mulEquiv`, `IsStronglyBenign.prod`, `IsStronglyBenign.comap_of_injective`, `IsStronglyBenign.map_of_injective`, `IsStronglyBenign.inf`, `partialAutClosure`, `partialAutClosure_def`, `le_partialAutClosure`, `partialAutClosure_le`, `partialAutClosure_map_le`, `partialAutClosure_map_inv_le`, `isStronglyBenign_partialAutClosure`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Universally Terminating Register Machines and Decidable Halting Sets

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.TotalRegisterMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/TotalRegisterMachine.lean) · 60 public theorems · 21 definitions · 1,463 lines

A deterministic $r$-register Minsky machine `M : RegisterMachine.Program m r` is **universally terminating** (`RegisterMachine.Program.TerminatesFromAll`) if it reaches `Fin.last m` from *every* configuration `c : RegisterMachine.Config m r`. Universal termination yields decidability of `M.HaltsAtZero` (and of its `Fin (r + 1) → ℤ` encoding), is preserved by structured combinators, and realizes every `Nat.Primrec'` function and every `ComputablePred` on `ℕ`.

**Main declarations**

- `RegisterMachine.Instr.reg`: register index accessed by an instruction.
- `RegisterMachine.Program.TerminatesFromAll`, `terminatesFromAll_def`, `terminatesFromAll_iff`, `TerminatesFromAll.exists_minimal`, `TerminatesFromAll.exists_terminates`, `primrec_stepOrStay`, `primrec₂_run`, `TerminatesFromAll.computablePred_haltsAtZero`, `TerminatesFromAll.computablePred_haltsAtZero_intSnoc`.
- `RegisterMachine.Program.PreservesReg`, `preservesReg_def`, `preservesReg_iff`, `preservesReg_iff_instr_reg_ne`, `PreservesReg.run_eq`, and closure for `empty`, `incReg`, `clearReg`, `mapRegs`, `seqTotal`, `loopTotal`, `clearAllTotal`, `addMoveRegTotal`, `moveRegTotal`, `copyRegTotal`, `branchZero`.
- `RegisterMachine.exists_total_computes_of_primrec'`: compilation of `Nat.Primrec'` into universally terminating register machines.
- `ComputablePred.exists_total_registerMachine`: every `ComputablePred` on `ℕ` is accepted at zero by a universally terminating register machine with computable `HaltsAtZero`.
- `RegisterMachine.isZeroProg`, `isZeroProg_terminatesFromAll`, `isZeroProg_haltsAtZero_iff`: concrete universally terminating witness accepting `{0}`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive unsolvability of Post's problem of 'Tag' and other topics in theory of Turing machines*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*


### Triple Central Products, Reflexive HNN Double Copies, and Free-Product Centers

`PaperLib.GroupTheory.Presentation.ClaphamEmbedding.TripleCentralProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/ClaphamEmbedding/TripleCentralProduct.lean) · 26 public theorems · 15 definitions · 942 lines

Provides three reusable algebraic and computability ingredients for center-preserving finitely presented group embeddings:

1. `TripleCentralProduct` (`centralTripleKer`, `tripleEmb₁`, `tripleEmb₂`, `tripleEmb₃`, pairwise factor commutation `tripleEmb₁_mul_tripleEmb₂_comm`, `tripleEmb₁_mul_tripleEmb₃_comm`, `tripleEmb₂_mul_tripleEmb₃_comm`, `tripleEmb_eq_of_mem_center`, `center_tripleCentralProduct`, `mk_mem_tripleEmb₁_range_iff`, `mk_mem_tripleEmb₂_range_iff`, `mk_mem_tripleEmb₃_range_iff`, `hasSolvableWordProblem_tripleCentralProduct`, and `hasDecidableMem_tripleEmb₁_range` / `hasDecidableMem_tripleEmb₂_range` / `hasDecidableMem_tripleEmb₃_range`).
2. Reflexive HNN double-copy subgroup (`exists_doubleCopy_hom`, `hasDecidableMem_doubleCopy`).
3. Trivial center of nontrivial free products (`center_coprod_eq_bot`).

**Public declarations** (extracted from source; the module docstring lists none)

`centralTripleKer`, `centralTripleKer_def`, `TripleCentralProduct`, `mem_centralTripleKer_iff`, `tripleEmb₁`, `tripleEmb₁_def`, `tripleEmb₁_apply`, `tripleEmb₂`, `tripleEmb₂_def`, `tripleEmb₂_apply`, `tripleEmb₃`, `tripleEmb₃_def`, `tripleEmb₃_apply`, `tripleEmb₁_injective`, `tripleEmb₂_injective`, `tripleEmb₃_injective`, `tripleEmb₁_mul_tripleEmb₂_comm`, `tripleEmb₁_mul_tripleEmb₃_comm`, `tripleEmb₂_mul_tripleEmb₃_comm`, `tripleEmb_eq_of_mem_center`, `center_tripleCentralProduct`, `mk_mem_tripleEmb₁_range_iff`, `mk_mem_tripleEmb₂_range_iff`, `mk_mem_tripleEmb₃_range_iff`, `hasSolvableWordProblem_tripleCentralProduct`, `hasDecidableMem_tripleEmb₁_range`, `hasDecidableMem_tripleEmb₂_range`, `hasDecidableMem_tripleEmb₃_range`, `exists_doubleCopy_hom`, `hasDecidableMem_doubleCopy`, `center_coprod_eq_bot`

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*


### Normal-Closure Compactness, B. H. Neumann's Theorem, and Wall's Retract Theorem

`PaperLib.GroupTheory.Presentation.FinitelyPresented.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FinitelyPresented/Basic.lean) · 12 public theorems · 1 definitions · 405 lines

This module develops the core structural criteria for finitely presented groups (`Group.IsFinitelyPresented` and `AddGroup.IsFinitelyPresented`) and finitely normally generated subgroups (`Subgroup.IsFinitelyNormallyGenerated` and `AddSubgroup.IsFinitelyNormallyGenerated`), building on `Mathlib.GroupTheory.FinitelyPresentedGroup` and `Mathlib.GroupTheory.Presentation`:

1. **Compactness of normal closure**: membership in `Subgroup.normalClosure S` and finite normal generation of `Subgroup.normalClosure S` reduce to finite subsets `F ⊆ S`.
2. **Multiplicative--additive transport**: equivalence and typeclass transfer between `Group.IsFinitelyPresented (Multiplicative A)` and `AddGroup.IsFinitelyPresented A` (and dually for `Additive G`).
3. **B. H. Neumann's theorem (1937)**: for a finitely presented group `G`, *every* surjective homomorphism from a finitely generated group onto `G` has finitely normally generated kernel; in particular every presentation of `G` on finitely many generators admits a finite subset of relators with the same normal closure.
4. **Wall's retract theorem**: any group retract of a finitely presented group is finitely presented.

**Main declarations**

- `Subgroup.mem_normalClosure_iff_exists_finite`, `Subgroup.isFinitelyNormallyGenerated_normalClosure_iff`, `Subgroup.IsFinitelyNormallyGenerated.sup`: finite-subset compactness of normal closures.
- `Group.isFinitelyPresented_multiplicative_iff`, `AddGroup.isFinitelyPresented_additive_iff`, `Group.IsFinitelyPresented.instMultiplicative`, `AddGroup.IsFinitelyPresented.instAdditive`: multiplicative--additive transport for `IsFinitelyPresented`.
- `Group.IsFinitelyPresented.fg`, `PresentedGroup.instFG`, `Group.IsFinitelyPresented.isFinitelyNormallyGenerated_ker`, `Group.isFinitelyPresented_iff_fg_and_forall_ker`, `Group.Presentation.exists_finite_subset_rel`, `PresentedGroup.exists_finite_subset_normalClosure_eq`, `Group.IsFinitelyPresented.isFinitelyNormallyGenerated_ker_of_fg`: B. H. Neumann's theorem.
- `MonoidHom.isFinitelyNormallyGenerated_ker_of_retract`, `Group.IsFinitelyPresented.of_retract`: Wall's retract theorem.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Neumann 1937](https://doi.org/10.1112/jlms/s1-12.46.120), *Some remarks on infinite groups*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness conditions for CW-complexes*


### P. Hall's Extension Lemma for Finitely Presented Groups

`PaperLib.GroupTheory.Presentation.FinitelyPresented.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FinitelyPresented/Extension.lean) · 2 public theorems · 0 definitions · 295 lines

This module proves P. Hall's extension lemma for finitely presented groups (`Group.IsFinitelyPresented` and `AddGroup.IsFinitelyPresented`) and its closure corollaries for direct and semidirect products:

1. **Quotient form**: if `N` is a normal subgroup of `G` and both `N` and `G ⧸ N` are finitely presented, then `G` is finitely presented.
2. **Kernel-and-range form**: if `π : G →* Q` has both `π.ker` and `π.range` finitely presented, then `G` is finitely presented.
3. **Products**: direct products `G × H` and semidirect products `N ⋊[φ] Q` of finitely presented groups are finitely presented.

**Main declarations**

- `Group.IsFinitelyPresented.of_quotient`, `Group.IsFinitelyPresented.of_ker_of_range`, `Group.IsFinitelyPresented.instProd`, `AddGroup.IsFinitelyPresented.instProd`, `Group.IsFinitelyPresented.instSemidirectProduct`: P. Hall's extension lemma and product closure instances.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Hall 1954](https://doi.org/10.1112/plms/s3-4.1.419), *Finiteness conditions for soluble groups*


### Two-Generated Non-Finitely-Presented Lamplighter Witness and `[F₂, F₂]`

`PaperLib.GroupTheory.Presentation.FinitelyPresented.Lamplighter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FinitelyPresented/Lamplighter.lean) · 6 public theorems · 6 definitions · 360 lines

This module constructs an explicit two-generated infinite group that is not finitely presented and contrasts it with the commutator subgroup of the rank-two free group:

1. **Lamplighter witness**: the two-generated lamplighter group `(ℤ/2ℤ) ≀ ℤ`, presented by `a² = 1` and `[a, tᵏ a t⁻ᵏ] = 1` (`k ≥ 1`), is nontrivial, infinite, and finitely generated yet not finitely presented, separated via shift-invariant central extensions of `ℤ →₀ ZMod 2` by `ZMod 2`.
2. **Commutator subgroup of `F₂`**: by contrast, `commutator (FreeGroup (Fin 2))` equals the normal closure of the single commutator `⁅FreeGroup.of 0, FreeGroup.of 1⁆`, and is therefore finitely normally generated despite having infinite rank as a free group.

**Main declarations**

- `PresentedGroup.lamplighterRelators`, `PresentedGroup.instInfiniteLamplighterRelators`, `PresentedGroup.instNontrivialLamplighterRelators`, `PresentedGroup.fg_lamplighterRelators`, `PresentedGroup.not_isFinitelyPresented_lamplighterRelators`: two-generated infinite non-finitely-presented lamplighter witness.
- `FreeGroup.commutator_fin_two_eq_normalClosure`, `FreeGroup.isFinitelyNormallyGenerated_commutator_fin_two`: single-relator normal generation of `[F₂, F₂]`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Baumslag 1993](https://doi.org/10.1007/978-3-0348-8587-4), *Topics in Combinatorial Group Theory*; [Neumann 1937](https://doi.org/10.1112/jlms/s1-12.46.120), *Some remarks on infinite groups*


### Reidemeister--Schreier Coset Presentation and Finite-Index Invariance

`PaperLib.GroupTheory.Presentation.FinitelyPresented.Schreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FinitelyPresented/Schreier.lean) · 13 public theorems · 2 definitions · 310 lines

This module specializes `TauCeti.Schreier.stabilizerEquiv` to the left-coset action of a presented group `G₀ = PresentedGroup (FreeGroup.mk '' W)` on `G₀ ⧸ H` and deduces finite-index and commensurability invariance of finite presentability:

1. **Coset stabilizer identification**: the stabilizer of the identity coset in `G ⧸ H` is `H`.
2. **Reidemeister--Schreier coset presentation**: explicit isomorphism `Subgroup.schreierCosetEquiv` and bundled presentation `Subgroup.schreierCosetPresentation` of any subgroup `H ≤ G₀` on `(G₀ ⧸ H) × α`.
3. **Finite-index and commensurability invariance**: a finite-index subgroup `H ≤ G` is finitely presented if and only if `G` is finitely presented, and commensurable subgroups of a group are simultaneously finitely presented.

**Main declarations**

- `Subgroup.stabilizer_quotient_mk_one`: stabilizer of the identity coset under left multiplication.
- `Subgroup.schreierCosetEquiv`, `Subgroup.schreierCosetPresentation`: Reidemeister--Schreier coset presentation and evaluation API.
- `Subgroup.isFinitelyPresented_of_finiteIndex`, `AddSubgroup.isFinitelyPresented_of_finiteIndex`, `Group.isFinitelyPresented_of_finiteIndex_subgroup`, `Subgroup.isFinitelyPresented_iff_of_finiteIndex`, `Subgroup.Commensurable.isFinitelyPresented_iff`: finite-index and commensurability invariance of finite presentability.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Schreier 1927](https://doi.org/10.1007/bf02952517), *Die Untergruppen der freien Gruppen*


### Presented Cocompact Fuchsian Groups, Triangle Bridges, and Generating Vectors

`PaperLib.GroupTheory.Presentation.FuchsianGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FuchsianGroup.lean) · 102 public theorems · 28 definitions · 1,097 lines

This module formalizes Fuchsian generator vectors $v = (a_1, \dots, a_{g_0}; b_1, \dots, b_{g_0}; c_1, \dots, c_r)$ in a group $G$ for a cocompact Fuchsian signature $\sigma = (g_0; [m_1, \dots, m_r])$, their functorial pushforwards and isomorphism invariance, the finitely presented cocompact Fuchsian group `PaperLib.FuchsianSignature.CocompactGroup` together with its universal homomorphism bijection `PaperLib.FuchsianSignature.CocompactGroup.homEquiv`, the canonical generator-inverting group isomorphism `PaperLib.FuchsianSignature.CocompactGroup.triangleGroupEquiv` onto `TauCeti.TriangleGroup`, Harvey's abelian least-common-multiple divisibility criterion and single-branch obstruction, Breuer's pairwise-coprime genus-zero perfectness and non-solvability criteria, and explicit witnesses in $\mathbb{Z}^\times$ and $\mathrm{Perm}(\mathrm{Fin}\,5)$.

**Main definitions**

- `PaperLib.FuchsianGeneratingVector`, `PaperLib.FuchsianGeneratingVector.SatisfiesRel`, `PaperLib.FuchsianGeneratingVector.PreservesBranchOrders`, `PaperLib.FuchsianGeneratingVector.GeneratesGroup`, `PaperLib.FuchsianGeneratingVector.IsGeneratingVector`: Fuchsian generator vectors, hyperbolic/branch/long products, relation satisfaction, branch-order preservation, and group generation.
- `PaperLib.FuchsianGeneratingVector.map`, `PaperLib.FuchsianGeneratingVector.mapEquiv`: functorial pushforward along group homomorphisms and equivalence along group isomorphisms.
- `PaperLib.FuchsianSignature.CocompactGroup`, `PaperLib.FuchsianSignature.canonicalVector`, `PaperLib.FuchsianSignature.CocompactGroup.lift`, `PaperLib.FuchsianSignature.CocompactGroup.homEquiv`, `PaperLib.FuchsianSignature.CocompactGroup.triangleGroupEquiv`: finitely presented cocompact Fuchsian group, universal property, and canonical isomorphism with `TauCeti.TriangleGroup`.
- `PaperLib.FuchsianGeneratingVector.intUnitsElementaryTwoVector`, `PaperLib.FuchsianGeneratingVector.permFiveTwoThreeFiveSubgroup`, `PaperLib.FuchsianGeneratingVector.permFiveTwoThreeFiveVector`: explicit abelian and non-solvable perfect witnesses in $\mathbb{Z}^\times$ and $\mathrm{Perm}(\mathrm{Fin}\,5)$.

**Main results**

- `PaperLib.FuchsianGeneratingVector.isGeneratingVector_mapEquiv_iff`: isomorphism invariance of Fuchsian generating vectors.
- `PaperLib.FuchsianSignature.CocompactGroup.instIsFinitelyPresented`: finite presentability of `PaperLib.FuchsianSignature.CocompactGroup`.
- `PaperLib.FuchsianGeneratingVector.orderOf_c_dvd_lcm_erase_of_commGroup`, `PaperLib.FuchsianGeneratingVector.branchPeriods_get_dvd_lcm_erase_of_commGroup`, `PaperLib.FuchsianGeneratingVector.not_exists_isGeneratingVector_of_length_eq_one`, `PaperLib.FuchsianGeneratingVector.isPerfect_of_orbitGenus_eq_zero_of_pairwise_coprime`, `PaperLib.FuchsianGeneratingVector.not_isSolvable_of_orbitGenus_eq_zero_of_coprime`: Harvey's abelian divisibility criteria and Breuer's pairwise-coprime genus-zero perfectness and non-solvability theorems.

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Macbeath 1967](https://doi.org/10.4153/cjm-1967-108-5), *The Classification of Non-Euclidean Plane Crystallographic Groups*


### Cocompact Fuchsian Signatures, Minimum Hyperbolic Area, and Hurwitz Bounds

`PaperLib.GroupTheory.Presentation.FuchsianSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FuchsianSignature.lean) · 66 public theorems · 14 definitions · 807 lines

This module formalizes cocompact Fuchsian signatures $\sigma = (g_0; [m_1, \dots, m_r])$, ramification defects $\delta(m) = 1 - 1/m$, normalized hyperbolic Euler measure $\mu(\sigma)$ and orbifold Euler characteristic $\chi_{\mathrm{orb}}(\sigma)$ bridged to `TauCeti.orbifoldEulerChar` and `TauCeti.Data.Rat.BranchDeficit`, Poincaré's $1/42$ minimum hyperbolic area inequality and $1/24$ second-minimum gap, the Riemann--Hurwitz relation and Hurwitz's $84(g - 1)$ automorphism bound, Breuer's signature bounds for large automorphism orders, and explicit signature witnesses.

**Main definitions**

- `PaperLib.FuchsianSignature`, `PaperLib.FuchsianSignature.IsOrdered`, `PaperLib.FuchsianSignature.ofRaw`, `PaperLib.FuchsianSignature.hurwitz`, `PaperLib.FuchsianSignature.unramified`, `PaperLib.FuchsianSignature.elementaryTwo`: cocompact Fuchsian signatures, ordered period sequences, sorting constructor, and canonical families.
- `PaperLib.FuchsianSignature.ramificationDefect`, `PaperLib.FuchsianSignature.eulerMeasure`, `PaperLib.FuchsianSignature.orbifoldEulerChar`, `PaperLib.FuchsianSignature.IsHyperbolic`: totalized-value safe ramification defect, normalized hyperbolic Euler measure, orbifold Euler characteristic, and hyperbolicity predicate.
- `PaperLib.FuchsianSignature.SatisfiesRiemannHurwitz`, `PaperLib.FuchsianSignature.IsLargeAutomorphismOrder`: Riemann--Hurwitz relation and Breuer's large-automorphism order predicate.

**Main results**

- `PaperLib.FuchsianSignature.orbifoldEulerChar_zero_three_eq`: bridge from genus-zero three-period signatures to `TauCeti.orbifoldEulerChar`.
- `PaperLib.FuchsianSignature.one_div_42_le_eulerMeasure_of_isHyperbolic`, `PaperLib.FuchsianSignature.one_div_24_le_eulerMeasure_of_ne_hurwitz`, `PaperLib.FuchsianSignature.eulerMeasure_eq_one_div_42_iff_eq_hurwitz`: Poincaré's $1/42$ minimum hyperbolic area inequality, $1/24$ second-minimum gap, and Hurwitz equality characterization.
- `PaperLib.FuchsianSignature.satisfiesRiemannHurwitz_iff_zmod_cleared`, `PaperLib.FuchsianSignature.order_le_84_mul_genus_sub_one`, `PaperLib.FuchsianSignature.order_eq_84_mul_genus_sub_one_iff_eq_hurwitz`: cleared-denominator Riemann--Hurwitz relation, Hurwitz's $84(g - 1)$ bound, and Breuer's large-automorphism signature bounds.

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Hurwitz 1892](https://doi.org/10.1007/bf01443420), *Ueber algebraische Gebilde mit eindeutigen Transformationen in sich*; [Siegel 1945](https://doi.org/10.2307/1969206), *Some remarks on discontinuous groups*


### Surface-Kernel Homomorphisms, Simultaneous Conjugacy Classes, and Nilpotent Obstructions

`PaperLib.GroupTheory.Presentation.FuchsianSurfaceKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/FuchsianSurfaceKernel.lean) · 80 public theorems · 14 definitions · 941 lines

This module extends `PaperLib.GroupTheory.Presentation.FuchsianGroup` with the list-flattening and boundary API for `PaperLib.FuchsianGeneratingVector`, simultaneous conjugation orbits and branch conjugacy classes, surface-kernel homomorphisms out of `PaperLib.FuchsianSignature.CocompactGroup` with their universal bijection onto Fuchsian generating vectors, the abelianization of `(1; [])`, finite-quotient abelianization divisibility, Breuer's nilpotent obstructions, and explicit witnesses on `ℤˣ` and `Equiv.Perm (Fin 5)`.

**Main definitions**

- `PaperLib.FuchsianGeneratingVector.toList`: flattened generator list of a Fuchsian generator vector.
- `PaperLib.FuchsianGeneratingVector.conjBy`, `PaperLib.FuchsianGeneratingVector.SimultaneouslyConjugate`, `PaperLib.FuchsianGeneratingVector.simultaneouslyConjugateSetoid`, `PaperLib.FuchsianGeneratingVector.generatingVectorSetoid`, `PaperLib.FuchsianGeneratingVector.SimultaneousConjClass`, `PaperLib.FuchsianGeneratingVector.simultaneousConjClassEquivOfMulEquiv`, `PaperLib.FuchsianGeneratingVector.branchConjClasses`, `PaperLib.FuchsianGeneratingVector.SimultaneousConjClass.branchConjClasses`, `PaperLib.FuchsianGeneratingVector.RealizesBranchClasses`: simultaneous conjugation action, generating-vector conjugacy classes, isomorphism transport, and branch conjugacy classes.
- `PaperLib.FuchsianSignature.CocompactGroup.IsSurfaceKernelHom`, `PaperLib.FuchsianSignature.CocompactGroup.surfaceKernelQuotientEquiv`, `PaperLib.FuchsianSignature.CocompactGroup.surfaceKernelHomEquivGeneratingVector`: surface-kernel homomorphisms, quotient isomorphism, and universal generating-vector dictionary.

**Main results**

- `PaperLib.FuchsianGeneratingVector.length_toList`, `PaperLib.FuchsianGeneratingVector.mem_toList_iff`, `PaperLib.FuchsianGeneratingVector.finite_generatorSet`, `PaperLib.FuchsianGeneratingVector.hyperbolicProd_eq_one_of_orbitGenus_eq_zero`, `PaperLib.FuchsianGeneratingVector.branchProd_eq_one_of_branchPeriods_eq_nil`, `PaperLib.FuchsianGeneratingVector.orderOf_c_dvd_of_satisfiesRel`, `PaperLib.FuchsianGeneratingVector.SatisfiesRel.of_preservesBranchOrders`, `PaperLib.FuchsianGeneratingVector.GeneratesGroup.map_of_surjective`: flattened generator list identities, empty-summand boundary identities, and order/generation helpers.
- `PaperLib.FuchsianSignature.CocompactGroup.preservesBranchOrders_of_torsionFree_ker`, `PaperLib.FuchsianSignature.CocompactGroup.index_ker_eq_card`: torsion-free kernel criterion and subgroup index identity.
- `PaperLib.FuchsianSignature.isMulCommutative_cocompactGroup_unramified_one`, `PaperLib.FuchsianSignature.commutator_cocompactGroup_unramified_one_eq_bot`, `PaperLib.FuchsianSignature.CocompactGroup.not_exists_isSurfaceKernelHom_of_no_ab_surj`, `PaperLib.FuchsianGeneratingVector.not_exists_isGeneratingVector_of_no_ab_surj`, `PaperLib.FuchsianGeneratingVector.finite_abelianization_of_generates`, `PaperLib.FuchsianGeneratingVector.natCard_abelianization_dvd_of_finite`, `PaperLib.Group.subsingleton_of_isNilpotent_of_isPerfect`, `PaperLib.FuchsianGeneratingVector.not_isNilpotent_of_orbitGenus_eq_zero_of_coprime`, `PaperLib.FuchsianGeneratingVector.not_isNilpotent_permFiveTwoThreeFiveSubgroup`: abelianization criteria, finiteness and order divisibility, nilpotent obstructions, and explicit witnesses.

**Sources**: [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Harvey 1966](https://doi.org/10.1093/qmath/17.1.86), *Cyclic groups of automorphisms of a compact Riemann surface*; [Macbeath 1967](https://doi.org/10.4153/cjm-1967-108-5), *The Classification of Non-Euclidean Plane Crystallographic Groups*


### Arithmetic of Benign Sets and Partial-Automorphism Closure for Higman's Embedding Theorem

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.Arithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/Arithmetic.lean) · 59 public theorems · 19 definitions · 1,458 lines

Benign-set arithmetic on `Fin m → ℤ` inside the finitely presented base group `HigmanBase m := Multiplicative ℤ ∗ (Fin m → Multiplicative ℤ)`, together with the benign partial-automorphism closure theorem used to encode recursive enumerability into benign subgroups.

**Main declarations**

- `HigmanEmbedding.HigmanBase`, `instIsFinitelyPresented_higmanBase`, `baseC`, `baseVec`, `conjC`, `conjCHom`, `conjCHom_injective`, `conjSubgroup`, `conjSubgroup_union`, `conjSubgroup_inter`, `conjC_mem_conjSubgroup_iff`, `IsBenignSet`.
- `HigmanEmbedding.translateAut`, `linearAut`, `inclSnoc`, `inclSnoc_injective`, `conjSubgroup_comap_inclSnoc`, `IsBenignSet.{empty,singleton,of_finite,union,inter, image_addEquiv,preimage_addEquiv,translate,add_zsmul,snoc_zero,of_snoc_zero,cylinder, exists_last,univ}`.
- `HigmanEmbedding.isBenignSet_mul`, `isBenignSet_sq`, `isBenignSet_nonneg_one`, `IsBenignSet.{coord_nonneg,coord_pos,coord_eq}`.
- `HigmanEmbedding.partialAutClosure`, `isBenign_partialAutClosure`.
- `HigmanEmbedding.conjSubgroup_nonneg_one_ne_bot`, `conjSubgroup_nonneg_one_ne_top`, `exists_nontrivial_isBenignSet`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*


### Benign Subgroups, Amalgamated Free Products, and Higman's Rope Trick

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.Benign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/Benign.lean) · 48 public theorems · 12 definitions · 1,319 lines

Group-theoretic machinery for Higman's Embedding Theorem: binary amalgamated free products `Group.AmalgProd`, finite-presentation closure (`coprod`, `hnnExtension`, `amalgProd`), alternating normal forms and subgroup-intersection formulas, benign subgroups (`Subgroup.IsBenign`) with their closure operations, Higman's Rope Trick (`Subgroup.IsBenign.exists_fp_embedding_quotient`), and `[Nontrivial]` positive/negative witnesses.

**Main declarations**

- `Group.AmalgProd`, `inl`, `inr`, `lift`, `hom_ext`, `isPushoutSquare`, `inl_injective`, `inr_injective`, `inf_range_eq`.
- `Group.IsFinitelyPresented.coprod`, `hnnExtension`, `amalgProd`.
- `Group.AmalgProd.IsAlternatingReduced`, `eval`, `eval_not_mem_base_range`, `exists_base_mul_alternatingReduced`.
- `HNNExtension.of_range_inf_conj_of_range`, `inf_of_range_sup_conj_of_range`, `Group.AmalgProd.inf_inl_range_sup_of_le`, `inf_range_sup_of_le`, `inf_range_conj_mul_hnn`, `inf_range_sup_conj_hnn`, `inf_range_sup_zpowers_conj_hnn`.
- `Subgroup.IsBenign`, `isBenign_def`, `isBenign_iff`, `isBenign_iff_type0`, `IsBenign.of_fg`, `bot`, `top`, `inf`, `sup`, `iSup_mulAut_zpow`, `comap_of_injective`, `map_of_injective`, `of_mulEquiv`, `isBenign_map_mulEquiv_iff`, `IsBenign.exists_fp_embedding_quotient`.
- `Subgroup.isBenign_multiplicative_int`, `exists_nontrivial_isBenign`, `exists_not_isBenign_freeGroup_fin_two`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*


### Higman's Embedding Theorem (1961)

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.Main` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/Main.lean) · 27 public theorems · 17 definitions · 1,298 lines

Complete proof under standard Lean axioms of Higman's Embedding Theorem: a finitely generated group embeds into a finitely presented group if and only if it is recursively presented.

**Main declarations**

- `HigmanEmbedding.configVec`, `configVec_def`, `configVec_injective`, `haltSet`, `haltSet_def`, `isBenignSet_haltsAtZero`, `isBenignSet_of_rePred`: benignness of register-machine halting sets and recursively enumerable subsets of `ℕ`.
- `HigmanEmbedding.wordBase`, `letterDigit`, `wordCode`, `wordCode_injective`, `primrec_wordCode`, `wordScaleHNN`: base-`(2n + 1)` word coding and scaling HNN extension.
- `Subgroup.IsBenign.prod`, `HigmanEmbedding.isBenign_of_rePred`, `HigmanEmbedding.isBenign_normalClosure_of_rePred`: every r.e. subgroup (and normal closure of an r.e. relator set) of `FreeGroup (Fin n)` is benign.
- `HigmanEmbedding.exists_fp_embedding_of_rePred_relators`, `HigmanEmbedding.exists_fp_embedding_iff_recursivelyPresented`: Higman's Embedding Theorem (1961).
- `HigmanEmbedding.lamplighterRelator`, `lamplighterRelators`, `not_isFinitelyPresented_lamplighter`, `exists_nontrivial_not_fp_embeds_fp`: concrete witness in standard Lean axioms of a nontrivial, non-finitely-presented recursively presented group embedding into a finitely presented group.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive unsolvability of Post's problem of 'Tag' and other topics in theory of Turing machines*


### Deterministic Register Machines and Recursively Enumerable Halting Sets

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.RegisterMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/RegisterMachine.lean) · 58 public theorems · 31 definitions · 1,189 lines

Flags: 1 formalization caveat

Deterministic $r$-register Minsky machines with unique halting state `Fin.last m` having no outgoing transitions, modular program combinators, structural compilation of `Nat.Primrec'`, and realization of every `REPred P` on `ℕ` as the zero-register halting set of a register machine.

**Main declarations**

- `RegisterMachine.Instr`, `RegisterMachine.Program`, `RegisterMachine.Config`: instructions (`inc`, `jzdec`), programs, and configurations over `m` non-halting states and `r` registers.
- `RegisterMachine.Program.step`, `step_def`, `step_last`, `step_castSucc_inc`, `step_castSucc_jzdec_zero`, `step_castSucc_jzdec_pos`: single-step deterministic semantics.
- `RegisterMachine.Program.stepOrStay`, `run`, `run_zero`, `run_succ`, `run_add`: multi-step runs.
- `RegisterMachine.Program.HaltsAtZero`, `haltsAtZero_def`, `haltsAtZero_iff`, `haltsAtZero_halt`, `haltsAtZero_iff_of_step`, `haltsAtZero_least`: zero-register halting and least fixed point.
- `RegisterMachine.Program.Terminates`, `mapRegs`, `seq`, `loopWhileNonzero`, `empty`, `incReg`, `clearReg`, `clearAll`, `addMoveReg`, `moveReg`, `copyReg`: program combinators and primitives.
- `RegisterMachine.Program.Computes`, `RegisterMachine.exists_computes_of_primrec'`: compilation of `Nat.Primrec'` preserving inputs and restoring scratch registers to `0`.
- `REPred.exists_registerMachine_haltsAtZero`: every recursively enumerable predicate on `ℕ` is the zero-register halting set of a deterministic register machine.
- `RegisterMachine.evenProg`, `evenProg_haltsAtZero_iff`: 1-register witness accepting `Even`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive unsolvability of Post's problem of 'Tag' and other topics in theory of Turing machines*


### Torsion-Free Higman Embedding Theorem

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.TorsionFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/TorsionFree.lean) · 8 public theorems · 7 definitions · 1,010 lines

Refinement of Higman's Embedding Theorem preserving `IsMulTorsionFree`: every torsion-free finitely generated recursively presented group embeds into a **torsion-free** finitely presented group (`HigmanEmbedding.exists_torsionFree_fp_embedding_of_rePred_relators` and `HigmanEmbedding.exists_torsionFree_fp_embedding_iff`).

**Main declarations**

- `HigmanEmbedding.isBenignSetTorsionFree_haltsAtZero`: the halting set `haltSet M` is torsion-free benign.
- `HigmanEmbedding.isBenignSetTorsionFree_of_rePred`: every c.e. subset of `ℕ` yields a torsion-free benign subset of `Fin 1 → ℤ`.
- `HigmanEmbedding.isBenignTorsionFree_of_rePred`, `HigmanEmbedding.isBenignTorsionFree_normalClosure_of_rePred`: every r.e. subgroup (and normal closure of an r.e. relator set) of `FreeGroup (Fin n)` is torsion-free benign.
- `HigmanEmbedding.exists_torsionFree_fp_embedding_of_rePred_relators`, `HigmanEmbedding.exists_torsionFree_fp_embedding_iff`: the Torsion-Free Higman Embedding Theorem.
- `HigmanEmbedding.exists_nontrivial_torsionFree_re_embeds_torsionFree_fp`, `HigmanEmbedding.exists_re_with_torsion_not_embeds_torsionFree_fp`: concrete positive and torsion-sharpness witnesses.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*


### Arithmetic of Torsion-Free Benign Sets for Higman's Embedding Theorem

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.TorsionFreeArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/TorsionFreeArithmetic.lean) · 23 public theorems · 4 definitions · 470 lines

Refinement of benign-set arithmetic on `Fin m → ℤ` inside `HigmanBase m := Multiplicative ℤ ∗ (Fin m → Multiplicative ℤ)` preserving `IsMulTorsionFree`. Since `HigmanBase m` is torsion-free (`HigmanEmbedding.isMulTorsionFree_higmanBase`), every set-theoretic and arithmetic closure operation used in Higman's construction preserves `HigmanEmbedding.IsBenignSetTorsionFree`, yielding torsion-free benignness of multiplication, squaring, coordinate non-negativity, strict positivity, and affine hyperplanes.

**Main declarations**

- `HigmanEmbedding.isMulTorsionFree_higmanBase`: `HigmanBase m` is torsion-free for every `m : ℕ`.
- `HigmanEmbedding.IsBenignSetTorsionFree`, `HigmanEmbedding.isBenignSetTorsionFree_def`, `HigmanEmbedding.isBenignSetTorsionFree_iff`.
- `HigmanEmbedding.IsBenignSetTorsionFree.{empty,singleton,of_finite,union,inter,image_addEquiv, preimage_addEquiv,translate,add_zsmul,snoc_zero,of_snoc_zero,cylinder,exists_last,univ}`.
- `HigmanEmbedding.isBenignSetTorsionFree_mul`, `HigmanEmbedding.isBenignSetTorsionFree_sq`, `HigmanEmbedding.isBenignSetTorsionFree_nonneg_one`, `HigmanEmbedding.IsBenignSetTorsionFree.{coord_nonneg,coord_pos,coord_eq}`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*


### Torsion-Free Benign Subgroups and Torsion-Free Higman Rope Trick

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.TorsionFreeBenign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/TorsionFreeBenign.lean) · 16 public theorems · 2 definitions · 580 lines

Refinement of `Subgroup.IsBenign` and Higman's Rope Trick from `PaperLib.GroupTheory.Presentation.HigmanEmbedding.Benign` preserving `IsMulTorsionFree`: every closure operation of benign subgroups (`of_fg`, `bot`, `top`, `inf`, `sup`, `iSup_mulAut_zpow`, `comap_of_injective`, `map_of_injective`, `of_mulEquiv`, `prod`) and Higman's Rope Trick preserve torsion-freeness of the ambient finitely presented overgroup.

**Main declarations**

- `Group.AmalgProd.isMulTorsionFree`: `IsMulTorsionFree (Group.AmalgProd f₁ f₂)` when `G₁, G₂` are torsion-free and `f₁, f₂` are injective.
- `Subgroup.IsBenignTorsionFree`, `Subgroup.isBenignTorsionFree_def`, `Subgroup.isBenignTorsionFree_iff`, `Subgroup.isBenignTorsionFree_iff_type0`, `Subgroup.IsBenignTorsionFree.isBenign`.
- `Subgroup.IsBenignTorsionFree.{of_fg,bot,top,inf,sup,iSup_mulAut_zpow,comap_of_injective, map_of_injective,of_mulEquiv,prod}`: closure operations on torsion-free benign subgroups.
- `Subgroup.IsBenignTorsionFree.exists_torsionFree_fp_embedding_quotient`: torsion-free Higman Rope Trick embedding a torsion-free quotient `G ⧸ N` by a torsion-free benign normal subgroup into a torsion-free finitely presented group.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*


### Torsion-Free Partial-Automorphism Closure Theorem

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.TorsionFreeTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/TorsionFreeTower.lean) · 3 public theorems · 0 definitions · 434 lines

Torsion-free refinement of the benign partial-automorphism closure theorem from `PaperLib.GroupTheory.Presentation.HigmanEmbedding.Arithmetic`: given a torsion-free finitely presented group `G`, a finitely generated subgroup `S₀ ≤ G`, and finitely many partial automorphisms `(A i, B i, θ i)` where `A i, B i ≤ G` admit torsion-free finitely presented benignness witnesses and `θ i : MulAut G` satisfies `(A i).map (θ i).toMonoidHom = B i`, the partial-automorphism closure `HigmanEmbedding.partialAutClosure S₀ A B θ` admits a torsion-free finitely presented benignness witness (`HigmanEmbedding.partialAutClosure_torsionFree`).

**Main declarations**

- `HigmanEmbedding.exists_single_partialAut_torsionFree_ext`: single-step torsion-free finitely presented HNN/amalgam extension realizing a partial automorphism `θ : A ≃ B` while isolating an invariant subgroup `S`.
- `HigmanEmbedding.exists_tower_partialAut_torsionFree_ext`: iterated finite-tower torsion-free finitely presented extension over `(A i, B i, θ i)_{i < k}`.
- `HigmanEmbedding.partialAutClosure_torsionFree`: torsion-free benignness of `HigmanEmbedding.partialAutClosure S₀ A B θ`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*


### Torsion-Free Finitely Presented Group with Unsolvable Word Problem

`PaperLib.GroupTheory.Presentation.HigmanEmbedding.WordProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/HigmanEmbedding/WordProblem.lean) · 11 public theorems · 8 definitions · 415 lines

Constructs a **torsion-free** finitely presented group with an unsolvable word problem (`HigmanEmbedding.exists_torsionFree_fp_unsolvable_wordProblem`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), combining:

1. `Nat.Partrec.diagonalHaltingSet` (`K`), which is computably enumerable (`REPred (· ∈ K)`) and $\Sigma^0_1$ one-one complete (hence undecidable);
2. the torsion-free recursively presented HNN extension `H_K = HNNExtension (FreeGroup (Fin 2)) A_K A_K (MulEquiv.refl A_K)` where `A_K = Subgroup.closure {b^e * a * b^(-e) | e ∈ K}` (with `a = FreeGroup.of 0`, `b = FreeGroup.of 1`), in which `[t, b^e * a * b^(-e)] = 1` iff `e ∈ K`;
3. the Torsion-Free Higman Embedding Theorem (`HigmanEmbedding.exists_torsionFree_fp_embedding_of_rePred_relators`), embedding `H_K` into a **torsion-free finitely presented** group `G_K` whose word problem remains undecidable because `e ↦ ι(mk R_K ([t₃, b₃^e * a₃ * b₃⁻ᵉ])) = 1` reduces `K` to the word problem of `G_K`.

**Main definitions**

- `HigmanEmbedding.haltingConj`: free-group conjugates `b^e * a * b^(-e)` in `FreeGroup (Fin 2)`.
- `HigmanEmbedding.haltingSubgroup`, `HigmanEmbedding.haltingHNN`: the conjugate subgroup `⟨haltingConj e | e ∈ K⟩` and the associated HNN extension fixing it pointwise via `t`.
- `HigmanEmbedding.haltingRelator`, `HigmanEmbedding.haltingRelators`: the 3-generator commutator relators `[t, b^e * a * b^(-e)]` encoding the diagonal halting set `K`.
- `HigmanEmbedding.toHaltingHNN`, `HigmanEmbedding.haltingPresentedEquivHNN`: canonical surjection and isomorphism `PresentedGroup haltingRelators ≃* haltingHNN`.

**Main results**

- `HigmanEmbedding.haltingConj_freeLift_injective`, `HigmanEmbedding.haltingConj_mem_closure_iff`: freeness and membership characterization for `{haltingConj e}`.
- `HigmanEmbedding.isMulTorsionFree_haltingHNN`, `HigmanEmbedding.rePred_haltingRelators`, `HigmanEmbedding.isMulTorsionFree_presentedGroup_haltingRelators`, `HigmanEmbedding.haltingRelator_eq_one_iff`: torsion-freeness, recursive enumerability, and word-problem encoding of `K` in `PresentedGroup haltingRelators`.
- `HigmanEmbedding.exists_torsionFree_fp_unsolvable_wordProblem`: existence of a finite presentation `R ⊆ FreeGroup (Fin m)` (`R.Finite`) such that `IsMulTorsionFree (PresentedGroup R)` and `¬ PresentedGroup.HasSolvableWordProblem R`.
- `HigmanEmbedding.exists_torsionFree_fp_group_unsolvable_wordProblem`: abstract group version.
- `HigmanEmbedding.exists_fp_solvable_wordProblem_witness`: sharpness witness showing a nontrivial torsion-free finitely presented group (`FreeGroup (Fin 2)`) with solvable word problem.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Boone 1959](https://doi.org/10.2307/1970103), *The Word Problem*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*; [Britton 1963](https://doi.org/10.2307/1970200), *The Word Problem*


### Presentation Length of Finitely Presented Groups

`PaperLib.GroupTheory.Presentation.Length` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/Length.lean) · 35 public theorems · 6 definitions · 888 lines

Flags: 2 formalization caveats

This module defines the reduced word length and relator excess on free groups, the presentation length of a finite relator list, and the intrinsic presentation length $\ell(G) \in \mathbb{N}_\infty$ of an arbitrary group $G$ (following Cooper, Agol--Groves--Manning, and Liu): $$ \ell(G) = \inf \Bigl\{ \sum_{r \in R} \max(|r|_{\mathrm{red}} - 2,\, 0) \;\Big|\; n \in \mathbb{N},\; R \in \mathrm{List}(F(\mathrm{Fin}\, n)),\; \langle \mathrm{Fin}\, n \mid R \rangle \simeq G \Bigr\}, $$ where non-finitely-presented groups cleanly receive $\ell(G) = \top$.

**Main declarations**

- `FreeGroup.wordLength`, `FreeGroup.wordLength_def`, `FreeGroup.wordLength_one`, `FreeGroup.wordLength_of`, `FreeGroup.wordLength_inv`, `FreeGroup.wordLength_mul_le`, `FreeGroup.wordLength_eq_zero_iff`, `FreeGroup.wordLength_of_pow`, `FreeGroup.wordLength_of_zpow`, `FreeGroup.wordLength_le_two_cases`: reduced word length on `FreeGroup α` and explicit classification of reduced words of length at most $2$.
- `FreeGroup.relatorExcess`, `FreeGroup.relatorExcess_def`, `FreeGroup.relatorExcess_eq_zero_iff`, `FreeGroup.relatorExcess_of_three_le`, `FreeGroup.relatorExcess_inv`: relator excess $\max(|w|_{\mathrm{red}} - 2, 0)$.
- `Group.presentationLengthOfList`, `Group.presentationLengthOfList_def`, `Group.presentationLengthOfList_nil`, `Group.presentationLengthOfList_cons`, `Group.presentationLengthOfList_append`: total relator excess of a finite relator list.
- `Group.presentationLength`, `Group.presentationLength_def`, `Group.presentationLength_le_of_mulEquiv`, `Group.presentationLength_congr`, `Group.exists_presentation_of_presentationLength_ne_top`, `Group.presentationLength_ne_top_iff_isFinitelyPresented`, `Group.presentationLength_eq_top_iff_not_isFinitelyPresented`: intrinsic presentation length $\ell(G) \in \mathbb{N}_\infty$, isomorphism invariance, attainment, and finiteness equivalence.
- `PresentedGroup.eq_zero_of_nsmul_eq_zero_of_wordLength_le_two`: absence of nontrivial odd torsion in the abelianization of any presentation whose relators have reduced length $\le 2$.
- `Group.presentationLength_subsingleton`, `Group.presentationLength_int`, `Group.presentationLength_freeGroup_fin`, `Group.presentationLength_zmod_two`, `Group.presentationLength_zmod_le`, `Group.presentationLength_zmod_of_odd_gt_one`, `Group.presentationLength_zmod_three`: exact presentation lengths and upper/lower bounds.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Baumslag 1993](https://doi.org/10.1007/978-3-0348-8587-4), *Topics in Combinatorial Group Theory*; [Agol & Liu 2012](https://doi.org/10.1090/s0894-0347-2011-00711-x), *Presentation length and Simon's conjecture*


### Power-Conjugate Subnormal Divisibility, Consistency, and Finite Solvable Groups

`PaperLib.GroupTheory.Presentation.PowerConjugate.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/PowerConjugate/Basic.lean) · 15 public theorems · 1 definitions · 688 lines

This module develops the structural theory of triangular power-conjugate presentations on top of `TauCeti.GroupTheory.Presentation.PowerConjugate.NormalForm`:

1. **Subnormal suffix filtration and exact order divisibility**: for any ordered generator family `x : Fin n → G` satisfying positive triangular power-conjugate relations with bounds `m : Fin n → ℕ`, the suffix subgroups `TauCeti.generatorSuffix x k` form a finite subnormal series with cyclic successive quotients whose relative indices divide `m i`. Consequently `Nat.card (Subgroup.closure (Set.range x))` equals the product of the relative indices, divides `∏ i, m i`, is a `p`-group when every `m i` is a power of `p`, and is solvable.
2. **Consistency characterizations**: injectivity (equivalently bijectivity) of `TauCeti.powerConjugateNormalForm x m` holds if and only if every relative index equals `m i`, if and only if no proper positive power `x i ^ k` (`0 < k < m i`) lies in `TauCeti.generatorSuffix x ((i : ℕ) + 1)`.
3. **Finite solvable group characterization**: a group `G` is finite and solvable if and only if it admits a generating power-conjugate family, and if and only if it admits a *consistent* generating power-conjugate family whose bounds `m i` are all prime numbers.

**Main results**

- `PaperLib.GroupTheory.Presentation.generatorSuffix_eq_sup_zpowers`, `PaperLib.GroupTheory.Presentation.finite_generatorSuffix_of_power_conjugate`, `PaperLib.GroupTheory.Presentation.normal_subgroupOf_generatorSuffix_succ`, `PaperLib.GroupTheory.Presentation.isCyclic_quotient_generatorSuffix`, `PaperLib.GroupTheory.Presentation.relIndex_generatorSuffix_dvd`, `PaperLib.GroupTheory.Presentation.natCard_closure_eq_prod_relIndex_generatorSuffix`, `PaperLib.GroupTheory.Presentation.card_closure_dvd_of_power_conjugate`, `PaperLib.GroupTheory.Presentation.isPGroup_closure_of_power_conjugate`, `PaperLib.GroupTheory.Presentation.isSolvable_closure_of_power_conjugate`: subnormal filtration, relative-index divisibility, `p`-group criterion, and solvability.
- `PaperLib.GroupTheory.Presentation.powerConjugateNormalForm_injective_iff_forall_relIndex_eq`, `PaperLib.GroupTheory.Presentation.powerConjugateNormalForm_bijective_iff_forall_relIndex_eq`, `PaperLib.GroupTheory.Presentation.powerConjugateNormalForm_injective_iff_forall_pow_notMem`, `PaperLib.GroupTheory.Presentation.powerConjugateNormalForm_bijective_iff_forall_pow_notMem`: consistency criteria for normal-form evaluation.
- In `PaperLib.GroupTheory.Presentation`, `finite_and_isSolvable_iff_exists_power_conjugate` and `finite_and_isSolvable_iff_exists_prime_consistent_power_conjugate`: characterizations of finite solvable groups.

**Sources**: [Sims 1994](https://doi.org/10.1017/cbo9780511574702), *Computation with Finitely Presented Groups*; [Holt, Eick & O'Brien 2005](https://doi.org/10.1201/9781420035216), *Handbook of Computational Group Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Off-Diagonal Coxeter Relators and Index-Two Schreier Presentations

`PaperLib.GroupTheory.Presentation.PowerConjugate.CoxeterSchreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/PowerConjugate/CoxeterSchreier.lean) · 45 public theorems · 11 definitions · 874 lines

This module constructs index-two Reidemeister--Schreier presentations for the parity kernels and commutator subgroups of Coxeter presentations augmented by arbitrary even-length structured relators, building on `TauCeti.GroupTheory.Presentation.Coxeter` and `TauCeti.GroupTheory.Presentation.Schreier.IndexTwo`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Presentation.coxeterOffDiagRelatorsOfList`, `PaperLib.GroupTheory.Presentation.coxeterOffDiagRelators`, `PaperLib.GroupTheory.Presentation.coxeterSchreierSourceWords`: off-diagonal Coxeter relator lists and compiled signed Schreier source words.
- `PaperLib.GroupTheory.Presentation.mulEquivKerParityHomCoxeterAppend`, `PaperLib.GroupTheory.Presentation.presentationKerParityHomCoxeterAppend`: index-two Reidemeister--Schreier isomorphism and bundled `Group.Presentation` for the parity kernel.
- `PaperLib.GroupTheory.Presentation.abelianizationCoxeterAppendEquivZModTwo`, `PaperLib.GroupTheory.Presentation.mulEquivCommutatorCoxeterAppend`, `PaperLib.GroupTheory.Presentation.mulEquivCommutatorCoxeter`: abelianization isomorphism to `Multiplicative (ZMod 2)` and commutator presentations under odd-edge connectivity.
- `PaperLib.GroupTheory.Presentation.finTwoNeZeroEquivFinOne`, `PaperLib.GroupTheory.Presentation.coxeterATwoSchreierEquivAlternatingThree`: `A₂` Coxeter index-two Schreier isomorphism onto `alternatingGroup (Fin 3)`.

**Main results**

- `PaperLib.GroupTheory.Presentation.length_coxeterOffDiagRelatorsOfList`, `PaperLib.GroupTheory.Presentation.mem_coxeterOffDiagRelatorsOfList_iff`, `PaperLib.GroupTheory.Presentation.length_coxeterOffDiagRelators`, `PaperLib.GroupTheory.Presentation.mem_coxeterOffDiagRelators_iff`, `PaperLib.GroupTheory.Presentation.coxeterRelator_mem_coxeterOffDiagRelators`, `PaperLib.GroupTheory.Presentation.mem_coxeterSchreierSourceWords_iff`, `PaperLib.GroupTheory.Presentation.toWord_mem_coxeterSchreierSourceWords`: length and membership API for off-diagonal Coxeter relators and source words.
- `PaperLib.GroupTheory.Presentation.isSchreierIndexTwoSource_coxeterRelators_append`, `PaperLib.GroupTheory.Presentation.isSchreierIndexTwoSource_coxeterRelators`, `PaperLib.GroupTheory.Presentation.parityHom_surjective_coxeterRelators_append`, `PaperLib.GroupTheory.Presentation.index_ker_parityHom_coxeterRelators_append`: index-two Schreier source verification, parity surjectivity, and kernel index `2`.
- `PaperLib.GroupTheory.Presentation.abelianization_of_eq_of_odd_coxeter`, `PaperLib.GroupTheory.Presentation.abelianization_of_eq_of_reflTransGen_odd_coxeter`, `PaperLib.GroupTheory.Presentation.abelianization_of_eq_of_odd_coxeter_pure`, `PaperLib.GroupTheory.Presentation.abelianization_of_eq_of_reflTransGen_odd_coxeter_pure`, `PaperLib.GroupTheory.Presentation.commutator_eq_ker_parityHom_coxeterRelators_append`: generator identification in the abelianization and equality of commutator and parity kernel.
- `PaperLib.GroupTheory.Presentation.coe_coxeterATwoSchreierEquivAlternatingThree_of`, `PaperLib.GroupTheory.Presentation.nontrivial_coxeterATwoSchreier`: generator evaluation and nontriviality of the `A₂` Coxeter--Schreier presentation of `A₃`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Lyndon & Schupp 1977, *Combinatorial Group Theory*


### Punctured Surface Group Presentations and Free-Rank Elimination

`PaperLib.GroupTheory.Presentation.PuncturedSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/PuncturedSurface.lean) · 139 public theorems · 37 definitions · 1,366 lines

This module develops the discrete one-relator presentation `PaperLib.PresentedGroup.PuncturedSurfaceGroup` for an orientable surface of genus $g$ with $n$ boundary punctures and $m$ interior punctures modulo $\prod_{i=1}^g [a_i, b_i] \prod_{j=1}^n \sigma_j \prod_{t=1}^m \tau_t = 1$ with $[a_i, b_i] = a_i b_i a_i^{-1} b_i^{-1}$. Every `PaperLib.PresentedGroup.PuncturedSurfaceGroup g n m` is finitely presented (`Group.IsFinitelyPresented`), canonically isomorphic via `PaperLib.PresentedGroup.PuncturedSurfaceGroup.equivOrientable` to `TauCeti.SurfaceGroup.Orientable g (n + m)`, and satisfies the universal bijection `PaperLib.PresentedGroup.PuncturedSurfaceGroup.homEquiv` with solutions of `PaperLib.PresentedGroup.SatisfiesSurfaceRelation`, witnessed non-abelianly in `Equiv.Perm (Fin 3)`. When $n = n_0 + 1$, eliminating the last boundary generator yields `PaperLib.PresentedGroup.surfaceRelationSolutionsEquiv` and the canonical group isomorphism `PaperLib.PresentedGroup.PuncturedSurfaceGroup.freeGroupEquiv` with the free group of rank $2g + n_0 + m$, compatibly with universal bijections and characterizing nontriviality by positive free rank.

**Main declarations**

- `PaperLib.PresentedGroup.puncturedSurfaceGenCount`, `PaperLib.PresentedGroup.puncturedSurfaceFreeRank`, `PaperLib.PresentedGroup.orderedTupleProd`, `PaperLib.PresentedGroup.surfaceCommutatorProd`, `PaperLib.PresentedGroup.surfaceRelationLHS`, `PaperLib.PresentedGroup.SatisfiesSurfaceRelation`: generator counts, free rank, ordered tuple and commutator products, and the surface relation predicate.
- `PaperLib.PresentedGroup.PuncturedSurfaceGroup`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.equivOrientable`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.instIsFinitelyPresented`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.lift`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.homEquiv`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.instNontrivialOne`: one-relator presented surface group, `TauCeti.SurfaceGroup.Orientable` isomorphism, finite presentation, universal lift, and $(1, 1, 1)$ nontriviality.
- `PaperLib.PresentedGroup.lastBoundaryGenerator`, `PaperLib.PresentedGroup.surfaceRelationSolutionsEquiv`, `PaperLib.PresentedGroup.surfaceRelationDiscEquiv`, `PaperLib.PresentedGroup.surfaceRelationAnnulusEquiv`, `PaperLib.PresentedGroup.freeBasisIndexEquiv`, `PaperLib.PresentedGroup.freeGroupBasisIndexEquiv`, `PaperLib.PresentedGroup.surfacePresentationHomEquiv`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.freeGroupEquiv`, `PaperLib.PresentedGroup.PuncturedSurfaceGroup.nontrivial_of_freeRank_pos`: boundary-generator elimination, solution bijections (general, disc, and annulus), free-basis reindexing, free-group isomorphism, and free-rank nontriviality.

**Sources**: [Zieschang, Vogt & Coldewey 1980](https://doi.org/10.1007/bfb0089692), *Surfaces and Planar Discontinuous Groups*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Stillwell 1993](https://doi.org/10.1007/978-1-4612-4372-4), *Classical Topology and Combinatorial Group Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*


### Relative Finite Presentations of Groups and Fibered Products

`PaperLib.GroupTheory.Presentation.Relative.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/Relative/Basic.lean) · 26 public theorems · 8 definitions · 653 lines

This module develops the foundational definitions, characterizations, and carrier constructions for relative finite presentations and finite-kernel fibered products of groups:

1. **Unpointed relative finite presentability (`PresentedGroup.IsFinitelyPresentedOverPresentation`)**: a presentation `(X, R)` is finitely presented over `(Y, S)` if `PresentedGroup R` is isomorphic to `PresentedGroup ((FreeGroup.map Sum.inl '' S) ∪ B)` for some `m : ℕ` and finite `B : Set (FreeGroup (Y ⊕ Fin m))`. We establish reflexivity and transport across isomorphisms on the left.
2. **Pointed relative finite presentability (`MonoidHom.IsFinitelyPresentedOver` and `Subgroup.IsFinitelyPresentedOver`)**: a homomorphism `ι : H →* G` is finitely presented over `H` if there exist `m : ℕ` and `f : Fin m → G` such that `Monoid.Coprod.lift ι (FreeGroup.lift f) : Monoid.Coprod H (FreeGroup (Fin m)) →* G` is surjective with finitely normally generated kernel. We prove transport across domain and codomain isomorphisms, range characterization for injective homomorphisms, equivalence with pointed presentation extensions over any (equivalently some) presentation of `H`, and the forgetful implication to unpointed relative finite presentability.
3. **Fibered products (`Subgroup.fiberedProduct`, `Subgroup.fiberedProduct.diagHom`, `Subgroup.fiberedProduct.coordSubgroup`)**: for a normal subgroup `L : Subgroup H` and `t : ℕ`, the $t$-fold fibered product of `H` over `H ⧸ L`, its diagonal homomorphism `diagHom L t`, and its normal coordinate subgroups `coordSubgroup L t i`.

**Main definitions**

- `PresentedGroup.IsFinitelyPresentedOverPresentation`: unpointed relative finite presentability of a group presentation `(X, R)` over `(Y, S)`.
- `MonoidHom.IsFinitelyPresentedOver`, `Subgroup.IsFinitelyPresentedOver`: pointed relative finite presentability of a group homomorphism `ι : H →* G` and of a subgroup `H : Subgroup G`.
- `Subgroup.fiberedProduct`: the $t$-fold fibered product of `H` over `H ⧸ L` as a subgroup of `Fin t → H`.
- `Subgroup.fiberedProduct.diagHom`: the diagonal homomorphism `H →* Subgroup.fiberedProduct L t`.
- `Subgroup.fiberedProduct.coordSubgroup`: the $i$-th normal coordinate subgroup of `Subgroup.fiberedProduct L t`.

**Main results**

- `PresentedGroup.IsFinitelyPresentedOverPresentation.refl`, `PresentedGroup.IsFinitelyPresentedOverPresentation.of_mulEquiv_left`: reflexivity and left isomorphism invariance for unpointed relative finite presentations.
- `MonoidHom.isFinitelyPresentedOver_of_surjective_of_isFinitelyNormallyGenerated_ker`, `MonoidHom.isFinitelyPresentedOver_id`, `Subgroup.isFinitelyPresentedOver_top`, `MonoidHom.isFinitelyPresentedOver_of_mulEquiv`, `MonoidHom.IsFinitelyPresentedOver.comp_mulEquiv_right`, `MonoidHom.IsFinitelyPresentedOver.comp_mulEquiv_left`, `MonoidHom.isFinitelyPresentedOver_iff_range`, `Subgroup.IsFinitelyPresentedOver.map_equiv`: functoriality, kernel criteria, and range characterizations for pointed relative finite presentability.
- `MonoidHom.isFinitelyPresentedOver_iff_of_presentation`, `MonoidHom.isFinitelyPresentedOver_iff_forall_presentation`, `MonoidHom.isFinitelyPresentedOver_iff_exists_presentation`, `MonoidHom.IsFinitelyPresentedOver.to_isFinitelyPresentedOverPresentation`: equivalence between the coproduct and presentation-extension definitions of pointed relative finite presentability and the forgetful implication to unpointed relative presentability.
- `Subgroup.mem_fiberedProduct_iff_quotient`, `Subgroup.fiberedProduct.diagHom_injective`, `Subgroup.fiberedProduct.coordSubgroup_normal`: quotient characterization, diagonal injectivity for `0 < t`, and normality of coordinate subgroups.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Osin 2006](https://doi.org/10.1090/memo/0843), *Relatively hyperbolic groups: intrinsic geometry, algebraic properties, and algorithmic problems*


### Exponent Sums and Abelianizations of Free and Presented Groups

`PaperLib.GroupTheory.Presentation.Tietze.Abelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/Tietze/Abelianization.lean) · 15 public theorems · 4 definitions · 336 lines

For a free group $F(\alpha)$ on a generator type $\alpha$, the exponent-sum homomorphism $F(\alpha) \to \mathrm{Multiplicative}(\alpha \to_0 \mathbb{Z})$ sends each generator $a \in \alpha$ to the basis vector $\mathrm{single}(a, 1)$ and induces an additive isomorphism $\mathrm{Additive}(F(\alpha)^{\mathrm{ab}}) \simeq_+ (\alpha \to_0 \mathbb{Z})$.

**Main declarations**

- `FreeGroup.exponentSum`, `FreeGroup.exponentSum_def`, `FreeGroup.exponentSum_of`, `FreeGroup.toAdd_exponentSum_of`, `FreeGroup.exponentSum_commutator_eq_one`, `FreeGroup.ofMul_exponentSum_commutator_eq_zero`: exponent-sum homomorphism on `FreeGroup α`.
- `FreeGroup.abelianizationFinsuppAddEquiv`, `FreeGroup.abelianizationFinsuppAddEquiv_ofMul_of`, `FreeGroup.abelianizationFinsuppAddEquiv_ofMul_of_of`, `FreeGroup.abelianizationFinsuppAddEquiv_symm_single`: additive `Finsupp` abelianization isomorphism for `FreeGroup α`.
- `PresentedGroup.abelianizationMulEquiv`, `PresentedGroup.abelianizationMulEquiv_of_mk`, `PresentedGroup.abelianizationMulEquiv_of_of`, `PresentedGroup.abelianizationMulEquiv_symm_mk_of`: multiplicative abelianization isomorphism for `PresentedGroup R`.
- `PresentedGroup.abelianizationFinsuppAddEquiv`, `PresentedGroup.abelianizationFinsuppAddEquiv_ofMul_of_mk`, `PresentedGroup.abelianizationFinsuppAddEquiv_ofMul_of_of`, `PresentedGroup.abelianizationFinsuppAddEquiv_symm_mk_toAdd_exponentSum`, `PresentedGroup.abelianizationFinsuppAddEquiv_symm_mk_single`: additive `Finsupp` abelianization presentation for `PresentedGroup R`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### Presentation Deficiency, Rational Abelianization Rank, and Baumslag's Theorem

`PaperLib.GroupTheory.Presentation.Tietze.Deficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/Tietze/Deficiency.lean) · 20 public theorems · 4 definitions · 637 lines

The **deficiency** of a finite presentation $\mathcal{P} = \langle \alpha \mid R \rangle$ is the integer $|\alpha| - |R|$. This module defines presentation deficiency uniformly across `PresentedGroup`, `Group.Presentation`, and `TauCeti.GroupPresentation` (characterizing exact equality with transcribed list deficiency via `Nodup` of compiled relators), proves finite-dimensionality and the upper and lower rational Betti-number bounds $$ \mathrm{def}(\mathcal{P}) \le \dim_{\mathbb{Q}}\bigl(\mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{Additive}(G^{\mathrm{ab}})\bigr) \le |\alpha|, $$ and deduces **Baumslag's Positive Deficiency Theorem**: any finite presentation of strictly positive deficiency presents an infinite group with infinite abelianization. Concrete `[Nontrivial]` positive-, zero-, and negative-deficiency witnesses (Baumslag--Solitar $\mathrm{BS}(1, 2)$, $\mathbb{Z}^2$, and the Klein four-group) conclude the module.

**Main declarations**

- `PresentedGroup.deficiency`, `PresentedGroup.deficiency_def`, `PresentedGroup.deficiency_empty`, `PresentedGroup.deficiency_singleton`, `Group.Presentation.deficiency`, `Group.Presentation.deficiency_def`, `TauCeti.GroupPresentation.deficiency`, `TauCeti.GroupPresentation.deficiency_def`, `TauCeti.GroupPresentation.deficiency_le_presentedGroup_deficiency`, `TauCeti.GroupPresentation.deficiency_eq_presentedGroup_deficiency_iff`: presentation deficiency and exact `Nodup` equality characterization.
- `PresentedGroup.instModuleFiniteRatAbelianization`, `PresentedGroup.finrank_rat_abelianization_le`, `PresentedGroup.deficiency_le_finrank_rat_abelianization`, `PresentedGroup.infinite_abelianization_of_pos_deficiency`, `PresentedGroup.infinite_of_pos_deficiency`, `Group.Presentation.finite_rat_abelianization`, `Group.Presentation.finrank_rat_abelianization_le`, `Group.Presentation.deficiency_le_finrank_rat_abelianization`, `Group.Presentation.infinite_abelianization_of_pos_deficiency`, `Group.Presentation.infinite_of_pos_deficiency`: finite-dimensionality, upper/lower rational rank bounds, and Baumslag's theorem.
- `PresentedGroup.bsOneTwoRelators_pos_deficiency_witness`, `PresentedGroup.freeAbelianRankTwo_zero_deficiency_witness`, `PresentedGroup.kleinFour_neg_deficiency_witness`, `PresentedGroup.not_isFiniteTietzeEquiv_bsOneTwo_kleinFour`: concrete `[Nontrivial]` deficiency and Tietze-equivalence witnesses.

**Sources**: [Baumslag 1993](https://doi.org/10.1007/978-3-0348-8587-4), *Topics in Combinatorial Group Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Baumslag & Solitar 1962](https://doi.org/10.1090/s0002-9904-1962-10745-9), *Some two-generator one-relator non-Hopfian groups*


### Elementary Tietze Moves and Tietze's Theorem

`PaperLib.GroupTheory.Presentation.Tietze.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/Tietze/Equivalence.lean) · 23 public theorems · 7 definitions · 480 lines

Let $G = \langle \alpha \mid R \rangle$ be a presented group. Two presentations are related by elementary Tietze moves when one passes between them by reindexing generators, adjoining or removing redundant consequence relators ($w \in \langle\!\langle R \rangle\!\rangle$), or adjoining or eliminating auxiliary generators equipped with explicit defining words $b = w_b$ in the retained generators.

**Main declarations**

- `PresentedGroup.normalClosure_union_eq_left_iff`, `PresentedGroup.adjoinConsequences`, `PresentedGroup.adjoinConsequence`, `Group.Presentation.replaceRelators`, `Group.Presentation.adjoinConsequences`: consequence moves ($\mathrm{T}_1 / \mathrm{T}_1^{-1}$).
- `Group.Presentation.adjoinGenerators`, `Group.Presentation.ofGeneratorWords`: auxiliary generator introduction ($\mathrm{T}_2$) and word-dictionary change of generators on `Group.Presentation`.
- `PresentedGroup.IsFiniteTietzeEquiv`, `PresentedGroup.IsFiniteTietzeEquiv.finite_iff`, `PresentedGroup.IsFiniteTietzeEquiv.finite_relators_iff`, `PresentedGroup.IsFiniteTietzeEquiv.nonempty_mulEquiv`, `PresentedGroup.isFiniteTietzeEquiv_of_mulEquiv`, `PresentedGroup.isFiniteTietzeEquiv_iff_nonempty_mulEquiv`: finite Tietze equivalence, invariance of alphabet/relator finiteness, and Tietze's completeness theorem (1908).

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Tietze 1908](https://doi.org/10.1007/bf01736688), *Über die topologischen Invarianten mehrdimensionaler Mannigfaltigkeiten*


### Word Evaluation Maps and Presented Group Fiber Equivalences

`PaperLib.GroupTheory.Presentation.WordEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/WordEvaluation.lean) · 73 public theorems · 8 definitions · 823 lines

This module develops the word evaluation map associated to an indexed family of relator words in a free group, characterizes its fiber over the identity tuple via normal closures and universal lifts, bridges relator-set normal-closure invariance to `TauCeti.GroupTheory.PresentedGroup` (`PresentedGroup.equivOfNormalClosureEq`, `PresentedGroup.toGroup_mk`, `PresentedGroup.lift_of_eq_mk`), upgrades the universal homomorphism bijection to a group isomorphism onto the evaluation kernel for abelian targets, and specializes to the pairwise commutator relator family with both abelian universal isomorphisms and non-abelian witnesses in $\mathrm{Perm}(\mathrm{Fin}\,3)$.

**Main declarations**

- `PaperLib.PresentedGroup.wordEvalMap`: evaluates a family of relator words $r : \beta \to \mathrm{F}(\alpha)$ at a generator tuple $g : \alpha \to G$ via the universal free-group lift.
- `PaperLib.PresentedGroup.forall_mem_lift_eq_one_tfae`, `PaperLib.PresentedGroup.forall_mem_lift_eq_one_iff_of_normalClosure_eq`: equivalence of relator annihilation, kernel inclusion, normal-closure containment, and presented-group homomorphism extension, together with invariance under equality of normal closures.
- `PaperLib.PresentedGroup.wordEvalMap_eq_one_tfae`: five-way equivalence between vanishing of the word evaluation map, indexwise/rangewise relator annihilation, normal-closure containment, and homomorphism extension.
- `PaperLib.PresentedGroup.homEquiv`, `PaperLib.PresentedGroup.homEquiv_comp_equivOfNormalClosureEq`: canonical bijection between $\mathrm{Pres}(R) \to^* G$ and valid generator tuples $g : \alpha \to G$, compatible with `PresentedGroup.equivOfNormalClosureEq`.
- `PaperLib.PresentedGroup.homEquivWordEvalFiber`, `PaperLib.PresentedGroup.homEquivWordEvalPreimage`: canonical bijections between $\mathrm{Pres}(\mathrm{range}(r)) \to^* G$ and the fiber $\{g : \alpha \to G \mid \mathrm{ev}_r(g) = 1\}$ or preimage $\mathrm{ev}_r^{-1}(\{1\})$.
- `PaperLib.PresentedGroup.wordEvalMonoidHom`, `PaperLib.PresentedGroup.homMulEquivKer`: the word evaluation group homomorphism $(\alpha \to A) \to^* (\beta \to A)$ and canonical kernel isomorphism $(\mathrm{Pres}(\mathrm{range}(r)) \to^* A) \simeq^* \ker(\mathrm{ev}_r)$ for a commutative group $A$.
- `PaperLib.PresentedGroup.commutatorFamily`, `PaperLib.PresentedGroup.homCommutatorFamilyMulEquiv`: pairwise commutator relator family on $\alpha \times \alpha$, universal multiplicative isomorphism into commutative targets, and non-abelian witnesses in $\mathrm{Perm}(\mathrm{Fin}\,3)$.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Segal 2009](https://openalex.org/W624974117), *Words: Notes on Verbal Width in Groups*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*


### Word-Problem and Center-Preserving Embeddings into Finitely Presented Groups

`PaperLib.GroupTheory.Presentation.WordProblemEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Presentation/WordProblemEmbedding.lean) · 14 public theorems · 0 definitions · 443 lines

This module formalizes, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the computability-theoretic foundations, converse necessity obstructions, base cases, hypothesis-sharpness counterexample, and Ould Houcine's and Clapham's theorems for center-preserving and word-problem-preserving embeddings of countably presented groups into finitely presented groups:

1. **Foundations and Converse Necessity**:
- Generator-commutator characterization of center membership in a presented group (`PresentedGroup.mem_center_mk_iff_forall_of`).
- Decidability (`ComputablePred`) and computable enumerability (`REPred`) of center membership in any finitely generated presentation with solvable word problem (`PresentedGroup.computablePred_mem_center_of_finite`, `PresentedGroup.rePred_mem_center_of_finite`).
- Converse word-problem descent along any injective group homomorphism lifting computably to generating words (`PresentedGroup.hasSolvableWordProblem_of_computable_embedding`) and converse center-membership decidability along any center-preserving computable embedding into a finitely generated presentation with solvable word problem (`PresentedGroup.computablePred_mem_center_of_center_preserving_embedding`).
- Finite presentability of `PresentedGroup (S : Set (FreeGroup (Fin m)))` for every `S : Finset (FreeGroup (Fin m))` (`PresentedGroup.isFinitelyPresented_of_finset`).
2. **Base Cases and Hypothesis-Sharpness Counterexample**:
- Unconditional identity-embedding witness for every finite relator set `S₀ : Finset (FreeGroup (Fin n))` with solvable word problem (`PresentedGroup.exists_finitelyPresented_embedding_of_finset`).
- Unconditional word-problem solvability for every free presentation `∅ : Set (FreeGroup α)` on a `Primcodable` alphabet (`PresentedGroup.hasSolvableWordProblem_empty`), together with a concrete non-abelian witness on the rank-`2` free group `FreeGroup (Fin 2)` proving nontriviality, non-commutativity of the generators, and a center- and word-problem-preserving finitely presented embedding (`PresentedGroup.exists_finitelyPresented_embedding_freeGroup_fin_two`).
- Hypothesis-sharpness counterexample on the c.e. diagonal-halting presentation `PresentedGroup.natGenRelators Nat.Partrec.diagonalHaltingSet`, refuting the existence of any computable injective embedding into a finitely presented group with solvable word problem when the solvable-word-problem hypothesis is dropped (`PresentedGroup.not_exists_solvableWP_embedding_diagonalHaltingSet`).
3. **Ould Houcine's and Clapham's Embedding Theorems**:
- **Ould Houcine's Center- and Word-Problem-Preserving Embedding Theorem** (`PresentedGroup.ouldHoucine_exists_finitelyPresented_embedding_preserving_center`, Ould Houcine 2007, *J. Algebra* **307**, 1–23, Theorems I and II): every presentation `rels : Set (FreeGroup α)` over `[Primcodable α]` with solvable word problem and decidable center membership embeds computably into a finitely presented group `PresentedGroup (S : Set (FreeGroup (Fin m)))` with solvable word problem via an embedding `ι` satisfying `(Subgroup.center (PresentedGroup rels)).map ι = Subgroup.center _`.
- **Clapham–Ould Houcine Theorem for Finitely Generated Groups** (`PresentedGroup.clapham_exists_finitelyPresented_embedding_of_finite`, Clapham 1967, *Proc. London Math. Soc.* (3) **17**, 419–430; Ould Houcine 2007, Theorem II): when `α` is finite, decidability of center membership holds automatically from `HasSolvableWordProblem`, yielding a center- and word-problem-preserving finitely presented embedding from `HasSolvableWordProblem rels` alone.
- **Exact Equivalence Characterization** (`PresentedGroup.exists_finitelyPresented_embedding_preserving_center_iff`): a presentation on `[Primcodable α]` has both solvable word problem and decidable center membership if and only if it admits a center-preserving computable embedding into a finitely presented group with solvable word problem.

**Main declarations**

- `PresentedGroup.mem_center_mk_iff_forall_of`, `PresentedGroup.computablePred_mem_center_of_finite`, `PresentedGroup.rePred_mem_center_of_finite`.
- `PresentedGroup.hasSolvableWordProblem_of_computable_embedding`, `PresentedGroup.computablePred_mem_center_of_center_preserving_embedding`, `PresentedGroup.isFinitelyPresented_of_finset`.
- `PresentedGroup.exists_finitelyPresented_embedding_of_finset`, `PresentedGroup.hasSolvableWordProblem_empty`, `PresentedGroup.nontrivial_presentedGroup_empty_fin_two`, `PresentedGroup.exists_finitelyPresented_embedding_freeGroup_fin_two`, `PresentedGroup.not_exists_solvableWP_embedding_diagonalHaltingSet`.
- `PresentedGroup.ouldHoucine_exists_finitelyPresented_embedding_preserving_center`, `PresentedGroup.clapham_exists_finitelyPresented_embedding_of_finite`, `PresentedGroup.exists_finitelyPresented_embedding_preserving_center_iff`.

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Ould Houcine 2007](https://doi.org/10.1016/j.jalgebra.2006.07.015), *Embeddings in finitely presented groups which preserve the center*; [Clapham 1964](https://doi.org/10.1112/plms/s3-14.4.633), *Finitely presented groups with word problems of arbitrary degrees of insolubility*; [Higman 1961](https://doi.org/10.1098/rspa.1961.0132), *Subgroups of finitely presented groups*


