# Lattice Homology

Area `PaperLib.AlgebraicTopology.LatticeHomology` of DeepMind's PaperLib: 5 modules, 356 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChamberZeta` | 34 | Plumbing Tree Zeta Identities, Chamber Stabilization, and Coordinate Slice Sums |
| `CubicalChain` | 116 | Cubical Cellular Chains and Plumbing Lattice Weights |
| `GraphZeta` | 65 | Multivariable Graph Zeta Series, Plumbing Matrices, and Némethi's Tree Identity |
| `RectangleEuler` | 105 | Weighted Cubical Euler Characteristics and Finite Lattice Rectangles |
| `WeightedCoboundary` | 36 | Cubical $\mathcal{T}_0^+$-Valuations and Némethi's Weighted Coboundary Complex |

### Plumbing Tree Zeta Identities, Chamber Stabilization, and Coordinate Slice Sums

`PaperLib.AlgebraicTopology.LatticeHomology.ChamberZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LatticeHomology/ChamberZeta.lean) · 34 public theorems · 1 definitions · 769 lines

This module completes the cubical Euler-characteristic and multivariable zeta-series bridge in Némethi's lattice cohomology theory for plumbed $3$-manifolds:

1. **Vertex-maximum step-cancellation and plumbing-matrix tree zeta identity** (`LatticeHomology.isDirInvariantAt_maxVertexWeight_of_step_nonpos`, `LatticeHomology.sum_powerset_maxVertexWeight_eq_zero_of_step_nonpos`, `LatticeHomology.IsPlumbingMatrix.isCharacteristicCovector_adjunctionCovector`, `LatticeHomology.IsPlumbingMatrix.plumbingVertexWeight_cubeIndicator`, `LatticeHomology.IsPlumbingMatrix.plumbingCubeWeight_eq_add_graphMaxCubeWeight`, `LatticeHomology.localAltCubeWeight_plumbingCubeWeight_eq_treeZetaCoeff`, `LatticeHomology.treeZetaCoeff_eq_alternating_plumbingCubeWeight`): non-increasing coordinate steps on $w_0 : \mathbb{Z}^V \to \mathbb{Z}$ induce direction-invariance and powerset cancellation for `TauCeti.maxVertexWeight`. For any plumbing intersection matrix $M$ on $G$, the adjunction covector $k(M, m_0)$ is characteristic, $\chi_{M, k(M, m)}(E_F) = \Phi_G(m, F)$, and when $G$ is a finite tree, $z_{w_{M, k(M, m_0)}}(x) = z_G(m_0 - M x)$ for all $m_0, x \in \mathbb{Z}^V$, with specialization to `TauCeti.PlumbingGraph` and `TauCeti.PlumbingCube.characteristicWeight`.
2. **Lipman sign positivity, chamber stabilization, and coordinate slice zeta sums** (`LatticeHomology.exists_mem_mulVec_pos_of_neg_on_subset`, `LatticeHomology.weightedCubeEuler_plumbingCubeWeight_sub_single_left`, `LatticeHomology.nemethiRectEuler_plumbingCubeWeight_sub_single_left`, `LatticeHomology.nemethiRectEuler_plumbingCubeWeight_slice_eq_sum_treeZetaCoeff`, `LatticeHomology.weightedCubeEuler_plumbingCubeWeight_slice_eq_neg_sum_treeZetaCoeff`): negative-definite matrices with non-negative off-diagonal entries satisfy Lipman's sign positivity lemma on subsets $S \subseteq V$; shifting a lower rectangle wall $a_u \mapsto a_u - 1$ outside the shifted Lipman cone leaves $\chi_w(\mathcal{Q}([a, b]))$ and $\widetilde{\chi}_w(a, b)$ invariant; and slicing a rectangle along $\{x_v < s\}$ expresses the Euler-characteristic difference as the finite slice sum of tree zeta coefficients $z_G(m_0 - M x)$.
3. **Two-vertex $A_2$ Lipman positivity, chamber stabilization, and slice witnesses** (`LatticeHomology.a2CartanPlumbingMatrix`, `LatticeHomology.dotProduct_mulVec_a2CartanPlumbingMatrix_neg`, `LatticeHomology.exists_mem_mulVec_pos_a2CartanPlumbingMatrix`, `LatticeHomology.nemethiRectEuler_a2CartanPlumbingMatrix_neg_one_zero_one`, `LatticeHomology.weightedCubeEuler_a2CartanPlumbingMatrix_neg_one_zero_one`, `LatticeHomology.nemethiRectEuler_a2CartanPlumbingMatrix_slice_eq_one`): explicit negative-definiteness, Lipman positivity witness at $(-1, 0)$, chamber stabilization across $[(-1, 0), (1, 1)]$ and $[(0, 0), (1, 1)]$, and non-vanishing slice zeta identity on $K_2$.

**Main declarations**

- `LatticeHomology.isDirInvariantAt_maxVertexWeight_of_step_nonpos`, `LatticeHomology.sum_powerset_maxVertexWeight_eq_zero_of_step_nonpos`, `LatticeHomology.sum_powerset_neg_one_pow_succ_maxVertexWeight_eq_zero_of_step_nonpos`: step-cancellation and direction-invariance for `TauCeti.maxVertexWeight`.
- `LatticeHomology.IsPlumbingMatrix.isCharacteristicCovector_adjunctionCovector`, `LatticeHomology.IsPlumbingMatrix.plumbingVertexWeight_cubeIndicator`, `LatticeHomology.IsPlumbingMatrix.plumbingVertexWeight_add_cubeIndicator`, `LatticeHomology.IsPlumbingMatrix.plumbingCubeWeight_eq_add_graphMaxCubeWeight`, `LatticeHomology.localAltCubeWeight_plumbingCubeWeight_eq_treeZetaCoeff`, `LatticeHomology.treeZetaCoeff_eq_alternating_plumbingCubeWeight`, `LatticeHomology.PlumbingGraph.localAltCubeWeight_characteristicWeight_eq_treeZetaCoeff`, `LatticeHomology.PlumbingGraph.localAltCubeWeight_canonicalCharacteristic_eq_treeZetaCoeff`: plumbing quadratic-increment identities and Némethi's tree zeta theorem.
- `LatticeHomology.exists_mem_mulVec_pos_of_neg_on_subset`, `LatticeHomology.IsPlumbingMatrix.isDirInvariantAt_plumbingCubeWeight_of_neg`, `LatticeHomology.IsPlumbingMatrix.sum_powerset_plumbingCubeWeight_eq_zero_of_neg`, `LatticeHomology.weightedCubeEuler_plumbingCubeWeight_sub_single_left`, `LatticeHomology.nemethiRectEuler_plumbingCubeWeight_sub_single_left`, `LatticeHomology.PlumbingGraph.IsNegativeDefinite.dotProduct_intersectionMatrix_mulVec_neg`, `LatticeHomology.PlumbingGraph.IsNegativeDefinite.nemethiRectEuler_sub_single_left`, `LatticeHomology.nemethiRectEuler_plumbingCubeWeight_slice_eq_sum_treeZetaCoeff`, `LatticeHomology.weightedCubeEuler_plumbingCubeWeight_slice_eq_neg_sum_treeZetaCoeff`, `LatticeHomology.mem_filter_Icc_of_treeZetaCoeff_ne_zero`: Lipman positivity, lower chamber-wall stabilization, and coordinate hyperplane slice zeta-sum identities.
- `LatticeHomology.a2CartanPlumbingMatrix`, `LatticeHomology.dotProduct_mulVec_a2CartanPlumbingMatrix`, `LatticeHomology.dotProduct_mulVec_a2CartanPlumbingMatrix_neg`, `LatticeHomology.exists_mem_mulVec_pos_a2CartanPlumbingMatrix`, `LatticeHomology.nemethiRectEuler_a2CartanPlumbingMatrix_zero_one`, `LatticeHomology.nemethiRectEuler_a2CartanPlumbingMatrix_neg_one_zero_one`, `LatticeHomology.weightedCubeEuler_a2CartanPlumbingMatrix_neg_one_zero_one`, `LatticeHomology.nemethiRectEuler_a2CartanPlumbingMatrix_slice_eq_one`: concrete two-vertex $A_2$ witnesses.

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Campillo, Delgado & Gusein-Zade 2003](https://doi.org/10.1007/s00222-003-0310-y), *Poincaré series of a rational surface singularity*


### Cubical Cellular Chains and Plumbing Lattice Weights

`PaperLib.AlgebraicTopology.LatticeHomology.CubicalChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LatticeHomology/CubicalChain.lean) · 116 public theorems · 22 definitions · 1,080 lines

Flags: 2 formalization caveats

This module develops the graded $\mathbb{Z}[U]$-module $\mathcal{T}_0^+ = \mathbb{Z}[U, U^{-1}]/(U \mathbb{Z}[U])$, oriented cubical cellular chains on domains in $\mathbb{Z}^V$, and compatible cube weight systems, vertex-maximum cube weights, characteristic covectors, and quadratic Riemann–Roch plumbing weights, together with bridges to `TauCeti.PlumbingGraph` and `Fin 2` non-vacuity witnesses.

**Main declarations**

- `TauCeti.TPlusElem`, `TauCeti.tPlusCoeffLinearEquiv`, `TauCeti.tPlusGen`, `TauCeti.instNontrivialTPlusElem`, `TauCeti.tPlusUPow`, `TauCeti.instModulePolynomialTPlusElem`, `TauCeti.tPlusIntGen`, `TauCeti.tPlusHomogeneousSubmodule`: graded $\mathbb{Z}[U]$-module $\mathcal{T}_0^+$, polynomial scalar action, Laurent cosets $[U^{-n}]$, and homogeneous degree submodules.
- `TauCeti.cubeIndicator`, `TauCeti.PlumbingCube.vertexFinset`, `TauCeti.PlumbingCube.vertexFinset_eq_vertices`, `TauCeti.PlumbingCube.InDomain`, `TauCeti.PlumbingCube.frontFace`, `TauCeti.PlumbingCube.eraseDirection_eq_lowerFace`, `TauCeti.faceSign`, `TauCeti.CubeChain`, `TauCeti.cubeChainSingle`, `TauCeti.cubeBoundary`, `TauCeti.cubeBoundary_comp_cubeBoundary`, `TauCeti.cubeChainComplex`: indicator vectors, domain containment, total faces, orientation signs, and $\mathcal{C}_*(D)$ with $\partial_q \circ \partial_{q+1} = 0$.
- `TauCeti.IsCompatibleWeightOn`, `TauCeti.faceDropBack`, `TauCeti.faceDropFront`, `TauCeti.maxVertexWeight`, `TauCeti.isCompatibleWeightOn_maxVertexWeight`, `TauCeti.IsCharacteristicCovector`, `TauCeti.plumbingVertexWeight`, `TauCeti.plumbingCubeWeight`, `TauCeti.isCompatibleWeightOn_plumbingCubeWeight`: compatible weights, face drops, vertex-maximum weights, characteristic covectors, and plumbing weights.
- `TauCeti.PlumbingGraph.isCharacteristicCovector_iff`, `TauCeti.PlumbingGraph.plumbingVertexWeight_intersectionMatrix`, `TauCeti.PlumbingCube.plumbingCubeWeight_intersectionMatrix`, `TauCeti.PlumbingCube.plumbingCubeWeight_intersectionMatrix_eq`: bridges to `TauCeti.PlumbingGraph`.

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Némethi 2005](https://doi.org/10.2140/gt.2005.9.991), *On the Ozsvath-Szabo invariant of negative definite plumbed 3-manifolds*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Ozsváth, Stipsicz & Szabó 2014](https://arxiv.org/abs/1206.1654), *A spectral sequence on lattice homology*


### Multivariable Graph Zeta Series, Plumbing Matrices, and Némethi's Tree Identity

`PaperLib.AlgebraicTopology.LatticeHomology.GraphZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LatticeHomology/GraphZeta.lean) · 65 public theorems · 11 definitions · 955 lines

This module develops the multivariable formal power series and combinatorial cubical-weight identities attached to finite simple graphs, trees, and plumbing intersection matrices in Némethi's lattice cohomology theory:

1. **Generalized binomial coefficients and multivariable graph zeta series** (`TauCeti.oneSubPowCoeff`, `TauCeti.prodOneSubPowCoeff`, `TauCeti.prodOneSubPowMvSeries`, `TauCeti.treeZetaCoeff`, `TauCeti.treeZetaSeries`): for $r, m \in \mathbb{Z}$, the signed generalized binomial coefficient $\gamma(r, m)$ equals $(-1)^m \binom{r}{m}$ for $m \ge 0$ and $0$ for $m < 0$, satisfying $\gamma(r + 1, m) = \gamma(r, m) - \gamma(r, m - 1)$. Vertex products on a finite type $V$ yield $\Gamma_d(m)$ and $P_d(X) \in \mathbb{Z}[\![X_v : v \in V]\!]$; for a finite simple graph $G$, $d_v = \deg_G(v) - 2$ gives $z_G(m)$ and $Z_G(X)$ satisfying $\bigl(\prod_{v \in V} (1 - X_v)^2\bigr) Z_G(X) = \prod_{v \in V} (1 - X_v)^{\deg_G(v)}$.
2. **Graph Riemann–Roch increments and Némethi's combinatorial tree identity** (`TauCeti.inducedEdgeCount`, `TauCeti.graphCubeIncrement`, `TauCeti.graphMaxCubeWeight`, `TauCeti.sum_powerset_sup'_eq_zero_of_insert_le`, `TauCeti.treeZetaCoeff_eq_alternating_graphMaxCubeWeight`): for $F \subseteq V$, the induced edge count $e_G(F) = |E(G[F])|$ determines $\Phi_G(m, F) = \sum_{v \in F} (m_v + 1) - e_G(F)$ and face maximum $\mu_G(m, I) = \max_{F \subseteq I} \Phi_G(m, F)$; when $G$ is a finite tree, $z_G(m) = \sum_{I \subseteq V} (-1)^{|I| + 1} \mu_G(m, I)$ for every $m : V \to \mathbb{Z}$.
3. **Plumbing intersection matrices, adjunction covectors, and `TauCeti.PlumbingGraph` bridges** (`TauCeti.IsPlumbingMatrix`, `TauCeti.plumbingMatrix`, `TauCeti.adjunctionCovector`): plumbing matrices on $G$ have off-diagonal entries equal to the adjacency indicator of $G$, bridged to `TauCeti.PlumbingGraph.intersectionMatrix` and `TauCeti.PlumbingGraph.canonicalCharacteristic` with non-vacuity and non-tautology witnesses on `Fin 2`.

**Main declarations**

- `TauCeti.oneSubPowCoeff`, `TauCeti.prodOneSubPowCoeff`, `TauCeti.prodOneSubPowMvSeries`, `TauCeti.treeZetaCoeff`, `TauCeti.treeZetaSeries`, `TauCeti.one_sub_X_mul_prodOneSubPowMvSeries`, `TauCeti.prod_one_sub_X_sq_mul_treeZetaSeries`.
- `TauCeti.inducedEdgeCount`, `TauCeti.graphCubeIncrement`, `TauCeti.graphMaxCubeWeight`, `TauCeti.sup'_powerset_insert_eq_of_insert_le`, `TauCeti.sum_powerset_sup'_eq_zero_of_insert_le`, `TauCeti.treeZetaCoeff_eq_alternating_graphMaxCubeWeight`.
- `TauCeti.IsPlumbingMatrix`, `TauCeti.plumbingMatrix`, `TauCeti.PlumbingGraph.plumbingMatrix_eq_intersectionMatrix`, `TauCeti.PlumbingGraph.isPlumbingMatrix_intersectionMatrix`, `TauCeti.adjunctionCovector`, `TauCeti.adjunctionCovector_add_two_smul_mulVec`, `TauCeti.even_diag_add_adjunctionCovector`, `TauCeti.PlumbingGraph.adjunctionCovector_zero`, `TauCeti.PlumbingGraph.isCharacteristicVector_adjunctionCovector`.
- `TauCeti.isTree_top_fin_two`, `TauCeti.exists_isPlumbingMatrix_fin_two`, `TauCeti.exists_not_isPlumbingMatrix_fin_two`, `TauCeti.treeZetaCoeff_top_fin_two`, `TauCeti.treeZetaCoeff_top_fin_two_zero`.

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Campillo, Delgado & Gusein-Zade 2003](https://doi.org/10.1007/s00222-003-0310-y), *Poincaré series of a rational surface singularity*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*


### Weighted Cubical Euler Characteristics and Finite Lattice Rectangles

`PaperLib.AlgebraicTopology.LatticeHomology.RectangleEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LatticeHomology/RectangleEuler.lean) · 105 public theorems · 10 definitions · 1,029 lines

Weighted cubical Euler characteristics over a commutative ring, cube containment and reflection across $K \in \mathbb{Z}^V$, finite cube sets on $[a, b] \subseteq \mathbb{Z}^V$, local alternating weights, direction-invariance, disjoint-union splitting, hyperplane Mayer–Vietoris slicing, codimension-$1$ slice reduction, boundary cancellation, and `Fin 2` witnesses.

**Main declarations**

- `TauCeti.weightedCubeEuler`, `TauCeti.allowedCubeDirs`, `TauCeti.rectangleCubes`, `TauCeti.localAltCubeWeight`, `TauCeti.nemethiRectEuler`: weighted cubical Euler invariants, admissible directions, finite rectangle cubes, and local alternating cube weights.
- `TauCeti.PlumbingCube.reflectAcross`, `TauCeti.PlumbingCube.reflectAcross_zero`, `TauCeti.PlumbingCube.inDomain_Icc_iff`, `TauCeti.PlumbingCube.inDomain_Icc_reflectAcross_iff`: involutive cube reflection across $K \in \mathbb{Z}^V$ and containment on `Set.Icc a b`.
- `TauCeti.IsDirInvariantAt`, `TauCeti.IsCompatibleWeightOn.isDirInvariantAt_iff`, `TauCeti.weightedCubeEuler_rectangleCubes_sum_mul`, `TauCeti.nemethiRectEuler_sum_mul`: direction-invariance, powerset cancellation, compatibility, and `V₁ ⊕ V₂` splitting.
- `TauCeti.weightedCubeEuler_rectangleCubes_slice`, `TauCeti.nemethiRectEuler_eq_add_sub_update`, `TauCeti.sliceVecLift`, `TauCeti.sliceCubeLift`, `TauCeti.sliceCubeWeight`, `TauCeti.nemethiRectEuler_eq_sum_Icc_sub_one_sub`, `TauCeti.weightedCubeEuler_rectangleCubes_update_right_sub`, `TauCeti.nemethiRectEuler_update_right_sub_eq_sum_localAltCubeWeight`, `TauCeti.nemethiRectEuler_update_left_sub_eq_reflectAcross`: Mayer–Vietoris slicing, slice reduction, and boundary cancellation.

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*


### Cubical $\mathcal{T}_0^+$-Valuations and Némethi's Weighted Coboundary Complex

`PaperLib.AlgebraicTopology.LatticeHomology.WeightedCoboundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LatticeHomology/WeightedCoboundary.lean) · 36 public theorems · 8 definitions · 610 lines

This module develops cubical $\mathcal{T}_0^+$-valuations $\tau_w(c) = [U^{-w(c)}] \in \mathcal{T}_0^+$, $\mathbb{Z}$-linear cubical weight evaluation cochains $\mathrm{ev}_w^q$, plumbing cubical valuations $\tau_{I, k}$, weight-shift and face-transition laws along `faceDropBack` and `faceDropFront`, Némethi's $\mathbb{Z}[U]$-linear weighted cubical coboundary $\delta_w^q : \mathcal{F}^q(D) \to \mathcal{F}^{q+1}(D)$ and lattice cochain complex $\mathcal{F}^*(D, w)$, sublevel $\mathcal{T}_0^+$-lifts $\Phi_{w, N}^q(\psi)$ and their intertwining with $\partial_{q+1}$, and a two-vertex non-vanishing weighted coboundary witness.

**Main declarations**

- `LatticeHomology.cubeWeightTPlus`, `LatticeHomology.cubeWeightCochain`, `LatticeHomology.plumbingCubeTPlus`, `LatticeHomology.PlumbingGraph.plumbingCubeTPlus_intersectionMatrix`: cubical $\mathcal{T}_0^+$-valuations $\tau_w(c)$, cochain evaluations $\mathrm{ev}_w^q$, plumbing valuations $\tau_{I, k}(c)$, and the bridge to `PlumbingCube.characteristicWeight`.
- `LatticeHomology.tPlusUPow_cubeWeightTPlus`, `LatticeHomology.X_pow_smul_cubeWeightTPlus`, `LatticeHomology.X_pow_smul_maxVertexWeight_cubeWeightTPlus`, `LatticeHomology.tPlusUPow_comp_cubeWeightCochain`, `LatticeHomology.IsCompatibleWeightOn.tPlusUPow_faceDropBack_cubeWeightTPlus`, `LatticeHomology.IsCompatibleWeightOn.tPlusUPow_faceDropFront_cubeWeightTPlus`, `LatticeHomology.tPlusUPow_faceDropBack_plumbingCubeTPlus`, `LatticeHomology.tPlusUPow_faceDropFront_plumbingCubeTPlus`: weight-shift and face-transition laws in $\mathcal{T}_0^+$.
- `LatticeHomology.CubeCochain`, `LatticeHomology.cubeWeightedCoboundary`, `LatticeHomology.cubeWeightedCoboundary_comp_cubeWeightedCoboundary`, `LatticeHomology.latticeCochainComplex`, `LatticeHomology.sublevelCochainLift`, `LatticeHomology.cubeWeightedCoboundary_sublevelCochainLift`: weighted cubical coboundary complex $\mathcal{F}^*(D, w)$ and sublevel cochain comparison.
- `LatticeHomology.originIndicatorCochainFinTwo`, `LatticeHomology.cubeWeightedCoboundary_sublevelCochainLift_originIndicator_fin_two`, `LatticeHomology.exists_cubeWeightedCoboundary_sublevelCochainLift_ne_zero_fin_two`: explicit two-vertex non-vanishing weighted coboundary witness on $[0, (1, 1)] \subseteq \mathbb{Z}^{\{0, 1\}}$.

**Sources**: [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Ozsváth, Stipsicz & Szabó 2014](https://arxiv.org/abs/1206.1654), *A spectral sequence on lattice homology*


