# Interval Edge Coloring

Area `PaperLib.Combinatorics.IntervalEdgeColoring` of DeepMind's PaperLib: 13 modules, 345 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Interval Edge Colorings, Incident Extrema, and the Asratian--Kamalian Theorem |
| `BipartiteSmallPart` | 1 | Interval Colorability of Bipartite Graphs with One Small Part |
| `CompleteBipartite` | 52 | Spectral Edges and Kamalian's Complete Bipartite Interval-Coloring Theorem |
| `CompleteEven` | 12 | Paired-Spectrum Interval Edge Colorings of Even Complete Graphs |
| `CycleGraph` | 13 | Cycle Graph Interval Edge Colorings and Benchmarks |
| `Deficiency` | 26 | Deficiency of Finite Simple Graphs for Interval Edge-Colorings |
| `Forests` | 1 | Interval Edge Colorings of Forests |
| `Impropriety` | 59 | Interval Coloring Impropriety and Structural Reductions |
| `ImproprietyBounds` | 12 | Impropriety Bounds for Complete Multipartite Graphs, Wheels, and Open Conjectures |
| `ImproprietyPillar` | 6 | Casselgren--Petrosyan's $\Delta \le 5$ Theorem for Interval Coloring Impropriety |
| `RegularParity` | 54 | Order-Connected Parity, Normalized Bounds, and Regular Compression |
| `Thickness/Basic` | 25 | Interval Thickness, Pendant Insertion, Forest Colorability, and Disjoint Unions |
| `Thickness/ExtremalBound` | 7 | The Asratian–Casselgren–Petrosyan Bound on Interval Thickness |

### Interval Edge Colorings, Incident Extrema, and the Asratian--Kamalian Theorem

`PaperLib.Combinatorics.IntervalEdgeColoring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/Basic.lean) · 77 public theorems · 8 definitions · 912 lines

Flags: 4 formalization caveats

Foundational definitions and structural properties for interval edge colorings (consecutive edge colorings) of simple graphs (`SimpleGraph V`), built on `SimpleGraph.EdgeLabeling`, `SimpleGraph.EdgeLabeling.incidentColorSet`, `SimpleGraph.IsProperEdgeColoring`, and `SimpleGraph.lineGraph`.

**Main declarations**

- `SimpleGraph.EdgeLabeling.minIncidentColor`, `SimpleGraph.EdgeLabeling.maxIncidentColor`: incident spectrum extrema `sInf (C.incidentColorSet v)` and `sSup (C.incidentColorSet v)`, with vanishing lemmas at isolated vertices, membership and order bounds on incident edges, additive shift equivariance (`minIncidentColor_compRight_add`, `maxIncidentColor_compRight_add`), and graph-isomorphism pullback invariance (`minIncidentColor_pullback_iso`, `maxIncidentColor_pullback_iso`).
- `SimpleGraph.IsIntervalEdgeColoring`, `SimpleGraph.IsNormalizedIntervalEdgeColoring`: general and `1`-based (`Set.Ico 1 (1 + t)`) interval `t`-colorings, with the degree-spectrum identities `IsIntervalEdgeColoring.ncard_incidentColorSet_eq_degree`, `IsIntervalEdgeColoring.incidentColorSet_eq_Icc`, and `IsIntervalEdgeColoring.maxIncidentColor_add_one_eq`, shift normalization (`IsIntervalEdgeColoring.compRight_add`, `IsIntervalEdgeColoring.exists_isNormalizedIntervalEdgeColoring`, `SimpleGraph.exists_isNormalizedIntervalEdgeColoring_iff`), and isomorphism pullback transport.
- `SimpleGraph.intervalColorableSet`, `SimpleGraph.IsIntervalColorable`, `SimpleGraph.minIntervalColors`, `SimpleGraph.maxIntervalColors`: interval colorability and the minimum and maximum palette-span invariants `w(G)` and `W(G)`, edge-count upper bound `IsIntervalEdgeColoring.le_ncard_edgeSet`, attainment of `w(G)` and `W(G)` by normalized interval colorings, and graph-isomorphism invariance (`Iso.isIntervalColorable_iff`, `Iso.minIntervalColors_eq`, `Iso.maxIntervalColors_eq`).
- `SimpleGraph.IsIntervalColorable.chromaticNumber_lineGraph_eq_maxDegree`, `IsRegularOfDegree.isIntervalColorable_iff_chromaticNumber_lineGraph_eq_maxDegree`: the Asratian--Kamalian theorem that every finite interval-colorable simple graph is Class 1 (`χ'(G) = Δ(G)`), and that a nonempty `r`-regular graph with `0 < r` is interval colorable if and only if `χ'(G) = Δ(G)`.
- Benchmark and sharpness witnesses on `K₂`, `K₃`, and `⊥ : SimpleGraph (Fin 2)`: `SimpleGraph.isIntervalColorable_top_fin_two`, `SimpleGraph.minIntervalColors_top_fin_two`, `SimpleGraph.maxIntervalColors_top_fin_two`, `SimpleGraph.not_isIntervalColorable_top_fin_three`, `SimpleGraph.not_isIntervalColorable_bot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Foundational properties of interval edge colorings and Asratian–Kamalian's regular-graph and triangle-free characterizations. (77 declarations; Asratian & Kamalian 1994; Giaro, Kubale & Małafiejski 1999; Petrosyan 2010; Kubale 1993)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Asratian & Kamalian 1994](https://doi.org/10.1006/jctb.1994.1053), *Investigation on Interval Edge-Colorings of Graphs*; [Giaro, Kubale & Małafiejski 1999](https://doi.org/10.1016/s0166-218x(99)00021-9), *On the deficiency of bipartite graphs*; [Petrosyan 2010](https://doi.org/10.1016/j.disc.2010.02.001), *Interval edge-colorings of complete graphs and n-dimensional cubes*; [Kubale 1993](https://doi.org/10.1016/0012-365x(93)90546-6), *Interval edge coloring of a graph with forbidden colors*


### Interval Colorability of Bipartite Graphs with One Small Part

`PaperLib.Combinatorics.IntervalEdgeColoring.BipartiteSmallPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/BipartiteSmallPart.lean) · 1 public theorems · 8 definitions · 872 lines

This module proves that every nonempty finite bipartite simple graph with at least one part of cardinality at most `3` admits an interval edge coloring (`SimpleGraph.isIntervalColorable_of_isBipartiteWith_card_le_three`).

**Main declarations**

- `SimpleGraph.isIntervalColorable_of_isBipartiteWith_card_le_three`: interval colorability of every nonempty finite bipartite graph with one part of cardinality at most `3`.

**Literature-linked results**

- *theorem, exact match* — Proof that every finite bipartite graph with a part of size at most 3 is interval edge-colorable. (1 declaration; Grzesik & Khachatrian 2014; Asratian & Casselgren 2007; Casselgren & Toft 2015)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Grzesik & Khachatrian 2014](https://doi.org/10.1016/j.dam.2014.04.003), *Interval edge-colorings of K1,m,n*; [Asratian & Casselgren 2007](https://doi.org/10.1016/j.disc.2006.11.001), *On interval edge colorings of (α, β)-biregular bipartite graphs*; [Casselgren & Toft 2015](https://doi.org/10.1002/jgt.21841), *On Interval Edge Colorings of Biregular Bipartite Graphs With Small Vertex Degrees*


### Spectral Edges and Kamalian's Complete Bipartite Interval-Coloring Theorem

`PaperLib.Combinatorics.IntervalEdgeColoring.CompleteBipartite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/CompleteBipartite.lean) · 52 public theorems · 15 definitions · 1,482 lines

Flags: 3 formalization caveats

This module develops continuous nonnegative integer sequences, lower and upper spectral edges of `ℕ`-valued graph edge labelings, the prescribed lower-spectral-edge construction on balanced complete bipartite graphs `K_{n,n}`, and Kamalian's complete determination of the interval-coloring spectrum of every finite complete bipartite graph `K_{m,n}` (`completeBipartiteGraph U V`).

**Main declarations**

- `List.seqMin`, `List.seqMax`, `List.seqShift`, `List.IsOrderedSeq`, `List.IsContinuousSeq`: extrema, additive shifts, and order-connectedness of nonempty nondecreasing natural-number lists, with `List.IsContinuousSeq.sub_add_one_le_length`, `List.isContinuousSeq_replicate`, and positive and negative benchmark witnesses (`List.not_isContinuousSeq_one_one_two_two_four`, `List.isContinuousSeq_two_two_three_four_four`).
- `SimpleGraph.EdgeLabeling.lowerSpectralEdge`, `SimpleGraph.EdgeLabeling.upperSpectralEdge`: sorted multisets of minimum and maximum incident colors across a vertex `Finset`, with length, sortedness, membership, isomorphism-pullback invariance (`lowerSpectralEdge_univ_pullback_iso`, `upperSpectralEdge_univ_pullback_iso`), and normalized global maximum identity `seqMax_upperSpectralEdge_univ_eq`.
- `SimpleGraph.exists_isIntervalEdgeColoring_completeBipartiteGraph_lse_eq`: every continuous sequence `L` of length `n` is realized simultaneously as the lower spectral edge of both parts of `completeBipartiteGraph U V` (`|U| = |V| = n`) under an interval `(L.seqMax - L.seqMin + n)`-coloring, accompanied by `SimpleGraph.IsIntervalEdgeColoring.range_eq_Ico_of_lowerSpectralEdge_inl_eq`.
- `SimpleGraph.completeBipartiteMaxColoring`, `SimpleGraph.isNormalizedIntervalEdgeColoring_completeBipartiteMaxColoring`, `SimpleGraph.isContinuousSeq_upperSpectralEdge_completeBipartiteMaxColoring`, `SimpleGraph.seqMax_upperSpectralEdge_completeBipartiteMaxColoring`: explicit `(m + n - 1)`-color interval edge coloring of `K_{m,n}` with continuous upper spectral edge.
- `SimpleGraph.isIntervalColorable_completeBipartiteGraph`, `SimpleGraph.maxIntervalColors_completeBipartiteGraph`, `SimpleGraph.minIntervalColors_completeBipartiteGraph`, `SimpleGraph.exists_isNormalizedIntervalEdgeColoring_completeBipartiteGraph_of_bounds`, `SimpleGraph.exists_isIntervalEdgeColoring_completeBipartiteGraph_of_bounds`, `SimpleGraph.exists_isIntervalEdgeColoring_completeBipartiteGraph_iff`: Kamalian's theorem that `K_{m,n}` (`m, n ≥ 1`) admits an interval `t`-coloring if and only if `m + n - gcd(m, n) ≤ t ≤ m + n - 1`, so `w(K_{m,n}) = m + n - gcd(m, n)` and `W(K_{m,n}) = m + n - 1`.

**Literature-linked results**

- *theorem, exact match* — Kamalian's theorem determining the exact interval-coloring palette spectrum t ∈ [m + n - gcd(m, n), m + n - 1] for K_{m,n}. (52 declarations; Asratian & Kamalian 1994; Asratian & Casselgren 2007)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Asratian & Kamalian 1994](https://doi.org/10.1006/jctb.1994.1053), *Investigation on Interval Edge-Colorings of Graphs*; [Asratian & Casselgren 2007](https://doi.org/10.1016/j.disc.2006.11.001), *On interval edge colorings of (α, β)-biregular bipartite graphs*


### Paired-Spectrum Interval Edge Colorings of Even Complete Graphs

`PaperLib.Combinatorics.IntervalEdgeColoring.CompleteEven` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/CompleteEven.lean) · 12 public theorems · 8 definitions · 670 lines

Petrosyan's paired-spectrum interval `(3n - 2)`-coloring theorem for complete graphs of even order `K_{2n}` (`completeGraph W` with `Fintype.card W = 2 * n`, `0 < n`), together with exact minimum span `w(K_{2n}) = 2n - 1`, lower bound `3n - 2 ≤ W(K_{2n})` on the maximum span, and concrete evaluations on `Fin 2` and `Fin 4` (including `W(K₄) = 4`).

**Main declarations**

- `SimpleGraph.exists_twinEquiv_isNormalizedIntervalEdgeColoring_completeGraph_even`: explicit twin-bijection form of Petrosyan's theorem on `completeGraph W` (`|W| = 2n`, `0 < n`), producing a normalized `1`-based interval `(3n - 2)`-coloring `α` and an equivalence `e : Fin n × Bool ≃ W` with `α.incidentColorSet (e (i, b)) = Set.Icc (i + 1) (i + (2n - 1))`, `α.minIncidentColor (e (i, b)) = i + 1`, and `α.maxIncidentColor (e (i, b)) = i + (2n - 1)`.
- `SimpleGraph.exists_isNormalizedIntervalEdgeColoring_completeGraph_even`, `SimpleGraph.exists_isIntervalEdgeColoring_completeGraph_even`: Petrosyan's theorem with duplicate-paired minimum incident colors across `i ∈ Set.Icc 1 n`.
- `SimpleGraph.isIntervalColorable_completeGraph_even`, `SimpleGraph.minIntervalColors_completeGraph_even`, `SimpleGraph.three_mul_sub_two_le_maxIntervalColors_completeGraph_even`: interval colorability, `w(K_{2n}) = 2n - 1`, and `3n - 2 ≤ W(K_{2n})` for even complete graphs.
- `SimpleGraph.exists_isNormalizedIntervalEdgeColoring_completeGraph_fin_two`, `SimpleGraph.exists_isNormalizedIntervalEdgeColoring_completeGraph_fin_four`, `SimpleGraph.isIntervalColorable_completeGraph_fin_four`, `SimpleGraph.minIntervalColors_completeGraph_fin_four`, `SimpleGraph.maxIntervalColors_completeGraph_card_four`, `SimpleGraph.maxIntervalColors_completeGraph_fin_four`: concrete witnesses on `K₂` and `K₄`.

**Literature-linked results**

- *theorem, exact match* — Petrosyan's paired-spectrum construction for K_{2n}, exact minimum span w(K_{2n}), lower bound on W(K_{2n}), and Fin 2 / Fin 4 witnesses. (12 declarations; Khachatrian & Petrosyan 2016; Petrosyan 2010)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Khachatrian & Petrosyan 2016](https://doi.org/10.1016/j.disc.2016.04.002), *Interval edge-colorings of complete graphs*; [Petrosyan 2010](https://doi.org/10.1016/j.disc.2010.02.001), *Interval edge-colorings of complete graphs and n-dimensional cubes*


### Cycle Graph Interval Edge Colorings and Benchmarks

`PaperLib.Combinatorics.IntervalEdgeColoring.CycleGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/CycleGraph.lean) · 13 public theorems · 1 definitions · 252 lines

Complete classification of interval edge colorability and minimum palette span `w(C_n)` for cycle graphs `SimpleGraph.cycleGraph n`, together with concrete benchmarks on `K₂`, `C₄`, and `K₃`.

**Main declarations**

- `SimpleGraph.not_isIntervalColorable_cycleGraph_odd`: no odd cycle `cycleGraph (2 * k + 1)` is interval colorable.
- `SimpleGraph.exists_isNormalizedIntervalEdgeColoring_cycleGraph_even`, `SimpleGraph.exists_isIntervalEdgeColoring_cycleGraph_even`, `SimpleGraph.isIntervalColorable_cycleGraph_even`, `SimpleGraph.minIntervalColors_cycleGraph_even`: explicit alternating `2`-colorings and `w(C_{2k}) = 2` for `2 ≤ k`.
- `SimpleGraph.isNormalizedIntervalEdgeColoring_completeGraph_fin_two`, `SimpleGraph.isIntervalEdgeColoring_completeGraph_fin_two`, `SimpleGraph.isIntervalColorable_completeGraph_fin_two`, `SimpleGraph.minIntervalColors_completeGraph_fin_two`: explicit `1`-coloring and `w(K₂) = 1`.
- `SimpleGraph.isIntervalColorable_cycleGraph_iff`: `(cycleGraph n).IsIntervalColorable ↔ 2 ≤ n ∧ Even n`.
- `SimpleGraph.isIntervalColorable_cycleGraph_four`, `SimpleGraph.minIntervalColors_cycleGraph_four`, `SimpleGraph.not_isIntervalColorable_completeGraph_fin_three`.

**Literature-linked results**

- *theorem, close match* — Characterization of interval edge colorability for even vs. odd cycle graphs C_n and K₂, C₄, K₃ benchmarks. (13 declarations; Asratian & Kamalian 1994; Petrosyan 2010)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Asratian & Kamalian 1994](https://doi.org/10.1006/jctb.1994.1053), *Investigation on Interval Edge-Colorings of Graphs*; [Petrosyan 2010](https://doi.org/10.1016/j.disc.2010.02.001), *Interval edge-colorings of complete graphs and n-dimensional cubes*


### Deficiency of Finite Simple Graphs for Interval Edge-Colorings

`PaperLib.Combinatorics.IntervalEdgeColoring.Deficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/Deficiency.lean) · 26 public theorems · 4 definitions · 1,047 lines

Flags: 2 formalization caveats

This module develops the deficiency invariant `SimpleGraph.deficiency` of finite simple graphs (Giaro–Kubale–Małafiejski) directly on top of `PaperLib.Combinatorics.IntervalEdgeColoring.Basic` (`SimpleGraph.EdgeLabeling.incidentColorSet`, `SimpleGraph.IsIntervalEdgeColoring`, and `SimpleGraph.IsIntervalColorable`).

**Main declarations**

- `SimpleGraph.setDeficiency`: the deficiency `sSup S - sInf S + 1 - S.ncard` of a finite nonempty set `S : Set ℕ` (and `0` otherwise), with `setDeficiency_empty`, `setDeficiency_Icc`, `setDeficiency_eq_zero_iff_ordConnected`, `setDeficiency_image_add`, `setDeficiency_union_Icc_above`, and `setDeficiency_Icc_union_Icc`.
- `SimpleGraph.EdgeLabeling.vertexDeficiency`, `SimpleGraph.EdgeLabeling.coloringDeficiency`, and `SimpleGraph.deficiency`: vertex deficiency, proper-coloring deficiency, and minimum graph deficiency `def(G)`, with `deficiency_le_coloringDeficiency`, `exists_isProperEdgeColoring_coloringDeficiency_eq`, `deficiency_congr`, and the zero-deficiency characterization `deficiency_eq_zero_iff_bot_or_isIntervalColorable` / `deficiency_eq_zero_iff_isIntervalColorable_of_ne_bot`.
- `SimpleGraph.not_isIntervalColorable_of_dvd_degree_not_dvd_edgeCard`: the divisibility obstruction (Casselgren–Khachatrian–Petrosyan): if `d ∣ G.degree v` for all `v` and `¬ d ∣ G.edgeFinset.card`, then `¬ G.IsIntervalColorable`.
- `SimpleGraph.odd_card_deficiency_lower_bound`: the odd-order lower bound (Borowiecka-Olszewska–Drgas-Burchardt–Hałuszczak): if `Odd (Fintype.card V)`, then `2 * G.edgeFinset.card ≤ (Fintype.card V - 1) * G.maxDegree + 2 * G.deficiency`.
- Concrete non-vacuity and sharpness witnesses on `K₂`, `K₃`, and `K₂,₂`: `deficiency_completeGraph_fin_two`, `deficiency_completeGraph_fin_three`, and `deficiency_completeEquipartiteGraph_two_two`.

**Literature-linked results**

- *theorem, exact match* — Zero-deficiency equivalence with interval colorability, additive shift invariance, and bipartite/cycle deficiency evaluations. (26 declarations; Giaro, Kubale & Małafiejski 1999; Casselgren & Petrosyan 2021)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Giaro, Kubale & Małafiejski 1999](https://doi.org/10.1016/s0166-218x(99)00021-9), *On the deficiency of bipartite graphs*; [Casselgren & Petrosyan 2021](https://doi.org/10.1016/j.dam.2021.08.038), *Improper interval edge colorings of graphs*


### Interval Edge Colorings of Forests

`PaperLib.Combinatorics.IntervalEdgeColoring.Forests` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/Forests.lean) · 1 public theorems · 0 definitions · 377 lines

Proof of Kamalian's theorem (1989) that every finite nonempty forest admits an interval edge coloring, via induction on the number of edges and greedy extension at a degree-`1` leaf.

**Main declarations**

- `SimpleGraph.IsAcyclic.isIntervalColorable_of_ne_bot`: every nonempty finite acyclic simple graph (forest) is interval colorable (`G.IsIntervalColorable`).

**Literature-linked results**

- *theorem, exact match* — Interval edge-colorability of all nonempty finite acyclic graphs (forests) via leaf peeling. (1 declaration; Asratian & Kamalian 1994; Asratian & Casselgren 2007)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Asratian & Kamalian 1994](https://doi.org/10.1006/jctb.1994.1053), *Investigation on Interval Edge-Colorings of Graphs*; [Asratian & Casselgren 2007](https://doi.org/10.1016/j.disc.2006.11.001), *On interval edge colorings of (α, β)-biregular bipartite graphs*


### Interval Coloring Impropriety and Structural Reductions

`PaperLib.Combinatorics.IntervalEdgeColoring.Impropriety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/Impropriety.lean) · 59 public theorems · 4 definitions · 1,163 lines

Flags: 1 formalization caveat

Foundational definitions and structural properties for improper interval edge colorings and the interval coloring impropriety invariant `μ_int(G)` of simple graphs (`SimpleGraph V`), extending `PaperLib.Combinatorics.IntervalEdgeColoring.Basic`.

**Main declarations**

- `SimpleGraph.EdgeLabeling.incidentColorNeighbors`: set of neighbors `u` of `v` whose incident edge `{v, u}` carries color `c`, with membership, finiteness, shift, and isomorphism transfer lemmas.
- `SimpleGraph.IsImproperIntervalColoring`, `SimpleGraph.improperIntervalColorableSet`, `SimpleGraph.intervalColoringImpropriety`: predicate, admissible impropriety set, minimum impropriety `μ_int(G)`, attainment, characterization, `ℕ`-shift, `ℤ`-to-`ℕ` shift, isomorphism invariance, `⊥` characterization, and the degree upper bound `μ_int(G) ≤ Δ(G)`.
- `SimpleGraph.IsImproperIntervalColoring.isIntervalColorable_of_le_one`, `SimpleGraph.intervalColoringImpropriety_eq_one_iff`: equivalence between `μ_int(G) = 1` and `G.IsIntervalColorable` on finite graphs via component-wise interval shifts.
- `SimpleGraph.intervalColoringImpropriety_sum`, `SimpleGraph.intervalColoringImpropriety_le_max_of_separation`: exact formula on disjoint sums and the cut-vertex gluing bound across `1`-vertex separations.
- `SimpleGraph.IsAcyclic.intervalColoringImpropriety_le_one`, `SimpleGraph.IsAcyclic.intervalColoringImpropriety_eq_one_of_ne_bot`: Kamalian's theorem that every finite forest has impropriety at most `1` (`1` when nonempty).
- `SimpleGraph.IsRegularOfDegree.intervalColoringImpropriety_eq_one`, `SimpleGraph.IsRegularOfDegree.intervalColoringImpropriety_eq_two`, `SimpleGraph.IsRegularOfDegree.intervalColoringImpropriety_le_two`, `SimpleGraph.intervalColoringImpropriety_le_two_of_maxDegree_le_three`: Casselgren--Petrosyan classification `μ_int(G) = i` for regular graphs of Class `i ∈ {1, 2}`, plus `Δ(G) ≤ 3` bound.
- Benchmark witnesses on `K₂`, `K₃`, and `⊥ : SimpleGraph (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Isomorphism invariance, vanishing characterization (μ_int = 0 ↔ interval colorable), and upper bounds for k-improper interval colorings. (59 declarations; Casselgren & Petrosyan 2021; Giaro, Kubale & Małafiejski 1999)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Casselgren & Petrosyan 2021](https://doi.org/10.1016/j.dam.2021.08.038), *Improper interval edge colorings of graphs*; [Giaro, Kubale & Małafiejski 1999](https://doi.org/10.1016/s0166-218x(99)00021-9), *On the deficiency of bipartite graphs*


### Impropriety Bounds for Complete Multipartite Graphs, Wheels, and Open Conjectures

`PaperLib.Combinatorics.IntervalEdgeColoring.ImproprietyBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/ImproprietyBounds.lean) · 12 public theorems · 10 definitions · 1,205 lines

Flags: states conjecture(s)

Upper bounds, exact classifications, and canonical open conjectures for the interval coloring impropriety `SimpleGraph.intervalColoringImpropriety` (`μ_int(G)`) of finite simple graphs (Casselgren and Petrosyan, 2021).

**Main declarations**

- `SimpleGraph.intervalColoringImpropriety_completeMultipartiteGraph_le`, `SimpleGraph.intervalColoringImpropriety_completeMultipartiteGraphFin_le`: `μ_int(K_{V₁,…,V_r}) ≤ (r + 1) / 2`.
- `SimpleGraph.intervalColoringImpropriety_wheelGraph_le_two`, `SimpleGraph.isIntervalColorable_wheelGraph_iff`, `SimpleGraph.intervalColoringImpropriety_wheelGraph_eq_one_iff`, `SimpleGraph.intervalColoringImpropriety_wheelGraph_eq_two`: `μ_int(W_k) ≤ 2` and `W_k` is interval colorable (`μ_int = 1`) iff `k ∈ {3, 6, 9}` (`k ≥ 3`).
- Canonical open conjectures: `SimpleGraph.MultipartiteImproperIntervalConjecture`, `SimpleGraph.TwoTreeImproperIntervalConjecture`, `SimpleGraph.OuterplanarImproperIntervalConjecture` (with `_def` and `_iff` lemmas).

**Literature-linked results**

- *conjecture, exact match* — Casselgren–Petrosyan conjecture bounding μ_int on complete multipartite graphs. (1 declaration; Casselgren & Petrosyan 2021)
- *conjecture, exact match* — Casselgren–Petrosyan conjecture asserting 2-trees have interval coloring impropriety at most 1. (1 declaration; Casselgren & Petrosyan 2021)
- *conjecture, exact match* — Casselgren–Petrosyan conjecture asserting outerplanar graphs have interval coloring impropriety at most 1. (1 declaration; Casselgren & Petrosyan 2021)
- *theorem, exact match* — Upper bounds and exact evaluations of μ_int on complete multipartite graphs and wheel graphs. (12 declarations; Casselgren & Petrosyan 2021)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Casselgren & Petrosyan 2021](https://doi.org/10.1016/j.dam.2021.08.038), *Improper interval edge colorings of graphs*


### Casselgren--Petrosyan's $\Delta \le 5$ Theorem for Interval Coloring Impropriety

`PaperLib.Combinatorics.IntervalEdgeColoring.ImproprietyPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/ImproprietyPillar.lean) · 6 public theorems · 0 definitions · 437 lines

Formalizes the Casselgren--Petrosyan (2021) theorem establishing $\mu_{\mathrm{int}}(G) \le 2$ for all finite simple graphs of maximum degree at most $5$, together with small-degree base cases, sharpness counterexamples when $\Delta \le 5$ is dropped, and maximum-degree and existence corollaries on canonical `SimpleGraph` carriers.

**Main results**

- **Base-case and sharpness theorems**:
- `SimpleGraph.intervalColoringImpropriety_completeGraph_fin_five`: exact value `(completeGraph (Fin 5)).intervalColoringImpropriety = 2` (regular of degree `4 ≤ 5`, Class `2`).
- `SimpleGraph.not_intervalColoringImpropriety_le_two_of_drop_maxDegree_le_five`: explicit `58`-vertex bipartite graph with `5 < G.maxDegree` and `3 ≤ G.intervalColoringImpropriety`, proving that the bound `μ_int(G) ≤ 2` fails once `Δ(G) ≤ 5` is dropped.
- **Casselgren--Petrosyan theorem**:
- `SimpleGraph.intervalColoringImpropriety_le_two_of_forall_ncard_neighborSet_le_five`: C. J. Casselgren and P. A. Petrosyan, *Improper interval edge colorings of graphs*, *Discrete Applied Mathematics* **305** (2021), 164--178, Theorem 1.
- **Degree and existence corollaries**:
- `SimpleGraph.intervalColoringImpropriety_le_two_of_maxDegree_le_five`,
- `SimpleGraph.intervalColoringImpropriety_le_two_of_forall_degree_le_five`,
- `SimpleGraph.exists_isImproperIntervalColoring_two_of_maxDegree_le_five`.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof that μ_int(G) ≤ 2 whenever Δ(G) ≤ 5, small-degree base cases, and counterexamples when Δ ≤ 5 fails. (6 declarations; Casselgren & Petrosyan 2021)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Casselgren & Petrosyan 2021](https://doi.org/10.1016/j.dam.2021.08.038), *Improper interval edge colorings of graphs*


### Order-Connected Parity, Normalized Bounds, and Regular Compression

`PaperLib.Combinatorics.IntervalEdgeColoring.RegularParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/RegularParity.lean) · 54 public theorems · 0 definitions · 682 lines

Complements `PaperLib.Combinatorics.IntervalEdgeColoring.Basic` with:

1. Finite order-connected integer-interval characterizations and even/odd parity splitting on `Set ℕ` (`Set.Finite.ordConnected_iff_eq_Icc_sInf_sSup`, `Set.OrdConnected.ncard_even_of_ncard_eq_two_mul`, `Set.OrdConnected.even_iff_odd_of_ncard_eq_two`, `Set.OrdConnected.ncard_even_of_ncard_eq_four`).
2. Normalized (`IsNormalizedIntervalEdgeColoring`) `ofSym2` constructors, incident-interval bounds, degree and maximum-degree lower bounds, and `SimpleGraph.Iso` invariance helpers.
3. Ubiquitous-color and parity `1`-factor theorems, middle-color `2` parity for normalized interval `3`-colorings, `2`-regular parity obstructions, and modulo-`r` compression for locally finite `r`-regular graphs (`IsIntervalColorable.minIntervalColors_eq_of_isRegularOfDegree`, `IsIntervalColorable.even_card_of_isRegularOfDegree`).

**Main declarations**

- `Set.ordConnected_image_natCast_int`, `Set.ordConnected_image_ofNat`, `Set.Finite.ordConnected_iff_eq_Icc_sInf_sSup`, `Set.OrdConnected.eq_Icc_sInf_sSup`, `Set.Finite.ordConnected_iff_exists_Icc`, `Set.OrdConnected.sSup_sub_sInf_add_one_eq_ncard`, `Set.OrdConnected.eq_Icc_sInf_ncard`, `Set.OrdConnected.ncard_even_of_ncard_eq_two_mul`, `Set.OrdConnected.ncard_odd_of_ncard_eq_two_mul`, `Set.OrdConnected.ncard_even_of_ncard_eq_two`, `Set.OrdConnected.ncard_odd_of_ncard_eq_two`, `Set.OrdConnected.existsUnique_even_of_ncard_eq_two`, `Set.OrdConnected.existsUnique_odd_of_ncard_eq_two`, `Set.OrdConnected.even_iff_not_even_of_ncard_eq_two`, `Set.OrdConnected.even_iff_odd_of_ncard_eq_two`, `Set.OrdConnected.ncard_even_of_ncard_eq_four`, `Set.OrdConnected.ncard_odd_of_ncard_eq_four`.
- `SimpleGraph.EdgeLabeling.incidentColorSet_ofSym2`, `SimpleGraph.isNormalizedIntervalEdgeColoring_ofSym2_iff`, `SimpleGraph.IsNormalizedIntervalEdgeColoring.ofSym2`, `SimpleGraph.IsNormalizedIntervalEdgeColoring.exists_incidentColorSet_eq_Icc`, `SimpleGraph.IsIntervalEdgeColoring.exists_incidentColorSet_eq_Icc`, `SimpleGraph.IsIntervalEdgeColoring.degree_le`, `SimpleGraph.IsIntervalEdgeColoring.maxDegree_le`, `SimpleGraph.IsIntervalEdgeColoring.minIntervalColors_eq_maxDegree`, `SimpleGraph.IsIntervalColorable.maxDegree_le_minIntervalColors`, `SimpleGraph.Iso.isIntervalEdgeColoring_iff`, `SimpleGraph.Iso.isNormalizedIntervalEdgeColoring_iff`.
- `SimpleGraph.IsProperEdgeColoring.exists_isOneFactor_of_forall_mem_incidentColorSet`, `SimpleGraph.IsNormalizedIntervalEdgeColoring.two_mem_incidentColorSet_of_two_le_degree`, `SimpleGraph.IsNormalizedIntervalEdgeColoring.even_card_of_three_of_forall_two_le_degree`, `SimpleGraph.IsIntervalColorable.even_card_of_isRegularOfDegree_two`, `SimpleGraph.IsIntervalEdgeColoring.mod_isNormalizedIntervalEdgeColoring_of_isRegularOfDegree`, `SimpleGraph.IsIntervalColorable.minIntervalColors_eq_of_isRegularOfDegree`, `SimpleGraph.IsIntervalColorable.even_card_of_isRegularOfDegree`.

**Literature-linked results**

- *theorem, related* — Characterization of finite order-connected sets of ℕ as closed intervals [sInf, sSup] and parity-compression lemmas for regular interval colorings. (54 declarations; Asratian & Kamalian 1994; Asratian, Casselgren & Petrosyan 2018; Casselgren & Toft 2015)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Asratian & Kamalian 1994](https://doi.org/10.1006/jctb.1994.1053), *Investigation on Interval Edge-Colorings of Graphs*; [Asratian, Casselgren & Petrosyan 2018](https://doi.org/10.1002/jgt.22154), *Some results on cyclic interval edge colorings of graphs*; [Casselgren & Toft 2015](https://doi.org/10.1002/jgt.21841), *On Interval Edge Colorings of Biregular Bipartite Graphs With Small Vertex Degrees*


### Interval Thickness, Pendant Insertion, Forest Colorability, and Disjoint Unions

`PaperLib.Combinatorics.IntervalEdgeColoring.Thickness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/Thickness/Basic.lean) · 25 public theorems · 2 definitions · 889 lines

Flags: 2 formalization caveats

This module introduces the **interval thickness** `SimpleGraph.intervalThickness` (`θ(G)`) and extremal function `SimpleGraph.maxIntervalThickness` (`Θ(n)`) of finite simple graphs, and establishes pendant-edge insertion, interval colorability of all nonempty finite forests, the arboricity upper bound `G.intervalThickness ≤ arboricity G`, and closure under vertex-disjoint graph unions.

**Main declarations**

- `SimpleGraph.intervalThickness`, `SimpleGraph.intervalThickness_def`, `SimpleGraph.intervalThickness_le_iff`, `SimpleGraph.intervalThickness_le_iff_exists_or_bot`, `SimpleGraph.le_intervalThickness_iff`, `SimpleGraph.intervalThickness_le_of_cover_or_bot`, `SimpleGraph.intervalThickness_bot`, `SimpleGraph.intervalThickness_eq_zero_iff`, `SimpleGraph.one_le_intervalThickness_iff`, `SimpleGraph.intervalThickness_eq_one_iff`, `SimpleGraph.Iso.intervalThickness_eq`, `SimpleGraph.intervalThickness_le_add_of_disjoint`: definition and foundational API for interval thickness.
- `SimpleGraph.maxIntervalThickness`, `SimpleGraph.maxIntervalThickness_def`, `SimpleGraph.intervalThickness_le_maxIntervalThickness`, `SimpleGraph.le_maxIntervalThickness_iff`, `SimpleGraph.maxIntervalThickness_le_iff`: extremal interval thickness over `n`-vertex simple graphs.
- `SimpleGraph.isIntervalColorable_fromEdgeSet_singleton`, `SimpleGraph.IsIntervalColorable.insert_pendant_edge`, `SimpleGraph.isIntervalColorable_sup_fromEdgeSet_singleton_of_eq_bot_or`, `SimpleGraph.IsAcyclic.isIntervalColorable`, `SimpleGraph.intervalThickness_le_arboricity`, `SimpleGraph.isIntervalColorable_iSup_of_pairwise_disjoint_support`, `SimpleGraph.intervalThickness_iSup_le_of_pairwise_disjoint_support`: pendant-edge insertion, interval colorability of all nonempty finite forests, the arboricity bound `G.intervalThickness ≤ arboricity G`, and closure under vertex-disjoint graph unions.

**Literature-linked results**

- *theorem, close match* — Subgraph cover characterizations, pendant-insertion stability, forest interval colorability, and arboricity upper bounds. (25 declarations; Asratian & Kamalian 1994; Giaro, Kubale & Małafiejski 1999)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Asratian & Kamalian 1994](https://doi.org/10.1006/jctb.1994.1053), *Investigation on Interval Edge-Colorings of Graphs*; [Giaro, Kubale & Małafiejski 1999](https://doi.org/10.1016/s0166-218x(99)00021-9), *On the deficiency of bipartite graphs*


### The Asratian–Casselgren–Petrosyan Bound on Interval Thickness

`PaperLib.Combinatorics.IntervalEdgeColoring.Thickness.ExtremalBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntervalEdgeColoring/Thickness/ExtremalBound.lean) · 7 public theorems · 1 definitions · 993 lines

This module proves the Asratian–Casselgren–Petrosyan (`[ACP]`) theorem `2 ≤ maxIntervalThickness n ≤ 2 * ⌈n / 5⌉` for `n ≥ 3`, together with the `5`-vertex threshold `intervalThickness ≤ 2` and the `K₃`/`K₄` non-monotonicity witness for interval thickness.

**Main declarations**

- `SimpleGraph.intervalThickness_le_two_of_card_le_five`, `SimpleGraph.intervalThickness_le_two_mul_ceil_div_five`, `SimpleGraph.two_le_maxIntervalThickness`, `SimpleGraph.two_le_maxIntervalThickness_and_le_two_mul`, `SimpleGraph.intervalThickness_completeGraph_fin_three`, `SimpleGraph.intervalThickness_completeGraph_fin_four`, `SimpleGraph.not_intervalThickness_mono`: the Asratian–Casselgren–Petrosyan (`[ACP]`) theorem and `K₃`/`K₄` non-monotonicity witnesses.

**Literature-linked results**

- *theorem, exact match* — Asratian–Casselgren–Petrosyan extremal bound on Θ(n), 5-vertex threshold θ ≤ 2, and subgraph non-monotonicity on K₃ ⊂ K₄. (7 declarations; Asratian, Casselgren & Petrosyan 2023; Asratian, Casselgren & Petrosyan 2018)

**Sources**: [Asratian, Denley & Häggkvist 1998](https://doi.org/10.1017/cbo9780511984068), *Bipartite Graphs and their Applications*; [Asratian, Casselgren & Petrosyan 2023](https://doi.org/10.1016/j.dam.2022.07.015), *Decomposing graphs into interval colorable subgraphs and no-wait multi-stage schedules*; [Asratian, Casselgren & Petrosyan 2018](https://doi.org/10.1002/jgt.22154), *Some results on cyclic interval edge colorings of graphs*


