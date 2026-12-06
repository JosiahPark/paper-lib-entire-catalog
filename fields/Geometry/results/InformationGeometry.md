# Information Geometry

Area `PaperLib.Geometry.InformationGeometry` of DeepMind's PaperLib: 11 modules, 569 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/DuallyFlatBregman` | 57 | Bregman Divergence, Generalized Pythagorean Theorem, and Information Projections |
| `Core/FisherRaoMonotonicity` | 23 | Fisher–Rao Information Metric, Bartlett Identities, and Chentsov Monotonicity |
| `Core/StatisticalManifold` | 73 | Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds |
| `FisherRao/PlaneSpiralObstruction` | 1 | The Palis–de Melo Smooth Spiral Obstruction on the Plane |
| `FisherRao/Product` | 94 | Product Probability Simplices and Exponential Coordinates |
| `FisherRao/ProductMetric` | 59 | Product Fisher–Rao Metric, Sphere Isometry, Geodesic Distance, and Replicator Operator |
| `FisherRao/ProductReplicator` | 9 | Product Replicator Dynamics, Well-Posedness, and Nash Limit Criterion |
| `FisherRao/Replicator` | 32 | Replicator Dynamics, Potential Ascent, and Asymptotic Convergence |
| `FisherRao/Simplex` | 158 | Geometry and Dually Flat Coordinates of the Open Probability Simplex |
| `FisherRao/SimplexMetric` | 62 | Fisher–Rao Riemannian Metric, Sphere Isometry, Geodesic Distance, and Replicator Operator |
| `FisherRao/SpiralObstruction` | 1 | Lifted Smooth Spiral Counterexamples on Simplices and Product Simplices |

### Bregman Divergence, Generalized Pythagorean Theorem, and Information Projections

`PaperLib.Geometry.InformationGeometry.Core.DuallyFlatBregman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/Core/DuallyFlatBregman.lean) · 57 public theorems · 11 definitions · 1,372 lines

Divergence geometry, Eguchi recovery, information projections, and canonical statistical-manifold instantiations built atop `StatisticalManifold`, `FisherRaoMonotonicity`, `PaperLib.Geometry.InformationGeometry.FisherRao.Simplex`, and `PaperLib.InformationTheory.FisherInformation.FisherRao.Basic`.

**Main declarations**

- `Geometry.StatisticalManifold.DuallyFlatHessianStructure.bregman_three_point`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.bregman_add_symm`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.eguchi_metric_recovery_first`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.eguchi_metric_recovery_mixed`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.tendsto_two_mul_bregman_div_sq`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.eguchi_primal_connection_recovery`, and `Geometry.StatisticalManifold.DuallyFlatHessianStructure.eguchi_dual_connection_recovery`: Eguchi metric and `±1`-connection recovery from the canonical Bregman divergence.
- `Geometry.StatisticalManifold.bregmanDivergence_generalizedPythagorean`: Generalized Pythagorean Theorem under `g_ψ`-orthogonality at `q ∈ S.domain`.
- `Geometry.StatisticalManifold.DuallyFlatHessianStructure.primalProjection_iff_orthogonal`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.primalProjection_unique`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.dualProjection_iff_orthogonal`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure.dualProjection_unique`, `Geometry.StatisticalManifold.DuallyFlatHessianStructure` (`exists_unique_primalProjection_of_compact`, `exists_dualProjection_of_compact`), and `Geometry.StatisticalManifold.informationProjection_dualProjection_unique`: orthogonality characterizations, compactness existence, and uniqueness of primal (`e`-) and dual (`m`-) information projections.
- `Geometry.StatisticalManifold.quadDuallyFlat`, `Geometry.StatisticalManifold.klDiv_multivariateGaussian_id_eq_quadDuallyFlat`, `Geometry.StatisticalManifold.exists_unique_quadDuallyFlat_projection`, `Geometry.StatisticalManifold.expSumDuallyFlat`, `Geometry.StatisticalManifold.expSumDuallyFlat_nontrivial_witness`, `Geometry.StatisticalManifold.simplexDuallyFlat`, `Geometry.StatisticalManifold.ofReal_simplexDuallyFlat_bregman_eq_klDiv`, and `Geometry.StatisticalManifold.simplexDuallyFlat_metric_eq_fisherRaoMetric`: canonical Gaussian, separable exponential, and open `2`-simplex instantiations bridged directly to `PaperLib.InformationGeometry.OpenSimplex` / `PaperLib.InformationGeometry.fisherRaoMetric` and `InformationTheory.OpenProbSimplex` / `InformationTheory.fisherRaoInner`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.DuallyFlatBregman (Bregman Divergence, Generalized Pythagorean Theorem, and Information Projections). (15 declarations; Bregman 1967; Eguchi 1992; Rockafellar 1970)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.DuallyFlatBregman (Bregman Divergence, Generalized Pythagorean Theorem, and Information Projections). (15 declarations; Bregman 1967; Eguchi 1992; Rockafellar 1970)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.DuallyFlatBregman (Bregman Divergence, Generalized Pythagorean Theorem, and Information Projections). (15 declarations; Bregman 1967; Eguchi 1992; Rockafellar 1970)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.DuallyFlatBregman (Bregman Divergence, Generalized Pythagorean Theorem, and Information Projections). (12 declarations; Bregman 1967; Eguchi 1992; Rockafellar 1970)

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*; [Eguchi 1992](https://doi.org/10.32917/hmj/1206128508), *Geometry of minimum contrast*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Fisher–Rao Information Metric, Bartlett Identities, and Chentsov Monotonicity

`PaperLib.Geometry.InformationGeometry.Core.FisherRaoMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/Core/FisherRaoMonotonicity.lean) · 23 public theorems · 1 definitions · 547 lines

Core information-geometric properties of the Fisher–Rao metric and Amari–Chentsov statistical skewness tensor on parametric statistical models, built directly on the canonical score-operator, Fisher-information, and exponential-family APIs in `InformationTheory`.

**Main declarations**

- `Geometry.StatisticalManifold.fisherBilin_eq_covariance`, `Geometry.StatisticalManifold.fisherMatrix_eq_covariance`, `Geometry.StatisticalManifold.bartlett_second_deriv_identity_finite`, and `Geometry.StatisticalManifold.bartlett_second_deriv_identity_exponentialFamily`: score covariance identifications and Bartlett second-derivative identities.
- `Geometry.StatisticalManifold.fisherBilin_comp_le`, `Geometry.StatisticalManifold.posSemidef_fisherMatrix_sub_comp`, `Geometry.StatisticalManifold.fisherBilin_map_loss`, `Geometry.StatisticalManifold.fisherBilin_map_le`, `Geometry.StatisticalManifold.fisherBilin_map_eq_iff`, and `Geometry.StatisticalManifold.fisherRaoMetric_chentsov_markovMonotone`: Chentsov Markov-morphism monotonicity, Loewner-order contraction, exact Rao–Blackwell loss identity, and almost-everywhere sufficiency equality characterization.
- `Geometry.StatisticalManifold.amariChentsovSkewness`: Amari–Chentsov statistical skewness $3$-tensor with full symmetry, multi-slot homogeneity, `Integrable`-guarded multilinearity, finite-space and `MemLp 3` integrability bridges, and non-zero skewed exponential-family witness `Geometry.StatisticalManifold.exists_amariChentsovSkewness_ne_zero`.
- `Geometry.StatisticalManifold.exists_fisherRaoMetric_chentsov_strict_contraction`: non-degenerate strict contraction witness on a `Bool` exponential family.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.FisherRaoMonotonicity (Fisher–Rao Information Metric, Bartlett Identities, and Chentsov Monotonicity). (15 declarations; Amari 1982; Eguchi 1983; Pistone & Rogantin 1999)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.FisherRaoMonotonicity (Fisher–Rao Information Metric, Bartlett Identities, and Chentsov Monotonicity). (8 declarations; Amari 1982; Eguchi 1983; Pistone & Rogantin 1999)

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Amari 1982](https://doi.org/10.1214/aos/1176345779), *Differential Geometry of Curved Exponential Families-Curvatures and Information Loss*; [Eguchi 1983](https://doi.org/10.1214/aos/1176346246), *Second Order Efficiency of Minimum Contrast Estimators in a Curved Exponential Family*; [Pistone & Rogantin 1999](https://doi.org/10.2307/3318699), *The Exponential Statistical Manifold: Mean Parameters, Orthogonality and Space Transformations*


### Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds

`PaperLib.Geometry.InformationGeometry.Core.StatisticalManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/Core/StatisticalManifold.lean) · 73 public theorems · 24 definitions · 1,417 lines

Smooth manifold and Hessian-geometric foundations of information geometry.

**Main declarations**

- `Geometry.StatisticalManifold.AreConjugateConnections`, `Geometry.StatisticalManifold.conjugateConnection`, `Geometry.StatisticalManifold.connectionCubicForm`, `Geometry.StatisticalManifold.IsCodazziPair`, `Geometry.StatisticalManifold.IsStatisticalConnection`, `Geometry.StatisticalManifold.contMDiffCovariantDerivative_conjugateConnection`, and `Geometry.StatisticalManifold.AreConjugateConnections.forall_curvatureTensor_eq_zero_iff`: self-contained smooth manifold conjugate-connection and dual-flatness core.
- `Geometry.StatisticalManifold.DuallyFlatHessianStructure`: strictly convex `C^3` Legendre potential `ψ` on an open convex domain `Θ ⊆ E` with positive-definite Hessian bilinear form, bundled with `.metric`, `.cubicForm`, `.dualCoord`, `.dualPotential`, `.bregman`, `.hessianOp`, `.hessianEquiv`, `.toRiemannianMetric` (with `_def` and `_inner`), `.toNondegenerateMetric`, and the smooth manifold bridge `.duallyFlat_connections`.
- `Geometry.StatisticalManifold.IsTotallySymmetricTrilinear`, `Geometry.StatisticalManifold.skewnessDiffOneForm`, `Geometry.StatisticalManifold.amariAlphaConnection`, and `Geometry.StatisticalManifold.amariAlphaConnection_skewness_duality`: Amari's one-parameter family `∇^{(α)} = ∇^{(0)} - (α / 2) g^{-1} T` generated by a totally symmetric 3-tensor, with Christoffel pairing, `±α` conjugacy, statistical-connection property, cubic-form scaling `α • T`, affine interpolation, and dual flatness `R^{(α)} = 0 ↔ R^{(-α)} = 0`.
- `Geometry.StatisticalManifold.exists_amariAlphaConnection_skewness_duality_witness`: non-degenerate example on `ℝ²` with nonzero skewness tensor `T ≠ 0` and nonvanishing cubic form at `α = 1`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.StatisticalManifold (Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds). (15 declarations; Amari 1982; Cena & Pistone 2006; Amari & Nagaoka 2007)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.StatisticalManifold (Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds). (15 declarations; Amari 1982; Cena & Pistone 2006; Amari & Nagaoka 2007)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.StatisticalManifold (Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds). (15 declarations; Amari 1982; Cena & Pistone 2006; Amari & Nagaoka 2007)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.StatisticalManifold (Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds). (15 declarations; Amari 1982; Cena & Pistone 2006; Amari & Nagaoka 2007)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in InformationGeometry.Core.StatisticalManifold (Dually Flat Hessian Structures and Amari Alpha-Connections on Statistical Manifolds). (13 declarations; Amari 1982; Cena & Pistone 2006; Amari & Nagaoka 2007)

**Sources**: [Shima 2007](https://doi.org/10.1142/9789812707536), *The Geometry of Hessian Structures*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Amari 1982](https://doi.org/10.1214/aos/1176345779), *Differential Geometry of Curved Exponential Families-Curvatures and Information Loss*; [Eguchi 1992](https://doi.org/10.32917/hmj/1206128508), *Geometry of minimum contrast*; [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Cena & Pistone 2006](https://doi.org/10.1007/s10463-006-0096-y), *Exponential statistical manifold*


### The Palis–de Melo Smooth Spiral Obstruction on the Plane

`PaperLib.Geometry.InformationGeometry.FisherRao.PlaneSpiralObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/PlaneSpiralObstruction.lean) · 1 public theorems · 22 definitions · 1,277 lines

Compactly supported $C^\infty$ potential obstruction showing that real-analyticity (or finiteness of restricted equilibria) cannot be relaxed to $C^\infty$ smoothness with globally Lipschitz gradient for point convergence of gradient flows.

**Main result**

- `PaperLib.InformationGeometry.exists_spiralObstruction_plane`: constructs a compactly supported $C^\infty$ potential $V$ on $\mathbb{R}^2$ with $\operatorname{supp}(V) \subset B(0, 1/2)$ and globally Lipschitz gradient, together with an initial point $z_0$ of norm $11/40$, such that the unique global solution of the conformally rescaled gradient ascent flow $\dot{z}(t) = (1 + \|z(t)\|_2^2 / 16)^2 \nabla V(z(t))$ (arising from the stereographic Fisher–Rao chart conformal factor) remains inside $B(0, 3/8)$ for all $t \ge 0$ and fails to converge to any limit point as $t \to +\infty$.

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Palis & de Melo 1982](https://doi.org/10.1007/978-1-4612-5703-5), *Geometric Theory of Dynamical Systems*; [Absil, Mahony & Andrews 2005](https://doi.org/10.1137/040605266), *Convergence of the Iterates of Descent Methods for Analytic Cost Functions*


### Product Probability Simplices and Exponential Coordinates

`PaperLib.Geometry.InformationGeometry.FisherRao.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/Product.lean) · 94 public theorems · 26 definitions · 810 lines

Differential-geometric foundations of the $n$-fold product probability simplex $\mathcal{W} = (\mathcal{S}_c)^n$ (positive $n \times c$ row-stochastic matrices) in `PaperLib.InformationGeometry`.

**Main definitions**

- `coordProjProd`, `toProdEuclideanEquiv`, `rowSlice`, `TangentProductSimplex`, `tangentProductSimplexEquiv`, `TangentProductSimplex.toAmbient`, `TangentProductSimplex.toAmbientCLM`, `productTangentProj`, `productTangentProjAmbient`: product tangent model space and Frobenius orthogonal projection.
- `ProductSimplex`, `barycenterProductSimplex`, `ClosedProductSimplex`, `ClosedProductSimplex.ofOpen`: open and closed product simplices with induced topologies and dense embedding.
- `productSimplexChart`: global centered $m$-chart and manifold structure on `ProductSimplex n c`.
- `productExp`, `productLog`, `productECoord`, `productExpDiffeomorph`: exponential lifting and global $e$-coordinates on `ProductSimplex n c`.

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Chentsov 2000](https://doi.org/10.1090/mmono/053), *Statistical Decision Rules and Optimal Inference*


### Product Fisher–Rao Metric, Sphere Isometry, Geodesic Distance, and Replicator Operator

`PaperLib.Geometry.InformationGeometry.FisherRao.ProductMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/ProductMetric.lean) · 59 public theorems · 15 definitions · 1,388 lines

Riemannian geometry and replicator operator on the $n$-fold product probability simplex `ProductSimplex n c` in `PaperLib.InformationGeometry`.

**Main definitions**

- `productSphereMap`, `PositiveProductSphere`, `productSphereDiffeomorph`: the square-root sphere embedding onto $(S^{c-1}_{>0}(2))^n$ and its $C^\infty$ diffeomorphism.
- `productFisherRaoMetric`, `instMetricSpaceProductSimplex`, `positiveProductSphereMetric`: analytic product Fisher–Rao Riemannian metric and induced metric space on `ProductSimplex n c`.
- `productReplicatorOp`, `closedProductReplicatorOp`, `productReplicatorOpCLM`: the row-wise replicator operator on the open and closed product simplices.

**Main results**

- `inner_positiveProductSphere_mfderiv_productSphereDiffeomorph`: $\Psi_{n,c}$ is a Riemannian isometry onto $(S^{c-1}_{>0}(2))^n$.
- `dist_productSimplex_eq_sqrt_sum_dist_sq`, `dist_productSimplex_eq`: $\ell^2$-product geodesic distance formula on `ProductSimplex n c`.
- `mgradient_eq_productReplicatorOp_of_hasFDerivAt`, `mgradient_eq_productReplicatorOp_gradient`, `mgradient_inner_eq_productReplicatorOp`, `ker_productReplicatorOpCLM`, `surjective_productReplicatorOp`, `norm_closedProductReplicatorOp_le_proj`, `norm_closedProductReplicatorOp_sub_le`, `mfderiv_productExp_apply`, `mfderiv_productExp_tangent_apply`, `lipschitzWith_productExp`.

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Chentsov 2000](https://doi.org/10.1090/mmono/053), *Statistical Decision Rules and Optimal Inference*; [Rao 1992](https://doi.org/10.1007/978-1-4612-0919-5_16), *Information and the Accuracy Attainable in the Estimation of Statistical Parameters*


### Product Replicator Dynamics, Well-Posedness, and Nash Limit Criterion

`PaperLib.Geometry.InformationGeometry.FisherRao.ProductReplicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/ProductReplicator.lean) · 9 public theorems · 2 definitions · 304 lines

Continuous-time multi-population replicator dynamics on `ProductSimplex n c` and `ClosedProductSimplex n c` in `PaperLib.InformationGeometry`.

**Main definitions**

- `IsProductReplicatorSol`: interior product replicator trajectory predicate on `s : Set ℝ` using `HasDerivWithinAt`.
- `IsClosedProductSimplexNash`: multi-population Nash equilibrium predicate on `ClosedProductSimplex n c`.

**Main results**

- `isProductReplicatorSol_productExp_within_iff`, `isProductReplicatorSol_productExp_iff`: equivalence with the unconstrained tangent-space ODE via `productExp`.
- `exists_unique_productReplicatorSol_of_lipschitz`, `exists_unique_productReplicatorSol_of_frobenius_lipschitz`: global well-posedness for payoffs Lipschitz in either the product Fisher–Rao or Frobenius metric.
- `IsClosedProductSimplexNash.closedProductReplicatorOp_eq_zero`, `hasDerivWithinAt_log_div_along_productReplicator`, `tendsto_productReplicator_mem_nash`: Bomze's Nash equilibrium limit criterion on product simplices.

**Sources**: [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Taylor & Jonker 1978](https://doi.org/10.1016/0025-5564(78)90077-9), *Evolutionary stable strategies and game dynamics*


### Replicator Dynamics, Potential Ascent, and Asymptotic Convergence

`PaperLib.Geometry.InformationGeometry.FisherRao.Replicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/Replicator.lean) · 32 public theorems · 5 definitions · 1,454 lines

Flags: 1 formalization caveat

Continuous-time replicator dynamics on `PaperLib.InformationGeometry.OpenSimplex` and `PaperLib.InformationGeometry.ClosedSimplex` in `PaperLib.InformationGeometry`.

**Main definitions**

- `IsReplicatorSol`: interior replicator trajectory on an arbitrary time set `s : Set ℝ` using `HasDerivWithinAt`.
- `IsClosedSimplexNash`: Nash equilibrium predicate on `ClosedSimplex c`.
- `sphereSimplexLift`: rational radial lift `y ↦ (y_j^2 / ∑_k y_k^2)_j` from `ℝ^c \ {0}` onto `ClosedSimplex c`.

**Main results**

- `isReplicatorSol_simplexExp_iff`, `isReplicatorSol_iff_simplexLog`, `exists_unique_replicatorSol_of_lipschitz`, `exists_unique_replicatorSol_of_lipschitzOn`: exponential tangent-space lifting and global well-posedness for Lipschitz payoff fields.
- `hasDerivWithinAt_potential_along_replicator`, `monotoneOn_potential_along_replicator`: Fisher–Rao Lyapunov potential ascent along gradient replicator trajectories.
- `closedReplicatorOp_eq_zero_iff_support`, `isClosedSimplexNash_iff_inner_le`, `IsClosedSimplexNash.closedReplicatorOp_eq_zero`, `IsClosedSimplexNash.of_openSimplex_closedReplicatorOp_eq_zero`, `hasDerivWithinAt_log_div_along_replicator`, `tendsto_replicator_mem_nash`: restricted/Nash equilibrium characterizations and Bomze's logarithmic ratio criterion.
- `replicatorSol_omega_limit_isRestrictedEquilibrium`, `tendsto_replicator_of_finite_equilibria`, `tendsto_replicator_of_analytic`: $\omega$-limit invariance and asymptotic point convergence under finite-equilibria and real-analyticity hypotheses.

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Taylor & Jonker 1978](https://doi.org/10.1016/0025-5564(78)90077-9), *Evolutionary stable strategies and game dynamics*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*; [Absil, Mahony & Andrews 2005](https://doi.org/10.1137/040605266), *Convergence of the Iterates of Descent Methods for Analytic Cost Functions*


### Geometry and Dually Flat Coordinates of the Open Probability Simplex

`PaperLib.Geometry.InformationGeometry.FisherRao.Simplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/Simplex.lean) · 158 public theorems · 26 definitions · 1,475 lines

Differential-geometric and dually flat foundations of the open probability simplex $\Delta^{c-1} = \{p \in \mathbb{R}^c \mid \sum_j p_j = 1,\; \forall j,\, p_j > 0\}$ in `PaperLib.InformationGeometry`.

**Main definitions**

- `coordProj`, `toEuclideanEquiv`, `TangentSimplex`, `barycenterVec`, `tangentSimplexProjAmbient`, `tangentSimplexProj`: tangent model space and orthogonal projection.
- `OpenSimplex`, `barycenterSimplex`, `ClosedSimplex`, `ClosedSimplex.ofOpen`: open and closed probability simplices with induced topologies and dense embedding.
- `simplexChart`, `mCoordChart`, `mCoordModelChart`: manifold structure and $m$-coordinates.
- `simplexExp`, `simplexLog`, `simplexECoord`, `simplexExpDiffeomorph`, `eCoordDiffeomorph`: exponential lifting and global $e$-coordinates.
- `cumulantGenerating`, `negShannonEntropyAmbient`, `negShannonEntropy`, `simplexKL`: dually flat potentials and Kullback–Leibler divergence.

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Chentsov 2000](https://doi.org/10.1090/mmono/053), *Statistical Decision Rules and Optimal Inference*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*


### Fisher–Rao Riemannian Metric, Sphere Isometry, Geodesic Distance, and Replicator Operator

`PaperLib.Geometry.InformationGeometry.FisherRao.SimplexMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/SimplexMetric.lean) · 62 public theorems · 12 definitions · 1,475 lines

Riemannian geometry of the open probability simplex `OpenSimplex c` in `PaperLib.InformationGeometry`.

**Main definitions**

- `simplexSphereMap`, `PositiveSphereOrthant`, `unitSpherePosOrthant`, `simplexSphereDiffeomorph`: the square-root sphere embedding onto the positive orthant $S^{c-1}_{>0}(2)$ of the radius-$2$ sphere, with manifold structure pulled back via `TauCeti.Geometry.Manifold.Instances.Comap`.
- `fisherRaoMetric`, `instMetricSpaceOpenSimplex`, `positiveSphereOrthantMetric`: analytic Fisher–Rao Riemannian metric and induced metric space on `OpenSimplex c`.
- `replicatorOp`, `closedReplicatorOp`, `replicatorOpCLM`: the replicator operator on the open and closed probability simplices.

**Main results**

- `inner_positiveSphereOrthant_mfderiv_simplexSphereDiffeomorph`: $\psi_c$ is a Riemannian isometry onto $S^{c-1}_{>0}(2)$.
- `dist_openSimplex_eq`: closed-form Fisher–Rao geodesic distance $d_{\mathrm{FR}}(p, q) = 2 \arccos\bigl(\sum_j \sqrt{p_j q_j}\bigr)$.
- `mgradient_eq_replicatorOp_of_hasFDerivAt`, `mgradient_eq_replicatorOp_gradient`, `mgradient_inner_eq_replicatorOp`, `ker_replicatorOpCLM`, `surjective_replicatorOp`, `norm_closedReplicatorOp_le_proj`, `norm_closedReplicatorOp_sub_le`, `mfderiv_simplexExp_apply`, `mfderiv_simplexExp_tangent_apply`, `lipschitzWith_simplexExp`.

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Chentsov 2000](https://doi.org/10.1090/mmono/053), *Statistical Decision Rules and Optimal Inference*; [Rao 1992](https://doi.org/10.1007/978-1-4612-0919-5_16), *Information and the Accuracy Attainable in the Estimation of Statistical Parameters*; [Amari 2016](https://doi.org/10.1007/978-4-431-55978-8), *Information Geometry and Its Applications*


### Lifted Smooth Spiral Counterexamples on Simplices and Product Simplices

`PaperLib.Geometry.InformationGeometry.FisherRao.SpiralObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/InformationGeometry/FisherRao/SpiralObstruction.lean) · 1 public theorems · 15 definitions · 887 lines

Stereographic lifting of the Palis–de Melo planar spiral obstruction (`PaperLib.InformationGeometry.exists_spiralObstruction_plane`) to the three-strategy simplex $\mathcal{S}_3 \subset \mathbb{R}^3$ and the single-population product simplex $(\mathcal{S}_3)^1 \subset \mathbb{R}^{1 \times 3}$:

- `PaperLib.InformationGeometry.exists_spiralObstruction_simplex`: constructs compactly supported $C^\infty$ potentials $J \colon \mathbb{R}^3 \to \mathbb{R}$ and $J_1 \colon \mathbb{R}^{1 \times 3} \to \mathbb{R}$ with globally Lipschitz gradients whose interior Fisher–Rao replicator trajectories remain inside compact interior subsets yet fail to converge as $t \to +\infty$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_spiralObstruction_simplex`

**Sources**: [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Ay, Jost, Lê & Schwachhöfer 2017](https://doi.org/10.1007/978-3-319-56478-4), *Information Geometry*; [Palis & de Melo 1982](https://doi.org/10.1007/978-1-4612-5703-5), *Geometric Theory of Dynamical Systems*; [Absil, Mahony & Andrews 2005](https://doi.org/10.1137/040605266), *Convergence of the Iterates of Descent Methods for Analytic Cost Functions*


