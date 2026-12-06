# Variational Analysis — GraphicalDerivative – ParametricValue

Area `PaperLib.Optimization.VariationalAnalysis` of DeepMind's PaperLib: 265 modules, 8,716 public theorems, 884 definitions. This file is part 3 of 5 (69 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GraphicalDerivative` | 51 | Graphical Derivatives, Protodifferentiability, Composition Calculus, and MFCQ |
| `HadamardDerivative` | 41 | Lower Hadamard Conditional and Directional Derivatives |
| `HighOrderMoreau` | 79 | High-Order Moreau Envelope, High-Order Proximal Operator, and Reference Points |
| `HilbertClarke` | 88 | Hilbert-Space Clarke Generalized Gradients, Normal Cones, and Conic Distance |
| `HilbertMordukhovich` | 73 | Hilbert-Space Mordukhovich Subdifferentials and Norm-Weak Graph Closedness |
| `HorizonClarke` | 69 | Horizon Subdifferentials, Smooth Lower Support, and Extended-Real Clarke Subdifferentials |
| `HorizonSmoothPerturbation` | 8 | Horizon Subdifferential Perturbation Invariance and Regular Smooth Sums |
| `HorizonSumRule` | 2 | Horizon-Qualified Binary Extended-Real Limiting Sum Rule |
| `HuberCalculus` | 35 | Huber Loss Differential Calculus, Bregman Bounds, and Semialgebraic KL Regularity |
| `HyperboloidMultiplier` | 4 | Hyperboloid-Smoothing Multiplier Bound under Metric Subregularity |
| `HypertangentCone` | 50 | Hypertangent Cones, Constrained Clarke Directional Derivatives, and Exterior Cone Properties |
| `ImplicitConservativeJacobian` | 26 | Partial Conservative Jacobians and Implicit Fixed-Point Sensitivity |
| `InfimalConvolution` | 70 | Characteristic Indicators, Support Functions, and Infimal Convolution |
| `InfinityCalculus` | 27 | Normal Cones, Limiting Subdifferentials, and Lipschitz Continuity at Infinity |
| `InfinityConstraint` | 2 | Directional Normal Cone Calculus for Constraint Systems at Infinity |
| `InfinityExtremalCalculus` | 9 | Extremal Subdifferential Rules and Necessary Optimality at Infinity |
| `InfinityLipschitz` | 7 | Directional Lipschitzness and Distance Subdifferentials at Infinity |
| `InfinitySubdiff` | 28 | Directional Subdifferentials at Infinity |
| `InfinitySubdiffCalculus` | 12 | Subdifferential Calculus at Infinity: Lipschitz and Sum Rules |
| `InnerTangentCone` | 41 | Inner Tangent Cones and Inner Second-Order Tangent Sets |
| `InteriorDisplacementCone` | 32 | Interior Displacement Cones, Interior Graphical Derivatives, and Infimum-EDist Limits |
| `IntersectionRule` | 38 | Normal Cone Polarity, Intersection Rules, and Affine Fibers |
| `LegendreCoercivity` | 56 | Coercivity, Supercoercivity, and Legendre Functions |
| `LegendreRegularizer` | 29 | Difference-of-Convex Half-Quadratic Legendre–Fenchel Regularizers |
| `LimitingCalculus` | 7 | Finite-Dimensional Limiting Maximum Rule and Calculus Witnesses |
| `LimitingCoincidence` | 15 | Finite-Dimensional Limiting Coincidence, Scaling, Norm, and Convex Calculus |
| `LimitingSubdiff` | 38 | Limiting Subdifferentials and the Subdifferential Kurdyka–Łojasiewicz Property |
| `LimitingSumRule` | 7 | Finite-Dimensional Limiting Sum Rules and Constrained Fermat Optimality |
| `LocalKLConvergence` | 1 | Local Kurdyka–Łojasiewicz Convergence Along a Convergent Subsequence |
| `LocalKLDescent` | 2 | Local Kurdyka–Łojasiewicz Convergence Near Isolated Minima |
| `LocalOpenness` | 49 | Pointwise Local Openness, Reparametrization Transfer, and Multilinear Open Mapping |
| `LojasiewiczExponent` | 22 | Convex Limiting Subdifferentials, Projection Calculus, and the Łojasiewicz Exponent |
| `LorentzSubdiff` | 45 | Fréchet Derivatives and Bouligand/Clarke Generalized Jacobians of the Lorentz Cone Projection |
| `LyapunovIteration` | 33 | Lyapunov Functions and Global Convergence of Union USC Fixed-Point Iterations |
| `ManifoldIdentification` | 53 | Subdifferential Continuity, Partial Smoothness, and Active Manifold Identification |
| `MarginalCalculus` | 13 | Marginal Function Calculus, Fréchet Error Bounds, and Smooth Chain Rules |
| `MetricSlope` | 39 | Metric Slopes, Variational Principles, and Graphical Density |
| `MetricSubregularityCalmness` | 31 | Metric Subregularity, Set-Valued Calmness, and Global Exact Penalization |
| `MetricSubregularityGrowth` | 15 | Metric Subregularity, Artacho–Geoffroy Quadratic Growth, and FBE KL Transfer |
| `MinConvexProx` | 32 | Pointwise-Min Moreau Decompositions, Active-Piece Calculus, and Squared-Distance Envelopes |
| `MinimalTime` | 78 | Convex Minimal Time Functions, Minkowski Gauge Calculus, and Subdifferential Decomposition |
| `MordukhovichCalculus` | 21 | Mordukhovich Subdifferential Calculus on Finite-Dimensional Hilbert Spaces |
| `MordukhovichCriterion` | 17 | Mordukhovich Coderivative Criterion for the Aubin Property |
| `MordukhovichSubdiff` | 81 | Weak-* Mordukhovich Subdifferentials, Singular Subdifferentials, and SNC/SNEC Properties |
| `MoreauInverse` | 20 | Strong Convexity and Inverse Moreau–Yosida Regularization |
| `MoreauKL` | 15 | Kurdyka–Łojasiewicz Exponent Transfer for High-Order Moreau Envelopes |
| `MoreauParameter` | 25 | Parameter Regularity and Differential Calculus of the Moreau–Yosida Envelope |
| `MoreauParameterCalculus` | 29 | Moreau Envelope Parameter Calculus, Nested Envelopes, and Tikhonov Regularization |
| `MoreauRockafellar` | 33 | Extended-Real Moreau–Rockafellar Subdifferential Calculus and Hyperplane Separation |
| `MoreauSmoothing` | 23 | Moreau Smoothing of Convex Lipschitz Potentials |
| `MovingDistanceCalculus` | 17 | Moving-Set Distance Calculus, Subdifferential Regularity, and Effros Measurability |
| `MovingSetQVI` | 49 | Nesterov–Scrimali Moving-Set Quasi-Variational Inequalities |
| `NearestPoint` | 45 | Metric Nearest-Point Projections and Zamfirescu's Almost-Everywhere Single-Valuedness |
| `NonconvexMoreau` | 14 | Regular Subdifferentials and Time Regularity of Nonconvex Moreau Envelopes |
| `NormDistanceSubdiff` | 42 | Arbitrary-Norm Distance Subdifferentials and Convex-Composite Chain Rules |
| `NormalCone` | 53 | Regular and Limiting Normal Cones, Regular Subdifferentials, and Variational Regularity |
| `NormalConeCalculus` | 56 | Normal Cone Calculus, Riesz Identification, and Proximal Normals |
| `NormalIntersection` | 17 | Extended-Real Ekeland Principle, Normal Cone Intersection, and L.S.C. Sum Rules |
| `OMinimalKL` | 22 | Nonsmooth O-Minimal Kurdyka–Łojasiewicz Theorem |
| `OneDimSubdifferential` | 30 | One-Dimensional Convex Subdifferentials, Directional Derivatives, and Domain Regularity |
| `OrderStatisticSubdiff` | 34 | Majorization Orbits and Subdifferentials of Order-Statistic Functions |
| `OriginConjugate` | 9 | Origin-Minimized Fenchel Conjugates, Radial Monotonicity, and Coercive Attainment |
| `ParabolicSubderivative` | 46 | Parabolic Subderivatives, Parabolic Derivability, and Parabolic Regularity |
| `ParametricMinimization` | 42 | Parametric Minimization, Subdifferentiation of Value Functions, and Proximal Convergence |
| `ParametricValue/Berge` | 39 | Pointwise Berge Semicontinuity and Monotone Kuratowski Limits |
| `ParametricValue/Comparison` | 47 | Parametric Value Functions and Positive Definiteness |
| `ParametricValue/Continuity` | 16 | Continuity and Asymptotic Divergence of Parametric Value Functions |
| `ParametricValue/LevelBounded` | 23 | Level-Bounded Real Functions and Coercive Optimization |
| `ParametricValue/Radial` | 26 | Hahn–Khalil Radial Comparison Functions |

### Graphical Derivatives, Protodifferentiability, Composition Calculus, and MFCQ

`PaperLib.Optimization.VariationalAnalysis.GraphicalDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/GraphicalDerivative.lean) · 51 public theorems · 12 definitions · 1,115 lines

First-order graphical differentiation of set-valued maps on real normed spaces built on `posTangentConeAt` and `SetValuedMap`: graphical derivatives, derivability and protodifferentiability, the Aubin property and semidifferentiability, directional semi-compactness and Li–Meng–Penot composition calculus, inner calmness and Benko's continuous linear image tangent cone theorem, finite inequality constraints under MFCQ and partial MFCQ, and witnesses on `ℝ`.

**Main declarations**

- `VariationalAnalysis.graphicalDeriv`, `VariationalAnalysis.graph_graphicalDeriv`, `VariationalAnalysis.isClosed_graphicalDeriv`, `VariationalAnalysis.smul_mem_graphicalDeriv`, `VariationalAnalysis.zero_mem_graphicalDeriv_zero_of_mem_graph`, `VariationalAnalysis.IsDerivableAt`, `VariationalAnalysis.IsProtodifferentiableAt`, `VariationalAnalysis.posTangentConeAt_prod_eq_of_isDerivableAt_left`, `VariationalAnalysis.posTangentConeAt_prod_eq_of_isDerivableAt_right`, `VariationalAnalysis.HasAubinPropertyAt`, `VariationalAnalysis.hasAubinPropertyAt_iff_subset_add_closedBall`, `VariationalAnalysis.IsSemidifferentiableAt`, `VariationalAnalysis.IsSemidifferentiableAt.isProtodifferentiableAt`, `VariationalAnalysis.isSemidifferentiableAt_of_isProtodifferentiableAt_hasAubinPropertyAt`.
- `VariationalAnalysis.setValuedComp`, `VariationalAnalysis.convex_graph_setValuedComp`, `VariationalAnalysis.graphicalDeriv_comp_subset_closure_of_convex`, `VariationalAnalysis.IsDirectionallySemiCompactAt`, `VariationalAnalysis.isDirectionallySemiCompactAt_of_subset_isCompact`, `VariationalAnalysis.graphicalDeriv_comp_subset_of_isDirectionallySemiCompactAt`, `VariationalAnalysis.graphicalDeriv_inter_zero_subset`, `VariationalAnalysis.graphicalDeriv_inter_zero_eq_singleton_zero`, `VariationalAnalysis.IsInnerCalmAt`, `VariationalAnalysis.posTangentConeAt_image_linear_eq_of_isInnerCalmAt`.
- `VariationalAnalysis.constraintSet`, `VariationalAnalysis.activeConstraintSet`, `VariationalAnalysis.linearizedConstraintCone`, `VariationalAnalysis.HasInequalityMFCQ`, `VariationalAnalysis.posTangentConeAt_subset_linearizedConstraintCone`, `VariationalAnalysis.posTangentConeAt_eq_linearizedConstraintCone_of_hasInequalityMFCQ`, `VariationalAnalysis.isDerivableAt_of_hasInequalityMFCQ`, `VariationalAnalysis.hasAubinPropertyAt_of_partialMFCQ`, `VariationalAnalysis.isSemidifferentiableAt_of_partialMFCQ`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Rockafellar 1989](https://doi.org/10.1016/s0294-1449(17)30034-3), *Proto-Differentiability of Set-Valued Mappings and its Applications in Optimization*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*


### Lower Hadamard Conditional and Directional Derivatives

`PaperLib.Optimization.VariationalAnalysis.HadamardDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HadamardDerivative.lean) · 41 public theorems · 7 definitions · 787 lines

Flags: 1 formalization caveat

This module develops the calculus of lower Hadamard (contingent) conditional derivatives and Hadamard directional differentiability relative to a constraint set `S ⊆ E` in real seminormed and finite-dimensional normed spaces, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Hadamard within-filter and lower conditional derivative**: `hadamardWithinFilter`, `neBot_hadamardWithinFilter_iff`, `lowerHadamardDeriv`, `lowerHadamardDeriv_eq_top_of_notMem`, `lowerHadamardDeriv_antitone_set`, sequential characterizations (`lowerHadamardDeriv_le_liminf_of_tendsto`, `exists_seq_tendsto_of_lowerHadamardDeriv_lt`), indicator-extension equivalence (`lowerHadamardDeriv_eq_liminf_indicator`), and first-order optimality at a local minimum (`lowerHadamardDeriv_nonneg_of_isLocalMinOn`).
2. **Hadamard directional differentiability**: `HasHadamardDerivWithinAt`, `HadamardDifferentiableWithinAt`, `HadamardDifferentiableOn`, `hadamardDeriv`, coincidence with `lowerHadamardDeriv`, sum/product/square/sum-of-squares and inner-product norm-squared rules, zero-derivative perturbation invariance, and continuity on `S` in finite dimensions.
3. **Concrete witnesses**: evaluation of Hadamard directional derivatives on a closed half-plane in `EuclideanSpace ℝ (Fin 2)` at the origin.

**Main definitions**

- `VariationalAnalysis.hadamardWithinFilter`: the approach filter `(𝓝[>] (0 : ℝ) ×ˢ 𝓝 u) ⊓ 𝓟 {p : ℝ × E | x + p.1 • p.2 ∈ S}`.
- `VariationalAnalysis.hadamardQuotient`: the extended-real difference quotient `(t⁻¹ * (f (x + t • u') - f x) : ℝ) : EReal`.
- `VariationalAnalysis.lowerHadamardDeriv`: the lower Hadamard conditional derivative `liminf (hadamardQuotient f x) (hadamardWithinFilter S x u)`.
- `VariationalAnalysis.HasHadamardDerivWithinAt`, `VariationalAnalysis.HadamardDifferentiableWithinAt`, `VariationalAnalysis.HadamardDifferentiableOn`, `VariationalAnalysis.hadamardDeriv`: Hadamard directional differentiability relative to `S` and its extended-real derivative.

**Main results**

- `VariationalAnalysis.neBot_hadamardWithinFilter_iff`: nontriviality of `hadamardWithinFilter` characterizes membership in `posTangentConeAt S x`.
- `VariationalAnalysis.lowerHadamardDeriv_eq_top_of_notMem`, `VariationalAnalysis.lowerHadamardDeriv_antitone_set`, `VariationalAnalysis.lowerHadamardDeriv_le_liminf_of_tendsto`, `VariationalAnalysis.exists_seq_tendsto_of_lowerHadamardDeriv_lt`, `VariationalAnalysis.lowerHadamardDeriv_eq_liminf_indicator`.
- `VariationalAnalysis.lowerHadamardDeriv_nonneg_of_isLocalMinOn`: first-order necessary optimality at a constrained local minimum.
- `VariationalAnalysis.HadamardDifferentiableWithinAt.hadamardDeriv_eq_lowerHadamardDeriv`, `VariationalAnalysis.HasHadamardDerivWithinAt.sum_sq`, `VariationalAnalysis.hasHadamardDerivWithinAt_norm_sub_sq`, `VariationalAnalysis.lowerHadamardDeriv_add_of_hasHadamardDerivWithinAt_zero`.
- `VariationalAnalysis.HadamardDifferentiableOn.continuousOn`: every function Hadamard differentiable on `S` in finite dimensions is continuous on `S`.
- `VariationalAnalysis.exists_hadamardDeriv_halfPlane_witness_fin2`: closed half-plane witness on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Demyanov & Rubinov 1995](https://openalex.org/W585047121), *Constructive Nonsmooth Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*


### High-Order Moreau Envelope, High-Order Proximal Operator, and Reference Points

`PaperLib.Optimization.VariationalAnalysis.HighOrderMoreau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HighOrderMoreau.lean) · 79 public theorems · 9 definitions · 1,457 lines

Nonconvex variational theory of the high-order Moreau envelope (`HOME`) and high-order proximal operator (`HOPE`) for exponent $p > 1$ and smoothing parameter $\gamma > 0$: `C¹` smoothness and injectivity of the $p$-th power norm dual-gradient map, HOME/HOPE definitions and high-order prox-boundedness, local uniform level boundedness, existence/compactness of HOPE, local Lipschitzness and joint continuity of HOME, outer semicontinuity with value convergence, Mordukhovich nonemptiness of `limitingSubdiff` for locally Lipschitz functions on finite-dimensional real inner product spaces, HOPE Fermat optimality, Kecis–Thibault Fréchet and limiting subdifferential calculus for HOME, the five-set reference-point chain, and `[Nontrivial]` / strict-inclusion witnesses.

**Main declarations**

- `VariationalAnalysis.hasFDerivAt_rpow_norm_div`, `VariationalAnalysis.contDiff_one_rpow_norm_div`, `VariationalAnalysis.hasFDerivAt_rpow_norm_sub_div_left`, `VariationalAnalysis.hasFDerivAt_rpow_norm_sub_div_right`, `VariationalAnalysis.norm_smul_innerSL_rpow`, `VariationalAnalysis.smul_innerSL_rpow_injective`, `VariationalAnalysis.continuous_smul_innerSL_rpow`.
- `VariationalAnalysis.highOrderProxObj`, `VariationalAnalysis.highOrderMoreauEnv`, `VariationalAnalysis.highOrderProxOp`, `VariationalAnalysis.IsHighOrderProxBounded`, `VariationalAnalysis.highOrderProxThreshold`, `VariationalAnalysis.IsLevelBoundedLocallyUniformly`, `VariationalAnalysis.isHighOrderProxBounded_iff_exists_rpow_lower_bound`.
- `VariationalAnalysis.isLevelBoundedLocallyUniformly_highOrderProxObj`, `VariationalAnalysis.lowerSemicontinuous_highOrderProxObj`, `VariationalAnalysis.nonempty_highOrderProxOp`, `VariationalAnalysis.isCompact_highOrderProxOp`, `VariationalAnalysis.exists_lipschitzOnWith_toReal_highOrderMoreauEnv_of_isBounded`, `VariationalAnalysis.locallyLipschitz_toReal_highOrderMoreauEnv`, `VariationalAnalysis.continuous_toReal_highOrderMoreauEnv`, `VariationalAnalysis.highOrderProxOp_outer_semicontinuous`.
- `VariationalAnalysis.nonempty_limitingSubdiff_of_lipschitzOnWith`, `VariationalAnalysis.nonempty_limitingSubdiff_of_locallyLipschitz`, `VariationalAnalysis.mem_frechetSubdiff_of_mem_highOrderProxOp`, `VariationalAnalysis.eq_smul_innerSL_of_mem_frechetSubdiff_highOrderMoreauEnv`, `VariationalAnalysis.limitingSubdiff_highOrderMoreauEnv_subset`, `VariationalAnalysis.limitingSubdiff_highOrderMoreauEnv_eq_singleton`, `VariationalAnalysis.frechetCritSet`, `VariationalAnalysis.limitingCritSet`, `VariationalAnalysis.proxFixedSet`, `VariationalAnalysis.iInf_highOrderMoreauEnv`, `VariationalAnalysis.setOf_isMinOn_highOrderMoreauEnv`, `VariationalAnalysis.referencePoint_chain_highOrderMoreauEnv`, `VariationalAnalysis.proxFixedSet_not_subset_isMinOn_cos`, `VariationalAnalysis.frechetCritSet_not_subset_proxFixedSet_quartic`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Nesterov 2021](https://doi.org/10.1137/20m134705x), *Inexact High-Order Proximal-Point Methods with Auxiliary Search Procedure*; [Hare & Sagastizábal 2007](https://doi.org/10.1007/s10107-007-0124-6), *Computing proximal points of nonconvex functions*; [Thibault 2022](https://doi.org/10.1142/12797), *Unilateral Variational Analysis in Banach Spaces*


### Hilbert-Space Clarke Generalized Gradients, Normal Cones, and Conic Distance

`PaperLib.Optimization.VariationalAnalysis.HilbertClarke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HilbertClarke.lean) · 88 public theorems · 7 definitions · 1,194 lines

Hilbert-space first-order nonsmooth calculus, Clarke strong convexity and concavity, convex and Clarke normal cones, constrained nonsmooth optimality via exact distance penalization, and differentiability of the squared distance to closed convex sets and proper cones:

1. **Hilbert-space Clarke generalized gradients**: `clarkeGradSubdiff`, closedness, convexity, Lipschitz bounds, nonemptiness, finite-dimensional compactness, support duality, calculus rules (negation, scaling, smooth/C¹ singletons, weak*-compact sum inclusion, exact smooth sum, Fermat rules), graph closedness, convex agreement, and Hilbert-space Lebourg mean value theorem.
2. **Clarke strong convexity and concavity**: `IsClarkeStronglyConvexOn`, `IsClarkeStronglyConcaveOn`, strong monotonicity, and equivalence with `StrongConvexOn`, `StrongConcaveOn`, and convexity of $x \mapsto f(x) - \frac{\mu}{2}\|x\|^2$ on open convex sets.
3. **Convex and Clarke normal cones**: `convexNormalCone`, `clarkeTangentCone`, `clarkeNormalCone`, Federer agreement, graph closedness, $L^2$ product factorization, projection characterization, exact-penalization constrained optimality, and convex equality `N_C(S, x) = N_S(x)`.
4. **Squared distance to closed convex sets and proper cones**: `halfInfDistSq`, normal-cone residual membership, convexity, Hilbert-space Fréchet gradient, and proper-cone specialization with `1`-Lipschitz gradient `K.polar.proj` and value $\frac{1}{2}\|P_{K^\circ}(z)\|^2$.
5. **Nontrivial witnesses**: quadratic `[Nontrivial H]` witnesses separating `IsClarkeStronglyConvexOn` and `IsClarkeStronglyConcaveOn`.

**Main declarations**

- `VariationalAnalysis.clarkeGradSubdiff`, `VariationalAnalysis.isClosed_clarkeGradSubdiff`, `VariationalAnalysis.convex_clarkeGradSubdiff`, `VariationalAnalysis.IsLocallyLipschitzWithAt.nonempty_clarkeGradSubdiff`, `VariationalAnalysis.IsLocallyLipschitzWithAt.isCompact_clarkeGradSubdiff`, `VariationalAnalysis.IsLocallyLipschitzWithAt.clarkeDirDeriv_eq_sSup_inner`, `VariationalAnalysis.clarkeGradSubdiff_add_subset`, `VariationalAnalysis.clarkeGradSubdiff_add_eq_of_hasStrictFDerivAt`, `VariationalAnalysis.mem_clarkeGradSubdiff_of_tendsto`, `VariationalAnalysis.clarkeGradSubdiff_eq_convexGradSubdiff_of_convexOn`, `VariationalAnalysis.exists_mem_openSegment_inner_clarkeGradSubdiff_eq`.
- `VariationalAnalysis.IsClarkeStronglyConvexOn`, `VariationalAnalysis.IsClarkeStronglyConcaveOn`, `VariationalAnalysis.IsClarkeStronglyConvexOn.inner_sub_le`, `VariationalAnalysis.strongConvexOn_iff_isClarkeStronglyConvexOn`, `VariationalAnalysis.isClarkeStronglyConvexOn_iff_convexOn_sub_sq`, `VariationalAnalysis.strongConvexOn_iff_monotone_clarkeGradSubdiff`, `VariationalAnalysis.strongConcaveOn_iff_isClarkeStronglyConcaveOn`.
- `VariationalAnalysis.convexNormalCone`, `VariationalAnalysis.convexNormalCone_eq_federerNormalCone`, `VariationalAnalysis.convexNormalCone_closed_graph`, `VariationalAnalysis.convexNormalCone_prodLp`, `VariationalAnalysis.mem_convexNormalCone_iff_proj_eq`, `VariationalAnalysis.zero_mem_clarkeGradSubdiff_add_convexNormalCone_of_isLocalMinOn`, `VariationalAnalysis.isMinOn_iff_exists_neg_mem_convexNormalCone`, `VariationalAnalysis.clarkeTangentCone`, `VariationalAnalysis.clarkeNormalCone`, `VariationalAnalysis.clarkeNormalCone_eq_convexNormalCone`.
- `VariationalAnalysis.halfInfDistSq`, `VariationalAnalysis.sub_mem_convexNormalCone_of_nearestPointProj`, `VariationalAnalysis.hasGradientAt_halfInfDistSq_of_isClosed_convex`, `VariationalAnalysis.convexOn_halfInfDistSq_of_isClosed_convex`, `VariationalAnalysis.halfInfDistSq_properCone_eq_half_norm_polar_proj_sq`, `VariationalAnalysis.hasGradientAt_halfInfDistSq_properCone`, `VariationalAnalysis.lipschitzWith_one_grad_halfInfDistSq_properCone`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [Clarke 1975](https://doi.org/10.1090/s0002-9947-1975-0367131-6), *Generalized Gradients and Applications*; [Vial 1982](https://doi.org/10.1016/0304-4068(82)90026-x), *Strong convexity of sets and functions*; [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Rockafellar 1979](https://doi.org/10.1016/0362-546x(79)90044-0), *Clarke's tangent cones and the boundaries of closed sets in Rn*


### Hilbert-Space Mordukhovich Subdifferentials and Norm-Weak Graph Closedness

`PaperLib.Optimization.VariationalAnalysis.HilbertMordukhovich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HilbertMordukhovich.lean) · 73 public theorems · 6 definitions · 1,474 lines

Primal Fréchet and sequential Mordukhovich subdifferentials and normal cones on real inner product and Hilbert spaces, Riesz equivalence with weak-* analytic $\varepsilon$-subgradients, first-order calculus, Lipschitz nonemptiness, and norm-weak sequential graph closedness:

1. **Primal definitions & normal-cone geometry**: `hilbertFrechetSubdiff`, `hilbertFrechetSubdiffReal`, `hilbertMordukhovichSubdiff`, `hilbertMordukhovichSubdiffReal`, `hilbertFrechetNormalCone`, `hilbertMordukhovichNormalCone`, indicator identity, and convex normal-cone agreement with `convexNormalCone`.
2. **Riesz equivalence**: `mem_hilbertMordukhovichSubdiff_iff_toDual` via smooth square-root regularization and the Borwein–Preiss variational principle, plus real and normal-cone forms.
3. **Calculus & Lipschitz bounds**: Fréchet and strict-derivative singletons, `C¹` and strict-derivative perturbations, proximal and constant-shift rules, `Real.exp` composition, Lipschitz norm bounds, and nonemptiness.
4. **Norm-weak closed graph & witnesses**: sequential closedness along norm-convergent points and weakly convergent subgradients/normals, plus `[Nontrivial H]` separation and sharpness witnesses.

**Main declarations**

- `VariationalAnalysis.hilbertFrechetSubdiff`, `VariationalAnalysis.hilbertFrechetSubdiffReal`, `VariationalAnalysis.hilbertMordukhovichSubdiff`, `VariationalAnalysis.hilbertMordukhovichSubdiffReal`, `VariationalAnalysis.hilbertFrechetNormalCone`, `VariationalAnalysis.hilbertMordukhovichNormalCone`.
- `VariationalAnalysis.hilbertMordukhovichSubdiff_charIndicator_eq_hilbertMordukhovichNormalCone`, `VariationalAnalysis.hilbertMordukhovichNormalCone_eq_hilbertFrechetNormalCone_of_convex`, `VariationalAnalysis.hilbertMordukhovichNormalCone_eq_convexNormalCone`.
- `VariationalAnalysis.mem_hilbertMordukhovichSubdiff_iff_toDual`, `VariationalAnalysis.mem_hilbertMordukhovichSubdiffReal_iff_toDual`, `VariationalAnalysis.mem_hilbertMordukhovichNormalCone_iff_toDual`, `VariationalAnalysis.mem_hilbertMordukhovichNormalCone_iff_toDual_of_isClosed`.
- `VariationalAnalysis.HasFDerivAt.hilbertFrechetSubdiffReal_eq_singleton`, `VariationalAnalysis.HasStrictFDerivAt.hilbertMordukhovichSubdiffReal_eq_singleton`, `VariationalAnalysis.hilbertMordukhovichSubdiffReal_add_eq_of_hasFDerivAt_nhds`, `VariationalAnalysis.hilbertMordukhovichSubdiffReal_add_eq_of_hasStrictFDerivAt`, `VariationalAnalysis.hilbertMordukhovichSubdiffReal_add_half_mul_norm_sub_sq`, `VariationalAnalysis.hilbertMordukhovichSubdiffReal_exp_comp`, `VariationalAnalysis.norm_le_of_mem_hilbertMordukhovichSubdiffReal`, `VariationalAnalysis.nonempty_hilbertMordukhovichSubdiffReal_of_lipschitzOnWith`.
- `VariationalAnalysis.mem_hilbertMordukhovichSubdiffReal_of_tendsto_norm_weak`, `VariationalAnalysis.mem_hilbertMordukhovichNormalCone_of_tendsto_norm_weak_convex`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich 1994](https://doi.org/10.1006/jmaa.1994.1144), *Generalized Differential Calculus for Nonsmooth and Set-Valued Mappings*; [Kruger 2003](https://doi.org/10.1023/a:1023673105317), *On Fréchet Subdifferentials*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*


### Horizon Subdifferentials, Smooth Lower Support, and Extended-Real Clarke Subdifferentials

`PaperLib.Optimization.VariationalAnalysis.HorizonClarke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HorizonClarke.lean) · 69 public theorems · 13 definitions · 1,491 lines

Extends `NormalCone`, `LimitingSubdiff`, `HilbertClarke`, and `ClarkeJacobian` with:

- `horizonSubdiff` (homogeneity, robustness, closedness, CLE transport, locally Lipschitz `{0}`);
- Hilbert Riesz primal subdifferentials `innerFrechetSubdiff`, `innerLimitingSubdiff`, `innerHorizonSubdiff` and linear-isometry transport;
- Rockafellar–Wets Prop. 8.5 ($C^1$ lower support characterization of Fréchet subgradients);
- `epigraph`, `IsLocallyLowerSemicontinuousAt` (RW Def. 1.33), `erealClarkeSubdiff`, `innerErealClarkeSubdiff`, epigraphical limiting normal-cone identifications (RW Thm. 8.9), Lewis–Sendov / RW Thm. 8.49 decomposition, RW Thm. 9.61 agreement, and nontrivial witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`horizonSubdiff`, `horizonSubdiff_def`, `mem_horizonSubdiff_iff`, `horizonSubdiff_eq_empty_of_eq_bot`, `horizonSubdiff_eq_empty_of_eq_top`, `ne_bot_of_mem_horizonSubdiff`, `ne_top_of_mem_horizonSubdiff`, `smul_mem_horizonSubdiff`, `mem_horizonSubdiff_of_tendsto_limitingSubdiff`, `mem_horizonSubdiff_of_tendsto`, `isClosed_horizonSubdiff`, `zero_mem_horizonSubdiff_of_nonempty_limitingSubdiff`, `mem_horizonSubdiff_comp_continuousLinearEquiv`, `horizonSubdiff_coe_eq_singleton_zero_of_isLocallyLipschitzAt`, `innerFrechetSubdiff`, `innerFrechetSubdiff_def`, `mem_innerFrechetSubdiff_iff`, `mem_innerFrechetSubdiff_iff_exists_pos`, `isClosed_innerFrechetSubdiff`, `convex_innerFrechetSubdiff`, `innerLimitingSubdiff`, `innerLimitingSubdiff_def`, `mem_innerLimitingSubdiff_iff`, `innerFrechetSubdiff_subset_innerLimitingSubdiff`, `isClosed_innerLimitingSubdiff`, `mem_innerLimitingSubdiff_iff_exists_seq`, `innerHorizonSubdiff`, `innerHorizonSubdiff_def`, `mem_innerHorizonSubdiff_iff`, `isClosed_innerHorizonSubdiff`, `smul_mem_innerHorizonSubdiff`, `mem_innerHorizonSubdiff_iff_exists_seq`, `mem_innerFrechetSubdiff_comp_linearIsometryEquiv`, `mem_innerLimitingSubdiff_comp_linearIsometryEquiv`, `mem_innerHorizonSubdiff_comp_linearIsometryEquiv`, `mem_frechetSubdiff_iff_exists_contDiff`, `mem_frechetSubdiff_iff_exists_contDiffAt`, `mem_innerFrechetSubdiff_iff_exists_contDiff`, `mem_innerFrechetSubdiff_iff_exists_contDiffAt`, `epigraph` …

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*; [Rockafellar 1985](https://doi.org/10.1016/0362-546x(85)90012-4), *Extensions of subgradient calculus with applications to optimization*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Horizon Subdifferential Perturbation Invariance and Regular Smooth Sums

`PaperLib.Optimization.VariationalAnalysis.HorizonSmoothPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HorizonSmoothPerturbation.lean) · 8 public theorems · 0 definitions · 828 lines

Local lower semicontinuity preservation under locally Lipschitz real-valued perturbations, horizon subdifferential invariance under locally Lipschitz perturbations in finite-dimensional real Hilbert spaces, and preservation of extended-real subdifferential regularity under strictly Fréchet differentiable perturbations (Rockafellar–Wets Exercise 10.10).

**Main declarations**

- `VariationalAnalysis.IsLocallyLowerSemicontinuousAt.add_coe`
- `VariationalAnalysis.innerHorizonSubdiff_add_coe_subset_of_isLocallyLowerSemicontinuousAt`
- `VariationalAnalysis.horizonSubdiff_add_coe_subset_of_isLocallyLowerSemicontinuousAt`
- `VariationalAnalysis.horizonSubdiff_add_coe_eq_of_isLocallyLowerSemicontinuousAt`
- `VariationalAnalysis.innerHorizonSubdiff_add_coe_eq_of_isLocallyLowerSemicontinuousAt`
- `VariationalAnalysis.IsEpiSubdiffRegularAt.add_of_hasStrictFDerivAt`
- `VariationalAnalysis.innerLimitingSubdiff_add_coe_eq_of_contDiffAt`
- `VariationalAnalysis.innerLimitingSubdiff_add_coe_eq_of_continuousAt_fderiv`

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar 1985](https://doi.org/10.1016/0362-546x(85)90012-4), *Extensions of subgradient calculus with applications to optimization*


### Horizon-Qualified Binary Extended-Real Limiting Sum Rule

`PaperLib.Optimization.VariationalAnalysis.HorizonSumRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HorizonSumRule.lean) · 2 public theorems · 0 definitions · 1,121 lines

Finite-dimensional Mordukhovich limiting subdifferential sum rule for pairs of locally lower semicontinuous extended-real functionals under the singular/horizon qualification condition `∂^∞ f₁(xBar) ∩ (-∂^∞ f₂(xBar)) = {0}` (Mordukhovich 2018 Theorem 2.19), together with a non-Lipschitz counterexample illustrating necessity of the horizon qualification.

**Main declarations**

- `VariationalAnalysis.innerLimitingSubdiff_add_subset_of_innerHorizonSubdiff`: horizon-qualified binary extended-real limiting subdifferential sum rule in finite-dimensional real Hilbert spaces.
- `VariationalAnalysis.not_innerLimitingSubdiff_add_subset_without_horizon_qual`: sharpness witness showing failure of the sum rule without horizon qualification.

**Sources**: [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Huber Loss Differential Calculus, Bregman Bounds, and Semialgebraic KL Regularity

`PaperLib.Optimization.VariationalAnalysis.HuberCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HuberCalculus.lean) · 35 public theorems · 1 definitions · 705 lines

This module extends `VariationalAnalysis.huberLoss` (`PaperLib.Optimization.VariationalAnalysis.InfimalConvolution`) and `VariationalAnalysis.IsSemialgebraicEReal` (`PaperLib.Optimization.VariationalAnalysis.SemialgebraicKL`) with first- and second-order differential calculus, convexity, Bregman lower bounds, and semialgebraic Kurdyka--Łojasiewicz regularity:

1. **First-order $C^{1,1}$ calculus**: exact clamped derivative `VariationalAnalysis.huberDeriv`, everywhere differentiability `VariationalAnalysis.hasDerivAt_huberLoss` (including the knots $|x| = \gamma$), `VariationalAnalysis.contDiff_one_huberLoss`, monotonicity, Lipschitz derivative bounds ($\gamma^{-1}$), and convexity `VariationalAnalysis.convexOn_huberLoss`.
2. **Second-order piecewise smoothness and Huber Bregman bounds**: piecewise $C^\infty$ regularity off $\{-\gamma, \gamma\}$ (`VariationalAnalysis.contDiffAt_huberLoss_of_abs_ne`), radial bounds, `1`-Lipschitz property `VariationalAnalysis.lipschitzWith_huberLoss`, and the Huber Bregman lower bound `VariationalAnalysis.bregman_huberLoss_ge` on $|x| \le c < \gamma$.
3. **Semialgebraic extended-real calculus**: quantifier-free semialgebraicity of `VariationalAnalysis.huberLoss` (`VariationalAnalysis.isSemialgebraicEReal_huberLoss`), of the $\ell_{1/2}$ summand `u ↦ Real.sqrt |u|` (`VariationalAnalysis.isSemialgebraicEReal_sqrt_abs`), of polynomial pullbacks (`VariationalAnalysis.isSemialgebraicEReal_comp_mvPolynomial`), real scalar multiples (`VariationalAnalysis.isSemialgebraicEReal_const_mul`), and finite sums (`VariationalAnalysis.isSemialgebraicEReal_sum`).
4. **Non-vacuity and sharpness witnesses**: $C^1$ regularity of `huberLoss 1` and non-differentiability of `huberDeriv 1` at the knot `1`.

**Main declarations**

- `VariationalAnalysis.huberDeriv`, `VariationalAnalysis.huberDeriv_def`
- `VariationalAnalysis.hasDerivAt_huberLoss`, `VariationalAnalysis.deriv_huberLoss`, `VariationalAnalysis.contDiff_one_huberLoss`, `VariationalAnalysis.convexOn_huberLoss`
- `VariationalAnalysis.abs_huberDeriv_le_one`, `VariationalAnalysis.abs_huberDeriv_sub_le`, `VariationalAnalysis.abs_mul_huberDeriv_sub_le`, `VariationalAnalysis.monotone_huberDeriv`
- `VariationalAnalysis.huberLoss_nonneg`, `VariationalAnalysis.huberLoss_le_half_sq_div`, `VariationalAnalysis.abs_huberLoss_sub_le`, `VariationalAnalysis.lipschitzWith_huberLoss`, `VariationalAnalysis.bregman_huberLoss_nonneg`, `VariationalAnalysis.bregman_huberLoss_ge`
- `VariationalAnalysis.hasDerivAt_huberDeriv_of_abs_lt`, `VariationalAnalysis.hasDerivAt_huberDeriv_of_lt_abs`, `VariationalAnalysis.contDiffAt_huberLoss_of_abs_ne`
- `VariationalAnalysis.isSemialgebraicEReal_huberLoss`, `VariationalAnalysis.isSemialgebraicEReal_sqrt_abs`, `VariationalAnalysis.isSemialgebraicEReal_comp_mvPolynomial`, `VariationalAnalysis.isSemialgebraicEReal_const_mul`, `VariationalAnalysis.isSemialgebraicEReal_sum`
- `VariationalAnalysis.exists_nontrivial_huberLoss_contDiff_one`, `VariationalAnalysis.not_differentiableAt_huberDeriv_one`

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*


### Hyperboloid-Smoothing Multiplier Bound under Metric Subregularity

`PaperLib.Optimization.VariationalAnalysis.HyperboloidMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HyperboloidMultiplier.lean) · 4 public theorems · 0 definitions · 639 lines

Axiom-free multiplier extraction under local metric subregularity via hyperboloid smoothing `z ↦ √(‖z‖² + μ²)` (under standard Lean axioms):

1. **Smooth constraint multiplier bound**: if `C` is closed, `p ∈ g ⁻¹' C`, `g` is `C¹` at `p`, `g` satisfies local metric subregularity around `p` with constant `κ > 0`, and `xStar ∈ innerFrechetNormalCone (g ⁻¹' C) p`, then there exists `yStar ∈ innerLimitingNormalCone C (g p)` with `(fderiv ℝ g p).adjoint yStar = xStar` and `‖yStar‖ ≤ κ * ‖xStar‖`.
2. **Affine specialization**: `q ↦ A q + b` specialization for second-order tangent calculus.
3. **`[Nontrivial]` witnesses**: positive nonconvex `coordAxesSet` witness on `EuclideanSpace ℝ (Fin 2)` and negative witness on `ℝ` showing necessity of subregularity.

**Main declarations**

- All declarations below are in `namespace VariationalAnalysis`:
- `exists_mem_limitingNormalCone_of_infDist_preimage_le_of_mem_frechetNormalCone`, `exists_mem_limitingNormalCone_of_infDist_affine_preimage_le`, `exists_mem_limitingNormalCone_coordAxesSet_witness`, `not_exists_mem_limitingNormalCone_sq_zero_witness`.

**Sources**: [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Gfrerer 2011](https://doi.org/10.1137/100813415), *First Order and Second Order Characterizations of Metric Subregularity and Calmness of Constraint Set Mappings*; [Henrion & Outrata 2005](https://doi.org/10.1007/s10107-005-0623-2), *Calmness of constraint systems with applications*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Hypertangent Cones, Constrained Clarke Directional Derivatives, and Exterior Cone Properties

`PaperLib.Optimization.VariationalAnalysis.HypertangentCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/HypertangentCone.lean) · 50 public theorems · 3 definitions · 1,084 lines

Clarke's hypertangent cone, constrained Clarke generalized directional derivatives, sequential non-descent and sphere-density stationarity, and the Vicente–Custódio boundary exterior cone property in real seminormed and normed vector spaces, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.VariationalAnalysis.hypertangentCone`: Clarke's hypertangent cone to `S` at `x`.
- `PaperLib.VariationalAnalysis.clarkeDirDerivWithin`: constrained Clarke generalized directional derivative of `f : E → ℝ` within `S` at `x` in direction `v`.
- `PaperLib.VariationalAnalysis.HasExteriorConeProperty`: Vicente–Custódio exterior cone property at boundary points of `S`.

**Main results**

- **Hypertangent cone structure and tangent inclusions**: `PaperLib.VariationalAnalysis.mem_of_mem_hypertangentCone`, `PaperLib.VariationalAnalysis.hypertangentCone_empty`, `PaperLib.VariationalAnalysis.hypertangentCone_of_notMem`, `PaperLib.VariationalAnalysis.ball_half_subset_hypertangentCone`, `PaperLib.VariationalAnalysis.isOpen_hypertangentCone`, `PaperLib.VariationalAnalysis.smul_mem_hypertangentCone`, `PaperLib.VariationalAnalysis.add_mem_hypertangentCone`, `PaperLib.VariationalAnalysis.convex_hypertangentCone`, `PaperLib.VariationalAnalysis.hypertangentCone_univ_of_mem_interior`, `PaperLib.VariationalAnalysis.hypertangentCone_univ`, `PaperLib.VariationalAnalysis.zero_mem_hypertangentCone_iff`, `PaperLib.VariationalAnalysis.hypertangentCone_subset_innerTangentCone`, `PaperLib.VariationalAnalysis.hypertangentCone_subset_posTangentConeAt`.
- **Constrained Clarke directional derivative calculus**: `PaperLib.VariationalAnalysis.nhdsWithin_hypertangent_eq`, `PaperLib.VariationalAnalysis.hypertangent_filter_neBot`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_zero_right`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_zero_right_of_mem`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_eq_clarkeDirDeriv_of_mem_interior`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_univ`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_le_clarkeDirDeriv`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_eq_limsup_nhdsWithin`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_smul_right_of_pos`, `PaperLib.VariationalAnalysis.neg_mul_norm_le_clarkeDirDerivWithin`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_le_mul_norm`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_ne_bot`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_ne_top`, `PaperLib.VariationalAnalysis.coe_toReal_clarkeDirDerivWithin`, `PaperLib.VariationalAnalysis.abs_toReal_clarkeDirDerivWithin_le`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_add_le`, `PaperLib.VariationalAnalysis.abs_toReal_clarkeDirDerivWithin_sub_le`, `PaperLib.VariationalAnalysis.abs_toReal_clarkeDirDerivWithin_sub_le_of_ball`.
- **Optimality, sequential non-descent stationarity, and sphere density** (in `PaperLib.VariationalAnalysis`): `clarkeDirDeriv_nonneg_of_tendsto_step`, `clarkeDirDeriv_nonneg_of_mem_hypertangentCone`, `clarkeDirDeriv_nonneg_of_mem_closure`, `nonneg_clarkeDirDerivWithin_of_tendsto_non_descent`, `nonneg_toReal_clarkeDirDerivWithin_of_tendsto_non_descent`, `nonneg_clarkeDirDerivWithin_forall_hypertangent_of_dense`, `nonneg_clarkeDirDerivWithin_forall_hypertangent_of_dense_normalized`, `nonneg_clarkeDirDerivWithin_forall_hypertangent_of_sphere_subset_closure`.
- **Exterior cone regularity and concrete witnesses**: `PaperLib.VariationalAnalysis.hasExteriorConeProperty_Icc`, `PaperLib.VariationalAnalysis.hypertangentCone_Ici_zero`, `PaperLib.VariationalAnalysis.one_mem_hypertangentCone_Ici_zero`, `PaperLib.VariationalAnalysis.neg_one_notMem_hypertangentCone_Ici_zero`, `PaperLib.VariationalAnalysis.zero_notMem_hypertangentCone_Ici_zero`, `PaperLib.VariationalAnalysis.clarkeDirDerivWithin_neg_abs_Ici_zero`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Audet & Hare 2017](https://doi.org/10.1007/978-3-032-00906-7), *Derivative-Free and Blackbox Optimization*; [Rockafellar 1979](https://doi.org/10.1112/plms/s3-39.2.331), *Directionally Lipschitzian Functions and Subdifferential Calculus*; [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*; [Audet & Dennis 2006](https://doi.org/10.1137/040603371), *Mesh Adaptive Direct Search Algorithms for Constrained Optimization*; [Vicente & Custódio 2010](https://doi.org/10.1007/s10107-010-0429-8), *Analysis of direct searches for discontinuous functions*; [Rockafellar 1979](https://doi.org/10.1016/0362-546x(79)90044-0), *Clarke's tangent cones and the boundaries of closed sets in Rn*


### Partial Conservative Jacobians and Implicit Fixed-Point Sensitivity

`PaperLib.Optimization.VariationalAnalysis.ImplicitConservativeJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ImplicitConservativeJacobian.lean) · 26 public theorems · 5 definitions · 863 lines

Partial conservative Jacobians on $L^2$ product spaces, conservative-Jacobian implicit differentiation for fixed-point equations $z(\theta) = \Phi(\theta, z(\theta))$, and non-vacuity and sharpness witnesses, proved unconditionally under standard Lean axioms:

1. **Partial conservative Jacobians**: factor inclusions `inlL2` and `inrL2`, partial projections `partialLeftConservativeJacobian` and `partialRightConservativeJacobian`, additive chain-rule splitting (`clm_withLp_eq_add_partial`), and slice conservative Jacobians (`partialLeft`, `partialRight`).
2. **Implicit fixed-point sensitivity**: `fixedPointImplicitJacobian`, pointwise Fréchet identity `hasFDerivAt_fixedPoint_implicit`, almost-everywhere chain-rule identity `ae_fixedPoint_implicit_chainRule`, and the conservative-Jacobian implicit fixed-point theorem (`isConservativeJacobian_fixedPoint_implicit`, `isPathDifferentiable_fixedPoint_implicit`).
3. **Non-vacuity and sharpness witnesses**: Euclidean norm, coordinate maximum, a 1D parametric quadratic program fixed-point solution $z(\theta) = \max(0, -\theta)$, and `[Nontrivial]` negative witnesses for discontinuous step indicators and continuous non-Lipschitz functions.

**Main definitions**

- `VariationalAnalysis.inlL2`, `VariationalAnalysis.inrL2`: canonical factor inclusions into `WithLp 2 (E₁ × E₂)`.
- `VariationalAnalysis.partialLeftConservativeJacobian`, `VariationalAnalysis.partialRightConservativeJacobian`: left and right partial projections of a set-valued Jacobian on `WithLp 2 (E₁ × E₂)`.
- `VariationalAnalysis.fixedPointImplicitJacobian`: implicit fixed-point conservative Jacobian candidate `{(id - M_z)⁻¹ ∘ M_θ | M ∈ JΦ (θ, z θ)}`.

**Main results**

- `VariationalAnalysis.clm_withLp_eq_add_partial`, `VariationalAnalysis.IsConservativeJacobian.partialLeft`, `VariationalAnalysis.IsConservativeJacobian.partialRight`: additive block splitting and slice conservative Jacobians.
- `VariationalAnalysis.hasFDerivAt_fixedPoint_implicit`, `VariationalAnalysis.ae_fixedPoint_implicit_chainRule`, `VariationalAnalysis.isConservativeJacobian_fixedPoint_implicit`, `VariationalAnalysis.isPathDifferentiable_fixedPoint_implicit`: pointwise, almost-everywhere, and full conservative-Jacobian implicit fixed-point differentiation theorems.
- `VariationalAnalysis.isPathDifferentiable_norm`, `VariationalAnalysis.isPathDifferentiable_norm_euclidean_two`, `VariationalAnalysis.isPathDifferentiable_max_coord_euclidean_two`, `VariationalAnalysis.parametricQP_fixedPoint_isConservativeJacobian`, `VariationalAnalysis.parametricQP_solution_isPathDifferentiable`, `VariationalAnalysis.not_isPathDifferentiable_step_indicator`, `VariationalAnalysis.not_isPathDifferentiable_sqrt_norm`, `VariationalAnalysis.exists_isPathDifferentiable_and_not`: non-vacuity and sharpness witnesses.

**Sources**: [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Characteristic Indicators, Support Functions, and Infimal Convolution

`PaperLib.Optimization.VariationalAnalysis.InfimalConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfimalConvolution.lean) · 70 public theorems · 6 definitions · 951 lines

Extended-real calculus of characteristic indicator functions, support functions, and infimal convolution over real dual pairs `(E, F, B)`, built on `TauCeti.fenchelConjugate` and `TauCeti.subdifferential`:

- **Characteristic indicators (`charIndicator`)**: order reversal, intersection/union algebra, epigraphical convexity (`convex_epigraph_charIndicator_iff`), and lower semicontinuity (`lowerSemicontinuous_charIndicator_iff`).
- **Support functions (`supportFun`) and duality**: positive homogeneity (`supportFun_smul_pos`), epigraphical convexity (`convex_epigraph_supportFun`), conjugation $\delta_S^\star = \sigma_{B, S}$ (`fenchelConjugate_charIndicator`), Fenchel–Moreau biconjugation (`fenchelConjugate_flip_supportFun_eq_charIndicator`, `fenchelConjugate_innerₗ_supportFun_eq_charIndicator`), normal subdifferentials (`mem_subdifferential_charIndicator_iff`), and constrained Fermat optimality (`isMinOn_iff_zero_mem_subdifferential_add_charIndicator`).
- **Infimal convolution (`infConv`) and Rockafellar–Moreau duality**: commutative monoid laws (`infConv_comm`, `infConv_charIndicator_zero`, `charIndicator_zero_infConv`, `infConv_assoc`), Minkowski indicator convolution (`infConv_charIndicator_eq`), convexity preservation (`convex_epigraph_infConv`), conjugate additivity (`fenchelConjugate_infConv_apply`, `fenchelConjugate_infConv`), and exact subdifferential intersection (`IsInfConvExactAt`, `subdifferential_infConv_eq_inter`).
- **Huber regularization and non-exactness witnesses**: Huber convolution (`huberLoss`, `huberMinimizer`, `infConv_abs_sq_div_eq_huberLoss`, `existsUnique_isInfConvExactAt_abs_sq_div`), finite non-exact exponential convolution (`infConv_exp_zero`, `not_isInfConvExactAt_exp_zero`), and `[Nontrivial]` separation witnesses (`exists_nontrivial_isInfConvExactAt`, `exists_nontrivial_not_isInfConvExactAt`).

**Main declarations**

- `VariationalAnalysis.charIndicator`, `VariationalAnalysis.supportFun`, `VariationalAnalysis.infConv`, `VariationalAnalysis.IsInfConvExactAt`, `VariationalAnalysis.huberLoss`, `VariationalAnalysis.huberMinimizer`.
- `VariationalAnalysis.fenchelConjugate_charIndicator`, `VariationalAnalysis.fenchelConjugate_flip_supportFun_eq_charIndicator`, `VariationalAnalysis.fenchelConjugate_innerₗ_supportFun_eq_charIndicator`, `VariationalAnalysis.convex_epigraph_infConv`, `VariationalAnalysis.fenchelConjugate_infConv`, `VariationalAnalysis.subdifferential_infConv_eq_inter`, `VariationalAnalysis.infConv_abs_sq_div_eq_huberLoss`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*


### Normal Cones, Limiting Subdifferentials, and Lipschitz Continuity at Infinity

`PaperLib.Optimization.VariationalAnalysis.InfinityCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfinityCalculus.lean) · 27 public theorems · 5 definitions · 1,066 lines

This module develops first-order variational analysis at infinity in real inner product spaces:

1. **Normal cone at infinity (`VariationalAnalysis.normalConeAtInfinity`)**: the outer limit `N(∞; Ω)` of Fréchet normal vectors along unbounded sequences in `Ω`, its closedness, conicity, characterization via limiting normals on locally closed sets, and the normal cone intersection rule at infinity (`normalConeAtInfinity_inter_subset`).
2. **Limiting and singular subdifferentials at infinity (`VariationalAnalysis.limitingSubdiffAtInfinity`, `VariationalAnalysis.horizonSubdiffAtInfinity`)**: defined epigraphically via `epigraphNormalSetAtInfinity`, together with their limiting representations via `innerLimitingSubdiff` and `innerFrechetSubdiff` and the indicator function identities `∂δ_Ω(∞) = ∂^∞ δ_Ω(∞) = N(∞; Ω)`.
3. **Lipschitz continuity at infinity (`VariationalAnalysis.IsLipschitzAtInfinity`)**: uniform Lipschitz behavior outside a bounded ball.

**Main declarations**

- `VariationalAnalysis.normalConeAtInfinity`, `VariationalAnalysis.normalConeAtInfinity_def`, `VariationalAnalysis.mem_normalConeAtInfinity_iff`, `VariationalAnalysis.isClosed_normalConeAtInfinity`, `VariationalAnalysis.smul_mem_normalConeAtInfinity`, `VariationalAnalysis.zero_mem_normalConeAtInfinity_of_not_isBounded`, `VariationalAnalysis.normalConeAtInfinity_eq_empty_of_isBounded`, `VariationalAnalysis.normalConeAtInfinity_univ`, `VariationalAnalysis.mem_normalConeAtInfinity_Iic_iff`, `VariationalAnalysis.mem_normalConeAtInfinity_iff_exists_innerLimitingNormalCone`, `VariationalAnalysis.normalConeAtInfinity_inter_subset`.
- `VariationalAnalysis.epigraphNormalSetAtInfinity`, `VariationalAnalysis.limitingSubdiffAtInfinity`, `VariationalAnalysis.horizonSubdiffAtInfinity`, `VariationalAnalysis.isClosed_limitingSubdiffAtInfinity`, `VariationalAnalysis.isClosed_horizonSubdiffAtInfinity`, `VariationalAnalysis.smul_mem_horizonSubdiffAtInfinity`, `VariationalAnalysis.mem_limitingSubdiffAtInfinity_iff_exists_innerLimitingSubdiff`, `VariationalAnalysis.mem_limitingSubdiffAtInfinity_iff_exists_innerFrechetSubdiff`, `VariationalAnalysis.mem_horizonSubdiffAtInfinity_iff_exists_innerLimitingSubdiff`, `VariationalAnalysis.limitingSubdiffAtInfinity_charIndicator`, `VariationalAnalysis.horizonSubdiffAtInfinity_charIndicator`.
- `VariationalAnalysis.IsLipschitzAtInfinity`, `VariationalAnalysis.isLipschitzAtInfinity_def`, `VariationalAnalysis.isLipschitzAtInfinity_iff`.

**Sources**: [Auslender & Teboulle 2003](https://doi.org/10.1007/b97594), *Asymptotic Cones and Functions in Optimization and Variational Inequalities*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Kim, Nguyen & Pham 2025](https://doi.org/10.1007/s10107-024-02187-9), *Subdifferentials at infinity and applications in optimization*


### Directional Normal Cone Calculus for Constraint Systems at Infinity

`PaperLib.Optimization.VariationalAnalysis.InfinityConstraint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfinityConstraint.lean) · 2 public theorems · 0 definitions · 1,051 lines

Finite-dimensional Mordukhovich directional normal cone multiplier rules at infinity for inequality-equality constraint systems on real inner product spaces, extending `InfinityLipschitz` and `LimitingCalculus`:

1. **Constraint system normal cone rule at infinity**: under lower semicontinuity of `g i`, `h j`, and `-h j`, directional Lipschitzness at infinity in unit direction `u` of `g i` and `h j`, local closedness of the ambient geometric constraint set `Ω`, and the directional limiting constraint qualification at infinity (`LCQ_u^∞`), every directional normal at infinity to `{x ∈ Ω | (∀ i ∈ I, g i x ≤ 0) ∧ (∀ j ∈ J, h j x = 0)}` admits nonnegative multipliers combining directional limiting subgradients at infinity of `g i`, `h j`, and `-h j` with a directional normal at infinity to `Ω`.
2. **Non-vacuity witness**: a constraint system on `EuclideanSpace ℝ (Fin 3)` in direction `(√2)⁻¹ • (1, 1, 0)` satisfying all hypotheses jointly with a nonzero normal vector.

**Main declarations**

- `VariationalAnalysis.innerDirInfNormalCone_constraintSet_subset`.
- `VariationalAnalysis.exists_nontrivial_innerDirInfNormalCone_constraintSet`.

**Sources**: [Kim, Nguyen & Pham 2025](https://doi.org/10.1007/s10107-024-02187-9), *Subdifferentials at infinity and applications in optimization*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Auslender & Teboulle 2003](https://doi.org/10.1007/b97594), *Asymptotic Cones and Functions in Optimization and Variational Inequalities*


### Extremal Subdifferential Rules and Necessary Optimality at Infinity

`PaperLib.Optimization.VariationalAnalysis.InfinityExtremalCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfinityExtremalCalculus.lean) · 9 public theorems · 2 definitions · 1,415 lines

This module establishes pointwise maximum and minimum subdifferential rules at infinity, distance normal-cone estimates at infinity, and necessary optimality conditions at infinity for lower semicontinuous functions in real inner product spaces:

1. **Pointwise maximum and minimum rules at infinity**:
- `limitingSubdiffAtInfinity_finset_sup'_subset` and `horizonSubdiffAtInfinity_finset_sup'_subset` expressed via the recession-scaled action `infConeAction` over standard simplex weights `IsSimplexWeight`;
- `limitingSubdiffAtInfinity_finset_inf'_subset` for finite pointwise minima.
2. **Distance normal-cone estimate and necessary optimality at infinity**:
- `normalConeAtInfinity_subset_nonneg_smul_limitingSubdiffAtInfinity_infDist`: `N(∞; S) ⊆ ℝ₊ · ∂d_S(∞)` for nonempty closed subsets `S`;
- `zero_mem_limitingSubdiffAtInfinity_add_normalConeAtInfinity_of_not_attain_inf`: if `f : H → (-∞, +∞]` is lower semicontinuous, bounded below on a closed set `S` with `dom f ∩ S` unbounded, fails to attain its infimum on `S`, and satisfies `(-∂^∞ f(∞)) ∩ N(∞; S) ⊆ {0}`, then `0 ∈ ∂f(∞) + N(∞; S)`.

**Main declarations**

- `VariationalAnalysis.infConeAction`, `VariationalAnalysis.IsSimplexWeight`, `VariationalAnalysis.limitingSubdiffAtInfinity_finset_sup'_subset`, `VariationalAnalysis.horizonSubdiffAtInfinity_finset_sup'_subset`, `VariationalAnalysis.limitingSubdiffAtInfinity_finset_inf'_subset`.
- VariationalAnalysis.normalConeAtInfinity_subset_nonneg_smul_limitingSubdiffAtInfinity_infDist, VariationalAnalysis.zero_mem_limitingSubdiffAtInfinity_add_normalConeAtInfinity_of_not_attain_inf (necessary optimality at infinity).
- Non-attainment optimality witness `VariationalAnalysis.exists_not_attain_inf_zero_mem_limitingSubdiffAtInfinity`.

**Sources**: [Kim, Nguyen & Pham 2025](https://doi.org/10.1007/s10107-024-02187-9), *Subdifferentials at infinity and applications in optimization*; [Auslender & Teboulle 2003](https://doi.org/10.1007/b97594), *Asymptotic Cones and Functions in Optimization and Variational Inequalities*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*


### Directional Lipschitzness and Distance Subdifferentials at Infinity

`PaperLib.Optimization.VariationalAnalysis.InfinityLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfinityLipschitz.lean) · 7 public theorems · 0 definitions · 1,132 lines

Finite-dimensional characterizations of directional and global Lipschitz continuity at infinity, explicit formulas for the directional limiting subdifferential of the Euclidean distance function, and separating witnesses on real inner product spaces:

1. **Directional and global Lipschitzness characterizations**: equivalence of `IsDirLipschitzAtInf` and `IsLipschitzAtInfinity` with triviality (`= {0}`) of the directional and global horizon subdifferentials at infinity, together with nonemptiness and compactness of the directional limiting subdifferential at infinity.
2. **Directional limiting subdifferential of Euclidean distance at infinity**: exact formulas for `Metric.infDist · Ω` in the bounded and unbounded regimes.
3. **Witnesses**: `f(x₀, x₁) = x₀ + Real.exp x₁` on `EuclideanSpace ℝ (Fin 2)` in direction `(0, -1)`.

**Main declarations**

- `VariationalAnalysis.isDirLipschitzAtInf_iff_innerDirInfHorizonSubdiff_eq_singleton_zero`, `VariationalAnalysis.nonempty_innerDirInfLimitingSubdiff_of_isDirLipschitzAtInf`, `VariationalAnalysis.isCompact_innerDirInfLimitingSubdiff_of_isDirLipschitzAtInf`, `VariationalAnalysis.isLipschitzAtInfinity_iff_horizonSubdiffAtInfinity_eq_singleton_zero`.
- `VariationalAnalysis.innerDirInfLimitingSubdiff_infDist_of_isBounded`, `VariationalAnalysis.innerDirInfLimitingSubdiff_infDist_eq`.
- `VariationalAnalysis.exists_nontrivial_isDirLipschitzAtInf`.

**Sources**: [Kim, Nguyen & Pham 2025](https://doi.org/10.1007/s10107-024-02187-9), *Subdifferentials at infinity and applications in optimization*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich & Nam 2005](https://doi.org/10.1007/s10107-005-0632-1), *Subgradient of distance functions with applications to Lipschitzian stability*


### Directional Subdifferentials at Infinity

`PaperLib.Optimization.VariationalAnalysis.InfinitySubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfinitySubdiff.lean) · 28 public theorems · 3 definitions · 1,305 lines

Finite-dimensional Mordukhovich directional subdifferential calculus at infinity for extended-real functions on real inner product spaces, extending `AsymptoticCone`:

1. **Directional subdifferentials and Lipschitz properties at infinity**: `innerDirInfLimitingSubdiff`, `innerDirInfHorizonSubdiff`, and `IsDirLipschitzAtInf`, together with global-to-directional implication from `IsLipschitzAtInfinity` and directional horizon triviality under directional Lipschitz continuity at infinity.
2. **Epigraph, sequential, and indicator characterizations**: equivalence of Fréchet and limiting epigraph normal definitions, sequential outer-limit representations, and indicator recovery.
3. **Sphere union, nonemptiness, and directional sum rules**: decomposition of `limitingSubdiffAtInfinity` and `horizonSubdiffAtInfinity` over unit asymptotic directions, nonemptiness of `innerDirInfLimitingSubdiff f u ∪ (innerDirInfHorizonSubdiff f u \ {0})`, and directional limiting and horizon sum rules at infinity.
4. **Witnesses**: affine and quadratic witnesses on `ℝ`.

**Main declarations**

- `VariationalAnalysis.innerDirInfLimitingSubdiff`, `VariationalAnalysis.innerDirInfHorizonSubdiff`.
- `VariationalAnalysis.IsDirLipschitzAtInf`.
- `VariationalAnalysis.mem_innerDirInfLimitingSubdiff_iff_exists_seq_limiting`, `VariationalAnalysis.mem_innerDirInfHorizonSubdiff_iff_exists_seq_limiting`.
- `VariationalAnalysis.innerDirInfLimitingSubdiff_eq_limsup_limiting`, `VariationalAnalysis.innerDirInfLimitingSubdiff_eq_limsup_frechet`, `VariationalAnalysis.innerDirInfHorizonSubdiff_eq_limsup_smul_limiting`, `VariationalAnalysis.limsup_horizon_subset_innerDirInfHorizonSubdiff`.
- `VariationalAnalysis.innerDirInfLimitingSubdiff_charIndicator_eq`, `VariationalAnalysis.innerDirInfHorizonSubdiff_charIndicator_eq`.
- `VariationalAnalysis.innerDirInfLimitingSubdiff_subset_limitingSubdiffAtInfinity`, `VariationalAnalysis.innerDirInfHorizonSubdiff_subset_horizonSubdiffAtInfinity`, `VariationalAnalysis.limitingSubdiffAtInfinity_eq_iUnion_innerDirInfLimitingSubdiff`, `VariationalAnalysis.horizonSubdiffAtInfinity_eq_iUnion_innerDirInfHorizonSubdiff`.
- `VariationalAnalysis.nonempty_innerDirInfLimitingSubdiff_union_innerDirInfHorizonSubdiff`, `VariationalAnalysis.innerDirInfLimitingSubdiff_add_subset`, `VariationalAnalysis.innerDirInfHorizonSubdiff_add_subset`.

**Sources**: [Kim, Nguyen & Pham 2025](https://doi.org/10.1007/s10107-024-02187-9), *Subdifferentials at infinity and applications in optimization*; [Auslender & Teboulle 2003](https://doi.org/10.1007/b97594), *Asymptotic Cones and Functions in Optimization and Variational Inequalities*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*


### Subdifferential Calculus at Infinity: Lipschitz and Sum Rules

`PaperLib.Optimization.VariationalAnalysis.InfinitySubdiffCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InfinitySubdiffCalculus.lean) · 12 public theorems · 0 definitions · 1,337 lines

This module establishes the foundational first-order subdifferential calculus at infinity for lower semicontinuous functions in real inner product spaces:

1. **Lipschitz continuity at infinity (`VariationalAnalysis.IsLipschitzAtInfinity`)**: local Lipschitzness outside a bounded ball, vanishing of the singular subdifferential at infinity `horizonSubdiffAtInfinity (fun x ↦ (f x : EReal)) = {0}`, nonemptiness and norm compactness of `limitingSubdiffAtInfinity (fun x ↦ (f x : EReal))` in finite dimensions, and preservation under finite pointwise maxima.
2. **Sum rules at infinity**:
- `limitingSubdiffAtInfinity_sum_ereal_subset` and `horizonSubdiffAtInfinity_sum_ereal_subset` under the singular qualification condition at infinity, together with automatic qualification when all but one summand are Lipschitz at infinity;
- `limitingSubdiffAtInfinity_add_subset` and `horizonSubdiffAtInfinity_add_subset` for binary sums.

**Main declarations**

- `VariationalAnalysis.IsLipschitzAtInfinity.isLocallyLipschitzAt_of_norm_gt`, `VariationalAnalysis.horizonSubdiffAtInfinity_coe_eq_singleton_zero_of_isLipschitzAtInfinity`, `VariationalAnalysis.limitingSubdiffAtInfinity_coe_subset_closedBall_of_isLipschitzAtInfinity`, `VariationalAnalysis.nonempty_limitingSubdiffAtInfinity_coe_of_isLipschitzAtInfinity`, `VariationalAnalysis.isCompact_limitingSubdiffAtInfinity_coe_of_isLipschitzAtInfinity`, `VariationalAnalysis.isLipschitzAtInfinity_finset_sup'`.
- `VariationalAnalysis.limitingSubdiffAtInfinity_sum_ereal_subset`, `VariationalAnalysis.horizonSubdiffAtInfinity_sum_ereal_subset`, `VariationalAnalysis.limitingSubdiffAtInfinity_add_subset`, `VariationalAnalysis.horizonSubdiffAtInfinity_add_subset`, `VariationalAnalysis.singularQualificationAtInfinity_of_isLipschitzAtInfinity`.
- Non-vacuity witness `VariationalAnalysis.exists_nonempty_compact_limitingSubdiffAtInfinity`.

**Sources**: [Kim, Nguyen & Pham 2025](https://doi.org/10.1007/s10107-024-02187-9), *Subdifferentials at infinity and applications in optimization*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Inner Tangent Cones and Inner Second-Order Tangent Sets

`PaperLib.Optimization.VariationalAnalysis.InnerTangentCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InnerTangentCone.lean) · 41 public theorems · 4 definitions · 899 lines

This module develops the first-order inner (adjacent / derivable) tangent cone and the inner second-order tangent set (Bonnans–Shapiro Definition 3.28) in real seminormed vector spaces:

1. **Inner tangent cone (`VariationalAnalysis.innerTangentCone`)**: defined as `{h | x ∈ closure S ∧ Tendsto (fun t ↦ Metric.infDist (x + t • h) S / t) (𝓝[>] 0) (𝓝 0)}`, with the explicit `x ∈ closure S` guard against Mathlib's totalized `Metric.infDist _ ∅ = 0`. We establish monotonicity, closure invariance, translation invariance, positive homogeneity, closedness, curve criteria, continuous linear image inclusions, inclusion in `posTangentConeAt S x`, and equality with `posTangentConeAt S x` for convex sets at points of `S`.
2. **Inner second-order tangent set (`VariationalAnalysis.innerSecondOrderTangentSet`)**: defined as `{w | x ∈ closure S ∧ Tendsto (fun t ↦ Metric.infDist (x + t • h + (t ^ 2 / 2) • w) S / t ^ 2) (𝓝[>] 0) (𝓝 0)}`. We prove monotonicity, closure invariance, translation invariance, closedness, quadratic scaling under nonnegative dilation of `h`, continuous linear image inclusions, convexity for convex sets, projection to `h ∈ innerTangentCone S x`, second-order curve criteria, and quantitative $o(t^2)$ approximation witnesses inside `S`.
3. **Nontrivial witnesses**: positive and negative first- and second-order membership on the parabola `{(x, y) | y = x ^ 2}` in `EuclideanSpace ℝ (Fin 2)` at `0`, and strict separation `innerTangentCone ⊂ posTangentConeAt` on `{0} ∪ {1 / 2 ^ n | n : ℕ}` in `ℝ`.

**Main declarations**

- `VariationalAnalysis.innerTangentCone`, `VariationalAnalysis.innerTangentCone_def`, `VariationalAnalysis.mem_innerTangentCone_iff`, `VariationalAnalysis.mem_closure_of_mem_innerTangentCone`, `VariationalAnalysis.zero_mem_innerTangentCone_iff`, `VariationalAnalysis.innerTangentCone_empty`, `VariationalAnalysis.innerTangentCone_of_notMem_closure`, `VariationalAnalysis.innerTangentCone_mono`, `VariationalAnalysis.innerTangentCone_closure`, `VariationalAnalysis.innerTangentCone_translate`, `VariationalAnalysis.smul_mem_innerTangentCone`, `VariationalAnalysis.innerTangentCone_subset_posTangentConeAt`, `VariationalAnalysis.isClosed_innerTangentCone`, `VariationalAnalysis.mem_innerTangentCone_of_curve`, `VariationalAnalysis.image_innerTangentCone_subset`, `VariationalAnalysis.innerTangentCone_eq_posTangentConeAt_of_convex`.
- `VariationalAnalysis.innerSecondOrderTangentSet`, `VariationalAnalysis.innerSecondOrderTangentSet_def`, `VariationalAnalysis.mem_innerSecondOrderTangentSet_iff`, `VariationalAnalysis.mem_closure_of_mem_innerSecondOrderTangentSet`, `VariationalAnalysis.innerSecondOrderTangentSet_empty`, `VariationalAnalysis.innerSecondOrderTangentSet_of_notMem_closure`, `VariationalAnalysis.innerSecondOrderTangentSet_mono`, `VariationalAnalysis.innerSecondOrderTangentSet_closure`, `VariationalAnalysis.innerSecondOrderTangentSet_translate`, `VariationalAnalysis.mem_innerTangentCone_of_mem_innerSecondOrderTangentSet`, `VariationalAnalysis.isClosed_innerSecondOrderTangentSet`, `VariationalAnalysis.smul_sq_mem_innerSecondOrderTangentSet_smul`, `VariationalAnalysis.mem_innerSecondOrderTangentSet_of_curve`, `VariationalAnalysis.eventually_exists_mem_dist_lt_of_mem_innerSecondOrderTangentSet`, `VariationalAnalysis.eventually_exists_mem_norm_sub_le_of_mem_innerSecondOrderTangentSet`, `VariationalAnalysis.image_innerSecondOrderTangentSet_subset`, `VariationalAnalysis.convex_innerSecondOrderTangentSet_of_convex`.
- `VariationalAnalysis.parabolaSet`, `VariationalAnalysis.dyadicZeroSet`, and concrete witness theorems in `ℝ` and `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Interior Displacement Cones, Interior Graphical Derivatives, and Infimum-EDist Limits

`PaperLib.Optimization.VariationalAnalysis.InteriorDisplacementCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/InteriorDisplacementCone.lean) · 32 public theorems · 2 definitions · 678 lines

First-order interior displacement (hypertangent / Dubovitskii–Milyutin) cones and interior graphical derivatives of set-valued maps in real topological and seminormed vector spaces:

1. **Interior displacement cone (`VariationalAnalysis.interiorDisplacementCone`)**: defined as `{v | ∃ U ∈ 𝓝 v, ∃ δ > (0 : ℝ), ∀ v' ∈ U, ∀ t ∈ Set.Ioo (0 : ℝ) δ, x₀ + t • v' ∈ Ω}`. We establish the seminormed metric-ball characterization, openness, empty/universe formulas, monotonicity, finite intersection distributivity, translation invariance, positive scalar homogeneity, origin membership equivalence `0 ∈ interiorDisplacementCone Ω x₀ ↔ x₀ ∈ interior Ω`, inclusion into `interior (posTangentConeAt Ω x₀)` and `posTangentConeAt Ω x₀`, complement duality `interiorDisplacementCone Ω x₀ = (posTangentConeAt Ωᶜ x₀)ᶜ`, and convex radial-interior membership.
2. **Interior graphical derivative (`VariationalAnalysis.interiorGraphicalDeriv`)**: defined via the graph of `F : X → Set Y` by `{v | (u, v) ∈ interiorDisplacementCone (SetValuedMap.graph F) (x₀, y₀)}`, with graph identification, openness of values, inclusion in `graphicalDeriv F x₀ y₀ u`, and positive homogeneity.
3. **Extended-real infimum-distance (`Metric.infEDist`) characterizations**: exact `Filter.liminf` characterization of `v ∈ graphicalDeriv F x₀ y₀ u` and vanishing-limit characterization `Tendsto ... (𝓝 u ×ˢ 𝓝[>] 0) (𝓝 0)` for `v ∈ interiorGraphicalDeriv F x₀ y₀ u` using `Metric.infEDist` in `ℝ≥0∞` (avoiding `Metric.infDist _ ∅ = 0`).
4. **Nontrivial witnesses on `ℝ`**: exact computation of `interiorDisplacementCone (Set.Ici 0) 0 = Set.Ioi 0` (strictly contained in `posTangentConeAt (Set.Ici 0) 0 = Set.Ici 0`) and `interiorGraphicalDeriv Set.Ici 0 0 u = Set.Ioi u` (strictly contained in `graphicalDeriv Set.Ici 0 0 u = Set.Ici u`).

**Main declarations**

- `VariationalAnalysis.interiorDisplacementCone`, `VariationalAnalysis.interiorDisplacementCone_def`, `VariationalAnalysis.mem_interiorDisplacementCone_iff`, `VariationalAnalysis.mem_interiorDisplacementCone_iff_ball`, `VariationalAnalysis.isOpen_interiorDisplacementCone`, `VariationalAnalysis.interiorDisplacementCone_empty`, `VariationalAnalysis.interiorDisplacementCone_univ`, `VariationalAnalysis.interiorDisplacementCone_mono`, `VariationalAnalysis.interiorDisplacementCone_inter`, `VariationalAnalysis.interiorDisplacementCone_translate`, `VariationalAnalysis.smul_mem_interiorDisplacementCone`, `VariationalAnalysis.zero_mem_interiorDisplacementCone_iff`, `VariationalAnalysis.mem_closure_of_mem_interiorDisplacementCone`, `VariationalAnalysis.interiorDisplacementCone_subset_posTangentConeAt`, `VariationalAnalysis.interiorDisplacementCone_subset_interior_posTangentConeAt`, `VariationalAnalysis.interiorDisplacementCone_eq_compl_posTangentConeAt_compl`, `VariationalAnalysis.sub_mem_interiorDisplacementCone_of_convex`, `VariationalAnalysis.mem_interiorDisplacementCone_of_sub_mem_interior`, `VariationalAnalysis.exists_pos_add_smul_mem_interior_of_mem_interiorDisplacementCone`, `VariationalAnalysis.mem_interiorDisplacementCone_iff_exists_pos_mem_interior_of_convex`.
- `VariationalAnalysis.interiorGraphicalDeriv`, `VariationalAnalysis.interiorGraphicalDeriv_def`, `VariationalAnalysis.mem_interiorGraphicalDeriv_iff`, `VariationalAnalysis.graph_interiorGraphicalDeriv`, `VariationalAnalysis.isOpen_interiorGraphicalDeriv`, `VariationalAnalysis.interiorGraphicalDeriv_subset_graphicalDeriv`, `VariationalAnalysis.smul_mem_interiorGraphicalDeriv`.
- `VariationalAnalysis.mem_graphicalDeriv_iff_liminf_infEDist_eq_zero`, `VariationalAnalysis.tendsto_infEDist_div_of_mem_interiorGraphicalDeriv`.
- `VariationalAnalysis.interiorDisplacementCone_Ici_zero`, `VariationalAnalysis.posTangentConeAt_Ici_zero`, `VariationalAnalysis.interiorDisplacementCone_Ici_zero_ssubset_posTangentConeAt`, `VariationalAnalysis.interiorGraphicalDeriv_Ici_zero`, `VariationalAnalysis.interiorGraphicalDeriv_Ici_zero_ssubset_graphicalDeriv`.

**Sources**: [Dubovitskii & Milyutin 1965](https://doi.org/10.1016/0041-5553(65)90148-5), *Extremum problems in the presence of restrictions*; [Ioffe & Tihomirov 1979](https://doi.org/10.1016/s0168-2024(09)x7002-5), *Theory of Extremal Problems*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Penot 2012](https://doi.org/10.1007/978-1-4614-4538-8), *Calculus Without Derivatives*; [Schirotzek 2007](https://doi.org/10.1007/978-3-540-71333-3), *Nonsmooth Analysis*


### Normal Cone Polarity, Intersection Rules, and Affine Fibers

`PaperLib.Optimization.VariationalAnalysis.IntersectionRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/IntersectionRule.lean) · 38 public theorems · 0 definitions · 1,173 lines

This module develops conic polarity in real inner product spaces (building on `Optimization.polarCone`), Bouligand–Fréchet tangent-normal duality, finite union and affine-fiber normal cone formulas, and the finite-dimensional Mordukhovich / Rockafellar–Wets normal cone intersection rule:

1. **Polar cone calculus and closed cone sums**: elementary identities (`polarCone_empty`, `polarCone_singleton_zero`, `polarCone_univ`), union and Minkowski-sum polarity, subspace orthogonal-complement identity `polarCone_submodule`, intersection polarity `polarCone_inter_eq_closure_add`, finite-dimensional closedness of positively homogeneous cone sums under `C₁ ∩ -C₂ ⊆ {0}`, and unconditional subspace orthogonal intersection formulas.
2. **Bouligand–Fréchet polarity and finite unions**: forward contingent polarity in arbitrary real inner product spaces, exact finite-dimensional polarity `innerFrechetNormalCone_eq_optimizationPolarCone_posTangentConeAt`, and finite-indexed union formulas for `posTangentConeAt` and `innerFrechetNormalCone`.
3. **Translation invariance and affine fiber cones**: translation invariance of primal Fréchet and limiting normal cones, and exact tangent, Fréchet normal, and limiting normal cones (plus normal regularity) of affine fibers `{y | A y = b}` for continuous linear maps and finite-dimensional linear maps (including identification with `LinearMap.range (LinearMap.adjoint A)`).
4. **Normal cone intersection rule**: Hilbert-space Riesz characterization of `IsNormallyRegularAt`, unconditional Fréchet normal sum inclusion `innerFrechetNormalCone_add_subset_inter`, the finite-dimensional intersection rule `innerLimitingNormalCone_inter_subset_add` under `innerLimitingNormalCone S₁ x ∩ -innerLimitingNormalCone S₂ x ⊆ {0}`, and exact intersection and normal-regularity corollaries under normal regularity.
5. **Sharpness and non-vacuity witnesses**: 3D closed convex cones with non-closed polar sum, a 2D parabola-epigraph vs half-plane failure when the qualification condition fails, and a 2D curved non-polyhedral positive witness satisfying all hypotheses.

**Main declarations**

- `VariationalAnalysis.polarCone_empty`, `VariationalAnalysis.polarCone_singleton_zero`, `VariationalAnalysis.polarCone_univ`, `VariationalAnalysis.polarCone_union`, `VariationalAnalysis.polarCone_biUnion`, `VariationalAnalysis.polarCone_add`, `VariationalAnalysis.polarCone_submodule`, `VariationalAnalysis.polarCone_inter_eq_closure_add`, `VariationalAnalysis.isClosed_add_of_isClosed_cone_of_inter_neg_subset_zero`, `VariationalAnalysis.polarCone_inter_eq_add_of_inter_neg_subset_zero`, `VariationalAnalysis.orthogonal_inf_eq_sup`, `VariationalAnalysis.polarCone_inter_submodule_eq_add`.
- `VariationalAnalysis.innerFrechetNormalCone_subset_optimizationPolarCone_posTangentConeAt`, `VariationalAnalysis.innerFrechetNormalCone_eq_optimizationPolarCone_posTangentConeAt`, `VariationalAnalysis.posTangentConeAt_biUnion_finset`, `VariationalAnalysis.innerFrechetNormalCone_biUnion_finset`, `VariationalAnalysis.innerFrechetNormalCone_union`.
- `VariationalAnalysis.innerLimitingNormalCone_translate`, `VariationalAnalysis.posTangentConeAt_setOf_clm_eq`, `VariationalAnalysis.innerFrechetNormalCone_setOf_clm_eq`, `VariationalAnalysis.innerLimitingNormalCone_setOf_clm_eq`, `VariationalAnalysis.isNormallyRegularAt_setOf_clm_eq`, `VariationalAnalysis.posTangentConeAt_setOf_linearMap_eq`, `VariationalAnalysis.innerFrechetNormalCone_setOf_linearMap_eq_ker_orthogonal`, `VariationalAnalysis.innerFrechetNormalCone_setOf_linearMap_eq_range_adjoint`, `VariationalAnalysis.innerLimitingNormalCone_setOf_linearMap_eq_ker_orthogonal`, `VariationalAnalysis.innerLimitingNormalCone_setOf_linearMap_eq_range_adjoint`, `VariationalAnalysis.isNormallyRegularAt_setOf_linearMap_eq`.
- `VariationalAnalysis.isNormallyRegularAt_iff_innerLimitingNormalCone_eq`, `VariationalAnalysis.innerFrechetNormalCone_add_subset_inter`, `VariationalAnalysis.innerLimitingNormalCone_inter_subset_add`, `VariationalAnalysis.isNormallyRegularAt_inter_of_inter_neg_subset_zero`, `VariationalAnalysis.innerLimitingNormalCone_inter_eq_add_of_isNormallyRegularAt`, `VariationalAnalysis.innerFrechetNormalCone_inter_eq_add_of_isNormallyRegularAt`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Bauschke, Luke, Phan & Wang 2013](https://doi.org/10.1007/s11228-013-0239-2), *Restricted Normal Cones and the Method of Alternating Projections: Theory*


### Coercivity, Supercoercivity, and Legendre Functions

`PaperLib.Optimization.VariationalAnalysis.LegendreCoercivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LegendreCoercivity.lean) · 56 public theorems · 5 definitions · 943 lines

Coercive and supercoercive extended-real functionals, weak-compactness attainment of minimizers, Baire-category local boundedness and subdifferentiability on the interior of the effective domain of $\Gamma_0(H)$ functions, finite-dimensional characterizations of supercoercivity via the Fenchel conjugate and surjectivity of $\partial f$, and the Hilbert-space and finite-dimensional theory of essentially smooth, essentially strictly convex, and Legendre functions.

**Main declarations**

- Coercivity & supercoercivity: `IsCoercive`, `isCoercive_iff_forall_exists`, `InGamma0.exists_isMinOn_of_isCoercive`, `IsSupercoercive`, `isSupercoercive_iff_tendsto_div`, `IsSupercoercive.isCoercive`, `InGamma0.fenchelConjugate_ne_top_of_isSupercoercive`, `InGamma0.fenchelConjugate_ne_top_iff_operatorRange_subdifferential_eq_univ`, `InGamma0.isSupercoercive_iff_fenchelConjugate_ne_top`, `InGamma0.isSupercoercive_tfae`.
- Interior subdifferentiability & Legendre functions: `InGamma0.interior_effDom_subset_effectiveDomain_subdifferential`, `IsEssentiallySmooth`, `IsEssentiallyStrictlyConvex`, `IsLegendre`, `isEssentiallyStrictlyConvex_iff_isEssentiallySmooth_fenchelConjugate`, `InGamma0.isEssentiallySmooth_iff_isEssentiallyStrictlyConvex_fenchelConjugate`, `InGamma0.isLegendre_fenchelConjugate_iff`, `isSetStrictlyMonotone_subdifferential_iff_isDisjointlyInjective`, `InGamma0.isSetStrictlyMonotone_subdifferential_iff_forall_strictConvexOn`, `InGamma0.isEssentiallySmooth_iff_isAtMostSingleValued_subdifferential`, `InGamma0.isEssentiallyStrictlyConvex_iff_isSetStrictlyMonotone_subdifferential`, `InGamma0.isEssentiallyStrictlyConvex_tfae`.
- Nontrivial separation witnesses: `isSupercoercive_halfNormSq`, `isCoercive_halfNormSq`, `isEssentiallySmooth_halfNormSq`, `isEssentiallyStrictlyConvex_halfNormSq`, `isLegendre_halfNormSq`, `inGamma0_const_zero`, `fenchelConjugate_const_zero`, `subdifferential_const_zero`, `isEssentiallySmooth_const_zero`, `not_isCoercive_const_zero`, `not_isSupercoercive_const_zero`, `not_isEssentiallyStrictlyConvex_const_zero`, `not_isLegendre_const_zero`, `inGamma0_charIndicator_singleton_zero`, `fenchelConjugate_charIndicator_singleton_zero`, `isSupercoercive_charIndicator_singleton_zero`, `isCoercive_charIndicator_singleton_zero`, `isEssentiallyStrictlyConvex_charIndicator_singleton_zero`, `not_isEssentiallySmooth_charIndicator_singleton_zero`, `not_isLegendre_charIndicator_singleton_zero`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Rockafellar 1967](https://doi.org/10.4153/cjm-1967-012-4), *Conjugates and Legendre Transforms of Convex Functions*; [Bauschke & Borwein 1997](https://doi.org/10.68381/jca04002), *Legendre Functions and the Method of Random Bregman Projections*


### Difference-of-Convex Half-Quadratic Legendre–Fenchel Regularizers

`PaperLib.Optimization.VariationalAnalysis.LegendreRegularizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LegendreRegularizer.lean) · 29 public theorems · 3 definitions · 588 lines

This module develops the one-dimensional half-quadratic / difference-of-convex (DC) Legendre–Fenchel duality connecting a thresholded loss $\varphi : \mathbb{R} \to \mathbb{R}$ with convex half-quadratic residual $g(x) = \frac{1}{2} x^2 - \varphi(x)$ to the generated regularizer \[ R_\lambda(y) = \sup_{x \in \mathbb{R}} \left\{ \frac{\varphi(x)}{\lambda} - \frac{(x - y)^2}{2\lambda} \right\} \qquad (\lambda > 0) \] under standard Lean axioms. In particular, $\lambda R_\lambda(y) + \frac{1}{2} y^2 = g^\star(y)$ is the Legendre–Fenchel conjugate of $g$, so even when $R_\lambda$ itself is nonconvex, the Moreau envelope objective $y \mapsto \frac{1}{2}(x - y)^2 + \lambda R_\lambda(y)$ is globally convex on $\mathbb{R}$, attains the exact infimal value $\varphi(x)$, and admits $P(x) = g'(x)$ as its unique global minimizer.

**Main declarations**

- **Definitions**: `Optimization.halfQuadResidual`, `Optimization.legendreReg`, `Optimization.legendreRegReal`, together with `_def` and `@[simp, grind =]` `_apply` APIs.
- **Conjugate bridge and finiteness**: `Optimization.le_legendreReg`, `Optimization.mul_legendreReg_add_eq_fenchelConjugate`, `Optimization.legendreReg_ne_bot`, `Optimization.legendreReg_ne_top_of_bddAbove`, `Optimization.coe_legendreRegReal_eq`, `Optimization.coe_legendreRegReal_eq_of_le`.
- **Moreau–Fenchel duality and unique proximal optimality**: `Optimization.differentiable_halfQuadResidual`, `Optimization.deriv_halfQuadResidual_eq`, `Optimization.le_moreau_obj_legendreReg`, `Optimization.legendreReg_deriv_eq`, `Optimization.legendreRegReal_deriv_eq`, `Optimization.moreau_obj_legendreReg_deriv_eq`, `Optimization.moreau_env_legendreReg_eq`, `Optimization.isMinOn_moreau_obj_legendreReg_iff`, `Optimization.le_moreau_obj_legendreRegReal`, `Optimization.moreau_env_legendreRegReal_eq`, `Optimization.isMinOn_moreau_obj_legendreRegReal_iff`, `Optimization.convexOn_moreau_obj_legendreRegReal`.
- **Structural properties of the proximity operator $P = (\frac{1}{2}(\cdot)^2 - \varphi)'$**: `Optimization.monotone_deriv_halfQuadResidual`, `Optimization.deriv_halfQuadResidual_neg`, `Optimization.deriv_halfQuadResidual_zero`, `Optimization.deriv_halfQuadResidual_nonneg`, `Optimization.deriv_halfQuadResidual_eq_zero_of_eq_half_sq`, `Optimization.sub_deriv_halfQuadResidual_lt_of_strictConcaveOn`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Nikolova & Ng 2005](https://doi.org/10.1137/030600862), *Analysis of Half-Quadratic Minimization Methods for Signal and Image Recovery*; [Geman & Reynolds 1992](https://doi.org/10.1109/34.120331), *Constrained restoration and the recovery of discontinuities*; [Geman & Yang 1995](https://doi.org/10.1109/83.392335), *Nonlinear image recovery with half-quadratic regularization*; [Le Thi & Pham Dinh 2005](https://doi.org/10.1007/s10479-004-5022-1), *The DC (Difference of Convex Functions) Programming and DCA Revisited with DC Models of Real World Nonconvex Optimization Problems*


### Finite-Dimensional Limiting Maximum Rule and Calculus Witnesses

`PaperLib.Optimization.VariationalAnalysis.LimitingCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LimitingCalculus.lean) · 7 public theorems · 0 definitions · 829 lines

Finite-dimensional Mordukhovich limiting calculus in real Hilbert spaces, extending `LimitingCoincidence` and `LimitingSumRule` with:

1. **Finite pointwise maximum rule**: local Lipschitz persistence (`isLocallyLipschitzAt_sup'`) and active-simplex limiting subdifferential inclusions for `Finset.univ.sup'` on real and locally finite locally Lipschitz extended-real families.
2. **Non-vacuity and sharpness witnesses**: positive `[Nontrivial]` witnesses for the constrained indicator sum rule and the pointwise maximum rule, plus a counterexample showing failure of the sum rule without local Lipschitz continuity.

**Main declarations**

- `VariationalAnalysis.isLocallyLipschitzAt_sup'`, `VariationalAnalysis.innerLimitingSubdiff_sup'_subset`, `VariationalAnalysis.limitingSubdiff_sup'_subset`, `VariationalAnalysis.innerLimitingSubdiff_sup'_ereal_subset`.
- `VariationalAnalysis.exists_nontrivial_limiting_sum_rule`, `VariationalAnalysis.exists_nontrivial_limiting_max_rule`, `VariationalAnalysis.exists_nontrivial_not_limiting_sum_rule_of_not_lipschitz`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*


### Finite-Dimensional Limiting Coincidence, Scaling, Norm, and Convex Calculus

`PaperLib.Optimization.VariationalAnalysis.LimitingCoincidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LimitingCoincidence.lean) · 15 public theorems · 0 definitions · 767 lines

Finite-dimensional Mordukhovich limiting calculus in real Hilbert spaces:

1. **Coincidence of analytic $\varepsilon$-limiting and Fréchet-limiting constructions**: hyperboloid perturbation of $\varepsilon$-normals and analytic $\varepsilon$-subgradients, equality `mordukhovichNormalCone S xBar = limitingNormalCone S xBar` on locally closed sets, equality `mordukhovichSubdiff f xBar = limitingSubdiff f xBar` at locally lower semicontinuous points, and the `WithLp 2` epigraphical normal-cone identification.
2. **Locality and characteristic indicators**: invariance of `innerLimitingSubdiff` under local eventual equality and lower semicontinuity of characteristic indicators.
3. **Nonnegative scaling, norm subdifferential, and convex coincidence**: nonemptiness and exact nonnegative scaling for locally Lipschitz functions, exact formula `innerLimitingSubdiff (fun z ↦ (‖z - xBar‖ : EReal)) xBar = Metric.closedBall 0 1`, and convex coincidence for `innerLimitingSubdiff`.

**Main declarations**

- `VariationalAnalysis.exists_innerFrechetNormalCone_of_epsNormalSet`, `VariationalAnalysis.exists_innerFrechetSubdiff_of_analyticEpsSubdiff_real`, `VariationalAnalysis.mordukhovichNormalCone_eq_limitingNormalCone_of_isLocallyClosed`, `VariationalAnalysis.mem_limitingNormalCone_iff_exists_eps_pos`, `VariationalAnalysis.mem_innerLimitingNormalCone_iff_exists_eps_pos`, `VariationalAnalysis.mordukhovichSubdiff_eq_limitingSubdiff_of_isLocallyLowerSemicontinuousAt`, `VariationalAnalysis.mem_innerLimitingSubdiff_iff_prodLp_mem_innerLimitingNormalCone_epigraph`.
- `VariationalAnalysis.innerLimitingSubdiff_congr_nhds`, `VariationalAnalysis.isClosed_lowerSemicontinuous_charIndicator`, `VariationalAnalysis.isLocallyLowerSemicontinuousAt_charIndicator`.
- `VariationalAnalysis.nonempty_innerLimitingSubdiff_of_isLocallyLipschitzAt`, `VariationalAnalysis.innerLimitingSubdiff_smul_of_pos`, `VariationalAnalysis.innerLimitingSubdiff_smul_of_nonneg`, `VariationalAnalysis.innerLimitingSubdiff_norm_sub_self_eq_closedBall`, `VariationalAnalysis.innerLimitingSubdiff_coe_eq_subdifferential_of_convexOn`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich 1994](https://doi.org/10.1006/jmaa.1994.1144), *Generalized Differential Calculus for Nonsmooth and Set-Valued Mappings*; [Kruger 2003](https://doi.org/10.1023/a:1023673105317), *On Fréchet Subdifferentials*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Limiting Subdifferentials and the Subdifferential Kurdyka–Łojasiewicz Property

`PaperLib.Optimization.VariationalAnalysis.LimitingSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LimitingSubdiff.lean) · 38 public theorems · 4 definitions · 1,001 lines

This module develops the Mordukhovich (limiting) subdifferential `VariationalAnalysis.limitingSubdiff` of extended-real functionals on real normed spaces, its calculus rules, and the subdifferential Kurdyka–Łojasiewicz (`KL`) inequality together with the Bolte–Sabach–Teboulle uniformized KL lemma:

1. **Limiting subdifferential and graph closedness**: `limitingSubdiff`, Fréchet inclusion, extended-real finiteness guards, sequential graph closure (`mem_limitingSubdiff_of_tendsto`), and norm-closedness (`isClosed_limitingSubdiff`).
2. **Optimality and calculus rules**: unconstrained and local-minimum Fermat rules, exact `C¹` smooth perturbation invariance, smooth singleton collapse, binary and finite-product separable sum rules, linear-homeomorphism pullback exactness, and characteristic-indicator identification with Fréchet and limiting normal cones.
3. **Subdifferential Kurdyka–Łojasiewicz property**: `SatisfiesSubdiffKLOn`, `HasLocalSubdiffKLAt`, `IsSubdiffKLFun`, the uniformized KL lemma on compact constant-level sets (`exists_uniform_subdiffKL_of_isCompact`), linear-homeomorphism invariance, and `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `VariationalAnalysis.limitingSubdiff`, `VariationalAnalysis.frechetSubdiff_subset_limitingSubdiff`, `VariationalAnalysis.mem_limitingSubdiff_of_tendsto`, `VariationalAnalysis.isClosed_limitingSubdiff`.
- `VariationalAnalysis.zero_mem_limitingSubdiff_of_isLocalMin`, `VariationalAnalysis.zero_mem_limitingSubdiff_of_isMinOn`, `VariationalAnalysis.mem_limitingSubdiff_add_coe_iff_of_hasFDerivAt`, `VariationalAnalysis.mem_limitingSubdiff_add_coe_iff_of_contDiffAt`, `VariationalAnalysis.limitingSubdiff_coe_eq_singleton_of_contDiffAt`.
- `VariationalAnalysis.mem_frechetSubdiff_add_prod`, `VariationalAnalysis.mem_limitingSubdiff_add_prod`, `VariationalAnalysis.mem_frechetSubdiff_sum_pi`, `VariationalAnalysis.mem_limitingSubdiff_sum_pi`, `VariationalAnalysis.mem_frechetSubdiff_comp_continuousLinearEquiv`, `VariationalAnalysis.mem_limitingSubdiff_comp_continuousLinearEquiv`, `VariationalAnalysis.mem_frechetSubdiff_charIndicator_iff_mem_frechetNormalCone`, `VariationalAnalysis.mem_limitingSubdiff_charIndicator_iff_mem_limitingNormalCone`.
- `VariationalAnalysis.SatisfiesSubdiffKLOn`, `VariationalAnalysis.HasLocalSubdiffKLAt`, `VariationalAnalysis.IsSubdiffKLFun`, `VariationalAnalysis.exists_uniform_subdiffKL_of_isCompact`, `VariationalAnalysis.hasLocalSubdiffKLAt_comp_continuousLinearEquiv`, `VariationalAnalysis.isSubdiffKLFun_comp_continuousLinearEquiv`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Lojasiewicz Inequality*; [Mordukhovich 1976](https://doi.org/10.1016/0021-8928(76)90136-2), *Maximum principle in the problem of time optimal response with nonsmooth constraints*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Bolte, Sabach & Teboulle 2013](https://doi.org/10.1007/s10107-013-0701-9), *Proximal alternating linearized minimization for nonconvex and nonsmooth problems*


### Finite-Dimensional Limiting Sum Rules and Constrained Fermat Optimality

`PaperLib.Optimization.VariationalAnalysis.LimitingSumRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LimitingSumRule.lean) · 7 public theorems · 0 definitions · 714 lines

Extended-real and real finite-dimensional Mordukhovich limiting subdifferential sum rules and constrained local optimality in real Hilbert spaces, extending `LimitingCoincidence` and `Coderivative`:

1. **Binary extended-real plus locally Lipschitz sum rule**: `innerLimitingSubdiff` and `limitingSubdiff` inclusions for `f₁ + g₂` when `f₁` is locally lower semicontinuous at `xBar` (or globally lower semicontinuous avoiding `⊥` near `xBar`) and `g₂` is locally Lipschitz.
2. **Finite extended-real sum rule**: `innerLimitingSubdiff` and `limitingSubdiff` inclusions for finite sums `∑ l, f l` with one locally lower semicontinuous summand and all remaining summands locally Lipschitz near `xBar`.
3. **Constrained Fermat rule**: `0 ∈ innerLimitingSubdiff g xBar + innerLimitingNormalCone Ω xBar` at a local minimum `xBar ∈ Ω` of a locally Lipschitz function `g` on a locally closed set `Ω`.

**Main declarations**

- `VariationalAnalysis.innerLimitingSubdiff_add_coe_subset_of_isLocallyLowerSemicontinuousAt`, `VariationalAnalysis.innerLimitingSubdiff_add_coe_subset_of_lowerSemicontinuous`, `VariationalAnalysis.limitingSubdiff_add_coe_subset_of_isLocallyLowerSemicontinuousAt`, `VariationalAnalysis.innerLimitingSubdiff_sum_subset_of_isLocallyLipschitzAt`, `VariationalAnalysis.innerLimitingSubdiff_sum_ereal_subset`, `VariationalAnalysis.limitingSubdiff_sum_ereal_subset`.
- `VariationalAnalysis.zero_mem_innerLimitingSubdiff_add_innerLimitingNormalCone_of_isLocalMinOn`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*


### Local Kurdyka–Łojasiewicz Convergence Along a Convergent Subsequence

`PaperLib.Optimization.VariationalAnalysis.LocalKLConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LocalKLConvergence.lean) · 1 public theorems · 0 definitions · 313 lines

This module proves the local subsequence-limit version of the Attouch–Bolte–Svaiter finite-length convergence theorem for nonsmooth descent sequences on real Banach spaces:

1. **Local KL finite-length and full-sequence convergence**: `VariationalAnalysis.summable_norm_sub_and_tendsto_of_hasLocalSubdiffKLAt` shows that if a sequence `(z k)` on a real Banach space `E` satisfies (H1) sufficient decrease and (H2) relative subgradient error for a functional `φ : E → EReal` taking no `-∞` values, and admits a convergent subsequence `z ∘ σ → x_star` along which `(φ (z (σ j))).toReal → (φ x_star).toReal` with `φ x_star ≠ ⊤` and `HasLocalSubdiffKLAt φ x_star`, then `(z k)` has finite length `Summable (fun k ↦ ‖z (k + 1) - z k‖)`, converges globally to `x_star`, and satisfies `0 ∈ limitingSubdiff φ x_star`.

**Main declarations**

- `VariationalAnalysis.summable_norm_sub_and_tendsto_of_hasLocalSubdiffKLAt`.

**Sources**: [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Attouch, Bolte, Redont & Soubeyran 2010](https://doi.org/10.1287/moor.1100.0449), *Proximal Alternating Minimization and Projection Methods for Nonconvex Problems: An Approach Based on the Kurdyka-Lojasiewicz Inequality*


### Local Kurdyka–Łojasiewicz Convergence Near Isolated Minima

`PaperLib.Optimization.VariationalAnalysis.LocalKLDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LocalKLDescent.lean) · 2 public theorems · 0 definitions · 430 lines

This module establishes the Attouch–Bolte–Svaiter (2013, Theorem 2.12) local Kurdyka–Łojasiewicz (`KL`) finite-length trajectory convergence theorem for descent sequences satisfying a sufficient decrease inequality and a relative limiting-subdifferential error bound near an isolated local or global minimizer.

**Main declarations**

- `Optimization.tendsto_of_kl_descent_near_isolated_critical`, `Optimization.tendsto_of_kl_descent_near_isolated_globalMin`.

**Sources**: [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Attouch & Bolte 2007](https://doi.org/10.1007/s10107-007-0133-5), *On the convergence of the proximal algorithm for nonsmooth functions involving analytic features*; [Bolte, Sabach & Teboulle 2013](https://doi.org/10.1007/s10107-013-0701-9), *Proximal alternating linearized minimization for nonconvex and nonsmooth problems*


### Pointwise Local Openness, Reparametrization Transfer, and Multilinear Open Mapping

`PaperLib.Optimization.VariationalAnalysis.LocalOpenness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LocalOpenness.lean) · 49 public theorems · 2 definitions · 801 lines

This module develops pointwise and set-restricted local openness of maps between topological spaces in `namespace Optimization` (`Optimization.IsLocallyOpenAt`, `Optimization.IsLocallyOpenOn`), neighborhood and pseudo-metric characterizations, permanence under composition, finite products, and homeomorphisms, bidirectional transfer of local extrema under continuous and locally open reparametrizations (Levin, Kileel, and Boumal 2024), and the multilinear open mapping theorem (Balcerzak, Majchrzak, and Wachowicz 2016, Theorem 1.2) together with sharpness witnesses and finite-product and Hadamard-product openness corollaries over `ℝ`.

**Main declarations**

- `Optimization.IsLocallyOpenAt`, `Optimization.isLocallyOpenAt_def`, `Optimization.isLocallyOpenAt_iff`, `Optimization.IsLocallyOpenOn`, `Optimization.isLocallyOpenOn_def`, `Optimization.isLocallyOpenOn_iff`, `Optimization.isLocallyOpenAt_iff_nhds_le`, `Optimization.IsLocallyOpenAt.image_mem_nhds`, `Optimization.IsLocallyOpenAt.map_nhds_eq`, `Optimization.isLocallyOpenAt_iff_ball`, `Optimization.isOpenMap_iff_forall_isLocallyOpenAt`, `Optimization.IsLocallyOpenAt.of_isOpenMap`, `Optimization.isLocallyOpenOn_univ_iff`, `Optimization.IsLocallyOpenOn.mono`: definitions, filter and metric-ball characterizations, and equivalence with global openness.
- `Optimization.IsLocallyOpenAt.id`, `Optimization.IsLocallyOpenOn.id`, `Optimization.IsLocallyOpenAt.comp`, `Optimization.IsLocallyOpenOn.comp`, `Optimization.IsLocallyOpenAt.prodMap`, `Optimization.IsLocallyOpenOn.prodMap`, `Optimization.IsLocallyOpenAt.pi`, `Optimization.isLocallyOpenAt_homeomorph`, `Optimization.isLocallyOpenAt_homeomorph_comp_left`, `Optimization.isLocallyOpenAt_homeomorph_comp_right`: structural permanence rules.
- `Optimization.IsLocallyOpenAt.isLocalMin`, `Optimization.IsLocallyOpenAt.isLocalMax`, `Optimization.IsLocallyOpenAt.isLocalExtr`, `Optimization.isLocalMin_comp_iff`, `Optimization.isLocalMax_comp_iff`, `Optimization.isLocalExtr_comp_iff`, `Optimization.isLocalMin_comp_of_continuousAt`, `Optimization.isLocalMin_of_comp_of_isLocallyOpenAt`, `Optimization.isLocalMin_comp_iff_of_continuousAt_of_isLocallyOpenAt`, `Optimization.isLocalMax_comp_of_continuousAt`, `Optimization.isLocalMax_of_comp_of_isLocallyOpenAt`, `Optimization.isLocalMax_comp_iff_of_continuousAt_of_isLocallyOpenAt`, `Optimization.isLocalExtr_comp_of_continuousAt`, `Optimization.isLocalExtr_of_comp_of_isLocallyOpenAt`, `Optimization.isLocalExtr_comp_iff_of_continuousAt_of_isLocallyOpenAt`: forward and backward transfer of local extrema across continuous and locally open reparametrizations.
- `MultilinearMap.isOpenMap_of_ne_zero`, `ContinuousMultilinearMap.isOpenMap_of_ne_zero`, `MultilinearMap.not_isOpenMap_zero`, `MultilinearMap.not_isOpenMap_fin_zero`, `ContinuousMultilinearMap.not_isOpenMap_zero`, `ContinuousMultilinearMap.not_isOpenMap_fin_zero`: global openness of nonzero finite-arity multilinear and continuous multilinear functionals on normed spaces over nontrivially normed fields, with zero-functional and empty-arity sharpness witnesses.
- `Optimization.isOpenMap_pi_prod_real`, `Optimization.isOpenMap_multilinear_prod_real`, `Optimization.isOpenMap_mul_real`, `Optimization.isLocallyOpenAt_mul_real`, `Optimization.isLocallyOpenAt_hadamard_pi`, `Optimization.isOpenMap_hadamard_pi`: global and local openness of finite products and coordinatewise Hadamard products over `ℝ`.

**Sources**: [Levin, Kileel & Boumal 2024](https://doi.org/10.1007/s10107-024-02058-3), *The effect of smooth parametrizations on nonconvex optimization landscapes*; [Balcerzak, Majchrzak & Wachowicz 2016](https://doi.org/10.1215/17358787-3599741), *On certain uniformly open multilinear mappings*


### Convex Limiting Subdifferentials, Projection Calculus, and the Łojasiewicz Exponent

`PaperLib.Optimization.VariationalAnalysis.LojasiewiczExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LojasiewiczExponent.lean) · 22 public theorems · 1 definitions · 702 lines

This module extends `PaperLib.Optimization.VariationalAnalysis.LimitingSubdiff` with five reusable components of nonsmooth variational analysis and Kurdyka–Łojasiewicz (`KL`) theory:

1. **`C¹` regularity of concave desingularizing functions**: every concave desingularizing function `ψ` on `[0, η)` automatically has continuous derivative on `(0, η)` (by antitonicity and Darboux's intermediate value property) and is therefore `C¹` on `(0, η)`.
2. **Convex limiting-subdifferential coincidence and Hilbert Riesz bridges**: for any extended-real functional with convex epigraph on a real normed space, `limitingSubdiff` agrees with the global convex subdifferential `TauCeti.subdifferential (evalPairing E)`; on a real Hilbert space, `InnerProductSpace.toDual` transports this to `TauCeti.subdifferential (innerₗ H)` and preserves distances to `0`, paired with a guarded characterization of `Metric.infDist 0 (limitingSubdiff φ x)`.
3. **Exact first-coordinate projection calculus**: exact `↔` formulas for `frechetSubdiff` and `limitingSubdiff` of `(x₁, x₂) ↦ φ₁ x₁` on `E₁ × E₂`, transported to `WithLp 2 (E₁ × E₂)` and combined with smooth `C¹` perturbations `w ↦ φ w.fst + q w`.
4. **Noncritical automatic KL and the subdifferential Łojasiewicz exponent**: every noncritical point (`0 ∉ limitingSubdiff φ x₀`, `φ x₀ ∈ ℝ`) automatically satisfies `HasLocalSubdiffKLAt` (with a linear profile) and `HasSubdiffLojasiewiczAt φ x₀ θ` for every `θ ∈ (0, 1)`; we define `HasSubdiffLojasiewiczAt`, establish its textbook power-law equivalences, exponent monotonicity, KL implication, and linear-homeomorphism invariance.
5. **Non-vacuity witnesses**: `x ↦ x ^ 2` at the critical point `0` satisfies `HasSubdiffLojasiewiczAt` with exponent `1 / 2`, whereas a functional with oscillating isolated local minima fails `HasSubdiffLojasiewiczAt` for every `θ : ℝ`.

**Main declarations**

- `VariationalAnalysis.continuousOn_deriv_of_isDesingularizingOn`, `VariationalAnalysis.contDiffOn_one_of_isDesingularizingOn`.
- `VariationalAnalysis.limitingSubdiff_eq_subdifferential_of_convex_epigraph`, `VariationalAnalysis.toDual_mem_subdifferential_evalPairing_iff`, `VariationalAnalysis.toDual_mem_limitingSubdiff_iff_mem_subdifferential`, `VariationalAnalysis.infDist_zero_limitingSubdiff_iff_forall_le`, `VariationalAnalysis.infDist_zero_image_toDual`.
- `VariationalAnalysis.mem_frechetSubdiff_comp_fst_iff`, `VariationalAnalysis.mem_limitingSubdiff_comp_fst_iff`, `VariationalAnalysis.mem_limitingSubdiff_withLp_fst_iff`, `VariationalAnalysis.mem_limitingSubdiff_withLp_fst_add_coe_iff`.
- `VariationalAnalysis.hasLocalSubdiffKLAt_of_zero_notMem_limitingSubdiff`, `VariationalAnalysis.HasSubdiffLojasiewiczAt`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_def`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_iff`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_iff_exists_mul_rpow`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_iff_exists_rpow_le_norm`, `VariationalAnalysis.HasSubdiffLojasiewiczAt.hasLocalSubdiffKLAt`, `VariationalAnalysis.HasSubdiffLojasiewiczAt.mono_exponent`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_of_zero_notMem_limitingSubdiff`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_comp_continuousLinearEquiv`.
- `VariationalAnalysis.exists_nontrivial_hasSubdiffLojasiewiczAt`, `VariationalAnalysis.exists_nontrivial_not_hasSubdiffLojasiewiczAt`.

**Sources**: [Attouch & Bolte 2007](https://doi.org/10.1007/s10107-007-0133-5), *On the convergence of the proximal algorithm for nonsmooth functions involving analytic features*; [Li & Pong 2017](https://doi.org/10.1007/s10208-017-9366-8), *Calculus of the Exponent of Kurdyka–Łojasiewicz Inequality and Its Applications to Linear Convergence of First-Order Methods*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*; [Bolte, Nguyen, Peypouquet & Suter 2016](https://doi.org/10.1007/s10107-016-1091-6), *From error bounds to the complexity of first-order descent methods for convex functions*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Fréchet Derivatives and Bouligand/Clarke Generalized Jacobians of the Lorentz Cone Projection

`PaperLib.Optimization.VariationalAnalysis.LorentzSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LorentzSubdiff.lean) · 45 public theorems · 6 definitions · 1,472 lines

This module develops the complete first-order nonsmooth differential calculus of the metric projection `P(z) = (ProperCone.euclideanLorentz d).proj z` on `EuclideanSpace ℝ (Fin (d + 1))`:

1. **Operator lift & spectral bounds (`lorentzProjJacobianCLM`)**: continuous linear operator representation `VariationalAnalysis.lorentzProjJacobianCLM ξ w` of `Matrix.lorentzProjJacobian ξ w`, self-adjointness, complement identity `1 - lorentzProjJacobianCLM (-ξ) (-w) = lorentzProjJacobianCLM ξ w`, and joint continuity in `(ξ, w)`.
2. **Exact differentiability locus and Moreau reflection**: `P` is strictly Fréchet differentiable on `interior K_d` (`fderiv = 1`), on `interior (-K_d)` (`fderiv = 0`), and on the exterior `(K_d ∪ -K_d)ᶜ` (`fderiv = lorentzProjJacobianCLM (z₀ / ‖z̄‖) (‖z̄‖⁻¹ • z̄)`), and is non-differentiable at `0`, on `K_d.boundaryPos`, and on `-K_d.boundaryPos`. Moreover `∂_B P(-y) = (1 - ·) '' ∂_B P(y)` and `∂_C P(-y) = (1 - ·) '' ∂_C P(y)`.
3. **Complete Bouligand Jacobian classification (`[HA05]` Prop 4.8, `[SU03]` Lemma 14)**: exact characterizations of `bouligandJacobian (euclideanLorentz d).proj z` across all six geometric regimes (`int(K_d)`, `int(-K_d)`, `(K_d ∪ -K_d)ᶜ`, `bd⁺(K_d)`, `bd⁺(-K_d)`, and `0`), uniformly for all `d : ℕ` (including `d = 0`).
4. **Clarke generalized Jacobian, `[0, 1]` spectrum, and negated cone subgradients**: every `V ∈ clarkeJacobian P z` is self-adjoint, positive semidefinite with `1 - V` positive semidefinite, and has eigenvalues in `[0, 1]` (`λ_max(V) ≤ 1`), together with the exact three-branch representation of `clarkeJacobian P (-g)` and canonical selection lemma.
5. **Concrete `Fin 1` (`d = 0`) and `Fin 3` (`d = 2`) witnesses**.

**Main declarations**

- `VariationalAnalysis.lorentzProjJacobianCLM`, `VariationalAnalysis.continuous_lorentzProjJacobianCLM`, `VariationalAnalysis.one_sub_lorentzProjJacobianCLM_neg`.
- `VariationalAnalysis.hasStrictFDerivAt_euclideanLorentz_proj_of_mem_interior`, `VariationalAnalysis.hasStrictFDerivAt_euclideanLorentz_proj_of_mem_interior_neg`, `VariationalAnalysis.hasStrictFDerivAt_euclideanLorentz_proj_of_mem_exterior`, `VariationalAnalysis.differentiableAt_euclideanLorentz_proj_iff`, `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_neg`, `VariationalAnalysis.clarkeJacobian_euclideanLorentz_proj_neg`.
- `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_of_mem_interior`, `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_of_mem_interior_neg`, `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_of_mem_exterior`, `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_of_mem_boundaryPos`, `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_of_neg_mem_boundaryPos`, `VariationalAnalysis.bouligandJacobian_euclideanLorentz_proj_zero`.
- `VariationalAnalysis.adjoint_eq_self_of_mem_clarkeJacobian_proj`, `VariationalAnalysis.posSemidef_euclideanCLMToMatrix_of_mem_clarkeJacobian_proj`, `VariationalAnalysis.posSemidef_one_sub_euclideanCLMToMatrix_of_mem_clarkeJacobian_proj`, `VariationalAnalysis.eigenvalues_mem_Icc_of_mem_clarkeJacobian_proj`, `VariationalAnalysis.clarkeJacobian_proj_neg_of_mem_interior`, `VariationalAnalysis.clarkeJacobian_proj_neg_of_mem_boundaryPos`, `VariationalAnalysis.clarkeJacobian_proj_neg_of_mem_exterior`, `VariationalAnalysis.mem_clarkeJacobian_proj_neg_canonical`.

**Sources**: [Alizadeh & Goldfarb 2003](https://doi.org/10.1007/s10107-002-0339-5), *Second-order cone programming*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Hayashi, Yamashita & Fukushima 2005](https://doi.org/10.1137/s1052623403421516), *A Combined Smoothing and Regularization Method for Monotone Second-Order Cone Complementarity Problems*; [Chen, Sun & Sun 2003](https://doi.org/10.1023/a:1022996819381), *Complementarity Functions and Numerical Experiments on Some Smoothing Newton Methods for Second-Order-Cone Complementarity Problems*; [Sun & Sun 2002](https://doi.org/10.1287/moor.27.1.150.342), *Semismooth Matrix-Valued Functions*; [Outrata & Sun 2008](https://doi.org/10.1007/s11228-008-0092-x), *On the Coderivative of the Projection Operator onto the Second-order Cone*


### Lyapunov Functions and Global Convergence of Union USC Fixed-Point Iterations

`PaperLib.Optimization.VariationalAnalysis.LyapunovIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/LyapunovIteration.lean) · 33 public theorems · 14 definitions · 999 lines

This module develops extended-real Lyapunov functions and global subsequential, extrapolated, full-sequence, component-identification, and $Q$-linear convergence theorems for union upper semicontinuous set-valued operators:

1. **Lyapunov functions and lower semicontinuity**: `SetValuedMap.IsLyapunovFun`, closed-domain lower semicontinuity `SetValuedMap.lowerSemicontinuous_of_isClosed_dom`, and compact-fiber strict-descent criteria `SetValuedMap.IsLyapunovFun.of_strict_descent`.
2. **Global subsequential and extrapolated convergence**: `SetValuedMap.IsFixedPtSeq`, `SetValuedMap.IsAccelFixedPtSeq`, `SetValuedMap.isAccelFixedPtSeq_cluster_mem_fixedPoints`, `SetValuedMap.isFixedPtSeq_cluster_mem_fixedPoints`, and finite-visit avoidance of closed sets disjoint from fixed points (`SetValuedMap.finite_mem_of_isClosed_disjoint_fixedPoints`).
3. **Global full-sequence and $Q$-linear convergence under calmness**: `SetValuedMap.tendsto_of_isFixedPtSeq_of_eq_singleton_of_isCalmAtWithin` and `SetValuedMap.tendsto_of_isFixedPtSeq_of_isCalmAtWithin`.
4. **Non-vacuity and sharpness witnesses**: quadratic contraction Lyapunov witness, failure without a Lyapunov function, failure of full convergence without single-valuedness (`oscMap`), and necessity of lower semicontinuity when the effective domain of $V$ is not closed.

**Main declarations**

- `SetValuedMap.IsLyapunovFun`, `SetValuedMap.lowerSemicontinuous_of_isClosed_dom`, `SetValuedMap.IsLyapunovFun.of_strict_descent`, `SetValuedMap.IsLyapunovFun.of_isUnionUsc_of_strict_descent`.
- `SetValuedMap.IsFixedPtSeq`, `SetValuedMap.IsAccelFixedPtSeq`, `SetValuedMap.isAccelFixedPtSeq_cluster_mem_fixedPoints_of_ne_top`, `SetValuedMap.isAccelFixedPtSeq_cluster_mem_fixedPoints`, `SetValuedMap.isFixedPtSeq_cluster_mem_fixedPoints`, `SetValuedMap.finite_mem_of_isClosed_disjoint_fixedPoints`.
- `SetValuedMap.tendsto_of_isFixedPtSeq_of_eq_singleton_of_isCalmAtWithin`, `SetValuedMap.tendsto_of_isFixedPtSeq_of_isCalmAtWithin`.
- `SetValuedMap.isLyapunovFun_sq_half_singleton`, `SetValuedMap.not_exists_isLyapunovFun_notFixedWitnessMap`, `SetValuedMap.oscMap`, `SetValuedMap.oscLyapunov`, `SetValuedMap.not_exists_tendsto_oscIter`, `SetValuedMap.not_forall_isFixedPtSeq_cluster_mem_fixedPoints_without_lsc`.

**Sources**: [Meyer 1976](https://doi.org/10.1016/s0022-0000(76)80021-9), *Sufficient conditions for the convergence of monotonic mathematical programming algorithms*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*


### Subdifferential Continuity, Partial Smoothness, and Active Manifold Identification

`PaperLib.Optimization.VariationalAnalysis.ManifoldIdentification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ManifoldIdentification.lean) · 53 public theorems · 3 definitions · 1,430 lines

Variational geometry of partly smooth functionals on finite-dimensional real inner product spaces and finite-step active manifold identification under nondegenerate subgradient convergence:

- **Subdifferential continuity (`IsSubdiffContinuousAtFor`, `IsSubdiffContinuousAt`)**: Rockafellar and Wets (2009, *Variational Analysis*, Definition 13.28), equivalence between finite-value and extended-real convergence, continuity and convex-function sufficient conditions (Poliquin & Rockafellar 1996, *Trans. Amer. Math. Soc.* 348(5), 1805–1838), and stability under $C^1$ and Lipschitz-gradient additive perturbations.
- **Embedded submanifold normal cones, local $C^k$ extension, and partial smoothness (`IsEmbeddedPartlySmoothAt`)**: open-neighborhood locality of Fréchet and limiting normal cones, identification of normal cones of a $C^r$ ($r \ge 1$) embedded submanifold with the orthogonal complement of `Manifold.submanifoldTangentSubspace`, equivalence between local ambient $C^k$ agreement and manifold $C^k$ smoothness along a smooth embedding, Lewis (2002, *SIAM J. Optim.* 13(3), 702–725, Definition 2.7), and $C^2$ perturbation stability (Lewis 2002, Corollary 4.7), complementing the submersion-based `VariationalAnalysis.IsPartlySmoothAt` in `PartlySmooth`.
- **Active manifold identification (`IsEmbeddedPartlySmoothAt.eventually_mem_of_isProxRegularAtFor`, `IsEmbeddedPartlySmoothAt.eventually_mem_of_isProxRegularAt`)**: Hare and Lewis (2004, *J. Convex Anal.* 11(2), 251–266, Theorem 5.3) proved under standard Lean axioms, with composite corollaries for `TauCeti.erealCompositeObj`.
- **Multidimensional witnesses and sharpness**: partial smoothness of the norm at `0` relative to `{0}`, partial smoothness of `w ↦ |w 1|` on `ℝ²` relative to `ℝ × {0}` (empty interior vs. nonempty `intrinsicInterior`), and boundary-subgradient failure of identification.

**Main declarations**

- `VariationalAnalysis.IsSubdiffContinuousAtFor`, `VariationalAnalysis.IsSubdiffContinuousAt`, `VariationalAnalysis.isSubdiffContinuousAt_coe_of_continuousAt`, `VariationalAnalysis.isProxRegularAt_and_isSubdiffContinuousAt_of_convexOn_continuousAt`, `VariationalAnalysis.IsSubdiffContinuousAt.add_coe_of_contDiffAt`, `VariationalAnalysis.IsSubdiffContinuousAt.erealCompositeObj_of_hasLipschitzGrad`.
- `VariationalAnalysis.innerFrechetNormalCone_eq_orthogonal_submanifoldTangentSubspace`, `VariationalAnalysis.innerLimitingNormalCone_eq_orthogonal_submanifoldTangentSubspace`, `VariationalAnalysis.contMDiffAt_iff_exists_contDiffOn_of_isSmoothEmbedding`, `VariationalAnalysis.exists_contDiffOn_ereal_eq_iff_contMDiffAt_inducedManifold`.
- `VariationalAnalysis.IsEmbeddedPartlySmoothAt`, `VariationalAnalysis.isEmbeddedPartlySmoothAt_iff_innerLimitingNormalCone`, `VariationalAnalysis.IsEmbeddedPartlySmoothAt.add_coe_of_contDiffAt`, `VariationalAnalysis.IsEmbeddedPartlySmoothAt.erealCompositeObj_of_contDiffAt`.
- `VariationalAnalysis.IsEmbeddedPartlySmoothAt.eventually_mem_of_isProxRegularAtFor`, `IsEmbeddedPartlySmoothAt.eventually_mem_of_isProxRegularAt`, `IsEmbeddedPartlySmoothAt.eventually_mem_of_erealCompositeObj_contDiffAt`, `IsEmbeddedPartlySmoothAt.eventually_mem_of_erealCompositeObj_hasLipschitzGrad`, `IsEmbeddedPartlySmoothAt.eventually_mem_of_infDist_hasLipschitzGrad`.
- `VariationalAnalysis.isEmbeddedPartlySmoothAt_norm_zero`, `VariationalAnalysis.isEmbeddedPartlySmoothAt_abs_snd_eucl2`, `VariationalAnalysis.interior_innerLimitingSubdiff_abs_snd_eucl2_eq_empty`, `VariationalAnalysis.not_eventually_mem_singleton_zero_abs_boundary_subgradient`.

**Sources**: [Lewis 2002](https://doi.org/10.1137/s1052623401387623), *Active Sets, Nonsmoothness, and Sensitivity*; [Hare & Lewis 2004](https://doi.org/10.68381/jca11017), *Identifying Active Constraints via Partial Smoothness and Prox-Regularity*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Poliquin & Rockafellar 1996](https://doi.org/10.1090/s0002-9947-96-01544-9), *Prox-regular functions in variational analysis*; [Lewis & Zhang 2013](https://doi.org/10.1137/110852103), *Partial Smoothness, Tilt Stability, and Generalized Hessians*


### Marginal Function Calculus, Fréchet Error Bounds, and Smooth Chain Rules

`PaperLib.Optimization.VariationalAnalysis.MarginalCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MarginalCalculus.lean) · 13 public theorems · 2 definitions · 1,394 lines

Finite-dimensional Hilbert-space variational calculus building on `PaperLib.Optimization.VariationalAnalysis.HorizonSumRule` and `PaperLib.Optimization.Minimax.CompactDanskinSubdiff`:

1. **Parametric marginal function calculus**: `marginalInf`, `marginalArgmin`, indicator horizon collapse `innerHorizonSubdiff (charIndicator S) x = innerLimitingNormalCone S x`, the coderivative-qualified Mordukhovich marginal subdifferential inclusion `innerLimitingSubdiff_marginal_subset`, and its locally Lipschitz specialization.
2. **Fréchet-subdifferential global linear error bound**: extended-real and real linear error bounds `infEDist_sublevel_le_div_of_forall_mem_innerFrechetSubdiff` and `infDist_sublevel_le_div_of_forall_mem_innerFrechetSubdiff` (Ioffe 2000 Ch. 3 Prop. 1).
3. **Compact-parameter convex supremum and surjective smooth chain rules**: Valadier–Zălinescu closed convex hull formula `subdifferential_sSup_compact_eq_closure_convexHull`, Mordukhovich's surjective strict-Fréchet chain rule `innerLimitingSubdiff_comp_eq_adjoint_image_of_surjective`, and its convex subdifferential corollaries.
4. **Sharpness witness**: failure of equality in the limiting subdifferential chain rule when the linearization is not surjective (`not_innerLimitingSubdiff_comp_eq_adjoint_image_min_abs_finTwo`).

**Main declarations**

- `VariationalAnalysis.marginalInf`, `VariationalAnalysis.marginalInf_def`, `VariationalAnalysis.marginalArgmin`, `VariationalAnalysis.marginalArgmin_def`, `VariationalAnalysis.mem_marginalArgmin_iff`, `VariationalAnalysis.innerHorizonSubdiff_charIndicator_eq_innerLimitingNormalCone`, `VariationalAnalysis.innerLimitingSubdiff_marginal_subset`, `VariationalAnalysis.innerLimitingSubdiff_marginal_subset_of_isLocallyLipschitzAt`.
- `VariationalAnalysis.infEDist_sublevel_le_div_of_forall_mem_innerFrechetSubdiff`, `VariationalAnalysis.infDist_sublevel_le_div_of_forall_mem_innerFrechetSubdiff`.
- `VariationalAnalysis.subdifferential_sSup_compact_eq_closure_convexHull`, `VariationalAnalysis.innerLimitingSubdiff_comp_eq_adjoint_image_of_surjective`, `VariationalAnalysis.subdifferential_comp_eq_adjoint_image_of_hasStrictFDerivAt`, `VariationalAnalysis.subdifferential_comp_eq_adjoint_image_of_surjective`.
- `VariationalAnalysis.not_innerLimitingSubdiff_comp_eq_adjoint_image_min_abs_finTwo`.

**Sources**: [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Mordukhovich, Nam & Yen 2007](https://doi.org/10.1007/s10107-007-0120-x), *Subgradients of marginal functions in parametric mathematical programming*; [Thibault 1991](https://doi.org/10.1137/0329056), *On Subdifferentials of Optimal Value Functions*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*


### Metric Slopes, Variational Principles, and Graphical Density

`PaperLib.Optimization.VariationalAnalysis.MetricSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MetricSlope.lean) · 39 public theorems · 5 definitions · 798 lines

Purely metric variational calculus for extended-real functionals on pseudometric and complete metric spaces:

1. **Effective domains and Lipschitz constants**: `effDom`, set Lipschitz constants `setLip`, and pointwise Lipschitz constants `pointLip`, together with radial composition estimates `pointLip_comp_dist_le_of_hasDerivWithinAt` and `pointLip_comp_dist_le`.
2. **Extended-real local metric slope and variational principles**: `localSlope` (agreeing with `TauCeti.descendingSlope` on the effective domain) and `effDomSlope`, local-minimum slope control `localSlope_le_pointLip_of_isLocalMin`, sublevel restriction invariance `localSlope_restrict_sublevel_eq` and `localSlope_restrict_inter_sublevel_eq`, and the extended-real Ekeland and Lipschitz variational principles `exists_ekeland_ereal` and `exists_near_min_localSlope_le_pointLip_add`.
3. **Graphical density of the slope domain**: `exists_near_mem_effDomSlope_of_mem_effDom` and infimum coincidence `iInf_sub_effDom_eq_iInf_sub_effDomSlope` for differences $f - g$.

**Main declarations**

- `VariationalAnalysis.effDom`, `VariationalAnalysis.setLip`, `VariationalAnalysis.pointLip`, `VariationalAnalysis.pointLip_comp_dist_le_of_hasDerivWithinAt`, `VariationalAnalysis.pointLip_comp_dist_le`.
- `VariationalAnalysis.localSlope`, `VariationalAnalysis.effDomSlope`, `VariationalAnalysis.localSlope_le_pointLip_of_isLocalMin`, `VariationalAnalysis.localSlope_coe_le_pointLip_of_isLocalMin`, `VariationalAnalysis.localSlope_restrict_sublevel_eq`, `VariationalAnalysis.localSlope_restrict_inter_sublevel_eq`, `VariationalAnalysis.exists_ekeland_ereal`, `VariationalAnalysis.exists_near_min_localSlope_le_pointLip_add`.
- `VariationalAnalysis.exists_near_mem_effDomSlope_of_mem_effDom`, `VariationalAnalysis.iInf_sub_effDom_eq_iInf_sub_effDomSlope`.

**Sources**: [Ioffe 2017](https://doi.org/10.1007/978-3-319-64277-2), *Variational Analysis of Regular Mappings*; [Penot 2012](https://doi.org/10.1007/978-1-4614-4538-8), *Calculus Without Derivatives*; [Azé & Corvellec 2004](https://doi.org/10.1051/cocv:2004013), *Characterizations of error bounds for lower semicontinuous functions on metric spaces*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Ngai & Théra 2001](https://doi.org/10.1023/a:1011291608129), *Metric Inequality, Subdifferential Calculus and Applications*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*


### Metric Subregularity, Set-Valued Calmness, and Global Exact Penalization

`PaperLib.Optimization.VariationalAnalysis.MetricSubregularityCalmness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MetricSubregularityCalmness.lean) · 31 public theorems · 6 definitions · 971 lines

Equivalence between metric subregularity of a set-valued mapping and calmness of its inverse (Dontchev--Rockafellar), closed-ball characterizations in proper normed spaces, reduction of constrained set-inclusion multifunctions to product and scalar distance-level multifunctions, and a global exact penalty theorem for constrained optimization under metric subregularity or equivalently calmness of the distance-level mapping.

**Main declarations**

- `VariationalAnalysis.IsSetValuedCalmWithAt`, `VariationalAnalysis.IsSetValuedCalmAt`, `VariationalAnalysis.isSetValuedCalmWithAt_iff_ball`, `VariationalAnalysis.isSetValuedCalmWithAt_iff_subset_add_closedBall`: calmness of set-valued mappings on pseudometric spaces and its closed-ball inclusion form in proper normed spaces.
- `VariationalAnalysis.isMetricallySubregularWithAt_iff_isSetValuedCalmWithAt_inv`, `VariationalAnalysis.isMetricallySubregularAt_iff_isSetValuedCalmAt_inv`: equivalence between metric subregularity of `H` at `(xBar, yBar)` and calmness of `SetValuedMap.inv H` at `(yBar, xBar)`.
- `VariationalAnalysis.constrainedSubMap`, `VariationalAnalysis.prodSubMap`, `VariationalAnalysis.inv_constrainedSubMap_zero`, `VariationalAnalysis.infDist_zero_constrainedSubMap`, `VariationalAnalysis.isMetricallySubregularWithAt_constrainedSubMap_of_prodSubMap`: constrained set-inclusion multifunction, its distance formula, and implication from the product mapping.
- `VariationalAnalysis.distLevelMap`, `VariationalAnalysis.distLevelMap_zero`, `VariationalAnalysis.isSetValuedCalmAt_distLevelMap_iff_isMetricallySubregularAt`: scalar distance-level multifunction for an arbitrary definite seminorm and equivalence of its calmness with metric subregularity of the constrained inclusion mapping.
- `VariationalAnalysis.IsGlobalExactPenalty`, `VariationalAnalysis.exists_globalExactPenalty_of_isMetricallySubregularAt`, `VariationalAnalysis.exists_globalExactPenalty_of_isMetricallySubregularAt_cocompact`, `VariationalAnalysis.exists_globalExactPenalty_of_isSetValuedCalmAt_distLevelMap`: global exact penalization of constrained minimization problems under coercivity or compactness and metric subregularity at every global minimizer.
- `VariationalAnalysis.globalExactPenalty_linear_witness`, `VariationalAnalysis.not_globalExactPenalty_quadratic_sharpness`: concrete two-dimensional non-vacuity witness and one-dimensional sharpness counterexample when metric subregularity fails.

**Sources**: [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Ioffe 2017](https://doi.org/10.1007/978-3-319-64277-2), *Variational Analysis of Regular Mappings*; [Henrion & Outrata 2005](https://doi.org/10.1007/s10107-005-0623-2), *Calmness of constraint systems with applications*; [Gfrerer 2011](https://doi.org/10.1137/100813415), *First Order and Second Order Characterizations of Metric Subregularity and Calmness of Constraint Set Mappings*; [Zheng & Ng 2010](https://doi.org/10.1137/090772174), *Metric Subregularity and Calmness for Nonconvex Generalized Equations in Banach Spaces*; [Li & Mordukhovich 2012](https://doi.org/10.1137/120864660), *Hölder Metric Subregularity with Applications to Proximal Point Method*


### Metric Subregularity, Artacho–Geoffroy Quadratic Growth, and FBE KL Transfer

`PaperLib.Optimization.VariationalAnalysis.MetricSubregularityGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MetricSubregularityGrowth.lean) · 15 public theorems · 0 definitions · 1,216 lines

This module develops four foundational bridges connecting metric subregularity, local quadratic growth, and Kurdyka–Łojasiewicz (`KL`) exponents of forward-backward envelopes:

1. **Metric subregularity API (`IsMetricallySubregularAt`)**: derived lemmas for pointwise metric subregularity of a set-valued map `F : X → Set Y` at `(xBar, yBar)` (defined in `PaperLib.Optimization.QuasiFejer.MetricSubregularity`), including graph membership, preimage nonemptiness, open-ball equivalence, neighborhood congruence, single-valued specializations, and implication from `IsStronglyMetricallySubregularAt`.
2. **Invariance under uniformly invertible linear pre-composition (`isMetricallySubregularAt_comp_clm_iff`)**: for `R : E → E` with `R xBar = 0` and a family `Q : E → (E →L[ℝ] E)` uniformly bounded above and bounded below in a neighborhood of `xBar`, metric subregularity of `R` at `(xBar, 0)` is equivalent to that of `x ↦ Q x (R x)`.
3. **Artacho–Geoffroy local quadratic growth (`isLocalQuadGrowth_of_isMetricallySubregularAt_fderiv`)**: on any real Hilbert space, if `h` is differentiable on a ball around a local minimizer `xBar` with gradient field `g` that is metrically subregular at `(xBar, 0)`, then Ekeland's variational principle yields local quadratic growth `κ₀ * Metric.infDist x {z | g z = 0} ^ 2 ≤ h x - h xBar`.
4. **Forward-Backward Envelope KL exponent transfer (`hasSubdiffLojasiewiczAt_forwardBackwardEnvelope`)**: on a finite-dimensional real inner product space, for a `C²` function `f` with `L`-Lipschitz gradient on an open set `O` containing the effective domain `{x | g x ≠ ⊤}` of a proper lower semicontinuous `g`, `γ * L < 1`, `0 < γ < highOrderProxThreshold g 2`, and a proximal fixed point `xBar ∈ O`, the subdifferential Łojasiewicz property of `f + g` at `xBar` with exponent `θ ∈ [1 / 2, 1)` transfers to `forwardBackwardEnvelope f g γ` at `xBar` with the same exponent `θ`.
5. **Non-vacuity and sharpness witnesses**: `h(x) = x ^ 2` at `0` on `ℝ` witnesses metric subregularity and local quadratic growth (and `x ^ 2 / 2` witnesses FBE KL exponent `1 / 2`), whereas `h(x) = x ^ 4` at `0` fails both metric subregularity of `deriv h` and quadratic growth, and `(f, g) = (0, |·|)` shows sharpness of the threshold `θ ≥ 1 / 2` for FBE KL transfer.

**Main declarations**

- `VariationalAnalysis.IsMetricallySubregularAt.mem`, `VariationalAnalysis.IsMetricallySubregularAt.nonempty_preimage`, `VariationalAnalysis.isMetricallySubregularAt_iff_ball`, `VariationalAnalysis.isMetricallySubregularAt_congr_nhds`, `VariationalAnalysis.isMetricallySubregularAt_singleton_iff`, `VariationalAnalysis.isMetricallySubregularAt_singleton_zero_iff`, `VariationalAnalysis.IsStronglyMetricallySubregularAt.isMetricallySubregularAt`.
- `VariationalAnalysis.isMetricallySubregularAt_comp_clm_iff`.
- `VariationalAnalysis.isLocalQuadGrowth_of_isMetricallySubregularAt_fderiv`, `VariationalAnalysis.isLocalQuadGrowth_of_isMetricallySubregularAt_gradient`.
- `VariationalAnalysis.hasSubdiffLojasiewiczAt_forwardBackwardEnvelope`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_forwardBackwardEnvelope_of_contDiff`.
- `VariationalAnalysis.exists_nontrivial_subregular_quadGrowth_real`, `VariationalAnalysis.exists_nontrivial_not_subregular_quadGrowth_real`, `VariationalAnalysis.exists_nontrivial_not_hasSubdiffLojasiewiczAt_fbe_lt_half`.

**Sources**: [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*; [Aragón Artacho & Geoffroy 2008](https://doi.org/10.68381/jca15026), *Characterization of Metric Regularity of Subdifferentials*; [Themelis, Stella & Patrinos 2018](https://doi.org/10.1137/16m1080240), *Forward-backward envelope for the sum of two nonconvex functions: Further properties and nonmonotone linesearch algorithms*; [Bolte, Nguyen, Peypouquet & Suter 2016](https://doi.org/10.1007/s10107-016-1091-6), *From error bounds to the complexity of first-order descent methods for convex functions*


### Pointwise-Min Moreau Decompositions, Active-Piece Calculus, and Squared-Distance Envelopes

`PaperLib.Optimization.VariationalAnalysis.MinConvexProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MinConvexProx.lean) · 32 public theorems · 2 definitions · 779 lines

This module develops Moreau–Yosida envelope and proximal resolvent decompositions for finite pointwise minima, active-piece smoothness and subdifferential rules, and Hilbert-space squared-distance / metric-projection Moreau calculus:

1. **Pointwise-minimum Moreau envelope and resolvent decompositions**: `Optimization.moreauYosida_iInf`, `Optimization.moreauYosidaResolvent_iInf`, `Optimization.isClosed_activeMoreauSet`, and `Optimization.continuous_moreauEnvelope_of_isMinRhoConvex`.
2. **Active-piece loci and smooth/convex min-max calculus**: `Optimization.activeMinLocus`, `Optimization.activeMaxLocus`, closedness under continuity, quadratic shift convexity `Optimization.sub_half_norm_sq_convexOn_of_hasLipschitzGrad`, active quadratic majorization, and limiting subgradient membership for convex maxima.
3. **Hilbert squared-distance and metric-projection proximal calculus**: `Optimization.moreauYosidaResolvent_charIndicator_eq_metricProjSet`, `Optimization.proximalMap_charIndicator_eq_nearestPointProj`, `Optimization.hasLipschitzGrad_half_infDist_sq`, `Optimization.hasLipschitzGrad_half_norm_sq_sub_half_infDist_sq`, and `Optimization.moreauYosidaResolvent_half_infDist_sq_eq_image_metricProjSet`.
4. **Separation witnesses**: `x ↦ -|x|` on `ℝ` is `IsMinRhoConvex 0` yet not `IsRhoConvex ρ` for any `ρ : ℝ`.

**Main declarations**

- `Optimization.moreauYosida_iInf`, `Optimization.moreauYosidaResolvent_iInf`, `Optimization.moreauYosida_ne_top_of_isMinRhoConvex`, `Optimization.isClosed_activeMoreauSet`, `Optimization.moreauYosida_ne_bot_of_isMinRhoConvex`, `Optimization.nonempty_moreauYosidaResolvent_of_isMinRhoConvex`, `Optimization.continuous_moreauEnvelope_of_isMinRhoConvex`.
- `Optimization.activeMinLocus`, `Optimization.activeMaxLocus`, `Optimization.isClosed_activeMinLocus`, `Optimization.isClosed_activeMaxLocus`, `Optimization.convexOn_iSup_of_convexOn`, `Optimization.sub_half_norm_sq_convexOn_of_hasLipschitzGrad`, `Optimization.iInf_sub_half_norm_sq_convexOn_of_hasLipschitzGrad`, `Optimization.iInf_apply_le_add_inner_add_div_norm_sq_of_active_hasLipschitzGrad`, `Optimization.iInf_apply_le_add_inner_add_div_norm_sq_of_hasLipschitzGrad`, `Optimization.mem_subdifferential_iSup_of_convexOn_active`, `Optimization.mem_subdifferential_iSup_of_mem_activeMaxLocus`, `Optimization.mem_limitingSubdiff_iSup_of_convexOn_active`, `Optimization.mem_limitingSubdiff_iSup_of_mem_activeMaxLocus`.
- `Optimization.moreauYosidaResolvent_charIndicator_eq_metricProjSet`, `Optimization.proximalMap_charIndicator_eq_nearestPointProj`, `Optimization.moreauEnvelope_charIndicator_eq_div_infDist_sq`, `Optimization.convexOn_half_infDist_sq`, `Optimization.hasLipschitzGrad_half_infDist_sq`, `Optimization.convexOn_half_norm_sq_sub_half_infDist_sq`, `Optimization.hasLipschitzGrad_half_norm_sq_sub_half_infDist_sq`, `Optimization.nonempty_metricProjSet_iUnion_of_isClosed_convex`, `Optimization.moreauYosidaResolvent_half_infDist_sq_eq_image_metricProjSet`.
- `Optimization.isMinRhoConvex_neg_abs`, `Optimization.not_isRhoConvex_neg_abs`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Hare & Sagastizábal 2007](https://doi.org/10.1007/s10107-007-0124-6), *Computing proximal points of nonconvex functions*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*


### Convex Minimal Time Functions, Minkowski Gauge Calculus, and Subdifferential Decomposition

`PaperLib.Optimization.VariationalAnalysis.MinimalTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MinimalTime.lean) · 78 public theorems · 9 definitions · 974 lines

Convex minimal time functional $\mathcal{T}^F_\Omega$ for an admissible dynamics set $F$ and target $\Omega$ in a real normed space $E$: Minkowski gauge/support/polar calculus, projections, subdifferentials, normal-cone plus gauge-contact decomposition, shifted-seminorm ball formulas, and `[Nontrivial]` / concrete `ℝ` witnesses.

**Main declarations**

- `VariationalAnalysis.dualNormalCone`, `VariationalAnalysis.realSupportFun`, `VariationalAnalysis.oneSidedPolar`, `VariationalAnalysis.IsAdmissibleDynamics`, `VariationalAnalysis.minimalTime`, `VariationalAnalysis.minimalTimeProj`, `VariationalAnalysis.minimalTimeSubgradSet`, `VariationalAnalysis.normalConeContactSet`, `VariationalAnalysis.gaugeContactCone`.
- `VariationalAnalysis.dualNormalCone_eq_subdifferential_charIndicator`, `VariationalAnalysis.dualNormalCone_eq_frechetNormalCone_of_convex`, `VariationalAnalysis.gauge_oneSidedPolar_eq_realSupportFun`, `VariationalAnalysis.apply_le_realSupportFun_mul_gauge`, `VariationalAnalysis.mem_subdifferential_gauge_iff`, `VariationalAnalysis.minimalTime_eq_sInf_gauge`, `VariationalAnalysis.subdifferential_minimalTime_of_mem`, `VariationalAnalysis.subdifferential_minimalTime_of_mem_proj`, `VariationalAnalysis.minimalTimeSubgradSet_eq_normalConeContactSet_add_gaugeContactCone`.

**Sources**: [Mordukhovich & Nam 2014](https://doi.org/10.1007/978-3-031-02406-1), *An Easy Path to Convex Analysis and Applications*; [Mordukhovich & Nam 2022](https://doi.org/10.1007/978-3-030-94785-9), *Convex Analysis and Beyond*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [Colombo & Wolenski 2004](https://doi.org/10.1023/b:jogo.0000026460.10505.dd), *The subgradient formula for the minimal time function in the case of constant dynamics in Hilbert space*; [Mordukhovich & Nam 2005](https://doi.org/10.1007/s10107-005-0632-1), *Subgradient of distance functions with applications to Lipschitzian stability*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*


### Mordukhovich Subdifferential Calculus on Finite-Dimensional Hilbert Spaces

`PaperLib.Optimization.VariationalAnalysis.MordukhovichCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MordukhovichCalculus.lean) · 21 public theorems · 1 definitions · 1,497 lines

Finite-dimensional subdifferential calculus for the weak-* Mordukhovich subdifferential `VariationalAnalysis.mordukhovichSubdiffReal` and upper Mordukhovich subdifferential `VariationalAnalysis.upperMordukhovichSubdiffReal` of locally Lipschitz functions on real inner-product spaces:

- **Upper subdifferential & basic calculus** (`\label{def:upper_mordukhovich_subdiff}`, `\label{thm:mordukhovich_basic_calculus}`): `VariationalAnalysis.upperMordukhovichSubdiffReal`, constant, zero, positive/nonnegative/negative scalar multiplication, Fermat local-minimum rule, and strict-Fréchet remainder invariance.
- **Finite-dimensional coincidence & nonemptiness** (`\label{thm:mordukhovich_finitedim_coincidence}`): equality of `mordukhovichSubdiffReal` and `limitingSubdiff` at locally Lipschitz points, Hilbert-space Riesz equivalence with `innerLimitingSubdiff`, and nonemptiness.
- **Sum, finite pointwise maximum & quotient rules** (`\label{thm:mordukhovich_sum_max_div}`): binary/finite sum rules, active-index convex-combination inclusion for `Finset.sup'`, and locally Lipschitz quotient rule.
- **`[Nontrivial]` separation witnesses** (`\label{prop:mordukhovich_calculus_witnesses}`): strictness and non-singleton witnesses for the norm, finite maximum, and quotient rules.

**Public declarations** (extracted from source; the module docstring lists none)

`upperMordukhovichSubdiffReal`, `upperMordukhovichSubdiffReal_def`, `mem_upperMordukhovichSubdiffReal_iff`, `neg_mem_mordukhovichSubdiffReal_neg_iff`, `upperMordukhovichSubdiffReal_neg`, `mordukhovichSubdiffReal_smul_of_pos`, `mordukhovichSubdiffReal_smul_of_neg`, `zero_mem_mordukhovichSubdiffReal_of_isLocalMin`, `mordukhovichSubdiffReal_const`, `mordukhovichSubdiffReal_zero`, `mordukhovichSubdiffReal_smul_of_nonneg`, `mordukhovichSubdiffReal_eq_of_hasStrictFDerivAt_sub`, `mordukhovichSubdiffReal_eq_limitingSubdiff_of_isLocallyLipschitzAt`, `mem_mordukhovichSubdiffReal_iff_innerLimitingSubdiff`, `nonempty_mordukhovichSubdiffReal_of_isLocallyLipschitzAt`, `mordukhovichSubdiffReal_add_subset_of_isLocallyLipschitzAt`, `mordukhovichSubdiffReal_sum_subset_of_isLocallyLipschitzAt`, `mordukhovichSubdiffReal_finsetSup'_subset_of_isLocallyLipschitzAt`, `mordukhovichSubdiffReal_div_subset_of_isLocallyLipschitzAt`, `exists_nontrivial_mordukhovichSubdiffReal_norm_zero`, `exists_nontrivial_mordukhovichSubdiffReal_finsetSup'_strict`, `exists_nontrivial_mordukhovichSubdiffReal_div_strict`

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31246-3), *Variational Analysis and Generalized Differentiation II*


### Mordukhovich Coderivative Criterion for the Aubin Property

`PaperLib.Optimization.VariationalAnalysis.MordukhovichCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MordukhovichCriterion.lean) · 17 public theorems · 0 definitions · 838 lines

This module develops Hilbert-space and finite-dimensional coderivative characterizations of the Aubin (Lipschitz-like) property for set-valued maps `F : H₁ → Set H₂`:

1. **`WithLp 2` normal-cone / coderivative bridges and graph locality**: identification of `innerRegularCoderivative` and `innerLimitingCoderivative` with `innerFrechetNormalCone` and `innerLimitingNormalCone` of `WithLp.ofLp ⁻¹' SetValuedMap.graph F`, inverse coderivative symmetry along `SetValuedMap.inv`, neighborhood-graph congruence for coderivatives and `HasAubinPropertyAt`, and single-valued local Lipschitz / `C¹` sufficiency for the Aubin property.
2. **Coderivative norm bounds and necessity of Mordukhovich's criterion**: quantitative Aubin norm bounds `‖u‖ ≤ L * ‖d‖` for regular and limiting coderivatives, necessity of the Mordukhovich kernel condition `innerLimitingCoderivative F xBar yBar 0 = {0}`, and the regular-coderivative failure test.
3. **Mordukhovich criterion in finite dimensions**: sufficiency and full equivalence `HasAubinPropertyAt F xBar yBar ↔ innerLimitingCoderivative F xBar yBar 0 = {0}` for locally closed graphs around `(xBar, yBar) ∈ SetValuedMap.graph F` in finite-dimensional real inner product spaces, proved via compact penalized minimization, smooth Fermat optimality, and unit-sphere compactness.
4. **Non-vacuity and sharpness witnesses**: the two-branch Lipschitz map `w ↦ {x | |x| = |w|}` at `(0, 0)` (satisfying both the Aubin property and the Mordukhovich criterion) and the cuspidal map `w ↦ {x | x ^ 3 = w ^ 2}` at `(0, 0)` (failing both).

**Main declarations**

- `VariationalAnalysis.mem_innerRegularCoderivative_iff_mem_innerFrechetNormalCone_graph`, `VariationalAnalysis.mem_innerLimitingCoderivative_iff_mem_innerLimitingNormalCone_graph`, `VariationalAnalysis.mem_innerRegularCoderivative_inv_iff`, `VariationalAnalysis.mem_innerLimitingCoderivative_inv_iff`, `VariationalAnalysis.innerRegularCoderivative_congr_graph_nhds`, `VariationalAnalysis.innerLimitingCoderivative_congr_graph_nhds`, `VariationalAnalysis.hasAubinPropertyAt_congr_graph_nhds`, `VariationalAnalysis.hasAubinPropertyAt_of_single_valued_locallyLipschitzAt`, `VariationalAnalysis.hasAubinPropertyAt_of_single_valued_contDiffAt`.
- `VariationalAnalysis.norm_le_of_mem_innerRegularCoderivative_of_aubin`, `VariationalAnalysis.norm_le_of_mem_innerLimitingCoderivative_of_aubin`, `VariationalAnalysis.innerLimitingCoderivative_zero_eq_singleton_zero_of_hasAubinPropertyAt`, `VariationalAnalysis.not_hasAubinPropertyAt_of_exists_ne_zero_mem_innerRegularCoderivative_zero`.
- `VariationalAnalysis.hasAubinPropertyAt_of_innerLimitingCoderivative_zero_eq_singleton_zero`, `VariationalAnalysis.hasAubinPropertyAt_iff_innerLimitingCoderivative_zero_eq_singleton_zero`.
- `VariationalAnalysis.hasAubinPropertyAt_abs_branch_real`, `VariationalAnalysis.not_hasAubinPropertyAt_cube_sq_real`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Mordukhovich 1993](https://doi.org/10.1090/s0002-9947-1993-1156300-4), *Complete Characterization of Openness, Metric Regularity, and Lipschitzian Properties of Multifunctions*


### Weak-* Mordukhovich Subdifferentials, Singular Subdifferentials, and SNC/SNEC Properties

`PaperLib.Optimization.VariationalAnalysis.MordukhovichSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MordukhovichSubdiff.lean) · 81 public theorems · 12 definitions · 1,287 lines

Weak-* Mordukhovich limiting variational calculus on real seminormed, normed, and Banach spaces, extending `NormalCone` and `LimitingSubdiff` to infinite-dimensional weak-* sequential limits:

1. **Analytic $\varepsilon$-subdifferentials and $\varepsilon$-normal sets**: `analyticEpsSubdiff` and `epsNormalSet`, with monotonicity, $\varepsilon = 0$ Fréchet coincidence, dual-norm perturbation stability, scaling, and metric characterizations.
2. **Weak-* Mordukhovich limiting constructions**: `mordukhovichSubdiff`, `mordukhovichSubdiffReal`, `singularSubdiff`, `singularSubdiffReal`, `mordukhovichNormalCone`, and `IsWeakStarNormallyRegularAt`, with inclusions, scaling, and localization.
3. **Sequential normal compactness (SNC and SNEC)**: `IsSNCAt`, `epigraphSet`, `IsSNECAt`, and `IsSNECAtReal`, with finite-dimensional validity and locally Lipschitz vanishing/SNEC theorems.
4. **Calculus, convex exactness, and constrained optimality**: Fréchet-derivative bridges, convex subdifferential and normal-cone exactness, and constrained convex global optimality `iff`.
5. **`[Nontrivial]` separation witnesses**: positive and negative witnesses for all six concepts, including infinite-dimensional $\ell^1$ failures of SNC and SNEC.

**Main declarations**

- `VariationalAnalysis.analyticEpsSubdiff`, `VariationalAnalysis.epsNormalSet`, `VariationalAnalysis.mordukhovichSubdiff`, `VariationalAnalysis.mordukhovichSubdiffReal`, `VariationalAnalysis.singularSubdiff`, `VariationalAnalysis.singularSubdiffReal`, `VariationalAnalysis.mordukhovichNormalCone`, `VariationalAnalysis.IsWeakStarNormallyRegularAt`, `VariationalAnalysis.IsSNCAt`, `VariationalAnalysis.epigraphSet`, `VariationalAnalysis.IsSNECAt`, `VariationalAnalysis.IsSNECAtReal`.
- `VariationalAnalysis.isSNCAt_of_finiteDimensional`, `VariationalAnalysis.isSNECAt_of_finiteDimensional`, `VariationalAnalysis.singularSubdiffReal_subset_singleton_zero_of_lipschitzOnWith`, `VariationalAnalysis.isSNECAtReal_of_lipschitzOnWith`, `VariationalAnalysis.mordukhovichSubdiff_eq_subdifferential_of_convex_epigraph`, `VariationalAnalysis.mordukhovichSubdiff_eq_frechetSubdiff_of_convex_epigraph`, `VariationalAnalysis.mordukhovichSubdiffReal_eq_subdifferential_of_convexOn`, `VariationalAnalysis.mordukhovichNormalCone_eq_frechetNormalCone_of_convex`, `VariationalAnalysis.isMinOn_iff_zero_mem_mordukhovichSubdiff_add_normalCone_of_convex`, `VariationalAnalysis.isMinOn_iff_zero_mem_mordukhovichSubdiffReal_add_normalCone_of_convex`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Mordukhovich 1994](https://doi.org/10.1006/jmaa.1994.1144), *Generalized Differential Calculus for Nonsmooth and Set-Valued Mappings*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*; [Kruger 2003](https://doi.org/10.1023/a:1023673105317), *On Fréchet Subdifferentials*


### Strong Convexity and Inverse Moreau–Yosida Regularization

`PaperLib.Optimization.VariationalAnalysis.MoreauInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MoreauInverse.lean) · 20 public theorems · 3 definitions · 968 lines

Textbook Hilbert-space convex analysis connecting extended-real strong convexity and the inverse Moreau–Yosida envelope bijection on $\Gamma_0(H)$:

- **Proper lower semicontinuous convex functionals (`IsGammaZero`)** and **extended-real strong convexity (`IsStronglyConvexEReal`)** on a real inner product or Hilbert space `H`.
- **Strong convexity preservation (`strongConvexOn_moreauEnvelope`, `isStronglyConvexEReal_of_strongConvexOn_moreauEnvelope`, `isStronglyConvexEReal_iff_strongConvexOn_moreauEnvelope`)**: for $f \in \Gamma_0(H)$ and $\tau > 0$, $f$ is strongly convex if and only if its Moreau–Yosida envelope `TauCeti.moreauEnvelope f τ` is strongly convex, with explicit quantitative modulus $\sigma / (1 + \tau \sigma)$ in the forward direction (Planiden & Wang 2016, Lemma 2.23).
- **Inverse Moreau–Yosida theorem (`inverseMoreauEnv`, `moreauEnvelope_inverseMoreauEnv_eq`, `existsUnique_moreauEnvelope_eq`)**: for every $\tau > 0$ and every convex function $g : H \to \mathbb{R}$ with $(1 / \tau)$-Lipschitz gradient, there exists a unique $f \in \Gamma_0(H)$ satisfying `TauCeti.moreauEnvelope f τ = g`, given constructively by $f = (g^\star - \frac{\tau}{2}\|\cdot\|^2)^\star$.
- **Nontrivial Hilbert-space witnesses and sharpness**: quadratic potentials on arbitrary nontrivial Hilbert spaces and failure of strong convexity for the zero functional.

**Main declarations**

- `VariationalAnalysis.IsGammaZero`, `VariationalAnalysis.isGammaZero_def`, `VariationalAnalysis.isGammaZero_iff`, `VariationalAnalysis.isGammaZero_coe`, `VariationalAnalysis.isGammaZero_fenchelConjugate`, `VariationalAnalysis.isGammaZero_moreauYosida`.
- `VariationalAnalysis.IsStronglyConvexEReal`, `VariationalAnalysis.isStronglyConvexEReal_def`, `VariationalAnalysis.isStronglyConvexEReal_iff`, `VariationalAnalysis.isStronglyConvexEReal_coe_iff`, `VariationalAnalysis.IsStronglyConvexEReal.mono`, `VariationalAnalysis.IsStronglyConvexEReal.convex_epigraph`.
- `VariationalAnalysis.strongConvexOn_moreauEnvelope`, `VariationalAnalysis.isStronglyConvexEReal_of_strongConvexOn_moreauEnvelope`, `VariationalAnalysis.isStronglyConvexEReal_iff_strongConvexOn_moreauEnvelope`.
- `VariationalAnalysis.inverseMoreauEnv`, `VariationalAnalysis.inverseMoreauEnv_def`, `VariationalAnalysis.isGammaZero_inverseMoreauEnv`, `VariationalAnalysis.moreauEnvelope_inverseMoreauEnv_eq`, `VariationalAnalysis.existsUnique_moreauEnvelope_eq`.
- `VariationalAnalysis.isStronglyConvexEReal_half_mul_norm_sq`, `VariationalAnalysis.not_isStronglyConvexEReal_zero_of_nontrivial`, `VariationalAnalysis.inverseMoreauEnv_half_mul_norm_sq`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Planiden & Wang 2016](https://doi.org/10.1137/15m1035550), *Strongly Convex Functions, Moreau Envelopes, and the Generic Nature of Convex Functions with Strong Minimizers*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Vial 1982](https://doi.org/10.1016/0304-4068(82)90026-x), *Strong convexity of sets and functions*


### Kurdyka–Łojasiewicz Exponent Transfer for High-Order Moreau Envelopes

`PaperLib.Optimization.VariationalAnalysis.MoreauKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MoreauKL.lean) · 15 public theorems · 3 definitions · 1,173 lines

This module proves the Kurdyka–Łojasiewicz (`KL`) exponent transfer theorems for the joint high-order proximal potential $\Phi(x, y) := \varphi(y) + \frac{1}{p\gamma}\|x - y\|^p$ on the $L^2$ product space `WithLp 2 (E × E)` and for the high-order Moreau envelope (`HOME`) $\varphi_\gamma^p$, together with their one-sided counterparts and sharpness witnesses:

1. **Joint high-order proximal potential and limiting subdifferential calculus**: `VariationalAnalysis.highOrderProxJoint` wraps `highOrderProxObj` on `WithLp 2 (E × E)`, and `VariationalAnalysis.mem_limitingSubdiff_highOrderProxJoint_iff` characterizes `limitingSubdiff (highOrderProxJoint φ p γ) z` exactly via coordinate projections and smooth perturbation.
2. **KL exponent transfer to the joint proximal potential**: for $1 < p$, $\gamma > 0$, and $\theta \in [(p - 1) / p, 1)$, if `φ` satisfies `HasTwoSidedLojasiewiczAt φ x₀ θ` (resp. one-sided `HasSubdiffLojasiewiczAt φ x₀ θ`), then `highOrderProxJoint φ p γ` satisfies `HasTwoSidedLojasiewiczAt` (resp. `HasSubdiffLojasiewiczAt`) at `WithLp.toLp 2 (x₀, x₀)` with the same exponent $\theta$; off the diagonal ($x \neq y$), noncriticality gives every exponent $\theta \in [0, 1)$.
3. **KL exponent transfer to the high-order Moreau envelope**: in a finite-dimensional real inner product space, for proper lower semicontinuous `φ`, $1 < p$, $0 < \gamma < \mathrm{highOrderProxThreshold}\,\varphi\,p$, and $\theta \in [(p - 1) / p, 1)$, `HasTwoSidedLojasiewiczAt φ x₀ θ` (resp. `HasSubdiffLojasiewiczAt φ x₀ θ`) transfers to `HasTwoSidedLojasiewiczAt (highOrderMoreauEnv φ p γ) x₀ θ` (resp. `HasSubdiffLojasiewiczAt`), both at proximal fixed points `x₀ ∈ proxFixedSet φ p γ` and unconditionally at arbitrary `x₀`.
4. **`[Nontrivial]` non-vacuity and sharpness witnesses**: $\varphi(x) = x^2$ ($p = 2$, $\gamma = 1$, $\theta = 1/2$) witnesses positive exponent preservation, while $\varphi(x) = |x|$ ($p = 2$, $\gamma = 1$) satisfies Łojasiewicz at $0$ with exponent $0$ yet fails Łojasiewicz at $0$ with exponent $0$ for both `highOrderMoreauEnv φ 2 1` and `highOrderProxJoint φ 2 1`, proving sharpness of the threshold $\theta \ge (p - 1) / p$.

**Main declarations**

- `VariationalAnalysis.highOrderProxJoint`, `VariationalAnalysis.highOrderProxJoint_def`, `VariationalAnalysis.highOrderProxJoint_apply`, `VariationalAnalysis.mem_limitingSubdiff_highOrderProxJoint_iff`.
- `VariationalAnalysis.hasTwoSidedLojasiewiczAt_highOrderProxJoint_of_ne`, `VariationalAnalysis.hasTwoSidedLojasiewiczAt_highOrderProxJoint_diag`, `VariationalAnalysis.hasTwoSidedLojasiewiczAt_highOrderProxJoint_of_forall`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_highOrderProxJoint_diag`.
- `VariationalAnalysis.hasTwoSidedLojasiewiczAt_highOrderMoreauEnv_of_mem_proxFixedSet`, `VariationalAnalysis.hasTwoSidedLojasiewiczAt_highOrderMoreauEnv`, `VariationalAnalysis.hasTwoSidedLojasiewiczAt_highOrderMoreauEnv_of_forall`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_highOrderMoreauEnv_of_mem_proxFixedSet`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_highOrderMoreauEnv`, `VariationalAnalysis.hasSubdiffLojasiewiczAt_highOrderMoreauEnv_of_forall`.
- `VariationalAnalysis.exists_nontrivial_hasTwoSidedLojasiewiczAt_highOrderMoreau`, `VariationalAnalysis.exists_nontrivial_not_hasTwoSidedLojasiewiczAt_highOrderMoreau_zero`.

**Sources**: [Li & Pong 2017](https://doi.org/10.1007/s10208-017-9366-8), *Calculus of the Exponent of Kurdyka–Łojasiewicz Inequality and Its Applications to Linear Convergence of First-Order Methods*; [Yu, Li & Pong 2021](https://doi.org/10.1007/s10208-021-09528-6), *Kurdyka–Łojasiewicz Exponent via Inf-projection*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Nesterov 2021](https://doi.org/10.1137/20m134705x), *Inexact High-Order Proximal-Point Methods with Auxiliary Search Procedure*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*


### Parameter Regularity and Differential Calculus of the Moreau–Yosida Envelope

`PaperLib.Optimization.VariationalAnalysis.MoreauParameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MoreauParameter.lean) · 25 public theorems · 1 definitions · 1,189 lines

Parametric regularity, joint Fréchet differentiability, and subgradient inequalities for the Moreau–Yosida envelope $e_r \varphi(x)$ and proximal operator $\mathrm{prox}_{r \varphi}(x)$ as functions of both the step-size parameter $r > 0$ and the spatial variable $x$ on an arbitrary complete real inner product space $H$, without finite-dimensionality assumptions.

**Main declarations**

- **Step-size proximal Lipschitz inequality and continuity**: `VariationalAnalysis.norm_proximalOp_sub_proximalOp_le`, `VariationalAnalysis.norm_proximalOp_toNNReal_sub_le`, `VariationalAnalysis.continuousOn_proximalOp_param`, `VariationalAnalysis.continuousAt_proximalOp_param`.
- **Envelope-gradient parameter variation, growth, and joint continuity**: `VariationalAnalysis.norm_gradient_toReal_moreauYosida_sub_le`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_toNNReal_sub_le`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_le_of_le`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_le_add_inv_mul_norm`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_toNNReal_le_of_le`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_toNNReal_le_add_inv_mul_norm`, `VariationalAnalysis.continuousOn_gradient_toReal_moreauYosida_prod`, `VariationalAnalysis.gradient_toReal_moreauYosida_eq_zero_of_isMinOn`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_le_inv_mul_norm_sub`.
- **Parameter derivative, joint Fréchet differentiability, and chain rules**: `VariationalAnalysis.hasDerivAt_toReal_moreauYosida_param`, `VariationalAnalysis.hasFDerivAt_toReal_moreauYosida_prod`, `VariationalAnalysis.hasDerivAt_toReal_moreauYosida_comp`, `VariationalAnalysis.hasDerivWithinAt_toReal_moreauYosida_comp`.
- **Convex subgradient and infimal inequalities**: `VariationalAnalysis.toReal_moreauYosida_sub_add_le_inner_gradient`, `VariationalAnalysis.toReal_moreauYosida_sub_le_inner_gradient`, `VariationalAnalysis.iInf_le_toReal_moreauYosida`, `VariationalAnalysis.toReal_moreauYosida_sub_min_eq`.
- **Non-vacuity, tightness, and sharpness witnesses** on `[Nontrivial H]`: `VariationalAnalysis.exists_nontrivial_moreauParameter_quadratic`, `VariationalAnalysis.exists_nontrivial_tight_proximalOp_sub`, `VariationalAnalysis.exists_nontrivial_not_moreauParameter_of_nonconvex`, `VariationalAnalysis.exists_nontrivial_not_moreauParameter_of_nonpos`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Rockafellar 1976](https://doi.org/10.1137/0314056), *Monotone Operators and the Proximal Point Algorithm*; [Attouch & Wets 1989](https://doi.org/10.1016/s0294-1449(17)30036-7), *Epigraphical Analysis*


### Moreau Envelope Parameter Calculus, Nested Envelopes, and Tikhonov Regularization

`PaperLib.Optimization.VariationalAnalysis.MoreauParameterCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MoreauParameterCalculus.lean) · 29 public theorems · 1 definitions · 965 lines

On a real Hilbert space `H` (without finite-dimensionality restrictions), let `φ : H → EReal` be proper, lower semicontinuous, and have convex real epigraph `{p : H × ℝ | φ p.1 ≤ p.2}`. This module establishes the parameter sensitivity, nested semigroup composition, joint space-parameter Fréchet differentiability, minimal-norm minimizer projection geometry, and quadratic Tikhonov regularization of the Moreau–Yosida envelope `TauCeti.moreauEnvelope` and proximal operator `TauCeti.proximalMap`:

1. **Resolvent parameter sensitivity and joint continuity**: `‖prox_{λ φ}(x) - prox_{μ φ}(x)‖ ≤ |λ - μ| ‖λ⁻¹ (x - prox_{λ φ}(x))‖`, pointwise parameter continuity on `(0, +∞)`, local Lipschitz continuity on compact intervals `[a, b] ⊆ (0, +∞)`, and joint continuity of `(r, x) ↦ prox_{r φ}(x)` on `{p : ℝ × H | 0 < p.1}`.
2. **Nested Moreau envelopes, proximal composition, and minimizer invariance**: `e_μ (e_λ φ) = e_{λ + μ} φ`, the convex-combination resolvent identity `prox_{μ (e_λ φ)}(x) = (λ / (λ + μ)) x + (μ / (λ + μ)) prox_{(λ + μ) φ}(x)`, preservation of global minimizers `IsMinOn (moreauEnvelope φ τ) univ x ↔ IsMinOn φ univ x`, and infimum preservation `(⨅ x, ((moreauEnvelope φ τ x : ℝ) : EReal)) = ⨅ x, φ x`.
3. **Parameter derivative and joint `(τ, x)` Fréchet differentiability**: `∂_r (e_r φ(x)) = -‖r⁻¹ (x - prox_{r φ}(x))‖² / 2`, joint Fréchet differentiability of `(r, x) ↦ e_r φ(x)` on `(0, +∞) × H` with derivative `(h_τ, h_x) ↦ -(‖g₀‖² / 2) h_τ + ⟪g₀, h_x⟫`, and the one-dimensional chain rule along curves `t ↦ (λ(t), x(t))`.
4. **Minimal-norm minimizers and quadratic Tikhonov perturbation**: projection `Metric.nearestPointProj {x : H | IsMinOn φ univ x} 0` onto the closed convex minimizer locus, together with the Tikhonov-perturbed envelope `moreauTikhonov φ λ ε x = moreauEnvelope φ λ x + (ε / 2) ‖x‖²` (`0 < λ`, `0 < ε`), its strong convexity gradient lower bound, first-order optimality characterization, and closed-form unique minimizer `(λ * ε + 1)⁻¹ • proximalMap φ (λ + ε⁻¹) 0`.
5. **Concrete witnesses and sharpness**: explicit evaluation on the quadratic energy `y ↦ ‖y‖² / 2` verifying exact equality in the resolvent sensitivity estimate, nested composition, parameter derivative, and Tikhonov minimizer formula, paired with sharpness witnesses for `r = 0` parameter non-differentiability and nonconvex proximal non-uniqueness.

**Main declarations**

- `Optimization.norm_proximalMap_sub_proximalMap_le`, `Optimization.continuousAt_proximalMap_param`, `Optimization.lipschitzOnWith_proximalMap_param_Icc`, `Optimization.continuousOn_proximalMap_uncurry`.
- `Optimization.isProper_coe_moreauEnvelope`, `Optimization.convex_epigraph_coe_moreauEnvelope`, `Optimization.lowerSemicontinuous_coe_moreauEnvelope`, `Optimization.moreauEnvelope_moreauEnvelope`, `Optimization.proximalMap_moreauEnvelope`, `Optimization.isMinOn_moreauEnvelope_iff`, `Optimization.coe_iInf_moreauEnvelope_eq_iInf`.
- `Optimization.hasDerivAt_moreauEnvelope_param`, `Optimization.hasDerivAt_moreauEnvelope_comp_param`, `Optimization.hasFDerivAt_moreauEnvelope_prod`, `Optimization.hasDerivAt_moreauEnvelope_comp`.
- `Optimization.nearestPointProj_setOf_isMinOn_mem`, `Optimization.norm_nearestPointProj_setOf_isMinOn_le`, `Optimization.inner_sub_zero_sub_le_zero_of_isMinOn`.
- `Optimization.moreauTikhonov`, `Optimization.hasGradientAt_moreauTikhonov`, `Optimization.gradient_moreauTikhonov`, `Optimization.strong_convexity_moreauEnvelope_add_half_norm_sq`, `Optimization.isMinOn_moreauTikhonov_iff_gradient_eq_zero`, `Optimization.isMinOn_moreauTikhonov_smul_proximalMap`, `Optimization.existsUnique_isMinOn_moreauEnvelope_add_half_norm_sq`.
- `Optimization.moreauCalculus_half_norm_sq_witness`, `Optimization.not_differentiableAt_moreauEnvelope_param_zero_half_norm_sq`, `Optimization.exists_nonconvex_moreauYosidaResolvent_pair`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Attouch 1996](https://doi.org/10.1137/s1052623493259616), *Viscosity Solutions of Minimization Problems*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*


### Extended-Real Moreau–Rockafellar Subdifferential Calculus and Hyperplane Separation

`PaperLib.Optimization.VariationalAnalysis.MoreauRockafellar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MoreauRockafellar.lean) · 33 public theorems · 1 definitions · 1,408 lines

This module develops extended-real convex subdifferential calculus, finite-dimensional hyperplane separation of arbitrary nonempty disjoint convex sets, local compactness and closed-graph regularity, support-function directional derivative formulas, and Moreau–Rockafellar sum rules:

1. **Proper extended-real convex functionals and indicators**: `VariationalAnalysis.IsProperConvex` packages non-attainment of `⊥`, nonemptiness of the effective domain `{x | φ x ≠ ⊤}`, and convexity of the real epigraph, with closure under positive scalar multiples, sums with intersecting effective domains, real-valued convex coercions, and extended-real set indicators (`Optimization.erealIndicator`).
2. **Finite-dimensional separation without interiority**: `VariationalAnalysis.exists_ne_zero_inner_le_of_disjoint` separates any two nonempty disjoint convex sets in a finite-dimensional real inner product space by a nonzero hyperplane normal.
3. **Directional derivative support calculus, closed graph, and local compactness**: `VariationalAnalysis.convexOn_rightDirDeriv` and `VariationalAnalysis.subdifferential_rightDirDeriv_zero` identify `∂(φ'_+(x; ·))(0) = ∂φ(x)`; `VariationalAnalysis.mem_subdifferential_of_tendsto_lsc` proves filter closedness of the subdifferential graph for proper lower semicontinuous convex functionals; and `VariationalAnalysis.subdifferential_nonempty_convex_isCompact`, `VariationalAnalysis.isGreatest_inner_subdifferential_eq_rightDirDerivOn`, `VariationalAnalysis.isGreatest_inner_subdifferential_eq_rightDirDeriv`, and `VariationalAnalysis.subgradientImage_nonempty_and_isCompact` establish local compactness and attainment of directional derivatives on interior effective-domain points in finite dimensions.
4. **Singleton subdifferentials at differentiable points**: `VariationalAnalysis.subdifferential_eq_singleton_of_hasGradientAt`, `VariationalAnalysis.subdifferential_eq_singleton_gradient_of_differentiableAt`, `VariationalAnalysis.subdifferential_coe_eq_singleton_of_hasGradientAt`, and `VariationalAnalysis.subdifferential_coe_eq_singleton_gradient_of_differentiableAt` characterize subdifferentials at Fréchet-differentiable points in Hilbert spaces.
5. **Moreau–Rockafellar sum rules**: `VariationalAnalysis.subdifferential_const_mul_pos` (positive homogeneity), `VariationalAnalysis.subdifferential_add_eq_of_continuousAt`, `VariationalAnalysis.subdifferential_finset_sum_pos_mul_of_continuousAt`, and `VariationalAnalysis.subdifferential_finset_sum_pos_mul_of_subsingleton_not_continuousAt` (continuity qualification in Hilbert spaces), `VariationalAnalysis.subdifferential_add_eq_of_intrinsicInterior` and `VariationalAnalysis.subdifferential_finset_sum_pos_mul_of_intrinsicInterior` (relative-interior qualification in finite dimensions), and `VariationalAnalysis.subdifferential_finset_sum_nonneg_mul` (nonnegative-weight sum rule for real-valued convex functions in finite dimensions).
6. **Qualification sharpness and non-strict separation benchmarks**: `VariationalAnalysis.exists_proper_lsc_convex_subdifferential_add_strict_ssubset` and `VariationalAnalysis.exists_disjoint_convex_not_strictly_separable`.

**Main declarations**

- `VariationalAnalysis.IsProperConvex`, `VariationalAnalysis.isProperConvex_coe_of_convexOn`, `VariationalAnalysis.isProperConvex_erealIndicator`.
- `VariationalAnalysis.exists_ne_zero_inner_le_of_disjoint`.
- `VariationalAnalysis.convexOn_rightDirDeriv`, `VariationalAnalysis.subdifferential_rightDirDeriv_zero`, `VariationalAnalysis.mem_subdifferential_of_tendsto_lsc`, `VariationalAnalysis.subdifferential_nonempty_convex_isCompact`, `VariationalAnalysis.isGreatest_inner_subdifferential_eq_rightDirDerivOn`, `VariationalAnalysis.isGreatest_inner_subdifferential_eq_rightDirDeriv`, `VariationalAnalysis.subgradientImage_nonempty_and_isCompact`.
- `VariationalAnalysis.subdifferential_eq_singleton_of_hasGradientAt`, `VariationalAnalysis.subdifferential_eq_singleton_gradient_of_differentiableAt`, `VariationalAnalysis.subdifferential_coe_eq_singleton_of_hasGradientAt`, `VariationalAnalysis.subdifferential_coe_eq_singleton_gradient_of_differentiableAt`.
- `VariationalAnalysis.subdifferential_const_mul_pos`, `VariationalAnalysis.subdifferential_add_eq_of_continuousAt`, `VariationalAnalysis.subdifferential_finset_sum_pos_mul_of_continuousAt`, `VariationalAnalysis.subdifferential_finset_sum_pos_mul_of_subsingleton_not_continuousAt`, `VariationalAnalysis.subdifferential_add_eq_of_intrinsicInterior`, `VariationalAnalysis.subdifferential_finset_sum_pos_mul_of_intrinsicInterior`, `VariationalAnalysis.subdifferential_finset_sum_nonneg_mul`.
- `VariationalAnalysis.exists_proper_lsc_convex_subdifferential_add_strict_ssubset`, `VariationalAnalysis.exists_disjoint_convex_not_strictly_separable`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Rockafellar 1966](https://doi.org/10.1215/s0012-7094-66-03312-6), *Extension of Fenchel's duality theorem for convex functions*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*


### Moreau Smoothing of Convex Lipschitz Potentials

`PaperLib.Optimization.VariationalAnalysis.MoreauSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MoreauSmoothing.lean) · 23 public theorems · 0 definitions · 826 lines

Quantitative smoothing estimates, parameter-variation bounds, and proximal composition formulas for the Moreau–Yosida envelope $M_\mu(x) := \mathrm{re}(e_\mu \varphi(x))$ on a real Hilbert space $H$, built on `VariationalAnalysis.proximalOp`, `TauCeti.moreauYosida`, `TauCeti.subdifferential`, and `gradient`.

**Main declarations**

- Convex Lipschitz subdifferential and envelope bounds: `VariationalAnalysis.isProperPotential_coe`, `VariationalAnalysis.convex_epigraph_coe_of_convexOn`, `VariationalAnalysis.lowerSemicontinuous_coe_of_continuous`, `VariationalAnalysis.norm_le_of_mem_subdifferential_of_lipschitzWith`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_le`, `VariationalAnalysis.norm_sub_proximalOp_le_mul`, `VariationalAnalysis.lipschitzWith_toReal_moreauYosida`, `VariationalAnalysis.toReal_moreauYosida_le_self`, `VariationalAnalysis.sub_toReal_moreauYosida_le`.
- Parameter monotonicity and Lipschitz variation in the smoothing parameter: `VariationalAnalysis.toReal_moreauYosida_sub_nonneg`, `VariationalAnalysis.toReal_moreauYosida_sub_le_mul_sub`, `VariationalAnalysis.toReal_moreauYosida_sub_div_bounds`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_sub_le_one_sub_div`, `VariationalAnalysis.norm_gradient_toReal_moreauYosida_sub_le_div_sub_one`.
- Proximal composition of the Moreau envelope: `VariationalAnalysis.isProperPotential_moreauYosida`, `VariationalAnalysis.lowerSemicontinuous_moreauYosida`, `VariationalAnalysis.proximalOp_moreauYosida_eq`, `VariationalAnalysis.isMinOn_toReal_moreauYosida_add_quad_iff`, `VariationalAnalysis.smul_sub_proximalOp_moreauYosida_mem_subdifferential`, `VariationalAnalysis.norm_proximalOp_moreauYosida_sub_le`.
- Sharpness examples: `VariationalAnalysis.moreauSmoothing_mul_norm_exact`, `VariationalAnalysis.exists_nontrivial_moreauSmoothing_exact`, `VariationalAnalysis.exists_nontrivial_not_moreau_linear_bound`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*; [Beck & Teboulle 2012](https://doi.org/10.1137/100818327), *Smoothing and First Order Methods: A Unified Framework*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*


### Moving-Set Distance Calculus, Subdifferential Regularity, and Effros Measurability

`PaperLib.Optimization.VariationalAnalysis.MovingDistanceCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MovingDistanceCalculus.lean) · 17 public theorems · 2 definitions · 1,478 lines

In a real Hilbert space $H$, the distance function $d_S(z) = \inf_{a \in S} \|z - a\|$ to an arbitrary nonempty subset $S \subseteq H$ satisfies the Asplund identity $\frac{1}{2}\|z\|^2 - \frac{1}{2} d_S(z)^2 = \sup_{a \in S}(\langle z, a \rangle - \frac{1}{2}\|a\|^2)$, making $h_S(z) := \frac{1}{2}\|z\|^2 - \frac{1}{2} d_S(z)^2$ convex and locally Lipschitz. This module develops:

1. **Asplund distance potential and semiconcave distance subdifferentials**: `halfNormSqSubHalfInfDistSq`, global convexity (`convexOn_halfNormSqSubHalfInfDistSq`), the squared-distance Clarke directional derivative (`clarkeDirDeriv_halfInfDistSq`), and the convex subgradient / quadratic upper-bound characterization outside $S$ (`mem_clarkeGradSubdiff_infDist_iff_convexSubdiff`, `halfInfDistSq_sub_le_of_mem_clarkeGradSubdiff_infDist`).
2. **Moving-set distance absolute continuity and derivative inequality**: `isAbsolutelyContinuousOn_infDist_moving` and `hasDerivAt_infDist_moving_le` along absolutely continuous curves $z : [a, b] \to H$ under Lipschitz-in-state, absolutely-continuous-in-time distance variation.
3. **Joint norm-to-weak closed graph and upper hemicontinuity on equi-uniformly subsmooth families**: `mem_clarkeGradSubdiff_infDist_of_equiUniformlySubsmooth` and `upperHemicontinuous_clarkeGradSubdiff_infDist_toWeakSpace`.
4. **Effros measurability and scalar-multiplied weak upper hemicontinuity**: `isEffrosMeasurable_of_isClosed_weakGraph_closedBall`, `isEffrosMeasurable_clarkeGradSubdiff_infDist_moving`, `isEffrosMeasurable_smul_add`, `upperHemicontinuousAt_smul_add_toWeakSpace`, and `upperHemicontinuous_smul_add_toWeakSpace`, together with a moving half-space equality witness (`movingHalfspaceWitness`, `exists_movingHalfspace_deriv_witness`).

**Main declarations**

- `VariationalAnalysis.halfNormSqSubHalfInfDistSq`, `VariationalAnalysis.halfNormSqSubHalfInfDistSq_def`, `VariationalAnalysis.halfNormSqSubHalfInfDistSq_apply`, `VariationalAnalysis.convexOn_halfNormSqSubHalfInfDistSq`, `VariationalAnalysis.clarkeDirDeriv_halfInfDistSq`, `VariationalAnalysis.mem_clarkeGradSubdiff_infDist_iff_convexSubdiff`, `VariationalAnalysis.halfInfDistSq_sub_le_of_mem_clarkeGradSubdiff_infDist`.
- `VariationalAnalysis.isAbsolutelyContinuousOn_infDist_moving`, `VariationalAnalysis.hasDerivAt_infDist_moving_le`.
- `VariationalAnalysis.mem_clarkeGradSubdiff_infDist_of_equiUniformlySubsmooth`, `VariationalAnalysis.upperHemicontinuous_clarkeGradSubdiff_infDist_toWeakSpace`.
- `VariationalAnalysis.isEffrosMeasurable_of_isClosed_weakGraph_closedBall`, `VariationalAnalysis.isEffrosMeasurable_clarkeGradSubdiff_infDist_moving`, `VariationalAnalysis.isEffrosMeasurable_smul_add`, `VariationalAnalysis.upperHemicontinuousAt_smul_add_toWeakSpace`, `VariationalAnalysis.upperHemicontinuous_smul_add_toWeakSpace`.
- `VariationalAnalysis.movingHalfspaceWitness`, `VariationalAnalysis.movingHalfspaceWitness_apply`, `VariationalAnalysis.exists_movingHalfspace_deriv_witness`.

**Sources**: [Thibault 2003](https://doi.org/10.1016/s0022-0396(03)00129-3), *Sweeping process with regular and nonregular sets*; [Aussel, Daniilidis & Thibault 2004](https://doi.org/10.1090/s0002-9947-04-03718-3), *Subsmooth sets: Functional characterizations and related concepts*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Asplund 1973](https://doi.org/10.1090/s0002-9939-1973-0310150-x), *Differentiability of the metric projection in finite-dimensional Euclidean space*


### Nesterov–Scrimali Moving-Set Quasi-Variational Inequalities

`PaperLib.Optimization.VariationalAnalysis.MovingSetQVI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/MovingSetQVI.lean) · 49 public theorems · 2 definitions · 903 lines

This module develops the theory of moving-set quasi-variational inequalities `K x = c x + C` in real inner product and Hilbert spaces in `namespace Optimization`, following Nesterov and Scrimali (2011):

1. **Moving-set constraint multifunctions**: defines `Optimization.movingSet c C x := (c x + ·) '' C` together with additive-group membership (`y ∈ movingSet c C x ↔ y - c x ∈ C`), zero-center reduction (`movingSet (fun _ ↦ 0) C x = C`), preservation of nonemptiness, closedness, completeness, and convexity, and the moving-set quasi-variational inequality characterization `IsQuasiVariationalInequalitySol (movingSet c C) A xStar ↔ xStar - c xStar ∈ C ∧ ∀ u ∈ C, 0 ≤ ⟪A xStar, c xStar + u - xStar⟫_ℝ`.
2. **Translation equivariance and Nesterov–Scrimali projection stability**: proves translation equivariance `Metric.nearestPointProj ((v + ·) '' C) z = v + Metric.nearestPointProj C (z - v)`, collapses `Metric.nearestPointProj (movingSet c C x) z - Metric.nearestPointProj (movingSet c C y) z` into a difference of values of the firmly nonexpansive complement `id - Metric.nearestPointProj C`, and deduces the sharp `1`-Lipschitz center sensitivity bound `‖P_{c(x)+C}(z) - P_{c(y)+C}(z)‖ ≤ ‖c x - c y‖` without an extra factor of `2`.
3. **Unique solvability and the step-size squaring-trap converse**: proves the Nesterov–Scrimali unique-solvability theorem `Optimization.existsUnique_isQuasiVariationalInequalitySol_movingSet` under `lam + √(1 - μ ^ 2 / L ^ 2) < 1`, together with the converse step-window implication `Optimization.add_sqrt_lt_one_of_qviStepWindow_of_lt_one` showing that `lam < 1` makes the squared step-size inequality reversible.
4. **Closed-ball projection formulas and planar moving-ball witnesses**: computes the explicit radial projection formula `Metric.nearestPointProj (Metric.closedBall 0 r) z = (r / ‖z‖) • z` for `0 < r ≤ ‖z‖`, constructs positive contraction witnesses on `EuclideanSpace ℝ (Fin 2)` with `C = Metric.closedBall 0 1`, and proves that at `c x = (2 : ℝ) • x` (`lam = 2`, `μ = L = 1`) the quadratic discriminant `(1 : ℝ) ^ 2 - 1 ^ 2 * 2 * (2 - 2) = 1` is strictly positive and `|1 - 1 / 1 ^ 2| < √(1 ^ 2 - 1 ^ 2 * 2 * (2 - 2)) / 1 ^ 2` holds, yet the solution set equals `{0} ∪ Metric.sphere 0 1` and is non-singleton and non-convex.

**Main declarations**

- `Optimization.movingSet`, `Optimization.movingSet_def`, `Optimization.mem_movingSet_iff_exists`, `Optimization.add_mem_movingSet`, `Optimization.movingSet_nonempty`, `Optimization.movingSet_zero`, `Optimization.mem_movingSet_iff`, `Optimization.isClosed_movingSet`, `Optimization.isComplete_movingSet`, `Optimization.convex_movingSet`, `Optimization.isQuasiVariationalInequalitySol_movingSet_iff`.
- `Optimization.nearestPointProj_image_add_of_isComplete_convex`, `Optimization.nearestPointProj_movingSet_of_isComplete_convex`, `Optimization.nearestPointProj_image_add_of_isClosed_convex`, `Optimization.nearestPointProj_movingSet_of_isClosed_convex`, `Optimization.nearestPointProj_movingSet_sub_eq_id_sub`, `Optimization.norm_nearestPointProj_movingSet_sub_le_norm_sub`, `Optimization.norm_nearestPointProj_movingSet_sub_le`.
- `Optimization.qviForwardBackward_movingSet_of_isClosed_convex`, `Optimization.contractingWith_qviForwardBackward_movingSet`, `Optimization.existsUnique_isQuasiVariationalInequalitySol_movingSet`, `Optimization.le_of_isStronglyMonotoneOperator_of_lipschitz`, `Optimization.add_sqrt_lt_one_of_qviStepWindow_of_lt_one`, `Optimization.qviStepWindow_and_lt_one_iff`, `Optimization.existsUnique_isQuasiVariationalInequalitySol_movingSet_of_qviStepWindow`.
- `Optimization.nearestPointProj_closedBall_zero_of_norm_le`, `Optimization.nearestPointProj_closedBall_zero_of_le_norm`, `Optimization.nearestPointProj_closedBall_zero`, `Optimization.nearestPointProj_movingSet_closedBall_zero_of_le_norm`, `Optimization.isQuasiVariationalInequalitySol_movingSet_two_smul_closedBall_iff`, `Optimization.qviSolSet_movingSet_two_smul_closedBall`, `Optimization.planarMovingBallCenter`, `Optimization.planarMovingBallCenter_def`, `Optimization.planarMovingBallCenter_apply`, `Optimization.norm_planarMovingBallCenter_sub`, `Optimization.existsUnique_isQuasiVariationalInequalitySol_planarMovingBallCenter`, `Optimization.isQuasiVariationalInequalitySol_planarMovingBallCenter_iff`, `Optimization.qviSolSet_planarMovingBallCenter`, `Optimization.sub_planarMovingBallCenter_two_single`, `Optimization.norm_sub_planarMovingBallCenter_two_single`, `Optimization.existsUnique_isQuasiVariationalInequalitySol_movingSet_half_add_single`, `Optimization.isQuasiVariationalInequalitySol_movingSet_half_add_single_iff`, `Optimization.planarMovingBallTwoSmul_discriminant_pos`, `Optimization.planarMovingBallTwoSmul_stepWindow`, `Optimization.isQuasiVariationalInequalitySol_planarMovingBall_two_smul_zero`, `Optimization.isQuasiVariationalInequalitySol_planarMovingBall_two_smul_of_norm_eq_one`, `Optimization.isQuasiVariationalInequalitySol_planarMovingBall_two_smul_single`, `Optimization.isQuasiVariationalInequalitySol_planarMovingBall_two_smul_neg_single`, `Optimization.not_isQuasiVariationalInequalitySol_planarMovingBall_two_smul_half_single`, `Optimization.not_convex_qviSolSet_planarMovingBall_two_smul`, `Optimization.exists_multiple_isQuasiVariationalInequalitySol_movingSet_at_lam_two`.

**Sources**: [Nesterov & Scrimali 2011](https://doi.org/10.3934/dcds.2011.31.1383), *Solving strongly monotone variational and quasi-variational inequalities*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Facchinei & Kanzow 2009](https://doi.org/10.1007/s10479-009-0653-x), *Generalized Nash Equilibrium Problems*


### Metric Nearest-Point Projections and Zamfirescu's Almost-Everywhere Single-Valuedness

`PaperLib.Optimization.VariationalAnalysis.NearestPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/NearestPoint.lean) · 45 public theorems · 2 definitions · 598 lines

Nearest-point sets, single-valued metric projection selectors, convex and affine-subspace Hilbert-space projection theory, Zamfirescu's almost-everywhere single-valuedness theorem, and benchmark sharpness witnesses:

1. **Metric nearest-point sets**: `nearestPts` on pseudometric spaces, `Metric.infDist` characterization, closedness, unconditional boundedness, compactness and nonemptiness in proper spaces (`isCompact_nearestPts`, `nonempty_nearestPts_of_isClosed`), and singleton collapse on `S` in metric spaces (`nearestPts_eq_singleton_of_mem`).
2. **Single-valued metric projections**: `IsMetricProj` predicate, membership, optimality, idempotency, and existence on nonempty closed sets in proper spaces.
3. **Hilbert-space convex and affine specializations**: variational inequality characterization (`mem_nearestPts_iff_inner_le_zero_of_convex`), convex uniqueness and existence, firm nonexpansiveness (`IsMetricProj.isFirmlyNonexpansive_of_convex`), and affine-subspace orthogonality plus constancy along normal lines (`IsMetricProj.apply_eq_of_mem_affineSpan_pair`).
4. **Zamfirescu's almost-everywhere single-valuedness theorem**: deterministic Fréchet differentiability criterion (`subsingleton_nearestPts_of_differentiableAt_infDist`) on arbitrary real inner product spaces, combined with Rademacher's theorem in finite dimensions to prove `ae_subsingleton_nearestPts`, `measure_not_subsingleton_nearestPts_eq_zero`, and `ae_existsUnique_mem_nearestPts_of_isClosed` for every Haar measure.
5. **Benchmark and hypothesis-sharpness witnesses**: nonconvex two-point set `{-1, 1} ⊆ ℝ` exhibiting multi-valuedness at `0` alongside Lebesgue-null medial locus, plus non-closed open interval `(0, 1) ⊆ ℝ` with empty nearest-point set at `0`.

**Main declarations**

- `VariationalAnalysis.nearestPts`, `VariationalAnalysis.nearestPts_def`, `VariationalAnalysis.mem_nearestPts_iff`, `VariationalAnalysis.mem_nearestPts_iff_dist_eq_infDist`, `VariationalAnalysis.isClosed_nearestPts`, `VariationalAnalysis.isBounded_nearestPts`, `VariationalAnalysis.isCompact_nearestPts`, `VariationalAnalysis.nonempty_nearestPts_of_isClosed`.
- `VariationalAnalysis.IsMetricProj`, `VariationalAnalysis.isMetricProj_def`, `VariationalAnalysis.isMetricProj_iff`, `VariationalAnalysis.IsMetricProj.idempotent`, `VariationalAnalysis.exists_isMetricProj_of_isClosed`.
- `VariationalAnalysis.mem_nearestPts_iff_inner_le_zero_of_convex`, `VariationalAnalysis.subsingleton_nearestPts_of_convex`, `VariationalAnalysis.existsUnique_mem_nearestPts_of_isClosed_convex`, `VariationalAnalysis.IsMetricProj.isFirmlyNonexpansive_of_convex`, `VariationalAnalysis.isMetricProj_affineSubspace_of_orthogonal`, `VariationalAnalysis.nearestPts_affineSubspace_eq_singleton`, `VariationalAnalysis.IsMetricProj.apply_eq_of_mem_affineSpan_pair`.
- `VariationalAnalysis.subsingleton_nearestPts_of_differentiableAt_infDist`, `VariationalAnalysis.ae_subsingleton_nearestPts`, `VariationalAnalysis.measure_not_subsingleton_nearestPts_eq_zero`, `VariationalAnalysis.ae_existsUnique_mem_nearestPts_of_isClosed`.
- `VariationalAnalysis.nearestPts_pair_neg_one_one_zero`, `VariationalAnalysis.not_subsingleton_nearestPts_pair_neg_one_one_zero`, `VariationalAnalysis.volume_not_subsingleton_nearestPts_pair_neg_one_one`, `VariationalAnalysis.nearestPts_Ioo_zero_one_zero`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Borwein & Zhu 2005](https://doi.org/10.1007/0-387-28271-8), *Techniques of Variational Analysis*; [Phelps 1957](https://doi.org/10.1090/s0002-9939-1957-0087897-7), *Convex Sets and Nearest Points*; [Fitzpatrick & Phelps 1982](https://doi.org/10.1090/s0002-9947-1982-0645326-5), *Differentiability of the Metric Projection in Hilbert Space*; [Zamfirescu 1990](https://doi.org/10.1007/bf01188685), *The nearest point mapping is single valued nearly everywhere*; [Borwein & Fitzpatrick 1989](https://doi.org/10.4153/cjm-1989-032-7), *Existence Of Nearest Points In Banach Spaces*


### Regular Subdifferentials and Time Regularity of Nonconvex Moreau Envelopes

`PaperLib.Optimization.VariationalAnalysis.NonconvexMoreau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/NonconvexMoreau.lean) · 14 public theorems · 1 definitions · 647 lines

This module develops variational properties of the real Moreau–Yosida envelope `TauCeti.moreauEnvelope` and proximal operator `TauCeti.proximalMap` for possibly nonconvex real-valued functions `G : H → ℝ` on a real inner product space `H`, together with the regular (Fréchet) subdifferential of Rockafellar–Wets (`Optimization.regularSubdifferential`).

**Main declarations**

- `Optimization.regularSubdifferential`: the regular (Fréchet) subdifferential $\hat{\partial} G(x)$ of a real-valued function $G : H \to \mathbb{R}$ on a real inner product space $H$.
- `Optimization.smul_sub_mem_regularSubdifferential_of_mem_resolvent`: for $G : H \to \mathbb{R}$, $\tau > 0$, and $p \in \mathrm{prox}_{\tau G}(x)$, $\tau^{-1}(x - p) \in \hat{\partial} G(p)$.
- `Optimization.moreauYosida_coe_eq_iInf`, `Optimization.moreauEnvelope_coe_eq_sInf`, `Optimization.nonempty_moreauYosidaResolvent_of_coercive`, `Optimization.moreauEnvelope_coe_eq_add_div`, and `Optimization.moreauEnvelope_coe_le_add_div`: infimal formulation, proximal attainment, and quadratic upper bounds for bounded-below, continuous, coercive functions on proper real inner product spaces.
- `Optimization.continuousOn_proximalMap_time`, `Optimization.hasDerivAt_moreauEnvelope_time`, and `Optimization.hamiltonJacobi_moreauEnvelope_of_hasGradientAt`: continuity of $t \mapsto \mathrm{prox}_{t G}(x)$, differentiability of $t \mapsto M_G^t(x)$ with derivative $-\frac{1}{2 t^2} \|x - \mathrm{prox}_{t G}(x)\|^2$, and the Hamilton–Jacobi identity on $(0, t_{\max})$ under single-valuedness of the resolvent.
- `Optimization.regularSubdifferential_eq_singleton_of_hasGradientAt` and `Optimization.moreauEnvelope_abs_smul`: Fréchet-differentiable singleton characterization of $\hat{\partial} G(x)$ and closed-form Huber formula for $G(x) = c |x|$ on $\mathbb{R}$.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hare & Sagastizábal 2007](https://doi.org/10.1007/s10107-007-0124-6), *Computing proximal points of nonconvex functions*; [Davis & Drusvyatskiy 2019](https://doi.org/10.1137/18m1178244), *Stochastic Model-Based Minimization of Weakly Convex Functions*


### Arbitrary-Norm Distance Subdifferentials and Convex-Composite Chain Rules

`PaperLib.Optimization.VariationalAnalysis.NormDistanceSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/NormDistanceSubdiff.lean) · 42 public theorems · 4 definitions · 1,001 lines

Subdifferential calculus for definite norms, arbitrary-norm distance functions and their set-valued metric projections (`Seminorm.projSet`), and exact chain and sum rules for smooth convex-composite functions on real inner product spaces.

**Main declarations**

- `VariationalAnalysis.normInfDist`, `VariationalAnalysis.abs_normInfDist_sub_le`, `VariationalAnalysis.convexOn_normInfDist`, `VariationalAnalysis.mem_projSet_iff_normInfDist`: arbitrary-norm distance function on real vector spaces, nonexpansiveness, convexity, and equivalence with `Seminorm.projSet`.
- `VariationalAnalysis.exists_norm_equiv_bounds`, `VariationalAnalysis.normInfDist_lipschitzWith`, `VariationalAnalysis.continuous_normInfDist`, `VariationalAnalysis.nonempty_projSet`, `VariationalAnalysis.normInfDist_eq_zero_iff`, `VariationalAnalysis.mem_projSet_of_tendsto`, `VariationalAnalysis.normInfDist_eq_infDist_of_normSeminorm`: norm equivalence, continuity, projection attainment, and outer semicontinuity on real normed spaces.
- `VariationalAnalysis.dualNormVal`, `VariationalAnalysis.isDualNormPair_dualNormVal`, `VariationalAnalysis.mem_innerLimitingSubdiff_seminorm_iff`: Riesz-identified dual norm via `PaperLib.Convex.dualNorm`, duality pairing with `TauCeti.IsDualNormPair`, and exact subdifferential of a definite seminorm.
- `VariationalAnalysis.innerLimitingSubdiff_normInfDist_of_mem`, `VariationalAnalysis.innerLimitingSubdiff_normInfDist_of_notMem`, `VariationalAnalysis.dualNormVal_eq_one_and_mem_normalCone_of_mem_subdiff_normInfDist_of_notMem`: exact subdifferential of the arbitrary-norm distance to a closed convex set.
- `VariationalAnalysis.adjoint_mem_innerFrechetSubdiff_convex_comp`, `VariationalAnalysis.innerLimitingSubdiff_convex_comp_eq`, `VariationalAnalysis.innerLimitingSubdiff_add_convex_comp_eq`: exact chain rule and additive sum rule for smooth convex-composite functions.
- `VariationalAnalysis.l1SeminormFin2`, `VariationalAnalysis.nonnegOrthantFin2`: concrete witness in two-dimensional Euclidean space with the $\ell_1$ norm and nonnegative orthant.

**Sources**: [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Mordukhovich & Nam 2022](https://doi.org/10.1007/978-3-030-94785-9), *Convex Analysis and Beyond*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Mordukhovich & Nam 2005](https://doi.org/10.1007/s10107-005-0632-1), *Subgradient of distance functions with applications to Lipschitzian stability*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*


### Regular and Limiting Normal Cones, Regular Subdifferentials, and Variational Regularity

`PaperLib.Optimization.VariationalAnalysis.NormalCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/NormalCone.lean) · 53 public theorems · 7 definitions · 910 lines

This module develops local first-order variational geometry in real normed spaces via Fréchet (regular) normal cones, norm-limiting normal cones, normal regularity, and Fréchet (regular) subdifferentials of extended-real functionals:

1. **Dual pairing, normal cones, and Fréchet subdifferentials**: `evalPairing`, `frechetNormalCone`, `limitingNormalCone`, `IsNormallyRegularAt`, and `frechetSubdiff`.
2. **Structure, contingent polarity, and convex exactness**: closed convex cone structure of `frechetNormalCone`, closed cone and closure properties of `limitingNormalCone`, interior and open-set vanishing, polarity against `tangentConeAt ℝ≥0 S x`, and convex exactness.
3. **Subdifferential calculus and epigraphical geometry**: norm-closedness and convexity of `frechetSubdiff`, unconstrained and smooth constrained Fermat rules, superadditivity, smooth perturbation invariance, epigraphical normal-cone equivalence via `epigraphLinear`, and agreement with `TauCeti.subdifferential (evalPairing E)` under epigraphical convexity.
4. **Coordinate-axes nonregularity and nonconvex limiting normal cone witness**: on `EuclideanSpace ℝ (Fin 2)`, `coordAxesSet` has trivial Fréchet normal cone `{0}` at `0` and nonconvex cross limiting normal cone, witnessing failure of normal regularity alongside normal regularity of closed Euclidean balls.

**Main declarations**

- `VariationalAnalysis.evalPairing`, `VariationalAnalysis.frechetNormalCone`, `VariationalAnalysis.limitingNormalCone`, `VariationalAnalysis.IsNormallyRegularAt`, `VariationalAnalysis.frechetSubdiff`, `VariationalAnalysis.epigraphLinear`, `VariationalAnalysis.coordAxesSet`.
- `VariationalAnalysis.apply_nonpos_of_mem_frechetNormalCone_of_mem_tangentConeAt`, `VariationalAnalysis.mem_frechetNormalCone_iff_of_convex`, `VariationalAnalysis.limitingNormalCone_eq_frechetNormalCone_of_convex`, `VariationalAnalysis.Convex.isNormallyRegularAt`.
- `VariationalAnalysis.neg_mem_frechetNormalCone_of_isLocalMinOn_hasFDerivAt`, `VariationalAnalysis.mem_frechetSubdiff_add_coe_iff_of_hasFDerivAt`, `VariationalAnalysis.mem_frechetSubdiff_iff_epigraphLinear_mem_frechetNormalCone`, `VariationalAnalysis.frechetSubdiff_eq_subdifferential_of_convex_epigraph`.
- `VariationalAnalysis.frechetNormalCone_coordAxesSet_zero`, `VariationalAnalysis.mem_limitingNormalCone_coordAxesSet_zero_iff`, `VariationalAnalysis.not_isNormallyRegularAt_coordAxesSet_zero`, `VariationalAnalysis.not_convex_limitingNormalCone_coordAxesSet_zero`, `VariationalAnalysis.isNormallyRegularAt_closedBall`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 1976](https://doi.org/10.1016/0021-8928(76)90136-2), *Maximum principle in the problem of time optimal response with nonsmooth constraints*; [Kruger 2003](https://doi.org/10.1023/a:1023673105317), *On Fréchet Subdifferentials*; [Penot 2012](https://doi.org/10.1007/978-1-4614-4538-8), *Calculus Without Derivatives*


### Normal Cone Calculus, Riesz Identification, and Proximal Normals

`PaperLib.Optimization.VariationalAnalysis.NormalConeCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/NormalConeCalculus.lean) · 56 public theorems · 2 definitions · 846 lines

This module extends `PaperLib.Optimization.VariationalAnalysis.NormalCone` with calculus rules for Fréchet and norm-limiting normal cones, explicit constraint cones, the inner-product Riesz bridge, and the proximal-to-Fréchet normal inclusion:

1. **Linear equivalence transport and product rules**: transport along continuous linear equivalences, binary product rules on `E × F`, and finite-indexed product rules on `∀ i, E i`.
2. **Explicit constraint cones**: exact Fréchet and limiting normal cones for `Set.univ`, singletons `{x₀}`, lower half-lines `Set.Iic K ⊆ ℝ`, linear subspaces `W : Submodule ℝ E`, and diagonals `Set.diagonal E ⊆ E × E`.
3. **Hilbert-space Riesz bridge and proximal normals**: `innerFrechetNormalCone` and `innerLimitingNormalCone`, sequential characterization in complete inner product spaces, explicit primal cones (`univ`, `{x₀}`, `Iic K`, subspaces, `WithLp 2 (E × F)`, diagonals, `PiLp 2 E`), proximal-to-Fréchet inclusion, and nearest-point existence in proper spaces.
4. **Non-vacuity witnesses**: positive and negative witnesses on `ℝ` and `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `VariationalAnalysis.mem_frechetNormalCone_preimage_iff`, `VariationalAnalysis.mem_limitingNormalCone_preimage_iff`, `VariationalAnalysis.mem_frechetNormalCone_prod_iff`, `VariationalAnalysis.mem_limitingNormalCone_prod_iff`, `VariationalAnalysis.mem_frechetNormalCone_pi_iff`, `VariationalAnalysis.mem_limitingNormalCone_pi_iff`.
- `VariationalAnalysis.frechetNormalCone_univ`, `VariationalAnalysis.limitingNormalCone_univ`, `VariationalAnalysis.frechetNormalCone_singleton_self`, `VariationalAnalysis.limitingNormalCone_singleton_self`, `VariationalAnalysis.mem_frechetNormalCone_Iic_iff`, `VariationalAnalysis.mem_limitingNormalCone_Iic_iff`, `VariationalAnalysis.mem_frechetNormalCone_submodule_iff`, `VariationalAnalysis.mem_limitingNormalCone_submodule_iff_mem_closure`, `VariationalAnalysis.mem_limitingNormalCone_submodule_iff`, `VariationalAnalysis.mem_frechetNormalCone_diagonal_iff`, `VariationalAnalysis.mem_limitingNormalCone_diagonal_iff`.
- `VariationalAnalysis.innerFrechetNormalCone`, `VariationalAnalysis.innerLimitingNormalCone`, `VariationalAnalysis.mem_innerLimitingNormalCone_iff_exists_seq`, `VariationalAnalysis.mem_innerLimitingNormalCone_Iic_iff`, `VariationalAnalysis.mem_innerLimitingNormalCone_prodLp_iff`, `VariationalAnalysis.mem_innerLimitingNormalCone_diagonal_iff`, `VariationalAnalysis.mem_innerLimitingNormalCone_piLp_iff`, `VariationalAnalysis.sub_mem_innerFrechetNormalCone_of_isMinOn_norm`, `VariationalAnalysis.sub_mem_innerLimitingNormalCone_of_isMinOn_norm`, `VariationalAnalysis.exists_mem_innerFrechetNormalCone_of_isClosed`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Mordukhovich 2018](https://doi.org/10.1007/978-3-319-92775-6), *Variational Analysis and Applications*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*


### Extended-Real Ekeland Principle, Normal Cone Intersection, and L.S.C. Sum Rules

`PaperLib.Optimization.VariationalAnalysis.NormalIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/NormalIntersection.lean) · 17 public theorems · 2 definitions · 1,454 lines

Extends `PaperLib.Optimization.VariationalAnalysis.LimitingSumRule` with foundational finite-dimensional variational rules needed for asymptotic and unconstrained error-bound analysis:

1. **Extended-real Ekeland variational principle**: `VariationalAnalysis.exists_ereal_add_mul_dist_le_and_lt_add_mul_dist` and the closed-subset two-parameter variant `exists_ekeland_ereal_two_param_on` for lower semicontinuous functionals `φ : X → EReal` avoiding `⊥` and bounded below by a real constant.
2. **Distance Fréchet subdifferential & local monotonicity**: `innerFrechetSubdiff_infDist_eq_innerFrechetNormalCone_inter_closedBall` (Mordukhovich Cor. 1.96) and `innerFrechetSubdiff_mono_of_eventually_le`.
3. **Finite-dimensional normal cone intersection rules**: binary (`innerLimitingNormalCone_inter_subset`) and finite-indexed (`innerLimitingNormalCone_biInter_subset`, `innerLimitingNormalCone_iInter_subset`) normal cone intersection inclusions for locally closed sets under normal qualification.
4. **Lower semicontinuous Mordukhovich sum rules**: binary limiting and horizon subdifferential sum rules (`innerLimitingSubdiff_add_subset_of_horizon`, `innerHorizonSubdiff_add_subset_of_horizon`), their global lower-semicontinuous counterparts, and the finite-sum horizon rule (`innerHorizonSubdiff_sum_ereal_subset`) under locally Lipschitz perturbations.
5. **Non-vacuity and sharpness witnesses**: concrete half-space normal intersection witness and boundary sharpness counterexample on `ℝ`.

**Main declarations**

- `VariationalAnalysis.exists_ereal_add_mul_dist_le_and_lt_add_mul_dist`, `VariationalAnalysis.exists_ekeland_ereal_two_param_on`.
- `VariationalAnalysis.innerFrechetSubdiff_infDist_eq_innerFrechetNormalCone_inter_closedBall`, `VariationalAnalysis.innerFrechetSubdiff_mono_of_eventually_le`, `VariationalAnalysis.horizonSubdiff_congr_nhds`, `VariationalAnalysis.innerHorizonSubdiff_congr_nhds`, `VariationalAnalysis.mem_innerHorizonSubdiff_iff_prodLp_mem_innerLimitingNormalCone_epigraph`.
- `VariationalAnalysis.innerLimitingNormalCone_inter_subset`, `VariationalAnalysis.innerLimitingNormalCone_biInter_subset`, `VariationalAnalysis.innerLimitingNormalCone_iInter_subset`.
- `VariationalAnalysis.innerLimitingSubdiff_add_subset_of_horizon`, `VariationalAnalysis.innerHorizonSubdiff_add_subset_of_horizon`, `VariationalAnalysis.innerLimitingSubdiff_add_subset_of_lowerSemicontinuous`, `VariationalAnalysis.innerHorizonSubdiff_add_subset_of_lowerSemicontinuous`, `VariationalAnalysis.innerHorizonSubdiff_sum_ereal_subset`.

**Sources**: [Mordukhovich 2006](https://doi.org/10.1007/3-540-31247-1), *Variational Analysis and Generalized Differentiation I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*


### Nonsmooth O-Minimal Kurdyka–Łojasiewicz Theorem

`PaperLib.Optimization.VariationalAnalysis.OMinimalKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/OMinimalKL.lean) · 22 public theorems · 2 definitions · 1,471 lines

This module proves the **Bolte–Daniilidis–Lewis Nonsmooth O-Minimal Kurdyka–Łojasiewicz (`KL`) Theorem** for arbitrary geometric o-minimal structures `D : Real.OMinimalStructure` on `ℝ` (under standard Lean axioms), together with its specialization to `Real.anExpOMinimalStructure` ($\mathbb{R}_{\mathrm{an}, \exp}$):

1. `VariationalAnalysis.IsDefinableEReal` and closure under real definable functions, constants, polynomials, characteristic indicators, extended-real addition, linear pullbacks, coordinate reindexing, o-minimal enlargement (`isDefinableEReal_of_le`), and semialgebraic inclusion.
2. First-order definability of the Fréchet subdifferential graph in any `D : Real.OMinimalStructure` and definable Skolem curve selection along near-minimal dual-norm subgradients.
3. Bounded o-minimal curve asymptotics $t \|\gamma'(t)\|_\infty \to 0$ as $t \to 0^+$ without polynomial boundedness and Kurdyka's (1998) integral desingularizer $\psi(r) = \int_0^r g^{-1}$.
4. Local concave desingularizer existence (`exists_desingularizing_subdiffKL_of_isDefinableEReal`), `HasLocalSubdiffKLAt`, `IsSubdiffKLFun`, coordinate-free finite-dimensional invariance, specialization to `Real.anExpOMinimalStructure`, and non-vacuity / sharpness witnesses.

**Main declarations**

- `VariationalAnalysis.IsDefinableEReal`, `VariationalAnalysis.isDefinableEReal_def`, `VariationalAnalysis.isDefinableEReal_iff`, `VariationalAnalysis.isDefinableEReal_coe`, `VariationalAnalysis.isDefinableEReal_const`, `VariationalAnalysis.isDefinableEReal_mvPolynomial`, `VariationalAnalysis.isDefinableEReal_charIndicator`, `VariationalAnalysis.isDefinableEReal_add`, `VariationalAnalysis.isDefinableEReal_comp_linearMap`, `VariationalAnalysis.isDefinableEReal_comp_linearEquiv`, `VariationalAnalysis.isDefinableEReal_preimage_coord`, `VariationalAnalysis.isDefinableEReal_of_le`, `VariationalAnalysis.isDefinable_of_isSemialgebraic`, `VariationalAnalysis.isDefinableEReal_of_isSemialgebraicEReal`.
- `VariationalAnalysis.exists_desingularizing_subdiffKL_of_isDefinableEReal`, `VariationalAnalysis.hasLocalSubdiffKLAt_of_isDefinableEReal`, `VariationalAnalysis.isSubdiffKLFun_of_isDefinableEReal`, `VariationalAnalysis.isSubdiffKLFun_of_isDefinableEReal_comp`, `VariationalAnalysis.isSubdiffKLFun_of_isAnExpDefinableEReal`, `VariationalAnalysis.isSubdiffKLFun_of_isAnExpDefinableEReal_comp`.
- `VariationalAnalysis.exists_nontrivial_isDefinableEReal`, `VariationalAnalysis.exists_nontrivial_isDefinableEReal_anExp`, `VariationalAnalysis.exists_nontrivial_not_isDefinableEReal`.

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Kurdyka 1998](https://doi.org/10.5802/aif.1638), *On gradients of functions definable in o-minimal structures*; [Bolte, Daniilidis, Lewis & Shiota 2007](https://doi.org/10.1137/060670080), *Clarke Subgradients of Stratifiable Functions*; [Bolte, Daniilidis & Lewis 2007](https://doi.org/10.1137/050644641), *The Łojasiewicz Inequality for Nonsmooth Subanalytic Functions with Applications to Subgradient Dynamical Systems*


### One-Dimensional Convex Subdifferentials, Directional Derivatives, and Domain Regularity

`PaperLib.Optimization.VariationalAnalysis.OneDimSubdifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/OneDimSubdifferential.lean) · 30 public theorems · 3 definitions · 783 lines

Order-theoretic one-sided directional derivatives, subdifferential interval characterizations, endpoint ray geometry, effective-domain continuity, and punctured-infimum invariance for extended-real convex functions $\varphi : \mathbb{R} \to \overline{\mathbb{R}}$, proved under standard Lean axioms:

- For any proper convex $\varphi : \mathbb{R} \to \overline{\mathbb{R}}$ and $x \in \mathrm{dom}\,\varphi$, the extended-real difference quotient $\varepsilon \mapsto (\varphi(x + \varepsilon) - \varphi(x)) / \varepsilon$ is nondecreasing on $(-\infty, 0)$ and on $(0, +\infty)$, so the left and right limits $\partial_- \varphi(x)$ and $\partial_+ \varphi(x)$ exist in $\overline{\mathbb{R}}$, satisfy $\partial_- \varphi(x) \le \partial_+ \varphi(x)$ (with finiteness on $\mathrm{int}(\mathrm{dom}\,\varphi)$ and $\partial_+ \varphi(x) \le \partial_- \varphi(x')$ for $x < x'$), and characterize the subdifferential across the entire effective domain via $\partial \varphi(x) = \{v \in \mathbb{R} : \partial_- \varphi(x) \le v \le \partial_+ \varphi(x)\}$.
- At interior points of $\mathrm{dom}\,\varphi$, $\partial \varphi(x)$ coincides with the compact interval $[\varphi'_{-}(x), \varphi'_{+}(x)]$ of the finite real restriction; at domain endpoints, subgradients generate unbounded rays, so nonempty boundedness of $\partial \varphi(x)$ characterizes $\mathrm{int}(\mathrm{dom}\,\varphi)$.
- Every $\varphi \in \Gamma_0(\mathbb{R})$ is continuous on its entire effective domain (both in $\overline{\mathbb{R}}$ and after real projection), and single-point puncturing preserves the global infimum whenever $|\mathrm{dom}\,\varphi| \ge 2$.

**Main declarations**

- `VariationalAnalysis.diffQuotientEReal`, `VariationalAnalysis.leftDerivEReal`, `VariationalAnalysis.rightDerivEReal`: extended-real difference quotient and one-sided derivatives on $\mathbb{R}$.
- `VariationalAnalysis.monotoneOn_diffQuotientEReal_Iio`, `VariationalAnalysis.monotoneOn_diffQuotientEReal_Ioi`, `VariationalAnalysis.leftDerivEReal_eq_iSup`, `VariationalAnalysis.rightDerivEReal_eq_iInf`, `VariationalAnalysis.tendsto_diffQuotientEReal_leftDerivEReal`, `VariationalAnalysis.tendsto_diffQuotientEReal_rightDerivEReal`, `VariationalAnalysis.leftDerivEReal_le_rightDerivEReal`, `VariationalAnalysis.leftDerivEReal_gt_bot_of_mem_interior`, `VariationalAnalysis.rightDerivEReal_lt_top_of_mem_interior`, `VariationalAnalysis.rightDerivEReal_le_leftDerivEReal_of_lt`: existence, ordering, interior finiteness, and monotonicity of one-sided derivatives.
- `VariationalAnalysis.subdifferential_innerₗ_eq_setOf_leftDerivEReal_rightDerivEReal`, `VariationalAnalysis.subdifferential_innerₗ_eq_Icc_of_mem_interior`, `VariationalAnalysis.nonempty_subdifferential_innerₗ_of_mem_interior`, `VariationalAnalysis.isBounded_subdifferential_innerₗ_of_mem_interior`: full-domain and interior interval characterizations of $\partial \varphi(x)$.
- `VariationalAnalysis.Ici_subset_subdifferential_of_rightEndpoint`, `VariationalAnalysis.not_bddAbove_subdifferential_of_rightEndpoint`, `VariationalAnalysis.Iic_subset_subdifferential_of_leftEndpoint`, `VariationalAnalysis.not_bddBelow_subdifferential_of_leftEndpoint`, `VariationalAnalysis.mem_interior_effectiveDomain_of_bdd_subdifferential`, `VariationalAnalysis.iSup_subdifferential_le_iInf_subdifferential`: endpoint rays, interior boundedness criterion, and subgradient monotonicity.
- `VariationalAnalysis.continuousOn_toReal_effectiveDomain`, `VariationalAnalysis.continuousOn_effectiveDomain`, `VariationalAnalysis.iInf_punctured_eq_iInf`: effective-domain continuity and punctured infima.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Majorization Orbits and Subdifferentials of Order-Statistic Functions

`PaperLib.Optimization.VariationalAnalysis.OrderStatisticSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/OrderStatisticSubdiff.lean) · 34 public theorems · 7 definitions · 1,387 lines

This module establishes two reusable bridges in finite-dimensional variational and convex analysis:

1. **Majorization and permutation-orbit convex hulls**: equivalence between `TauCeti.MajorizedBy` and membership in the convex hull of the coordinate-permutation orbit (both on `Fin r → ℝ` and on `EuclideanSpace ℝ (Fin r)`), together with a block / stabilizer-orbit majorization characterization for `stabPerm x := {σ : Equiv.Perm (Fin r) | x ∘ σ = x}`.
2. **The $k$-th largest coordinate function and its generalized subdifferentials**: the order-statistic functional `kthLargest k u := TauCeti.decSort u.ofLp k` on `EuclideanSpace ℝ (Fin r)`, its permutation invariance and `1`-Lipschitz continuity, the active index-set decomposition (`activeEqIdx`, `activeGtIdx`, `activeGeIdx`, `activeCount`), and exact formulas for its Clarke generalized gradient, Fréchet subdifferential, and Mordukhovich limiting subdifferential.
3. **Nontrivial witnesses**: concrete `Fin 2` and `Fin 3` witnesses separating the Fréchet, limiting, and Clarke subdifferentials of `kthLargest` as well as verifying stabilizer-orbit membership.

**Main declarations**

- `VariationalAnalysis.convex_majorizedBy`, `VariationalAnalysis.majorizedBy_iff_mem_convexHull_perm`, `VariationalAnalysis.majorizedBy_iff_mem_convexHull_perm_euclideanSpace`, `VariationalAnalysis.stabPerm`, `VariationalAnalysis.mem_convexHull_stabilizer_of_block_majorized`, `VariationalAnalysis.mem_convexHull_stabilizer_iff_block_majorized`, `VariationalAnalysis.mem_convexHull_stabilizer_of_block_majorized_euclideanSpace`, `VariationalAnalysis.mem_convexHull_stabilizer_iff_block_majorized_euclideanSpace`.
- `VariationalAnalysis.kthLargest`, `VariationalAnalysis.kthLargest_comp_perm`, `VariationalAnalysis.kthLargest_mono`, `VariationalAnalysis.lipschitzWith_one_kthLargest`.
- `VariationalAnalysis.activeEqIdx`, `VariationalAnalysis.activeGtIdx`, `VariationalAnalysis.activeGeIdx`, `VariationalAnalysis.activeCount`, `VariationalAnalysis.activeGtIdx_card_le`, `VariationalAnalysis.lt_activeGeIdx_card`, `VariationalAnalysis.one_le_activeCount`, `VariationalAnalysis.activeEqIdx_nonempty`.
- `VariationalAnalysis.clarkeGradSubdiff_kthLargest`, `VariationalAnalysis.clarkeGradSubdiff_kthLargest_eq_convexHull`, `VariationalAnalysis.frechetSubdiff_kthLargest`, `VariationalAnalysis.limitingSubdiff_kthLargest`.
- `VariationalAnalysis.frechetSubdiff_kthLargest_fin2_one_eq_empty`, `VariationalAnalysis.limitingSubdiff_kthLargest_fin2_one_witness`, `VariationalAnalysis.clarkeGradSubdiff_kthLargest_fin2_one_witness`, `VariationalAnalysis.frechetSubdiff_kthLargest_fin2_zero_witness`, `VariationalAnalysis.exists_nontrivial_stabilizer_block_majorized`.

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Lewis 1996](https://doi.org/10.1137/0806009), *Convex Analysis on the Hermitian Matrices*; [Rado 1952](https://doi.org/10.1112/jlms/s1-27.1.1), *An Inequality*


### Origin-Minimized Fenchel Conjugates, Radial Monotonicity, and Coercive Attainment

`PaperLib.Optimization.VariationalAnalysis.OriginConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/OriginConjugate.lean) · 9 public theorems · 0 definitions · 347 lines

Foundational properties of Legendre–Fenchel conjugates and extended-real convex potentials minimized at the origin, radial monotonicity and strict monotonicity on nonnegative rays, even conjugate symmetry, non-degenerate effective domains of conjugates on `ℝ`, right-hand continuity along line segments in `Γ₀(E)`, and global minimum attainment for proper, lower semicontinuous, coercive functionals on finite-dimensional normed spaces, all proved under standard Lean axioms.

**Main results**

- `PaperLib.VariationalAnalysis.fenchelConjugate_zero_of_isMinZero`, `PaperLib.VariationalAnalysis.fenchelConjugate_nonneg_of_isMinZero`: value at the origin and global nonnegativity of the Fenchel conjugate of a nonnegative potential vanishing at `0`.
- `PaperLib.VariationalAnalysis.fenchelConjugate_neg_of_even`: evenness of the Fenchel conjugate of an even potential.
- `PaperLib.VariationalAnalysis.monotoneOn_nonneg_of_convex_isMinZero`, `PaperLib.VariationalAnalysis.strictMonoOn_of_pos_of_convex_isMinZero`: monotonicity and positivity-driven strict monotonicity on `[0, ∞) ∩ dom ψ` for convex potentials minimized at `0`.
- `PaperLib.VariationalAnalysis.exists_pos_mem_effectiveDomain_fenchelConjugate`, `PaperLib.VariationalAnalysis.exists_pos_Icc_subset_effectiveDomain_fenchelConjugate`: existence of a positive point and compact interval `[0, u]` in the effective domain of `φ⋆` for non-identically-zero `φ ∈ Γ₀(ℝ)` minimized at `0`.
- `PaperLib.VariationalAnalysis.tendsto_line_segment_of_inGamma0`: continuity from the right along a line segment inside `dom F` for `F ∈ Γ₀(E)`.
- `PaperLib.VariationalAnalysis.exists_isMinOn_of_isCoercive_lsc`: existence of a global minimizer on a finite-dimensional real normed space for any proper, lower semicontinuous, coercive functional.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zalinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*


### Parabolic Subderivatives, Parabolic Derivability, and Parabolic Regularity

`PaperLib.Optimization.VariationalAnalysis.ParabolicSubderivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParabolicSubderivative.lean) · 46 public theorems · 8 definitions · 1,401 lines

Second-order parabolic variational analysis of sets and extended-real functions on real normed and inner product spaces, following Rockafellar–Wets (Ch. 13) and Mohammadi–Sarabi (2020):

1. Parabolic derivability (`IsParabolicallyDerivableAtFor`), inner second-order tangent characterization, and polyhedra.
2. Parabolic subderivatives (`parabolicSubderiv`), parabolic epi-differentiability (`IsParabolicallyEpiDiffAtFor`), and parabolic regularity (`IsParabolicallyRegularAtFor`, `IsParabolicallyRegularSetAtFor`), with local congruence, lsc, and `limsup`/`liminf` criteria.
3. Fundamental inequality (Rockafellar–Wets Prop. 13.64), attainment and infimal formulas (Mohammadi–Sarabi Prop. 3.6), and twice epi-differentiability (Thm. 3.8).
4. Domain-Lipschitz functions and indicators (Props. 2.2, 4.1): effective domains of `subderiv` and `parabolicSubderiv`, parabolic derivability of `{x | f x ≠ ⊤}`, and indicator calculus.
5. Epi-convergence and convexity of `parabolicSubderiv` (Rockafellar–Wets Ex. 13.59, 13.62).
6. Polyhedral and concrete witnesses (nonpositive orthant in `EuclideanSpace ℝ (Fin m)`, `parabolaDyadicSet`, and `x ↦ -|x|` at `0`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsParabolicallyDerivableAtFor`, `isParabolicallyDerivableAtFor_def`, `isParabolicallyDerivableAtFor_iff`, `IsParabolicallyDerivableAtFor.nonempty_secondOrderTangentSet`, `IsParabolicallyDerivableAtFor.mem_set`, `isParabolicallyDerivableAtFor_iff_innerSecondOrderTangentSet`, `isParabolicallyDerivableAtFor_polyhedron`, `parabolicDiffQuotient`, `parabolicDiffQuotient_def`, `parabolicDiffQuotient_apply`, `parabolicSubderiv`, `parabolicSubderiv_def`, `parabolicSubderiv_apply`, `IsParabolicallyEpiDiffAtFor`, `isParabolicallyEpiDiffAtFor_def`, `isParabolicallyEpiDiffAtFor_iff`, `parabolicSubderiv_congr_nhds`, `parabolicSubderiv_le_liminf_seq`, `lowerSemicontinuous_parabolicSubderiv`, `isParabolicallyEpiDiffAtFor_iff_limsup`, `isParabolicallyEpiDiffAtFor_iff_liminf`, `IsParabolicallyRegularAtFor`, `isParabolicallyRegularAtFor_def`, `isParabolicallyRegularAtFor_iff`, `IsParabolicallyRegularSetAtFor`, `isParabolicallyRegularSetAtFor_def`, `isParabolicallyRegularSetAtFor_iff`, `secondDiffQuotient_eq_parabolicDiffQuotient_sub_inner`, `secondSubderiv_le_parabolicSubderiv_sub_inner`, `exists_parabolicSubderiv_eq_secondSubderiv_of_isParabolicallyRegularAtFor`, `isParabolicallyRegularAtFor_iff_exists_parabolicSubderiv`, `secondSubderiv_eq_iInf_parabolicSubderiv_of_isParabolicallyRegularAtFor`, `isTwiceEpiDiffAtFor_of_isParabolicallyRegularAtFor`, `subderiv_ne_bot_of_lipschitzOn_dom`, `dom_subderiv_eq_posTangentConeAt_dom`, `dom_parabolicSubderiv_subset_secondOrderTangentSet_dom`, `dom_parabolicSubderiv_eq_secondOrderTangentSet_dom`, `isParabolicallyDerivableAtFor_dom_of_isParabolicallyEpiDiffAtFor`, `subderiv_charIndicator`, `parabolicSubderiv_charIndicator` …

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Mohammadi & Sarabi 2020](https://doi.org/10.1137/19m1300066), *Twice Epi-Differentiability of Extended-Real-Valued Functions with Applications in Composite Optimization*; [Rockafellar 1988](https://doi.org/10.1090/s0002-9947-1988-0936806-9), *First- and Second-Order Epi-Differentiability in Nonlinear Programming*


### Parametric Minimization, Subdifferentiation of Value Functions, and Proximal Convergence

`PaperLib.Optimization.VariationalAnalysis.ParametricMinimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParametricMinimization.lean) · 42 public theorems · 4 definitions · 1,247 lines

This module develops nonsmooth parametric optimization and proximal limit theory on real normed and inner product spaces, built on `VariationalAnalysis.IsLevelBoundedLocallyUniformly`, `VariationalAnalysis.frechetSubdiff`, `VariationalAnalysis.limitingSubdiff`, `VariationalAnalysis.innerLimitingSubdiff`, `VariationalAnalysis.highOrderProxOp`, `VariationalAnalysis.IsHighOrderProxBounded`, and `VariationalAnalysis.charIndicator`:

1. **Parametric optimal value and argmin mapping**: `VariationalAnalysis.paramValue` and `VariationalAnalysis.paramArgmin`, with full attainment, finiteness, and global-minimizer APIs.
2. **Parametric minimization regularity**: under lower semicontinuity and local uniform level boundedness in a finite-dimensional decision space `F`, finiteness from below (`paramValue_ne_bot`), existence (`nonempty_paramArgmin_of_ne_top`) and compactness (`isCompact_paramArgmin`) of argmin sets, lower semicontinuity of the optimal value function (`lowerSemicontinuous_paramValue`), outer semicontinuity with value convergence (`paramArgmin_outer_semicontinuous`), and uniform/local boundedness of argmin images (`isBounded_iUnion_paramArgmin_of_bddAbove`, `isBounded_iUnion_paramArgmin_of_isBounded_of_bddAbove`, `exists_mem_nhds_isBounded_iUnion_paramArgmin`).
3. **Subdifferentiation of optimal value functions**: `VariationalAnalysis.paramSubdiffSet`, `VariationalAnalysis.innerParamSubdiffSet`, Fréchet subdifferential inclusion (`frechetSubdiff_paramValue_subset`), limiting and Hilbert primal subdifferential inclusions (`limitingSubdiff_paramValue_subset`, `innerLimitingSubdiff_paramValue_subset`), closedness (`isClosed_paramSubdiffSet`, `isClosed_innerParamSubdiffSet`), and exact smooth-plus-separable splitting (`mem_limitingSubdiff_add_snd_iff`, `mem_paramSubdiffSet_add_snd_iff`, `mem_innerParamSubdiffSet_add_snd_iff`, `mem_innerParamSubdiffSet_add_snd_iff_of_finiteDimensional`).
4. **Proximal convergence as $\mu \to 0^+$ and metric projections**: uniform boundedness (`isBounded_of_mem_highOrderProxOp_two_tendsto_zero`) and convergence to the base point (`tendsto_of_mem_highOrderProxOp_two_tendsto_zero`) of order-2 proximal points of proper prox-bounded potentials as $\mu \to 0^+$, exact metric-projection characterization of `highOrderProxOp (charIndicator D) 2 μ` (`mem_highOrderProxOp_charIndicator_two_iff`), and interior fixedness (`eq_of_mem_highOrderProxOp_charIndicator_of_mem_interior`).
5. **Non-vacuity and sharpness witnesses**: nontrivial attainment and subdifferential exactness, strict inclusion $\partial(\inf_z P(\cdot, z))(0) \subsetneq S_P(0)$ for a nonconvex parametric problem, and failure of lower semicontinuity of `paramValue` when local uniform level boundedness fails.

**Main declarations**

- `VariationalAnalysis.paramValue`, `VariationalAnalysis.paramArgmin`.
- `VariationalAnalysis.paramValue_ne_bot`, `VariationalAnalysis.nonempty_paramArgmin_of_ne_top`, `VariationalAnalysis.isCompact_paramArgmin`, `VariationalAnalysis.lowerSemicontinuous_paramValue`, `VariationalAnalysis.paramArgmin_outer_semicontinuous`, `VariationalAnalysis.isBounded_iUnion_paramArgmin_of_bddAbove`, `VariationalAnalysis.isBounded_iUnion_paramArgmin_of_isBounded_of_bddAbove`, `VariationalAnalysis.exists_mem_nhds_isBounded_iUnion_paramArgmin`.
- `VariationalAnalysis.paramSubdiffSet`, `VariationalAnalysis.innerParamSubdiffSet`, `VariationalAnalysis.frechetSubdiff_paramValue_subset`, `VariationalAnalysis.limitingSubdiff_paramValue_subset`, `VariationalAnalysis.innerLimitingSubdiff_paramValue_subset`, `VariationalAnalysis.isClosed_paramSubdiffSet`, `VariationalAnalysis.isClosed_innerParamSubdiffSet`, `VariationalAnalysis.mem_limitingSubdiff_add_snd_iff`, `VariationalAnalysis.mem_paramSubdiffSet_add_snd_iff`, `VariationalAnalysis.mem_innerParamSubdiffSet_add_snd_iff`, `VariationalAnalysis.mem_innerParamSubdiffSet_add_snd_iff_of_finiteDimensional`.
- `VariationalAnalysis.isBounded_of_mem_highOrderProxOp_two_tendsto_zero`, `VariationalAnalysis.tendsto_of_mem_highOrderProxOp_two_tendsto_zero`, `VariationalAnalysis.mem_highOrderProxOp_charIndicator_two_iff`, `VariationalAnalysis.eq_of_mem_highOrderProxOp_charIndicator_of_mem_interior`.
- `VariationalAnalysis.exists_nontrivial_paramValue_attainment_and_subdiff`, `VariationalAnalysis.exists_nontrivial_limitingSubdiff_paramValue_ssubset`, `VariationalAnalysis.exists_nontrivial_not_lowerSemicontinuous_paramValue`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Gauvin & Dubeau 1982](https://doi.org/10.1007/bfb0120984), *Differential properties of the marginal function in mathematical programming*; [Thibault 1991](https://doi.org/10.1137/0329056), *On Subdifferentials of Optimal Value Functions*


### Pointwise Berge Semicontinuity and Monotone Kuratowski Limits

`PaperLib.Optimization.VariationalAnalysis.ParametricValue.Berge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParametricValue/Berge.lean) · 39 public theorems · 1 definitions · 694 lines

This module complements `PaperLib.MeasureTheory.Constructions.UscMaximumSelection` and `PaperLib.Topology.Hyperspace.CompactLimits` with:

1. **Painlevé–Kuratowski limit of a monotone sequence of sets** (`TopologicalSpace.seqSetLiminf` and `TopologicalSpace.seqSetLimsup`): on an arbitrary topological space, any increasing sequence $C_0 \subseteq C_1 \subseteq \dots$ has both sequential Kuratowski limits equal to $\overline{\bigcup_{n \in \mathbb{N}} C_n}$.
2. **Extended-real infimum correspondence (`PaperLib.MeasureTheory.erealCorrespondenceInf`)**: dual to `MeasureTheory.erealCorrespondenceSup`, with complete definitional, order, and negation-duality APIs (`erealCorrespondenceInf_eq_neg_erealCorrespondenceSup`).
3. **Pointwise Berge maximum and minimum half-theorems**:
- Lower semicontinuity of `erealCorrespondenceSup` at $t_0$ (and within $S$ at $t_0$) from lower hemicontinuity of $\Gamma$ at $t_0$ and lower semicontinuity of $F$ along $\{t_0\} \times \Gamma(t_0)$, **without** any compactness hypothesis.
- Upper semicontinuity of `erealCorrespondenceSup` at $t_0$ (and within $S$ at $t_0$) from upper hemicontinuity of $\Gamma$ at $t_0$, upper semicontinuity of $F$ along $\{t_0\} \times \Gamma(t_0)$, and compactness of the **single** fiber $\Gamma(t_0)$ (removing the global compactness assumption on $\Gamma(t')$ at nearby $t'$).
- Dual upper and lower semicontinuity theorems for `erealCorrespondenceInf`.
4. **Concrete sharpness witnesses on `ℝ`**: illustrating failure of lower semicontinuity without lower hemicontinuity and failure of upper semicontinuity without compactness of $\Gamma(t_0)$.

**Main declarations**

- `PaperLib.TopologicalSpace.seqSetLiminf_of_monotone`, `PaperLib.TopologicalSpace.seqSetLimsup_of_monotone`, `PaperLib.TopologicalSpace.seqSetLiminf_eq_seqSetLimsup_of_monotone`.
- `PaperLib.MeasureTheory.erealCorrespondenceInf`, `PaperLib.MeasureTheory.erealCorrespondenceInf_apply`, `PaperLib.MeasureTheory.erealCorrespondenceInf_def`, `PaperLib.MeasureTheory.erealCorrespondenceInf_eq_sInf_image`, `PaperLib.MeasureTheory.erealCorrespondenceInf_empty`, `PaperLib.MeasureTheory.erealCorrespondenceInf_le`, `PaperLib.MeasureTheory.le_erealCorrespondenceInf_iff`, `PaperLib.MeasureTheory.erealCorrespondenceInf_anti_left`, `PaperLib.MeasureTheory.erealCorrespondenceInf_mono_right`, `PaperLib.MeasureTheory.erealCorrespondenceInf_eq_neg_erealCorrespondenceSup`, `PaperLib.MeasureTheory.erealCorrespondenceSup_eq_neg_erealCorrespondenceInf`.
- Pointwise Berge theorems (in `PaperLib.MeasureTheory`): `lowerSemicontinuousWithinAt_erealCorrespondenceSup_of_lowerSemicontinuousWithinAt`, `lowerSemicontinuousWithinAt_erealCorrespondenceSup`, `lowerSemicontinuousAt_erealCorrespondenceSup_of_lowerSemicontinuousWithinAt`, `lowerSemicontinuousAt_erealCorrespondenceSup`, `lowerSemicontinuousOn_erealCorrespondenceSup_of_lowerSemicontinuousOn`, `lowerSemicontinuous_erealCorrespondenceSup_of_lowerSemicontinuousOn`, `lowerSemicontinuous_erealCorrespondenceSup`, `upperSemicontinuousWithinAt_erealCorrespondenceSup_of_upperSemicontinuousWithinAt`, `upperSemicontinuousWithinAt_erealCorrespondenceSup`, `upperSemicontinuousAt_erealCorrespondenceSup_of_upperSemicontinuousWithinAt`, `upperSemicontinuousAt_erealCorrespondenceSup`, `upperSemicontinuousOn_erealCorrespondenceSup_of_upperSemicontinuousOn`, `upperSemicontinuousWithinAt_erealCorrespondenceInf_of_upperSemicontinuousWithinAt`, `upperSemicontinuousWithinAt_erealCorrespondenceInf`, `upperSemicontinuousAt_erealCorrespondenceInf_of_upperSemicontinuousWithinAt`, `upperSemicontinuousAt_erealCorrespondenceInf`, `upperSemicontinuousOn_erealCorrespondenceInf_of_upperSemicontinuousOn`, `upperSemicontinuous_erealCorrespondenceInf_of_upperSemicontinuousOn`, `upperSemicontinuous_erealCorrespondenceInf`, `lowerSemicontinuousWithinAt_erealCorrespondenceInf_of_lowerSemicontinuousWithinAt`, `lowerSemicontinuousWithinAt_erealCorrespondenceInf`, `lowerSemicontinuousAt_erealCorrespondenceInf_of_lowerSemicontinuousWithinAt`, `lowerSemicontinuousAt_erealCorrespondenceInf`, `lowerSemicontinuousOn_erealCorrespondenceInf_of_lowerSemicontinuousOn`, `lowerSemicontinuous_erealCorrespondenceInf_of_lowerSemicontinuousOn`, `lowerSemicontinuous_erealCorrespondenceInf`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Hogan 1973](https://doi.org/10.1137/1015073), *Point-to-set maps in mathematical programming*


### Parametric Value Functions and Positive Definiteness

`PaperLib.Optimization.VariationalAnalysis.ParametricValue.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParametricValue/Comparison.lean) · 47 public theorems · 5 definitions · 580 lines

Domain-agnostic parametric optimization theory for the generalized comparison value functions $$f^{\vee g}(s) = \sup_{g(x) \le s} f(x) \qquad \text{and} \qquad f^{\wedge g}(s) = \inf_{s \le g(x)} f(x)$$ with values in $\bar{\mathbb{R}} = \mathrm{EReal}$, covering:

1. **Parametric value functions (`supFg`, `infFg`, `strictSupFg`)**: defined directly via `MeasureTheory.erealCorrespondenceSup` and `PaperLib.MeasureTheory.erealCorrespondenceInf`, with complete evaluation, boundary-regime ($\le \inf g$, $= \inf g$, $> \inf g$, $< \sup g$, $= \sup g$, $> \sup g$), monotonicity, and exact negation-duality APIs ($f^{\wedge g}(s) = -((-f)^{\vee(-g)}(-s))$).
2. **Positive definiteness (`IsPosDef`, `IsPosDefNonneg`)**: exact algebraic characterizations of $f^{\vee g}(0) = 0 \land \forall s > 0, f^{\vee g}(s) > 0$ and its dual for $f^{\wedge g}$, reduction when $f$ is positive definite, and semicontinuity plus compact-intersection sufficiency criteria (including lower semicontinuous positive-definite level-bounded $f$ and upper semicontinuous positive-definite $g$).
3. **Witnesses on `EuclideanSpace ℝ (Fin 1)`**: positive witness for `IsPosDefNonneg (infFg ...)` and negative witness showing necessity of level-boundedness when $g = \|\cdot\|$.

**Main declarations**

- `PaperLib.VariationalAnalysis.supFg`, `PaperLib.VariationalAnalysis.infFg`, `PaperLib.VariationalAnalysis.strictSupFg`, `PaperLib.VariationalAnalysis.supFg_eq_erealCorrespondenceSup`, `PaperLib.VariationalAnalysis.infFg_eq_erealCorrespondenceInf`, `PaperLib.VariationalAnalysis.strictSupFg_eq_erealCorrespondenceSup`, `PaperLib.VariationalAnalysis.supFg_apply`, `PaperLib.VariationalAnalysis.infFg_apply`, `PaperLib.VariationalAnalysis.strictSupFg_apply`, `PaperLib.VariationalAnalysis.infFg_eq_neg_supFg`, `PaperLib.VariationalAnalysis.supFg_eq_neg_infFg`, `PaperLib.VariationalAnalysis.monotone_supFg`, `PaperLib.VariationalAnalysis.monotone_infFg`.
- `PaperLib.VariationalAnalysis.IsPosDef`, `PaperLib.VariationalAnalysis.IsPosDefNonneg`, `PaperLib.VariationalAnalysis.isPosDefNonneg_supFg_iff`, `PaperLib.VariationalAnalysis.isPosDefNonneg_supFg_iff_of_isPosDef`, `PaperLib.VariationalAnalysis.isPosDefNonneg_infFg_iff`, `PaperLib.VariationalAnalysis.isPosDefNonneg_infFg_of_compact_inter`, `PaperLib.VariationalAnalysis.isPosDefNonneg_infFg_of_isLevelBounded`.

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*


### Continuity and Asymptotic Divergence of Parametric Value Functions

`PaperLib.Optimization.VariationalAnalysis.ParametricValue.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParametricValue/Continuity.lean) · 16 public theorems · 0 definitions · 571 lines

Continuity, semicontinuity, finite attainment, and asymptotic coercivity results for the parametric value functions `PaperLib.VariationalAnalysis.supFg`, `PaperLib.VariationalAnalysis.infFg`, and `PaperLib.VariationalAnalysis.strictSupFg`:

1. **Unconditional lower semicontinuity of `strictSupFg`**: for any lower semicontinuous $f$ and arbitrary $g$, $s \mapsto \sup_{g(x) < s} f(x)$ is lower semicontinuous on $\mathbb{R}$.
2. **Sublevel density and lower semicontinuity of `supFg`**: characterization of lower hemicontinuity of $s \mapsto [g \le s]$ on $\{s \mid \inf g \le s\}$ by $\forall s > \inf g,\ [g \le s] \subseteq \overline{[g < s]}$, yielding `LowerSemicontinuousOn` and `ContinuousOn` of `supFg f g` on $\{s \mid \inf g \le s\}$, and the dual results for `infFg f g` on $\{s \mid s \le \sup g\}$.
3. **Upper semicontinuity, finite attainment, and asymptotics**: global upper semicontinuity of `supFg` (resp. global lower semicontinuity of `infFg`), finite-valuedness and attainment on $\{s \mid \inf g \le s\}$ (resp. $\{s \mid s \le \sup g\}$), and asymptotic divergence at $+\infty$ (resp. $-\infty$).
4. **Extended lower semicontinuity of `infFg`**: compact-intersection criterion for global lower semicontinuity of `infFg` without level-boundedness of $-g$, satisfied whenever $f$ is lower semicontinuous and level-bounded and $g$ attains its global supremum if bounded above.
5. **Sharpness witness on `EuclideanSpace ℝ (Fin 1)`**: continuous positive-definite level-bounded $f$ and $g$ with $\inf g = 0$ where `supFg f g` jumps strictly above $\inf g$.

**Main declarations**

- `PaperLib.VariationalAnalysis.lowerHemicontinuous_strictSublevel`, `PaperLib.VariationalAnalysis.lowerSemicontinuous_strictSupFg`.
- `PaperLib.VariationalAnalysis.lowerHemicontinuousOn_sublevel_iff`, `PaperLib.VariationalAnalysis.lowerSemicontinuousOn_supFg`, `PaperLib.VariationalAnalysis.upperHemicontinuous_sublevel`, `PaperLib.VariationalAnalysis.upperSemicontinuous_supFg`, `PaperLib.VariationalAnalysis.exists_isMax_supFg_of_iInf_le`, `PaperLib.VariationalAnalysis.tendsto_supFg_atTop`, `PaperLib.VariationalAnalysis.continuousOn_supFg`.
- `PaperLib.VariationalAnalysis.upperSemicontinuousOn_infFg`, `PaperLib.VariationalAnalysis.lowerSemicontinuous_infFg`, `PaperLib.VariationalAnalysis.exists_isMin_infFg_of_le_iSup`, `PaperLib.VariationalAnalysis.continuousOn_infFg`, `PaperLib.VariationalAnalysis.tendsto_infFg_atBot`.
- `PaperLib.VariationalAnalysis.lowerSemicontinuous_infFg_of_compact_inter`, `PaperLib.VariationalAnalysis.exists_compact_inter_infFg_of_isLevelBounded`.

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hogan 1973](https://doi.org/10.1137/1015073), *Point-to-set maps in mathematical programming*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*


### Level-Bounded Real Functions and Coercive Optimization

`PaperLib.Optimization.VariationalAnalysis.ParametricValue.LevelBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParametricValue/LevelBounded.lean) · 23 public theorems · 2 definitions · 352 lines

Reusable theory of level-bounded (radially unbounded / norm-coercive) real-valued functions `f : E → ℝ` on seminormed and normed real spaces, bridging directly to `TauCeti.IsNormCoerciveOn` and `TauCeti.IsNormCoercive`:

1. **Predicates and characterizations (`IsLevelBoundedOn`, `IsLevelBounded`)**: equivalence between boundedness of every sublevel set $\{x \in X \mid f(x) \le \alpha\}$, divergence $\lim_{\|x\| \to \infty} f(x) = +\infty$ along the cobounded filter `Bornology.cobounded E`, and the explicit $(\forall M, \exists r > 0, \|x\| > r \implies f(x) > M)$ quantifier form.
2. **Compactness and coercive attainment**: on proper spaces, lower semicontinuous level-bounded functions have compact sublevels, are bounded below, and attain global minima; minimizing a lower semicontinuous function over a nonempty sublevel of any level-bounded function yields a finite optimal value and attainment on the closure of the sublevel (and on the sublevel itself when the constraint function is lower semicontinuous).
3. **Unboundedness and intermediate-value surjectivity**: on nontrivial real normed spaces, level-bounded functions satisfy $\sup_{x} f(x) = +\infty$, and continuous level-bounded functions attain every level $s \ge \inf_{x} f(x)$.
4. **Concrete witnesses on `EuclideanSpace ℝ (Fin 1)`**: `x ↦ ‖x‖ ^ 2` is level-bounded while `x ↦ ‖x‖ ^ 2 / (1 + ‖x‖ ^ 4)` is not.

**Main declarations**

- `PaperLib.VariationalAnalysis.IsLevelBoundedOn`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_def`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_iff`.
- `PaperLib.VariationalAnalysis.IsLevelBounded`, `PaperLib.VariationalAnalysis.isLevelBounded_def`, `PaperLib.VariationalAnalysis.isLevelBounded_iff`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_univ`, `PaperLib.VariationalAnalysis.IsLevelBounded.isLevelBoundedOn`, `PaperLib.VariationalAnalysis.IsLevelBoundedOn.mono`, `PaperLib.VariationalAnalysis.IsLevelBounded.mono`, `PaperLib.VariationalAnalysis.isLevelBounded_norm`, `PaperLib.VariationalAnalysis.isLevelBounded_norm_sq`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_iff_forall_exists_pos`, `PaperLib.VariationalAnalysis.isLevelBounded_iff_forall_exists_pos`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_iff_tendsto_cobounded`, `PaperLib.VariationalAnalysis.isLevelBounded_iff_tendsto_cobounded`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_Ici_of_tendsto_atTop`.
- `PaperLib.VariationalAnalysis.IsLevelBounded.isCompact_sublevel`, `PaperLib.VariationalAnalysis.IsLevelBounded.bddBelow_and_exists_isMin`, `PaperLib.VariationalAnalysis.IsLevelBounded.bddBelow_and_exists_isMinOn_closure_sublevel`, `PaperLib.VariationalAnalysis.IsLevelBounded.bddBelow_and_exists_isMinOn_sublevel`, `PaperLib.VariationalAnalysis.IsLevelBounded.forall_lt_of_not_isBounded`, `PaperLib.VariationalAnalysis.IsLevelBounded.iSup_eq_top_of_nontrivial`, `PaperLib.VariationalAnalysis.IsLevelBounded.exists_eq_of_continuous`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*


### Hahn–Khalil Radial Comparison Functions

`PaperLib.Optimization.VariationalAnalysis.ParametricValue.Radial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/VariationalAnalysis/ParametricValue/Radial.lean) · 26 public theorems · 2 definitions · 428 lines

Specialization of the parametric value functions `PaperLib.VariationalAnalysis.infFg` and `PaperLib.VariationalAnalysis.supFg` to $g(x) = \|x\|$, yielding the classical Hahn–Khalil radial comparison envelopes $$\underline{\alpha}^f(s) = \inf_{s \le \|y\|} f(y) \qquad \text{and} \qquad \overline{\alpha}^f(s) = \sup_{\|y\| \le s} f(y)$$ for $s \ge 0$:

1. **Definitions and order properties (`alphaInf`, `alphaSup`)**: sandwich inequality $\underline{\alpha}^f(\|x\|) \le f(x) \le \overline{\alpha}^f(\|x\|)$ and global monotonicity.
2. **Positive definiteness (`isPosDefNonneg_alphaSup`, `isPosDefNonneg_alphaInf`)**: on nontrivial normed spaces, positive definiteness of $f$ implies `IsPosDefNonneg (alphaSup f)`, while on proper normed spaces, lower semicontinuity, positive definiteness, and level-boundedness of $f$ imply `IsPosDefNonneg (alphaInf f)`.
3. **Radial density, continuity, and coercivity on $[0, \infty)$**: radial scaling establishes norm sublevel density (`sublevel_norm_subset_closure_Iio`) and superlevel density on nontrivial spaces (`superlevel_norm_subset_closure_Ioi`), yielding finite-valuedness, attainment, continuity on $[0, \infty)$ (both in `EReal` and as `.toReal` maps), and asymptotic coercivity at $+\infty$ when $f$ is continuous and level-bounded on a nontrivial proper real normed space.
4. **Witnesses on `EuclideanSpace ℝ (Fin 1)`**: positive verification on $x \mapsto \|x\|^2$ and sharpness counterexample $x \mapsto \|x\|^2 / (1 + \|x\|^4)$ showing necessity of level-boundedness for `isPosDefNonneg_alphaInf`.

**Main declarations**

- `PaperLib.VariationalAnalysis.alphaInf`, `PaperLib.VariationalAnalysis.alphaSup`, `PaperLib.VariationalAnalysis.alphaInf_eq_infFg`, `PaperLib.VariationalAnalysis.alphaSup_eq_supFg`, `PaperLib.VariationalAnalysis.alphaInf_apply`, `PaperLib.VariationalAnalysis.alphaSup_apply`, `PaperLib.VariationalAnalysis.alphaInf_le_apply_le_alphaSup`, `PaperLib.VariationalAnalysis.monotone_alphaInf`, `PaperLib.VariationalAnalysis.monotone_alphaSup`.
- `PaperLib.VariationalAnalysis.isPosDefNonneg_alphaSup`, `PaperLib.VariationalAnalysis.isPosDefNonneg_alphaInf`.
- `PaperLib.VariationalAnalysis.sublevel_norm_subset_closure_Iio`, `PaperLib.VariationalAnalysis.superlevel_norm_subset_closure_Ioi`.
- `PaperLib.VariationalAnalysis.alphaSup_ne_bot_and_ne_top`, `PaperLib.VariationalAnalysis.continuousOn_alphaSup_Ici`, `PaperLib.VariationalAnalysis.tendsto_alphaSup_atTop`, `PaperLib.VariationalAnalysis.alphaInf_ne_bot_and_ne_top`, `PaperLib.VariationalAnalysis.lowerSemicontinuous_alphaInf`, `PaperLib.VariationalAnalysis.continuousOn_alphaInf_Ici`, `PaperLib.VariationalAnalysis.tendsto_alphaInf_atTop`, `PaperLib.VariationalAnalysis.continuousOn_toReal_alphaSup_Ici`, `PaperLib.VariationalAnalysis.continuousOn_toReal_alphaInf_Ici`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_toReal_alphaSup_Ici`, `PaperLib.VariationalAnalysis.isLevelBoundedOn_toReal_alphaInf_Ici`.

**Sources**: [Teschl 2012](https://doi.org/10.1090/gsm/140), *Ordinary Differential Equations and Dynamical Systems*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Kellett 2014](https://doi.org/10.1007/s00498-014-0128-8), *A compendium of comparison function results*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


