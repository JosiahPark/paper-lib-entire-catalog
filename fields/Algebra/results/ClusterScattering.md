# Cluster Scattering

Area `PaperLib.Algebra.ClusterScattering` of DeepMind's PaperLib: 39 modules, 1,669 public theorems, 390 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcyclicSpecies` | 39 | Acyclic Species Representations, Cohomology, and Euler Form |
| `AdmissibleCut` | 33 | Admissible Cuts, Chordless Directed Paths, and Sign-Flip Uniqueness of Companions |
| `BoundedDegree` | 26 | Constant Initial-Wall Crossing and Bounded-`n_k` Property |
| `CartanWeyl` | 63 | Cartan Counterparts, Weyl Reflections, and Kac's Real-Root Sign Coherence |
| `ChamberCoboundary` | 13 | Cone Coboundary Theorem via 1-Parameter Rational Sweep |
| `ClusterCone` | 28 | Cluster Cones, Facets, and Piecewise-Linear $c$-Vector Mutation |
| `CompanionMutation` | 19 | Seven's Companion $\varepsilon$-Mutation and Signed Companion Mutation Families |
| `Consequences` | 41 | Extended Consequences of GHKK Sign Coherence and the Reading–Speyer Theorem |
| `FormalSeriesBch` | 1 | Formal Power Series BCH Closure in `TruncOp1` |
| `FramedMatrix` | 101 | Principal Framed Matrices, Green Sequences, and Tropical Alignment |
| `HyperplaneChamber` | 79 | Hyperplane Arrangements, Chambers, and Generic Segment Walks over `ℚ` |
| `InitialWall` | 47 | Initial Wall Automorphisms, Adjoint Action, Bounded-Coordinate Subgroups, and Slice Uniqueness |
| `MutationHom` | 31 | Algebraic Mutation Homomorphisms and Conjugation Identity |
| `MutationInvariance` | 2 | Mutation Invariance of the Canonical Cluster Scattering Diagram |
| `MutationPullback` | 36 | Pullback Construction for Mutation of the Canonical Scattering Diagram |
| `OperatorBimodule` | 46 | Tensor-Square Operators and Bimodule Automorphism/Derivation Lemmas |
| `PolynomialExp` | 41 | Truncated Polynomial `exp`, `log`, and Descending Binomials |
| `QuasiCartanCompanion` | 69 | Directed Exchange Diagrams, Quasi-Cartan Companions, and Seven's Obstruction |
| `ReadingProof` | 21 | Proof of the Reading–Speyer Acyclic Real-Root and Admissible Companion Theorem |
| `ReadingSpeyer` | 28 | Reading–Speyer Acyclic Real-Root and Admissible Companion Theorem |
| `RealRootPattern` | 49 | Dual $c$-Vectors, Real-Root $Y$-Seed Patterns, and Rank-Two Sign Coherence |
| `RelativeProjective` | 11 | Relative Projective Representations in Subcategories $\mathcal{C}_Q$ |
| `ScatteringDiagram` | 22 | Existence and Uniqueness of the Formal Cluster Scattering Diagram |
| `ScatteringGroup` | 78 | Truncated Scattering Group, Hamiltonian Lie Algebra, BCH Subgroups, and Degree Filtration |
| `ScatteringLift` | 119 | Unimodular Lifts, Weighted Pairings, and Linear Mutation Maps |
| `ScatteringMutation` | 1 | Cluster Chambers and $c$-Vector Sign Coherence from Scattering Mutation Invariance |
| `ScatteringSignCoherence` | 31 | Gross–Hacking–Keel–Kontsevich $c$-Vector Sign-Coherence Theorem |
| `SevenCompanion` | 21 | Seven's Path and Cycle Contraction Theory and Non-Skew-Symmetric Rank-4 Obstruction |
| `SignCoherence` | 80 | Sign-Coherence Hierarchies, Acyclic Real-Root Consequences, and Rank-Four Obstructions |
| `SpeciesBongartz` | 78 | Support Tilting Pairs, `g`-Vectors, and Bongartz Complements |
| `SpeciesBricks` | 31 | Bricks of Support Tilting Tuples, Exact Duality, and Sign Compatibility |
| `SpeciesCategory` | 98 | Species Representation Category: Morphisms, Direct Sums, Subrepresentations, and Exactness |
| `SpeciesHomology` | 35 | Species Homology: Six-Term `Hom`/`Ext1` Exact Sequences, Heredity, and Universal Extensions |
| `SpeciesKrullSchmidt` | 41 | Krull–Schmidt Decomposition, Happel–Ringel Lemma, and Rigid Bound |
| `SpeciesProjective` | 27 | Projective and Simple Representations of an Acyclic Species |
| `SpeciesTilting` | 23 | Support Tilting Mutation and Exchange Sequences |
| `TropicalSeed` | 95 | Tropical $Y$-Seeds, $c$-Matrix Unimodularity, and Sign-Coherent Patterns |
| `TruncatedOperator` | 50 | Multi-Index Convolutions and Truncated Weight-0 Operators `TruncOp1` |
| `WallNeighborhood` | 15 | Incoming Wall Neighborhoods and Codimension-2 Square Geometry |

### Acyclic Species Representations, Cohomology, and Euler Form

`PaperLib.Algebra.ClusterScattering.AcyclicSpecies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/AcyclicSpecies.lean) · 39 public theorems · 17 definitions · 792 lines

Flags: 1 formalization caveat

This module constructs the finite-dimensional $\mathbb{F}_2$-species associated to a $d$-skew-symmetrizable integer matrix $B_0$ on `Fin n` (following the opposite orientation $i \to j \iff (B_0)_{j,i} > 0$), together with balanced bimodule actions (`BilinAct`), finite-dimensional species representations (`SpeciesRep`), the two-term cochain complex `Cochain0 → Cochain1`, `RepHom` and `RepExt1` spaces, and the Euler-form identity $\dim_{\mathbb{F}_2} \mathrm{Hom}(V, W) - \dim_{\mathbb{F}_2} \mathrm{Ext}^1(V, W) = E^{\mathrm{op}}(\underline{\dim}\, V, \underline{\dim}\, W)$.

**Main declarations**

- `TauCeti.VertexField`, `TauCeti.EdgeField`, `TauCeti.speciesMult`, `TauCeti.edgeEmbSrc`, `TauCeti.edgeEmbTgt`: vertex and edge finite fields over $\mathbb{F}_2$, bimodule multiplicities, and $\mathbb{F}_2$-algebra embeddings.
- `TauCeti.BilinAct`, `TauCeti.BilinAct.finrank_bilinAct`: balanced bimodule action maps with $\mathbb{F}_2$-vector space structure and exact $\mathbb{F}_2$-dimension formula.
- `TauCeti.SpeciesRep`, `TauCeti.SpeciesRep.dimVec`, `TauCeti.SpeciesRep.totalDim`, `TauCeti.SpeciesRep.eulerOp`: finite-dimensional species representations, dimension vectors, total $\mathbb{F}_2$-dimension, and the opposite Euler bilinear form.
- `TauCeti.SpeciesRep.Cochain0`, `TauCeti.SpeciesRep.Cochain1`, `TauCeti.SpeciesRep.coboundary`, `TauCeti.SpeciesRep.RepHom`, `TauCeti.SpeciesRep.RepExt1`, `TauCeti.SpeciesRep.finrank_hom_sub_finrank_ext1`: two-term cochain complex, morphism and first extension spaces, and the Euler-form identity.
- `TauCeti.SpeciesRep.exists_nontrivial_bilinAct`, `TauCeti.SpeciesRep.exists_nontrivial_speciesRep_contrast_zero`: nontrivial witnesses on `Fin 2` (Cartan type $A_2$) for `BilinAct` and `SpeciesRep`.

**Sources**: [Dlab & Ringel 1976](https://doi.org/10.1090/memo/0173), *Indecomposable representations of graphs and algebras*; [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Admissible Cuts, Chordless Directed Paths, and Sign-Flip Uniqueness of Companions

`PaperLib.Algebra.ClusterScattering.AdmissibleCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/AdmissibleCut.lean) · 33 public theorems · 10 definitions · 929 lines

This module develops the undirected-edge, chordless-path, admissible-cut, and $\mathbb{F}_2$-coboundary uniqueness theory for admissible quasi-Cartan companions of skew-symmetrizable cluster exchange matrices, building on `PaperLib.Algebra.ClusterScattering.QuasiCartanCompanion`:

1. **Undirected diagram edges and chordless directed paths**: defines undirected exchange-diagram edges (`HasDiagramEdge`), chordless directed paths (`IsChordlessDirectedPath`), and positive companion edge counts along paths (`companionPathPosCount`), together with skew-symmetrizability simplifications and short-path bounds.
2. **Positive companion cuts and Seven's admissible cuts**: defines the positive-entry edge set `companionPosCut`, cyclic edge-cut counts `cycleCutCount`, and Seven's admissible cut predicate `IsAdmissibleCut` (requiring cut count $1$ on every oriented chordless cycle and even cut count on every non-oriented chordless cycle), relating `IsAdmissibleCut` for `companionPosCut` to `IsAdmissibleQuasiCartanCompanion`.
3. **Barot–Geiss–Zelevinsky / Seven $\mathbb{F}_2$-coboundary uniqueness**: proves by strong induction on closed-walk length and chord splitting that any two admissible quasi-Cartan companions of $(B, d)$ differ by a simultaneous row-and-column sign flip $D_\sigma A D_\sigma$ (`exists_companionTupleSignFlip_eq_of_isAdmissible`), and for finite index sets by a finite sequence of vertex sign flips (`exists_companionSignFlipSeq_eq_of_isAdmissible`).
4. **Nontrivial positive and negative witnesses**: exhibits a chordless directed path and admissible cut on the cyclic $A_3$ exchange matrix (`isChordlessDirectedPath_cyclicA3_pair`, `isAdmissibleCut_companionPosCut_cyclicA3`), a non-chordless directed path on cyclic $A_3$ (`not_isChordlessDirectedPath_cyclicA3_triple`), and proves that Seven's rank-$4$ tournament admits no admissible cut (`not_isAdmissibleCut_sevenTournamentMatrix`).

**Main declarations**

- `TauCeti.HasDiagramEdge`, `Matrix.IsSkewSymmetrizer.hasDiagramEdge_iff`, `TauCeti.IsChordlessDirectedPath`, `TauCeti.companionPathPosCount`, `TauCeti.companionPathPosCount_le_one_of_length_le_two`: undirected diagram edges, chordless directed paths, and path positive-entry counts.
- `TauCeti.companionPosCut`, `TauCeti.IsQuasiCartanCompanion.s_mem_companionPosCut_iff`, `TauCeti.cycleCutCount`, `TauCeti.cycleCutCount_companionPosCut_eq`, `TauCeti.IsAdmissibleCut`, `TauCeti.isAdmissibleCut_companionPosCut_iff`, `TauCeti.IsAdmissibleCut.isAdmissibleQuasiCartanCompanion_of_companionPosCut`: positive companion cuts and Seven's admissible cuts.
- `TauCeti.exists_companionTupleSignFlip_eq_of_isAdmissible`, `TauCeti.isAdmissibleQuasiCartanCompanion_iff_exists_companionTupleSignFlip`, `TauCeti.companionSignFlipSeq_nodup_eq_companionTupleSignFlip`, `TauCeti.exists_companionSignFlipSeq_eq_of_isAdmissible`, `TauCeti.isAdmissibleQuasiCartanCompanion_iff_exists_companionSignFlipSeq`: $\mathbb{F}_2$-coboundary uniqueness of admissible quasi-Cartan companions up to simultaneous and iterated vertex sign flips.
- `TauCeti.isChordlessDirectedPath_cyclicA3_pair`, `TauCeti.not_isChordlessDirectedPath_cyclicA3_triple`, `TauCeti.isAdmissibleCut_companionPosCut_cyclicA3`, `TauCeti.not_isAdmissibleCut_sevenTournamentMatrix`: nontrivial positive and obstruction witnesses on `Fin 3` and `Fin 4`.

**Sources**: [Barot, Geiss & Zelevinsky 2006](https://doi.org/10.1112/s0024610706022769), *Cluster algebras of finite type and positive symmetrizable matrices*; [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Barot & Marsh 2014](https://doi.org/10.1090/s0002-9947-2014-06147-3), *Reflection group presentations arising from cluster algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Constant Initial-Wall Crossing and Bounded-`n_k` Property

`PaperLib.Algebra.ClusterScattering.BoundedDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/BoundedDegree.lean) · 26 public theorems · 3 definitions · 1,442 lines

For a canonical consistent formal cluster scattering diagram `D = canonicalDiagram hB₀ hU L` associated to a unimodular skew-symmetrizable matrix `(B₀, d)` and any mutation index `k : I`, this module establishes two key structural properties:

1. **Constant initial-wall crossing across `e_k^⊥`** (`diagram_initWall_eq`): Via the algebra restriction `restrictEkAlgHom` to the `e_k`-ray, across *every* adjacent pair `Adjacent (primVecs I L) d (Pi.single k 1) σ₁ σ₂` (`1 ≤ L`), the wall-crossing element equals `initWallElem hB₀ hU L k`. Moreover `D.eval σ₁ ≠ D.eval σ₂` whenever `σ₁, σ₂` lie on opposite sides of `e_k^⊥`.
2. **Bounded-`n_k` theorem** (`canonicalDiagram_mem_boundedPos`, `canonicalDiagram_mem_boundedNeg`): For every `L ≥ 1`:
- On `H_{e_k}^+`, `D.eval σ ∈ boundedPosSubgroup hB₀ hU k`, and every wall `a ≠ e_k` failing `boundedPosPred B₀ k a` has trivial crossing (`1`) in `H_{e_k}^+`.
- On `H_{e_k}^-`, `(initWallElem hB₀ hU L k)⁻¹ * D.eval σ ∈ boundedNegSubgroup hB₀ hU k`, and every wall `a ≠ e_k` failing `boundedNegPred B₀ k a` has trivial crossing (`1`) in `H_{e_k}^-`.

**Main declarations**

- `TauCeti.restrictEkAlgHom`, `TauCeti.restrictEkLie`, `TauCeti.restrictEkHom`, `TauCeti.logMap_restrictEkHom`, `TauCeti.restrictEkHom_eq_self_of_mem_raySubgroup_single`, `TauCeti.restrictEkHom_eq_one_of_mem_raySubgroup_ne`, `TauCeti.restrictEkHom_eval_eq_of_same_sign`, `TauCeti.restrictEkHom_eval_pos`, `TauCeti.restrictEkHom_eval_neg`: projection onto the `e_k`-ray subalgebra, Lie subalgebra, and scattering subgroup.
- `TauCeti.diagram_initWall_eq`, `TauCeti.diagram_eval_ne_of_ek_sign_ne`: constant initial-wall crossing `initWallElem hB₀ hU L k` across `e_k^⊥` and chamber separation across `e_k^⊥`.
- `TauCeti.exists_adjacent_posChamber_single`, `TauCeti.boundedPosPred_smul_iff`, `TauCeti.boundedNegPred_smul_iff`, `TauCeti.raySubgroup_le_boundedPosSubgroup`, `TauCeti.raySubgroup_le_boundedNegSubgroup`, `TauCeti.eq_one_of_mem_ray_and_boundedPos`, `TauCeti.eq_one_of_mem_ray_and_boundedNeg`, `TauCeti.liftSection_mem_boundedPosSubgroup`, `TauCeti.liftSection_mem_boundedNegSubgroup`: bounded-coordinate scaling and subgroup helpers.
- `TauCeti.canonicalDiagram_bounded_pair`, `TauCeti.canonicalDiagram_mem_boundedPos`, `TauCeti.canonicalDiagram_mem_boundedNeg`, `TauCeti.canonicalDiagram_wall_eq_one_of_not_boundedPos`, `TauCeti.canonicalDiagram_wall_eq_one_of_not_boundedNeg`: bounded-`n_k` half-space invariants and vanishing of non-bounded wall crossings.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*


### Cartan Counterparts, Weyl Reflections, and Kac's Real-Root Sign Coherence

`PaperLib.Algebra.ClusterScattering.CartanWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/CartanWeyl.lean) · 63 public theorems · 12 definitions · 969 lines

This module develops the Cartan-matrix, Weyl-group, and real-root foundations bridging skew-symmetrizable cluster exchange matrices to Kac–Moody root systems:

1. **Barot–Geiss–Zelevinsky Cartan counterparts (`cartanCounterpart`)**: associates to any square integer matrix $B$ the matrix $A(B)$ with diagonal entries $2$ and off-diagonal entries $-|B_{i,j}|$, and bridges skew-symmetrizable exchange matrices (`Matrix.IsSkewSymmetrizer`) to symmetrizable generalized Cartan data (`TauCeti.SymmetrizableDatum`).
2. **Cartan bilinear forms, Weyl reflections, and real-root orbits**: defines the symmetrized bilinear form `cartanBilinForm`, simple root reflections `simpleRootReflection` and Weyl group `cartanWeylGroup` via `Matrix.columnReflection`, real roots (`IsCartanRealRootOf`, `IsCartanRealRoot`), Weyl invariance of the bilinear form, divisibility of real-root pairings, and reflections in arbitrary real roots.
3. **Kac's real-root sign coherence and positive real-root stability**: proves Kac's theorem (`nonneg_or_nonpos_of_isCartanRealRoot`) that every real root of an arbitrary generalized Cartan matrix has either all nonnegative or all nonpositive coordinates, together with stability of positive real roots distinct from $e_k$ under the simple reflection $s_k$ (`simpleRootReflection_nonneg_of_isCartanRealRoot_of_ne_single`).

**Main declarations**

- `TauCeti.cartanCounterpart`, `Matrix.IsSkewSymmetrizer.symmetrizes_cartanCounterpart`, `Matrix.IsSkewSymmetrizer.cartanCounterpart_eq_zero_iff`, `Matrix.IsSkewSymmetrizer.toSymmetrizableDatum`: Barot–Geiss–Zelevinsky Cartan counterpart and bridge to `TauCeti.SymmetrizableDatum`.
- `TauCeti.cartanBilinForm`, `TauCeti.simpleRootReflection`, `TauCeti.cartanWeylGroup`, `TauCeti.cartanBilinForm_simpleRootReflection`, `TauCeti.cartanBilinForm_weylGroup`: symmetrized Cartan bilinear form, simple reflections, Weyl group, and Weyl invariance.
- `TauCeti.IsCartanRealRootOf`, `TauCeti.IsCartanRealRoot`, `TauCeti.cartanBilinForm_self_of_isCartanRealRootOf`, `TauCeti.dvd_cartanBilinForm_of_isCartanRealRootOf`, `TauCeti.ne_zero_of_isCartanRealRoot`, `TauCeti.rootReflection_mem_cartanWeylGroup`: real roots of generalized Cartan matrices and reflections in arbitrary real roots.
- `TauCeti.nonneg_or_nonpos_of_isCartanRealRoot`, `TauCeti.pos_or_neg_of_isCartanRealRoot`, `TauCeti.simpleRootReflection_nonneg_of_isCartanRealRoot_of_ne_single`: Kac's sign-coherence theorem and action of simple reflections on positive real roots.
- `TauCeti.exists_nontrivial_pos_isCartanRealRoot`, `TauCeti.exists_nontrivial_not_isCartanRealRoot`: nontrivial positive and separation witnesses for real roots on `Fin 2`.

**Sources**: [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*; [Barot, Geiss & Zelevinsky 2006](https://doi.org/10.1112/s0024610706022769), *Cluster algebras of finite type and positive symmetrizable matrices*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Cone Coboundary Theorem via 1-Parameter Rational Sweep

`PaperLib.Algebra.ClusterScattering.ChamberCoboundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ChamberCoboundary.lean) · 13 public theorems · 2 definitions · 1,380 lines

This module proves the **Cone Coboundary Theorem** (`exists_coboundary_on_cone`): any antisymmetric 1-cochain `ω : Chamber A d → Chamber A d → ℚ` on a finite hyperplane arrangement satisfying the local `VertexCocycle` vanishing condition around every cone point is an exact coboundary `φ σ₂ - φ σ₁ = ω σ₁ σ₂` on `InCone A d C`.

**Main declarations**

- `TauCeti.VertexCocycle`, `TauCeti.pathSum_eq_of_vertexCocycle`
- `TauCeti.segSubWalk`, `TauCeti.pathWalls_segSubWalk`, `TauCeti.pathSum_segSubWalk_full`, `TauCeti.pathSum_segSubWalk_split`
- `TauCeti.triangle_pathSum_eq`, `TauCeti.exists_coboundary_on_cone`

**Sources**: [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Stanley 2007](https://doi.org/10.1090/pcms/013/08), *An introduction to hyperplane arrangements*


### Cluster Cones, Facets, and Piecewise-Linear $c$-Vector Mutation

`PaperLib.Algebra.ClusterScattering.ClusterCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ClusterCone.lean) · 28 public theorems · 6 definitions · 1,049 lines

We define the open cluster cones `clusterCone d B₀ w` and facets `clusterFacet d B₀ w i` associated to a mutation word `w`, establish their nonemptiness and boundary sign properties, provide mutation-invariance transport wrappers for `canonicalDiagram`, and prove the piecewise-linear transformation law `cMatrix_cons_eq_mutPrimal` relating $c$-vectors along `k :: u` to those along `u` for the mutated exchange matrix `squareMatrixMutation B₀ k`.

**Main declarations**

- `TauCeti.ratRow`, `TauCeti.clusterCone`, `TauCeti.clusterFacet`, `TauCeti.absVec`
- `TauCeti.clusterCone_nonempty`, `TauCeti.clusterFacet_nonempty`, `TauCeti.isPrimVec_absVec_cMatrix`, `TauCeti.cVec_eq_sign_smul_absVec`, `TauCeti.dotQ_absVec_eq_zero_iff`, `TauCeti.absVec_eq_single_iff`
- `TauCeti.facet_ek_sign_of_cone_ek_sign`, `TauCeti.exists_ek_sign_of_cone_const`
- `TauCeti.canonicalDiagram_eval_eq_of_mut_neg_eq`, `TauCeti.canonicalDiagram_eval_eq_of_mut_pos_eq`, `TauCeti.logMap_crossing_of_mut_neg`, `TauCeti.logMap_crossing_of_mut_pos`, `TauCeti.logMap_initWall_coeff_single_ne_zero`
- `TauCeti.mutPrimalByBool`, `TauCeti.cMatrix_cons_eq_mutPrimal`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


### Seven's Companion $\varepsilon$-Mutation and Signed Companion Mutation Families

`PaperLib.Algebra.ClusterScattering.CompanionMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/CompanionMutation.lean) · 19 public theorems · 5 definitions · 611 lines

This module develops Seven's companion $\varepsilon$-mutation, proves that canonical real-root `Y`-seed companions evolve by companion $\varepsilon$-mutation along every mutation step, and establishes the arrow-sign exclusion and triangle sign identity for signed companion mutation families on top of `PaperLib.Algebra.ClusterScattering.RealRootPattern`:

1. **Seven's companion $\varepsilon$-mutation**: defines `companionMutation` together with its diagonal, pivot-row, pivot-column, and off-pivot evaluation lemmas.
2. **Root-reflection step and companion $\varepsilon$-mutation for real-root `Y`-seeds**: establishes `cMatrix_append_singleton_eq_sub_smul_of_ne_of_isRealRootYSeedAt` and `canonicalYSeedCompanion_append_singleton_of_isRealRootYSeedAt`.
3. **Sign-compatible tuples and signed companion mutation families**: defines `IsSignCompatibleWithSigns`, proves the arrow-sign exclusion lemmas `IsSignCompatibleWithSigns.pos_iff_of_hasDiagramArrow` and `IsSignCompatibleWithSigns.not_both_pos_of_two_arrows`, introduces `IsSignedCompanionMutationFamily` and `IsReachableYSeedCompanionPair`, proves that every real-root `Y`-seed pattern yields a signed companion mutation family (`HasRealRootYSeedPattern.isSignedCompanionMutationFamily`), and deduces the family-level two-arrow sign exclusion (`IsSignedCompanionMutationFamily.not_both_pos_of_two_arrows`) and triangle sign identity (`IsSignedCompanionMutationFamily.triangle_sign_identity`).
4. **Nontrivial positive and negative witnesses**: constructs explicit type-$B_2$ positive and negative witnesses on `Fin 2`.

**Main declarations**

- `PaperLib.Algebra.ClusterScattering.companionMutation`, `PaperLib.Algebra.ClusterScattering.companionMutation_apply`, `PaperLib.Algebra.ClusterScattering.companionMutation_apply_self`, `PaperLib.Algebra.ClusterScattering.companionMutation_apply_row_of_ne`, `PaperLib.Algebra.ClusterScattering.companionMutation_apply_col_of_ne`, `PaperLib.Algebra.ClusterScattering.companionMutation_apply_of_ne`
- `cMatrix_append_singleton_eq_sub_smul_of_ne_of_isRealRootYSeedAt`, `canonicalYSeedCompanion_append_singleton_of_isRealRootYSeedAt` (in `PaperLib.Algebra.ClusterScattering`)
- `PaperLib.Algebra.ClusterScattering.IsSignCompatibleWithSigns`, `PaperLib.Algebra.ClusterScattering.isSignCompatibleWithSigns_iff`, `PaperLib.Algebra.ClusterScattering.IsSignCompatibleCompanion.isSignCompatibleWithSigns`, `PaperLib.Algebra.ClusterScattering.IsSignCompatibleWithSigns.pos_iff_of_hasDiagramArrow`, `PaperLib.Algebra.ClusterScattering.IsSignCompatibleWithSigns.not_both_pos_of_two_arrows`
- `PaperLib.Algebra.ClusterScattering.IsSignedCompanionMutationFamily`, `PaperLib.Algebra.ClusterScattering.IsReachableYSeedCompanionPair`, `PaperLib.Algebra.ClusterScattering.isReachableYSeedCompanionPair_iff`, `PaperLib.Algebra.ClusterScattering.isReachableYSeedCompanionPair_word`, `PaperLib.Algebra.ClusterScattering.HasRealRootYSeedPattern.isSignedCompanionMutationFamily`, `PaperLib.Algebra.ClusterScattering.IsSignedCompanionMutationFamily.not_both_pos_of_two_arrows`, `PaperLib.Algebra.ClusterScattering.IsSignedCompanionMutationFamily.not_both_pos_of_mul_pos`, `PaperLib.Algebra.ClusterScattering.IsSignedCompanionMutationFamily.triangle_sign_identity`
- `PaperLib.Algebra.ClusterScattering.exists_nontrivial_isSignedCompanionMutationFamily_fin_two`, `PaperLib.Algebra.ClusterScattering.exists_not_isSignedCompanionMutationFamily_fin_two`

**Sources**: [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Seven 2010](https://doi.org/10.1090/s0002-9947-2010-05255-9), *Cluster algebras and semipositive symmetrizable matrices*; [Barot, Geiss & Zelevinsky 2006](https://doi.org/10.1112/s0024610706022769), *Cluster algebras of finite type and positive symmetrizable matrices*; [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Extended Consequences of GHKK Sign Coherence and the Reading–Speyer Theorem

`PaperLib.Algebra.ClusterScattering.Consequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/Consequences.lean) · 41 public theorems · 0 definitions · 520 lines

This module derives additional consequences under standard Lean axioms of the Gross–Hacking–Keel–Kontsevich sign-coherence theorem (`grossHackingKeelKontsevich_signCoherence`) and the Reading–Speyer acyclic real-root theorem (`readingSpeyer_acyclicRealRoot`), combining them with Seven's admissible-cut, companion $\varepsilon$-mutation, sign-flip uniqueness, and non-skew-symmetric rank-$4$ obstruction theory from `SevenCompanion`:

1. **Additional Gross–Hacking–Keel–Kontsevich sign-coherence corollaries**: transpose sign coherence via the dual skew-symmetrizer $d'_i = \prod_{k \ne i} d_k$; explicit skew-symmetric (`B₀ᵀ = -B₀`) specializations for framed sign coherence, tropical–framed alignment, determinant `(-1) ^ w.length` and `±1`, unimodularity, `ℤ`-linear independence, `ℤ`-span, row nonvanishing, and sign-coherent step sequences; and strict sign flip of the pivot `c`-vector under single-step mutation.
2. **Reading–Speyer and Seven companion corollaries for acyclic exchange matrices**: explicit Weyl orbit witnesses, quasi-Cartan companion and Kac–Moody root-reflection updates, companion $\varepsilon$-mutation and signed companion mutation families, admissible positive companion cuts, chordless directed path and oriented/non-oriented chordless cycle positive-entry counts, Barot–Geiss–Zelevinsky / Seven sign-flip uniqueness and characterizations of admissible companions, transpose real-root and sign-coherence transfer, unimodularity, green/red step sequences, tropical `Y`-seed involutivity and cancellation, admissible-cut existence for mutation-acyclic matrices, and mutation-acyclicity obstruction for Seven's non-skew-symmetric rank-$4$ matrix `sevenNonSkewSymmMatrix`.

**Main declarations**

- `TauCeti.hasSignCoherentYSeedPattern_transpose_of_isSkewSymmetrizer`, `TauCeti.isSignCoherentExtended_principalExtendedAtWord_transpose_of_isSkewSymmetrizer`, `TauCeti.isSignCoherentExtended_of_skewSymmetric`, `TauCeti.framedCMatrix_principalExtendedAtWord_eq_cMatrix_of_skewSymmetric`, `TauCeti.det_framedCMatrix_principalExtendedAtWord_of_skewSymmetric`, `TauCeti.det_framedCMatrix_eq_one_or_neg_one_of_skewSymmetric`, `TauCeti.isUnit_det_framedCMatrix_of_skewSymmetric`, `TauCeti.linearIndependent_framedCMatrix_of_skewSymmetric`, `TauCeti.span_framedCMatrix_eq_top_of_skewSymmetric`, `TauCeti.framedCMatrix_ne_zero_of_skewSymmetric`, `TauCeti.isSignCoherentStepSeq_of_skewSymmetric`, `TauCeti.cVectorSign_cMatrix_append_singleton_same_of_isSkewSymmetrizer`: extended consequences under standard Lean axioms of `grossHackingKeelKontsevich_signCoherence`.
- `TauCeti.exists_weylGroup_apply_simpleRoot_of_isAcyclicDiagram`, `TauCeti.isQuasiCartanCompanion_canonicalYSeedCompanion_of_isAcyclicDiagram`, `TauCeti.exists_rootReflection_cMatrix_append_singleton_of_isAcyclicDiagram`, `TauCeti.cMatrix_append_singleton_eq_sub_smul_of_ne_of_isAcyclicDiagram`, `TauCeti.canonicalYSeedCompanion_append_singleton_of_isAcyclicDiagram`, `TauCeti.isSignedCompanionMutationFamily_reachable_of_isAcyclicDiagram`, `TauCeti.isAdmissibleCut_companionPosCut_of_isAcyclicDiagram`, `TauCeti.companionPathPosCount_le_one_of_isAcyclicDiagram`, `TauCeti.companionCyclePosCount_eq_one_of_isAcyclicDiagram`, `TauCeti.even_companionCyclePosCount_of_isAcyclicDiagram`, `TauCeti.exists_companionTupleSignFlip_eq_of_isAcyclicDiagram`, `TauCeti.exists_companionSignFlipSeq_eq_of_isAcyclicDiagram`, `TauCeti.isAdmissibleQuasiCartanCompanion_iff_exists_companionTupleSignFlip_of_isAcyclic`, `TauCeti.isAdmissibleQuasiCartanCompanion_iff_exists_companionSignFlipSeq_of_isAcyclic`, `TauCeti.hasRealRootYSeedPattern_transpose_of_isAcyclicDiagram`, `TauCeti.hasSignCoherentYSeedPattern_transpose_of_isAcyclicDiagram`, `TauCeti.isSignCoherentExtended_transpose_of_isAcyclicDiagram`, `TauCeti.det_framedCMatrix_eq_one_or_neg_one_of_isAcyclicDiagram`, `TauCeti.isUnit_det_framedCMatrix_of_isAcyclicDiagram`, `TauCeti.framedCMatrix_ne_zero_of_isAcyclicDiagram`, `TauCeti.isGreenDirection_or_isRedDirection_of_isAcyclicDiagram`, `TauCeti.isSignCoherentStepSeq_of_isAcyclicDiagram`, `TauCeti.mutate_mutate_ySeedAtWord_of_isAcyclicDiagram`, `TauCeti.ySeedAtWord_append_cons_cons_of_isAcyclicDiagram`, `TauCeti.ySeedAtWord_append_reverse_of_isAcyclicDiagram`, `TauCeti.exists_isAdmissibleCut_of_mutationAcyclic`, `TauCeti.matrixAtWord_ne_sevenNonSkewSymmMatrix_of_isAcyclicDiagram`, `TauCeti.not_isAcyclicDiagram_matrixAtWord_sevenNonSkewSymmMatrix`, `TauCeti.not_exists_acyclic_mutation_equiv_sevenNonSkewSymmMatrix`: extended consequences under standard Lean axioms of `readingSpeyer_acyclicRealRoot`.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


### Formal Power Series BCH Closure in `TruncOp1`

`PaperLib.Algebra.ClusterScattering.FormalSeriesBch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/FormalSeriesBch.lean) · 1 public theorems · 4 definitions · 1,117 lines

This module develops noncommutative formal power series `FpsOp B₀ L` with coefficients in the truncated nilpotent operator algebra `TruncOp1 B₀ L`, proves the formal Duhamel derivative identity for `exp(Z(t))`, and deduces the Baker–Campbell–Hausdorff closure theorem `truncOp1_bch_mem`: if `imgL ⊆ TruncOp1 B₀ L` is a `ℚ`-submodule closed under commutator `U * V - V * U`, and `A, B ∈ imgL` vanish at exponent `0`, then `TruncOp1.log (TruncOp1.exp A * TruncOp1.exp B) ∈ imgL`.

**Main declarations**

- `TauCeti.truncOp1_bch_mem`: Baker–Campbell–Hausdorff closure for commutator-closed `ℚ`-submodules of `TruncOp1 B₀ L` on elements vanishing at exponent `0`.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Principal Framed Matrices, Green Sequences, and Tropical Alignment

`PaperLib.Algebra.ClusterScattering.FramedMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/FramedMatrix.lean) · 101 public theorems · 14 definitions · 980 lines

This module formalizes principal framed extended exchange matrices, green and red mutation directions, sign-coherent and green step sequences, Fomin–Zelevinsky alignment with tropical $Y$-seeds, and sharpness counterexamples on top of `PaperLib.Algebra.ClusterScattering.TropicalSeed`.

**Main declarations**

- `TauCeti.framedCMatrix`, `TauCeti.framedCMatrix_matrixMutation_apply_same`, `TauCeti.framedCMatrix_matrixMutation_apply_of_ne`
- `TauCeti.IsGreenDirection`, `TauCeti.IsRedDirection`, `TauCeti.IsSignCoherentExtended`
- `TauCeti.extendedMatrixAtWord`, `TauCeti.submatrix_inl_extendedMatrixAtWord`, `TauCeti.principalExtendedMatrix`, `TauCeti.ExchangeMatrix.principalExtension`, `TauCeti.principalExtendedAtWord`, `TauCeti.principalExtendedAtWord_eq_extendedMatrixAtWord`, `TauCeti.submatrix_inl_principalExtendedAtWord`
- `TauCeti.IsSignCoherentExtendedStepSeq`, `TauCeti.IsGreenExtendedStepSeq`, `TauCeti.IsSignCoherentStepSeq`, `TauCeti.IsGreenStepSeq`, `TauCeti.isSignCoherentStepSeq_iff_extended`, `TauCeti.isGreenStepSeq_iff_extended`, `TauCeti.isSignCoherentStepSeq_of_forall_isSignCoherentExtended`, `TauCeti.det_framedCMatrix_matrixMutation_of_green_or_red`, `TauCeti.det_framedCMatrix_of_isSignCoherentExtendedStepSeq`, `TauCeti.det_framedCMatrix_of_isGreenExtendedStepSeq`, `TauCeti.det_framedCMatrix_of_isSignCoherentStepSeq`, `TauCeti.det_framedCMatrix_eq_one_or_neg_one_of_isSignCoherentStepSeq`, `TauCeti.det_framedCMatrix_of_isGreenStepSeq`, `TauCeti.det_framedCMatrix_eq_one_or_neg_one_of_isGreenStepSeq`, `TauCeti.signCoherentFramedCMatrixLinearEquiv`, `TauCeti.greenFramedCMatrixLinearEquiv`, `TauCeti.framedCMatrix_principalExtendedAtWord_eq_cMatrix`, `TauCeti.hasSignCoherentYSeedPattern_iff_forall_isSignCoherentExtended`, `TauCeti.framedCMatrix_principalExtendedAtWord_eq_cMatrix_of_forall_isSignCoherentExtended`, `TauCeti.det_framedCMatrix_of_forall_isSignCoherentExtended`, `TauCeti.det_framedCMatrix_eq_one_or_neg_one_of_forall_isSignCoherentExtended`, `TauCeti.isUnit_det_framedCMatrix_of_forall_isSignCoherentExtended`, `TauCeti.framedCMatrix_ne_zero_of_isSignCoherentStepSeq`, `TauCeti.framedCMatrix_ne_zero_of_isGreenStepSeq`, `TauCeti.linearIndependent_framedCMatrix_of_forall_isSignCoherentExtended`, `TauCeti.span_framedCMatrix_eq_top_of_forall_isSignCoherentExtended`, `TauCeti.framedCMatrix_ne_zero_of_forall_isSignCoherentExtended`
- `TauCeti.exists_nontrivial_skewSymmetric_isGreenStepSeq_fin_two`, `TauCeti.exists_det_framedCMatrix_matrixMutation_eq_neg_two_fin_two`, `TauCeti.isSignCoherentStepSeq_nonSkewSymmetrizablePairMatrix`, `TauCeti.framedCMatrix_principalExtendedAtWord_nonSkewSymmetrizablePairMatrix`, `TauCeti.not_isSignCoherentExtended_nonSkewSymmetrizablePairMatrix`, `TauCeti.exists_not_isSignCoherentExtended_principalExtendedAtWord`

**Sources**: [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Brüstle, Dupont & Pérotin 2013](https://doi.org/10.1093/imrn/rnt075), *On Maximal Green Sequences*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Keller 2011](https://doi.org/10.4171/101-1/3), *On cluster theory and quantum dilogarithm identities*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*


### Hyperplane Arrangements, Chambers, and Generic Segment Walks over `ℚ`

`PaperLib.Algebra.ClusterScattering.HyperplaneChamber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/HyperplaneChamber.lean) · 79 public theorems · 24 definitions · 1,467 lines

Flags: 1 formalization caveat

This module develops the pure-`ℚ` hyperplane arrangement geometry needed for the formal cluster scattering diagram:

1. Primitive nonzero exponent vectors `primVecs I L`, unique primitive factorization, and non-proportionality of distinct primitive vectors.
2. Realizable sign vectors `Chamber A d`, open convex cones `ConeCond` / `InCone`, wall adjacency `Adjacent` / `AdjacentSymm`, and rational hyperplane avoidance / small perturbations.
3. Chamber walks `ChamberPath A d C σ₁ σ₂`, generic straight-line walks `walkSeg` / `segPath`, cone connectedness (`exists_chamberPath_inCone`), and nontrivial chamber witnesses.

**Main declarations**

- `TauCeti.toRatVec`, `TauCeti.dotQ`, `TauCeti.IsPrimVec`, `TauCeti.primVecs`, `TauCeti.exists_primVec_of_ne_zero`, `TauCeti.primVec_unique`, `TauCeti.primVec_not_parallel`, `TauCeti.primVec_linear_comb_ne_zero`: primitive exponent vectors and linear independence.
- `TauCeti.Chamber`, `TauCeti.InChamber`, `TauCeti.chamberOfPoint`, `TauCeti.restrictChamber`, `TauCeti.posChamber`, `TauCeti.Adjacent`, `TauCeti.AdjacentSymm`, `TauCeti.ConeCond`, `TauCeti.InCone`: realizable chambers, wall adjacency, and open convex cones.
- `TauCeti.exists_wall_point_of_adjacent`, `TauCeti.exists_adjacent_of_wall_point`, `TauCeti.exists_avoid_linear_subspace`, `TauCeti.exists_avoid_linear`, `TauCeti.exists_small_perturb`: wall-point straddling and rational hyperplane avoidance.
- `TauCeti.ChamberPath`, `TauCeti.pathWalls`, `TauCeti.pathSum`, `TauCeti.pathProd`, `TauCeti.ChamberPath.append`, `TauCeti.ChamberPath.reverse`, `TauCeti.SegGeneric`, `TauCeti.crossTime`, `TauCeti.walkSeg`, `TauCeti.segWalls`, `TauCeti.segPath`, `TauCeti.exists_segGeneric_perturb_finset`, `TauCeti.exists_chamberPath_inCone`: chamber walks, generic segment galleries, and open-cone connectivity.
- `TauCeti.Chamber.nontrivial_of_nonempty`: non-vacuity witness showing `Chamber A d` is nontrivial when `A` contains a nonzero vector and `∀ i, 0 < d i`.

**Sources**: [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Stanley 2007](https://doi.org/10.1090/pcms/013/08), *An introduction to hyperplane arrangements*; [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Initial Wall Automorphisms, Adjoint Action, Bounded-Coordinate Subgroups, and Slice Uniqueness

`PaperLib.Algebra.ClusterScattering.InitialWall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/InitialWall.lean) · 47 public theorems · 9 definitions · 1,437 lines

This module develops the explicit algebra of the initial wall-crossing automorphisms `initWallElem hB₀ hU L k = expMap hB₀ hU (initWallLie d L k)` in the truncated scattering group `ScatteringGroup B₀ d L`:

1. Explicit binomial action formulas for `initWallElem` and its inverse (`descBinom (±m k) (n k)`).
2. Explicit adjoint action `g_k * lieOp X * g_k⁻¹` and `g_k⁻¹ * lieOp X * g_k` via Chu–Vandermonde.
3. The bounded-coordinate subgroups `boundedPosSubgroup` (`n k ≤ ∑ j, (B₀ k j)⁻ * n j`) and `boundedNegSubgroup` (`n k ≤ ∑ j, (B₀ k j)⁺ * n j`), together with finite-polynomial conjugation closure under `g_k⁻¹ * · * g_k` and `g_k * · * g_k⁻¹` on the appropriate sign half-spaces.
4. Slice uniqueness (`eq_of_eq_on_slice`): two elements of `ScatteringGroup B₀ d L` that agree on two consecutive slices `{m | m k = a}` and `{m | m k = a + 1}` are equal.

**Main declarations**

- `TauCeti.expDeg_smul_single`, `TauCeti.toIntVec_smul_single`, `TauCeti.pStar_smul_single_apply`, `TauCeti.pStar_smul_single_self`, `TauCeti.pStar_sub_smul_single_self`, `TauCeti.smul_single_le_iff`, `TauCeti.sum_boxFinset_single_left`, `TauCeti.sum_boxFinset_single_right`: coordinate-ray and box-sum collapse lemmas.
- `TauCeti.initWallLie`, `TauCeti.initWallElem`, `TauCeti.logMap_initWallElem`, `TauCeti.initWallElem_mem_raySubgroup`, `TauCeti.initWallElem_ne_one`, `TauCeti.truncHom_initWallElem`, `TauCeti.initWallElem_apply`, `TauCeti.initWallElem_inv_apply`, `TauCeti.initWallElem_mul_apply`, `TauCeti.mul_initWallElem_apply`: initial wall generators, scattering elements, and explicit descending-binomial action formulas.
- `TauCeti.adInitWallLie`, `TauCeti.logMap_conj_initWallElem`, `TauCeti.logMap_conj_initWallElem_inv`: explicit Lie-algebra adjoint action of initial walls.
- `TauCeti.boundedPosPred`, `TauCeti.boundedNegPred`, `TauCeti.boundedPosSubgroup`, `TauCeti.boundedNegSubgroup`, `TauCeti.conj_initWallElem_inv_mem_boundedNeg`, `TauCeti.conj_initWallElem_mem_boundedPos`: bounded-coordinate subgroups and conjugation closure.
- `TauCeti.exists_ne_zero_boundedPosPred`, `TauCeti.exists_not_boundedPosPred`, `TauCeti.exists_ne_zero_boundedNegPred`, `TauCeti.exists_not_boundedNegPred`, `TauCeti.exists_ne_one_mem_boundedPosSubgroup`, `TauCeti.initWallElem_notMem_boundedPosSubgroup`, `TauCeti.exists_ne_one_mem_boundedNegSubgroup`, `TauCeti.initWallElem_notMem_boundedNegSubgroup`, `TauCeti.exists_boundedNegPred_not_boundedPosPred_fin_two`: non-vacuity and separation witnesses.
- `TauCeti.op_apply_zero_right`, `TauCeti.eq_of_eq_on_slice`: `z^0 = 1` invariance and two-slice uniqueness in `ScatteringGroup B₀ d L`.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*


### Algebraic Mutation Homomorphisms and Conjugation Identity

`PaperLib.Algebra.ClusterScattering.MutationHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/MutationHom.lean) · 31 public theorems · 12 definitions · 1,426 lines

Flags: 2 formalization caveats

Given a unimodular skew-symmetrizable matrix `B₀ : Matrix I I ℤ` (`hB₀ : B₀.IsSkewSymmetrizer d`, `hU : IsUnit B₀.det`), a mutation index `k : I`, and `B' = squareMatrixMutation B₀ k`, this module constructs the two piecewise-linear group homomorphisms linking the bounded-`n_k` subgroups of `ScatteringGroup B₀ d (mutScale B₀ k * L')` to `ScatteringGroup B' d L'`:

- `mutGroupPos hB₀ hU k L' : boundedPosSubgroup hB₀ hU k →* ScatteringGroup B' d L'`
- `mutGroupNeg hB₀ hU k L' : boundedNegSubgroup hB₀ hU k →* ScatteringGroup B' d L'`

**Main declarations**

- `TauCeti.instDecidableBoundedPosPred`, `TauCeti.instDecidableBoundedNegPred`: decidability instances for `boundedPosPred` and `boundedNegPred`.
- `TauCeti.mutScale`, `TauCeti.one_le_mutScale`, `TauCeti.le_mutScale_mul`, `TauCeti.natMutPos`, `TauCeti.natMutNeg`, `TauCeti.boundedNegPred_mutation`, `TauCeti.boundedPosPred_mutation`, `TauCeti.toIntVec_natMutPos`, `TauCeti.toIntVec_natMutNeg`, `TauCeti.natMutPos_boundedPosPred`, `TauCeti.natMutNeg_boundedNegPred`, `TauCeti.natMutPos_involutive`, `TauCeti.natMutNeg_involutive`, `TauCeti.natMutPos_zero`, `TauCeti.natMutNeg_zero`, `TauCeti.natMutPos_add`, `TauCeti.natMutNeg_add`, `TauCeti.natMutPos_smul`, `TauCeti.natMutNeg_smul`, `TauCeti.natMutPos_isPrimVec`, `TauCeti.natMutNeg_isPrimVec`, `TauCeti.expDeg_natMutPos_le`, `TauCeti.expDeg_natMutNeg_le`, `TauCeti.dotQ_natMutPos`, `TauCeti.dotQ_natMutNeg`: nonnegative primal mutation maps, scaling, and dual pairing identities.
- `TauCeti.boundedPosSubalg`, `TauCeti.boundedNegSubalg`, `TauCeti.mutOpPosAlgHom`, `TauCeti.mutOpNegAlgHom`, `TauCeti.mutLiePos`, `TauCeti.mutLieNeg`: bounded-coordinate subalgebras, operator algebra homomorphisms, and Lie-algebra mutation maps.
- `TauCeti.mutGroupPos`, `TauCeti.mutGroupNeg`, `TauCeti.logMap_mutGroupPos`, `TauCeti.logMap_mutGroupNeg`, `TauCeti.mutGroupPos_mem_raySubgroup`, `TauCeti.mutGroupNeg_mem_raySubgroup`, `TauCeti.mutGroupPos_eq_one_of_gt`, `TauCeti.mutGroupNeg_eq_one_of_gt`, `TauCeti.mutGroup_conj_eq`: piecewise-linear mutation group homomorphisms, ray-subgroup transport, and the exact conjugation identity across `e_k^⊥`.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*


### Mutation Invariance of the Canonical Cluster Scattering Diagram

`PaperLib.Algebra.ClusterScattering.MutationInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/MutationInvariance.lean) · 2 public theorems · 1 definitions · 1,268 lines

We show that `mutatedEval` defines a consistent scattering diagram for `B' = squareMatrixMutation B₀ k` at degree `L'`, hence equals `canonicalDiagram hB' hU' L'` by uniqueness.

**Main declarations**

- `TauCeti.canonicalDiagram_mut_pos`: evaluation of `canonicalDiagram hB' hU' L'` on chambers in `H_{e_k}^+(B')` via `mutGroupNeg` and `mutDualNegQ`.
- `TauCeti.canonicalDiagram_mut_neg`: evaluation of `canonicalDiagram hB' hU' L'` on chambers in `H_{e_k}^-(B')` via `mutGroupPos` and `mutDualPosQ`.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*


### Pullback Construction for Mutation of the Canonical Scattering Diagram

`PaperLib.Algebra.ClusterScattering.MutationPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/MutationPullback.lean) · 36 public theorems · 2 definitions · 1,147 lines

We define the mutated chamber evaluation `mutatedEval` by pulling back chambers along the piecewise-linear dual maps `mutDualNegQ` / `mutDualPosQ` and transporting group elements via `mutGroupNeg` / `mutGroupPos`, together with wall-perturbation and sub-chamber independence lemmas.

**Main declarations**

- `TauCeti.weightedDotQ_toRatVec`, `TauCeti.exists_inChamber_of_chamber`, `TauCeti.chamberPath_start_inCone`: chamber interior and cone-path helpers.
- `TauCeti.dotQ_single_mutDualNegQ`, `TauCeti.dotQ_single_mutDualPosQ`, `TauCeti.mutDualNegQ_eq_self_of_zero`, `TauCeti.mutDualPosQ_eq_self_of_zero`, `TauCeti.mutDualNegQ_neg`, `TauCeti.mutDualPosQ_neg`, `TauCeti.weightedDotQ_mutPrimalNeg_nat`, `TauCeti.weightedDotQ_mutPrimalPos_nat`, `TauCeti.mutPrimalNeg_rat_ne_zero`, `TauCeti.mutPrimalPos_rat_ne_zero`, `TauCeti.not_boundedNegPred_single`, `TauCeti.not_boundedPosPred_single`, `TauCeti.exists_ne_coord_pos_of_isPrimVec_ne_single`, `TauCeti.toRatVec_ne_smul_of_prim`, `TauCeti.mutPrimalNeg_rat_ne_smul`, `TauCeti.mutPrimalPos_rat_ne_smul`: linear, primal/dual, and non-collinearity helpers for mutation pullbacks.
- `TauCeti.exists_wall_point_avoiding`, `TauCeti.exists_wall_point_avoiding_pos`, `TauCeti.exists_wall_straddle`: rational wall-perturbation and wall-straddling lemmas.
- `TauCeti.mutDualNegQ_neg_pStarQ`, `TauCeti.mutDualPosQ_neg_pStarQ`, `TauCeti.boundedNegPred_single_of_nonpos`, `TauCeti.boundedPosPred_single_of_nonneg`, `TauCeti.mutGroupNeg_initWallElem`, `TauCeti.mutGroupPos_initWallElem`: incoming-ray and initial-wall transport under `mutDualNegQ` / `mutDualPosQ` and `mutGroupNeg` / `mutGroupPos`.
- `TauCeti.exists_pullback_neg`, `TauCeti.exists_pullback_pos`, `TauCeti.pullback_neg_sign_ek`, `TauCeti.pullback_pos_sign_ek`, `TauCeti.canonicalDiagram_wall_eq_one_of_not_boundedNeg_symm`, `TauCeti.canonicalDiagram_wall_eq_one_of_not_boundedPos_symm`: generic pullback representatives and symmetric vanishing of non-bounded walls.
- `TauCeti.mutatedEval`, `TauCeti.mutatedEval_eq_neg`, `TauCeti.mutatedEval_eq_pos`: representative-independent pullback chamber evaluation `mutatedEval` on both half-spaces of `e_k^⊥`.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*


### Tensor-Square Operators and Bimodule Automorphism/Derivation Lemmas

`PaperLib.Algebra.ClusterScattering.OperatorBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/OperatorBimodule.lean) · 46 public theorems · 8 definitions · 1,173 lines

This module builds the tensor-square `ℚ`-algebra `TruncOp2 B₀ L` and the bilinear form bimodule `TruncOp12 B₀ L` over `TruncOp1 B₀ L`, proving the three unified bimodule lemmas (`isAuto_mul`, `isAuto_exp`, `isDeriv_log`) and specializing them to the multiplication form `mulForm B₀ L` and the Poisson bracket form `poissonForm B₀ d L`.

**Main declarations**

- `TauCeti.TruncOp2`, `TauCeti.leftOp`, `TauCeti.rightOp`, `TauCeti.commute_leftOp_rightOp`, `TauCeti.leftOp_pow_mul_rightOp_pow_eq_zero`: truncated weight-0 tensor-square operator algebra and commuting left/right tensor embeddings.
- `TauCeti.TruncOp12`, `TauCeti.postComp`, `TauCeti.preComp`, `TauCeti.postComp_mul`, `TauCeti.preComp_mul`, `TauCeti.postComp_preComp`: truncated weight-0 bilinear form bimodule and its left/right actions.
- `TauCeti.isAuto_mul`, `TauCeti.postComp_aeval`, `TauCeti.isAuto_exp`, `TauCeti.isDeriv_log`: unified bimodule automorphism closure, polynomial intertwining, exponential, and logarithm lemmas.
- `TauCeti.mulForm`, `TauCeti.poissonForm`, `TauCeti.postComp_mulForm_apply`, `TauCeti.postComp_poissonForm_apply`, `TauCeti.preComp_mulForm_mul_apply`, `TauCeti.preComp_poissonForm_mul_apply`, `TauCeti.preComp_mulForm_add_apply`, `TauCeti.preComp_poissonForm_add_apply`: degree-0 multiplication and Poisson bracket forms and their explicit action formulas.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Truncated Polynomial `exp`, `log`, and Descending Binomials

`PaperLib.Algebra.ClusterScattering.PolynomialExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/PolynomialExp.lean) · 41 public theorems · 5 definitions · 827 lines

This file provides self-contained truncated formal exponential and logarithm identities over `ℚ` using `Polynomial ℚ` and `Polynomial.derivative`:

1. Rational descending binomials `descBinom q r` with Pascal, absorption, Chu–Vandermonde, and symmetry identities.
2. Degree-`L` truncated `expPoly L` and `logPoly L` with `expPoly ∘ logPoly ≡ 1 + X`, `logPoly ∘ (expPoly - 1) ≡ X`, and `expPoly ∘ (q • logPoly) ≡ ∑ descBinom q r X^r` modulo `X^(L + 1)`.
3. Nilpotent commuting algebra identities `aeval_expPoly_add` and `aeval_logPoly_mul` valid in any `ℚ`-algebra without `PowerSeries` or BCH.

**Main declarations**

- `TauCeti.expPoly`, `TauCeti.logPoly`, `TauCeti.logPolyDivX`, `TauCeti.polyModEq`, `TauCeti.descBinom`
- `TauCeti.descBinom_add_one`, `TauCeti.mul_descBinom_sub_one`, `TauCeti.descBinom_natCast`, `TauCeti.descBinom_eq_zero_of_gt`, `TauCeti.descBinom_symm`, `TauCeti.descBinom_add`
- `TauCeti.logPoly_eq_X_mul_logPolyDivX`, `TauCeti.coeff_expPoly`, `TauCeti.coeff_logPoly`
- `TauCeti.polyModEq_refl`, `TauCeti.polyModEq_symm`, `TauCeti.polyModEq_trans`, `TauCeti.polyModEq_of_le`, `TauCeti.polyModEq_add`, `TauCeti.polyModEq_sub`, `TauCeti.polyModEq_mul`, `TauCeti.polyModEq_pow`, `TauCeti.polyModEq_comp`, `TauCeti.polyModEq_of_deriv`, `TauCeti.exists_ne_polyModEq`, `TauCeti.exists_not_polyModEq`
- `TauCeti.expPoly_comp_logPoly`, `TauCeti.logPoly_comp_expPoly_sub_one`, `TauCeti.expPoly_smul_logPoly`
- `TauCeti.aeval_eq_of_polyModEq`, `TauCeti.aeval_conj`, `TauCeti.aeval_expPoly_add`, `TauCeti.aeval_logPoly_mul`

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Directed Exchange Diagrams, Quasi-Cartan Companions, and Seven's Obstruction

`PaperLib.Algebra.ClusterScattering.QuasiCartanCompanion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/QuasiCartanCompanion.lean) · 69 public theorems · 17 definitions · 902 lines

This module develops the diagrammatic and cycle-parity theory of Barot–Geiss–Zelevinsky and Seven for skew-symmetrizable cluster exchange matrices, building on `cartanCounterpart` from `PaperLib.Algebra.ClusterScattering.CartanWeyl`:

1. **Directed exchange diagrams, acyclicity, sources, and sinks**: defines directed arrows (`HasDiagramArrow`), diagram acyclicity (`IsAcyclicDiagram`), diagram sources (`IsDiagramSource`) and sinks (`IsDiagramSink`), explicit formulas for source and sink matrix mutations (`matrixMutation_of_isDiagramSource`, `matrixMutation_of_isDiagramSink`), invariance of the Cartan counterpart under source and sink mutations (`cartanCounterpart_matrixMutation_of_isDiagramSource`, `cartanCounterpart_matrixMutation_of_isDiagramSink`), and preservation of diagram acyclicity (`isAcyclicDiagram_matrixMutation_of_isDiagramSource`, `isAcyclicDiagram_matrixMutation_of_isDiagramSink`).
2. **Quasi-Cartan companions and Seven's chordless-cycle parity admissibility**: formalizes quasi-Cartan companions (`IsQuasiCartanCompanion`), vertex and sign-tuple flips (`companionSignFlip`, `companionSignFlipSeq`, `companionTupleSignFlip`), chordless cycles (`IsChordlessCycle`, `IsOrientedChordlessCycle`, `IsNonOrientedChordlessCycle`), positive edge counts (`companionCyclePosCount`), Seven's admissibility (`IsAdmissibleQuasiCartanCompanion`), sign-flip invariance, sharp Cartan-counterpart admissibility (`isAdmissibleQuasiCartanCompanion_cartanCounterpart_iff`), acyclicity and rank-$\le 2$ sufficiency (`isAdmissibleQuasiCartanCompanion_cartanCounterpart`, `isAdmissibleQuasiCartanCompanion_of_card_le_two`), cyclic $A_3$ companions (`cyclicA3ExchangeMatrix`, `cyclicA3Companion`), and Seven's rank-$4$ tournament obstruction (`sevenTournamentMatrix`, `not_isAdmissibleQuasiCartanCompanion_sevenTournamentMatrix`).

**Main declarations**

- `TauCeti.HasDiagramArrow`, `TauCeti.IsAcyclicDiagram`, `TauCeti.IsDiagramSource`, `TauCeti.IsDiagramSink`, `TauCeti.matrixMutation_of_isDiagramSource`, `TauCeti.matrixMutation_of_isDiagramSink`, `TauCeti.isAcyclicDiagram_matrixMutation_of_isDiagramSource`, `TauCeti.isAcyclicDiagram_matrixMutation_of_isDiagramSink`, `TauCeti.cartanCounterpart_matrixMutation_of_isDiagramSource`, `TauCeti.cartanCounterpart_matrixMutation_of_isDiagramSink`: directed exchange diagrams and source/sink mutations.
- `TauCeti.IsQuasiCartanCompanion`, `TauCeti.companionSignFlip`, `TauCeti.companionSignFlipSeq`, `TauCeti.companionTupleSignFlip`, `TauCeti.companionTupleSignFlip_companionTupleSignFlip`, `TauCeti.IsQuasiCartanCompanion.companionTupleSignFlip`, `TauCeti.IsChordlessCycle`, `TauCeti.IsOrientedChordlessCycle`, `TauCeti.IsNonOrientedChordlessCycle`, `TauCeti.companionCyclePosCount`, `TauCeti.IsAdmissibleQuasiCartanCompanion`, `TauCeti.even_companionCyclePosCount_companionTupleSignFlip_iff`, `TauCeti.IsAdmissibleQuasiCartanCompanion.companionTupleSignFlip`: quasi-Cartan companions, vertex and sign-tuple flips, and Seven's chordless-cycle parity admissibility.
- `TauCeti.isAdmissibleQuasiCartanCompanion_cartanCounterpart_iff`, `TauCeti.isAdmissibleQuasiCartanCompanion_cartanCounterpart`, `TauCeti.isAdmissibleQuasiCartanCompanion_of_card_le_two`: Cartan-counterpart, acyclic, and rank-$\le 2$ admissibility.
- `TauCeti.cyclicA3ExchangeMatrix`, `TauCeti.cyclicA3Companion`, `TauCeti.isSkewSymmetrizer_cyclicA3ExchangeMatrix`, `TauCeti.not_isAcyclicDiagram_cyclicA3ExchangeMatrix`, `TauCeti.not_isAdmissibleQuasiCartanCompanion_cartanCounterpart_cyclicA3`, `TauCeti.isSymm_cyclicA3Companion`, `TauCeti.isAdmissibleQuasiCartanCompanion_cyclicA3Companion`, `TauCeti.exists_nontrivial_nonAcyclic_admissible_and_inadmissible_companion`, `TauCeti.sevenTournamentMatrix`, `TauCeti.isSkewSymmetrizer_sevenTournamentMatrix`, `TauCeti.not_isAdmissibleQuasiCartanCompanion_sevenTournamentMatrix`: cyclic $A_3$ admissible companion and Seven's rank-$4$ tournament obstruction.

**Sources**: [Barot, Geiss & Zelevinsky 2006](https://doi.org/10.1112/s0024610706022769), *Cluster algebras of finite type and positive symmetrizable matrices*; [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Barot & Marsh 2014](https://doi.org/10.1090/s0002-9947-2014-06147-3), *Reflection group presentations arising from cluster algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Proof of the Reading–Speyer Acyclic Real-Root and Admissible Companion Theorem

`PaperLib.Algebra.ClusterScattering.ReadingProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ReadingProof.lean) · 21 public theorems · 1 definitions · 1,088 lines

This module completes the pure-proof under standard Lean axioms of the Reading–Speyer theorem for acyclic skew-symmetrizable cluster exchange matrices by connecting the support-tilting brick calculus of `SpeciesBricks` to tropical `Y`-seed mutations, Kac–Moody real roots, and Seven's admissible quasi-Cartan companion theory (`SevenCompanion`):

1. **Euler, Cartan, and skew-symmetric bilinear forms**: decomposes `eulerOp B₀ d` into its symmetrization `cartanBilinForm (cartanCounterpart B₀) d` and antisymmetrization `skewForm B₀ d`, deriving Cartan norms and sign-compatibility for the signed brick vectors `SupportTilt.signedBrick`.
2. **Skew-form preservation along mutation**: proves unconditionally that `skewForm B₀ d (c_w i) (c_w j) = d i * matrixAtWord B₀ w i j` for every mutation word `w`.
3. **Support-tilting / tropical `c`-matrix matching**: proves that the initial support-tilting tuple `SupportTilt.init` has signed brick matrix `1` and that support-tilting mutation `SupportTilt.mutate` updates `signedBrick` by `cMatrixMutation`, establishing `HasRealRootYSeedPattern B₀ d` for every acyclic `B₀` on `Fin n`.
4. **Index-type transport and final assembly**: transfers `HasRealRootYSeedPattern` from `Fin (Fintype.card I)` to any finite index type `I` via `Fintype.equivFin I` and applies `HasRealRootYSeedPattern.isAdmissibleQuasiCartanCompanion` to establish `readingSpeyer_acyclicRealRoot_proof`.

**Main declarations**

- `TauCeti.skewForm`, `TauCeti.skewForm_def`, `TauCeti.skewForm_add_left`, `TauCeti.skewForm_add_right`, `TauCeti.skewForm_neg_left`, `TauCeti.skewForm_neg_right`, `TauCeti.skewForm_smul_left`, `TauCeti.skewForm_smul_right`, `TauCeti.skewForm_swap`, `TauCeti.skewForm_self`: skew-symmetric bilinear form $\omega_{B_0, d}$ and its bilinearity and alternating properties.
- `TauCeti.eulerOp_add_swap_eq_cartanBilinForm`, `TauCeti.eulerOp_sub_swap_eq_skewForm`, `TauCeti.eulerOp_smul_left`, `TauCeti.eulerOp_smul_right`: symmetric and antisymmetric decomposition of `SpeciesRep.eulerOp` into `cartanBilinForm` and `skewForm`.
- `TauCeti.cVectorSign_signedBrick`, `TauCeti.cartanBilinForm_signedBrick_self`, `TauCeti.cartanBilinForm_signedBrick_of_ne`: tropical signs, squared Cartan norms, and sign-compatibility identities for signed bricks.
- `TauCeti.cMatrix_skewForm_eq_matrixAtWord`: unconditional preservation of `skewForm` along tropical `Y`-seed mutations.
- `TauCeti.signedBrick_init`, `TauCeti.signedBrick_mutate_eq_cMatrixMutation`, `TauCeti.hasRealRootYSeedPattern_fin`, `TauCeti.readingSpeyer_acyclicRealRoot_proof`: support-tilting / `cMatrixMutation` matching, acyclic real-root pattern on `Fin n`, and complete proof under standard Lean axioms of the Reading–Speyer theorem on arbitrary finite index types.

**Sources**: [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Adachi, Iyama & Reiten 2013](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Dlab & Ringel 1976](https://doi.org/10.1090/memo/0173), *Indecomposable representations of graphs and algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Reading–Speyer Acyclic Real-Root and Admissible Companion Theorem

`PaperLib.Algebra.ClusterScattering.ReadingSpeyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ReadingSpeyer.lean) · 28 public theorems · 2 definitions · 443 lines

This module proves the Reading–Speyer acyclic real-root and admissible quasi-Cartan companion theorem for skew-symmetrizable cluster exchange matrices under standard Lean axioms (via finite-dimensional representations of modulated graphs / acyclic species and support-tilting brick mutation in `ReadingProof`), derives its standard consequences (real-root $c$-vectors, sign coherence, principal framed alignment, unimodularity, positive Cartan norms, admissible companion existence for mutation-acyclic matrices, and mutation-acyclicity obstruction for Seven's rank-$4$ tournament matrix), and establishes base-case witnesses and hypothesis-sharpness counterexamples.

**Main declarations**

- `TauCeti.readingSpeyer_acyclicRealRoot`: theorem asserting that every acyclic `d`-skew-symmetrizable integer matrix `B₀` on a finite index set `I` has a real-root `Y`-seed pattern and admits `canonicalYSeedCompanion B₀ w` as an admissible quasi-Cartan companion of `(matrixAtWord B₀ w, d)` at every mutation word `w`.
- `TauCeti.hasReadingSpeyerAcyclicRealRoot`, `TauCeti.readingSpeyerAcyclicRealRoot`, `TauCeti.hasRealRootYSeedPattern_of_isAcyclicDiagram`, `TauCeti.isAdmissibleQuasiCartanCompanion_canonicalYSeedCompanion_of_isAcyclic`, `TauCeti.ExchangeMatrix.hasRealRootYSeedPattern_of_isAcyclicDiagram`, `TauCeti.isCartanRealRootOf_cMatrix_of_isAcyclicDiagram`, `TauCeti.isCartanRealRoot_cMatrix_of_isAcyclicDiagram`, `TauCeti.hasSignCoherentYSeedPattern_of_isAcyclicDiagram`, `TauCeti.isSignCoherentExtended_of_isAcyclicDiagram`, `TauCeti.framedCMatrix_principalExtendedAtWord_eq_cMatrix_of_isAcyclicDiagram`, `TauCeti.det_framedCMatrix_of_isAcyclicDiagram`, `TauCeti.linearIndependent_framedCMatrix_of_isAcyclicDiagram`, `TauCeti.span_framedCMatrix_eq_top_of_isAcyclicDiagram`, `TauCeti.pos_or_neg_cMatrix_of_isAcyclicDiagram`, `TauCeti.cartanBilinForm_self_cMatrix_of_isAcyclicDiagram`, `TauCeti.cartanBilinForm_self_cMatrix_pos_of_isAcyclicDiagram`, `TauCeti.isSignCompatibleCompanion_canonicalYSeedCompanion_of_isAcyclic`, `TauCeti.exists_isAdmissibleQuasiCartanCompanion_matrixAtWord_of_isAcyclic`, `TauCeti.exists_isAdmissibleQuasiCartanCompanion_of_mutationAcyclic`, `TauCeti.matrixAtWord_ne_sevenTournamentMatrix_of_isAcyclicDiagram`, `TauCeti.not_isAcyclicDiagram_matrixAtWord_sevenTournamentMatrix`, `TauCeti.not_exists_acyclic_mutation_equiv_sevenTournamentMatrix`: standard consequences of `readingSpeyer_acyclicRealRoot`.
- `TauCeti.readingSpeyer_typeB2_pureZFC`, `TauCeti.readingSpeyer_typeG2_pureZFC`, `TauCeti.readingSpeyer_zero_pureZFC`: elementary (under standard Lean axioms) base-case witnesses in rank $2$ (types $B_2$ and $G_2$) and arbitrary finite rank (zero exchange matrix).
- `TauCeti.sharpness_nonAcyclic_sevenTournamentMatrix_pureZFC`, `TauCeti.sharpness_acyclic_nonSkewSymmetrizable_pureZFC`: elementary (under standard Lean axioms) hypothesis-sharpness counterexamples refuting the conclusions when either acyclicity or skew-symmetrizability is dropped.

**Sources**: [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Reading & Speyer 2009](https://doi.org/10.4171/jems/155), *Cambrian fans*; [Barot, Geiss & Zelevinsky 2006](https://doi.org/10.1112/s0024610706022769), *Cluster algebras of finite type and positive symmetrizable matrices*; [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*


### Dual $c$-Vectors, Real-Root $Y$-Seed Patterns, and Rank-Two Sign Coherence

`PaperLib.Algebra.ClusterScattering.RealRootPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/RealRootPattern.lean) · 49 public theorems · 9 definitions · 900 lines

This module develops dual $c$-vectors, canonical integer companions, real-root $Y$-seed patterns, root-reflection mutation updates, source-adapted acyclic sequences, and the unconditional rank-$\le 2$ real-root and sign-coherence theorems on top of `PaperLib.Algebra.ClusterScattering.FramedMatrix` and `PaperLib.Algebra.ClusterScattering.QuasiCartanCompanion`:

1. **Dual $c$-vectors, canonical companions, and Cartan duality**: `dualCMatrixMutation`, `dualCVector`, `canonicalYSeedCompanion`, `mul_dualCVector_eq_sum_cartanCounterpart`, `mul_canonicalYSeedCompanion_eq_cartanBilinForm`, and `symmetrizes_canonicalYSeedCompanion`.
2. **Sign compatibility and real-root $Y$-seed patterns**: `IsSignCompatibleCompanion`, `IsRealRootYSeedAt`, `HasRealRootYSeedPattern`, and `HasRealRootYSeedPattern.hasSignCoherentYSeedPattern`.
3. **Root-reflection updates and incident companion steps**: `exists_rootReflection_cMatrix_append_singleton_of_isRealRootYSeedAt` and preservation of Weyl-orbit membership, sign coherence, diagonal $2$, and incident companion magnitudes/signs.
4. **Source-adapted acyclic real-root sequences**: `IsSourceAdaptedWord` and `sourceAdaptedWeylElem`, proving Weyl-orbit formulas, sign-coherent step sequences, framed alignment, acyclicity, Cartan-counterpart invariance, and companion admissibility.
5. **Unconditional rank-$\le 2$ theorems and witnesses**: `hasRealRootYSeedPattern_of_card_le_two`, `hasSignCoherentYSeedPattern_of_card_le_two`, and positive/negative witnesses on `Fin 2`.

**Main declarations**

- `TauCeti.dualCMatrixMutation`, `TauCeti.dualCVector`, `TauCeti.canonicalYSeedCompanion`, `TauCeti.mul_dualCVector_eq_sum_cartanCounterpart`, `TauCeti.mul_canonicalYSeedCompanion_eq_cartanBilinForm`, `TauCeti.symmetrizes_canonicalYSeedCompanion`
- `TauCeti.IsSignCompatibleCompanion`, `TauCeti.IsRealRootYSeedAt`, `TauCeti.isRealRootYSeedAt_nil`, `TauCeti.HasRealRootYSeedPattern`, `TauCeti.HasRealRootYSeedPattern.hasSignCoherentYSeedPattern`
- `TauCeti.exists_rootReflection_cMatrix_append_singleton_of_isRealRootYSeedAt`, `TauCeti.isCartanRealRootOf_append_singleton_of_isRealRootYSeedAt`, `TauCeti.isSignCoherent_append_singleton_of_isRealRootYSeedAt`, `TauCeti.canonicalYSeedCompanion_diag_append_singleton_of_isRealRootYSeedAt`, `TauCeti.abs_canonicalYSeedCompanion_append_singleton_of_mem`, `TauCeti.signCompatible_append_singleton_of_mem`
- `TauCeti.IsSourceAdaptedWord`, `TauCeti.sourceAdaptedWeylElem`, `TauCeti.IsSourceAdaptedWord.cMatrix_eq_sourceAdaptedWeylElem`, `TauCeti.IsSourceAdaptedWord.isCartanRealRootOf`, `TauCeti.IsSourceAdaptedWord.isSignCoherentStepSeq`, `TauCeti.IsSourceAdaptedWord.framedCMatrix_eq_cMatrix`, `TauCeti.IsSourceAdaptedWord.isAcyclicDiagram`, `TauCeti.IsSourceAdaptedWord.cartanCounterpart_matrixAtWord`, `TauCeti.IsSourceAdaptedWord.canonicalYSeedCompanion_eq`, `TauCeti.IsSourceAdaptedWord.isAdmissibleQuasiCartanCompanion`
- `TauCeti.hasRealRootYSeedPattern_of_card_le_two`, `TauCeti.hasSignCoherentYSeedPattern_of_card_le_two`, `TauCeti.exists_nontrivial_hasRealRootYSeedPattern`, `TauCeti.exists_nontrivial_not_hasRealRootYSeedPattern`

**Sources**: [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Reading & Speyer 2009](https://doi.org/10.4171/jems/155), *Cambrian fans*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Reading 2005](https://doi.org/10.1016/j.aim.2005.07.010), *Cambrian lattices*; [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*


### Relative Projective Representations in Subcategories $\mathcal{C}_Q$

`PaperLib.Algebra.ClusterScattering.RelativeProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/RelativeProjective.lean) · 11 public theorems · 7 definitions · 632 lines

This module constructs the relative projective representations `relProjRep hB₀ hacyc Q v` (projective in the full subcategory $\mathcal{C}_Q$ of representations vanishing on $Q \subseteq \mathrm{Fin}\, n$) for an acyclic $d$-skew-symmetrizable integer matrix $B_0$.

**Main declarations**

- `TauCeti.SpeciesRep.projOfFinset`, `TauCeti.SpeciesRep.relProjTrace`, `TauCeti.SpeciesRep.relProjRep`, `TauCeti.SpeciesRep.relProjTrace_is_directSummand`, `TauCeti.SpeciesRep.relProjRep_vanish_on_Q`: finite direct sum $P_Q$, trace subrepresentation $\mathrm{trace}_{P_Q}(P_v) \in \mathrm{add}(P_Q)$, and relative projective quotient $\bar{P}_v = P_v / \mathrm{trace}_{P_Q}(P_v) \in \mathcal{C}_Q$.
- `TauCeti.SpeciesRep.homRelProjEquiv`, `TauCeti.SpeciesRep.ext1_relProjRep_subsingleton`: universal property $\mathrm{Hom}(\bar{P}_v, W) \simeq W_v$ and relative projectivity $\mathrm{Ext}^1(\bar{P}_v, W) = 0$ for all $W \in \mathcal{C}_Q$.
- `TauCeti.SpeciesRep.relProjTrace_sub_self_eq_bot`, `TauCeti.SpeciesRep.relProjRepSpaceSelfEquiv`, `TauCeti.SpeciesRep.finrank_end_relProjRep`, `TauCeti.SpeciesRep.isIndec_relProjRep`, `TauCeti.SpeciesRep.isIndec_projRep`, `TauCeti.SpeciesRep.relProjRep_pair_nonIso`: self-vertex identification, endomorphism dimension $(d_v)$, indecomposability of $\bar{P}_v$ and $P_v$, and pairwise non-isomorphism for distinct $u, v \notin Q$.
- `TauCeti.SpeciesRep.radRelProj`, `TauCeti.SpeciesRep.radRelProjQuotIsoSimple`, `TauCeti.SpeciesRep.radRelProj_is_directSummand_of_succ`, `TauCeti.SpeciesRep.hom_radRelProj_subsingleton`: relative radical $\mathrm{rad}(\bar{P}_v)$ with $\bar{P}_v / \mathrm{rad}(\bar{P}_v) \cong S_v$, direct-summand decomposition over $\{\bar{P}_u \mid u \notin Q, (B_0)_{u, v} > 0\}$, and $\mathrm{Hom}$-vanishing criterion.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Dlab & Ringel 1976](https://doi.org/10.1090/memo/0173), *Indecomposable representations of graphs and algebras*


### Existence and Uniqueness of the Formal Cluster Scattering Diagram

`PaperLib.Algebra.ClusterScattering.ScatteringDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ScatteringDiagram.lean) · 22 public theorems · 3 definitions · 1,180 lines

This module constructs the canonical consistent cluster scattering diagram `canonicalDiagram hB₀ hU L` at every truncation degree `L : ℕ` for any unimodular skew-symmetrizable exchange matrix `B₀ : Matrix I I ℤ` (`hB₀ : B₀.IsSkewSymmetrizer d`, `hU : IsUnit B₀.det`):

- `ScatteringDiagram hB₀ hU L`: chamber-indexed assignment `eval : Chamber (primVecs I L) d → ScatteringGroup B₀ d L` normalized at `posChamber`, with ray-supported wall-crossings across every adjacent chamber pair and prescribed incoming data (`initWallElem` on coordinate walls `e_k`, `1` on all other walls) at every `NearNeg` pair.
- `ScatteringDiagram.trunc`: degree truncation from `L + 1` to `L` compatible with `truncHom`.
- `ScatteringDiagram.unique`: uniqueness of `ScatteringDiagram hB₀ hU L` by induction on `L`.
- `ScatteringDiagram.exists`: inductive construction of `ScatteringDiagram hB₀ hU L` using the cone coboundary theorem (`exists_coboundary_on_cone`) on the two half-spaces `H_{a₀}^±` and incoming wall matching via `nearNeg_orth_paths`.

**Main declarations**

- `TauCeti.primVecs_isPrimVec`, `TauCeti.primVecs_ne_zero`, `TauCeti.chamber_restrict_surj`, `TauCeti.truncHom_eq_one_of_mem_raySubgroup_of_gt`, `TauCeti.truncHom_mem_raySubgroup`, `TauCeti.liftSection_mem_raySubgroup`, `TauCeti.mem_kernelSubgroup_of_mem_raySubgroup`, `TauCeti.mem_offOrthSubgroup_of_mem_raySubgroup`, `TauCeti.adjacent_restrictChamber`, `TauCeti.nearNeg_restrictChamber`, `TauCeti.nearNeg_crossing_eq`: primitive wall, subgroup, chamber-restriction, and incoming wall-crossing invariance helpers.
- `TauCeti.ScatteringDiagram`, `TauCeti.ScatteringDiagram.eval_posChamber`, `TauCeti.ScatteringDiagram.wall_mem_symm`, `TauCeti.truncHom_eval_eq_of_restrict_eq`, `TauCeti.ScatteringDiagram.trunc`, `TauCeti.ScatteringDiagram.truncHom_eval`: consistent cluster scattering diagram structure and degree truncation compatibility.
- `TauCeti.ScatteringDiagram.unique`, `TauCeti.ScatteringDiagram.exists`: uniqueness and inductive existence of `ScatteringDiagram hB₀ hU L` at every degree `L`.
- `TauCeti.canonicalDiagram`, `TauCeti.eq_canonicalDiagram`, `TauCeti.truncHom_canonicalDiagram`: canonical degree-`L` cluster scattering diagram and truncation compatibility.
- `TauCeti.ScatteringDiagram.exists_eval_ne`, `TauCeti.ScatteringDiagram.exists_eval_ne_one`, `TauCeti.exists_nontrivial_canonicalDiagram_fin_two`: non-vacuity and nontriviality witnesses.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


### Truncated Scattering Group, Hamiltonian Lie Algebra, BCH Subgroups, and Degree Filtration

`PaperLib.Algebra.ClusterScattering.ScatteringGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ScatteringGroup.lean) · 78 public theorems · 20 definitions · 1,192 lines

This module constructs:

1. The truncated scattering group `ScatteringGroup B₀ d L` of unipotent Poisson algebra automorphisms with an unconditional `Group` instance.
2. The graded Lie algebra `ScatteringLie I L` with faithful Hamiltonian derivation representation `lieOp B₀ d L` and bijection `expMap` / `logMap` for skew-symmetrizable unimodular `(B₀, d)`.
3. BCH Lie subgroups via `truncOp1_bch_mem`, including `lieSubalgebraSubgroup`, `supportSubgroup`, `raySubgroup`, `kernelSubgroup`, `orthSubgroup`, and `offOrthSubgroup`.
4. The degree truncation homomorphism `truncHom`, canonical section `liftSection`, and the central degree-`L + 1` kernel `degElem`.
5. Nontriviality witnesses for `ScatteringLie I L` and `ScatteringGroup B₀ d L` whenever `Nonempty I` and `1 ≤ L`.

**Main declarations**

- `TauCeti.ScatteringGroup`, `TauCeti.ScatteringGroup.instGroup`, `TauCeti.ScatteringGroup.map_add`, `TauCeti.ScatteringGroup.map_poisson`: truncated group of unipotent Poisson algebra automorphisms.
- `TauCeti.ScatteringLie`, `TauCeti.ScatteringLie.instModule`, `TauCeti.lieOp`, `TauCeti.lieOp_injective`, `TauCeti.lieBracket`, `TauCeti.lieOp_bracket`, `TauCeti.expMap`, `TauCeti.logMap`, `TauCeti.expMap_logMap`, `TauCeti.logMap_expMap`: graded rational scattering Lie algebra, faithful Hamiltonian derivation representation, and exponential/logarithm bijection.
- `TauCeti.bch_lie_closure`, `TauCeti.lieSubalgebraSubgroup`, `TauCeti.supportSubmodule`, `TauCeti.supportSubgroup`, `TauCeti.raySubgroup`, `TauCeti.kernelSubgroup`, `TauCeti.orthSubgroup`, `TauCeti.offOrthSubgroup`, `TauCeti.raySubgroup_commute_orthSubgroup`, `TauCeti.raySubgroup_mul_logMap`, `TauCeti.raySubgroup_eq_of_offOrth_conj`: BCH Lie subgroups and ray/orthogonal direct-product decomposition.
- `TauCeti.truncOpAlgHom`, `TauCeti.truncLie`, `TauCeti.truncHom`, `TauCeti.logMap_truncHom`, `TauCeti.liftLie`, `TauCeti.liftSection`, `TauCeti.degLie`, `TauCeti.degElem`, `TauCeti.degElem_mul_comm`, `TauCeti.eq_degElem_of_truncHom_eq_one`, `TauCeti.eq_one_of_deg_zero`: degree truncation, canonical section, and central top-degree kernel.
- `TauCeti.ScatteringLie.nontrivial_of_nonempty`, `TauCeti.exists_ne_zero_scatteringLie`, `TauCeti.ScatteringGroup.nontrivial_of_nonempty`, `TauCeti.exists_ne_one_scatteringGroup`: non-vacuity witnesses for `ScatteringLie` and `ScatteringGroup`.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Kontsevich & Soibelman 2007](https://doi.org/10.1007/0-8176-4467-9_9), *Affine Structures and Non-Archimedean Analytic Spaces*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*


### Unimodular Lifts, Weighted Pairings, and Linear Mutation Maps

`PaperLib.Algebra.ClusterScattering.ScatteringLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ScatteringLift.lean) · 119 public theorems · 16 definitions · 1,281 lines

Flags: 2 formalization caveats

This module establishes the integer and rational lattice scaffolding needed to construct cluster scattering diagrams and prove Gross–Hacking–Keel–Kontsevich (GHKK) $c$-vector sign coherence:

1. **Unimodular skew-symmetrizable lift**: embeds any skew-symmetrizable square integer matrix `B₀ : Matrix I I ℤ` with symmetrizer `d : I → ℤ` into the unimodular skew-symmetrizable block matrix `unimodularLiftMatrix B₀ = fromBlocks B₀ (-1) 1 0` on `I ⊕ I`, proving that sign coherence of `unimodularLiftMatrix B₀` implies `HasSignCoherentYSeedPattern B₀`.
2. **Dual-lattice divisibility and symplectic invariance**: proves unconditionally that the rescaled $c$-matrix rows span an invariant $\mathbb{Z}$-lattice (yielding `d j = d k` whenever a $c$-vector equals `± Pi.single k 1`), and that the $c$-matrix at any word `u` pulls back the initial skew form `scSkewForm B₀ d` to `scSkewForm (matrixAtWord B₀ u) d`.
3. **Weighted pairings, `pStar`, and Poisson brackets**: introduces `weightedDot`, `weightedDotQ`, `scSkewForm`, `pStar`, `pStarInv`, and `poissonPairing` for unimodular skew-symmetrizable matrices.
4. **Piecewise-linear mutation maps**: defines the involutive lattice maps `mutDualNeg`, `mutDualPos` (and their rational extensions) together with their `weightedDot`-adjoints `mutPrimalNeg`, `mutPrimalPos`, proves they preserve `scSkewForm` and intertwine `pStar`, and deduces `(squareMatrixMutation B k).det = B.det`.

**Main declarations**

- `TauCeti.unimodularLiftMatrix`, `TauCeti.unimodularLiftSymmetrizer`, `TauCeti.unimodularLiftInv`, `TauCeti.unimodularLiftMatrix_mul_inv`, `TauCeti.isUnit_det_unimodularLiftMatrix`, `TauCeti.isSkewSymmetrizer_unimodularLiftMatrix`, `TauCeti.hasSignCoherentYSeedPattern_of_unimodularLift`
- `TauCeti.cVector_symmetrizer_eq`, `TauCeti.scSkewForm_cMatrix`
- `TauCeti.weightedDot`, `TauCeti.weightedDotQ`, `TauCeti.scSkewForm`, `TauCeti.pStar`, `TauCeti.pStarQ`, `TauCeti.pStarInv`, `TauCeti.poissonPairing`, `TauCeti.scSkewForm_skew`, `TauCeti.weightedDot_pStar_eq_scSkewForm`, `TauCeti.poissonPairing_skew`
- `TauCeti.mutDualNeg`, `TauCeti.mutDualPos`, `TauCeti.mutDualNegQ`, `TauCeti.mutDualPosQ`, `TauCeti.mutPrimalNeg`, `TauCeti.mutPrimalPos`, `TauCeti.mutDualNeg_sub_mutDualPos`, `TauCeti.weightedDot_mutPrimalNeg`, `TauCeti.weightedDot_mutPrimalPos`, `TauCeti.scSkewForm_mutPrimalNeg`, `TauCeti.scSkewForm_mutPrimalPos`, `TauCeti.mutDualNeg_pStar_mutPrimalNeg`, `TauCeti.mutDualPos_pStar_mutPrimalPos`, `TauCeti.det_squareMatrixMutation`, `TauCeti.isUnit_det_squareMatrixMutation`, `TauCeti.poissonPairing_mutDualNeg`, `TauCeti.poissonPairing_mutDualPos`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


### Cluster Chambers and $c$-Vector Sign Coherence from Scattering Mutation Invariance

`PaperLib.Algebra.ClusterScattering.ScatteringMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ScatteringMutation.lean) · 1 public theorems · 1 definitions · 654 lines

We deduce the Gross–Hacking–Keel–Kontsevich (GHKK) $c$-vector sign-coherence theorem from the mutation invariance of the canonical cluster scattering diagram (`MutationInvariance`) and the cluster cone geometry (`ClusterCone`).

**Main declarations**

- `TauCeti.grossHackingKeelKontsevich_signCoherence_proof`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*


### Gross–Hacking–Keel–Kontsevich $c$-Vector Sign-Coherence Theorem

`PaperLib.Algebra.ClusterScattering.ScatteringSignCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/ScatteringSignCoherence.lean) · 31 public theorems · 0 definitions · 399 lines

This module proves the canonical Gross–Hacking–Keel–Kontsevich (GHKK) sign-coherence theorem for skew-symmetrizable integer exchange matrices on finite index sets under standard Lean axioms (via formal cluster scattering diagrams and mutation invariance in `ScatteringMutation`), derives its standard consequences across tropical $Y$-seeds and principal framed extended matrices, and records elementary base-case witnesses and hypothesis-sharpness counterexamples:

1. **Canonical GHKK theorem (`thm:cs-ghkk-sign-coherence`)**: proves `TauCeti.grossHackingKeelKontsevich_signCoherence`, asserting `HasSignCoherentYSeedPattern B₀` for every skew-symmetrizable `B₀ : Matrix I I ℤ` on a finite index set `I`.
2. **Standard GHKK corollaries (`cor:cs-ghkk-corollaries`)**: derives universal, skew-symmetric, principal-framed, and `ExchangeMatrix` forms of sign coherence; all-word tropical and framed sign coherence; strict positivity or negativity of every $c$-vector; green/red dichotomy and step-sequence sign coherence; exact Fomin–Zelevinsky tropical-framed alignment; unimodularity (`det = (-1) ^ w.length`, `±1`, `IsUnit`), `ℤ`-basis properties, and row nonvanishing of `framedCMatrix (principalExtendedAtWord B₀ w)`; involutivity, adjacent-pair cancellation, and reverse-word cancellation for `ySeedAtWord`; and mutation-class invariance of sign coherence.
3. **Elementary base-case witnesses and sharpness counterexamples (`prop:cs-ghkk-base-and-sharpness`)**: proves directly that sign coherence holds on `Fin 1`, for the non-skew-symmetric type $B_2$ exchange matrix and an infinite-mutation-class wild rank-$2$ matrix (`|b_{01} b_{10}| = 6 ≥ 4`) on `Fin 2`, and for the zero matrix in arbitrary finite rank; and exhibits explicit zero-diagonal non-skew-symmetrizable counterexamples on `Fin 2` and on every nontrivial finite index type `I` where both tropical and principal framed sign coherence fail at a reduced word of length `2`.

**Main declarations**

- `TauCeti.grossHackingKeelKontsevich_signCoherence`
- `TauCeti.hasSkewSymmetrizableSignCoherence`, `TauCeti.grossHackingKeelKontsevichSignCoherence`, `TauCeti.hasSkewSymmetricSignCoherence`, `TauCeti.hasSkewSymmetrizableFramedSignCoherence`, `TauCeti.hasSkewSymmetricFramedSignCoherence`, `TauCeti.hasSignCoherentYSeedPattern_of_skewSymmetric`, `TauCeti.ExchangeMatrix.hasSignCoherentYSeedPattern`
- `TauCeti.isSignCoherent_ySeedAtWord_of_isSkewSymmetrizer`, `TauCeti.isSignCoherentVec_cMatrix_of_isSkewSymmetrizer`, `TauCeti.pos_or_neg_cMatrix_of_isSkewSymmetrizer`, `TauCeti.isSignCoherentExtended_principalExtendedAtWord_of_isSkewSymmetrizer`, `TauCeti.isGreenDirection_or_isRedDirection_of_isSkewSymmetrizer`, `TauCeti.isSignCoherentStepSeq_of_isSkewSymmetrizer`
- `TauCeti.framedCMatrix_principalExtendedAtWord_eq_cMatrix_of_isSkewSymmetrizer`, `TauCeti.det_framedCMatrix_principalExtendedAtWord_of_isSkewSymmetrizer`, `TauCeti.det_framedCMatrix_eq_one_or_neg_one_of_isSkewSymmetrizer`, `TauCeti.isUnit_det_framedCMatrix_of_isSkewSymmetrizer`, `TauCeti.linearIndependent_framedCMatrix_of_isSkewSymmetrizer`, `TauCeti.span_framedCMatrix_eq_top_of_isSkewSymmetrizer`, `TauCeti.framedCMatrix_ne_zero_of_isSkewSymmetrizer`
- `TauCeti.mutate_mutate_ySeedAtWord_of_isSkewSymmetrizer`, `TauCeti.ySeedAtWord_append_cons_cons_of_isSkewSymmetrizer`, `TauCeti.ySeedAtWord_append_reverse_of_isSkewSymmetrizer`, `TauCeti.hasSignCoherentYSeedPattern_matrixAtWord_of_isSkewSymmetrizer`
- `TauCeti.hasSkewSymmetrizableSignCoherence_fin_one_pureZFC`, `TauCeti.hasSignCoherentYSeedPattern_typeB2_pureZFC`, `TauCeti.hasSignCoherentYSeedPattern_wildRankTwo_pureZFC`, `TauCeti.hasSignCoherentYSeedPattern_zero_of_pos_pureZFC`, `TauCeti.sharpness_nonSkewSymmetrizable_fin_two_pureZFC`, `TauCeti.sharpness_nonSkewSymmetrizable_nontrivial_pureZFC`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Derksen, Weyman & Zelevinsky 2010](https://doi.org/10.1090/s0894-0347-10-00662-4), *Quivers with potentials and their representations II: Applications to cluster algebras*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


### Seven's Path and Cycle Contraction Theory and Non-Skew-Symmetric Rank-4 Obstruction

`PaperLib.Algebra.ClusterScattering.SevenCompanion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SevenCompanion.lean) · 21 public theorems · 1 definitions · 943 lines

This module establishes Seven's chordless path and cycle contraction theorems for signed companion mutation families, transfers them to real-root tropical `Y`-seed patterns, and constructs Seven's non-skew-symmetric rank-$4$ obstruction matrix:

1. **Chordless directed path contraction**: every chordless directed path `p` in $\Gamma(B)$ for `(B, A)` in a signed companion mutation family has `companionPathPosCount A p ≤ 1`.
2. **Chordless cycle contraction and admissibility**: strong induction on cycle length shows every oriented chordless cycle has `companionCyclePosCount A c = 1` and every non-oriented chordless cycle has `Even (companionCyclePosCount A c)`, yielding companion and cut admissibility.
3. **Transfer to real-root `Y`-seed patterns**: specializes the path, cycle, admissibility, admissible-cut, and Barot–Geiss–Zelevinsky / Seven sign-flip uniqueness theorems to `HasRealRootYSeedPattern B₀ d` at every mutation word `w`.
4. **Seven's non-skew-symmetric rank-$4$ obstruction**: defines `sevenNonSkewSymmMatrix` with weight $d = (1, 1, 2, 1)$, proves it admits no admissible companion or cut, and deduces unconditionally that it fails `HasRealRootYSeedPattern` for every `d : Fin 4 → ℤ`.

**Main declarations**

- `TauCeti.IsSignedCompanionMutationFamily.companionPathPosCount_le_one`, `TauCeti.IsSignedCompanionMutationFamily.companionCyclePosCount_eq_one`, `TauCeti.IsSignedCompanionMutationFamily.even_companionCyclePosCount`, `TauCeti.IsSignedCompanionMutationFamily.isAdmissibleQuasiCartanCompanion`, `TauCeti.IsSignedCompanionMutationFamily.isAdmissibleCut_companionPosCut`
- `TauCeti.HasRealRootYSeedPattern.companionPathPosCount_le_one`, `TauCeti.HasRealRootYSeedPattern.companionCyclePosCount_eq_one`, `TauCeti.HasRealRootYSeedPattern.even_companionCyclePosCount`, `TauCeti.HasRealRootYSeedPattern.isAdmissibleQuasiCartanCompanion`, `TauCeti.HasRealRootYSeedPattern.isAdmissibleCut_companionPosCut`, `TauCeti.HasRealRootYSeedPattern.exists_companionTupleSignFlip_eq`, `TauCeti.HasRealRootYSeedPattern.exists_companionSignFlipSeq_eq`
- `TauCeti.sevenNonSkewSymmMatrix`, `TauCeti.isSkewSymmetrizer_sevenNonSkewSymmMatrix`, `TauCeti.not_isSkewSymmetrizer_one_sevenNonSkewSymmMatrix`, `TauCeti.not_isAcyclicDiagram_sevenNonSkewSymmMatrix`, `TauCeti.not_isAdmissibleQuasiCartanCompanion_sevenNonSkewSymmMatrix`, `TauCeti.not_isAdmissibleCut_sevenNonSkewSymmMatrix`, `TauCeti.not_hasRealRootYSeedPattern_sevenNonSkewSymmMatrix`, `TauCeti.exists_nonSkewSymmetric_isSkewSymmetrizer_not_hasRealRootYSeedPattern`

**Sources**: [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Seven 2010](https://doi.org/10.1090/s0002-9947-2010-05255-9), *Cluster algebras and semipositive symmetrizable matrices*; [Barot, Geiss & Zelevinsky 2006](https://doi.org/10.1112/s0024610706022769), *Cluster algebras of finite type and positive symmetrizable matrices*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Sign-Coherence Hierarchies, Acyclic Real-Root Consequences, and Rank-Four Obstructions

`PaperLib.Algebra.ClusterScattering.SignCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SignCoherence.lean) · 80 public theorems · 7 definitions · 902 lines

This module synthesizes the tropical, principal framed, quasi-Cartan companion, and Kac–Moody real-root layers into a unified hierarchy of sign-coherence and real-root properties parameterized by a finite index set $I$, together with unconditional rank-$\le 2$ validity and Seven's rank-$4$ imaginary-root and mutation-acyclicity obstructions:

1. **Sign-coherence and Reading–Speyer properties (`def:cs-ghkk-and-reading-speyer`)**: defines skew-symmetrizable and skew-symmetric tropical $c$-vector sign coherence (`TauCeti.HasSkewSymmetrizableSignCoherence`, `TauCeti.HasSkewSymmetricSignCoherence`), skew-symmetric and skew-symmetrizable principal framed sign coherence (`TauCeti.HasSkewSymmetricFramedSignCoherence`, `TauCeti.HasSkewSymmetrizableFramedSignCoherence`), the Reading–Speyer acyclic real-root and admissible companion property (`TauCeti.HasReadingSpeyerAcyclicRealRoot`), and their universal counterparts (`TauCeti.GrossHackingKeelKontsevichSignCoherence`, `TauCeti.ReadingSpeyerAcyclicRealRoot`).
2. **Equivalences, unimodular framing, Reading–Speyer consequences, and rank-$\le 2$ validity (`thm:cs-hierarchy-and-obstructions`(a)–(c))**: proves equivalence between tropical and principal framed sign coherence, unimodular $\mathbb{Z}$-basis and row-nonvanishing consequences, positive Cartan norms and companion existence for acyclic mutation classes under the Reading–Speyer property, and unconditional validity of all five properties when `Fintype.card I ≤ 2`.
3. **Seven's rank-$4$ real-root, companion, and mutation-acyclicity obstructions (`thm:cs-hierarchy-and-obstructions`(d)–(e) and `rem:cs-imaginary-c-vectors`)**: proves initial admissibility failure at `w = []`, companion-magnitude failure `|(-2)| ≠ |0|` at `w = [0]`, strictly positive imaginary-root $c$-vector `(2, 1, 2, 1)` of Cartan norm `-6` at `w = [0, 1, 2]` refuting `HasRealRootYSeedPattern sevenTournamentMatrix d` for every `d`, unconditional inaccessibility of `sevenTournamentMatrix` along source-adapted words from acyclic matrices, and full mutation-acyclicity obstruction under `HasReadingSpeyerAcyclicRealRoot (Fin 4)`.

**Main declarations**

- `TauCeti.HasSkewSymmetrizableSignCoherence`, `TauCeti.HasSkewSymmetricSignCoherence`, `TauCeti.HasSkewSymmetricFramedSignCoherence`, `TauCeti.HasSkewSymmetrizableFramedSignCoherence`, `TauCeti.HasReadingSpeyerAcyclicRealRoot`, `TauCeti.GrossHackingKeelKontsevichSignCoherence`, `TauCeti.ReadingSpeyerAcyclicRealRoot`
- `TauCeti.hasSkewSymmetricSignCoherence_iff_framed`, `TauCeti.hasSkewSymmetrizableSignCoherence_iff_framed`, `TauCeti.HasSkewSymmetricFramedSignCoherence.framedCMatrix_eq_cMatrix`, `TauCeti.HasSkewSymmetricFramedSignCoherence.det_framedCMatrix`, `TauCeti.HasSkewSymmetrizableSignCoherence.framedCMatrix_eq_cMatrix`, `TauCeti.HasSkewSymmetrizableSignCoherence.det_framedCMatrix`
- `TauCeti.HasReadingSpeyerAcyclicRealRoot.hasRealRootYSeedPattern`, `TauCeti.HasReadingSpeyerAcyclicRealRoot.hasSignCoherentYSeedPattern`, `TauCeti.HasReadingSpeyerAcyclicRealRoot.framedCMatrix_eq_cMatrix`, `TauCeti.HasReadingSpeyerAcyclicRealRoot.cartanBilinForm_self_eq_two_mul`, `TauCeti.HasReadingSpeyerAcyclicRealRoot.exists_isAdmissibleQuasiCartanCompanion`
- `TauCeti.hasSkewSymmetrizableSignCoherence_of_card_le_two`, `TauCeti.hasSkewSymmetricSignCoherence_of_card_le_two`, `TauCeti.hasSkewSymmetrizableFramedSignCoherence_of_card_le_two`, `TauCeti.hasSkewSymmetricFramedSignCoherence_of_card_le_two`, `TauCeti.hasReadingSpeyerAcyclicRealRoot_of_card_le_two`
- `TauCeti.not_isAdmissibleQuasiCartanCompanion_canonicalSeven_nil`, `TauCeti.canonicalYSeedCompanion_sevenTournamentMatrix_zero_one_two`, `TauCeti.not_isQuasiCartanCompanion_canonicalSeven_zero`, `TauCeti.cMatrix_sevenTournamentMatrix_zero_one_two_three`, `TauCeti.canonicalYSeedCompanion_sevenTournamentMatrix_zero_one_two_three_three`, `TauCeti.not_isCartanRealRoot_sevenTournamentMatrix_zero_one_two_three`, `TauCeti.not_hasRealRootYSeedPattern_sevenTournamentMatrix`, `TauCeti.matrixAtWord_ne_sevenTournamentMatrix_of_isSourceAdaptedWord`, `TauCeti.matrixAtWord_ne_sevenTournamentMatrix_of_hasReadingSpeyer`, `TauCeti.not_isAcyclicDiagram_matrixAtWord_sevenTournamentMatrix_of_hasReadingSpeyer`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Support Tilting Pairs, `g`-Vectors, and Bongartz Complements

`PaperLib.Algebra.ClusterScattering.SpeciesBongartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesBongartz.lean) · 78 public theorems · 18 definitions · 1,296 lines

This module develops the homological theory of support tilting tuples and Bongartz complements for representations of an acyclic $d$-skew-symmetrizable species $(B_0, d)$.

**Main declarations**

- `TauCeti.SpeciesRep.dimVecToGVec`, `TauCeti.SpeciesRep.sum_dimVecToGVec_mul_d_eq_eulerOp`, `TauCeti.SpeciesRep.dimVecToGVec_projRep`: the linear $g$-vector map, its Euler-form pairing identity, and standard-basis evaluation on indecomposable projectives.
- `TauCeti.SpeciesRep.InSubcat`, `TauCeti.SpeciesRep.InAdd`, `TauCeti.SpeciesRep.relProjSum`, `TauCeti.SpeciesRep.inAdd_piRep_indec_iff`, `TauCeti.SpeciesRep.relProj_inAdd_relProjSum`: vanishing subcategories $\mathcal{C}_Q$, additive closures $\mathrm{add}(U)$, and the characterization of relative projectives inside $\mathcal{C}_Q$.
- `TauCeti.SpeciesRep.SupportTilt`, `TauCeti.SpeciesRep.SupportTilt.gVec`, `TauCeti.SpeciesRep.SupportTilt.init`, `TauCeti.SpeciesRep.SupportTilt.restQ`, `TauCeti.SpeciesRep.SupportTilt.restRep`, `TauCeti.SpeciesRep.SupportTilt.rigid_complement_iso_of_mutual`, `TauCeti.SpeciesRep.SupportTilt.rigid_shift_unique`: support tilting $n$-tuples, their $g$-vectors, initial projective tuple, and complement uniqueness bounds.
- `TauCeti.SpeciesRep.SupportTilt.BongartzExt`, `TauCeti.SpeciesRep.SupportTilt.exists_bongartzExt`, `TauCeti.SpeciesRep.SupportTilt.bongartzComp`, `TauCeti.SpeciesRep.SupportTilt.iso_bongartzComp_of_ext1_zero`, `TauCeti.SpeciesRep.SupportTilt.isGreen`, `TauCeti.SpeciesRep.SupportTilt.bongartzComp_iso_of_agree_ne`: existence and uniqueness of the Bongartz complement $X_B(T, k)$ and the green/red direction predicate.

**Sources**: [Adachi, Iyama & Reiten 2013](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*; [Happel & Ringel 1982](https://doi.org/10.1090/s0002-9947-1982-0675063-2), *Tilted algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Bricks of Support Tilting Tuples, Exact Duality, and Sign Compatibility

`PaperLib.Algebra.ClusterScattering.SpeciesBricks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesBricks.lean) · 31 public theorems · 6 definitions · 1,240 lines

This module constructs the canonical bricks associated to a support tilting tuple `T` for an acyclic species `(B₀, d)` and proves the exact duality and sign-compatibility identities needed to match support-tilting mutation with tropical `c`-vector mutation:

1. **Minimal right `add(U)`-approximations** (`MinRightApprox U X`): existence via `Nat.find` on `totalDim`, identification `range g = trace U X`, and injectivity of a minimal right `add(U_i)`-approximation of `X_B(i) = bongartzComp T i`.
2. **Bricks and signed bricks** (`brick`, `sign`, `signedBrick`): `brick T i := (Subrep.trace (T.restRep i) (bongartzComp T i)).quotRep`, sitting in a short exact sequence `0 → U''_i → X_B(i) → brick T i → 0` with `U''_i ∈ add(U_i)`. We prove `Hom(U_i, B_i) = 0`, `Ext1(U_i, B_i) = 0`, `Ext1(B_i, B_i) = 0`, `dim End(B_i) = d i`, `eulerOp(B_i, B_i) = d i`, and invariance under agreement off `i`.
3. **Exact `g`-vector / signed-brick duality** (`gVec_mul_d_mul_signedBrick`): `∑ p, T.gVec j p * d p * signedBrick T i p = if j = i then d j else 0`.
4. **Sign-compatibility theorems (B1), (B2), (B3)** for `i ≠ j`:
- (B3): green `i`, red `j` ⟹ `Hom(B_i, B_j) = 0` and `Ext1(B_i, B_j) = 0`.
- (B1): green `i`, green `j` ⟹ `Hom(B_i, B_j) = 0` and `Ext1(B_i, B_j) = 0 ∨ Ext1(B_j, B_i) = 0`.
- (B2): red `i`, red `j` ⟹ `Hom(B_i, B_j) = 0` and `Ext1(B_i, B_j) = 0 ∨ Ext1(B_j, B_i) = 0`.

**Main declarations**

- `TauCeti.SpeciesRep.rigid_hom_zero_or_swap`, `TauCeti.SpeciesRep.eulerOp_zero_of_subsingleton`, `TauCeti.SpeciesRep.eulerOp_eq_finrank_hom_of_ext1_subsingleton`, `TauCeti.SpeciesRep.eulerOp_eq_neg_finrank_ext1_of_hom_subsingleton`, `TauCeti.SpeciesRep.eulerOp_add_left`, `TauCeti.SpeciesRep.eulerOp_shortExact_left`, `TauCeti.SpeciesRep.subrepTraceIsoQuotRep`: homological, Euler-form, and trace-quotient isomorphism helpers.
- `TauCeti.SpeciesRep.IsRightApprox`, `TauCeti.SpeciesRep.MinRightApprox`, `TauCeti.SpeciesRep.exists_minRightApprox`, `TauCeti.SpeciesRep.isRightApprox_range_eq_trace`: minimal right `add(U)`-approximations and trace-image identification.
- `TauCeti.SpeciesRep.SupportTilt.brick`, `TauCeti.SpeciesRep.SupportTilt.sign`, `TauCeti.SpeciesRep.SupportTilt.signedBrick`, `TauCeti.SpeciesRep.SupportTilt.exists_brick_shortExact`, `TauCeti.SpeciesRep.SupportTilt.brick_inSubcat`, `TauCeti.SpeciesRep.SupportTilt.hom_restRep_brick_subsingleton`, `TauCeti.SpeciesRep.SupportTilt.ext1_restRep_brick_subsingleton`, `TauCeti.SpeciesRep.SupportTilt.ext1_bongartzComp_brick_subsingleton`, `TauCeti.SpeciesRep.SupportTilt.ext1_brick_self_subsingleton`, `TauCeti.SpeciesRep.SupportTilt.finrank_hom_bongartzComp_brick`, `TauCeti.SpeciesRep.SupportTilt.finrank_end_brick`, `TauCeti.SpeciesRep.SupportTilt.brick_totalDim_ne_zero`, `TauCeti.SpeciesRep.SupportTilt.brick_dimVec_ne_zero`, `TauCeti.SpeciesRep.SupportTilt.brick_dimVec_nonneg`, `TauCeti.SpeciesRep.SupportTilt.eulerOp_brick_self`, `TauCeti.SpeciesRep.SupportTilt.brick_iso_of_agree_ne`, `TauCeti.SpeciesRep.SupportTilt.brick_dimVec_eq_of_agree_ne`: canonical bricks, signs, short exact sequences, endomorphism dimensions, and agreement invariance.
- `TauCeti.SpeciesRep.SupportTilt.gVec_mul_d_mul_signedBrick`: exact duality between `g`-vectors and signed brick dimension vectors.
- `TauCeti.SpeciesRep.SupportTilt.hom_restRep_brick_zero_of_ne_red`, `TauCeti.SpeciesRep.SupportTilt.brick_hom_ext1_zero_of_green_red`, `TauCeti.SpeciesRep.SupportTilt.brick_green_green`, `TauCeti.SpeciesRep.SupportTilt.brick_red_red`: brick orthogonality and sign-compatibility theorems (B1), (B2), and (B3).

**Sources**: [Adachi, Iyama & Reiten 2013](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Reading & Speyer 2015](https://doi.org/10.1093/imrn/rnv101), *Combinatorial Frameworks for Cluster Algebras*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Species Representation Category: Morphisms, Direct Sums, Subrepresentations, and Exactness

`PaperLib.Algebra.ClusterScattering.SpeciesCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesCategory.lean) · 98 public theorems · 64 definitions · 1,335 lines

This module develops the concrete category of finite-dimensional representations of an acyclic $\mathbb{F}_2$-species built in `AcyclicSpecies`: `RepHom`, `RepExt1` functoriality, `RepIso`, zero and simple representations, binary and finite direct sums (`prodRep`, `piRep`, `powRep`), subrepresentations, quotients, kernels, images, traces, and short exact sequences (`ShortExact`).

**Main declarations**

- `TauCeti.SpeciesRep.RepHom.apply`, `TauCeti.SpeciesRep.RepHom.mk'`, `TauCeti.SpeciesRep.RepHom.id`, `TauCeti.SpeciesRep.RepHom.comp`, `TauCeti.SpeciesRep.RepHom.postComp`, `TauCeti.SpeciesRep.RepHom.preComp`, `TauCeti.SpeciesRep.RepHom.IsMono`, `TauCeti.SpeciesRep.RepHom.IsEpi`, `TauCeti.SpeciesRep.RepHom.iter`: species morphism algebra, monomorphisms, epimorphisms, and endomorphism iterates.
- `TauCeti.SpeciesRep.cochain0PostComp`, `TauCeti.SpeciesRep.cochain0PreComp`, `TauCeti.SpeciesRep.cochain1PostComp`, `TauCeti.SpeciesRep.cochain1PreComp`, `TauCeti.SpeciesRep.RepExt1.mk`, `TauCeti.SpeciesRep.RepExt1.postComp`, `TauCeti.SpeciesRep.RepExt1.preComp`: cochain and $\mathrm{Ext}^1$ functoriality.
- `TauCeti.SpeciesRep.RepIso`, `TauCeti.SpeciesRep.RepIso.ofBijective`, `TauCeti.SpeciesRep.RepIso.homEquivRight`, `TauCeti.SpeciesRep.RepIso.homEquivLeft`, `TauCeti.SpeciesRep.RepIso.ext1EquivRight`, `TauCeti.SpeciesRep.RepIso.ext1EquivLeft`: isomorphisms of species representations and induced $\mathbb{F}_2$-linear equivalences.
- `TauCeti.SpeciesRep.zeroRep`, `TauCeti.SpeciesRep.simpleRep`, `TauCeti.SpeciesRep.prodRep`, `TauCeti.SpeciesRep.piRep`, `TauCeti.SpeciesRep.powRep`, `TauCeti.SpeciesRep.homProdRight`, `TauCeti.SpeciesRep.homProdLeft`, `TauCeti.SpeciesRep.ext1ProdRight`, `TauCeti.SpeciesRep.ext1ProdLeft`, `TauCeti.SpeciesRep.homPiRight`, `TauCeti.SpeciesRep.homPiLeft`, `TauCeti.SpeciesRep.ext1PiRight`, `TauCeti.SpeciesRep.ext1PiLeft`: zero, simple, binary, and finite direct-sum constructions.
- `TauCeti.SpeciesRep.Subrep`, `TauCeti.SpeciesRep.Subrep.toRep`, `TauCeti.SpeciesRep.Subrep.quotRep`, `TauCeti.SpeciesRep.Subrep.ker`, `TauCeti.SpeciesRep.Subrep.im`, `TauCeti.SpeciesRep.Subrep.trace`, `TauCeti.SpeciesRep.ShortExact`, `TauCeti.SpeciesRep.ShortExact.dimVec_eq`: subrepresentations, quotients, kernels, images, traces, and short exact sequences.

**Sources**: [Dlab & Ringel 1976](https://doi.org/10.1090/memo/0173), *Indecomposable representations of graphs and algebras*; [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Species Homology: Six-Term `Hom`/`Ext1` Exact Sequences, Heredity, and Universal Extensions

`PaperLib.Algebra.ClusterScattering.SpeciesHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesHomology.lean) · 35 public theorems · 12 definitions · 1,262 lines

This module constructs vertex-wise linear splittings of short exact sequences of species representations, concrete extensions `extRep ξ`, the canonical Yoneda class `ShortExact.extClass`, the covariant and contravariant six-term `Hom`/`Ext1` exact sequences (including heredity: surjectivity of `Ext1` pushforwards and pullbacks), splitting criteria, and right/minimal-left universal extensions.

**Main declarations**

- `TauCeti.SpeciesRep.extRep`, `TauCeti.SpeciesRep.extRepInl`, `TauCeti.SpeciesRep.extRepSnd`, `TauCeti.SpeciesRep.shortExact_extRep`: concrete extension representations $E_\xi$ built from 1-cochains and their canonical short exact sequences.
- `TauCeti.SpeciesRep.LinearSplit`, `TauCeti.SpeciesRep.ShortExact.linearSplit`, `TauCeti.SpeciesRep.LinearSplit.ofExtRep`, `TauCeti.SpeciesRep.LinearSplit.cocycle`, `TauCeti.SpeciesRep.LinearSplit.isoExtRep`, `TauCeti.SpeciesRep.LinearSplit.mk_cocycle_eq`: vertex-wise linear splittings, associated 1-cocycles, and splitting independence.
- `TauCeti.SpeciesRep.ShortExact.extClass`, `TauCeti.SpeciesRep.ShortExact.connCov`, `TauCeti.SpeciesRep.ShortExact.connContra`: Yoneda extension classes and covariant/contravariant connecting homomorphisms.
- `TauCeti.SpeciesRep.ShortExact.postComp_hom_injective`, `TauCeti.SpeciesRep.ShortExact.range_postComp_hom_eq_ker`, `TauCeti.SpeciesRep.ShortExact.range_postComp_hom_eq_ker_connCov`, `TauCeti.SpeciesRep.ShortExact.range_connCov_eq_ker_postComp`, `TauCeti.SpeciesRep.ShortExact.range_postComp_ext1_eq_ker`, `TauCeti.SpeciesRep.ShortExact.postComp_ext1_surjective`, `TauCeti.SpeciesRep.ShortExact.preComp_hom_injective`, `TauCeti.SpeciesRep.ShortExact.range_preComp_hom_eq_ker`, `TauCeti.SpeciesRep.ShortExact.range_preComp_hom_eq_ker_connContra`, `TauCeti.SpeciesRep.ShortExact.range_connContra_eq_ker_preComp`, `TauCeti.SpeciesRep.ShortExact.range_preComp_ext1_eq_ker`, `TauCeti.SpeciesRep.ShortExact.preComp_ext1_surjective`: covariant and contravariant six-term `Hom`/`Ext1` exact sequences and heredity.
- `TauCeti.SpeciesRep.ShortExact.splits_right_iff_extClass_eq_zero`, `TauCeti.SpeciesRep.ShortExact.splits_left_iff_extClass_eq_zero`, `TauCeti.SpeciesRep.ShortExact.isoProdOfSplitsRight`, `TauCeti.SpeciesRep.exists_univExt_right`, `TauCeti.SpeciesRep.exists_minUnivExt_left`: splitting criteria, right universal extensions, and minimal left universal extensions.
- `TauCeti.SpeciesRep.exists_nontrivial_linearSplit_split_and_nonsplit`: nontrivial rank-$2$ type-$A_2$ witness exhibiting both split and non-split short exact sequences with `LinearSplit`.

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dlab & Ringel 1976](https://doi.org/10.1090/memo/0173), *Indecomposable representations of graphs and algebras*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Krull–Schmidt Decomposition, Happel–Ringel Lemma, and Rigid Bound

`PaperLib.Algebra.ClusterScattering.SpeciesKrullSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesKrullSchmidt.lean) · 41 public theorems · 19 definitions · 1,421 lines

This module establishes the representation-theoretic structural pillars for finite-dimensional representations of an acyclic $\mathbb{F}_2$-species:

- Fitting's Lemma (`fittingIso`) and local endomorphism rings of indecomposable representations;
- Krull–Schmidt existence, direct-summand exchange, and uniqueness (`exists_indec_decomp`, `krullSchmidt_exchange`, `krullSchmidt_unique`);
- The Happel–Ringel mono/epi lemma (`happelRingel_mono_or_epi`) for indecomposables with $\mathrm{Ext}^1(Y, X) = 0$;
- Division-ring endomorphism algebras of rigid indecomposables, directedness (acyclicity of nonzero morphisms) for rigid pairwise non-isomorphic families, $\mathbb{Z}$-linear independence of their dimension vectors, and the cardinality bound $r + |Q| \le n$ (`card_rigid_add_card_le`).

**Main declarations**

- `TauCeti.SpeciesRep.RepHom.IsIso`, `TauCeti.SpeciesRep.RepHom.IsIso.toRepIso`, `TauCeti.SpeciesRep.RepIso.shearLower`, `TauCeti.SpeciesRep.RepIso.shearUpper`, `TauCeti.SpeciesRep.exists_iso_of_block_topLeft_isIso`: isomorphism characterization and direct-sum block-shear cancellation.
- `TauCeti.SpeciesRep.fittingKer`, `TauCeti.SpeciesRep.fittingIm`, `TauCeti.SpeciesRep.fittingIso`, `TauCeti.SpeciesRep.fittingRestrIm`, `TauCeti.SpeciesRep.fittingRestrIm_isIso`: Fitting decomposition of finite-dimensional endomorphisms.
- `TauCeti.SpeciesRep.IsIndec`, `TauCeti.SpeciesRep.IsIndec.end_isIso_or_nilpotent`, `TauCeti.SpeciesRep.IsIndec.end_not_isIso_add`, `TauCeti.SpeciesRep.exists_indec_decomp`, `TauCeti.SpeciesRep.krullSchmidt_exchange`, `TauCeti.SpeciesRep.exists_iso_of_indec_directSummand`, `TauCeti.SpeciesRep.krullSchmidt_unique`: local endomorphism rings and Krull–Schmidt theorem.
- `TauCeti.SpeciesRep.happelRingel_mono_or_epi`, `TauCeti.SpeciesRep.IsIndec.end_isIso_of_ne_zero`, `TauCeti.SpeciesRep.IsIndec.end_exists_leftInv`, `TauCeti.SpeciesRep.HasNonzeroHom`, `TauCeti.SpeciesRep.rigid_no_cycle`, `TauCeti.SpeciesRep.exists_sink_of_rigid`, `TauCeti.SpeciesRep.rigid_dimVec_linearIndep`, `TauCeti.SpeciesRep.card_rigid_add_card_le`: Happel–Ringel lemma, rigid acyclicity, linear independence, and cardinality bound.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Happel & Ringel 1982](https://doi.org/10.1090/s0002-9947-1982-0675063-2), *Tilted algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Projective and Simple Representations of an Acyclic Species

`PaperLib.Algebra.ClusterScattering.SpeciesProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesProjective.lean) · 27 public theorems · 20 definitions · 1,297 lines

This module constructs the indecomposable projective representations `projRep hB₀ hacyc v` and establishes basic properties of the simple representations `simpleRep hB₀ v` for an acyclic $d$-skew-symmetrizable integer matrix $B_0$.

**Main declarations**

- `TauCeti.SpeciesRep.EdgeSrc`, `TauCeti.SpeciesRep.edgeSrcDim`, `TauCeti.SpeciesRep.edgeSrcBasis`, `TauCeti.SpeciesRep.ExtSpace`, `TauCeti.SpeciesRep.ExtSpace.stepAct`, `TauCeti.SpeciesRep.ExtSpace.lift`: explicit bimodule extension step avoiding tensor-product diamond issues, with universal lifting property.
- `TauCeti.SpeciesRep.SpeciesPath`, `TauCeti.SpeciesRep.SpeciesPath.finite_of_acyclic`, `TauCeti.SpeciesRep.PathSpace`: directed paths in the opposite-oriented species, finiteness under `IsAcyclicDiagram B₀`, and iterated path extension spaces.
- `TauCeti.SpeciesRep.projRep`, `TauCeti.SpeciesRep.projGen`, `TauCeti.SpeciesRep.projLift`, `TauCeti.SpeciesRep.homProjEquiv`, `TauCeti.SpeciesRep.ext1_projRep_subsingleton`, `TauCeti.SpeciesRep.eulerOp_projRep`, `TauCeti.SpeciesRep.finrank_end_projRep`: projective representations $P_v$, Yoneda equivalence $\mathrm{Hom}(P_v, W) \simeq W_v$, projectivity, Euler pairing, and endomorphism dimension $d_v$.
- `TauCeti.SpeciesRep.radProj`, `TauCeti.SpeciesRep.radProjQuotIsoSimple`, `TauCeti.SpeciesRep.radProj_is_directSummand_of_succ`: radical subrepresentation $\mathrm{rad}(P_v)$ with $P_v / \mathrm{rad}(P_v) \cong S_v$ and direct-summand decomposition over projectives $P_u$ with $(B_0)_{u, v} > 0$.
- `TauCeti.SpeciesRep.finrank_end_simpleRep`, `TauCeti.SpeciesRep.isIndec_simpleRep`, `TauCeti.SpeciesRep.ext1_simpleRep_self_subsingleton`: endomorphism dimension, indecomposability, and self-rigidity of simple representations `simpleRep hB₀ v`.

**Sources**: [Dlab & Ringel 1976](https://doi.org/10.1090/memo/0173), *Indecomposable representations of graphs and algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Support Tilting Mutation and Exchange Sequences

`PaperLib.Algebra.ClusterScattering.SpeciesTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/SpeciesTilting.lean) · 23 public theorems · 6 definitions · 1,376 lines

This module constructs minimal left approximations, the exchange dichotomy, and support tilting mutation for acyclic species representations over finite extensions of `ZMod 2`.

**Main declarations**

- `TauCeti.SpeciesRep.IsLeftApprox`, `TauCeti.SpeciesRep.MinLeftApprox`, `TauCeti.SpeciesRep.exists_minLeftApprox`, `TauCeti.SpeciesRep.minLeftApprox_coker_no_summand_inAdd`: minimal left `add(U)`-approximations and the cokernel summand obstruction.
- `TauCeti.SpeciesRep.SupportTilt.exists_univExt_inAdd_of_nonIso_bongartz`: minimal left universal extension of a non-Bongartz indecomposable complement.
- `TauCeti.SpeciesRep.SupportTilt.CaseAWitness`, `TauCeti.SpeciesRep.SupportTilt.CaseBWitness`, `TauCeti.SpeciesRep.SupportTilt.exists_caseA_of_not_epi`, `TauCeti.SpeciesRep.SupportTilt.exists_caseB_of_epi`, `TauCeti.SpeciesRep.SupportTilt.exchangeCase`: Case A (representation complement) vs Case B (shifted projective complement) exchange dichotomy.
- `TauCeti.SpeciesRep.SupportTilt.bongartzComp_end_dim`, `TauCeti.SpeciesRep.SupportTilt.exists_exchange_seq_inl`, `TauCeti.SpeciesRep.SupportTilt.exists_exchange_seq_inr`, `TauCeti.SpeciesRep.SupportTilt.mutate`, `TauCeti.SpeciesRep.SupportTilt.mutate_isGreen_self`, `TauCeti.SpeciesRep.SupportTilt.mutate_gVec_self`: support tilting mutation, green/red flip, and unified `g`-vector exchange formula.

**Sources**: [Adachi, Iyama & Reiten 2013](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Happel & Ringel 1982](https://doi.org/10.1090/s0002-9947-1982-0675063-2), *Tilted algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Skowronski & Simson 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Tropical $Y$-Seeds, $c$-Matrix Unimodularity, and Sign-Coherent Patterns

`PaperLib.Algebra.ClusterScattering.TropicalSeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/TropicalSeed.lean) · 95 public theorems · 16 definitions · 819 lines

Flags: 1 formalization caveat

This module develops tropical $Y$-seed and $c$-matrix dynamics for cluster algebras and cluster scattering diagrams on top of `TauCeti.Algebra.Cluster.ExchangeMatrix.Mutation`.

**Main declarations**

- `TauCeti.cVectorSign`, `TauCeti.IsSignCoherentVec`, `TauCeti.cVectorSign_neg_of_isSignCoherentVec`
- `TauCeti.squareMatrixMutation`, `TauCeti.squareMatrixMutation_transpose`, `Matrix.IsSkewSymmetrizer.squareMatrixMutation`, `TauCeti.cMatrixMutation`, `TauCeti.cMatrixMutation_cMatrixMutation_of_isSignCoherentVec`
- `TauCeti.TropicalYSeed`, `TauCeti.initialYSeed`, `TauCeti.TropicalYSeed.mutate`, `TauCeti.ySeedAtWord`, `TauCeti.ySeedAtWord_singleton`, `TauCeti.matrixAtWord`, `TauCeti.matrixAtWord_cons`, `TauCeti.IsReducedWord`, `TauCeti.isReducedWord_pair`, `TauCeti.TropicalYSeed.IsSignCoherent`, `TauCeti.HasSignCoherentYSeedPattern`, `TauCeti.hasSignCoherentYSeedPattern_iff_forall_word`, `TauCeti.hasSignCoherentYSeedPattern_zero`
- `TauCeti.nonSkewSymmetrizablePairMatrix`, `TauCeti.nonSkewSymmetrizablePairMatrix_apply_self`, `TauCeti.not_isSkewSymmetrizer_nonSkewSymmetrizablePairMatrix`, `TauCeti.cMatrix_ySeedAtWord_nonSkewSymmetrizablePairMatrix`, `TauCeti.not_isSignCoherentVec_cMatrix_nonSkewSymmetrizablePairMatrix`, `TauCeti.not_hasSignCoherentYSeedPattern_nonSkewSymmetrizablePairMatrix`, `TauCeti.exists_not_hasSignCoherentYSeedPattern`
- `TauCeti.rowTransvectionNegMatrix`, `TauCeti.rowTransvectionNegMatrix_mul_self`, `TauCeti.det_rowTransvectionNegMatrix`, `TauCeti.det_cMatrix_ySeedAtWord`, `TauCeti.unimodularRowLinearEquiv`, `TauCeti.ySeedCMatrixLinearEquiv`, `TauCeti.linearIndependent_ySeedAtWord_cMatrix`, `TauCeti.span_ySeedAtWord_cMatrix_eq_top`, `TauCeti.ySeedAtWord_cMatrix_ne_zero`

**Sources**: [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Keller 2011](https://doi.org/10.4171/101-1/3), *On cluster theory and quantum dilogarithm identities*


### Multi-Index Convolutions and Truncated Weight-0 Operators `TruncOp1`

`PaperLib.Algebra.ClusterScattering.TruncatedOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/TruncatedOperator.lean) · 50 public theorems · 7 definitions · 622 lines

This file defines:

1. Multi-index degree `expDeg`, integer embedding `toIntVec`, coordinate box finsets `boxFinset`, degree-bounded finsets `degFinset`, and associative box-convolution reindexing (`sum_boxFinset_assoc`, `sum_boxFinset_symm`).
2. The `ℚ`-algebra `TruncOp1 B₀ L` of weight-0 formal operators truncated at degree `L`, together with nontriviality, nilpotency, `TruncOp1.exp`, `TruncOp1.log`, and their inversion, additivity, and conjugation identities.

**Main declarations**

- `TauCeti.expDeg`, `TauCeti.toIntVec`, `TauCeti.boxFinset`, `TauCeti.degFinset`, `TauCeti.sum_boxFinset_assoc`, `TauCeti.sum_boxFinset_symm`
- `TauCeti.TruncOp1`, `TauCeti.TruncOp1.instZero`, `TauCeti.TruncOp1.instAdd`, `TauCeti.TruncOp1.instNeg`, `TauCeti.TruncOp1.instSub`, `TauCeti.TruncOp1.instSMul`, `TauCeti.TruncOp1.instOne`, `TauCeti.TruncOp1.instMul`, `TauCeti.TruncOp1.instAddCommGroup`, `TauCeti.TruncOp1.instRing`, `TauCeti.TruncOp1.instAlgebra`, `TauCeti.TruncOp1.instNontrivial`
- `TauCeti.TruncOp1.pow_apply_eq_zero_of_lt`, `TauCeti.TruncOp1.pow_succ_eq_zero`, `TauCeti.TruncOp1.exp`, `TauCeti.TruncOp1.log`, `TauCeti.TruncOp1.log_exp`, `TauCeti.TruncOp1.exp_log`, `TauCeti.TruncOp1.exp_add_of_commute`, `TauCeti.TruncOp1.log_conj`, `TauCeti.TruncOp1.exp_conj`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Gross, Pandharipande & Siebert 2010](https://doi.org/10.1215/00127094-2010-025), *The tropical vertex*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


### Incoming Wall Neighborhoods and Codimension-2 Square Geometry

`PaperLib.Algebra.ClusterScattering.WallNeighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterScattering/WallNeighborhood.lean) · 15 public theorems · 4 definitions · 637 lines

This module builds the local hyperplane-arrangement geometry around incoming walls and codimension-2 wall intersections required to construct and mutate the formal cluster scattering diagram over `ℚ`:

- `NearNeg`: chamber pairs adjacent across `a₀` near `-p*(a₀)` (with prescribed `e_k`-sign when `p*(a₀)_k = 0`).
- `nearNeg_orth_paths`: connecting paths between `NearNeg` pairs using only walls orthogonal to `a₀` under `scSkewForm`.
- `exists_codim2_square`: codimension-2 square paths around `a₀^⊥ ∩ e_k^⊥` for the bounded-`n_k` lemma.

**Main declarations**

- `TauCeti.dotQ_neg_pStarQ`, `TauCeti.dotQ_neg_pStarQ_self`, `TauCeti.dotQ_neg_pStarQ_eq_zero_iff`, `TauCeti.weightedDotQ_self_pos`, `TauCeti.weightedDotQ_comm`, `TauCeti.toRatVec_ne_zero`, `TauCeti.dotQ_neg_right`: rational pairing identities linking `dotQ`, `pStarQ`, and `scSkewForm`.
- `TauCeti.NearNeg`, `TauCeti.ChamberPath.weakenCone`, `TauCeti.exists_nearNeg`, `TauCeti.exists_nearNeg_with_ek_sign`, `TauCeti.nearNeg_orth_paths`: incoming wall neighborhoods around `-p*(a₀)` and parallel orthogonal chamber paths.
- `TauCeti.exists_codim2_square`: codimension-2 square geometry around `a₀^⊥ ∩ e_k^⊥`.
- `TauCeti.exists_nearNeg_rank2`: non-vacuity witness exhibiting a `NearNeg` chamber pair on the rank-2 skew-symmetric type-$A_2$ exchange matrix.

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Orlik & Terao 1992](https://doi.org/10.1007/978-3-662-02772-1), *Arrangements of Hyperplanes*; [Gross 2011](https://doi.org/10.1090/cbms/114), *Tropical Geometry and Mirror Symmetry*


