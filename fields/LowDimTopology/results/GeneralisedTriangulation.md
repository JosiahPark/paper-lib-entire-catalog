# Generalised Triangulation

Area `PaperLib.LowDimTopology.GeneralisedTriangulation` of DeepMind's PaperLib: 4 modules, 58 public theorems, 96 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 19 | Generalised Triangulations, Face Equivalence Classes, Validity, and Geometric Carriers |
| `IsomorphismSignature` | 15 | Canonical Spanning-Tree Isomorphism Signatures and Decidable Certificates |
| `Truncation` | 12 | Symmetric Vertex Truncation and Real-Boundary Cone-Off |
| `VertexLink` | 12 | Vertex Links, Ideal Vertices, and Four-Dimensional Dehn--Sommerville Equations |

### Generalised Triangulations, Face Equivalence Classes, Validity, and Geometric Carriers

`PaperLib.LowDimTopology.GeneralisedTriangulation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/GeneralisedTriangulation/Basic.lean) · 19 public theorems · 26 definitions · 598 lines

This module formalizes the foundational combinatorial and topological structures of generalised $d$-dimensional triangulations in the sense of Matveev, Burton, Jaco, Rubinstein, and Spreer:

1. **Facet pairings and real boundary**: `LowDimTopology.FacetGluing` and `LowDimTopology.GeneralisedTriangulation` model a finite collection of $n$ abstract $d$-simplices whose codimension-one facets are glued in pairs via involutive fixed-point-free affine identifications (`symm'`, `ne_self'`), permitting self-gluings of distinct facets of the same simplex. `realBoundary` and `gluedFacets` partition `Fin n × Fin (d + 1)`, yielding the facet handshaking identity and closed-evenness parity theorem when $d$ is even.
2. **Face equivalence classes, $f$-vector, Euler characteristic, face injectivity, and orientability**: `OrderedFaceRel` and `FaceRel` define equivalence classes `Face T k` of $k$-subsimplices (`0 ≤ k ≤ d`), `faceNumber T k`, and `eulerChar T`. `IsFaceInjective` formalizes Regina face-injectivity (no face is identified with itself along a non-identity map), `IsOrientable` formalizes consistent simplex orientations, and `no_self_symmetry_of_localFrameCertificate` certifies face injectivity from local coordinate frames.
3. **Geometric and ideal carriers**: `stdSimplex d` and `GeometricCarrier T` form the compact quotient topological space `|T|`, `vertexPoint T` embeds `Face T 0` canonically into `|T|`, and `IdealCarrier T I` removes a prescribed set `I` of ideal vertices.

**Main declarations**

- `LowDimTopology.FacetGluing`, `LowDimTopology.GeneralisedTriangulation`: abstract $d$-simplex collections with involutive fixed-point-free facet pairings.
- `LowDimTopology.GeneralisedTriangulation.realBoundary`, `LowDimTopology.GeneralisedTriangulation.gluedFacets`, `LowDimTopology.GeneralisedTriangulation.IsFacetClosed`, `LowDimTopology.GeneralisedTriangulation.card_gluedFacets_add_card_realBoundary`, `LowDimTopology.GeneralisedTriangulation.even_card_gluedFacets`, `LowDimTopology.GeneralisedTriangulation.even_simplices_of_isFacetClosed`: real boundary and facet handshaking parity.
- `LowDimTopology.OrderedSubsimplex`, `LowDimTopology.Subsimplex`, `LowDimTopology.GeneralisedTriangulation.OrderedFaceRel`, `LowDimTopology.GeneralisedTriangulation.FaceRel`, `LowDimTopology.GeneralisedTriangulation.Face`, `LowDimTopology.GeneralisedTriangulation.faceNumber`, `LowDimTopology.GeneralisedTriangulation.eulerChar`, `LowDimTopology.GeneralisedTriangulation.faceNumber_top`, `LowDimTopology.GeneralisedTriangulation.IsFaceInjective`, `LowDimTopology.GeneralisedTriangulation.IsOrientable`, `LowDimTopology.GeneralisedTriangulation.no_self_symmetry_of_localFrameCertificate`, `LowDimTopology.GeneralisedTriangulation.faceNumber_eq_of_localFrameCertificate`: face equivalence classes, Regina face-injectivity, orientability, and local frame certificates.
- `LowDimTopology.stdSimplex`, `LowDimTopology.GeneralisedTriangulation.GeometricCarrier`, `LowDimTopology.GeneralisedTriangulation.compactSpace_geometricCarrier`, `LowDimTopology.GeneralisedTriangulation.vertexPoint`, `LowDimTopology.GeneralisedTriangulation.IdealCarrier`: compact geometric and ideal carriers.

**Literature-linked results**

- *theorem, broader than source* — Facet-pairing handshaking parity and closed even-dimensional simplex-count parity generalized from 3-dimensional pseudo-triangulations to arbitrary dimension d. (4 declarations; Matveev 2003)

**Sources**: [Jaco & Rubinstein 2003](https://doi.org/10.4310/jdg/1090503053), *0-Efficient Triangulations of 3-Manifolds*; [Burton 2004](https://doi.org/10.1080/10586458.2004.10504538), *Introducing Regina, The 3-Manifold Topology Software*; [Matveev 2003](https://doi.org/10.1007/978-3-662-05102-3), *Algorithmic Topology and Classification of 3-Manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Canonical Spanning-Tree Isomorphism Signatures and Decidable Certificates

`PaperLib.LowDimTopology.GeneralisedTriangulation.IsomorphismSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/GeneralisedTriangulation/IsomorphismSignature.lean) · 15 public theorems · 27 definitions · 1,000 lines

Flags: 1 formalization caveat

This module formalizes Burton's printable base-$64$ isomorphism signature encoding for generalised $d$-dimensional triangulations together with decidable certificate checkers for orientability, face injectivity, and exact $f$-vectors:

1. **Regina printable base-$64$ alphabet**: `LowDimTopology.reginaBase64Decode` and `LowDimTopology.reginaBase64Encode` map between printable ASCII characters (`a`–`z`, `A`–`Z`, `0`–`9`, `+`, `-`) and `Fin 64`, with mutual inverse theorems `reginaBase64Decode_encode` and `reginaBase64Encode_decode`.
2. **Lexicographic permutation ranking and unranking**: `LowDimTopology.permOfLexIndex` and `LowDimTopology.lexIndexOfPerm` establish a computable bijection between `{0, ..., m! - 1}` and `Equiv.Perm (Fin m)` ordered lexicographically by image tuples `(π 0, ..., π (m - 1))`, with mutual inverse theorems `lexIndexOfPerm_permOfLexIndex`, `permOfLexIndex_lexIndexOfPerm`, and `permOfLexIndex_zero`.
3. **Sequential isomorphism signature reconstruction**: `LowDimTopology.decodeIsomorphismSignature` decodes the simplex count $n < 63$, packed base-$4$ facet action trits, destination simplex indices, and little-endian permutation indices into a verified `GeneralisedTriangulation n d`, and `LowDimTopology.isFacetClosed_of_hasNoBoundaryTrit` proves closedness when no boundary trit occurs.
4. **Decidable orientation and local frame certificates**: `LowDimTopology.GeneralisedTriangulation.checkOrientation`, `LowDimTopology.GeneralisedTriangulation.checkLocalFrameCertificate`, and `LowDimTopology.GeneralisedTriangulation.checkIsFaceInjective` decide orientability, face injectivity, and exact $k$-face counts from finite simplex sign and local frame tables.

**Main declarations**

- `LowDimTopology.reginaBase64Decode`, `LowDimTopology.reginaBase64Encode`, `LowDimTopology.reginaBase64Decode_encode`, `LowDimTopology.reginaBase64Encode_decode`: Regina printable base-$64$ alphabet and round-trip identities.
- `LowDimTopology.permOfLexIndex`, `LowDimTopology.lexIndexOfPerm`, `LowDimTopology.lexIndexOfPerm_permOfLexIndex`, `LowDimTopology.permOfLexIndex_lexIndexOfPerm`, `LowDimTopology.permOfLexIndex_zero`: lexicographic permutation ranking and unranking on `Fin m`.
- `LowDimTopology.decodeIsomorphismSignature`, `LowDimTopology.IsWellFormedIsoSig`, `LowDimTopology.HasNoBoundaryTrit`, `LowDimTopology.isFacetClosed_of_hasNoBoundaryTrit`: sequential Regina isomorphism signature reconstruction and closedness soundness.
- `LowDimTopology.GeneralisedTriangulation.checkOrientation`, `LowDimTopology.GeneralisedTriangulation.isOrientable_of_checkOrientation`, `LowDimTopology.GeneralisedTriangulation.LocalFrameCertificate`, `LowDimTopology.GeneralisedTriangulation.checkLocalFrameCertificate`, `LowDimTopology.GeneralisedTriangulation.no_self_symmetry_of_checkLocalFrameCertificate`, `LowDimTopology.GeneralisedTriangulation.faceNumber_eq_of_checkLocalFrameCertificate`, `LowDimTopology.GeneralisedTriangulation.checkIsFaceInjective`, `LowDimTopology.GeneralisedTriangulation.isFaceInjective_of_checkIsFaceInjective`: decidable certificate verification for orientability, face injectivity, and $f$-vectors.

**Literature-linked results**

- *theorem, close match* — Canonical spanning-tree signature representation of generalised triangulations and decidable certificate verification for orientability, face counts, and face injectivity. (8 declarations; Burton 2011)

**Sources**: [Burton 2011](https://doi.org/10.48550/arxiv.1110.6080), *Simplification paths in the Pachner graphs of closed orientable 3-manifold triangulations*; [Burton 2011](https://doi.org/10.1145/1998196.1998220), *The pachner graph and the simplification of 3-sphere triangulations*; [Matveev 2003](https://doi.org/10.1007/978-3-662-05102-3), *Algorithmic Topology and Classification of 3-Manifolds*


### Symmetric Vertex Truncation and Real-Boundary Cone-Off

`PaperLib.LowDimTopology.GeneralisedTriangulation.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/GeneralisedTriangulation/Truncation.lean) · 12 public theorems · 27 definitions · 1,468 lines

This module formalizes three canonical combinatorial operations on generalised triangulations:

1. **First barycentric subdivision (`barycentricSubdivision`)**: subdivides every $d$-simplex of a generalised triangulation $T$ on $n$ simplices into $(d + 1)!$ barycentric $d$-simplices indexed by $(s, \sigma) \in \mathrm{Fin}\,n \times \mathfrak{S}_{d + 1}$, with identity gluing permutations across all internal and external facets. Every gluing preserves vertex rank strictly, making `T.barycentricSubdivision` unconditionally face-injective even when `T` fails face injectivity, and preserving orientability.
2. **Symmetric vertex truncation (`vertexTruncation`)**: for $T$ of dimension $d + 1$ and a vertex $v \in \mathcal{F}_0(T)$, keeps each non-$v$-incident barycentric simplex as $1$ simplex and replaces each $v$-incident barycentric simplex by $d + 1$ staircase $(d + 1)$-simplices triangulating the truncated prism $\Delta^d \times [0, 1]$ along the canonical rank order. `T.vertexTruncation v` is unconditionally face-injective, preserves orientability, has at most $(d + 1) \cdot (d + 2)! \cdot n$ simplices ($72 n$ in dimension $3$), and partitions its real boundary into the disjoint union `redBoundary T v ∪ greenBoundary T v`.
3. **Real-boundary cone-off (`boundaryConeOff`)**: adjoins $|\partial_{\mathrm{real}} U|$ cone $(d + 1)$-simplices to any generalised triangulation $U$ of dimension $d + 1$, gluing base facets to $\partial_{\mathrm{real}} U$ and lateral facets across ridge-adjacent boundary facets so that `U.boundaryConeOff` is facet-closed (`IsFacetClosed`).

**Main declarations**

- `LowDimTopology.GeneralisedTriangulation.sdEquiv`, `LowDimTopology.GeneralisedTriangulation.barycentricSubdivision`, `LowDimTopology.GeneralisedTriangulation.isFaceInjective_of_perm_eq_one`, `LowDimTopology.GeneralisedTriangulation.isFaceInjective_barycentricSubdivision`, `LowDimTopology.GeneralisedTriangulation.isOrientable_barycentricSubdivision`: first barycentric subdivision, unconditional face injectivity, and orientability preservation.
- `LowDimTopology.GeneralisedTriangulation.isVertexIncident`, `LowDimTopology.GeneralisedTriangulation.vertexTruncationCount`, `LowDimTopology.GeneralisedTriangulation.TruncPiece`, `LowDimTopology.GeneralisedTriangulation.truncEquiv`, `LowDimTopology.GeneralisedTriangulation.vertexTruncation`, `LowDimTopology.GeneralisedTriangulation.isFaceInjective_vertexTruncation`, `LowDimTopology.GeneralisedTriangulation.isOrientable_vertexTruncation`, `LowDimTopology.GeneralisedTriangulation.redBoundary`, `LowDimTopology.GeneralisedTriangulation.greenBoundary`, `LowDimTopology.GeneralisedTriangulation.redBoundary_union_greenBoundary`, `LowDimTopology.GeneralisedTriangulation.disjoint_redBoundary_greenBoundary`, `LowDimTopology.GeneralisedTriangulation.simplices_vertexTruncation_le`: canonical symmetric vertex truncation, face injectivity, orientability, red/green boundary partition, and linear simplex bound.
- `LowDimTopology.GeneralisedTriangulation.ConePiece`, `LowDimTopology.GeneralisedTriangulation.coneEquiv`, `LowDimTopology.GeneralisedTriangulation.boundaryConeOff`, `LowDimTopology.GeneralisedTriangulation.isFacetClosed_boundaryConeOff`: real-boundary cone-off and facet-closedness.

**Literature-linked results**

- *theorem, close match* — First barycentric subdivision into (d + 1)! simplices per d-simplex eliminating face self-identifications, preservation of orientability, and coning off real boundary facets. (6 declarations; Rourke & Sanderson 1972)
- *theorem, close match* — Symmetric combinatorial truncation of vertices in generalised triangulations via prism staircase triangulations, partitioning the boundary into truncation (red) and inherited real (green) facets. (10 declarations; Jaco & Rubinstein 2003)

**Sources**: [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Jaco & Rubinstein 2003](https://doi.org/10.4310/jdg/1090503053), *0-Efficient Triangulations of 3-Manifolds*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Matveev 2003](https://doi.org/10.1007/978-3-662-05102-3), *Algorithmic Topology and Classification of 3-Manifolds*


### Vertex Links, Ideal Vertices, and Four-Dimensional Dehn--Sommerville Equations

`PaperLib.LowDimTopology.GeneralisedTriangulation.VertexLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/GeneralisedTriangulation/VertexLink.lean) · 12 public theorems · 16 definitions · 1,172 lines

This module develops combinatorial vertex links of generalised triangulations and proves the universal link--face incidence identity and four-dimensional Dehn--Sommerville equations:

1. **Corners and combinatorial vertex links**: `LowDimTopology.GeneralisedTriangulation.Corner` collects all pairs `(s, i)` of a simplex and local vertex whose `0`-face class equals `v`, and `LowDimTopology.GeneralisedTriangulation.vertexLink` constructs the `d`-dimensional vertex link triangulation `lk_T(v)` on `T.Corner v` using `Fin.succAboveEmb`.
2. **Closedness and face injectivity**: `isFacetClosed_vertexLink` and `isFaceInjective_vertexLink` show that `lk_T(v)` inherits empty real boundary and Regina face injectivity from `T`.
3. **Universal link--face incidence identity**: `sum_faceNumber_vertexLink` proves `∑ v : T.Face 0, (T.vertexLink v).faceNumber k = (k + 2) * T.faceNumber (k + 1)` for every face-injective `(d + 1)`-dimensional triangulation and `k ≤ d` by double-counting pointed `(k + 1)`-subsimplices modulo facet gluings.
4. **Four-dimensional Dehn--Sommerville equations**: `fourDim_two_mul_faceNumber_three`, `fourDim_three_mul_faceNumber_two`, `fourDim_sum_eulerChar_vertexLink`, `fourDim_faceNumber_four_eq`, and `fourDim_singleVertex_ideal_fVector` deduce the linear $f$-vector relations for closed face-injective four-dimensional triangulations whose edge-end links have Euler characteristic `2`, including the single-vertex ideal $f$-vector `(1, f₁, 4 f₁, 5 f₁, 2 f₁)` when `f₀ = 1` and `χ = 1`.

**Main declarations**

- `LowDimTopology.GeneralisedTriangulation.Corner`, `LowDimTopology.GeneralisedTriangulation.linkPerm`, `LowDimTopology.GeneralisedTriangulation.vertexLink`: corners and combinatorial vertex link.
- `LowDimTopology.GeneralisedTriangulation.isFacetClosed_vertexLink`, `LowDimTopology.GeneralisedTriangulation.isFaceInjective_vertexLink`: inheritance of closedness and face injectivity.
- `LowDimTopology.GeneralisedTriangulation.sum_faceNumber_vertexLink`: universal link--face incidence identity.
- `LowDimTopology.GeneralisedTriangulation.fourDim_two_mul_faceNumber_three`, `LowDimTopology.GeneralisedTriangulation.fourDim_three_mul_faceNumber_two`, `LowDimTopology.GeneralisedTriangulation.fourDim_sum_eulerChar_vertexLink`, `LowDimTopology.GeneralisedTriangulation.fourDim_faceNumber_four_eq`, `LowDimTopology.GeneralisedTriangulation.fourDim_singleVertex_ideal_fVector`: four-dimensional Dehn--Sommerville and single-vertex $f$-vector theorems.

**Literature-linked results**

- *theorem, close match* — Combinatorial vertex link triangulation on incident corners, preservation of closedness and face injectivity, and the double-counting link–face incidence identity. (6 declarations; Jaco & Rubinstein 2003)
- *theorem, close match* — Four-dimensional Dehn–Sommerville linear f-vector relations derived from link Euler-characteristic hypotheses, specializing to single-vertex ideal 4-triangulations (1, f₁, 4f₁, 5f₁, 2f₁). (5 declarations; Klee 1964)

**Sources**: [Jaco & Rubinstein 2003](https://doi.org/10.4310/jdg/1090503053), *0-Efficient Triangulations of 3-Manifolds*; [Klee 1964](https://doi.org/10.4153/cjm-1964-053-0), *A Combinatorial Analogue of Poincaré's Duality Theorem*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*


