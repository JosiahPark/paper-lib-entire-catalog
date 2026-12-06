# Robertson Walker

Area `PaperLib.Geometry.RobertsonWalker` of DeepMind's PaperLib: 8 modules, 213 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Concircular` | 38 | Concircular Vector Fields, Conformality, and Structural Curvature Identities |
| `Curvature` | 9 | Generalized Robertson–Walker Curvature: Unit Time Field, Riemann Blocks, and Ricci Tensor |
| `EinsteinTensor` | 44 | Einstein Tensor and Friedmann Curvature Operators on Robertson–Walker Spacetimes |
| `Hessian` | 9 | Hessian and Torse-Forming Identities on Generalized Robertson–Walker Spacetimes |
| `PerfectFluid` | 29 | Four-Dimensional GRW Perfect-Fluid Characterization and Exponential FLRW Models |
| `Ricci` | 33 | O'Neill Ricci Tensor and Scalar Curvature of Generalized Robertson–Walker Spacetimes |
| `Spacetime` | 33 | Generalized Robertson–Walker Warped-Product Spacetimes and Sectional Curvature |
| `WarpedProduct` | 18 | Lorentzian Metrics and Semi-Riemannian Warped Products |

### Concircular Vector Fields, Conformality, and Structural Curvature Identities

`PaperLib.Geometry.RobertsonWalker.Concircular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/Concircular.lean) · 38 public theorems · 6 definitions · 713 lines

Flags: 2 formalization caveats

Building on `PaperLib.Geometry.RobertsonWalker.Spacetime`, this module develops Fialkow's concircular vector fields ($\nabla_u v = \mu u$) on smooth pseudo-Riemannian manifolds, proving automatic uniqueness and $C^\infty$ smoothness of the concircular factor $\mu$, Lie-derivative conformality ($\mathcal{L}_v g = 2\mu g$), closedness of the metric-dual $1$-form, and the full system of structural differential, geodesic, Weingarten, and mixed sectional-curvature equations for timelike concircular vector fields.

**Main declarations**

- `TauCeti.Manifold.IsConcircularVectorField`, `TauCeti.Manifold.IsTimelikeConcircularVectorField`, `TauCeti.Manifold.AdmitsTimelikeConcircularVectorField`, `TauCeti.Manifold.concircularFactor_unique`, `TauCeti.Manifold.contMDiff_concircularFactor`, `TauCeti.Manifold.isTimelikeConcircularVectorField_grwCanonicalField`.
- `TauCeti.Manifold.mlieDerivMetric`, `TauCeti.Manifold.mlieDerivMetric_eq_two_mul_of_isConcircularVectorField`, `TauCeti.Manifold.exteriorDerivDualForm_eq_zero`.
- `TauCeti.Manifold.timelikeSpeed`, `TauCeti.Manifold.unitTimelikeDir`, `TauCeti.Manifold.curvatureOperator_concircular`, `TauCeti.Manifold.mvfderiv_concircularFactor_eq_zero_of_ortho`, `TauCeti.Manifold.sharp_mvfderiv_concircularFactor`, `TauCeti.Manifold.mvfderiv_timelikeSpeed`, `TauCeti.Manifold.leviCivitaConnection_unitTimelikeDir`, `TauCeti.Manifold.leviCivitaConnection_unitTimelikeDir_self`, `TauCeti.Manifold.timelikeSpeed_sq_mul_pseudoSectionalCurvature`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Concircular (Concircular Vector Fields, Conformality, and Structural Curvature Identities). (15 declarations; Yano 1940; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Concircular (Concircular Vector Fields, Conformality, and Structural Curvature Identities). (15 declarations; Yano 1940; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Concircular (Concircular Vector Fields, Conformality, and Structural Curvature Identities). (8 declarations; Yano 1940; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995)

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Yano 1940](https://doi.org/10.3792/pia/1195579139), *Concircular geometry I. Concircular transformations*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*


### Generalized Robertson–Walker Curvature: Unit Time Field, Riemann Blocks, and Ricci Tensor

`PaperLib.Geometry.RobertsonWalker.Curvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/Curvature.lean) · 9 public theorems · 4 definitions · 651 lines

O'Neill's warped-product curvature calculus on generalized Robertson–Walker (GRW) spacetimes $U \times_f F$ with metric $\bar{g} = -\pi_U^*(dt^2) + f(t)^2 \pi_F^*(g_F)$: unit timelike field properties, all four $(1, 3)$ Riemann curvature blocks, and the full Ricci tensor formula, reusing the vertical Levi-Civita connection and scalar curvature formulas from `PaperLib.Geometry.RobertsonWalker.EinsteinTensor`.

**Public declarations** (extracted from source; the module docstring lists none)

`grwWarpedMetric_grwUnitTimeField_eq_mvfderiv_negTime`, `divVec_grwUnitTimeField`, `grwUnitTimeField_torseForming_of_timeDeriv_eq`, `grwUnitTimeField_torseForming_iff`, `curvatureTensor_grwWarpedMetric_vert_horiz_horiz`, `curvatureTensor_grwWarpedMetric_vert_vert_horiz`, `curvatureTensor_grwWarpedMetric_horiz_vert_vert`, `curvatureTensor_grwWarpedMetric_vert_vert_vert`, `ricciTensor_grwWarpedMetric`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Curvature (Generalized Robertson–Walker Curvature: Unit Time Field, Riemann Blocks, and Ricci Tensor). (9 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*; [Sánchez 1998](https://doi.org/10.1023/a:1026664209847), *On the Geometry of Generalized Robertson-Walker Spacetimes: Geodesics*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*


### Einstein Tensor and Friedmann Curvature Operators on Robertson–Walker Spacetimes

`PaperLib.Geometry.RobertsonWalker.EinsteinTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/EinsteinTensor.lean) · 44 public theorems · 5 definitions · 1,131 lines

Covariant Einstein tensor and index-raised Einstein operator on smooth semi-Riemannian manifolds, metric-negation laws, O'Neill's vertical Levi-Civita connection formula on semi-Riemannian warped products, full Ricci/scalar/Einstein curvature of generalized Robertson–Walker spacetimes under both $(-, +, \dots, +)$ and $(+, -, \dots, -)$ signatures, and the closed $S^3$ specialization.

**Main declarations**

- `RobertsonWalker.einsteinTensor`, `RobertsonWalker.einsteinOp`, `RobertsonWalker.apply_einsteinOp_eq_einsteinTensor`, `RobertsonWalker.einsteinTensor_comm`, `RobertsonWalker.apply_einsteinOp_comm`, `RobertsonWalker.trace_einsteinOp`, `RobertsonWalker.leviCivitaConnection_negNondegenerateMetric`, `RobertsonWalker.ricciOp_negNondegenerateMetric`, `RobertsonWalker.scalarCurvature_negNondegenerateMetric`, `RobertsonWalker.einsteinTensor_negNondegenerateMetric`, `RobertsonWalker.einsteinOp_negNondegenerateMetric`.
- `RobertsonWalker.leviCivitaConnection_warpedNondegenerateMetric_vertical`, `RobertsonWalker.leviCivitaConnection_grwWarpedMetric_vertical`, `RobertsonWalker.flrwPlusMinusMetric`, `RobertsonWalker.ricciTensor_grwWarpedMetric_unitTime_self`, `RobertsonWalker.ricciTensor_grwWarpedMetric_unitTime_vertical`, `RobertsonWalker.ricciTensor_grwWarpedMetric_vertical`, `RobertsonWalker.ricciTensor_grwWarpedMetric_vertical_of_riemannianBundle`, `RobertsonWalker.scalarCurvature_grwWarpedMetric`, `RobertsonWalker.scalarCurvature_flrwPlusMinusMetric`, `RobertsonWalker.einsteinOp_grwWarpedMetric_unitTime`, `RobertsonWalker.einsteinOp_grwWarpedMetric_vertical`, `RobertsonWalker.einsteinOp_flrwPlusMinusMetric_unitTime`, `RobertsonWalker.einsteinOp_flrwPlusMinusMetric_vertical`.
- `RobertsonWalker.einsteinOp_flrwPlusMinusMetric_sphere3_unitTime`, `RobertsonWalker.einsteinOp_flrwPlusMinusMetric_sphere3_vertical`, `RobertsonWalker.einsteinTensor_flrwPlusMinusMetric_sphere3_unitTime_vertical`, `RobertsonWalker.exists_closedDeSitter_flrwPlusMinusMetric_einsteinOp`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.EinsteinTensor (Einstein Tensor and Friedmann Curvature Operators on Robertson–Walker Spacetimes). (15 declarations; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995; Bishop & O'Neill 1969)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.EinsteinTensor (Einstein Tensor and Friedmann Curvature Operators on Robertson–Walker Spacetimes). (15 declarations; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995; Bishop & O'Neill 1969)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.EinsteinTensor (Einstein Tensor and Friedmann Curvature Operators on Robertson–Walker Spacetimes). (14 declarations; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995; Bishop & O'Neill 1969)

**Sources**: [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Choquet-Bruhat 2009](https://doi.org/10.1093/acprof:oso/9780199230723.001.0001), *General Relativity and the Einstein Equations*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*


### Hessian and Torse-Forming Identities on Generalized Robertson–Walker Spacetimes

`PaperLib.Geometry.RobertsonWalker.Hessian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/Hessian.lean) · 9 public theorems · 0 definitions · 412 lines

This module complements `PaperLib.Geometry.RobertsonWalker.Spacetime` and `PaperLib.Geometry.RobertsonWalker.Ricci` with reusable formulas for the canonical generalized Robertson–Walker (`GRW`) Lorentzian warped-product metric `grwWarpedMetric U f hf hf_pos gF` on `U × F`:

- `grwWarpedMetric_grwUnitTimeField_apply`: metric pairing with the unit timelike field `grwUnitTimeField U F` ($\partial_t$).
- `leviCivitaConnection_grwUnitTimeField_torseForming`: index-free torse-forming identity $\nabla_u \partial_t = (f'/f)\,(u + \bar{g}(u, \partial_t)\,\partial_t)$.
- `ricciTensor_grwUnitTimeField_apply`: Ricci-eigenvector identity $\overline{\mathrm{Ric}}(u, \partial_t) = (\dim F)(f''/f)\,\bar{g}(u, \partial_t)$.
- `timeDeriv_div_add_sq`: Riccati identity $(f'/f)' + (f'/f)^2 = f''/f$ for `timeDeriv`.
- `hessian_grwWarpedMetric_time_time`, `hessian_grwWarpedMetric_time_vertical`, `hessian_grwWarpedMetric_vertical_vertical`, and `hessian_grwWarpedMetric_const_one_snd`: time-time, time-vertical, vertical-vertical, and unwarped-product Hessian decompositions of a smooth scalar field $\varphi : U \times F \to \mathbb{R}$.
- Concrete evaluation witnesses on 4-dimensional flat de Sitter spacetime `flatDeSitterMetric 3 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`grwWarpedMetric_grwUnitTimeField_apply`, `leviCivitaConnection_grwUnitTimeField_torseForming`, `ricciTensor_grwUnitTimeField_apply`, `timeDeriv_div_add_sq`, `hessian_grwWarpedMetric_time_time`, `hessian_grwWarpedMetric_time_vertical`, `hessian_grwWarpedMetric_vertical_vertical`, `hessian_grwWarpedMetric_const_one_snd`, `hessian_flatDeSitterMetric_three_one_time_sq`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Hessian (Hessian and Torse-Forming Identities on Generalized Robertson–Walker Spacetimes). (9 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*; [Sánchez 1998](https://doi.org/10.1023/a:1026664209847), *On the Geometry of Generalized Robertson-Walker Spacetimes: Geodesics*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*


### Four-Dimensional GRW Perfect-Fluid Characterization and Exponential FLRW Models

`PaperLib.Geometry.RobertsonWalker.PerfectFluid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/PerfectFluid.lean) · 29 public theorems · 5 definitions · 716 lines

Characterization of four-dimensional generalized Robertson–Walker (GRW) spacetimes $U \times_f F$ whose Ricci tensor has the perfect-fluid form $\mathrm{Ric}_{\bar{g}} = A\,\bar{g} + B\,\eta \otimes \eta$ along the unit timelike field $\partial_t$ ($\eta = \bar{g}(\cdot, \partial_t)$): on a connected three-dimensional Riemannian fiber $(F, g_F)$, the perfect-fluid Ricci condition holds if and only if $(F, g_F)$ is Einstein, which in dimension $3$ holds if and only if $(F, g_F)$ has constant sectional curvature (making $U \times_f F$ a classical Robertson–Walker spacetime).

**Main declarations**

- `RobertsonWalker.grwWarpedMetric_ricciTensor_perfectFluid_of_ricciTensor_fiber`, `RobertsonWalker.grwWarpedMetric_perfectFluidRicci_iff_fiber_einstein`, `RobertsonWalker.fiber_einstein_iff_hasConstantSectionalCurvature_dim_three`, `RobertsonWalker.grwWarpedMetric_perfectFluidRicci_iff_hasConstantSectionalCurvature`.
- `RobertsonWalker.expScale`, `RobertsonWalker.contMDiff_expScale`, `RobertsonWalker.expScale_pos`, `RobertsonWalker.timeDeriv_expScale`.
- `RobertsonWalker.expFlatRWMetric`, `RobertsonWalker.expFlatRWUnitField`, `RobertsonWalker.isLorentzianMetric_expFlatRWMetric`, `RobertsonWalker.expFlatRWMetric_unitField_self`, `RobertsonWalker.expFlatRWUnitField_torseForming`, `RobertsonWalker.divVec_expFlatRWUnitField`, `RobertsonWalker.ricciTensor_expFlatRWMetric`, `RobertsonWalker.scalarCurvature_expFlatRWMetric`.
- `RobertsonWalker.expSphereRWMetric`, `RobertsonWalker.expSphereRWUnitField`, `RobertsonWalker.isLorentzianMetric_expSphereRWMetric`, `RobertsonWalker.expSphereRWMetric_unitField_self`, `RobertsonWalker.expSphereRWUnitField_torseForming`, `RobertsonWalker.divVec_expSphereRWUnitField`, `RobertsonWalker.ricciTensor_expSphereRWMetric`, `RobertsonWalker.scalarCurvature_expSphereRWMetric`, `RobertsonWalker.not_einstein_expSphereRWMetric`, `RobertsonWalker.nonempty_expSphereRW`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.PerfectFluid (Four-Dimensional GRW Perfect-Fluid Characterization and Exponential FLRW Models). (15 declarations; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995; Bishop & O'Neill 1969)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.PerfectFluid (Four-Dimensional GRW Perfect-Fluid Characterization and Exponential FLRW Models). (14 declarations; Mantica & Molinari 2016; Alías, Romero & Sánchez 1995; Bishop & O'Neill 1969)

**Sources**: [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Choquet-Bruhat 2009](https://doi.org/10.1093/acprof:oso/9780199230723.001.0001), *General Relativity and the Einstein Equations*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*


### O'Neill Ricci Tensor and Scalar Curvature of Generalized Robertson–Walker Spacetimes

`PaperLib.Geometry.RobertsonWalker.Ricci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/Ricci.lean) · 33 public theorems · 4 definitions · 1,182 lines

Building on `PaperLib.Geometry.RobertsonWalker.Spacetime` and `PaperLib.Geometry.PseudoRiemannian.Curvature`, this module establishes the O'Neill vertical Levi-Civita connection, vertical and mixed curvature tensor blocks, horizontal/mixed/vertical/full Ricci tensor decomposition, scalar curvature, and unit-timelike divergence on generalized Robertson–Walker (GRW) warped-product spacetimes $U \times_f F$ equipped with $\bar{g} = -\pi_U^*(dt^2) + (f \circ \pi_U)^2 \pi_F^*(g_F)$, together with static-product ($f = 1$) corollaries, bridges to installed `RiemannianBundle` instances on the spatial fiber $F$, and the flat-sliced exponential de Sitter Einstein specialization on $\mathbb{R} \times \mathbb{R}^m$ (including $4$-dimensional flat-sliced de Sitter spacetime $m = 3$, $c = 1$).

**Main declarations**

- `TauCeti.Manifold.leviCivitaConnection_toNondegenerateMetric_apply_eq_of_inner_eq`, `TauCeti.Manifold.curvatureTensor_toNondegenerateMetric_eq_of_inner_eq`, `TauCeti.Manifold.ricciTensor_toNondegenerateMetric_eq_of_inner_eq`, `TauCeti.Manifold.scalarCurvature_toNondegenerateMetric_eq_of_inner_eq`, `TauCeti.Manifold.scalarCurvature_toNondegenerateMetric`.
- `TauCeti.Manifold.leviCivitaConnection_grwWarpedMetric_prodVectorField`, `TauCeti.Manifold.leviCivitaConnection_grwWarpedMetric_vertical`, `TauCeti.Manifold.curvatureTensor_grwWarpedMetric_vertical`.
- `TauCeti.Manifold.ricciTensor_grwWarpedMetric_horizontal`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric_horizontal_eq_negTimeMetric`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric_horizontal_vertical`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric_vertical_horizontal`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric_vertical`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric`, `TauCeti.Manifold.scalarCurvature_grwWarpedMetric`, `TauCeti.Manifold.divVec_grwUnitTimeField`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric_const_one`, `TauCeti.Manifold.scalarCurvature_grwWarpedMetric_const_one`, `TauCeti.Manifold.divVec_grwUnitTimeField_const_one`.
- `TauCeti.Manifold.contMDiff_exp_warping`, `TauCeti.Manifold.flatDeSitterMetric`, `TauCeti.Manifold.ricciTensor_grwWarpedMetric_exp_euclidean`, `TauCeti.Manifold.scalarCurvature_grwWarpedMetric_exp_euclidean`, `TauCeti.Manifold.divVec_grwUnitTimeField_exp_euclidean`, `TauCeti.Manifold.ricciTensor_flatDeSitterMetric`, `TauCeti.Manifold.scalarCurvature_flatDeSitterMetric`, `TauCeti.Manifold.divVec_grwUnitTimeField_flatDeSitterMetric`, `TauCeti.Manifold.ricciTensor_flatDeSitterMetric_three_one`, `TauCeti.Manifold.scalarCurvature_flatDeSitterMetric_three_one`, `TauCeti.Manifold.divVec_grwUnitTimeField_flatDeSitterMetric_three_one`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Ricci (O'Neill Ricci Tensor and Scalar Curvature of Generalized Robertson–Walker Spacetimes). (15 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Ricci (O'Neill Ricci Tensor and Scalar Curvature of Generalized Robertson–Walker Spacetimes). (15 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Ricci (O'Neill Ricci Tensor and Scalar Curvature of Generalized Robertson–Walker Spacetimes). (3 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*; [Sánchez 1998](https://doi.org/10.1023/a:1026664209847), *On the Geometry of Generalized Robertson-Walker Spacetimes: Geodesics*


### Generalized Robertson–Walker Warped-Product Spacetimes and Sectional Curvature

`PaperLib.Geometry.RobertsonWalker.Spacetime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/Spacetime.lean) · 33 public theorems · 8 definitions · 762 lines

Building on `PaperLib.Geometry.RobertsonWalker.WarpedProduct`, this module constructs generalized Robertson–Walker (GRW) warped-product metrics $\bar{g} = -\pi_U^*(dt^2) + f(t)^2 \pi_F^*(g_F)$ on `U × F`, establishes Levi-Civita curvature skew-adjointness and sectional numerator symmetry for arbitrary smooth nondegenerate metrics, and computes the Levi-Civita connection of the canonical field $v = f(t)\,\partial_t$ and the mixed timelike–spacelike sectional curvature $K(\partial_t, (0, W)) = f''(t)/f(t)$.

**Main declarations**

- `TauCeti.Manifold.contMDiff_metric_apply`, `TauCeti.Manifold.apply_curvatureOperator_self_eq_zero`, `TauCeti.Manifold.apply_curvatureOperator_self_swap`.
- `TauCeti.Manifold.realNegTimeMetric`, `TauCeti.Manifold.negTimeMetric`, `TauCeti.Manifold.grwWarpedMetric`, `TauCeti.Manifold.signature_grwWarpedMetric`, `TauCeti.Manifold.isLorentzianMetric_grwWarpedMetric`.
- `TauCeti.Manifold.grwUnitTimeField`, `TauCeti.Manifold.grwCanonicalField`, `TauCeti.Manifold.isTimelikeVectorField_grwCanonicalField`, `TauCeti.Manifold.leviCivitaConnection_grwUnitTimeField`, `TauCeti.Manifold.leviCivitaConnection_grwCanonicalField`.
- `TauCeti.Manifold.pseudoSectionalCurvature`, `TauCeti.Manifold.pseudoSectionalCurvature_grwWarpedMetric`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Spacetime (Generalized Robertson–Walker Warped-Product Spacetimes and Sectional Curvature). (15 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Spacetime (Generalized Robertson–Walker Warped-Product Spacetimes and Sectional Curvature). (15 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.Spacetime (Generalized Robertson–Walker Warped-Product Spacetimes and Sectional Curvature). (3 declarations; Bishop & O'Neill 1969; Alías, Romero & Sánchez 1995; Sánchez 1998; Mantica & Molinari 2016)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*; [Mantica & Molinari 2016](https://doi.org/10.1142/s021988781730001x), *Generalized Robertson–Walker spacetimes — A survey*; [Sánchez 1998](https://doi.org/10.1023/a:1026664209847), *On the Geometry of Generalized Robertson-Walker Spacetimes: Geodesics*


### Lorentzian Metrics and Semi-Riemannian Warped Products

`PaperLib.Geometry.RobertsonWalker.WarpedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RobertsonWalker/WarpedProduct.lean) · 18 public theorems · 4 definitions · 642 lines

This module develops smooth Lorentzian metrics (signature $(-, +, \dots, +)$), causal character, Sylvester orthogonal positive-definiteness on the complement of a timelike vector, constant and negated nondegenerate metrics, and general semi-Riemannian warped products $M_1 \times_f M_2$ together with signature additivity and their Koszul and O'Neill horizontal Levi-Civita connection formulas.

**Main declarations**

- `TauCeti.Manifold.signature_eq_of_isLocalIsometry`, `TauCeti.Manifold.IsLorentzianMetric.restrictOpen`, `TauCeti.Manifold.IsLorentzianMetric.of_isLocalIsometry`, `TauCeti.Manifold.IsLorentzianMetric.iff_of_isLocalIsometry`.
- `TauCeti.Manifold.ContMDiffNondegenerateMetric.IsTimelikeAt.ne_zero`, `TauCeti.Manifold.ContMDiffNondegenerateMetric.IsSpacelikeAt.ne_zero`, `TauCeti.Manifold.IsTimelikeVectorField`.
- `TauCeti.Manifold.signature_constNondegenerateMetric`, `TauCeti.Manifold.negNondegenerateMetric`, `TauCeti.Manifold.warpedNondegenerateMetric`, `TauCeti.Manifold.signature_warpedNondegenerateMetric`, `TauCeti.Manifold.koszul_warpedNondegenerateMetric_prodVectorField`, `TauCeti.Manifold.leviCivitaConnection_warpedNondegenerateMetric_horizontal`.
- `TauCeti.Manifold.exists_nontrivial_isLorentzianMetric`, `TauCeti.Manifold.exists_nontrivial_not_isLorentzianMetric`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.WarpedProduct (Lorentzian Metrics and Semi-Riemannian Warped Products). (15 declarations; Bishop & O'Neill 1969; Sánchez 1998; Alías, Romero & Sánchez 1995)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in RobertsonWalker.WarpedProduct (Lorentzian Metrics and Semi-Riemannian Warped Products). (3 declarations; Bishop & O'Neill 1969; Sánchez 1998; Alías, Romero & Sánchez 1995)

**Sources**: [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Sachs & Wu 1977](https://doi.org/10.1007/978-1-4612-9903-5), *General Relativity for Mathematicians*; [Bishop & O'Neill 1969](https://doi.org/10.1090/s0002-9947-1969-0251664-4), *Manifolds of Negative Curvature*; [Sánchez 1998](https://doi.org/10.1023/a:1026664209847), *On the Geometry of Generalized Robertson-Walker Spacetimes: Geodesics*; [Alías, Romero & Sánchez 1995](https://doi.org/10.1007/bf02105675), *Uniqueness of complete spacelike hypersurfaces of constant mean curvature in generalized Robertson-Walker spacetimes*


