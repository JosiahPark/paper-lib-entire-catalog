# Schreier

Area `PaperLib.GroupTheory.Schreier` of DeepMind's PaperLib: 4 modules, 189 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InvolutionTreeAutKurosh/InvolutionTreeAut` | 46 | Involution Cayley Tree Automorphisms, Portraits, and Bipartite Action |
| `InvolutionTreeAutKurosh/TreeAutKurosh` | 37 | Schreier–Kurosh Subgroup Decomposition and Rational Euler Characteristic Formula |
| `NielsenSchreierIndexRank/SchreierHowsonHall` | 52 | Schreier Transversals, Nielsen–Schreier Rank, Howson's Property, and Marshall Hall's Theorem |
| `PresentationInterop/ReidemeisterSchreierDeficiency` | 54 | Reidemeister--Schreier Presentations, Tietze Transformations, and Presentation Deficiency |

### Involution Cayley Tree Automorphisms, Portraits, and Bipartite Action

`PaperLib.GroupTheory.Schreier.InvolutionTreeAutKurosh.InvolutionTreeAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Schreier/InvolutionTreeAutKurosh/InvolutionTreeAut.lean) · 46 public theorems · 18 definitions · 848 lines

This module develops the automorphism-group structure and bipartite action of the universal Coxeter group `W_I = UniversalCoxeterWord I` on its `|I|`-regular edge-colored involution Cayley tree `T_I = involutionCayleyGraph I` inside `namespace PaperLib.GroupTheory.InvolutionCoxeterTree`:

1. **Automorphism rigidity, semidirect product, and Burger–Mozes local-action portraits**:
- `involutionTreeAutGroup I` realizes `Aut(T_I)` as a subgroup of `Equiv.Perm (UniversalCoxeterWord I)` canonically equivalent to `involutionCayleyGraph I ≃g involutionCayleyGraph I` via `involutionTreeAutGroupEquiv I`.
- `edgeColorPreservingAut_eq_leftTranslation` proves that the subgroup of edge-color-preserving tree automorphisms is canonically isomorphic to `UniversalCoxeterWord I` via left translations.
- `colorPermutingAutSemidirectEquiv` identifies the global color-permuting automorphism subgroup with the semidirect product `W_I ⋊ Sym(I)`.
- `autTreePortraitEquiv` parameterizes arbitrary tree automorphisms `φ : Aut(T_I)` by pairs `(φ 1, π)` where `π : W_I → Equiv.Perm I` satisfies the involution compatibility condition `π (x * of i) i = π x i`.
2. **Edge-inversion-free bipartite action of `parityKer I`**: proves that every element of the even-parity index-`2` kernel `parityKer I` acts without inverting any edge of `T_I`.

**Main definitions**

- `PaperLib.GroupTheory.InvolutionCoxeterTree.involutionTreeAutGroup`: subgroup of `Equiv.Perm (UniversalCoxeterWord I)` consisting of graph automorphisms of `T_I`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.involutionTreeAutGroupEquiv`: canonical bijection between `involutionTreeAutGroup I` and `involutionCayleyGraph I ≃g involutionCayleyGraph I`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.IsEdgeColorPreserving`, `PaperLib.GroupTheory.InvolutionCoxeterTree.edgeColorPreservingAut`, `PaperLib.GroupTheory.InvolutionCoxeterTree.leftTranslationAutHom`: edge-color-preserving tree automorphisms and left-translation homomorphism `W_I →* Aut(T_I)`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.permColorAut`, `PaperLib.GroupTheory.InvolutionCoxeterTree.permColorMulAut`, `PaperLib.GroupTheory.InvolutionCoxeterTree.colorPermutingAut`: color-permuting automorphisms of `W_I` and `T_I`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.localAction`, `PaperLib.GroupTheory.InvolutionCoxeterTree.InvolutionTreePortrait`: local star permutation induced by a tree automorphism and compatible portrait type.

**Main results**

- `PaperLib.GroupTheory.InvolutionCoxeterTree.isEdgeColorPreserving_iff_edgeColor`: edge-color preservation in terms of canonical edge colors.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.eq_leftTranslationAut_of_isEdgeColorPreserving`, `PaperLib.GroupTheory.InvolutionCoxeterTree.edgeColorPreservingAut_eq_leftTranslation`: rigidity of edge-color-preserving automorphisms as left translations.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.colorPermutingAutSemidirectEquiv`: canonical group isomorphism `W_I ⋊ Sym(I) ≃* colorPermutingAut I`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.localAction_spec`, `PaperLib.GroupTheory.InvolutionCoxeterTree.localAction_involution_compat`, `PaperLib.GroupTheory.InvolutionCoxeterTree.autTreePortraitEquiv`: local-action portrait bijection parameterizing `Aut(T_I)`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.parityKer_no_edge_inversion`, `PaperLib.GroupTheory.InvolutionCoxeterTree.parityKer_acts_freely_no_inversions`: free and edge-inversion-free action of `parityKer I` on `T_I`.

**Sources**: Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*


### Schreier–Kurosh Subgroup Decomposition and Rational Euler Characteristic Formula

`PaperLib.GroupTheory.Schreier.InvolutionTreeAutKurosh.TreeAutKurosh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Schreier/InvolutionTreeAutKurosh/TreeAutKurosh.lean) · 37 public theorems · 28 definitions · 1,147 lines

This module establishes the subgroup structure theory of the universal right-angled Coxeter group `W_I = UniversalCoxeterWord I` via its left-coset Schreier graph inside `namespace PaperLib.GroupTheory.InvolutionCoxeterTree`:

1. **General Schreier–Kurosh subgroup decomposition**: for every subgroup `H ≤ W_I` (of finite or infinite index), constructs a breadth-first spanning tree on `CosetVert H = W_I ⧸ H` and a Schreier cocycle yielding an explicit free-product isomorphism `subgroupKuroshEquiv H : Monoid.Coprod (FreeGroup (OrientedNonTreeDart H)) (UniversalCoxeterWord (MirrorDart H)) ≃* H`.
2. **Finite-index rational Euler characteristic formula**: `finiteIndexSubgroup_universalCoxeter_eulerFormula` proves that every finite-index subgroup `H` of `W_I` (`[Fintype I]`) satisfies `H ≃* FreeGroup (Fin r) ∗ UniversalCoxeterWord (Fin t)` with `d * n = t + 2 * (d - 1) + 2 * r`, `2 * r + t - 2 = d * (n - 2)`, and `r - 1 + t / 2 = d * (n / 2 - 1)`.

**Main definitions**

- `PaperLib.GroupTheory.InvolutionCoxeterTree.CosetVert`, `PaperLib.GroupTheory.InvolutionCoxeterTree.baseCoset`, `PaperLib.GroupTheory.InvolutionCoxeterTree.cosetStep`, `PaperLib.GroupTheory.InvolutionCoxeterTree.schreierRev`: left-coset vertices, basepoint, involutive generator steps, and dart reversal on the Schreier graph of `H ≤ W_I`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.cosetDist`, `PaperLib.GroupTheory.InvolutionCoxeterTree.parentDart`, `PaperLib.GroupTheory.InvolutionCoxeterTree.treeRep`, `PaperLib.GroupTheory.InvolutionCoxeterTree.treeDartSet`: breadth-first spanning tree, coset representatives, and spanning-tree dart set.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.schreierGen`, `PaperLib.GroupTheory.InvolutionCoxeterTree.MirrorDart`, `PaperLib.GroupTheory.InvolutionCoxeterTree.orbitChoice`, `PaperLib.GroupTheory.InvolutionCoxeterTree.OrientedNonTreeDart`, `PaperLib.GroupTheory.InvolutionCoxeterTree.KuroshProduct`, `PaperLib.GroupTheory.InvolutionCoxeterTree.kuroshToSubgroup`: Schreier loop generators, mirror and oriented non-tree darts, Kurosh free product, and canonical homomorphism into `H`.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.subgroupKuroshEquiv`: explicit free-product group isomorphism `FreeGroup (OrientedNonTreeDart H) ∗ UniversalCoxeterWord (MirrorDart H) ≃* H`.

**Main results**

- `PaperLib.GroupTheory.InvolutionCoxeterTree.schreierGen_mem`, `PaperLib.GroupTheory.InvolutionCoxeterTree.schreierGen_rev`, `PaperLib.GroupTheory.InvolutionCoxeterTree.schreierGen_sq_of_mirror`, `PaperLib.GroupTheory.InvolutionCoxeterTree.schreierGen_eq_one_of_treeDart`: fundamental algebraic identities for Schreier generators.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.subgroupKuroshEquiv_inl_of`, `PaperLib.GroupTheory.InvolutionCoxeterTree.subgroupKuroshEquiv_inr_of`, `PaperLib.GroupTheory.InvolutionCoxeterTree.subgroupKuroshEquiv_symm_schreierGen_oriented`, `PaperLib.GroupTheory.InvolutionCoxeterTree.subgroupKuroshEquiv_symm_schreierGen_mirror`: explicit generator evaluations for the Kurosh isomorphism and its inverse.
- `PaperLib.GroupTheory.InvolutionCoxeterTree.finiteIndexSubgroup_universalCoxeter_eulerFormula`: finite-index Kurosh decomposition `H ≃* F_r ∗ W_t` and rational Euler characteristic identities.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*


### Schreier Transversals, Nielsen–Schreier Rank, Howson's Property, and Marshall Hall's Theorem

`PaperLib.GroupTheory.Schreier.NielsenSchreierIndexRank.SchreierHowsonHall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Schreier/NielsenSchreierIndexRank/SchreierHowsonHall.lean) · 52 public theorems · 11 definitions · 1,449 lines

Flags: 1 formalization caveat

This module develops Stallings folded-graph and Serre-graph methods for subgroups of free groups under standard Lean axioms: Stallings core classification and Euler characteristic rank formula, spanning-tree Schreier transversals, predecessor transversals, and the exact Schreier index-rank formula, finite 2-core leaf-pruning, Howson's property, and Hanna Neumann's inequality, and finite folded Stallings completion yielding Marshall Hall's virtual free-factor theorem, LERF, and residual finiteness.

**Main definitions**

- `PaperLib.GroupTheory.RAAGSchreierMorse.IsSchreierTransversal`, `PaperLib.GroupTheory.RAAGSchreierMorse.IsSchreierLeftTransversal`: prefix-closed right and suffix-closed left Schreier transversals in free groups.
- `PaperLib.GroupTheory.RAAGSchreierMorse.twoCoreInducedSubgraph`, `PaperLib.GroupTheory.RAAGSchreierMorse.twoCoreVertexDeg`, `PaperLib.GroupTheory.RAAGSchreierMorse.twoCore_LeafPruned`: induced subgraphs, vertex degree, and inductive leaf-pruning for Serre graphs.
- `PaperLib.GroupTheory.RAAGSchreierMorse.stallingsCompletion`, `PaperLib.GroupTheory.RAAGSchreierMorse.stallingsCompletionHom`: finite folded completion of Stallings graphs and canonical embedding.

**Main results**

- `PaperLib.GroupTheory.RAAGSchreierMorse.stallings_core_classification`, `PaperLib.GroupTheory.RAAGSchreierMorse.stallings_core_unique_iso`, `PaperLib.GroupTheory.RAAGSchreierMorse.stallings_euler_rank_eq`: Stallings core classification and Euler characteristic rank formula.
- `PaperLib.GroupTheory.RAAGSchreierMorse.exists_isSchreierTransversal`, `PaperLib.GroupTheory.RAAGSchreierMorse.isSchreierTransversal_isPredecessorTransversal`, `PaperLib.GroupTheory.RAAGSchreierMorse.nielsenSchreier_finiteIndexSubgroup_rankEq`: existence of Schreier transversals and the exact Schreier index-rank formula.
- `PaperLib.GroupTheory.RAAGSchreierMorse.twoCore_leafPruning_exists`, `PaperLib.GroupTheory.RAAGSchreierMorse.howson_fg_inf`, `PaperLib.GroupTheory.RAAGSchreierMorse.stallingsCoreGraph_pullback_howsonInterBound`: two-core leaf-pruning, Howson's property, and Hanna Neumann's inequality.
- `PaperLib.GroupTheory.RAAGSchreierMorse.marshallHall_fgSubgroup_virtualFreeFactor`, `PaperLib.GroupTheory.RAAGSchreierMorse.freeGroup_isLERF`, `PaperLib.GroupTheory.RAAGSchreierMorse.freeGroup_residuallyFinite`: Marshall Hall's virtual free-factor theorem, subgroup separability (LERF), and residual finiteness of free groups.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Stallings 1983](https://doi.org/10.1007/bf02095993), *Topology of finite graphs*; [Kapovich & Myasnikov 2002](https://doi.org/10.1006/jabr.2001.9033), *Stallings Foldings and Subgroups of Free Groups*; [Howson 1954](https://doi.org/10.1112/jlms/s1-29.4.428), *On the Intersection of Finitely Generated Free Groups*; [Hall 1949](https://doi.org/10.1090/s0002-9947-1949-0032642-4), *Coset Representations in Free Groups*; [Hall 1949](https://doi.org/10.4153/cjm-1949-017-2), *Subgroups of Finite Index in Free Groups*


### Reidemeister--Schreier Presentations, Tietze Transformations, and Presentation Deficiency

`PaperLib.GroupTheory.Schreier.PresentationInterop.ReidemeisterSchreierDeficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Schreier/PresentationInterop/ReidemeisterSchreierDeficiency.lean) · 54 public theorems · 10 definitions · 1,401 lines

This module develops the unified theory of Tietze transformations, Reidemeister--Schreier subgroup presentations, Schreier's subgroup rank formula, index-two parity rewriting, and rational abelianization rank bounds for finite group presentations under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.SchreierProPInterop.tietzeAddRelatorEquiv`, `PaperLib.GroupTheory.SchreierProPInterop.tietzeRemoveRelatorEquiv`, `PaperLib.GroupTheory.SchreierProPInterop.tietzeAddGeneratorEquiv`, `PaperLib.GroupTheory.SchreierProPInterop.tietzeEliminateGeneratorEquiv`: all four elementary finite Tietze moves (`T1`--`T4`).
- `PaperLib.GroupTheory.SchreierProPInterop.indexTwoSchreierPresentationEquiv`, `PaperLib.GroupTheory.SchreierProPInterop.indexTwoGroupPresentationCommutatorEquiv`: index-two Reidemeister--Schreier parity rewriting isomorphism and commutator identification.

**Main results**

- `PaperLib.GroupTheory.SchreierProPInterop.tietzeEquivalence_preserves_presentedGroup`, `PaperLib.GroupTheory.SchreierProPInterop.tietzeEquivalence_preserves_isFinitelyPresented`, `PaperLib.GroupTheory.SchreierProPInterop.tietzeEquivalence_preserves_abelianizationRank`: invariance of presented groups, finite presentability, abelianization, and rational abelianization rank under finite Tietze equivalence.
- `PaperLib.GroupTheory.SchreierProPInterop.nielsenSchreier_subgroupRank_formula`, `PaperLib.GroupTheory.SchreierProPInterop.finiteIndex_schreierPresentation_counts`, `PaperLib.GroupTheory.SchreierProPInterop.finiteIndex_schreier_deficiency_ge`: Nielsen--Schreier subgroup rank formulas and reduced finite-index Reidemeister--Schreier presentations on `1 + [G : H] * (|α| - 1)` generators and `≤ [G : H] * |R|` relators.
- `PaperLib.GroupTheory.SchreierProPInterop.indexTwo_schreierPresentation_iso`, `PaperLib.GroupTheory.SchreierProPInterop.indexTwo_schreier_deficiency_ge`: index-two Reidemeister--Schreier parity rewriting specialization and deficiency bounds.
- `PaperLib.GroupTheory.SchreierProPInterop.presentationDeficiency_le_abelianizationRank`, `PaperLib.GroupTheory.SchreierProPInterop.finiteIndex_abelianizationRank_ge_of_deficiency`, `PaperLib.GroupTheory.SchreierProPInterop.infinite_abelianization_of_finiteIndex_pos_deficiency`: rational abelianization rank bounds and virtual first Betti number lower bounds under finite-index subgroups.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Schreier 1927](https://doi.org/10.1007/bf02952517), *Die Untergruppen der freien Gruppen*; [Hall 1949](https://doi.org/10.4153/cjm-1949-017-2), *Subgroups of Finite Index in Free Groups*


