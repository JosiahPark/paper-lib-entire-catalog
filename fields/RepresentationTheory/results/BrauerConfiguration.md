# Brauer Configuration

Area `PaperLib.RepresentationTheory.BrauerConfiguration` of DeepMind's PaperLib: 19 modules, 1,041 public theorems, 262 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 59 | Brauer Configuration Summation Identities, Ribbon-Graph Permutations, and Examples |
| `Basis` | 74 | Normal-Form Basis, Explicit Multiplication Table, and Dimension Formula |
| `BrauerTree` | 32 | Brauer Trees, Exceptional Multiplicities, Path Trees, and Zigzag Isomorphisms |
| `BrauerTreeDerived` | 11 | Rickard's Derived Equivalence Theorem for Brauer Tree Algebras |
| `CenterBasis` | 53 | Reduced Brauer Configurations, Loops, and Central Basis Elements |
| `CenterDimension` | 13 | Center Dimension Formula for Brauer Configuration Algebras |
| `Defs` | 111 | Brauer Configurations, Polygons, Vertices, Valencies, and Mixin Classes |
| `FullAlgebra` | 115 | The Unpruned Brauer Quiver, Subpath Relations, and Non-Admissibility |
| `GabrielIso` | 73 | The Gabriel Presentation Isomorphism and Degenerate Dual-Number Collapse |
| `MultiserialExamples` | 16 | Concrete Separation Witnesses for Multiserial and Biserial Algebras |
| `MultisetEquivalence` | 82 | Labeled-Multiset Brauer Configurations and Ribbon-Angle Equivalence |
| `OrbitBranch` | 24 | Orbit-Branch Uniseriality, Socle Intersections, Special Multiseriality, and Unpruned Corollaries |
| `ProjectiveHeart` | 33 | Projective Hearts and Indecomposable Projective Classification |
| `ProjectiveHom` | 47 | Projective Homomorphism Spaces, Radical Homomorphisms, and Cartan Invariants |
| `ProjectiveSummand` | 69 | Projective Left Summands, Orbit-Step Elements, Orbit Branches, and Explicit Bases |
| `QuiverRelation` | 111 | The Pruned Brauer Quiver, Relations, and Admissibility |
| `SpecialMultiserial` | 55 | Uniserial, Biserial, Multiserial, and Special Multiserial Modules and Rings |
| `Symmetric` | 48 | Symmetric Frobenius Structure, Primitive Vertex Idempotents, and Block Connectedness |
| `TruncatedPruning` | 15 | Truncated-Angle Pruning for Brauer Configuration Algebras |

### Brauer Configuration Summation Identities, Ribbon-Graph Permutations, and Examples

`PaperLib.RepresentationTheory.BrauerConfiguration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/Basic.lean) · 59 public theorems · 7 definitions · 909 lines

This module establishes the fundamental finite double-counting, valency, and polygon-cardinality identities for `BrauerConfiguration`, constructs the hypermap and Tutte ribbon-graph bridge `BrauerConfiguration.ofPolygonPerm` directly from fixed-point-free permutations in `Equiv.Perm`, and provides concrete nontrivial Brauer graphs and Brauer configurations witnessing both satisfiability and non-tautology of all predicates and mixin classes.

**Main declarations**

- `BrauerConfiguration.valency_eq_card_vertexFinset`, `BrauerConfiguration.sum_occ_eq_valency`, `BrauerConfiguration.occ_le_valency`, `BrauerConfiguration.sum_valency_eq_card`, `BrauerConfiguration.sum_vertex_occ_eq_polygonSize`, `BrauerConfiguration.polygonSize_le_sum_m_mul_occ_sq`, `BrauerConfiguration.sum_polygonSize_eq_card`, `BrauerConfiguration.card_eq_two_mul_card_polygon`: orbit cardinality, double-counting summation identities, quadratic occurrence bound, and edge half-edge count formula $|H| = 2 |\Gamma_1|$ for Brauer graphs.
- `BrauerConfiguration.ofPolygonPerm`, `BrauerConfiguration.isEdge_ofPolygonPerm_of_involutive`, `BrauerConfiguration.partner_ofPolygonPerm_of_involutive`, `BrauerConfiguration.isBrauerGraph_ofPolygonPerm_of_involutive`: canonical hypermap and ribbon-graph constructor from `Equiv.Perm` recovering $\overline{h} = \tau(h)$ when $\tau$ is a fixed-point-free involution.
- `BrauerConfiguration.loopBrauerGraph`, `BrauerConfiguration.intervalBrauerGraph`, `BrauerConfiguration.triangleBrauerConfig`, `BrauerConfiguration.disconnectedTwoLoopsBrauerConfig`, `BrauerConfiguration.allTruncatedEdgeBrauerConfig`, `BrauerConfiguration.doubleEdgeBrauerGraph`: concrete Brauer graphs and Brauer configurations on `Fin 2`, `Fin 3`, and `Fin 4`.

**Literature-linked results**

- *theorem, exact match* — Defines basic ribbon-angle Brauer graph and Brauer configuration constructors and test examples. (7 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves combinatorial double-counting, nondegeneracy, and multiplicity-free properties on canonical Brauer configuration examples. (3 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Normal-Form Basis, Explicit Multiplication Table, and Dimension Formula

`PaperLib.RepresentationTheory.BrauerConfiguration.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/Basis.lean) · 74 public theorems · 14 definitions · 1,043 lines

This module constructs the canonical normal-form free $k$-basis of the pruned Brauer configuration algebra $\Lambda_\Gamma(k) = k Q_\Gamma / I_\Gamma$ for any nondegenerate Brauer configuration $\Gamma$ on a finite angle type $H$ over any commutative ring $k$, proves the explicit operator-order multiplication table of the basis elements, defines the canonical Frobenius linear functional $\phi_\Gamma$ and polygon augmentations $\varepsilon_U$, and establishes the rank and dimension formulas for general nondegenerate Brauer configurations and Brauer graphs.

**Main declarations**

- `BrauerConfiguration.repAngle`, `BrauerConfiguration.polygonSpecialCycle`, `BrauerConfiguration.BasisIndex`, `BrauerConfiguration.BasisIndex.toTotalPath`, `BrauerConfiguration.BasisIndex.toAlgebra`: representative angles $h_U$, polygon special cycles $\overline{C}_U$, and normal-form basis index $\mathcal{B}_\Gamma$ with path/algebra realizations.
- `BrauerConfiguration.coordOnPath`, `BrauerConfiguration.coordPathLinear`, `BrauerConfiguration.coordLinear`, `BrauerConfiguration.augLinear`, `BrauerConfiguration.frobeniusForm`, `BrauerConfiguration.brauerBasis`: coordinate functionals, polygon augmentations, Frobenius form $\phi_\Gamma$, and free $k$-basis of $\Lambda_\Gamma(k)$.
- `BrauerConfiguration.vertexIdem_mul_toAlgebra`, `BrauerConfiguration.toAlgebra_mul_vertexIdem`, `BrauerConfiguration.polygonSpecialCycle_mul_toAlgebra_of_ne_idem`, `BrauerConfiguration.toAlgebra_mul_polygonSpecialCycle_of_ne_idem`, `BrauerConfiguration.properOrbit_mul_properOrbit`: operator-order multiplication table.
- `BrauerConfiguration.card_basisIndex`, `BrauerConfiguration.natCard_basisIndex`, `BrauerConfiguration.finrank_brauerAlgebra`, `BrauerConfiguration.card_basisIndex_of_isBrauerGraph`, `BrauerConfiguration.finrank_brauerAlgebra_of_isBrauerGraph`: cardinality and rank formulas.

**Literature-linked results**

- *theorem, exact match* — Defines the normal-form k-basis index set, canonical special cycles, Frobenius bilinear form, and free basis of the Brauer configuration algebra. (4 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves the Green-Schroll explicit basis and dimension formula dim Lambda_Gamma = 2 |Pol| + sum_{v} m(v) val(v) (val(v) - 1). (5 declarations; Green & Schroll 2017; Sierra C. 2018; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*; [Sierra C. 2018](https://doi.org/10.1016/j.jalgebra.2018.06.002), *The dimension of the center of a Brauer configuration algebra*


### Brauer Trees, Exceptional Multiplicities, Path Trees, and Zigzag Isomorphisms

`PaperLib.RepresentationTheory.BrauerConfiguration.BrauerTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/BrauerTree.lean) · 32 public theorems · 17 definitions · 1,223 lines

This module develops the combinatorial and algebraic theory of *Brauer trees* within the ribbon-angle `BrauerConfiguration` hierarchy under standard Lean axioms, following Auslander–Reiten–Smalø (*Representation Theory of Artin Algebras*, 1995, Section X.2) and Rickard (1989):

1. **Underlying simple graph, Brauer tree class, and exceptional multiplicity**:
- `BrauerConfiguration.underlyingSimpleGraph`: simple graph on `Γ.Vertex` whose edges record non-loop partner pairs `(s(h), s(partner(h)))`.
- `BrauerConfiguration.IsBrauerTree`: `Prop`-valued mixin class requiring every polygon to be a `2`-gon, absence of self-folded loops and parallel multiple edges, tree structure on `Γ.underlyingSimpleGraph`, and at most one vertex of multiplicity `> 1`.
- `BrauerConfiguration.exceptionalMult`: canonical exceptional multiplicity `1 + ∑ᶠ w : Γ.Vertex, (Γ.m w - 1)`, equal to `1` iff `Γ` is multiplicity-free and equal to `Γ.m w₀` at any vertex `w₀` with `1 < Γ.m w₀`.
2. **Structural equivalences, Euler count, nondegeneracy threshold, and benchmarks**:
- `BrauerConfiguration.dartEquiv` (`H ≃ Γ.underlyingSimpleGraph.Dart`) and `BrauerConfiguration.polygonEquivEdgeSet` (`Γ.Polygon ≃ Γ.underlyingSimpleGraph.edgeSet`).
- Angle connectedness `IsBrauerTree.isConnected`, tree Euler relation `IsBrauerTree.card_vertex_eq_card_polygon_add_one`, nondegeneracy and Brauer-graph upgrade for `2 ≤ Nat.card Γ.Polygon`, converse `2 ≤ Nat.card Γ.Polygon` for nondegenerate multiplicity-free Brauer trees, and benchmark checks on `allTruncatedEdgeBrauerConfig`, `intervalBrauerGraph`, and `loopBrauerGraph`.
3. **Path Brauer trees and type-$A$ zigzag algebra isomorphisms**:
- Multiplicity-free $e$-edge path Brauer tree `BrauerConfiguration.pathBrauerTree` (`e ≥ 1`), with polygon count `e`, underlying simple graph isomorphic to `SimpleGraph.pathGraph (e + 1)`, and `IsBrauerTree` instance.
- Canonical $k$-algebra isomorphisms `BrauerConfiguration.pathBrauerTreeAlgEquivZigzag` (`2 ≤ e`) and `BrauerConfiguration.pathBrauerTreeFullAlgEquivZigzag` (`e ≥ 1`) with `TauCeti.zigzagAlgebra k (SimpleGraph.pathGraph e)`.

**Main declarations**

- Core definitions and invariants: `BrauerConfiguration.underlyingSimpleGraph`, `BrauerConfiguration.IsBrauerTree`, `BrauerConfiguration.exceptionalMult`, `BrauerConfiguration.exceptionalMult_eq_one_iff`, `BrauerConfiguration.IsBrauerTree.exceptionalMult_eq_m_of_gt_one`.
- Structural theory and benchmarks: `BrauerConfiguration.dartEquiv`, `BrauerConfiguration.polygonEquivEdgeSet`, `BrauerConfiguration.IsBrauerTree.isConnected`, `BrauerConfiguration.IsBrauerTree.card_vertex_eq_card_polygon_add_one`, `BrauerConfiguration.IsBrauerTree.isNondegenerate_of_two_le_card_polygon`, `BrauerConfiguration.IsBrauerTree.two_le_card_polygon_of_isNondegenerate`, `BrauerConfiguration.instIsBrauerTreeAllTruncatedEdgeBrauerConfig`, `BrauerConfiguration.instIsBrauerTreeIntervalBrauerGraph`, `BrauerConfiguration.not_isBrauerTree_loopBrauerGraph`.
- Path Brauer trees and zigzag isomorphisms: `BrauerConfiguration.pathBrauerTree`, `BrauerConfiguration.pathBrauerTreePolygonEquiv`, `BrauerConfiguration.pathBrauerTreeUnderlyingIso`, `BrauerConfiguration.instIsBrauerTreePathBrauerTree`, `BrauerConfiguration.pathBrauerTreeAlgEquivZigzag`, `BrauerConfiguration.pathBrauerTreeFullAlgEquivZigzag`.

**Literature-linked results**

- *theorem, exact match* — Defines the underlying simple graph of a Brauer graph, the Brauer tree predicate, exceptional multiplicity, and the canonical path Brauer tree. (5 declarations; Green 1974; Dade 1966; Schroll 2018)
- *theorem, exact match* — Proves that path Brauer trees are isomorphic to symmetric zigzag algebras and characterizes their exceptional multiplicity. (5 declarations; Green 1974; Rickard 1989; Kauer 1998)

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Green 1974](https://doi.org/10.1017/s1446788700016761), *Walking around the Brauer tree*; [Dade 1966](https://doi.org/10.2307/1970529), *Blocks With Cyclic Defect Groups*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*


### Rickard's Derived Equivalence Theorem for Brauer Tree Algebras

`PaperLib.RepresentationTheory.BrauerConfiguration.BrauerTreeDerived` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/BrauerTreeDerived.lean) · 11 public theorems · 2 definitions · 406 lines

This module establishes unconditional base cases, hypothesis-sharpness counterexamples, and Rickard's derived Morita classification of Brauer tree algebras over an arbitrary field `K` under standard Lean axioms:

1. **Single-edge base case and path-zigzag equivalence**:
- Every multiplicity-free single-edge Brauer tree (`Nat.card Γ.Polygon = 1`) has unpruned full Brauer algebra canonically isomorphic over any commutative ring `R` to `DualNumber R`, so any two multiplicity-free single-edge Brauer trees are `R`-linearly derived Morita equivalent (`isDerivedMoritaEquivalent_fullBrauerAlgebra_of_card_polygon_eq_one`).
- For every `e ≥ 1`, `(pathBrauerTree e).FullBrauerAlgebra R` is `R`-linearly derived Morita equivalent to `TauCeti.zigzagAlgebra R (SimpleGraph.pathGraph e)` (`isDerivedMoritaEquivalent_pathBrauerTree_zigzagAlgebra`), with center dimension `e + 1` over any field `K` (`finrank_center_fullBrauerAlgebra_pathBrauerTree`).
2. **Hypothesis-sharpness counterexamples**:
- Dropping equal polygon (edge) count fails over every field `K`: for `e₁ ≠ e₂` (`e₁, e₂ ≥ 1`), `(pathBrauerTree e₁).FullBrauerAlgebra K` and `(pathBrauerTree e₂).FullBrauerAlgebra K` are not derived Morita equivalent (`not_isDerivedMoritaEquivalent_pathBrauerTree_of_ne`).
- Dropping equal exceptional multiplicity fails over every field `K` even when both Brauer trees have `1` edge: `allTruncatedEdgeBrauerConfig` (`exceptionalMult = 1`) and `intervalBrauerGraph` (`exceptionalMult = 2`) have non-isomorphic centers of dimensions `2` and `3` and are not derived Morita equivalent (`not_isDerivedMoritaEquivalent_allTruncatedEdge_intervalBrauerGraph`).
3. **Rickard's Brauer tree theorem and pruned/zigzag transfers**:
- `rickard_brauerTree_isDerivedMoritaEquivalent`: over any field `K`, two Brauer trees with the same polygon count and exceptional multiplicity have derived Morita equivalent full Brauer algebras (Rickard 1989, Theorem 4.2; Zimmermann 2014, Theorem 6.6.7).
- Transfers to pruned nondegenerate Brauer tree algebras (`isDerivedMoritaEquivalent_brauerAlgebra_of_isBrauerTree`) and to type-`A` path-graph zigzag algebras (`isDerivedMoritaEquivalent_fullBrauerAlgebra_zigzagAlgebra_pathGraph`, `isDerivedMoritaEquivalent_brauerAlgebra_zigzagAlgebra_pathGraph`, `isDerivedMoritaEquivalent_brauerAlgebra_zigzagAlgebra_pathGraph_of_two_le`).

**Main declarations**

- Base cases and sharpness counterexamples: `BrauerConfiguration.IsBrauerTree.specialCycleLength_eq_one_of_card_polygon_eq_one`, `BrauerConfiguration.fullBrauerAlgEquivDualNumberOfBrauerTreeCardOne`, `BrauerConfiguration.fullBrauerAlgEquivOfCardPolygonEqOne`, `BrauerConfiguration.isDerivedMoritaEquivalent_fullBrauerAlgebra_of_card_polygon_eq_one`, `BrauerConfiguration.isDerivedMoritaEquivalent_pathBrauerTree_zigzagAlgebra`, `BrauerConfiguration.finrank_center_fullBrauerAlgebra_pathBrauerTree`, `BrauerConfiguration.not_isDerivedMoritaEquivalent_pathBrauerTree_of_ne`, `BrauerConfiguration.not_isDerivedMoritaEquivalent_allTruncatedEdge_intervalBrauerGraph`.
- Rickard's classification theorem: `BrauerConfiguration.rickard_brauerTree_isDerivedMoritaEquivalent`.
- Pruned and type-`A` zigzag transfers: `BrauerConfiguration.isDerivedMoritaEquivalent_brauerAlgebra_of_isBrauerTree`, `BrauerConfiguration.isDerivedMoritaEquivalent_fullBrauerAlgebra_zigzagAlgebra_pathGraph`, `BrauerConfiguration.isDerivedMoritaEquivalent_brauerAlgebra_zigzagAlgebra_pathGraph`, `BrauerConfiguration.isDerivedMoritaEquivalent_brauerAlgebra_zigzagAlgebra_pathGraph_of_two_le`.

**Literature-linked results**

- *theorem, exact match* — Proves Rickard's derived Morita classification theorem for Brauer tree algebras by edge count e and exceptional multiplicity m, with sharpness counterexamples and zigzag transfers. (11 declarations; Rickard 1989; Kauer 1998; Rouquier 1998)

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rickard 1989](https://doi.org/10.1016/0022-4049(89)90081-9), *Derived categories and stable equivalence*; [Rouquier 1998](https://doi.org/10.1007/bfb0096376), *The derived category of blocks with cyclic defect groups*; [Kauer 1998](https://doi.org/10.1090/conm/229/03319), *Derived equivalence of graph algebras*


### Reduced Brauer Configurations, Loops, and Central Basis Elements

`PaperLib.RepresentationTheory.BrauerConfiguration.CenterBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/CenterBasis.lean) · 53 public theorems · 15 definitions · 1,043 lines

This module introduces reduced Brauer configurations, pruned-quiver loop angles, exceptional valency-$1$ vertices, and Sierra's explicit central basis index and linearly independent family for the center $Z(\Lambda_\Gamma(k))$ (`Subalgebra.center k (Γ.BrauerAlgebra k)`) of a Brauer configuration algebra (following A. Sierra, *J. Algebra* 510 (2018), 289--318):

1. **Reduced Brauer configurations**:
- `BrauerConfiguration.IsReduced` and `MultisetBrauerConfiguration.IsReduced` assert the absence of truncated vertices ($\mathfrak{m}(w)\,\mathrm{val}(w) \neq 1$), automatically supplying `IsNondegenerate` and $\ell(h) \ge 2$ for every angle $h$ on a finite angle type $H$.
2. **Loops and exceptional valency-$1$ vertices**:
- `BrauerConfiguration.IsLoopAngle` characterizes non-truncated angles $h \in H$ with $[\sigma(h)] = [h]$, in canonical bijection (`loopAngleEquiv`) with directed loops $\Sigma u : Q_0, (u \longrightarrow u)$ of the pruned Brauer quiver $Q_\Gamma$, counted by `BrauerConfiguration.numLoops`.
- `BrauerConfiguration.IsValencyOneHighMult` characterizes vertices $w \in \Gamma_0$ of valency $1$ and multiplicity $\mathfrak{m}(w) > 1$, counted by `cardExceptionalVertices`, satisfying $|\Gamma_0| \le \sum_w \mathfrak{m}(w)$ and $|\mathcal{E}_\Gamma| \le \#\mathrm{Loops}(Q_\Gamma)$.
3. **Central basis index and linear independence**:
- `BrauerConfiguration.CenterBasisIndex` indexes the four central families: $1$, polygon special cycles $\overline{C}_U$, vertex-orbit power sums $\sum_{h \in s^{-1}(w)} \overline{C(h, (r + 1)\,\mathrm{val}(w))}$ ($0 \le r < \mathfrak{m}(w) - 1$), and loop duals $\overline{C(\sigma(h), \ell(h) - 1)}$ for loop angles with non-exceptional incident vertex.
- `BrauerConfiguration.centerBasisElem_mem_center` proves every generator lies in `Subalgebra.center k (Γ.BrauerAlgebra k)` over an arbitrary commutative ring $k$, and `BrauerConfiguration.linearIndependent_centerBasisElem` establishes $k$-linear independence.

**Main declarations**

- `BrauerConfiguration.IsReduced`, `BrauerConfiguration.isReduced_iff`, `BrauerConfiguration.not_isTruncated_of_isReduced`, `BrauerConfiguration.instIsNondegenerateOfIsReduced`, `BrauerConfiguration.two_le_specialCycleLength_of_isReduced`.
- `MultisetBrauerConfiguration.IsReduced`, `MultisetBrauerConfiguration.isReduced_iff`, `MultisetBrauerConfiguration.not_isTruncated_of_isReduced`, `MultisetBrauerConfiguration.instIsNondegenerateOfIsReduced`, `MultisetBrauerConfiguration.isReduced_toBrauerConfiguration_iff`, `BrauerConfiguration.isReduced_toMultisetBrauerConfiguration_iff`.
- `BrauerConfiguration.IsLoopAngle`, `BrauerConfiguration.isLoopAngle_iff`, `BrauerConfiguration.isLoopAngle_iff_of_isReduced`, `BrauerConfiguration.loopAngleEquiv`, `BrauerConfiguration.numLoops`, `BrauerConfiguration.numLoops_eq_card_quiverLoops`.
- `BrauerConfiguration.IsValencyOneHighMult`, `BrauerConfiguration.isValencyOneHighMult_iff`, `BrauerConfiguration.IsValencyOneHighMult.not_isTruncated`, `BrauerConfiguration.IsValencyOneHighMult.isLoopAngle`, `BrauerConfiguration.cardExceptionalVertices`, `BrauerConfiguration.card_vertex_le_sum_m`, `BrauerConfiguration.exceptionalVertexAngleEquiv`, `BrauerConfiguration.cardExceptionalVertices_le_numLoops`.
- `BrauerConfiguration.CenterBasisIndex`, `BrauerConfiguration.centerBasisIndexEquiv`, `BrauerConfiguration.vertexPowerVal`, `BrauerConfiguration.loopDualVal`, `BrauerConfiguration.centerBasisVal`, `BrauerConfiguration.centerBasisElem_mem_center`, `BrauerConfiguration.centerBasisElem`, `BrauerConfiguration.linearIndependent_centerBasisElem`.

**Literature-linked results**

- *theorem, exact match* — Defines reduced Brauer configurations, pruned-quiver loop angles, exceptional vertices, and Sierra's central basis elements. (7 declarations; Sierra C. 2018; Green & Schroll 2017)
- *theorem, exact match* — Proves linear independence of Sierra's explicit family of central basis elements in a reduced Brauer configuration algebra. (2 declarations; Sierra C. 2018; Green & Schroll 2017)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Sierra C. 2018](https://doi.org/10.1016/j.jalgebra.2018.06.002), *The dimension of the center of a Brauer configuration algebra*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*


### Center Dimension Formula for Brauer Configuration Algebras

`PaperLib.RepresentationTheory.BrauerConfiguration.CenterDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/CenterDimension.lean) · 13 public theorems · 2 definitions · 1,218 lines

This module completes the formalization of Sierra's explicit free $k$-basis and combinatorial dimension formula for the center $Z(\Lambda_\Gamma(k))$ (`Subalgebra.center k (Γ.BrauerAlgebra k)`) of a reduced connected Brauer configuration algebra (*The dimension of the center of a Brauer configuration algebra*, J. Algebra 510 (2018), 289–318, Theorem 4.9), extends it to truncated configurations via truncated-angle pruning (`BrauerConfiguration.pruneTruncated`), transports all center invariants to Green–Schroll's labeled-multiset presentation (`MultisetBrauerConfiguration`), and evaluates concrete Brauer graph examples:

1. **Spanning and Sierra's central basis**:
- `BrauerConfiguration.span_range_centerBasisElem_eq_top` proves that when $\Gamma$ is reduced and connected on a finite angle type $H$, the linearly independent central family `Γ.centerBasisElem k` spans `Subalgebra.center k (Γ.BrauerAlgebra k)` over any commutative ring $k$.
- `BrauerConfiguration.centerBasis` constructs the resulting free $k$-basis of `Subalgebra.center k (Γ.BrauerAlgebra k)`, yielding `Module.Free` and `Module.Finite` instances (`instModuleFreeCenterBrauerAlgebra`, `instModuleFiniteCenterBrauerAlgebra`).
2. **Sierra's center dimension formula and pruning transport**:
- `BrauerConfiguration.card_centerBasisIndex_add` and `BrauerConfiguration.card_centerBasisIndex` evaluate $|\mathcal{I}_Z(\Gamma)|$.
- `BrauerConfiguration.finrank_center_brauerAlgebra` (and `finrank_center_brauerAlgebra_int`) prove $$\mathrm{finrank}_k\, Z(\Lambda_\Gamma(k)) = 1 + \sum_{w \in \Gamma_0} \mathfrak{m}(w) + |\Gamma_1| + \#\mathrm{Loops}(Q_\Gamma)
- |\Gamma_0| - |\mathcal{E}_\Gamma|$$ over any nontrivial commutative ring $k$.
- `BrauerConfiguration.finrank_center_brauerAlgebra_of_pruneTruncated` transports the center rank across `Γ.pruneTruncatedBrauerAlgEquiv` whenever every polygon contains at least two distinct non-truncated angles.
3. **Labeled-multiset formulas and concrete Brauer graph evaluations**:
- `MultisetBrauerConfiguration.numLoops_toBrauerConfiguration`, `MultisetBrauerConfiguration.cardExceptionalVertices_toBrauerConfiguration`, and `MultisetBrauerConfiguration.finrank_center_toBrauerConfiguration` express all center invariants directly in terms of `M.occ` and `M.mult`.
- `BrauerConfiguration.finrank_center_loopBrauerGraph` ($= 4$) and `BrauerConfiguration.finrank_center_doubleEdgeBrauerGraph` ($= 3$) compute the center rank on concrete connected reduced Brauer graphs.

**Main declarations**

- `BrauerConfiguration.span_range_centerBasisElem_eq_top`, `BrauerConfiguration.centerBasis`, `BrauerConfiguration.centerBasis_def`, `BrauerConfiguration.coe_centerBasis`, `BrauerConfiguration.instModuleFreeCenterBrauerAlgebra`, `BrauerConfiguration.instModuleFiniteCenterBrauerAlgebra`.
- `BrauerConfiguration.card_centerBasisIndex_add`, `BrauerConfiguration.card_centerBasisIndex`, `BrauerConfiguration.finrank_center_brauerAlgebra`, `BrauerConfiguration.finrank_center_brauerAlgebra_int`, `BrauerConfiguration.finrank_center_brauerAlgebra_of_pruneTruncated`.
- `MultisetBrauerConfiguration.numLoops_toBrauerConfiguration`, `MultisetBrauerConfiguration.cardExceptionalVertices_toBrauerConfiguration`, `MultisetBrauerConfiguration.finrank_center_toBrauerConfiguration`.
- `BrauerConfiguration.finrank_center_loopBrauerGraph`, `BrauerConfiguration.finrank_center_doubleEdgeBrauerGraph`.

**Literature-linked results**

- *theorem, exact match* — Defines the packaged k-basis of the center Z(Lambda_Gamma) of a Brauer configuration algebra. (1 declaration; Sierra C. 2018; Green & Schroll 2017)
- *theorem, exact match* — Proves Sierra's center dimension formula dim Z(Lambda_Gamma) = 1 + |Pol| + sum (m(v) - 1) + #loops - #valencyOneHighMult. (4 declarations; Sierra C. 2018; Green & Schroll 2017)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Sierra C. 2018](https://doi.org/10.1016/j.jalgebra.2018.06.002), *The dimension of the center of a Brauer configuration algebra*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*


### Brauer Configurations, Polygons, Vertices, Valencies, and Mixin Classes

`PaperLib.RepresentationTheory.BrauerConfiguration.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/Defs.lean) · 111 public theorems · 27 definitions · 1,001 lines

This module defines ribbon-angle Brauer configurations $\Gamma = (H, \sigma, \psi, \mathfrak{m})$ on a half-edge (angle) type $H$ directly on canonical `Mathlib` permutation and quotient carriers: cyclic vertex permutations $\sigma \in \mathrm{Perm}(H)$, polygon partitions $\psi$, vertices as $\sigma$-orbits $H / \langle \sigma \rangle$, positive vertex multiplicities $\mathfrak{m}$, valencies $\mathrm{val}(w)$, special cycle lengths $\ell(h)$, polygon sizes and edges, partner angle involutions, occurrence numbers $\mathrm{occ}(w, U)$, self-folded polygons, external and truncated vertices, and `Prop`-valued mixin typeclasses for multiplicity-freeness, angle connectedness, nondegeneracy, and Brauer graphs.

**Main declarations**

- `BrauerConfiguration`: a ribbon-angle Brauer configuration $(H, \sigma, \psi, \mathfrak{m})$ on a half-edge type $H$ with non-empty angle set, positive vertex multiplicities, and polygons of cardinality at least $2$.
- `BrauerConfiguration.Vertex`, `BrauerConfiguration.s`, `BrauerConfiguration.Polygon`, `BrauerConfiguration.polygonOf`: vertex quotient $H / \langle \sigma \rangle$, canonical vertex projection $s$, polygon quotient $H / \psi$, and polygon projection $h \mapsto [h]$.
- `BrauerConfiguration.valency`, `BrauerConfiguration.specialCycleLength`, `BrauerConfiguration.polygonSize`, `BrauerConfiguration.IsNGon`, `BrauerConfiguration.IsEdge`, `BrauerConfiguration.partner`, `BrauerConfiguration.occ`, `BrauerConfiguration.IsSelfFolded`: vertex valency, special cycle length $\ell(h) = \mathfrak{m}(s(h))\,\mathrm{val}(s(h))$, polygon cardinality, $n$-gons, edges ($2$-gons), edge-partner involution $\overline{h}$, occurrence numbers $\mathrm{occ}(w, U)$, and self-folded polygons.
- `BrauerConfiguration.IsExternal`, `BrauerConfiguration.IsTruncated`, `BrauerConfiguration.IsMultiplicityFree`, `BrauerConfiguration.componentSetoid`, `BrauerConfiguration.IsConnected`, `BrauerConfiguration.isConnected_iff_subsingleton_quotient`, `BrauerConfiguration.IsNondegenerate`, `BrauerConfiguration.IsBrauerGraph`: external and truncated vertex predicates, connected-component setoid, and idiomatic `Prop`-valued mixin classes on Brauer configurations.

**Literature-linked results**

- *theorem, exact match* — Defines ribbon-angle Brauer configurations (H, sigma, psi, m), vertices, polygons, valencies, occurrences, and Brauer graphs. (7 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves involution of edge partners, characterization of Brauer graphs as 2-edge-polygon specializations, and occurrence-count identities. (3 declarations; Green & Schroll 2017; Schroll 2015)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*; [Schroll 2015](https://doi.org/10.1016/j.jalgebra.2015.07.037), *Trivial extensions of gentle algebras and Brauer graph algebras*


### The Unpruned Brauer Quiver, Subpath Relations, and Non-Admissibility

`PaperLib.RepresentationTheory.BrauerConfiguration.FullAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/FullAlgebra.lean) · 115 public theorems · 26 definitions · 1,183 lines

This module constructs the unpruned Brauer quiver $\widetilde{Q}_\Gamma$ with arrows $\widetilde{\alpha}_h : [h] \to [\sigma(h)]$ for all $h \in H$, operator-order orbit paths $\widetilde{C}(h, m)$, wide subquiver inclusion $Q_\Gamma \hookrightarrow \widetilde{Q}_\Gamma$, step exponents $m(h, f)$, special paths $\widetilde{C}_{h, f}$, unpruned special cycles $\widetilde{C}_h = \widetilde{C}(h, \ell(h)) = (\widetilde{C}_{h, h})^{\mathfrak{m}(s(h))}$, $\widetilde{I}_\Gamma$, and $\widetilde{\Lambda}_\Gamma(k) = k \widetilde{Q}_\Gamma / \widetilde{I}_\Gamma$, proving polygon degree counts, the length-$2$ subpath characterization, non-admissibility at mixed polygons, $\widetilde{\alpha}_h \widetilde{C}_h \in \widetilde{I}_\Gamma$, and $I_\Gamma \le (\widetilde{I}_\Gamma).\mathrm{comap}(\iota_*)$.

**Main declarations**

- `BrauerConfiguration.FullQuiverVertex`, `BrauerConfiguration.FullArrow`, `BrauerConfiguration.fullArrowOfAngle`, `BrauerConfiguration.fullOutArrowEquiv`, `BrauerConfiguration.fullInArrowEquiv`, `BrauerConfiguration.card_fullOutArrow`, `BrauerConfiguration.card_fullInArrow`: $\widetilde{Q}_\Gamma$ and polygon degree counts.
- `BrauerConfiguration.fullOrbitPath`, `BrauerConfiguration.fullOrbitTotalPath`, `BrauerConfiguration.toFullPrefunctor`, `BrauerConfiguration.toFullPathAlgHom`, `BrauerConfiguration.stepExponent`, `BrauerConfiguration.fullSpecialPath`, `BrauerConfiguration.fullSpecialCycleTotalPath`, `BrauerConfiguration.fullSpecialCycleElem`: unpruned orbit paths, wide subquiver inclusion, special paths, and unpruned special cycles.
- `BrauerConfiguration.IsSubpathOfFullSpecialCycle`, `BrauerConfiguration.isSubpathOfFullSpecialCycle_iff`, `BrauerConfiguration.fullBC1Set`, `BrauerConfiguration.fullBC2Set`, `BrauerConfiguration.fullBrauerIdeal`, `BrauerConfiguration.FullBrauerAlgebra`, `BrauerConfiguration.not_isAdmissibleIdeal_fullBrauerIdeal`, `BrauerConfiguration.ofArrow_mul_fullSpecialCycleElem_mem_fullBrauerIdeal`, `BrauerConfiguration.brauerIdeal_le_comap_toFullPathAlgHom`: length-$2$ subpath characterization, unpruned Brauer algebra, non-admissibility, post-cycle annihilation, and ideal inclusion.

**Literature-linked results**

- *theorem, exact match* — Defines the unpruned Brauer quiver, Brauer two-sided ideal relations, and unpruned Brauer configuration algebra. (5 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves failure of admissibility in the unpruned ideal when truncated vertices occur and proves compatibility with the pruned Brauer ideal. (3 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### The Gabriel Presentation Isomorphism and Degenerate Dual-Number Collapse

`PaperLib.RepresentationTheory.BrauerConfiguration.GabrielIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/GabrielIso.lean) · 73 public theorems · 11 definitions · 933 lines

This module proves the core algebraic parts (b) and (c) of the unpruned Brauer presentation theorem for a Brauer configuration $\Gamma$ on a finite angle type $H$ over any commutative ring $k$:

1. **Core Gabriel Presentation Isomorphism (`[Γ.IsNondegenerate]`)**:
- The wide subquiver inclusion $Q_\Gamma \hookrightarrow \widetilde{Q}_\Gamma$ descends to a canonical $k$-algebra homomorphism `BrauerConfiguration.toFullBrauerAlgHom` ($\Phi_\Gamma : \Lambda_\Gamma(k) \toₐ[k] \widetilde{\Lambda}_\Gamma(k)$).
- Sending $\widetilde{e}_U \mapsto \overline{e}_U$ ($U \in \Gamma_1$), $\widetilde{\alpha}_h \mapsto \overline{\alpha}_h$ ($s(h)$ non-truncated), and $\widetilde{\alpha}_h \mapsto \overline{C}_{[h]}$ ($s(h)$ truncated) defines a path-algebra homomorphism `BrauerConfiguration.fromFullPathAlgHom` ($\widetilde{\Psi}_\Gamma : k \widetilde{Q}_\Gamma \toₐ[k] \Lambda_\Gamma(k)$) carrying every unpruned special cycle $\widetilde{C}_h$ to $\overline{C}_{[h]}$ and annihilating $\widetilde{I}_\Gamma$, hence descending to `BrauerConfiguration.fromFullBrauerAlgHom` ($\Psi_\Gamma : \widetilde{\Lambda}_\Gamma(k) \toₐ[k] \Lambda_\Gamma(k)$).
- $\Psi_\Gamma$ and $\Phi_\Gamma$ are mutually inverse, bundling into the canonical $k$-algebra isomorphism `BrauerConfiguration.fullBrauerAlgEquiv` ($\widetilde{\Lambda}_\Gamma(k) \simeqₐ[k] \Lambda_\Gamma(k)$) and transporting module freeness, module finiteness, and the free $k$-rank formulas to $\widetilde{\Lambda}_\Gamma(k)$.
2. **Degenerate Single-Polygon All-Truncated Dual-Number Collapse**:
- Without assuming nondegeneracy, whenever $\Gamma_1$ is a singleton (`[Subsingleton Γ.Polygon]` or `Nat.card Γ.Polygon = 1`) and $\ell(h) = 1$ for every $h \in H$, sending the unique vertex idempotent to $1$ and every arrow $\widetilde{\alpha}_h$ to $\varepsilon$ induces a canonical $k$-algebra isomorphism `BrauerConfiguration.fullBrauerAlgEquivDualNumber` ($\widetilde{\Lambda}_\Gamma(k) \simeqₐ[k] k[\varepsilon] / (\varepsilon^2)$), instantiated on `allTruncatedEdgeBrauerConfig`.

**Main declarations**

- `BrauerConfiguration.toFullBrauerAlgHom`, `BrauerConfiguration.fromFullPathAlgHom`, `BrauerConfiguration.fromFullBrauerAlgHom`, `BrauerConfiguration.fullBrauerAlgEquiv`: canonical mutually inverse $k$-algebra homomorphisms and Gabriel presentation isomorphism $\widetilde{\Lambda}_\Gamma(k) \simeqₐ[k] \Lambda_\Gamma(k)$ for nondegenerate $\Gamma$.
- `BrauerConfiguration.instModuleFreeFullBrauerAlgebra`, `BrauerConfiguration.instModuleFiniteFullBrauerAlgebra`, `BrauerConfiguration.finrank_fullBrauerAlgebra`, `BrauerConfiguration.finrank_fullBrauerAlgebra_of_isBrauerGraph`: transported module freeness, finiteness, and free $k$-rank formulas on $\widetilde{\Lambda}_\Gamma(k)$.
- `BrauerConfiguration.toDualNumberAlgHom`, `BrauerConfiguration.fromDualNumberAlgHom`, `BrauerConfiguration.fullBrauerAlgEquivDualNumber`, `BrauerConfiguration.fullBrauerAlgEquivDualNumberOfCardOne`, `BrauerConfiguration.allTruncatedEdgeFullBrauerAlgEquivDualNumber`: degenerate single-polygon all-truncated isomorphism $\widetilde{\Lambda}_\Gamma(k) \simeqₐ[k] \mathrm{DualNumber}\, k$ and concrete non-vacuity specialization.

**Literature-linked results**

- *theorem, exact match* — Defines the Gabriel isomorphism between the pruned and unpruned Brauer configuration algebras and the dual-number collapse. (4 declarations; Green & Schroll 2017; Assem, Simson & Skowroński 2006)
- *theorem, exact match* — Proves the algebraic Gabriel presentation isomorphism and dual-number collapse for degenerate single-polygon configurations. (3 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Concrete Separation Witnesses for Multiserial and Biserial Algebras

`PaperLib.RepresentationTheory.BrauerConfiguration.MultiserialExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/MultiserialExamples.lean) · 16 public theorems · 22 definitions · 1,004 lines

This file constructs the five concrete `ℚ`-algebra witnesses separating every strict inclusion in the multiserial and biserial module/ring hierarchy established in `PaperLib.RepresentationTheory.BrauerConfiguration.SpecialMultiserial`:

1. **`DualNumber ℚ`**: regular module uniserial and ring left special biserial, not semisimple.
2. **`ℚ × ℚ`**: ring left special biserial, while the regular module is not uniserial.
3. **`TrivSqZeroExt ℚ (ℚ × ℚ)`**: local left special biserial algebra, regular module not uniserial.
4. **`TrivSqZeroExt ℚ (Fin 3 → ℚ)`**: local left special multiserial algebra, not (left) biserial.
5. **`Ring.BiserialBoundQuiverAlg = ℚ Q ⧸ ⟨γ α - γ' β⟩`** on `{1, 2, 2', 3, 4}`: left Artinian algebra that is left biserial, while `P(1)` is not special multiserial, so the algebra is neither left special multiserial nor left special biserial.

**Main declarations**

- `TrivSqZeroExt.jacobson_eq_ker_fstHom`, `DualNumber.instIsUniserialRat`, `DualNumber.instIsLeftSpecialBiserialRat`, `DualNumber.not_isSemisimpleRing_rat`, `Ring.instIsLeftSpecialBiserialRatProd`, `Module.not_isUniserial_rat_prod`.
- `TrivSqZeroExt.instIsSpecialBiserialRatProd`, `TrivSqZeroExt.instIsLeftSpecialBiserialRatProd`, `TrivSqZeroExt.not_isUniserial_rat_prod`, `TrivSqZeroExt.instIsSpecialMultiserialRatFinThree`, `TrivSqZeroExt.instIsLeftSpecialMultiserialRatFinThree`, `TrivSqZeroExt.not_isBiserial_rat_fin_three`, `TrivSqZeroExt.not_isLeftBiserial_rat_fin_three`.
- `Ring.BiserialQuiverVertex`, `Ring.BiserialQuiverArrow`, `Ring.biserialRel`, `Ring.biserialRelIdeal`, `Ring.BiserialBoundQuiverAlg`, `Ring.BiserialBoundQuiverAlg.instIsLeftBiserial`, `Ring.BiserialBoundQuiverAlg.not_isSpecialMultiserial_vertexProjective_v1`, `Ring.BiserialBoundQuiverAlg.not_isLeftSpecialMultiserial`, `Ring.BiserialBoundQuiverAlg.not_isLeftSpecialBiserial`.

**Literature-linked results**

- *theorem, exact match* — Defines explicit bound-quiver Q-algebras witnessing separations between biserial, multiserial, special multiserial, and special biserial rings. (4 declarations; Skowroński & Waschbüsch 1983; Wald & Waschbüsch 1985; Schröer & Zimmermann 2003)
- *theorem, exact match* — Proves strict separation between biserial/multiserial classes and their special counterparts via finite-dimensional bound quiver witnesses. (4 declarations; Skowroński & Waschbüsch 1983; Wald & Waschbüsch 1985)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Skowroński & Waschbüsch 1983](https://doi.org/10.1515/crll.1983.345.172), *Representation-finite biserial algebras.*; [Wald & Waschbüsch 1985](https://doi.org/10.1016/0021-8693(85)90119-x), *Tame biserial algebras*; [Schröer & Zimmermann 2003](https://doi.org/10.1007/s00209-003-0492-4), *Stable endomorphism algebras of modules over special biserial algebras*


### Labeled-Multiset Brauer Configurations and Ribbon-Angle Equivalence

`PaperLib.RepresentationTheory.BrauerConfiguration.MultisetEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/MultisetEquivalence.lean) · 82 public theorems · 21 definitions · 960 lines

This module formalizes Green–Schroll's labeled-multiset presentation of a Brauer configuration $M = (\Gamma_0, \Gamma_1, \mathrm{occ}, \tau, \mathfrak{m})$ (`MultisetBrauerConfiguration`), its `Prop`-valued mixin classes (`IsMultiplicityFree`, `IsNondegenerate`, `IsBrauerGraph`), the bidirectional combinatorial equivalence with `BrauerConfiguration` (`toBrauerConfiguration`, `toMultisetBrauerConfiguration`), and concrete finite realizations.

**Main declarations**

- `MultisetBrauerConfiguration`, `MultisetBrauerConfiguration.HalfEdge`, `MultisetBrauerConfiguration.edgePolygon`, `MultisetBrauerConfiguration.edgeVertex`, `MultisetBrauerConfiguration.vertexFiber`, `MultisetBrauerConfiguration.polygonMultiset`: labeled-multiset Brauer configuration on $(\Gamma_0, \Gamma_1)$, total half-edge type, incidence projections, vertex fibers, and polygon vertex multisets.
- `MultisetBrauerConfiguration.IsTruncated`, `MultisetBrauerConfiguration.IsMultiplicityFree`, `MultisetBrauerConfiguration.IsNondegenerate`, `MultisetBrauerConfiguration.isNondegenerate_of_forall_not_isTruncated`, `MultisetBrauerConfiguration.IsBrauerGraph`: truncated vertex predicate and `Prop`-valued mixin classes.
- `MultisetBrauerConfiguration.toBrauerConfiguration`, `MultisetBrauerConfiguration.vertexEquiv`, `MultisetBrauerConfiguration.polygonEquiv`, `MultisetBrauerConfiguration.toBrauerConfiguration_occ`, `MultisetBrauerConfiguration.toBrauerConfiguration_valency`, `MultisetBrauerConfiguration.toBrauerConfiguration_polygonSize`, `MultisetBrauerConfiguration.isTruncated_toBrauerConfiguration_iff`, `MultisetBrauerConfiguration.not_isTruncated_iff_two_le`, `MultisetBrauerConfiguration.isMultiplicityFree_toBrauerConfiguration_iff`, `MultisetBrauerConfiguration.isNondegenerate_toBrauerConfiguration_iff`, `MultisetBrauerConfiguration.isBrauerGraph_toBrauerConfiguration_iff`: conversion from `MultisetBrauerConfiguration` to `BrauerConfiguration` preserving all invariants.
- `BrauerConfiguration.occFinEquiv`, `BrauerConfiguration.halfEdgeSigmaEquiv`, `BrauerConfiguration.toMultisetBrauerConfiguration`, `BrauerConfiguration.polygonMultiset_toMultisetBrauerConfiguration`, `BrauerConfiguration.isTruncated_toMultisetBrauerConfiguration_iff`, `BrauerConfiguration.isMultiplicityFree_toMultisetBrauerConfiguration_iff`, `BrauerConfiguration.isNondegenerate_toMultisetBrauerConfiguration_iff`, `BrauerConfiguration.isBrauerGraph_toMultisetBrauerConfiguration_iff`: converse conversion from finite `BrauerConfiguration` to `MultisetBrauerConfiguration` preserving all invariants.
- `MultisetBrauerConfiguration.loopMultisetBrauerConfig`, `MultisetBrauerConfiguration.allTruncatedEdgeMultisetBrauerConfig`, `MultisetBrauerConfiguration.triangleMultisetBrauerConfig`, `MultisetBrauerConfiguration.intervalMultisetBrauerConfig`, `MultisetBrauerConfiguration.doubleEdgeMultisetBrauerGraph`: concrete realizations on finite vertex and polygon carriers.

**Literature-linked results**

- *theorem, exact match* — Defines Green-Schroll's labeled-multiset Brauer configurations and canonical round-trip functors with ribbon-angle Brauer configurations. (3 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves preservation of vertex, polygon, truncation, and multiplicity-free invariants across the labeled-multiset equivalence. (2 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Orbit-Branch Uniseriality, Socle Intersections, Special Multiseriality, and Unpruned Corollaries

`PaperLib.RepresentationTheory.BrauerConfiguration.OrbitBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/OrbitBranch.lean) · 24 public theorems · 1 definitions · 761 lines

This module completes the projective module structure theory for pruned Brauer configuration algebras $\Lambda_\Gamma(K)$ over a field $K$ and transports all structural theorems across the Gabriel presentation isomorphism $\widetilde{\Lambda}_\Gamma(k) \simeqₐ[k] \Lambda_\Gamma(k)$ to the unpruned Brauer configuration algebra $\widetilde{\Lambda}_\Gamma(k)$ for any nondegenerate Brauer configuration $\Gamma$ on a finite angle type $H$:

1. **Orbit-chain submodule classification, uniseriality, and simple socle**: For every polygon $U \in \Gamma_1$ and every angle $h \in U$, the orbit-chain submodules $\{0\} = M_{h, 0} \subsetneq M_{h, 1} \subsetneq \dots \subsetneq M_{h, \ell(h)} = M_h$ are strictly ascending and exhaust all $\Lambda_\Gamma(K)$-submodules of $M_h$. Consequently $M_h$ is uniserial, $S(U) = M_{h, 1}$ is a simple $\Lambda_\Gamma(K)$-module contained in every nonzero submodule of $P(U)$, and $\mathrm{soc}(P(U)) = S(U)$.
2. **Branch intersections, radical decomposition, and special multiserial / biserial structure**: Any two distinct angles $h_1 \neq h_2$ in $U$ satisfy $M_{h_1} \cap M_{h_2} = S(U)$, and the non-truncated branches at $U$ sum to $R(U) = \mathrm{rad}(P(U))$. Hence each $P(U)$ is special multiserial and $\Lambda_\Gamma(K)$ is left special multiserial; when $\Gamma$ is a Brauer graph ($\# U = 2$), each $P(U)$ is special biserial and $\Lambda_\Gamma(K)$ is left special biserial.
3. **Transported structural corollaries on $\widetilde{\Lambda}_\Gamma$**: Pulling back along `BrauerConfiguration.fullBrauerAlgEquiv` equips $\widetilde{\Lambda}_\Gamma(k)$ over any commutative ring $k$ with a canonical symmetric Frobenius functional `BrauerConfiguration.fullFrobeniusForm`, and over any field $K$ proves that $\widetilde{\Lambda}_\Gamma(K)$ is quasi-Frobenius, left special multiserial (left special biserial when $\Gamma$ is a Brauer graph), and has central idempotent set $\{0, 1\}$ (equivalently $1$ is a block idempotent) if and only if $\Gamma$ is connected, with concrete `ℚ`-algebra witnesses on `loopBrauerGraph`, `triangleBrauerConfig`, and `disconnectedTwoLoopsBrauerConfig`.

**Main declarations**

- Orbit-chain classification, uniseriality, and socle: `BrauerConfiguration.orbitChainSubmodule_strictMono`, `BrauerConfiguration.isSimpleModule_projSocle`, `BrauerConfiguration.existsUnique_orbitChainSubmodule_eq`, `BrauerConfiguration.isUniserial_orbitBranchSubmodule`, `BrauerConfiguration.projSocle_le_of_ne_bot`, `BrauerConfiguration.socle_projSummand`, `BrauerConfiguration.orbitChainSubmodule_one_eq_socle`.
- Branch intersections, radical decomposition, and multiseriality / biseriality: `BrauerConfiguration.orbitBranchSubmodule_inf_eq_projSocle`, `BrauerConfiguration.iSup_orbitBranchSubmodule_eq_projRadical`, `BrauerConfiguration.iSup_orbitBranchSubmodule_eq_jacobson`, `BrauerConfiguration.isSpecialMultiserial_projSummand`, `BrauerConfiguration.instIsLeftSpecialMultiserialBrauerAlgebra`, `BrauerConfiguration.isSpecialBiserial_projSummand`, `BrauerConfiguration.instIsLeftSpecialBiserialBrauerAlgebra`.
- Unpruned Brauer configuration algebra structural corollaries and witnesses: `BrauerConfiguration.fullFrobeniusForm`, `BrauerConfiguration.isFrobeniusFunctional_fullFrobeniusForm`, `BrauerConfiguration.isSymmetricFrobeniusFunctional_fullFrobeniusForm`, `BrauerConfiguration.instIsQuasiFrobeniusFullBrauerAlgebra`, `BrauerConfiguration.instIsLeftSpecialMultiserialFullBrauerAlgebra`, `BrauerConfiguration.instIsLeftSpecialBiserialFullBrauerAlgebra`, `BrauerConfiguration.isConnected_iff_centralIdempotents_fullBrauerAlgebra_eq_pair`, `BrauerConfiguration.isConnected_iff_isBlockIdempotent_one_fullBrauerAlgebra`, `BrauerConfiguration.isLeftSpecialBiserial_loopBrauerGraph_rat`, `BrauerConfiguration.isLeftSpecialBiserial_fullBrauerAlgebra_loopBrauerGraph_rat`, `BrauerConfiguration.isLeftSpecialMultiserial_triangleBrauerConfig_rat`, `BrauerConfiguration.isLeftSpecialMultiserial_fullBrauerAlgebra_triangleBrauerConfig_rat`, `BrauerConfiguration.centralIdempotents_fullBrauerAlgebra_loopBrauerGraph_rat`, `BrauerConfiguration.not_isBlockIdempotent_one_fullBrauerAlgebra_disconnectedTwoLoops_rat`.

**Literature-linked results**

- *theorem, exact match* — Defines the symmetric Frobenius trace functional transferred to the unpruned Brauer configuration algebra. (1 declaration; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves that Brauer configuration algebras are symmetric special multiserial (and special biserial for Brauer graphs) and characterizes block connectedness. (4 declarations; Green & Schroll 2017; Schroll 2015; Schroll 2018)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*; [Schroll 2015](https://doi.org/10.1016/j.jalgebra.2015.07.037), *Trivial extensions of gentle algebras and Brauer graph algebras*


### Projective Hearts and Indecomposable Projective Classification

`PaperLib.RepresentationTheory.BrauerConfiguration.ProjectiveHeart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/ProjectiveHeart.lean) · 33 public theorems · 8 definitions · 984 lines

This module develops the heart $\mathrm{rad}(M) / (\mathrm{rad}(M) \cap \mathrm{soc}(M))$ of an arbitrary left $R$-module $M$ (`Module.heart`), proves that every nontrivial uniserial module over a ring is indecomposable (`Module.IsUniserial.isIndecomposableModule`), and establishes three core structural theorems for Brauer configuration algebras $\Lambda_\Gamma(K)$ (following Green and Schroll, *Brauer configuration algebras: A generalization of Brauer graph algebras*, Bull. Sci. Math. 141 (2017), 539–572):

1. **Nonvanishing radical square**: over any field $K$ and nondegenerate Brauer configuration $\Gamma$ on a finite angle type $H$, every principal projective summand $P(U)$ satisfies $\mathrm{rad}_{\Lambda_\Gamma(K)}(R(U)) \neq \bot$ and $J(\Lambda_\Gamma(K))^2 \cdot P(U) \neq \bot$ (hence $J(\Lambda_\Gamma(K))^2 \neq \bot$), witnessed by the polygon special cycle $\overline{C}_U$.
2. **Projective heart decomposition and Krull–Schmidt summand count**: for each non-truncated angle $h \in U$, the image $\overline{M}_h$ of $M_h$ in $\mathrm{heart}(P(U)) = \mathrm{rad}(P(U)) / \mathrm{soc}(P(U))$ has $K$-dimension $\ell(h) - 1 \ge 1$, is uniserial and indecomposable, and the family $\{\overline{M}_h\}$ forms an internal direct-sum decomposition of $\mathrm{heart}(P(U))$. Consequently, the total Krull–Schmidt indecomposable summand count of $\mathrm{heart}(P(U))$ equals the number of non-truncated angles in $U$, i.e. $\sum_{w \in \Gamma_0,\, w\text{ non-trunc.}} \mathrm{occ}(w, U)$, with the matching formula on `MultisetBrauerConfiguration`.
3. **Classification of finitely generated indecomposable projective modules**: two principal projective summands $P(U)$ and $P(V)$ are $\Lambda_\Gamma(K)$-linearly equivalent if and only if $U = V$, and every finitely generated indecomposable projective left $\Lambda_\Gamma(K)$-module is isomorphic to $P(U)$ for a unique polygon $U \in \Gamma_1$.

**Main declarations**

- Module heart and uniserial indecomposability: `Module.heart`, `Module.heart_def`, `Module.mkHeart`, `LinearEquiv.heartCongr`, `Module.IsUniserial.isIndecomposableModule`.
- Nonvanishing radical square: `BrauerConfiguration.jacobson_projRadical_ne_bot`, `BrauerConfiguration.jacobson_sq_smul_top_projSummand_ne_bot`, `BrauerConfiguration.jacobson_brauerAlgebra_sq_ne_bot`.
- Projective heart decomposition and summand count: `BrauerConfiguration.heartBranchSubmodule`, `BrauerConfiguration.orbitBranchQuotSocleEquivHeartBranch`, `BrauerConfiguration.finrank_heartBranchSubmodule`, `BrauerConfiguration.isIndecomposableModule_heartBranchSubmodule`, `BrauerConfiguration.iSupIndep_heartBranchSubmodule`, `BrauerConfiguration.iSup_heartBranchSubmodule_eq_top`, `BrauerConfiguration.isInternal_heartBranchSubmodule`, `BrauerConfiguration.projHeartDirectSumEquiv`, `BrauerConfiguration.indecomposableSummandCount_heart_projSummand`, `BrauerConfiguration.indecomposableSummandCount_heart_projSummand_eq_sum_occ`, `MultisetBrauerConfiguration.indecomposableSummandCount_heart_projSummand`.
- Indecomposable projective classification: `BrauerConfiguration.brauerAlgebraDirectSumEquiv`, `BrauerConfiguration.nonempty_projSummand_linearEquiv_iff`, `BrauerConfiguration.existsUnique_projSummand_linearEquiv`.

**Literature-linked results**

- *theorem, exact match* — Defines the heart of a module and the direct-sum decomposition of rad(P(U))/soc(P(U)) into uniserial orbit branches. (4 declarations; Green & Schroll 2017; Skowroński & Waschbüsch 1983; Wald & Waschbüsch 1985)
- *theorem, exact match* — Proves that the heart of each indecomposable projective summand P(U) decomposes internally into uniserial orbit branches. (3 declarations; Green & Schroll 2017; Schroll 2015; Schroll 2018)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Skowroński & Waschbüsch 1983](https://doi.org/10.1515/crll.1983.345.172), *Representation-finite biserial algebras.*; [Wald & Waschbüsch 1985](https://doi.org/10.1016/0021-8693(85)90119-x), *Tame biserial algebras*; [Schroll 2015](https://doi.org/10.1016/j.jalgebra.2015.07.037), *Trivial extensions of gentle algebras and Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Projective Homomorphism Spaces, Radical Homomorphisms, and Cartan Invariants

`PaperLib.RepresentationTheory.BrauerConfiguration.ProjectiveHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/ProjectiveHom.lean) · 47 public theorems · 18 definitions · 970 lines

Structure of $\mathrm{Hom}_{\Lambda_\Gamma(K)}(P(U), P(W))$ for a nondegenerate Brauer configuration $\Gamma$: (1) corner isomorphism $\mathrm{ev}_{U, W} : \mathrm{Hom}(P(U), P(W)) \simeq_K \overline{e}_U \Lambda_\Gamma(K) \overline{e}_W$ with inverse $a \mapsto \rho_a$; (2) radical subspace $\mathrm{rad}(P(U), P(W))$ and its three-way characterization; (3) unpruned orbit-subpath family $\mathcal{P}(W, U)$, coset set $\mathcal{C}(W, U)$, and explicit $K$-bases; (4) uniform Cartan dimension formulas and concrete witnesses.

**Main declarations**

- Corner identification: `projCorner`, `mem_projCorner_iff`, `mem_projCorner_iff_coordLinear`, `projRightMulHom`, `projHomEquivCorner`, `projRightMulHom_comp`, `projRightMulHom_vertexIdem`.
- Radical homomorphisms: `radProjHom`, `mem_radProjHom_iff_not_surjective`, `mem_radProjHom_iff_augAlgHom_eq_zero`, `mem_radProjHom_tfae`, `radProjHom_eq_top_of_ne`.
- Subpaths, cosets, and bases: `fullOrbitSubpathSet`, `ofPath_fullOrbitTotalPath_mul_valency_add`, `fullOrbitCosetSet`, `RadBasisIndex`, `bijOn_fullBrauerAlgEquiv_fullOrbitCosetSet`, `inducedProjHom`, `radProjHomBasis`, `projHomBasisOfNe`, `projEndBasis`.
- Cartan dimensions and witnesses: `finrank_projHom_of_ne`, `finrank_projEnd_add_polygonSize`, `finrank_projEnd`, `finrank_projEnd_int`, `finrank_projEnd_of_isEdge`, `finrank_projEnd_of_isBrauerGraph`, `finrank_projHom_doubleEdgeBrauerGraph`, `finrank_projEnd_doubleEdgeBrauerGraph`, `finrank_projEnd_loopBrauerGraph`, `finrank_projEnd_triangleBrauerConfig`.

**Literature-linked results**

- *theorem, exact match* — Defines corner identifications and explicit bases for Hom(P(U), P(W)), radical homomorphisms, and End(P(U)). (5 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves the explicit Cartan matrix dimension formulas for Hom(P(U), P(W)) and End(P(U)) in terms of vertex occurrences and multiplicities. (3 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Projective Left Summands, Orbit-Step Elements, Orbit Branches, and Explicit Bases

`PaperLib.RepresentationTheory.BrauerConfiguration.ProjectiveSummand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/ProjectiveSummand.lean) · 69 public theorems · 20 definitions · 1,012 lines

Structure of the principal projective left summands $P(U) = \Lambda_\Gamma(K)\overline{e}_U$ of a pruned Brauer configuration algebra $\Lambda_\Gamma(K) = K Q_\Gamma / I_\Gamma$ over a field $K$ for a nondegenerate Brauer configuration $\Gamma$ on a finite angle type $H$:

1. **Projective summands, radicals, socles, orbit steps, and branches**: $P(U)$, $\overline{e}_U$, $\overline{C}_U$, radical $R(U) = \{x \in P(U) \mid \varepsilon_U(x) = 0\}$, socle $S(U) = \Lambda_\Gamma(K)\overline{C}_U = K\overline{C}_U$, $m$-step orbit elements $u_{h, m}$ with left basis-action laws, orbit chains $M_{h, j}$, and orbit branches $M_h = M_{h, \ell(h)}$.
2. **Projectivity, indecomposability, locality, radical, and simple head**: $P(U)$ is projective, indecomposable, has local endomorphism ring, and has unique maximal proper submodule $\mathrm{rad}(P(U)) = R(U)$ with simple $1$-dimensional head $P(U) / \mathrm{rad}(P(U))$.
3. **Explicit $K$-bases and exact dimension formulas**: canonical `Module.Basis` families over $K$ and exact `Module.finrank` formulas for $P(U)$, $R(U)$, $\mathrm{rad}(P(U))$, $M_{h, j}$, $M_h$, and $S(U)$, with witnesses on `loopBrauerGraph` and `intervalBrauerGraph`.

**Main declarations**

- Summands, radicals, socles, orbit steps, and branches: `BrauerConfiguration.projSummand`, `projIdem`, `projSpecialCycle`, `projRadical`, `projSocle`, `orbitStepElem`, `toAlgebra_smul_orbitStepElem`, `properOrbit_smul_orbitStepElem`, `orbitChainSubmodule`, `orbitBranchSubmodule`.
- Projectivity, locality, radical, and head: `BrauerConfiguration.instProjectiveProjSummand`, `isIndecomposableModule_projSummand`, `isLocalRing_end_projSummand`, `le_projRadical_of_ne_top`, `isCoatom_projRadical`, `jacobson_projSummand`, `isSimpleModule_quotient_jacobson_projSummand`, `finrank_quotient_jacobson_projSummand`.
- Explicit $K$-bases and dimensions: `BrauerConfiguration.projSummandBasis`, `projRadicalBasis`, `jacobsonProjSummandBasis`, `orbitChainBasis`, `orbitBranchBasis`, `projSocleBasis`, `finrank_projSummand`, `finrank_projRadical`, `finrank_jacobson_projSummand`, `finrank_projSocle`, `finrank_orbitChainSubmodule`, `finrank_orbitBranchSubmodule`.

**Literature-linked results**

- *theorem, exact match* — Defines the principal projective summands P(U), radical, socle, and uniserial orbit-branch submodules. (5 declarations; Green & Schroll 2017; Schroll 2015)
- *theorem, exact match* — Proves explicit dimension formulas for P(U), rad(P(U)), soc(P(U)), and each uniserial orbit branch. (5 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2015](https://doi.org/10.1016/j.jalgebra.2015.07.037), *Trivial extensions of gentle algebras and Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### The Pruned Brauer Quiver, Relations, and Admissibility

`PaperLib.RepresentationTheory.BrauerConfiguration.QuiverRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/QuiverRelation.lean) · 111 public theorems · 29 definitions · 1,198 lines

This module constructs the pruned Brauer quiver $Q_\Gamma$, operator-order orbit paths $C(h, m)$, special cycles $C_h$, Type 1/2/3 generating relations, the two-sided Brauer ideal $I_\Gamma$, and the pruned Brauer configuration algebra $\Lambda_\Gamma(k) = k Q_\Gamma / I_\Gamma$ on `TauCeti.pathAlgebra` and `TauCeti.Quiver.TotalPath`. We prove the path trichotomy, uniqueness of positive-length orbit paths, admissibility $\mathfrak{R}^{N_\Gamma} \subseteq I_\Gamma \subseteq \mathfrak{R}^2$ (`TauCeti.IsAdmissibleIdeal`), module-finiteness of $\Lambda_\Gamma(k)$, and over any field $K$ that $\Lambda_\Gamma(K)$ is finite-dimensional and basic (`TauCeti.IsBasic`) with $J(\Lambda_\Gamma(K)) = \pi_\Gamma(\mathfrak{R})$ and $\Lambda_\Gamma(K) / J(\Lambda_\Gamma(K)) \simeq (\Gamma.\mathrm{Polygon} \to K)$.

**Main declarations**

- `BrauerConfiguration.QuiverVertex`, `BrauerConfiguration.Arrow`, `BrauerConfiguration.instQuiver`, `BrauerConfiguration.arrowOfAngle`, `BrauerConfiguration.orbitPath`, `BrauerConfiguration.orbitTotalPath`, `BrauerConfiguration.specialCycleElem`: pruned quiver $Q_\Gamma$, operator-order orbit paths $C(h, m)$, and special cycles $C_h$.
- `BrauerConfiguration.type1RelElem`, `BrauerConfiguration.type2RelElem`, `BrauerConfiguration.type3RelElem`, `BrauerConfiguration.brauerRelationSet`, `BrauerConfiguration.brauerIdeal`, `BrauerConfiguration.BrauerAlgebra`, `BrauerConfiguration.admissibilityBound`: Type 1/2/3 relations, $I_\Gamma$, $\Lambda_\Gamma(k)$, and $N_\Gamma$.
- `BrauerConfiguration.HasType3Factor`, `BrauerConfiguration.orbitTotalPath_or_hasType3Factor`, `BrauerConfiguration.orbitTotalPath_inj_of_pos`, `BrauerConfiguration.isAdmissibleIdeal_brauerIdeal`, `BrauerConfiguration.isBasic_brauerAlgebra`, `BrauerConfiguration.quotientJacobsonBrauerAlgEquiv`: path trichotomy, orbit-path uniqueness, admissibility, and semisimple radical quotient.

**Literature-linked results**

- *theorem, exact match* — Defines the pruned Brauer quiver, orbit elements, admissibility nilpotency bound, and radical-quotient identification. (5 declarations; Green & Schroll 2017; Schroll 2018)
- *theorem, exact match* — Proves admissibility of the pruned Brauer ideal and identifies the Jacobson radical of the pruned Brauer algebra with the arrow ideal. (5 declarations; Green & Schroll 2017; Assem, Simson & Skowroński 2006)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Uniserial, Biserial, Multiserial, and Special Multiserial Modules and Rings

`PaperLib.RepresentationTheory.BrauerConfiguration.SpecialMultiserial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/SpecialMultiserial.lean) · 55 public theorems · 10 definitions · 982 lines

This module develops the module-level and ring-level hierarchy of uniserial, biserial, special biserial, multiserial, and special multiserial modules and rings over arbitrary associative unital rings, forming the representation-theoretic foundation for Brauer graph algebras and Brauer configuration algebras:

1. **Modules (`namespace Module`)**: `IsUniserial`, `IsMultiserial`, `IsSpecialMultiserial`, `IsBiserial`, `IsSpecialBiserial`, with `.of_fintype`, `.of_card_le_two`, and `.of_natCard_le_two`.
2. **Rings (`namespace Ring`)**: `IsLeftMultiserial`, `IsLeftSpecialMultiserial`, `IsLeftBiserial`, `IsLeftSpecialBiserial` via complete primitive orthogonal idempotent decompositions.
3. **Permanence & invariance**: uniseriality of simple/submodule/quotient modules and cyclicity over division rings; radical-zero and semisimple special biseriality; full implication diamonds; `[IsLocalRing R]` and `[IsArtinianRing R]` criteria; semilinear, linear, and ring transfers.

**Main declarations**

- `Module.IsMultiserial`, `Module.IsSpecialMultiserial`, `Module.IsBiserial`, `Module.IsSpecialBiserial`, with `_iff`, `.of_fintype`, `.of_card_le_two`, and `.of_natCard_le_two`.
- `Ring.IsLeftMultiserial`, `Ring.IsLeftSpecialMultiserial`, `Ring.IsLeftBiserial`, `Ring.IsLeftSpecialBiserial`, and their `_iff`, `.of_fintype`, and `.of_finite` APIs.
- `Module.IsUniserial.of_subsingleton`, `Module.IsUniserial.of_isSimpleModule`, `Module.IsUniserial.instSubmodule`, `Module.IsUniserial.instQuotient`, `Module.IsUniserial.exists_span_singleton_eq_top`, `Module.IsSpecialBiserial.of_jacobson_eq_bot`, `Module.jacobson_eq_bot_of_isSemisimpleModule`, `Module.IsSpecialBiserial.of_isSemisimpleModule`.
- `Module.IsUniserial.isSpecialBiserial`, `Module.IsSpecialBiserial.isBiserial`, `Module.IsSpecialBiserial.isSpecialMultiserial`, `Module.IsBiserial.isMultiserial`, `Module.IsSpecialMultiserial.isMultiserial`, `Ring.IsLeftSpecialBiserial.isLeftBiserial`, `Ring.IsLeftSpecialBiserial.isLeftSpecialMultiserial`, `Ring.IsLeftBiserial.isLeftMultiserial`, `Ring.IsLeftSpecialMultiserial.isLeftMultiserial`, `Ring.IsLeftSpecialBiserial.of_isLocalRing_of_isUniserial`, `Ring.isLeftMultiserial_iff_of_complete_primitive`, `Ring.isLeftSpecialMultiserial_iff_of_complete_primitive`, `Ring.isLeftBiserial_iff_of_complete_primitive`, `Ring.isLeftSpecialBiserial_iff_of_complete_primitive`.
- `LinearMap.isUniserial_iff_of_bijective`, `LinearMap.isMultiserial_iff_of_bijective`, `LinearMap.isSpecialMultiserial_iff_of_bijective`, `LinearMap.isBiserial_iff_of_bijective`, `LinearMap.isSpecialBiserial_iff_of_bijective`, `LinearEquiv.isUniserial_iff`, `LinearEquiv.isMultiserial_iff`, `LinearEquiv.isSpecialMultiserial_iff`, `LinearEquiv.isBiserial_iff`, `LinearEquiv.isSpecialBiserial_iff`, `RingEquiv.isLeftMultiserial_iff`, `RingEquiv.isLeftSpecialMultiserial_iff`, `RingEquiv.isLeftBiserial_iff`, `RingEquiv.isLeftSpecialBiserial_iff`.

**Literature-linked results**

- *theorem, exact match* — Defines multiserial, special multiserial, biserial, and special biserial conditions for modules and Artin/finite-dimensional rings. (8 declarations; Skowroński & Waschbüsch 1983; Wald & Waschbüsch 1985; Schröer & Zimmermann 2003)
- *theorem, exact match* — Proves equivalence between module-level and complete-primitive-idempotent ring-level multiserial and biserial conditions. (4 declarations; Skowroński & Waschbüsch 1983; Wald & Waschbüsch 1985)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Skowroński & Waschbüsch 1983](https://doi.org/10.1515/crll.1983.345.172), *Representation-finite biserial algebras.*; [Wald & Waschbüsch 1985](https://doi.org/10.1016/0021-8693(85)90119-x), *Tame biserial algebras*; [Schröer & Zimmermann 2003](https://doi.org/10.1007/s00209-003-0492-4), *Stable endomorphism algebras of modules over special biserial algebras*


### Symmetric Frobenius Structure, Primitive Vertex Idempotents, and Block Connectedness

`PaperLib.RepresentationTheory.BrauerConfiguration.Symmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/Symmetric.lean) · 48 public theorems · 4 definitions · 961 lines

This module establishes the symmetric Frobenius algebra structure, dual-basis coordinate formulas, quasi-Frobenius property, polygon augmentation homomorphisms, complete orthogonal primitive vertex idempotents, and combinatorial block-connectedness characterization of the pruned Brauer configuration algebra $\Lambda_\Gamma(k) = k Q_\Gamma / I_\Gamma$ for any nondegenerate Brauer configuration $\Gamma$ on a finite angle type $H$:

1. **Dual basis involution**: `BrauerConfiguration.BasisIndex.dual` implements the involution $(-)^* : \mathcal{B}_\Gamma \to \mathcal{B}_\Gamma$ swapping stationary idempotent and special-cycle indices and sending $\iota_{\mathrm{orb}}(h, m)$ to $\iota_{\mathrm{orb}}(\sigma^m(h), \ell(h) - m)$.
2. **Symmetric Frobenius structure and dual regular module**: over any commutative ring $k$, the canonical functional $\phi_\Gamma = \sum_{U \in \Gamma_1} \varphi_{\iota_{\mathrm{cyc}}(U)}$ satisfies the operator-order Kronecker-delta pairing $\phi_\Gamma(b_{\beta'} b_\beta) = \delta_{\beta', \beta^*}$, symmetry $\phi_\Gamma(x y) = \phi_\Gamma(y x)$, dual-basis coordinate extraction and expansions, `LinearMap.IsSymmetricFrobeniusFunctional`, and an explicit left and right $\Lambda_\Gamma(k)$-equivariant linear isomorphism `BrauerConfiguration.frobeniusDualEquiv` (`Γ.BrauerAlgebra k ≃ₗ[k] Module.Dual k (Γ.BrauerAlgebra k)`). Over any field $K$, the Nakayama automorphism of $\phi_\Gamma$ is trivial (`AlgEquiv.refl`) and $\Lambda_\Gamma(K)$ is a quasi-Frobenius ring (`Ring.IsQuasiFrobenius`).
3. **Polygon augmentations and primitive vertex idempotents**: over any commutative ring $k$, each $\varepsilon_U$ upgrades to a unital $k$-algebra homomorphism `BrauerConfiguration.augAlgHom : Γ.BrauerAlgebra k →ₐ[k] k`, the vertex idempotents $\{\overline{e}_U\}_{U \in \Gamma_1}$ form a complete orthogonal family, and over any integral domain $k$ every $\overline{e}_U$ is primitive (`TauCeti.IsPrimitiveIdempotent`).
4. **Block connectedness equivalence**: over any field $K$, combinatorial connectedness of $\Gamma$ (`BrauerConfiguration.IsConnected`), block-idempotency of $1 \in \Lambda_\Gamma(K)$ (`Ring.IsBlockIdempotent`), and triviality of central idempotents (`TauCeti.centralIdempotents (Γ.BrauerAlgebra K) = {0, 1}`) are equivalent (`List.TFAE`).

**Main declarations**

- `BrauerConfiguration.BasisIndex.dual`, `BrauerConfiguration.BasisIndex.dual_dual`, `BrauerConfiguration.BasisIndex.dualEquiv`: dual involution $(-)^*$ on $\mathcal{B}_\Gamma$.
- `BrauerConfiguration.frobeniusForm_toAlgebra_mul_toAlgebra`, `BrauerConfiguration.frobeniusForm_mul_comm`, `BrauerConfiguration.frobeniusForm_dual_mul_eq_coordLinear`, `BrauerConfiguration.sum_frobeniusForm_dual_mul_smul_toAlgebra`, `BrauerConfiguration.isFrobeniusFunctional_frobeniusForm`, `BrauerConfiguration.isSymmetricFrobeniusFunctional_frobeniusForm`, `BrauerConfiguration.frobeniusDualEquiv`, `BrauerConfiguration.nakayamaAut_frobeniusForm`, `BrauerConfiguration.instIsQuasiFrobeniusBrauerAlgebra`: symmetric Frobenius pairing, dual-basis expansions, regular-dual module isomorphism, trivial Nakayama automorphism, and quasi-Frobenius instance.
- `BrauerConfiguration.augAlgHom`, `BrauerConfiguration.completeOrthogonalIdempotents_vertexIdem`, `BrauerConfiguration.isPrimitiveIdempotent_vertexIdem`: unital $k$-algebra augmentations and complete orthogonal primitive vertex idempotents.
- `BrauerConfiguration.isConnected_tfae`, `BrauerConfiguration.isConnected_iff_isBlockIdempotent_one`, `BrauerConfiguration.isConnected_iff_centralIdempotents_eq_pair`, `BrauerConfiguration.centralIdempotents_loopBrauerGraph_rat`, `BrauerConfiguration.isBlockIdempotent_one_loopBrauerGraph_rat`, `BrauerConfiguration.not_isBlockIdempotent_one_disconnectedTwoLoopsBrauerConfig_rat`: three-way block connectedness equivalence and concrete `ℚ`-algebra witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines the Frobenius dual basis map, nondegenerate Frobenius dual isomorphism, and augmentation-type algebra homomorphism on Brauer algebras. (3 declarations; Green & Schroll 2017; Schroll 2015; Schroll 2018)
- *theorem, exact match* — Proves primitivity/completeness of vertex idempotents and equivalence of graph connectedness with indecomposability of the Brauer configuration algebra. (4 declarations; Green & Schroll 2017; Schroll 2018)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Schroll 2015](https://doi.org/10.1016/j.jalgebra.2015.07.037), *Trivial extensions of gentle algebras and Brauer graph algebras*; [Schroll 2018](https://doi.org/10.1007/978-3-319-74585-5_6), *Brauer Graph Algebras*


### Truncated-Angle Pruning for Brauer Configuration Algebras

`PaperLib.RepresentationTheory.BrauerConfiguration.TruncatedPruning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BrauerConfiguration/TruncatedPruning.lean) · 15 public theorems · 8 definitions · 588 lines

This module formalizes Green–Schroll's truncated-angle pruning theorem (*Brauer configuration algebras: A generalization of Brauer graph algebras*, Bull. Sci. Math. 141 (2017), 539–572, Proposition 2.7): whenever every polygon $U \in \Gamma_1$ of a Brauer configuration $\Gamma$ on $H$ contains at least two distinct non-truncated angles, restricting $\Gamma$ to the subtype `{h : H // ¬ Γ.IsTruncated (Γ.s h)}` produces a canonical Brauer configuration `BrauerConfiguration.pruneTruncated` with zero truncated vertices, preserving nondegeneracy, connectedness, and polygons, and inducing a canonical $k$-algebra isomorphism `(Γ.pruneTruncated hpoly).BrauerAlgebra k ≃ₐ[k] Γ.BrauerAlgebra k` over every commutative ring $k$.

**Main declarations**

- `BrauerConfiguration.pruneTruncated`, `BrauerConfiguration.pruneTruncated_def`, `BrauerConfiguration.pruneTruncated_σ_coe`, `BrauerConfiguration.pruneTruncated_m_s`, `BrauerConfiguration.pruneTruncated_valency_s`, `BrauerConfiguration.pruneTruncated_specialCycleLength`.
- `BrauerConfiguration.not_isTruncated_pruneTruncated`, `BrauerConfiguration.instIsNondegeneratePruneTruncated`, `BrauerConfiguration.isConnected_pruneTruncated_iff`, `BrauerConfiguration.instIsConnectedPruneTruncated`.
- `BrauerConfiguration.pruneTruncatedPolygonEquiv`, `BrauerConfiguration.pruneTruncatedPolygonEquiv_polygonOf`, `BrauerConfiguration.pruneTruncatedPrefunctor`, `BrauerConfiguration.fromPruneTruncatedPrefunctor`.
- `BrauerConfiguration.pruneTruncatedBrauerAlgEquiv`, `BrauerConfiguration.pruneTruncatedBrauerAlgEquiv_vertexIdem`, `BrauerConfiguration.pruneTruncatedBrauerAlgEquiv_arrowElem`, `BrauerConfiguration.pruneTruncatedBrauerAlgEquiv_symm_vertexIdem`, `BrauerConfiguration.pruneTruncatedBrauerAlgEquiv_symm_arrowElem`.
- `BrauerConfiguration.exists_isTruncated_and_pruneTruncatedBrauerAlgEquiv_rat`.

**Literature-linked results**

- *theorem, exact match* — Defines truncated-angle pruning of a Brauer configuration and the induced algebra equivalence on pruned Brauer configuration algebras. (3 declarations; Green & Schroll 2017; Sierra C. 2018)
- *theorem, exact match* — Proves Green-Schroll's pruning invariance theorem showing truncated-vertex pruning eliminates truncated vertices while preserving connectedness and the Brauer algebra. (4 declarations; Green & Schroll 2017; Sierra C. 2018)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Green & Schroll 2017](https://doi.org/10.1016/j.bulsci.2017.06.001), *Brauer configuration algebras: A generalization of Brauer graph algebras*; [Sierra C. 2018](https://doi.org/10.1016/j.jalgebra.2018.06.002), *The dimension of the center of a Brauer configuration algebra*


