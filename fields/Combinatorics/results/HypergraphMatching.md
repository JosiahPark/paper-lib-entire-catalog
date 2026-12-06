# Hypergraph Matching

Area `PaperLib.Combinatorics.HypergraphMatching` of DeepMind's PaperLib: 15 modules, 205 public theorems, 132 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsorberCounting` | 12 | Induced-Deletion Degree Retention and Link-Switch Absorber Counting |
| `DiracThresholds` | 43 | Dirac-Type Matching Thresholds, Extremal Barriers, Link Reduction, and Conjectures |
| `ErdosGallai` | 5 | Parity-Barrier Involution Discrepancy and the Erdős–Gallai Matching Theorem |
| `FractionalDuality` | 59 | Fractional Matchings, Strong LP Duality, $d$-Degrees, and Threshold Hypergraphs |
| `FranklRodlNibble` | 1 | Frankl–Rödl Near-Perfect Matching Lemma for Regular Small-Codegree Hypergraphs |
| `NibblePadding` | 5 | Single-Round Nibble Selection and Symmetrized `k`-Partite Degree-Padding Gadgets |
| `SamuelsClutter` | 17 | Downward-Closed Clutter Engine and Boundary Reductions for Samuels' Functional |
| `SamuelsFour` | 2 | Samuels's Conjecture for Four Variables |
| `SamuelsFourCurve5a` | 4 | Four-Variable `C_{4.5}` Low/Middle Curve (`Curve5a`) |
| `SamuelsFourCurves` | 2 | Four-Variable Asymmetric Threshold Curves (`Curve7_lo` and `Curve5b`) |
| `SamuelsFourHalf` | 14 | Four-Variable Clutter Expansions, Symmetric Vertices, and Symmetric Lines |
| `SamuelsFourThird` | 3 | Four-Variable Triple-Threshold Clutter Bounds |
| `SamuelsReduction` | 18 | Samuels' Functional, Prefix Bounds, and Two-Point Zero-Atom Reduction |
| `SamuelsThree` | 19 | Samuels' Conjecture for Three Variables, Concavity Helpers, and Equal-Mean Thresholds |
| `StrongAbsorbing` | 1 | Hàn–Person–Schacht Strong Absorbing Lemma |

### Induced-Deletion Degree Retention and Link-Switch Absorber Counting

`PaperLib.Combinatorics.HypergraphMatching.AbsorberCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/AbsorberCounting.lean) · 12 public theorems · 6 definitions · 1,182 lines

This module develops two general-purpose combinatorial tools for finite `k`-uniform hypergraphs:

1. Codegree and minimum `d`-degree binomial upper bounds (`codegree_le_choose_of_card_eq`, `minDDegree_le_choose`) together with induced-deletion `d`-degree retention (`minDDegree_restrict_compl_ge`).
2. Link-switch `k × k` absorber grids (`absVerts`, `IsAbsGrid`, `AbsorbsSet`, `unabsMatch`, `unabsMatch_props`, `exists_absMatch`, `mem_absVerts_iff`) and the polynomial `(3 ^ k / 2) * γ ^ k * n ^ (k ^ 2)` absorber-grid counting lower bound (`card_absorbers_for_set_ge`).

**Main definitions**

- `PaperLib.UniformHypergraph.absVerts`: vertex support of a `k × k` absorber grid.
- `PaperLib.UniformHypergraph.IsAbsGrid`: valid `k × k` link-switch absorber grid in `H`.
- `PaperLib.UniformHypergraph.AbsorbsSet`: predicate that grid `a` absorbs a `k`-set `S`.
- `PaperLib.UniformHypergraph.unabsMatch`: unabsorbed `k`-edge row matching of an absorber grid.

**Main results**

- `PaperLib.UniformHypergraph.codegree_le_choose_of_card_eq`, `PaperLib.UniformHypergraph.minDDegree_le_choose`
- `PaperLib.UniformHypergraph.minDDegree_restrict_compl_ge`
- `PaperLib.UniformHypergraph.unabsMatch_props`, `PaperLib.UniformHypergraph.exists_absMatch`
- `PaperLib.UniformHypergraph.card_absorbers_for_set_ge`

**Literature-linked results**

- *theorem, close match* — Proves minimum d-degree binomial upper bounds and retention under vertex deletion, unabsorbed/absorbed matching properties of link-switch absorber grids, and polynomial lower bounds on link-switch absorber counts. (12 declarations; Hàn, Person & Schacht 2009; Rödl, Ruciński & Szemerédi 2009)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Hàn, Person & Schacht 2009](https://doi.org/10.1137/080729657), *On Perfect Matchings in Uniform Hypergraphs with Large Minimum Vertex Degree*; [Rödl, Ruciński & Szemerédi 2009](https://doi.org/10.1016/j.jcta.2008.10.002), *Perfect matchings in large uniform hypergraphs with large minimum collective degree*


### Dirac-Type Matching Thresholds, Extremal Barriers, Link Reduction, and Conjectures

`PaperLib.Combinatorics.HypergraphMatching.DiracThresholds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/DiracThresholds.lean) · 43 public theorems · 17 definitions · 1,073 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops extremal Dirac-type integral and fractional matching thresholds on `TauCeti.UniformHypergraph`, space, clique, and parity barrier constructions, the fractional link-reduction inequality, the exact $d = k - 1$ fractional codegree threshold, and the canonical open Erdős and Dirac-type hypergraph matching conjectures.

**Main declarations**

- `TauCeti.UniformHypergraph.integralDiracThreshold`, `TauCeti.UniformHypergraph.perfectMatchingThreshold`, `TauCeti.UniformHypergraph.fracDiracThreshold`, `TauCeti.UniformHypergraph.perfectFracMatchingThreshold`: Dirac-type thresholds $m_d^s(k, n)$, $m_d(k, n)$, $f_d^s(k, n)$, and $f_d(k, n)$, with dual `max + 1` characterizations and $f_d^s(k, n) \le m_d^{\lceil s \rceil}(k, n)$.
- `TauCeti.UniformHypergraph.spaceBarrierHypergraph`, `TauCeti.UniformHypergraph.cliqueBarrierHypergraph`, `TauCeti.UniformHypergraph.parityBarrierHypergraph`, `TauCeti.UniformHypergraph.paritySplitSet`: extremal space-barrier ($H_1(s)$), clique-barrier ($K_m^{(k)}$), and parity-barrier ($H_0(k, n)$) hypergraphs and exact $d$-degrees.
- `TauCeti.UniformHypergraph.perfectFracMatchingThreshold_le_fracDiracThreshold_zero`, `TauCeti.UniformHypergraph.perfectFracMatchingThreshold_pred_eq_ceil`: link reduction $f_d(k, n) \le f_0^{n/k}(k - d, n - d)$ and exact formula $f_{k-1}(k, n) = \lceil n / k \rceil$.
- `TauCeti.UniformHypergraph.ErdosMatchingConjectureFor`, `TauCeti.UniformHypergraph.ErdosMatchingConjecture`, `TauCeti.UniformHypergraph.FracErdosMatchingConjectureFor`, `TauCeti.UniformHypergraph.FracErdosMatchingConjecture`, `TauCeti.UniformHypergraph.DiracMatchingThresholdConjectureFor`, `TauCeti.UniformHypergraph.DiracMatchingThresholdConjecture`, `TauCeti.UniformHypergraph.FracDiracMatchingThresholdConjectureFor`, `TauCeti.UniformHypergraph.FracDiracMatchingThresholdConjecture`: canonical Layer-3 open conjectures.

**Literature-linked results**

- *conjecture, exact match* — States Erdős's open matching conjecture at parameters (k, n, s) characterizing the maximum edge count of an n-vertex k-uniform hypergraph avoiding an s-matching. (1 declaration; Frankl 2013; Erdős & Gallai 1959)
- *conjecture, exact match* — States Erdős's open matching conjecture characterizing the maximum edge count of a k-uniform hypergraph with bounded matching number via clique and space barriers. (1 declaration; Frankl 2013; Erdős & Gallai 1959)
- *conjecture, close match* — States the fractional counterpart of Erdős's open matching conjecture at parameters (l, m, s). (1 declaration; Frankl 2013; Füredi 1988)
- *conjecture, close match* — States the fractional counterpart of Erdős's matching conjecture for k-uniform hypergraphs. (1 declaration; Frankl 2013; Füredi 1988)
- *conjecture, exact match* — States the open Dirac-type asymptotic minimum d-degree threshold conjecture at parameters (d, k) for perfect matchings in k-uniform hypergraphs. (1 declaration; Rödl, Ruciński & Szemerédi 2009; Hàn, Person & Schacht 2009)
- *conjecture, exact match* — States the open Dirac-type minimum d-degree threshold conjecture for perfect and near-perfect matchings in k-uniform hypergraphs. (1 declaration; Rödl, Ruciński & Szemerédi 2009; Hàn, Person & Schacht 2009)
- *conjecture, close match* — States the open fractional Dirac-type asymptotic minimum d-degree threshold conjecture at parameters (d, k). (1 declaration; Rödl, Ruciński & Szemerédi 2009; Hàn, Person & Schacht 2009)
- *conjecture, close match* — States the open fractional Dirac-type minimum d-degree threshold conjecture for k-uniform hypergraphs. (1 declaration; Rödl, Ruciński & Szemerédi 2009; Hàn, Person & Schacht 2009)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Frankl 2013](https://doi.org/10.1016/j.jcta.2013.01.008), *Improved bounds for Erdős' Matching Conjecture*; [Erdős & Gallai 1959](https://doi.org/10.1007/bf02024498), *On maximal paths and circuits of graphs*; [Füredi 1988](https://doi.org/10.1007/bf01864160), *Matchings and covers in hypergraphs*; [Rödl, Ruciński & Szemerédi 2009](https://doi.org/10.1016/j.jcta.2008.10.002), *Perfect matchings in large uniform hypergraphs with large minimum collective degree*; [Hàn, Person & Schacht 2009](https://doi.org/10.1137/080729657), *On Perfect Matchings in Uniform Hypergraphs with Large Minimum Vertex Degree*


### Parity-Barrier Involution Discrepancy and the Erdős–Gallai Matching Theorem

`PaperLib.Combinatorics.HypergraphMatching.ErdosGallai` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/ErdosGallai.lean) · 5 public theorems · 1 definitions · 818 lines

This module proves two exact combinatorial pillars of uniform hypergraph matching theory:

1. The **pair-swapping involution discrepancy bound** (`abs_two_mul_odd_inter_sub_choose_le` and `abs_two_mul_codegree_parityBarrierHypergraph_sub_le`), bounding $|2\,\deg_{H_0}(S) - \binom{n-d}{k-d}|$ by paired binomial sums and implying $\delta_d(H_0(k, n)) = (\frac{1}{2} - o(1))\binom{n-d}{k-d}$.
2. The **exact Erdős–Gallai graph matching theorem** (`erdos_gallai_matching_bound`, `integralDiracThreshold_zero_two_eq`, `erdosMatchingConjectureFor_two`) for $2$-uniform hypergraphs via the Gallai–Edmonds structure theorem (`SimpleGraph.gallai_edmonds_structure`).

**Main declarations**

- `TauCeti.UniformHypergraph.abs_two_mul_odd_inter_sub_choose_le`: quantitative pair-swapping involution bound on odd-intersection $r$-subsets.
- `TauCeti.UniformHypergraph.abs_two_mul_codegree_parityBarrierHypergraph_sub_le`: specialization to $d$-codegrees of `parityBarrierHypergraph k n A`.
- `TauCeti.UniformHypergraph.erdos_gallai_matching_bound`: exact upper bound on `#H.edges` when `H.matchingNum < s` for $2$-uniform hypergraphs.
- `TauCeti.UniformHypergraph.integralDiracThreshold_zero_two_eq`, `TauCeti.UniformHypergraph.erdosMatchingConjectureFor_two`: exact formula for $m_0^s(2, n)$ establishing the Erdős Matching Conjecture at $k = 2$.

**Literature-linked results**

- *theorem, exact match* — Proves the exact Erdős-Gallai edge-count bound for 2-uniform graphs with bounded matching number (establishing Erdős's matching conjecture at k = 2) alongside pair-swapping discrepancy bounds for parity-barrier hypergraphs. (5 declarations; Erdős & Gallai 1959; Rödl, Ruciński & Szemerédi 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász 1993](https://doi.org/10.1016/c2009-0-09109-0), *Combinatorial Problems and Exercises*; [Erdős & Gallai 1959](https://doi.org/10.1007/bf02024498), *On maximal paths and circuits of graphs*; [Rödl, Ruciński & Szemerédi 2009](https://doi.org/10.1016/j.jcta.2008.10.002), *Perfect matchings in large uniform hypergraphs with large minimum collective degree*


### Fractional Matchings, Strong LP Duality, $d$-Degrees, and Threshold Hypergraphs

`PaperLib.Combinatorics.HypergraphMatching.FractionalDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/FractionalDuality.lean) · 59 public theorems · 17 definitions · 1,041 lines

Flags: 5 formalization caveats

This module develops fractional matchings, fractional vertex covers, strong linear-programming duality, minimum $d$-degrees, maximum pair codegrees, link hypergraphs, and vertex-weighted threshold hypergraphs on `TauCeti.UniformHypergraph`.

**Main declarations**

- `TauCeti.UniformHypergraph.IsMatching`, `TauCeti.UniformHypergraph.matchingVerts`, `TauCeti.UniformHypergraph.IsPerfectMatching`, `TauCeti.UniformHypergraph.matchingNum`: edge matchings, covered vertices, perfect matchings, and maximum matching size $\nu(H)$.
- `TauCeti.UniformHypergraph.IsVertexCover`, `TauCeti.UniformHypergraph.vertexCoverNum`: finite vertex covers and minimum vertex-cover size $\tau(H)$.
- `TauCeti.UniformHypergraph.IsFracMatching`, `TauCeti.UniformHypergraph.fracMatchingSize`, `TauCeti.UniformHypergraph.IsPerfectFracMatching`, `TauCeti.UniformHypergraph.fracMatchingNum`: fractional matchings, perfect fractional matchings, and maximum fractional matching size $\nu^*(H)$.
- `TauCeti.UniformHypergraph.IsFracVertexCover`, `TauCeti.UniformHypergraph.fracVertexCoverSize`, `TauCeti.UniformHypergraph.fracVertexCoverNum`: fractional vertex covers and minimum fractional vertex-cover weight $\tau^*(H)$.
- `TauCeti.UniformHypergraph.matchingNum_le_fracMatchingNum`, `TauCeti.UniformHypergraph.fracMatchingNum_eq_fracVertexCoverNum`, `TauCeti.UniformHypergraph.fracVertexCoverNum_le_vertexCoverNum`: strong linear-programming duality chain $\nu(H) \le \nu^*(H) = \tau^*(H) \le \tau(H)$.
- `TauCeti.UniformHypergraph.minDDegree`, `TauCeti.UniformHypergraph.maxPairCodegree`, `TauCeti.UniformHypergraph.linkHypergraph`, `TauCeti.UniformHypergraph.thresholdHypergraph`: minimum $d$-degree $\delta_d(H)$, downward degree-density monotonicity, maximum pair codegree $\Delta_2(H)$, neighborhood link $(k - |L|)$-hypergraph $H(L)$, and threshold hypergraph $H_w$.

**Literature-linked results**

- *theorem, close match* — Proves strong linear-programming duality equating the fractional matching and fractional vertex-cover numbers, double-counting identities for d-degrees, and matching properties of threshold hypergraphs. (59 declarations; Füredi 1988; Lovász 1975; Rödl, Ruciński & Szemerédi 2009)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Füredi 1988](https://doi.org/10.1007/bf01864160), *Matchings and covers in hypergraphs*; [Lovász 1975](https://doi.org/10.1016/0012-365x(75)90058-8), *On the ratio of optimal integral and fractional covers*; [Rödl, Ruciński & Szemerédi 2009](https://doi.org/10.1016/j.jcta.2008.10.002), *Perfect matchings in large uniform hypergraphs with large minimum collective degree*


### Frankl–Rödl Near-Perfect Matching Lemma for Regular Small-Codegree Hypergraphs

`PaperLib.Combinatorics.HypergraphMatching.FranklRodlNibble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/FranklRodlNibble.lean) · 1 public theorems · 3 definitions · 1,047 lines

Proves the Frankl–Rödl / Pippenger–Spencer near-perfect matching theorem for nearly regular `k`-uniform hypergraphs (`k ≥ 2`) whose maximum pair codegree `Δ₂(H)` is much smaller than the vertex degree scale `D`. Unlike global union-bound formulations that require `D = Ω(log n)`, this theorem holds uniformly for all `D ≥ d₀(k, ε)` and arbitrarily large vertex sets `V` by combining the single-round nibble and `k`-partite degree-padding gadgets from `NibblePadding` across `T` deterministic nibble rounds.

**Main declarations**

- `TauCeti.UniformHypergraph.exists_almost_perfect_matching_of_regular_small_codegree`: for every `k ≥ 2` and `ε > 0`, there exist `τ > 0` and `d₀ > 0` depending only on `(k, ε)` such that for every `D ≥ d₀`, every finite `k`-uniform hypergraph `H` on `V` satisfying `(1 - τ) * D < deg_H(v) < (1 + τ) * D` for all `v` and `Δ₂(H) < τ * D` contains a matching covering all but at most `ε * |V|` vertices.

**Literature-linked results**

- *theorem, exact match* — Proves the Frankl-Rödl / Pippenger-Spencer near-perfect matching theorem for nearly regular k-uniform hypergraphs with small maximum pair codegree. (1 declaration; Frankl & Rödl 1985; Pippenger & Spencer 1989; Rödl & Thoma 1996)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Molloy & Reed 2002](https://doi.org/10.1007/978-3-642-04016-0), *Graph Colouring and the Probabilistic Method*; [Frankl & Rödl 1985](https://doi.org/10.1016/s0195-6698(85)80045-7), *Near Perfect Coverings in Graphs and Hypergraphs*; [Pippenger & Spencer 1989](https://doi.org/10.1016/0097-3165(89)90074-5), *Asymptotic behavior of the chromatic index for hypergraphs*; [Rödl & Thoma 1996](https://doi.org/10.1002/(sici)1098-2418(199605)8:3<161::aid-rsa1>3.0.co;2-w), *Asymptotic packing and the random greedy algorithm*


### Single-Round Nibble Selection and Symmetrized `k`-Partite Degree-Padding Gadgets

`PaperLib.Combinatorics.HypergraphMatching.NibblePadding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/NibblePadding.lean) · 5 public theorems · 4 definitions · 1,137 lines

Provides two reusable local building blocks for semi-random hypergraph matching arguments under standard Lean axioms:

1. `exists_nibble_deficit_step`: combines `SimpleGraph.nibble_deg_tail` with finite Bernoulli product first-moment bounds on vertex survival and edge collisions to extract a deterministic single-round nibble matching `ℳ`, surviving set `X'`, and low-degree deficit set `Def`.
2. `GadgetVert`, `GadgetIdx`, `gadgetEdge`, `gadgetWeight`, `gadget_basic_and_degrees`, `gadget_codegree_le`: symmetrized `k`-partite degree-padding hypergraph gadget restoring any deficit vertex with residual weight `1 - Δ ∈ [0, 1]` to exact weighted degree `1` while keeping all dummy degrees equal to `1` and all edge weights and pair codegrees bounded by `2 / M_pad`.

**Main definitions**

- `PaperLib.Combinatorics.HypergraphMatching.GadgetVert`, `PaperLib.Combinatorics.HypergraphMatching.GadgetIdx`: vertex and edge-index types of the symmetrized `k`-partite padding gadget.
- `PaperLib.Combinatorics.HypergraphMatching.gadgetEdge`, `PaperLib.Combinatorics.HypergraphMatching.gadgetWeight`: hyperedges and edge weights of the padding gadget.

**Main results**

- `PaperLib.Combinatorics.HypergraphMatching.exists_nibble_deficit_step`: single-round weighted Rödl nibble selection step with bounded surviving degree deficit.
- `PaperLib.Combinatorics.HypergraphMatching.gadget_basic_and_degrees`, `PaperLib.Combinatorics.HypergraphMatching.gadget_codegree_le`: uniformity, weight bounds, exact weighted degrees, and pair codegree bounds for the padding gadget.
- `PaperLib.Combinatorics.HypergraphMatching.gadgetWeight_inl`, `PaperLib.Combinatorics.HypergraphMatching.gadgetWeight_inr`: explicit weight formulas on bridge and transversal gadget hyperedges.

**Literature-linked results**

- *theorem, close match* — Establishes the single-round nibble matching selection step with bounded surviving degree deficit together with degree-regularity and small-codegree guarantees of the padding gadget. (5 declarations; Pippenger & Spencer 1989; Frankl & Rödl 1985; Rödl & Thoma 1996)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Molloy & Reed 2002](https://doi.org/10.1007/978-3-642-04016-0), *Graph Colouring and the Probabilistic Method*; [Pippenger & Spencer 1989](https://doi.org/10.1016/0097-3165(89)90074-5), *Asymptotic behavior of the chromatic index for hypergraphs*; [Frankl & Rödl 1985](https://doi.org/10.1016/s0195-6698(85)80045-7), *Near Perfect Coverings in Graphs and Hypergraphs*; [Rödl & Thoma 1996](https://doi.org/10.1002/(sici)1098-2418(199605)8:3<161::aid-rsa1>3.0.co;2-w), *Asymptotic packing and the random greedy algorithm*


### Downward-Closed Clutter Engine and Boundary Reductions for Samuels' Functional

`PaperLib.Combinatorics.HypergraphMatching.SamuelsClutter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsClutter.lean) · 17 public theorems · 2 definitions · 1,285 lines

Flags: 1 formalization caveat

This module develops the finite-dimensional variational reduction of zero-atom survival probabilities `ProbabilityTheory.zeroAtomSurvival` to reduced loci on downward-closed threshold clutters, corresponding.

**Main declarations**

- `ProbabilityTheory.clutterProb`
- `ProbabilityTheory.exists_reduced_clutter_minimizer`
- `ProbabilityTheory.samuelsConjectureFor_of_le_two`

**Literature-linked results**

- *theorem, close match* — Proves permutation symmetry, boundary-coordinate reductions, finite variational chamber reduction to downward-closed threshold clutters, and Samuels's conjecture for up to two variables. (17 declarations; Samuels 1966; Frankl 2013)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*; [Frankl 2013](https://doi.org/10.1016/j.jcta.2013.01.008), *Improved bounds for Erdős' Matching Conjecture*


### Samuels's Conjecture for Four Variables

`PaperLib.Combinatorics.HypergraphMatching.SamuelsFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsFour.lean) · 2 public theorems · 0 definitions · 1,136 lines

This module establishes the sorted four-variable minimal-forbidden chamber classification and complete proof of Samuels's conjecture for `1 ≤ l ≤ 4`.

**Main declarations**

- `ProbabilityTheory.exists_samuelsQSubset_le_zeroAtomSurvival_four`: every four-variable zero-atom survival probability dominates `samuelsQSubset μ T` for some proper subset `T`.
- `ProbabilityTheory.samuelsConjectureFor_of_le_four`: Samuels's conjecture holds unconditionally for `1 ≤ l ≤ 4`.

**Literature-linked results**

- *theorem, exact match* — Completes the four-variable minimal-forbidden threshold-clutter classification and proves Samuels's Chebyshev-type conjecture unconditionally for up to four independent nonnegative random variables. (2 declarations; Samuels 1966; Frankl 2013)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*; [Frankl 2013](https://doi.org/10.1016/j.jcta.2013.01.008), *Improved bounds for Erdős' Matching Conjecture*


### Four-Variable `C_{4.5}` Low/Middle Curve (`Curve5a`)

`PaperLib.Combinatorics.HypergraphMatching.SamuelsFourCurve5a` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsFourCurve5a.lean) · 4 public theorems · 45 definitions · 1,460 lines

This module establishes the coordinate-sorting symmetries fixing index `3` (`exists_perm_fix3_sort`, `exists_perm_fix03_sort12`), the three-variable AM-GM bound `am_gm_three_sub_one`, and the full `t ∈ (0, 2 / 3]` inequality `curve5a_bound` on `C_{4.5}`, corresponding.

**Main declarations**

- `ProbabilityTheory.exists_perm_fix3_sort`, `ProbabilityTheory.exists_perm_fix03_sort12`
- `ProbabilityTheory.am_gm_three_sub_one`, `ProbabilityTheory.curve5a_bound`

**Literature-linked results**

- *theorem, close match* — Establishes coordinate-sorting symmetries, three-variable arithmetic-geometric mean bounds, and the low/middle-regime clutter probability inequality required for Samuels's four-variable theorem. (4 declarations; Samuels 1966)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*


### Four-Variable Asymmetric Threshold Curves (`Curve7_lo` and `Curve5b`)

`PaperLib.Combinatorics.HypergraphMatching.SamuelsFourCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsFourCurves.lean) · 2 public theorems · 24 definitions · 1,216 lines

This module establishes the `C_{4.7}` middle-parameter inequality `curve7_lo_bound` (`t ∈ (1 / 2, 2 / 3]`) and the `C_{4.5}` high-parameter inequality `curve5b_bound` (`t ∈ [2 / 3, 1)`), completing all explicit curve bounds required for Samuels's conjecture in four variables.

**Main declarations**

- `ProbabilityTheory.curve7_lo_bound`: clutter lower bound along `C_{4.7}` for `t ∈ (1 / 2, 2 / 3]`.
- `ProbabilityTheory.curve5b_bound`: clutter lower bound along `C_{4.5}` for `t ∈ [2 / 3, 1)`.

**Literature-linked results**

- *theorem, close match* — Establishes the asymmetric parametric threshold-curve inequalities completing the case analysis of Samuels's four-variable conjecture. (2 declarations; Samuels 1966)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*


### Four-Variable Clutter Expansions, Symmetric Vertices, and Symmetric Lines

`PaperLib.Combinatorics.HypergraphMatching.SamuelsFourHalf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsFourHalf.lean) · 14 public theorems · 1 definitions · 1,353 lines

This module establishes the `Fin 4` case-split and 16-subset expansions (`fin4_eq_cases`, `sum_finset_fin4`), the closed-form clutter-probability formulas for the seven canonical `Fin 4` threshold clutters, the quadratic discriminant nonnegativity helper (`quad_nonneg_of_disc_nonneg`), and the half-threshold vertex, line, curve, and star bounds (`vert4_half_bound`, `c41_line_bound`, `curve2_bound`, `star3_bound`), corresponding.

**Main declarations**

- `ProbabilityTheory.fin4_eq_cases`, `ProbabilityTheory.quad_nonneg_of_disc_nonneg`
- `ProbabilityTheory.vert4_half_bound`, `ProbabilityTheory.c41_line_bound`, `ProbabilityTheory.curve2_bound`, `ProbabilityTheory.star3_bound`

**Literature-linked results**

- *theorem, close match* — Derives closed-form survival-probability expansions on four-element threshold clutters together with half-threshold vertex, line, curve, and star lower bounds for Samuels's functional. (14 declarations; Samuels 1966)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*


### Four-Variable Triple-Threshold Clutter Bounds

`PaperLib.Combinatorics.HypergraphMatching.SamuelsFourThird` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsFourThird.lean) · 3 public theorems · 1 definitions · 817 lines

This module establishes three four-variable extreme-point inequalities for Samuels' conjecture:

- the uniform `1 / 3`-weight bound on `{S : Finset (Fin 4) | #S ≤ 2}` (`vert4_third_bound`),
- the symmetric triple-weight line bound along `![1 - 2 * t, t, t, t]` for `t ∈ [1 / 3, 1 / 2)` on `{S : Finset (Fin 4) | #S ≤ 2}` (`c411_line_bound`), and
- the low-parameter bound along `![s, s, s, 1 - 2 * s]` for `s ∈ (0, 1 / 3]` on `{S : Finset (Fin 4) | #S ≤ 2 ∨ S = {0, 1, 2}}` (`curve13_lo_bound`).

**Main declarations**

- `ProbabilityTheory.vert4_third_bound`: uniform `1 / 3`-weight bound on `#S ≤ 2`.
- `ProbabilityTheory.c411_line_bound`: symmetric triple-weight line bound on `#S ≤ 2`.
- `ProbabilityTheory.curve13_lo_bound`: low-parameter bound on `#S ≤ 2 ∨ S = {0, 1, 2}`.

**Literature-linked results**

- *theorem, close match* — Establishes the one-third-threshold vertex, symmetric triple-line, and low-parameter curve inequalities for Samuels's four-variable survival-probability functional. (3 declarations; Samuels 1966)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*


### Samuels' Functional, Prefix Bounds, and Two-Point Zero-Atom Reduction

`PaperLib.Combinatorics.HypergraphMatching.SamuelsReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsReduction.lean) · 18 public theorems · 8 definitions · 1,472 lines

Flags: 3 formalization caveats · states conjecture(s)

This module develops the probabilistic foundations of Samuels' Chebyshev-type inequality for finite sums of independent nonnegative random variables:

1. **Canonical definitions & universal independent-RV lower bound**: `ProbabilityTheory.samuelsInf` $P(\mu_1, \dots, \mu_l)$, subset and prefix products `ProbabilityTheory.samuelsQSubset` and `ProbabilityTheory.samuelsQ` $Q_t(\mu_1, \dots, \mu_l)$, `ProbabilityTheory.samuelsMinQ`, the canonical open conjecture `ProbabilityTheory.SamuelsConjecture` / `ProbabilityTheory.SamuelsConjectureFor`, and the universe-polymorphic lower bound `samuelsInf_le_measureReal_sum_lt_one` for arbitrary probability spaces and `iIndepFun` tuples.
2. **Two-point survival laws & upper bound**: explicit 2-point Borel probability measures `twoPointMeasure`, exact product survival expansion `measureReal_pi_twoPointMeasure_sum_lt`, and the upper bound `samuelsInf_le_samuelsQSubset` / `samuelsInf_le_samuelsMinQ`.
3. **Affine-product log-concavity, prefix attainment & equal-mean regime**: weighted AM-GM endpoint minimization, sorted prefix attainment `samuelsMinQ_le_samuelsQSubset`, equal-mean closed form `samuelsMinQ_const_eq` ($\min_{0 \le t < l} Q_t(x, \dots, x) = (1 - x)^l$ for $0 \le x \le \frac{1}{l + 1}$).
4. **General-to-zero-atom reduction**: unit-interval truncation, one-dimensional affine supporting-line reduction to 2-point laws on $[0, 1]$, and zero-atom rescaling with corner monotonicity (`samuelsMinQ_le_samuelsInf_of_zeroAtom`).

**Main declarations**

- `ProbabilityTheory.samuelsInf`, `ProbabilityTheory.samuelsQSubset`, `ProbabilityTheory.samuelsQ`, `ProbabilityTheory.samuelsMinQ`: Samuels' infimum functional and subset/prefix target products.
- `ProbabilityTheory.SamuelsConjectureFor`, `ProbabilityTheory.SamuelsConjecture`: canonical open Samuels conjecture.
- `ProbabilityTheory.samuelsInf_le_measureReal_sum_lt_one`, `ProbabilityTheory.samuelsInf_le_samuelsQ`, `ProbabilityTheory.samuelsInf_le_samuelsMinQ`: universal lower bound on independent nonnegative sums and constructive 2-point upper bound.
- `ProbabilityTheory.samuelsMinQ_le_samuelsQSubset`, `ProbabilityTheory.samuelsMinQ_const_eq`: sorted prefix attainment and equal-mean formula.
- `ProbabilityTheory.zeroAtomSurvival`, `ProbabilityTheory.samuelsMinQ_le_samuelsInf_of_zeroAtom`: zero-atom Bernoulli survival polynomial and exact reduction of Samuels' lower bound to zero-atom laws.

**Literature-linked results**

- *conjecture, exact match* — States Samuels's open conjecture at a prescribed mean vector on the exact infimum survival probability of sums of independent nonnegative random variables. (1 declaration; Samuels 1966)
- *conjecture, exact match* — States Samuels's open conjecture on the exact infimum survival probability of sums of independent nonnegative random variables with prescribed means below 1. (1 declaration; Samuels 1966)
- *theorem, exact match* — Proves universal upper bounds via two-point zero-atom laws and Samuels's extreme-point reduction of the general independent nonnegative random-variable infimum to two-point zero-atom distributions. (18 declarations; Samuels 1966; Frankl 2013)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*; [Frankl 2013](https://doi.org/10.1016/j.jcta.2013.01.008), *Improved bounds for Erdős' Matching Conjecture*


### Samuels' Conjecture for Three Variables, Concavity Helpers, and Equal-Mean Thresholds

`PaperLib.Combinatorics.HypergraphMatching.SamuelsThree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/SamuelsThree.lean) · 19 public theorems · 3 definitions · 1,095 lines

Flags: 3 formalization caveats

This module establishes the rational second-derivative concavity helpers (`invPowTerm`), the symmetric-bilinear box-face reduction (`symm_bilinear_nonneg_of_box_faces`), the universal 3-variable star and singleton-clutter inequalities (`star2_clutter_bound`, `vert3_clutter_bound`, `c31_line_bound`), the complete proof of Samuels' conjecture for `1 ≤ l ≤ 3` (`samuelsConjectureFor_of_le_three`), and the extended equal-mean thresholds for `l = 3, 4` (`samuelsMinQ_const_three_eq`, `samuelsMinQ_const_three_lt_at_three_tenths`, `samuelsMinQ_const_four_eq`), corresponding.

**Main declarations**

- `ProbabilityTheory.invPowTerm`, `ProbabilityTheory.symm_bilinear_nonneg_of_box_faces`
- `ProbabilityTheory.exists_samuelsQSubset_le_zeroAtomSurvival_three`, `ProbabilityTheory.samuelsConjectureFor_of_le_three`
- `ProbabilityTheory.samuelsMinQ_const_three_eq`, `ProbabilityTheory.samuelsMinQ_const_three_lt_at_three_tenths`, `ProbabilityTheory.samuelsMinQ_const_four_eq`

**Literature-linked results**

- *theorem, exact match* — Proves concavity and symmetric-bilinear box-face reductions, three-variable star and vertex clutter bounds, and Samuels's conjecture for up to three variables. (19 declarations; Samuels 1966)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Samuels 1966](https://doi.org/10.1214/aoms/1177699614), *On a Chebyshev-Type Inequality for Sums of Independent Random Variables*


### Hàn–Person–Schacht Strong Absorbing Lemma

`PaperLib.Combinatorics.HypergraphMatching.StrongAbsorbing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphMatching/StrongAbsorbing.lean) · 1 public theorems · 0 definitions · 619 lines

This module completes the proof of the Hàn–Person–Schacht Strong Absorbing Lemma by combining the `k × k` link-switch absorber counting bound from `AbsorberCounting` with deterministic exponential-potential minimization (`(9 / 10) ^ c(S)`) and greedy chunk-by-chunk absorption.

**Main declarations**

- `TauCeti.UniformHypergraph.exists_strong_absorbing_matching`: strong absorbing matching lemma for `k`-uniform hypergraphs with minimum `d`-degree at least `(1 / 2 + 2 γ) \binom{n - d}{k - d}`.

**Literature-linked results**

- *theorem, exact match* — Proves the Hàn-Person-Schacht strong absorbing matching lemma for k-uniform hypergraphs with minimum d-degree exceeding half the binomial maximum. (1 declaration; Hàn, Person & Schacht 2009; Rödl, Ruciński & Szemerédi 2009)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Hàn, Person & Schacht 2009](https://doi.org/10.1137/080729657), *On Perfect Matchings in Uniform Hypergraphs with Large Minimum Vertex Degree*; [Rödl, Ruciński & Szemerédi 2009](https://doi.org/10.1016/j.jcta.2008.10.002), *Perfect matchings in large uniform hypergraphs with large minimum collective degree*


