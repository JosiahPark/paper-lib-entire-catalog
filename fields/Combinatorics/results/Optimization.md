# Optimization

Area `PaperLib.Combinatorics.Optimization` of DeepMind's PaperLib: 14 modules, 606 public theorems, 168 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BipartiteAssignment` | 43 | Balanced Bipartite Matchings and Assignment Linear Programming Duality |
| `EdgeColoringRounding` | 64 | Uniform Spread-Splitting and Multi-Color Rounding Tail Bounds |
| `FixedSizeMatching` | 67 | Fixed-Cardinality Bipartite Multigraph Matching Polytopes and Marginal Distributions |
| `FractionalEdgeColoring` | 77 | Fractional Edge-Coloring Polytopes and Simple-Graph Bridges |
| `FractionalMatching` | 33 | Balinski's Half-Integrality Theorem and Fractional Matching Polytopes |
| `HopcroftKarp/BfsPhase` | 21 | Bipartite Edge-List Graph Representation and Constructive BFS Layering |
| `HopcroftKarp/DfsPhase` | 4 | Constructive Bipartite DFS Augmentation Phase for Hopcroft–Karp |
| `HopcroftKarp/PhaseTheory` | 45 | Matchings, Augmenting Paths, Berge's Theorem, and Hopcroft–Karp Phase Progress |
| `HopcroftKarp/Solver` | 15 | Constructive Hopcroft–Karp Solver, Permutation Decision, and Permanent Positivity |
| `HungarianAlgorithm` | 29 | Constructive $O(K^3)$ Hungarian Algorithm for Integral Linear Assignment |
| `IncidenceMatrix` | 32 | Incidence Matrices, Total Unimodularity Criteria, and Bipartite Matching Polytopes |
| `PushRelabel` | 46 | Goldberg--Tarjan Push--Relabel Maximum Flows in $O(∣V∣^3)$ Time |
| `QuadraticAssignment` | 69 | Quadratic Assignment Problems and Koopmans–Beckmann Trace Identities |
| `StableMatching` | 61 | Stable Matchings, Deferred Acceptance, and the Rural Hospitals Theorem |

### Balanced Bipartite Matchings and Assignment Linear Programming Duality

`PaperLib.Combinatorics.Optimization.BipartiteAssignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/BipartiteAssignment.lean) · 43 public theorems · 8 definitions · 812 lines

Combinatorial existence and linear programming duality for balanced bipartite matchings and minimum-weight assignments over an arbitrary linearly ordered field `K`:

1. **Core assignment API (`namespace BipartiteAssignment`)**: perfect matchings `IsPerfectMatching R m`, matching weights `matchingWeight a m`, minimum-weight matchings `IsMinWeightMatching R a m`, fractional perfect matchings `IsFractionalPerfectMatching R x`, indicator embeddings `indicatorMatching m`, and dual node potentials `IsDualPotentials R a π ρ`.
2. **Hall's `n / 2` criterion & attainment**: `exists_isPerfectMatching_of_card_le_two_mul_degree` (integral `n ≤ 2 * deg` condition on both sides) and `exists_isMinWeightMatching_of_exists`.
3. **Weak LP duality & complementary slackness**: `sum_add_sum_le_matchingWeight`, `sum_add_sum_le_sum_mul`, `isMinWeightMatching_of_dualPotentials_eq`, and `dualPotentials_eq_on_matching_of_sum_le`.
4. **Birkhoff integrality & strong LP duality**: `matchingWeight_le_sum_of_isFractionalPerfectMatching` via Birkhoff–von Neumann decomposition, and `exists_dualPotentials_of_isMinWeightMatching` over an arbitrary linearly ordered field `K` (no compactness or Archimedean hypothesis) via homogenized nonnegative Farkas (`Matrix.exists_nonneg_mulVec_le_and_eq_iff`), giving the KKT equivalence `isMinWeightMatching_iff_exists_dualPotentials` and `exists_minWeight_matching_potentials`.
5. **Simple graph specializations (`namespace SimpleGraph`)**: cross-degree formulations built on `SimpleGraph.crossDegree`.
6. **Non-vacuity & sharpness witnesses**: `[Nontrivial]` positive and negative witnesses on `Fin 2` over `ℚ`, plus the Hall `n / 2` sharpness counterexample `hallSharpRel` on `Fin 3`.

**Main declarations**

- `BipartiteAssignment.IsPerfectMatching`, `BipartiteAssignment.matchingWeight`, `BipartiteAssignment.IsMinWeightMatching`, `BipartiteAssignment.IsFractionalPerfectMatching`, `BipartiteAssignment.indicatorMatching`, `BipartiteAssignment.IsDualPotentials`
- `BipartiteAssignment.exists_isPerfectMatching_of_card_le_two_mul_degree`, `BipartiteAssignment.exists_isMinWeightMatching_of_exists`
- `BipartiteAssignment.sum_add_sum_le_matchingWeight`, `BipartiteAssignment.sum_add_sum_le_sum_mul`, `BipartiteAssignment.isMinWeightMatching_of_dualPotentials_eq`, `BipartiteAssignment.dualPotentials_eq_on_matching_of_sum_le`
- `BipartiteAssignment.matchingWeight_le_sum_of_isFractionalPerfectMatching`, `BipartiteAssignment.exists_dualPotentials_of_isMinWeightMatching`, `BipartiteAssignment.isMinWeightMatching_iff_exists_dualPotentials`, `BipartiteAssignment.exists_minWeight_matching_potentials`
- `SimpleGraph.exists_bipartite_perfectMatching_of_card_le_two_mul_crossDegree`, `SimpleGraph.exists_bipartite_matching_potentials_of_card_le_two_mul_crossDegree`
- `BipartiteAssignment.fin2Cost`, `BipartiteAssignment.hallSharpRel`, `BipartiteAssignment.not_exists_isPerfectMatching_hallSharpRel`

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Balanced Bipartite Matchings and Assignment Linear Programming Duality. (22 declarations; Kuhn 1955; Kuhn 1956; Lovász & Plummer 2009)
- *theorem, close match* — Theorems proved under standard Lean axioms in Balanced Bipartite Matchings and Assignment Linear Programming Duality. (21 declarations; Kuhn 1955; Kuhn 1956; Lovász & Plummer 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Kuhn 1956](https://doi.org/10.1002/nav.3800030404), *Variants of the hungarian method for assignment problems*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Uniform Spread-Splitting and Multi-Color Rounding Tail Bounds

`PaperLib.Combinatorics.Optimization.EdgeColoringRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/EdgeColoringRounding.lean) · 64 public theorems · 5 definitions · 697 lines

This module develops uniform spread-splitting and multi-color randomized rounding tail bounds for fractional edge colorings on general finite-incidence systems:

1. **Uniform spread-splitting**: product and flattened spread-splitting (`FractionalEdgeColoring.splitColorWeight`, `FractionalEdgeColoring.splitColorWeightFin`) refining $K$-color fractional edge colorings, matching palettes, edge covers, and $\varepsilon$-spread LPs by a factor $B \ge 1$ into $(K \cdot B)$-color palettes with spread $\varepsilon / B$.
2. **Multi-color rounding marginals and uncolored-tail bounds**: $(1 - s)$-approximate rounded marginals (`FractionalEdgeColoring.IsApproxRoundedMarginals`), single-round and $R$-round uncolored edge probabilities (`FractionalEdgeColoring.uncoloredEdgeProb`, `FractionalEdgeColoring.multiRoundUncoloredEdgeProb`), expected coverage bounds $1 - s \le \sum_c p_{e, c} \le 1$, exponential tail bounds $\exp(-(1 - s))$ and $\exp(-R(1 - s))$, and logarithmic-round polynomial failure bounds $(\max(n, 2))^{-\beta}$.

**Main declarations**

- `FractionalEdgeColoring.splitColorWeight`, `FractionalEdgeColoring.splitColorWeightFin`, `FractionalEdgeColoring.isFractionalEdgeColoringLP_splitColorWeightFin`, `FractionalEdgeColoring.isSpreadFractionalEdgeColoringLP_splitColorWeightFin`, `FractionalEdgeColoring.IsSpreadFractionalEdgeColoringLP.splitColorWeightFin`: uniform spread-splitting of $K$-color fractional and integral edge colorings by factor $B$.
- `FractionalEdgeColoring.IsApproxRoundedMarginals`, `FractionalEdgeColoring.uncoloredEdgeProb`, `FractionalEdgeColoring.multiRoundUncoloredEdgeProb`, `FractionalEdgeColoring.uncoloredEdgeProb_le_exp_neg_one_sub`, `FractionalEdgeColoring.multiRoundUncoloredEdgeProb_le_exp_neg_mul`, `FractionalEdgeColoring.multiRoundUncoloredEdgeProb_le_rpow_neg_of_log_le`: $(1 - s)$-approximate rounded marginals and single-round / multi-round exponential and polynomial uncolored-tail bounds.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Uniform Spread-Splitting and Multi-Color Rounding Tail Bounds. (14 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)
- *theorem, close match* — Theorems proved under standard Lean axioms in Uniform Spread-Splitting and Multi-Color Rounding Tail Bounds. (25 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)
- *theorem, close match* — Theorems proved under standard Lean axioms in Uniform Spread-Splitting and Multi-Color Rounding Tail Bounds. (25 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Vizing 1965](https://doi.org/10.1007/bf01885700), *The chromatic class of a multigraph*; [Pippenger & Spencer 1989](https://doi.org/10.1016/0097-3165(89)90074-5), *Asymptotic behavior of the chromatic index for hypergraphs*; [Cole, Ost & Schirra 2001](https://doi.org/10.1007/s004930170002), *Edge-Coloring Bipartite Multigraphs in O(E log D) Time*


### Fixed-Cardinality Bipartite Multigraph Matching Polytopes and Marginal Distributions

`PaperLib.Combinatorics.Optimization.FixedSizeMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/FixedSizeMatching.lean) · 67 public theorems · 9 definitions · 1,256 lines

This module develops fixed-cardinality matchings, fractional matching polytopes of prescribed integer total weight, vertex-edge incidence total unimodularity, integer-hull and extreme-point characterizations, and marginal-preserving probability distributions on finite bipartite multigraphs specified by endpoint maps `fst : E → A` and `snd : E → B` over arbitrary (possibly infinite) vertex types `A` and `B`:

- **Matchings, indicators, and fixed-size fractional matching polytopes**: `IsMatching`, `fixedSizeMatchings`, `matchingIndicator`, and `fixedSizeFractionalMatchingPolytope` over arbitrary vertex types without decidability hypotheses, together with indicator, `ite`, and `Finset.filter` vertex-load equivalences, convexity, boundedness, and indicator membership.
- **Bipartite multigraph incidence unimodularity and integer-hull exactness**: `incMatrix` and its total unimodularity over arbitrary commutative rings via Heller–Tompkins, slack-apex reduction to Hoffman–Kruskal box systems on active vertex sets, `integerHull` exactness, convex-hull generation by fixed-size matching indicators, and extreme-point equality.
- **Marginal-preserving matching distributions**: exact equivalence between membership in `fixedSizeFractionalMatchingPolytope` and existence of a probability distribution on `fixedSizeMatchings` realizing every edge weight as its inclusion marginal, unpacked-hypothesis versions (`exists_matching_distribution`, `_ite`, `_filter`), and finite bipartite relation specializations (`bipartiteRelFixedSizeMatchings`, `exists_bipartiteRel_matching_distribution`).
- **Non-vacuity and hypothesis-sharpness witnesses**: `[Nontrivial]` half-integral positive witness on `C₄ = Fin 2 × Fin 2` (`m = 2`), odd-cycle non-bipartite failure on `K₃ ⊔ K₂` (`m = 2`, where every size-`2` matching forces the isolated edge with probability `1 ≠ 1 / 2`), and non-integral total-weight failure (`3 / 2 ∉ ℤ`) on two disjoint edges.

**Main declarations**

- `BipartiteMatching.IsMatching`, `BipartiteMatching.fixedSizeMatchings`, `BipartiteMatching.matchingIndicator`, `BipartiteMatching.fixedSizeFractionalMatchingPolytope`: fixed-size bipartite multigraph matchings, `{0, 1}` edge indicators, and fractional matching polytopes of total weight `m`.
- `BipartiteMatching.incMatrix`, `BipartiteMatching.isTotallyUnimodular_incMatrix`: unoriented incidence matrix of a general bipartite multigraph and its total unimodularity.
- `BipartiteMatching.fixedSizeFractionalMatchingPolytope_inter_intPoints`, `BipartiteMatching.integerHull_fixedSizeFractionalMatchingPolytope_eq`, `BipartiteMatching.fixedSizeFractionalMatchingPolytope_eq_convexHull`, `BipartiteMatching.extremePoints_fixedSizeFractionalMatchingPolytope_eq`: integer-point, integer-hull, convex-hull, and extreme-point characterizations of the fixed-size fractional matching polytope.
- `BipartiteMatching.exists_matching_distribution_of_mem_polytope`, `BipartiteMatching.mem_fixedSizeFractionalMatchingPolytope_iff_exists_distribution`, `BipartiteMatching.exists_matching_distribution`, `BipartiteMatching.bipartiteRelFixedSizeMatchings`, `BipartiteMatching.exists_bipartiteRel_matching_distribution`: marginal-preserving probability distributions on fixed-cardinality matchings for multigraphs and finite bipartite relations.
- `BipartiteMatching.c4HalfWeight`, `BipartiteMatching.k3DisjointEdge`, `BipartiteMatching.IsK3DisjointEdgeMatching`, `BipartiteMatching.not_exists_k3DisjointEdge_matching_distribution`, `BipartiteMatching.not_exists_fixedSize_matching_distribution_three_fourths`: `[Nontrivial]` positive witness and sharpness counterexamples for bipartiteness and weight-sum integrality.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Fixed-Cardinality Bipartite Multigraph Matching Polytopes and Marginal Distributions. (9 declarations; Lovász & Plummer 2009; Rothvoss 2014; Balinski 1972)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fixed-Cardinality Bipartite Multigraph Matching Polytopes and Marginal Distributions. (25 declarations; Lovász & Plummer 2009; Rothvoss 2014; Balinski 1972)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fixed-Cardinality Bipartite Multigraph Matching Polytopes and Marginal Distributions. (25 declarations; Lovász & Plummer 2009; Rothvoss 2014; Balinski 1972)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fixed-Cardinality Bipartite Multigraph Matching Polytopes and Marginal Distributions. (8 declarations; Lovász & Plummer 2009; Rothvoss 2014; Balinski 1972)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Rothvoss 2014](https://doi.org/10.1145/2591796.2591834), *The matching polytope has exponential extension complexity*; [Balinski 1972](https://doi.org/10.1016/0095-8956(72)90002-0), *Establishing the matching polytope*


### Fractional Edge-Coloring Polytopes and Simple-Graph Bridges

`PaperLib.Combinatorics.Optimization.FractionalEdgeColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/FractionalEdgeColoring.lean) · 77 public theorems · 10 definitions · 733 lines

This module develops the linear programming foundations for fractional matchings and fractional edge colorings on general finite-incidence systems and finite simple graphs (`SimpleGraph.incidenceFinset` and `SimpleGraph.lineGraph`):

1. **Fractional matchings and fractional $k$-edge-coloring polytopes**: fractional matchings (`FractionalEdgeColoring.IsFractionalMatchingLP`), $\varepsilon$-spread fractional matchings (`FractionalEdgeColoring.IsSpreadFractionalMatchingLP`), $k$-color fractional matching palettes (`FractionalEdgeColoring.IsFractionalMatchingPalette`), the fractional $k$-edge-coloring LP (`FractionalEdgeColoring.IsFractionalEdgeColoringLP`), the fractional $k$-edge-cover relaxation (`FractionalEdgeColoring.IsFractionalEdgeCoverLP`), and $\varepsilon$-spread fractional $k$-edge-colorings (`FractionalEdgeColoring.IsSpreadFractionalEdgeColoringLP`).
2. **Proper integral edge colorings, `SimpleGraph.lineGraph` bridges, and triangle gap**: proper integral edge colorings (`FractionalEdgeColoring.IsProperIntegralEdgeColoring`), $\{0, 1\}$-indicator weights (`FractionalEdgeColoring.indicatorColorWeight`), uniform $1 / \Delta$ fractional $\Delta$-edge-colorings on finite simple graphs, canonical equivalences with proper vertex colorings of the line graph (`SimpleGraph.lineGraph.Coloring`), and the fractional-versus-integral chromatic index separation on the triangle incidence system $K_3$ (`FractionalEdgeColoring.triangle_fractional_integral_chromatic_gap`).

**Main declarations**

- `FractionalEdgeColoring.IsFractionalMatchingLP`, `FractionalEdgeColoring.IsSpreadFractionalMatchingLP`, `FractionalEdgeColoring.IsFractionalMatchingPalette`: fractional matchings, $\varepsilon$-spread fractional matchings, and $k$-color fractional matching palettes.
- `FractionalEdgeColoring.IsFractionalEdgeColoringLP`, `FractionalEdgeColoring.IsFractionalEdgeCoverLP`, `FractionalEdgeColoring.IsSpreadFractionalEdgeColoringLP`: the fractional $k$-edge-coloring LP, fractional $k$-edge-cover LP, and $\varepsilon$-spread fractional $k$-edge-coloring LP.
- `FractionalEdgeColoring.IsProperIntegralEdgeColoring`, `FractionalEdgeColoring.indicatorColorWeight`, `SimpleGraph.isProperIntegralEdgeColoring_incidenceFinset_iff`, `SimpleGraph.isProperIntegralEdgeColoring_subtype_incidenceFinset_iff`, `SimpleGraph.lineGraphColoringOfProper`, `FractionalEdgeColoring.triangle_fractional_integral_chromatic_gap`: proper integral edge colorings, $\{0, 1\}$-indicator embeddings, bridges to `SimpleGraph.lineGraph.Coloring`, and the $K_3$ fractional-versus-integral chromatic index gap.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Fractional Edge-Coloring Polytopes and Simple-Graph Bridges. (25 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)
- *theorem, close match* — Supporting lemmas for Fractional Edge-Coloring Polytopes and Simple-Graph Bridges. (10 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fractional Edge-Coloring Polytopes and Simple-Graph Bridges. (25 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fractional Edge-Coloring Polytopes and Simple-Graph Bridges. (17 declarations; Vizing 1965; Pippenger & Spencer 1989; Cole, Ost & Schirra 2001)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Vizing 1965](https://doi.org/10.1007/bf01885700), *The chromatic class of a multigraph*; [Pippenger & Spencer 1989](https://doi.org/10.1016/0097-3165(89)90074-5), *Asymptotic behavior of the chromatic index for hypergraphs*; [Cole, Ost & Schirra 2001](https://doi.org/10.1007/s004930170002), *Edge-Coloring Bipartite Multigraphs in O(E log D) Time*


### Balinski's Half-Integrality Theorem and Fractional Matching Polytopes

`PaperLib.Combinatorics.Optimization.FractionalMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/FractionalMatching.lean) · 33 public theorems · 4 definitions · 732 lines

This module develops the polyhedral geometry of the fractional matching polytope `G.fractionalMatchingPolytope` for arbitrary finite simple graphs `G : SimpleGraph V` and proves Balinski's theorem (1965): every extreme point of `G.fractionalMatchingPolytope` is half-integral, and consequently every linear objective over `G.fractionalMatchingPolytope` attains its maximum at a half-integral extreme point supported on `G.edgeSet`.

**Main declarations**

- `SimpleGraph.IsHalfIntegral`: predicate that a vector `x : Sym2 V → ℝ` takes values in `{0, 1 / 2, 1}` at every unordered pair `e : Sym2 V`.
- `SimpleGraph.liftDoubleCover`, `SimpleGraph.projDoubleCover`: the bipartite-double-cover lift and averaging linear projection connecting `G.fractionalMatchingPolytope` and `G.bipartiteDoubleCover.fractionalMatchingPolytope`.
- `SimpleGraph.convex_fractionalMatchingPolytope`, `SimpleGraph.isBounded_fractionalMatchingPolytope`, `SimpleGraph.isClosed_fractionalMatchingPolytope`, `SimpleGraph.isCompact_fractionalMatchingPolytope`, `SimpleGraph.finite_extremePoints_fractionalMatchingPolytope`, `SimpleGraph.convexHull_extremePoints_fractionalMatchingPolytope_eq`, `SimpleGraph.nonempty_extremePoints_fractionalMatchingPolytope`: convexity, compactness, extreme-point finiteness, and Minkowski–Krein–Milman representation of `G.fractionalMatchingPolytope`.
- `SimpleGraph.extremePoints_fractionalMatchingPolytope_subset_halfIntegral`: Balinski's theorem, showing every extreme point of `G.fractionalMatchingPolytope` is half-integral.
- `SimpleGraph.exists_halfIntegral_extremePoint_max_fractionalMatchingPolytope`: attainment of the maximum of any linear edge-weight objective over `G.fractionalMatchingPolytope` at a half-integral extreme point supported on `G.edgeSet`.
- `SimpleGraph.k3HalfMatching_isHalfIntegral`, `SimpleGraph.k3ThirdMatching`, `SimpleGraph.not_isHalfIntegral_k3ThirdMatching`, `SimpleGraph.exists_nontrivial_halfIntegral_extremePoint_separation`: `K₂`/`K₃` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Balinski's Half-Integrality Theorem and Fractional Matching Polytopes. (4 declarations; Balinski 1972; Bourjolly & Pulleyblank 1989; Lovász & Plummer 2009)
- *theorem, close match* — Theorems proved under standard Lean axioms in Balinski's Half-Integrality Theorem and Fractional Matching Polytopes. (25 declarations; Balinski 1972; Bourjolly & Pulleyblank 1989; Lovász & Plummer 2009)
- *theorem, close match* — Theorems proved under standard Lean axioms in Balinski's Half-Integrality Theorem and Fractional Matching Polytopes. (4 declarations; Balinski 1972; Bourjolly & Pulleyblank 1989; Lovász & Plummer 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balinski 1972](https://doi.org/10.1016/0095-8956(72)90002-0), *Establishing the matching polytope*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Bipartite Edge-List Graph Representation and Constructive BFS Layering

`PaperLib.Combinatorics.Optimization.HopcroftKarp.BfsPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/HopcroftKarp/BfsPhase.lean) · 21 public theorems · 15 definitions · 1,275 lines

Provides the constructive bipartite edge-list graph `bipartiteEdgeListGraph`, adjacency-list builder `buildBipartiteAdj`, option-vector matching representation `matchingOfMatchL` / `IsBipartiteMatchVec`, alternating-walk builder `buildAltWalk`, and the breadth-first search layering phase `bfsPhase` together with its operation bound `bfsPhase_ops_le` and exact shortest-augmenting-path specification `bfsPhase_spec` under standard Lean axioms.

**Main declarations**

- `SimpleGraph.bipartiteEdgeListGraph`, `SimpleGraph.buildBipartiteAdj`, `SimpleGraph.matchingOfMatchL`, `SimpleGraph.IsBipartiteMatchVec`, `SimpleGraph.buildAltWalk`.
- `SimpleGraph.bfsInitAux`, `SimpleGraph.bfsScanAdj`, `SimpleGraph.bfsStep`, `SimpleGraph.bfsLoop`, `SimpleGraph.bfsPhase`, `SimpleGraph.bfsPhase_ops_le`, `SimpleGraph.bfsPhase_spec`.

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Bipartite Edge-List Graph Representation and Constructive BFS Layering. (7 declarations; Lovász & Plummer 2009; Kuhn 1955; Balinski 1972)
- *theorem, related* — Theorems proved under standard Lean axioms in Bipartite Edge-List Graph Representation and Constructive BFS Layering. (14 declarations; Lovász & Plummer 2009; Kuhn 1955; Balinski 1972)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Balinski 1972](https://doi.org/10.1016/0095-8956(72)90002-0), *Establishing the matching polytope*


### Constructive Bipartite DFS Augmentation Phase for Hopcroft–Karp

`PaperLib.Combinatorics.Optimization.HopcroftKarp.DfsPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/HopcroftKarp/DfsPhase.lean) · 4 public theorems · 10 definitions · 1,137 lines

Provides the single-visit depth-first extraction phase (`dfsScan`, `dfsVertex`, `dfsLoop`, `dfsPhase`), its linear-time potential bound (`dfsPhase_ops_le`), and its exact maximal vertex-disjoint shortest-augmenting-path specification (`dfsPhase_spec`) under standard Lean axioms.

**Main declarations**

- `SimpleGraph.dfsScan`, `SimpleGraph.dfsVertex`, `SimpleGraph.dfsLoop`, `SimpleGraph.dfsPhase`.
- `SimpleGraph.dfsPhase_ops_le`, `SimpleGraph.dfsPhase_spec`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Constructive Bipartite DFS Augmentation Phase for Hopcroft–Karp. (4 declarations; Lovász & Plummer 2009; Kuhn 1955; Balinski 1972)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Balinski 1972](https://doi.org/10.1016/0095-8956(72)90002-0), *Establishing the matching polytope*


### Matchings, Augmenting Paths, Berge's Theorem, and Hopcroft–Karp Phase Progress

`PaperLib.Combinatorics.Optimization.HopcroftKarp.PhaseTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/HopcroftKarp/PhaseTheory.lean) · 45 public theorems · 11 definitions · 1,061 lines

Finite edge-finset matchings, alternating augmenting paths, multi-path symmetric-difference augmentation, Berge's maximum-matching theorem, and Hopcroft–Karp shortest-augmenting-path phase progress bounds (`O(√|V|)` general phases and `O(√n)` bipartite phases) under standard Lean axioms.

**Main declarations**

- `SimpleGraph.IsMatchingFinset`, `SimpleGraph.IsEdgeFree`, `SimpleGraph.IsMaxCardMatching`, `SimpleGraph.IsAugmentingPath`, `SimpleGraph.IsAugPathFamily`, `SimpleGraph.augFamilyEdges`, `SimpleGraph.augFamilyVerts`.
- `SimpleGraph.isMatchingFinset_symmDiff_disjoint_augPaths`, `SimpleGraph.isMatchingFinset_symmDiff_augPath`, `SimpleGraph.exists_disjoint_isAugmentingPath_of_card_lt`, `SimpleGraph.isMaxCardMatching_iff_not_exists_isAugmentingPath`.
- `SimpleGraph.minAugPathLen`, `SimpleGraph.IsMaximalAugPathFamilyOfLen`, `SimpleGraph.minAugPathLen_strict_increase_of_maximal`, `SimpleGraph.minAugPathLen_add_two_le_of_maximal`, `SimpleGraph.IsHopcroftKarpPhaseSeq`, `SimpleGraph.hopcroftKarp_terminates_le`, `SimpleGraph.hopcroftKarp_terminates_bipartite_le`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Matchings, Augmenting Paths, Berge's Theorem, and Hopcroft–Karp Phase Progress. (25 declarations; Lovász & Plummer 2009; Kuhn 1955; Balinski 1972)
- *theorem, close match* — Theorems proved under standard Lean axioms in Matchings, Augmenting Paths, Berge's Theorem, and Hopcroft–Karp Phase Progress. (20 declarations; Lovász & Plummer 2009; Kuhn 1955; Balinski 1972)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Balinski 1972](https://doi.org/10.1016/0095-8956(72)90002-0), *Establishing the matching polytope*


### Constructive Hopcroft–Karp Solver, Permutation Decision, and Permanent Positivity

`PaperLib.Combinatorics.Optimization.HopcroftKarp.Solver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/HopcroftKarp/Solver.lean) · 15 public theorems · 8 definitions · 759 lines

Combines `SimpleGraph.bfsPhase` and `SimpleGraph.dfsPhase` with the bipartite phase-progress theorem `SimpleGraph.hopcroftKarp_terminates_bipartite_le` to give a complete polynomial-time bipartite maximum-matching solver `SimpleGraph.hopcroftKarp` running in `O((n + m + edges.length) * √n)` algebraic operations, a square permutation decision procedure `SimpleGraph.checkPerm` running in `O(edges.length * √n)` operations, a matrix permanent positivity equivalence `SimpleGraph.permanent_pos_iff_checkPerm`, and concrete phase-progress and obstruction witnesses under standard Lean axioms.

**Main declarations**

- `SimpleGraph.hopcroftKarpAux`, `SimpleGraph.hopcroftKarp`, `SimpleGraph.hopcroftKarp_spec`, `SimpleGraph.hopcroftKarp_ops_le`.
- `SimpleGraph.permOfBipartiteMatchVec`, `SimpleGraph.permOfBipartiteMatchVec_mem`, `SimpleGraph.checkPerm`, `SimpleGraph.checkPerm_spec`, `SimpleGraph.checkPerm_ops_le`, `SimpleGraph.permanent_pos_iff_checkPerm`.
- `SimpleGraph.p4Graph`, `SimpleGraph.p4DisjointP2Graph`, `SimpleGraph.p4_phase_progress_witness`, `SimpleGraph.p4DisjointP2_phase_progress_witness`, `SimpleGraph.hopcroftKarp_p4_witness`, `SimpleGraph.checkPerm_k22_witness`, `SimpleGraph.checkPerm_hallObstruction_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Constructive Hopcroft–Karp Solver, Permutation Decision, and Permanent Positivity. (15 declarations; Lovász & Plummer 2009; Kuhn 1955; Kuhn 1956)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Kuhn 1956](https://doi.org/10.1002/nav.3800030404), *Variants of the hungarian method for assignment problems*


### Constructive $O(K^3)$ Hungarian Algorithm for Integral Linear Assignment

`PaperLib.Combinatorics.Optimization.HungarianAlgorithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/HungarianAlgorithm.lean) · 29 public theorems · 24 definitions · 1,365 lines

This module implements and formally verifies the constructive $O(K^3)$ Hungarian (Kuhn–Munkres) algorithm for both minimum-weight and maximum-weight $K \times K$ linear sum assignment over $\mathbb{Z}$ (`Fin K → Fin K → ℤ`), with explicit elementary operation-count tracking and polynomial magnitude bounds on the dual node potentials:

1. **Computable $O(K^3)$ Hungarian engine**: `BipartiteAssignment.HungarianResult`, `BipartiteAssignment.hungarianMinResult`, `BipartiteAssignment.hungarianMinPerm`, `BipartiteAssignment.hungarianMinSteps`, together with maximum-weight counterparts `BipartiteAssignment.hungarianMaxResult`, `BipartiteAssignment.hungarianMaxPerm`, and `BipartiteAssignment.hungarianMaxSteps` obtained via weight negation. The algorithm maintains a partial matching, dual node potentials `(u, v)`, and minimum slack arrays across $K$ augmenting-tree phases, incrementing `steps` at every elementary array scan, minimum search, potential update, slack relaxation, and path augmentation step.
2. **Exact optimality and dual certificates**: `BipartiteAssignment.hungarianMinResult_dual_le`, `BipartiteAssignment.hungarianMinResult_isDualPotentials`, `BipartiteAssignment.hungarianMinResult_tight`, `BipartiteAssignment.hungarianMinResult_duality_eq`, `BipartiteAssignment.hungarianMinPerm_isMinWeightMatching`, `BipartiteAssignment.hungarianMinPerm_optimal`, and their maximum-weight counterparts `BipartiteAssignment.hungarianMaxResult_dual_ge`, `BipartiteAssignment.hungarianMaxResult_tight`, `BipartiteAssignment.hungarianMaxResult_duality_eq`, and `BipartiteAssignment.hungarianMaxPerm_optimal`.
3. **Explicit $O(K^3)$ operation-count bounds**: `BipartiteAssignment.hungarianMinSteps_le` and `BipartiteAssignment.hungarianMaxSteps_le` prove that the exact operation count is bounded by `7 * K ^ 3` for every `K : ℕ` and weight matrix `W` (and is at least `K * K` via `BipartiteAssignment.sq_le_hungarianMinSteps`).
4. **Dual potential magnitude bounds**: When `∀ i j, |W i j| ≤ M`, every row potential satisfies `|u i| ≤ (2 * K + 1) * M` and every column potential satisfies `|v j| ≤ 2 * K * M` for both minimum-weight and maximum-weight runs (`BipartiteAssignment.hungarianMinResult_rowPot_abs_le`, `BipartiteAssignment.hungarianMinResult_colPot_abs_le`, `BipartiteAssignment.hungarianMaxResult_rowPot_abs_le`, `BipartiteAssignment.hungarianMaxResult_colPot_abs_le`).
5. **Concrete `Fin 3` witnesses**: `BipartiteAssignment.hungarianFin3Cost` provides a `3 × 3` integral matrix with negative entries and ties, certifying exact minimum weight `-6`, exact maximum weight `11`, and strict improvement over suboptimal permutations.

**Main declarations**

- `BipartiteAssignment.HungarianResult`, `hungarianMinResult`, `hungarianMinPerm`, `hungarianMinSteps`, `hungarianMaxResult`, `hungarianMaxPerm`, `hungarianMaxSteps`
- `BipartiteAssignment.hungarianMinResult_dual_le`, `hungarianMinResult_isDualPotentials`, `hungarianMinResult_tight`, `hungarianMinResult_duality_eq`, `hungarianMinPerm_isMinWeightMatching`, `hungarianMinPerm_optimal`
- `BipartiteAssignment.hungarianMaxResult_dual_ge`, `hungarianMaxResult_tight`, `hungarianMaxResult_duality_eq`, `hungarianMaxPerm_optimal`
- `BipartiteAssignment.hungarianMinSteps_le`, `hungarianMaxSteps_le`, `sq_le_hungarianMinSteps`
- `BipartiteAssignment.hungarianMinResult_rowPot_abs_le`, `hungarianMinResult_colPot_abs_le`, `hungarianMaxResult_rowPot_abs_le`, `hungarianMaxResult_colPot_abs_le`
- `BipartiteAssignment.hungarianFin3Cost`, `hungarianMinPerm_fin3Cost_weight`, `hungarianMaxPerm_fin3Cost_weight`, `hungarianMinPerm_fin3Cost_strict_beats_swap`, `hungarianMaxPerm_fin3Cost_strict_beats_refl`

**Literature-linked results**

- *theorem, exact match* — Supporting lemmas for Constructive Hungarian Algorithm for Integral Linear Assignment. (8 declarations; Kuhn 1955; Kuhn 1956; Lovász & Plummer 2009)
- *theorem, exact match* — Theorems proved under standard Lean axioms in Constructive Hungarian Algorithm for Integral Linear Assignment. (21 declarations; Kuhn 1955; Kuhn 1956; Lovász & Plummer 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Kuhn 1955](https://doi.org/10.1002/nav.3800020109), *The Hungarian method for the assignment problem*; [Kuhn 1956](https://doi.org/10.1002/nav.3800030404), *Variants of the hungarian method for assignment problems*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Incidence Matrices, Total Unimodularity Criteria, and Bipartite Matching Polytopes

`PaperLib.Combinatorics.Optimization.IncidenceMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/IncidenceMatrix.lean) · 32 public theorems · 3 definitions · 859 lines

This module develops combinatorial criteria for total unimodularity, oriented incidence matrices of directed graphs and their Laplacian factorization, the König–Hoffman–Kruskal characterization of bipartite simple graphs via total unimodularity of unoriented incidence matrices (over arbitrary, possibly infinite vertex types), and integrality of fractional matching polytopes:

- **Combinatorial total unimodularity criteria**: ring-homomorphism pushforward, Poincaré–Veblen–Alexander signed columns, and Heller–Tompkins row bipartitions.
- **Directed incidence matrices and Laplacians**: `Digraph.incMatrix`, zero column sums, coboundary evaluation, universal total unimodularity, and `D.incMatrix R * (D.incMatrix R)ᵀ = G.lapMatrix R`.
- **König odd-cycle theorem and bipartite incidence unimodularity**: equivalence on arbitrary vertex types between `G.IsBipartite`, even simple cycles, and total unimodularity of `G.incMatrix R` over every commutative ring `R`, `ℤ`, and `ℝ`.
- **Fractional matching polytopes**: `SimpleGraph.fractionalMatchingPolytope`, bipartite vertex integrality and integer-hull exactness, and `K₃` sharpness via `SimpleGraph.k3HalfMatching`.

**Main declarations**

- `Matrix.IsTotallyUnimodular.map`, `Matrix.isTotallyUnimodular_of_col_signed`, `Matrix.isTotallyUnimodular_of_row_bipartition`: ring-homomorphism pushforward, Poincaré–Veblen–Alexander signed-column criterion, and Heller–Tompkins row-bipartition criterion.
- `Digraph.incMatrix`, `Digraph.sum_incMatrix_col`, `Digraph.incMatrix_transpose_mulVec_apply`, `Digraph.isTotallyUnimodular_incMatrix`, `Digraph.IsOrientationOf.incMatrix_mul_transpose_eq_lapMatrix`: oriented incidence matrix and graph Laplacian factorization.
- `SimpleGraph.IsBipartite.isTotallyUnimodular_incMatrix`, `SimpleGraph.isTotallyUnimodular_incMatrix_int_iff`, `SimpleGraph.isTotallyUnimodular_incMatrix_real_iff`, `SimpleGraph.bipartite_incMatrix_tfae`: bipartite incidence total unimodularity and König–Hoffman–Kruskal equivalence.
- `SimpleGraph.fractionalMatchingPolytope`, `SimpleGraph.IsBipartite.extremePoints_fractionalMatchingPolytope_subset_intPoints`, `SimpleGraph.IsBipartite.integerHull_fractionalMatchingPolytope_eq`, `SimpleGraph.k3HalfMatching`: fractional matching polytope integrality and `K₃` sharpness.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Incidence Matrices, Total Unimodularity Criteria, and Bipartite Matching Polytopes. (3 declarations; Bourjolly & Pulleyblank 1989; Hoffman & Oppenheim 1978; Lovász & Plummer 2009)
- *theorem, close match* — Theorems proved under standard Lean axioms in Incidence Matrices, Total Unimodularity Criteria, and Bipartite Matching Polytopes. (25 declarations; Bourjolly & Pulleyblank 1989; Hoffman & Oppenheim 1978; Lovász & Plummer 2009)
- *theorem, close match* — Theorems proved under standard Lean axioms in Incidence Matrices, Total Unimodularity Criteria, and Bipartite Matching Polytopes. (4 declarations; Bourjolly & Pulleyblank 1989; Hoffman & Oppenheim 1978; Lovász & Plummer 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Bourjolly & Pulleyblank 1989](https://doi.org/10.1016/0166-218x(92)90273-d), *König-Egerváry graphs, 2-bicritical graphs and fractional matchings*; [Hoffman & Oppenheim 1978](https://doi.org/10.1016/s0167-5060(08)70333-9), *Local Unimodularity in the Matching Polytope*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Goldberg--Tarjan Push--Relabel Maximum Flows in $O(|V|^3)$ Time

`PaperLib.Combinatorics.Optimization.PushRelabel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/PushRelabel.lean) · 46 public theorems · 34 definitions · 1,479 lines

Constructive implementation, correctness, and complexity analysis of the Goldberg--Tarjan **Relabel-to-Front** push--relabel maximum flow algorithm on `Fin N` (`2 ≤ N`), its optimality bridge to `TauCeti.Flow`, and an $O((\max(n, m) + 1)^3)$-operation bipartite supply--demand coupling solver (`checkCoup`).

**Main declarations**

- `prResCap`, `prExcess`, `prPushFlow`, `PRState`, `IsPRInvariant`, `prResReachable`: residual capacity, excess, push update, state record, invariants, and reachability.
- `prInit`, `prRelabelHeight`, `prStep`, `prInit_isPRInvariant`, `prStep_isPRInvariant`: initialization, step transition, and invariant preservation.
- `PRStepKind`, `prRun`, `prCountKind`, `prSolve`, `prSolve_terminated`, `prSolve_ops_le`: transition counts, `< 2 * N` height bound, `10 * N ^ 3` termination, and `ops ≤ 10 * N ^ 3 + N`.
- `prToTauCetiFlow`, `prSolveFlow`, `prToTauCetiFlow_isMaximum`, `prSolveFlow_isMaximum`, `coupCap`, `checkCoupState`, `checkCoupMatrix`, `checkCoup`, `checkCoupState_ops_le`, `exists_isEdgeSupportedCoupling_iff_checkCoup`, `fin4Witness_solve_eq`, `exists_fin2_feasible_checkCoup`, `exists_fin2_infeasible_checkCoup`: `TauCeti.Flow` optimality, bipartite coupling solver, and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Goldberg--Tarjan Push--Relabel Maximum Flows in Time. (25 declarations; Fleischer & Iwata 2003; Hochbaum 2008; Chandran & Hochbaum 2009)
- *theorem, close match* — Theorems proved under standard Lean axioms in Goldberg--Tarjan Push--Relabel Maximum Flows in Time. (21 declarations; Fleischer & Iwata 2003; Hochbaum 2008; Chandran & Hochbaum 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Fleischer & Iwata 2003](https://doi.org/10.1016/s0166-218x(02)00458-4), *A push-relabel framework for submodular function minimization and applications to parametric optimization*; [Hochbaum 2008](https://doi.org/10.1287/opre.1080.0524), *The Pseudoflow Algorithm: A New Algorithm for the Maximum-Flow Problem*; [Chandran & Hochbaum 2009](https://doi.org/10.1287/opre.1080.0572), *A Computational Study of the Pseudoflow and Push-Relabel Algorithms for the Maximum Flow Problem*


### Quadratic Assignment Problems and Koopmans–Beckmann Trace Identities

`PaperLib.Combinatorics.Optimization.QuadraticAssignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/QuadraticAssignment.lean) · 69 public theorems · 7 definitions · 644 lines

This module develops Lawler's four-index Quadratic Assignment Problem (QAP), its diagonal specialization to the Linear Assignment Problem (`ProbabilityTheory.matchingCost` and `ProbabilityTheory.minAssignmentCost`), and the Koopmans–Beckmann two-matrix QAP formulation with its permutation-matrix trace representations:

1. **Lawler's four-index Quadratic Assignment Problem**: the quadratic assignment objective `QuadraticAssignment.quadAssignmentCost`, optimal value `QuadraticAssignment.minQuadAssignmentCost`, chosen minimizer `QuadraticAssignment.optQuadAssignmentPerm`, and optimality predicate `QuadraticAssignment.IsQuadAssignmentMin`, together with linearity, monotonicity, reindexing invariance, finite-infimum attainment, constant-shift formulas, and diagonal specialization to `ProbabilityTheory.matchingCost` and `ProbabilityTheory.minAssignmentCost`.
2. **Koopmans–Beckmann matrix QAP and trace representations**: the two-matrix objective `QuadraticAssignment.koopmansBeckmannCost`, its equivalence with `QuadraticAssignment.quadAssignmentCost`, permutation-matrix conjugation `(σ.permMatrix ℝ * B * (σ.permMatrix ℝ)ᵀ) i k = B (σ i) (σ k)`, and the trace formulas `QuadraticAssignment.koopmansBeckmannCost_eq_trace_transpose_mul` and `QuadraticAssignment.koopmansBeckmannCost_eq_trace_mul_transpose`.
3. **Nontrivial two-point optimality and non-optimality witnesses**: explicit `Fin 2` diagonal witnesses showing that `QuadraticAssignment.IsQuadAssignmentMin` holds at a non-identity permutation and fails at a suboptimal permutation on a `[Nontrivial]` finite carrier.

**Main declarations**

- `QuadraticAssignment.quadAssignmentCost`, `QuadraticAssignment.minQuadAssignmentCost`, `QuadraticAssignment.optQuadAssignmentPerm`, `QuadraticAssignment.IsQuadAssignmentMin`: Lawler four-index QAP objective, optimal value, chosen minimizer, and optimality predicate.
- `QuadraticAssignment.quadAssignmentCost_ite_eq_matchingCost`, `QuadraticAssignment.minQuadAssignmentCost_ite_eq_minAssignmentCost`: diagonal embedding of `ProbabilityTheory.matchingCost` and `ProbabilityTheory.minAssignmentCost` into QAP.
- `QuadraticAssignment.koopmansBeckmannCost`, `QuadraticAssignment.koopmansBeckmannCost_eq_quadAssignmentCost`, `QuadraticAssignment.permMatrix_mul_mul_transpose_permMatrix_apply`, `QuadraticAssignment.koopmansBeckmannCost_eq_trace_transpose_mul`, `QuadraticAssignment.koopmansBeckmannCost_eq_trace_mul_transpose`: Koopmans–Beckmann matrix QAP objective, permutation-matrix conjugation, and trace identities.
- `QuadraticAssignment.exists_nontrivial_isQuadAssignmentMin`, `QuadraticAssignment.exists_nontrivial_not_isQuadAssignmentMin`: `[Nontrivial]` positive and negative witnesses for `QuadraticAssignment.IsQuadAssignmentMin`.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Quadratic Assignment Problems and Koopmans–Beckmann Trace Identities. (25 declarations; Koopmans & Beckmann 1957; Hahn, Grant & Hall 1998)
- *theorem, close match* — Supporting lemmas for Quadratic Assignment Problems and Koopmans–Beckmann Trace Identities. (23 declarations; Koopmans & Beckmann 1957; Hahn, Grant & Hall 1998)
- *theorem, close match* — Theorems proved under standard Lean axioms in Quadratic Assignment Problems and Koopmans–Beckmann Trace Identities. (21 declarations; Koopmans & Beckmann 1957; Hahn, Grant & Hall 1998)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Koopmans & Beckmann 1957](https://doi.org/10.2307/1907742), *Assignment Problems and the Location of Economic Activities*; [Hahn, Grant & Hall 1998](https://doi.org/10.1016/s0377-2217(97)00063-5), *A branch-and-bound algorithm for the quadratic assignment problem based on the Hungarian method*


### Stable Matchings, Deferred Acceptance, and the Rural Hospitals Theorem

`PaperLib.Combinatorics.Optimization.StableMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Optimization/StableMatching.lean) · 61 public theorems · 20 definitions · 1,313 lines

Combinatorial theory of two-sided one-to-one stable matchings under strict linear preferences and arbitrary pairwise admissibility relations on finite markets `(U, V)`:

1. **Matchings, admissibility, blocking pairs, and stability**: `StableMatching.IsMatching`, `StableMatching.matchedLeft`, `StableMatching.matchedRight`, `StableMatching.IsAdmissible`, `StableMatching.IsBlocking`, `StableMatching.IsStable`, and `StableMatching.stableMatchings`.
2. **Score-based equivalence**: `StableMatching.IsScoreBlocking`, `StableMatching.IsScoreStable`, and `StableMatching.isScoreStable_iff_isStable`.
3. **Sequential deferred acceptance**: `StableMatching.ProposalState`, `StableMatching.proposeStep`, termination within `Fintype.card U * Fintype.card V` steps, `StableMatching.galeShapley`, `StableMatching.isStable_galeShapley`, and `StableMatching.stableMatchings_nonempty`.
4. **Optimality, pessimality, and Rural Hospitals**: `StableMatching.galeShapley_left_optimal`, `StableMatching.galeShapley_right_pessimal`, `StableMatching.matchedLeft_eq_of_isStable`, `StableMatching.matchedRight_eq_of_isStable`, and `StableMatching.card_eq_of_isStable`.
5. **Total rank and matched-partner invariance**: `StableMatching.totalRankLeft`, `StableMatching.totalRankRight`, `StableMatching.totalRankLeft_eq_matchedRight`, `StableMatching.totalRankRight_eq_matchedLeft`, `StableMatching.totalRankLeft_galeShapley_le`, and `StableMatching.totalRankRight_le_galeShapley`.
6. **Concrete witnesses and sharpness**: `StableMatching.stableMatching_witness_partial_fin3` and `StableMatching.stableMatching_witness_multi_fin2`.

**Main declarations**

- `StableMatching.IsMatching`, `StableMatching.matchedLeft`, `StableMatching.matchedRight`, `StableMatching.IsAdmissible`, `StableMatching.IsBlocking`, `StableMatching.IsStable`, `StableMatching.stableMatchings`
- `StableMatching.IsScoreBlocking`, `StableMatching.IsScoreStable`, `StableMatching.isScoreStable_iff_isStable`
- `StableMatching.ProposalState`, `StableMatching.proposeStep`, `StableMatching.galeShapley`, `StableMatching.isStable_galeShapley`, `StableMatching.stableMatchings_nonempty`
- `StableMatching.galeShapley_left_optimal`, `StableMatching.galeShapley_right_pessimal`, `StableMatching.matchedLeft_eq_of_isStable`, `StableMatching.matchedRight_eq_of_isStable`, `StableMatching.card_eq_of_isStable`
- `StableMatching.totalRankLeft`, `StableMatching.totalRankRight`, `StableMatching.totalRankLeft_eq_matchedRight`, `StableMatching.totalRankRight_eq_matchedLeft`, `StableMatching.totalRankLeft_galeShapley_le`, `StableMatching.totalRankRight_le_galeShapley`
- `StableMatching.stableMatching_witness_partial_fin3`, `StableMatching.stableMatching_witness_multi_fin2`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Stable Matchings, Deferred Acceptance, and the Rural Hospitals Theorem. (25 declarations; Gale & Sotomayor 1985; Roth 1986; Rothblum 1992; Adachi 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Stable Matchings, Deferred Acceptance, and the Rural Hospitals Theorem. (25 declarations; Gale & Sotomayor 1985; Roth 1986; Rothblum 1992; Adachi 2000)
- *theorem, close match* — Theorems proved under standard Lean axioms in Stable Matchings, Deferred Acceptance, and the Rural Hospitals Theorem. (11 declarations; Gale & Sotomayor 1985; Roth 1986; Rothblum 1992; Adachi 2000)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Gale & Sotomayor 1985](https://doi.org/10.1016/0166-218x(85)90074-5), *Some remarks on the stable matching problem*; [Roth 1986](https://doi.org/10.2307/1913160), *On the Allocation of Residents to Rural Hospitals: A General Property of Two-Sided Matching Markets*; [Rothblum 1992](https://doi.org/10.1007/bf01586041), *Characterization of stable matchings as extreme points of a polytope*; [Adachi 2000](https://doi.org/10.1016/s0165-1765(99)00241-4), *On a characterization of stable matchings*


