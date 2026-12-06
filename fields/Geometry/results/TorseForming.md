# Torse Forming

Area `PaperLib.Geometry.TorseForming` of DeepMind's PaperLib: 2 modules, 215 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 143 | Torse-Forming Vector Fields, Dual One-Forms, and Conformal/Rank-One Metric Calculus |
| `DiagonalMetric` | 72 | Smooth Diagonal Riemannian Metrics and Orthonormal-Frame Levi-Civita Connections |

### Torse-Forming Vector Fields, Dual One-Forms, and Conformal/Rank-One Metric Calculus

`PaperLib.Geometry.TorseForming.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TorseForming/Basic.lean) · 143 public theorems · 19 definitions · 1,443 lines

On a finite-dimensional smooth manifold `M` equipped with a bundled smooth Riemannian metric `g : Bundle.ContMDiffRiemannianMetric I ∞ E (fun x : M ↦ TangentSpace I x)`, a smooth vector field `V` is *torse-forming* with conformal scalar `f : M → ℝ` and generating one-form `θ` if `∇_u V(x) = f(x) • u + θ_x(u) • V_x` for all `x : M` and `u : TangentSpace I x`, where `∇ = g.leviCivitaConnection`. Specializations of `(f, θ)` yield proper torse-forming, torqued, concircular, concurrent, recurrent, geodesic, and parallel vector fields.

**Main declarations**

- Bundled metric operators and deformations: `Bundle.ContMDiffRiemannianMetric.leviCivitaConnection`, `Bundle.ContMDiffRiemannianMetric.leviCivitaConnection_eq_addOneForm_of_symm_of_mvfderiv_inner`, `Bundle.ContMDiffRiemannianMetric.mgradient`, `Bundle.ContMDiffRiemannianMetric.flat`, `Bundle.ContMDiffRiemannianMetric.contMDiff_mvfderiv_section`, `Bundle.ContMDiffRiemannianMetric.hom_leviCivitaConnection_flat_apply`, `Bundle.ContMDiffRiemannianMetric.expRescale`, `Bundle.ContMDiffRiemannianMetric.mgradient_expRescale`, `Bundle.ContMDiffRiemannianMetric.leviCivitaConnection_expRescale_apply`, `Bundle.ContMDiffRiemannianMetric.addFlatSq`, `Bundle.ContMDiffRiemannianMetric.orthogonalDistribution`, `Bundle.ContMDiffRiemannianMetric.finrank_orthogonalDistribution`, `Bundle.ContMDiffRiemannianMetric.exists_mem_orthogonalDistribution_ne_zero`, `Bundle.ContMDiffRiemannianMetric.flat_eq_inv_one_add_mul_addFlatSq_inner`, `Bundle.ContMDiffRiemannianMetric.mgradient_addFlatSq`.
- Torse-forming hierarchy and structural identities: `Bundle.ContMDiffRiemannianMetric.IsTorseFormingWith`, `Bundle.ContMDiffRiemannianMetric.IsTorseForming`, `Bundle.ContMDiffRiemannianMetric.IsProperTorseFormingWith`, `Bundle.ContMDiffRiemannianMetric.IsProperTorseForming`, `Bundle.ContMDiffRiemannianMetric.IsTorquedWith`, `Bundle.ContMDiffRiemannianMetric.IsTorqued`, `Bundle.ContMDiffRiemannianMetric.IsConcircularWith`, `Bundle.ContMDiffRiemannianMetric.IsConcircular`, `Bundle.ContMDiffRiemannianMetric.IsConcurrent`, `Bundle.ContMDiffRiemannianMetric.IsRecurrentWith`, `Bundle.ContMDiffRiemannianMetric.IsRecurrent`, `Bundle.ContMDiffRiemannianMetric.IsGeodesicVectorField`, `Bundle.ContMDiffRiemannianMetric.IsParallelVectorField`, `Bundle.ContMDiffRiemannianMetric.IsTorseFormingWith.unique`, `Bundle.ContMDiffRiemannianMetric.exists_torseForming_nonunique_real`, `Bundle.ContMDiffRiemannianMetric.hom_leviCivitaConnection_flat_of_isTorseFormingWith`, `Bundle.ContMDiffRiemannianMetric.mextDeriv_flat_of_isTorseFormingWith`, `Bundle.ContMDiffRiemannianMetric.contMDiff_of_flat_self_eq_exp_two_mul`, `Bundle.ContMDiffRiemannianMetric.generatingForm_apply_of_isTorseFormingWith`, `Bundle.ContMDiffRiemannianMetric.generatingForm_eq_of_isTorseFormingWith`, `Bundle.ContMDiffRiemannianMetric.isTorquedWith_iff_eq_mvfderiv`, `Bundle.ContMDiffRiemannianMetric.isConcurrent_euclideanId`, `Bundle.ContMDiffRiemannianMetric.isParallelVectorField_euclideanConst`, `Bundle.ContMDiffRiemannianMetric.isRecurrent_euclideanExp`.

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Yano 1944](https://doi.org/10.3792/pia/1195572958), *On the torse-forming directions in Riemannian spaces*; [Yano 1940](https://doi.org/10.3792/pia/1195579139), *Concircular geometry I. Concircular transformations*; [Chen 2017](https://doi.org/10.5937/kgjmath1701093c), *Rectifying submanifolds of Riemannian manifolds and torqued vector fields*; [Mihai & Mihai 2013](https://doi.org/10.1016/j.geomphys.2013.06.002), *Torse forming vector fields and exterior concurrent vector fields on Riemannian manifolds and applications*


### Smooth Diagonal Riemannian Metrics and Orthonormal-Frame Levi-Civita Connections

`PaperLib.Geometry.TorseForming.DiagonalMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TorseForming/DiagonalMetric.lean) · 72 public theorems · 13 definitions · 1,086 lines

Smooth diagonal Riemannian metrics $g = \sum_{i=1}^d a_i(x)^2 \, (dx^i)^2$ with smooth nowhere-vanishing scale functions $a_i$ on `EuclideanSpace ℝ (Fin d)` and on open submanifolds `U : TopologicalSpace.Opens (EuclideanSpace ℝ (Fin d))`, together with their canonical orthonormal frames $e_i = a_i(x)^{-1} \partial_{x^i}$, coordinate partial derivative calculus, Riemannian gradients, closed-form Levi-Civita connection formulas, three-dimensional specializations, and polar and hyperbolic horospherical examples.

**Main declarations**

- `Bundle.ContMDiffRiemannianMetric.diagonalRiemannianMetric`, `diagonalFrame`, `coordPartial`, `leviCivitaConnection_diagonalFrame_of_ne`, `leviCivitaConnection_diagonalFrame_self`, `mgradient_diagonalRiemannianMetric`
- `Bundle.ContMDiffRiemannianMetric.openDiagonalRiemannianMetric`, `openDiagonalFrame`, `openCoordPartial`, `leviCivitaConnection_openDiagonalFrame_of_ne`, `leviCivitaConnection_openDiagonalFrame_self`, `mgradient_openDiagonalRiemannianMetric`
- `Bundle.ContMDiffRiemannianMetric.polarHalfPlaneMetric`, `leviCivitaConnection_polarRadialField`, `hyperbolicHorosphericalMetric`, `leviCivitaConnection_hyperbolicConcircularField`

**Sources**: [do Carmo 1992](https://doi.org/10.1007/978-1-4757-2201-7), *Riemannian Geometry*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Yano 1944](https://doi.org/10.3792/pia/1195572958), *On the torse-forming directions in Riemannian spaces*; [Mihai & Mihai 2013](https://doi.org/10.1016/j.geomphys.2013.06.002), *Torse forming vector fields and exterior concurrent vector fields on Riemannian manifolds and applications*; [Chen 2017](https://doi.org/10.5937/kgjmath1701093c), *Rectifying submanifolds of Riemannian manifolds and torqued vector fields*


