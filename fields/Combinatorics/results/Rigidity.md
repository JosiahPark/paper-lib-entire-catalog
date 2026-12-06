# Rigidity

Area `PaperLib.Combinatorics.Rigidity` of DeepMind's PaperLib: 10 modules, 344 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsimowRothLamanMaxwell/LamanHennebergStress` | 35 | Bar-Joint Rigidity Matrix, Maxwell–Calladine Duality, Connelly Stress Rigidity, and Laman Theory |
| `BarJointLaman/MaxwellLamanRigidity` | 79 | Bar-Joint Frameworks, the Rigidity Matrix, Maxwell Counts, and Laman–Henneberg Rigidity |
| `CoincidentRigidity` | 52 | Coincident Framework Configurations, Coincident Closures, and $uv$-Admissible Contractions |
| `FrameworkStiffness/Basic` | 34 | Normalized Rigidity Matrices, Stiffness Matrices, and Rayleigh Spectral Bounds |
| `FrameworkStiffness/CompleteSpectrum` | 30 | Complete-Framework Stiffness Spectra and Multiplicity Bounds |
| `GlobalRigidityGluing` | 36 | Generic Global Rigidity of Graphs, Vertex-Cut Gluing, and Global Linking |
| `OrigamiFlatFold/CrimpRestackKey` | 29 | Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking Key and Order |
| `PlanarRigidPacking` | 16 | Planar Rigid Coverings and Spanning Rigid Graph Packings |
| `VertexSplittingGeneral` | 20 | General-Dimension Vertex Splitting and Infinitesimal Rigidity Gluing |
| `ZeroExtensionRigidity` | 13 | General-Dimension Zero-Extension Rigidity |

### Bar-Joint Rigidity Matrix, Maxwell–Calladine Duality, Connelly Stress Rigidity, and Laman Theory

`PaperLib.Combinatorics.Rigidity.AsimowRothLamanMaxwell.LamanHennebergStress` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/AsimowRothLamanMaxwell/LamanHennebergStress.lean) · 35 public theorems · 22 definitions · 1,498 lines

Unified matrix-analytic, static-duality, second-order stress, and combinatorial Henneberg–Laman theory for Euclidean bar-and-joint frameworks `(G, p)` in `ℝ^d` under standard Lean axioms:

1. **Edge-length map & rigidity matrix** (`barJointRigidityMatrix`): half-squared edge-length map `edgeLengthSqMap`, Fréchet derivative matching `barJointRigidityMatrix G p`, trivial flex subspace dimension `d(d + 1)/2`, and rank characterization of infinitesimal rigidity.
2. **Maxwell sparsity & Calladine index** (`maxwellRule_infinitesimalRigid_edgeLowerBound`, `maxwellRule_minimalRigid_sparsity`, `calladine_index_formula`): edge lower bound `d|V| - d(d + 1)/2 ≤ |E|`, `(d, C(d + 1, 2))` tightness for minimally rigid frameworks, and Calladine's signed index identity.
3. **Roth–Whiteley static–infinitesimal duality** (`equilibriumStress_kernel_dual_staticRigidity`): equilibrium loads, `ker Rᵀ ≃ₗ equilibriumStress`, `range Rᵀ ≤ equilibriumLoadSubmodule`, and `IsStaticallyRigid G p ↔ IsInfinitesimallyRigid G p`.
4. **Asimow–Roth local rigidity & Connelly second-order / PSD stress rigidity**: local rigidity from infinitesimal rigidity, `IsSecondOrderFlex`, `IsSecondOrderRigid`, Connelly's second-order stress-energy obstruction, and PSD stress-matrix sufficiency for second-order and universal rigidity.
5. **Henneberg Type-I/II preservation** (`hennebergZeroOne_preserves_lamanSparsityRigid`): `(2, 3)`-sparsity (`IsLamanSparse`), Laman tightness (`IsLamanGraph`), and Henneberg Type-I/II (`hennebergZero`, `hennebergOne`) preservation of sparsity, Laman tightness, and planar infinitesimal rigidity.
6. **Concrete non-vacuity witnesses**: `C_4` (with an unresolvable equilibrium load), `K_4` (with PSD rank-1 Cauchy stress and `|E| = 6`), and the diamond `K_4 - e` (minimally rigid and Laman).

**Public declarations** (extracted from source; the module docstring lists none)

`flattenVelocityEquiv`, `flattenVelocityEquiv_apply`, `flattenVelocityEquiv_symm_apply`, `edgeLengthSqMap`, `edgeLengthSqMap_apply_mk`, `barJointRigidityMatrix`, `barJointRigidityMatrix_def`, `barJointRigidityMatrix_apply_left`, `barJointRigidityMatrix_apply_right`, `barJointRigidityMatrix_apply_of_not_mem`, `barJointRigidityMatrix_mulVec_flatten_mk`, `edgeLengthSqDerivCLM`, `edgeLengthSqDerivCLM_apply`, `hasFDerivAt_edgeLengthSqMap`, `trivialFlexFlatSpace`, `mem_trivialFlexFlatSpace_iff`, `mem_ker_barJointRigidityMatrix_iff`, `trivialFlexFlatSpace_le_ker_barJointRigidityMatrix`, `finrank_trivialFlexFlatSpace_of_affineSpan_eq_top`, `kerBarJointRigidityMatrixEquivFlex`, `kerBarJointRigidityMatrixEquivFlex_apply`, `rank_barJointRigidityMatrix_eq_finrank_range_asimowRoth`, `isInfinitesimallyRigid_iff_ker_barJointRigidityMatrix_eq_trivialFlexFlatSpace`, `isInfinitesimallyRigid_iff_rank_barJointRigidityMatrix`, `maxwellRule_infinitesimalRigid_edgeLowerBound`, `maxwellRule_minimalRigid_sparsity`, `calladine_index_formula`, `IsEquilibriumLoad`, `isEquilibriumLoad_iff`, `equilibriumLoadSubmodule`, `mem_equilibriumLoadSubmodule_iff`, `IsStaticallyRigid`, `isStaticallyRigid_iff`, `kerTransposeBarJointRigidityMatrixEquivStress`, `finrank_ker_transpose_eq_finrank_equilibriumStress`, `range_transpose_barJointRigidityMatrix_le_equilibriumLoadSubmodule`, `isStaticallyRigid_iff_isInfinitesimallyRigid`, `equilibriumStress_kernel_dual_staticRigidity`, `isLocallyRigid_of_isInfinitesimallyRigid`, `IsSecondOrderFlex` …

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*; [Roth & Whiteley 1981](https://doi.org/10.1090/s0002-9947-1981-0610958-6), *Tensegrity Frameworks*; [Connelly & Whiteley 1996](https://doi.org/10.1137/s0895480192229236), *Second-Order Rigidity and Prestress Stability for Tensegrity Frameworks*; [Connelly 1982](https://doi.org/10.1007/bf01404753), *Rigidity and energy*


### Bar-Joint Frameworks, the Rigidity Matrix, Maxwell Counts, and Laman–Henneberg Rigidity

`PaperLib.Combinatorics.Rigidity.BarJointLaman.MaxwellLamanRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/BarJointLaman/MaxwellLamanRigidity.lean) · 79 public theorems · 18 definitions · 1,337 lines

This module develops the canonical matrix-theoretic and combinatorial interface for Euclidean bar-joint frameworks `F = (G, p)` in `ℝ^d` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Bar-joint frameworks and the `|E| × d|V|` rigidity matrix**: We package a simple graph `G` and vertex configuration `p : V → EuclideanSpace ℝ (Fin d)` as `PaperLib.Combinatorics.Rigidity.BarJointFramework V d`, construct the explicit undirected `|E| × d|V|` rigidity matrix `PaperLib.Combinatorics.Rigidity.rigidityMatrix F`, and establish its linear-algebraic equivalence with `EuclideanGeometry.asimowRothRigidityMap` and `EuclideanGeometry.undirectedRigidityRow` via `flattenVelocityEquiv`.
2. **Trivial Euclidean flexes and infinitesimal rigidity**: We define `PaperLib.Combinatorics.Rigidity.IsInfinitesimallyRigid F`, prove its monotonicity under graph inclusion and invariance under Euclidean affine isometries and graph isomorphisms, and characterize infinitesimal rigidity for affinely spanning configurations via `rank R(F) + d(d+1)/2 = d|V|`.
3. **Equilibrium self-stresses and Maxwell–Calladine duality**: We establish a linear isomorphism between `ker R(F)ᵀ` and the space of equilibrium self-stresses `EuclideanGeometry.equilibriumStressSubmodule F.graph F.pos`, and prove the Maxwell–Calladine rank-nullity count in both natural-number and signed-integer form.
4. **Maxwell's necessary `(d, C(d+1, 2))`-sparsity and tightness theorem**: We prove `PaperLib.Combinatorics.Rigidity.maxwell_sparsity_count_necessary`, showing that every minimally infinitesimally rigid framework on `|V| ≥ d` vertices in `ℝ^d` has a `(d, C(d+1, 2))`-tight graph, full row rank `rank R(F) = |E|`, and zero equilibrium self-stresses `ker R(F)ᵀ = ⊥`.
5. **Henneberg type-0 / type-1 preservation, generic Laman characterization, and witnesses**: We prove `PaperLib.Combinatorics.Rigidity.henneberg_zeroOne_preserves_lamanRigidity`, deduce the generic planar Laman characterization `laman_generic_minimalRigidity_iff`, and exhibit canonical planar realizations (`K₃`, the flexible unit square `C₄`, the stressed complete graph `K₄`, and the diamond `K₄ - e` obtained by a Henneberg type-0 extension from `K₃`).

**Main definitions**

- `PaperLib.Combinatorics.Rigidity.BarJointFramework`, `PaperLib.Combinatorics.Rigidity.BarJointFramework.deleteEdge`, `PaperLib.Combinatorics.Rigidity.BarJointFramework.compAffineIsometry`, `PaperLib.Combinatorics.Rigidity.BarJointFramework.comapIso`: Euclidean bar-joint framework carrier and structural operations.
- `PaperLib.Combinatorics.Rigidity.flattenVelocityEquiv`, `PaperLib.Combinatorics.Rigidity.rigidityMatrix`, `PaperLib.Combinatorics.Rigidity.kerRigidityMatrixEquivFlex`: velocity flattening and explicit `|E| × d|V|` rigidity matrix.
- `PaperLib.Combinatorics.Rigidity.IsInfinitesimallyRigid`, `PaperLib.Combinatorics.Rigidity.trivialFlexSpace`, `PaperLib.Combinatorics.Rigidity.IsMinimallyInfinitesimallyRigid`: infinitesimal and minimal infinitesimal rigidity.
- `PaperLib.Combinatorics.Rigidity.edgeStressToSymStress`, `PaperLib.Combinatorics.Rigidity.symStressToEdgeStress`, `PaperLib.Combinatorics.Rigidity.kerTransposeRigidityMatrixEquivStress`: edge-indexed vs. symmetric self-stress correspondence.
- `PaperLib.Combinatorics.Rigidity.triangleConfig`, `PaperLib.Combinatorics.Rigidity.triangleFramework`, `PaperLib.Combinatorics.Rigidity.unitSquareCycleFramework`, `PaperLib.Combinatorics.Rigidity.unitSquareCompleteFramework`, `PaperLib.Combinatorics.Rigidity.diamondFramework`: canonical planar frameworks.

**Main results**

- `PaperLib.Combinatorics.Rigidity.rigidityMatrix_mulVec_flattenVelocityEquiv`, `PaperLib.Combinatorics.Rigidity.rank_rigidityMatrix_eq_finrank_range_asimowRoth`: equivalence between `rigidityMatrix` and `EuclideanGeometry.asimowRothRigidityMap`.
- `PaperLib.Combinatorics.Rigidity.IsInfinitesimallyRigid.mono`, `PaperLib.Combinatorics.Rigidity.isInfinitesimallyRigid_compAffineIsometry_iff`, `PaperLib.Combinatorics.Rigidity.isInfinitesimallyRigid_comapIso_iff`, `PaperLib.Combinatorics.Rigidity.isInfinitesimallyRigid_iff_rank_rigidityMatrix`: invariance and rank characterization of infinitesimal rigidity.
- `PaperLib.Combinatorics.Rigidity.maxwell_calladine_count`, `PaperLib.Combinatorics.Rigidity.maxwell_calladine_int_of_affineSpan_eq_top`: Maxwell–Calladine rank-nullity and signed index formulas.
- Under `PaperLib.Combinatorics.Rigidity`: `maxwell_sparsity_count_necessary`, `rank_rigidityMatrix_eq_card_edgeSet_of_isMinimallyInfinitesimallyRigid`, `ker_transpose_rigidityMatrix_eq_bot_of_isMinimallyInfinitesimallyRigid`: Maxwell's necessary sparsity count, full row rank, and absence of self-stresses.
- `PaperLib.Combinatorics.Rigidity.henneberg_zeroOne_preserves_lamanRigidity`, `PaperLib.Combinatorics.Rigidity.laman_generic_minimalRigidity_iff`: Henneberg preservation and Laman's generic planar characterization.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Coincident Framework Configurations, Coincident Closures, and $uv$-Admissible Contractions

`PaperLib.Combinatorics.Rigidity.CoincidentRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/CoincidentRigidity.lean) · 52 public theorems · 9 definitions · 1,449 lines

Develops Euclidean frameworks with two coincident vertices $u, v \in V$, generic $uv$-coincident configurations, $uv$-coincident $d$-rigidity of graphs, the $uv$-coincident closure $\mathrm{cl}_d^{uv}(G)$, edge-contraction reduction along $uv$ and along $uv$-admissible edges, and coincident rigidity gluing.

**Main declarations**

- `EuclideanGeometry.IsCoincidentConfig`, `EuclideanGeometry.IsGenericCoincidentConfig`, `EuclideanGeometry.exists_isGenericCoincidentConfig`, `EuclideanGeometry.linearIndepOn_undirectedRigidityRow_of_isGenericCoincidentConfig`, `EuclideanGeometry.finrank_range_asimowRothRigidityMap_le_of_isGenericCoincidentConfig`, `EuclideanGeometry.finrank_range_asimowRothRigidityMap_eq_of_isGenericCoincidentConfig`.
- `EuclideanGeometry.IsCoincidentRigid`, `SimpleGraph.IsCoincidentRigidGraph`, `SimpleGraph.not_isCoincidentRigidGraph_of_card_le`, `SimpleGraph.isCoincidentRigidGraph_iff_forall_isGenericCoincidentConfig`.
- `SimpleGraph.coincidentClosure`, `SimpleGraph.le_coincidentClosure`, `SimpleGraph.infinitesimalFlexSubmodule_coincidentClosure_eq`, `SimpleGraph.isInfinitesimallyRigid_coincidentClosure_iff`, `SimpleGraph.isCoincidentRigidGraph_coincidentClosure_iff`, `SimpleGraph.isCoincidentRigidGraph_of_subgraph_coincidentClosure`.
- `SimpleGraph.IsCoincidentRigidGraph.contractEdge`, `SimpleGraph.isCoincidentRigidGraph_of_contractEdge_of_ncard_inter`, `SimpleGraph.isCoincidentRigidGraph_iff_contractEdge_of_ncard_inter`, `SimpleGraph.isCoincidentRigidGraph_of_rigid_subgraphs`.
- `SimpleGraph.IsUVAdmissible`, `SimpleGraph.IsUVAdmissible.isCoincidentRigidGraph_of_contractEdge`.
- Nontrivial positive and negative witnesses on `Fin 4`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Guler & Jackson 2022](https://doi.org/10.1007/s00373-022-02540-9), *Coincident Rigidity of 2-Dimensional Frameworks*; [Cruickshank, Jackson & Tanigawa 2022](https://doi.org/10.1007/s00454-022-00459-9), *Vertex Splitting, Coincident Realisations, and Global Rigidity of Braced Triangulations*; [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*


### Normalized Rigidity Matrices, Stiffness Matrices, and Rayleigh Spectral Bounds

`PaperLib.Combinatorics.Rigidity.FrameworkStiffness.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/FrameworkStiffness/Basic.lean) · 34 public theorems · 8 definitions · 764 lines

Flags: 1 formalization caveat

Normalized edge directions, undirected normalized rigidity matrices, symmetric positive-semidefinite stiffness matrices (rigidity Laplacians), quadratic-form and vertex-wise action formulas, the Euclidean pairwise-distance identity, and a variational Rayleigh-quotient spectral criterion for the largest and second-largest eigenvalues of real symmetric matrices.

**Main definitions**

- `PaperLib.EuclideanGeometry.normalizedEdgeDir`: unit edge-direction vector $(p(u) - p(v)) / \|p(u) - p(v)\|$ (totalized to $0$ when $p(u) = p(v)$).
- `PaperLib.EuclideanGeometry.normalizedRigidityCol`: undirected normalized edge vector $(1_u - 1_v) \otimes d_{uv} \in \mathbb{R}^{V \times \mathrm{Fin}\,d}$.
- `PaperLib.EuclideanGeometry.normalizedRigidityMatrix`: normalized rigidity matrix $R(G, p) \in \mathbb{R}^{(V \times \mathrm{Fin}\,d) \times E(G)}$.
- `PaperLib.EuclideanGeometry.stiffnessMatrix`: stiffness matrix (rigidity Laplacian) $L(G, p) = R(G, p) R(G, p)^T$.
- `PaperLib.EuclideanGeometry.blockFlatten`, `PaperLib.EuclideanGeometry.blockUnflatten`: mutually inverse coordinate identifications between $(\mathbb{R}^d)^V$ and $\mathbb{R}^{V \times \mathrm{Fin}\,d}$.

**Main results**

- `PaperLib.EuclideanGeometry.isSymm_stiffnessMatrix`, `PaperLib.EuclideanGeometry.isHermitian_stiffnessMatrix`, `PaperLib.EuclideanGeometry.posSemidef_stiffnessMatrix`: symmetry, Hermiticity, and positive semidefiniteness of $L(G, p)$.
- `PaperLib.EuclideanGeometry.dotProduct_stiffnessMatrix_mulVec`, `PaperLib.EuclideanGeometry.dotProduct_stiffnessMatrix_top_mulVec_lt`, `PaperLib.EuclideanGeometry.dotProduct_stiffnessMatrix_top_mulVec_half`, `PaperLib.EuclideanGeometry.stiffnessMatrix_mulVec_apply`, `PaperLib.EuclideanGeometry.stiffnessMatrix_top_mulVec_apply`, `PaperLib.EuclideanGeometry.sum_stiffnessMatrix_mulVec_eq_zero`: quadratic-form, vertex-block action, and zero-sum range identities for $L(G, p)$ and $L(K_n, p)$.
- `PaperLib.EuclideanGeometry.half_inner_sum_Ioi_norm_sub_sq`, `PaperLib.EuclideanGeometry.inner_sum_Ioi_norm_sub_sq`: Euclidean pairwise-distance identities.
- `PaperLib.Matrix.IsSymm.eigenvalues_or_le_of_eigenvector_rayleigh`, `PaperLib.Matrix.IsSymm.eigenvalues₀_zero_eq_of_eigenvector_rayleigh`, `PaperLib.Matrix.IsSymm.eigenvalues₀_le_of_eigenvector_rayleigh`, `PaperLib.Matrix.IsSymm.eigenvalues₀_one_eq_of_eigenvector_rayleigh`: variational Rayleigh-quotient criterion for the largest and second-largest eigenvalues of real symmetric matrices.

**Literature-linked results**

- *theorem, close match* — Symmetry, positive semidefiniteness, quadratic-form action, translational kernel, and Rayleigh-quotient eigenvalue bounds for framework stiffness matrices. (34 declarations; Asimow & Roth 1978; Connelly 1982)

**Sources**: [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*; [Connelly 1982](https://doi.org/10.1007/bf01404753), *Rigidity and energy*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*


### Complete-Framework Stiffness Spectra and Multiplicity Bounds

`PaperLib.Combinatorics.Rigidity.FrameworkStiffness.CompleteSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/FrameworkStiffness/CompleteSpectrum.lean) · 30 public theorems · 6 definitions · 876 lines

Spectral characterization of complete bar-and-joint frameworks $(K_n, p)$ in $\mathbb{R}^d$: characteristic-polynomial root multiplicity versus eigenspace dimension for real symmetric matrices, the Jordán–Tanigawa largest-eigenvalue theorem, positive definiteness of the centered unit-sphere frame operator, the Lew–Nevo–Peled–Raz multiplicity lower bound for $n/2$, and explicit unit-sphere configurations illustrating the hypotheses.

**Main definitions**

- `PaperLib.EuclideanGeometry.frameMatrix`: configuration frame operator $M(p) = n I_d - \sum_{i=0}^{n-1} p(i) p(i)^T$.
- `PaperLib.EuclideanGeometry.regularTriangleConfig`: regular unit triangle on `Fin 3` in $\mathbb{R}^2$.
- `PaperLib.EuclideanGeometry.antipodalPairConfig`: antipodal unit-vector pair on `Fin 2` in $\mathbb{R}^2$.

**Main results**

- `PaperLib.Matrix.IsSymm.count_roots_charpoly_eq_finrank_eigenspace`, `PaperLib.Matrix.IsSymm.exists_eigenvector_of_pos_count_roots`: equality between characteristic polynomial root multiplicity and eigenspace dimension for real symmetric matrices.
- `PaperLib.EuclideanGeometry.stiffnessMatrix_top_mulVec_sub_mean`, `PaperLib.EuclideanGeometry.stiffnessMatrix_top_mulVec_of_sum_eq_zero`, `PaperLib.EuclideanGeometry.dotProduct_stiffnessMatrix_top_mulVec_le`, `PaperLib.EuclideanGeometry.eigenvalue_le_card_of_stiffnessMatrix_top`, `PaperLib.EuclideanGeometry.eigenvalues₀_zero_stiffnessMatrix_top`: Jordán–Tanigawa largest-eigenvalue theorem for complete-graph stiffness matrices $L(K_n, p)$.
- `PaperLib.EuclideanGeometry.isSymm_frameMatrix`, `PaperLib.EuclideanGeometry.isHermitian_frameMatrix`, `PaperLib.EuclideanGeometry.dotProduct_frameMatrix_mulVec`, `PaperLib.EuclideanGeometry.posDef_frameMatrix`: positive definiteness of $M(p)$ for unit-sphere configurations with at least three distinct points.
- `PaperLib.EuclideanGeometry.three_le_of_three_le_ncard_range`, `PaperLib.EuclideanGeometry.two_le_dim_of_unit_sphere_three_le_ncard`, `PaperLib.EuclideanGeometry.finrank_eigenspace_half_card_stiffnessMatrix_top`, `PaperLib.EuclideanGeometry.count_roots_half_card_stiffnessMatrix_top`, `PaperLib.EuclideanGeometry.exists_eigenvector_half_card_stiffnessMatrix_top`: Lew–Nevo–Peled–Raz multiplicity lower bound of $n - 1$ for the eigenvalue $n/2$.
- `PaperLib.EuclideanGeometry.two_le_count_roots_stiffnessMatrix_top_regularTriangleConfig`, `PaperLib.EuclideanGeometry.count_roots_one_stiffnessMatrix_top_antipodalPairConfig`: explicit regular-triangle and antipodal-pair spectral examples.

**Literature-linked results**

- *theorem, close match* — Spectral bounds, frame-matrix positive definiteness on centered unit-sphere configurations, and eigenvalue n/2 multiplicity formulas for complete-graph stiffness matrices. (30 declarations; Jordán & Tanigawa 2022; Lew, Nevo, Peled & Raz 2022; Asimow & Roth 1978)

**Sources**: [Jordán & Tanigawa 2022](https://doi.org/10.1137/20m1349849), *Rigidity of Random Subgraphs and Eigenvalues of Stiffness Matrices*; [Lew, Nevo, Peled & Raz 2022](https://doi.org/10.1112/blms.12740), *Sharp threshold for rigidity of random graphs*; [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*


### Generic Global Rigidity of Graphs, Vertex-Cut Gluing, and Global Linking

`PaperLib.Combinatorics.Rigidity.GlobalRigidityGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/GlobalRigidityGluing.lean) · 36 public theorems · 7 definitions · 1,155 lines

This module develops graph-level generic $d$-dimensional global rigidity, vertex-cut gluing across complete overlaps of size at least $d + 1$, globally linked vertex pairs, and hyperplane-reflection obstructions to global linking, all under standard Lean axioms:

1. **General-$d$ symbolic stress-rank specialization and generic invariance**: `EuclideanGeometry.exists_stressMatrix_rank_generic_of_exists_dim` generalizes symbolic Cramer/adjugate stress-basis specialization from $\mathbb{R}^2$ to arbitrary $\mathbb{R}^d$, yielding `EuclideanGeometry.isGloballyRigid_iff_of_isGenericConfig` for all finite graphs and all dimensions $d \in \mathbb{N}$.
2. **Graph-level generic global rigidity (`SimpleGraph.IsGloballyRigidGraph`)**: monotonicity, graph-isomorphism invariance, equivalence across all generic configurations, reduction to $d$-rigidity (`SimpleGraph.IsGloballyRigidGraph.isRigidGraph`), small-graph characterization (`SimpleGraph.isGloballyRigidGraph_iff_eq_top_of_card_le`), and Hendrickson's necessary conditions (`SimpleGraph.IsGloballyRigidGraph.hendrickson`).
3. **Gluing theorem (`SimpleGraph.isGloballyRigidGraph_sup_iff`)**: if $G_1$ and $G_2$ are supported on $S_1, S_2 \subseteq V$ with $S_1 \cup S_2 = V$, $|S_1|, |S_2| \ge d + 1$, and both $G_1[S_1]$ and $G_2[S_2]$ are globally $d$-rigid ($d \ge 1$), then $G_1 \sqcup G_2$ is globally $d$-rigid if and only if $|S_1 \cap S_2| \ge d + 1$.
4. **Globally linked pairs and closure**: `SimpleGraph.IsGloballyLinked` and `SimpleGraph.globallyLinkedClosure`, idempotence of the closure, edge-addition invariance for globally linked pairs, characterization of global rigidity via `globallyLinkedClosure G d = ⊤`, and the hyperplane-folding non-linking obstruction across vertex cuts of size at most $d$ (`SimpleGraph.not_isGloballyLinked_of_isSeparator`).
5. **Nontrivial witnesses**: $\mathrm{Fin}\,4$, $\mathrm{Fin}\,5$, and $\mathrm{Fin}\,6$ witnesses separating $K_4$, the planar diamond, two $K_3$'s glued along an edge, two $K_4$'s glued along a triangle, and two $K_4$'s glued along an edge in $\mathbb{R}^2$.

**Main declarations**

- `EuclideanGeometry.exists_stressMatrix_rank_generic_of_exists_dim`, `EuclideanGeometry.isGloballyRigid_iff_of_isGenericConfig`
- `SimpleGraph.IsGloballyRigidGraph`, `SimpleGraph.isGloballyRigidGraph_iff_forall_isGenericConfig`, `SimpleGraph.IsGloballyRigidGraph.isRigidGraph`, `SimpleGraph.isGloballyRigidGraph_iff_eq_top_of_card_le`, `SimpleGraph.IsGloballyRigidGraph.hendrickson`, `SimpleGraph.isGloballyRigidGraph_sup_iff`
- `SimpleGraph.IsGloballyLinked`, `SimpleGraph.globallyLinkedClosure`, `SimpleGraph.le_globallyLinkedClosure`, `SimpleGraph.globallyLinkedClosure_idem`, `SimpleGraph.isGloballyRigidGraph_iff_globallyLinkedClosure_eq_top`, `SimpleGraph.isGloballyRigidGraph_addEdge_iff_of_isGloballyLinked`, `SimpleGraph.not_isGloballyLinked_of_isSeparator`

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Connelly 2005](https://doi.org/10.1007/s00454-004-1124-4), *Generic Global Rigidity*; [Jackson & Jordán 2005](https://doi.org/10.1016/j.jctb.2004.11.002), *Connected rigidity matroids and unique realizations of graphs*; [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*


### Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking Key and Order

`PaperLib.Combinatorics.Rigidity.OrigamiFlatFold.CrimpRestackKey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/OrigamiFlatFold/CrimpRestackKey.lean) · 29 public theorems · 4 definitions · 921 lines

Definitions and structural order lemmas for the backward 3-bucket lexicographic restacking construction in exact single-vertex crimp reduction:

- `permOfInjectiveKey` turning any injective key into a permutation preserving `<`, betweenness, and `IntervalsCross`,
- `restackBucket` assigning every kept sector to bucket `0`, `1` (sector `0`), or `2`,
- bucket elimination lemmas (`restackBucket_eq_zero_elim`, `restackBucket_eq_two_elim`),
- endpoint bounds (`restack_endpoint_props`), pair separation (`restack_pair_two_zero`),
- component-locking lemmas (`restack_G1L_lock`, `restack_G2R_lock`),
- boundary bucket characterizations (`restackBucket_ulast_iff`, `restackBucket_u1_iff`),
- and the key monotonicity equivalence (`restackKey_crease_lt_iff`).

**Main declarations**

- `permOfInjectiveKey`, `permOfInjectiveKey_lt_iff`, `permOfInjectiveKey_between_iff`, `permOfInjectiveKey_intervalsCross_iff`.
- `restackBucket`, `restackKey`, `restackSecOf`.
- `restackBucket_eq_zero_elim`, `restackBucket_eq_two_elim`, `restack_endpoint_props`, `restack_pair_two_zero`, `restack_G1L_lock`, `restack_G2R_lock`, `restack_no_two_to_zero_crease`, `restackBucket_ulast_iff`, `restackBucket_u1_iff`, `restackKey_crease_lt_iff`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in PaperLib.OrigamiFlatFold (CrimpRestackKey) (Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking Key and Order). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in PaperLib.OrigamiFlatFold (CrimpRestackKey) (Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking Key and Order). (14 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Planar Rigid Coverings and Spanning Rigid Graph Packings

`PaperLib.Combinatorics.Rigidity.PlanarRigidPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/PlanarRigidPacking.lean) · 16 public theorems · 2 definitions · 640 lines

This module develops planar rigid coverings (`SimpleGraph.IsRigidCovering`), the Nash--Williams and Lovász--Yemini covering rank formula for the generic $2$-rigidity matroid (`SimpleGraph.rigidityRank_two_le_sum_covering`, `SimpleGraph.exists_rigidityRank_two_eq_sum_covering`), edge-disjoint packings of $k$ spanning $2$-rigid subgraphs (`SimpleGraph.HasSpanningRigidPacking`), the matroid-union characterization (`SimpleGraph.hasSpanningRigidPacking_iff_finUnionOn_rank_eq`), the covering sufficiency theorem (`SimpleGraph.hasSpanningRigidPacking_of_forall_covering`), $2$-vertex-connectivity of $2$-rigid graphs (`SimpleGraph.IsRigidGraph.isVertexConnected_two`), and concrete witnesses on $K_4$, $C_4$, $K_8$, and intersecting $K_4$ cliques.

**Main declarations**

- `SimpleGraph.IsRigidCovering`, `SimpleGraph.isRigidCovering_def`, `SimpleGraph.isRigidCovering_iff`.
- `SimpleGraph.rigidityRank_two_le_sum_covering`, `SimpleGraph.exists_rigidityRank_two_eq_sum_covering`.
- `SimpleGraph.HasSpanningRigidPacking`, `SimpleGraph.hasSpanningRigidPacking_def`, `SimpleGraph.hasSpanningRigidPacking_zero`, `SimpleGraph.hasSpanningRigidPacking_one_iff`, `SimpleGraph.HasSpanningRigidPacking.mono`, `SimpleGraph.HasSpanningRigidPacking.anti`.
- `SimpleGraph.hasSpanningRigidPacking_iff_finUnionOn_rank_eq`, `SimpleGraph.hasSpanningRigidPacking_of_forall_covering`.
- `SimpleGraph.IsRigidGraph.isVertexConnected_two`.
- `SimpleGraph.isRigidCovering_top_fin_four`, `SimpleGraph.hasSpanningRigidPacking_top_fin_four_one`, `SimpleGraph.hasSpanningRigidPacking_top_fin_eight_two`, `SimpleGraph.not_hasSpanningRigidPacking_cycleGraph_four_one`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Lovász & Yemini 1982](https://doi.org/10.1137/0603009), *On Generic Rigidity in the Plane*; [Whiteley 1988](https://doi.org/10.1137/0401025), *The Union of Matroids and the Rigidity of Frameworks*; [Jackson & Jordán 2005](https://doi.org/10.1016/j.jctb.2004.11.002), *Connected rigidity matroids and unique realizations of graphs*


### General-Dimension Vertex Splitting and Infinitesimal Rigidity Gluing

`PaperLib.Combinatorics.Rigidity.VertexSplittingGeneral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/VertexSplittingGeneral.lean) · 20 public theorems · 3 definitions · 1,286 lines

Generalizes vertex splitting from two-dimensional edge-chromatic criticality to arbitrary Euclidean dimension $d \ge 1$, establishes Whiteley's vertex-splitting theorem for infinitesimal and generic $d$-rigidity, and proves the infinitesimal and generic $d$-rigidity gluing characterizations for unions of two graphs overlapping on at least $d$ vertices.

**Main declarations**

- `SimpleGraph.IsDimVertexSplitAt`, `SimpleGraph.isDimVertexSplitAt_def`, `SimpleGraph.isDimVertexSplitAt_iff`, `SimpleGraph.isDimVertexSplitAt_iff_ncard`, `SimpleGraph.IsDimVertexSplit`, `SimpleGraph.isDimVertexSplit_def`, `SimpleGraph.isDimVertexSplit_iff`, `SimpleGraph.IsDimVertexSplit.of_iso_left`, `SimpleGraph.IsDimVertexSplit.of_iso_right`, `SimpleGraph.IsDimVertexSplitAt.isDimVertexSplit_vertexSplitGraph`.
- `EuclideanGeometry.isInfinitesimallyRigid_vertexSplitGraph`, `SimpleGraph.IsRigidGraph.of_isDimVertexSplit`.
- `EuclideanGeometry.isInfinitesimallyRigid_sup_iff`, `SimpleGraph.isRigidGraph_sup_iff`.
- Concrete non-vacuity witnesses on `Fin 3`, `Fin 4`, and `Fin 5`.

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Whiteley 1988](https://doi.org/10.1137/0401025), *The Union of Matroids and the Rigidity of Frameworks*; [Cruickshank, Jackson & Tanigawa 2022](https://doi.org/10.1007/s00454-022-00459-9), *Vertex Splitting, Coincident Realisations, and Global Rigidity of Braced Triangulations*; [Whiteley 1984](https://doi.org/10.1090/s0002-9947-1984-0752486-6), *Infinitesimally Rigid Polyhedra. I. Statics of Frameworks*


### General-Dimension Zero-Extension Rigidity

`PaperLib.Combinatorics.Rigidity.ZeroExtensionRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Rigidity/ZeroExtensionRigidity.lean) · 13 public theorems · 2 definitions · 346 lines

This module establishes the zero-extension (vertex-addition) preservation theorem for infinitesimal and generic $d$-rigidity in arbitrary Euclidean dimension $d \in \mathbb{N}$ under standard Lean axioms:

1. **General-dimension zero-extension lemma** (`EuclideanGeometry.isInfinitesimallyRigid_of_induce_ne`): if $(G - v, p|_{V \setminus \{v\}})$ is infinitesimally rigid in an arbitrary real inner product space $E$ and $\{p(v) - p(u) : u \in N_G(v)\}$ spans $E$, then $(G, p)$ is infinitesimally rigid in $E$.
2. **Option-type zero-extension graph (`SimpleGraph.zeroExtGraph`)**: adding a new vertex `none` joined to a neighbor subset `S : Set V`, with infinitesimal rigidity (`EuclideanGeometry.isInfinitesimallyRigid_zeroExtGraph`) and generic $d$-rigidity preservation (`SimpleGraph.IsRigidGraph.zeroExtGraph`, `SimpleGraph.IsRigidGraph.of_induce_ne`) whenever $|N_G(v)| \ge d$.
3. **Finite witnesses (`Option (Fin 3)`)**: positive $0$-extension witnesses in $\mathbb{R}^2$ (extending a triangle across $\{1, 2\}$) and negative counterexamples when the new neighbor set has cardinality $< d$.

**Public declarations** (extracted from source; the module docstring lists none)

`zeroExtGraph`, `zeroExtGraph_def`, `zeroExtGraph_adj_some`, `zeroExtGraph_adj_none_some`, `zeroExtGraph_adj_some_none`, `zeroExtGraphInduceNeNoneIso`, `zeroExtGraphInduceNeNoneIso_apply`, `neighborSet_none_zeroExtGraph`, `isInfinitesimallyRigid_of_induce_ne`, `isInfinitesimallyRigid_zeroExtGraph`, `IsRigidGraph.of_induce_ne`, `IsRigidGraph.zeroExtGraph`, `isInfinitesimallyRigid_zeroExtGraph_fin3`, `isRigidGraph_zeroExtGraph_top_fin3`, `not_isRigidGraph_zeroExtGraph_singleton_top_fin3`

**Sources**: [Graver, Servatius & Servatius 1993](https://doi.org/10.1090/gsm/002), *Combinatorial Rigidity*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Asimow & Roth 1978](https://doi.org/10.1090/s0002-9947-1978-0511410-9), *The Rigidity of Graphs*; [Asimow & Roth 1979](https://doi.org/10.1016/0022-247x(79)90108-2), *The rigidity of graphs, II*; [Whiteley 1988](https://doi.org/10.1137/0401025), *The Union of Matroids and the Rigidity of Frameworks*


