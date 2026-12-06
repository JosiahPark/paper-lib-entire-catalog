# Tree Heat Kernel

Area `PaperLib.Probability.TreeHeatKernel` of DeepMind's PaperLib: 11 modules, 506 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BesselAsymptotics` | 31 | Uniform Space–Time Asymptotics and Global Comparability of the Integer Lattice Heat Kernel |
| `Boundary` | 80 | Geometry, Geodesic Rays, Boundary, Busemann Function, and Harmonic Measure on Regular Trees |
| `Concentration` | 16 | $\ell^p$ Heat Kernel Norm Bounds and Medolla–Setti Concentration on Regular Trees |
| `Convolution` | 100 | Sphere-Average Eigenfunctions, Herz Majoration, Kunze–Stein, and Mass Functions on Regular Trees |
| `HeatSemigroup` | 71 | Combinatorial Averaging Operator, Graph Laplacian, Heat Semigroup, and Pointwise Heat Kernel |
| `HelgasonFourier` | 18 | Harish-Chandra Integral Representation and Helgason–Fourier Transform on Regular Trees |
| `HelgasonInversion` | 23 | Plancherel Measure, Helgason–Fourier Inversion, and Unitary Equivalence on Regular Trees |
| `Identification` | 12 | Identification of the Continuous-Time Tree Heat Kernel with the CMS Profile |
| `SaddleEstimates` | 44 | Saddle-Point Estimates and $\ell^p$ Decay Rates for Tree Heat Kernel Profiles |
| `SemiHomogeneousBoundary` | 57 | Boundary Measures and Generalized Poisson Kernels on Semi-Homogeneous Trees |
| `Spherical` | 54 | Spherical Harmonic Analysis and CMS Heat Kernel Profile on Homogeneous Trees |

### Uniform Space–Time Asymptotics and Global Comparability of the Integer Lattice Heat Kernel

`PaperLib.Probability.TreeHeatKernel.BesselAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/BesselAsymptotics.lean) · 31 public theorems · 5 definitions · 1,251 lines

This module develops the saddle-point contour-shift integral representation, uniform space–time asymptotics as $j^2 + t^2 \to \infty$, and global two-sided comparability on $\mathbb{Z} \times (0, \infty)$ for the continuous-time integer lattice heat kernel `PaperLib.Lattice.heatKernel (1 / 2) j t = Real.exp (-t) * Real.besselI (j : ℝ) t`, formalizing the Cowling–Meda–Setti uniform Bessel–lattice asymptotic theorem (`\label{thm:heat Z asym}`).

**Main declarations**

- `Lattice.etaFun`, `Lattice.etaFun_def`, `Lattice.etaFun_zero`, `Lattice.etaFun_pos`, `Lattice.etaFun_neg`, `Lattice.etaFun_hasDerivAt`: the hyperbolic saddle-point ratio $\eta(z) = z + \sqrt{1 + z^2}$ on $\mathbb{R}$, its strict positivity, inversion symmetry $\eta(-z) = \eta(z)^{-1}$, and exact derivative $\eta(z) / \sqrt{1 + z^2}$.
- `Lattice.xiFun`, `Lattice.xiFun_def`, `Lattice.xiFun_zero`, `Lattice.xiFun_neg`, `Lattice.xiFun_hasDerivAt`, `Lattice.sqrt_one_add_sq_eq_xiFun_add`, `Lattice.xiFun_le_one`, `Lattice.xiFun_lt_one`, `Lattice.xiFun_pos_of_abs_le_one`: the scaled saddle-point phase function $\xi(z) = \sqrt{1 + z^2} - z \log(z + \sqrt{1 + z^2})$, its evenness, derivative $-\log \eta(z)$, Legendre identity $\sqrt{1 + z^2} = \xi(z) + z \log \eta(z)$, global upper bound $\xi(z) \le 1$ (strict for $z \ne 0$), and positivity on $[-1, 1]$.
- `Lattice.latticeRatioFun`, `Lattice.latticeRatioFun_def`, `Lattice.latticeRatioFun_zero`, `Lattice.latticeRatioFun_eq_etaFun_inv`, `Lattice.latticeRateFun`, `Lattice.latticeRateFun_def`, `Lattice.latticeRateFun_zero`, `Lattice.latticeRateFun_eq_mul_xiFun_inv`, `Lattice.latticeRateFun_eq_sub_log`: reciprocal time-to-space parameterizations $(1 + \sqrt{1 + u^2}) / u$ and $\sqrt{1 + u^2} + \log(u / (1 + \sqrt{1 + u^2}))$ and their exact bridges to `etaFun` and `xiFun`.
- `Lattice.integerHeatProfile`, `Lattice.integerHeatProfile_def`, `Lattice.integerHeatProfile_neg`, `Lattice.integerHeatProfile_zero_left`, `Lattice.integerHeatProfile_pos`, `Lattice.integerHeatProfile_le_one`, `Lattice.integerHeatProfile_nat_eq_xiFun`, `Lattice.integerHeatProfile_nat_eq_latticeRateFun`: the positive space–time asymptotic profile for `PaperLib.Lattice.heatKernel (1 / 2) j t` and its exact bridges to `xiFun` and `latticeRateFun`.
- `Lattice.latticeHeatKernel_eq_contour_integral`: exact saddle-point contour-shift integral representation of `PaperLib.Lattice.heatKernel (1 / 2) n t` via Cauchy's theorem on the rectangle $[-\pi, \pi] \times [0, \psi]$ with $\exp \psi = (n + \sqrt{n^2 + t^2}) / t$.
- `Lattice.exists_abs_latticeHeatKernel_div_integerHeatProfile_sub_one_le`, `Lattice.tendsto_latticeHeatKernel_div_integerHeatProfile_atTop`, `Lattice.exists_latticeHeatKernel_two_sided_bounds`: uniform space–time asymptotic equivalence as $j^2 + t^2 \to \infty$, uniform-in-$j$ long-time limit as $t \to \infty$, and global two-sided comparability on $\mathbb{Z} \times (0, \infty)$.

**Sources**: [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Lawler 1991](https://doi.org/10.1007/978-1-4612-0771-9), *Intersections of Random Walks*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Lalley 1993](https://doi.org/10.1214/aop/1176989012), *Finite Range Random Walk on Free Groups and Homogeneous Trees*


### Geometry, Geodesic Rays, Boundary, Busemann Function, and Harmonic Measure on Regular Trees

`PaperLib.Probability.TreeHeatKernel.Boundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/Boundary.lean) · 80 public theorems · 27 definitions · 1,492 lines

Flags: 2 formalization caveats

This module develops metric, boundary, horocycle, and harmonic-measure foundations for homogeneous $(q + 1)$-regular trees `T : SimpleGraph V` (`q ≥ 1`): canonical isomorphism and sphere cardinality, geodesic rays and Gromov/Martin boundary $\Omega$, ray confluence and Busemann horocycle height $h_\omega(x)$, and cylinder sets with the harmonic Borel probability measure $\nu_o$.

**Main declarations**

- `SimpleGraph.exists_iso_regularTreeBranchGraph`, `SimpleGraph.card_treeSphere`.
- `SimpleGraph.GeodesicRay`, `SimpleGraph.GeodesicRayEquiv`, `SimpleGraph.geodesicRaySetoid`, `SimpleGraph.TreeBoundary`, `SimpleGraph.rayFrom`.
- `SimpleGraph.rayConfluence`, `SimpleGraph.treeBusemann`, `SimpleGraph.abs_treeBusemann_le`, `SimpleGraph.treeBusemann_eq_dist_sub`, `SimpleGraph.treeBusemann_cocycle`, `SimpleGraph.card_filter_neighborFinset_treeBusemann_eq_add_one`.
- `SimpleGraph.treeCylinder`, `SimpleGraph.harmonicMeasure`, `SimpleGraph.harmonicMeasure_treeCylinder_root`, `SimpleGraph.harmonicMeasure_treeCylinder`, `SimpleGraph.integral_treeBusemann_level_sum`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Figà-Talamanca & Steger 1994](https://doi.org/10.1090/memo/0531), *Harmonic analysis for anisotropic random walks on homogeneous trees*; [Kaimanovich 2000](https://doi.org/10.2307/2661351), *The Poisson Formula for Groups with Hyperbolic Properties*; [Sawyer 1978](https://doi.org/10.1007/bf00533464), *Isotropic random walks in a tree*


### $\ell^p$ Heat Kernel Norm Bounds and Medolla–Setti Concentration on Regular Trees

`PaperLib.Probability.TreeHeatKernel.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/Concentration.lean) · 16 public theorems · 2 definitions · 1,026 lines

Sharp two-sided $\ell^p$ decay estimates and Medolla–Setti critical concentration regions for the continuous-time heat kernel `SimpleGraph.graphHeatKernel` on a $(q + 1)$-regular tree (`2 ≤ q`) across all exponents $1 \le p \le \infty$, built on the radial saddle-point infrastructure of `PaperLib.Probability.TreeHeatKernel.SaddleEstimates`.

**Main declarations**

- `SimpleGraph.treeHeatKernelLpNorm`: $\ell^p(V)$ norm $\|h_t(o, \cdot)\|_{\ell^p}$ (`treeHeatKernelLpNorm_def`, `treeHeatKernelLpNorm_top`, `treeHeatKernelLpNorm_of_ne_top`, `treeHeatKernelLpNorm_ofReal`, `norm_graphHeatSemigroup_single_eq_treeHeatKernelLpNorm`, `treeHeatKernelLpNorm_one`, `treeHeatKernelLpNorm_top_eq_diag`).
- `SimpleGraph.summable_and_pos_tsum_graphHeatKernel_rpow`, `SimpleGraph.sSup_graphHeatKernel_dist_ge`, `SimpleGraph.tsum_graphHeatKernel_sq`: summability, tail supremum evaluation, and Chapman–Kolmogorov $\ell^2$ identity.
- `SimpleGraph.exists_heatKernel_lpNorm_bounds`: global two-sided $\ell^p$ norm bounds for `0 < t` across `1 ≤ p < 2`, `p = 2`, and `2 < p ≤ ∞`.
- `SimpleGraph.tendsto_heatKernel_medollaSetti_lt_two`, `SimpleGraph.tendsto_heatKernel_medollaSetti_eq_two`, `SimpleGraph.tendsto_heatKernel_medollaSetti_gt_two`, `SimpleGraph.tendsto_heatKernel_medollaSetti_top`: Medolla–Setti $\ell^p$ critical concentration across all regimes `1 ≤ p < 2`, `p = 2`, `2 < p < ∞`, and `p = ∞`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Lalley 1993](https://doi.org/10.1214/aop/1176989012), *Finite Range Random Walk on Free Groups and Homogeneous Trees*


### Sphere-Average Eigenfunctions, Herz Majoration, Kunze–Stein, and Mass Functions on Regular Trees

`PaperLib.Probability.TreeHeatKernel.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/Convolution.lean) · 100 public theorems · 13 definitions · 1,427 lines

Flags: 1 formalization caveat

Radial harmonic analysis, convolution bounds, weighted $\ell^1$ spaces, and $p$-mass functions on locally finite $(q + 1)$-regular homogeneous trees `T : SimpleGraph V`.

**Main declarations**

- `ProbabilityTheory.imaginarySphericalFun_recurrence`, `ProbabilityTheory.imaginarySphericalFun_mono_abs`, `ProbabilityTheory.treeDeltaExponent`.
- `SimpleGraph.sum_levelFinset_rpow_treeBusemann`, `SimpleGraph.sum_levelFinset_sphericalFun_dist`, `SimpleGraph.sum_levelFinset_imaginarySphericalFun_dist`, `SimpleGraph.integral_rpow_treeBusemann`, `SimpleGraph.sphericalFun_zero_dist_le`.
- `SimpleGraph.IsRadial`, `SimpleGraph.radialConv`, `SimpleGraph.herz_radial_conv_lp_le`, `SimpleGraph.norm_radialConv_le_herz`, `SimpleGraph.kunzeSteinConst`, `SimpleGraph.kunzeStein_radial_conv_sup_le`, `SimpleGraph.kunzeStein_radial_conv_le`.
- `SimpleGraph.expWeight`, `SimpleGraph.HasExpWeightSummable`, `SimpleGraph.HasSphericalWeightSummable`, `SimpleGraph.cylinderBusemannAvg`, `SimpleGraph.massFunction`, `SimpleGraph.altCritMassFunction`, `SimpleGraph.massFunction_eq_of_isRadial`, `SimpleGraph.abs_massFunction_sub_le_of_isRadial`, `SimpleGraph.massFunction_two_single_ne_altCritMassFunction`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Haagerup 1978](https://doi.org/10.1007/bf01410082), *An example of a non nuclear C*-algebra, which has the metric approximation property*; [Figà-Talamanca & Steger 1994](https://doi.org/10.1090/memo/0531), *Harmonic analysis for anisotropic random walks on homogeneous trees*


### Combinatorial Averaging Operator, Graph Laplacian, Heat Semigroup, and Pointwise Heat Kernel

`PaperLib.Probability.TreeHeatKernel.HeatSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/HeatSemigroup.lean) · 71 public theorems · 15 definitions · 1,446 lines

This module develops the functional-analytic and kernel-level foundations of continuous-time simple random walk heat diffusion on locally finite graphs `G : SimpleGraph V` and regular trees:

1. **Combinatorial averaging and Laplacian operators**: `SimpleGraph.graphMeanOp` ($\mathcal{M}$) and `SimpleGraph.graphLaplacian` ($\mathcal{L} = I - \mathcal{M}$) on functions $V \to \mathbb{R}$, with linearity, constant-mode annihilation on non-isolated vertices, positivity, and maximum-modulus bounds.
2. **Boundedness on $\ell^p(V)$ and continuous-time heat semigroup $e^{-t\mathcal{L}}$**: for $d$-regular graphs `hG : G.IsRegularOfDegree d` and $1 \le p \le \infty$, the continuous linear contraction `SimpleGraph.graphMeanOpCLM` ($\|\mathcal{M}\|_{\ell^p \to \ell^p} \le 1$), bounded Laplacian `SimpleGraph.graphLaplacianCLM` ($\|\mathcal{L}\|_{\ell^p \to \ell^p} \le 2$), and uniformly continuous heat semigroup `SimpleGraph.graphHeatSemigroup` ($e^{-t\mathcal{L}} = e^{-t} e^{t\mathcal{M}}$), together with its identity at $t = 0$, semigroup law, contractive norm bound for $t \ge 0$, and norm-analytic heat equation $\partial_t (e^{-t\mathcal{L}} f) = -\mathcal{L}(e^{-t\mathcal{L}} f)$.
3. **Pointwise heat kernel $h_t(x, y)$**: `SimpleGraph.graphHeatKernel`, defined for arbitrary locally finite simple graphs via the Poissonized random-walk series $e^{-t} \sum_{n=0}^\infty \frac{t^n}{n!} (\mathcal{M}^n \delta_y)(x)$ and identified on $d$-regular graphs with $(e^{-t\mathcal{L}} \delta_y)(x)$ on every $\ell^p(V)$ ($1 \le p \le \infty$). We establish nonnegativity, strict positivity on connected graphs for $t > 0$, symmetry on regular graphs, pointwise heat equation, mass conservation $\sum_{y \in V} h_t(x, y) = 1$, kernel convolution representation $(e^{-t\mathcal{L}} f)(x) = \sum_{y \in V} h_t(x, y) f(y)$ for all $f \in \ell^p(V)$ ($1 \le p \le \infty$), Chapman--Kolmogorov identity, graph-isomorphism invariance, and radiality $h_t(x_1, y_1) = h_t(x_2, y_2)$ whenever $d(x_1, y_1) = d(x_2, y_2)$ on any regular tree.

**Main declarations**

- `SimpleGraph.graphMeanOp`, `SimpleGraph.graphMeanOp_def`, `SimpleGraph.graphLaplacian`, `SimpleGraph.graphLaplacian_def`: combinatorial neighbor-averaging operator $\mathcal{M}$ and Laplacian $\mathcal{L} = I - \mathcal{M}$.
- `SimpleGraph.graphMeanOpCLM`, `SimpleGraph.graphMeanOpCLM_def`, `SimpleGraph.norm_graphMeanOpCLM_le`, `SimpleGraph.graphLaplacianCLM`, `SimpleGraph.graphLaplacianCLM_def`, `SimpleGraph.norm_graphLaplacianCLM_le`: bounded $\ell^p(V)$ realizations of $\mathcal{M}$ and $\mathcal{L}$ on $d$-regular graphs.
- `SimpleGraph.graphHeatSemigroup`, `SimpleGraph.graphHeatSemigroup_def`, `SimpleGraph.graphHeatSemigroup_eq_exp_neg_laplacian`, `SimpleGraph.graphHeatSemigroup_zero`, `SimpleGraph.graphHeatSemigroup_add`, `SimpleGraph.hasDerivAt_graphHeatSemigroup`, `SimpleGraph.hasDerivAt_graphHeatSemigroup_apply`: the continuous-time $\ell^p(V)$ heat semigroup $e^{-t\mathcal{L}} = e^{-t} e^{t\mathcal{M}}$ and its operator and vector heat equations.
- `SimpleGraph.walkKernel`, `SimpleGraph.walkKernel_def`, `SimpleGraph.graphHeatKernel`, `SimpleGraph.graphHeatKernel_def`, `SimpleGraph.graphHeatSemigroup_single_apply`, `SimpleGraph.graphHeatKernel_nonneg`, `SimpleGraph.graphHeatKernel_pos_of_reachable`, `SimpleGraph.graphHeatKernel_symm`, `SimpleGraph.hasDerivAt_graphHeatKernel`, `SimpleGraph.hasSum_graphHeatKernel`, `SimpleGraph.tsum_graphHeatKernel`, `SimpleGraph.hasSum_graphHeatSemigroup`, `SimpleGraph.tsum_graphHeatSemigroup`, `SimpleGraph.graphHeatKernel_add`, `SimpleGraph.graphHeatKernel_iso_invariant`, `SimpleGraph.exists_iso_of_isTree_isRegularOfDegree_dist_eq`, `SimpleGraph.graphHeatKernel_eq_of_dist_eq`, `SimpleGraph.isTree_and_graphHeatKernel_completeGraph_fin_two`: the $n$-step random-walk kernel, pointwise heat kernel $h_t(x, y)$, and their fundamental analytic, probabilistic, and geometric properties, together with a concrete witness on $K_2$.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Sawyer 1978](https://doi.org/10.1007/bf00533464), *Isotropic random walks in a tree*


### Harish-Chandra Integral Representation and Helgason–Fourier Transform on Regular Trees

`PaperLib.Probability.TreeHeatKernel.HelgasonFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/HelgasonFourier.lean) · 18 public theorems · 3 definitions · 544 lines

Harish-Chandra boundary integral representations of real and imaginary spherical functions over the harmonic measure `SimpleGraph.harmonicMeasure` on `SimpleGraph.TreeBoundary`, Poisson Radon–Nikodym basepoint change, symmetric two-point integral representation of the ground spherical function, radial convolution `SimpleGraph.treeRadialConv`, and the Helgason–Fourier and spherical Fourier transforms (`SimpleGraph.helgasonTransform`, `SimpleGraph.sphericalTransform`) with radial reduction on $\ell^1(V)$.

**Main declarations**

- `SimpleGraph.helgasonTransform`, `SimpleGraph.sphericalTransform`, `SimpleGraph.treeRadialConv` (with `_def` and `@[simp]` APIs).
- `SimpleGraph.hasSum_levelFinset`: sphere decomposition of absolutely summable vertex series on a locally finite tree.
- `SimpleGraph.imaginarySphericalFun_eq_integral_busemann`: Harish-Chandra boundary integral representation of `ProbabilityTheory.imaginarySphericalFun`.
- `SimpleGraph.sphericalFun_eq_integral_busemann`: Harish-Chandra boundary integral representation of `ProbabilityTheory.sphericalFun` (`\label{eq:integralrepspherical}`).
- `SimpleGraph.integral_busemann_basepoint_change`: Poisson Radon–Nikodym basepoint change on `SimpleGraph.TreeBoundary`.
- `SimpleGraph.groundSphericalFun_eq_integral_busemann_pair`: symmetric boundary integral representation of `sphericalFun q 0 (T.dist x y)` (`\label{eq:integralrepspherical0}`).
- `SimpleGraph.treeRadialConv_eq_tsum_sphere`: sphere-sum decomposition of `treeRadialConv`.
- `SimpleGraph.helgasonTransform_eq_sphericalTransform_of_radial`: reduction of `helgasonTransform` to `sphericalTransform` on radial $\ell^1$ functions.
- `SimpleGraph.cubicTree_helgasonFourier_witness`: non-vacuity witness on the cubic tree `SimpleGraph.regularTreeGraph 3` (`q = 2`).

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Figà-Talamanca & Steger 1994](https://doi.org/10.1090/memo/0531), *Harmonic analysis for anisotropic random walks on homogeneous trees*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Kaimanovich 2000](https://doi.org/10.2307/2661351), *The Poisson Formula for Groups with Hyperbolic Properties*


### Plancherel Measure, Helgason–Fourier Inversion, and Unitary Equivalence on Regular Trees

`PaperLib.Probability.TreeHeatKernel.HelgasonInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/HelgasonInversion.lean) · 23 public theorems · 7 definitions · 1,475 lines

Flags: 1 formalization caveat

Plancherel spectral measure `ProbabilityTheory.plancherelMeasure` on $[0, \pi / \log q]$, orthogonality of real spherical functions `ProbabilityTheory.sphericalFun`, boundary–spectral kernel `SimpleGraph.helgasonKernel` and its $L^2(\Omega \times \mathbb{R}, \nu_o \otimes \mu)$ orthogonality, exact Helgason–Fourier inversion for finitely supported and exponentially weighted $\ell^1$ functions, $L^1$-annihilator vanishing via Stone–Weierstrass and cylinder $\pi$-system uniqueness, and the unitary Plancherel equivalence `SimpleGraph.helgasonEquiv` between $\ell^2(V)$ and $L^2(\Omega \times \mathbb{R}, \nu_o \otimes \mu)$ on $(q + 1)$-regular homogeneous trees ($q \ge 2$).

**Main declarations**

- `ProbabilityTheory.plancherelMeasure`, `ProbabilityTheory.plancherelMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_plancherelMeasure`, `ProbabilityTheory.integral_plancherelMeasure_sphericalFun`.
- `SimpleGraph.helgasonKernel`, `SimpleGraph.helgasonKernel_def`, `SimpleGraph.measurable_helgasonKernel`, `SimpleGraph.norm_helgasonKernel_le`, `SimpleGraph.integrable_helgasonKernel_conj_mul`, `SimpleGraph.integral_helgasonKernel_conj_mul`.
- `SimpleGraph.helgasonTransform_inversion_of_finsupp`, `SimpleGraph.helgasonTransform_inversion_of_summable`, `SimpleGraph.eq_zero_ae_of_integral_helgasonKernel_eq_zero`.
- `SimpleGraph.helgasonKernelLp`, `SimpleGraph.orthonormal_helgasonKernelLp`, `SimpleGraph.orthogonal_span_helgasonKernelLp_eq_bot`, `SimpleGraph.helgasonHilbertBasis`, `SimpleGraph.helgasonEquiv`, `SimpleGraph.helgasonEquiv_single`, `SimpleGraph.helgasonEquiv_apply_ae_of_finsupp`, `SimpleGraph.helgasonEquiv_symm_apply`, `SimpleGraph.inner_helgasonEquiv`, `SimpleGraph.norm_helgasonEquiv`, `SimpleGraph.cubicTree_helgasonEquiv_witness`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Figà-Talamanca & Steger 1994](https://doi.org/10.1090/memo/0531), *Harmonic analysis for anisotropic random walks on homogeneous trees*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Haagerup 1978](https://doi.org/10.1007/bf01410082), *An example of a non nuclear C*-algebra, which has the metric approximation property*


### Identification of the Continuous-Time Tree Heat Kernel with the CMS Profile

`PaperLib.Probability.TreeHeatKernel.Identification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/Identification.lean) · 12 public theorems · 1 definitions · 436 lines

Identification of the operator-defined continuous-time heat kernel `SimpleGraph.graphHeatKernel` on an arbitrary $(q + 1)$-regular tree (`2 ≤ q`) with the Cowling–Meda–Setti (CMS) radial profile `ProbabilityTheory.treeHeatKernelProfile`, bridged to `PaperLib.Lattice.heatKernel (1 / 2)` via `Lattice.contSrw1D_eq_latticeHeatKernel`.

**Main declarations**

- `Lattice.contSrw1D_eq_latticeHeatKernel`, `Lattice.contSrw_one_eq_latticeHeatKernel`: identifications of `TauCeti.Probability.contSrw1D` and `TauCeti.Probability.contSrw 1` with `PaperLib.Lattice.heatKernel (1 / 2)`.
- `SimpleGraph.graphMeanOp_sphericalFun_dist`: radial eigenfunction identity $(M \varphi_\lambda(d(o, \cdot)))(x) = \gamma(\lambda) \varphi_\lambda(d(o, x))$ (`1 ≤ q`).
- `SimpleGraph.graphHeatKernel_eq_spectralIntegral`: Plancherel spherical Fourier inversion formula for `SimpleGraph.graphHeatKernel t x y` (`2 ≤ q`, all `t : ℝ`).
- `SimpleGraph.graphHeatKernel_eq_treeHeatKernelProfile`: exact identification `T.graphHeatKernel t x y = treeHeatKernelProfile q t (T.dist x y)` (`2 ≤ q`, `0 < t`).
- `SimpleGraph.graphHeatKernel_eq_besselDiff`, `SimpleGraph.graphHeatKernel_eq_latticeHeatKernel_diff`, `SimpleGraph.graphHeatKernel_eq_latticeHeatKernel_series`: Bessel-difference and 1D lattice heat kernel series representations of `SimpleGraph.graphHeatKernel`.
- `SimpleGraph.graphHeatKernel_two_sided_bounds`, `SimpleGraph.graphHeatKernel_two_sided_bounds_dist`: global two-sided bounds on `SimpleGraph.graphHeatKernel` in ground-spherical and distance-exponential forms.
- `SimpleGraph.tsum_treeHeatKernelProfile_mul_eq_graphHeatSemigroup`: radial kernel representation of `SimpleGraph.graphHeatSemigroup` on $\ell^p(V)$.
- `SimpleGraph.cubicTree_graphHeatKernel_identification_witness`: non-vacuity witness on the cubic tree `SimpleGraph.regularTreeGraph 3` (`q = 2`).

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Sawyer 1978](https://doi.org/10.1007/bf00533464), *Isotropic random walks in a tree*


### Saddle-Point Estimates and $\ell^p$ Decay Rates for Tree Heat Kernel Profiles

`PaperLib.Probability.TreeHeatKernel.SaddleEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/SaddleEstimates.lean) · 44 public theorems · 8 definitions · 1,032 lines

Radial saddle-point analysis for `ProbabilityTheory.treeHeatKernelProfile` on a $(q + 1)$-regular homogeneous tree ($q \ge 2$), depending only on `Spherical` and `BesselAsymptotics`. Provides the $\ell^p$ decay rate `heatDecayRate`, Medolla–Setti drift speed `medollaSettiRadius`, asymptotic vertex profile `vertexXiRate`, and saddle-point phase, concavity, and pointwise tail bounds.

**Main declarations**

- `ProbabilityTheory.heatDecayRate` (`heatDecayRate_def`, `heatDecayRate_one`, `heatDecayRate_two`, `heatDecayRate_of_two_le`, `heatDecayRate_two_eq_one_sub_realSphericalEigenvalue_zero`, `heatDecayRate_bounds`, `heatDecayRate_pos`): $\ell^p$ heat decay exponent $b_p$.
- `ProbabilityTheory.medollaSettiRadius` (`medollaSettiRadius_def`, `medollaSettiRadius_two`, `medollaSettiRadius_one`, `medollaSettiRadius_pos`): drift speed $R_p = (q^{1/p} - q^{1 - 1/p}) / (q + 1)$.
- `ProbabilityTheory.rpow_one_fourth_ge`, `ProbabilityTheory.rpow_one_fourth_le`, `ProbabilityTheory.tendsto_const_mul_exp_neg_comp_atTop`, `ProbabilityTheory.summable_ite_of_nonneg`, `ProbabilityTheory.tsum_ite_mono`, `ProbabilityTheory.tsum_ite_le_add`, `ProbabilityTheory.tsum_exp_neg_mul_abs_sub_le`, `ProbabilityTheory.tsum_exp_neg_mul_sq_sub_le`, `ProbabilityTheory.exists_rpow_mul_exp_neg_tail_le`, `ProbabilityTheory.treeDiffusivity_rpow_identities`, `ProbabilityTheory.treeDiffusivity_large_setup`: power, series, and diffusivity bounds.
- `ProbabilityTheory.vertexXiRate` (`vertexXiRate_def`, `vertexXiRate_nonneg`), `ProbabilityTheory.exists_vertexXiRate_bounds`, `ProbabilityTheory.exists_profile_upper_and_diag_lower`: global $\xi$-profile comparability and diagonal lower bound.
- `ProbabilityTheory.saddlePoint`, `ProbabilityTheory.saddlePhase`, `ProbabilityTheory.saddleCurv`, `ProbabilityTheory.saddleTimeExp`, `ProbabilityTheory.saddleGaussPref` (with `_def`, boundary, and positivity lemmas), `ProbabilityTheory.saddlePoint_eta_and_sqrt`, `ProbabilityTheory.saddlePoint_and_phase_eval`, `ProbabilityTheory.saddlePhase_concavity_bounds`, `ProbabilityTheory.qpow_mul_vertexXiRate_rpow`, `ProbabilityTheory.saddle_tail_pointwise_le`: saddle-point phase concavity, $p$-th power factorization, and pointwise tail bounds.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lawler 1991](https://doi.org/10.1007/978-1-4612-0771-9), *Intersections of Random Walks*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Lalley 1993](https://doi.org/10.1214/aop/1176989012), *Finite Range Random Walk on Free Groups and Homogeneous Trees*


### Boundary Measures and Generalized Poisson Kernels on Semi-Homogeneous Trees

`PaperLib.Probability.TreeHeatKernel.SemiHomogeneousBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/SemiHomogeneousBoundary.lean) · 57 public theorems · 13 definitions · 1,478 lines

Flags: 1 formalization caveat

This module develops boundary measure theory, equidistributed harmonic measures, path-arc decompositions, and generalized Poisson (Radon–Nikodym) kernels on semi-homogeneous trees `G : SimpleGraph V` (`IsSemiHomogeneousTree G o qPlus qMinus` with `1 ≤ qPlus`, `1 ≤ qMinus`), reusing `TreeBoundary`, `GeodesicRay`, `rayFrom`, `treeCylinder`, `rayConfluence`, `treeBusemann`, and `harmonicMeasure` from `PaperLib.Probability.TreeHeatKernel.Boundary` and `PaperLib.Combinatorics.SimpleGraph.SemiHomogeneousTree`:

1. **Cylinder π-system & uniqueness**: `Set.range (treeCylinder G o)` generates `instMeasurableSpaceTreeBoundary G` and gives measure uniqueness from root `o`.
2. **Equidistributed measure `semiHomogeneousMeasure G o`**: transported from `Measure.infinitePi` on `semiHomogeneousTree qPlus qMinus` with sphere-reciprocal laws, `RootedAut`-invariance, uniqueness, and equality with `harmonicMeasure` when `qPlus = qMinus`.
3. **Path arcs & Poisson kernel**: `treePathArc` measures, `semiHomogeneousPoissonKernel`, `withDensity_semiHomogeneousPoissonKernel`, absolute continuity, and Poisson integrals.
4. **Witnesses (`semiHomogeneousTree 2 5`, `pathGraph 3`)**: cylinder measures `1`, `1/3`, `1/15`, dissymmetrization `(3/6) * √(5/2) ≠ 1`, `semiHomogeneousMeasure ≠ harmonicMeasure`, and empty boundary on `pathGraph 3`.

**Main declarations**

- **Cylinder π-system**: `isPiSystem_treeCylinder`, `treeCylinder_eq_of_dist_lt`, `generateFrom_treeCylinder_eq`, `measure_eq_of_forall_treeCylinder_eq`.
- **Equidistributed measure**: `SphericallySymmetricRayCode`, `sphericallySymmetricRay`, `sphericallySymmetricRayEquiv`, `semiHomogeneousModelEquiv`, `semiHomogeneousRayEquiv`, `IsNonemptySemiHomogeneousTree`, `semiHomogeneousMeasure`, `nonempty_treeBoundary_of_isSemiHomogeneousTree`, `nontrivial_treeBoundary_of_isSemiHomogeneousTree`, `isProbabilityMeasure_semiHomogeneousMeasure`, `semiHomogeneousMeasure_treeCylinder_root`, `semiHomogeneousMeasure_treeCylinder`, `semiHomogeneousMeasure_treeCylinder_odd`, `semiHomogeneousMeasure_treeCylinder_even`, `semiHomogeneousMeasure_map_rootedAut`, `semiHomogeneousMeasure_eq_harmonicMeasure`, `semiHomogeneousMeasure_unique_of_rootedAut_invariant`.
- **Path arcs & kernel**: `treePathArc`, `semiHomogeneousMeasure_treePathArc`, `semiHomogeneousPoissonKernel`, `measurable_semiHomogeneousPoissonKernel`, `semiHomogeneousPoissonKernel_nonneg`, `semiHomogeneousPoissonKernel_pos`, `semiHomogeneousPoissonKernel_self`, `semiHomogeneousPoissonKernel_congr_treeBusemann`, `semiHomogeneousPoissonKernel_eq_div_measure`, `withDensity_semiHomogeneousPoissonKernel`, `semiHomogeneousMeasure_absolutelyContinuous`, `integrable_semiHomogeneousPoissonKernel`, `integral_semiHomogeneousPoissonKernel`, `integral_map_semiHomogeneousPoissonKernel`, `semiHomogeneousPoissonKernel_map`.
- **Witnesses**: `semiHomogeneousMeasure_two_five_treeCylinder_root`, `semiHomogeneousMeasure_two_five_treeCylinder_one`, `semiHomogeneousMeasure_two_five_treeCylinder_two`, `dissymmetrizationFactor_two_five_ne_one`, `semiHomogeneousPoissonKernel_two_five_odd_mem`, `semiHomogeneousMeasure_two_five_ne_harmonicMeasure`, `not_isNonemptySemiHomogeneousTree_pathGraph_three`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Figà-Talamanca & Steger 1994](https://doi.org/10.1090/memo/0531), *Harmonic analysis for anisotropic random walks on homogeneous trees*; [Sawyer 1978](https://doi.org/10.1007/bf00533464), *Isotropic random walks in a tree*; [Kaimanovich 2000](https://doi.org/10.2307/2661351), *The Poisson Formula for Groups with Hyperbolic Properties*


### Spherical Harmonic Analysis and CMS Heat Kernel Profile on Homogeneous Trees

`PaperLib.Probability.TreeHeatKernel.Spherical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/TreeHeatKernel/Spherical.lean) · 54 public theorems · 11 definitions · 1,486 lines

Radial spherical harmonic analysis on a `(q + 1)`-regular homogeneous tree (`q ≥ 2`) and the Cowling–Meda–Setti (CMS) heat kernel profile `treeHeatKernelProfile q t n`: spectral symbols (`sphericalExponent`, `sphericalEigenvalue`, `realSphericalEigenvalue`, `harishChandraC`, `plancherelDensity`), spherical functions (`sphericalFun`, `imaginarySphericalFun`), Harish-Chandra expansion, radial recurrence, sharp bounds, ground-state ratio asymptotics, and CMS (i)–(iii) in both `Real.besselI` and 1D lattice heat kernel (`TauCeti.Probability.contSrw1D`, identical to `Lattice.heatKernel (1 / 2)`) forms.

**Main declarations**

- `ProbabilityTheory.sphericalExponent`, `ProbabilityTheory.sphericalEigenvalue`, `ProbabilityTheory.realSphericalEigenvalue`, `ProbabilityTheory.harishChandraC`, `ProbabilityTheory.plancherelDensity`, `ProbabilityTheory.sphericalFun`, `ProbabilityTheory.imaginarySphericalFun` (with `_def` and `@[simp]` APIs).
- `ProbabilityTheory.sphericalEigenvalue_ofReal`, `ProbabilityTheory.plancherelDensity_eq_inv_normSq_harishChandraC`, `ProbabilityTheory.sphericalFun_eq_harishChandra`, `ProbabilityTheory.sphericalFun_recurrence`, `ProbabilityTheory.abs_sphericalFun_le`, `ProbabilityTheory.sphericalFun_zero_ratio_tendsto`, `ProbabilityTheory.imaginarySphericalFun_bounds`.
- `ProbabilityTheory.treeDiffusivity`, `ProbabilityTheory.treeHeatKernelProfile`, `ProbabilityTheory.treeHeatKernelProfile_eq_besselDiff`, `ProbabilityTheory.treeHeatKernelProfile_eq_contSrw1D_diff`, `ProbabilityTheory.treeHeatKernelProfile_eq_spectralIntegral`, `ProbabilityTheory.treeHeatKernelProfile_two_sided_bounds`, `ProbabilityTheory.treeHeatKernelProfile_two_sided_bounds_contSrw1D`, `ProbabilityTheory.treeHeatKernelProfile_pos`, `ProbabilityTheory.treeHeatKernelProfile_antitone`.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Cowling, Meda & Setti 2000](https://doi.org/10.1090/s0002-9947-00-02460-0), *Estimates for functions of the Laplace operator on homogeneous trees*; [Figà-Talamanca & Steger 1994](https://doi.org/10.1090/memo/0531), *Harmonic analysis for anisotropic random walks on homogeneous trees*; [Sawyer 1978](https://doi.org/10.1007/bf00533464), *Isotropic random walks in a tree*


