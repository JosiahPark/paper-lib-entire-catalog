# Weighted Graph

Area `PaperLib.Combinatorics.WeightedGraph` of DeepMind's PaperLib: 40 modules, 2,169 public theorems, 329 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cayley` | 48 | Weighted Cayley Graphs, Group-Homomorphism Coverings, and Character Eigenfunctions |
| `ChiCompleteness` | 35 | Finite Metric Balls, Cut-Off Sequences, and $\chi$-Completeness on Weighted Graphs |
| `Covering` | 73 | Symmetric Graph Weights with Self-Loops, Chung–Yau Coverings, and Quotient Graphs |
| `Criticality` | 45 | Criticality Theory, Agmon Ground States, Null-Sequences, and Null-Criticality |
| `DifferentialCalculus` | 158 | Finite-Graph Differential Calculus, Implicit Laplacian Resolvent, and Simplex Wasserstein Gradient |
| `DirichletHeatKernel` | 71 | Dirichlet Eigenvalues, Spectral Bottom, and Finite-Domain Heat Kernels on Graphs |
| `DirichletProblem` | 39 | Finite-Graph Dirichlet Energy, Variational Minimizers, and Maximum Principle |
| `DirichletSpectrum` | 14 | Finite-Graph Measure-Weighted Dirichlet Principal Eigenpair and Logistic Uniqueness |
| `DomainHeatKernel` | 24 | Domain Dirichlet Heat Kernels and Stochastic Completeness |
| `FiniteHeatKernel` | 45 | Finite Minimum Principles, Uniformized Generators, and Finite Dirichlet Heat Kernels |
| `FormalOperator` | 105 | Locally Summable Weighted Graphs, Formal Schrödinger Operators, and Ground State Transform |
| `FriedrichsHeatKernel` | 27 | Friedrichs Heat Semigroup and Heat Kernel on Weighted Graphs |
| `FriedrichsLaplacian` | 46 | Friedrichs Weighted Graph Laplacian, Spectral Bottom, and Real Borel Calculus |
| `GreenKernel` | 76 | Green Kernels and Mean Exit Times on Weighted Graphs |
| `HardyRellich` | 62 | Weighted Hardy–Rellich Equalities and $\ell^p$-Hardy Inequalities |
| `HeatKernel` | 94 | Normalized Laplacians, Spectral Transfer, and Heat Kernels on Weighted Graph Coverings |
| `HopDistance` | 32 | Walk Edge Multiplicities and Hop-Constrained Weighted Distances |
| `IntrinsicHeatBounds` | 11 | Integrated Maximum Principle, Twisted Heat Bounds, and Spectral Bottom Vanishing |
| `IntrinsicMetric` | 91 | Intrinsic Pseudometrics, Universal Bounds, and Pointwise Compactness on Weighted Graphs |
| `IntrinsicMetricExt` | 111 | Intrinsic Pseudometrics, Normalized Operators, and Lipschitz Cutoffs on Weighted Graphs |
| `IntrinsicMetricExtra` | 96 | Intrinsic Pseudo-Metrics and Cut-Off Functions on Weighted Graphs |
| `Isoperimetry/BallGrowth` | 20 | Strict Ball Boundary Decomposition and Polynomial Ball Growth under Property $P$ |
| `Isoperimetry/Basic` | 52 | Weighted Graph Boundary Measures, Mean Laplacians, and Green's Formulas |
| `Isoperimetry/Coarea` | 24 | Discrete Coarea Formula and Layer-Cake Inequalities on Weighted Graphs |
| `Isoperimetry/DyadicTruncation` | 51 | Dyadic Level Decomposition, Truncation Operators, and Telescoping Energy Bounds |
| `Isoperimetry/Nash` | 12 | Quantitative Equivalence of Sobolev and Nash Inequalities and Faber–Krahn Bounds |
| `Isoperimetry/PropertyP` | 33 | Strict Geodesic Balls, Relative Isoperimetric Dimension, and Property $P$ |
| `Isoperimetry/Sobolev` | 17 | Discrete $\ell^1$- and $\ell^p$-Sobolev and Dirichlet Poincaré Inequalities |
| `Isoperimetry/SubsetIsoperimetry` | 12 | Vitali $3r$-Covering and Small-Volume Subset Isoperimetry under Property $P$ |
| `Laplacian` | 67 | Weighted Graph Laplacians and Combinatorial Schrödinger Operators |
| `MeasureLaplacian` | 71 | Measure-Weighted Graph Laplacians, Kernel Invariance, Perturbation Bounds, and Grid Graphs |
| `Metric` | 62 | Weighted Graph Metrics and the Discrete Hopf–Rinow Theorem |
| `MetricChaining` | 16 | Multiscale Covering-Number Chaining and Space-Filling Folding |
| `MinimalHeatKernel` | 44 | Minimal Dirichlet Heat Kernels, Exhaustion Semigroups, and Pointwise Heat Equations on Graphs |
| `NormalizedLaplacian` | 74 | Normalized Graph Laplacians, Discrete Integration by Parts, and Ground-State Transforms |
| `QuasiIsometry` | 78 | Coarse Quasi-Isometries of Unweighted and Edge-Weighted Graphs |
| `StochasticCompleteness` | 20 | Resolvent, Weak Omori–Yau, and Degree Criteria for Stochastic Completeness |
| `TravelingSalesman` | 54 | Minimum Spanning Trees and Traveling Salesman Tours |
| `TwistedHeatSemigroup` | 28 | Exponentially Twisted Friedrichs Heat Semigroups on Weighted Graphs |
| `WeightedLp` | 131 | Vertex-Weighted $\ell^p(X, \mu)$ Spaces and Bounded Formal Schrödinger Operators |

### Weighted Cayley Graphs, Group-Homomorphism Coverings, and Character Eigenfunctions

`PaperLib.Combinatorics.WeightedGraph.Cayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Cayley.lean) · 48 public theorems · 4 definitions · 668 lines

This module develops generator-indexed weighted Cayley graphs `WeightedGraph.cayleyWeight` (supporting multiedges and self-loops on arbitrary additive commutative groups) and subset-indexed weighted Cayley graphs `WeightedGraph.setCayleyWeight`, unconditional weighted degree formulas and regularity characterizations, simplified matrix coefficients for regular normalized Laplacians, Chung–Yau coverings induced by surjective group homomorphisms (allowing multiedges and infinite fibers), and exact eigenfunction formulas on $\ell^2(G; \mathbb{C})$ for additive characters `AddChar G ℂ`, together with nontrivial covering, asymmetry, and eigenvalue witnesses on $\mathbb{Z}$ and $\mathbb{Z}/m\mathbb{Z}$.

**Main declarations**

- **Regularity matrix coefficients**: `WeightedGraph.opMatrixCoeff_normLaplacian_of_isRegularWeight`, `WeightedGraph.opMatrixCoeff_normLaplacian_of_isRegularWeight_one`.
- **Generator-indexed weighted Cayley graphs**: `WeightedGraph.cayleyWeight`, `WeightedGraph.cayleyWeight_eq_sum_filter`, `WeightedGraph.cayleyWeight_nonneg`, `WeightedGraph.cayleyWeight_translate`, `WeightedGraph.cayleyWeight_add_right`, `WeightedGraph.cayleyWeight_zero_right`, `WeightedGraph.cayleyWeight_symm_of_perm`, `WeightedGraph.summable_cayleyWeight`, `WeightedGraph.isSymmWeight_cayleyWeight_of_perm`, `WeightedGraph.isSymmWeight_cayleyWeight_iff`, `WeightedGraph.weightedDegree_cayleyWeight`, `WeightedGraph.isRegularWeight_cayleyWeight`, `WeightedGraph.isRegularWeight_cayleyWeight_of_perm`, `WeightedGraph.normAdjOp_apply_cayleyWeight`, `WeightedGraph.normLaplacian_apply_cayleyWeight`.
- **Group-homomorphism coverings**: `WeightedGraph.isCoveringWith_cayleyWeight_addMonoidHom`, `WeightedGraph.isCovering_cayleyWeight_addMonoidHom`.
- **Subset-indexed weighted Cayley graphs**: `WeightedGraph.setCayleyWeight`, `WeightedGraph.setCayleyWeight_eq_cayleyWeight`, `WeightedGraph.summable_setCayleyWeight`, `WeightedGraph.weightedDegree_setCayleyWeight`, `WeightedGraph.isSymmWeight_setCayleyWeight`, `WeightedGraph.isRegularWeight_setCayleyWeight`.
- **Adjacency action and character eigenfunctions**: `WeightedGraph.cayleyAdjFun`, `WeightedGraph.cayleyAdjFun_eq_tsum`, `WeightedGraph.cayleyAdjFun_addChar`, `WeightedGraph.cayleyAdjFun_addChar_of_perm`, `WeightedGraph.sum_mul_addChar_neg_eq_of_isSymmWeight`, `WeightedGraph.cayleyLpOfFun`, `WeightedGraph.normAdjOp_cayleyLpOfFun_addChar`, `WeightedGraph.normAdjOp_cayleyLpOfFun_addChar_symm`, `WeightedGraph.normLaplacian_cayleyLpOfFun_addChar`.
- **Witnesses**: `WeightedGraph.isCoveringWith_cayleyWeight_int_zmod2`, `WeightedGraph.not_isSymmWeight_cayleyWeight_zmod3`, `WeightedGraph.exists_addChar_eigenvalue_normLaplacian_zmod3`.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2018](https://doi.org/10.1017/9781316856383), *Discrete Harmonic Analysis*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Soardi & Woess 1990](https://doi.org/10.1007/bf02571256), *Amenability, unimodularity, and the spectral radius of random walks on infinite graphs*; [Chung & Yau 1998](https://doi.org/10.37236/1444), *Coverings, Heat Kernels and Spanning Trees*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*


### Finite Metric Balls, Cut-Off Sequences, and $\chi$-Completeness on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.ChiCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/ChiCompleteness.lean) · 35 public theorems · 6 definitions · 936 lines

This module develops finite metric balls, finitely supported cut-off sequences, and $\chi$-completeness on locally summable weighted graphs $(X, b)$ equipped with a vertex measure $m : X \to \mathbb{R}$, following Lenz, Schmidt, and Wirth:

1. **Finite metric balls and unit truncation** (`WeightedGraph.HasFiniteBalls`, `WeightedGraph.hasFiniteBalls_iff_exists_basepoint`, `WeightedGraph.unitTrunc`, `WeightedGraph.unitTruncFinsupp`).
2. **Cut-off sequences and $\chi$-completeness** (`WeightedGraph.IsCutoffSeq`, `WeightedGraph.IsChiComplete`, `WeightedGraph.IsCutoffSeq.unitTrunc`).
3. **Symmetry-preserving Lenz–Schmidt–Wirth theorem** (`WeightedGraph.exists_isIntrinsic_hasFiniteBalls_of_isCutoffSeq_invariant`, `WeightedGraph.exists_isCutoffSeq_of_isIntrinsic_hasFiniteBalls_invariant`, `WeightedGraph.isChiComplete_iff_exists_isIntrinsic_hasFiniteBalls`, `WeightedGraph.exists_isIntrinsicMetric_hasFiniteBalls_iff_exists_isIntrinsic_hasFiniteBalls`).
4. **Concrete half-line witnesses on $\mathbb{N}$** (`WeightedGraph.isChiComplete_simpleGraphWeight_natRayGraph`, `WeightedGraph.fastRayWeight`, `WeightedGraph.not_isChiComplete_fastRayWeight`).

**Main declarations**

- `WeightedGraph.HasFiniteBalls`, `WeightedGraph.HasFiniteBalls.of_finite`, `WeightedGraph.HasFiniteBalls.mono`, `WeightedGraph.hasFiniteBalls_iff_exists_basepoint`.
- `WeightedGraph.unitTrunc`, `WeightedGraph.unitTruncFinsupp`, `WeightedGraph.IsCutoffSeq`, `WeightedGraph.IsChiComplete`, `WeightedGraph.IsCutoffSeq.unitTrunc`.
- `WeightedGraph.exists_isIntrinsic_hasFiniteBalls_of_isCutoffSeq_invariant`, `WeightedGraph.exists_isCutoffSeq_of_isIntrinsic_hasFiniteBalls_invariant`, `WeightedGraph.isChiComplete_iff_exists_isIntrinsic_hasFiniteBalls`, `WeightedGraph.exists_isIntrinsicMetric_hasFiniteBalls_iff_exists_isIntrinsic_hasFiniteBalls`.
- `WeightedGraph.isChiComplete_simpleGraphWeight_natRayGraph`, `WeightedGraph.fastRayWeight`, `WeightedGraph.isGraphWeight_fastRayWeight`, `WeightedGraph.isLocallyFiniteWeight_fastRayWeight`, `WeightedGraph.not_isChiComplete_fastRayWeight`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*


### Symmetric Graph Weights with Self-Loops, Chung–Yau Coverings, and Quotient Graphs

`PaperLib.Combinatorics.WeightedGraph.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Covering.lean) · 73 public theorems · 11 definitions · 867 lines

Flags: 1 formalization caveat

This module develops the general reusable theory of symmetric locally summable weighted graphs $(V, w)$ allowing self-loops, Chung–Yau coverings allowing infinite fibers, strong and regular coverings, automorphism subgroups and group-invariant weights, and quotient weighted graphs modulo group actions with finite orbits, extending Chung–Yau (1999) and Karlsson–Kashaeva (2025).

**Main declarations**

- **Symmetric, regular, and loop-free support graphs**: `WeightedGraph.IsSymmWeight`, `WeightedGraph.IsGraphWeight.isSymmWeight`, `WeightedGraph.weightedDegree_nonneg_of_isSymmWeight`, `WeightedGraph.weightedDegree_pos_of_diag_pos`, `WeightedGraph.IsRegularWeight`, `WeightedGraph.loopFreeSupportGraph`, `WeightedGraph.weightedDegree_pos_of_connected`.
- **Chung–Yau coverings**: `WeightedGraph.IsCoveringWith`, `WeightedGraph.IsCovering`, `WeightedGraph.isCoveringWith_of_equiv`, `WeightedGraph.isCoveringWith_id`, `WeightedGraph.weightedDegree_eq_of_isCoveringWith`, `WeightedGraph.weightedDegree_eq_of_proj_eq`, `WeightedGraph.weightedDegree_pos_iff_of_isCoveringWith`, `WeightedGraph.card_fiber_mul_lam_eq_of_pos`, `WeightedGraph.card_fiber_mul_lam_eq_of_connected`, `WeightedGraph.exists_const_lam_eq_div_card_of_connected`, `WeightedGraph.lam_div_lam_eq_inv_card_of_preimage_singleton`, `WeightedGraph.weight_eq_of_preimage_singleton`.
- **Strong and regular coverings**: `WeightedGraph.CoversStronglyRegularlyAt`, `WeightedGraph.CoversStronglyRegularly`, `WeightedGraph.coversStronglyRegularlyAt_of_singleton_of_transitive`.
- **Automorphisms and finite-orbit quotient graphs**: `WeightedGraph.weightAutSubgroup`, `WeightedGraph.IsWeightInvariant`, `WeightedGraph.isWeightInvariant_of_le_weightAutSubgroup`, `WeightedGraph.orbitQuotMk`, `WeightedGraph.quotientWeight`, `WeightedGraph.finite_preimage_orbitQuotMk`, `WeightedGraph.card_preimage_orbitQuotMk_pos`, `WeightedGraph.isSymmWeight_quotientWeight`, `WeightedGraph.isCoveringWith_orbitQuotMk`, `WeightedGraph.isCovering_orbitQuotMk`.
- **Nontrivial positive and negative witnesses**: `WeightedGraph.exists_isSymmWeight_nat`, `WeightedGraph.exists_not_isSymmWeight_fin2`, `WeightedGraph.exists_isRegularWeight_fin2`, `WeightedGraph.exists_not_isRegularWeight_fin2`, `WeightedGraph.exists_isCovering_fin2`, `WeightedGraph.exists_not_isCovering_fin2`, `WeightedGraph.exists_coversStronglyRegularly_fin2`, `WeightedGraph.exists_not_coversStronglyRegularly_fin2`.

**Sources**: [Ceccherini-Silberstein, Scarabotti & Tolli 2018](https://doi.org/10.1017/9781316856383), *Discrete Harmonic Analysis*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Angluin & Gardiner 1981](https://doi.org/10.1016/0095-8956(81)90062-9), *Finite common coverings of pairs of regular graphs*; [Leighton 1982](https://doi.org/10.1016/0095-8956(82)90042-9), *Finite common coverings of graphs*; [Chung & Yau 1998](https://doi.org/10.37236/1444), *Coverings, Heat Kernels and Spanning Trees*


### Criticality Theory, Agmon Ground States, Null-Sequences, and Null-Criticality

`PaperLib.Combinatorics.WeightedGraph.Criticality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Criticality.lean) · 45 public theorems · 9 definitions · 1,405 lines

This module develops the Keller–Pinchover–Pogorzelski criticality theory for formal Schrödinger operators $H_{b, q} = L_b + q$ on general locally summable weighted graphs $(X, b)$: nonnegativity, subcriticality, criticality, Agmon ground states, null-sequences, ground state transform invariance, bounded product approximation, and null-criticality.

**Main declarations**

- **Core predicates and basic characterizations**: `WeightedGraph.IsNonnegForm`, `WeightedGraph.IsSubcriticalForm`, `WeightedGraph.IsCriticalForm`, `WeightedGraph.IsNullSeq`, `WeightedGraph.IsGroundState`, `WeightedGraph.IsNullCriticalForm`, `WeightedGraph.IsPosCriticalForm`, `WeightedGraph.isNonnegForm_iff_sub_pot`, `WeightedGraph.isSubcriticalForm_iff_exists_single_pos`, `WeightedGraph.isCriticalForm_iff_forall_point_inf`.
- **Ground state transform invariance**: `WeightedGraph.isNonnegForm_gst_iff`, `WeightedGraph.isSubcriticalForm_gst_iff`, `WeightedGraph.isCriticalForm_gst_iff`, `WeightedGraph.isGroundState_gst_iff`, `WeightedGraph.isNullCriticalForm_gst_iff`, `WeightedGraph.gstPotential_sub`, `WeightedGraph.isCriticalForm_sub_gst_iff`, `WeightedGraph.isNullCriticalForm_sub_gst_iff`.
- **Null-sequences, harmonicity, and uniqueness**: `WeightedGraph.isCriticalForm_of_exists_nullSeq`, `WeightedGraph.isHarmonic_and_unique_of_nullSeq`.
- **Criticality, null-sequences, and existence of Agmon ground states**: `WeightedGraph.exists_nullSeq_of_isCriticalForm_of_isGroundState`, `WeightedGraph.schrodingerForm_pos_of_ne_zero`, `WeightedGraph.exists_isGroundState_of_isCriticalForm`, `WeightedGraph.isNullCriticalForm_iff_exists`.
- **Bounded product approximation**: `WeightedGraph.limsup_schrodingerForm_mul_le`, `WeightedGraph.tendsto_extSchrodingerForm_mul_of_nullSeq`.
- **Null-criticality characterization**: `WeightedGraph.isNullCriticalForm_of_extSchrodingerForm_eq_top`, `WeightedGraph.isNullCriticalForm_iff_not_exists_bdd_approx`.
- **Nontrivial witnesses on $\mathbb{N}$**: `WeightedGraph.pathWeight`, `WeightedGraph.isGraphWeight_pathWeight`, `WeightedGraph.isCriticalForm_pathWeight_zero`, `WeightedGraph.isSubcriticalForm_pathWeight_single`.

**Sources**: [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Takeda 2014](https://doi.org/10.1215/ijm/1427897177), *Criticality and subcriticality of generalized Schrödinger forms*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*


### Finite-Graph Differential Calculus, Implicit Laplacian Resolvent, and Simplex Wasserstein Gradient

`PaperLib.Combinatorics.WeightedGraph.DifferentialCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/DifferentialCalculus.lean) · 158 public theorems · 28 definitions · 1,273 lines

This module develops discrete differential calculus on finite weighted graphs, the implicit Laplacian resolvent $S_\tau = (I - \tau \Delta_G)^{-1}$, and affine simplex geometry with Wasserstein gradients on the probability simplex, using bare graph weights $\omega : V \to V \to \mathbb{R}$ (`WeightedGraph.IsGraphWeight`) and canonical Hilbert-space carriers `EuclideanSpace ℝ V` and `WeightedGraph.skewEdgeSubmodule V`.

**Main declarations**

- **Skew-symmetric edge fields and edge inner product**: `WeightedGraph.isGraphWeight_finite_iff`, `WeightedGraph.IsSkewEdgeField`, `WeightedGraph.skewEdgeFunSubmodule`, `WeightedGraph.edgeInner`, `WeightedGraph.edgeNormSq`, `WeightedGraph.edgeNorm`, `WeightedGraph.skewEdgeSubmodule`, `WeightedGraph.edgeInnerE`, `WeightedGraph.edgeNormSqE`, `WeightedGraph.edgeNormE`, `WeightedGraph.abs_edgeInner_le_edgeNorm_mul`.
- **Discrete gradient, divergence, Laplacian, and integration by parts**: `WeightedGraph.graphGrad`, `WeightedGraph.graphDiv`, `WeightedGraph.graphLaplacian`, `WeightedGraph.graphLaplacian_eq_graphDiv_graphGrad`, `WeightedGraph.graphLaplacian_eq_neg_formalLaplacian`, `WeightedGraph.sum_mul_graphDiv_eq_neg_edgeInner`, `WeightedGraph.sum_mul_graphLaplacian_eq_neg_edgeInner`, `WeightedGraph.graphGrad_eq_zero_iff_exists_const`, `WeightedGraph.edgeNormSq_graphGrad_eq_zero_iff_exists_const`, `WeightedGraph.graphLaplacian_eq_zero_iff_exists_const`, `WeightedGraph.graphGradCLM`, `WeightedGraph.graphDivCLM`, `WeightedGraph.graphLaplacianCLM`.
- **Implicit resolvent $S_\tau = (I - \tau \Delta_G)^{-1}$**: `WeightedGraph.resolventLeftCLM`, `WeightedGraph.resolventEquiv`, `WeightedGraph.graphResolvent`, `WeightedGraph.norm_graphResolvent_le`, `WeightedGraph.opNorm_graphResolvent_le`, `WeightedGraph.sum_graphResolvent`, `WeightedGraph.graphResolvent_const`, `WeightedGraph.le_graphResolvent_of_forall_le`, `WeightedGraph.graphResolvent_le_of_forall_le`, `WeightedGraph.lt_graphResolvent_of_forall_lt`, `WeightedGraph.abs_graphResolvent_le_sup`.
- **Simplex affine geometry, Wasserstein gradient, and witnesses**: `WeightedGraph.zeroSumSubmodule`, `WeightedGraph.zeroSumProj`, `WeightedGraph.unitSumHyperplane`, `WeightedGraph.probSimplex`, `WeightedGraph.probSimplexInterior`, `WeightedGraph.trimmedSimplex`, `WeightedGraph.trimmedSimplexInterior`, `WeightedGraph.convex_trimmedSimplex`, `WeightedGraph.isCompact_trimmedSimplex`, `WeightedGraph.simplexGrad`, `WeightedGraph.wassersteinGrad`, `WeightedGraph.wassersteinGrad_eq_graphGrad_of_fderiv`, `WeightedGraph.exists_connected_graphResolvent_fin2`, `WeightedGraph.exists_not_isSkewEdgeField_fin2`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*


### Dirichlet Eigenvalues, Spectral Bottom, and Finite-Domain Heat Kernels on Graphs

`PaperLib.Combinatorics.WeightedGraph.DirichletHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/DirichletHeatKernel.lean) · 71 public theorems · 10 definitions · 1,462 lines

Flags: 4 formalization caveats

This module develops the variational theory of the first Dirichlet eigenvalue $\lambda(U)$ and spectral bottom $\Lambda$, together with the finite-subset conjugated Dirichlet operator $H_U$, Dirichlet heat kernel $p_t^U(x, y)$, discrete parabolic comparison principle, and spectral trace bounds on universe-polymorphic weighted graphs $(X, b, m)$.

**Main declarations**

- **Weighted $\ell^2$ norm, first Dirichlet eigenvalue, and spectral bottom**: `WeightedGraph.weightedNormSq`, `WeightedGraph.dirichletEigenvalue`, `WeightedGraph.dirichletEigenvalue_nonneg`, `WeightedGraph.dirichletEigenvalue_mul_weightedNormSq_le`, `WeightedGraph.dirichletEigenvalue_mul_sum_le_laplacian`, `WeightedGraph.dirichletEigenvalue_anti`, `WeightedGraph.spectralBottom`, `WeightedGraph.spectralBottom_nonneg`, `WeightedGraph.spectralBottom_le_dirichletEigenvalue`, `WeightedGraph.spectralBottom_mul_weightedNormSq_le`, `WeightedGraph.spectralBottom_eq_sInf_finset`.
- **Finite-subset conjugated Dirichlet operator and heat kernel**: `WeightedGraph.euclideanUnit`, `WeightedGraph.dirichletSymmOp`, `WeightedGraph.isSymmetric_dirichletSymmOp`, `WeightedGraph.dirichletEigenvalue_le_inner_symmOp`, `WeightedGraph.dirichletHeatKernel`, `WeightedGraph.dirichletHeatApply`, `WeightedGraph.dirichletHeatKernel_symm`, `WeightedGraph.dirichletHeatKernel_add`, `WeightedGraph.hasDerivAt_dirichletHeatApply`, `WeightedGraph.hasDerivAt_dirichletHeatKernel`, `WeightedGraph.dirichletHeatKernel_nonneg`, `WeightedGraph.parabolic_comparison_finset`, `WeightedGraph.sum_dirichletHeatKernel_le_one`, `WeightedGraph.dirichletHeatKernel_le_inv_sqrt`, `WeightedGraph.dirichletHeatKernel_mono`, `WeightedGraph.sum_mul_dirichletHeatKernel_diag_eq`, `WeightedGraph.exists_eigenvalue_eq_dirichletEigenvalue`, `WeightedGraph.exp_neg_dirichletEigenvalue_le_trace`.
- **Concrete witnesses**: `WeightedGraph.exists_dirichletHeatKernel_fin2`, `WeightedGraph.exists_dirichletEigenvalue_gt_spectralBottom_fin2`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*; [Chung & Yau 1998](https://doi.org/10.37236/1444), *Coverings, Heat Kernels and Spanning Trees*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*


### Finite-Graph Dirichlet Energy, Variational Minimizers, and Maximum Principle

`PaperLib.Combinatorics.WeightedGraph.DirichletProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/DirichletProblem.lean) · 39 public theorems · 6 definitions · 755 lines

Flags: 1 formalization caveat

This module develops the discrete Dirichlet problem on finite weighted graphs $(V, b)$ with locally summable nonnegative symmetric edge weight $b : V \to V \to \mathbb{R}$ (`WeightedGraph.IsGraphWeight`) and boundary set $\Gamma \subseteq V$, without assuming connectedness of the support graph or nonemptiness of $\Gamma$. It establishes the variational equivalence between harmonic boundary-value solutions and minimizers of the discrete Dirichlet energy, global existence of minimizers and Dirichlet solutions via truncation and compactness, componentwise maximum/minimum principles, uniqueness, and boundary-data stability on vertices connected to $\Gamma$, a Markov transition bridge for harmonicity, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- **Dirichlet energy and finite sums**: `WeightedGraph.dirichletEnergy`, `WeightedGraph.dirichletEnergy_def`, `WeightedGraph.dirichletEnergy_nonneg`, `WeightedGraph.dirichletEnergy_zero`, `WeightedGraph.dirichletEnergy_const`, `WeightedGraph.dirichletEnergy_add_const`, `WeightedGraph.dirichletEnergy_neg`, `WeightedGraph.dirichletEnergy_smul`, `WeightedGraph.dirichletEnergy_eq_two_mul_schrodingerForm`, `WeightedGraph.weightedDegree_eq_sum`, `WeightedGraph.formalLaplacian_eq_sum`.
- **Discrete Dirichlet boundary-value problem**: `WeightedGraph.IsDirichletSolution`, `WeightedGraph.isDirichletSolution_def`, `WeightedGraph.isDirichletSolution_iff`, `WeightedGraph.IsDirichletSolution.eq_on`, `WeightedGraph.IsDirichletSolution.laplacian_eq_zero`, `WeightedGraph.IsDirichletSolution.add`, `WeightedGraph.IsDirichletSolution.sub`, `WeightedGraph.IsDirichletSolution.smul`, `WeightedGraph.IsDirichletSolution.neg`, `WeightedGraph.IsDirichletSolution.const`.
- **Discrete Green identity and variational characterization**: `WeightedGraph.sum_mul_formalLaplacian_eq_half_sum`, `WeightedGraph.dirichletEnergy_add_eq`, `WeightedGraph.isDirichletSolution_iff_isMinOn_dirichletEnergy`.
- **Global existence of minimizers and solutions**: `WeightedGraph.dirichletEnergy_clamp_le`, `WeightedGraph.exists_isMinOn_dirichletEnergy`, `WeightedGraph.exists_isDirichletSolution`.
- **Componentwise maximum principle, uniqueness, and stability**: `WeightedGraph.IsDirichletSolution.exists_reachable_le`, `WeightedGraph.IsDirichletSolution.exists_reachable_ge`, `WeightedGraph.IsDirichletSolution.eq_of_exists_reachable`, `WeightedGraph.IsDirichletSolution.abs_le_sup'_of_exists_reachable`, `WeightedGraph.IsDirichletSolution.abs_sub_le_sup'_of_exists_reachable`.
- **Random walk transition bridge**: `WeightedGraph.rwTransition`, `WeightedGraph.rwTransition_def`, `WeightedGraph.rwTransition_nonneg`, `WeightedGraph.sum_rwTransition_eq_one`, `WeightedGraph.formalLaplacian_eq_zero_iff_rwTransition`.
- **Non-vacuity and sharpness witnesses**: `WeightedGraph.path3Weight`, `WeightedGraph.path3BC`, `WeightedGraph.path3Sol`, `WeightedGraph.isGraphWeight_path3Weight`, `WeightedGraph.isDirichletSolution_path3`, `WeightedGraph.eq_path3Sol_of_isDirichletSolution`, `WeightedGraph.exists_unique_dirichletSolution_path3`, `WeightedGraph.exists_two_dirichletSolutions_fin2`.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Chung & Berenstein 2005](https://doi.org/10.1137/s0036139903432743), *Harmonic Functions and Inverse Conductivity Problems on Networks*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Baker & Rumely 2007](https://doi.org/10.4153/cjm-2007-010-2), *Harmonic Analysis on Metrized Graphs*


### Finite-Graph Measure-Weighted Dirichlet Principal Eigenpair and Logistic Uniqueness

`PaperLib.Combinatorics.WeightedGraph.DirichletSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/DirichletSpectrum.lean) · 14 public theorems · 3 definitions · 591 lines

Flags: 1 formalization caveat

This module develops the discrete Dirichlet eigenvalue problem for the positive-semidefinite measure-weighted graph Laplacian `WeightedGraph.measureLaplacian` (defined in `PaperLib.Combinatorics.WeightedGraph.MeasureLaplacian`) on an interior subset `Ω : Finset V`, discrete Green's identities on `Ω`, existence and positivity of the principal Dirichlet eigenpair via Metzler Perron–Frobenius theory (`Matrix.IsMetzler`), maximum-principle bounds and uniqueness for positive steady states of the Dirichlet logistic equation, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- **Green's identities and Dirichlet eigenpairs**: `WeightedGraph.measureLaplacian_eq_neg_inv_mul_graphLaplacian`, `WeightedGraph.sum_mul_measureLaplacian_eq_symm`, `WeightedGraph.sum_mul_measureLaplacian_eq`, `WeightedGraph.IsDirichletEigenpair`, `WeightedGraph.isDirichletEigenpair_def`, `WeightedGraph.isDirichletEigenpair_iff`, `WeightedGraph.dirichletOperatorMatrix`, `WeightedGraph.exists_pos_dirichletPrincipalEigenpair`.
- **Dirichlet logistic steady states**: `WeightedGraph.IsDirichletLogisticSol`, `WeightedGraph.isDirichletLogisticSol_def`, `WeightedGraph.isDirichletLogisticSol_iff`, `WeightedGraph.isDirichletLogisticSol_le_div`, `WeightedGraph.eq_of_isDirichletLogisticSol`.
- **Non-vacuity and sharpness witnesses**: `WeightedGraph.exists_dirichletPrincipalEigenpair_path3`, `WeightedGraph.exists_disconnected_interior_two_eigenvalues_path3`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chung & Berenstein 2005](https://doi.org/10.1137/s0036139903432743), *Harmonic Functions and Inverse Conductivity Problems on Networks*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*


### Domain Dirichlet Heat Kernels and Stochastic Completeness

`PaperLib.Combinatorics.WeightedGraph.DomainHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/DomainHeatKernel.lean) · 24 public theorems · 2 definitions · 705 lines

Flags: 1 formalization caveat

This module constructs the domain Dirichlet heat kernel $p_t^U(x, y)$ on an arbitrary subset $U \subseteq X$ of a weighted graph $(X, b, m)$ as the monotone supremum of the canonical finite-subset Dirichlet heat kernels `WeightedGraph.dirichletHeatKernel` over finite subsets $S \subseteq U$, identifies $p_t^X = p_t$ with the canonical minimal heat kernel `WeightedGraph.minimalHeatKernel` for $t \ge 0$, and defines stochastic completeness `WeightedGraph.IsStochasticallyComplete` directly on `WeightedGraph.minimalHeatKernel`, under standard Lean axioms.

**Main declarations**

- **Domain Dirichlet heat kernel**: `WeightedGraph.domainHeatKernel`, `WeightedGraph.domainHeatKernel_def`, `WeightedGraph.domainHeatKernel_of_neg`, `WeightedGraph.dirichletHeatKernel_le_domainHeatKernel`, `WeightedGraph.domainHeatKernel_nonneg`, `WeightedGraph.domainHeatKernel_le_inv`, `WeightedGraph.domainHeatKernel_of_notMem_left`, `WeightedGraph.domainHeatKernel_of_notMem_right`, `WeightedGraph.domainHeatKernel_mono`, `WeightedGraph.domainHeatKernel_symm`, `WeightedGraph.domainHeatKernel_univ`, `WeightedGraph.summable_domainHeatKernel_mul`, `WeightedGraph.tsum_domainHeatKernel_mul_le_one`.
- **Exhaustion convergence, regularity, and heat equation**: `WeightedGraph.tendsto_dirichletHeatKernel_of_exhaustion`, `WeightedGraph.tendsto_dirichletHeatKernel_of_exhaustion_univ`, `WeightedGraph.abs_domainHeatKernel_sub_le`, `WeightedGraph.continuousOn_domainHeatKernel`, `WeightedGraph.measurable_domainHeatKernel`, `WeightedGraph.aemeasurable_minimalHeatKernel_Ioi`, `WeightedGraph.aestronglyMeasurable_minimalHeatKernel_Ioi`, `WeightedGraph.hasDerivAt_domainHeatKernel`.
- **Stochastic completeness**: `WeightedGraph.IsStochasticallyComplete`, `WeightedGraph.isStochasticallyComplete_def`, `WeightedGraph.isStochasticallyComplete_iff`, `WeightedGraph.isStochasticallyComplete_iff_pos`, `WeightedGraph.isStochasticallyComplete_of_finite`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*


### Finite Minimum Principles, Uniformized Generators, and Finite Dirichlet Heat Kernels

`PaperLib.Combinatorics.WeightedGraph.FiniteHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/FiniteHeatKernel.lean) · 45 public theorems · 4 definitions · 1,145 lines

Flags: 2 formalization caveats

This module complements `WeightedGraph.IntrinsicMetricExt` and `WeightedGraph.DirichletHeatKernel` on weighted graphs $(X, b, m)$ under standard Lean axioms. Using the canonical normalized degree `WeightedGraph.normWeightedDegree`, measure-normalized formal Laplacian `WeightedGraph.weightedFormalLaplacian`, and finite Dirichlet heat kernel `WeightedGraph.dirichletHeatKernel`, we establish:

- conformal scaling, finite-sum, and truncation stability lemmas for `weightedFormalLaplacian`;
- shifted and unshifted finite-domain minimum, comparison, and strict-positivity principles on exiting finite subsets (`WeightedGraph.ExitsFinset`);
- the finite Dirichlet Metzler generator matrix `WeightedGraph.dirichletGenMatrix`, its Poisson uniformization matrix `WeightedGraph.uniformizedMatrix`, and the exact bridge identities `WeightedGraph.dirichletHeatKernel_eq_matrixExp`, `WeightedGraph.hasSum_dirichletHeatKernel_uniformized`, and `WeightedGraph.dirichletHeatKernel_eq_tsum_uniformized`;
- additional properties of `WeightedGraph.dirichletHeatKernel` not in `DirichletHeatKernel`: global continuity, pointwise upper bound $p_t^S(x, y) \le m(y)^{-1}$, row-sum ODE, conservation on closed finite components, and uniform-in-$S$ time Lipschitz continuity.

**Main declarations**

- **Supplementary Laplacian API**: `WeightedGraph.weightedDegree_eq_sum_of_subset`, `WeightedGraph.normWeightedDegree_eq_sum_toFinset`, `WeightedGraph.mul_weightedFormalLaplacian_eq_formalLaplacian`, `WeightedGraph.weightedFormalLaplacian_eq_sum_of_subset`, `WeightedGraph.weightedFormalLaplacian_eq_normWeightedDegree_mul_sub`, `WeightedGraph.weightedFormalLaplacian_sum`, `WeightedGraph.weightedFormalLaplacian_conformal`, `WeightedGraph.weightedFormalLaplacian_max_sub_zero_le`, `WeightedGraph.weightedFormalLaplacian_max_sub_zero_nonpos`, `WeightedGraph.weightedFormalLaplacian_min_const_nonneg`.
- **Finite-domain minimum and comparison principles**: `WeightedGraph.nonneg_of_weightedFormalLaplacian_add_smul_nonneg_on`, `WeightedGraph.le_of_weightedFormalLaplacian_add_smul_le_on`, `WeightedGraph.ExitsFinset`, `WeightedGraph.ExitsFinset.of_connected_of_compl_nonempty`, `WeightedGraph.ExitsFinset.of_connected_of_infinite`, `WeightedGraph.nonneg_of_weightedFormalLaplacian_nonneg_on`, `WeightedGraph.le_of_weightedFormalLaplacian_le_on`, `WeightedGraph.pos_of_nonneg_of_weightedFormalLaplacian_nonneg_on`, `WeightedGraph.pos_of_weightedFormalLaplacian_nonneg_on`.
- **Uniformized generators and heat-kernel bridge**: `WeightedGraph.dirichletGenMatrix`, `WeightedGraph.isMetzler_dirichletGenMatrix`, `WeightedGraph.uniformizedMatrix`, `WeightedGraph.isEntrywiseNonneg_uniformizedMatrix`, `WeightedGraph.uniformizedMatrix_rowSum_le_one`, `WeightedGraph.uniformizedMatrix_pow_rowSum_le_one`, `WeightedGraph.hasSum_exp_smul_dirichletGenMatrix_uniformized`, `WeightedGraph.dirichletHeatKernel_eq_matrixExp`, `WeightedGraph.hasSum_dirichletHeatKernel_uniformized`, `WeightedGraph.dirichletHeatKernel_eq_tsum_uniformized`.
- **Additional finite Dirichlet heat-kernel bounds**: `WeightedGraph.dirichletHeatKernel_le_inv`, `WeightedGraph.continuous_dirichletHeatKernel`, `WeightedGraph.continuousOn_dirichletHeatKernel`, `WeightedGraph.hasDerivAt_sum_dirichletHeatKernel_mul`, `WeightedGraph.sum_dirichletHeatKernel_mul_eq_one_of_closed`, `WeightedGraph.abs_deriv_dirichletHeatKernel_le`, `WeightedGraph.abs_dirichletHeatKernel_sub_le`.

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1007/bf02214660), *Nash inequalities for finite Markov chains*; [Chung & Yau 1998](https://doi.org/10.37236/1444), *Coverings, Heat Kernels and Spanning Trees*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*


### Locally Summable Weighted Graphs, Formal Schrödinger Operators, and Ground State Transform

`PaperLib.Combinatorics.WeightedGraph.FormalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/FormalOperator.lean) · 105 public theorems · 14 definitions · 1,045 lines

Flags: 1 formalization caveat

This module develops the formal operator and quadratic-form calculus on general locally summable weighted graphs $(X, b)$, without assuming local finiteness. A graph weight is modeled directly by a bare function $b : X \to X \to \mathbb{R}$ satisfying `WeightedGraph.IsGraphWeight`, with associated combinatorial support graph `WeightedGraph.supportGraph` and formal domain $F(X) = \{f : X \to \mathbb{R} \mid \forall x,\, \sum_y b(x, y) |f(y)| < \infty\}$.

**Main declarations**

- **Weighted graph predicates and bridges**: `WeightedGraph.IsGraphWeight`, `WeightedGraph.supportGraph`, `WeightedGraph.simpleGraphWeight`, `WeightedGraph.isGraphWeight_simpleGraphWeight`, `WeightedGraph.supportGraph_simpleGraphWeight`, `WeightedGraph.weightedDegree`, `WeightedGraph.exists_isGraphWeight_nat`, `WeightedGraph.exists_not_isGraphWeight_fin2`.
- **Formal domain $F(X)$**: `WeightedGraph.InFormalDomain`, `WeightedGraph.inFormalDomain_of_bdd`, `WeightedGraph.inFormalDomain_finsupp`, `WeightedGraph.inFormalDomain_of_locallyFinite`, `WeightedGraph.inFormalDomain_sqrt`, `WeightedGraph.inFormalDomain_sqrt_mul`, `WeightedGraph.exists_inFormalDomain_and_not_nat`.
- **Formal Laplacian and Schrödinger operators**: `WeightedGraph.formalLaplacian`, `WeightedGraph.formalSchrodinger`, `WeightedGraph.summable_edge_diff`, `WeightedGraph.formalLaplacian_eq_deg_mul_sub`, `WeightedGraph.formalLaplacian_simpleGraphWeight_eq`.
- **Bilinear, quadratic, and extended forms**: `WeightedGraph.schrodingerBilin`, `WeightedGraph.schrodingerForm`, `WeightedGraph.extSchrodingerForm`, `WeightedGraph.schrodingerBilin_eq_polarization`, `WeightedGraph.schrodingerForm_mapRange_le`, `WeightedGraph.schrodingerForm_abs_le`, `WeightedGraph.schrodingerForm_min_const_le`, `WeightedGraph.extSchrodingerForm_coe_finsupp`, `WeightedGraph.extSchrodingerForm_le_liminf`.
- **Green's formula**: `WeightedGraph.green_formula`, `WeightedGraph.green_formula_finsupp`.
- **Ground state transform**: `WeightedGraph.gstWeight`, `WeightedGraph.gstPotential`, `WeightedGraph.isGraphWeight_gstWeight`, `WeightedGraph.supportGraph_gstWeight`, `WeightedGraph.inFormalDomain_div_gstWeight_iff`, `WeightedGraph.formalSchrodinger_gstWeight`, `WeightedGraph.finsuppDiv`, `WeightedGraph.finsuppMul`, `WeightedGraph.ground_state_transform`, `WeightedGraph.ground_state_transform_conjugated`, `WeightedGraph.schrodingerForm_nonneg_of_superharmonic`.
- **Discrete Harnack strict positivity**: `WeightedGraph.pos_of_superharmonic_of_connected`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*; [Takeda 2014](https://doi.org/10.1215/ijm/1427897177), *Criticality and subcriticality of generalized Schrödinger forms*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*


### Friedrichs Heat Semigroup and Heat Kernel on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.FriedrichsHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/FriedrichsHeatKernel.lean) · 27 public theorems · 7 definitions · 949 lines

This module constructs the real heat semigroup $P_t = e^{-t \Delta_{\omega, c}}$ associated to the Friedrichs weighted graph Laplacian $\Delta_{\omega, c}$ on locally finite simple graphs $G = (V, E)$ via the real bounded Borel functional calculus `SimpleGraph.friedrichsBorelOp`, establishes its contraction, spectral-bottom decay, strong continuity, analytic smoothing, Hilbert-space and pointwise heat equations, Beurling–Deny / Post–Widder positivity preservation, and heat-kernel representation $p_t(x, y) = (P_t \delta_y)(x)$ with symmetry, nonnegativity, and the Chapman–Kolmogorov identity.

**Main declarations**

- **Heat semigroup**: `SimpleGraph.friedrichsHeatSemigroup`, `SimpleGraph.friedrichsHeatSemigroup_zero`, `SimpleGraph.friedrichsHeatSemigroup_add`, `SimpleGraph.friedrichsHeatSemigroup_symm`, `SimpleGraph.isSelfAdjoint_friedrichsHeatSemigroup`, `SimpleGraph.norm_friedrichsHeatSemigroup_le`, `SimpleGraph.norm_friedrichsHeatSemigroup_le_one`, `SimpleGraph.continuousOn_friedrichsHeatSemigroup_apply`, `SimpleGraph.continuousOn_friedrichsHeatSemigroup_apply_vertex`, `SimpleGraph.friedrichsHeatSemigroup_mem_domain`, `SimpleGraph.hasDerivAt_friedrichsHeatSemigroup`, `SimpleGraph.hasDerivAt_friedrichsHeatSemigroup_apply`, `SimpleGraph.continuousOn_deriv_friedrichsHeatSemigroup_apply`, `SimpleGraph.friedrichsHeatSemigroup_nonneg`, `SimpleGraph.friedrichsHeatSemigroup_apply_of_eigenvec`.
- **Heat kernel**: `SimpleGraph.friedrichsHeatKernel`, `SimpleGraph.friedrichsHeatKernel_def`, `SimpleGraph.friedrichsHeatKernel_eq_inner`, `SimpleGraph.friedrichsHeatKernel_zero`, `SimpleGraph.friedrichsHeatKernel_symm`, `SimpleGraph.friedrichsHeatKernel_nonneg`, `SimpleGraph.friedrichsHeatSemigroup_apply_eq_tsum`, `SimpleGraph.friedrichsHeatKernel_chapman_kolmogorov_inner`, `SimpleGraph.friedrichsHeatKernel_chapman_kolmogorov`, `SimpleGraph.hasDerivAt_friedrichsHeatKernel`, `SimpleGraph.continuousOn_friedrichsHeatKernel`.
- **Concrete witness on $K_2$**: `SimpleGraph.friedrichsHeatKernel_completeGraph_fin2_diag`, `SimpleGraph.friedrichsHeatKernel_completeGraph_fin2_offDiag`, `SimpleGraph.friedrichsHeatSemigroup_completeGraph_fin2_ne_zero`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*


### Friedrichs Weighted Graph Laplacian, Spectral Bottom, and Real Borel Calculus

`PaperLib.Combinatorics.WeightedGraph.FriedrichsLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/FriedrichsLaplacian.lean) · 46 public theorems · 16 definitions · 1,401 lines

Flags: 2 formalization caveats

This module constructs the Friedrichs self-adjoint extension of the minimal weighted graph Laplacian $\Delta_{\omega, c}$ on locally finite simple graphs $G = (V, E)$, defines its spectral bottom $\Lambda(G, \omega, c) = \inf \sigma(\Delta_{\omega, c})$, builds its complexification $\Delta_{\omega, c, \mathbb{C}}$ on $\ell^2(V; \mathbb{C})$, proves conjugation invariance of its spectral projection-valued measure, and develops the real bounded Borel functional calculus $f(\Delta_{\omega, c})$ on $\ell^2_\omega(V; \mathbb{R})$ together with normalized vertex Dirac vectors $\delta_y$.

**Main declarations**

- **Normalized vertex Dirac vectors**: `SimpleGraph.diracWeightedL2`, `SimpleGraph.diracWeightedL2_def`, `SimpleGraph.diracWeightedL2_apply`, `SimpleGraph.diracWeightedL2_apply_self`, `SimpleGraph.diracWeightedL2_apply_of_ne`, `SimpleGraph.inner_diracWeightedL2_left`, `SimpleGraph.inner_diracWeightedL2_right`, `SimpleGraph.norm_sq_diracWeightedL2`, `SimpleGraph.diracWeightedL2_nonneg`, `SimpleGraph.diracWeightedL2_ne_zero`.
- **Friedrichs Laplacian**: `SimpleGraph.isNonnegative_weightedLaplacianPMap`, `SimpleGraph.friedrichsLaplacian`, `SimpleGraph.friedrichsLaplacian_def`, `SimpleGraph.le_friedrichsLaplacian`, `SimpleGraph.friedrichsLaplacian_le_adjoint`, `SimpleGraph.dense_friedrichsLaplacian_domain`, `SimpleGraph.isSelfAdjoint_friedrichsLaplacian`, `SimpleGraph.isNonnegative_friedrichsLaplacian`, `SimpleGraph.finsuppToWeightedL2_mem_friedrichsLaplacian_domain`, `SimpleGraph.friedrichsLaplacian_apply_finsupp`, `SimpleGraph.friedrichsLaplacian_apply_eq_formal`, `SimpleGraph.exists_finsupp_tendsto_energy`.
- **Spectral bottom**: `SimpleGraph.spectralBottom`, `SimpleGraph.spectralBottom_def`, `SimpleGraph.spectralBottom_nonneg`, `SimpleGraph.hasLowerBound_friedrichsLaplacian_spectralBottom`, `SimpleGraph.spectralBottom_le_rayleigh`, `SimpleGraph.spectralBottom_le_dirichlet_div_norm_sq`.
- **Complexification and real Borel functional calculus**: `SimpleGraph.friedrichsLaplacianComplex`, `SimpleGraph.mem_friedrichsLaplacianComplex_domain_iff`, `SimpleGraph.friedrichsLaplacianComplex_apply_eq`, `SimpleGraph.isSelfAdjoint_friedrichsLaplacianComplex`, `SimpleGraph.hasLowerBound_friedrichsLaplacianComplex_iff`, `SimpleGraph.isNonnegative_friedrichsLaplacianComplex`, `SimpleGraph.spectralBottom_eq_inf_spectrum`, `SimpleGraph.friedrichsSpectralPVM`, `SimpleGraph.friedrichsSpectralPVM_def`, `SimpleGraph.friedrichsSpectralPVM_ae_ge_spectralBottom`, `SimpleGraph.friedrichsSpectralPVM_ae_nonneg`, `SimpleGraph.friedrichsBorelOp`, `SimpleGraph.friedrichsBorelOp_congr_ae`, `SimpleGraph.friedrichsBorelOp_one`, `SimpleGraph.friedrichsBorelOp_neg`, `SimpleGraph.friedrichsBorelOp_sub`, `SimpleGraph.friedrichsBorelOp_real_smul`, `SimpleGraph.friedrichsBorelOp_mul`, `SimpleGraph.friedrichsBorelOp_symm`, `SimpleGraph.norm_friedrichsBorelOp_le_of_ae`, `SimpleGraph.friedrichsBorelOp_mem_domain_and_apply`, `SimpleGraph.tendsto_friedrichsBorelOp_of_dominated_convergence`, `SimpleGraph.friedrichsBorelOp_apply_of_eigenvec`.
- **Concrete witness on $K_2$**: `SimpleGraph.spectralBottom_completeGraph_fin2`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*; [Brooks 1981](https://doi.org/10.1007/bf01174771), *A relation between growth and the spectrum of the Laplacian*; [Takeda 2014](https://doi.org/10.1215/ijm/1427897177), *Criticality and subcriticality of generalized Schrödinger forms*


### Green Kernels and Mean Exit Times on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.GreenKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/GreenKernel.lean) · 76 public theorems · 10 definitions · 1,498 lines

Flags: 2 formalization caveats

This module develops finite-domain, general-domain, and global Green kernels and mean exit times for locally finite weighted graphs $(X, b, m)$ over `WeightedGraph.dirichletHeatKernel`, `WeightedGraph.domainHeatKernel`, and `WeightedGraph.minimalHeatKernel`, using only standard Lean axioms.

**Main declarations**

- **Countability**: `WeightedGraph.countable_of_connected_of_isLocallyFiniteWeight`.
- **Finite Dirichlet Green kernel**: `WeightedGraph.dirichletGreenKernelFin`, `WeightedGraph.dirichletGreenKernelFinReal`, Neumann series `WeightedGraph.dirichletGreenKernelFin_eq_tsum_uniformized`, finiteness, heat-kernel decay (`WeightedGraph.tendsto_dirichletHeatKernel_atTop_zero`), finite Poisson equations (`WeightedGraph.weightedFormalLaplacian_dirichletGreenKernelFinReal`, `WeightedGraph.formalLaplacian_dirichletGreenKernelFinReal`), uniqueness, conformal invariance, and diagonal positivity.
- **Domain and global Green kernels**: `WeightedGraph.dirichletGreenKernel`, `WeightedGraph.greenKernel`, `WeightedGraph.IsNonParabolic`, exhaustion convergence, connectedness dichotomy, conformal invariance, domain/global Poisson equations, and `WeightedGraph.isStochasticallyComplete_of_not_isNonParabolic`.
- **Mean exit times**: `WeightedGraph.dirichletMeanExitTimeFin`, `WeightedGraph.dirichletMeanExitTimeFinReal`, `WeightedGraph.dirichletMeanExitTime`, `WeightedGraph.meanExitTime`, finite/domain/global Poisson equations, exhaustion convergence, Tonelli identities, finiteness dichotomy, and minimality.
- **Concrete benchmarks**: `WeightedGraph.meanExitTime_pathWeight_eq_top`, `WeightedGraph.dirichletGreenKernelFinReal_pathWeight_singleton_zero`, `WeightedGraph.isNonParabolic_natExplosiveWeight`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Kigami 2012](https://doi.org/10.1090/s0065-9266-2011-00632-5), *Resistance Forms, Quasisymmetric Maps and Heat Kernel Estimates*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*


### Weighted Hardy–Rellich Equalities and $\ell^p$-Hardy Inequalities

`PaperLib.Combinatorics.WeightedGraph.HardyRellich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/HardyRellich.lean) · 62 public theorems · 14 definitions · 1,085 lines

Flags: 2 formalization caveats

This module develops the discrete weighted calculus, first- and second-order weighted Hardy–Rellich equalities, iterated higher-order weighted Hardy–Rellich equalities, and the discrete $\ell^p$-Picone and weighted $\ell^p$-Hardy inequalities on locally finite weighted graphs $(X, b)$.

**Main declarations**

- **Locally finite weights and discrete calculus**: `WeightedGraph.IsLocallyFiniteWeight`, `WeightedGraph.IsLocallyFiniteWeight.inFormalDomain`, `WeightedGraph.formalLaplacianFinsupp`, `WeightedGraph.gradInner`, `WeightedGraph.gradNormSq`, `WeightedGraph.edgeDiv`, `WeightedGraph.weightedLapOp`, `WeightedGraph.weightedHardyRem`, `WeightedGraph.lapQuotient`.
- **Elementary identities**: `WeightedGraph.formalLaplacian_mul`, `WeightedGraph.tsum_mul_formalLaplacian_sq`, `WeightedGraph.tsum_mul_formalLaplacian_sq_eq`, `WeightedGraph.tsum_edgeDiv_mul_eq_neg`, `WeightedGraph.weightedLapOp_eq_neg_edgeDiv`.
- **First- and second-order weighted Hardy–Rellich equalities**: `WeightedGraph.weighted_hardy_eq`, `WeightedGraph.weighted_hardy_le`, `WeightedGraph.weighted_rellich_second_order_eq`.
- **Iterated higher-order weighted Hardy–Rellich equalities**: `WeightedGraph.formalLaplacianPow`, `WeightedGraph.formalLaplacianPowFinsupp`, `WeightedGraph.weighted_hardy_rellich_even_eq`, `WeightedGraph.weighted_hardy_rellich_odd_eq`, `WeightedGraph.hardy_rellich_unweighted_even_le`, `WeightedGraph.hardy_rellich_unweighted_odd_le`.
- **Discrete Picone and weighted $\ell^p$-Hardy inequalities**: `WeightedGraph.signedPow`, `WeightedGraph.gradNormLp`, `WeightedGraph.edgeGradSignedPow`, `WeightedGraph.picone_inequality`, `WeightedGraph.weighted_lp_hardy_le`.
- **Concrete witnesses**: `WeightedGraph.exists_weighted_hardy_rellich_fin2`, `WeightedGraph.exists_weighted_lp_hardy_fin2`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Kombe & Özaydin 2009](https://doi.org/10.1090/s0002-9947-09-04642-x), *Improved Hardy and Rellich inequalities on Riemannian manifolds*; [Ruzhansky & Suragan 2017](https://doi.org/10.1016/j.aim.2017.07.020), *Hardy and Rellich inequalities, identities, and sharp remainders on homogeneous groups*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*


### Normalized Laplacians, Spectral Transfer, and Heat Kernels on Weighted Graph Coverings

`PaperLib.Combinatorics.WeightedGraph.HeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/HeatKernel.lean) · 94 public theorems · 13 definitions · 1,488 lines

Flags: 2 formalization caveats

This module develops the $\ell^2(V; \mathbb{C})$ operator theory of normalized Laplacians and heat kernels on general symmetric locally summable weighted graphs $(V, w)$ (allowing self-loops and isolated vertices), together with fiber-summation intertwining identities, finite-fiber eigenfunction pullbacks, continuous functional calculus intertwining, spectral inclusion and strong-regular spectral equality, and singleton-fiber heat-kernel formulas across Chung–Yau coverings of weighted graphs, extending Chung–Yau (1999) and Karlsson–Kashaeva (2025).

**Main declarations**

- **Basis and matrix coefficients**: `WeightedGraph.deltaLp`, `WeightedGraph.opMatrixCoeff`, `WeightedGraph.hasSum_smul_deltaLp`, `WeightedGraph.hasSum_opMatrixCoeff_mul_apply`, `WeightedGraph.ext_opMatrixCoeff`, `WeightedGraph.hasSum_opMatrixCoeff_comp`.
- **Normalized adjacency and Laplacian**: `WeightedGraph.weightedDegree_pos_of_weight_ne_zero`, `WeightedGraph.normAdjOp`, `WeightedGraph.normLaplacian`, `WeightedGraph.isSelfAdjoint_normAdjOp`, `WeightedGraph.isSelfAdjoint_normLaplacian`.
- **Covering intertwining and pullbacks**: `WeightedGraph.IsCoveringWith.hasSum_fiber`, `WeightedGraph.hasSum_opMatrixCoeff_normLaplacian_fiber`, `WeightedGraph.coveringPullback`, `WeightedGraph.exists_const_coveringPullback`, `WeightedGraph.normLaplacian_comp_coveringPullback`, `WeightedGraph.normLaplacian_coveringPullback_eq_smul`, `WeightedGraph.coveringPullbackIsometry`, `WeightedGraph.hasSum_opMatrixCoeff_normLaplacian_pow_fiber`.
- **Heat operator and heat kernel**: `WeightedGraph.heatOp`, `WeightedGraph.heatKernel`, `WeightedGraph.hasDerivAt_heatOp`, `WeightedGraph.hasDerivAt_heatKernel`, `WeightedGraph.hasSum_heatKernel_fiber`, `WeightedGraph.heatKernel_eq_of_preimage_singleton`, `WeightedGraph.heatKernel_eq_inv_sqrt_card_of_preimage_singleton`.
- **Functional calculus and spectral transfer**: `WeightedGraph.cfc_normLaplacian_comp_coveringPullback`, `WeightedGraph.spectrum_normLaplacian_subset_of_isCovering`, `WeightedGraph.spectrum_normLaplacian_eq_of_coversStronglyRegularlyAt`, `WeightedGraph.spectrum_complex_normLaplacian_eq_of_coversStronglyRegularlyAt`.
- **Witnesses**: `WeightedGraph.exists_normLaplacian_ne_zero_fin2`, `WeightedGraph.exists_strongCovering_uneven_fibers_heatKernel`, `WeightedGraph.exists_spectrum_normLaplacian_ne_fin2`.

**Sources**: [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chung & Yau 1998](https://doi.org/10.37236/1444), *Coverings, Heat Kernels and Spanning Trees*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*; [Angluin & Gardiner 1981](https://doi.org/10.1016/0095-8956(81)90062-9), *Finite common coverings of pairs of regular graphs*


### Walk Edge Multiplicities and Hop-Constrained Weighted Distances

`PaperLib.Combinatorics.WeightedGraph.HopDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/HopDistance.lean) · 32 public theorems · 2 definitions · 565 lines

This module introduces undirected edge multiplicities along simple-graph walks and hop-constrained weighted walk distances taking values in `WithTop ℝ`.

**Main declarations**

- `SimpleGraph.Walk.edgeCount`: multiplicity of an undirected edge `e : Sym2 V` in `p.edges`.
- `SimpleGraph.Walk.IsPath.edgeCount_le_one`, `SimpleGraph.Walk.sum_edgeCount_eq_length`, `SimpleGraph.Walk.weight_eq_sum_edgeCount`: path multiplicity bound, total multiplicity sum, and edge-multiplicity expansion of `SimpleGraph.Walk.weight` on finite graphs.
- `SimpleGraph.Walk.le_sum_edgeCount_mul_of_mem_support`: triangle-inequality walk edge decomposition for subadditive vertex functionals `F : V → V → ℝ` along walks supported in a subset `S : Set V`.
- `SimpleGraph.hopWeightedDist`: infimum of `p.weight w` over walks `p : G.Walk u v` of length at most `h`, returning `⊤ : WithTop ℝ` when `G.edist u v > h`.
- `SimpleGraph.hopWeightedDist_ne_top_iff_edist`, `SimpleGraph.hopWeightedDist_triangle`, `SimpleGraph.coe_weightedDist_le_hopWeightedDist`, `SimpleGraph.exists_isPath_length_le_weight_eq_hopWeightedDist`: reachability characterization, hop-additive triangle inequality, comparison with `SimpleGraph.weightedDist`, and finite-graph path attainment.
- Concrete witnesses on `SimpleGraph.cycleGraph 4` and `completeGraph (Fin 3)` separating hop-constrained and unconstrained weighted distances and demonstrating `⊤` vs finite values.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Kruskal 1956](https://doi.org/10.1090/s0002-9939-1956-0078686-7), *On the shortest spanning subtree of a graph and the traveling salesman problem*; [Held & Karp 1971](https://doi.org/10.1007/bf01584070), *The traveling-salesman problem and minimum spanning trees: Part II*; [Cornuéjols & Nemhauser 1978](https://doi.org/10.1007/bf01588956), *Tight bounds for Christofides' traveling salesman heuristic*


### Integrated Maximum Principle, Twisted Heat Bounds, and Spectral Bottom Vanishing

`PaperLib.Combinatorics.WeightedGraph.IntrinsicHeatBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/IntrinsicHeatBounds.lean) · 11 public theorems · 0 definitions · 1,407 lines

This module proves the Bauer–Hua–Yau integrated maximum principle for Lipschitz exponential weights with respect to an intrinsic pseudo-metric of bounded jump size on locally finite weighted graphs $(G, \omega, c)$ (both in $\ell^2_\omega$ for bounded weights and in $\mathbb{R}_{\ge 0}^\infty$ for arbitrary Lipschitz weights), deduces the corresponding $L^2$-norm estimates for the exponentially twisted Friedrichs heat semigroup $P_t^w = e^w P_t e^{-w}$, and proves Brooks–Sturm vanishing of the spectral bottom $\Lambda(G, \omega, c) = 0$ under polynomial volume doubling, together with a concrete infinite-graph witness on `SimpleGraph.natRayGraph`.

**Main declarations**

- **Hyperbolic comparison inequalities**: `SimpleGraph.cosh_sub_one_div_sq_mono`, `SimpleGraph.cosh_sub_one_le_mul_div_sq`.
- **Integrated maximum principle and twisted semigroup norm bounds**: `SimpleGraph.integratedMaxPrinciple_antitone`, `SimpleGraph.norm_sq_expMulWeightedL2_friedrichsHeatSemigroup_le`, `SimpleGraph.norm_sq_twistedHeatSemigroup_apply_le`, `SimpleGraph.norm_twistedHeatSemigroup_le`, `SimpleGraph.integratedMaxPrinciple_ennreal_antitone`, `SimpleGraph.tsum_ennreal_exp_mul_friedrichsHeatSemigroup_le`.
- **Brooks–Sturm spectral-bottom vanishing and concrete witness**: `SimpleGraph.spectralBottom_eq_zero_of_volDoubling`, `SimpleGraph.natRayGraph_sqrt_degree_pos`, `SimpleGraph.spectralBottom_natRayGraph_eq_zero`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Brooks 1981](https://doi.org/10.1007/bf01174771), *A relation between growth and the spectrum of the Laplacian*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*


### Intrinsic Pseudometrics, Universal Bounds, and Pointwise Compactness on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.IntrinsicMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/IntrinsicMetric.lean) · 91 public theorems · 14 definitions · 1,106 lines

Flags: 3 formalization caveats

This module develops the theory of intrinsic pseudometrics and intrinsic metrics on locally summable weighted graphs $(X, b)$ equipped with a vertex measure $m : X \to \mathbb{R}$, following Frank–Lenz–Wingert and Keller–Lenz–Wojciechowski:

1. **Bare-function graph pseudometrics and metrics** (`WeightedGraph.IsGraphPseudoMetric`, `WeightedGraph.IsGraphMetric`, `WeightedGraph.distOfFun`), closed under conic combinations, pointwise maxima, and pointwise limits, with bridges to `PseudoMetricSpace` and `MetricSpace`.
2. **Measure-normalized discrete gradients and intrinsic pseudometrics** (`WeightedGraph.intrinsicGradSq`, `WeightedGraph.intrinsicGradNorm`, `WeightedGraph.HasIntrinsicGradLe`, `WeightedGraph.IsIntrinsic`, `WeightedGraph.IsIntrinsicMetric`), with explicit summability guards, Minkowski subadditivity, $1$-Lipschitz contraction, and the discrete Rademacher property.
3. **Path pseudometrics, universal edge bounds, pointwise compactness, and degree-normalized metrics** (`WeightedGraph.pathPseudoMetric`, `WeightedGraph.universalEdgeBound`, `WeightedGraph.degNormWeight`, `WeightedGraph.isCompact_setOf_isIntrinsic`, `WeightedGraph.isIntrinsicMetric_pathPseudoMetric_degNormWeight`).

**Main declarations**

- **Graph pseudometrics and metrics**: `WeightedGraph.IsGraphPseudoMetric`, `WeightedGraph.pseudoMetricSpaceOfIsGraphPseudoMetric`, `WeightedGraph.IsGraphMetric`, `WeightedGraph.metricSpaceOfIsGraphMetric`, `WeightedGraph.distOfFun`, `WeightedGraph.isGraphPseudoMetric_distOfFun`, `WeightedGraph.isGraphMetric_distOfFun_iff`.
- **Measure-normalized gradients and intrinsic pseudometrics**: `WeightedGraph.intrinsicGradSq`, `WeightedGraph.intrinsicGradNorm`, `WeightedGraph.HasIntrinsicGradLe`, `WeightedGraph.IsLocallyFiniteWeight.locallyFiniteSupportGraph`, `WeightedGraph.isLocallyFiniteWeight_iff_supportGraph_locallyFinite`, `WeightedGraph.intrinsicGradNorm_add_le`, `WeightedGraph.hasIntrinsicGradLe_comp_one_lipschitz`, `WeightedGraph.IsIntrinsic`, `WeightedGraph.IsIntrinsicMetric`, `WeightedGraph.isIntrinsic_iff_finset_sum_le`, `WeightedGraph.convex_setOf_isIntrinsic`, `WeightedGraph.isIntrinsic_of_tendsto`, `WeightedGraph.hasIntrinsicGradLe_of_lipschitz`, `WeightedGraph.hasIntrinsicGradLe_slice`, `WeightedGraph.isIntrinsic_distOfFun_iff`.
- **Path pseudometrics, universal bound, compactness, and degree-normalized metric**: `WeightedGraph.pathPseudoMetric`, `WeightedGraph.isGraphPseudoMetric_pathPseudoMetric`, `WeightedGraph.le_pathPseudoMetric_of_adj_le`, `WeightedGraph.isGraphMetric_pathPseudoMetric`, `WeightedGraph.discreteTopology_metricSpace_pathPseudoMetric`, `WeightedGraph.isIntrinsic_pathPseudoMetric`, `WeightedGraph.universalEdgeBound`, `WeightedGraph.le_universalEdgeBound_of_isIntrinsic`, `WeightedGraph.le_pathPseudoMetric_universalEdgeBound`, `WeightedGraph.isClosed_setOf_isIntrinsic`, `WeightedGraph.isCompact_setOf_isIntrinsic`, `WeightedGraph.isCompact_setOf_isIntrinsic_uncurried`, `WeightedGraph.degNormWeight`, `WeightedGraph.isIntrinsic_pathPseudoMetric_degNormWeight`, `WeightedGraph.isIntrinsicMetric_pathPseudoMetric_degNormWeight`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Münch & Wojciechowski 2019](https://doi.org/10.1016/j.aim.2019.106759), *Ollivier Ricci curvature for general graph Laplacians: Heat equation, Laplacian comparison, non-explosion and diameter bounds*


### Intrinsic Pseudometrics, Normalized Operators, and Lipschitz Cutoffs on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.IntrinsicMetricExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/IntrinsicMetricExt.lean) · 111 public theorems · 15 definitions · 996 lines

Flags: 5 formalization caveats

This module develops the intrinsic metric and normalized operator framework on locally summable weighted graphs $(X, b, m)$ equipped with a positive vertex measure $m : X \to (0, \infty)$, under standard Lean axioms. Following the discrete Dirichlet-space theory of Keller, Lenz, and Wojciechowski, we formalize subset vertex measures, normalized weighted vertex degrees, the measure-normalized formal Laplacian and pointwise squared gradient, weighted Green's formulas, single-vertex indicator Rayleigh identities, intrinsic pseudometrics, jump sizes, intrinsic balls and set-distance neighborhoods, canonical walk-metric constructions (including the normalizing combinatorial metric and the degree-weighted path metric), and the Lipschitz distance-cutoff energy estimate together with sharp half-line benchmarks.

**Main declarations**

- **Vertex measures and normalized operators**: `WeightedGraph.IsVertexMeasure`, `WeightedGraph.subsetMeasure`, `WeightedGraph.normWeightedDegree`, `WeightedGraph.weightedFormalLaplacian`, `WeightedGraph.weighted_green_formula`, `WeightedGraph.weighted_green_formula_finsupp`, `WeightedGraph.weighted_green_formula_finset`, `WeightedGraph.weighted_green_formula_finset_sum`, `WeightedGraph.pointwiseGradSq`, `WeightedGraph.pointwiseGradSq_eq_sum_toFinset`, `WeightedGraph.pointwiseGradSq_eq_two_mul_inv_mul_gradNormSq`, `WeightedGraph.tsum_mul_pointwiseGradSq_indicator_singleton`, `WeightedGraph.tsum_mul_pointwiseGradSq_indicator_singleton_div`.
- **Intrinsic pseudometrics, jump size, balls, and diameter**: `WeightedGraph.IsPseudometric`, `WeightedGraph.IsIntrinsicPseudometric`, `WeightedGraph.HasFiniteJumpSize`, `WeightedGraph.jumpSize`, `WeightedGraph.intrinsicBall`, `WeightedGraph.infDistToSet`, `WeightedGraph.abs_infDistToSet_sub_le`, `WeightedGraph.intrinsicNeighborhood`, `WeightedGraph.intrinsicDiam`, `WeightedGraph.exists_gt_of_lt_intrinsicDiam`.
- **Path-metric bridges**: `WeightedGraph.isPseudometric_weightedDist`, `WeightedGraph.isIntrinsicPseudometric_weightedDist`, `WeightedGraph.isIntrinsicPseudometric_weightedDist_of_locallyFinite`, `WeightedGraph.isIntrinsicPseudometric_weightedDist_one`, `WeightedGraph.jumpSize_weightedDist_one_eq_one`, `WeightedGraph.degreePathWeight`, `WeightedGraph.isPosEdgeWeight_degreePathWeight`, `WeightedGraph.isIntrinsicPseudometric_degreePathWeight`.
- **Lipschitz distance-cutoff and benchmarks**: `WeightedGraph.intrinsicCutoff`, `WeightedGraph.intrinsicCutoff_bounds`, `WeightedGraph.intrinsicCutoff_eq_one_of_mem`, `WeightedGraph.indicator_le_intrinsicCutoff`, `WeightedGraph.mem_intrinsicNeighborhood_of_intrinsicCutoff_ne_zero`, `WeightedGraph.intrinsicCutoff_le_indicator_intrinsicNeighborhood`, `WeightedGraph.abs_intrinsicCutoff_sub_le`, `WeightedGraph.pointwiseGradSq_intrinsicCutoff_le`, `WeightedGraph.isIntrinsicPseudometric_natRayGraph_abs`, `WeightedGraph.jumpSize_natRayGraph_abs_eq_one`, `WeightedGraph.not_isIntrinsicPseudometric_natRayGraph_two_mul_abs`, `WeightedGraph.exists_not_hasFiniteJumpSize_nat`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*


### Intrinsic Pseudo-Metrics and Cut-Off Functions on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.IntrinsicMetricExtra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/IntrinsicMetricExtra.lean) · 96 public theorems · 14 definitions · 798 lines

Flags: 6 formalization caveats

This module develops intrinsic pseudo-metrics, jump sizes, distance balls, combinatorial interiors, discrete gradient norms, and Lipschitz cut-off functions on locally finite weighted graphs following Keller–Lenz–Wojciechowski.

**Main declarations**

- `SimpleGraph.IsPseudoMetric`, `SimpleGraph.isPseudoMetric_dist`, `SimpleGraph.isPseudoMetric_weightedDist`, `SimpleGraph.isPseudoMetric_combDist`: real-valued pseudo-metrics and bridges from `PseudoMetricSpace`, weighted walk distances, and combinatorial graph distances.
- `SimpleGraph.IsIntrinsicPseudoMetric`, `SimpleGraph.weightedVertexDeg`, `SimpleGraph.isIntrinsicPseudoMetric_combDist`: intrinsic pseudo-metrics on locally finite weighted graphs `(G, m, b)` and the normalizing-measure combinatorial metric.
- `SimpleGraph.intrinsicEdgeWeight`, `SimpleGraph.intrinsicWalkMetric`, `SimpleGraph.isPosEdgeWeight_intrinsicEdgeWeight`, `SimpleGraph.isIntrinsicPseudoMetric_intrinsicWalkMetric`: canonical intrinsic walk metric with prescribed jump-size cap `S > 0`.
- `SimpleGraph.HasJumpSizeLe`, `SimpleGraph.jumpSize`, `SimpleGraph.intrinsicBall`, `SimpleGraph.pseudoSetDist`, `SimpleGraph.intrinsicBallSet`, `SimpleGraph.combInterior`, `SimpleGraph.intrinsicBall_sub_subset_combInterior`: jump size, closed distance balls around vertices and sets, combinatorial interior, and ball-interior inclusions.
- `SimpleGraph.weightedGradSq`, `SimpleGraph.weightedGradNorm`, `SimpleGraph.weightedGradSq_le_of_lipschitz`, `SimpleGraph.intrinsicCutoff`, `SimpleGraph.weightedGradSq_intrinsicCutoff_le`, `SimpleGraph.support_intrinsicCutoff_ball_subset_combInterior`: discrete gradient norm and intrinsic Lipschitz cut-off functions with support inside the combinatorial interior of balls.
- Concrete positive and negative witnesses on `SimpleGraph.natRayGraph`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Münch & Wojciechowski 2019](https://doi.org/10.1016/j.aim.2019.106759), *Ollivier Ricci curvature for general graph Laplacians: Heat equation, Laplacian comparison, non-explosion and diameter bounds*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*


### Strict Ball Boundary Decomposition and Polynomial Ball Growth under Property $P$

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.BallGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/BallGrowth.lean) · 20 public theorems · 1 definitions · 522 lines

This module establishes the boundary decomposition of strict geodesic balls in terms of inward weights, together with polynomial ball volume growth and surface-to-volume ball isoperimetric inequalities under Chung–Grigor'yan–Yau Property $P(\delta, \iota, R_0)$.

**Main declarations**

- **Finite strict geodesic balls**: `WeightedGraph.isLocallyFiniteWeight_simpleGraphWeight`, `WeightedGraph.finite_strictBall_supportGraph`, `WeightedGraph.strictBallFinset`, `WeightedGraph.mem_strictBallFinset_iff`, `WeightedGraph.strictBallFinset_eq_singleton_of_le_one`.
- **Strict ball boundary decomposition**: `WeightedGraph.sum_strictBall_toFinset_eq_inwardWeight`, `WeightedGraph.edgeBoundaryMeasure_strictBall_of_finite`, `WeightedGraph.edgeBoundaryMeasure_strictBallFinset`.
- **Ball volume growth and ball isoperimetry under Property $P$**: `WeightedGraph.HasPropertyP.nontrivial`, `WeightedGraph.HasPropertyP.weightedDegree_pos`, `WeightedGraph.HasPropertyP.one_le_relIsoDim_succ`, `WeightedGraph.subset_strictBall_edgeBoundaryMeasure_ge`, `WeightedGraph.ball_edgeBoundaryMeasure_ge`, `WeightedGraph.ball_vertexMeasure_add_one_ge`, `WeightedGraph.ball_vertexMeasure_ge_prod`, `WeightedGraph.ball_vertexMeasure_ge_rpow`, `WeightedGraph.ball_isoperimetric_ineq`.

**Sources**: [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Brooks 1981](https://doi.org/10.1007/bf01174771), *A relation between growth and the spectrum of the Laplacian*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*


### Weighted Graph Boundary Measures, Mean Laplacians, and Green's Formulas

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/Basic.lean) · 52 public theorems · 4 definitions · 510 lines

Flags: 1 formalization caveat

This module develops the normalized (mean) discrete calculus, vertex and edge-boundary measures, and divergence and integration-by-parts Green's formulas on locally summable weighted graphs $(X, b)$.

**Main declarations**

- **Difference gradient and mean Laplacian**: `WeightedGraph.IsGraphWeight.smul`, `WeightedGraph.supportGraph_smul_weight`, `WeightedGraph.weightedDegree_smul_weight`, `WeightedGraph.weightedDegree_eq_sum_of_locallyFinite`, `WeightedGraph.weightedDegree_simpleGraphWeight`, `WeightedGraph.edgeGrad`, `WeightedGraph.meanLaplacian`, `WeightedGraph.meanLaplacian_eq_neg_inv_mul_formalLaplacian`, `WeightedGraph.meanLaplacian_mul_weightedDegree`, `WeightedGraph.meanLaplacian_smul_weight`, `WeightedGraph.meanLaplacian_eq_sum_of_locallyFinite`, `WeightedGraph.meanLaplacian_simpleGraphWeight`.
- **Vertex measure $\mu(\Omega)$ and edge boundary measure $\sigma(\partial\Omega)$**: `WeightedGraph.vertexMeasure`, `WeightedGraph.vertexMeasure_pos_of_nonempty`, `WeightedGraph.vertexMeasure_simpleGraphWeight`, `WeightedGraph.vertexMeasure_simpleGraphWeight_of_finite`, `WeightedGraph.edgeBoundaryMeasure`, `WeightedGraph.edgeBoundaryMeasure_singleton`, `WeightedGraph.edgeBoundaryMeasure_compl`, `WeightedGraph.edgeBoundaryMeasure_eq_sum_of_locallyFinite`, `WeightedGraph.edgeBoundaryMeasure_simpleGraphWeight_fintype`, `WeightedGraph.edgeBoundaryMeasure_simpleGraphWeight`.
- **Green's formulas**: `WeightedGraph.sum_meanLaplacian_mul_weightedDegree`, `WeightedGraph.sum_meanLaplacian_mul_weightedDegree_of_locallyFinite`, `WeightedGraph.sum_meanLaplacian_mul_finsupp_eq_neg_half`, `WeightedGraph.sum_meanLaplacian_mul_finsupp_eq_neg_half_of_locallyFinite`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*


### Discrete Coarea Formula and Layer-Cake Inequalities on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.Coarea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/Coarea.lean) · 24 public theorems · 1 definitions · 780 lines

This module establishes summability guards for weighted difference series, the discrete coarea formula relating $\int_0^\infty \sigma(\partial \Omega_t(f))\,dt$ to the weighted $\ell^1$ difference energy, and the layer-cake integral identity and $\ell^s$-norm inequality on locally summable weighted graphs $(X, b)$.

**Main declarations**

- **Superlevel finsets and summability guards**: `WeightedGraph.superlevelFinset`, `WeightedGraph.mem_superlevelFinset_iff_of_pos`, `WeightedGraph.summable_ite_fst_support_mul`, `WeightedGraph.summable_weight_mul_rpow_abs_sub`, `WeightedGraph.summable_weight_mul_abs_sub`, `WeightedGraph.summable_weight_mul_sq_sub`, `WeightedGraph.summable_weight_mul_max_sub_zero`.
- **Discrete coarea formula and layer-cake inequalities**: `WeightedGraph.integrableOn_edgeBoundaryMeasure_superlevelFinset`, `WeightedGraph.integrableOn_vertexMeasure_superlevelFinset`, `WeightedGraph.integrableOn_rpow_mul_vertexMeasure_superlevelFinset`, `WeightedGraph.integrableOn_vertexMeasure_superlevelFinset_rpow`, `WeightedGraph.coarea_edgeBoundaryMeasure_eq_tsum_max_of_nonneg`, `WeightedGraph.tsum_weight_mul_max_sub_zero_eq_half`, `WeightedGraph.coarea_edgeBoundaryMeasure_of_nonneg`, `WeightedGraph.coarea_edgeBoundaryMeasure_eq`, `WeightedGraph.coarea_edgeBoundaryMeasure_le`, `WeightedGraph.layerCake_vertexMeasure_rpow`, `WeightedGraph.layerCake_vertexMeasure`, `WeightedGraph.layerCake_norm_le_integral_vertexMeasure_rpow`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*


### Dyadic Level Decomposition, Truncation Operators, and Telescoping Energy Bounds

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.DyadicTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/DyadicTruncation.lean) · 51 public theorems · 7 definitions · 554 lines

This module develops the Bakry–Coulhon–Ledoux–Saloff-Coste dyadic level sets $U_k(f)$, $V_k(f)$, $W_k(f)$ and dyadic truncation operators $f_k$, proving pointwise telescoping of differences, the quadratic Dirichlet energy inequality $\sum_{k \in \mathbb{Z}} h_{b, 0}(f_k) \le h_{b, 0}(f)$ for `finsuppDirichletEnergy`, and dyadic superlevel bounds for weighted $\ell^p$ norms.

**Main declarations**

- **Dyadic level sets and truncation operators**: `WeightedGraph.dyadicLowerSet`, `WeightedGraph.dyadicShellSet`, `WeightedGraph.dyadicUpperSet`, `WeightedGraph.dyadicShellFinset`, `WeightedGraph.dyadicUpperFinset`, `WeightedGraph.pairwiseDisjoint_dyadicShellFinset`, `WeightedGraph.existsUnique_mem_dyadicShellFinset`, `WeightedGraph.dyadicTrunc`, `WeightedGraph.dyadicTrunc_of_mem_dyadicLowerSet`, `WeightedGraph.dyadicTrunc_of_mem_dyadicShellSet`, `WeightedGraph.dyadicTrunc_of_mem_dyadicUpperSet`, `WeightedGraph.support_dyadicTrunc_subset_dyadicUpperFinset`, `WeightedGraph.support_dyadicTrunc_subset`.
- **Telescoping energy and dyadic norm bounds**: `WeightedGraph.summable_abs_dyadicTrunc_sub`, `WeightedGraph.tsum_abs_dyadicTrunc_sub_eq`, `WeightedGraph.tsum_abs_dyadicTrunc_sub_le`, `WeightedGraph.summable_sq_dyadicTrunc_sub`, `WeightedGraph.tsum_sq_dyadicTrunc_sub_le`, `WeightedGraph.finsuppDirichletEnergy`, `WeightedGraph.finsuppDirichletEnergy_eq_schrodingerForm`, `WeightedGraph.summable_tsum_weight_mul_sq_dyadicTrunc_sub`, `WeightedGraph.tsum_finsuppDirichletEnergy_dyadicTrunc_le`, `WeightedGraph.summable_finsuppDirichletEnergy_dyadicTrunc`, `WeightedGraph.tsum_finsuppDirichletEnergy_comp_dyadicTrunc_le`, `WeightedGraph.summable_dyadic_vertexMeasure`, `WeightedGraph.sum_rpow_weightedDegree_le_dyadic`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*; [Ané & Ledoux 2000](https://doi.org/10.1007/s004400050263), *On logarithmic Sobolev inequalities for continuous time random walks on graphs*


### Quantitative Equivalence of Sobolev and Nash Inequalities and Faber–Krahn Bounds

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.Nash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/Nash.lean) · 12 public theorems · 0 definitions · 565 lines

This module proves the Bakry–Coulhon–Ledoux–Saloff-Coste quantitative equivalence between homogeneous $\ell^2$-Sobolev inequalities and Nash inequalities on arbitrary vertex subsets of locally summable weighted graphs $(X, b)$, derives the resulting $\ell^2$-Dirichlet Poincaré and Faber–Krahn spectral lower bounds, and verifies positive and negative benchmarks on $K_3$.

**Main declarations**

- **Nash–Sobolev equivalence**: `WeightedGraph.nash_of_sobolev_finsupp`, `WeightedGraph.sobolev_of_nash_finsupp`, `WeightedGraph.sobolev_iff_nash_finsupp`, `WeightedGraph.nash_of_isoperimetry`, `WeightedGraph.nash_of_global_isoperimetry`.
- **Dirichlet $\ell^2$-Poincaré and Faber–Krahn bounds**: `WeightedGraph.dirichlet_l2_poincare_of_nash`, `WeightedGraph.faber_krahn_finsuppDirichletEnergy_of_nash`, `WeightedGraph.dirichlet_l2_poincare_of_isoperimetry`, `WeightedGraph.faber_krahn_finsuppDirichletEnergy_of_isoperimetry`.
- **Complete-graph $K_3$ benchmarks**: `WeightedGraph.nash_completeGraph_fin3_pair`, `WeightedGraph.sobolev_completeGraph_fin3_pair`, `WeightedGraph.not_nash_completeGraph_fin3_univ`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Nash 1958](https://doi.org/10.2307/2372841), *Continuity of Solutions of Parabolic and Elliptic Equations*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1007/bf02214660), *Nash inequalities for finite Markov chains*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*


### Strict Geodesic Balls, Relative Isoperimetric Dimension, and Property $P$

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.PropertyP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/PropertyP.lean) · 33 public theorems · 4 definitions · 498 lines

Flags: 1 formalization caveat

This module introduces strict combinatorial geodesic balls $B_r(\xi)$, inward edge weights $\mu^\xi_x$, the relative isoperimetric dimension $\nu_r$, and the Chung–Grigor'yan–Yau curvature-dimension Property $P(\delta, \iota, R_0)$ on locally summable weighted graphs $(X, b)$.

**Main declarations**

- **Strict geodesic balls**: `WeightedGraph.strictBall`, `WeightedGraph.strictBall_eq_singleton_of_le_one`, `WeightedGraph.strictBall_subset_metricBall`, `WeightedGraph.finite_strictBall`, `WeightedGraph.strictBall_natCast_succ`.
- **Inward weight and relative isoperimetric dimension**: `WeightedGraph.inwardWeight`, `WeightedGraph.inwardWeight_pos_of_ne`, `WeightedGraph.inwardWeight_of_dist_eq_one`, `WeightedGraph.relIsoDim`, `WeightedGraph.bddBelow_relIsoDim_set`, `WeightedGraph.one_le_relIsoDim`, `WeightedGraph.inwardWeight_le_weightedDegree_div_relIsoDim`, `WeightedGraph.relIsoDim_anti`, `WeightedGraph.relIsoDim_eq_of_forall_dist_lt`, `WeightedGraph.relIsoDim_two_simpleGraphWeight`.
- **Chung–Grigor'yan–Yau Property $P$**: `WeightedGraph.HasPropertyP`, `WeightedGraph.abs_dist_sub_dist_le_one_of_adj`, `WeightedGraph.HasPropertyP.mk_of_connected`, `WeightedGraph.HasPropertyP.smul_weight`, `WeightedGraph.hasPropertyP_completeGraph_fin3`, `WeightedGraph.not_hasPropertyP_completeGraph_fin3_two`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*; [Münch & Wojciechowski 2019](https://doi.org/10.1016/j.aim.2019.106759), *Ollivier Ricci curvature for general graph Laplacians: Heat equation, Laplacian comparison, non-explosion and diameter bounds*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*


### Discrete $\ell^1$- and $\ell^p$-Sobolev and Dirichlet Poincaré Inequalities

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.Sobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/Sobolev.lean) · 17 public theorems · 1 definitions · 748 lines

Flags: 1 formalization caveat

This module deduces discrete $\ell^1$- and $\ell^p$-Sobolev inequalities (both local with small-volume cutoff $v_0$ and global) from subset isoperimetry via the coarea and layer-cake formulas, derives homogeneous Dirichlet $\ell^2$-Sobolev and Dirichlet $\ell^p$-Poincaré bounds, and verifies concrete benchmarks and sharpness on $K_3$.

**Main declarations**

- **Discrete $\ell^1$- and $\ell^p$-Sobolev inequalities**: `WeightedGraph.sobolevCutoff`, `WeightedGraph.sobolevCutoff_le_inv_mul_rpow`, `WeightedGraph.l1_sobolev_of_isoperimetry`, `WeightedGraph.l1_sobolev_of_global_isoperimetry`, `WeightedGraph.lp_sobolev_of_isoperimetry`, `WeightedGraph.lp_sobolev_of_global_isoperimetry`.
- **Homogeneous Dirichlet $\ell^2$-Sobolev and $\ell^p$-Poincaré inequalities**: `WeightedGraph.dirichlet_l2_sobolev_of_isoperimetry`, `WeightedGraph.dirichlet_l2_sobolev_of_global_isoperimetry`, `WeightedGraph.dirichlet_lp_poincare_of_sobolev`, `WeightedGraph.dirichlet_lp_poincare_of_isoperimetry`, `WeightedGraph.dirichlet_l1_poincare_of_isoperimetry`.
- **Complete-graph $K_3$ benchmarks**: `WeightedGraph.isoperimetry_completeGraph_fin3`, `WeightedGraph.dirichlet_l2_sobolev_completeGraph_fin3`, `WeightedGraph.not_homogeneous_sobolev_completeGraph_fin3`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Chung & Yau 1995](https://doi.org/10.1017/s0963548300001449), *Eigenvalues of Graphs and Sobolev Inequalities*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*; [Diaconis & Saloff-Coste 1996](https://doi.org/10.1007/bf02214660), *Nash inequalities for finite Markov chains*


### Vitali $3r$-Covering and Small-Volume Subset Isoperimetry under Property $P$

`PaperLib.Combinatorics.WeightedGraph.Isoperimetry.SubsetIsoperimetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Isoperimetry/SubsetIsoperimetry.lean) · 12 public theorems · 1 definitions · 998 lines

This module proves the Chung–Grigor'yan–Yau small-volume subset isoperimetric inequality via relative ball volume growth and finite Vitali $3r$-coverings on locally finite weighted graphs $(X, b)$, together with positive and negative sharpness benchmarks on $K_3$.

**Main declarations**

- **Vitali covering and small-volume threshold**: `WeightedGraph.vitali_covering_strictBallFinset`, `WeightedGraph.subsetIsoThreshold`, `WeightedGraph.lt_subsetIsoThreshold_of_pos`.
- **Chung–Grigor'yan–Yau small-volume subset isoperimetry**: `WeightedGraph.subset_isoperimetric_of_hasPropertyP`, `WeightedGraph.subset_isoperimetric_of_hasPropertyP_of_one_lt`, `WeightedGraph.edge_lower_le_weightedDegree`, `WeightedGraph.edge_lower_le_vertex_lower`, `WeightedGraph.subset_isoperimetric_of_hasPropertyP_edge_lower`, `WeightedGraph.subsetIsoThreshold_lt_vertexMeasure_univ`.
- **Complete-graph $K_3$ benchmarks and sharpness witnesses**: `WeightedGraph.subset_isoperimetric_singleton_completeGraph_fin3`, `WeightedGraph.edgeBoundaryMeasure_univ_lt_completeGraph_fin3`, `WeightedGraph.not_edge_lower_le_arbitrary_vertex_lower_completeGraph_fin3`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*


### Weighted Graph Laplacians and Combinatorial Schrödinger Operators

`PaperLib.Combinatorics.WeightedGraph.Laplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Laplacian.lean) · 67 public theorems · 15 definitions · 1,089 lines

Flags: 3 formalization caveats

This module develops the Hilbert-space and formal operator theory of weighted graph Laplacians $\Delta_{\omega, c}$ and combinatorial Schrödinger operators $\Delta_{1, a} + W$ on locally finite simple graphs $G = (V, E)$, parameterized directly by a strictly positive vertex weight $\omega : V \to \mathbb{R}$ and edge conductance $c : V \to V \to \mathbb{R}$ without global typeclass assumptions.

**Main declarations**

- **Vertex-weighted Hilbert space**: `SimpleGraph.WeightedL2`, `SimpleGraph.weightedL2Equiv`, `SimpleGraph.weightedL2_ext`, `SimpleGraph.weightedL2_summable_sq_mul_sq`, `SimpleGraph.weightedL2_inner_eq_tsum`, `SimpleGraph.weightedL2_norm_sq_eq_tsum`, `SimpleGraph.weightedL2OfFun`, `SimpleGraph.finsuppMulWeight`, `SimpleGraph.finsuppToRealL2`, `SimpleGraph.dense_finsuppToRealL2_range`, `SimpleGraph.finsuppToWeightedL2`, `SimpleGraph.dense_finsuppToWeightedL2_range`, `SimpleGraph.weightedL2Equiv_finsuppToWeightedL2`.
- **Formal operators and discrete Green identities**: `SimpleGraph.formalWeightedLaplacian`, `SimpleGraph.formalSchrodinger`, `SimpleGraph.rescaledConductance`, `SimpleGraph.unitaryPotential`, `SimpleGraph.formalWeightedLaplacian_conjugate`, `SimpleGraph.edgeDirichletTerm`, `SimpleGraph.formalWeightedLaplacianFinsupp`, `SimpleGraph.formalSchrodingerFinsupp`, `SimpleGraph.tsum_weighted_mul_formalWeightedLaplacian_eq_symm`, `SimpleGraph.tsum_weighted_mul_formalWeightedLaplacian_eq_half_sum`, `SimpleGraph.tsum_edgeSet_sym2Lift_eq_half_sum`, `SimpleGraph.tsum_edgeSet_edgeDirichletTerm_eq_half_sum`, `SimpleGraph.tsum_weighted_mul_formalWeightedLaplacian_eq_tsum_edgeSet`, `SimpleGraph.tsum_mul_formalSchrodinger_eq_symm`, `SimpleGraph.tsum_mul_formalSchrodinger_eq_half_sum`, `SimpleGraph.tsum_mul_formalSchrodinger_self`.
- **Unbounded `LinearPMap` operators and maximal adjoints**: `SimpleGraph.weightedLaplacianPMap`, `SimpleGraph.schrodingerPMap`, `SimpleGraph.dense_weightedLaplacianPMap_domain`, `SimpleGraph.dense_schrodingerPMap_domain`, `SimpleGraph.isFormalAdjoint_weightedLaplacianPMap`, `SimpleGraph.isFormalAdjoint_schrodingerPMap`, `SimpleGraph.inner_weightedLaplacianPMap_self_nonneg`, `SimpleGraph.inner_schrodingerPMap_self_ge`, `SimpleGraph.mem_adjoint_weightedLaplacianPMap_domain_iff`, `SimpleGraph.adjoint_weightedLaplacianPMap_apply`, `SimpleGraph.mem_adjoint_schrodingerPMap_domain_iff`, `SimpleGraph.adjoint_schrodingerPMap_apply`.
- **Keller–Lenz ray-divergence criterion and $K_2$ witness**: `SimpleGraph.exists_adj_lt_of_formalWeightedLaplacian_lt_zero`, `SimpleGraph.eq_zero_of_formalWeightedLaplacian_add_eq_zero_of_ray`, `SimpleGraph.formalWeightedLaplacian_completeGraph_fin2_alt`, `SimpleGraph.formalWeightedLaplacian_completeGraph_fin2_const`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*


### Measure-Weighted Graph Laplacians, Kernel Invariance, Perturbation Bounds, and Grid Graphs

`PaperLib.Combinatorics.WeightedGraph.MeasureLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/MeasureLaplacian.lean) · 71 public theorems · 9 definitions · 973 lines

Flags: 1 formalization caveat

This module develops measure-weighted graph Laplacians $(L_{w, \mu} x)(p) = \mu(p)^{-1} \sum_q w(p, q)\,(x(p) - x(q))$ built on `WeightedGraph.formalLaplacian` and `WeightedGraph.IsGraphWeight`, together with continuous linear realizations on `EuclideanSpace ℝ P` (`PiLp 2`) and `PiLp 1 (fun _ : P ↦ ℝ)`, distance- and intensity-based graph weights, Dirichlet energy and kernel invariance characterizations, induced $\ell^1$ and operator-norm perturbation bounds, and connectivity, degree, and neighbor-existence results for two-dimensional finite grids `Fin H × Fin W`.

**Main declarations**

- **Measure-weighted graph Laplacian**: `WeightedGraph.measureLaplacian`, `WeightedGraph.measureLaplacian_eq_inv_mul_sum`, `WeightedGraph.measureLaplacian_add`, `WeightedGraph.measureLaplacian_add_of_finite`, `WeightedGraph.measureLaplacianLinearMap`, `WeightedGraph.measureLaplacianCLM`, `WeightedGraph.measureLaplacianToL1`, `WeightedGraph.norm_measureLaplacianToL1_apply`, `WeightedGraph.ker_measureLaplacianToL1_eq_ker_measureLaplacianCLM`.
- **Distance and intensity graph weights**: `WeightedGraph.distanceWeight`, `WeightedGraph.isGraphWeight_distanceWeight`, `WeightedGraph.intensityWeight`, `WeightedGraph.isGraphWeight_intensityWeight`, `WeightedGraph.intensityWeight_pos_iff_of_pos`, `WeightedGraph.supportGraph_intensityWeight_eq_of_pos`.
- **Dirichlet energy and kernel characterization**: `WeightedGraph.sum_mul_measureLaplacian_eq_half_sum_mul`, `WeightedGraph.sum_mul_measureLaplacian_eq_half_sum_sq`, `WeightedGraph.measureLaplacian_eq_zero_iff_eq_of_pos`, `WeightedGraph.measureLaplacian_eq_zero_iff_eq_of_reachable`, `WeightedGraph.ker_measureLaplacianCLM_eq_of_pos_iff`, `WeightedGraph.ker_measureLaplacianToL1_eq_of_pos_iff`, `WeightedGraph.mem_ker_measureLaplacianCLM_iff_const_of_connected`, `WeightedGraph.mem_ker_measureLaplacianToL1_iff_const_of_connected`, `WeightedGraph.ker_measureLaplacianCLM_eq_span_ones_of_connected`, `WeightedGraph.ker_measureLaplacianToL1_eq_span_ones_of_connected`.
- **Perturbation bounds**: `WeightedGraph.norm_measureLaplacianToL1_sub_apply_le`, `WeightedGraph.norm_measureLaplacianToL1_sub_le`.
- **Two-dimensional grid weights, connectivity, and degree bounds**: `WeightedGraph.gridLInfDist`, `WeightedGraph.gridL1Dist`, `WeightedGraph.indicatorIocWeight`, `WeightedGraph.isGraphWeight_indicatorIocWeight`, `WeightedGraph.isGraphWeight_indicatorIocWeight_gridLInf`, `WeightedGraph.isGraphWeight_indicatorIocWeight_gridL1`, `WeightedGraph.connected_supportGraph_gridLInf`, `WeightedGraph.connected_supportGraph_gridL1`, `WeightedGraph.card_support_gridLInf_le`, `WeightedGraph.card_support_gridL1_le`, `WeightedGraph.exists_gridLInf_neighbor`, `WeightedGraph.exists_gridL1_neighbor`.
- **Nontrivial witnesses**: `WeightedGraph.exists_connected_measureLaplacian_kernel_witness_fin2`, `WeightedGraph.exists_disconnected_measureLaplacian_nonconst_ker_fin2`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*; [Dodziuk 1984](https://doi.org/10.1090/s0002-9947-1984-0743744-x), *Difference equations, isoperimetric inequality and transience of certain random walks*; [Takeda 2014](https://doi.org/10.1215/ijm/1427897177), *Criticality and subcriticality of generalized Schrödinger forms*


### Weighted Graph Metrics and the Discrete Hopf–Rinow Theorem

`PaperLib.Combinatorics.WeightedGraph.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/Metric.lean) · 62 public theorems · 10 definitions · 993 lines

Flags: 1 formalization caveat

This module develops intrinsic walk metrics on locally finite connected graphs equipped with positive symmetric edge weights, culminating in the discrete Hopf–Rinow theorem characterizing metric completeness via finiteness of closed balls and divergence of all injective rays.

**Main declarations**

- `SimpleGraph.IsPosEdgeWeight`, `SimpleGraph.IsBoundedDegree`, `SimpleGraph.IsInjectiveRay`: positive symmetric edge weights, uniformly bounded vertex degrees, and injective infinite rays.
- `SimpleGraph.natRayGraph`, `SimpleGraph.unboundedSpineGraph`, `SimpleGraph.unboundedSpineGraph_infinite`: standard locally finite connected infinite graph constructions witnessing bounded and unbounded vertex degree respectively.
- `SimpleGraph.Walk.weight`, `SimpleGraph.weightedDist`, `SimpleGraph.WeightedMetric`, `SimpleGraph.toWeightedMetric`: walk lengths, weighted walk distance, and the induced discrete metric space structure on the vertex type.
- `SimpleGraph.completeSpace_weightedMetric_tfae`, `SimpleGraph.completeSpace_weightedMetric_iff_forall_closedBall_finite`, `SimpleGraph.completeSpace_weightedMetric_iff_forall_ray_not_summable`: discrete Hopf–Rinow equivalences on locally finite connected graphs.
- `SimpleGraph.exists_isPath_weight_eq_weightedDist_of_complete`: attainment of `weightedDist` by a geodesic simple path when the weighted metric space is complete.
- `SimpleGraph.weightedDist_natRayGraph`, `SimpleGraph.completeSpace_weightedMetric_natRayGraph_iff`: exact walk distance and completeness criterion on `SimpleGraph.natRayGraph`, together with concrete positive (constant weight `1`) and negative (geometric weight `(1 / 2) ^ min m n`) witnesses.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*; [Kigami 2012](https://doi.org/10.1090/s0065-9266-2011-00632-5), *Resistance Forms, Quasisymmetric Maps and Heat Kernel Estimates*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*


### Multiscale Covering-Number Chaining and Space-Filling Folding

`PaperLib.Combinatorics.WeightedGraph.MetricChaining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/MetricChaining.lean) · 16 public theorems · 2 definitions · 714 lines

This module establishes dyadic multiscale covering-number integral upper bounds for `Metric.metricMstWeight` and `Metric.metricTspWeight` on finite pseudometric spaces and constructs bijective `1`-Lipschitz space-filling foldings from finite subsets of `[0, metricTspWeight T]` onto finite metric spaces.

**Main declarations**

- `Metric.integrableOn_coveringNumber_Icc_diam`, `Metric.integrableOn_coveringNumber_sub_one_Ioi`, `Metric.integral_coveringNumber_sub_one_Ioi_eq`
- `Metric.metricMstWeight_le_eight_mul_integral_coveringNumber`, `Metric.metricTspWeight_le_sixteen_mul_integral_coveringNumber`, `Metric.metricMstWeight_le_eight_mul_integral_Icc_diam`, `Metric.metricTspWeight_le_sixteen_mul_integral_Icc_diam`
- `Metric.exists_folding`

**Sources**: [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*


### Minimal Dirichlet Heat Kernels, Exhaustion Semigroups, and Pointwise Heat Equations on Graphs

`PaperLib.Combinatorics.WeightedGraph.MinimalHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/MinimalHeatKernel.lean) · 44 public theorems · 2 definitions · 1,098 lines

Flags: 1 formalization caveat

This module constructs the minimal (Dirichlet) heat kernel $p_t(x, y)$ and minimal heat semigroup $P_t$ on universe-polymorphic locally summable weighted graphs $(X, b, m)$ with positive vertex measure $m : X \to (0, \infty)$ via monotone exhaustion over the directed family of finite subsets $U \in \mathcal{P}_{\mathrm{fin}}(X)$, without requiring countability or local finiteness for the kernel construction, sub-Markov bound, Chapman–Kolmogorov semigroup identity, or spectral-bottom $\ell^2(X, m)$ contraction. Under local finiteness of $b$, an elementary uniform second-derivative estimate on finite exhaustions establishes the pointwise heat equation on $[0, \infty)$ and $(0, \infty)$ for both $P_t f$ ($f \in \ell^2(X, m)$) and $p_t(x, y)$, together with closed-form and strict-exhaustion benchmarks on $K_2$.

**Main declarations**

- **Minimal (Dirichlet) heat kernel and exhaustion limit**: `WeightedGraph.minimalHeatKernel`, `WeightedGraph.bddAbove_range_dirichletHeatKernel`, `WeightedGraph.dirichletHeatKernel_le_minimalHeatKernel`, `WeightedGraph.minimalHeatKernel_le_of_forall_finset`, `WeightedGraph.minimalHeatKernel_nonneg`, `WeightedGraph.minimalHeatKernel_le_inv_sqrt`, `WeightedGraph.minimalHeatKernel_diag_le_inv`, `WeightedGraph.minimalHeatKernel_symm`, `WeightedGraph.tendsto_dirichletHeatKernel_atTop`, `WeightedGraph.minimalHeatKernel_zero_self`, `WeightedGraph.minimalHeatKernel_zero_of_ne`, `WeightedGraph.minimalHeatKernel_zero`, `WeightedGraph.minimalHeatKernel_eq_dirichletHeatKernel_univ`.
- **Sub-Markov property and Chapman–Kolmogorov semigroup law**: `WeightedGraph.summable_mul_minimalHeatKernel`, `WeightedGraph.tsum_mul_minimalHeatKernel_le_one`, `WeightedGraph.summable_minimalHeatKernel_mul`, `WeightedGraph.minimalHeatKernel_add`, `WeightedGraph.summable_mul_minimalHeatKernel_sq`, `WeightedGraph.tsum_mul_minimalHeatKernel_sq_eq`, `WeightedGraph.tsum_mul_minimalHeatKernel_sq_le`.
- **Minimal heat semigroup on $\ell^2(X, m)$ and spectral-bottom contraction**: `WeightedGraph.minimalHeatApply`, `WeightedGraph.summable_minimalHeatKernel_mul_abs`, `WeightedGraph.summable_minimalHeatKernel_mul_fun`, `WeightedGraph.abs_minimalHeatApply_le`, `WeightedGraph.minimalHeatApply_zero`, `WeightedGraph.minimalHeatApply_nonneg`, `WeightedGraph.minimalHeatApply_mono`, `WeightedGraph.minimalHeatApply_add`, `WeightedGraph.minimalHeatApply_smul`, `WeightedGraph.minimalHeatApply_neg`, `WeightedGraph.minimalHeatApply_sub`, `WeightedGraph.minimalHeatApply_finsupp_single`, `WeightedGraph.minimalHeatApply_eq_dirichletHeatApply_univ`, `WeightedGraph.tendsto_dirichletHeatApply_atTop`, `WeightedGraph.summable_mul_minimalHeatApply_sq`, `WeightedGraph.tsum_mul_minimalHeatApply_sq_le`.
- **Pointwise heat equation and concrete benchmarks**: `WeightedGraph.hasDerivWithinAt_minimalHeatApply_Ici`, `WeightedGraph.hasDerivAt_minimalHeatApply`, `WeightedGraph.continuousOn_minimalHeatApply`, `WeightedGraph.hasDerivWithinAt_minimalHeatKernel_Ici`, `WeightedGraph.hasDerivAt_minimalHeatKernel`, `WeightedGraph.continuousOn_minimalHeatKernel`, `WeightedGraph.exists_minimalHeatKernel_fin2`, `WeightedGraph.minimalHeatKernel_gt_dirichletHeatKernel_fin2`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*; [Chung & Yau 1998](https://doi.org/10.37236/1444), *Coverings, Heat Kernels and Spanning Trees*


### Normalized Graph Laplacians, Discrete Integration by Parts, and Ground-State Transforms

`PaperLib.Combinatorics.WeightedGraph.NormalizedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/NormalizedLaplacian.lean) · 74 public theorems · 6 definitions · 774 lines

Flags: 1 formalization caveat

This module develops the $\mu$-normalized Laplacian $\Delta$ on locally finite weighted graphs $(V, \omega, \mu)$, the extended nonnegative vertex-set measure $\mu(B) \in [0, \infty]$, discrete integration by parts against finitely supported functions, the strong maximum and positivity principle for $\mu$-superharmonic functions on connected graphs, and Doob's ground-state $H$-transform $(V, \omega^H, \mu_H)$ with its associated $H$-Laplacian $\Delta_H$ and pointwise quotient identity. All results are proved under standard Lean axioms.

**Main declarations**

- **Weighted graph helpers and extended vertex-set measure**: `WeightedGraph.isGraphWeight_of_locallyFinite`, `WeightedGraph.locallyFiniteSupportGraph`, `WeightedGraph.weightedDegree_eq_sum_toFinset`, `WeightedGraph.weightedDegree_eq_sum_neighborFinset`, `WeightedGraph.vertexSetMeasure`, `WeightedGraph.vertexSetMeasure_coe_finset`, `WeightedGraph.vertexSetMeasure_eq_ofReal_sum_of_finite`, `WeightedGraph.vertexSetMeasure_mono`, `WeightedGraph.vertexSetMeasure_union_le`, `WeightedGraph.vertexSetMeasure_biUnion_finset_le`, `WeightedGraph.ofReal_le_vertexSetMeasure_of_mem`, `WeightedGraph.vertexSetMeasure_lt_top_of_finite`.
- **Edge difference operator, $\mu$-normalized Laplacian, integration by parts, and strong positivity principle**: `WeightedGraph.edgeDiff`, `WeightedGraph.muLaplacian`, `WeightedGraph.muLaplacian_eq_neg_formalLaplacian_div`, `WeightedGraph.muLaplacian_eq_sum_of_support_subset`, `WeightedGraph.muLaplacian_eq_sum_toFinset`, `WeightedGraph.muLaplacian_eq_sum_neighborFinset`, `WeightedGraph.finite_support_muLaplacian`, `WeightedGraph.summable_muLaplacian_mul`, `WeightedGraph.summable_mul_muLaplacian`, `WeightedGraph.summable_omega_mul_edgeDiff`, `WeightedGraph.tsum_muLaplacian_mul_eq_neg_half_tsum_edgeDiff`, `WeightedGraph.neg_half_tsum_edgeDiff_eq_tsum_mul_muLaplacian`, `WeightedGraph.tsum_muLaplacian_mul_eq_tsum_mul_muLaplacian`, `WeightedGraph.eq_zero_or_forall_pos_of_muLaplacian_nonpos`.
- **Ground-state transformed vertex measure and $H$-Laplacian**: `WeightedGraph.gstMeasure`, `WeightedGraph.isLocallyFiniteWeight_gstWeight`, `WeightedGraph.isGraphWeight_gstWeight_of_locallyFinite`, `WeightedGraph.muHLaplacian`, `WeightedGraph.finite_support_muHLaplacian`, `WeightedGraph.supportGraph_gstWeight_of_locallyFinite`, `WeightedGraph.connected_supportGraph_gstWeight`, `WeightedGraph.eq_zero_or_forall_pos_of_muHLaplacian_nonpos`, `WeightedGraph.muHLaplacian_div`.
- **Concrete half-line benchmarks**: `WeightedGraph.muLaplacian_natRayGraph_zero`, `WeightedGraph.muLaplacian_natRayGraph_succ`.

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Chung & Oden 2000](https://doi.org/10.2140/pjm.2000.192.257), *Weighted graph Laplacians and isoperimetric inequalities*; [Brooks 1981](https://doi.org/10.1007/bf01174771), *A relation between growth and the spectrum of the Laplacian*; [Takeda 2014](https://doi.org/10.1215/ijm/1427897177), *Criticality and subcriticality of generalized Schrödinger forms*


### Coarse Quasi-Isometries of Unweighted and Edge-Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.QuasiIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/QuasiIsometry.lean) · 78 public theorems · 25 definitions · 1,331 lines

Flags: states conjecture(s)

This module develops coarse `(L, C)`-quasi-isometries between unweighted and edge-weighted simple graphs, simultaneous edge subdivisions and edge-set contractions, the bridge from bounded nonnegative integer edge weights to `(1, C + M)`-quasi-isometries into subdivision-contraction graphs, and canonical open conjectures and unrefereed preprint hypotheses on multiplicative distortion in graph quasi-isometries under standard Lean axioms.

**Main declarations**

- `SimpleGraph.Walk.natWeight`, `SimpleGraph.edistWeight`, `SimpleGraph.vertexSetEdist`, `SimpleGraph.Reachable.exists_isPath_natWeight_eq_edistWeight`, `SimpleGraph.edistWeight_eq_iInf_isPath`, `SimpleGraph.vertexSetEdist_le_iff_exists`.
- `SimpleGraph.IsNatGraphQuasiIsometry`, `SimpleGraph.IsWeightedGraphQuasiIsometry`, `SimpleGraph.Walk.realWeight`, `SimpleGraph.realPathEdist`, `SimpleGraph.IsGraphQuasiIsometry`, `SimpleGraph.IsRealWeightedGraphQuasiIsometry`, `SimpleGraph.isNatGraphQuasiIsometry_iff_isGraphQuasiIsometry`, `SimpleGraph.IsNatGraphQuasiIsometry.connected_iff`, `SimpleGraph.IsNatGraphQuasiIsometry.comp`.
- `SimpleGraph.SubdivideVert`, `SimpleGraph.multiSubdivideEdges`, `SimpleGraph.multiSubdivideEdgesZeroIso`, `SimpleGraph.Adj.subdivideEdgeIsoMultiSubdivideEdges`, `SimpleGraph.multiSubdivideEdges_edist_inl`, `SimpleGraph.multiSubdivideEdges_connected_iff`, `SimpleGraph.edgeSubgraphSetoid`, `SimpleGraph.isConnectedSetoid_edgeSubgraphSetoid`, `SimpleGraph.contractEdgeSet`, `SimpleGraph.contractEdgeSetEmptyIso`, `SimpleGraph.Adj.contractEdgeIsoContractEdgeSet`, `SimpleGraph.IsSubdivisionContraction`, `SimpleGraph.exists_isSubdivisionContraction_quasiIsometry_of_weighted`.
- `SimpleGraph.SubdivisionContractionQuasiIsometryConjecture`, `SimpleGraph.TreewidthTwoQuasiIsometryConjecture`, `SimpleGraph.DaviesHatzelHickingbothamHypothesis`, `SimpleGraph.isNatGraphQuasiIsometry_id`, `SimpleGraph.isNatGraphQuasiIsometry_subdivideAll_once`, `SimpleGraph.not_isNatGraphQuasiIsometry_subdivideAll_once_zero`.

**Literature-linked results**

- *conjecture, exact match* — Open coarse-geometry conjecture asking whether every hereditary graph class closed under isomorphism, edge subdivision, and edge contraction admits a uniform linear bound for multiplicative distortion reduction via quasi-isometry. (1 declaration; Eskin, Fisher & Whyte 2012; Robertson & Seymour 1986; Eppstein 2000)
- *conjecture, exact match* — Open conjecture asking whether every graph quasi-isometric to a treewidth-two graph admits a coarse quasi-isometry with multiplicative factor one into a graph of bounded treewidth. (1 declaration; Robertson & Seymour 1986; Bodlaender 1998; Eppstein 2000)
- *conjecture, exact match* — Named Prop hypothesis asserting that multiplicative distortion above one cannot in general be eliminated by moving from unweighted graphs to real edge-weighted quasi-isometries. (1 declaration; Eskin, Fisher & Whyte 2012; Newman & Rabinovich 2002; Robertson & Seymour 1984)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Eskin, Fisher & Whyte 2012](https://doi.org/10.4007/annals.2012.176.1.3), *Coarse differentiation of quasi-isometries I: Spaces not quasi-isometric to Cayley graphs*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Eppstein 2000](https://doi.org/10.1007/s004530010020), *Diameter and Treewidth in Minor-Closed Graph Families*; [Bodlaender 1998](https://doi.org/10.1016/s0304-3975(97)00228-4), *A partial k-arboretum of graphs with bounded treewidth*; [Newman & Rabinovich 2002](https://doi.org/10.1007/s00454-002-2813-5), *A Lower Bound on the Distortion of Embedding Planar Metrics into Euclidean Space*; [Robertson & Seymour 1984](https://doi.org/10.1016/0095-8956(84)90013-3), *Graph minors. III. Planar tree-width*


### Resolvent, Weak Omori–Yau, and Degree Criteria for Stochastic Completeness

`PaperLib.Combinatorics.WeightedGraph.StochasticCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/StochasticCompleteness.lean) · 20 public theorems · 8 definitions · 1,088 lines

This module establishes the resolvent, eigenfunction, and weak Omori–Yau maximum principle characterizations of stochastic completeness on general locally finite weighted graphs $(X, b, m)$ without countability assumptions on $X$, derives sufficient criteria via bounded normalized vertex degree and superharmonic Liouville properties, and proves stochastic completeness for the canonical half-line `WeightedGraph.pathWeight` alongside finite-time explosion for an explosive half-line weight on $\mathbb{N}$.

**Main declarations**

- **Weak Omori–Yau maximum principle**: `WeightedGraph.HasWeakOmoriYau`, `WeightedGraph.not_hasWeakOmoriYau_iff`, `WeightedGraph.hasWeakOmoriYau_iff_sSup`.
- **Resolvent and weak Omori–Yau characterizations**: `WeightedGraph.isStochasticallyComplete_iff_forall_subsolution_eq_zero`, `WeightedGraph.isStochasticallyComplete_iff_exists_eigenfunction_eq_zero`, `WeightedGraph.isStochasticallyComplete_iff_forall_eigenfunction_eq_zero`, `WeightedGraph.isStochasticallyComplete_iff_hasWeakOmoriYau`, `WeightedGraph.isStochasticallyComplete_tfae`.
- **Sufficient criteria**: `WeightedGraph.isStochasticallyComplete_of_bdd_normWeightedDegree`, `WeightedGraph.isStochasticallyComplete_of_forall_superharmonic_const`.
- **Half-line benchmarks on $\mathbb{N}$**: `WeightedGraph.isLocallyFiniteWeight_pathWeight`, `WeightedGraph.connected_supportGraph_pathWeight`, `WeightedGraph.isStochasticallyComplete_pathWeight`, `WeightedGraph.natExplosiveWeight`, `WeightedGraph.isGraphWeight_natExplosiveWeight`, `WeightedGraph.isLocallyFiniteWeight_natExplosiveWeight`, `WeightedGraph.connected_supportGraph_natExplosiveWeight`, `WeightedGraph.not_isStochasticallyComplete_natExplosiveWeight`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Folz 2013](https://doi.org/10.1090/s0002-9947-2013-05930-2), *Volume growth and stochastic completeness of graphs*; [Sturm 1994](https://doi.org/10.1515/crll.1994.456.173), *Analysis on local Dirichlet spaces. I. Recurrence, conservativeness and Lp-Liouville properties*; [Woess 1994](https://doi.org/10.1112/blms/26.1.1), *Random Walks on Infinite Graphs and Groups — A Survey on Selected Topics*


### Minimum Spanning Trees and Traveling Salesman Tours

`PaperLib.Combinatorics.WeightedGraph.TravelingSalesman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/TravelingSalesman.lean) · 54 public theorems · 9 definitions · 1,060 lines

Flags: 3 formalization caveats

This module develops minimum spanning trees (MST), traveling salesman tours (TSP), the tree double-traversal identity, the two-sided MST–TSP `2`-approximation on finite connected weighted graphs, metric MST and TSP invariants on finite pseudometric spaces, and the exact equivalence between spanning-walk TSP weight and cyclic permutation tour length.

**Main declarations**

- `SimpleGraph.SpanningTree.weight`, `SimpleGraph.connectedMstWeight`, `SimpleGraph.exists_spanningTree_weight_eq_connectedMstWeight`
- `SimpleGraph.Walk.IsSpanningTour`, `SimpleGraph.tspWeight`, `SimpleGraph.exists_isSpanningTour_length_le`, `SimpleGraph.exists_isSpanningTour_weight_eq_tspWeight`
- `SimpleGraph.IsTree.exists_isSpanningTour_weight_eq_two_mul`, `SimpleGraph.IsTree.tspWeight_eq_two_mul_connectedMstWeight`, `SimpleGraph.connectedMstWeight_le_tspWeight`, `SimpleGraph.tspWeight_le_two_mul_connectedMstWeight`, `SimpleGraph.connectedMstWeight_le_tspWeight_and_le_two_mul`
- `SimpleGraph.connectedMstWeight_top_fin_three_one`, `SimpleGraph.tspWeight_top_fin_three_one`, `SimpleGraph.tspWeight_pathGraph_three_one`
- `Metric.metricMstWeight`, `Metric.metricTspWeight`, `Metric.metricMstWeight_eq_of_isometryEquiv`, `Metric.metricTspWeight_eq_of_isometryEquiv`, `Metric.metricTspWeight_eq_euclideanTourLength`

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Kruskal 1956](https://doi.org/10.1090/s0002-9939-1956-0078686-7), *On the shortest spanning subtree of a graph and the traveling salesman problem*; [Held & Karp 1971](https://doi.org/10.1007/bf01584070), *The traveling-salesman problem and minimum spanning trees: Part II*; [Cornuéjols & Nemhauser 1978](https://doi.org/10.1007/bf01588956), *Tight bounds for Christofides' traveling salesman heuristic*


### Exponentially Twisted Friedrichs Heat Semigroups on Weighted Graphs

`PaperLib.Combinatorics.WeightedGraph.TwistedHeatSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/TwistedHeatSemigroup.lean) · 28 public theorems · 4 definitions · 480 lines

This module develops bounded pointwise multiplication operators, exponential weight operators $e^w$, and exponentially twisted Friedrichs heat semigroups $P_t^w = e^w P_t e^{-w}$ on locally finite weighted graphs $(G, \omega, c)$ over `WeightedL2 ω hω`. It establishes the semigroup law, adjoint duality $(P_t^w)^* = P_t^{-w}$, operator-norm symmetry $\|P_t^{-w}\| = \|P_t^w\|$, positivity preservation, the twisted heat kernel sum representation, strong and pointwise continuity, the pointwise twisted heat equation, and the twisted Chapman–Kolmogorov factorization underlying Davies' perturbation method.

**Main declarations**

- **Bounded and exponential multiplication operators**: `SimpleGraph.abs_bdd_neg`, `SimpleGraph.abs_bdd_exp`, `SimpleGraph.mulBoundedWeightedL2`, `SimpleGraph.mulBoundedWeightedL2_apply`, `SimpleGraph.mulBoundedWeightedL2_symm`, `SimpleGraph.norm_mulBoundedWeightedL2_le`, `SimpleGraph.expMulWeightedL2`, `SimpleGraph.expMulWeightedL2_def`, `SimpleGraph.expMulWeightedL2_apply`, `SimpleGraph.expMulWeightedL2_symm`, `SimpleGraph.expMulWeightedL2_comp_neg`, `SimpleGraph.expMulWeightedL2_neg_comp`, `SimpleGraph.expMulWeightedL2_diracWeightedL2`, `SimpleGraph.expMulWeightedL2_nonneg`.
- **Twisted heat semigroup**: `SimpleGraph.twistedHeatSemigroup`, `SimpleGraph.twistedHeatSemigroup_def`, `SimpleGraph.twistedHeatSemigroup_apply`, `SimpleGraph.twistedHeatSemigroup_zero`, `SimpleGraph.twistedHeatSemigroup_add`, `SimpleGraph.twistedHeatSemigroup_symm`, `SimpleGraph.adjoint_twistedHeatSemigroup`, `SimpleGraph.norm_twistedHeatSemigroup_neg`, `SimpleGraph.twistedHeatSemigroup_nonneg`, `SimpleGraph.twistedHeatSemigroup_apply_eq_tsum`, `SimpleGraph.continuousOn_twistedHeatSemigroup_apply`, `SimpleGraph.continuousOn_twistedHeatSemigroup_apply_vertex`, `SimpleGraph.hasDerivAt_twistedHeatSemigroup_apply`, `SimpleGraph.continuousOn_deriv_twistedHeatSemigroup_apply`, `SimpleGraph.twistedHeatSemigroup_pos_eval_eq_heatKernel`, `SimpleGraph.friedrichsHeatKernel_eq_exp_mul_inner_twisted`, `SimpleGraph.friedrichsHeatKernel_add_eq_exp_mul_inner_twisted`.

**Sources**: [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Davies 1993](https://doi.org/10.1112/jlms/s2-47.1.65), *Large Deviations for Heat Kernels on Graphs*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*; [Takeda 2014](https://doi.org/10.1215/ijm/1427897177), *Criticality and subcriticality of generalized Schrödinger forms*


### Vertex-Weighted $\ell^p(X, \mu)$ Spaces and Bounded Formal Schrödinger Operators

`PaperLib.Combinatorics.WeightedGraph.WeightedLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WeightedGraph/WeightedLp.lean) · 131 public theorems · 18 definitions · 1,474 lines

Flags: 2 formalization caveats

This module develops the real vertex-weighted Banach spaces $\ell^p(X, \mu)$ (`WeightedLp μ hμ p`) for any vertex type $X$, strictly positive vertex measure $\mu : X \to (0, \infty)$, and exponent $p \in [0, \infty]$, together with finitely supported approximations, closed convex sign cones, lattice truncations, continuous embeddings under positive measure lower bounds, the measure-normalized formal Laplacian and Schrödinger operators, and the sharp Haeseler–Keller–Lenz–Wojciechowski boundedness characterization on $\ell^1(X, \mu)$.

**Main declarations**

- **Membership predicate and Banach space $\ell^p(X, \mu)$**: `WeightedGraph.MemWeightedLp`, `WeightedGraph.memWeightedLp_gen_iff`, `WeightedGraph.memWeightedLp_one_iff`, `WeightedGraph.memWeightedLp_top_iff`, `WeightedGraph.WeightedLp`, `WeightedGraph.WeightedLp.toLpLinearIsometryEquiv`, `WeightedGraph.WeightedLp.evalCLM`, `WeightedGraph.WeightedLp.coe_memWeightedLp`, `WeightedGraph.WeightedLp.ofMem`.
- **Explicit norms, pointwise bounds, and $\ell^2(X, \mu)$ inner product**: `WeightedGraph.WeightedLp.summable_abs_rpow_mul`, `WeightedGraph.WeightedLp.hasSum_abs_rpow_mul`, `WeightedGraph.WeightedLp.norm_eq_tsum_rpow`, `WeightedGraph.WeightedLp.abs_apply_le_norm_div`, `WeightedGraph.WeightedLp.summable_abs_mul`, `WeightedGraph.WeightedLp.summable_mul`, `WeightedGraph.WeightedLp.norm_one_eq_tsum`, `WeightedGraph.WeightedLp.abs_apply_mul_le_norm`, `WeightedGraph.WeightedLp.abs_apply_le_norm_top`, `WeightedGraph.WeightedLp.norm_top_le_iff`, `WeightedGraph.WeightedLp.norm_top_eq_ciSup`, `WeightedGraph.WeightedLp.summable_mul_mul_two`, `WeightedGraph.WeightedLp.inner_two_eq_tsum`, `WeightedGraph.WeightedLp.norm_two_sq_eq_tsum`.
- **Finitely supported functions, cones, lattice truncations, and embeddings**: `WeightedGraph.WeightedLp.ofFinsupp`, `WeightedGraph.WeightedLp.single`, `WeightedGraph.WeightedLp.hasSum_single`, `WeightedGraph.WeightedLp.denseRange_ofFinsupp`, `WeightedGraph.WeightedLp.nonnegCone`, `WeightedGraph.WeightedLp.nonposCone`, `WeightedGraph.WeightedLp.convex_nonnegCone`, `WeightedGraph.WeightedLp.convex_nonposCone`, `WeightedGraph.WeightedLp.isClosed_nonnegCone`, `WeightedGraph.WeightedLp.isClosed_nonposCone`, `WeightedGraph.WeightedLp.closure_image_nonneg_ofFinsupp`, `WeightedGraph.WeightedLp.posPart`, `WeightedGraph.WeightedLp.negPart`, `WeightedGraph.WeightedLp.abs`, `WeightedGraph.WeightedLp.ofOneOfLowerBoundCLM`, `WeightedGraph.WeightedLp.toTopOfLowerBound`.
- **Measure-normalized formal Schrödinger operator and $\ell^1(X, \mu)$ boundedness**: `WeightedGraph.weightedLaplacian`, `WeightedGraph.weightedSchrodinger`, `WeightedGraph.green_formula_weighted`, `WeightedGraph.green_formula_weighted_finsupp`, `WeightedGraph.inFormalDomain_of_memWeightedLp_one`, `WeightedGraph.memWeightedLp_one_weightedSchrodinger`, `WeightedGraph.boundedSchrodingerCLM`, `WeightedGraph.weightedDegree_add_div_le_of_finsupp_bound`, `WeightedGraph.bddAbove_weightedDegree_add_div_iff_exists_bound`, `WeightedGraph.bddAbove_weightedDegree_add_div_iff_exists_clm`.
- **Nontrivial positive and negative witnesses on $\mathbb{N}$**: `WeightedGraph.exists_memWeightedLp_one_not_top_nat`, `WeightedGraph.exists_memWeightedLp_top_not_one_nat`, `WeightedGraph.exists_bddAbove_weightedDegree_div_nat`, `WeightedGraph.exists_not_bddAbove_weightedDegree_div_nat`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Ané & Ledoux 2000](https://doi.org/10.1007/s004400050263), *On logarithmic Sobolev inequalities for continuous time random walks on graphs*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*; [Huang, Keller, Masamune & Wojciechowski 2013](https://doi.org/10.1016/j.jfa.2013.06.004), *A note on self-adjoint extensions of the Laplacian on weighted graphs*


