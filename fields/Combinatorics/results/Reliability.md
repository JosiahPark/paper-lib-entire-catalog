# Reliability

Area `PaperLib.Combinatorics.Reliability` of DeepMind's PaperLib: 6 modules, 160 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 43 | Loop Invariance, Evaluations, Positivity, Simple Graphs, and Base Formulas |
| `CycleGadget` | 6 | Cycle-Gadget Edge Substitution Formulas |
| `Defs` | 30 | Definitions and Isomorphism Invariance of Reliability Polynomials |
| `RealRoots` | 49 | Deletion--Contraction, Real Reliability Roots, and Root Sets |
| `Subdivision` | 7 | `P₃`-Subdivision Reliability Identity and Root Correspondence |
| `Substitution` | 25 | Two-Terminal Edge Substitution |

### Loop Invariance, Evaluations, Positivity, Simple Graphs, and Base Formulas

`PaperLib.Combinatorics.Reliability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Reliability/Basic.lean) · 43 public theorems · 6 definitions · 1,297 lines

This module develops loop invariance, endpoint evaluations at `q = 0` and `q = 1`, strict positivity on `[0, 1)` (for `Graph.reliability`) and `(0, 1)` (for `Graph.splitReliability`), the `SimpleGraph` API (`SimpleGraph.reliabilityPoly`, `SimpleGraph.reliability`, `SimpleGraph.splitReliabilityPoly`, `SimpleGraph.splitReliability`), and closed-form reliability polynomials for isolated vertices, parallel bundles `K₂^{‖n}`, `K₂`, `P₃`, and finite trees (building on definitions and isomorphism invariance in `PaperLib.Combinatorics.Reliability.Defs`).

**Main declarations**

- `Graph.Reliability.connected_deleteEdges_iff_of_subset_loops`, `Graph.reliabilityPoly_deleteEdges_of_subset_loops`, `Graph.reliabilityPoly_deleteEdges_singleton_of_isLoopAt`, `Graph.splitReliabilityPoly_deleteEdges_of_subset_loops`, `Graph.splitReliabilityPoly_deleteEdges_singleton_of_isLoopAt`: loop invariance of all-terminal and split reliability polynomials.
- `Graph.Connected.eval_zero_reliabilityPoly`, `Graph.Connected.reliability_zero`, `Graph.eval_one_reliabilityPoly_eq_zero`, `Graph.Connected.eval_one_reliabilityPoly_eq_one_of_subsingleton`, `Graph.eval_zero_splitReliabilityPoly_of_isSplitEdgeSet`, `Graph.eval_zero_splitReliabilityPoly_of_not_isSplitEdgeSet`, `Graph.Connected.eval_zero_splitReliabilityPoly`, `Graph.Connected.splitReliability_zero`, `Graph.eval_one_splitReliabilityPoly_eq_one_of_ncard_eq_two`, `Graph.eval_one_splitReliabilityPoly_eq_zero_of_three_le_ncard`, `Graph.Connected.reliability_pos_of_mem_Ico`, `Graph.reliability_nonneg_of_mem_Icc`, `Graph.Connected.splitReliability_pos_of_mem_Ioo`, `Graph.splitReliability_nonneg_of_mem_Icc`: endpoint evaluations and positivity on `[0, 1]`.
- `SimpleGraph.reliabilityPoly`, `SimpleGraph.reliability`, `SimpleGraph.splitReliabilityPoly`, `SimpleGraph.splitReliability`, `SimpleGraph.reliabilityPoly_eq_sum`, and `SimpleGraph.Iso` invariance lemmas.
- `Graph.reliabilityPoly_noEdge_singleton`, `Graph.reliabilityPoly_banana`, `Graph.splitReliabilityPoly_banana`, `Graph.IsTree.reliabilityPoly`, `Graph.IsTree.reliabilityPoly_eq_one_sub_pow_ncard_vertexSet`, `Graph.IsTree.reliability`, `SimpleGraph.reliabilityPoly_completeGraph_two`, `SimpleGraph.splitReliabilityPoly_completeGraph_two`, `SimpleGraph.reliabilityPoly_pathGraph_three`, `SimpleGraph.splitReliabilityPoly_pathGraph_three`, `SimpleGraph.IsTree.reliabilityPoly`, `SimpleGraph.IsTree.reliabilityPoly_eq_one_sub_pow_ncard_edgeSet`, `SimpleGraph.IsTree.reliability`: closed-form benchmark computations.

**Literature-linked results**

- *theorem, close match* — Establishes loop invariance, endpoint evaluations, deletion-contraction identities, and explicit reliability formulas for trees, paths, and cycles. (43 declarations; Moore & Shannon 1956; Brown & Colbourn 1992; Sokal 2001)

**Sources**: [Welsh 1993](https://doi.org/10.1017/cbo9780511752506), *Complexity: Knots, Colourings and Countings*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Moore & Shannon 1956](https://doi.org/10.1016/0016-0032(56)90559-2), *Reliable circuits using less reliable relays*; [Brown & Colbourn 1992](https://doi.org/10.1137/0405047), *Roots of the Reliability Polynomials*; [Sokal 2001](https://doi.org/10.1017/s0963548300004612), *Bounds on the Complex Zeros of (Di)Chromatic Polynomials and Potts-Model Partition Functions*


### Cycle-Gadget Edge Substitution Formulas

`PaperLib.Combinatorics.Reliability.CycleGadget` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Reliability/CycleGadget.lean) · 6 public theorems · 0 definitions · 439 lines

This module proves the cycle-gadget reliability identity for all-terminal reliability under two-terminal edge substitution `C_m[H(u, v)]` across all `m ≥ 1`: `R(C_m[H(u, v)]; q) = R(H; q) ^ (m - 1) * (R(H; q) + m * S(H; u, v; q))`.

**Main declarations**

- `Graph.Reliability.instFiniteEdgeSetBanana`: edge-set finiteness for finite-edge `Graph.banana` (and `Graph.bouquet`).
- `Graph.reliabilityPoly_bouquet_singleton_edgeSubst`, `Graph.reliability_bouquet_singleton_edgeSubst`: `m = 1` cycle-gadget identity on the single-loop bouquet `K₁^∘[H(u, v)]`.
- `Graph.reliabilityPoly_banana_pair_edgeSubst`, `Graph.reliability_banana_pair_edgeSubst`: `m = 2` cycle-gadget identity on the parallel-pair multigraph `K₂^{‖2}[H(u, v)]`.
- `SimpleGraph.reliabilityPoly_cycleGraph_edgeSubst`, `SimpleGraph.reliability_cycleGraph_edgeSubst`: cycle-gadget reliability identity for `C_m[H(u, v)]` across all `m ≥ 3`.

**Literature-linked results**

- *theorem, close match* — Proves exact reliability polynomial and function substitution identities for single-loop bouquets, two-edge bananas, and cycle graphs under two-terminal gadget replacement. (6 declarations; Royle & Sokal 2004; Brown & Colbourn 1992; Moore & Shannon 1956)

**Sources**: [Welsh 1993](https://doi.org/10.1017/cbo9780511752506), *Complexity: Knots, Colourings and Countings*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Royle & Sokal 2004](https://doi.org/10.1016/j.jctb.2004.03.008), *The Brown-Colbourn conjecture on zeros of reliability polynomials is false*; [Brown & Colbourn 1992](https://doi.org/10.1137/0405047), *Roots of the Reliability Polynomials*; [Moore & Shannon 1956](https://doi.org/10.1016/0016-0032(56)90559-2), *Reliable circuits using less reliable relays*


### Definitions and Isomorphism Invariance of Reliability Polynomials

`PaperLib.Combinatorics.Reliability.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Reliability/Defs.lean) · 30 public theorems · 6 definitions · 589 lines

This module defines the **all-terminal reliability polynomial** (`Graph.reliabilityPoly`) and the **two-terminal split reliability polynomial** (`Graph.splitReliabilityPoly`) on finite-edge multigraphs `Graph α β`, together with their evaluations (`Graph.reliability`, `Graph.splitReliability`) in arbitrary commutative rings and multigraph isomorphism invariance.

**Main declarations**

- `Graph.Reliability.instFiniteEdgeSetOfSimpleGraph`: finiteness of `E(Graph.ofSimpleGraph G)` for `[Finite V]`.
- `Graph.reliabilityPoly`, `Graph.reliabilityPoly_def`, `Graph.reliabilityPoly_eq_sum`, `Graph.reliability`, `Graph.reliability_def`, `Graph.reliability_intCast`, `Graph.reliability_eq_aeval`, `Graph.reliability_eq_sum`, `Graph.reliability_ofReal`, `Graph.continuous_reliability`, `Graph.analyticOnNhd_reliability`: all-terminal reliability polynomial and ring/real/complex evaluation API.
- `Graph.IsSplitEdgeSet`, `Graph.isSplitEdgeSet_def`, `Graph.isSplitEdgeSet_comm`, `Graph.not_isSplitEdgeSet_self`, `Graph.isSplitEdgeSet_iff_forall_reachable_or`: split edge sets and their reachability characterization.
- `Graph.splitReliabilityPoly`, `Graph.splitReliability`, and their full sum, symmetry, cast, continuity, and analyticity API.
- `Graph.Iso.reliabilityPoly_eq`, `Graph.Iso.reliability_eq`, `Graph.Iso.splitReliabilityPoly_eq`, `Graph.Iso.splitReliability_eq`: multigraph isomorphism invariance.

**Literature-linked results**

- *theorem, close match* — Proves state-sum expansions, continuity and complex analyticity of reliability functions, and basic properties of two-terminal split edge sets. (30 declarations; Moore & Shannon 1956; Brown & Colbourn 1992; Sokal 2001)

**Sources**: [Welsh 1993](https://doi.org/10.1017/cbo9780511752506), *Complexity: Knots, Colourings and Countings*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Moore & Shannon 1956](https://doi.org/10.1016/0016-0032(56)90559-2), *Reliable circuits using less reliable relays*; [Brown & Colbourn 1992](https://doi.org/10.1137/0405047), *Roots of the Reliability Polynomials*; [Sokal 2001](https://doi.org/10.1017/s0963548300004612), *Bounds on the Complex Zeros of (Di)Chromatic Polynomials and Potts-Model Partition Functions*


### Deletion--Contraction, Real Reliability Roots, and Root Sets

`PaperLib.Combinatorics.Reliability.RealRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Reliability/RealRoots.lean) · 49 public theorems · 7 definitions · 1,477 lines

Flags: states conjecture(s)

This module develops deletion--contraction recurrences for the all-terminal reliability polynomial on finite-edge multigraphs `Graph α β`, proves the Brown--Colbourn real-root localization theorem and the Brown--DeGagné sign theorem at `q = -1` for simple graphs, and introduces the complex reliability root sets `Graph.reliabilityRootSetMulti` and `SimpleGraph.reliabilityRootSetSimple` together with two canonical open conjectures.

**Main declarations**

- `Graph.Reliability.instFiniteEdgeSetDeleteEdges`, `Graph.Reliability.instFiniteEdgeSetContractEdges`, `Graph.Reliability.finite_vertexSet_of_connected`, `Graph.Reliability.nonloopEdgeSet`, `Graph.Reliability.ncard_vertexSet_le_ncard_nonloopEdgeSet_add_one`: edge finiteness under deletion/contraction, vertex finiteness from connectedness, and the nonloop edge bound `|V(G)| ≤ |E_nl(G)| + 1`.
- `Graph.reliabilityPoly_delete_contract_singleton`, `Graph.reliability_delete_contract_singleton`, `Graph.reliabilityPoly_parallelBundle`, `Graph.reliability_parallelBundle`, `Graph.reliability_neg_one_deleteEdges_pair`: single-edge and parallel-bundle deletion--contraction recurrences and parallel-pair cancellation at `q = -1`.
- `Graph.Connected.reliability_sign_gt_one`, `Graph.Connected.reliability_sign_lt_neg_one`, `Graph.Connected.reliability_real_root_mem`, `SimpleGraph.Connected.reliability_real_root_mem`, `Graph.Connected.reliability_two_ne_zero`: Brown--Colbourn real-root localization in `[-1, 0) ∪ {1}` and nonvanishing at `q = 2`.
- `Graph.Connected.reliability_neg_one_sign_of_simple`, `SimpleGraph.Connected.reliability_neg_one_sign`, `SimpleGraph.Connected.reliability_neg_one_ne_zero`: Brown--DeGagné strict sign theorem and nonvanishing at `q = -1` for connected finite simple graphs.
- `Graph.reliabilityRootSetMulti`, `SimpleGraph.reliabilityRootSetSimple`, `Graph.neg_one_mem_reliabilityRootSetMulti`, `SimpleGraph.neg_one_notMem_reliabilityRootSetSimple`, `SimpleGraph.reliabilityRootSetSimple_ssubset_multi`, `SimpleGraph.one_mem_reliabilityRootSetSimple`, `Graph.two_notMem_reliabilityRootSetMulti`, `Graph.reliabilityRootSetMulti_inter_ofReal_subset`, `SimpleGraph.reliabilityRootSetSimple_inter_ofReal_subset`: root-set API, separation at `-1`, and real-axis localization.
- `SimpleGraph.CompleteGraphReliabilityRootsInUnitDisk`, `SimpleGraph.ReliabilityRootClosureSimpleEqMulti`: canonical open conjecture predicates with complete `n = 1, 2, 3` base cases and conditional closure criterion.

**Literature-linked results**

- *conjecture, close match* — Formulates the open complete-graph specialization of the Brown-Colbourn problem asserting that all complex reliability roots of complete simple graphs lie in the closed unit disk. (1 declaration; Brown & Colbourn 1992; Royle & Sokal 2004; Brown & Mol 2017)
- *conjecture, close match* — Formulates the open density problem asking whether the topological closure of complex reliability roots of connected simple graphs coincides with that of connected multigraphs. (1 declaration; Brown & Colbourn 1992; Royle & Sokal 2004; Brown & Mol 2017)
- *theorem, close match* — Proves multigraph deletion-contraction, parallel-bundle factorizations, Royle-Sokal counterexamples to the multigraph and simple-graph Brown-Colbourn conjecture outside the unit disk, and real-root location bounds. (49 declarations; Brown & Colbourn 1992; Royle & Sokal 2004; Brown & Mol 2017; Sokal 2001)

**Sources**: [Welsh 1993](https://doi.org/10.1017/cbo9780511752506), *Complexity: Knots, Colourings and Countings*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Brown & Colbourn 1992](https://doi.org/10.1137/0405047), *Roots of the Reliability Polynomials*; [Royle & Sokal 2004](https://doi.org/10.1016/j.jctb.2004.03.008), *The Brown-Colbourn conjecture on zeros of reliability polynomials is false*; [Brown & Mol 2017](https://doi.org/10.1016/j.disc.2017.01.024), *On the roots of all-terminal reliability polynomials*; [Sokal 2001](https://doi.org/10.1017/s0963548300004612), *Bounds on the Complex Zeros of (Di)Chromatic Polynomials and Potts-Model Partition Functions*


### `P₃`-Subdivision Reliability Identity and Root Correspondence

`PaperLib.Combinatorics.Reliability.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Reliability/Subdivision.lean) · 7 public theorems · 0 definitions · 278 lines

This module establishes the `P₃`-subdivision identity for all-terminal reliability (`G[P₃]`) and connects `Graph.reliabilityRootSetMulti` and `SimpleGraph.reliabilityRootSetSimple` via `P₃`-subdivision: the Möbius transformation `q₀ ↦ q₀ / (2 - q₀)` maps `Graph.reliabilityRootSetMulti` into `SimpleGraph.reliabilityRootSetSimple`, sending density of `Graph.reliabilityRootSetMulti` in `ℂ` to density of `SimpleGraph.reliabilityRootSetSimple` in `ℂ` and yielding an affirmative resolution of `SimpleGraph.ReliabilityRootClosureSimpleEqMulti`.

**Main declarations**

- `Graph.edgeSubst_pathGraph_three_simple`, `Graph.reliabilityPoly_edgeSubst_pathGraph_three`, `Graph.reliability_edgeSubst_pathGraph_three_eq_sum`, `Graph.reliability_edgeSubst_pathGraph_three`: simplicity and polynomial, commutative-ring, and rational reliability identities for `P₃`-subdivision `G[P₃]`.
- `SimpleGraph.subdivision_mem_reliabilityRootSetSimple_of_mem_multi`: for every `q₀ ∈ Graph.reliabilityRootSetMulti`, `q₀ / (2 - q₀) ∈ SimpleGraph.reliabilityRootSetSimple`.
- `SimpleGraph.closure_reliabilityRootSetSimple_eq_univ_of_closure_multi`: if `closure Graph.reliabilityRootSetMulti = Set.univ`, then `closure SimpleGraph.reliabilityRootSetSimple = Set.univ`.
- `SimpleGraph.reliabilityRootClosureSimpleEqMulti_of_closure_multi_eq_univ`: if `closure Graph.reliabilityRootSetMulti = Set.univ`, then `SimpleGraph.ReliabilityRootClosureSimpleEqMulti`.

**Literature-linked results**

- *theorem, close match* — Proves that two-edge path substitution converts multigraphs into simple graphs while transporting reliability roots via quadratic preimages, reducing simple-graph root-closure density to the multigraph case. (7 declarations; Royle & Sokal 2004; Brown & Mol 2017; Brown & Colbourn 1992)

**Sources**: [Welsh 1993](https://doi.org/10.1017/cbo9780511752506), *Complexity: Knots, Colourings and Countings*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Royle & Sokal 2004](https://doi.org/10.1016/j.jctb.2004.03.008), *The Brown-Colbourn conjecture on zeros of reliability polynomials is false*; [Brown & Mol 2017](https://doi.org/10.1016/j.disc.2017.01.024), *On the roots of all-terminal reliability polynomials*; [Brown & Colbourn 1992](https://doi.org/10.1137/0405047), *Roots of the Reliability Polynomials*


### Two-Terminal Edge Substitution

`PaperLib.Combinatorics.Reliability.Substitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Reliability/Substitution.lean) · 25 public theorems · 3 definitions · 1,140 lines

This module develops **two-terminal edge substitution** `G.edgeSubst H u v src dst hdir` (written `G[H(u, v)]`) on multigraphs, together with simplicity and connectedness characterizations and the polynomial, commutative-ring, and rational edge-substitution formulas for all-terminal reliability. (Cycle-gadget specializations `C_m[H(u, v)]` for all `m ≥ 1` and the `P₃`-subdivision identity `G[P₃]` live in `PaperLib.Combinatorics.Reliability.CycleGadget` and `PaperLib.Combinatorics.Reliability.Subdivision`.)

**Main declarations**

- `Graph.Simple.toSimpleGraph_reliabilityPoly_eq`, `Graph.Simple.toSimpleGraph_reliability_eq`: agreement of `G.toSimpleGraph` and `G` reliability for simple multigraphs.
- `Graph.Reliability.exists_endpoints_of_nonempty`: existence of edge-endpoint choices on multigraphs with a nonempty actual vertex set.
- `Graph.edgeSubstAttach`, `Graph.edgeSubst`, `Graph.instFiniteEdgeSetEdgeSubst`, `Graph.instFiniteVertexSetEdgeSubst`: two-terminal edge substitution `G[H(u, v)]`, its evaluation/simplification lemmas, and finiteness instances.
- `Graph.edgeSubst_loopless`, `Graph.edgeSubst_simple`, `Graph.edgeSubst_connected`, `Graph.edgeSubst_connected_iff`, `Graph.edgeSubst_connected_iff_of_two_le_ncard`, `Graph.edgeSubst_bouquet_noEdge_connected`: preservation and characterization of looplessness, simplicity, and connectedness under two-terminal edge substitution.
- `Graph.reliabilityPoly_edgeSubst`, `Graph.reliabilityPoly_edgeSubst_eq_sum`, `Graph.reliability_edgeSubst_eq_sum`, `Graph.reliability_edgeSubst_of_mul_eq`, `Graph.reliability_edgeSubst_of_isUnit`, `Graph.reliability_edgeSubst`: polynomial, commutative-ring, and rational edge-substitution identities.

**Literature-linked results**

- *theorem, close match* — Proves the composition formula expressing the all-terminal reliability polynomial of a uniform two-terminal edge substitution in terms of the base reliability polynomial and gadget reliability and split reliability polynomials. (25 declarations; Moore & Shannon 1956; Royle & Sokal 2004; Sokal 2001)

**Sources**: [Welsh 1993](https://doi.org/10.1017/cbo9780511752506), *Complexity: Knots, Colourings and Countings*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Moore & Shannon 1956](https://doi.org/10.1016/0016-0032(56)90559-2), *Reliable circuits using less reliable relays*; [Royle & Sokal 2004](https://doi.org/10.1016/j.jctb.2004.03.008), *The Brown-Colbourn conjecture on zeros of reliability polynomials is false*; [Sokal 2001](https://doi.org/10.1017/s0963548300004612), *Bounds on the Complex Zeros of (Di)Chromatic Polynomials and Potts-Model Partition Functions*


