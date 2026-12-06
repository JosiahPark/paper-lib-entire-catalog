# Riemannian Gradient

Area `PaperLib.Optimization.RiemannianGradient` of DeepMind's PaperLib: 8 modules, 199 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcceleratedBregman` | 17 | Accelerated Optimization on Riemannian Manifolds via Bregman Euler–Lagrange Flows |
| `Basic` | 21 | Geodesic Parallel Transport Algebra, Minimizing Logarithms, and Riemannian PL Inequalities |
| `EmbeddedNormalCone` | 16 | Embedded-Submanifold Normal Subspaces, Variational Normal Cones, and Projection Continuity |
| `EmbeddedRetraction` | 26 | Embedded-Submanifold Riemannian Gradients, Retraction Bounds, and Descent |
| `ObliqueManifold` | 55 | The Oblique Manifold and Its Extrinsic Riemannian Calculus |
| `Retraction` | 21 | First- and Second-Order Retractions on Smooth Riemannian Manifolds |
| `Smoothness` | 20 | Riemannian Lipschitz-Continuous Gradients and the Riemannian Descent Lemma |
| `StiefelSubgradient` | 23 | Nonsmooth Stiefel Subgradient Descent and Moreau Envelope Convergence |

### Accelerated Optimization on Riemannian Manifolds via Bregman Euler–Lagrange Flows

`PaperLib.Optimization.RiemannianGradient.AcceleratedBregman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/AcceleratedBregman.lean) · 17 public theorems · 2 definitions · 754 lines

Continuous-time variational acceleration on smooth Riemannian manifolds generalizes the Euclidean Bregman Lagrangian framework of Wibisono, Wilson & Jordan (2016) to geodesically convex objectives on manifolds with bounded sectional curvature, following Alimisis, Orvieto, Bécigneul & Lucchi (2020) and Duruisseaux & Leok (2022). Given an order parameter `p > 0`, scaling `C > 0`, and curvature-damping factor `lam ≥ 1` dominating the Hessian of the half-squared distance potential `h(x) = dist(pStar, x) ^ 2 / 2` on a normal ball `Metric.ball pStar r`, trajectories of the second-order Riemannian Bregman Euler–Lagrange ODE

**Main declarations**

- `Optimization.RiemannianGradient.IsRiemannianBregmanCurve`, `Optimization.RiemannianGradient.isRiemannianBregmanCurve_def`, `Optimization.RiemannianGradient.isRiemannianBregmanCurve_iff`: the second-order Riemannian Bregman Euler–Lagrange ODE predicate on a parameter set `S : Set ℝ`.
- `Optimization.RiemannianGradient.bregmanLyapunovEnergy`, `Optimization.RiemannianGradient.bregmanLyapunovEnergy_def`, `Optimization.RiemannianGradient.bregmanLyapunovEnergy_apply`: the Lyapunov energy functional combining `halfDistSqOnNormalBall`, radial-velocity pairing, kinetic energy, and `C * p ^ 2 * t ^ p * (f(γ(t)) - f(pStar))`.
- `Optimization.RiemannianGradient.bregmanLyapunovEnergy_eq_add_sq`, `Optimization.RiemannianGradient.mul_sub_le_bregmanLyapunovEnergy`: exact completion-of-squares decomposition on a normal ball and coercivity lower bound for `1 ≤ lam`.
- `Optimization.RiemannianGradient.hasDerivAt_bregmanLyapunovEnergy`, `Optimization.RiemannianGradient.deriv_bregmanLyapunovEnergy_nonpos`, `Optimization.RiemannianGradient.bregmanLyapunovEnergy_antitoneOn`, `Optimization.RiemannianGradient.bregmanLyapunovEnergy_antitoneOn_Icc`, `Optimization.RiemannianGradient.bregmanLyapunovEnergy_antitoneOn_of_sectionalCurvature_ge`, `Optimization.RiemannianGradient.bregmanLyapunovEnergy_antitoneOn_of_sectionalCurvature_nonneg`: exact time-derivative identity and monotonicity of the Lyapunov energy under Hessian upper bounds (including direct curvature-comparison specializations) and radial geodesic convexity.
- `Optimization.RiemannianGradient.sub_le_bregmanLyapunovEnergy_mul_rpow_neg`, `Optimization.RiemannianGradient.isBigO_sub_rpow_neg_of_isRiemannianBregmanCurve`: pointwise and asymptotic `O(t ^ (-p))` objective convergence rate bounds.
- `Optimization.RiemannianGradient.euclideanSpace_powerLaw_bregmanCurve_witness`, `Optimization.RiemannianGradient.exists_lt_bregmanLyapunovEnergy_of_lt_one`: nontrivial exact power-law trajectory witness on `EuclideanSpace ℝ (Fin 2)` and sharpness witness refuting the coercivity lower bound whenever `lam < 1`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Udrişte 1994](https://doi.org/10.1007/978-94-015-8390-9), *Convex Functions and Optimization Methods on Riemannian Manifolds*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*; [Alvarez, Bolte & Brahic 2004](https://doi.org/10.1137/s0363012902419977), *Hessian Riemannian Gradient Flows in Convex Programming*


### Geodesic Parallel Transport Algebra, Minimizing Logarithms, and Riemannian PL Inequalities

`PaperLib.Optimization.RiemannianGradient.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/Basic.lean) · 21 public theorems · 3 definitions · 468 lines

Reusable foundations for first-order Riemannian optimization on canonical smooth Riemannian manifolds:

1. **Parallel transport algebra along geodesics**: interval splitting `TauCeti.Manifold.geodesicParallelTransport_trans`, affine reparametrization `TauCeti.Manifold.geodesicParallelTransport_comp_affine`, congruence on curves `TauCeti.Manifold.geodesicParallelTransport_congr`, and radial geodesic subsegment identities `TauCeti.Manifold.riemannianExp_add_mul_smul`.
2. **Minimizing-geodesic logarithms**: the relation `Optimization.IsMinimizingLog` and canonical minimizing preimage `Optimization.riemannianMinLog` on complete Riemannian manifolds.
3. **Riemannian Polyak–Łojasiewicz inequality**: `Optimization.HasRiemannianPL` with full `@[simp]`/projection API.

**Main declarations**

- `TauCeti.Manifold.geodesicParallelTransport_congr`, `TauCeti.Manifold.geodesicParallelTransport_trans`, `TauCeti.Manifold.geodesicParallelTransport_comp_affine`, `TauCeti.Manifold.riemannianExp_add_mul_smul`, `TauCeti.Manifold.norm_curveVelocity_riemannianExp_smul`.
- `Optimization.IsMinimizingLog`, `Optimization.isMinimizingLog_def`, `Optimization.isMinimizingLog_iff`, `Optimization.riemannianMinLog`, `Optimization.riemannianMinLog_def`, `Optimization.riemannianMinLog_self`, `Optimization.riemannianExp_riemannianMinLog`, `Optimization.norm_riemannianMinLog`, `Optimization.isMinimizingLog_riemannianMinLog`.
- `Optimization.HasRiemannianPL`, `Optimization.hasRiemannianPL_def`, `Optimization.hasRiemannianPL_iff`, `Optimization.HasRiemannianPL.m_pos`, `Optimization.HasRiemannianPL.le_norm_sq`, `Optimization.HasRiemannianPL.le_of_mgradient_eq_zero`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Udrişte 1994](https://doi.org/10.1007/978-94-015-8390-9), *Convex Functions and Optimization Methods on Riemannian Manifolds*; [Boumal, Absil & Cartis 2019](https://doi.org/10.1093/imanum/drx080), *Global rates of convergence for nonconvex optimization on manifolds*; [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*; [Polyak 1963](https://doi.org/10.1016/0041-5553(63)90382-3), *Gradient methods for the minimisation of functionals*


### Embedded-Submanifold Normal Subspaces, Variational Normal Cones, and Projection Continuity

`PaperLib.Optimization.RiemannianGradient.EmbeddedNormalCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/EmbeddedNormalCone.lean) · 16 public theorems · 1 definitions · 633 lines

First-order variational geometry of a $C^r$ ($r \ge 1$) submanifold $\mathcal{M}$ embedded in a real inner product space $E$:

1. **Embedded normal subspace and orthogonal projection API**: `Optimization.embeddedNormalSubspace M x` is the orthogonal complement $(\mathrm{T}_x\mathcal{M})^\perp \le E$ of `Optimization.embeddedTangentSubspace M x`. In finite dimensions, orthogonal projection onto $\mathrm{T}_x\mathcal{M}$ vanishes precisely on $\mathrm{N}_x\mathcal{M}$ (`Optimization.embeddedTangentSubspace_starProjection_eq_zero_iff`), giving the primal first-order stationarity equivalence `(∃ n ∈ embeddedNormalSubspace M x, v + n = 0) ↔` `(embeddedTangentSubspace M x).starProjection v = 0` (`Optimization.exists_add_eq_zero_embeddedNormalSubspace_iff`) and the normal residual `v - (embeddedTangentSubspace M x).starProjection v ∈ embeddedNormalSubspace M x` (`Optimization.sub_starProjection_mem_embeddedNormalSubspace`).
2. **Variational normal cone identification and Clarke/Mordukhovich normality**: for any $C^r$ ($1 \le r$) embedded submanifold $\mathcal{M} \subseteq E$ of a finite-dimensional real inner product space $E$ and every $x \in \mathcal{M}$, both the primal Fréchet normal cone and the primal limiting (Mordukhovich) normal cone coincide with the linear normal subspace $\mathrm{N}_x\mathcal{M}$ (`Optimization.innerFrechetNormalCone_eq_embeddedNormalSubspace`, `Optimization.innerLimitingNormalCone_eq_embeddedNormalSubspace`), so $\mathcal{M}$ is normally regular at every point (`Optimization.isNormallyRegularAt_of_isEmbeddedSubmanifold`).
3. **Continuity of tangent and normal orthogonal projections and outer semicontinuity**: on any $C^r$ ($1 \le r$) embedded submanifold $\mathcal{M}$ in finite dimensions, the orthogonal projection maps $x \mapsto \mathrm{P}_{\mathrm{T}_x\mathcal{M}}$ and $x \mapsto \mathrm{P}_{\mathrm{N}_x\mathcal{M}}$ are continuous on $\mathcal{M}$ in operator norm (`Optimization.continuousOn_embeddedTangentSubspace_starProjection`, `Optimization.continuousOn_embeddedNormalSubspace_starProjection`), proved via the local submersion Gram formula $\mathrm{P}_{\mathrm{N}_z\mathcal{M}} = L(z)^* (L(z) L(z)^*)^{-1} L(z)$. Consequently, the normal bundle has closed graph along $\mathcal{M}$ (`Optimization.mem_embeddedNormalSubspace_of_tendsto`).
4. **Concrete witnesses**: the ambient space (`Optimization.embeddedNormalSubspace_univ`), the unit sphere $\mathbb{S}^{n-1} \subset E$ (`Optimization.embeddedNormalSubspace_unitSphere`, `Optimization.mem_embeddedNormalSubspace_unitSphere`), and the round 2-sphere $\mathbb{S}^2 \subset \mathbb{R}^3$ (`Optimization.innerLimitingNormalCone_unitSphere_witness`).

**Main declarations**

- `Optimization.embeddedNormalSubspace`, `Optimization.embeddedNormalSubspace_def`, `Optimization.mem_embeddedNormalSubspace_iff`, `Optimization.mem_embeddedNormalSubspace_iff_inner`, `Optimization.embeddedTangentSubspace_starProjection_eq_zero_iff`, `Optimization.exists_add_eq_zero_embeddedNormalSubspace_iff`, `Optimization.sub_starProjection_mem_embeddedNormalSubspace`.
- `Optimization.innerFrechetNormalCone_eq_embeddedNormalSubspace`, `Optimization.innerLimitingNormalCone_eq_embeddedNormalSubspace`, `Optimization.isNormallyRegularAt_of_isEmbeddedSubmanifold`.
- `Optimization.continuousOn_embeddedNormalSubspace_starProjection`, `Optimization.continuousOn_embeddedTangentSubspace_starProjection`, `Optimization.mem_embeddedNormalSubspace_of_tendsto`.
- `Optimization.embeddedNormalSubspace_univ`, `Optimization.embeddedNormalSubspace_unitSphere`, `Optimization.mem_embeddedNormalSubspace_unitSphere`, `Optimization.innerLimitingNormalCone_unitSphere_witness`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Li, Chen, Deng et al. 2021](https://doi.org/10.1137/20m1321000), *Weakly Convex Optimization over Stiefel Manifold Using Riemannian Subgradient-Type Methods*; [Hosseini & Uschmajew 2017](https://doi.org/10.1137/16m1069298), *A Riemannian Gradient Sampling Algorithm for Nonsmooth Optimization on Manifolds*


### Embedded-Submanifold Riemannian Gradients, Retraction Bounds, and Descent

`PaperLib.Optimization.RiemannianGradient.EmbeddedRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/EmbeddedRetraction.lean) · 26 public theorems · 5 definitions · 663 lines

Flags: 1 formalization caveat

First-order Riemannian optimization primitives on smooth submanifolds $\mathcal{M}$ embedded in a finite-dimensional real Euclidean space $E$ with the induced Euclidean metric:

1. **Embedded tangent subspace and Riemannian gradient**: `Optimization.embeddedTangentSubspace` transports `Manifold.submanifoldTangentSubspace 𝓘(ℝ, E) M x` into `Submodule ℝ E`, and `Optimization.embeddedRGrad M f x` is the orthogonal projection of the ambient Euclidean gradient $\nabla f(x)$ onto $\mathrm{T}_x\mathcal{M}$.
2. **Compact tangent-ball bundle**: `Optimization.tangentBallBundle M Ω ϱ` is the bundle $\{(x, v) \in \Omega \times E \mid v \in \mathrm{T}_x\mathcal{M},\, \|v\| \le \varrho\}$, proved compact whenever $\mathcal{M}$ is a $C^r$ ($r \ge 1$) embedded submanifold and $\Omega \subseteq \mathcal{M}$ is compact (`Optimization.isCompact_tangentBallBundle`).
3. **Retraction boundedness (Boumal–Absil–Cartis, Appendix B)**: `Optimization.IsEmbeddedRetractionOn` formalizes a $C^2$ retraction defined on a neighborhood of $\mathcal{V} = \{(x, v) \mid x \in \Omega,\, v \in \mathrm{T}_x\mathcal{M},\, \|v\| \le \varrho\}$. We prove existence of uniform positive constants $\alpha_1, \alpha_2 > 0$ such that $\|\mathrm{R}_x(v) - x\| \le \alpha_1 \|v\|$ and $\|\mathrm{R}_x(v) - x - v\| \le \alpha_2 \|v\|^2$ on $\mathcal{V}$ (`Optimization.IsEmbeddedRetractionOn.exists_retraction_bounds`), and deduce the Euclidean-to-Riemannian descent transfer (`Optimization.riemannian_descent_le_of_retraction_bounds`).
4. **Canonical curved-manifold witness**: the unit sphere $\mathbb{S}^{n-1} \subset E$ with normalized retraction $\mathrm{R}_x(v) = \|x + v\|^{-1}(x + v)$ is proved to be a smooth embedded submanifold with tangent space $\{v \mid \langle x, v \rangle = 0\}$ and globally valid retraction on every tangent ball bundle (`Optimization.isEmbeddedSubmanifold_unitSphere`, `Optimization.embeddedTangentSubspace_unitSphere`, `Optimization.isEmbeddedRetractionOn_sphereNormalizeRetraction`, `Optimization.exists_nontrivial_embeddedRetraction_witness`).

**Main declarations**

- `Optimization.embeddedTangentSubspace`, `Optimization.embeddedTangentSubspace_def`, `Optimization.mem_embeddedTangentSubspace_iff`, `Optimization.mem_embeddedTangentSubspace_iff_ker_snd_fderiv`.
- `Optimization.embeddedRGrad`, `Optimization.embeddedRGrad_def`, `Optimization.embeddedRGrad_mem`, `Optimization.inner_embeddedRGrad`, `Optimization.inner_embeddedRGrad_right`, `Optimization.norm_embeddedRGrad_le`, `Optimization.embeddedRGrad_eq_starProjection_of_hasGradientAt`, `Optimization.embeddedRGrad_add`, `Optimization.embeddedRGrad_add_const`.
- `Optimization.tangentBallBundle`, `Optimization.tangentBallBundle_def`, `Optimization.mem_tangentBallBundle_iff`, `Optimization.zero_mem_tangentBallBundle`, `Optimization.smul_mem_tangentBallBundle`, `Optimization.isCompact_tangentBallBundle`.
- `Optimization.IsEmbeddedRetractionOn`, `Optimization.isEmbeddedRetractionOn_def`, `Optimization.isEmbeddedRetractionOn_iff`, `Optimization.IsEmbeddedRetractionOn.exists_retraction_bounds`, `Optimization.riemannian_descent_le_of_retraction_bounds`.
- `Optimization.isEmbeddedSubmanifold_unitSphere`, `Optimization.embeddedTangentSubspace_unitSphere`, `Optimization.sphereNormalizeRetraction`, `Optimization.sphereNormalizeRetraction_def`, `Optimization.isEmbeddedRetractionOn_sphereNormalizeRetraction`, `Optimization.exists_nontrivial_embeddedRetraction_witness`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Helmke & Moore 1994](https://doi.org/10.1007/978-1-4471-3467-1), *Optimization and Dynamical Systems*; [Boumal, Absil & Cartis 2019](https://doi.org/10.1093/imanum/drx080), *Global rates of convergence for nonconvex optimization on manifolds*; [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*


### The Oblique Manifold and Its Extrinsic Riemannian Calculus

`PaperLib.Optimization.RiemannianGradient.ObliqueManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/ObliqueManifold.lean) · 55 public theorems · 17 definitions · 1,070 lines

For a real inner product space `E` and a finite index set `J`, the *oblique manifold* `Optimization.obliqueManifold E J` is the subset of the Hilbert direct sum `WithLp 2 (J → E)` consisting of families `X` of unit vectors (`∀ j : J, ‖X.ofLp j‖ = 1`). When `E = EuclideanSpace ℝ I` with `I` finite, `Matrix.obliqueAmbientEquiv I J` identifies `Matrix I J ℝ` linearly with `WithLp 2 (J → EuclideanSpace ℝ I)` so that the ambient inner product is the Frobenius inner product `(Aᵀ * B).trace` and membership in the oblique manifold is the unit-column condition `Matrix.IsOblique Z` (equivalently `(Zᵀ * Z).diag = 1`).

**Main declarations**

- `Optimization.columnNormSq`, `Optimization.columnNormSqDeriv`: the smooth column squared-norm map on `WithLp 2 (J → E)` and its strict Fréchet derivative.
- `Optimization.obliqueManifold`, `Optimization.obliqueModel`: the oblique manifold as a regular level set in `WithLp 2 (J → E)` and its model with corners `𝓘(ℝ, Fin (Fintype.card J * (Module.finrank ℝ E - 1)) → ℝ)`.
- `Optimization.obliqueRoundMetric`, `Optimization.obliqueManifold.instChartedSpace`, `Optimization.obliqueManifold.instIsManifold`, `Optimization.obliqueManifold.instRiemannianBundle`, `Optimization.obliqueManifold.instIsContMDiffRiemannianBundle`, `Optimization.obliqueManifold.instIsContinuousRiemannianBundle`: smooth atlas and induced analytic Riemannian metric on `Optimization.obliqueManifold E J`.
- `Optimization.obliqueTangentSubmodule`, `Optimization.obliqueTangentEquiv`, `Optimization.obliqueTangentProj`: columnwise orthogonal tangent subspace, isometric tangent identification, and orthogonal projection `Z ↦ fun j ↦ Z_j - ⟪X_j, Z_j⟫ X_j`.
- `Optimization.mvfderiv_coe_mgradient_comp_coe_obliqueManifold`, `Optimization.mgradient_comp_coe_obliqueManifold_eq_zero_iff`: extrinsic Riemannian gradient projection formula and first-order stationarity characterization.
- `Optimization.hessian_comp_coe_obliqueManifold`, `Optimization.hessian_comp_coe_obliqueManifold_self`: extrinsic-to-intrinsic Riemannian Hessian formula subtracting `∑ j, ⟪(U₁)_j, (U₂)_j⟫ * ⟪(∇F X)_j, X_j⟫`.
- `Matrix.ddiag`, `Matrix.IsOblique`, `Matrix.toObliqueAmbient`, `Matrix.ofObliqueAmbient`, `Matrix.obliqueAmbientEquiv`: matrix diagonal-part operator and Frobenius ambient bridge.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Helmke & Moore 1994](https://doi.org/10.1007/978-1-4471-3467-1), *Optimization and Dynamical Systems*; [Suviseshamuthu, Amato, Gallivan et al. 2012](https://doi.org/10.1109/tnnls.2012.2218060), *Descent algorithms on oblique manifold for source-adaptive ICA contrast*; [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*; [Boumal, Absil & Cartis 2019](https://doi.org/10.1093/imanum/drx080), *Global rates of convergence for nonconvex optimization on manifolds*


### First- and Second-Order Retractions on Smooth Riemannian Manifolds

`PaperLib.Optimization.RiemannianGradient.Retraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/Retraction.lean) · 21 public theorems · 2 definitions · 574 lines

Textbook theory of first- and second-order retractions on finite-dimensional smooth Riemannian manifolds:

1. **`Optimization.IsRetraction`**: smooth maps `R : ∀ p : M, T_p M → M` with `R p 0 = p` and `d(R p)_0 = id_{T_p M}`, with projection and radial velocity API.
2. **`Optimization.IsSecondOrderRetraction`**: retractions whose radial curves `t ↦ R p (t • v)` have vanishing Levi-Civita covariant acceleration at `t = 0`.
3. **Exponential retraction**: on a geodesically complete Hausdorff Riemannian manifold, `TauCeti.Manifold.riemannianExp` is a second-order retraction.
4. **Second-order Taylor expansion**: for a `C²` function `f` along a second-order retraction, first and second derivatives at `0` match `⟪grad f p, v⟫` and `hessian I f p v v`, giving the quadratic Taylor expansion up to `o(t²)`.
5. **Euclidean witnesses**: on `EuclideanSpace ℝ (Fin 2)`, `p + v` is second-order while `p + v + ‖v‖² e₀` is first-order but not second-order.

**Main declarations**

- `Optimization.IsRetraction`, `Optimization.isRetraction_def`, `Optimization.isRetraction_iff`, `Optimization.isRetraction_iff_mfderiv`, `Optimization.IsRetraction.of_mfderiv`, `Optimization.IsRetraction.contMDiff`, `Optimization.IsRetraction.contMDiff_apply`, `Optimization.IsRetraction.apply_zero`, `Optimization.IsRetraction.mfderiv_zero`, `Optimization.IsRetraction.curveVelocity_smul_zero`.
- `Optimization.IsSecondOrderRetraction`, `Optimization.isSecondOrderRetraction_def`, `Optimization.isSecondOrderRetraction_iff`, `Optimization.IsSecondOrderRetraction.isRetraction`, `Optimization.IsSecondOrderRetraction.acceleration_zero`.
- `Optimization.isSecondOrderRetraction_riemannianExp`, `Optimization.hasDerivAt_comp_retraction_zero`, `Optimization.hasDerivAt_deriv_comp_retraction_zero`, `Optimization.taylor_second_order_of_isSecondOrderRetraction`, `Optimization.isSecondOrderRetraction_add_euclidean`, `Optimization.not_isSecondOrderRetraction_perturbed_euclidean`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Ring & Wirth 2012](https://doi.org/10.1137/11082885x), *Optimization Methods on Riemannian Manifolds and Their Application to Shape Space*; [Boumal, Absil & Cartis 2019](https://doi.org/10.1093/imanum/drx080), *Global rates of convergence for nonconvex optimization on manifolds*


### Riemannian Lipschitz-Continuous Gradients and the Riemannian Descent Lemma

`PaperLib.Optimization.RiemannianGradient.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/Smoothness.lean) · 20 public theorems · 1 definitions · 1,119 lines

Reusable first-order smoothness and descent infrastructure on canonical `TauCeti` smooth Riemannian manifolds:

1. **`Optimization.HasRiemannianLipschitzGrad`**: $L$-Lipschitz continuity of the Riemannian gradient field along minimizing geodesic segments (`‖P_{γ,0,1}(grad f(γ 0)) - grad f(γ 1)‖` bounded by `L * dist (γ 0) (γ 1)`), with full `@[simp]`/`_iff`/monotonicity API and a general `C²` covariant-derivative bound criterion `Optimization.hasRiemannianLipschitzGrad_of_norm_leviCivitaConnection_mgradient_le`.
2. **Parallel-transport propagation along arbitrary geodesics**: on a complete Riemannian manifold, compactness + uniform normal radii extend minimizing-geodesic gradient Lipschitz continuity to arbitrary radial geodesic segments `Optimization.norm_geodesicParallelTransport_mgradient_sub_le` and `Optimization.exists_linearIsometryEquiv_mgradient_sub_le`.
3. **Riemannian Descent Lemma**: `Optimization.riemannianDescent_le` proving `f (exp_x v) ≤ f x + ⟪grad f x, v⟫ + (L / 2) * ‖v‖ ^ 2` for all `x : M`, `v : T_x M`.
4. **Canonical manifold witnesses**: flat Euclidean quadratic `(1 / 2) * ‖x‖ ^ 2` on `EuclideanSpace ℝ (Fin 2)` (with `L = 1` Lipschitz gradient, `m = 1` PL, and sharpness for every `L < 1`), and curved round-sphere witnesses for height functions and symmetric Rayleigh quotients on `Metric.sphere 0 1` (`S^n` / `S²`).

**Main declarations**

- `Optimization.HasRiemannianLipschitzGrad`, `Optimization.hasRiemannianLipschitzGrad_def`, `Optimization.hasRiemannianLipschitzGrad_iff`, `Optimization.HasRiemannianLipschitzGrad.nonneg`, `Optimization.HasRiemannianLipschitzGrad.contMDiff`, `Optimization.HasRiemannianLipschitzGrad.mdifferentiable`, `Optimization.HasRiemannianLipschitzGrad.norm_geodesicParallelTransport_sub_le`, `Optimization.HasRiemannianLipschitzGrad.mono`, `Optimization.HasRiemannianLipschitzGrad.add_const`.
- `Optimization.hasRiemannianLipschitzGrad_of_norm_leviCivitaConnection_mgradient_le`.
- `Optimization.isGeodesicCurveOn_riemannianExp_smul`, `Optimization.norm_geodesicParallelTransport_mgradient_sub_le`, `Optimization.exists_linearIsometryEquiv_mgradient_sub_le`, `Optimization.riemannianDescent_le`.
- `Optimization.hasRiemannianLipschitzGrad_of_innerProductSpace`, `Optimization.hasRiemannianLipschitzGrad_half_norm_sq`, `Optimization.hasRiemannianPL_half_norm_sq`, `Optimization.not_hasRiemannianLipschitzGrad_half_norm_sq_fin2`, `Optimization.hasRiemannianLipschitzGrad_inner_coe_sphere`, `Optimization.hasRiemannianLipschitzGrad_rayleigh_sphere`, `Optimization.s2_rayleigh_lipschitz_witness`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Udrişte 1994](https://doi.org/10.1007/978-94-015-8390-9), *Convex Functions and Optimization Methods on Riemannian Manifolds*; [Boumal, Absil & Cartis 2019](https://doi.org/10.1093/imanum/drx080), *Global rates of convergence for nonconvex optimization on manifolds*; [Ring & Wirth 2012](https://doi.org/10.1137/11082885x), *Optimization Methods on Riemannian Manifolds and Their Application to Shape Space*; [Edelman, Arias & Smith 1998](https://doi.org/10.1137/s0895479895290954), *The Geometry of Algorithms with Orthogonality Constraints*


### Nonsmooth Stiefel Subgradient Descent and Moreau Envelope Convergence

`PaperLib.Optimization.RiemannianGradient.StiefelSubgradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/RiemannianGradient/StiefelSubgradient.lean) · 23 public theorems · 5 definitions · 921 lines

Flags: 2 formalization caveats

Reusable convergence theory for retraction-based Riemannian subgradient methods on the real Stiefel manifold `Matrix.stiefelMatrixSet n r`:

1. **Stiefel Moreau Envelope, Proximal Map, and Stationarity Gap**: `Optimization.stiefelMoreauEnvelope`, `Optimization.IsStiefelProxPoint`, `Optimization.stiefelProxPoint`, and `Optimization.stiefelMoreauGap`, together with compactness attainment (`Optimization.exists_isStiefelProxPoint_of_continuousOn`), envelope identities, and proximal decrease bounds.
2. **Retraction-Based Nonsmooth Stiefel Subgradient Descent**: iterates `Optimization.stiefelSubgradDescentSeq`, manifold feasibility `Optimization.stiefelSubgradDescentSeq_mem`, the one-step Moreau envelope descent inequality `Optimization.stiefelMoreauEnvelope_step_le` under any `Matrix.HasStiefelRetractionBounds` retraction, polar-retraction specialization `Optimization.stiefelMoreauEnvelope_polar_step_le`, and telescoping $O(\tau^{-1/4})$ Moreau-gap convergence rates (`Optimization.stiefelSubgradDescent_convergence`, `Optimization.stiefelSubgradDescent_inf_le`, `Optimization.stiefelSubgradDescent_sInf_le`).

**Main declarations**

- `Optimization.stiefelMoreauEnvelope`, `Optimization.stiefelMoreauEnvelope_def`, `Optimization.IsStiefelProxPoint`, `Optimization.isStiefelProxPoint_iff`, `Optimization.stiefelProxPoint`, `Optimization.stiefelProxPoint_def`, `Optimization.stiefelMoreauGap`, `Optimization.stiefelMoreauGap_def`.
- `Optimization.exists_isStiefelProxPoint_of_continuousOn`, `Optimization.stiefelProxPoint_mem`, `Optimization.isStiefelProxPoint_stiefelProxPoint`, `Optimization.stiefelMoreauEnvelope_eq_of_isStiefelProxPoint`, `Optimization.stiefelMoreauEnvelope_le_of_bddBelow`, `Optimization.stiefelMoreauEnvelope_le_of_mem`, `Optimization.stiefelMoreauEnvelope_le_self`, `Optimization.sub_le_neg_one_div_two_mul_of_isStiefelProxPoint`.
- `Optimization.stiefelSubgradDescentSeq`, `Optimization.stiefelSubgradDescentSeq_zero`, `Optimization.stiefelSubgradDescentSeq_succ`, `Optimization.stiefelSubgradDescentSeq_mem`, `Optimization.stiefelMoreauEnvelope_step_le`, `Optimization.stiefelMoreauEnvelope_polar_step_le`, `Optimization.stiefelSubgradDescent_convergence`, `Optimization.stiefelSubgradDescent_inf_le`, `Optimization.stiefelSubgradDescent_sInf_le`.

**Sources**: [Boumal 2023](https://doi.org/10.1017/9781009166164), *An Introduction to Optimization on Smooth Manifolds*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Li, Chen, Deng et al. 2021](https://doi.org/10.1137/20m1321000), *Weakly Convex Optimization over Stiefel Manifold Using Riemannian Subgradient-Type Methods*; [Chen, Ma, So & Zhang 2020](https://doi.org/10.1137/18m122457x), *Proximal Gradient Method for Nonsmooth Optimization over the Stiefel Manifold*


