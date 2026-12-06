# Spherical Design

Area `PaperLib.NumericalAnalysis.SphericalDesign` of DeepMind's PaperLib: 14 modules, 287 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AreaRegularPartition` | 26 | Area-Regular Spherical Partitions and Geodesic Partition Norm |
| `Basic` | 28 | Spherical $t$-Designs, Cardinality Lower Bounds, and Riesz Reproducing Kernels |
| `CollarMeasure` | 15 | Polar Collar Parametrization and Spherical Product-Measure Factorization |
| `GivensRotation` | 28 | Givens Rotations, Coordinate-Pair Factorization, and Local Spherical Alignment |
| `HermiteInterpolation` | 5 | Hermite Interpolation and Rolle Lower Bounds for Completely Monotone Potentials |
| `KuijlaarsSaff` | 3 | Kuijlaars–Saff Small-Diameter Area-Regular Partitions Across All Dimensions |
| `MarcinkiewiczZygmund` | 17 | Marcinkiewicz–Zygmund $L^1$ Inequalities on the Unit Sphere |
| `QmcDesignError` | 9 | Jittered QMC Error Bounds in Spherical Sobolev Spaces |
| `SharpConfiguration` | 25 | Sharp Spherical Configurations and Gegenbauer Linear Programming Bounds |
| `SphereSobolevWce` | 17 | Worst-Case Spherical Sobolev Error and Jittered Sampling Measures |
| `SphericalGradient` | 36 | Spherical Gradient, $L^1$-Gradient Norm Ball, and Topological Design Criterion |
| `TorusOscillation` | 18 | Shifted de la Vallée Poussin Oscillation and Iterated Torus Product Kernels |
| `UniversalOptimality` | 9 | Universal Optimality of Sharp Spherical Configurations |
| `ValleePoussin` | 51 | Univariate Fejér and de la Vallée Poussin Kernels, Circular Distance, and Reproduction |

### Area-Regular Spherical Partitions and Geodesic Partition Norm

`PaperLib.NumericalAnalysis.SphericalDesign.AreaRegularPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/AreaRegularPartition.lean) · 26 public theorems · 5 definitions · 758 lines

Area-regular partitions $S^d = \bigcup_{i=1}^N R_i$ into closed equal-measure cells with pairwise null overlaps, geodesic cell diameter and partition norm, point-augmentation stability, and equal circular-arc partitions on $S^1$:

- `Quadrature.cellGeodesicDiam`, `Quadrature.IsAreaRegularPartition`, `Quadrature.partitionNorm`.
- `Quadrature.IsAreaRegularPartition.sum_setIntegral_eq`, `Quadrature.IsAreaRegularPartition.insert_points`, `Quadrature.exists_areaRegularPartition_dim_one`.

**Main declarations**

- `Quadrature.cellGeodesicDiam`, `Quadrature.IsAreaRegularPartition`, `Quadrature.isAreaRegularPartition_of_closed_cover_measureReal`, `Quadrature.partitionNorm`.
- `Quadrature.exists_hemisphere_isAreaRegularPartition`, `Quadrature.exists_not_isAreaRegularPartition`, `Quadrature.IsAreaRegularPartition.insert_points`, `Quadrature.exists_areaRegularPartition_dim_one`.

**Literature-linked results**

- *theorem, exact match* — Proves integral additivity across area-regular cells, stability under point augmentation, and explicit equal-arc constructions on S^1. (5 declarations; Kuijlaars & Saff 1998; Borodachov, Hardin & Saff 2019)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Kuijlaars & Saff 1998](https://doi.org/10.1090/s0002-9947-98-02119-9), *Asymptotics for minimal discrete energy on the sphere*; [Brauchart, Saff, Sloan & Womersley 2014](https://doi.org/10.1090/s0025-5718-2014-02839-1), *QMC designs: Optimal order Quasi Monte Carlo integration schemes on the sphere*


### Spherical $t$-Designs, Cardinality Lower Bounds, and Riesz Reproducing Kernels

`PaperLib.NumericalAnalysis.SphericalDesign.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/Basic.lean) · 28 public theorems · 11 definitions · 709 lines

Unit-sphere geodesic metric, spherical $t$-designs, Delsarte–Goethals–Seidel cardinality lower bounds, and Riesz reproducing-kernel characterizations on $S^d \subseteq \mathbb{R}^{d+1}$:

1. **Unit sphere, probability measure, and geodesic distance**: `Quadrature.UnitSphere`, `Quadrature.sphereProbMeasure`, geodesic distance `Metric.sphericalDist`, and chordal norm equivalence $\|x - y\| \le \rho(x, y) \le \frac{\pi}{2}\|x - y\|$.
2. **Spherical $t$-designs and lower bounds**: `Quadrature.IsSphericalDesign`, `[Nontrivial]` antipodal positive and single-point negative witnesses, even-degree bound $N \ge \binom{d+k}{d} + \binom{d+k-1}{d}$, and asymptotic bound $N \ge c_d t^d$.
3. **Zero-mean polynomial space and Riesz reproducing kernel**: `Quadrature.unitSpherePolySubmodule`, `Quadrature.zeroMeanSpherePoly`, `Quadrature.zeroMeanSpherePolyLp`, `Quadrature.reproducingPoly`, `Quadrature.reproducingPolyLp`, and characterization $\sum_{i=1}^N G_{x_i} = 0$.

**Main declarations**

- `Quadrature.UnitSphere`, `Quadrature.sphereProbMeasure`, `Metric.norm_sub_le_sphericalDist`, `Metric.sphericalDist_le_pi_div_two_mul_norm_sub`.
- `Quadrature.IsSphericalDesign`, `Quadrature.card_ge_choose_add_choose_of_even_design`, `Quadrature.exists_const_mul_pow_le_of_isSphericalDesign`.
- `Quadrature.unitSpherePolySubmodule`, `Quadrature.zeroMeanSpherePoly`, `Quadrature.reproducingPolyLp`, `Quadrature.isSphericalDesign_iff_sum_reproducingPolyLp_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves chordal-geodesic metric equivalence, the Delsarte-Goethals-Seidel cardinality lower bound for even spherical designs, asymptotic t^d lower growth, and the reproducing-kernel characterization of spherical t-designs. (7 declarations; Delsarte, Goethals & Seidel 1977; Bannai & Bannai 2009; Seymour & Zaslavsky 1984; Hardin & Sloane 1996)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Müller 1966](https://doi.org/10.1007/bfb0094775), *Spherical Harmonics*; [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Bannai & Bannai 2009](https://doi.org/10.1016/j.ejc.2008.11.007), *A survey on spherical designs and algebraic combinatorics on spheres*; [Seymour & Zaslavsky 1984](https://doi.org/10.1016/0001-8708(84)90022-7), *Averaging sets: A generalization of mean values and spherical designs*; [Hardin & Sloane 1996](https://doi.org/10.1007/bf02711518), *McLaren’s improved snub cube and other new spherical designs in three dimensions*


### Polar Collar Parametrization and Spherical Product-Measure Factorization

`PaperLib.NumericalAnalysis.SphericalDesign.CollarMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/CollarMeasure.lean) · 15 public theorems · 3 definitions · 665 lines

Polar collar map $\Psi_m : S^m \times \mathbb{R} \to S^{m+1}$, geodesic collar-cell diameter estimates, colatitude cumulative distribution function $F_{m+1}$, and product-measure factorization $\mu_{m+1}(\Psi_m(A \times [\alpha, \beta])) = \mu_m(A)(F_{m+1}(\beta) - F_{m+1}(\alpha))$.

**Main declarations**

- `Quadrature.collarMap`, `Quadrature.collarCell`, `Quadrature.isClosed_collarCell`, `Quadrature.cellGeodesicDiam_collarCell_le`.
- `Quadrature.colatitudeCDF`, `Quadrature.strictMonoOn_colatitudeCDF`, `Quadrature.exists_colatitude_quantile`, `Quadrature.measureReal_collarCell`.

**Literature-linked results**

- *theorem, exact match* — Proves closedness and geodesic diameter bounds for polar collar cells, strict monotonicity and quantile inversion of the colatitude CDF, and product-measure factorization on spherical collars. (6 declarations; Kuijlaars & Saff 1998; Borodachov, Hardin & Saff 2019)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Kuijlaars & Saff 1998](https://doi.org/10.1090/s0002-9947-98-02119-9), *Asymptotics for minimal discrete energy on the sphere*


### Givens Rotations, Coordinate-Pair Factorization, and Local Spherical Alignment

`PaperLib.NumericalAnalysis.SphericalDesign.GivensRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/GivensRotation.lean) · 28 public theorems · 6 definitions · 1,327 lines

This module develops planar Givens rotations on $\mathbb{R}^{d+1}$, the canonical enumeration of all $\binom{d+1}{2} = d(d+1)/2$ strictly ordered coordinate pairs, their iterated orthogonal product `PaperLib.Quadrature.givensProd`, trigonometric-polynomial slice invariance along single-angle updates, and a quantitative local alignment theorem on $S^d$ under standard Lean axioms:

1. **Planar Givens rotations**: `PaperLib.Quadrature.givensRotation`, coordinate evaluation lemmas, composition and inverse laws, joint continuity, and perturbation bound $\|R_{a,b}(\theta) v - v\| \le |\theta| \|v\|$.
2. **Canonical pair enumeration and product rotations**: `PaperLib.Quadrature.givensCount`, `PaperLib.Quadrature.givensPairs`, `PaperLib.Quadrature.givensPartialProd`, `PaperLib.Quadrature.givensProd`, and single-coordinate update factorization preserving `Complex.IsTrigPolyDegLE m` for multivariate polynomials of total degree at most $m$.
3. **Local spherical alignment**: `PaperLib.Quadrature.givensProd_eq_of_sphericalDist_le` and `PaperLib.Quadrature.exists_givensProd_eq_of_sphericalDist_le` for $d \ge 1$, together with a $d = 0$ sharpness witness (`PaperLib.Quadrature.not_exists_givensProd_eq_dim_zero`) and a concrete $d = 1$ coordinate-rotation check (`PaperLib.Quadrature.givensProd_dim_one_basis`).

**Main definitions**

- `PaperLib.Quadrature.givensRotation`: planar Givens rotation in the `(a, b)`-plane of `ℝ^(d+1)`.
- `PaperLib.Quadrature.givensCount`, `PaperLib.Quadrature.givensPairs`: canonical count `d(d+1)/2` and bijection onto strictly ordered coordinate pairs `{(a, b) | a < b}`.
- `PaperLib.Quadrature.givensPartialProd`, `PaperLib.Quadrature.givensProd`: prefix and full ordered products of planar Givens rotations.

**Main results**

- `PaperLib.Quadrature.givensRotation_apply_left`, `PaperLib.Quadrature.givensRotation_apply_right`, `PaperLib.Quadrature.givensRotation_apply_of_ne`, `PaperLib.Quadrature.givensRotation_zero`, `PaperLib.Quadrature.givensRotation_symm`, `PaperLib.Quadrature.givensRotation_add`, `PaperLib.Quadrature.continuous_givensRotation`, `PaperLib.Quadrature.norm_givensRotation_sub_self_le`: coordinate evaluation, algebraic laws, continuity, and perturbation estimate `‖R_{a,b}(θ)v - v‖ ≤ |θ|‖v‖`.
- `PaperLib.Quadrature.card_orderedPairs_eq_givensCount`, `PaperLib.Quadrature.continuous_givensProd`, `PaperLib.Quadrature.exists_givensProd_update_eq`, `PaperLib.Quadrature.isTrigPolyDegLE_eval_givensProd_update`, `PaperLib.Quadrature.isTrigPolyDegLE_sphereEval_givensProd_update`: pair enumeration, single-coordinate slice factorization, and trigonometric degree invariance.
- `PaperLib.Quadrature.givensProd_eq_of_sphericalDist_le`, `PaperLib.Quadrature.exists_givensProd_eq_of_sphericalDist_le`, `PaperLib.Quadrature.givensProd_dim_one_basis`, `PaperLib.Quadrature.not_exists_givensProd_eq_dim_zero`: quantitative local alignment on `S^d` for `d ≥ 1` and `d = 0, 1` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves perturbation bounds for Givens rotations, single-angle trigonometric-polynomial slice invariance on S^d, and quantitative local spherical alignment by Givens products. (6 declarations; George & Heath 1980; Bindel, Demmel, Kahan & Marques 2002; Golub & Van Loan 2013; Dai & Xu 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [George & Heath 1980](https://doi.org/10.1016/0024-3795(80)90159-7), *Solution of sparse linear least squares problems using givens rotations*; [Bindel, Demmel, Kahan & Marques 2002](https://doi.org/10.1145/567806.567809), *On computing Givens rotations reliably and efficiently*


### Hermite Interpolation and Rolle Lower Bounds for Completely Monotone Potentials

`PaperLib.NumericalAnalysis.SphericalDesign.HermiteInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/HermiteInterpolation.lean) · 5 public theorems · 1 definitions · 850 lines

Develops finite-node polynomial Hermite interpolation on $\mathbb{R}$ and iterated Rolle remainder estimates for potentials $f$ completely monotone on $(0, 4]$ via the reflected function $g(t) = f(2 - 2t)$ on $[-1, 1)$ under standard Lean axioms:

1. **Existence and uniqueness of Hermite interpolants on finite node sets**: `Quadrature.exists_hermiteInterp_finset` and `Quadrature.eq_of_hermiteInterp_finset` establish existence and uniqueness of the degree $\le 2|S| - 1$ polynomial matching prescribed values and derivatives on a nonempty finite set $S \subset \mathbb{R}$.
2. **Rolle lower bounds under complete monotonicity on $(0, 4]$**: For $S \subset [-1, 1)$ nonempty and $p$ interpolating $g(t) = f(2 - 2t)$ and its within-derivative on $[-1, 1)$ at $S$, `Quadrature.hermiteInterp_le_of_completelyMonotoneOn` proves $p(u) \le f(2 - 2u)$ on $[-1, 1)$, `Quadrature.hermiteInterp_lt_of_strict` proves strict inequality on $[-1, 1) \setminus S$ under strict complete monotonicity on $(0, 4)$, and `Quadrature.hermiteInterp_eval_one_lt_of_strict` proves the endpoint strict bound $p(1) < f(0)$ when $f$ is continuous on $[0, 4]$.

**Main declarations**

- `Quadrature.exists_hermiteInterp_finset`, `Quadrature.eq_of_hermiteInterp_finset`
- `Quadrature.hermiteInterp_le_of_completelyMonotoneOn`, `Quadrature.hermiteInterp_lt_of_strict`, `Quadrature.hermiteInterp_eval_one_lt_of_strict`

**Literature-linked results**

- *theorem, exact match* — Proves existence and uniqueness of degree &lt;= 2|S|-1 Hermite interpolants on finite node sets and iterated Rolle lower bounds for completely monotone potentials on (0, 4]. (5 declarations; Cohn & Kumar 2006; Borodachov, Hardin & Saff 2019; Stoer & Bulirsch 2002)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*


### Kuijlaars–Saff Small-Diameter Area-Regular Partitions Across All Dimensions

`PaperLib.NumericalAnalysis.SphericalDesign.KuijlaarsSaff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/KuijlaarsSaff.lean) · 3 public theorems · 0 definitions · 875 lines

Inductive construction proving that for every sphere dimension $d \ge 1$, there exists a constant $B_d > 0$ such that for every $N \ge 1$, $S^d$ admits an $N$-cell area-regular partition $R = (R_1, \dots, R_N)$ with geodesic partition norm $\|R\| \le B_d N^{-1/d}$.

**Main declarations**

- `Quadrature.exists_slab_partition`.
- `Quadrature.exists_areaRegularPartition_succ`.
- `Quadrature.exists_areaRegularPartition_norm_le`.

**Literature-linked results**

- *theorem, exact match* — Proves the inductive Kuijlaars-Saff theorem constructing N-cell area-regular partitions of S^d (d >= 1) with geodesic partition norm O(N^{-1/d}). (3 declarations; Kuijlaars & Saff 1998; Borodachov, Hardin & Saff 2019)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Kuijlaars & Saff 1998](https://doi.org/10.1090/s0002-9947-98-02119-9), *Asymptotics for minimal discrete energy on the sphere*


### Marcinkiewicz–Zygmund $L^1$ Inequalities on the Unit Sphere

`PaperLib.NumericalAnalysis.SphericalDesign.MarcinkiewiczZygmund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/MarcinkiewiczZygmund.lean) · 17 public theorems · 2 definitions · 817 lines

This module establishes the spherical $L^1$ Marcinkiewicz–Zygmund inequalities for area-regular partitions of $S^d$ ($d \ge 1$) under standard Lean axioms:

1. **Isometry invariance of area-regular partitions**: `PaperLib.Quadrature.sphereIsometryEquiv`, geodesic-diameter invariance (`PaperLib.Quadrature.cellGeodesicDiam_map_linearIsometryEquiv`), `PaperLib.Quadrature.IsAreaRegularPartition.map_linearIsometryEquiv`, and mesh-norm invariance (`PaperLib.Quadrature.partitionNorm_map_linearIsometryEquiv`).
2. **$L^1$ Marcinkiewicz–Zygmund inequality for polynomials**: explicit radius `PaperLib.Quadrature.mzRadius` with `PaperLib.Quadrature.mzRadius_pos`, `PaperLib.Quadrature.marcinkiewiczZygmund_sphere_l1`, and existential form `PaperLib.Quadrature.exists_marcinkiewiczZygmund_sphere_l1`.
3. **$L^1$ Marcinkiewicz–Zygmund inequality for spherical gradients**: using the same radius `PaperLib.Quadrature.mzRadius`, `PaperLib.Quadrature.marcinkiewiczZygmund_sphericalGrad`, `PaperLib.Quadrature.exists_marcinkiewiczZygmund_sphericalGrad`, and the combined theorem `PaperLib.Quadrature.exists_marcinkiewiczZygmund_sphere_l1_and_sphericalGrad`.
4. **Degree-zero exactness and mesh sharpness**: `PaperLib.Quadrature.marcinkiewiczZygmund_sphere_l1_deg_zero`, `PaperLib.Quadrature.marcinkiewiczZygmund_sphericalGrad_deg_zero`, `PaperLib.Quadrature.not_marcinkiewiczZygmund_sphere_l1_without_mesh`, and `PaperLib.Quadrature.not_marcinkiewiczZygmund_sphericalGrad_without_mesh`.

**Main definitions**

- `PaperLib.Quadrature.sphereIsometryEquiv`: restriction of a linear isometry equivalence of `ℝ^(d+1)` to `UnitSphere d`.
- `PaperLib.Quadrature.mzRadius`: explicit radius constant `r_d > 0` governing the mesh-norm threshold in the spherical $L^1$ Marcinkiewicz–Zygmund inequalities.

**Main results**

- `PaperLib.Quadrature.sphereIsometryEquiv_apply`, `PaperLib.Quadrature.sphereIsometryEquiv_symm`, `PaperLib.Quadrature.sphericalDist_sphereIsometryEquiv`, `PaperLib.Quadrature.cellGeodesicDiam_map_linearIsometryEquiv`, `PaperLib.Quadrature.IsAreaRegularPartition.map_linearIsometryEquiv`, `PaperLib.Quadrature.partitionNorm_map_linearIsometryEquiv`: orthogonal invariance of spherical distances, cell diameters, area-regular partitions, and mesh norms.
- `PaperLib.Quadrature.mzRadius_pos`, `PaperLib.Quadrature.marcinkiewiczZygmund_sphere_l1`, `PaperLib.Quadrature.exists_marcinkiewiczZygmund_sphere_l1`: spherical $L^1$ Marcinkiewicz–Zygmund inequality for polynomials on area-regular partitions.
- `PaperLib.Quadrature.marcinkiewiczZygmund_sphericalGrad`, `PaperLib.Quadrature.exists_marcinkiewiczZygmund_sphericalGrad`, `PaperLib.Quadrature.exists_marcinkiewiczZygmund_sphere_l1_and_sphericalGrad`: spherical gradient $L^1$ Marcinkiewicz–Zygmund inequality and combined theorem.
- `PaperLib.Quadrature.marcinkiewiczZygmund_sphere_l1_deg_zero`, `PaperLib.Quadrature.marcinkiewiczZygmund_sphericalGrad_deg_zero`, `PaperLib.Quadrature.not_marcinkiewiczZygmund_sphere_l1_without_mesh`, `PaperLib.Quadrature.not_marcinkiewiczZygmund_sphericalGrad_without_mesh`: degree-zero exactness and mesh-condition sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves isometry invariance of partition norms and the spherical L^1 Marcinkiewicz-Zygmund inequalities for polynomials and their spherical gradients on area-regular partitions. (6 declarations; Mhaskar, Narcowich & Ward 2000; Dai & Xu 2013)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Mhaskar, Narcowich & Ward 2000](https://doi.org/10.1090/s0025-5718-00-01240-0), *Spherical Marcinkiewicz-Zygmund inequalities and positive quadrature*


### Jittered QMC Error Bounds in Spherical Sobolev Spaces

`PaperLib.NumericalAnalysis.SphericalDesign.QmcDesignError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/QmcDesignError.lean) · 9 public theorems · 2 definitions · 1,454 lines

Establishes under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) base-case, hypothesis-sharpness, and optimal two-sided Brauchart–Saff–Sloan–Womersley jittered quasi-Monte Carlo error bounds on $S^d$ over the worst-case squared Sobolev quadrature error (`Quadrature.sphereSobolevWceSq`) and root-mean-square error (`Quadrature.qmcJitteredRmse`) imported from `PaperLib.NumericalAnalysis.SphericalDesign.SphereSobolevWce`:

1. **Base case and hypothesis-sharpness witnesses**: single-cell lower bound `Quadrature.qmcJitteredRmse_base_one` ($N = 1$, $d \ge 1$, $s > d/2$), nonexistence of $3$-cell area-regular partitions on $S^0$ (`Quadrature.not_exists_areaRegularPartition_zero_three`), and circle Sobolev-$H^2$ lower bound and upper-rate refutation (`Quadrature.qmcJitteredRmse_equalArcPartition_sobolev_two_lower`, `Quadrature.not_qmcJitteredRmse_upper_bound_circle_sobolev_two`) showing sharpness of $s < d/2 + 1$.
2. **Brauchart–Saff–Sloan–Womersley jittered QMC error bounds**: two-sided optimal rate $N^{-s/d}$ for $d \ge 1$ and $d/2 < s < d/2 + 1$ (`Quadrature.brauchart_qmc_jittered_error_bounds`) proved unconditionally via the reproducing- kernel mode decomposition (`SobolevKernelFormula`) and zonal-harmonic oscillation / flat-top kernel bounds (`ZonalHarmonicBounds`), together with explicit existence via Kuijlaars–Saff partitions (`Quadrature.exists_jittered_qmc_error_bounds`).

**Main results**

- `Quadrature.qmcJitteredRmse_base_one`, `Quadrature.not_exists_areaRegularPartition_zero_three`, `Quadrature.equalArcPartition`, `Quadrature.isAreaRegularPartition_equalArcPartition`, `Quadrature.partitionNorm_equalArcPartition_le`, `Quadrature.qmcJitteredRmse_equalArcPartition_sobolev_two_lower`, `Quadrature.not_qmcJitteredRmse_upper_bound_circle_sobolev_two`.
- `Quadrature.brauchart_qmc_jittered_error_bounds`, `Quadrature.exists_jittered_qmc_error_bounds`.

**Literature-linked results**

- *theorem, exact match* — Proves optimal two-sided Brauchart-Saff-Sloan-Womersley jittered QMC root-mean-square error bounds in fractional spherical Sobolev spaces H^s(S^d) together with sharpness witnesses. (6 declarations; Brauchart, Saff, Sloan & Womersley 2014; Sloan & Womersley 2004; Borodachov, Hardin & Saff 2019)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Brauchart, Saff, Sloan & Womersley 2014](https://doi.org/10.1090/s0025-5718-2014-02839-1), *QMC designs: Optimal order Quasi Monte Carlo integration schemes on the sphere*; [Sloan & Womersley 2004](https://doi.org/10.1023/b:acom.0000016428.25905.da), *Extremal Systems of Points and Numerical Integration on the Sphere*


### Sharp Spherical Configurations and Gegenbauer Linear Programming Bounds

`PaperLib.NumericalAnalysis.SphericalDesign.SharpConfiguration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/SharpConfiguration.lean) · 25 public theorems · 8 definitions · 1,175 lines

Gegenbauer polynomial basis expansions, sharp point configurations on the unit sphere $S^d \subseteq \mathbb{R}^{d+1}$, Delsarte–Goethals–Seidel distance-count lower bounds, and Delsarte–Yudin / Cohn–Kumar linear programming bounds for pairwise chordal energies under standard Lean axioms:

1. **Spherical Gegenbauer basis coordinates (`Polynomial`)**: `Polynomial.sphericalGegenbauerCoeff`, degree truncation `Polynomial.sphericalGegenbauerCoeff_eq_zero_of_natDegree_lt`, basis expansion `Polynomial.eq_sum_sphericalGegenbauerCoeff`, and uniqueness `Polynomial.sphericalGegenbauerCoeff_unique` for ambient dimension $D \ge 2$.
2. **Pairwise inner products, sharp configurations, and chordal energy (`Quadrature`)**: `Quadrature.pairInnerProducts`, `Quadrature.IsSharpConfiguration`, and `Quadrature.pairChordalEnergy` with inner-product and additive-constant identities.
3. **Gegenbauer spherical-design criterion and Delsarte–Yudin energy bounds**: `Quadrature.isSphericalDesign_iff_sum_sphericalGegenbauerPoly_eq_zero`, polynomial energy lower bound `Quadrature.pairChordalEnergy_poly_le_of_gegenbauerCoeff_nonneg`, and equality rigidity `Quadrature.isSphericalDesign_of_pairChordalEnergy_poly_eq`.
4. **Delsarte–Goethals–Seidel distance bound, cross-polytope witness, and $m = 1$ optimality**: `Quadrature.card_pairInnerProducts_ge_of_odd_design`, the regular cross-polytope sharp configuration `Quadrature.crossPolytopeSphereConfig` ($m = 2$), the $m = 1$ completely monotone optimality theorem `Quadrature.pairChordalEnergy_le_of_isSharpConfiguration_one`, and two hypothesis-sharpness counterexamples.

**Main declarations**

- `Polynomial.sphericalGegenbauerCoeff`, `Polynomial.eq_sum_sphericalGegenbauerCoeff`, `Polynomial.sphericalGegenbauerCoeff_unique`.
- `Quadrature.pairInnerProducts`, `Quadrature.IsSharpConfiguration`, `Quadrature.pairChordalEnergy`.
- `Quadrature.isSphericalDesign_iff_sum_sphericalGegenbauerPoly_eq_zero`, `Quadrature.pairChordalEnergy_poly_le_of_gegenbauerCoeff_nonneg`, `Quadrature.isSphericalDesign_of_pairChordalEnergy_poly_eq`.
- `Quadrature.card_pairInnerProducts_ge_of_odd_design`, `Quadrature.crossPolytopeSphereConfig`, `Quadrature.isSharpConfiguration_two_crossPolytopeSphereConfig`, `Quadrature.pairChordalEnergy_le_of_isSharpConfiguration_one`, `Quadrature.exists_not_pairChordalEnergy_le_of_not_completelyMonotone`, `Quadrature.exists_not_pairChordalEnergy_le_of_not_isSharpConfiguration`.

**Literature-linked results**

- *theorem, exact match* — Proves Gegenbauer basis uniqueness, the Delsarte-Yudin linear programming lower bound for pairwise chordal energy, distance-count bounds for odd spherical designs, and sharpness of the cross-polytope. (8 declarations; Cohn & Kumar 2006; Delsarte, Goethals & Seidel 1977; Bannai & Bannai 2009; Borodachov, Hardin & Saff 2019)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Bannai & Bannai 2009](https://doi.org/10.1016/j.ejc.2008.11.007), *A survey on spherical designs and algebraic combinatorics on spheres*


### Worst-Case Spherical Sobolev Error and Jittered Sampling Measures

`PaperLib.NumericalAnalysis.SphericalDesign.SphereSobolevWce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/SphereSobolevWce.lean) · 17 public theorems · 7 definitions · 949 lines

Defines jittered quasi-Monte Carlo sampling laws over area-regular partitions on $S^d$ (`Quadrature.jitteredSampleMeasure`), worst-case squared quadrature error in fractional spherical Sobolev spaces $H^s(S^d)$ (`Quadrature.sphereSobolevWceSq`), and root-mean-square error (`Quadrature.qmcJitteredRmse`), and proves under standard Lean axioms for $d \ge 1$ and $s > d / 2$:

1. **Harmonic dimension growth and spherical Sobolev embedding**: `Quadrature.harmonics_finrank_le` and `Quadrature.continuousMap_norm_le_const_mul_sphereSobolevNorm`.
2. **Regularity, integrability, and deterministic node extraction**: boundedness `Quadrature.bddAbove_sphereSobolevWceSqSet`, continuity `Quadrature.continuous_sphereSobolevWceSq`, integrability `Quadrature.integrable_sphereSobolevWceSq`, and first-moment extraction `Quadrature.exists_mem_pi_sphereSobolevWceSq_le`.

**Main declarations**

- `Quadrature.jitteredSampleMeasure`, `Quadrature.isProbabilityMeasure_jitteredSampleMeasure`, `Quadrature.jitteredSampleMeasure_pi`.
- `Quadrature.sphereSobolevWceSq`, `Quadrature.qmcJitteredRmse`, `Quadrature.qmcJitteredRmse_sq_eq_integral`.
- `Quadrature.harmonics_finrank_le`, `Quadrature.continuousMap_norm_le_const_mul_sphereSobolevNorm`.
- `Quadrature.bddAbove_sphereSobolevWceSqSet`, `Quadrature.le_sphereSobolevWceSq_of_mem`, `Quadrature.continuous_sphereSobolevWceSq`, `Quadrature.integrable_sphereSobolevWceSq`, `Quadrature.exists_mem_pi_sphereSobolevWceSq_le`.

**Literature-linked results**

- *theorem, exact match* — Proves spherical harmonic dimension bounds, continuous Sobolev embedding for s > d/2, continuity and integrability of worst-case squared error, and existence of deterministic point configurations meeting the RMSE bound. (7 declarations; Brauchart, Saff, Sloan & Womersley 2014; Sloan & Womersley 2004; Dai & Xu 2013)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Brauchart, Saff, Sloan & Womersley 2014](https://doi.org/10.1090/s0025-5718-2014-02839-1), *QMC designs: Optimal order Quasi Monte Carlo integration schemes on the sphere*; [Sloan & Womersley 2004](https://doi.org/10.1023/b:acom.0000016428.25905.da), *Extremal Systems of Points and Numerical Integration on the Sphere*


### Spherical Gradient, $L^1$-Gradient Norm Ball, and Topological Design Criterion

`PaperLib.NumericalAnalysis.SphericalDesign.SphericalGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/SphericalGradient.lean) · 36 public theorems · 6 definitions · 761 lines

Flags: states conjecture(s)

Differential calculus of polynomials on $S^d \subseteq \mathbb{R}^{d+1}$, geometry of the open unit ball $\Omega$ of the $L^1$-spherical-gradient norm on zero-mean spherical polynomials $\mathcal{P}_t(S^d)$, the acute-angle Brouwer existence criterion for spherical $t$-designs, and concatenation and nesting of spherical designs.

**Main declarations**

- `Quadrature.IsSphericalDesign.append`, `Quadrature.radialExtension`, `Quadrature.sphericalGrad`, `Quadrature.sphericalGrad_sphereEval`, `Quadrature.inner_sphericalGrad_self`, `Quadrature.continuous_sphericalGrad_of_mem`, `Quadrature.exists_mvPolynomial_sphericalGrad_coord`, `Quadrature.hasDerivWithinAt_eval_sphere_curve`, `Quadrature.abs_sub_le_sphericalDist_mul_of_norm_sphericalGrad_le`.
- `Quadrature.sphericalGradL1Norm`, `Quadrature.eq_zero_of_sphericalGradL1Norm_eq_zero`, `Quadrature.sphericalGradUnitBall`, `Quadrature.isOpen_sphericalGradUnitBall`, `Quadrature.isBounded_sphericalGradUnitBall`, `Quadrature.isBounded_image_equivLp_sphericalGradUnitBall`, `Quadrature.not_isBounded_sphericalGradUnitBall_zero`, `Quadrature.mem_frontier_sphericalGradUnitBall_iff`, `Quadrature.nonempty_frontier_sphericalGradUnitBall`, `Quadrature.isCompact_frontier_sphericalGradUnitBall`.
- `Quadrature.exists_isSphericalDesign_of_continuous_sum_pos_on_frontier`, `Quadrature.NestedSphericalDesignConjecture`.

**Literature-linked results**

- *theorem, exact match* — Proves orthogonality and Lipschitz bounds for the spherical gradient, compactness of the L^1-gradient unit sphere, design concatenation, and the acute-angle Brouwer existence criterion for spherical t-designs. (7 declarations; Zheng & Zhuang 2024; Delsarte, Goethals & Seidel 1977; Seymour & Zaslavsky 1984; Dai & Xu 2013)
- *conjecture, exact match* — States the optimal-order nested spherical designs conjecture of Zheng and Zhuang (2024): existence of a dimension-dependent constant C > 0 such that spherical t_1-designs of size C t_1^d extend to spherical t-designs of size C t^d for all 1 &lt;= t_1 &lt; t. (1 declaration; Zheng & Zhuang 2024; Delsarte, Goethals & Seidel 1977; Dai & Xu 2013)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Zheng & Zhuang 2024](https://doi.org/10.1016/j.acha.2024.101672), *On the existence and estimates of nested spherical designs*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Seymour & Zaslavsky 1984](https://doi.org/10.1016/0001-8708(84)90022-7), *Averaging sets: A generalization of mean values and spherical designs*


### Shifted de la Vallée Poussin Oscillation and Iterated Torus Product Kernels

`PaperLib.NumericalAnalysis.SphericalDesign.TorusOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/TorusOscillation.lean) · 18 public theorems · 4 definitions · 1,223 lines

Univariate and multi-angle shifted local oscillation estimates for the delayed de la Vallée Poussin kernel $V_m = 2 K_{2m} - K_m$ and iterated torus averages under standard Lean axioms, following Ch. de la Vallée Poussin (1919) and F. Dai and Y. Xu, *Approximation Theory and Harmonic Analysis on Spheres and Balls*, Springer (2013).

**Main definitions**

- `PaperLib.Quadrature.deLaValleePoussinOsc`: shifted local oscillation functional $\Phi_{m,\eta}(\varphi) = \sup_{\theta \in [-\eta, \eta]} |V_m(\theta - \varphi) - V_m(-\varphi)|$.
- `PaperLib.Quadrature.torusAvg`: iterated normalized torus average over `[0, 2π]^s`.
- `PaperLib.Quadrature.prodDvpOsc`: majorant for the `s`-fold product de la Vallée Poussin shifted oscillation.

**Main results**

- `PaperLib.Quadrature.deLaValleePoussinOsc_nonneg`, `PaperLib.Quadrature.le_deLaValleePoussinOsc`, `PaperLib.Quadrature.continuous_deLaValleePoussinOsc`, `PaperLib.Quadrature.integral_deLaValleePoussinOsc_le`: regularity and $L^1$ bound $\frac{1}{2\pi} \int_0^{2\pi} \Phi_{m,\eta}(\varphi)\,d\varphi \le 220 m \eta$.
- `PaperLib.Quadrature.continuous_torusAvg_uncurry`, `PaperLib.Quadrature.torusAvg_sub`, `PaperLib.Quadrature.torusAvg_const_mul`, `PaperLib.Quadrature.torusAvg_mono`, `PaperLib.Quadrature.abs_torusAvg_le`, `PaperLib.Quadrature.torusAvg_reproducing`, `PaperLib.Quadrature.integral_torusAvg_comm`: continuity, linearity, torus product reproducing identity, and spherical Fubini interchange.
- `PaperLib.Quadrature.continuous_prodDvpOsc`, `PaperLib.Quadrature.abs_prod_dvp_sub_le`, `PaperLib.Quadrature.torusAvg_prodDvpOsc_le`: pointwise telescoping bound and multi-angle oscillation average estimate $I_s(\Omega_{s,m,\eta}) \le s \cdot 3^{s-1} \cdot 220 m \eta$.

**Literature-linked results**

- *theorem, exact match* — Proves L^1 bounds on shifted de la Vallee Poussin oscillations, trigonometric reproduction and Fubini symmetry of torus averages, and multi-angle product oscillation estimates. (6 declarations; Dai & Xu 2013; Mhaskar, Narcowich & Ward 2000; Zygmund 2003)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Mhaskar, Narcowich & Ward 2000](https://doi.org/10.1090/s0025-5718-00-01240-0), *Spherical Marcinkiewicz-Zygmund inequalities and positive quadrature*


### Universal Optimality of Sharp Spherical Configurations

`PaperLib.NumericalAnalysis.SphericalDesign.UniversalOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/UniversalOptimality.lean) · 9 public theorems · 1 definitions · 1,485 lines

Proves the Cohn–Kumar linear programming positivity theorems for Hermite interpolants of completely monotone potentials on $(0, 4]$ at the pairwise inner products of a sharp spherical configuration on $S^d$, establishes the $m = 1$ base case and hypothesis-sharpness counterexamples, and deduces universal optimality and equality rigidity under standard Lean axioms:

1. **Unconditional $m = 1$ base case and sharpness counterexamples**: `Quadrature.hermiteInterp_sphericalGegenbauerCoeff_nonneg_one` and `Quadrature.cohn_kumar_sharp_eq_iff_one` establish Hermite Gegenbauer nonnegativity and strict equality rigidity directly for $m = 1$; `Quadrature.exists_neg_gegenbauerCoeff_hermiteInterp_not_completelyMonotone` and `Quadrature.exists_zero_gegenbauerCoeff_hermiteInterp_one_of_strict` demonstrate sharpness of complete monotonicity and of the $m \ge 2$ condition for strict positivity.
2. **Cohn–Kumar Hermite Gegenbauer positivity theorems and universal optimality**: `Quadrature.hermiteInterp_sphericalGegenbauerCoeff_nonneg_of_isSharpConfiguration` and `Quadrature.hermiteInterp_sphericalGegenbauerCoeff_pos_of_isSharpConfiguration` prove the Cohn–Kumar (2007) positivity theorems for the Gegenbauer expansion of the Hermite interpolant via Gauss–Radau spherical quadrature, discrete Christoffel kernel positivity of partial nodal products, Gegenbauer linearization positivity, and iterated Rolle positivity of two-pass Newton divided differences, yielding `Quadrature.cohn_kumar_sharp_hermite_energy_le`, `Quadrature.cohn_kumar_sharp_universal_optimality`, and `Quadrature.cohn_kumar_sharp_eq_iff`.

**Main results**

- `Quadrature.hermiteInterp_sphericalGegenbauerCoeff_nonneg_one`, `Quadrature.cohn_kumar_sharp_eq_iff_one`
- `Quadrature.exists_neg_gegenbauerCoeff_hermiteInterp_not_completelyMonotone`, `Quadrature.exists_zero_gegenbauerCoeff_hermiteInterp_one_of_strict`
- `Quadrature.hermiteInterp_sphericalGegenbauerCoeff_nonneg_of_isSharpConfiguration`, `Quadrature.hermiteInterp_sphericalGegenbauerCoeff_pos_of_isSharpConfiguration`
- `Quadrature.cohn_kumar_sharp_hermite_energy_le`, `Quadrature.cohn_kumar_sharp_universal_optimality`, `Quadrature.cohn_kumar_sharp_eq_iff`

**Literature-linked results**

- *theorem, exact match* — Proves Cohn-Kumar nonnegativity of spherical Gegenbauer coefficients for the degree &lt;= 2m-1 Hermite interpolant of t -> f(2 - 2t) at the pairwise inner products of an m-sharp configuration on S^d for completely monotone f on (0, 4]. proved as a PaperLib theorem. (1 declaration; Cohn & Kumar 2006; Borodachov, Hardin & Saff 2019)
- *theorem, exact match* — Proves Cohn-Kumar strict positivity of spherical Gegenbauer coefficients for the Hermite interpolant at an m-sharp configuration (m >= 2) when f is strictly completely monotone on (0, 4). proved as a PaperLib theorem. (1 declaration; Cohn & Kumar 2006; Borodachov, Hardin & Saff 2019)
- *theorem, exact match* — Proves the unconditional m = 1 base case, sharpness counterexamples for complete monotonicity and m >= 2, and deduces the Cohn-Kumar universal optimality theorem and equality rigidity for sharp spherical configurations. (7 declarations; Cohn & Kumar 2006; Delsarte, Goethals & Seidel 1977; Borodachov, Hardin & Saff 2019)

**Sources**: [Borodachov, Hardin & Saff 2019](https://doi.org/10.1007/978-0-387-84808-2), *Discrete Energy on Rectifiable Sets*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*


### Univariate Fejér and de la Vallée Poussin Kernels, Circular Distance, and Reproduction

`PaperLib.NumericalAnalysis.SphericalDesign.ValleePoussin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SphericalDesign/ValleePoussin.lean) · 51 public theorems · 4 definitions · 1,337 lines

This module develops the classical real-variable trigonometric Fejér kernel $K_N$, the circular distance on $\mathbb{R} / 2\pi\mathbb{Z}$ with quantitative off-peak and main-lobe estimates, and the delayed de la Vallée Poussin kernel $V_m = 2 K_{2m} - K_m$ under standard Lean axioms.

**Main definitions**

- `PaperLib.Quadrature.trigFejerKernel`: classical $N$-term trigonometric Fejér kernel $K_N(\psi) = \frac{1}{N} \sum_{k, l = 0}^{N - 1} \cos((k - l)\psi)$ ($0$ at $N = 0$).
- `PaperLib.Quadrature.deLaValleePoussinKernel`: delayed de la Vallée Poussin kernel $V_m(\psi) = 2 K_{2m}(\psi) - K_m(\psi)$.
- `PaperLib.Quadrature.torusDist`: circular distance $\inf_{k \in \mathbb{Z}} |\varphi - \psi + 2\pi k|$ on $\mathbb{R} / 2\pi\mathbb{Z}$.
- `PaperLib.Quadrature.offPeakFejerSup`: supremum of $K_N$ over angles at circular distance at least $\delta$ from $0$.

**Main results**

- `PaperLib.Quadrature.continuous_trigFejerKernel`, `PaperLib.Quadrature.trigFejerKernel_nonneg`, `PaperLib.Quadrature.trigFejerKernel_zero_left`, `PaperLib.Quadrature.trigFejerKernel_one_left`, `PaperLib.Quadrature.trigFejerKernel_zero_right`, `PaperLib.Quadrature.trigFejerKernel_neg`, `PaperLib.Quadrature.trigFejerKernel_add_two_pi`, `PaperLib.Quadrature.trigFejerKernel_periodic`, `PaperLib.Quadrature.trigFejerKernel_le`, `PaperLib.Quadrature.trigFejerKernel_eq_of_sin_eq_zero`, `PaperLib.Quadrature.trigFejerKernel_eq_sum_cos`, `PaperLib.Quadrature.trigFejerKernel_eq_sum_cos_succ`, `PaperLib.Quadrature.trigFejerKernel_eq_inv_mul_norm_sq_exp`, `PaperLib.Quadrature.trigFejerKernel_eq_sum_fourier_exp`, `PaperLib.Quadrature.trigFejerKernel_mul_sin_sq`, `PaperLib.Quadrature.trigFejerKernel_eq_sin_div_sin`, `PaperLib.Quadrature.integral_trigFejerKernel`, `PaperLib.Quadrature.intervalIntegral_trigFejerKernel`: symmetries, closed-form identities, Fourier expansions, and unit $L^1$ mass for `trigFejerKernel`.
- `PaperLib.Quadrature.deLaValleePoussinKernel_neg`, `PaperLib.Quadrature.deLaValleePoussinKernel_add_two_pi`, `PaperLib.Quadrature.continuous_deLaValleePoussinKernel`, `PaperLib.Quadrature.integral_abs_deLaValleePoussinKernel_le`, `PaperLib.Quadrature.reproducing_deLaValleePoussinKernel`, `PaperLib.Quadrature.isTrigPolyDegLE_eval_affine_cos_sin`, `PaperLib.Quadrature.exists_not_reproduced_by_deLaValleePoussinKernel`: $L^1$ bound $\le 3$, degree-$m$ trigonometric reproduction, affine trigonometric pullback, and degree-$2$ sharpness.
- `PaperLib.Quadrature.torusDist_nonneg`, `PaperLib.Quadrature.torusDist_le_pi`, `PaperLib.Quadrature.torusDist_comm`, `PaperLib.Quadrature.torusDist_self`, `PaperLib.Quadrature.exists_int_abs_add_eq_torusDist`, `PaperLib.Quadrature.torusDist_eq_zero_iff`, `PaperLib.Quadrature.torusDist_eq_abs_of_abs_le_pi`, `PaperLib.Quadrature.torusDist_add_two_pi_mul_int`, `PaperLib.Quadrature.trigFejerKernel_sub_eq_of_torusDist_eq_zero`: circular torus distance API.
- `PaperLib.Quadrature.one_div_mul_sin_sq_le_pi_sq_div`, `PaperLib.Quadrature.trigFejerKernel_le_of_abs_le_pi`, `PaperLib.Quadrature.trigFejerKernel_le_pi_sq_of_abs_le_pi`, `PaperLib.Quadrature.trigFejerKernel_le_of_torusDist`, `PaperLib.Quadrature.trigFejerKernel_le_pi_sq_of_torusDist`, `PaperLib.Quadrature.offPeakFejerSup_nonneg`, `PaperLib.Quadrature.trigFejerKernel_sub_le_offPeakFejerSup`, `PaperLib.Quadrature.offPeakFejerSup_le`, `PaperLib.Quadrature.offPeakFejerSup_le_pi_sq`, `PaperLib.Quadrature.sin_div_half_sq_pos`, `PaperLib.Quadrature.sin_div_half_sq_lt_one`, `PaperLib.Quadrature.trigFejerKernel_mainLobe_ge`: quantitative off-peak decay and main-lobe lower bounds.

**Literature-linked results**

- *theorem, exact match* — Proves nonnegativity, Fourier and sine-quotient formulas, unit integral of the Fejer kernel, the L^1 bound &lt;= 3 and exact degree-m trigonometric reproduction of the delayed de la Vallee Poussin kernel, torus distance properties, off-peak tail bounds, and main-lobe lower bounds. (20 declarations; Katznelson 2004; Zygmund 2003; Dai & Xu 2013; Grafakos 2014)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Butzer & Nessel 1971](https://doi.org/10.1007/978-3-0348-7448-9), *Fourier Analysis and Approximation*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Pólya & Schoenberg 1958](https://doi.org/10.2140/pjm.1958.8.295), *Remarks on de la Vallée Poussin means and convex conformal maps of the circle*


