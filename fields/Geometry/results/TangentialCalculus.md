# Tangential Calculus

Area `PaperLib.Geometry.TangentialCalculus` of DeepMind's PaperLib: 8 modules, 506 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Divergence` | 31 | Surface Divergence Contractions, Ergonomic `IsCompactOrientedC2Surface` API, and Witnesses |
| `EvolvingSurface` | 39 | Evolving Surface Flows, Material Derivatives, Transport Tensors, and Closest-Point Lift Maps |
| `Operators` | 113 | Tangential Differential Operators and Explicit–Implicit Equivalence |
| `Projector` | 134 | Tangential and Normal Projectors in Tangential Differential Calculus |
| `RateOfStrain` | 50 | Surface Rate-of-Strain Tensor, Advection Operators, and Closed-Surface Green Identities |
| `SurfaceAtlas` | 24 | Finite `C²` Oriented Surface Atlases and Unconditional Surface Divergence Theorem |
| `SurfaceModels` | 48 | Canonical Surface Models and Curved `IsCompactOrientedC2Surface` Constructors |
| `SurfacePatch` | 67 | Curved Surface Patches, Voss–Weyl Pullback, and Rectangular Conormal Flux |

### Surface Divergence Contractions, Ergonomic `IsCompactOrientedC2Surface` API, and Witnesses

`PaperLib.Geometry.TangentialCalculus.Divergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/Divergence.lean) · 31 public theorems · 8 definitions · 1,327 lines

This module establishes the pointwise vector–tensor contraction identities pairing `tensorSurfaceDiv` and `dirVecSurfaceGrad`, the ergonomic measure-finiteness, strict area positivity, corner-safe boundary conormal integrability, Weingarten symmetry, and `C¹` ambient open-neighborhood wrappers for `[IsCompactOrientedC2Surface Γ dΓ nField nBdry]`, the coupled flat rectangular patch realization via the 1D fundamental theorem of calculus, and genuine curved-surface non-vacuity and boundary-flux necessity witnesses on `euclideanSurfaceMeasure` (`μHE[2]`) and `euclideanCurveMeasure` (`μHE[1]`).

**Main declarations**

- `TangentialCalculus.dotProduct_tensorSurfaceDiv_eq`, `TangentialCalculus.dotProduct_tensorSurfaceDiv_eq_of_isSymm`: pointwise tensor–vector contraction identities pairing `tensorSurfaceDiv` and `dirVecSurfaceGrad` via the Frobenius inner product from `TauCeti.Analysis.Matrix.Frobenius`.
- `TangentialCalculus.IsCompactOrientedC2Surface.bdry_subset_surface`, `TangentialCalculus.IsCompactOrientedC2Surface.continuousOn_nField`, `TangentialCalculus.IsCompactOrientedC2Surface.euclideanSurfaceMeasure_lt_top`, `TangentialCalculus.IsCompactOrientedC2Surface.euclideanSurfaceMeasure_pos`, `TangentialCalculus.IsCompactOrientedC2Surface.euclideanCurveMeasure_lt_top`: ergonomic geometry and measure bounds on compact oriented `C²` surfaces.
- `TangentialCalculus.IsCompactOrientedC2Surface.integrableOn_surface_of_continuousOn`, `TangentialCalculus.IsCompactOrientedC2Surface.integrableOn_bdry_subset_of_continuousOn`, `TangentialCalculus.IsCompactOrientedC2Surface.integrableOn_bdry_dotProduct_conormal`, `TangentialCalculus.IsCompactOrientedC2Surface.integrableOn_bdry_mulVec_conormal`: surface and corner-safe boundary conormal integrability criteria requiring zero continuity of `nBdry` across corners.
- `TangentialCalculus.IsCompactOrientedC2Surface.isWeingartenMatrix_on_surface`: symmetry and normal annihilation of `weingartenMap nField` across all of `Γ` from `C¹` ambient regularity.
- `TangentialCalculus.surfaceDivTheorem_vec_of_contDiffOn`, `TangentialCalculus.surfaceDivTheorem_tensor_of_contDiffOn`, `TangentialCalculus.surfaceDivTheorem_inPlaneTensor_of_contDiffOn`: `C¹` ambient open-neighborhood surface divergence theorems discharging all integrability hypotheses automatically.
- `TangentialCalculus.flatRect_div_integral_eq_boundary`, `TangentialCalculus.flatRect_tensor_div_integral_eq_boundary`: coupled flat rectangular patch realization via the 1D fundamental theorem of calculus and Fubini's theorem.
- `TangentialCalculus.exists_curved_surfaceDivTheorem_vec`, `TangentialCalculus.exists_curved_not_surfaceDivTheorem_without_boundary`, `TangentialCalculus.exists_curved_surfaceDivTheorem_tensor`: genuine curved-surface (`κ = 2` on an upper patch of $\mathbb{S}^2$, `0 < euclideanSurfaceMeasure Γ`) non-vacuity and boundary-flux necessity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves vector-tensor tangential divergence product rules, measure finiteness and Weingarten symmetry on C² oriented surfaces, in-plane tensor Stokes-divergence formulas, and curved sharpness witnesses. (31 declarations; Dziuk & Elliott 2013; Gurtin & Murdoch 1975; Jankuhn, Olshanskii & Reusken 2018)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Kobayashi 2019](https://doi.org/10.1007/978-981-15-1739-6), *Differential Geometry of Curves and Surfaces*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Gurtin & Murdoch 1975](https://doi.org/10.1007/bf00261375), *A continuum theory of elastic material surfaces*; [Jankuhn, Olshanskii & Reusken 2018](https://doi.org/10.4171/ifb/405), *Incompressible fluid problems on embedded surfaces: Modeling and variational formulations*


### Evolving Surface Flows, Material Derivatives, Transport Tensors, and Closest-Point Lift Maps

`PaperLib.Geometry.TangentialCalculus.EvolvingSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/EvolvingSurface.lean) · 39 public theorems · 19 definitions · 802 lines

Flags: 2 formalization caveats

This module develops the intrinsic kinematic and differential-geometric calculus of evolving hypersurfaces `t ↦ Γ(t) ⊆ ℝ³` driven by a Lagrangian-Eulerian flow diffeomorphism `Φ_t` and closest-point normal-lift maps between discrete and smooth surfaces:

1. **Lagrangian-Eulerian evolving surface flows**: `EvolvingSurfaceFlow`, `flowPushforward`, `flowPullback`, and exact round-trip inverse identities between `surface 0` and `surface t`.
2. **Intrinsic material derivatives**: `scalarMaterialDeriv`, `vecMaterialDeriv`, and `tensorMaterialDeriv` defined along trajectories `s ↦ Φ_s(Φ_{-t}(y))` with **zero** extension off `Γ(t)`, pushforward transport-invariance (`∂^∘((Φ_t)_* f) = 0`), ambient Eulerian chain-rule expansion `∂^∘ g = ∂_t g + V ⬝ᵥ ∇g`, Leibniz product rules, and normal time-derivative identity `(∂^∘ w) ⬝ᵥ n = - w ⬝ᵥ (∂^∘ n)` for tangential vector fields.
3. **Evolving-surface deformation and transport tensors**: `surfaceDeformationTensor` (`D_Γ(V)`), `projectorMaterialDerivMatrix`, `divTransportTensor` (`B_Γ^{div}(V)`), `bilinearDeformationTensor` (`D(V, A)`), `gradTransportTensor` (`B_Γ(V, A)`), and `covProjectorTransportTensor` (`B̃_Γ(V, P)`), together with exact symmetry and Frobenius contraction identities.
4. **Closest-point normal-lift gradient transfer matrices**: `liftObliqueProj` (`I - (n_h ⬝ᵥ n)⁻¹ (n_h ⊗ n)`), `liftGradMatrix` (`B_h = P_h (I - d H) P`), `liftGradMatrixInv` (`B_h⁻¹ = P (I - d H)⁻¹ G P_h`), `liftMetricMatrix` (`Q_h`), `liftGradErrorMatrix` (`W_h`), and the exact tangent-plane inverse identities `B_h⁻¹ B_h = P` and `B_h B_h⁻¹ = P_h`.
5. **Canonical evolving closed-surface flow models**: `radiallyBreathingFlow` (homothetic expansion/contraction of spheres or general hypersurfaces) and `evolvingTorusFlow` (smooth time-varying minor-radius torus family).

**Main declarations**

- `TangentialCalculus.EvolvingSurfaceFlow`, `TangentialCalculus.flowPushforward`, `TangentialCalculus.flowPullback`: evolving surface diffeomorphism carrier and pushforward/pullback operators.
- `TangentialCalculus.scalarMaterialDeriv`, `TangentialCalculus.vecMaterialDeriv`, `TangentialCalculus.tensorMaterialDeriv`: intrinsic material derivatives along `Φ_t`.
- `TangentialCalculus.scalarMaterialDeriv_flowPushforward_eq_zero`, `TangentialCalculus.scalarMaterialDeriv_eq_timeDeriv_add_advect`, `TangentialCalculus.dotProduct_vecMaterialDeriv_normal_of_tangential`: transport-invariance, Eulerian chain-rule expansion, and normal-component material derivative of tangential fields.
- `TangentialCalculus.surfaceDeformationTensor`, `TangentialCalculus.projectorMaterialDerivMatrix`, `TangentialCalculus.divTransportTensor`, `TangentialCalculus.bilinearDeformationTensor`, `TangentialCalculus.gradTransportTensor`, `TangentialCalculus.covProjectorTransportTensor`: evolving-surface transport tensors and symmetry identities.
- `TangentialCalculus.liftObliqueProj`, `TangentialCalculus.liftGradMatrix`, `TangentialCalculus.liftGradMatrixInv`, `TangentialCalculus.liftMetricMatrix`, `TangentialCalculus.liftGradErrorMatrix`, `TangentialCalculus.liftGradMatrixInv_mul_liftGradMatrix`, `TangentialCalculus.liftGradMatrix_mul_liftGradMatrixInv`: closest-point lift gradient transfer algebra.
- `TangentialCalculus.radiallyBreathingFlow`, `TangentialCalculus.evolvingTorusFlow`: concrete non-stationary evolving closed-surface flow constructors.

**Literature-linked results**

- *theorem, exact match* — Proves pushforward-pullback flow invertibility, commutator identities between material derivatives and tangential operators, and invertibility of discrete-to-exact closest-point gradient lifts. (39 declarations; Dziuk & Elliott 2006; Dziuk & Elliott 2013; Demlow 2009; Deckelnick, Dziuk & Elliott 2005)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Dziuk & Elliott 2006](https://doi.org/10.1093/imanum/drl023), *Finite elements on evolving surfaces*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Demlow 2009](https://doi.org/10.1137/070708135), *Higher-Order Finite Element Methods and Pointwise Error Estimates for Elliptic Problems on Surfaces*; [Deckelnick, Dziuk & Elliott 2005](https://doi.org/10.1017/s0962492904000224), *Computation of geometric partial differential equations and mean curvature flow*


### Tangential Differential Operators and Explicit–Implicit Equivalence

`PaperLib.Geometry.TangentialCalculus.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/Operators.lean) · 113 public theorems · 15 definitions · 1,265 lines

Flags: 2 formalization caveats

This module develops first- and second-order differential operators of Tangential Differential Calculus (TDC) on surfaces in $\mathbb{R}^3$: ambient and parameter Fréchet gradients/Jacobians, the ambient Fréchet Hessian and Schwarz symmetry, implicit and explicit scalar tangential gradients and their equivalence, directional and covariant vector surface gradients, the Weingarten map and mean curvature, vector and row-wise tensor surface divergences, Leibniz and contraction-divergence rules, projector divergence identities, and the $C^2$ implicit, eikonal, and parametrized Weingarten symmetry theorems.

**Main declarations**

- `TangentialCalculus.ambientGrad`, `TangentialCalculus.paramGrad`, `TangentialCalculus.ambientJacobian`, `TangentialCalculus.ambientHessian`, `TangentialCalculus.transpose_ambientHessian`, `TangentialCalculus.paramJacobian`, `TangentialCalculus.metricTensor`, `TangentialCalculus.paramGrad_comp_eq_transpose_paramJacobian_mulVec`: Fréchet gradients, Jacobians, ambient Hessian $\nabla^2\varphi$ with Schwarz symmetry, first fundamental form $\mathbf{G} = \mathbf{J}^\mathrm{T}\mathbf{J}$, and chain rule.
- `TangentialCalculus.scalarTangentialGrad`, `TangentialCalculus.explicitScalarTangentialGrad`, `TangentialCalculus.det_metricTensor_eq_dotProduct_crossProduct`, `TangentialCalculus.isUnit_metricTensor_of_cross_ne_zero`, `TangentialCalculus.jacobian_mul_inv_metricTensor_mul_transpose_eq_tangentProj`, `TangentialCalculus.explicitScalarTangentialGrad_comp_eq_scalarTangentialGrad`: implicit and explicit scalar tangential gradients, Lagrange identity, parametric projector factorization $\mathbf{J}\mathbf{G}^{-1}\mathbf{J}^\mathrm{T} = \mathbf{P}$, and explicit–implicit equivalence.
- `TangentialCalculus.dirVecSurfaceGrad`, `TangentialCalculus.covVecSurfaceGrad`, `TangentialCalculus.weingartenMap`, `TangentialCalculus.meanCurvature`, `TangentialCalculus.vecSurfaceDiv`, `TangentialCalculus.tensorSurfaceDiv`: vector surface gradients, Weingarten map $\mathbf{H}$, mean curvature $\varkappa = \mathrm{tr}(\mathbf{H})$, and vector/tensor surface divergences.
- `TangentialCalculus.vecSurfaceDiv_scalar_mul`, `TangentialCalculus.vecSurfaceDiv_transpose_mulVec`, `TangentialCalculus.vecSurfaceDiv_mulVec_of_isSymm`, `TangentialCalculus.tensorSurfaceDiv_mul_apply`: Leibniz and tensor–vector contraction rules.
- `TangentialCalculus.transpose_weingartenMap_mulVec_normal`, `TangentialCalculus.isInPlaneTensor_weingartenMap`, `TangentialCalculus.covVecSurfaceGrad_normal_eq_weingartenMap`, `TangentialCalculus.tensorSurfaceDiv_normalProj`, `TangentialCalculus.tensorSurfaceDiv_tangentProj`: Weingarten in-plane structure and projector divergence identities $\mathrm{div}_\Gamma\mathbf{Q} = \varkappa\mathbf{n}$ and $\mathrm{div}_\Gamma\mathbf{P} = -\varkappa\mathbf{n}$.
- `TangentialCalculus.differentiableAt_implicitUnitNormal_ambientGrad`, `TangentialCalculus.weingartenMap_implicitUnitNormal`, `TangentialCalculus.transpose_weingartenMap_implicitUnitNormal`, `TangentialCalculus.isWeingartenMatrix_weingartenMap_implicitUnitNormal`, `TangentialCalculus.weingartenMap_ambientGrad_eq_ambientHessian`, `TangentialCalculus.isWeingartenMatrix_weingartenMap_ambientGrad`, `TangentialCalculus.transpose_weingartenMap_of_parametrized`, `TangentialCalculus.isWeingartenMatrix_weingartenMap_of_parametrized`: $C^2$ level-set, eikonal, and parametrized Weingarten formulas and symmetry ($\mathbf{H}^\mathrm{T} = \mathbf{H}$).

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of implicit ambient-extension and intrinsic parametric tangential operators, orientation-sign transformations, and symmetry/in-plane properties of the Weingarten shape operator. (113 declarations; Dziuk & Elliott 2013; Gurtin & Murdoch 1975; Demlow & Dziuk 2007; Jankuhn, Olshanskii & Reusken 2018)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Kobayashi 2019](https://doi.org/10.1007/978-981-15-1739-6), *Differential Geometry of Curves and Surfaces*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Gurtin & Murdoch 1975](https://doi.org/10.1007/bf00261375), *A continuum theory of elastic material surfaces*; [Demlow & Dziuk 2007](https://doi.org/10.1137/050642873), *An Adaptive Finite Element Method for the Laplace–Beltrami Operator on Implicitly Defined Surfaces*; [Jankuhn, Olshanskii & Reusken 2018](https://doi.org/10.4171/ifb/405), *Incompressible fluid problems on embedded surfaces: Modeling and variational formulations*


### Tangential and Normal Projectors in Tangential Differential Calculus

`PaperLib.Geometry.TangentialCalculus.Projector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/Projector.lean) · 134 public theorems · 12 definitions · 1,245 lines

Flags: 2 formalization caveats

This module develops the pointwise algebraic and Euclidean metric foundations of Tangential Differential Calculus (TDC) on surfaces in $\mathbb{R}^3$, following Delfour–Zolésio.

**Main declarations**

- `TangentialCalculus.vecMulVec_mulVec_real`, `TangentialCalculus.vecMulVec_mul_vecMulVec_real`: outer-product (`Matrix.vecMulVec`) identities over `ℝ`.
- `TangentialCalculus.IsUnitNormal`, `TangentialCalculus.conormal`, `TangentialCalculus.orthonormal_triad_expansion`: unit normals, boundary conormals, and triad expansion in $\mathbb{R}^3$.
- `TangentialCalculus.explicitUnitNormal`, `TangentialCalculus.implicitUnitNormal`: unit normal constructions from a surface Jacobian matrix or a nonvanishing level-set gradient.
- `TangentialCalculus.tangentProj`, `TangentialCalculus.normalProj`: tangential and normal projection matrices with symmetry, idempotence, orthogonality, and trace identities.
- `TangentialCalculus.IsTangentialVec`, `TangentialCalculus.IsInPlaneTensor`, `TangentialCalculus.IsWeingartenMatrix`: tangential vectors, in-plane tensors (with sandwich characterization `P * A * P = A`), and symmetric Weingarten-type matrices.
- `TangentialCalculus.frobenius_inner_eq_trace_transpose_mul`, `TangentialCalculus.frobenius_inner_vecMulVec`, `TangentialCalculus.frobenius_inner_tangentProj_left`, `TangentialCalculus.frobenius_inner_tangentProj_right`, `TangentialCalculus.frobenius_inner_sandwich_eq_of_isInPlaneTensor`: bridges to `TauCeti.Analysis.Matrix.Frobenius`.
- `TangentialCalculus.toEuclidean3`, `TangentialCalculus.ofEuclidean3`, `TangentialCalculus.inner_toEuclidean3_eq_dotProduct`, `TangentialCalculus.norm_toEuclidean3_eq_sqrt_dotProduct`, `TangentialCalculus.isUnitNormal_iff_norm_toEuclidean3_eq_one`: bridges between `Fin 3 → ℝ` and `EuclideanSpace ℝ (Fin 3)`.
- `TangentialCalculus.IsWeingartenMatrix.det_eq_zero`, `TangentialCalculus.IsWeingartenMatrix.exists_ne_zero_mulVec_eq_zero`, `TangentialCalculus.exists_tangential_eigenbasis`: singularity and principal tangent spectral decomposition for symmetric in-plane `3 × 3` matrices.
- `TangentialCalculus.IsSignedDistanceAt`, `TangentialCalculus.forall_isSignedDistanceAt_iff_isEikonalOn`, `TangentialCalculus.abs_eq_infDist_of_isEikonalOn_openTube`, `TangentialCalculus.abs_eq_infDist_of_contDiffOn_two_openTube`, `TangentialCalculus.abs_eq_infDist_of_forall_isSignedDistanceAt`: pointwise eikonal unit-gradient condition and Euclidean tubular `Metric.infDist` bridges.

**Literature-linked results**

- *theorem, close match* — Proves idempotence, symmetry, and orthogonality of tangential/normal projectors, algebraic characterizations of tangential vectors and in-plane tensors, and eikonal signed-distance tubular identities. (134 declarations; Dziuk & Elliott 2013; Demlow & Dziuk 2007; Demlow 2009)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Thorpe 1979](https://doi.org/10.1007/978-1-4612-6153-7), *Elementary Topics in Differential Geometry*; [Kobayashi 2019](https://doi.org/10.1007/978-981-15-1739-6), *Differential Geometry of Curves and Surfaces*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Demlow & Dziuk 2007](https://doi.org/10.1137/050642873), *An Adaptive Finite Element Method for the Laplace–Beltrami Operator on Implicitly Defined Surfaces*; [Demlow 2009](https://doi.org/10.1137/070708135), *Higher-Order Finite Element Methods and Pointwise Error Estimates for Elliptic Problems on Surfaces*


### Surface Rate-of-Strain Tensor, Advection Operators, and Closed-Surface Green Identities

`PaperLib.Geometry.TangentialCalculus.RateOfStrain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/RateOfStrain.lean) · 50 public theorems · 11 definitions · 1,402 lines

Flags: 1 formalization caveat

This module develops tangential-normal vector splittings, first-order surface vector-calculus identities, the Boussinesq–Scriven surface rate-of-strain (deformation) tensor, directional and covariant surface advection operators, closed-surface integration-by-parts formulas, and a doubly-periodic `C2SurfaceAtlas` constructor instantiated on embedded tori of revolution in `ℝ³`:

1. **Tangential-normal decomposition**: `tangentialPart`, `normalComponent`, `normalPart`, exact orthogonal splitting `v = tangentialPart n v + normalPart n v`, and Pythagorean norm identity.
2. **Surface vector-gradient identities**: dot-product tangential gradient rule `∇_Γ(w ⬝ᵥ v) = (∇_Γ^{dir} w)ᵀ v + (∇_Γ^{dir} v)ᵀ w`, covariant gradient normal splitting `∇_Γ^{cov} v = ∇_Γ^{cov}(P v) + (v ⬝ᵥ n) H`, directional-to-covariant decomposition `∇_Γ^{dir} v = ∇_Γ^{cov} v + n ⊗ ∇_Γ(v ⬝ᵥ n) - n ⊗ (H v)` under Weingarten symmetry, and surface divergence tangential-normal splitting `div_Γ v = div_Γ(P v) + (v ⬝ᵥ n) κ`.
3. **Boussinesq–Scriven rate-of-strain tensor & surface advection**: symmetric in-plane tensor `surfaceRateOfStrain n v x = 2⁻¹ • (∇_Γ^{cov} v + (∇_Γ^{cov} v)ᵀ)`, Frobenius contraction identities against `covVecSurfaceGrad` and `dirVecSurfaceGrad`, directional and covariant advection `dirSurfaceAdvect` and `covSurfaceAdvect`, and their normal-curvature relation.
4. **Closed-surface Green identities & doubly-periodic torus model**: scalar-vector surface integration by parts, Boussinesq–Scriven viscous Green formula, skew-symmetric advection identities on closed `IsCompactOrientedC2Surface Γ ∅ nField nBdry`, and the doubly-periodic `C2SurfaceAtlas.doublyPeriodicPatch` constructor applied to `torusChart R r` (`0 < r < R`).

**Main declarations**

- `TangentialCalculus.tangentialPart`, `TangentialCalculus.normalComponent`, `TangentialCalculus.normalPart`: orthogonal decomposition relative to a unit normal `n`.
- `TangentialCalculus.surfaceRateOfStrain`: Boussinesq–Scriven deformation tensor `E_Γ(v)`.
- `TangentialCalculus.dirSurfaceAdvect`, `TangentialCalculus.covSurfaceAdvect`: directional and covariant surface advection `(z ⬝ ∇_Γ) w` and `(z ⬝ ∇_Γ^{cov}) w`.
- `TangentialCalculus.scalarTangentialGrad_dotProduct`, `TangentialCalculus.covVecSurfaceGrad_eq_tangential_add_normal_weingarten`, `TangentialCalculus.dirVecSurfaceGrad_eq_covVecSurfaceGrad_add`, `TangentialCalculus.vecSurfaceDiv_eq_tangential_add_meanCurvature`: vector-calculus identities.
- `TangentialCalculus.closedSurface_integral_dotProduct_scalarTangentialGrad`, `TangentialCalculus.closedSurface_integral_tensorSurfaceDiv_surfaceRateOfStrain`: closed-surface integration-by-parts and Boussinesq–Scriven Green formulas.
- `TangentialCalculus.C2SurfaceAtlas.doublyPeriodicPatch`, `TangentialCalculus.torusChart`, `TangentialCalculus.isCompactOrientedC2Surface_torus`: closed doubly-periodic surface atlas and embedded torus constructor.

**Literature-linked results**

- *theorem, exact match* — Proves in-plane symmetry, trace-divergence and Frobenius-norm identities for the surface rate-of-strain tensor, closed-surface Green formulas, and C² smoothness of embedded tori. (50 declarations; Jankuhn, Olshanskii & Reusken 2018; Gurtin & Murdoch 1975; Dziuk & Elliott 2013)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Prüss & Simonett 2016](https://doi.org/10.1007/978-3-319-27698-4), *Moving Interfaces and Quasilinear Parabolic Evolution Equations*; [Jankuhn, Olshanskii & Reusken 2018](https://doi.org/10.4171/ifb/405), *Incompressible fluid problems on embedded surfaces: Modeling and variational formulations*; [Gurtin & Murdoch 1975](https://doi.org/10.1007/bf00261375), *A continuum theory of elastic material surfaces*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*


### Finite `C²` Oriented Surface Atlases and Unconditional Surface Divergence Theorem

`PaperLib.Geometry.TangentialCalculus.SurfaceAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/SurfaceAtlas.lean) · 24 public theorems · 9 definitions · 1,389 lines

This module builds finite `C²` oriented surface atlases (`C2SurfaceAtlas` and the mixin predicate `IsCompactOrientedC2Surface`) over `Fin 3 → ℝ` equipped with `euclideanSurfaceMeasure` (`μHE[2]`) and `euclideanCurveMeasure` (`μHE[1]`), proves the single-box parameter-flux divergence identity, provides canonical single-patch and periodic-seam (cylindrical/annular) atlas constructors, and establishes the unconditional curved surface divergence theorem for ambient vector fields, general second-order tensor fields, and in-plane tensor fields.

**Main declarations**

- `TangentialCalculus.patch_div_integral_eq_curv_add_side_integrals`: curved surface patch divergence identity reducing the `μHE[2]` integral of `div_Γ q` to the mean-curvature normal integral plus the four 1D parameter-side conormal flux integrals.
- `TangentialCalculus.C2SurfaceAtlas`, `TangentialCalculus.IsCompactOrientedC2Surface`: finite regular `C²` rectangular patch atlas with paired internal seams and injective outward- oriented boundary sides, and its `Prop`-valued mixin carrier.
- `TangentialCalculus.C2SurfaceAtlas.singlePatch`, `TangentialCalculus.isCompactOrientedC2Surface_singlePatch`: single embedded `C²` patch with four boundary edges (smooth graphs, open cylinder/sphere patches).
- `TangentialCalculus.C2SurfaceAtlas.periodic0Patch`, `TangentialCalculus.isCompactOrientedC2Surface_periodic0Patch`: `ξ₀`-periodic `C²` patch whose seam `ξ₀ = a 0` and `ξ₀ = b 0` cancels and whose boundary consists of `ξ₁ = a 1` and `ξ₁ = b 1` (closed circular cylinders, flower-shaped shells).
- `TangentialCalculus.surfaceDivTheorem_vec`, `TangentialCalculus.surfaceDivTheorem_tensor`, `TangentialCalculus.surfaceDivTheorem_inPlaneTensor`: unconditional curved surface divergence theorems with respect to `euclideanSurfaceMeasure` and `euclideanCurveMeasure`.

**Literature-linked results**

- *theorem, exact match* — Proves the global vector and tensor surface divergence theorems ∫_Γ div_Γ v = ∫_Γ κ (v · n) + ∫_{∂Γ} v · ν across C² oriented surface atlases. (24 declarations; Dziuk & Elliott 2013; Gurtin & Murdoch 1975; Deckelnick, Dziuk & Elliott 2005)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Kobayashi 2019](https://doi.org/10.1007/978-981-15-1739-6), *Differential Geometry of Curves and Surfaces*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Gurtin & Murdoch 1975](https://doi.org/10.1007/bf00261375), *A continuum theory of elastic material surfaces*; [Deckelnick, Dziuk & Elliott 2005](https://doi.org/10.1017/s0962492904000224), *Computation of geometric partial differential equations and mean curvature flow*


### Canonical Surface Models and Curved `IsCompactOrientedC2Surface` Constructors

`PaperLib.Geometry.TangentialCalculus.SurfaceModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/SurfaceModels.lean) · 48 public theorems · 12 definitions · 886 lines

This module develops concrete ambient normal extensions and `IsCompactOrientedC2Surface` constructors for standard benchmark geometries in `ℝ³`:

- Flat horizontal plane `{z = 0}` (`planeNormal`) and unit sphere $\mathbb{S}^2$ (`sphereNormal`, `sphereUnitNormal`), with explicit Weingarten maps, mean curvatures (`0` and `2`), and tangential projector surface divergences (`0` and `-2 • x`).
- Smooth Monge graphs `z = h(x, y)` over compact rectangles (`mongeGraphChart`, `isCompactOrientedC2Surface_mongeGraph`), covering flat plates, parabolic vaults, and hyperbolic paraboloid shells.
- Closed vertical circular cylinders of radius `R > 0` with periodic angular seam (`θ = 0, 2π`) and top/bottom circular rims (`circularCylinderChart`, `isCompactOrientedC2Surface_circularCylinder`).
- Doubly curved upper unit-sphere patches (`upperSphereGraphChart`, `isCompactOrientedC2Surface_upperSpherePatch`).

**Main declarations**

- `TangentialCalculus.planeNormal`, `TangentialCalculus.sphereNormal`, `TangentialCalculus.sphereUnitNormal`: canonical flat-plane and unit-sphere normal extensions and extrinsic curvature identities.
- `TangentialCalculus.mongeGraphChart`, `TangentialCalculus.isCompactOrientedC2Surface_mongeGraph`: Monge graph chart and `IsCompactOrientedC2Surface` constructor.
- `TangentialCalculus.circularCylinderChart`, `TangentialCalculus.isCompactOrientedC2Surface_circularCylinder`: periodic circular cylinder chart and `IsCompactOrientedC2Surface` constructor.
- `TangentialCalculus.upperSphereGraphChart`, `TangentialCalculus.isCompactOrientedC2Surface_upperSpherePatch`: upper unit-sphere patch chart and `IsCompactOrientedC2Surface` constructor.

**Literature-linked results**

- *theorem, close match* — Computes explicit Weingarten matrices and mean curvatures on planes and spheres and constructs verified compact oriented C² surface models for Monge graphs, cylinders, and spherical caps. (48 declarations; Dziuk & Elliott 2013; Deckelnick, Dziuk & Elliott 2005; Demlow & Dziuk 2007)

**Sources**: [Kobayashi 2019](https://doi.org/10.1007/978-981-15-1739-6), *Differential Geometry of Curves and Surfaces*; [Thorpe 1979](https://doi.org/10.1007/978-1-4612-6153-7), *Elementary Topics in Differential Geometry*; [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Deckelnick, Dziuk & Elliott 2005](https://doi.org/10.1017/s0962492904000224), *Computation of geometric partial differential equations and mean curvature flow*; [Demlow & Dziuk 2007](https://doi.org/10.1137/050642873), *An Adaptive Finite Element Method for the Laplace–Beltrami Operator on Implicitly Defined Surfaces*


### Curved Surface Patches, Voss–Weyl Pullback, and Rectangular Conormal Flux

`PaperLib.Geometry.TangentialCalculus.SurfacePatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TangentialCalculus/SurfacePatch.lean) · 67 public theorems · 13 definitions · 1,454 lines

This module develops the intrinsic Euclidean Hausdorff surface and curve measures on `Fin 3 → ℝ`, the Voss–Weyl coordinate pullback identity for tangential vector divergence, and 1D curve integration and boundary conormal triple-product identities on rectangular parameter patches.

**Main declarations**

- `TangentialCalculus.euclideanSurfaceMeasure`, `TangentialCalculus.euclideanCurveMeasure`: `2`- and `1`-dimensional Euclidean Hausdorff measures pushed forward from `EuclideanSpace ℝ (Fin 3)` to `Fin 3 → ℝ`.
- `TangentialCalculus.pullbackTangentialVec`, `TangentialCalculus.pullbackAreaFlux`, `TangentialCalculus.vecSurfaceDiv_mul_surfaceAreaElement`: Voss–Weyl coordinate divergence identity on regular `C²` parametric patches.
- `TangentialCalculus.integral_curve_image_eq_integral_mul_norm_deriv`, `TangentialCalculus.boxSideConormal`, `TangentialCalculus.boxSide_conormal_flux_eq`: 1D curve integration and four-side outward conormal triple-product identities.

**Literature-linked results**

- *theorem, close match* — Proves isometric invariance of surface/curve Hausdorff measures, the Voss-Weyl coordinate divergence pullback formula, and oriented edge-conormal flux identities on parameter rectangles. (67 declarations; Dziuk & Elliott 2013; Gurtin & Murdoch 1975; Deckelnick, Dziuk & Elliott 2005)

**Sources**: [Delfour & Zolésio 2011](https://doi.org/10.1137/1.9780898719826), *Shapes and Geometries*; [Kobayashi 2019](https://doi.org/10.1007/978-981-15-1739-6), *Differential Geometry of Curves and Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Dziuk & Elliott 2013](https://doi.org/10.1017/s0962492913000056), *Finite element methods for surface PDEs*; [Gurtin & Murdoch 1975](https://doi.org/10.1007/bf00261375), *A continuum theory of elastic material surfaces*; [Deckelnick, Dziuk & Elliott 2005](https://doi.org/10.1017/s0962492904000224), *Computation of geometric partial differential equations and mean curvature flow*


