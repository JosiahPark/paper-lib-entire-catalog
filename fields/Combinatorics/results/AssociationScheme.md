# Association Scheme

Area `PaperLib.Combinatorics.AssociationScheme` of DeepMind's PaperLib: 42 modules, 2,079 public theorems, 364 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingBorderRank` | 67 | Congruence Classification, Trace Pairings, and Border Rank of Alternating Matrices |
| `AlternatingMatrixScheme` | 26 | Alternating Matrix Association Schemes and Delsarte--Goethals Rank-Distance Bounds |
| `AttenuatedSpace` | 35 | Attenuated Spaces, Graph-of-a-Map Coordinates, Association Schemes, and Class Dimension |
| `BoseMesner` | 58 | The Bose--Mesner Algebra and Primitive Idempotent Bases |
| `ClassDimension` | 81 | Class Dimension of Association Schemes, Graph Metric Dimension, and Fiber Partitions |
| `CoherentAlgebra` | 74 | Coherent Algebras, Coherent Closure, and Strongly Regular Designs |
| `CoherentConfig` | 72 | Coherent Configurations, Coherent Algebras, and Orbital Association Schemes |
| `Defs` | 109 | Association Schemes, Relation Partitions, and Intersection Numbers |
| `Delsarte` | 43 | Delsarte Inner Distributions, MacWilliams Positivity, and Linear Programming Bounds |
| `DistanceRegular` | 14 | Distance-Regular Graphs and P- and Q-Polynomial Association Schemes |
| `Eigenmatrix` | 44 | Eigenvalue Matrices, Intersection Spectra, and Graph Eigenvalues |
| `HermitianEigenvalue` | 47 | Parameters and Eigenvalues of the Hermitian Matrix Association Scheme |
| `HermitianMatrixScheme` | 17 | The Hermitian Matrix Association Scheme and Delsarte Bounds |
| `HermitianRankCount` | 27 | Hermitian Rank-One Perturbations, Trace Bicharacter, and Eigenvalue Recurrence |
| `JohnsonScheme` | 49 | The Johnson Association Scheme, Eberlein Eigenvalues, and Middle-Slice Kneser State Transfer |
| `JordanAut` | 41 | Algebraic J-Automorphisms, Algebraic Fusions, and Autonomy |
| `JordanBipartition` | 10 | Symmetric Regularity and Nonregular Bipartition of Jordan Schemes |
| `JordanConfig` | 89 | Coherent Jordan Algebras, Jordan Configurations, and Jordan Schemes |
| `Krein` | 35 | Krein Parameters, Nonnegativity Conditions, Reindexing, and Numerical Self-Duality |
| `LovaszTheta` | 40 | Spectral Inertia, the Lovász $\vartheta$-Function, and Sandwich Bounds |
| `NonbinaryTerwilliger` | 55 | Nonbinary Terwilliger Algebra of the Hamming Scheme |
| `NonbinaryTerwilligerBlocks` | 19 | Block Diagonalization of the Nonbinary Terwilliger Algebra |
| `PQPolynomial` | 48 | P- and Q-Polynomial Association Schemes |
| `PrimaryLeonardPair` | 25 | Terwilliger Generation and the Primary Leonard Pair |
| `QPolynomial` | 15 | Q-Polynomial Association Schemes and Delsarte's Triangle Property |
| `Rainbow` | 123 | Rainbows and Rainbow Algebras |
| `RainbowFusion` | 75 | Rainbow Algebra Properties, Fusions, Isomorphisms, and Witnesses |
| `RankFiveComm` | 5 | Low-Rank Commutativity and Rank-6 Lower Bound for Directed Strongly Regular Graphs |
| `RelCoherentConfig` | 28 | Relational Coherent Configurations, WL-Closure, and Orbitals |
| `SchrijverGram` | 13 | Gram-Matrix Maximum-Eigenvalue Characterization of Schrijver's $\vartheta'(G)$ |
| `Schurian` | 15 | Schurian Association Schemes and Coherent Configurations |
| `SymmetricBorderRank` | 41 | Symmetric Matrix Congruence, One-Step Border Rank Classification, and Class-Fiber Character Sums |
| `SymmetricMatrixScheme` | 26 | Egawa's Association Scheme of Symmetric Matrices and Delsarte--Goethals Singleton Bounds |
| `Terwilliger` | 66 | The Terwilliger Subalgebra, Dual Bose--Mesner Algebra, and Triple-Product Vanishing |
| `ThetaBody` | 71 | The Lovász, Schrijver, and Szegedy $\vartheta$-Bodies and Antiblocking Duality |
| `ThetaHierarchy` | 62 | The Schrijver–Lovász–Szegedy $\vartheta$-Hierarchy, Laplacian Bounds, and Bipartite Inertia |
| `ThinCoherentConfig` | 101 | Thin Coherent Configurations, Thin Association Schemes, and Schurian Characterization |
| `TranslationFourier` | 39 | Translation Association Schemes via Bicharacters, Eigenmatrix Transfer, and $q$-Binomial Bounds |
| `Triple/Defs` | 96 | Association Schemes on Triples: Definitions, Parameters, and Witnesses |
| `Triple/TernaryAlgebra` | 70 | Ternary Adjacency Algebra of an Association Scheme on Triples |
| `Triple/TwoTransitive` | 39 | Association Schemes on Triples from Doubly Transitive Group Actions |
| `VectorChromatic` | 69 | Vector Chromatic Numbers and Conic Duality with Lovász $\vartheta$ and Schrijver $\vartheta'$ |

### Congruence Classification, Trace Pairings, and Border Rank of Alternating Matrices

`PaperLib.Combinatorics.AssociationScheme.AlternatingBorderRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/AlternatingBorderRank.lean) · 67 public theorems · 12 definitions · 1,424 lines

This module develops characteristic-free linear-algebraic and Fourier foundations on the submodule `Matrix.altMatrixSubmodule (Fin m) F` of $m \times m$ alternating (zero-diagonal skew-symmetric) matrices over commutative rings and arbitrary fields (including characteristic $2$), under standard Lean axioms:

1. **Strict-upper coordinates, canonical forms, and congruence classification**: `Matrix.altStrictUpperLinearEquiv`, `Matrix.natCard_altMatrixSubmodule`, `Matrix.unitCongrAltEquiv`, `Matrix.det_fin_four_of_mem_altMatrixSubmodule`, `Matrix.altCanonicalMatrix`, `Matrix.even_rank_of_mem_altMatrixSubmodule`, and `Matrix.exists_isUnit_transpose_mul_mul_eq_altCanonicalMatrix` via descent to the quotient `(Fin m → F) ⧸ LinearMap.ker (Matrix.toBilin' A)` and symplectic basis existence.
2. **Characteristic-free upper trace pairing and rank character sums**: `Matrix.altUpperPairing`, `Matrix.altUpperPairing_mul_mul_transpose`, `AssociationScheme.altRankClass`, `AssociationScheme.altTraceBichar`, `AssociationScheme.altRankCharSum`, and `AssociationScheme.altRankCharSum_eq_of_rank_eq`.
3. **One-step and two-step alternating border matrices and border rank dichotomy**: `Matrix.altBorder1`, `Matrix.altBorder1Equiv`, `Matrix.altBorder1_rank`, `Matrix.altBorder2`, `Matrix.altBorder2Equiv`, `Matrix.altBorder2_altCanonicalMatrix`, `Matrix.altUpperPairing_altBorder1`, and `Matrix.altBorder1_zmod2_witness`.

**Main declarations**

- `Matrix.altStrictUpperLinearEquiv`, `Matrix.instFintypeAltMatrixSubmodule`, `Matrix.natCard_altMatrixSubmodule`, `Matrix.fintypeCard_altMatrixSubmodule`, `Matrix.unitCongrAltEquiv`, `Matrix.rank_transpose_mul_mul_of_isUnit`, `Matrix.det_fin_four_of_mem_altMatrixSubmodule`.
- `Matrix.altCanonicalMatrix`, `Matrix.rank_altCanonicalMatrix_of_two_mul_le`, `Matrix.rank_altCanonicalMatrix`, `Matrix.even_rank_of_mem_altMatrixSubmodule`, `Matrix.exists_isUnit_transpose_mul_mul_eq_altCanonicalMatrix`.
- `Matrix.altUpperPairing`, `Matrix.eq_sum_strictUpper_smul_altBasisMatrix`, `Matrix.altUpperPairing_mul_mul_transpose`.
- `AssociationScheme.altRankClass`, `AssociationScheme.altTraceBichar`, `AssociationScheme.altTraceBichar_nondeg`, `AssociationScheme.altRankCharSum`, `AssociationScheme.altRankCharSum_transpose_mul_mul`, `AssociationScheme.altRankCharSum_eq_of_rank_eq`.
- `Matrix.altBorder1`, `Matrix.altBorder1Equiv`, `Matrix.altBorder1_rank`, `Matrix.altBorder2`, `Matrix.altBorder2Equiv`, `Matrix.altBorder2_altCanonicalMatrix`, `Matrix.altUpperPairing_altBorder1`, `Matrix.altBorder1_zmod2_witness`.

**Literature-linked results**

- *theorem, close match* — One-step and two-step border rank transitions for alternating matrices over finite fields (15 declarations; Delsarte & Goethals 1975)
- *theorem, exact match* — Skew-symmetric congruence normal forms, trace bicharacters, and rank-class character sums for alternating bilinear forms (52 declarations; Delsarte & Goethals 1975; Egawa 1985)

**Sources**: [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Egawa 1985](https://doi.org/10.1016/0097-3165(85)90016-0), *Association schemes of quadratic forms*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Alternating Matrix Association Schemes and Delsarte--Goethals Rank-Distance Bounds

`PaperLib.Combinatorics.AssociationScheme.AlternatingMatrixScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/AlternatingMatrixScheme.lean) · 26 public theorems · 6 definitions · 1,397 lines

This module constructs the symmetric, formally self-dual association scheme on the space `Matrix.altMatrixSubmodule (Fin m) F` of $m \times m$ alternating (zero-diagonal skew-symmetric) matrices over an arbitrary finite field $F$ (including characteristic $2$), identifies its eigenmatrices and rank-class cardinalities with Delsarte--Goethals $q$-binomial matrices `AssociationScheme.delsarteMatrixP`, and proves the Delsarte--Goethals Singleton bound and equality inner distribution for alternating rank-distance sets under standard Lean axioms:

1. **Border character-sum recursions**: `AssociationScheme.altCastUp`, `AssociationScheme.altRankCharSum_altCastUp`, and `AssociationScheme.altRankCharSum_altCanonicalMatrix_succ`.
2. **Algebraic `delsarteMatrixP` recursions and eigenmatrix agreement**: `AssociationScheme.altSchemeC`, `AssociationScheme.delsarteMatrixP_lt_self_succ`, `AssociationScheme.delsarteMatrixP_mul_right`, `AssociationScheme.delsarteMatrixP_succ_dim`, `AssociationScheme.delsarteMatrixP_self_succ`, `AssociationScheme.altRankCharSum_eq_delsarteMatrixP`, and `AssociationScheme.card_altRankClass_eq_delsarteMatrixP`.
3. **Formally self-dual scheme, Delsarte--Goethals Singleton bound, and $\mathbb{F}_2$ witness**: `AssociationScheme.altMatrixSchemeAdj`, `AssociationScheme.altMatrixSchemeIdempotent`, `AssociationScheme.isSymmAssociationScheme_altMatrixScheme`, `AssociationScheme.isFormallySelfDual_altMatrixScheme`, `AssociationScheme.ncard_le_of_altRankDist_ge`, `AssociationScheme.innerDist_eq_of_altRankDist_ge_eq`, `AssociationScheme.card_filter_rank_eq_of_altRankDist_ge_eq`, `AssociationScheme.card_filter_rank_eq_of_submodule_altRankDist_ge_eq`, and `AssociationScheme.altMatrixScheme_zmod2_four_witness`.

**Main declarations**

- `AssociationScheme.altCastUp`, `AssociationScheme.altRankCharSum_altCastUp`, `AssociationScheme.altRankCharSum_altCanonicalMatrix_succ`.
- `AssociationScheme.altSchemeC`, `AssociationScheme.delsarteMatrixP_lt_self_succ`, `AssociationScheme.delsarteMatrixP_mul_right`, `AssociationScheme.delsarteMatrixP_succ_dim`, `AssociationScheme.delsarteMatrixP_self_succ`, `AssociationScheme.altRankCharSum_eq_delsarteMatrixP`, `AssociationScheme.card_altRankClass_eq_delsarteMatrixP`.
- `AssociationScheme.altMatrixSchemeAdj`, `AssociationScheme.altMatrixSchemeIdempotent`, `AssociationScheme.isSymmAssociationScheme_altMatrixScheme`, `AssociationScheme.isPrimitiveIdempotentBasis_altMatrixScheme`, `AssociationScheme.isFormallySelfDual_altMatrixScheme`, `AssociationScheme.firstEigenmatrix_altMatrixScheme`, `AssociationScheme.secondEigenmatrix_altMatrixScheme`.
- `AssociationScheme.ncard_le_of_altRankDist_ge`, `AssociationScheme.innerDist_eq_of_altRankDist_ge_eq`, `AssociationScheme.card_filter_rank_eq_of_altRankDist_ge_eq`, `AssociationScheme.card_filter_rank_eq_of_submodule_altRankDist_ge_eq`, `AssociationScheme.altMatrixScheme_zmod2_four_witness`.

**Literature-linked results**

- *theorem, exact match* — Singleton bounds and Delsarte inner-distribution identities for rank-metric codes of alternating matrices (4 declarations; Delsarte & Goethals 1975; Delsarte 1975)
- *theorem, exact match* — Adjacency matrices, primitive idempotents, and formal self-duality of the association scheme of alternating bilinear forms (22 declarations; Delsarte & Goethals 1975)

**Sources**: [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Attenuated Spaces, Graph-of-a-Map Coordinates, Association Schemes, and Class Dimension

`PaperLib.Combinatorics.AssociationScheme.AttenuatedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/AttenuatedSpace.lean) · 35 public theorems · 20 definitions · 1,428 lines

Given a subspace $E \le V$ of a vector space $V$ over a field $F$, the *attenuated space* consists of all $m$-dimensional subspaces $X \le V$ satisfying $X \cap E = \{0\}$. Relative to any direct-sum complement $W \oplus E = V$, attenuated subspaces correspond bijectively to pairs $(U, f)$ consisting of an $m$-dimensional subspace $U \le W$ and an $F$-linear map $f : U \to E$, realized inside $V$ as the graph $\{u + f(u) : u \in U\}$.

**Main declarations**

- `AssociationScheme.AttenuatedSubspace`, `AssociationScheme.attenuatedProj`, `AssociationScheme.finrank_inf_attenuatedProj`, `AssociationScheme.attenuatedSlope`, `AssociationScheme.attenuatedGraph`, `AssociationScheme.attenuatedGraphEquiv`, `AssociationScheme.attenuatedFiber`, `AssociationScheme.attenuatedFiberEquiv`, `AssociationScheme.finrank_inf_attenuatedGraph`.
- `AssociationScheme.natCard_attenuatedFiber`, `AssociationScheme.natCard_attenuatedSubspace`.
- `AssociationScheme.AttenuatedRelIndex`, `AssociationScheme.attenuatedDiagIndex`, `AssociationScheme.attenuatedSchemeRel`, `AssociationScheme.existsUnique_mem_attenuatedSchemeRel`, `AssociationScheme.relIndex_attenuatedSchemeRel_eq`, `AssociationScheme.isSymmRelAssociationScheme_attenuatedSchemeRel`.
- `AssociationScheme.classDim_attenuatedSchemeRel_le`, `AssociationScheme.classDim_attenuatedSchemeRel_one`, `AssociationScheme.attenuatedSpace_zmod_two_fin_three_witness`, `AssociationScheme.attenuatedSpace_zmod_two_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Symmetric association schemes on attenuated subspaces and upper bounds on their class dimension (14 declarations; Wang, Guo & Li 2009; Guo, Li & Wang 2013)
- *theorem, close match* — Quotient projections, graph parametrizations, and fiber decompositions of attenuated subspaces over finite fields (21 declarations; Wang, Guo & Li 2009; Guo, Wang & Li 2012)

**Sources**: [Wang, Guo & Li 2009](https://doi.org/10.1016/j.ejc.2009.01.002), *Association schemes based on attenuated spaces*; [Guo, Li & Wang 2013](https://doi.org/10.1016/j.disc.2013.10.003), *Incidence matrices of finite attenuated spaces and class dimension of association schemes*; [Guo, Wang & Li 2012](https://doi.org/10.1007/s10878-012-9459-x), *Metric dimension of some distance-regular graphs*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Cameron & van Lint 1991](https://doi.org/10.1017/cbo9780511623714), *Designs, Graphs, Codes and their Links*


### The Bose--Mesner Algebra and Primitive Idempotent Bases

`PaperLib.Combinatorics.AssociationScheme.BoseMesner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/BoseMesner.lean) · 58 public theorems · 10 definitions · 1,108 lines

Flags: 1 formalization caveat

The Bose--Mesner algebra $\mathcal{A} = \mathrm{span}_{\mathbb{C}}\{A_i\}$ of an association scheme, its faithful regular representation via intersection matrices $L_i$, and the existence, Hermiticity, positivity, reality, and pointed uniqueness of primitive idempotent bases.

**Main declarations**

- `IsAssociationScheme.boseMesnerSubmodule`, `boseMesnerSubalgebra`, `boseMesnerStarSubalgebra`, `boseMesnerBasis`, `finrank_boseMesnerSubmodule`, `boseMesnerSubalgebra_comm_iff`
- `AssociationScheme.intersectionMatrix`, `IsAssociationScheme.intersectionMatrix_i₀`, `intersectionMatrix_mul`, `intersectionAlgHom`, `injective_intersectionAlgHom`
- `IsAssociationScheme.IsPrimitiveIdempotentBasis`, `AssociationScheme.linearIndependent_of_orthogonal_idempotents`, `IsPrimitiveIdempotentBasis.toBasis`, `card_eq`, `isCommAssociationScheme`, `existsUnique_equiv`
- `IsCommAssociationScheme.exists_primitiveIdempotentBasis`, `exists_starAlgEquiv_pi`, `isHermitian_of_isIdempotentElem`, `posSemidef_of_isIdempotentElem`, `IsSymmAssociationScheme.isSymm_of_mem_boseMesnerSubmodule`, `im_apply_eq_zero_of_isIdempotentElem`
- `AssociationScheme.completeSchemeIdempotent`, `cycleFourSchemeIdempotent`, `isPrimitiveIdempotentBasis_completeSchemeIdempotent`, `isPrimitiveIdempotentBasis_cycleFourSchemeIdempotent`, `exists_idempotent_nonreal_directedThreeCycleAdj`, `exists_not_isPrimitiveIdempotentBasis`

**Literature-linked results**

- *theorem, exact match* — Primitive idempotent bases of commutative Bose-Mesner algebras and explicit complete-graph and four-cycle idempotents (28 declarations; Bose & Mesner 1959; Delsarte 1975)
- *theorem, exact match* — Bose-Mesner matrix subalgebras, star-subalgebra structure, and regular-representation homomorphisms via intersection matrices (30 declarations; Bose & Mesner 1959; Higman 1987)

**Sources**: [Bose & Mesner 1959](https://doi.org/10.1214/aoms/1177706356), *On Linear Associative Algebras Corresponding to Association Schemes of Partially Balanced Designs*; [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Higman 1987](https://doi.org/10.1016/s0024-3795(87)90326-0), *Coherent algebras*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Bailey 2004](https://doi.org/10.1017/cbo9780511610882), *Association Schemes*


### Class Dimension of Association Schemes, Graph Metric Dimension, and Fiber Partitions

`PaperLib.Combinatorics.AssociationScheme.ClassDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/ClassDimension.lean) · 81 public theorems · 10 definitions · 1,448 lines

Flags: 2 formalization caveats

This module develops class-resolving sets and class dimension for relation partitions and matrix association schemes, bridges them to graph metric dimension via shortest-path distance schemes, determines the exact metric dimension of all finite complete multipartite graphs, and resolves the class dimension of 2-relation fiber-partition schemes:

1. **Class-resolving sets and class dimension (`AssociationScheme`)**: `AssociationScheme.IsClassResolving`, `AssociationScheme.relIndex`, `AssociationScheme.classDim`, upward monotonicity, universal resolving sets for diagonal partitions, existence of optimal finite resolving sets on `[Finite X]`, cardinality bounds, index reindexing and vertex-bijection invariance, and the matrix bridge via `AssociationScheme.IsMatrixClassResolving` and `AssociationScheme.matrixClassDim`.
2. **Distance-scheme correspondence (`SimpleGraph`)**: `SimpleGraph.edistClassRel` (unconditional for every simple graph) and `SimpleGraph.distClassRel` (on connected graphs), identifying class-resolving sets and class dimension with `SimpleGraph.IsMetricGenerator` and `SimpleGraph.metricDim`.
3. **Complete multipartite graphs (`SimpleGraph`)**: the universal characterization `SimpleGraph.isMetricGenerator_completeMultipartiteGraph_iff` and exact formula `SimpleGraph.metricDim_completeMultipartiteGraph` `(∑ i, (card (V i) - 1)) + (#{i | card (V i) = 1} - 1)` across all finite part families (including singleton parts), together with the specialization when at most one part is a singleton and `SimpleGraph.metricDim_completeEquipartiteGraph`.
4. **Fibered partition schemes and non-vacuity witnesses (`AssociationScheme`)**: `AssociationScheme.fiberPartitionRel` on `f : X → ι`, uniting single-fiber (`card ι = 1`) and multi-fiber (`2 ≤ card ι`) regimes via `completeMultipartiteGraph`, verifying `IsSymmRelAssociationScheme` for equipartite fibers, computing `AssociationScheme.matrixClassDim (completeSchemeAdj X)`, and providing finite positive, negative, `K_{2,3}`, `K_{1,1,1}`, and fiber-scheme witnesses under standard Lean axioms.

**Main declarations**

- `AssociationScheme.IsClassResolving`, `AssociationScheme.relIndex`, `AssociationScheme.classDim`.
- `AssociationScheme.IsMatrixClassResolving`, `AssociationScheme.matrixClassDim`.
- `SimpleGraph.edistClassRel`, `SimpleGraph.distClassRel`, `SimpleGraph.isClassResolving_distClassRel_iff_isMetricGenerator`, `SimpleGraph.classDim_distClassRel_eq_metricDim`.
- `SimpleGraph.isMetricGenerator_completeMultipartiteGraph_iff`, `SimpleGraph.metricDim_completeMultipartiteGraph`, `SimpleGraph.metricDim_completeEquipartiteGraph`.
- `AssociationScheme.fiberPartitionRel`, `AssociationScheme.classDim_fiberPartitionRel`, `AssociationScheme.isSymmRelAssociationScheme_fiberPartitionRel`, `AssociationScheme.matrixClassDim_completeSchemeAdj`.

**Literature-linked results**

- *theorem, close match* — Distance-partition and fiber-partition class resolving sets and comparison with graph metric dimension (35 declarations; Guo, Wang & Li 2012; Guo, Li & Wang 2013)
- *theorem, exact match* — Class resolving sets and class dimension for relational and matrix association schemes (46 declarations; Guo, Li & Wang 2013; Guo, Wang & Li 2012)

**Sources**: [Guo, Wang & Li 2012](https://doi.org/10.1007/s10878-012-9459-x), *Metric dimension of some distance-regular graphs*; [Guo, Li & Wang 2013](https://doi.org/10.1016/j.disc.2013.10.003), *Incidence matrices of finite attenuated spaces and class dimension of association schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### Coherent Algebras, Coherent Closure, and Strongly Regular Designs

`PaperLib.Combinatorics.AssociationScheme.CoherentAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/CoherentAlgebra.lean) · 74 public theorems · 14 definitions · 1,458 lines

Real coherent algebras on a finite vertex set $X$, coherent closure and coherent rank of finite simple graphs, standard $\{0, 1\}$-bases and their uniqueness, the real-to-complex symmetric association scheme bridge, fibre diagonals and coherent type matrices (including Higman's strongly regular designs), exact coherent rank formulas for complete, regular complete multipartite, and strongly regular graphs, and a biregular two-fibre coherent rank lower bound.

**Main declarations**

- `AssociationScheme.IsCoherentAlgebra`, `isCoherentAlgebra_top`, `isCoherentAlgebra_sInf`, `realCoherentClosure`, `graphCoherentClosure`, `coherentRank`, `coherentRank_eq_of_graphCoherentClosure_eq`, `coherentRank_le_of_isCoherentAlgebra`, `graphCoherentClosure_eq_of_le_finrank`, `SimpleGraph.Iso.coherentRank_eq`.
- `AssociationScheme.IsZeroOneMatrix.fromBlocks`, `AssociationScheme.IsZeroOneMatrix.sub_of_imp`, `Matrix.mul_mem_span_of_gens`.
- `AssociationScheme.IsCoherentBasis`, `linearIndependent_of_sum_allOnes_real`, `IsCoherentBasis.finrank_eq`, `IsCoherentBasis.hadamard_closed`, `IsCoherentBasis.isCoherentAlgebra_of_mul_closed`, `IsCoherentBasis.range_eq`, `isCoherentBasis_of_real_scheme`, `isCoherentAlgebra_of_real_scheme`, `isSymmAssociationScheme_of_real`.
- `AssociationScheme.fibreDiag`, `HasCoherentType`, `HasCoherentType.finrank_eq`, `HasCoherentType.of_coherentBasis`, `IsStronglyRegularDesign`, `IsStronglyRegularDesign.hasCoherentType`, `IsStronglyRegularDesign.finrank_eq`.
- `AssociationScheme.coherentRank_top_eq_two`, `coherentRank_ge_three`, `graphCoherentClosure_completeMultipartite`, `coherentRank_completeMultipartite_eq_three`, `graphCoherentClosure_isSRGWith`, `coherentRank_isSRGWith_eq_three`, `coherentRank_biregular_ge`, `coherentRank_biregular_ge_of_equiv`.
- `AssociationScheme.coherentRank_top_fin_two`, `coherentRank_cycleFour_eq_three`, `not_isCoherentAlgebra_span_one_fin_two`, `exists_isCoherentAlgebra`, `exists_not_isCoherentAlgebra`, `exists_isStronglyRegularDesign_fin4_sum_fin4`, `exists_hasCoherentType_fin4_sum_fin4`, `exists_isStronglyRegularDesign`, `exists_hasCoherentType`, `not_isStronglyRegularDesign_top_fin_two`, `not_hasCoherentType_top_fin_two`, `exists_not_isStronglyRegularDesign`, `exists_not_hasCoherentType`.

**Literature-linked results**

- *theorem, close match* — Fiber-diagonal projections, coherent block types, and strongly regular designs inside coherent algebras (11 declarations; Higman 1987; Klin, Munemasa, Muzychuk & Zieschang 2003)
- *theorem, exact match* — Coherent matrix algebras closed under ordinary and Hadamard multiplication, coherent closures, and coherent rank (63 declarations; Higman 1987; Evdokimov & Ponomarenko 2000)

**Sources**: [Higman 1987](https://doi.org/10.1016/s0024-3795(87)90326-0), *Coherent algebras*; [Klin, Munemasa, Muzychuk & Zieschang 2003](https://doi.org/10.1016/j.laa.2003.06.020), *Directed strongly regular graphs obtained from coherent algebras*; [Evdokimov & Ponomarenko 2000](https://doi.org/10.37236/1509), *Separability Number and Schurity Number of Coherent Configurations*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### Coherent Configurations, Coherent Algebras, and Orbital Association Schemes

`PaperLib.Combinatorics.AssociationScheme.CoherentConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/CoherentConfig.lean) · 72 public theorems · 15 definitions · 970 lines

Coherent configurations, coherent algebras, the canonical pair-equivalence bijection between coherent algebras and coherent configurations, coherent closures, Weisfeiler--Leman rank of finite digraphs, and orbital (Schurian) association schemes with permutation rank bounds.

**Main declarations**

- `IsCoherentConfig`, `isAssociationScheme_iff_isCoherentConfig`, `AssociationScheme.CoherentAlgebra`, `AssociationScheme.CoherentAlgebra.basisAdj`, `AssociationScheme.CoherentAlgebra.isCoherentConfig_basisAdj`, `AssociationScheme.CoherentAlgebra.exists_isCoherentConfig`, `AssociationScheme.coherentClosure`, `Digraph.wlRank`, `Digraph.wlRank_le_card_of_isCoherentConfig`, `Digraph.exists_isCoherentConfig_card_eq_wlRank`.
- `AssociationScheme.IsVertexTransitiveScheme`, `AssociationScheme.Orbital`, `AssociationScheme.diagOrbital`, `AssociationScheme.orbitalAdjMatrix`, `AssociationScheme.isAssociationScheme_orbital`, `AssociationScheme.isVertexTransitiveScheme_orbital`, `AssociationScheme.adjMatrix_mem_boseMesnerSubalgebra_orbital`, `AssociationScheme.permRank`, `AssociationScheme.orbitalEquivStabilizerOrbits`, `AssociationScheme.permRank_eq_card_stabilizer_orbits`, `Digraph.IsVertexTransitive.wlRank_le_permRank`, `Digraph.IsVertexTransitive.exists_isAssociationScheme_card_eq_wlRank`.
- Concrete `[Nontrivial]` positive, negative, strict-generality, and orbital witnesses.

**Literature-linked results**

- *theorem, exact match* — Group orbitals, permutation rank versus Weisfeiler-Leman rank, and vertex-transitive coherent configurations (18 declarations; Higman 1975; Cameron 2003)
- *theorem, exact match* — Matrix coherent configurations, equivalence with coherent algebras, and homogeneous reduction to association schemes (54 declarations; Higman 1975; Higman 1987)

**Sources**: [Higman 1975](https://doi.org/10.1007/bf00147398), *Coherent configurations*; [Cameron 2003](https://doi.org/10.1142/9789812564481_0004), *Coherent configurations, association schemes and permutation groups*; [Higman 1987](https://doi.org/10.1016/s0024-3795(87)90326-0), *Coherent algebras*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*


### Association Schemes, Relation Partitions, and Intersection Numbers

`PaperLib.Combinatorics.AssociationScheme.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Defs.lean) · 109 public theorems · 21 definitions · 1,047 lines

Flags: 2 formalization caveats

Foundational combinatorial and matrix-theoretic framework of finite association schemes: $\{0, 1\}$-valued relation adjacency matrices, matrix and relational formulations of general, commutative, and symmetric association schemes, their equivalence and reindexing invariance, intersection numbers $p_{ij}^k \in \mathbb{N}$, transpose involution $i \mapsto i'$, valencies $k_i \in \mathbb{N}$, orthogonality and reciprocity, `SimpleGraph` realizations, and witnesses.

**Main declarations**

- `AssociationScheme.allOnes`, `AssociationScheme.IsZeroOneMatrix`, `AssociationScheme.relAdjMatrix`, `AssociationScheme.matrixRel`, `AssociationScheme.relAdjMatrixEquiv`: $J_X$, $\{0, 1\}$-matrices, and the relation-matrix bijection.
- `IsRelAssociationScheme`, `IsCommRelAssociationScheme`, `IsSymmRelAssociationScheme`, `IsAssociationScheme`, `IsCommAssociationScheme`, `IsSymmAssociationScheme`: relational and matrix association schemes, equivalence, and pointed reindexing invariance.
- `AssociationScheme.intersectionNumber`, `AssociationScheme.valency`, `IsAssociationScheme.transposeIndex`, `IsAssociationScheme.toSimpleGraph`: $p_{ij}^k$, $k_i$, transpose involution $i \mapsto i'$, and regular `SimpleGraph` realizations.
- `AssociationScheme.completeSchemeAdj`, `AssociationScheme.cycleFourSchemeAdj`, `AssociationScheme.directedThreeCycleAdj`: concrete symmetric and non-symmetric commutative witnesses.

**Literature-linked results**

- *theorem, close match* — Canonical association scheme instances on complete graphs, four-cycles, and non-symmetric directed three-cycles (13 declarations; Bose & Mesner 1959; Higman 1975)
- *theorem, exact match* — Relational and zero-one matrix association schemes, commutative and symmetric specializations, intersection numbers, and valencies (96 declarations; Bose & Mesner 1959; Delsarte 1975)

**Sources**: [Bose & Mesner 1959](https://doi.org/10.1214/aoms/1177706356), *On Linear Associative Algebras Corresponding to Association Schemes of Partially Balanced Designs*; [Higman 1975](https://doi.org/10.1007/bf00147398), *Coherent configurations*; [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Bailey 2004](https://doi.org/10.1017/cbo9780511610882), *Association Schemes*


### Delsarte Inner Distributions, MacWilliams Positivity, and Linear Programming Bounds

`PaperLib.Combinatorics.AssociationScheme.Delsarte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Delsarte.lean) · 43 public theorems · 6 definitions · 1,277 lines

Flags: 1 formalization caveat

This module develops Delsarte's inner distribution and MacWilliams transform on finite commutative association schemes, Delsarte's linear programming and clique--coclique bounds, formally self-dual and additive translation schemes, and constant-relation and two-relation Delsarte upper bounds:

1. **Inner distributions and MacWilliams positivity**: `AssociationScheme.innerDist` ($a_i(Y) = |Y|^{-1} \mathbf{1}_Y^{\mathsf{T}} A_i \mathbf{1}_Y$), `AssociationScheme.macWilliamsTransform` ($(a(Y) Q)_j = \sum_i a_i(Y) Q_{i, j}$), `AssociationScheme.IsSchemeCode`, inner distribution sum identities ($a_{i_0}(Y) = 1$, $\sum_i a_i(Y) = |Y|$, $(a(Y) Q)_{j_0} = |Y|$), and the spectral positivity identity $(a(Y) Q)_j = |X| / |Y| \cdot \|E_j \mathbf{1}_Y\|_2^2 \in \mathbb{R}_{\ge 0}$.
2. **Delsarte linear programming and clique--coclique bounds**: `delsarte_lp_bound` ($|C| \le \sum_j \alpha_j m_j$) and `clique_coclique_bound` ($|C| \cdot |D| \le |X|$, with exact equality characterization $(a(C) Q)_j (a(D) Q)_j = 0$ for all $j \ne j_0$).
3. **Formally self-dual and additive translation schemes**: `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual` ($P = Q$), real reciprocity $k_j P_{j, i} = k_i P_{i, j}$ and $P_{j, i} / k_i = P_{i, j} / k_j$, and `AssociationScheme.translationSchemeAdj` on finite additive abelian groups with symmetric nondegenerate bicharacter self-duality.
4. **One-relation and two-relation Delsarte bounds**: unconditional (no `Y.Nonempty` hypothesis) constant-relation bound $|Y| \le 1 - m_j / \mathrm{Re}(Q_{k, j})$ (and self-dual forms $|Y| \le 1 - k_i / P_{k, i} = 1 - k_k / P_{i, k}$), and two-relation bound with quantitative slack in $a_{k_1}(Y)$ and equality forcing $a_{k_1}(Y) = 0$ and constant relation $k_2$.
5. **Concrete witnesses**: positive and negative `IsSchemeCode` witnesses, self-duality of `completeSchemeAdj` and `cycleFourSchemeAdj`, and tight one- and two-relation bound evaluations on `cycleFourSchemeAdj`.

**Main declarations**

- `AssociationScheme.innerDist`, `AssociationScheme.macWilliamsTransform`, `AssociationScheme.IsSchemeCode`: inner distribution, MacWilliams transform, and $M$-codes.
- `IsAssociationScheme.innerDist_i₀`, `IsAssociationScheme.sum_innerDist`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.macWilliamsTransform_j₀`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.macWilliamsTransform_eq_norm_sq`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.re_macWilliamsTransform_nonneg`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.im_macWilliamsTransform_eq_zero`: inner distribution identities and MacWilliams positivity.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.delsarte_lp_bound`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.clique_coclique_bound`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.clique_coclique_eq_iff`: Delsarte LP and clique--coclique bounds.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual.reciprocity_real`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual.div_valency_symm`, `AssociationScheme.translationSchemeAdj`, `AssociationScheme.translationSchemeIdempotent`, `AssociationScheme.isPrimitiveIdempotentBasis_translationScheme`: self-dual and translation schemes.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.ncard_le_one_sub_div_of_constant_rel`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual.ncard_le_one_sub_div`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual.ncard_le_one_sub_div_swap`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.ncard_le_two_rel_sub`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.ncard_le_two_rel`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.innerDist_eq_zero_of_two_rel_eq`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.rel_second_of_two_rel_eq`: one-relation and two-relation Delsarte bounds without `Y.Nonempty` extra hypotheses.

**Literature-linked results**

- *theorem, exact match* — Formally self-dual association schemes and character-group duality for finite abelian translation schemes (13 declarations; Delsarte 1975; Delsarte & Goethals 1975)
- *theorem, exact match* — Inner distributions, MacWilliams-Delsarte linear programming positivity inequalities, and code bounds in association schemes (30 declarations; Delsarte 1975; Delsarte, Goethals & Seidel 1977)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*


### Distance-Regular Graphs and P- and Q-Polynomial Association Schemes

`PaperLib.Combinatorics.AssociationScheme.DistanceRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/DistanceRegular.lean) · 14 public theorems · 2 definitions · 551 lines

Establishes the bidirectional correspondence between distance-regular simple graphs and $P$-polynomial symmetric association schemes on top of `PaperLib.Combinatorics.AssociationScheme.PQPolynomial` and `PaperLib.Combinatorics.SimpleGraph.DistanceRegular`:

1. `SimpleGraph.distSchemeAdj` and forward $P$-polynomial realization from `SimpleGraph.IsDistanceRegular`.
2. Metric correspondence (`edist_toSimpleGraph_eq_iff`, `distMatrix_toSimpleGraph`), connectedness, diameter, and backward distance-regular realization from `IsPPolynomial`.
3. Exact equivalence between `SimpleGraph.IsQPolynomial d` and `IsQPolynomialOrder (Equiv.refl)` across the bridge.

**Public declarations** (extracted from source; the module docstring lists none)

`distSchemeAdj`, `IsDistanceRegular.isSymmAssociationScheme_distSchemeAdj`, `IsDistanceRegular.isPPolynomial_distSchemeAdj`, `edist_toSimpleGraph_eq_iff`, `distMatrix_toSimpleGraph`, `connected_toSimpleGraph`, `diam_toSimpleGraph`, `isDistanceRegular_toSimpleGraph`, `isQPolynomial_toSimpleGraph_iff`

**Literature-linked results**

- *theorem, exact match* — Equivalence between distance-regular graphs and metric P-polynomial symmetric association schemes (14 declarations; Delsarte 1975; Bose & Mesner 1959)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Bose & Mesner 1959](https://doi.org/10.1214/aoms/1177706356), *On Linear Associative Algebras Corresponding to Association Schemes of Partially Balanced Designs*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*


### Eigenvalue Matrices, Intersection Spectra, and Graph Eigenvalues

`PaperLib.Combinatorics.AssociationScheme.Eigenmatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Eigenmatrix.lean) · 44 public theorems · 3 definitions · 1,121 lines

Flags: 2 formalization caveats

This module develops the first and second eigenmatrices $P$ and $Q$ of a commutative association scheme $(A_i)_{i \in I}$ with primitive idempotent basis $(E_j)_{j \in J}$, their orthogonality, reciprocity, and Biggs multiplicity formula, simultaneous diagonalization and certification of the intersection matrices $L_i$, and characteristic polynomials and sorted eigenvalue bounds for graphs in the Bose--Mesner algebra.

**Main declarations**

- `AssociationScheme.multiplicity`, `AssociationScheme.firstEigenmatrix`, `AssociationScheme.secondEigenmatrix`: multiplicities $m_j$ and eigenmatrices $P, Q$.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.trace_eq_multiplicity`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.multiplicity_pos`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.sum_multiplicity`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.multiplicity_j₀`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.adj_mul_idempotent`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.adj_eq_sum_firstEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.idempotent_eq_sum_secondEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.firstEigenmatrix_mul_secondEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.secondEigenmatrix_mul_firstEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.reciprocity`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.row_orthogonality`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.col_orthogonality`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.biggs_multiplicity`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.norm_firstEigenmatrix_le_valency`: eigenmatrix expansions, inversion, reciprocity, orthogonality, and Biggs's multiplicity formula.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.intersectionMatrix_mul_secondEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.firstEigenmatrix_mul_intersectionMatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.charpoly_intersectionMatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.existsUnique_eq_firstEigenmatrix_row`, `IsCommAssociationScheme.exists_primitiveIdempotentBasis_of_mul_intersectionMatrix`: intersection matrix diagonalization and eigenmatrix certification.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.charpoly_sum_smul`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.charpoly_real_symm_eq`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.root_count_charpoly_real_symm`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.eigenvalues₀_second_le`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.le_eigenvalues₀_last`, `AssociationScheme.multiplicity_completeScheme`, `AssociationScheme.firstEigenmatrix_completeScheme`, `AssociationScheme.secondEigenmatrix_completeScheme`: characteristic polynomials, sorted eigenvalue bounds, and complete-scheme evaluation.

**Literature-linked results**

- *theorem, exact match* — Multiplicities, first and second eigenmatrices P and Q, orthogonality relations, and valency-bounded eigenvalues (44 declarations; Delsarte 1975; Bose & Mesner 1959)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Bose & Mesner 1959](https://doi.org/10.1214/aoms/1177706356), *On Linear Associative Algebras Corresponding to Association Schemes of Partially Balanced Designs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Parameters and Eigenvalues of the Hermitian Matrix Association Scheme

`PaperLib.Combinatorics.AssociationScheme.HermitianEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/HermitianEigenvalue.lean) · 47 public theorems · 6 definitions · 851 lines

Flags: 3 formalization caveats

This module develops the pure algebraic intersection parameters $(a_i, b_i, c_i)$, valencies $P_k(0)$, first-relation eigenvalues $P_1(j)$, and higher eigenvalues $P_k(j)$ of the Hermitian matrix association scheme $H_n(\mathbb{F}_{q^2})$ over $\mathbb{Q}$, built on the Gaussian $q$-binomial coefficients `qBinom` from `PaperLib.LinearAlgebra.FiniteDimensional.GaussianBinomial`.

**Main declarations**

- `AssociationScheme.hermitianB`, `AssociationScheme.hermitianC`, `AssociationScheme.hermitianA`, `AssociationScheme.hermitianValency`, `AssociationScheme.hermitianP1`: algebraic intersection parameters, valencies, and first-relation eigenvalues of $H_n(\mathbb{F}_{q^2})$.
- `AssociationScheme.hermitianC_zero`, `AssociationScheme.hermitianC_one`, `AssociationScheme.hermitianC_eq_pow_mul`, `AssociationScheme.hermitianC_pos`, `AssociationScheme.hermitianValency_zero`, `AssociationScheme.hermitianValency_one`, `AssociationScheme.hermitianValency_eq_zero_of_lt`, `AssociationScheme.hermitianValency_pos`, `AssociationScheme.hermitianValency_eq_prod`, `AssociationScheme.hermitianValency_succ_mul_hermitianC`: base cases, positivity, product formula, and valency step relation.
- `AssociationScheme.hermitianP`, `AssociationScheme.hermitianP1_mul_hermitianP`, `AssociationScheme.hermitianP_zero_right`: three-term recurrence definition of $P_k(q, n, j)$, three-term recurrence theorem, and agreement with `hermitianValency` at $j = 0$.
- `AssociationScheme.hermitianP_self`, `AssociationScheme.hermitianP_self_ne_zero`, `AssociationScheme.hermitianP_self_factored`, `AssociationScheme.hermitianValency_div_hermitianP_self`: closed-form formula, nonvanishing, factored form, and valency ratio for $P_k(q, n, n)$.
- `AssociationScheme.hermitianP1_neg_of_odd`, `AssociationScheme.one_sub_hermitianP1_div_eq_of_odd`, `AssociationScheme.one_sub_hermitianP1_div_lt_of_odd`, `AssociationScheme.hermitianP_self_neg_of_mod_four_eq_two`, `AssociationScheme.one_sub_hermitianValency_div_hermitianP_self_of_mod_four_eq_two`, `AssociationScheme.one_add_prod_two_eq`, `AssociationScheme.one_sub_hermitianValency_div_hermitianP_self_two`, `AssociationScheme.hermitianP_self_one_div_valency`, `AssociationScheme.hermitianP_self_two_div_valency`, `AssociationScheme.hermitianP_self_one_div_lt_two_div`, `AssociationScheme.hermitianP_self_two_div_neg`, `AssociationScheme.one_sub_inv_hermitianP_self_two_div`, `AssociationScheme.hermitianP_self_two_sub_one_div_neg_two`: sign and ratio identities and inequalities for odd $k$, $k \equiv 2 \pmod 4$, $k = 2$, and odd $n \ge 3$.
- `AssociationScheme.hermitianValency_two_two_one`, `AssociationScheme.hermitianValency_two_two_two`, `AssociationScheme.hermitianP_two_two_two_two`, `AssociationScheme.hermitianP_two_three_two_three`: concrete evaluation witnesses.

**Literature-linked results**

- *theorem, close match* — Gaussian (-q)-binomial recurrence coefficients, valency formulas, and eigenvalue polynomials for Hermitian forms schemes (47 declarations; Ivanov & Shpectorov 1991; Delsarte & Goethals 1975)

**Sources**: [Ivanov & Shpectorov 1991](https://doi.org/10.2969/jmsj/04310025), *A characterization of the association schemes of Hermitian forms*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### The Hermitian Matrix Association Scheme and Delsarte Bounds

`PaperLib.Combinatorics.AssociationScheme.HermitianMatrixScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/HermitianMatrixScheme.lean) · 17 public theorems · 2 definitions · 733 lines

This module constructs the symmetric, formally self-dual association scheme on the space $H_n(E, \sigma) = \mathrm{hermitianAddSubgroup}\,\sigma\,(\mathrm{Fin}\,n)$ of $n \times n$ $\sigma$-Hermitian matrices over a finite field $E$ with quadratic involution $\sigma$, identifies its eigenmatrices and valencies with `AssociationScheme.hermitianP` and `AssociationScheme.hermitianValency` via `PaperLib.Combinatorics.AssociationScheme.HermitianRankCount`, and establishes Delsarte's one-relation and two-relation upper bounds for constant rank-distance sets and partial spread sets in $H_n(E, \sigma)$:

1. **Adjacency matrices and symmetric association scheme**:
- `AssociationScheme.hermitianMatrixSchemeAdj`: adjacency matrices `translationSchemeAdj (hermitianRankClass σ n)`.
- `AssociationScheme.isSymmAssociationScheme_hermitianMatrixScheme`: proves that `hermitianMatrixSchemeAdj` is a symmetric association scheme via unit $\sigma$-congruence diagonalization (`Matrix.exists_sigmaCongruence_eq_canonicalHermitianProj`).
2. **Primitive idempotents, formal self-duality, eigenmatrices, and valencies**:
- `AssociationScheme.hermitianMatrixSchemeIdempotent`, `AssociationScheme.isPrimitiveIdempotentBasis_hermitianMatrixScheme`, `AssociationScheme.isFormallySelfDual_hermitianMatrixScheme`, `AssociationScheme.firstEigenmatrix_hermitianMatrixScheme`, `AssociationScheme.secondEigenmatrix_hermitianMatrixScheme`, `AssociationScheme.valency_hermitianMatrixScheme_eq_hermitianValency`.
3. **Unconditional Hermitian Delsarte bounds** (without `U.Nonempty` or `U.Finite` hypotheses):
- Constant rank-distance ratio bounds (direct and reciprocity-swapped).
- Odd constant rank-distance bound $|U| \le q^k$.
- Even constant rank-distance bound for $k \equiv 2 \pmod 4$: $|U| \le 1 + \prod_{i=1}^k (q^{n - i + 1} + (-1)^{n - i + 1})$.
- Specialized $k = 2$ and partial spread set ($k = n$) bounds $|U| \le q^{2n - 1} + (-1)^{n - 1}(q^n - q^{n - 1})$.
- Two-distance bound for odd $n \ge 3$ and pairwise rank distance $\le 2$: $|U| \le q^{2n - 1} + q^n - q^{n - 1}$, with equality forcing every translate $\{A - B \mid B \in U\}$ to be a constant rank-distance $2$ set.
4. **Concrete non-vacuity witness**: on `GaloisField 2 2` ($q = 2, n = 2$), witnessing `IsSymmAssociationScheme`, `IsFormallySelfDual`, valencies $k_1 = 5$ and $k_2 = 10$, and eigenvalue $P_{2, 2} = -2$.

**Main declarations**

- `AssociationScheme.hermitianMatrixSchemeAdj`, `AssociationScheme.isSymmAssociationScheme_hermitianMatrixScheme`: adjacency matrices and symmetric association scheme structure on $H_n(E, \sigma)$.
- `AssociationScheme.hermitianMatrixSchemeIdempotent`, `AssociationScheme.isPrimitiveIdempotentBasis_hermitianMatrixScheme`, `AssociationScheme.isFormallySelfDual_hermitianMatrixScheme`, `AssociationScheme.firstEigenmatrix_hermitianMatrixScheme`, `AssociationScheme.secondEigenmatrix_hermitianMatrixScheme`, `AssociationScheme.valency_hermitianMatrixScheme_eq_hermitianValency`: primitive idempotent basis, formal self-duality, eigenmatrices, and valencies.
- `AssociationScheme.ncard_le_one_sub_div_of_constantRankDistDiffSet`, `AssociationScheme.ncard_le_one_sub_div_swap_of_constantRankDistDiffSet`, `AssociationScheme.ncard_le_pow_of_constantRankDistDiffSet_odd`, `AssociationScheme.ncard_le_one_add_prod_of_constantRankDistDiffSet_mod_four_eq_two`, `AssociationScheme.ncard_le_of_constantRankDistDiffSet_two`, `AssociationScheme.ncard_le_of_partialSpreadSet_two`, `AssociationScheme.ncard_le_and_eq_implies_rank_two_of_rank_le_two_odd`: unconditional Delsarte upper bounds for constant rank-distance sets, partial spread sets, and rank-$\le 2$ sets in $H_n(E, \sigma)$.
- `AssociationScheme.hermitianMatrixScheme_galoisField_two_two_witness`: concrete non-vacuity witness at $q = 2, n = 2$.

**Literature-linked results**

- *theorem, exact match* — Symmetric association scheme of Hermitian matrices over GF(q^2), formal self-duality, and Delsarte rank-distance bounds (17 declarations; Ivanov & Shpectorov 1991; Delsarte & Goethals 1975)

**Sources**: [Ivanov & Shpectorov 1991](https://doi.org/10.2969/jmsj/04310025), *A characterization of the association schemes of Hermitian forms*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*


### Hermitian Rank-One Perturbations, Trace Bicharacter, and Eigenvalue Recurrence

`PaperLib.Combinatorics.AssociationScheme.HermitianRankCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/HermitianRankCount.lean) · 27 public theorems · 4 definitions · 1,307 lines

This module establishes the trace bicharacter, rank-one vector parameterization, exact rank-one perturbation counts, three-term recurrence, and exact rank-class character sum evaluations on the space $H_n(E, \sigma) = \mathrm{hermitianAddSubgroup}\,\sigma\,(\mathrm{Fin}\,n)$ of $n \times n$ $\sigma$-Hermitian matrices over a finite field $E$ with quadratic involution $\sigma$:

1. **Rank class map and unit $\sigma$-congruence**:
- `AssociationScheme.hermitianRankClass`: maps $X \in H_n(E, \sigma)$ to its rank in $\mathrm{Fin}(n + 1)$, with surjectivity and zero/negation laws.
- `AssociationScheme.sigmaCongruenceAddEquiv`: additive automorphism of $H_n(E, \sigma)$ induced by unit $\sigma$-congruence, preserving `hermitianRankClass`.
2. **Trace bicharacter $P_X(Y) = \psi(\mathrm{Tr}(X^* Y))$ and rank-class character sums**:
- `AssociationScheme.hermitianTraceBichar`: nondegenerate symmetric unitary bicharacter on $H_n(E, \sigma)$ built from `AddChar.FiniteField.stdAddChar` on $\mathrm{Fix}(\sigma)$.
- `AssociationScheme.hermitianRankCharSum`: rank-class character sums $P_i(Y) = \sum_{\mathrm{rank}(X) = i} P_X(Y)$, congruence invariance, rank-one vector parameterization ($q + 1$ vectors per rank-one Hermitian matrix), the relation $\chi(A) = (q + 1) P_1(A) + P_0(A)$, and evaluation $P_1(Y) = P_1(q, n, \mathrm{rank}(Y))$.
3. **Rank-one perturbation counting, three-term recurrence, and valency evaluation**:
- Exact rank-one perturbation counts for a rank-$k$ Hermitian matrix $Z$: $b_k$ perturbations of rank $k + 1$, $c_k$ of rank $k - 1$, and $a_k$ of rank $k$.
- Three-term recurrence $P_1(Y) P_k(Y) = c_{k+1} P_{k+1}(Y) + a_k P_k(Y) + b_{k-1} P_{k-1}(Y)$, exact identification $P_k(Y) = \mathrm{hermitianP}(q, n, k, \mathrm{rank}(Y))$, and exact rank-class cardinalities $\#\{X \in H_n(E, \sigma) \mid \mathrm{rank}(X) = k\} = \mathrm{hermitianValency}(q, n, k)$.

**Main declarations**

- `AssociationScheme.hermitianRankClass`, `AssociationScheme.sigmaCongruenceAddEquiv`: rank class map and unit $\sigma$-congruence automorphism of $H_n(E, \sigma)$.
- `AssociationScheme.trace_mul_mem_eqLocusField`, `AssociationScheme.hermitianTraceBichar`, `AssociationScheme.hermitianTraceBichar_nondeg`, `AssociationScheme.hermitianRankCharSum`: nondegenerate symmetric Hermitian trace bicharacter and rank-class character sums.
- `AssociationScheme.exists_rankOneHermitian_of_rank_eq_one`, `AssociationScheme.hermitianTotalChar_eq_mul_hermitianRankCharSum_one_add`, `AssociationScheme.hermitianRankCharSum_one_eq_hermitianP1`: rank-one parameterization, total character identity, and first-relation eigenvalue evaluation.
- `AssociationScheme.hermitianRankCharSum_three_term_recurrence`, `AssociationScheme.hermitianRankCharSum_eq_hermitianP`, `AssociationScheme.card_hermitianRankClass_eq_hermitianValency`: three-term recurrence, exact eigenvalue evaluation, and rank-class cardinality formula.

**Literature-linked results**

- *theorem, close match* — Involutive congruence classes, trace bicharacters, and character-sum three-term recurrences for Hermitian matrices (27 declarations; Ivanov & Shpectorov 1991; Egawa 1985)

**Sources**: [Ivanov & Shpectorov 1991](https://doi.org/10.2969/jmsj/04310025), *A characterization of the association schemes of Hermitian forms*; [Egawa 1985](https://doi.org/10.1016/0097-3165(85)90016-0), *Association schemes of quadratic forms*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Cameron & van Lint 1991](https://doi.org/10.1017/cbo9780511623714), *Designs, Graphs, Codes and their Links*


### The Johnson Association Scheme, Eberlein Eigenvalues, and Middle-Slice Kneser State Transfer

`PaperLib.Combinatorics.AssociationScheme.JohnsonScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/JohnsonScheme.lean) · 49 public theorems · 9 definitions · 1,397 lines

Reusable theory of union symmetries, regularity, and connectedness for generalized Johnson graphs $J(V, k, i)$, middle-slice Kneser perfect state transfer on $K(V, k)$ when $|V| = 2k$, and the $k$-class symmetric Johnson association scheme $J(V, k)$ ($2k \le |V|$) with its Delsarte--Wilson harmonic idempotent basis and closed-form Eberlein first eigenmatrix $E_m(n, k; j) \in \mathbb{Z}$.

**Main declarations**

- `SimpleGraph.iSupGeneralizedJohnsonGraphIso`, `SimpleGraph.supGeneralizedJohnsonGraphIso`, `SimpleGraph.isVertexTransitive_generalizedJohnsonGraph`, `SimpleGraph.isVertexTransitive_iSup_generalizedJohnsonGraph`, `SimpleGraph.isVertexTransitive_sup_generalizedJohnsonGraph`, `SimpleGraph.isRegularOfDegree_generalizedJohnsonGraph`, `SimpleGraph.connected_generalizedJohnsonGraph`.
- `SimpleGraph.johnsonComplementVertex`, `SimpleGraph.quantumWalk_kneserGraph_pi_div_two`, `SimpleGraph.hasPerfectStateTransferAt_kneserGraph_of_card_eq_two_mul`, `SimpleGraph.hasPerfectStateTransfer_kneserGraph_of_card_eq_two_mul`.
- `AssociationScheme.eberleinEigenvalue`, `AssociationScheme.generalizedJohnsonEigenvalue`, `AssociationScheme.johnsonSchemeAdj`, `AssociationScheme.johnsonSchemeIdempotent`, `AssociationScheme.isSymmAssociationScheme_johnsonSchemeAdj`, `AssociationScheme.isPrimitiveIdempotentBasis_johnsonSchemeIdempotent`, `AssociationScheme.firstEigenmatrix_johnsonScheme`, `AssociationScheme.valency_johnsonSchemeAdj`, `SimpleGraph.charpoly_adjMatrix_generalizedJohnsonGraph`, `SimpleGraph.mem_spectrumMultiset_generalizedJohnsonGraph_iff`, `SimpleGraph.exists_int_eq_of_mem_spectrumMultiset_iSup_generalizedJohnsonGraph`.

**Literature-linked results**

- *theorem, exact match* — Eberlein polynomials, eigenvalues of generalized Johnson graphs, and primitive idempotents of the Johnson scheme (19 declarations; Delsarte 1975; Delsarte, Goethals & Seidel 1977)
- *theorem, close match* — Generalized Johnson and Kneser graph decompositions, vertex transitivity, and small-parameter connectivity and spectral witnesses (30 declarations; Delsarte 1975; Haemers 1979)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Haemers 1979](https://doi.org/10.1109/tit.1979.1056027), *On Some Problems of Lovász Concerning the Shannon Capacity of a Graph*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Algebraic J-Automorphisms, Algebraic Fusions, and Autonomy

`PaperLib.Combinatorics.AssociationScheme.JordanAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/JordanAut.lean) · 41 public theorems · 12 definitions · 1,421 lines

Theory of algebraic Jordan automorphisms, algebraic fusions, total coherent automorphisms, Scott's theorem for thin association schemes, and autonomy of relational Jordan configurations:

1. Transposition involution `relTransposePerm`, linear extension `relLinearExt`, algebraic Jordan automorphism group `algJAutGroup`, centrality of transposition (`relTransposePerm_mem_center_algJAutGroup`), orbit-union fusions (`algFusionRel`, `algFusion`), and closure of relational Jordan configurations and schemes under algebraic fusions (`isRelJordanConfig_algFusion`, `isRelJordanScheme_algFusion`).
2. Algebraic coherent automorphisms (`algAutGroup`), total automorphisms (`algTotalAutGroup`), equality on commutative coherent configurations (`algAutGroup_eq_algTotalAutGroup_of_isCommutative`), index-`2` law on noncommutative configurations (`algAutGroup_index_eq_two_of_not_isCommutative`, `subgroup_inter_algAutGroup_index_eq_two`), coherent closure under $\mathsf{AAut}$-fusions (`algFusion_isRelCoherentConfig_of_le_algAutGroup`), Scott's theorem for thin association schemes (`algJAutGroup_eq_algTotalAutGroup_of_isThin`), and autonomy vs. non-autonomy (`IsNonAutonomous`, `IsAutonomous`, isomorphism invariance).
3. Concrete non-degenerate witnesses (`trivialRelRainbow`, `directedThreeCycleRainbow`, and `Equiv.Perm (Fin 3)` regular scheme).

**Main declarations**

- `AssociationScheme.relTransposePerm`, `AssociationScheme.relLinearExt`, `AssociationScheme.algJAutGroup`, `AssociationScheme.relTransposePerm_mem_algJAutGroup`, `AssociationScheme.relLinearExt_jordanMul_iff`, `AssociationScheme.relTransposePerm_mem_center_algJAutGroup`, `AssociationScheme.algFusionRel`, `AssociationScheme.algFusion`, `AssociationScheme.algFusionRel_symm_or_disjoint`, `AssociationScheme.isRelRainbow_algFusion`, `AssociationScheme.isFusion_algFusion`, `AssociationScheme.mem_rainbowAlgebra_algFusion_iff`, `AssociationScheme.isRelJordanConfig_algFusion`, `AssociationScheme.isRelJordanScheme_algFusion`.
- `AssociationScheme.algAutGroup`, `AssociationScheme.algAutGroup_le_algJAutGroup`, `AssociationScheme.algTotalAutGroup`, `AssociationScheme.algTotalAutGroup_le_algJAutGroup`, `AssociationScheme.IsRelCoherentConfig.IsCommutative`, `AssociationScheme.algAutGroup_eq_algTotalAutGroup_of_isCommutative`, `AssociationScheme.algAutGroup_index_eq_two_of_not_isCommutative`, `AssociationScheme.subgroup_inter_algAutGroup_index_eq_two`, `AssociationScheme.algFusion_isRelCoherentConfig_of_le_algAutGroup`, `AssociationScheme.algJAutGroup_eq_algTotalAutGroup_of_isThin`, `AssociationScheme.IsNonAutonomous`, `AssociationScheme.IsAutonomous`, `AssociationScheme.IsRelCoherentConfig.isNonAutonomous`, `AssociationScheme.RelRainbowIso.isNonAutonomous_iff`, `AssociationScheme.RelRainbowIso.isAutonomous_iff`.
- `AssociationScheme.isNonAutonomous_trivialRelRainbow`, `AssociationScheme.isNonAutonomous_directedThreeCycleRainbow`, `AssociationScheme.scott_thin_directedThreeCycleRainbow`, `AssociationScheme.exists_nonCommutative_algAutGroup_index_two`.

**Literature-linked results**

- *theorem, close match* — Algebraic and Jordan automorphism groups of relational coherent configurations, symmetrized fusions, and autonomy dichotomy (40 declarations; Muzychuk, Reichard & Klin 2022; Klin, Munemasa, Muzychuk & Zieschang 2003)

**Sources**: [Muzychuk, Reichard & Klin 2022](https://doi.org/10.1007/s11856-022-2314-6), *Jordan schemes*; [Klin, Munemasa, Muzychuk & Zieschang 2003](https://doi.org/10.1016/j.laa.2003.06.020), *Directed strongly regular graphs obtained from coherent algebras*; [Zieschang 2005](https://doi.org/10.1007/3-540-30593-9), *Theory of Association Schemes*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### Symmetric Regularity and Nonregular Bipartition of Jordan Schemes

`PaperLib.Combinatorics.AssociationScheme.JordanBipartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/JordanBipartition.lean) · 10 public theorems · 3 definitions · 707 lines

Foundational structural theorems of Muzychuk, Reichard, and Klin (`[MuzReiKli22]`) for finite relational and matrix Jordan schemes:

1. Out-degree plus in-degree constancy $d_s(x) + d_{s^{\mathsf{T}}}(x) = p_{\{s, s^{\mathsf{T}}\}}^{1_X}$ for every basic relation $s$ of a relational Jordan scheme, and immediate regularity of every symmetric relational and matrix Jordan scheme (`IsRelJordanScheme.isRegular_of_isSymmetric`).
2. Canonical balanced bipartition theorem (`IsRelJordanScheme.exists_bipartition_of_not_isRegular`, `[MuzReiKli22, Prop. 2.2]`): every nonregular relational Jordan scheme $(X, S)$ admits a partition $X = X_0 \sqcup X_1$ with $|X_0| = |X_1|$ such that every regular basis relation lies in $(X_0 \times X_0) \cup (X_1 \times X_1)$ while every nonregular basis relation lies in either $X_0 \times X_1$ or $X_1 \times X_0$, together with bipartite degree and cardinality laws.
3. Non-degenerate finite witnesses on `trivialRelRainbow` and `finTwoNonregularRainbow`.

**Main declarations**

- `AssociationScheme.IsRelJordanScheme.ncard_relNbhd_add_relTranspose`, `AssociationScheme.IsRelJordanScheme.two_mul_ncard_relNbhd_of_isSymmetric`, `AssociationScheme.IsRelJordanScheme.isRegular_of_isSymmetric`, `AssociationScheme.IsJordanScheme.isRegular_of_isSymmetric`, `AssociationScheme.IsJordanScheme.isColRegular_of_isSymmetric`: out/in-degree sum constancy and regularity of symmetric Jordan schemes.
- `AssociationScheme.IsRelJordanScheme.exists_bipartition_of_not_isRegular`, `AssociationScheme.IsRelJordanScheme.ncard_relNbhd_of_subset_bipartite`, `AssociationScheme.IsRelJordanScheme.ncard_of_subset_bipartite`: balanced bipartition of nonregular Jordan schemes and bipartite valency/cardinality identities.
- `AssociationScheme.isRegularRelRainbow_of_trivialRelRainbow`, `AssociationScheme.bipartition_finTwoNonregularRainbow`: concrete symmetric and nonregular witnesses.

**Literature-linked results**

- *theorem, exact match* — Regularity of symmetric Jordan schemes and canonical two-fiber bipartition of non-regular relational Jordan schemes (8 declarations; Muzychuk, Reichard & Klin 2022)

**Sources**: [Muzychuk, Reichard & Klin 2022](https://doi.org/10.1007/s11856-022-2314-6), *Jordan schemes*; [Zieschang 1996](https://doi.org/10.1007/bfb0097032), *An Algebraic Approach to Association Schemes*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### Coherent Jordan Algebras, Jordan Configurations, and Jordan Schemes

`PaperLib.Combinatorics.AssociationScheme.JordanConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/JordanConfig.lean) · 89 public theorems · 21 definitions · 1,037 lines

Flags: 2 formalization caveats

Foundational theory of coherent Jordan algebras (`CoherentJordanAlgebra X F`), relational Jordan configurations and Jordan schemes (`IsRelJordanConfig`, `IsRelJordanScheme`, `IsThinRelJordanScheme`), Jordan intersection numbers $p_{\{s, r\}}^t$, coherent J-closure (`jordanClosure`, `relJordanClosure`), comparison $J(\mathcal{S}) \le \mathrm{WL}(\mathcal{S})$ with coherent closure over $\mathbb{C}$, indexed matrix Jordan configurations/schemes (`IsJordanConfig`, `IsJordanScheme`), and concrete non-degenerate symmetric, non-regular thin, and non-Jordan separating witnesses.

**Main declarations**

- `AssociationScheme.jordanMul`, `AssociationScheme.two_smul_jordanMul`, `AssociationScheme.mul_mul_self_eq_jordanMul`, `AssociationScheme.symAlg_mul_eq_sym_jordanMul`: matrix Jordan product $A \star B = \frac{1}{2}(AB + BA)$ over any field with $2 \ne 0$, and correspondence with Mathlib's `SymAlg`.
- `AssociationScheme.CoherentJordanAlgebra`, `AssociationScheme.jordanClosure`, `AssociationScheme.CoherentAlgebra.toCoherentJordanAlgebra`, `AssociationScheme.jordanClosure_le_coherentClosure`, `AssociationScheme.CoherentJordanAlgebra.map`, `AssociationScheme.CoherentJordanAlgebra.conjPerm`: coherent Jordan algebras, bounded order and complete meet structure, J-closure, containment in the Weisfeiler--Leman coherent closure, and bijection/permutation transport.
- `AssociationScheme.jordanInterCount`, `AssociationScheme.jordanIntersectionNumber`, `AssociationScheme.IsRelJordanConfig`, `AssociationScheme.IsRelJordanScheme`, `AssociationScheme.IsThinRelJordanScheme`, `AssociationScheme.coherentJordanAlgebra`, `AssociationScheme.isRelJordanConfig_iff_jordanMul_mem_of_charZero`, `AssociationScheme.isRelJordanConfig_iff_jordanMul_mem_of_isThin`, `AssociationScheme.coherentJordanEquiv`, `AssociationScheme.relJordanClosure`, `AssociationScheme.RelRainbowIso.isRelJordanConfig_iff`, `AssociationScheme.RelRainbowIso.isRelJordanScheme_iff`, `AssociationScheme.IsJordanConfig`, `AssociationScheme.IsJordanScheme`, `AssociationScheme.IsThinJordanScheme`: relational and matrix Jordan configurations/schemes and equivalences across characteristic $0$ and thin characteristic $\ne 2$.
- `AssociationScheme.isRelJordanScheme_trivialRelRainbow`, `AssociationScheme.isRelJordanConfig_discreteRelRainbow`, `AssociationScheme.isThinRelJordanScheme_directedThreeCycleRainbow`, `AssociationScheme.finTwoNonregularRainbow`, `AssociationScheme.isThinRelJordanScheme_finTwoNonregularRainbow`, `AssociationScheme.not_isRegularRelRainbow_finTwoNonregularRainbow`, `AssociationScheme.exists_relRainbow_not_isRelJordanConfig`: concrete finite witnesses.

**Literature-linked results**

- *theorem, exact match* — Symmetrized Jordan product (A*B + B*A)/2, coherent Jordan matrix algebras, and Jordan closures away from characteristic two (54 declarations; Muzychuk, Reichard & Klin 2022; Higman 1987)
- *theorem, exact match* — Symmetrized Jordan intersection numbers, relational and matrix Jordan configurations, and thin and non-regular Jordan schemes (35 declarations; Muzychuk, Reichard & Klin 2022)

**Sources**: [Muzychuk, Reichard & Klin 2022](https://doi.org/10.1007/s11856-022-2314-6), *Jordan schemes*; [Higman 1987](https://doi.org/10.1016/s0024-3795(87)90326-0), *Coherent algebras*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Krein Parameters, Nonnegativity Conditions, Reindexing, and Numerical Self-Duality

`PaperLib.Combinatorics.AssociationScheme.Krein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Krein.lean) · 35 public theorems · 2 definitions · 786 lines

Flags: 1 formalization caveat

This module develops the Hadamard-dual structure constants (Krein parameters) $q_{ij}^\ell$ of a commutative association scheme $(A_r)_{r \in I}$ with primitive idempotent basis $(E_j)_{j \in J}$ on top of `PaperLib.Combinatorics.AssociationScheme.Delsarte`:

1. **Krein parameters and Hadamard closure**: `AssociationScheme.kreinParam` ($q_{ij}^\ell = |X|\,\mathrm{tr}(E_\ell)^{-1} \mathrm{tr}((E_i \odot E_j) E_\ell)$), the adjoint Hadamard orthogonality $A_r \odot A_s = \delta_{r, s} A_r$, Bose--Mesner closure under `Matrix.hadamard`, the expansion $E_i \odot E_j = |X|^{-1} \sum_\ell q_{ij}^\ell E_\ell$, and uniqueness of coefficients.
2. **Krein nonnegativity**: $q_{ij}^\ell = q_{ji}^\ell \in \mathbb{R}_{\ge 0}$ proved via Schur's product theorem (`Matrix.PosSemidef.hadamard`).
3. **Bannai--Ito formulas and identity laws**: explicit $Q$- and $P$-formulas for $q_{ij}^\ell$, the dual $Q$-formula for intersection numbers $p_{ij}^h$, symmetric reciprocity $m_\ell q_{ij}^\ell = m_j q_{i\ell}^j$, unit laws $q_{j_0, j}^\ell = \delta_{j, \ell}$, trace and total-sum identities $\sum_\ell q_{ij}^\ell m_\ell = m_i m_j$ and $\sum_{i, j} q_{ij}^\ell = |X|$, and symmetric diagonal formula $q_{ij}^{j_0} = \delta_{i, j} m_i$.
4. **Basis reindexing and numerical self-duality**: pointed reindexing invariance of eigenmatrices and Krein parameters (including permutation matrices $P' = T P$, $Q' = Q T^{-1}$), `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsNumericallySelfDual`, and the implication from formal self-duality ($P = Q$) to numerical self-duality ($p_{ij}^h = q_{ij}^h$).
5. **Concrete witnesses**: Krein parameters and numerical self-duality on `completeSchemeAdj` and `cycleFourSchemeAdj`, plus a swapped-ordering counterexample on `cycleFourSchemeAdj`.

**Main declarations**

- `AssociationScheme.kreinParam`: Krein parameter $q_{ij}^\ell \in \mathbb{C}$.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.hadamard_eq_smul_sum_kreinParam`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.eq_kreinParam_of_hadamard_eq`, `AssociationScheme.kreinParam_comm`: Hadamard expansion and index symmetry.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.im_kreinParam_eq_zero`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.re_kreinParam_nonneg`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.kreinParam_eq_ofReal_re`: Krein nonnegativity.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.kreinParam_eq_sum_secondEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.kreinParam_eq_sum_firstEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.intersectionNumber_eq_sum_secondEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.multiplicity_mul_kreinParam_of_isSymm`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.kreinParam_j₀_left`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.kreinParam_j₀_right`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.sum_multiplicity_mul_kreinParam`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.sum_kreinParam`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.kreinParam_j₀_upper_of_isSymm`: explicit formulas, reciprocity, and sum identities.
- `AssociationScheme.firstEigenmatrix_reindex`, `AssociationScheme.secondEigenmatrix_reindex`, `AssociationScheme.kreinParam_reindex`, `AssociationScheme.firstEigenmatrix_reindex_eq_permMatrix_mul`, `AssociationScheme.secondEigenmatrix_reindex_eq_mul_permMatrix_inv`: pointed reindexing laws.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsNumericallySelfDual`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsFormallySelfDual.isNumericallySelfDual`: numerical self-duality and implication from formal self-duality.
- `AssociationScheme.kreinParam_completeScheme`, `AssociationScheme.isNumericallySelfDual_completeScheme`, `AssociationScheme.isNumericallySelfDual_cycleFourScheme`, `AssociationScheme.not_isNumericallySelfDual_cycleFourScheme_swap`: concrete scheme witnesses.

**Literature-linked results**

- *theorem, exact match* — Krein parameters of Hadamard products of primitive idempotents, Krein nonnegativity, and numerical self-duality (35 declarations; Delsarte 1975; Delsarte, Goethals & Seidel 1977)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Spectral Inertia, the Lovász $\vartheta$-Function, and Sandwich Bounds

`PaperLib.Combinatorics.AssociationScheme.LovaszTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/LovaszTheta.lean) · 40 public theorems · 2 definitions · 775 lines

Flags: 1 formalization caveat

This module develops spectral inertia bounds, the Lovász semidefinite $\vartheta$-function, the Lovász Sandwich Theorem, and Lovász's strengthened Hoffman ratio bound for finite simple graphs:

1. **Cvetković's weighted inertia bound**: For any finite simple graph `G` and real symmetric matrix `W` with zero diagonal vanishing on non-edges of `G`, `G.indepNum` is at most `min (n₀(W) + n₊(W)) (n₀(W) + n₋(W))`.
2. **Lovász's semidefinite $\vartheta$-function**: The feasible spectraplex `G.lovaszThetaSet` of positive-semidefinite trace-`1` matrices vanishing on edges of `G`, and `G.lovaszTheta` as the supremum of `∑ u, ∑ v, B u v` (equivalently `(J * B).trace` or `1 ⬝ᵥ B *ᵥ 1`), with compactness, attainment, subgraph antitonicity, and graph-isomorphism invariance.
3. **The Lovász Sandwich Theorem**: `(G.indepNum : ℝ) ≤ G.lovaszTheta ≤ (Gᶜ.chromaticNumber.toNat : ℝ)` and `(G.cliqueNum : ℝ) ≤ Gᶜ.lovaszTheta ≤ (G.chromaticNumber.toNat : ℝ)` on nonempty finite graphs.
4. **Strengthened Hoffman ratio bound**: On any nonempty `k`-regular simple graph (`1 ≤ k`), the least adjacency eigenvalue `μ` satisfies `μ < 0` and `(G.indepNum : ℝ) ≤ G.lovaszTheta ≤ -|V| * μ / (k - μ)`.

**Main declarations**

- `Matrix.IsSymm.isHermitian`: converts `Matrix.IsSymm` to `Matrix.IsHermitian` (`[TrivialStar α]`).
- `SimpleGraph.indepNum_le_card_eigenvalues_nonneg`, `SimpleGraph.indepNum_le_card_eigenvalues_nonpos`, `SimpleGraph.indepNum_le_min_inertia`: Cvetković's weighted inertia bounds and dual clique bounds.
- `SimpleGraph.lovaszThetaSet`, `SimpleGraph.lovaszTheta`, `SimpleGraph.isCompact_lovaszThetaSet`, `SimpleGraph.exists_mem_lovaszThetaSet_eq_lovaszTheta`, `SimpleGraph.lovaszTheta_anti`, `SimpleGraph.lovaszTheta_congr`: Lovász spectraplex, attainment, antitonicity, and invariance.
- `SimpleGraph.indepNum_le_lovaszTheta`, `SimpleGraph.lovaszTheta_le_of_compl_colorable`, `SimpleGraph.lovaszTheta_le_chromaticNumber_compl`, `SimpleGraph.cliqueNum_le_lovaszTheta_compl`, `SimpleGraph.lovaszTheta_compl_le_chromaticNumber`: the Lovász Sandwich Theorem.
- `SimpleGraph.eigenvalues₀_last_adjMatrix_lt_zero`, `SimpleGraph.lovaszTheta_le_hoffman_ratio`, `SimpleGraph.indepNum_le_hoffman_ratio`: Lovász's strengthened Hoffman ratio bound.

**Literature-linked results**

- *theorem, exact match* — Cvetkovic inertia bounds on independence and clique numbers of finite simple graphs (6 declarations; Haemers 1979; Lovász 1979)
- *theorem, exact match* — Lovasz theta function via maximum eigenvalues of unit-diagonal feasible matrices and the Lovasz sandwich theorem (34 declarations; Lovász 1979; Knuth 1994)

**Sources**: [Haemers 1979](https://doi.org/10.1109/tit.1979.1056027), *On Some Problems of Lovász Concerning the Shannon Capacity of a Graph*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Knuth 1994](https://doi.org/10.37236/1193), *The Sandwich Theorem*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Nonbinary Terwilliger Algebra of the Hamming Scheme

`PaperLib.Combinatorics.AssociationScheme.NonbinaryTerwilliger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/NonbinaryTerwilliger.lean) · 55 public theorems · 16 definitions · 992 lines

Foundations of the Terwilliger algebra of the nonbinary Hamming scheme $H(n, q)$ on $\mathrm{Fin}\, n \to \mathrm{Fin}\, q$, following Gijswijt, Schrijver, and Tanaka (2006).

**Main declarations**

- `AssociationScheme.hammingSupport`, `AssociationScheme.commonSupport`, `AssociationScheme.commonNonzero`, `AssociationScheme.terwilligerIndexPred`, `AssociationScheme.terwilligerIndexSet`, `AssociationScheme.hammingDist_eq_support_card`.
- `AssociationScheme.terwilligerBasis`, `AssociationScheme.boseMesnerBasis`, `AssociationScheme.terwilligerBasis_transpose`, `AssociationScheme.terwilligerBasis_orthogonal`, `AssociationScheme.boseMesnerBasis_eq_sum_terwilligerBasis`, `AssociationScheme.sum_terwilligerBasis_eq_allOnes`.
- `AssociationScheme.terwilligerGamma`, `AssociationScheme.terwilligerGamma_pos`, `AssociationScheme.card_terwilligerCell_eq_terwilligerGamma`, `AssociationScheme.sum_terwilligerBasis_eq_terwilligerGamma`, `AssociationScheme.trace_transpose_mul_terwilligerBasis`, `AssociationScheme.terwilligerGamma_perm_triple`.
- `AssociationScheme.HammingAutZero`, `AssociationScheme.hammingAutZeroAct`, `AssociationScheme.hammingAutZeroEquiv`, `AssociationScheme.permuteMatrix`, `AssociationScheme.avgAutZero`, `AssociationScheme.posSemidef_avgAutZero`, `AssociationScheme.avgAutZero_eq_sum_terwilligerBasis`.
- `AssociationScheme.terwilligerGamma_three_two`.

**Literature-linked results**

- *theorem, exact match* — Combinatorial four-parameter Terwilliger basis for the nonbinary Hamming scheme and stabilizer group Reynolds averaging (55 declarations; Gijswijt, Schrijver & Tanaka 2006; Terwilliger 2001)

**Sources**: [Gijswijt, Schrijver & Tanaka 2006](https://doi.org/10.1016/j.jcta.2006.03.010), *New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Block Diagonalization of the Nonbinary Terwilliger Algebra

`PaperLib.Combinatorics.AssociationScheme.NonbinaryTerwilligerBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/NonbinaryTerwilligerBlocks.lean) · 19 public theorems · 13 definitions · 1,311 lines

Flags: 2 formalization caveats

Explicit block-diagonalization coefficients, positive semidefinite block matrices, and duality sum-swap identities for the Terwilliger algebra of the nonbinary Hamming scheme $H(n, q)$, following Gijswijt, Schrijver, and Tanaka (2006).

**Main declarations**

- `AssociationScheme.terwilligerBeta`, `AssociationScheme.terwilligerAlphaInt`, `AssociationScheme.terwilligerAlpha`, `AssociationScheme.terwilligerAlpha_eq_rpow`.
- `AssociationScheme.terwilligerBlock`, `AssociationScheme.terwilligerBlockRat`, `AssociationScheme.terwilligerBlock_eq_diag_mul_rat`, `AssociationScheme.posSemidef_terwilligerBlock_iff_rat`.
- `AssociationScheme.posSemidef_terwilligerBlockRat_of_posSemidef`, `AssociationScheme.posSemidef_terwilligerBlock_of_posSemidef`.
- `AssociationScheme.sum_trace_terwilligerBlock_eq`, `AssociationScheme.sum_trace_terwilligerBlockRat_eq`.
- `AssociationScheme.terwilligerAlphaInt_three_two`, `AssociationScheme.exists_posSemidef_terwilligerBlock_witness`.

**Literature-linked results**

- *theorem, exact match* — Explicit block diagonalization of the nonbinary Hamming Terwilliger algebra and preservation of positive semidefiniteness (19 declarations; Gijswijt, Schrijver & Tanaka 2006)

**Sources**: [Gijswijt, Schrijver & Tanaka 2006](https://doi.org/10.1016/j.jcta.2006.03.010), *New upper bounds for nonbinary codes based on the Terwilliger algebra and semidefinite programming*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### P- and Q-Polynomial Association Schemes

`PaperLib.Combinatorics.AssociationScheme.PQPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/PQPolynomial.lean) · 48 public theorems · 5 definitions · 737 lines

Develops $P$- and $Q$-polynomial association schemes on top of `PaperLib.Combinatorics.AssociationScheme.Terwilliger` and `PaperLib.LinearAlgebra.LeonardPair.Defs`:

1. Hadamard powers/polynomials, `IsSymmAssociationScheme.IsPPolynomial`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsQPolynomialOrder`, and dual-adjacency / Hadamard equivalences.
2. `AssociationScheme.kreinMatrix`, Krein algebra identities, irreducible-tridiagonal characterizations, and distinctness of eigenvalues and dual eigenvalues.
3. Positive and swapped-order negative witnesses on `completeSchemeAdj` and `cycleFourSchemeAdj`.

**Public declarations** (extracted from source; the module docstring lists none)

`hadamardPow`, `hadamardAeval`, `IsPPolynomial`, `IsAssociationScheme.hadamard_sum_adj`, `IsQPolynomialOrder`, `hadamardAeval_smul_idempotent`, `isQPolynomialOrder_iff_exists_hadamardAeval`, `isQPolynomialOrder_iff_exists_dualAdj_aeval`, `IsQPolynomialOrder.dualAdj_eq_aeval`, `kreinMatrix`, `secondEigenmatrix_mul_eq_sum_kreinParam`, `secondEigenmatrix_mul_kreinMatrix`, `kreinMatrix_mul_firstEigenmatrix`, `kreinMatrix_mul`, `isPPolynomial_iff_isIrredTridiagonal_intersectionMatrix`, `IsPPolynomial.isIrredTridiagonal_intersectionMatrix`, `IsPPolynomial.exists_poly_firstEigenmatrix`, `IsPPolynomial.injective_firstEigenmatrix`, `isQPolynomialOrder_iff_isIrredTridiagonal_kreinMatrix`, `IsQPolynomialOrder.isIrredTridiagonal_kreinMatrix`, `IsQPolynomialOrder.injective_secondEigenmatrix`, `isPPolynomial_completeSchemeAdj`, `isQPolynomialOrder_completeSchemeIdempotent`, `isPPolynomial_cycleFourSchemeAdj`, `isQPolynomialOrder_cycleFourSchemeIdempotent`, `not_isPPolynomial_cycleFourSchemeAdj_swap`, `not_isQPolynomialOrder_cycleFourSchemeIdempotent_swap`

**Literature-linked results**

- *theorem, exact match* — Hadamard matrix powers, Krein matrices, and tridiagonal characterizations of Q-polynomial idempotent orderings (25 declarations; Delsarte 1975; Terwilliger 1993)
- *theorem, exact match* — P-polynomial relation orderings and tridiagonal intersection-matrix characterizations for symmetric association schemes (23 declarations; Delsarte 1975; Bose & Mesner 1959)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Terwilliger 1993](https://doi.org/10.1023/a:1022415825656), *The Subconstituent Algebra of an Association Scheme (Part III)*; [Bose & Mesner 1959](https://doi.org/10.1214/aoms/1177706356), *On Linear Associative Algebras Corresponding to Association Schemes of Partially Balanced Designs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Terwilliger Generation and the Primary Leonard Pair

`PaperLib.Combinatorics.AssociationScheme.PrimaryLeonardPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/PrimaryLeonardPair.lean) · 25 public theorems · 3 definitions · 442 lines

Formalizes generation of the Terwilliger subalgebra $T(v_0)$, block-tridiagonality, and the primary Leonard pair on $W_0(v_0)$ for $P$- and $Q$-polynomial symmetric association schemes on top of `PaperLib.Combinatorics.AssociationScheme.PQPolynomial` and `PaperLib.LinearAlgebra.LeonardPair.SpectralIdempotents`:

1. Single-generator pair `terwilligerSubalgebra_eq_adjoin` (for `0 < d`) and collapse at `d = 0`.
2. Primal and dual triple-product vanishings and nonvanishings in the $P$/$Q$ orderings.
3. Primary Terwilliger submodule `AssociationScheme.primarySubmodule`, dual bases `primaryAdjBasis` and `primaryIdempotentBasis`, invariance under $T(v_0)$, and `IsSymmAssociationScheme.formsLeonardPair_primarySubmodule` (plus `d = 0` and concrete $H(2, 2)$ witness).

**Public declarations** (extracted from source; the module docstring lists none)

`primarySubmodule`, `terwilligerSubalgebra_eq_adjoin`, `terwilligerSubalgebra_eq_bot_of_zero`, `terwilligerSubalgebra_eq_adjoin_zero`, `dualIdempotent_mul_adj_mul_dualIdempotent_eq_zero_of_dist_gt_one`, `dualIdempotent_mul_adj_mul_dualIdempotent_ne_zero_of_dist_eq_one`, `idempotent_mul_dualAdj_mul_idempotent_eq_zero_of_dist_gt_one`, `idempotent_mul_dualAdj_mul_idempotent_ne_zero_of_dist_eq_one`, `primaryAdjBasis`, `toMatrix_primaryAdjBasis_adj`, `toMatrix_primaryAdjBasis_dualAdj`, `primaryIdempotentBasis`, `toMatrix_primaryIdempotentBasis_adj`, `toMatrix_primaryIdempotentBasis_dualAdj`, `mulVec_mem_primarySubmodule_of_mem_terwilligerSubalgebra`, `formsLeonardPair_primarySubmodule`, `formsLeonardPair_primarySubmodule_zero`, `formsLeonardPair_primarySubmodule_cycleFourScheme`

**Literature-linked results**

- *theorem, exact match* — Primary module of the Terwilliger subalgebra and construction of Leonard pairs on P- and Q-polynomial schemes (25 declarations; Terwilliger 2001; Terwilliger 1993)

**Sources**: [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 1993](https://doi.org/10.1023/a:1022415825656), *The Subconstituent Algebra of an Association Scheme (Part III)*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Q-Polynomial Association Schemes and Delsarte's Triangle Property

`PaperLib.Combinatorics.AssociationScheme.QPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/QPolynomial.lean) · 15 public theorems · 1 definitions · 555 lines

This module develops $Q$-polynomial (metric dual / cometric) association schemes and Delsarte's triangle property for Krein parameters on top of `PaperLib.Combinatorics.AssociationScheme.Krein`:

1. **Krein associativity**: `sum_kreinParam_mul_kreinParam` and `sum_re_kreinParam_mul_re_kreinParam`, expressing associativity of the Hadamard product $(E_a \odot E_b) \odot E_c = E_a \odot (E_b \odot E_c)$ on any primitive idempotent basis $(E_j)_{j \in J}$.
2. **$Q$-polynomial primitive idempotent bases**: `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsQPolynomial`, its `_def` and `_iff` characterizations, and the tridiagonal vanishing and positivity accessors `kreinParam_one_eq_zero_of_one_lt_dist`, `re_kreinParam_one_succ_pos`, and `re_kreinParam_one_pred_pos`.
3. **Delsarte's triangle property**: upper vanishing `kreinParam_eq_zero_of_add_lt` ($i + j < k \implies q_{ij}^k = 0$) and upper-diagonal positivity `re_kreinParam_add_pos` ($i + j \le d \implies q_{ij}^{i + j} > 0$) for any $Q$-polynomial primitive idempotent basis, together with lower vanishing `kreinParam_eq_zero_of_lt_dist`, full triangle vanishing `kreinParam_eq_zero_of_not_triangle`, and difference-index positivity `re_kreinParam_sub_pos` ($i \le j \implies q_{ij}^{j - i} > 0$) for symmetric schemes.
4. **Concrete witnesses**: $Q$-polynomiality of the $1$-class complete scheme `completeSchemeIdempotent` and the $2$-class Hamming scheme $H(2, 2)$ (`cycleFourSchemeIdempotent`), plus non-$Q$-polynomiality when swapping idempotents `1` and `2` of `cycleFourSchemeIdempotent`.

**Main declarations**

- `IsAssociationScheme.IsPrimitiveIdempotentBasis.sum_kreinParam_mul_kreinParam`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.sum_re_kreinParam_mul_re_kreinParam`: Krein parameter associativity identities.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.IsQPolynomial`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.isQPolynomial_def`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.isQPolynomial_iff`, `IsQPolynomial.kreinParam_one_eq_zero_of_one_lt_dist`, `IsQPolynomial.re_kreinParam_one_succ_pos`, `IsQPolynomial.re_kreinParam_one_pred_pos`: $Q$-polynomial primitive idempotent basis predicate and API.
- `IsQPolynomial.kreinParam_eq_zero_of_add_lt`, `IsQPolynomial.re_kreinParam_add_pos`, `IsQPolynomial.kreinParam_eq_zero_of_lt_dist`, `IsQPolynomial.kreinParam_eq_zero_of_not_triangle`, `IsQPolynomial.re_kreinParam_sub_pos`: Delsarte's triangle property for Krein parameters.
- `AssociationScheme.isQPolynomial_completeSchemeIdempotent`, `AssociationScheme.isQPolynomial_cycleFourSchemeIdempotent`, `AssociationScheme.not_isQPolynomial_cycleFourSchemeIdempotent_swap`: concrete $Q$-polynomial and non-$Q$-polynomial scheme witnesses.

**Literature-linked results**

- *theorem, exact match* — Cometric Q-polynomial association schemes, Krein triangle vanishing conditions, and dual polynomial recurrences (15 declarations; Delsarte 1975; Delsarte, Goethals & Seidel 1977)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Rainbows and Rainbow Algebras

`PaperLib.Combinatorics.AssociationScheme.Rainbow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Rainbow.lean) · 123 public theorems · 25 definitions · 992 lines

Flags: 2 formalization caveats

Relational and linear-algebraic theory of finite rainbows and rainbow algebras over a field:

1. Binary relations (`relNbhd`, `relTranspose`, `relComp`, `diagRel`, `fullDiagRel`), regularity (`IsRegularRel`, `relValency`), thinness (`IsThinRel`), and permutation graphs.
2. Rainbows (`IsRelRainbow`, `relAt`, `rainbowRank`, symmetry/homogeneity/regularity/thinness, discrete and trivial rainbows) and field-general `{0, 1}`-matrix partition lemmas.
3. `RainbowAlgebra` over `[Field F]`, `pairSetoid`, `relSet`, Hadamard interpolation, `rainbowAlgebra`, and the standard-basis bijection `rainbowEquiv`.

**Main declarations**

- `relNbhd`, `relTranspose`, `relComp`, `diagRel`, `fullDiagRel`, `IsRegularRel`, `relValency`, `IsThinRel`, `IsThinRel.existsUnique_perm_of_isRegularRel`.
- `IsRelRainbow`, `relAt`, `rainbowRank`, `IsSymmetricRelRainbow`, `IsHomogeneousRelRainbow`, `IsRegularRelRainbow`, `IsThinRelRainbow`, `discreteRelRainbow`, `IsDiscreteRelRainbow`, `trivialRelRainbow`, `IsTrivialRelRainbow`.
- `RainbowAlgebra`, `RainbowAlgebra.relSet`, `rainbowAlgebra`, `rainbowEquiv`.

**Literature-linked results**

- *theorem, close match* — Cellular rainbow matrix subalgebras closed under Hadamard multiplication and bijection with partitioned binary relations (28 declarations; Higman 1987; Evdokimov & Ponomarenko 2000)
- *theorem, close match* — Relational rainbows partitioning X x X, relation composition and valency, and symmetric, homogeneous, regular, and thin specializations (95 declarations; Higman 1975; Cameron 2003)

**Sources**: [Higman 1987](https://doi.org/10.1016/s0024-3795(87)90326-0), *Coherent algebras*; [Evdokimov & Ponomarenko 2000](https://doi.org/10.37236/1509), *Separability Number and Schurity Number of Coherent Configurations*; [Higman 1975](https://doi.org/10.1007/bf00147398), *Coherent configurations*; [Cameron 2003](https://doi.org/10.1142/9789812564481_0004), *Coherent configurations, association schemes and permutation groups*; [Zieschang 1996](https://doi.org/10.1007/bfb0097032), *An Algebraic Approach to Association Schemes*; [Zieschang 2005](https://doi.org/10.1007/3-540-30593-9), *Theory of Association Schemes*


### Rainbow Algebra Properties, Fusions, Isomorphisms, and Witnesses

`PaperLib.Combinatorics.AssociationScheme.RainbowFusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/RainbowFusion.lean) · 75 public theorems · 16 definitions · 1,035 lines

Continuation of `PaperLib.Combinatorics.AssociationScheme.Rainbow`:

1. Symmetry, homogeneity, and characteristic-dependent regularity of rainbow algebras (`RainbowAlgebra.IsSymmetric`, `RainbowAlgebra.IsHomogeneous`, `RainbowAlgebra.IsRegular`), showing that regularity of a rainbow algebra matches relational regularity whenever `|X| < ringChar F` or `ringChar F = 0`, and that regular rainbow algebras are homogeneous in every characteristic.
2. Relational fusions (`IsFusion`), subalgebra inclusion equivalence, rank monotonicity, bounded order structure (`⊥` and `⊤`) on `RainbowAlgebra X F`, combinatorial rainbow isomorphisms (`RelRainbowIso`), transport along vertex equivalences (`RainbowAlgebra.map`), and permutation conjugation (`RainbowAlgebra.conjPerm`).
3. Concrete non-degenerate finite witnesses (`discreteRelRainbow`, `trivialRelRainbow`, `directedThreeCycleRainbow`, and the modular regularity sharpness witness `finFiveModThreeRainbow` on `Fin 5` over `ZMod 3`).

**Main declarations**

- `RainbowAlgebra.IsSymmetric`, `RainbowAlgebra.IsHomogeneous`, `RainbowAlgebra.IsRegular`, `isSymmetric_rainbowAlgebra_iff`, `isHomogeneous_rainbowAlgebra_iff`, `isRegular_rainbowAlgebra_of_isRegular`, `isRegular_rainbowAlgebra_iff_of_char`, `isRegular_rainbowAlgebra_iff`, `RainbowAlgebra.IsRegular.isHomogeneous`.
- `IsFusion`, `isFusion_iff_forall_subset`, `isFusion_iff_relAt`, `IsFusion.antisymm`, `rainbowAlgebra_le_iff_isFusion`, `RainbowAlgebra.le_iff_isFusion`, `rainbowRank_le_of_isFusion`.
- `RelRainbowIso`, `RelRainbowIso.refl`, `RelRainbowIso.symm`, `RelRainbowIso.trans`, `RainbowAlgebra.map`, `map_rainbowAlgebra`, `permMatrix_conj_eq_reindex`, `RainbowAlgebra.conjPerm`.
- `directedThreeCycleRel`, `directedThreeCycleRainbow`, `finFiveModThreeRainbow`, `exists_isRegular_not_isRegularRelRainbow`.

**Literature-linked results**

- *theorem, close match* — Fusion subalgebras, relational rainbow isomorphisms, conjugation actions, and characteristic-dependent regularity witnesses (75 declarations; Klin, Munemasa, Muzychuk & Zieschang 2003; Evdokimov & Ponomarenko 2000)

**Sources**: [Klin, Munemasa, Muzychuk & Zieschang 2003](https://doi.org/10.1016/j.laa.2003.06.020), *Directed strongly regular graphs obtained from coherent algebras*; [Evdokimov & Ponomarenko 2000](https://doi.org/10.37236/1509), *Separability Number and Schurity Number of Coherent Configurations*; [Zieschang 2005](https://doi.org/10.1007/3-540-30593-9), *Theory of Association Schemes*; [Bailey 2004](https://doi.org/10.1017/cbo9780511610882), *Association Schemes*


### Low-Rank Commutativity and Rank-6 Lower Bound for Directed Strongly Regular Graphs

`PaperLib.Combinatorics.AssociationScheme.RankFiveComm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/RankFiveComm.lean) · 5 public theorems · 3 definitions · 1,354 lines

Elementary proof that every finite association scheme of rank at most $5$ is commutative, together with the real-spectrum characterization of Hermitian matrices among normal matrices and the resulting non-commutativity and rank-$\ge 6$ lower bound for loopless directed strongly regular graphs whose adjacency matrix lies in a Bose--Mesner algebra.

**Main declarations**

- `IsAssociationScheme.isCommAssociationScheme_of_card_le_five`: every finite association scheme of rank at most $5$ is commutative.
- `Matrix.isHermitian_of_isStarNormal_of_eigenvalue_im_eq_zero`: every normal complex matrix with real eigenvalues is Hermitian.
- `IsAssociationScheme.not_isCommAssociationScheme_of_dsrg`: a loopless DSRG with $0 < t < k$ cannot belong to the Bose--Mesner algebra of a commutative association scheme.
- `IsAssociationScheme.six_le_card_of_dsrg`: every association scheme whose Bose--Mesner algebra contains a loopless DSRG with $0 < t < k$ has rank at least $6$.
- `AssociationScheme.exists_looped_dsrg_in_comm_scheme`: sharpness witness for `D.IsLoopless`.

**Literature-linked results**

- *theorem, exact match* — Commutativity of association schemes with at most five classes and minimum-rank obstruction for directed strongly regular graphs (5 declarations; Higman 1975; Jørgensen 2003; Brouwer, Olmez & Song 2012)

**Sources**: [Higman 1975](https://doi.org/10.1007/bf00147398), *Coherent configurations*; [Jørgensen 2003](https://doi.org/10.1016/s0012-365x(02)00555-1), *Non-existence of directed strongly regular graphs*; [Brouwer, Olmez & Song 2012](https://doi.org/10.1016/j.ejc.2012.01.011), *Directed strongly regular graphs from 1 1/2-designs*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*


### Relational Coherent Configurations, WL-Closure, and Orbitals

`PaperLib.Combinatorics.AssociationScheme.RelCoherentConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/RelCoherentConfig.lean) · 28 public theorems · 7 definitions · 568 lines

Flags: 1 formalization caveat

Combinatorial theory of finite relational coherent configurations and their correspondence with complex coherent algebras:

1. Directed intersection counts (`relInterCount`), canonical intersection numbers (`relIntersectionNumber`), and relational coherent configurations (`IsRelCoherentConfig`), showing that every relational coherent configuration is a relational Jordan configuration and relating matrix multiplication to `relInterCount`.
2. Equivalence between `IsRelCoherentConfig` and multiplicative closure of `rainbowAlgebra ℂ hS`, yielding the canonical bijection `coherentEquiv` with `CoherentAlgebra X`, the relational Weisfeiler--Leman closure (`relCoherentClosure`), the fusion inclusion `relJordanClosure S ⊑ relCoherentClosure S`, isomorphism invariance (`RelRainbowIso.isRelCoherentConfig_iff`), and extraction from indexed matrix coherent configurations (`isRelCoherentConfig_range_matrixRel`).
3. $2$-orbit configurations (`orbitalRelSet`), thinness under semiregular group actions, and the relational Schurian theorem (`IsRelCoherentConfig.exists_semiregular_orbitalRelSet`).
4. Concrete witnesses (`trivialRelRainbow`, `discreteRelRainbow`, `directedThreeCycleRainbow`).

**Main declarations**

- `AssociationScheme.relInterCount`, `AssociationScheme.relIntersectionNumber`, `AssociationScheme.IsRelCoherentConfig`, `AssociationScheme.IsRelCoherentConfig.isRelJordanConfig`, `AssociationScheme.IsRelCoherentConfig.coherentAlgebra`.
- `AssociationScheme.isRelCoherentConfig_iff_mul_mem`, `AssociationScheme.CoherentAlgebra.isRelCoherentConfig_relSet`, `AssociationScheme.coherentEquiv`, `AssociationScheme.relCoherentClosure`, `AssociationScheme.isRelCoherentConfig_relCoherentClosure`, `AssociationScheme.isFusion_relJordanClosure_relCoherentClosure`, `AssociationScheme.RelRainbowIso.isRelCoherentConfig_iff`, `AssociationScheme.isRelCoherentConfig_range_matrixRel`.
- `AssociationScheme.orbitalRelSet`, `AssociationScheme.isRelCoherentConfig_orbitalRelSet`, `AssociationScheme.isThinRelRainbow_orbitalRelSet_of_semiregular`, `AssociationScheme.IsRelCoherentConfig.exists_semiregular_orbitalRelSet`.
- `AssociationScheme.isRelCoherentConfig_trivialRelRainbow`, `AssociationScheme.isRelCoherentConfig_discreteRelRainbow`, `AssociationScheme.isRelCoherentConfig_directedThreeCycleRainbow`.

**Literature-linked results**

- *theorem, exact match* — Relational coherent configurations, equivalence with coherent matrix algebras, coherent closures, and group-orbital configurations (28 declarations; Higman 1975; Cameron 2003)

**Sources**: [Higman 1975](https://doi.org/10.1007/bf00147398), *Coherent configurations*; [Cameron 2003](https://doi.org/10.1142/9789812564481_0004), *Coherent configurations, association schemes and permutation groups*; [Zieschang 1996](https://doi.org/10.1007/bfb0097032), *An Algebraic Approach to Association Schemes*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*


### Gram-Matrix Maximum-Eigenvalue Characterization of Schrijver's $\vartheta'(G)$

`PaperLib.Combinatorics.AssociationScheme.SchrijverGram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/SchrijverGram.lean) · 13 public theorems · 1 definitions · 488 lines

This module establishes the entrywise-nonnegative orthonormal-representation Gram-matrix characterization of Schrijver's $\vartheta'(G)$ on finite simple graphs under standard Lean axioms, bridging `SimpleGraph.schrijverTheta`, `SimpleGraph.IsOrthonormalRep`, and `Matrix.IsSymm.maxEigenvalue`:

1. **Representation Gram matrix (`SimpleGraph.repGramMatrix`)**: The real symmetric positive semidefinite matrix `(repGramMatrix u) i j = inner ℝ (u i) (u j)` associated with any map `u : V → EuclideanSpace ℝ (Fin d)`, together with its quadratic-form norm identity.
2. **Upper bound (`SimpleGraph.maxEigenvalue_repGramMatrix_le_schrijverTheta`)**: For every orthonormal representation `u` of `Gᶜ` with `0 ≤ inner ℝ (u i) (u j)` for all `i, j`, `(isSymm_repGramMatrix u).maxEigenvalue ≤ G.schrijverTheta`, proved by replacing a unit principal eigenvector `v` of `repGramMatrix u` by `|v|` via Rayleigh-quotient equality.
3. **Exact attainment and supremum characterizations**: Diagonalizing an optimal spectraplex matrix `B ∈ G.schrijverThetaSet` yields an entrywise-nonnegative orthonormal representation of `Gᶜ` whose Gram matrix attains `G.schrijverTheta` as its largest eigenvalue, giving both `IsGreatest` and `sSup` characterizations of `G.schrijverTheta`.
4. **Concrete witnesses on `Fin 2`**: Explicit evaluations and separation witnesses on `⊤` and `⊥`.

**Main declarations**

- `SimpleGraph.repGramMatrix`, `SimpleGraph.repGramMatrix_def`, `SimpleGraph.repGramMatrix_apply`, `SimpleGraph.repGramMatrix_apply_self`, `SimpleGraph.isSymm_repGramMatrix`, `SimpleGraph.dotProduct_mulVec_repGramMatrix`, `SimpleGraph.dotProduct_mulVec_repGramMatrix_self`, `SimpleGraph.posSemidef_repGramMatrix`.
- `SimpleGraph.maxEigenvalue_repGramMatrix_le_schrijverTheta`.
- `SimpleGraph.exists_nonneg_isOrthonormalRep_maxEigenvalue_repGramMatrix_eq_schrijverTheta`.
- `SimpleGraph.isGreatest_repGramMatrix_maxEigenvalue_schrijverTheta`, `SimpleGraph.schrijverTheta_eq_sSup_maxEigenvalue_repGramMatrix`.
- `SimpleGraph.repGramMatrix_maxEigenvalue_top_fin_two`, `SimpleGraph.repGramMatrix_maxEigenvalue_bot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Gram matrices of acute-angle orthonormal graph representations and dual characterization of Schrijver's theta-prime invariant (13 declarations; Schrijver 1979; Knuth 1994)

**Sources**: [Schrijver 1979](https://doi.org/10.1109/tit.1979.1056072), *A comparison of the Delsarte and Lovász bounds*; [Knuth 1994](https://doi.org/10.37236/1193), *The Sandwich Theorem*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Schurian Association Schemes and Coherent Configurations

`PaperLib.Combinatorics.AssociationScheme.Schurian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Schurian.lean) · 15 public theorems · 7 definitions · 505 lines

Schurian (group-orbital) matrix families, their automorphism groups, and Weisfeiler--Leman closures.

**Main declarations**

- `AssociationScheme.IsSchurianScheme`, `SchemeAut`, `subgroup_le_schemeAut_of_orbital`, `IsSchurianScheme.isPretransitive_schemeAut`, `IsSchurianScheme.isVertexTransitiveScheme`, `isSchurianScheme_orbital`, `isSchurianScheme_completeSchemeAdj`
- `Digraph.digraphAutSubgroup`, `Digraph.isVertexTransitive_iff_isPretransitive_digraphAutSubgroup`
- `AssociationScheme.schemeAut_eq_digraphAutSubgroup_of_coherentClosure_eq`, `AssociationScheme.not_isSchurianScheme_of_coherentClosure_eq_of_not_isVertexTransitive`, `AssociationScheme.exists_not_isSchurianScheme_coherentConfig`

**Literature-linked results**

- *theorem, exact match* — Schurian association schemes, automorphism groups of schemes and digraphs, and non-Schurian coherent-configuration witnesses (15 declarations; Evdokimov & Ponomarenko 2000; Cameron 2003)

**Sources**: [Evdokimov & Ponomarenko 2000](https://doi.org/10.37236/1509), *Separability Number and Schurity Number of Coherent Configurations*; [Cameron 2003](https://doi.org/10.1142/9789812564481_0004), *Coherent configurations, association schemes and permutation groups*; [Zieschang 2005](https://doi.org/10.1007/3-540-30593-9), *Theory of Association Schemes*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*


### Symmetric Matrix Congruence, One-Step Border Rank Classification, and Class-Fiber Character Sums

`PaperLib.Combinatorics.AssociationScheme.SymmetricBorderRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/SymmetricBorderRank.lean) · 41 public theorems · 10 definitions · 1,389 lines

This module develops the linear-algebraic and character-sum foundations for Egawa's association scheme of symmetric matrices (quadratic forms) over finite fields of odd characteristic, stated on the canonical symmetric-matrix submodule `Matrix.symmSubmodule` from `PaperLib.RepresentationTheory.GaloisDeformation.MazurTangent`:

1. **Cardinality, congruence automorphisms, and prefix-supported diagonalization**: `Matrix.instFintypeSymmSubmodule`, `Matrix.natCard_symmSubmodule`, `Matrix.fintypeCard_symmSubmodule`, `Matrix.unitCongrSymmEquiv`, and `Matrix.exists_isUnit_transpose_mul_mul_eq_diagonal_of_rank`.
2. **One-step symmetric border matrices, canonical forms, and exact border rank dichotomy**: `Matrix.symBorder1`, `Matrix.symBorder1Equiv`, `Matrix.symCastUp`, `Matrix.rank_symBorder1_diagonal`, `Matrix.rank_symCastUp`, and `Matrix.exists_isUnit_transpose_mul_mul_eq_symBorder1_one`.
3. **Paired rank classes, trace bicharacter, and parity-collapsed class-fiber character sums**: `AssociationScheme.symRankClass`, `AssociationScheme.symTraceBichar`, `AssociationScheme.symRankCharSum`, `AssociationScheme.card_symBorder1_rank_eq`, `AssociationScheme.card_symBorder1_symRankClass_eq`, and `AssociationScheme.symRankCharSum_symCastUp`.

**Main declarations**

- `Matrix.instFintypeSymmSubmodule`, `Matrix.natCard_symmSubmodule`, `Matrix.fintypeCard_symmSubmodule`, `Matrix.unitCongrSymmEquiv`, `Matrix.rank_unitCongrSymmEquiv`, `Matrix.exists_isUnit_transpose_mul_mul_eq_diagonal_of_rank`.
- `Matrix.symBorder1`, `Matrix.symBorder1Equiv`, `Matrix.symCastUp`, `Matrix.trace_symBorder1_mul_symBorder1`, `Matrix.rank_symBorder1_diagonal`, `Matrix.rank_symCastUp`, `Matrix.exists_isUnit_transpose_mul_mul_eq_symBorder1_one`.
- `AssociationScheme.symRankClass`, `AssociationScheme.symRankClass_eq_zero_iff`, `AssociationScheme.symRankClass_eq_iff_of_one_le`, `AssociationScheme.symRankClass_surjective`.
- `AssociationScheme.symTraceBichar`, `AssociationScheme.symTraceBichar_symm`, `AssociationScheme.symTraceBichar_nondeg`, `AssociationScheme.symTraceBichar_mul_mul_transpose`.
- `AssociationScheme.symRankCharSum`, `AssociationScheme.symRankCharSum_unitCongrSymmEquiv`, `AssociationScheme.card_symBorder1_rank_eq`, `AssociationScheme.card_symBorder1_symRankClass_eq`, `AssociationScheme.symRankCharSum_symCastUp`.

**Literature-linked results**

- *theorem, close match* — Symmetric congruence classes, one-step border rank extensions, and additive character sums on symmetric matrices over finite fields (41 declarations; Egawa 1985; Delsarte & Goethals 1975)

**Sources**: [Egawa 1985](https://doi.org/10.1016/0097-3165(85)90016-0), *Association schemes of quadratic forms*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Egawa's Association Scheme of Symmetric Matrices and Delsarte--Goethals Singleton Bounds

`PaperLib.Combinatorics.AssociationScheme.SymmetricMatrixScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/SymmetricMatrixScheme.lean) · 26 public theorems · 3 definitions · 1,380 lines

This module formalizes Y. Egawa's association scheme of symmetric matrices (quadratic forms) over finite fields of odd characteristic (*J. Combin. Theory Ser. A* **38** (1985), 1--14, Theorems 1 and 2) together with the Delsarte--Goethals Singleton bound and paired rank-enumerator formulas at equality (*J. Combin. Theory Ser. A* **19** (1975), 26--50), stated on `Matrix.symmSubmodule (Fin m) F`:

1. **Scheme parameter and eigenmatrix recursions**: `AssociationScheme.symSchemeC` ($c_m(q) = q^m$ for odd $m$, $q^{m+1}$ for even $m$), satisfying $c_m(q)^{\lfloor (m+1)/2 \rfloor} = q^{m(m+1)/2}$ for $m \ge 1$, plus scaling, dimension-step, and reciprocity identities for `AssociationScheme.delsarteMatrixP`.
2. **Full-rank constancy and exact character-sum evaluation**: `AssociationScheme.symRankCharSum_eq_one_of_rank_eq_odd`, `AssociationScheme.symRankCharSum_eq_one_of_rank_eq_two_mul`, and `AssociationScheme.symRankCharSum_eq_delsarteMatrixP`.
3. **Egawa's association scheme, formal self-duality, and Singleton equality**: `AssociationScheme.symMatrixSchemeAdj`, `AssociationScheme.symMatrixSchemeIdempotent`, `AssociationScheme.isSymmAssociationScheme_symMatrixScheme`, `AssociationScheme.isPrimitiveIdempotentBasis_symMatrixScheme`, `AssociationScheme.isFormallySelfDual_symMatrixScheme`, `AssociationScheme.firstEigenmatrix_symMatrixScheme`, `AssociationScheme.secondEigenmatrix_symMatrixScheme`, `AssociationScheme.valency_symMatrixScheme_eq_delsarteMatrixP`, `AssociationScheme.card_symRankClass_eq_delsarteMatrixP`, `AssociationScheme.ncard_le_of_symRankDist_ge`, `AssociationScheme.innerDist_eq_of_symRankDist_ge_eq`, and paired rank enumerators for subtraction-closed codes and $F$-subspaces.
4. **Concrete witness and characteristic-$2$ sharpness**: `AssociationScheme.symMatrixScheme_zmod_three_witness` on $\mathrm{Sym}_3(\mathbb{Z}/3\mathbb{Z})$ and `AssociationScheme.exists_ne_zero_symTraceBichar_eq_one_zmod_two` on $\mathrm{Sym}_2(\mathbb{Z}/2\mathbb{Z})$.

**Main declarations**

- `AssociationScheme.symSchemeC`, `AssociationScheme.symSchemeC_pos`, `AssociationScheme.symSchemeC_pow_half`.
- `AssociationScheme.symRankCharSum_eq_one_of_rank_eq_odd`, `AssociationScheme.symRankCharSum_eq_one_of_rank_eq_two_mul`, `AssociationScheme.symRankCharSum_eq_delsarteMatrixP`.
- `AssociationScheme.symMatrixSchemeAdj`, `AssociationScheme.symMatrixSchemeIdempotent`, `AssociationScheme.isSymmAssociationScheme_symMatrixScheme`, `AssociationScheme.isPrimitiveIdempotentBasis_symMatrixScheme`, `AssociationScheme.isFormallySelfDual_symMatrixScheme`, `AssociationScheme.firstEigenmatrix_symMatrixScheme`, `AssociationScheme.secondEigenmatrix_symMatrixScheme`, `AssociationScheme.valency_symMatrixScheme_eq_delsarteMatrixP`, `AssociationScheme.card_symRankClass_eq_delsarteMatrixP`.
- `AssociationScheme.ncard_le_of_symRankDist_ge`, `AssociationScheme.innerDist_eq_of_symRankDist_ge_eq`, `AssociationScheme.ncard_rank_mem_of_symRankDist_ge_eq`, `AssociationScheme.card_filter_rank_mem_of_symRankDist_ge_eq`, `AssociationScheme.card_filter_rank_mem_submodule_of_symRankDist_ge_eq`, `AssociationScheme.symMatrixScheme_zmod_three_witness`, `AssociationScheme.exists_ne_zero_symTraceBichar_eq_one_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Symmetric-matrix association scheme over odd-characteristic finite fields, primitive idempotents, and rank-distance Delsarte bounds (26 declarations; Egawa 1985; Delsarte 1975)

**Sources**: [Egawa 1985](https://doi.org/10.1016/0097-3165(85)90016-0), *Association schemes of quadratic forms*; [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### The Terwilliger Subalgebra, Dual Bose--Mesner Algebra, and Triple-Product Vanishing

`PaperLib.Combinatorics.AssociationScheme.Terwilliger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Terwilliger.lean) · 66 public theorems · 5 definitions · 1,130 lines

This module develops the dual Bose--Mesner algebra $\mathcal{A}^*(v_0)$, the Terwilliger subalgebra $T(v_0)$ relative to a base vertex $v_0 \in X$, and Terwilliger's primal and dual triple-product vanishing theorems on top of `PaperLib.Combinatorics.AssociationScheme.Krein`:

1. **Dual primitive idempotents and dual adjacency matrices**: `AssociationScheme.dualIdempotent` ($E_i^*(v_0) = \mathrm{diag}(A_i(v_0, -))$) and `AssociationScheme.dualAdj` ($A_j^*(v_0) = |X|\,\mathrm{diag}(E_j(v_0, -))$) with full `_def` and `@[simp, grind =] _apply` APIs.
2. **Dual Bose--Mesner algebra**: orthogonal idempotence $E_i^* E_j^* = \delta_{i, j} E_i^*$, resolution of the identity $\sum_i E_i^* = 1$, $E_{i_0}^*$ as the rank-one vertex projector at $v_0$, nonzeroness, trace $\mathrm{tr}(E_i^*) = k_i$, Hermiticity and positive semidefiniteness of $E_i^*$, linear independence, the commutative subalgebra `IsAssociationScheme.dualBoseMesnerSubalgebra` of dimension $|I|$, dual multiplication $A_i^* A_j^* = \sum_\ell q_{ij}^\ell A_\ell^*$, mixed action $E_i^* A_j^* = Q_{i, j} E_i^*$, basis change via $P$ and $Q$, and Hermiticity of $A_j^*$ for symmetric schemes.
3. **The Terwilliger subalgebra $T(v_0)$**: `AssociationScheme.terwilligerSubalgebra` and `AssociationScheme.terwilligerStarSubalgebra`, containment of $\mathcal{A}$ and $\mathcal{A}^*(v_0)$, join identity $\mathcal{A} \vee \mathcal{A}^*(v_0) = T(v_0)$, generator equivalence between $(A_i, A_j^*)$ and $(E_j, E_i^*)$, and coincidence of the underlying subalgebra of `terwilligerStarSubalgebra` with `terwilligerSubalgebra`.
4. **Triple-product vanishing**: primal Frobenius norm identity $\sum_{x, y} \|(E_i^* A_r E_k^*)_{x, y}\|^2 = k_k p_{ir}^k$ and vanishing criterion $E_i^* A_r E_k^* = 0 \iff p_{ir}^k = 0$ (and $\iff p_{rk}^i = 0$ in symmetric schemes); dual Frobenius norm identity $\sum_{x, y} \|(E_j A_s^* E_\ell)_{x, y}\|^2 = m_s q_{j\ell}^s$ and vanishing criteria $E_j A_s^* E_\ell = 0 \iff q_{j\ell}^s = 0 \iff q_{js}^\ell = 0 \iff q_{\ell s}^j = 0$ for symmetric schemes.
5. **Concrete witnesses**: evaluations and triple-product separations on `completeSchemeAdj` (including `Fin 2` vs `Fin 3`), `cycleFourSchemeAdj` ($H(2, 2)$), and the non-symmetric scheme `directedThreeCycleAdj`.

**Main declarations**

- `AssociationScheme.dualIdempotent`, `AssociationScheme.dualAdj`: dual idempotents and dual adjacency matrices relative to $v_0 \in X$.
- `IsAssociationScheme.dualIdempotent_mul_eq`, `IsAssociationScheme.sum_dualIdempotent_eq_one`, `IsAssociationScheme.dualIdempotent_i₀`, `IsAssociationScheme.dualIdempotent_ne_zero`, `IsAssociationScheme.isHermitian_dualIdempotent`, `IsAssociationScheme.posSemidef_dualIdempotent`, `IsAssociationScheme.dualBoseMesnerSubalgebra`, `IsAssociationScheme.dualBoseMesnerSubalgebra_comm`, `IsAssociationScheme.finrank_dualBoseMesnerSubalgebra`: dual Bose--Mesner algebra structure.
- `IsAssociationScheme.IsPrimitiveIdempotentBasis.dualAdj_j₀_eq_one`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.dualAdj_mul_eq_sum_kreinParam`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.dualIdempotent_mul_dualAdj`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.dualAdj_eq_sum_secondEigenmatrix`, `IsAssociationScheme.IsPrimitiveIdempotentBasis.dualIdempotent_eq_sum_firstEigenmatrix`, `IsSymmAssociationScheme.isHermitian_dualAdj`: dual Krein and eigenmatrix transition laws.
- `AssociationScheme.terwilligerSubalgebra`, `AssociationScheme.terwilligerStarSubalgebra`, `IsAssociationScheme.boseMesnerSubalgebra_le_terwilligerSubalgebra`, `IsAssociationScheme.IsPrimitiveIdempotentBasis` (`dualBoseMesnerSubalgebra_le_terwilligerSubalgebra`, `terwilligerSubalgebra_eq_adjoin_idempotent`, `terwilligerStarSubalgebra_toSubalgebra`): Terwilliger subalgebra and generator equivalences.
- `IsAssociationScheme.dualIdempotent_mul_adj_mul_dualIdempotent_eq_zero_iff`, `IsSymmAssociationScheme.dualIdempotent_mul_adj_mul_dualIdempotent_eq_zero_iff`, `IsSymmAssociationScheme.sum_norm_sq_idempotent_mul_dualAdj_mul_idempotent`, `IsSymmAssociationScheme.idempotent_mul_dualAdj_mul_idempotent_eq_zero_iff`: primal and dual triple-product vanishing theorems.

**Literature-linked results**

- *theorem, exact match* — Dual idempotents, dual Bose-Mesner algebras, subconstituent (Terwilliger) star-algebras, and triple-intersection vanishing identities (66 declarations; Terwilliger 1993; Terwilliger 1993; Terwilliger 2001)

**Sources**: [Terwilliger 1993](https://doi.org/10.1023/a:1022480715311), *The Subconstituent Algebra of an Association Scheme (Part II)*; [Terwilliger 1993](https://doi.org/10.1023/a:1022415825656), *The Subconstituent Algebra of an Association Scheme (Part III)*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### The Lovász, Schrijver, and Szegedy $\vartheta$-Bodies and Antiblocking Duality

`PaperLib.Combinatorics.AssociationScheme.ThetaBody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/ThetaBody.lean) · 71 public theorems · 9 definitions · 1,313 lines

Flags: 3 formalization caveats

This module develops graph semidefinite cones, the three $\vartheta$-bodies $\mathrm{TH}(G)$, $\mathrm{TH}'(G)$, and $\mathrm{TH}^+(G)$, weighted $\vartheta$-functions, and their exact antiblocking dualities on finite simple graphs:

1. **Graph PSD cones**: `SimpleGraph.lovaszCone`, `SimpleGraph.schrijverCone`, and `SimpleGraph.szegedyCone`, with closedness, convexity, cone closure, inclusion of nonnegative diagonal matrices, and invariance under nonnegative diagonal congruence.
2. **Graph $\vartheta$-bodies**: `SimpleGraph.thetaBody`, `SimpleGraph.schrijverThetaBody`, and `SimpleGraph.szegedyThetaBody`, with `G.schrijverThetaBody ⊆ G.thetaBody ⊆ G.szegedyThetaBody`.
3. **Weighted $\vartheta$-functions & support-function representation**: `SimpleGraph.weightedLovaszTheta`, `SimpleGraph.weightedSchrijverTheta`, and `SimpleGraph.weightedSzegedyTheta`, agreeing with `lovaszTheta`, `schrijverTheta`, and `szegedyTheta` at the all-ones weight, attaining their suprema on compact spectraplices, and coinciding with the support functions of the corresponding $\vartheta$-bodies on `ℝ₊^V`, yielding monotonicity, positive homogeneity, and subadditivity.
4. **Fenchel–PSD strong duality & antiblocking identities**: exact antiblocking dualities `SimpleGraph.mem_thetaBody_compl_iff`, `SimpleGraph.mem_szegedyThetaBody_compl_iff`, and `SimpleGraph.mem_schrijverThetaBody_compl_iff` via Fenchel–Rockafellar strong duality on `Matrix.SymmFrobenius V`.
5. **Non-vacuity witnesses on `Fin 2`**: explicit separation of `⊤` and `⊥` in `thetaBody` and exact formulas for `weightedLovaszTheta` on `⊤` and `⊥`.

**Main declarations**

- `SimpleGraph.lovaszCone`, `SimpleGraph.schrijverCone`, `SimpleGraph.szegedyCone`, `SimpleGraph.thetaBody`, `SimpleGraph.schrijverThetaBody`, `SimpleGraph.szegedyThetaBody`.
- `SimpleGraph.weightedLovaszTheta`, `SimpleGraph.weightedSchrijverTheta`, `SimpleGraph.weightedSzegedyTheta`, `SimpleGraph.weightedLovaszTheta_eq_sSup_thetaBody`, `SimpleGraph.weightedSchrijverTheta_eq_sSup_schrijverThetaBody`, `SimpleGraph.weightedSzegedyTheta_eq_sSup_szegedyThetaBody`.
- `SimpleGraph.mem_thetaBody_compl_iff`, `SimpleGraph.mem_szegedyThetaBody_compl_iff`, `SimpleGraph.mem_schrijverThetaBody_compl_iff`.

**Literature-linked results**

- *theorem, close match* — Weighted Lovasz, Schrijver, and Szegedy theta numbers and support-function duality with theta bodies (26 declarations; Knuth 1994; Schrijver 1979; Szegedy 2002)
- *theorem, exact match* — Lovasz, Schrijver, and Szegedy convex cones and theta bodies bounding the independent-set polytope, including antiblocker duality (45 declarations; Grötschel, Lovász & Schrijver 1993; Gouveia, Parrilo & Thomas 2010)

**Sources**: [Knuth 1994](https://doi.org/10.37236/1193), *The Sandwich Theorem*; [Schrijver 1979](https://doi.org/10.1109/tit.1979.1056072), *A comparison of the Delsarte and Lovász bounds*; [Szegedy 2002](https://doi.org/10.1109/sfcs.1994.365707), *A note on the θ number of Lovasz and the generalized Delsarte bound*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Gouveia, Parrilo & Thomas 2010](https://doi.org/10.1137/090746525), *Theta Bodies for Polynomial Ideals*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### The Schrijver–Lovász–Szegedy $\vartheta$-Hierarchy, Laplacian Bounds, and Bipartite Inertia

`PaperLib.Combinatorics.AssociationScheme.ThetaHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/ThetaHierarchy.lean) · 62 public theorems · 4 definitions · 1,107 lines

Flags: 2 formalization caveats

This module extends `PaperLib.Combinatorics.AssociationScheme.LovaszTheta` with:

1. **Schrijver's $\vartheta'(G)$**: Entrywise-nonnegative spectraplex `G.schrijverThetaSet` and supremum `G.schrijverTheta`, with `(G.indepNum : ℝ) ≤ G.schrijverTheta ≤ G.lovaszTheta`.
2. **Szegedy's $\vartheta^+(G)$**: Edge-nonpositive spectraplex `G.szegedyThetaSet` and supremum `G.szegedyTheta`, with `G.lovaszTheta ≤ G.szegedyTheta ≤ (Gᶜ.chromaticNumber.toNat : ℝ)`.
3. **Cleared-denominator Hoffman & Laplacian bounds**: Least adjacency eigenvalue `μ ≤ 0`, largest Laplacian eigenvalue `0 ≤ μ₁` with `0 < μ₁ ↔ G ≠ ⊥`, the van Dam–Haemers / Bachoc–Gundert–Passuello bound `μ₁ * G.szegedyTheta ≤ |V| * (μ₁ - G.minDegree)`, its regular reduction to Hoffman's ratio bound, and the cleared-denominator Hoffman bound for any `Δ : ℕ`.
4. **Bipartite König-matching weighted inertia equality**: Every finite bipartite graph `G` admits a real symmetric `H` with `W = H ⊙ A_G` symmetric and `min (#{i | 0 ≤ λ_i(W)}) (#{i | λ_i(W) ≤ 0}) = G.indepNum`.

**Main declarations**

- `SimpleGraph.schrijverThetaSet`, `SimpleGraph.schrijverTheta`, `SimpleGraph.isCompact_schrijverThetaSet`, `SimpleGraph.exists_mem_schrijverThetaSet_eq_schrijverTheta`, `SimpleGraph.indepNum_le_schrijverTheta`, `SimpleGraph.schrijverTheta_le_lovaszTheta`, `SimpleGraph.schrijverTheta_anti`, `SimpleGraph.schrijverTheta_congr`.
- `SimpleGraph.szegedyThetaSet`, `SimpleGraph.szegedyTheta`, `SimpleGraph.isCompact_szegedyThetaSet`, `SimpleGraph.exists_mem_szegedyThetaSet_eq_szegedyTheta`, `SimpleGraph.lovaszTheta_le_szegedyTheta`, `SimpleGraph.szegedyTheta_le_of_compl_colorable`, `SimpleGraph.szegedyTheta_le_chromaticNumber_compl`, `SimpleGraph.szegedyTheta_anti`, `SimpleGraph.szegedyTheta_congr`.
- `SimpleGraph.eigenvalues₀_last_adjMatrix_nonpos`, `SimpleGraph.mul_lovaszTheta_le_hoffman`, `SimpleGraph.add_abs_mul_lovaszTheta_le_hoffman`, `SimpleGraph.lapEigenvalues₀_zero_nonneg`, `SimpleGraph.lapEigenvalues₀_zero_pos_iff_ne_bot`, `SimpleGraph.lapEigenvalues₀_zero_mul_szegedyTheta_le`, `SimpleGraph.lapEigenvalues₀_zero_mul_lovaszTheta_le`, `SimpleGraph.szegedyTheta_le_laplacian_bound`, `SimpleGraph.lovaszTheta_le_laplacian_bound`, `SimpleGraph.lapEigenvalues₀_zero_eq_of_isRegularOfDegree`, `SimpleGraph.laplacian_bound_eq_hoffman_ratio`.
- `SimpleGraph.IsBipartite.exists_symm_weight_inertia_eq_indepNum`.

**Literature-linked results**

- *theorem, exact match* — Szegedy's strengthened theta-plus invariant and the sandwich chain alpha &lt;= theta' &lt;= theta &lt;= theta^+ &lt;= chi_f (25 declarations; Szegedy 2002; Schrijver 1979)
- *theorem, exact match* — Schrijver's theta-prime invariant via nonnegatively constrained feasible matrices and comparison with Lovasz theta (37 declarations; Schrijver 1979; Lovász 1979; Knuth 1994)

**Sources**: [Szegedy 2002](https://doi.org/10.1109/sfcs.1994.365707), *A note on the θ number of Lovasz and the generalized Delsarte bound*; [Schrijver 1979](https://doi.org/10.1109/tit.1979.1056072), *A comparison of the Delsarte and Lovász bounds*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Knuth 1994](https://doi.org/10.37236/1193), *The Sandwich Theorem*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Thin Coherent Configurations, Thin Association Schemes, and Schurian Characterization

`PaperLib.Combinatorics.AssociationScheme.ThinCoherentConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/ThinCoherentConfig.lean) · 101 public theorems · 14 definitions · 1,293 lines

Two-orbit (Schurian) coherent configurations of arbitrary finite group actions, configuration automorphism groups, thin relations and thin coherent configurations, fiber partition and bijection structure of basis relations, Chen--Ponomarenko's Schurian characterization proving that every thin coherent configuration arises as the $2$-orbit configuration of its semiregular automorphism group, thin association schemes, regular group schemes, and concrete witnesses.

**Main declarations**

- `AssociationScheme.isCoherentConfig_orbital`, `AssociationScheme.configAutGroup`: $2$-orbit coherent configuration of an arbitrary group action and automorphism group of a matrix configuration.
- `AssociationScheme.IsThinMatrix`, `AssociationScheme.IsThinCoherentConfig`: thin $\{0, 1\}$-matrices, cardinality and permutation-matrix equivalences, and thin coherent configurations.
- `AssociationScheme.configDiagFinset`, `AssociationScheme.configDiagIndex`, `AssociationScheme.configFiber`, `AssociationScheme.configDomIndex`, `AssociationScheme.configCodIndex`, `AssociationScheme.IsThinCoherentConfig.fiberEquiv`: canonical fiber decomposition and fiber-bijection structure of thin coherent configurations.
- `AssociationScheme.IsThinCoherentConfig.exists_semiregular_orbital`, `AssociationScheme.isThinCoherentConfig_orbital`, `AssociationScheme.isThinCoherentConfig_orbital_iff`: Schurian equivalence between thin coherent configurations and $2$-orbit configurations of semiregular group actions.
- `AssociationScheme.IsThinAssociationScheme`, `AssociationScheme.regularSchemeMatrix`, `AssociationScheme.isThinAssociationScheme_regularSchemeMatrix`, `AssociationScheme.isCommAssociationScheme_regularSchemeMatrix_iff`: thin association schemes, regular group schemes, and commutativity equivalence.
- Concrete finite commutative, non-commutative, non-homogeneous, and non-thin witnesses.

**Literature-linked results**

- *theorem, close match* — Thin coherent configurations, thin association schemes, regular group representations, and fiber-groupoid structure (101 declarations; Higman 1975; Cameron 2003)

**Sources**: [Higman 1975](https://doi.org/10.1007/bf00147398), *Coherent configurations*; [Cameron 2003](https://doi.org/10.1142/9789812564481_0004), *Coherent configurations, association schemes and permutation groups*; [Zieschang 1996](https://doi.org/10.1007/bfb0097032), *An Algebraic Approach to Association Schemes*; [Zieschang 2005](https://doi.org/10.1007/3-540-30593-9), *Theory of Association Schemes*


### Translation Association Schemes via Bicharacters, Eigenmatrix Transfer, and $q$-Binomial Bounds

`PaperLib.Combinatorics.AssociationScheme.TranslationFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/TranslationFourier.lean) · 39 public theorems · 3 definitions · 1,466 lines

This module develops three reusable tools in the theory of finite association schemes on top of `PaperLib.Combinatorics.AssociationScheme.Delsarte` and `PaperLib.LinearAlgebra.FiniteDimensional.GaussianBinomial`:

1. **Unconditional translation scheme builders**:
- `AssociationScheme.bichar_star_eq_neg`: automatic unitarity $\overline{\chi(a, b)} = \chi(-a, b)$ of any additive bicharacter on a finite additive abelian group.
- `AssociationScheme.isSymmAssociationScheme_translationScheme_of_bichar` and `AssociationScheme.isFormallySelfDual_translationScheme_of_bichar`: proving directly that a class partition admitting a symmetric nondegenerate bicharacter with class-constant sums $P$ forms a symmetric, formally self-dual association scheme with $P = Q$.
- `AssociationScheme.isSymmAssociationScheme_translationScheme_of_equiv`: proving that a class partition admitting transitive class-preserving additive automorphisms forms a symmetric association scheme without constructing a bicharacter first.
2. **Eigenmatrix and intersection-parameter transfer (`P`/`Q`/intersection-number engine)**:
- Equality of first eigenmatrices (with shared distinguished index) implies equality of valencies, vertex counts, multiplicities, second eigenmatrices, intersection matrices, and intersection numbers.
- Conversely, equality of intersection numbers implies equality of valencies, vertex counts, intersection matrices, commutativity, and existence of a matching primitive idempotent basis with identical first eigenmatrix, multiplicities, second eigenmatrix, and formal self-duality.
3. **Delsarte--Goethals $q$-binomial eigenmatrices, $q$-binomial inversion, and Singleton bounds**:
- Ring-theoretic $q$-binomial identities (`qBinom_absorption_ring`, `qBinom_absorption_left_ring`, `qBinom_mul_qBinom`, `qBinom_mul_qBinom_symm`, `qBinom_alt_prod`, `qBinom_inversion`), positivity over $\mathbb{R}$ (`qBinom_nonneg_of_nonneg`, `qBinom_pos_of_nonneg`, `qBinom_pos_of_one_le`), and the Delsarte--Goethals matrix `delsarteMatrixP` with its $q$-binomial summation identity `delsarteMatrixP_qBinom_sum`.
- General Delsarte--Goethals Singleton upper bound (`AssociationScheme.delsarte_singleton_bound`) and exact inner-distribution determination at equality (`AssociationScheme.innerDist_eq_of_delsarte_singleton_eq`) for any formally self-dual scheme whose first eigenmatrix is `delsarteMatrixP b c n`.
4. **Concrete witnesses**: nontrivial translation schemes on $(\mathbb{Z}/2\mathbb{Z})^2$ and $\mathbb{Z}/3\mathbb{Z}$, parameter transfer with `cycleFourSchemeAdj`, Singleton-equality inner distribution on $(\mathbb{Z}/2\mathbb{Z})^2$, and `delsarteMatrixP` identities at $n = 2, b = 4, c = 8$.

**Main declarations**

- `AssociationScheme.bichar_star_eq_neg`, `AssociationScheme.isSymmAssociationScheme_translationScheme_of_bichar`, `AssociationScheme.isFormallySelfDual_translationScheme_of_bichar`, `AssociationScheme.isSymmAssociationScheme_translationScheme_of_equiv`.
- `AssociationScheme.valency_eq_of_firstEigenmatrix_eq`, `AssociationScheme.card_eq_of_firstEigenmatrix_eq`, `AssociationScheme.multiplicity_eq_of_firstEigenmatrix_eq`, `AssociationScheme.secondEigenmatrix_eq_of_firstEigenmatrix_eq`, `AssociationScheme.intersectionMatrix_eq_of_firstEigenmatrix_eq`, `AssociationScheme.intersectionNumber_eq_of_firstEigenmatrix_eq`.
- `AssociationScheme.valency_eq_of_intersectionNumber_eq`, `AssociationScheme.card_eq_of_intersectionNumber_eq`, `AssociationScheme.intersectionMatrix_eq_of_intersectionNumber_eq`, `AssociationScheme.isCommAssociationScheme_of_intersectionNumber_eq`, `AssociationScheme.exists_primitiveIdempotentBasis_of_intersectionNumber_eq`, `AssociationScheme.exists_formallySelfDual_of_intersectionNumber_eq`.
- `AssociationScheme.qBinom_absorption_ring`, `AssociationScheme.qBinom_absorption_left_ring`, `AssociationScheme.qBinom_mul_qBinom`, `AssociationScheme.qBinom_mul_qBinom_symm`, `AssociationScheme.qBinom_alt_prod`, `AssociationScheme.sum_neg_one_pow_sub_mul_qBinom`, `AssociationScheme.sum_neg_one_pow_mul_qBinom`, `AssociationScheme.qBinom_inversion`, `AssociationScheme.qBinom_nonneg_of_nonneg`, `AssociationScheme.qBinom_pos_of_nonneg`, `AssociationScheme.qBinom_pos_of_one_le`.
- `AssociationScheme.delsarteMatrixP`, `AssociationScheme.delsarteMatrixP_def`, `AssociationScheme.delsarteMatrixP_zero_right`, `AssociationScheme.delsarteMatrixP_zero_left`, `RingHom.map_delsarteMatrixP`, `AssociationScheme.delsarteMatrixP_qBinom_sum`.
- `AssociationScheme.delsarte_qBinom_macWilliams_sum_eq`, `AssociationScheme.delsarte_singleton_bound`, `AssociationScheme.macWilliamsTransform_eq_zero_of_delsarte_singleton_eq`, `AssociationScheme.innerDist_eq_of_delsarte_singleton_eq`.

**Literature-linked results**

- *theorem, exact match* — Fourier character eigenmatrices on finite abelian translation schemes, bicharacter formal self-duality, and singleton code bounds (39 declarations; Delsarte 1975; Delsarte & Goethals 1975)

**Sources**: [Delsarte 1975](https://doi.org/10.1007/978-94-010-1826-5_7), *The Association Schemes of Coding Theory*; [Delsarte & Goethals 1975](https://doi.org/10.1016/0097-3165(75)90090-4), *Alternating bilinear forms over GF(q)*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*


### Association Schemes on Triples: Definitions, Parameters, and Witnesses

`PaperLib.Combinatorics.AssociationScheme.Triple.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Triple/Defs.lean) · 96 public theorems · 15 definitions · 1,120 lines

Flags: 2 formalization caveats

Foundational relational theory of finite association schemes on triples (ASTs), introduced by Mesner and Bhattacharya (1990) as a three-dimensional generalization of binary association schemes: the right $S_3$-action on $\Omega^3$, common-neighbor sets $\Gamma_{ijk}^\ell(x, y, z)$, valencies $n_i \in \mathbb{N}$, intersection numbers $p_{ijk}^\ell \in \mathbb{N}$, the relational predicate `IsTripleAssociationScheme`, elementary parameter identities on the four degenerate relations, pointed index reindexing and vertex-bijection invariance, and positive and negative witnesses on `Fin 3`.

**Main declarations**

- `AssociationScheme.Triple.tripleAt`, `AssociationScheme.Triple.permuteTriple`, `AssociationScheme.Triple.permuteTripleEquiv`: coordinate lookup and right $S_3$-action on $\Omega \times \Omega \times \Omega$.
- `AssociationScheme.Triple.commonSet`, `AssociationScheme.Triple.valency`, `AssociationScheme.Triple.intersectionNumber`: common-neighbor sets $\Gamma_{ijk}^\ell(x, y, z)$, valencies $n_i$, and intersection numbers $p_{ijk}^\ell$.
- `AssociationScheme.Triple.IsTripleAssociationScheme`, `AssociationScheme.Triple.isTripleAssociationScheme_iff`: relational AST predicate on a finite set $\Omega$ with $|\Omega| \ge 3$ and $m \ge 4$.
- `AssociationScheme.Triple.IsTripleAssociationScheme.mem_zero_iff`..`mem_three_iff`, `AssociationScheme.Triple.IsTripleAssociationScheme.four_le_iff_pairwise_ne`: characterization of $R_0, R_1, R_2, R_3$ and the pairwise-distinct stratum $i \ge 4$.
- `AssociationScheme.Triple.IsTripleAssociationScheme.valency_eq_natCard`, `AssociationScheme.Triple.IsTripleAssociationScheme.valency_eq_card_filter`, `AssociationScheme.Triple.IsTripleAssociationScheme.intersectionNumber_eq_natCard`, `AssociationScheme.Triple.IsTripleAssociationScheme.intersectionNumber_eq_card_filter`, `AssociationScheme.Triple.IsTripleAssociationScheme.sum_valency`, and elementary parameter identities (`valency_zero`..`valency_three`, `intersectionNumber_zero_zero_zero_zero`, `intersectionNumber_one_two_three_zero`, `intersectionNumber_zero_one_one_one`, `intersectionNumber_two_zero_two_two`, `intersectionNumber_three_three_zero_three`, `intersectionNumber_one_three_two_one`, `intersectionNumber_three_two_one_two`, `intersectionNumber_two_one_three_three`, `intersectionNumber_lt_four_of_four_le`, `intersectionNumber_three_self_one`, `intersectionNumber_self_three_two`, `intersectionNumber_two_one_self`).
- `AssociationScheme.Triple.IsTripleAssociationScheme.reindex`, `AssociationScheme.Triple.mapTriple`, `AssociationScheme.Triple.transportRel`, `AssociationScheme.Triple.IsTripleAssociationScheme.of_equiv`, `AssociationScheme.Triple.equiv_congr`: reindexing and vertex-equivalence invariance.
- `AssociationScheme.Triple.trivialSchemeRel`, `AssociationScheme.Triple.isTripleAssociationScheme_trivialSchemeRel`, `AssociationScheme.Triple.exists_isTripleAssociationScheme`, `AssociationScheme.Triple.exists_not_isTripleAssociationScheme`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Mesner-Bhattacharya association schemes on triples, S_3 coordinate permutations, third valencies, and ternary intersection numbers (96 declarations; Mesner & Bhattacharya 1990)

**Sources**: [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Cameron & van Lint 1991](https://doi.org/10.1017/cbo9780511623714), *Designs, Graphs, Codes and their Links*


### Ternary Adjacency Algebra of an Association Scheme on Triples

`PaperLib.Combinatorics.AssociationScheme.Triple.TernaryAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Triple/TernaryAlgebra.lean) · 70 public theorems · 6 definitions · 875 lines

The ternary adjacency algebra (Mesner--Bhattacharya algebra) of a finite association scheme on triples (AST), realized on order-$3$ hypermatrices `Hypermatrix 3 Ω S`: the $\{0, 1\}$-valued adjacency hypermatrices $A_i = \mathrm{adjHypermatrix}\, R\, S\, i$, linear independence and all-ones partition identity, the Mesner--Bhattacharya ternary product $(ABC)_{x,y,z} = \sum_{w \in \Omega} A_{w,y,z} B_{x,w,z} C_{x,y,w}$, the structure-constant expansion $A_i A_j A_k = \sum_{\ell=0}^m p_{ijk}^\ell A_\ell$, closure of the complex ternary adjacency span $\mathcal{T}(R)$ and nontrivial span $\mathcal{T}_0(R) = \mathrm{span}\{A_i \mid i \ge 4\}$ of dimensions $m + 1$ and $m - 3$, single-generator subalgebra and nilpotency criteria, and concrete witnesses on the trivial schemes on `Fin 3` and `Fin 4`.

**Main declarations**

- `AssociationScheme.Triple.adjHypermatrix`, `AssociationScheme.Triple.sum_adjHypermatrix_eq_allOnesTensor`, `AssociationScheme.Triple.linearIndependent_adjHypermatrix`, `AssociationScheme.Triple.adjHypermatrix_injective`: adjacency hypermatrices $A_i$, partition sum $J$, linear independence, and injectivity.
- `AssociationScheme.Triple.ternaryMul`, `AssociationScheme.Triple.ternaryMul_add_left`, `AssociationScheme.Triple.ternaryMul_add_mid`, `AssociationScheme.Triple.ternaryMul_add_right`, `AssociationScheme.Triple.ternaryMul_smul_left`, `AssociationScheme.Triple.ternaryMul_smul_mid`, `AssociationScheme.Triple.ternaryMul_smul_right`: ternary product on `Hypermatrix 3 Ω S` and its multilinearity laws.
- `AssociationScheme.Triple.ternaryMul_adjHypermatrix`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_of_four_le`: structure-constant formula $A_i A_j A_k = \sum_\ell p_{ijk}^\ell A_\ell$ and nontrivial reduction for $i, j, k \ge 4$.
- `AssociationScheme.Triple.ternarySpan`, `AssociationScheme.Triple.nontrivialTernarySpan`, `AssociationScheme.Triple.ternaryBasis`, `AssociationScheme.Triple.finrank_ternarySpan`, `AssociationScheme.Triple.finrank_nontrivialTernarySpan`, `AssociationScheme.Triple.ternaryMul_mem_ternarySpan`, `AssociationScheme.Triple.ternaryMul_mem_nontrivialTernarySpan`: the ternary adjacency algebra $\mathcal{T}(R)$ and its closed nontrivial subalgebra $\mathcal{T}_0(R)$.
- `AssociationScheme.Triple.ternaryMul_adjHypermatrix_mem_span_iff`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_self_mem_span_singleton_iff`, `AssociationScheme.Triple.span_singleton_closed_ternaryMul_iff`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_self_eq_smul_iff`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_self_eq_zero_iff`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_self_eq_zero_of_mem_span_singleton`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_self_notMem_span_singleton_of_ne_zero`: single-generator subalgebra and vanishing criteria.
- `AssociationScheme.Triple.trivialSchemeRel_intersectionNumber_four`, `AssociationScheme.Triple.ternaryMul_trivialSchemeRel_four`, `AssociationScheme.Triple.ternaryMul_trivialSchemeRel_finThree_four`, `AssociationScheme.Triple.ternaryMul_trivialSchemeRel_finFour_four`, `AssociationScheme.Triple.ternaryMul_adjHypermatrix_zero_notMem_nontrivialTernarySpan`: concrete witnesses on `trivialSchemeRel (Fin 3)` and `trivialSchemeRel (Fin 4)` and sharpness of the nontrivial span closure.

**Literature-linked results**

- *theorem, exact match* — Cubic adjacency hypermatrices, Mesner-Bhattacharya ternary matrix product, and linear closure of the nontrivial ternary span (70 declarations; Mesner & Bhattacharya 1990)

**Sources**: [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Bailey 2004](https://doi.org/10.1017/cbo9780511610882), *Association Schemes*


### Association Schemes on Triples from Doubly Transitive Group Actions

`PaperLib.Combinatorics.AssociationScheme.Triple.TwoTransitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/Triple/TwoTransitive.lean) · 39 public theorems · 10 definitions · 967 lines

Constructs association schemes on triples (ASTs) from doubly transitive group actions, establishing the Mesner--Bhattacharya (1990) orbit characterization, valency formula via two-point stabilizers, and explicit examples on `Fin 3` and `Fin 2`:

- Compatibility of the diagonal group action on $\Omega \times \Omega \times \Omega$ with the right $S_3$-action `permuteTriple`, and the `SubMulAction` `distinctTriples` of triples with pairwise distinct coordinates.
- The two-point stabilizer `twoPointStab G u v` (`fixingSubgroup G {u, v}`) and the bijection between $(x, y)$-fibers of $G$-orbits on triples and $G_{u,v}$-orbits on $\Omega \setminus \{u, v\}$ (both on $\Omega$ and on `SubMulAction.ofFixingSubgroup G {u, v}`).
- `valency_eq_natCard_orbit_twoPointStab` and `valency_eq_natCard_orbit_subMulAction`: valency formula $n_i = |G_{u,v} \cdot z|$ for any $G$-orbit relation $R_i = G \cdot (u, v, z)$ of an AST with $u \ne v$.
- `isTripleAssociationScheme_of_twoTransitive_orbits` and `isTripleAssociationScheme_of_twoTransitive_pairwiseDisjoint`: general theorems showing that any partition of $\Omega^3$ ($|\Omega| \ge 3$) whose degenerate classes are $R_0, R_1, R_2, R_3$ and whose remaining classes $R_4, \dots, R_m$ ($m \ge 4$) are single $G$-orbits of pairwise-distinct triples under a doubly transitive group $G$ forms an AST.
- `twoTransitiveNumClasses` and `twoTransitiveRel`: canonical AST induced by any doubly transitive action on a finite set $\Omega$ with $|\Omega| \ge 3$, together with `twoTransitiveNumClasses_eq_add_three` and `twoTransitiveNumClasses_add_one_eq_add_four` identifying the class count and total relation count with the number of $G_{u,v}$-orbits on $\Omega \setminus \{u, v\}$ plus $3$ and $4$ respectively.
- Explicit example via `Equiv.Perm (Fin 3)` and sharpness at $|\Omega| = 2$ via `Equiv.Perm (Fin 2)`.

**Main declarations**

- `AssociationScheme.Triple.tripleAt_smul`, `AssociationScheme.Triple.smul_triple`, `AssociationScheme.Triple.smul_permuteTriple`, `AssociationScheme.Triple.image_permuteTriple_orbit`, `AssociationScheme.Triple.distinctTriples`: diagonal group action on triples and compatibility with `permuteTriple`.
- `AssociationScheme.Triple.twoPointStab`, `AssociationScheme.Triple.mem_twoPointStab_iff`, `AssociationScheme.Triple.mem_orbit_triple_iff_mem_orbit_twoPointStab`, `AssociationScheme.Triple.fiberOrbitEquiv`, `AssociationScheme.Triple.fiberOrbitSubMulActionEquiv`: two-point stabilizer and orbit-fiber bijections.
- `AssociationScheme.Triple.valency_eq_natCard_orbit_twoPointStab`, `AssociationScheme.Triple.valency_eq_natCard_orbit_subMulAction`, `AssociationScheme.Triple.isTripleAssociationScheme_of_twoTransitive_orbits`, `AssociationScheme.Triple.isTripleAssociationScheme_of_twoTransitive_pairwiseDisjoint`: Mesner--Bhattacharya valency formula and AST criterion for doubly transitive orbit partitions.
- `AssociationScheme.Triple.twoTransitiveNumClasses`, `AssociationScheme.Triple.twoTransitiveRel`, `AssociationScheme.Triple.isTripleAssociationScheme_twoTransitiveRel`, `AssociationScheme.Triple.distinctTriplesOrbitQuotientEquiv`, `AssociationScheme.Triple.twoTransitiveNumClasses_eq_add_three`, `AssociationScheme.Triple.twoTransitiveNumClasses_add_one_eq_add_four`, `AssociationScheme.Triple.twoTransitiveNumClasses_eq_four_of_three_pretransitive`: canonical orbit AST and class-count formula.
- `AssociationScheme.Triple.twoTransitiveNumClasses_perm_finThree`, `AssociationScheme.Triple.isTripleAssociationScheme_twoTransitiveRel_perm_finThree`, `AssociationScheme.Triple.exists_twoTransitive_isTripleAssociationScheme`, `AssociationScheme.Triple.perm_finTwo_twoTransitive_not_isTripleAssociationScheme`: examples on `Fin 3` and sharpness at $|\Omega| = 2$.

**Literature-linked results**

- *theorem, exact match* — Triple association schemes induced by 2-transitive permutation groups via orbits on distinct triples and two-point stabilizers (39 declarations; Mesner & Bhattacharya 1990; Cameron 2003)

**Sources**: [Mesner & Bhattacharya 1990](https://doi.org/10.1016/0097-3165(90)90068-8), *Association schemes on triples and a ternary algebra*; [Cameron 2003](https://doi.org/10.1142/9789812564481_0004), *Coherent configurations, association schemes and permutation groups*; [Cameron & van Lint 1991](https://doi.org/10.1017/cbo9780511623714), *Designs, Graphs, Codes and their Links*; [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*


### Vector Chromatic Numbers and Conic Duality with Lovász $\vartheta$ and Schrijver $\vartheta'$

`PaperLib.Combinatorics.AssociationScheme.VectorChromatic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AssociationScheme/VectorChromatic.lean) · 69 public theorems · 8 definitions · 1,414 lines

Flags: 2 formalization caveats

This module develops Karger, Motwani, and Sudan's vector chromatic number $\chi_{\mathrm{vec}}(G)$ and strict vector chromatic number $\chi_{\mathrm{svec}}(G)$ for simple graphs under standard Lean axioms, together with Gram-matrix dimension reduction, compactness attainment, and exact semidefinite conic duality with the Lovász $\vartheta$-function and Schrijver's $\vartheta'$-number:

1. **Vector colorings and dimension reduction**: Unit-vector colorings and strict unit-vector colorings in `EuclideanSpace ℝ (Fin d)` and in arbitrary real inner product spaces `E`, with Gram-matrix positive-semidefinite factorization reducing arbitrary real Hilbert-space colorings of a finite graph `G` to dimension `Fintype.card V`.
2. **Vector chromatic numbers and compactness attainment**: Feasibility of `max 2 (Fintype.card V : ℝ)` via centered regular-simplex Gram matrices, lower bound `2`, subgraph monotonicity, and attainment of both `G.vectorChromaticNumber` and `G.strictVectorChromaticNumber` on the compact product of unit spheres in `EuclideanSpace ℝ (Fin (Fintype.card V))`.
3. **Karger–Motwani–Sudan conic duality**: Weak and strong semidefinite duality via Slater's condition on `ProperCone.psdCone`, proving `G.strictVectorChromaticNumber = max 2 Gᶜ.lovaszTheta` and `G.vectorChromaticNumber = max 2 Gᶜ.schrijverTheta` on nonempty finite graphs, hence `G.strictVectorChromaticNumber = Gᶜ.lovaszTheta` and `G.vectorChromaticNumber = Gᶜ.schrijverTheta` whenever `G ≠ ⊥`.
4. **Concrete finite witnesses**: Exact evaluations on `⊥` and `⊤` over `Fin 2` and `Fin 3`.

**Main declarations**

- `SimpleGraph.IsVectorColoring`, `SimpleGraph.IsStrictVectorColoring`, `SimpleGraph.IsInnerVectorColoring`, `SimpleGraph.IsStrictInnerVectorColoring`: unit-vector and strict unit-vector colorings in `EuclideanSpace ℝ (Fin d)` and general real inner product spaces.
- `SimpleGraph.exists_euclidean_fin_card_inner_eq`, `SimpleGraph.exists_isVectorColoring_iff_fin_card`, `SimpleGraph.exists_isStrictVectorColoring_iff_fin_card`, `SimpleGraph.exists_isInnerVectorColoring_iff_fin_card`, `SimpleGraph.exists_isStrictInnerVectorColoring_iff_fin_card`: isometric Gram reduction to `EuclideanSpace ℝ (Fin (Fintype.card V))`.
- `SimpleGraph.vectorChromaticNumber`, `SimpleGraph.strictVectorChromaticNumber`, `SimpleGraph.two_le_vectorChromaticNumber`, `SimpleGraph.two_le_strictVectorChromaticNumber`, `SimpleGraph.vectorChromaticNumber_le_strictVectorChromaticNumber`, `SimpleGraph.exists_isVectorColoring_vectorChromaticNumber`, `SimpleGraph.exists_isStrictVectorColoring_strictVectorChromaticNumber`: definitions, bounds, and compactness attainment.
- `SimpleGraph.strictVectorChromaticNumber_eq_max_lovaszTheta_compl`, `SimpleGraph.strictVectorChromaticNumber_compl_eq_max_lovaszTheta`, `SimpleGraph.strictVectorChromaticNumber_eq_lovaszTheta_compl`, `SimpleGraph.strictVectorChromaticNumber_compl_eq_lovaszTheta`, `SimpleGraph.exists_isStrictVectorColoring_lovaszTheta_compl`, `SimpleGraph.vectorChromaticNumber_le_lovaszTheta_compl`, `SimpleGraph.vectorChromaticNumber_eq_max_schrijverTheta_compl`, `SimpleGraph.vectorChromaticNumber_eq_schrijverTheta_compl`: Karger–Motwani–Sudan conic duality.

**Literature-linked results**

- *theorem, exact match* — Vector and strict vector chromatic numbers, inner-product reformulations, and duality with Schrijver's and Lovasz's theta numbers (69 declarations; Karger, Motwani & Sudan 1998; Lovász 1979; Schrijver 1979)

**Sources**: [Karger, Motwani & Sudan 1998](https://doi.org/10.1145/274787.274791), *Approximate graph coloring by semidefinite programming*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Schrijver 1979](https://doi.org/10.1109/tit.1979.1056072), *A comparison of the Delsarte and Lovász bounds*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


