# Dual Equivalence

Area `PaperLib.Combinatorics.DualEquivalence` of DeepMind's PaperLib: 11 modules, 294 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Classification` | 19 | Classification of Dual Equivalence Graphs and Unconditional Corollaries |
| `CornerGeometry` | 28 | Corner Geometry and Local Embeddings for Dual Equivalence Graphs |
| `CornerGluing` | 1 | Inductive Corner Gluing for Dual Equivalence Graphs |
| `Graph` | 59 | Signed Colored Graphs, Dual Equivalence Graphs, and Standard Graphs |
| `Haiman` | 42 | Haiman's Elementary Dual Equivalence Involutions |
| `HaimanInterval` | 10 | RSK–Knuth Compatibility and Full Interval Minimality for Dual Equivalence |
| `Involution` | 30 | Abstract Dual Equivalence Involutions and Local Orbit Classification |
| `InvolutionGraph` | 21 | Dual Equivalence Involutions and Dual Equivalence Graphs |
| `Quasisymmetric` | 63 | Fundamental Quasisymmetric Polynomials, Compositions, and Schur Positivity |
| `SchurCorollaries` | 18 | Classification-Parameterized Schur Corollaries and Dominant/Subordinate Vertices |
| `SmallDegree` | 3 | Transpose Symmetry and Small-Degree Classification of Dual Equivalence Graphs |

### Classification of Dual Equivalence Graphs and Unconditional Corollaries

`PaperLib.Combinatorics.DualEquivalence.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/Classification.lean) · 19 public theorems · 1 definitions · 457 lines

Assembles Assaf's full classification theorem for dual equivalence graphs (`thm:de-classification`) by combining the small-degree classification (`1 ≤ n ≤ 5` from `PaperLib.Combinatorics.DualEquivalence.SmallDegree`) with the inductive corner-gluing step (`n ≥ 6` from `PaperLib.Combinatorics.DualEquivalence.CornerGluing`), and discharges the classification hypothesis in the involution–graph equivalence (`thm:de-involution-graph-equiv`, `rmk:de-minimal-two-cases`) and the Schur-positivity, dominant-vertex, and subordinate-vertex expansion theorems (`cor:de-deg-schur`, `cor:de-subordinate-schur`).

**Main declarations**

- **Classification theorem (`thm:de-classification`)**: `DualEquivalence.existsUnique_iso_stdDualEquivGraph`, `DualEquivalence.exists_unique_iso_stdDualEquivGraph_component`.
- **Unconditional involution–graph equivalence (`thm:de-involution-graph-equiv`, `rmk:de-minimal-two-cases`)**: `DualEquivalence.IsDualEquivalenceGraph.isDualEquivalence_degInvolution`, `DualEquivalence.IsWeakDualEquivalence.isDualEquivalence`.
- **Unconditional Schur positivity and dominant/subordinate expansions (`cor:de-deg-schur`, `cor:de-subordinate-schur`)**: `DualEquivalence.IsDualEquivalenceGraph.sum_fundamentalQSym_eq_schurPoly_of_connected`, `DualEquivalence.IsDualEquivalenceGraph.isSchurPositive`, `DualEquivalence.IsDualEquivalenceGraph.isSchurPositivePoly`, `DualEquivalence.IsDualEquivalenceGraph.existsUnique_isDominant_in_component`, `DualEquivalence.IsDualEquivalenceGraph.existsUnique_isSubordinate_in_component`, `DualEquivalence.IsDualEquivalenceGraph.sum_fundamentalQSym_eq_sum_dominant`, `DualEquivalence.IsDualEquivalenceGraph.sum_fundamentalQSym_eq_sum_subordinate`, `DualEquivalence.IsDualEquivalence.sum_fundamentalQSym_class_eq_schurPoly`, `DualEquivalence.IsDualEquivalence.isSchurPositive`, `DualEquivalence.IsDualEquivalence.isSchurPositivePoly`, `DualEquivalence.IsDualEquivalence.existsUnique_isDominant_in_class`, `DualEquivalence.IsDualEquivalence.existsUnique_isSubordinate_in_class`, `DualEquivalence.IsDualEquivalence.sum_fundamentalQSym_eq_sum_dominant`, `DualEquivalence.IsDualEquivalence.sum_fundamentalQSym_eq_sum_subordinate`.
- **Witness**: `DualEquivalence.classification_nontrivial_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for isomorphism classification and uniqueness properties of connected dual equivalence graphs and standard Young tableau models. (19 declarations; Haiman 1992; Haglund, Haiman & Loehr 2005; Knuth 1970)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Corner Geometry and Local Embeddings for Dual Equivalence Graphs

`PaperLib.Combinatorics.DualEquivalence.CornerGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/CornerGeometry.lean) · 28 public theorems · 6 definitions · 952 lines

Young diagram outer-corner / addable-corner interleaving, monotone outer-corner sign characterization, standard Young tableau cell-position helpers, local dual equivalence graph lemmas (Axiom 4(a) double-edge forcing and Axiom 4(b) 3-color sign-flip equivalence), and local tableau embeddings on degree-restricted components.

**Main declarations**

- **Young diagram corner geometry**: `DualEquivalence.exists_corner_between_addables`, `DualEquivalence.exists_unique_addable_of_monotone_corner_sign`, `DualEquivalence.exists_corner_strictly_between_corners`.
- **Tableau cell-position and extension helpers**: `DualEquivalence.sytBetween`, `DualEquivalence.sytEquivOfEq`, `DualEquivalence.cellOf`.
- **Local dual equivalence graph lemmas**: `DualEquivalence.restrictComponent_connected`, `DualEquivalence.double_edge_of_flip_pred`, `DualEquivalence.double_edge_of_flip_succ`, `DualEquivalence.threeColor_flip_iff`.
- **Local component embeddings**: `DualEquivalence.LocalEmbed`, `DualEquivalence.localEmbedOfComponent`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for removable and addable corners of Young diagrams, restriction of standard tableaux, and branching geometry for dual equivalence. (28 declarations; Haiman 1992; Knuth 1970; Schensted 1961)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### Inductive Corner Gluing for Dual Equivalence Graphs

`PaperLib.Combinatorics.DualEquivalence.CornerGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/CornerGluing.lean) · 1 public theorems · 8 definitions · 1,305 lines

Inductive classification step for connected dual equivalence graphs of degree `n ≥ 6` (Steps (3) and (4) of Assaf's corner-gluing argument), building on the Young diagram corner geometry and Steps (1)–(2) local embeddings from `PaperLib.Combinatorics.DualEquivalence.CornerGeometry`.

**Main declarations**

- **Inductive corner gluing**: `DualEquivalence.deg_inductive_corner_gluing`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for gluing compatible restricted dual equivalence graph morphisms across distinct removable corners of a partition. (1 declaration; Haiman 1992; Knuth 1970; Haglund, Haiman & Loehr 2005)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Signed Colored Graphs, Dual Equivalence Graphs, and Standard Graphs

`PaperLib.Combinatorics.DualEquivalence.Graph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/Graph.lean) · 59 public theorems · 33 definitions · 1,467 lines

Flags: 1 formalization caveat

Assaf's axiomatic theory of dual equivalence graphs and the standard dual equivalence graph on standard Young tableaux of a partition shape, together with its connectivity, dual equivalence graph structure, shape uniqueness, and automorphism rigidity.

**Main declarations**

- **Signed colored graphs**: `DualEquivalence.desToSig`, `DualEquivalence.SignedColoredGraph`, `DualEquivalence.SignedColoredGraph.sigDes`, `DualEquivalence.SignedColoredGraph.allEdges`, `DualEquivalence.SignedColoredGraph.intervalEdges`, `DualEquivalence.SignedColoredGraph.prefixEdges`, `DualEquivalence.SignedColoredGraph.restrictDegree`, `DualEquivalence.SignedColoredGraph.restrictSubgraph`, `DualEquivalence.SignedColoredGraph.negateSig`, `DualEquivalence.SignedColoredGraphIso`.
- **Dual equivalence graphs**: `DualEquivalence.AllowedTwoColorComponent`, `DualEquivalence.AllowedThreeColorComponent`, `DualEquivalence.lowerEdges`, `DualEquivalence.ReachableAtMostOneTopEdge`, `DualEquivalence.IsDualEquivalenceGraph`, `DualEquivalence.IsDualEquivalenceGraph.degInvolution`, `.ofIso`, `.restrictDegree`, `.restrictSubgraph`, `.restrictComponent`, `.negateSig`.
- **Standard dual equivalence graph and rigidity**: `DualEquivalence.stdDualEquivGraph`, `DualEquivalence.stdDualEquivGraph_connected`, `DualEquivalence.isDualEquivalenceGraph_stdDualEquivGraph`, `DualEquivalence.stdDualEquivGraph_iso_eq_shape`, `DualEquivalence.stdDualEquivGraph_aut_eq_refl`, `DualEquivalence.stdDualEquivGraph_iso_iff`, `DualEquivalence.stdDualEquivGraph_aut_subsingleton`.
- **Witnesses**: `DualEquivalence.isDualEquivalenceGraph_nontrivial_witness`, `DualEquivalence.not_isDualEquivalenceGraph_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for signed colored graphs, the local axioms of dual equivalence graphs, induced degree-one color involutions, and graph morphisms. (59 declarations; Haiman 1992; Haglund, Haiman & Loehr 2005)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Haiman's Elementary Dual Equivalence Involutions

`PaperLib.Combinatorics.DualEquivalence.Haiman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/Haiman.lean) · 42 public theorems · 12 definitions · 1,378 lines

Flags: 1 formalization caveat

Haiman's elementary dual equivalence involutions `d_i` (`1 ≤ i`, `i + 1 < n` in 0-indexed conventions) act on permutations `Equiv.Perm (Fin n)` and, via the bottom-to-top left-to-right row reading word, on standard Young tableaux `TauCeti.StandardYoungTableau μ`.

**Main declarations**

- `DualEquivalence.permInvDes`: the inverse descent set of a permutation `w : Equiv.Perm (Fin n)`.
- `DualEquivalence.permDualEquiv`: Haiman's elementary dual equivalence involution on `Equiv.Perm (Fin n)`.
- `DualEquivalence.permDualWord`: iterated action of a list of elementary dual equivalence involutions on `Equiv.Perm (Fin n)`.
- `DualEquivalence.sytDes`: the descent set of a standard Young tableau.
- `DualEquivalence.sytReadingPos`, `DualEquivalence.sytReadingEquiv`, `DualEquivalence.sytReadingWord`: the bottom-to-top left-to-right row reading word of a standard Young tableau, as a permutation in `Equiv.Perm (Fin μ.card)`.
- `DualEquivalence.sytDualEquiv`: Haiman's elementary dual equivalence involution on `TauCeti.StandardYoungTableau μ`.
- `DualEquivalence.sytDualWord`: iterated action of a list of elementary dual equivalence involutions on `TauCeti.StandardYoungTableau μ`.
- `DualEquivalence.permDualEquiv_sytReadingWord`: reading-word compatibility `sytReadingWord (sytDualEquiv i hi1 hi2 T) = permDualEquiv i hi1 hi2 (sytReadingWord T)`.
- `DualEquivalence.sytDualEquiv_involutive`, `DualEquivalence.sytDualEquiv_eq_self_iff`, `DualEquivalence.sytDualEquiv_des_flip`, `DualEquivalence.sytDualEquiv_des_eq_of_far`, `DualEquivalence.sytDualEquiv_des_pred_ne_iff`, `DualEquivalence.sytDualEquiv_des_succ_ne_iff`, `DualEquivalence.sytDualEquiv_comm_of_far`: involution, descent, and commutativity properties for `sytDualEquiv` (and their counterparts for `permDualEquiv`).
- `DualEquivalence.sytDualEquiv_connected`: any two standard Young tableaux of the same shape are connected by a sequence of elementary dual equivalence involutions.
- `DualEquivalence.sytDualEquiv_top_minimal`: any two standard Young tableaux of the same shape are connected using the top color at most once.
- `DualEquivalence.permDualEquiv_nontrivial`, `DualEquivalence.sytDualEquiv_nontrivial`: nontrivial witnesses on `Equiv.Perm (Fin 3)` and shape `(2, 1)`.

**Literature-linked results**

- *theorem, exact match* — Establishes structural characterizations, recurrences, bounds, and identities for Haiman's elementary dual equivalence involutions on permutations, descent preservation, and RSK recording-tableau correspondence. (42 declarations; Haiman 1992; Knuth 1970; Schensted 1961)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### RSK–Knuth Compatibility and Full Interval Minimality for Dual Equivalence

`PaperLib.Combinatorics.DualEquivalence.HaimanInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/HaimanInterval.lean) · 10 public theorems · 3 definitions · 1,391 lines

Building on Haiman's elementary dual equivalence involutions `permDualEquiv` and `sytDualEquiv` (`PaperLib.Combinatorics.DualEquivalence.Haiman`) and `TauCeti`'s Robinson--Schensted correspondence (`TauCeti.rsk` and `TauCeti.robinsonSchensted`), this module establishes the compatibility of elementary Knuth transformations with Robinson--Schensted insertion and deduces full interval minimality for Haiman's dual equivalence on both permutations and standard Young tableaux.

**Main declarations**

- `DualEquivalence.rsk_permDualEquiv_symm`: applying `permDualEquiv k` to `w` leaves the shape and insertion tableau of `TauCeti.rsk n w.symm` invariant and transforms its recording tableau by `sytDualEquiv k`.
- `DualEquivalence.robinsonSchensted_fst_permDualEquiv_symm`: elementary Knuth moves leave the word-level insertion tableau `(TauCeti.robinsonSchensted (List.ofFn w.symm)).1` invariant.
- `DualEquivalence.rsk_permDualWord_symm`, `DualEquivalence.robinsonSchensted_fst_permDualWord_symm`: iterated RSK compatibility for `permDualWord`.
- `DualEquivalence.exists_permDualWord_eq_iff_robinsonSchensted_fst_eq`: two permutations are connected by elementary dual equivalence involutions if and only if their inverses have the same Robinson--Schensted insertion tableau.
- `DualEquivalence.permDualEquiv_top_minimal`: permutations with the same inverse insertion tableau are connected using the top color `n - 2` at most once.
- `DualEquivalence.permDualEquiv_interval_minimal`: full interval minimality for `permDualWord` on any color interval `{h, …, i}`.
- `DualEquivalence.sytDualEquiv_interval_minimal`: full interval minimality for `sytDualWord` on any straight-shape standard Young tableau and color interval `{h, …, i}`.
- `DualEquivalence.permDualEquiv_interval_minimal_witness`, `DualEquivalence.sytDualEquiv_interval_minimal_witness`: concrete witnesses for `h = 2, i = 3` on `Equiv.Perm (Fin 5)` and shape `(3, 2)` where one occurrence of the top color `3` is both necessary and achieved.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for local interval and braid-like commutation structure of Haiman's elementary dual equivalence operators on permutations. (10 declarations; Haiman 1992; Knuth 1970; Schensted 1961)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### Abstract Dual Equivalence Involutions and Local Orbit Classification

`PaperLib.Combinatorics.DualEquivalence.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/Involution.lean) · 30 public theorems · 9 definitions · 1,471 lines

Flags: 1 formalization caveat

Assaf's axiomatic formulation of a dual equivalence on a finite set `(V, des)` of degree `n`: a family of involutions `φ i` (`1 ≤ i`, `i + 1 < n` in 0-indexed conventions) satisfying fixed-point, descent-flip, far-descent-preservation, adjacent-equality, far-commutativity, and interval minimality conditions.

**Main declarations**

- **Words and equivalence relations**: `DualEquivalence.dualWord`, `DualEquivalence.dualWord_reverse_self`, `DualEquivalence.dualIntervalRel`, `DualEquivalence.dualIntervalRel_iff_exists_dualWord`, `DualEquivalence.dualEquivRel`, `DualEquivalence.dualEquivRel_iff_exists_dualWord`.
- **Abstract dual equivalence**: `DualEquivalence.IsDualEquivalence`, `DualEquivalence.IsWeakDualEquivalence`, `DualEquivalence.IsDualEquivalence.toIsWeakDualEquivalence`, `DualEquivalence.IsDualEquivalence.ofEquiv`, `DualEquivalence.IsDualEquivalence.restrictSubtype`, `DualEquivalence.IsDualEquivalence.restrictDegree`.
- **Haiman's dual equivalences**: `DualEquivalence.mem_sytDescentSet_iff_mem_sytDes`, `DualEquivalence.permInvDesFin`, `DualEquivalence.isDualEquivalence_sytDualEquiv`, `DualEquivalence.isDualEquivalence_sigmaSytDualEquiv`, `DualEquivalence.isDualEquivalence_permDualEquiv`.
- **Local orbit classification**: `DualEquivalence.IsWeakDualEquivalence.twoColorOrbit_classified`, `DualEquivalence.IsWeakDualEquivalence.threeColorOrbit_classified`, `DualEquivalence.IsDualEquivalence.twoColorOrbit_classified`, `DualEquivalence.IsDualEquivalence.threeColorOrbit_classified`.
- **Non-vacuity witnesses**: `DualEquivalence.isDualEquivalence_nontrivial_witness`, `DualEquivalence.not_isDualEquivalence_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for abstract indexed families of involutions, generated equivalence relations, and descent-compatible dual equivalence systems. (30 declarations; Haiman 1992; Knuth 1970)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Dual Equivalence Involutions and Dual Equivalence Graphs

`PaperLib.Combinatorics.DualEquivalence.InvolutionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/InvolutionGraph.lean) · 21 public theorems · 2 definitions · 916 lines

Bridges Assaf's involution axiomatization (`DualEquivalence.IsDualEquivalence` and `DualEquivalence.IsWeakDualEquivalence`) with the graph-theoretic axiomatization (`DualEquivalence.IsDualEquivalenceGraph`), establishing the forward construction from weak and full dual equivalences, the reverse extraction of weak dual equivalences and mutual-inverse identities, and the full classification-lifted equivalence (`thm:de-involution-graph-equiv`, `rmk:de-minimal-two-cases`).

**Main declarations**

- **Involution-to-graph construction**: `DualEquivalence.dualEquivToGraph`, `DualEquivalence.dualEquivToGraph_sig`, `DualEquivalence.dualEquivToGraph_sigDes`, `DualEquivalence.dualEquivToGraph_edge_adj`, `DualEquivalence.dualEquivToGraph_allEdges_reachable_iff`, `DualEquivalence.dualEquivToGraph_intervalEdges_reachable_iff`, `DualEquivalence.dualEquivToGraph_prefixEdges_reachable_iff`, `DualEquivalence.isDualEquivalenceGraph_dualEquivToGraph_of_weak`, `DualEquivalence.IsDualEquivalence.isDualEquivalenceGraph_toGraph`.
- **Graph-to-involution bridge and mutual-inverse identities**: `DualEquivalence.IsDualEquivalenceGraph.degInvolution_des_flip`, `DualEquivalence.IsDualEquivalenceGraph.degInvolution_des_far`, `DualEquivalence.IsDualEquivalenceGraph.degInvolution_des_pred_ne_iff`, `DualEquivalence.IsDualEquivalenceGraph.degInvolution_des_succ_ne_iff`, `DualEquivalence.IsDualEquivalenceGraph.degInvolution_comm_far`, `DualEquivalence.IsDualEquivalenceGraph.degInvolution_prefix_minimal`, `DualEquivalence.IsDualEquivalenceGraph.isWeakDualEquivalence_degInvolution`, `DualEquivalence.IsDualEquivalenceGraph.dualEquivToGraph_degInvolution`, `DualEquivalence.IsDualEquivalence.degInvolution_toGraph`, `DualEquivalence.IsDualEquivalenceGraph.allEdges_reachable_iff_dualEquivRel`, `DualEquivalence.IsDualEquivalenceGraph.isDualEquivalence_degInvolution_of_classified`, `DualEquivalence.IsWeakDualEquivalence.isDualEquivalence_of_classified`.
- **Witness**: `DualEquivalence.involutionGraph_nontrivial_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for the equivalence between descent-equipped indexed involution systems and axiomatic signed colored dual equivalence graphs. (21 declarations; Haiman 1992; Haglund, Haiman & Loehr 2005)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Fundamental Quasisymmetric Polynomials, Compositions, and Schur Positivity

`PaperLib.Combinatorics.DualEquivalence.Quasisymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/Quasisymmetric.lean) · 63 public theorems · 16 definitions · 1,058 lines

Bridge between descent sets, strong compositions, dominance order, standard Young tableaux, Gessel's fundamental quasisymmetric polynomials, and Schur positivity.

**Main declarations**

- **Descent sets and compositions**: `DualEquivalence.descentSetToComp`, `DualEquivalence.compToDescentSet`, `DualEquivalence.compWeight_descentSetToComp`, `DualEquivalence.le_compWeight_take_descentSetToComp_iff`, `DualEquivalence.compToDescentSet_descentSetToComp`, `DualEquivalence.descentSetToComp_compToDescentSet`, `DualEquivalence.descentSetCompEquiv`.
- **Composition dominance**: `DualEquivalence.CompDominates`, `DualEquivalence.CompDominates.antisymm`, `DualEquivalence.compDominates_descentSetToComp_iff`, `DualEquivalence.compDominates_compl_iff`, `DualEquivalence.rowLengthsComp`, `DualEquivalence.compDominates_rowLengthsComp_ofPartition_iff`.
- **Tableaux descents**: `DualEquivalence.sytDescentSet`, `DualEquivalence.rowIndex_lt_succ_iff_colIndex_ge`, `DualEquivalence.sytDescentSet_transpose`, `DualEquivalence.descentSetToComp_rowSuperstandard`, `DualEquivalence.descentSetToComp_compl_colSuperstandard`, `DualEquivalence.compDominates_rowSuperstandard`, `DualEquivalence.compDominates_rowSuperstandard_eq_iff`, `DualEquivalence.compDominates_colSuperstandard`, `DualEquivalence.compDominates_colSuperstandard_eq_iff`.
- **Fundamental quasisymmetric polynomials**: `DualEquivalence.descentCompatibleSeqs`, `DualEquivalence.seqWeight`, `DualEquivalence.fundamentalQSym`, `DualEquivalence.fundamentalQSym_isHomogeneous`, `DualEquivalence.map_fundamentalQSym`, `DualEquivalence.coeff_fundamentalQSym`, `DualEquivalence.diagramSchurPoly_eq_sum_fundamentalQSym`, `DualEquivalence.schurPoly_eq_sum_fundamentalQSym`.
- **Schur positivity and witnesses**: `DualEquivalence.IsSchurPositive`, `DualEquivalence.IsSchurPositive.zero`, `DualEquivalence.IsSchurPositive.add`, `DualEquivalence.IsSchurPositive.sum`, `DualEquivalence.IsSchurPositive.isSymmetric`, `DualEquivalence.IsSchurPositivePoly`, `DualEquivalence.IsSchurPositivePoly.zero`, `DualEquivalence.IsSchurPositivePoly.add`, `DualEquivalence.IsSchurPositivePoly.sum`, `DualEquivalence.IsSchurPositivePoly.spec`, `DualEquivalence.IsSchurPositivePoly.isSymmetric`, `DualEquivalence.isSchurPositivePoly_schurPoly`, `DualEquivalence.schur_coeff_eq_of_eq_sum`, `DualEquivalence.not_isSchurPositive_of_neg_coeff`, `DualEquivalence.fundamentalQSym_ne_zero_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for compositions, descent sets, Gessel fundamental quasisymmetric functions, and generating functions of signed colored graphs. (63 declarations; Haglund, Luoto, Mason & van Willigenburg 2009; Billera, Thomas & van Willigenburg 2005; Haglund, Haiman & Loehr 2005)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Haglund, Luoto, Mason & van Willigenburg 2009](https://doi.org/10.1016/j.jcta.2009.11.002), *Quasisymmetric Schur functions*; [Billera, Thomas & van Willigenburg 2005](https://doi.org/10.1016/j.aim.2005.05.014), *Decomposable compositions, symmetric quasisymmetric functions and equality of ribbon Schur functions*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*


### Classification-Parameterized Schur Corollaries and Dominant/Subordinate Vertices

`PaperLib.Combinatorics.DualEquivalence.SchurCorollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/SchurCorollaries.lean) · 18 public theorems · 4 definitions · 589 lines

Develops the dominant (dominance-maximal) and subordinate (dominance-minimal) vertex theory for signed colored graphs and abstract dual equivalences, together with generating-function and Schur-positivity corollaries parameterized by componentwise classification into standard dual equivalence graphs `DualEquivalence.stdDualEquivGraph`.

**Main declarations**

- **Dominant and subordinate predicates**: `DualEquivalence.SignedColoredGraph.IsDominant`, `DualEquivalence.SignedColoredGraph.isDominant_iff`, `DualEquivalence.SignedColoredGraph.IsSubordinate`, `DualEquivalence.SignedColoredGraph.isSubordinate_iff`, `DualEquivalence.IsDualEquivalence.IsDominant`, `DualEquivalence.IsDualEquivalence.isDominant_iff`, `DualEquivalence.IsDualEquivalence.IsSubordinate`, `DualEquivalence.IsDualEquivalence.isSubordinate_iff`.
- **Single-component corollaries**: `DualEquivalence.fundamentalQSym_map_finCongr`, `DualEquivalence.sum_fundamentalQSym_eq_schurPoly_of_iso`, `DualEquivalence.existsUnique_isDominant_of_iso`, `DualEquivalence.existsUnique_isSubordinate_of_iso`.
- **Componentwise Schur positivity and extremal expansions**: `DualEquivalence.sum_fundamentalQSym_eq_sum_components_of_classified`, `DualEquivalence.isSchurPositive_of_classified`, `DualEquivalence.isSchurPositivePoly_of_classified`, `DualEquivalence.existsUnique_isDominant_in_component_of_classified`, `DualEquivalence.existsUnique_isSubordinate_in_component_of_classified`, `DualEquivalence.sum_fundamentalQSym_eq_sum_dominant_of_classified`, `DualEquivalence.sum_fundamentalQSym_eq_sum_subordinate_of_classified`.
- **Witness**: `DualEquivalence.schurCorollaries_nontrivial_witness`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for dominant and subordinate vertices in dual equivalence classes and Schur-positivity corollaries for quasisymmetric generating functions. (18 declarations; Haiman 1992; Haglund, Haiman & Loehr 2005; Haglund, Luoto, Mason & van Willigenburg 2009)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Haglund, Haiman & Loehr 2005](https://doi.org/10.1090/s0894-0347-05-00485-6), *A combinatorial formula for Macdonald polynomials*; [Haglund, Luoto, Mason & van Willigenburg 2009](https://doi.org/10.1016/j.jcta.2009.11.002), *Quasisymmetric Schur functions*


### Transpose Symmetry and Small-Degree Classification of Dual Equivalence Graphs

`PaperLib.Combinatorics.DualEquivalence.SmallDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DualEquivalence/SmallDegree.lean) · 3 public theorems · 4 definitions · 799 lines

Transpose / sign-negation symmetry for standard dual equivalence graphs and Assaf's small-degree classification (`1 ≤ n ≤ 5`):

1. **Transpose symmetry**: transposition of standard Young tableaux induces an isomorphism of signed colored graphs `(stdDualEquivGraph μ).negateSig ≃ stdDualEquivGraph μ.conjugate`.
2. **Uniqueness of standard isomorphisms**: any two `SignedColoredGraphIso G (stdDualEquivGraph μ)` are equal (`DualEquivalence.SignedColoredGraphIso.unique_to_stdDualEquivGraph`).
3. **Small-degree classification (`1 ≤ n ≤ 5`)**: every nonempty connected dual equivalence graph of degree `1 ≤ n ≤ 5` is uniquely isomorphic to `stdDualEquivGraph μ` for a unique partition `μ : Nat.Partition n` (`DualEquivalence.existsUnique_iso_stdDualEquivGraph_of_le_five`).

**Main declarations**

- `DualEquivalence.stdDualEquivGraphNegateSigIso`
- `DualEquivalence.SignedColoredGraphIso.unique_to_stdDualEquivGraph`
- `DualEquivalence.existsUnique_iso_stdDualEquivGraph_of_le_five`
- `DualEquivalence.smallDegree_nontrivial_witness`

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for explicit small-degree dual equivalence graphs and unique isomorphism to standard tableau models up to degree five. (3 declarations; Haiman 1992; Knuth 1970; Schensted 1961)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


