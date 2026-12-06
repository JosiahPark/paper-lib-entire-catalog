# Order Polytope

Area `PaperLib.Combinatorics.OrderPolytope` of DeepMind's PaperLib: 20 modules, 718 public theorems, 197 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 44 | Order Polytopes, Lattice Points, and Poset Width |
| `CanonicalTriangulation` | 37 | The Canonical Triangulation and Normalized Volume of an Order Polytope |
| `ChainPolynomial` | 32 | Chain Polynomials, Birkhoff Maximal Chains, and Stanley's Triangulation Formula |
| `ChainPolytope` | 64 | Chain Polytopes, Stanley's Transfer Map, Chain-Order Polytopes, and the Poset $X$ |
| `EdgeCount` | 13 | Edge Characterizations and Edge-Count Equality for Order and Chain Polytopes |
| `Ehrhart` | 44 | Ehrhart Series, $h^*$-Polynomials, and Stanley's $P$-Partition Theorem for Order Polytopes |
| `EhrhartPolynomial` | 55 | Ehrhart Polynomials, Dual Invariance, and Reverse Natural Labelings for Order Polytopes |
| `Facets` | 23 | Facets of Order and Chain Polytopes and Hibi–Li Unimodular Equivalence |
| `FlagHVector` | 31 | Flag $f$- and $h$-Vectors and Label-Independence of Descent Sets |
| `Marked` | 88 | Marked Chain-Order Polytopes and Regular Marked Posets |
| `MarkedFacetCount` | 7 | Facet Enumeration for Marked Chain-Order Polytopes |
| `MarkedFacets` | 18 | Facets of Marked Chain-Order Polytopes |
| `MarkedSatChain` | 36 | Marked Saturated Chains, Chain-Count Recursion, and Marked Star Weights |
| `MarkedUnimodular` | 4 | Non-Star Affine and Unimodular Equivalence of Marked Chain-Order Polytopes |
| `OrderPolynomial` | 20 | Order Polynomials of Finite Posets and MacMahon's Box Product Formula |
| `Reciprocity` | 18 | Topological Interior, Strict $P$-Partitions, and Ehrhart–Macdonald Reciprocity for Order Polytopes |
| `Switch` | 43 | Fourier's Switch Operation on Chain-Order Polytopes |
| `TwinnedChain` | 45 | Twinned Chain Polytopes, Direct Sums, and Twinned Maximal Chains |
| `TwinnedChainPolar` | 12 | Polar Polytope, Reflexivity, and Tsuchiya's Facet Formula for Twinned Chain Polytopes |
| `Volume` | 84 | Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula |

### Order Polytopes, Lattice Points, and Poset Width

`PaperLib.Combinatorics.OrderPolytope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Basic.lean) · 44 public theorems · 8 definitions · 631 lines

Foundational definitions and structural theorems for the order polytope $\mathcal{O}(P)$ of a poset $P$, its extreme-point characterization via indicator vectors of upper order ideals, its integer dilation lattice points $k \mathcal{O}(P) \cap \mathbb{Z}^P$, and finite poset width.

**Main declarations**

- `Order.orderPolytope`, `Order.convex_orderPolytope`, `Order.orderPolytope_nonempty`: the order polytope $\mathcal{O}(P) \subseteq \mathbb{R}^P$ and its convexity and nonemptiness.
- `UpperSet.charVec`, `Order.orderPolytope_eq_convexHull`, `Order.extremePoints_orderPolytope`, `UpperSet.equivExtremePointsOrderPolytope`: indicator vectors of upper order ideals and the bijection with the extreme points of $\mathcal{O}(P)$.
- `Order.orderPolytopeLatticeSet`, `Order.mem_orderPolytopeLatticeSet_iff_mem_smul`, `Order.orderPolytopeLatticeEquivOrderHom`, `Order.orderPolytopeLatticeCount`, `Order.orderPolytopeLatticeCount_eq_card_orderHom`, `Order.orderPolytopeLatticeCount_zero`: integer dilation lattice points of $\mathcal{O}(P)$ and their bijection with order-preserving maps $P \to \{0, \dots, k\}$.
- `Order.antichainFinset`, `Order.posetWidth`, `Order.posetWidth_le_iff_hasBoundedAntichainWidth`, `Order.posetWidth_le_two_of_union_two_chains`, `Order.posetWidth_eq_of_orderIso`: finite poset width, its bridge to `Order.HasBoundedAntichainWidth`, chain-cover bounds, and order-isomorphism invariance.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Order Polytopes, Lattice Points, and Poset Width. (12 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Order Polytopes, Lattice Points, and Poset Width. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Order Polytopes, Lattice Points, and Poset Width. (7 declarations; Stanley 1986; Stanley 1972; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### The Canonical Triangulation and Normalized Volume of an Order Polytope

`PaperLib.Combinatorics.OrderPolytope.CanonicalTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/CanonicalTriangulation.lean) · 37 public theorems · 9 definitions · 979 lines

This module formalizes Stanley's canonical unimodular triangulation of the order polytope $\mathcal{O}(P)$ of a finite partially ordered set $P$ on the `PaperLib.PointConfiguration` interface: the indicator vertex configuration `Order.orderPolytopeConfig P : UpperSet P → (P → ℝ)` and normalized volume `Order.orderPolytopeNormalizedVolume P`, the suffix upper-set chains `Order.canonicalUpperSet e h` and unimodular braid simplices `Order.canonicalSimplex e h` of linear extensions, the maximal-chain and linear-extension descriptions of `Order.canonicalTriangulation P`, face-to-face chain intersections, Stanley's unimodular triangulation and volume theorems, and the width-$2$ diamond witness `Bool × Bool`.

**Main declarations**

- `Order.orderPolytopeConfig`, `Order.configHull_orderPolytopeConfig`, `Order.mem_extremePoints_orderPolytopeConfig`, `Order.isFullDim_orderPolytopeConfig`, `Order.orderPolytopeNormalizedVolume`, `Order.orderPolytopeNormalizedVolume_eq`: vertex configuration and normalized volume of $\mathcal{O}(P)$.
- `Order.canonicalUpperSet`, `Order.canonicalSimplex`, `Order.simplexHull_canonicalSimplex`, `Order.isUnimodularSimplex_canonicalSimplex`: suffix upper sets and unimodular braid simplices of linear extensions.
- `Order.canonicalTriangulation`, `Order.mem_canonicalTriangulation_iff_isChain`, `Order.linearExtensionEquivCanonicalTriangulation`: maximal-chain and linear-extension descriptions of the canonical triangulation.
- `Order.simplexHull_orderPolytopeConfig_inter_of_isChain`, `Order.isUnimodularTriangulation_canonicalTriangulation`, `Order.card_canonicalTriangulation_eq_linearExtensionCount`, `Order.orderPolytopeNormalizedVolume_eq_linearExtensionCount`, `Order.volume_real_orderPolytope_eq_linearExtensionCount_div`: Stanley's canonical unimodular triangulation and volume formulas.
- `Order.card_canonicalTriangulation_bool_prod_bool`, `Order.orderPolytopeNormalizedVolume_bool_prod_bool`, `Order.volume_real_orderPolytope_bool_prod_bool_eq`: concrete witness on `Bool × Bool`.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for The Canonical Triangulation and Normalized Volume of an Order Polytope. (10 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in The Canonical Triangulation and Normalized Volume of an Order Polytope. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in The Canonical Triangulation and Normalized Volume of an Order Polytope. (2 declarations; Stanley 1986; Stanley 1972; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Chain Polynomials, Birkhoff Maximal Chains, and Stanley's Triangulation Formula

`PaperLib.Combinatorics.OrderPolytope.ChainPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/ChainPolynomial.lean) · 32 public theorems · 13 definitions · 1,411 lines

This module develops the chain polynomial and canonical triangulation theory for finite partially ordered sets and their order polytopes under standard Lean axioms (Stanley, *Discrete Comput. Geom.* 1 (1986), 9–23):

1. **Finite poset chains and chain polynomials**: defines `Order.posetChainFinset Q k`, `Order.posetChainCount Q k`, and `Order.posetChainPoly Q` for finite partial orders `Q`, together with order-duality, linear-order, order-isomorphism, and top/bottom factorization identities (`Order.posetChainPoly_eq_mul_one_add_X_subtype_ne_top` and `Order.posetChainPoly_eq_mul_one_add_X_subtype_ne_bot`).
2. **Birkhoff maximal-chain bijection**: constructs the explicit equivalence `UpperSet.maximalChainEquivLinearExtension` between maximal chains `Fin (|P| + 1) ↪o UpperSet P` in the distributive lattice of upper sets and linear extensions of `P`, proving `Order.posetChainCount_upperSet_card_succ`.
3. **Stanley's canonical triangulation formula**: establishes the stars-and-bars lattice-point decomposition `Order.orderPolytopeLatticeCount_eq_sum_properUpperSet_posetChainCount` and deduces Stanley's chain-count formulas for `Order.orderPolytopeHStarPoly P`, verified on `UpperSet (Fin 2)`.

**Main declarations**

- `Order.posetChainFinset`, `Order.posetChainCount`, `Order.posetChainPoly`: finite poset chain finsets, chain counts, and chain polynomials.
- `Order.posetChainPoly_eq_mul_one_add_X_subtype_ne_top`, `Order.posetChainPoly_eq_mul_one_add_X_subtype_ne_bot`: top and bottom factorization of chain polynomials for bounded finite partial orders.
- `UpperSet.maximalChainEquivLinearExtension`, `Order.posetChainCount_upperSet_card_succ`: Birkhoff's bijection between maximal chains of `UpperSet P` and linear extensions of `P`.
- `Order.orderPolytopeLatticeCount_eq_sum_properUpperSet_posetChainCount`, `Order.orderPolytopeHStarPoly_eq_sum_properUpperSet_posetChainCount`, `Order.orderPolytopeHStarPoly_eq_sum_upperSet_posetChainCount`: Stanley's canonical triangulation chain-count formulas for the order polytope Ehrhart and $h^*$-polynomials.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Chain Polynomials, Birkhoff Maximal Chains, and Stanley's Triangulation Formula. (2 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Chain Polynomials, Birkhoff Maximal Chains, and Stanley's Triangulation Formula. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Chain Polynomials, Birkhoff Maximal Chains, and Stanley's Triangulation Formula. (5 declarations; Stanley 1986; Stanley 1972; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Chain Polytopes, Stanley's Transfer Map, Chain-Order Polytopes, and the Poset $X$

`PaperLib.Combinatorics.OrderPolytope.ChainPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/ChainPolytope.lean) · 64 public theorems · 11 definitions · 1,125 lines

This module develops Stanley's chain polytope $\mathcal{C}(P)$ and piecewise-linear transfer map $\phi : \mathcal{O}(P) \to \mathcal{C}(P)$, the chain-order polytopes $\mathcal{O}_I(P)$ interpolating between $\mathcal{O}(P)$ and $\mathcal{C}(P)$ along an order ideal $I$, and the five-element poset $X$ governing unimodular equivalence and face-vector inequalities between $\mathcal{O}(P)$ and $\mathcal{C}(P)$.

**Main declarations**

- `Order.chainPolytope`, `Order.convex_chainPolytope`, `Order.isCompact_chainPolytope`, `Order.isConvexPolyhedron_chainPolytope`, `Order.isCompactPolyhedron_chainPolytope`, `Order.isPolytope_chainPolytope`: $\mathcal{C}(P) \subseteq \mathbb{R}^P$ and its convexity, compactness, polyhedrality, and polytopality.
- `Order.Antichain.charVec`, `Order.stanleyTransfer`, `Order.stanleyTransferInv`, `Order.stanleyTransfer_stanleyTransferInv`, `Order.stanleyTransferInv_stanleyTransfer`, `Order.chainPolytope_eq_convexHull`, `Order.extremePoints_chainPolytope`, `Order.Antichain.equivExtremePointsChainPolytope`, `Order.card_extremePoints_orderPolytope_eq_chainPolytope`: antichain indicator vectors, Stanley's transfer bijection, the vertex characterization of $\mathcal{C}(P)$, and vertex-count equality.
- `Order.isPolytope_orderPolytope`, `Order.isCompactPolyhedron_orderPolytope`, `Order.affineDim_orderPolytope`, `Order.affineDim_chainPolytope`: polytopality and full dimensionality of $\mathcal{O}(P)$ and $\mathcal{C}(P)$.
- `Order.chainOrderPolytope`, `Order.chainOrderPolytope_bot`, `Order.chainOrderPolytope_top`, `Order.isConvexPolyhedron_chainOrderPolytope`, `Order.isCompact_chainOrderPolytope`, `Order.isCompactPolyhedron_chainOrderPolytope`, `Order.isPolytope_chainOrderPolytope`, `Order.exists_mem_interior_chainOrderPolytope`, `Order.affineDim_chainOrderPolytope`: chain-order polytopes $\mathcal{O}_I(P)$, boundary identities, compactness, polytopality, and full dimensionality.
- `Order.image_orderPolytope_orderIso`, `Order.image_chainPolytope_orderIso`, `Order.image_chainOrderPolytope_orderIso`: transport under order isomorphisms.
- `Order.PosetX`, `Order.ContainsPosetX`, `Order.containsPosetX_iff_exists`, `Order.containsPosetX_posetX`, `Order.not_containsPosetX_linearOrder`, `Order.ContainsPosetX.five_le_card`, `Order.ContainsPosetX.of_orderEmbedding`, `Order.ContainsPosetX.withBot`: the five-element poset $X$ and induced-subposet containment.

**Literature-linked results**

- *theorem, exact match* — Supporting lemmas for Chain Polytopes, Stanley's Transfer Map, Chain-Order Polytopes, and the Poset X. (7 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, exact match* — Theorems proved under standard Lean axioms in Chain Polytopes, Stanley's Transfer Map, Chain-Order Polytopes, and the Poset X. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, exact match* — Theorems proved under standard Lean axioms in Chain Polytopes, Stanley's Transfer Map, Chain-Order Polytopes, and the Poset X. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, exact match* — Theorems proved under standard Lean axioms in Chain Polytopes, Stanley's Transfer Map, Chain-Order Polytopes, and the Poset X. (7 declarations; Stanley 1986; Stanley 1972; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Edge Characterizations and Edge-Count Equality for Order and Chain Polytopes

`PaperLib.Combinatorics.OrderPolytope.EdgeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/EdgeCount.lean) · 13 public theorems · 5 definitions · 1,202 lines

This module characterizes the 1-dimensional faces (edges) of the order polytope $\mathcal{O}(P)$ and the chain polytope $\mathcal{C}(P)$ of a finite partially ordered set $P$, constructs the explicit bijection of Hibi–Li–Sahara–Shikama between the edges of $\mathcal{O}(P)$ and the edges of $\mathcal{C}(P)$, and deduces that $f_1(\mathcal{O}(P)) = f_1(\mathcal{C}(P))$ for every finite poset $P$.

**Main declarations**

- `Order.IsCompConnected`, `Order.isCompConnected_def`, `Order.isCompConnected_iff`, `Order.isCompConnected_iff_not_exists_partition`, `Order.isCompConnected_singleton`, `Order.not_isCompConnected_empty`, `Order.isCompConnected_orderIso`: comparability-graph connectivity for subsets of a poset.
- `Order.isEdge_orderPolytope_iff`: exact characterization of edges of $\mathcal{O}(P)$ as segments `convexHull ℝ {U₁.charVec, U₂.charVec}` for pairs of upper sets `U₁ ⊂ U₂` with comparability-connected difference `U₂ \ U₁`.
- `Order.isEdge_chainPolytope_iff`: exact characterization of edges of $\mathcal{C}(P)$ as segments `convexHull ℝ {A₁.charVec, A₂.charVec}` for distinct antichains `A₁ ≠ A₂` with comparability-connected symmetric difference `symmDiff A₁ A₂`.
- `Order.orderPolytopeEdgeEquivChainPolytopeEdge`: explicit bijection between the edges of $\mathcal{O}(P)$ and the edges of $\mathcal{C}(P)$ (Hibi–Li–Sahara–Shikama).
- `Order.faceCount_orderPolytope_one_eq_chainPolytope`: $f_1(\mathcal{O}(P)) = f_1(\mathcal{C}(P))$ for every finite poset $P$.
- Concrete witnesses on `Fin 2` and `Order.Antichain.DiscreteTwo`: `Order.isEdge_orderPolytope_fin_two`, `Order.not_isEdge_orderPolytope_discreteTwo_diag`, `Order.isEdge_chainPolytope_fin_two`, `Order.not_isEdge_chainPolytope_discreteTwo_diag`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Edge Characterizations and Edge-Count Equality for Order and Chain Polytopes. (13 declarations; Stanley 1986; Hibi & Li 2016; Hibi & Li 2015)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Hibi & Li 2016](https://doi.org/10.7146/math.scand.a-23291), *Unimodular Equivalence of Order and Chain Polytopes*; [Hibi & Li 2015](https://doi.org/10.1007/s40306-015-0115-2), *Chain Polytopes and Algebras with Straightening Laws*


### Ehrhart Series, $h^*$-Polynomials, and Stanley's $P$-Partition Theorem for Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.Ehrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Ehrhart.lean) · 44 public theorems · 15 definitions · 807 lines

This module develops natural labelings, the Jordan–Hölder set $\mathcal{L}(P, \omega)$, the $(P, \omega)$-Eulerian polynomial $W_{P, \omega}(t)$, the Ehrhart series and intrinsic $h^*$-polynomial $h^*(\mathcal{O}(P); t)$ of the order polytope of a finite poset, and proves Stanley's $P$-partition triangulation theorem identifying $h^*(\mathcal{O}(P); t)$ with $W_{P, \omega}(t)$ for every natural labeling $\omega$.

**Main declarations**

- `Order.IsNaturalLabeling`, `Order.isNaturalLabeling_iff_isLinearExtension_symm`, `Order.naturalLabeling`, `Order.isNaturalLabeling_naturalLabeling`, `Order.exists_isNaturalLabeling`: natural labelings of a poset and existence via `Equiv.exists_isLinearExtension`.
- `Order.jordanHolderSet`, `Order.mem_jordanHolderSet`, `Order.mem_jordanHolderSet_iff_isNaturalLabeling`, `Order.mem_jordanHolderSet_iff_oneLine`, `Order.one_mem_jordanHolderSet_of_isNaturalLabeling`: the Jordan–Hölder set $\mathcal{L}(P, \omega)$ of permutations whose inverses yield linear extensions.
- `Order.posetEulerianPolyNat`, `Order.posetEulerianPoly`, `Order.canonicalPosetEulerianPolyNat`, `Order.canonicalPosetEulerianPoly`: the $(P, \omega)$-Eulerian polynomial $W_{P, \omega}(t)$ over $\mathbb{N}[X]$ and $\mathbb{R}[X]$, its coefficient and degree API, and the canonical $P$-Eulerian polynomial $W_P(t)$.
- `Order.orderPolytopeEhrhartSeries`, `Order.orderPolytopeHStarPoly`: the Ehrhart formal power series of $\mathcal{O}(P)$ and its intrinsic $h^*$-polynomial $h^*(\mathcal{O}(P); t) = [(1 - t)^{|P| + 1} \mathrm{Ehr}_{\mathcal{O}(P)}(t)]_{\le |P|}$.
- `Order.IsSigmaCompatible`, `Order.orderPolytopeLatticeCount_eq_sum_jordanHolderSet_choose`, `Order.one_sub_X_pow_mul_orderPolytopeEhrhartSeries_eq_posetEulerianPoly`, `Order.orderPolytopeHStarPoly_eq_posetEulerianPoly`, `Order.posetEulerianPoly_eq_of_isNaturalLabeling`, `Order.orderPolytopeHStarPoly_eq_canonicalPosetEulerianPoly`, `Order.posetEulerianPoly_eq_canonicalPosetEulerianPoly`, `Order.one_sub_X_pow_mul_orderPolytopeEhrhartSeries`, `Order.coeff_orderPolytopeHStarPoly_nonneg`: Stanley's $P$-partition decomposition via stable sorting, the Ehrhart–Eulerian identity $h^*(\mathcal{O}(P); t) = W_{P, \omega}(t)$, independence of natural labeling, rationality of the Ehrhart series, and nonnegativity of $h^*$-coefficients.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Ehrhart Series, -Polynomials, and Stanley's P-Partition Theorem for Order Polytopes. (4 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ehrhart Series, -Polynomials, and Stanley's P-Partition Theorem for Order Polytopes. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ehrhart Series, -Polynomials, and Stanley's P-Partition Theorem for Order Polytopes. (15 declarations; Stanley 1986; Stanley 1972; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Ehrhart Polynomials, Dual Invariance, and Reverse Natural Labelings for Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.EhrhartPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/EhrhartPolynomial.lean) · 55 public theorems · 7 definitions · 878 lines

This module develops the polynomial Ehrhart theory of the order polytope $\mathcal{O}(P)$ of a finite partially ordered set $P$ under standard Lean axioms, connecting the formal power series and Eulerian $h^*$-polynomial theory of `PaperLib.Combinatorics.OrderPolytope.Ehrhart`, `PaperLib.Combinatorics.OrderPolytope.OrderPolynomial`, and `PaperLib.Combinatorics.LatticePolytope.Ehrhart` to polynomial invariants in $\mathbb{R}[X]$ (Stanley, *Discrete Comput. Geom.* 1 (1986), 9–23; Beck and Robins, *Computing the Continuous Discretely*, 2nd ed., 2015; Athanasiadis, *J. Reine Angew. Math.* 583 (2005), 163–174):

1. **Canonical Ehrhart polynomial, order-polynomial bridge, degree, volume, and positivity**: constructs `Order.orderPolytopeEhrhartPoly P : ℝ[X]` in the Hilbert-polynomial binomial basis, proves unique interpolation on $\mathbb{N}$ and the shift identity $L_{\mathcal{O}(P)}(X) = \Omega(P; X + 1)$ relating `Order.orderPolytopeEhrhartPoly` to `Order.orderPolynomial`, evaluates its constant term, binomial expansion via `Ring.choose` and rising-factorial products, exact degree $|P|$, Euclidean volume leading coefficient $e(P) / |P|!$, normalized lattice volume `Order.orderPolytopeNormVol P = e(P)` equal to $h^*(\mathcal{O}(P); 1)$, and defines the coefficient-nonnegativity predicate `Order.IsEhrhartPositive P`.
2. **Order-isomorphism invariance, order-dual symmetry, and reverse natural labelings**: establishes invariance of lattice counts, Ehrhart series, $h^*$-polynomials, Ehrhart polynomials, normalized volumes, and Ehrhart positivity under `OrderIso` and passage to the order dual $P^{\mathrm{op}}$, and expresses $h^*(\mathcal{O}(P); X)$ as the ascent-generating polynomial over linear extensions with respect to any reverse natural labeling (`Order.IsReverseNaturalLabeling`).
3. **Diamond poset benchmark**: evaluates $h^*(\mathcal{O}(P); X)$, $L_{\mathcal{O}(P)}(X)$, and Ehrhart positivity explicitly on $\mathrm{Fin}\, 2 \times \mathrm{Fin}\, 2$.

**Main declarations**

- `Order.orderPolytopeEhrhartPoly`, `Order.eval_nat_orderPolytopeEhrhartPoly`, `Order.eq_orderPolytopeEhrhartPoly_of_eval_nat`, `Order.orderPolytopeEhrhartPoly_eq_map_orderPolynomial_comp`, `Order.eval_orderPolytopeEhrhartPoly_eq_sum_choose`, `Order.eval_orderPolytopeEhrhartPoly_eq_sum_prod`: canonical Ehrhart polynomial of $\mathcal{O}(P)$, natural-number interpolation, uniqueness, shift bridge to `Order.orderPolynomial`, and binomial expansions.
- `Order.orderPolytopeNormVol`, `Order.orderPolytopeHStarPoly_eval_one`, `Order.degree_orderPolytopeEhrhartPoly`, `Order.natDegree_orderPolytopeEhrhartPoly`, `Order.leadingCoeff_orderPolytopeEhrhartPoly`, `Order.factorial_mul_leadingCoeff_orderPolytopeEhrhartPoly`, `Order.IsEhrhartPositive`: normalized volume, $h^*(1) = e(P)$, exact degree, leading-coefficient formulas, and Ehrhart positivity.
- `OrderIso.orderPolytopeHStarPoly_eq`, `OrderIso.orderPolytopeEhrhartPoly_eq`, `OrderIso.orderPolytopeNormVol_eq`, `OrderIso.isEhrhartPositive_iff`, `Order.orderPolytopeHStarPoly_orderDual`, `Order.orderPolytopeEhrhartPoly_orderDual`, `Order.isEhrhartPositive_orderDual_iff`: `OrderIso` and order-dual invariance.
- `Order.IsReverseNaturalLabeling`, `Order.linearExtensionAscentCount`, `Order.orderPolytopeHStarPoly_eq_posetEulerianPoly_orderDual`, `Order.orderPolytopeHStarPoly_eq_sum_linearExtension_of_isReverseNaturalLabeling`, `Order.coeff_orderPolytopeHStarPoly_of_isReverseNaturalLabeling`: reverse natural labelings and ascent-generating expansion of $h^*(\mathcal{O}(P); X)$ over linear extensions.
- `Order.orderPolytopeHStarPoly_fin_two_prod`, `Order.orderPolytopeEhrhartPoly_fin_two_prod`, `Order.isEhrhartPositive_fin_two_prod`: closed-form invariants and Ehrhart positivity on $\mathrm{Fin}\, 2 \times \mathrm{Fin}\, 2$.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Ehrhart Polynomials, Dual Invariance, and Reverse Natural Labelings for Order Polytopes. (5 declarations; Stanley 1986; Stanley 1972; Liu & Tsuchiya 2019)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ehrhart Polynomials, Dual Invariance, and Reverse Natural Labelings for Order Polytopes. (25 declarations; Stanley 1986; Stanley 1972; Liu & Tsuchiya 2019)
- *theorem, close match* — Theorems proved under standard Lean axioms in Ehrhart Polynomials, Dual Invariance, and Reverse Natural Labelings for Order Polytopes. (25 declarations; Stanley 1986; Stanley 1972; Liu & Tsuchiya 2019)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Liu & Tsuchiya 2019](https://doi.org/10.1016/j.aam.2019.03.004), *Stanley's non-Ehrhart-positive order polytopes*


### Facets of Order and Chain Polytopes and Hibi–Li Unimodular Equivalence

`PaperLib.Combinatorics.OrderPolytope.Facets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Facets.lean) · 23 public theorems · 14 definitions · 1,267 lines

This module develops the exact facet characterizations of Stanley's order polytope $\mathcal{O}(P)$ and chain polytope $\mathcal{C}(P)$ for a finite partial order $P$, evaluates their facet counts on the five-element poset $X$ to show $\mathcal{O}(X)$ and $\mathcal{C}(X)$ are not unimodularly equivalent, and constructs the explicit unimodular affine equivalence between $\mathcal{O}(P)$ and $\mathcal{C}(P)$ whenever $P$ does not contain $X$ as an induced subposet.

**Main declarations**

- `Order.orderMinFacet`, `Order.orderMaxFacet`, `Order.orderCovFacet`, `Order.isFacet_orderMinFacet`, `Order.isFacet_orderMaxFacet`, `Order.isFacet_orderCovFacet`, `Order.isFacet_orderPolytope_iff`, `Order.orderPolytopeFacetEquiv`, `Order.faceCount_orderPolytope_facets`: exact facet classification and facet count of $\mathcal{O}(P)$ via minimal elements, maximal elements, and cover relations of $P$.
- `Order.chainZeroFacet`, `Order.chainMaxChainFacet`, `Order.isFacet_chainZeroFacet`, `Order.isFacet_chainMaxChainFacet`, `Order.isFacet_chainPolytope_iff`, `Order.chainPolytopeFacetEquiv`, `Order.faceCount_chainPolytope_facets`: exact facet classification and facet count of $\mathcal{C}(P)$ via elements and nonempty maximal chains of $P$.
- `Order.faceCount_orderPolytope_posetX_four`, `Order.faceCount_chainPolytope_posetX_four`, `Order.not_unimodularlyEquivalent_orderPolytope_chainPolytope_posetX`: facet counts $8$ and $9$ of $\mathcal{O}(X)$ and $\mathcal{C}(X)$ and failure of unimodular equivalence on `Order.PosetX`.
- `Order.unimodularlyEquivalent_orderPolytope_chainPolytope_of_not_containsPosetX`: explicit unimodular equivalence $\mathcal{O}(P) \simeq_{\mathrm{unim}} \mathcal{C}(P)$ for every finite poset $P$ avoiding `Order.PosetX`.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Facets of Order and Chain Polytopes and Hibi–Li Unimodular Equivalence. (5 declarations; Stanley 1986; Hibi & Li 2016; Hibi & Li 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Facets of Order and Chain Polytopes and Hibi–Li Unimodular Equivalence. (18 declarations; Stanley 1986; Hibi & Li 2016; Hibi & Li 2015)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Hibi & Li 2016](https://doi.org/10.7146/math.scand.a-23291), *Unimodular Equivalence of Order and Chain Polytopes*; [Hibi & Li 2015](https://doi.org/10.1007/s40306-015-0115-2), *Chain Polytopes and Algebras with Straightening Laws*


### Flag $f$- and $h$-Vectors and Label-Independence of Descent Sets

`PaperLib.Combinatorics.OrderPolytope.FlagHVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/FlagHVector.lean) · 31 public theorems · 14 definitions · 981 lines

This module develops Stanley's flag $f$-vector and flag $h$-vector of a finite partially ordered set (`Order.flagFCount` and `Order.flagHCount`), proves the bijection and enumerative identity equating the number of permutations in the Jordan–Hölder set $\mathcal{L}(P, \omega)$ whose descent set is contained in $S$ with the flag $f$-number $\alpha_P(\{s + 1 : s \in S\})$ for any natural labeling $\omega$, and deduces the subset Möbius formula for fixed-descent fibers, nonnegativity of the flag $h$-vector, label-independence of fixed-descent Jordan–Hölder fibers, and order-isomorphism invariance with explicit equivalences on Jordan–Hölder fibers and linear extensions.

**Main declarations**

- `Order.flagFCount`, `Order.flagFCount_empty`, `Order.flagFCount_insert_zero`, `Order.flagFCount_insert_card`, `OrderIso.lowerSetChainEquiv`, `OrderIso.flagFCount_eq`: the flag $f$-number $\alpha_P(K)$ counting monotone chains of lower sets of $P$ of sizes $K$, boundary evaluations, and order-isomorphism invariance.
- `Order.flagHCount`, `Order.flagHCount_empty`, `OrderIso.flagHCount_eq`, `Order.flagFCount_eq_sum_flagHCount`: the flag $h$-number $\beta_P(K) = \sum_{L \subseteq K} (-1)^{|K| - |L|} \alpha_P(L)$, its order-isomorphism invariance, and inverse Boolean Möbius expansion.
- `Order.jordanHolderSetDescentSubsetEquivLowerSetChain`, `Order.card_jordanHolderSet_descentSet_subset`, `Order.card_jordanHolderSet_descentSet_subset_filter`: Stanley's bijection and cumulative descent identity $|\{\sigma \in \mathcal{L}(P, \omega) : \mathrm{Des}(\sigma) \subseteq S\}| = \alpha_P(\{s + 1 : s \in S\})$.
- `Order.cast_card_jordanHolderSet_descentSet_eq_flagHCount`, `Order.flagHCount_nonneg`, `Order.card_jordanHolderSet_descentSet_eq_of_isNaturalLabeling`, `Order.card_jordanHolderSet_descentSet_eq_of_orderIso`, `Order.equivJordanHolderSetDescentSetOfOrderIso`, `Order.linearExtensionDescentSetEquivJordanHolderSet`, `Order.equivLinearExtensionDescentSetOfOrderIso`: fixed-descent fiber formula via `flagHCount`, nonnegativity of the flag $h$-vector, label-independence, and order-isomorphism equivalences.
- `Order.diamondRowLabeling`, `Order.diamondColLabeling`, `Order.card_jordanHolderSet_diamond_row_singleton_one`, `Order.card_jordanHolderSet_diamond_col_singleton_one`: non-vacuity witnesses on the non-chain diamond poset `Fin 2 × Fin 2` comparing row-major and column-major natural labelings.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Flag f- and h-Vectors and Label-Independence of Descent Sets. (5 declarations; Stanley 1972; Stanley 1986; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Flag f- and h-Vectors and Label-Independence of Descent Sets. (25 declarations; Stanley 1972; Stanley 1986; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Flag f- and h-Vectors and Label-Independence of Descent Sets. (1 declaration; Stanley 1972; Stanley 1986; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Marked Chain-Order Polytopes and Regular Marked Posets

`PaperLib.Combinatorics.OrderPolytope.Marked` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Marked.lean) · 88 public theorems · 28 definitions · 1,467 lines

Ardila–Bliem–Salazar's marked order and chain polytopes $\mathcal{O}_{P, A}(\lambda)$, $\mathcal{C}_{P, A}(\lambda)$ and Fang–Fourier's marked chain-order polytopes $\mathcal{CO}_{U_1, U_2}(\lambda)$ attached to $(P, A, \lambda)$ and an admissible decomposition $P \setminus A = U_1 \sqcup U_2$: boundary specializations, partial Stanley transfer bijection, boundedness, polytopality, full affine dimension $|P \setminus A|$ under strict markings, combinatorial characterization of regular marked posets, `WithBotTop P₀` specialization, and concrete interior-marked positive and negative regularity witnesses.

**Main declarations**

- `Order.IsMarkedPoset`, `Order.markedExtend`, `Order.IsAdmissibleDecomposition`, `Order.isAdmissibleDecomposition_compl_empty`, `Order.isAdmissibleDecomposition_empty_compl`, `Order.isAdmissibleDecomposition_of_lowerSet`: marked posets, extensions, and decompositions.
- `Order.markedOrderPolytope`, `Order.markedChainPolytope`, `Order.markedChainOrderPolytope`, `Order.markedChainOrderPolytope_compl_empty`, `Order.markedChainOrderPolytope_empty_compl`: marked polytopes and boundary specializations.
- `Order.markedTransfer`, `Order.markedTransferInv`, `Order.markedTransfer_mem_markedChainOrderPolytope`, `Order.markedTransferInv_mem_markedOrderPolytope`, `Order.markedTransfer_markedTransferInv`, `Order.markedTransferInv_markedTransfer`, `Order.markedTransferEquiv`: partial transfer bijection.
- `Order.markedOrderPolytope_nonempty`, `Order.markedChainOrderPolytope_nonempty`, `Order.markedChainOrderPolytope_subset_box`, `Order.isPolytope_markedChainOrderPolytope`, `Order.exists_strictMono_markedOrderPolytope`, `Order.exists_mem_interior_markedChainOrderPolytope`, `Order.affineDim_markedChainOrderPolytope`, `Order.affineDim_markedOrderPolytope`, `Order.affineDim_markedChainPolytope`: polytopality and full affine dimension.
- `Order.IsRegularMarkedPoset`, `Order.IsRegularMarkedPoset.exists_markedOrderPolytope_eq_and_lt`, `Order.isRegularMarkedPoset_iff_combinatorial`: regular marked posets and combinatorial criterion.
- `Order.withBotTopMarkedSet`, `Order.withBotTopMarking`, `Order.withBotTopUnmarkedEquiv`, `Order.image_withBotTopUnmarkedEquiv_markedChainOrderPolytope`, `Order.isRegularMarkedPoset_withBotTop_iff`, `Order.isRegularMarkedPoset_fin_five`, `Order.not_isRegularMarkedPoset_fin_four`: `WithBotTop P₀` specialization and witnesses.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Marked Chain-Order Polytopes and Regular Marked Posets. (23 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Fourier 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Marked Chain-Order Polytopes and Regular Marked Posets. (25 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Fourier 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Marked Chain-Order Polytopes and Regular Marked Posets. (25 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Fourier 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Marked Chain-Order Polytopes and Regular Marked Posets. (15 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Fourier 2015)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*; [Fang & Fourier 2016](https://doi.org/10.1016/j.ejc.2016.06.007), *Marked chain-order polytopes*; [Fourier 2015](https://doi.org/10.1016/j.jpaa.2015.07.007), *Marked poset polytopes: Minkowski sums, indecomposables, and unimodular equivalence*


### Facet Enumeration for Marked Chain-Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.MarkedFacetCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/MarkedFacetCount.lean) · 7 public theorems · 2 definitions · 469 lines

Facet enumeration formulas for marked order polytopes $\mathcal{O}_{P, A}(\lambda)$, marked chain-order polytopes $\mathcal{CO}_{U_1, U_2}(\lambda)$, and marked chain polytopes $\mathcal{C}_{P, A}(\lambda)$ associated with finite regular marked posets $(P, A, \lambda)$, expressed in terms of cover relations and marked star weights, together with concrete witnesses on the interior-marked five-element chain and the bounded extension of `Order.PosetX`.

**Main declarations**

- `Order.faceCount_markedOrderPolytope`: for a finite regular marked poset with nonempty unmarked set, the number of facets of `Order.markedOrderPolytope P A lam` equals the number of cover relations `p ⋖ r` in `P`.
- `Order.faceCount_markedChainOrderPolytope_insert`: transferring a maximal element `q` of `U₂` into `U₁` changes the facet count of `Order.markedChainOrderPolytope` by `markedStarWeight P A q`.
- `Order.faceCount_markedChainOrderPolytope`, `Order.faceCount_markedChainPolytope`: exact facet count of `Order.markedChainOrderPolytope P A lam U₁ U₂` and `Order.markedChainPolytope P A lam` as the facet count of `Order.markedOrderPolytope P A lam` plus the sum of marked star weights on `U₂` (respectively on all of `markedStarElements P A`).
- `Order.faceCount_markedChainOrderPolytope_fin_five`, `Order.faceCount_markedOrderPolytope_withBotTop_posetX`, `Order.faceCount_markedChainPolytope_withBotTop_posetX`: concrete facet counts on `(Fin 5, {0, 2, 4}, a ↦ a)` (`4` facets for every admissible decomposition) and `(WithBotTop PosetX, {⊥, ⊤}, (0, 1))` (`8` facets for the marked order polytope and `9` facets for the marked chain polytope).

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Facet Enumeration for Marked Chain-Order Polytopes. (7 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Jochemko & Sanyal 2014)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*; [Fang & Fourier 2016](https://doi.org/10.1016/j.ejc.2016.06.007), *Marked chain-order polytopes*; [Jochemko & Sanyal 2014](https://doi.org/10.1137/130944849), *Arithmetic of Marked Order Polytopes, Monotone Triangle Reciprocity, and Partial Colorings*


### Facets of Marked Chain-Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.MarkedFacets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/MarkedFacets.lean) · 18 public theorems · 13 definitions · 1,196 lines

Minimal defining inequality systems, partial-transfer telescoping bounds along marked saturated chains, exact facet classification and bijection, and single-element decomposition transfers for marked chain-order polytopes $\mathcal{CO}_{U_1, U_2}(\lambda)$ of regular marked posets $(P, A, \lambda)$.

**Main declarations**

- `Order.MarkedFacetIdx`, `Order.instFiniteMarkedFacetIdx`, `Order.markedMinimalDefining`, `Order.markedMinimalDefining_zero`, `Order.markedMinimalDefining_cov`, `Order.markedMinimalDefining_chain`, `Order.markedCoZeroFacet`, `Order.markedCoCovFacet`, `Order.markedCoChainFacet`, `Order.markedChainOrderPolytope_eq_minimal_defining`: minimal defining system and facet slices.
- `Order.markedTransfer_sum_markedSatChain_le`, `Order.markedTransfer_sum_markedSatChain_eq`: partial-transfer sum inequality and cover-sequence telescoping identity along a marked saturated chain.
- `Order.isFacet_markedCoZeroFacet`, `Order.isFacet_markedCoCovFacet`, `Order.isFacet_markedCoChainFacet`, `Order.isFacet_markedChainOrderPolytope_iff`, `Order.markedChainOrderPolytopeFacetEquiv`: exact facet classification and canonical bijection.
- `Order.isAdmissibleDecomposition_insert_sdiff`, `Order.isFacet_markedCoCovFacet_fin_five`: single-element decomposition transfer and concrete interior-marked facet witness.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Facets of Marked Chain-Order Polytopes. (6 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Fourier 2015)
- *theorem, close match* — Theorems proved under standard Lean axioms in Facets of Marked Chain-Order Polytopes. (12 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Fourier 2015)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*; [Fang & Fourier 2016](https://doi.org/10.1016/j.ejc.2016.06.007), *Marked chain-order polytopes*; [Fourier 2015](https://doi.org/10.1016/j.jpaa.2015.07.007), *Marked poset polytopes: Minkowski sums, indecomposables, and unimodular equivalence*


### Marked Saturated Chains, Chain-Count Recursion, and Marked Star Weights

`PaperLib.Combinatorics.OrderPolytope.MarkedSatChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/MarkedSatChain.lean) · 36 public theorems · 6 definitions · 785 lines

Marked saturated chains $\rightsquigarrow q$ terminating at $q \in P \setminus A$ of a marked poset $(P, A, \lambda)$: insertion and deletion along cover relations, nonemptiness and cover-sequence enumeration on finite marked posets, cover recursion for `markedSatChainCount`, marked star elements and star weights, specialization to `WithBotTop P₀`, and concrete witnesses.

**Main declarations**

- `Order.IsMarkedSatChain`, `Order.isMarkedSatChain_def`, `Order.isMarkedSatChain_iff`, `Order.IsMarkedSatChain.lt`, `Order.IsMarkedSatChain.mem_self`, `Order.IsMarkedSatChain.nonempty`, `Order.IsMarkedSatChain.mem_bounds`, `Order.IsMarkedSatChain.isChain`, `Order.IsMarkedSatChain.mem_u₂`
- `Order.isMarkedSatChain_singleton_iff`, `Order.isMarkedSatChain_insert_of_covBy`, `Order.isMarkedSatChain_erase_max`, `Order.exists_isMarkedSatChain_of_isMarkedPoset`, `Order.IsMarkedSatChain.exists_covBy_seq`
- `Order.markedSatChainCount`, `Order.markedSatChainCount_def`, `Order.one_le_markedSatChainCount`, `Order.markedSatChainCount_eq_sum_covBy`, `Order.markedUpperCoverCount`, `Order.markedUpperCoverCount_def`, `Order.one_le_markedUpperCoverCount`
- `Order.IsMarkedStarElement`, `Order.isMarkedStarElement_def`, `Order.isMarkedStarElement_iff`, `Order.markedStarElements`, `Order.markedStarElements_def`, `Order.mem_markedStarElements`, `Order.markedStarWeight`, `Order.markedStarWeight_def`, `Order.markedStarWeight_pos_iff`, `Order.markedStarWeight_eq_zero_iff`
- `Order.isMarkedSatChain_withBotTop_iff`, `Order.markedSatChainCount_withBotTop`, `Order.markedUpperCoverCount_withBotTop`
- `Order.markedUpperCoverCount_le_one_of_linearOrder`, `Order.not_isMarkedStarElement_of_linearOrder`, `Order.markedStarElements_eq_empty_of_linearOrder`, `Order.markedStarElements_fin_five`, `Order.markedStarWeight_fin_five`, `Order.isMarkedStarElement_withBotTop_posetX_c`, `Order.markedStarWeight_withBotTop_posetX_c`, `Order.isMarkedStarElement_withBotTop_posetX_iff`

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Marked Saturated Chains, Chain-Count Recursion, and Marked Star Weights. (3 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Jochemko & Sanyal 2014)
- *theorem, related* — Theorems proved under standard Lean axioms in Marked Saturated Chains, Chain-Count Recursion, and Marked Star Weights. (25 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Jochemko & Sanyal 2014)
- *theorem, related* — Theorems proved under standard Lean axioms in Marked Saturated Chains, Chain-Count Recursion, and Marked Star Weights. (8 declarations; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016; Jochemko & Sanyal 2014)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*; [Fang & Fourier 2016](https://doi.org/10.1016/j.ejc.2016.06.007), *Marked chain-order polytopes*; [Jochemko & Sanyal 2014](https://doi.org/10.1137/130944849), *Arithmetic of Marked Order Polytopes, Monotone Triangle Reciprocity, and Partial Colorings*


### Non-Star Affine and Unimodular Equivalence of Marked Chain-Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.MarkedUnimodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/MarkedUnimodular.lean) · 4 public theorems · 3 definitions · 628 lines

Single-element coordinate-shear affine equivalences and unimodular equivalences between marked chain-order polytopes $\mathcal{CO}_{U_1 \cup \{q\}, U_2 \setminus \{q\}}(\lambda)$ and $\mathcal{CO}_{U_1, U_2}(\lambda)$ across any maximal unmarked element $q \in U_2$ that is not a marked star element, together with positive and negative unimodular-equivalence witnesses.

**Main declarations**

- `Order.exists_affineEquiv_markedChainOrderPolytope_of_not_isMarkedStarElement`: when $q$ is maximal in $U_2$ and is not a marked star element, moving $q$ from $U_2$ to $U_1$ preserves the marked chain-order polytope up to an integer-linear affine equivalence with integer translation on integer markings.
- `Order.unimodularlyEquivalent_markedChainOrderPolytope_of_not_isMarkedStarElement`: unimodular equivalence across a maximal non-star element $q \in U_2$ when $\lambda$ takes integer values.
- `Order.unimodularlyEquivalent_markedChainOrderPolytope_fin_five`: concrete unimodular equivalence between the marked order polytope and a mixed marked chain-order polytope on the interior-marked five-element chain.
- `Order.not_unimodularlyEquivalent_markedOrderPolytope_markedChainPolytope_withBotTop_posetX`: negative witness showing that the marked order polytope and marked chain polytope of the bounded extension of `Order.PosetX` are not unimodularly equivalent.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Non-Star Affine and Unimodular Equivalence of Marked Chain-Order Polytopes. (4 declarations; Fourier 2015; Ardila, Bliem & Salazar 2011; Fang & Fourier 2016)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Fourier 2015](https://doi.org/10.1016/j.jpaa.2015.07.007), *Marked poset polytopes: Minkowski sums, indecomposables, and unimodular equivalence*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*; [Fang & Fourier 2016](https://doi.org/10.1016/j.ejc.2016.06.007), *Marked chain-order polytopes*


### Order Polynomials of Finite Posets and MacMahon's Box Product Formula

`PaperLib.Combinatorics.OrderPolytope.OrderPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/OrderPolynomial.lean) · 20 public theorems · 2 definitions · 670 lines

This module defines Stanley's order polynomial $\Omega(P; t) \in \mathbb{Q}[X]$ of a finite partially ordered set $P$, establishes its evaluation at natural numbers as the count of order-preserving maps $P \to \{0, \dots, t - 1\}$, its polynomial uniqueness, degree, leading coefficient, and functoriality under order isomorphisms and order duality, and proves MacMahon's box product formula for products of two finite chains $\mathrm{Fin}\, m \times \mathrm{Fin}\, n$ via the row-shift bijection onto bounded rectangular semistandard Young tableaux and the hook-content formula, together with the Catalan rising-factorial specialization at $m = 2$.

**Main declarations**

- `OrderHom.instFintypeOfFintype`: noncomputable `Fintype` instance on bundled monotone maps `α →o β` between finite preorders without decidability assumptions.
- `Order.orderPolynomial`, `Order.orderPolynomial_def`, `Order.orderPolynomial_eq_sum_jordanHolderSet`, `Order.orderPolynomial_eq_sum_coeff_posetEulerianPolyNat`: Stanley's order polynomial $\Omega(P; t) \in \mathbb{Q}[X]$ and its invariance across all natural labelings $\omega$ of $P$.
- `Order.eval_natCast_succ_orderPolynomial`, `Order.eval_natCast_orderPolynomial`, `Order.eval_one_orderPolynomial`, `Order.eq_orderPolynomial_of_eval_natCast_pos`: evaluation of $\Omega(P; t)$ at nonnegative integers via lattice points and monotone maps into `Fin t`, and uniqueness among polynomials in $\mathbb{Q}[X]$ agreeing at all integers $t \ge 1$.
- `Order.natDegree_orderPolynomial`, `Order.leadingCoeff_orderPolynomial`, `Order.leadingCoeff_orderPolynomial_of_isNaturalLabeling`, `Order.orderPolynomial_congr`, `Order.orderPolynomial_orderDual`, `Order.orderPolynomial_fin`: degree $|P|$, leading coefficient $|\mathcal{L}(P, \omega)| / |P|!$, invariance under order isomorphism and `OrderDual`, and closed form on finite chains `Fin n`.
- `Order.orderHomProdFinEquivBoundedSSYT`, `Order.orderPolynomial_prod_fin`, `Order.orderPolynomial_fin_two_prod_fin`, `Order.factorial_mul_orderPolynomial_fin_two_prod_fin`, `Order.eval_two_orderPolynomial_fin_two_prod_fin_two`: row-shift bijection onto `TauCeti.BoundedSSYT (m + c) (YoungDiagram.rectangle m n)`, MacMahon's box product formula for `Fin m × Fin n`, Catalan specialization for `Fin 2 × Fin n`, and concrete evaluation on `Fin 2 × Fin 2` at $t = 2$.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Order Polynomials of Finite Posets and MacMahon's Box Product Formula. (2 declarations; Stanley 1972; Stanley 1986; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Order Polynomials of Finite Posets and MacMahon's Box Product Formula. (18 declarations; Stanley 1972; Stanley 1986; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Topological Interior, Strict $P$-Partitions, and Ehrhart–Macdonald Reciprocity for Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.Reciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Reciprocity.lean) · 18 public theorems · 7 definitions · 673 lines

This module characterizes the topological interior of the order polytope $\mathcal{O}(P)$ of a finite partially ordered set $P$, establishes Stanley's strict $P$-partition decomposition for interior integer lattice points, and proves Ehrhart–Macdonald reciprocity and its Gorenstein reflection corollary under standard Lean axioms (Stanley, *Discrete Comput. Geom.* 1 (1986), 9–23; Beck and Robins, *Computing the Continuous Discretely*, 2nd ed., 2015):

1. **Topological interior and interior lattice points**: proves that `interior (Order.orderPolytope P)` is cut out by strict box bounds $0 < x_a < 1$ and strict comparability inequalities $a < b \implies x_a < x_b$, defines the $t$-th interior lattice set `Order.orderPolytopeInteriorLatticeSet P t` and count `Order.orderPolytopeInteriorLatticeCount P t`, and proves finiteness and vanishing at $t = 1$ for nonempty posets.
2. **Strict Stanley $P$-partition decomposition and Ehrhart–Macdonald reciprocity**: decomposes strict poset maps $P \to \mathrm{Fin}\, (t - 1)$ over the Jordan–Hölder set `Order.jordanHolderSet P ω` via stable sorting, proves `Order.orderPolytopeInteriorLatticeCount_eq_sum_jordanHolderSet_choose`, and deduces $L_{\mathcal{O}(P)}(-t) = (-1)^{|P|} |(t \mathcal{O}(P)^{\circ}) \cap \mathbb{Z}^P|$ for all integers $t \ge 1$ (`Order.orderPolytope_ehrhartReciprocity`), together with `OrderIso` and `OrderDual` invariance of interior lattice counts, negative-integer root characterization, and the Gorenstein reflection principle.
3. **Diamond poset benchmark**: evaluates interior lattice counts and negative-integer Ehrhart values on $\mathrm{Fin}\, 2 \times \mathrm{Fin}\, 2$ at $t = 3$ and $t = 4$.

**Main declarations**

- `Order.mem_interior_orderPolytope`, `Order.interior_orderPolytope`: characterization of the topological interior $\mathcal{O}(P)^{\circ}$ by strict inequalities.
- `Order.orderPolytopeInteriorLatticeSet`, `Order.mem_orderPolytopeInteriorLatticeSet_iff`, `Order.finite_orderPolytopeInteriorLatticeSet`, `Order.orderPolytopeInteriorLatticeCount`, `Order.orderPolytopeInteriorLatticeCount_one`: interior dilation lattice sets and counts.
- `Order.orderPolytopeInteriorLatticeCount_eq_sum_jordanHolderSet_choose`: strict Stanley $P$-partition binomial decomposition over `Order.jordanHolderSet P ω`.
- `Order.orderPolytope_ehrhartReciprocity`, `OrderIso.orderPolytopeInteriorLatticeCount_eq`, `Order.orderPolytopeInteriorLatticeCount_orderDual`, `Order.eval_neg_nat_orderPolytopeEhrhartPoly_eq_zero_iff`, `Order.eval_neg_sub_orderPolytopeEhrhartPoly_of_interiorLatticeCount_eq`: Ehrhart–Macdonald reciprocity, invariance of interior counts, negative-integer root criterion, and Gorenstein functional equation.
- `Order.eval_neg_three_orderPolytopeEhrhartPoly_fin_two_prod`, `Order.orderPolytopeInteriorLatticeCount_fin_two_prod_three`, `Order.eval_neg_four_orderPolytopeEhrhartPoly_fin_two_prod`, `Order.orderPolytopeInteriorLatticeCount_fin_two_prod_four`: concrete reciprocity evaluations on $\mathrm{Fin}\, 2 \times \mathrm{Fin}\, 2$.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Topological Interior, Strict P-Partitions, and Ehrhart–Macdonald Reciprocity for Order Polytopes. (1 declaration; Stanley 1972; Stanley 1986; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Topological Interior, Strict P-Partitions, and Ehrhart–Macdonald Reciprocity for Order Polytopes. (17 declarations; Stanley 1972; Stanley 1986; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


### Fourier's Switch Operation on Chain-Order Polytopes

`PaperLib.Combinatorics.OrderPolytope.Switch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Switch.lean) · 43 public theorems · 19 definitions · 1,430 lines

This module develops Fourier's switch operation passing from the chain-order polytope $\mathcal{O}_I(P)$ to $\mathcal{O}_{I \cup \{q\}}(P)$ at a minimal element $q \in P \setminus I$: the base polytope $B = \mathcal{O}_I(P \setminus \{q\})$, the coordinate-splitting affine equivalence, the piecewise-affine lower and upper bounding functions $L$ and $U$, the fiber descriptions of $\mathcal{O}_I(P)$ and $\mathcal{O}_{I \cup \{q\}}(P)$ over $B$, the induced polyhedral subdivisions $\mathcal{S}$, $\mathcal{T}$, and $\mathcal{R} = \mathcal{S} \vee \mathcal{T}$, and Fourier's transversality theorem showing that $\mathcal{S}$ and $\mathcal{T}$ meet transversely relative to every nonempty face of $B$.

**Main declarations**

- `Order.switchInsert`, `Order.switchInsert_def`, `Order.mem_switchInsert_iff`, `Order.switchBaseIdeal`, `Order.switchBaseIdeal_def`, `Order.mem_switchBaseIdeal_iff`, `Order.switchBase`, `Order.switchBase_def`, `Order.mem_switchBase_iff`, `Order.switchBase_nonempty`, `Order.isPolytope_switchBase`, `Order.affineDim_switchBase`, `Order.switchCoordEquiv`, `Order.switchCoordEquiv_apply`, `Order.switchCoordEquiv_symm_apply`, `Order.switchCoordEquiv_symm_apply_self`, `Order.switchCoordEquiv_symm_apply_of_ne`: base poset ideal, $(n - 1)$-dimensional base polytope, and coordinate-splitting affine equivalence.
- `Order.SwitchLowerChain`, `Order.SwitchUpperIndex`, `Order.switchLowerAff`, `Order.switchLowerAff_apply`, `Order.switchUpperAff`, `Order.switchUpperAff_none`, `Order.switchUpperAff_some`, `Order.switchL`, `Order.switchU`, `Order.switchL_def`, `Order.switchU_def`, `Order.switchLowerAff_le_switchL`, `Order.exists_eq_switchL`, `Order.switchL_le_iff`, `Order.switchU_le_switchUpperAff`, `Order.exists_eq_switchU`, `Order.le_switchU_iff`, `Order.switchL_nonneg`, `Order.switchU_le_one`, `Order.switchL_le_switchU`, `Order.switchL_eq_zero_of_forall_not_lt`, `Order.switchU_eq_one_of_forall_not_gt`: lower and upper affine families and piecewise-affine bounding functions $L$ and $U$ on the switch base.
- `Order.image_switchCoordEquiv_chainOrderPolytope`, `Order.image_switchCoordEquiv_chainOrderPolytope_insert`: fiber descriptions of $\mathcal{O}_I(P)$ and $\mathcal{O}_{I \cup \{q\}}(P)$ over `Order.switchBase P I q`.
- `Order.switchS`, `Order.switchT`, `Order.switchR`, `Order.switchS_def`, `Order.switchT_def`, `Order.switchR_def`, `Order.isPolyhedralSubdivision_switchS`, `Order.isPolyhedralSubdivision_switchT`, `Order.isPolyhedralSubdivision_switchR`, `Order.switchS_eq_nonemptyFacesFinset_of_forall_not_lt`, `Order.switchT_eq_nonemptyFacesFinset_of_forall_not_gt`: the max-, min-, and common-refinement subdivisions $\mathcal{S}$, $\mathcal{T}$, and $\mathcal{R}$ of the switch base.
- `Order.areTransverseSubdivisions_switch`: Fourier's transversality theorem for $\mathcal{S}$ and $\mathcal{T}$ relative to the faces of $B$.
- Concrete witnesses on `Fin 2`: `Order.switchBase_fin_two_mem`, `Order.switchBase_fin_two_notMem`, `Order.areTransverseSubdivisions_switch_fin_two`.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Fourier's Switch Operation on Chain-Order Polytopes. (10 declarations; Fang & Fourier 2016; Fourier 2015; Stanley 1986)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fourier's Switch Operation on Chain-Order Polytopes. (25 declarations; Fang & Fourier 2016; Fourier 2015; Stanley 1986)
- *theorem, close match* — Theorems proved under standard Lean axioms in Fourier's Switch Operation on Chain-Order Polytopes. (8 declarations; Fang & Fourier 2016; Fourier 2015; Stanley 1986)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Fang & Fourier 2016](https://doi.org/10.1016/j.ejc.2016.06.007), *Marked chain-order polytopes*; [Fourier 2015](https://doi.org/10.1016/j.jpaa.2015.07.007), *Marked poset polytopes: Minkowski sums, indecomposables, and unimodular equivalence*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*


### Twinned Chain Polytopes, Direct Sums, and Twinned Maximal Chains

`PaperLib.Combinatorics.OrderPolytope.TwinnedChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/TwinnedChain.lean) · 45 public theorems · 12 definitions · 1,234 lines

This module develops Tsuchiya's **twinned chain polytope** $\Gamma(P, Q) = \mathrm{conv}(\mathcal{C}(P) \cup (-\mathcal{C}(Q)))$ for finite posets $P$ and $Q$ paired by a bijection $e : P \simeq Q$, together with direct-sum commutation, origin-interiority, and the combinatorics of twinned ordinal sums $\Delta_W(P, Q) = P_W \oplus Q_{\overline{W}}$:

1. **Twinned polytopes and direct-sum commutation** (`Convex.twinnedPolytope`, `Convex.twinnedPolytope_directSum`, `Convex.piDirectSum_twinnedPolytope`, `AlgebraicGeometry.euclideanDirectSum_twinnedPolytope`, `AlgebraicGeometry.batyrevPolar_twinnedPolytope`): abstract, coordinate, and Euclidean commutation of $\Gamma(A, B)$ with orthogonal direct sums.
2. **Ordinal-sum chain polytopes and twinned chain polytopes** (`Order.sumLexSplitEquiv`, `Order.image_sumLexSplitEquiv_chainPolytope`, `Order.twinnedChainPolytope`, `Order.euclideanTwinnedChainPolytope`, `Order.l1Ball_subset_twinnedChainPolytope`): identification of $\mathcal{C}(P_1 \oplus P_2)$ with $\mathcal{C}(P_1) \oplus \mathcal{C}(P_2)$, $\ell^1$-ball containment, and origin-interiority.
3. **Twinned ordinal sums and partition-free maximality** (`Order.twinnedDelta`, `Order.twinnedMaxChains`, `Order.mem_twinnedMaxChains_iff`, `Order.card_twinnedMaxChains_congr_comparabilityGraph`, `Order.card_twinnedMaxChains_sumLex`): the finset $\bigcup_{W \subseteq P} \mathcal{M}(\Delta_W(P, Q))$, its partition-free characterization, comparability-graph invariance, and ordinal-sum multiplicativity.

**Main declarations**

- `Convex.twinnedPolytope`, `Convex.twinnedPolytope_def`, `Convex.convex_twinnedPolytope`, `Convex.isPolytope_twinnedPolytope`, `Convex.twinnedPolytope_directSum`, `Convex.piDirectSum_twinnedPolytope`, `AlgebraicGeometry.euclideanDirectSum_twinnedPolytope`, `AlgebraicGeometry.batyrevPolar_twinnedPolytope`, `AlgebraicGeometry.isLatticePolytope_twinnedPolytope`.
- `Order.sumLexSplitEquiv`, `Order.image_sumLexSplitEquiv_chainPolytope`, `Order.twinnedChainPolytope`, `Order.twinnedChainPolytope_def`, `Order.euclideanTwinnedChainPolytope`, `Order.euclideanTwinnedChainPolytope_def`, `Order.piToEuclideanEquiv`, `Order.sumLexPairingEquiv`, `Order.image_sumLexSplitEquiv_twinnedChainPolytope`, `Order.euclideanTwinnedChainPolytope_sumLex`, `Order.l1Ball_subset_twinnedChainPolytope`, `Order.zero_mem_interior_twinnedChainPolytope`, `Order.zero_mem_interior_euclideanTwinnedChainPolytope`.
- `Order.twinnedDelta`, `Order.twinnedDeltaEmb`, `Order.twinnedLeft`, `Order.twinnedRight`, `Order.twinnedMaxChains`, `Order.mem_twinnedMaxChains_iff`, `Order.card_twinnedMaxChains_congr_comparabilityGraph`, `Order.card_twinnedMaxChains_sumLex`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Twinned Chain Polytopes, Direct Sums, and Twinned Maximal Chains. (25 declarations; Stanley 1986; Tsuchiya 2018; Chappell, Friedl & Sanyal 2017)
- *theorem, close match* — Theorems proved under standard Lean axioms in Twinned Chain Polytopes, Direct Sums, and Twinned Maximal Chains. (20 declarations; Stanley 1986; Tsuchiya 2018; Chappell, Friedl & Sanyal 2017)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Tsuchiya 2018](https://doi.org/10.1007/s00026-018-0405-1), *Volume, Facets and Dual Polytopes of Twinned Chain Polytopes*; [Chappell, Friedl & Sanyal 2017](https://doi.org/10.1137/16m1091800), *Two Double Poset Polytopes*


### Polar Polytope, Reflexivity, and Tsuchiya's Facet Formula for Twinned Chain Polytopes

`PaperLib.Combinatorics.OrderPolytope.TwinnedChainPolar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/TwinnedChainPolar.lean) · 12 public theorems · 4 definitions · 1,247 lines

This module proves the polar description, Ohsugi–Hibi reflexivity, Tsuchiya's facet-count formula, and low-dimensional benchmark/sharpness witnesses for twinned chain polytopes:

1. **Signed polar vertices and polar convex-hull description** (`Order.twinnedPolarVertex`, `Order.twinnedChainPolytopeL2`, `Order.oneSidedPolar_twinnedChainPolytopeL2`, `Order.extremePoints_oneSidedPolar_twinnedChainPolytopeL2`): using Dilworth's chain-partition theorem on weighted poset blow-ups, the one-sided upper polar of $\Gamma(P, Q)$ is the convex hull of the signed indicator vectors $v(A, B) = \mathbf{1}_A - \mathbf{1}_{e^{-1}(B)}$ over `Order.twinnedMaxChains e`, and these vectors are precisely its extreme points.
2. **Ohsugi–Hibi reflexivity and Tsuchiya's facet formula** (`Order.isReflexivePolytope_euclideanTwinnedChainPolytope`, `Order.card_facets_euclideanTwinnedChainPolytope`, `Order.faceCount_euclideanTwinnedChainPolytope_facets`): every Euclidean twinned chain polytope is a reflexive lattice polytope whose facet count for `1 ≤ d` equals `(Order.twinnedMaxChains (p.symm.trans q)).card`.
3. **Boundary sharpness and low-dimensional witnesses** (`Order.card_twinnedMaxChains_isEmpty`, `Order.card_facets_euclideanTwinnedChainPolytope_zero`, `Order.card_facets_euclideanTwinnedChainPolytope_fin_one`, `Order.card_facets_euclideanTwinnedChainPolytope_discreteTwo`, `Order.card_facets_euclideanTwinnedChainPolytope_discreteTwo_finTwo`): sharpness of `1 ≤ d` at `d = 0`, `[-1, 1]` at `d = 1`, the $6$-facet del Pezzo hexagon $\Gamma(\mathbf{I}_2, \mathbf{I}_2)$, and the non-centrally symmetric $5$-facet pentagon $\Gamma(\mathbf{I}_2, \mathbf{C}_2)$.

**Main declarations**

- `Order.twinnedPolarVertex`, `Order.twinnedPolarVertex_apply`, `Order.twinnedChainPolytopeL2`, `Order.twinnedChainPolytopeL2_def`, `Order.oneSidedPolar_twinnedChainPolytopeL2`, `Order.extremePoints_oneSidedPolar_twinnedChainPolytopeL2`.
- `Order.isReflexivePolytope_euclideanTwinnedChainPolytope`, `Order.card_facets_euclideanTwinnedChainPolytope`, `Order.faceCount_euclideanTwinnedChainPolytope_facets`.
- `Order.card_twinnedMaxChains_isEmpty`, `Order.card_facets_euclideanTwinnedChainPolytope_zero`, `Order.card_facets_euclideanTwinnedChainPolytope_fin_one`, `Order.card_facets_euclideanTwinnedChainPolytope_discreteTwo`, `Order.card_facets_euclideanTwinnedChainPolytope_discreteTwo_finTwo`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Polar Polytope, Reflexivity, and Tsuchiya's Facet Formula for Twinned Chain Polytopes. (12 declarations; Tsuchiya 2018; Stanley 1986; Chappell, Friedl & Sanyal 2017)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Tsuchiya 2018](https://doi.org/10.1007/s00026-018-0405-1), *Volume, Facets and Dual Polytopes of Twinned Chain Polytopes*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Chappell, Friedl & Sanyal 2017](https://doi.org/10.1137/16m1091800), *Two Double Poset Polytopes*


### Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula

`PaperLib.Combinatorics.OrderPolytope.Volume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrderPolytope/Volume.lean) · 84 public theorems · 5 definitions · 1,015 lines

This module develops the open ordered simplex $\Delta_m(b) \subseteq \mathbb{R}^m$ and its interval-generalized counterpart $\Delta_m(a, b)$, coordinate-peeling Fubini identities from both ends (`Fin.snoc` and `Fin.cons`), symmetric product and monomial integrals over ordered simplices, and Stanley's canonical triangulation of the order polytope $\mathcal{O}(P)$ into labeling simplices, proving $\mathrm{vol}(\mathcal{O}(P)) = e(P) / |P|!$.

**Main declarations**

- `Order.openOrderedSimplexIoo`, `Order.openOrderedSimplex`: open ordered simplices $\Delta_m(a, b)$ and $\Delta_m(b) = \Delta_m(0, b)$ on `Fin m → ℝ`, with openness, measurability, boundedness, finite measure, and emptiness/nonemptiness characterizations.
- `Order.setIntegral_openOrderedSimplexIoo_snoc`, `Order.setIntegral_openOrderedSimplexIoo_cons`, `Order.setIntegral_openOrderedSimplex_succ`, `Order.setIntegral_openOrderedSimplex_cons`, `Order.setIntegral_openOrderedSimplex_succ_of_continuousOn`, `Order.setIntegral_openOrderedSimplex_succ_of_norm_le`, `Order.setIntegral_openOrderedSimplex_of_pos`: last- and first-coordinate Fubini peelings and positive linear rescaling on open ordered simplices.
- `Order.volume_coordEq_eq_zero`, `Order.volume_coordDiag_eq_zero`, `Order.setIntegral_prod_openOrderedSimplex`, `Order.volume_real_openOrderedSimplex`, `Order.volume_openOrderedSimplex`, `Order.setIntegral_monomial_openOrderedSimplex`: hyperplane Lebesgue nullity, symmetric product integral $(\int g)^m / m!$, simplex volumes $b^m / m!$, and closed-form monomial integrals over $\Delta_m(1)$ and $\Delta_m(b)$.
- `Order.labelingSimplex`, `Order.volume_real_labelingSimplex`, `Order.disjoint_labelingSimplex`, `Order.labelingSimplex_subset_orderPolytope_of_isNaturalLabeling`, `Order.disjoint_labelingSimplex_orderPolytope_of_not_isNaturalLabeling`, `Order.orderPolytope_ae_eq_iUnion_labelingSimplex`, `Order.volume_orderPolytope`, `Order.volume_real_orderPolytope`, `Order.factorial_mul_volume_real_orderPolytope`, `Order.volume_real_orderPolytope_eq_eval_one_hStarPoly`: labeling simplices, almost-everywhere partition of $\mathcal{O}(P)$, Stanley's volume formula $\mathrm{vol}(\mathcal{O}(P)) = e(P)/|P|! = h^*(\mathcal{O}(P); 1)/|P|!$, and concrete evaluations on $\mathrm{Fin}\, n$ and $\mathrm{Bool} \times \mathrm{Bool}$.

**Literature-linked results**

- *theorem, close match* — Supporting lemmas for Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula. (6 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula. (25 declarations; Stanley 1986; Stanley 1972; Stanley 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Open Ordered Simplices, Simplex Integrals, and Stanley's Order Polytope Volume Formula. (3 declarations; Stanley 1986; Stanley 1972; Stanley 2011)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*


