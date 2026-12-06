# Cubical Complex

Area `PaperLib.Combinatorics.CubicalComplex` of DeepMind's PaperLib: 15 modules, 692 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 128 | Combinatorial Cubical Complexes, Vertex-Induced Adjunction, Products, and Barycentric Subdivision |
| `ChainComplex/Acyclicity` | 14 | Prism Contraction and Acyclicity of Closed Cubes |
| `ChainComplex/Basic` | 55 | Oriented Cubical Chain Complexes, Boundary Operators, and Homology |
| `ChainComplex/EulerPoincare` | 10 | Cubical Euler–Poincaré Formula and Hollow-Square Homology Witnesses |
| `FaceVector/Basic` | 42 | Cubical `f`-Polynomials, Hetyei's Short Cubical `h`-Vector, and Product Multiplicativity |
| `Factorization` | 21 | Cubical and Simplicial Isomorphisms, Dimension, and Skeletal Factorizations |
| `Freudenthal/Basic` | 56 | Antipodal Involution on Subcubes and Cubical Complexes, and Boundary Exactness |
| `Freudenthal/Triangulation` | 36 | Freudenthal Simplicial Triangulation of Cubical Chain Complexes over `ZMod 2` |
| `SphereFactorization` | 22 | Danzer's Exponential Complex, Kühnel–Schulz Correspondence, and Cube-Sphere Conjecture |
| `Subcube/Basic` | 75 | Subcubes of the Hypercube and the Metropolis–Rota Face Lattice |
| `Subcube/Dimension` | 64 | Free Coordinates, Combinatorial Dimension, Facets, Intervals, and Subcube Enumeration |
| `Subcube/Flag` | 76 | Coordinate Supports, Subset-Family Semantics, and Abraham-Flag Decompositions of Subcubes |
| `VertexLink/Basic` | 23 | Simplicial Vertex and Face Links, Purity, and Coface Euler Identities |
| `VertexLink/Flag` | 21 | Product-Link Joins, Gromov Flag Permanence, Roller–Chepoi Completion, and Witnesses |
| `VertexLink/Median` | 49 | Coordinate-Freed Extensions, Boolean Medians, and Subcube Hamming Gates |

### Combinatorial Cubical Complexes, Vertex-Induced Adjunction, Products, and Barycentric Subdivision

`PaperLib.Combinatorics.CubicalComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Basic.lean) · 128 public theorems · 18 definitions · 1,075 lines

Flags: 2 formalization caveats

This module develops the combinatorial, order-theoretic, graph-theoretic, and enumerative foundations of combinatorial cubical complexes in the Boolean hypercube $\{0, 1\}^\iota$ over an arbitrary coordinate index type `ι` without finiteness or decidability assumptions on `ι`. A cubical complex `CubicalComplex ι` is modeled canonically as a downward-closed set of finite-dimensional subcubes of `{false, true} ^ ι`.

**Main declarations**

- `CubicalComplex`: downward-closed collection of finite-dimensional subcubes on `ι`, equipped with `SetLike` and `CompleteDistribLattice`.
- `CubicalComplex.vertexSet`, `CubicalComplex.ofVerts`, `CubicalComplex.gcVertexSetOfVerts`, `CubicalComplex.giVertexSetOfVerts`: vertex sets, vertex-induced subcomplexes, and their Galois insertion into `Set (ι → Bool)`.
- `CubicalComplex.cube`, `CubicalComplex.point`, `CubicalComplex.cubeBoundary`, `CubicalComplex.skeleton`, `CubicalComplex.IsPure`: principal cubes, point complexes, cube boundaries, skeleta, and purity.
- `CubicalComplex.prod`, `CubicalComplex.cellsProdEquiv`, `CubicalComplex.oneSkeleton`: Cartesian products on `ι ⊕ κ`, cell product equivalence, and `1`-skeleton simple graphs.
- `CubicalComplex.Cell`, `CubicalComplex.barycentricSubdivision`, `CubicalComplex.inclusionOrderHom`, `CubicalComplex.barycentricSubdivisionMap`: face poset cells, first barycentric subdivision via `orderComplex`, and functorial simplicial maps.
- `CubicalComplex.faceCount`, `CubicalComplex.eulerChar`: face counts and combinatorial Euler characteristic, together with formulas on cubes and boundaries and `Fin 2` separating witnesses.

**Literature-linked results**

- *theorem, close match* — Complete-distributive lattice structure of cubical complexes, product cell equivalences, barycentric order-complex properties, and face-count / Euler-characteristic identities. (128 declarations; Metropolis & Rota 1978; Babson, Billera & Chan 1997; Babson & Chan 2000)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*; [Babson, Billera & Chan 1997](https://doi.org/10.1007/bf02773804), *Neighborly cubical spheres and a cubical lower bound conjecture*; [Babson & Chan 2000](https://doi.org/10.1016/s0012-365x(99)00285-x), *Counting faces of cubical spheres modulo two*


### Prism Contraction and Acyclicity of Closed Cubes

`PaperLib.Combinatorics.CubicalComplex.ChainComplex.Acyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/ChainComplex/Acyclicity.lean) · 14 public theorems · 6 definitions · 574 lines

Single-coordinate facet retractions and prism chain homotopies on closed cubes `□(c)` over arbitrary associative unital rings `R`, establishing exactness (`ker ∂_k = im ∂_{k + 1}`, `im ∂_0 = ker ε`) and acyclicity (`H_{k + 1}(□(c); R) = 0`, `H_0(□(c); R) ≃ₗ[R] R`) for every finite-dimensional subcube `c`.

**Main declarations**

- `CubicalComplex.facetFalseDimCell`, `CubicalComplex.prismRetractToFacet`, `CubicalComplex.prismRetract`, `CubicalComplex.prismExtendDimCell`: single-coordinate facet retractions and prism cell extensions on closed cubes `cube c hc`.
- `CubicalComplex.prismHomotopy`, `CubicalComplex.cubicalBoundary_comp_prismHomotopy_zero`, `CubicalComplex.cubicalBoundary_comp_prismHomotopy_succ`, `CubicalComplex.cubicalBoundary_comp_prismRetract`, `CubicalComplex.cubicalBoundary_comp_prismRetractToFacet`: single-coordinate prism chain homotopy identities and chain-map properties on `cube c hc`.
- `CubicalComplex.ker_cubicalBoundary_cube_eq_range`, `CubicalComplex.subsingleton_cubicalHomology_cube_succ`, `CubicalComplex.range_cubicalBoundary_zero_cube_eq_ker_augmentation`, `CubicalComplex.cubicalHomologyZeroCubeEquiv`: exactness and acyclicity of closed cubes over any associative unital ring.

**Literature-linked results**

- *theorem, exact match* — Chain-homotopy identity on closed subcubes and vanishing of positive-degree cubical homology together with H_0(cube; R) ~= R. (14 declarations; Kaczynski, Mischaikow & Mrozek 2004; Metropolis & Rota 1978)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*


### Oriented Cubical Chain Complexes, Boundary Operators, and Homology

`PaperLib.Combinatorics.CubicalComplex.ChainComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/ChainComplex/Basic.lean) · 55 public theorems · 19 definitions · 656 lines

Flags: 1 formalization caveat

Foundations for oriented cubical chain complexes over arbitrary associative unital rings `R`: single-coordinate prism extensions of subcubes, `k`-cell bundles, finitely supported cubical chains, coordinate position counters, signed cubical boundary operators (`∂_k ∘ ∂_{k + 1} = 0`), degree-`0` augmentation (`ε ∘ ∂_0 = 0`), concrete cubical homology left `R`-modules `H_n(K; R) = ker ∂_n^out ⧸ im ∂_n`, cubical Betti numbers over division rings, and subcomplex inclusion functoriality.

**Main declarations**

- `Subcube.prismExtend`: freeing a single coordinate `i` of a subcube to `none`.
- `CubicalComplex.DimCell`, `CubicalComplex.CubicalChain`, `CubicalComplex.PrevDimCell`, `CubicalComplex.PrevCubicalChain`: `k`-dimensional cell structures, free left `R`-modules of finitely supported cubical `k`-chains, and degree-shifted targets for outgoing boundaries.
- `CubicalComplex.coordPos`, `CubicalComplex.facetDimCell`, `CubicalComplex.cubicalBoundaryCell`, `CubicalComplex.cubicalBoundary`, `CubicalComplex.cubicalOutBoundary`, `CubicalComplex.augmentation`: coordinate position counters, codimension-`1` facet cells, signed cubical boundary operators, outgoing boundaries, and the degree-`0` augmentation map.
- `CubicalComplex.CubicalHomology`, `CubicalComplex.bettiNumber`, `CubicalComplex.homologyZeroEquivOfRangeEqKerAugmentation`: concrete cubical homology left `R`-modules `ker ∂_n^out ⧸ im ∂_n`, cubical Betti numbers over division rings, and degree-`0` augmentation isomorphisms when `im ∂_0 = ker ε`.
- `CubicalComplex.chainInclusion`, `CubicalComplex.homologyMap`: functorial chain and homology maps induced by subcomplex inclusions `K ≤ L`.

**Literature-linked results**

- *theorem, exact match* — Facet commutation identities, d^2 = 0 for the signed cubical boundary operator, augmentation exactness relations, and functoriality of induced cubical homology maps. (55 declarations; Kaczynski, Mischaikow & Mrozek 2004; Metropolis & Rota 1978)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*


### Cubical Euler–Poincaré Formula and Hollow-Square Homology Witnesses

`PaperLib.Combinatorics.CubicalComplex.ChainComplex.EulerPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/ChainComplex/EulerPoincare.lean) · 10 public theorems · 6 definitions · 438 lines

The cubical Euler–Poincaré formula `χ(K) = ∑ (-1)^n β_n(K; D)` over arbitrary division rings `D` (both bounded-sum and `finsum` forms), together with explicit hollow-square (`∂□(⊤)`) versus solid-square (`□(⊤)`) homology isomorphisms and Betti-number witnesses on `Fin 2`.

**Main declarations**

- `CubicalComplex.bettiNumber_eq_zero_of_bound`, `CubicalComplex.eulerChar_eq_sum_bettiNumber`, `CubicalComplex.eulerChar_eq_finsum_bettiNumber_of_bound`, `CubicalComplex.eulerChar_eq_finsum_bettiNumber`: vanishing of Betti numbers above dimension bounds and bounded / `finsum` cubical Euler–Poincaré formulas over arbitrary division rings.
- `CubicalComplex.hollowSquareVertex`, `CubicalComplex.hollowSquareEdge`, `CubicalComplex.hollowSquareCycle`, `CubicalComplex.hollowSquareKerOneEquiv`, `CubicalComplex.hollowSquareHomologyOneEquiv`, `CubicalComplex.range_cubicalBoundary_zero_hollowSquare`, `CubicalComplex.hollowSquareHomologyZeroEquiv`: explicit `R`-linear homology isomorphisms `H_1(∂□(⊤); R) ≃ₗ[R] R` and `H_0(∂□(⊤); R) ≃ₗ[R] R` over arbitrary unital rings `R`.
- `CubicalComplex.bettiNumber_hollowSquare_zero`, `CubicalComplex.bettiNumber_hollowSquare_one`, `CubicalComplex.bettiNumber_solidSquare_one`, `CubicalComplex.exists_bettiNumber_one_pos_fin_two`, `CubicalComplex.exists_bettiNumber_one_eq_zero_fin_two`: hollow-square versus solid-square Betti-number computations and separating non-vacuity witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Cubical Euler-Poincare formula equating combinatorial Euler characteristic with the alternating sum of cubical Betti numbers over any division ring, plus hollow- vs solid-square Betti numbers. (10 declarations; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Cubical `f`-Polynomials, Hetyei's Short Cubical `h`-Vector, and Product Multiplicativity

`PaperLib.Combinatorics.CubicalComplex.FaceVector.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/FaceVector/Basic.lean) · 42 public theorems · 5 definitions · 614 lines

Flags: 3 formalization caveats

This module defines the enumerative polynomial invariants of combinatorial cubical complexes `CubicalComplex ι` over arbitrary coordinate index types `ι`: the cubical `f`-polynomial, Hetyei's short cubical `h`-polynomial and `h`-numbers, coface alternating Euler sums, and Eulerian cubical `d`-manifolds. It establishes modular lattice valuations, closed forms on cubes and cube boundaries, binomial face-count reconstruction, and multiplicativity across Cartesian products `CubicalComplex.prod`.

**Main declarations**

- `CubicalComplex.fPolynomial`: cubical `f`-polynomial `∑ᶠ c : K.Cell, X ^ c.1.dim` in `ℤ[X]`, together with coefficient extraction, Euler characteristic and cardinality evaluations, lattice valuation, and closed forms on cubes and cube boundaries.
- `CubicalComplex.shortCubicalHPolynomial`, `CubicalComplex.shortCubicalHNumber`: Hetyei's short cubical `h`-polynomial and `h`-numbers at dimension parameter `d`, endpoint evaluations, constant cube formula `(2 : ℤ[X]) ^ c.dim`, binomial reconstruction of `2 ^ k * K.faceCount k`, and product multiplicativity across `CubicalComplex.prod`.
- `CubicalComplex.cofaceEulerSum`, `CubicalComplex.IsEulerianCubicalManifold`: coface alternating Euler sums and Eulerian cubical `d`-manifolds, together with empty-complex and finite-filter unfolding APIs.

**Literature-linked results**

- *theorem, close match* — Evaluations and multiplicativity under Cartesian products for cubical f-polynomials and short cubical h-polynomials, together with Dehn-Sommerville symmetry on Eulerian cubical manifolds. (42 declarations; Babson, Billera & Chan 1997; Babson & Chan 2000; Metropolis & Rota 1978)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Babson, Billera & Chan 1997](https://doi.org/10.1007/bf02773804), *Neighborly cubical spheres and a cubical lower bound conjecture*; [Babson & Chan 2000](https://doi.org/10.1016/s0012-365x(99)00285-x), *Counting faces of cubical spheres modulo two*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*


### Cubical and Simplicial Isomorphisms, Dimension, and Skeletal Factorizations

`PaperLib.Combinatorics.CubicalComplex.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Factorization.lean) · 21 public theorems · 10 definitions · 771 lines

Domain-agnostic theory of face-poset isomorphisms and skeletal factorizations for both combinatorial cubical complexes (`CubicalComplex`) and simplicial precomplexes (`PreAbstractSimplicialComplex`):

1. **Cubical Isomorphisms, Dimension, and Factorizations (`CubicalComplex`)**:
- `CubicalComplex.Iso`: order isomorphisms `K.Cell ≃o L.Cell` of cubical face posets, proving automatic dimension preservation (`CubicalComplex.Iso.dim_eq`), face-count equality, and purity invariance.
- `CubicalComplex.HasDim` and `CubicalComplex.Factors L K l`: equality of dimension `l` together with a finite family of subcomplexes of `K`, each isomorphic to `L`, covering `K` and partitioning the `l`-dimensional cells of `K`.
- Local $h$-face incidence divisibility (`CubicalComplex.Factors.isTDesignAdmissible_of_cubeSkeleton`): if `((⊤ : CubicalComplex (Fin (l + 1))).skeleton l).Factors` `((⊤ : CubicalComplex (Fin n)).skeleton l) l` (`1 ≤ l`), then `PaperLib.BlockDesign.IsTDesignAdmissible l n (l + 1) 1`.
2. **Simplicial Isomorphisms, Vertex Embeddings, and Factorizations (`PreAbstractSimplicialComplex`)**:
- `PreAbstractSimplicialComplex.Iso`, `PreAbstractSimplicialComplex.Iso.card_eq`, `PreAbstractSimplicialComplex.Iso.vertexEquiv`, `PreAbstractSimplicialComplex.Iso.map_face_eq`: face-poset order isomorphisms automatically preserve simplex cardinalities and act via induced vertex bijections.
- `PreAbstractSimplicialComplex.HasDim` and `PreAbstractSimplicialComplex.Factors`.

**Main declarations**

- `CubicalComplex.Iso`, `CubicalComplex.Iso.dim_eq`, `CubicalComplex.Iso.faceCount_eq`, `CubicalComplex.Iso.isPure_iff`, `CubicalComplex.HasDim`, `CubicalComplex.Factors`, `CubicalComplex.Factors.of_iso`, `CubicalComplex.Factors.faceCount_dvd`, `CubicalComplex.Factors.isTDesignAdmissible_of_cubeSkeleton`.
- `PreAbstractSimplicialComplex.Iso`, `PreAbstractSimplicialComplex.Iso.card_eq`, `PreAbstractSimplicialComplex.Iso.exists_singleton`, `PreAbstractSimplicialComplex.Iso.vertexEquiv`, `PreAbstractSimplicialComplex.Iso.map_face_eq`, `PreAbstractSimplicialComplex.HasDim`, `PreAbstractSimplicialComplex.Factors`.

**Literature-linked results**

- *theorem, close match* — Invariance of dimension, purity, and face counts under complex isomorphisms, and arithmetic divisibility / t-design admissibility obstructions to cube-skeleton factorizations. (21 declarations; Hammack & Kainen 2021; Hammack & Kainen 2020)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Hammack & Kainen 2021](https://doi.org/10.1080/00029890.2020.1867472), *A New View of Hypercube Genus*; [Hammack & Kainen 2020](https://doi.org/10.26493/2590-9770.1285.fd8), *Sphere decompositions of hypercubes*; [Babson, Billera & Chan 1997](https://doi.org/10.1007/bf02773804), *Neighborly cubical spheres and a cubical lower bound conjecture*


### Antipodal Involution on Subcubes and Cubical Complexes, and Boundary Exactness

`PaperLib.Combinatorics.CubicalComplex.Freudenthal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Freudenthal/Basic.lean) · 56 public theorems · 5 definitions · 714 lines

This module develops the coordinatewise antipodal involution on subcubes (`Subcube.antipode`) and cubical complexes (`CubicalComplex.antipodeChainMap`), together with low-degree exactness of the boundary complex `cubeBoundary (⊤ : Subcube ι) hc` of the full hypercube over finite index types `ι`.

**Main declarations**

- **Hypercube vertex antipode**: `SimpleGraph.indexedCubeAntipode`, extending `SimpleGraph.cubeAntipode` from `Fin n` to arbitrary coordinate index types `ι`, with involutivity, injectivity, and antitonicity.
- **Subcube antipode**: `Subcube.antipode`, `Subcube.antipodeOrderIso`, `Subcube.verts_antipode`, `Subcube.verts_antipode_fin`, `Subcube.freeSet_antipode`, `Subcube.dim_antipode`, `Subcube.antipode_facet`, `Subcube.lowerVertex_antipode`, `Subcube.upperVertex_antipode`, `Subcube.lowerVertex_le_of_mem_verts`, and `Subcube.le_upperVertex_of_mem_verts`.
- **Cubical chain antipode over `ZMod 2`**: `CubicalComplex.antipodeDimCell`, `CubicalComplex.antipodeChainMap`, `CubicalComplex.antipodeChainMap_comp_self`, `CubicalComplex.cubicalBoundary_comp_antipodeChainMap`, `CubicalComplex.augmentation_comp_antipodeChainMap`, and `CubicalComplex.cubeBoundary_top_antipode_mem`.
- **Low-degree exactness of `cubeBoundary ⊤ hc`**: `CubicalComplex.chainInclusion_cubeBoundary_top_bijective`, `CubicalComplex.range_augmentation_cubeBoundary_top_eq_top`, `CubicalComplex.range_cubicalBoundary_zero_cubeBoundary_top_eq_ker_augmentation`, and `CubicalComplex.ker_cubicalBoundary_cubeBoundary_top_eq_range`, together with `Fin 2` and `Fin 3` sharpness and nontriviality witnesses.

**Literature-linked results**

- *theorem, close match* — Order-preserving involution properties of subcube antipodes, chain-map commutation with cubical boundary operators, and low-degree exactness on hypercube boundaries. (56 declarations; Kaczynski, Mischaikow & Mrozek 2004; Metropolis & Rota 1978)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*


### Freudenthal Simplicial Triangulation of Cubical Chain Complexes over `ZMod 2`

`PaperLib.Combinatorics.CubicalComplex.Freudenthal.Triangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Freudenthal/Triangulation.lean) · 36 public theorems · 12 definitions · 1,385 lines

This module constructs the Freudenthal simplicial subdivision chain map from the cubical cellular chain complex of any cubical complex `K : CubicalComplex ι` over `ZMod 2` to the unoriented simplicial chain complex of `orderComplex (ι → Bool)` (where `ι → Bool` carries the pointwise Boolean partial order `false ≤ true`), proving that it commutes with boundaries, antipodal involutions, and degree-`0` augmentations, and that maximal Freudenthal simplices in a `j`-cube sort into monotone `j`-step paths in the hypercube graph.

**Main declarations**

- **Order-complex carrier, augmentation, and antipode**: `CubicalComplex.cubeOrderComplex`, `PreAbstractSimplicialComplex.zmodTwoAugmentation`, `PreAbstractSimplicialComplex.zmodTwoAugmentation_comp_zmodTwoBoundary`, `PreAbstractSimplicialComplex.orderComplexAntipodeSimplex`, `PreAbstractSimplicialComplex.orderComplexAntipodeMap`, `PreAbstractSimplicialComplex.orderComplexAntipodeMap_comp_self`, `PreAbstractSimplicialComplex.zmodTwoBoundary_comp_orderComplexAntipodeMap`, and `PreAbstractSimplicialComplex.zmodTwoAugmentation_comp_orderComplexAntipodeMap`.
- **Freudenthal simplices and chain map**: `CubicalComplex.freudenthalSimplices`, `CubicalComplex.freudenthalCell`, `CubicalComplex.freudenthalMap`, `CubicalComplex.zmodTwoBoundary_comp_freudenthalMap`, `CubicalComplex.freudenthalMap_comp_antipodeChainMap`, and `CubicalComplex.zmodTwoAugmentation_comp_freudenthalMap`.
- **Monotone hypercube paths on maximal simplices**: `CubicalComplex.simplexChain`, `CubicalComplex.adj_simplexChain_of_mem_freudenthalSimplices`, `CubicalComplex.exists_adj_chain_of_mem_freudenthalSimplices`, and `CubicalComplex.exists_adj_chain_hypercubeGraph_of_mem_freudenthalSimplices`, together with positive and sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Equivariance and boundary-commutation properties of the Freudenthal cubical-to-simplicial subdivision chain map over ZMod 2. (36 declarations; Kaczynski, Mischaikow & Mrozek 2004; Babson & Chan 2000)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Babson & Chan 2000](https://doi.org/10.1016/s0012-365x(99)00285-x), *Counting faces of cubical spheres modulo two*


### Danzer's Exponential Complex, Kühnel–Schulz Correspondence, and Cube-Sphere Conjecture

`PaperLib.Combinatorics.CubicalComplex.SphereFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/SphereFactorization.lean) · 22 public theorems · 3 definitions · 1,205 lines

Flags: states conjecture(s)

Domain-agnostic theory of Danzer's exponential complex $2^K$, the Kühnel–Schulz manifold/sphere equivalence and Eulerian cubical manifold theorem, factorization transport $L \mid K \Rightarrow 2^L \mid 2^K$, Steiner-design cube-skeleton constructions, and the canonical open conjecture on cube-skeleton factorizations into canonical cubical spheres:

1. **Danzer's Exponential Complex (`PreAbstractSimplicialComplex.danzerComplex`)**:
- Construction of `K.danzerComplex : CubicalComplex ι` ($2^K$), finiteness, and exact vertex links (`K.danzerComplex.vertexLink x = K`) and face links (`K.danzerComplex.faceLink c = K.link c.freeFinset`).
- Exact cube-skeleton and boundary identifications: `danzerComplex_skeleton_top` (`2^{\Delta_{n-1}^{l-1}} = \mathcal{Q}_n^l`) and `danzerComplex_simplexBoundary` (`2^{\partial \Delta_k} = \mathcal{Q}_{k+1}^k`).
- Purity equivalence (`isPure_danzerComplex_iff`) and factorization transport (`PreAbstractSimplicialComplex.Factors.danzerComplex`: $L \mid_d K \Rightarrow 2^L \mid_{d+1} 2^K$).
- **Kühnel–Schulz theorems**:
- `PreAbstractSimplicialComplex.isCombinatorialManifold_danzerComplex_iff`: $2^K$ is a combinatorial cubical `k`-manifold iff `K` is a combinatorial `(k - 1)`-sphere.
- `PreAbstractSimplicialComplex.IsCombinatorialSphere.isEulerianCubicalManifold_danzerComplex`: if `K` is a combinatorial `(k - 1)`-sphere (`1 ≤ k`), then $2^K$ is an Eulerian cubical `k`-manifold (`CubicalComplex.IsEulerianCubicalManifold`).
2. **Design Constructions and Canonical Open Conjecture**:
- `CubicalComplex.factors_cubeSkeleton_of_isTDesign`: every nonempty Steiner system $S(l, l+1, n)$ (`Finset.IsTDesign l n (l + 1) 1`) yields a cubical factorization of `(⊤ : CubicalComplex (Fin n)).skeleton l` by `(⊤ : CubicalComplex (Fin (l + 1))).skeleton l`.
- `CubicalComplex.CubeCanonicalSphereFactorizationConjecture`: the open necessity conjecture (Hammack–Kainen 2021) asserting that when `(⊤ : CubicalComplex (Fin (l + 1))).skeleton l` factors `(⊤ : CubicalComplex (Fin n)).skeleton l`, `n` does not lie in `PaperLib.BlockDesign.steinerExceptionalSet (l + 1) l`, together with unconditional proofs at `l = 1` (`factors_cubeSkeleton_one_iff`) and `l = 2` (`factors_cubeSkeleton_two_iff`).

**Main declarations**

- `PreAbstractSimplicialComplex.danzerComplex`, `PreAbstractSimplicialComplex.danzerComplex_def`, `PreAbstractSimplicialComplex.mem_danzerComplex_iff`, `PreAbstractSimplicialComplex.mem_danzerComplex_iff_of_dim_pos`, `PreAbstractSimplicialComplex.danzerComplex_bot`, `PreAbstractSimplicialComplex.danzerComplex_eq_bot_iff`, `PreAbstractSimplicialComplex.finite_cells_danzerComplex`, `PreAbstractSimplicialComplex.danzerComplex_skeleton_top`, `PreAbstractSimplicialComplex.danzerComplex_simplexBoundary`, `PreAbstractSimplicialComplex.vertexLink_danzerComplex`, `PreAbstractSimplicialComplex.faceLink_danzerComplex`, `PreAbstractSimplicialComplex.isPure_danzerComplex_iff`, `CubicalComplex.IsCombinatorialManifold`, `CubicalComplex.isCombinatorialManifold_def`, `CubicalComplex.isCombinatorialManifold_iff`, `PreAbstractSimplicialComplex.isCombinatorialManifold_danzerComplex_iff`, `PreAbstractSimplicialComplex.IsCombinatorialSphere.isEulerianCubicalManifold_danzerComplex`, `PreAbstractSimplicialComplex.Factors.danzerComplex`, `CubicalComplex.factors_cubeSkeleton_of_isTDesign`, `CubicalComplex.CubeCanonicalSphereFactorizationConjecture`, `CubicalComplex.cubeCanonicalSphereFactorizationConjecture_def`, `CubicalComplex.cubeCanonicalSphereFactorizationConjecture_iff`, `CubicalComplex.cubeCanonicalSphereFactorizationConjecture_iff_exists_isTDesign`, `CubicalComplex.factors_cubeSkeleton_one_iff`, `CubicalComplex.factors_cubeSkeleton_two_iff`.

**Literature-linked results**

- *conjecture, exact match* — Canonical cube-sphere factorization conjecture relating skeletal factorizations of hypercubes by l-skeletons of (l+1)-cubes to nontrivial binary t-designs / Steiner systems. (1 declaration; Hammack & Kainen 2021; Hammack & Kainen 2020)
- *theorem, close match* — Vertex-link and purity preservation for Danzer's exponential complex, factorization transport L | K => 2^L | 2^K, t-design reformulation, and 1- and 2-skeleton factorization criteria. (22 declarations; Babson, Billera & Chan 1997; Ehrenborg & Hetyei 2000; Hammack & Kainen 2021; Hammack & Kainen 2020)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Babson, Billera & Chan 1997](https://doi.org/10.1007/bf02773804), *Neighborly cubical spheres and a cubical lower bound conjecture*; [Ehrenborg & Hetyei 2000](https://doi.org/10.1007/s000260050007), *Flags and Shellings of Eulerian Cubical Posets*; [Hammack & Kainen 2021](https://doi.org/10.1080/00029890.2020.1867472), *A New View of Hypercube Genus*; [Hammack & Kainen 2020](https://doi.org/10.26493/2590-9770.1285.fd8), *Sphere decompositions of hypercubes*


### Subcubes of the Hypercube and the Metropolis–Rota Face Lattice

`PaperLib.Combinatorics.CubicalComplex.Subcube.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Subcube/Basic.lean) · 75 public theorems · 12 definitions · 609 lines

Flags: 1 formalization caveat

This module develops the combinatorial and order-theoretic foundations of subcubes of the Boolean hypercube $\{0, 1\}^\iota$ over an arbitrary coordinate index type `ι` without finiteness or decidability assumptions on `ι`. Following Metropolis and Rota, a nonempty subcube is represented by a ternary coordinate assignment `ι → Option Bool`, where `none` marks a free coordinate `*` and `some b` fixes coordinate `i` to `b : Bool`.

**Main declarations**

- `Subcube`: ternary coordinate representation `ι → Option Bool` of a nonempty subcube of the hypercube on `ι`, equipped with `DFunLike`, `PartialOrder`, `OrderTop`, and `SemilatticeSup`.
- `Subcube.vertex`, `Subcube.ofVertexSet`, `Subcube.ofVertexFinset`: `0`-dimensional vertex subcubes and subcubes generated from a base vertex and a set or finset of free coordinates.
- `Subcube.verts`, `Subcube.lowerVertex`, `Subcube.upperVertex`, `Subcube.vertsOrderEmbedding`: underlying vertex set in `Set (ι → Bool)`, canonical corners, and order embedding into the power set of `ι → Bool`.
- `Subcube.Compatible`, `Subcube.inter`, `Subcube.instLatticeWithBot`: coordinate compatibility, nonempty subcube intersection, and the Metropolis–Rota bounded face lattice on `WithBot (Subcube ι)`.

**Literature-linked results**

- *theorem, exact match* — Order embedding into Boolean power sets, compatibility criteria for nonempty vertex intersection, and complete-lattice structure on WithBot (Subcube iota). (75 declarations; Metropolis & Rota 1978; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: Kung, Rota & Yan 2009, *Combinatorics: the Rota way*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Free Coordinates, Combinatorial Dimension, Facets, Intervals, and Subcube Enumeration

`PaperLib.Combinatorics.CubicalComplex.Subcube.Dimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Subcube/Dimension.lean) · 64 public theorems · 10 definitions · 673 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Combinatorics.CubicalComplex.Subcube.Basic` to develop free coordinate sets, finite-dimensional subcubes over arbitrary index types `ι`, combinatorial dimension `Subcube.dim`, codimension-`1` facets, Boolean interval order isomorphisms, Cartesian products across `ι ⊕ κ`, global and local face enumerations, the alternating Euler face identity, and separating witnesses.

**Main declarations**

- `Subcube.freeSet`, `Subcube.IsFiniteDim`, `Subcube.IsFiniteDim.freeFinset`, `Subcube.dim`: free coordinate sets, finite-dimensional subcubes over arbitrary index types, and combinatorial dimension.
- `Subcube.facet`, `Subcube.iccOrderIsoSet`, `Subcube.sumEquivProd`: codimension-`1` facets, Boolean upper interval order isomorphism, and product order isomorphism across `ι ⊕ κ`.
- `Subcube.card_subcube`, `Subcube.card_filter_dim_eq`, `Subcube.IsFiniteDim.ncard_Iic`, `Subcube.IsFiniteDim.ncard_Iic_dim_eq`, `Subcube.sum_alternating_cube_face_count`: global and local face enumerations and the alternating Euler face identity.
- `Subcube.exists_not_compatible_sup_eq_top_fin_two`, `Subcube.exists_ne_compatible_fin_two`, `Subcube.not_isFiniteDim_top_of_infinite`, `Subcube.exists_not_isFiniteDim_nat`: separating compatibility and infinite-dimensional witnesses.

**Literature-linked results**

- *theorem, exact match* — Boolean interval isomorphisms [c_1, c_2] ~= Set (freeSet c_2 \ freeSet c_1), coatom/facet characterizations, and the 3^n total and C(n, k) 2^(n-k) k-face enumeration formulas. (64 declarations; Metropolis & Rota 1978; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: Kung, Rota & Yan 2009, *Combinatorics: the Rota way*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Coordinate Supports, Subset-Family Semantics, and Abraham-Flag Decompositions of Subcubes

`PaperLib.Combinatorics.CubicalComplex.Subcube.Flag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/Subcube/Flag.lean) · 76 public theorems · 10 definitions · 695 lines

This module develops coordinate-support partitions (`Subcube.zeroSet`, `Subcube.oneSet`, `Subcube.zeros`, `Subcube.ones`, `Subcube.twos`), finite subset-family (`012`-row) semantics (`Subcube.boolFunEquivFinset`, `Subcube.toFinsetFamily`, `Subcube.ofFinset`), and the Abraham-Flag first-hit subcube decomposition (`Subcube.flagChild`, `Subcube.flagChildren`) on canonical `Subcube ι`.

**Main declarations**

- `Subcube.zeroSet`, `Subcube.oneSet`, `Subcube.zeros`, `Subcube.ones`, `Subcube.twos`: set-level and `Finset`-level partitions of coordinates into `0`-fixed (`some false`), `1`-fixed (`some true`), and free (`none`) coordinates.
- `Subcube.boolFunEquivFinset`, `Subcube.toFinsetFamily`, `Subcube.ofFinset`: canonical equivalence `(ι → Bool) ≃ Finset ι`, finite subset family represented by a subcube, and singleton-family subcube encoding a `Finset ι`.
- `Subcube.flagChild`, `Subcube.flagChildren`: Abraham-Flag first-hit subcubes along an ordered coordinate list `L : List ι`, partitioning the members of `c.toFinsetFamily` that intersect `L` into pairwise incompatible subcubes.
- `Subcube.exists_flagChildren_partition_fin_two`: concrete witness on `Fin 2` verifying that `flagChildren ⊤ [0, 1]` partitions the `3` nonempty subsets of `Fin 2` into `2` disjoint subcubes of cardinalities `2` and `1`.

**Literature-linked results**

- *theorem, close match* — Three-way coordinate partition identities and pairwise-disjoint subset-family partition properties of flag-child subcubes. (76 declarations; Metropolis & Rota 1978; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: Kung, Rota & Yan 2009, *Combinatorics: the Rota way*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Simplicial Vertex and Face Links, Purity, and Coface Euler Identities

`PaperLib.Combinatorics.CubicalComplex.VertexLink.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/VertexLink/Basic.lean) · 23 public theorems · 4 definitions · 391 lines

This module develops simplicial vertex links and face links of combinatorial cubical complexes, Gromov's flag-link condition, the strict coface order isomorphism, purity of vertex links, and the alternating coface Euler formula over arbitrary coordinate index types `ι`.

**Main declarations**

- `CubicalComplex.vertexLink`, `CubicalComplex.faceLink`: simplicial vertex and face links as `PreAbstractSimplicialComplex ι`.
- `CubicalComplex.HasFlagLinks`: Gromov's flag-link condition requiring every vertex link to satisfy `PreAbstractSimplicialComplex.IsFlag`.
- `CubicalComplex.faceLinkOrderIsoStrictCofaces`: order isomorphism between `K.faceLink a` and strict cofaces `{e ∈ K | a < e}`.
- `CubicalComplex.IsPure.vertexLink_ne_bot`, `CubicalComplex.IsPure.isPure_vertexLink`: nonvoidness and purity of vertex links of pure cubical complexes.
- `CubicalComplex.finsum_cofaces_neg_one_pow_dim_sub_eq_one_sub_eulerChar_faceLink`, `CubicalComplex.sum_cofaces_neg_one_pow_dim_sub_eq_one_sub_eulerChar_faceLink`: alternating coface Euler formulas.

**Literature-linked results**

- *theorem, close match* — Order isomorphism of face links with strict cofaces, purity inheritance for vertex links, and alternating coface Euler-characteristic identities. (23 declarations; Gromov 1987; Babson, Billera & Chan 1997)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Babson, Billera & Chan 1997](https://doi.org/10.1007/bf02773804), *Neighborly cubical spheres and a cubical lower bound conjecture*


### Product-Link Joins, Gromov Flag Permanence, Roller–Chepoi Completion, and Witnesses

`PaperLib.Combinatorics.CubicalComplex.VertexLink.Flag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/VertexLink/Flag.lean) · 21 public theorems · 2 definitions · 522 lines

This module establishes the product-link simplicial join identity, permanence of Gromov's flag-link condition under intersections and Cartesian products, two-skeleton rigidity under `HasFlagLinks`, the Roller–Chepoi median cube-completion theorem over arbitrary coordinate index types `ι`, and concrete `Fin 3` separating witnesses.

**Main declarations**

- `CubicalComplex.vertexLink_prod`, `CubicalComplex.HasFlagLinks.inf`, `CubicalComplex.HasFlagLinks.prod`, `CubicalComplex.skeleton_two_eq_iff_of_hasFlagLinks`: product-link simplicial join identity, flag-link permanence, and two-skeleton rigidity.
- `Subcube.IsMedianClosed.hasFlagLinks_ofVerts`: Roller–Chepoi median cube-completion theorem.
- `CubicalComplex.puncturedThreeCubeVerts`, `CubicalComplex.threeStarVerts`: concrete `Fin 3` hollow-cube, punctured-cube, and `3`-star separation witnesses.

**Literature-linked results**

- *theorem, close match* — Simplicial join formula for vertex links of Cartesian products, permanence of Gromov's flag-link condition, 2-skeleton rigidity, and median-closure sufficiency for vertex-induced complexes. (21 declarations; Gromov 1987; Bandelt & Hedlikova 1983; Mulder & Nebeský 2008)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Bandelt & Hedlikova 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*; [Mulder & Nebeský 2008](https://doi.org/10.1016/j.ejc.2008.09.007), *Axiomatic characterization of the interval function of a graph*


### Coordinate-Freed Extensions, Boolean Medians, and Subcube Hamming Gates

`PaperLib.Combinatorics.CubicalComplex.VertexLink.Median` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CubicalComplex/VertexLink/Median.lean) · 49 public theorems · 6 definitions · 426 lines

This module develops coordinate-freed subcube extensions, Boolean ternary medians, coordinatewise hypercube medians, median-closed vertex subsets, subcube gate projections, and Hamming metric interval characterizations over arbitrary coordinate index types `ι` (specializing to `[Fintype ι]` solely where finite Hamming distances are evaluated).

**Main declarations**

- `Bool.median3`: ternary Boolean majority operation and its algebraic identities.
- `Subcube.freeExtend`: coordinate-freed extension `ext(a, σ)` freeing coordinates in `σ : Finset ι`.
- `Subcube.median`, `Subcube.IsMedianClosed`: coordinatewise hypercube median and median-closed vertex subsets.
- `Subcube.gate`, `Subcube.hammingInterval`: subcube gate projections and Hamming metric intervals.
- `Subcube.hammingDist_eq_add_gate`, `Subcube.eq_gate_iff_forall_verts`, `Subcube.mem_hammingInterval_inter_iff_eq_median`: Hamming gate uniqueness and metric interval median characterization.

**Literature-linked results**

- *theorem, exact match* — Median-algebra identities on {0, 1}^iota, gate decomposition of Hamming distances to subcubes, and triple Hamming-interval intersection characterization of the median. (49 declarations; Bandelt & Hedlikova 1983; Mulder & Nebeský 2008)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Bandelt & Hedlikova 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*; [Mulder & Nebeský 2008](https://doi.org/10.1016/j.ejc.2008.09.007), *Axiomatic characterization of the interval function of a graph*; [Metropolis & Rota 1978](https://doi.org/10.1137/0135057), *Combinatorial Structure of the Faces of the n-Cube*


