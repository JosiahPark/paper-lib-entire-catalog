# Semi Lagrangian

Area `PaperLib.NumericalAnalysis.SemiLagrangian` of DeepMind's PaperLib: 13 modules, 860 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bilinear` | 103 | Two-Dimensional Rectangular Bilinear Interpolation and Semi-Lagrangian Diagonal Decoupling |
| `BilinearMap` | 104 | Planar $Q^1$ Bilinear Interpolation and Lagrangian Deformation Geometry |
| `Characteristic` | 66 | Backward Characteristics, Linear Transport, and Advective Semi-Lagrangian Consistency |
| `Displacement` | 66 | Implicit Diffusive Displacements and Two-Point Taylor Consistency Tools |
| `Divergence` | 82 | Multidimensional Parabolic Operators in Divergence Form and Orthogonal Covariance |
| `GridNorm` | 132 | Semi-Lagrangian Uniform Space-Time Grids, Scaled $\ell^2_{\Delta x}$ Norms, and Stencils |
| `Interpolation` | 86 | Uniform-Grid Lagrange Interpolation, Maximum Principles, and $\ell^2_{\Delta x}$ Nonexpansivity |
| `MeanShiftRemap` | 11 | Conservative Cell Mean-Shift Remapping |
| `MonotoneInterpolator` | 49 | Euclidean MPE Bridge and Monotone Quadratic-Accurate Spatial Interpolators |
| `PatankarBellman` | 21 | Modified Patankar Semi-Lagrangian Schemes, Kružkov Doubling, and Feedback Reconstruction |
| `PicardFootpoint` | 33 | Two-Step Picard Characteristic Footpoints for Multidimensional Nonlinear Advection |
| `PiolaReynolds` | 31 | Deformed Quadrilateral Piola–Gauss–Green Theorem and 2D Reynolds Transport |
| `Trigonometric` | 76 | General Stencil Lagrange and Periodic Trigonometric Cardinal Interpolation |

### Two-Dimensional Rectangular Bilinear Interpolation and Semi-Lagrangian Diagonal Decoupling

`PaperLib.NumericalAnalysis.SemiLagrangian.Bilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/Bilinear.lean) · 103 public theorems · 8 definitions · 1,484 lines

This module develops rectangular cell $\mathcal{Q}_1$ bilinear Lagrange weights and interpolators, uniform two-dimensional Cartesian grid bilinear interpolation on `ℤ × ℤ → ℝ`, exact tensor-product factorization into one-dimensional linear interpolations, $\mathcal{Q}_1$ bilinear polynomial reproduction, monotonicity, discrete minimum/maximum principles, $\ell^\infty$ nonexpansivity, $O(\Delta x^2 + \Delta y^2)$ quadratic interpolation error bounds with sharp constant $1 / 8$, exact corner-weight-$1$ and strict-$< 1$ characterizations on $[x_0, x_1] \times [y_0, y_1]$, and algebraic/variational decoupling of semi-Lagrangian self-weight fixed-point equations $q = \inf_{a \in S} (\gamma(a) q + R(a))$, including exact filtering of degenerate stagnation controls where $\gamma(a) = 1$ and $R(a) > 0$.

**Main declarations**

- **Rectangular cell bilinear weights & interpolators**: `bilinearWeight00`, `bilinearWeight10`, `bilinearWeight01`, `bilinearWeight11`, `linearCellInterp`, `bilinearCellInterp`, `bilinearWeight00_eq_div`, `bilinearWeight10_eq_div`, `bilinearWeight01_eq_div`, `bilinearWeight11_eq_div`, `bilinearWeights_sum_eq_one`, `bilinearCellInterp_const`, `bilinearCellInterp_linearComb`, `bilinearCellInterp_sub`, `bilinearWeight00_nonneg`, `bilinearWeight10_nonneg`, `bilinearWeight01_nonneg`, `bilinearWeight11_nonneg`, `bilinearWeight00_mem_Icc`, `bilinearWeight10_mem_Icc`, `bilinearWeight01_mem_Icc`, `bilinearWeight11_mem_Icc`, `bilinearCellInterp_corners`, `bilinearCellInterp_eq_linearCellInterp_y_x`, `bilinearCellInterp_eq_linearCellInterp_x_y`, `bilinearCellInterp_bilinearPoly`, `bilinearCellInterp_mono`, `bilinearCellInterp_mem_Icc`, `min_le_bilinearCellInterp`, `bilinearCellInterp_le_max`, `abs_bilinearCellInterp_sub_le`, `abs_bilinearCellInterp_sub_le_max`.
- **Corner-weight-$1$ and strict-$< 1$ characterizations**: `bilinearWeight00_eq_one_iff`, `bilinearWeight00_lt_one_iff`, `bilinearWeight10_eq_one_iff`, `bilinearWeight10_lt_one_iff`, `bilinearWeight01_eq_one_iff`, `bilinearWeight01_lt_one_iff`, `bilinearWeight11_eq_one_iff`, `bilinearWeight11_lt_one_iff`.
- **Uniform 2D Cartesian grid bilinear interpolation & quadratic error bounds**: `sampleUniformGrid2D`, `bilinearGridInterp`, `bilinearGridInterp_eq_linearGridInterp_y_x`, `bilinearGridInterp_eq_linearGridInterp_x_y`, `bilinearGridInterp_eq_bilinearCellInterp`, `bilinearGridInterp_uniformGridNode`, `bilinearGridInterp_const`, `bilinearGridInterp_linearComb`, `bilinearGridInterp_shift`, `bilinearGridInterp_bilinearPoly`, `bilinearGridInterp_mono`, `bilinearGridInterp_mem_Icc`, `abs_bilinearGridInterp_sub_le`, `continuous_bilinearGridInterp`, `abs_sub_linearCellInterp_le`, `abs_sub_bilinearCellInterp_le_add`, `abs_sub_bilinearCellInterp_le`, `abs_sub_bilinearGridInterp_le_add`, `abs_sub_bilinearGridInterp_le`.
- **Semi-Lagrangian self-weight fixed-point decoupling & corner filtering**: `le_selfWeight_iff_le_div`, `selfWeight_le_iff_div_le`, `lt_selfWeight_iff_lt_div`, `selfWeight_lt_iff_div_lt`, `eq_selfWeight_iff_eq_div`, `bilinearCellInterp_add_eq_selfWeight10`, `le_bilinearCellInterp_add_iff_le_div10`, `eq_bilinearCellInterp_add_iff_eq_div10`, `isLeast_selfWeight_iff`, `bddBelow_selfWeight_of_le_lt_one`, `eq_sInf_selfWeight_iff_of_le_lt_one`, `eq_sInf_selfWeight_iff_of_sSup_lt_one`, `eq_sInf_selfWeight_iff_of_isCompact_lt_one`, `one_sub_eq_zero_of_mem_eq_one`, `tendsto_div_one_sub_atTop`, `lt_selfWeight_of_eq_one_of_pos`, `ne_selfWeight_of_eq_one_of_pos`, `isLeast_selfWeight_iff_filter_lt_one`, `bddBelow_selfWeight_of_collar`, `eq_sInf_selfWeight_iff_of_collar`, `eq_sInf_selfWeight_iff_of_le_on_lt_one`, `eq_sInf_selfWeight_iff_of_forall_pos`, `eq_sInf_selfWeight_iff_of_isCompact`, plus concrete positive and sharpness/counterexample witnesses.

**Literature-linked results**

- *theorem, exact match* — 2D rectangular Q₁ bilinear Lagrange weights and uniform-grid interpolators, tensor-product factorization, monotonicity, discrete extremum principles, ℓ^∞ nonexpansivity, and O(Δx² + Δy²) error bounds. (103 declarations; Falcone & Ferretti 2013; Sonnendrücker, Roche, Bertrand & Ghizzo 1999)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Sonnendrücker, Roche, Bertrand & Ghizzo 1999](https://doi.org/10.1006/jcph.1998.6148), *The Semi-Lagrangian Method for the Numerical Resolution of the Vlasov Equation*


### Planar $Q^1$ Bilinear Interpolation and Lagrangian Deformation Geometry

`PaperLib.NumericalAnalysis.SemiLagrangian.BilinearMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/BilinearMap.lean) · 104 public theorems · 11 definitions · 1,439 lines

This module develops reusable two-dimensional $Q^1$ bilinear function theory, nodal corner interpolation, and bilinear Lagrangian cell-deformation geometry on `ℝ × ℝ`:

1. **Axis-aligned planar rectangles (`rectSet`)**: measurability, compactness, closedness, convexity, corner membership, finiteness of Lebesgue measure, and exact area formulas.
2. **Planar bilinear functions (`IsBilinearFunction`)**: algebraic closure, $C^\infty$ smoothness, exact partial derivatives, affineness along horizontal and vertical lines, and the sharp four-corner convex-hull extremum principle on `rectSet`.
3. **Nodal $Q^1$ corner interpolation (`q1CornerInterp`)**: bilinearity, exact corner evaluations, existence and uniqueness on `ℝ × ℝ`, exact reproduction of bilinear functions, affine edge traces, conforming inter-element continuity across shared vertical and horizontal edges, and the anisotropic $O((x_R - x_L)^2 + (y_T - y_B)^2)$ error bound with constant $1/8$ for $C^2$ functions.
4. **Bilinear Lagrangian deformation maps (`bilinearDeformMap`, `bilinearJacobianDet`)**: explicit Fréchet derivative (`bilinearDeformFDeriv`) and determinant identity, bilinearity of the Jacobian determinant (`isBilinearFunction_bilinearJacobianDet`), leading-order backward divergence expansion, deformed corner signed triangle areas (`planarCross`, `quadCornerAreaLB`, `quadCornerAreaRB`, `quadCornerAreaLT`, `quadCornerAreaRT`) and their equivalence with pointwise Jacobian positivity on `rectSet`, small-step Lipschitz global injectivity, exact image-volume integral identity, measurable-subset volume positivity, and non-degeneracy / mesh-folding sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.rectSet`, `NumericalAnalysis.measurableSet_rectSet`, `NumericalAnalysis.isCompact_rectSet`, `NumericalAnalysis.convex_rectSet`, `NumericalAnalysis.volume_rectSet_ne_top`, `NumericalAnalysis.volume_real_rectSet`, `NumericalAnalysis.volume_real_rectSet_pos`.
- `NumericalAnalysis.IsBilinearFunction`, `NumericalAnalysis.isBilinearFunction_iff`, `NumericalAnalysis.IsBilinearFunction.contDiff`, `NumericalAnalysis.IsBilinearFunction.min_corners_le`, `NumericalAnalysis.IsBilinearFunction.le_max_corners`.
- `NumericalAnalysis.q1CornerInterp`, `NumericalAnalysis.isBilinearFunction_q1CornerInterp`, `NumericalAnalysis.IsBilinearFunction.eq_of_eq_on_corners`, `NumericalAnalysis.existsUnique_isBilinearFunction_corners`, `NumericalAnalysis.IsBilinearFunction.q1CornerInterp_eq`, `NumericalAnalysis.q1CornerInterp_shared_vertical_edge`, `NumericalAnalysis.q1CornerInterp_shared_horizontal_edge`, `NumericalAnalysis.abs_sub_q1CornerInterp_le`.
- `NumericalAnalysis.bilinearDeformMap`, `NumericalAnalysis.bilinearDeformFDeriv`, `NumericalAnalysis.bilinearJacobianDet`, `NumericalAnalysis.hasFDerivAt_bilinearDeformMap`, `NumericalAnalysis.det_bilinearDeformFDeriv`, `NumericalAnalysis.det_fderiv_bilinearDeformMap`, `NumericalAnalysis.isBilinearFunction_bilinearJacobianDet`, `NumericalAnalysis.bilinearJacobianDet_neg_eq`.
- `NumericalAnalysis.planarCross`, `NumericalAnalysis.quadCornerAreaLB`, `NumericalAnalysis.quadCornerAreaRB`, `NumericalAnalysis.quadCornerAreaLT`, `NumericalAnalysis.quadCornerAreaRT`, `NumericalAnalysis.two_mul_quadCornerAreaLB_bilinearDeformMap`, `NumericalAnalysis.two_mul_quadCornerAreaRB_bilinearDeformMap`, `NumericalAnalysis.two_mul_quadCornerAreaLT_bilinearDeformMap`, `NumericalAnalysis.two_mul_quadCornerAreaRT_bilinearDeformMap`, `NumericalAnalysis.quadCornerAreas_pos_iff_forall_rectSet_bilinearJacobianDet_pos`.
- `NumericalAnalysis.injOn_bilinearDeformMap_of_lipschitzOnWith`, `NumericalAnalysis.volume_real_image_bilinearDeformMap_eq_integral`, `NumericalAnalysis.volume_real_image_bilinearDeformMap_pos`, `NumericalAnalysis.exists_positive_bilinearDeformMap_witness`, `NumericalAnalysis.exists_three_corners_pos_fourth_neg_witness`, `NumericalAnalysis.exists_folding_zero_volume_bilinearDeformMap_witness`.

**Literature-linked results**

- *theorem, exact match* — Planar axis-aligned rectangles, Q₁ bilinear functions, four-corner convex-hull extremum principle, Jacobian/folding witnesses, and bilinear Lagrangian cell-deformation geometry. (104 declarations; Falcone & Ferretti 2013; Crouseilles, Mehrenberger & Sonnendrücker 2009; Brenner & Scott 2007)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Crouseilles, Mehrenberger & Sonnendrücker 2009](https://doi.org/10.1016/j.jcp.2009.11.007), *Conservative semi-Lagrangian schemes for Vlasov equations*


### Backward Characteristics, Linear Transport, and Advective Semi-Lagrangian Consistency

`PaperLib.NumericalAnalysis.SemiLagrangian.Characteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/Characteristic.lean) · 66 public theorems · 14 definitions · 971 lines

This module develops the continuous method of characteristics for 1D linear transport equations, bridges autonomous globally Lipschitz characteristic flows to `ODE.globalSolution`, proves constancy along characteristics on convex time sets via the multivariable chain rule, and establishes one-step characteristic-foot bounds (explicit Euler, explicit RK2 midpoint, and implicit midpoint) together with advective semi-Lagrangian local truncation consistency estimates and sharpness witnesses for the foot-error exponent.

**Main declarations**

- **Linear transport & characteristic flows**: `IsLinearTransportOn`, `IsLinearTransportSolution`, `IsCharacteristicCurveOn`, `IsCharacteristicCurve`, `abs_characteristicCurveOn_sub_le`, `eq_of_isCharacteristicCurveOn`, `isCharacteristicCurveOn_comp`.
- **TauCeti autonomous ODE bridge**: `autonomousCharFlow`, `autonomousCharFlow_self`, `hasDerivAt_autonomousCharFlow`, `isCharacteristicCurve_autonomousCharFlow`, `autonomousCharFlow_eq`, `autonomousCharFlow_comp`, `abs_autonomousCharFlow_sub_le`.
- **Chain rule & constancy along characteristics**: `hasDerivAt_comp_prod_of_differentiableAt`, `hasDerivAt_along_characteristic`, `deriv_along_characteristic_eq_zero`, `transport_eq_along_characteristic`, `transport_eq_backward_step`, `transport_eq_init_along_characteristic`, `transport_unique_on`, plus travelling-wave positive and discontinuous negative witnesses.
- **Discrete characteristic feet & trajectory bounds**: `exactCharacteristicFoot`, `approxCharacteristicFoot`, `eulerTrajectoryApprox`, `rk2TrajectoryApprox`, `implicitMidpointMap`, `IsConsistentTrajectoryApprox`, `IsOrderRCharacteristicFoot`, `isOrderRCharacteristicFoot_euler_of_trajectory_bound`, `isOrderRCharacteristicFoot_euler`, `isOrderRCharacteristicFoot_rk2`, `contractingWith_implicitMidpointMap`, `existsUnique_isFixedPt_implicitMidpointMap`, `abs_sub_characteristic_of_isFixedPt_implicitMidpointMap`.
- **Advective semi-Lagrangian consistency & sharpness**: `advectiveSLUpdate`, `advectiveSLConsistencyError`, `advectiveSLOneStepError_le`, `advectiveSLConsistencyError_le_of_orderR`, `advectiveSLConsistencyError_le_of_consistentTrajectory`, `sharpness_consistentTrajectory_eq_pow`, `sharpness_consistentTrajectory_order_one_witness`.

**Literature-linked results**

- *theorem, exact match* — 1D linear transport backward characteristics, invariance along globally Lipschitz ODE flows, Euler/RK2/implicit-midpoint footpoint bounds, and advective semi-Lagrangian local truncation consistency. (66 declarations; Falcone & Ferretti 2013; Sonnendrücker, Roche, Bertrand & Ghizzo 1999)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Sonnendrücker, Roche, Bertrand & Ghizzo 1999](https://doi.org/10.1006/jcph.1998.6148), *The Semi-Lagrangian Method for the Numerical Resolution of the Vlasov Equation*


### Implicit Diffusive Displacements and Two-Point Taylor Consistency Tools

`PaperLib.NumericalAnalysis.SemiLagrangian.Displacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/Displacement.lean) · 66 public theorems · 8 definitions · 1,254 lines

This module develops the one-dimensional fixed-point, continuity, bisection, and Taylor-expansion toolkit for implicit diffusive displacements $\delta^\pm = \sqrt{2 \Delta t \, \nu(x \pm \delta^\pm)}$ in semi-Lagrangian discretizations of divergence-form parabolic equations.

**Main declarations**

- `TauCeti.taylorWithinEval_univ_three`: exact cubic Taylor polynomial formula on `Set.univ` expressed using `deriv` and `iteratedDeriv`.
- `NumericalAnalysis.weightedTwoPointCombination`, `NumericalAnalysis.weightedTwoPointTaylor3`, `NumericalAnalysis.weightedTwoPointTaylor3_eq`, `NumericalAnalysis.abs_weightedTwoPointCombination_sub_weightedTwoPointTaylor3_le`, `NumericalAnalysis.abs_weightedTwoPointCombination_sub_taylor_le`, `NumericalAnalysis.abs_weightedTwoPointCombination_sub_weightedTwoPointTaylor3_le_of_abs_le`: weighted two-point combination, its cubic Taylor approximation, exact moment splitting, and $O(\delta^4)$ remainder bounds.
- `NumericalAnalysis.abs_sub_quadraticTaylor_le`, `NumericalAnalysis.abs_two_mul_dt_sub_quadratic_le`, `NumericalAnalysis.abs_sq_sub_quadratic_of_isFixedPt`: quadratic Taylor remainder bounds for the diffusivity coefficient and squared implicit displacements.
- `NumericalAnalysis.half_sub_eq_sq_sub_sq_div`, `NumericalAnalysis.half_cube_sub_cube_eq`, `NumericalAnalysis.pow_four_le_four_mul_sq_of_sq_le`: algebraic cancellation and quartic scaling helpers for semi-Lagrangian consistency analysis.
- `NumericalAnalysis.diffusiveDisplacementOp`, `NumericalAnalysis.diffusiveDisplacementOpPlus`, `NumericalAnalysis.diffusiveDisplacementOpMinus`, `NumericalAnalysis.diffusiveDisplacementOp_nonneg`, `NumericalAnalysis.sq_eq_of_isFixedPt_diffusiveDisplacementOp`, `NumericalAnalysis.isFixedPt_diffusiveDisplacementOp_iff`: the diffusive displacement fixed-point operator, signed specializations, nonnegativity, and squared fixed-point characterization.
- `NumericalAnalysis.hasDerivAt_diffusiveDisplacementOp`, `NumericalAnalysis.abs_deriv_diffusiveDisplacementOp_le`, `NumericalAnalysis.abs_diffusiveDisplacementOp_sub_le`, `NumericalAnalysis.abs_deriv_diffusiveDisplacementOp_le_literal_of_le_one`, `NumericalAnalysis.abs_diffusiveDisplacementOp_sub_le_literal_of_le_one`, `NumericalAnalysis.deriv_diffusiveDisplacementOp_counterexample_four_add_sin`: chain-rule derivative, sharp Lipschitz constant $\sqrt{\Delta t / 2} \, |s| M_\nu / \sqrt{\nu_{\min}}$, literal bound under $\nu_{\min} \le 1$, and concrete counterexample when $\nu_{\min} > 1$.
- `NumericalAnalysis.contractingWith_diffusiveDisplacementOp`, `NumericalAnalysis.existsUnique_isFixedPt_diffusiveDisplacementOp`, `NumericalAnalysis.existsUnique_isFixedPt_diffusiveDisplacementOp_mem_Icc`, `NumericalAnalysis.abs_iterate_sub_le_of_isFixedPt`, `NumericalAnalysis.abs_iterate_diffusiveDisplacementOp_zero_sub_le_of_isFixedPt`, `NumericalAnalysis.abs_iterate_diffusiveDisplacementOp_fixedPoint_sub_le`: Banach contraction existence/uniqueness on `ℝ`, geometric fixed-point iteration error, and the $O(\Delta t^{(k+1)/2})$ estimate from $\delta_0 = \sqrt{2 \Delta t \, \nu(x)}$.
- `NumericalAnalysis.exists_mem_Icc_isFixedPt_diffusiveDisplacementOp`, `NumericalAnalysis.exists_mem_Icc_isFixedPt_and_sq_eq_diffusiveDisplacementOp`, `NumericalAnalysis.bisectionInterval`, `NumericalAnalysis.bisectionMidpoint`, `NumericalAnalysis.bisectionInterval_length`, `NumericalAnalysis.exists_isFixedPt_mem_bisectionInterval`, `NumericalAnalysis.abs_sub_bisectionMidpoint_le`: non-contractive intermediate-value existence and unconditional recursive bisection convergence on `[0, √(2 Δt ν_max)]`.
- `NumericalAnalysis.abs_sub_implicitDisplacement_le`, `NumericalAnalysis.abs_half_sub_implicitDisplacement_sub_deriv_le`, `NumericalAnalysis.abs_quarter_sq_add_sq_sub_le`, `NumericalAnalysis.abs_twelfth_cube_sub_cube_le`, `NumericalAnalysis.abs_twoPointAverage_sub_divDiff_le`, `NumericalAnalysis.abs_twoPointAverage_approx_sub_divDiff_le`: $\nu_{\min}$-free first-order parabolic consistency bounds for exact and perturbed implicit diffusive displacements.
- `NumericalAnalysis.IsImplicitDiffusiveDisplacement`, `NumericalAnalysis.isImplicitDiffusiveDisplacement_iff`, `NumericalAnalysis.isImplicitDiffusiveDisplacement_iff_isFixedPt`: implicit displacement predicate with totalized-square-root guards and positive/negative separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Implicit diffusive displacements δ± = √(2Δt ν(x ± δ±)), fixed-point/bisection existence and continuity, and cubic two-point Taylor consistency expansions for divergence-form parabolic semi-Lagrangian schemes. (66 declarations; Falcone & Ferretti 2013)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Multidimensional Parabolic Operators in Divergence Form and Orthogonal Covariance

`PaperLib.NumericalAnalysis.SemiLagrangian.Divergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/Divergence.lean) · 82 public theorems · 19 definitions · 1,112 lines

This module develops coordinate partial derivatives, trace-form and divergence-form parabolic differential operators, regularized classical solution predicates, diffusivity-tensor classifications, drift–diffusion equivalence, directional averaging for diagonal diffusivities, orthogonal coordinate covariance, and pointwise spectral diagonalization on `EuclideanSpace ℝ (Fin d)` (`d : ℕ`).

**Main declarations**

- `TauCeti.PDE.coordPartial`, `TauCeti.PDE.coordSecondPartial`, `TauCeti.PDE.coordPartial_eq_inner_gradient`: first- and second-order coordinate partial derivatives along `EuclideanSpace.basisFun (Fin d) ℝ`.
- `TauCeti.PDE.traceParabolicOp`, `TauCeti.PDE.divParabolicFlux`, `TauCeti.PDE.divParabolicOp`, `TauCeti.PDE.divParabolicOp_eq_sum`, `TauCeti.PDE.nonlinearDivParabolicFlux`, `TauCeti.PDE.nonlinearDivParabolicOp`, `TauCeti.PDE.nonlinearDivParabolicOp_const_state`: trace-form, linear divergence-form, and quasilinear divergence-form parabolic operators.
- `TauCeti.PDE.IsTraceParabolicOn`, `TauCeti.PDE.IsDivParabolicOn`, `TauCeti.PDE.IsNonconsAdvDiffOn`, `TauCeti.PDE.IsConsAdvDiffOn`, `TauCeti.PDE.IsNonlinearDivParabolicOn`: classical solution predicates on $I \times \Omega$ enforcing pointwise temporal differentiability, spatial $C^2$ regularity, and (for divergence forms) flux differentiability alongside the pointwise PDE identity.
- `TauCeti.PDE.IsDiagonalDiffusivity`, `TauCeti.PDE.IsIsotropicDiffusivity`, `TauCeti.PDE.IsSymmPosSemidefDiffusivity`: diffusivity-tensor predicates on $I \times \Omega$.
- `TauCeti.PDE.diffusivityDriftVector`, `TauCeti.PDE.effectiveAdvectionVelocity`, `TauCeti.PDE.divParabolicOp_eq_inner_drift_add_traceParabolicOp`, `TauCeti.PDE.isConsAdvDiffOn_iff_isNonconsAdvDiffOn_effectiveAdvectionVelocity`: drift vector $b_j = \sum_i \partial_{x_i} A_{i,j}$, effective advection velocity $f - b$, and equivalence between conservative and nonconservative advection–diffusion formulations.
- `TauCeti.PDE.divParabolicOp_of_isDiagonalDiffusivity`, `TauCeti.PDE.divParabolicOp_diagonal_eq_average`, `TauCeti.PDE.add_mul_divParabolicOp_diagonal_eq_average`: diagonal collapse and $d$-dimensional directional averaging with $d$-scaled diffusivities.
- `TauCeti.PDE.pointwiseDiv_conj_linearIsometryEquiv`, `TauCeti.PDE.divParabolicOp_orthogonal_covariance`, `TauCeti.PDE.exists_unitaryGroup_diagonalize_isSymm`, `TauCeti.PDE.exists_unitaryGroup_diagonalize_posSemidef`: orthogonal invariance of pointwise divergence, coordinate covariance of $\mathrm{div}(A \nabla u)$ under any $\Theta \in \mathrm{O}(d)$, and pointwise spectral diagonalization for symmetric and positive semidefinite diffusivities.
- `TauCeti.PDE.planarQuadraticHeatSol`, `TauCeti.PDE.planarIndicatorOrigin`: smooth planar ($d=2$) positive solution witnesses, discontinuous negative witnesses rejecting totalized-derivative false positives for `IsTraceParabolicOn`, `IsDivParabolicOn`, and `IsNonconsAdvDiffOn`, and concrete negative diffusivity-tensor witnesses for `IsDiagonalDiffusivity`, `IsIsotropicDiffusivity`, and `IsSymmPosSemidefDiffusivity`.

**Literature-linked results**

- *theorem, exact match* — Coordinate partial derivatives, trace-form and divergence-form parabolic operators, diffusivity-tensor classifications, drift–diffusion equivalence, orthogonal coordinate covariance, and pointwise spectral diagonalization. (82 declarations; Gilbarg & Trudinger 2001; Falcone & Ferretti 2013)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Semi-Lagrangian Uniform Space-Time Grids, Scaled $\ell^2_{\Delta x}$ Norms, and Stencils

`PaperLib.NumericalAnalysis.SemiLagrangian.GridNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/GridNorm.lean) · 132 public theorems · 23 definitions · 949 lines

This module develops foundational infrastructure for one-dimensional uniform space-time grids, dimensionless advection–diffusion parameters, scaled discrete $\ell^2_{\Delta x}$ norms on both finite periodic grids (`Fin N → ℝ`) and infinite grids (`ℤ → ℝ`), discrete operator stability and monotonicity predicates, standard centered finite-difference stencils, the two-level $\theta$-method, and discrete periodic flux conservation.

**Main declarations**

- **Uniform grids & dimensionless parameters**: `uniformGridNode`, `uniformTimeNode`, `sampleUniformGrid`, `IsAdmissibleTimeStepIndex`, `gridCellIndex`, `gridLocalCoord`, `gridLocalCoord_mem_Ico`, `uniformGridNode_add_localCoord`, `gridCellIndex_add_intCast_mul`, `gridLocalCoord_add_intCast_mul`, `courantNumber`, `parabolicStabilityParam`, `pecletNumber`, `meshPecletNumber`, `abs_courantNumber_div_two_mul_parabolicStabilityParam`, `abs_courantNumber_div_four_mul_parabolicStabilityParam`.
- **Scaled discrete $\ell^2_{\Delta x}$ norms**: `periodicGridL2NormSq`, `periodicGridL2Norm`, `gridL2NormSq`, `gridL2Norm`, `summable_sq_add`, `summable_sq_smul`, `summable_sq_shift`, `gridL2NormSq_shift`, `gridL2Norm_shift`, `periodicGridL2Norm_nonneg`, `sq_periodicGridL2Norm`, `periodicGridL2Norm_eq_sqrt_mul`, `periodicGridL2Norm_smul`, `periodicGridL2Norm_add_le`, `periodicGridL2Norm_convexComb_le`, `gridL2Norm_nonneg`, `sq_gridL2Norm`, `gridL2Norm_eq_sqrt_mul`, `gridL2Norm_smul`, `gridL2Norm_add_le`, `gridL2Norm_convexComb_le`.
- **Operator stability & monotonicity**: `IsPeriodicL2NonExpansive`, `IsPeriodicL2Isometry`, `IsPeriodicL2QuasiNonExpansive`, `IsMonotoneGridOperator`, `isPeriodicL2NonExpansive_convexComb`, `isPeriodicL2QuasiNonExpansive_convexComb`, `isMonotoneGridOperator_convexComb`, `isPeriodicL2NonExpansive_iterate`, `isPeriodicL2Isometry_iterate`, `periodicGridL2Norm_iterate_le_pow_of_isPeriodicL2QuasiNonExpansive`, `periodicGridL2Norm_iterate_le_exp_of_isPeriodicL2QuasiNonExpansive`, `isMonotoneGridOperator_iterate`, plus `[Nontrivial]` positive and negative witnesses.
- **Finite-difference stencils, $\theta$-method & periodic flux conservation**: `centeredAdvectionDiff4`, `centeredDiffusionDiff2`, `thetaMethodResidual`, `IsSecondOrderThetaWeight`, `explicitCenterWeight`, `centeredAdvectionDiff4_poly4_exact`, `centeredAdvectionDiff4_poly3_exact`, `centeredDiffusionDiff2_cubic_eq`, `centeredDiffusionDiff2_quadratic_eq`, `centeredDiffusionDiff2_add_succ`, `isSecondOrderThetaWeight_iff_eq_half`, `explicitCenterWeight_nonneg_iff`, `sum_periodicFluxDiff_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — 1D uniform space-time grids, dimensionless advection–diffusion parameters, scaled periodic/infinite ℓ²_{Δx} norms, stability and monotonicity predicates, centered stencils, two-level θ-method, and periodic flux conservation. (132 declarations; LeVeque 2007; Falcone & Ferretti 2013; Sonnendrücker, Roche, Bertrand & Ghizzo 1999)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Sonnendrücker, Roche, Bertrand & Ghizzo 1999](https://doi.org/10.1006/jcph.1998.6148), *The Semi-Lagrangian Method for the Numerical Resolution of the Vlasov Equation*


### Uniform-Grid Lagrange Interpolation, Maximum Principles, and $\ell^2_{\Delta x}$ Nonexpansivity

`PaperLib.NumericalAnalysis.SemiLagrangian.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/Interpolation.lean) · 86 public theorems · 17 definitions · 1,475 lines

This module develops abstract structural predicates for one-dimensional uniform-grid spatial interpolation operators, constructs the piecewise linear ($\mathbb{P}_1$) and centered $4$-point cubic ($\mathbb{P}_3$) Lagrange interpolators, establishes exact polynomial reproduction and quantitative Rolle-theorem error bounds ($O(\Delta x^2)$ with constant $1/8$ for $\mathbb{P}_1$ and $O(\Delta x^4)$ with constant $3/128$ for $\mathbb{P}_3$), contrasts the monotonicity of $\mathbb{P}_1$ with the sign oscillation of $\mathbb{P}_3$, and proves discrete maximum principles, $\ell^\infty$ nonexpansivity, and unconditional $\ell^2_{\Delta x}$ nonexpansivity of constant-shift $\mathbb{P}_1$ and $\mathbb{P}_3$ interpolation on both infinite grids (`ℤ → ℝ`) and periodic grids (`Fin N → ℝ`).

**Main declarations**

- **Abstract interpolator predicates**: `IsNodalGridInterpolator`, `IsLinearGridInterpolator`, `IsConstantPreservingInterpolator`, `IsMonotoneGridInterpolator`, `IsShiftInvariantGridInterpolator`, `ReproducesPolynomialsUpToDegree`, `HasInterpolationOrder`, together with `_def`/`_iff` APIs and positive/negative `[Nontrivial]` witnesses.
- **Piecewise linear ($\mathbb{P}_1$) interpolation**: `linearGridInterp`, `isNodalGridInterpolator_linearGridInterp`, `isLinearGridInterpolator_linearGridInterp`, `isConstantPreservingInterpolator_linearGridInterp`, `isMonotoneGridInterpolator_linearGridInterp`, `isShiftInvariantGridInterpolator_linearGridInterp`, `reproducesPolynomialsUpToDegree_linearGridInterp`, `continuous_linearGridInterp`, `abs_sub_linearGridInterp_le`, `hasInterpolationOrder_one_linearGridInterp`.
- **Centered $4$-point cubic ($\mathbb{P}_3$) Lagrange interpolation**: `cubicLagrangeWeightNeg1`, `cubicLagrangeWeight0`, `cubicLagrangeWeight1`, `cubicLagrangeWeight2`, `cubicGridInterp`, `cubicLagrangeWeights_sum_eq_one`, `isNodalGridInterpolator_cubicGridInterp`, `isLinearGridInterpolator_cubicGridInterp`, `isConstantPreservingInterpolator_cubicGridInterp`, `isShiftInvariantGridInterpolator_cubicGridInterp`, `reproducesPolynomialsUpToDegree_cubicGridInterp`, `not_isMonotoneGridInterpolator_cubicGridInterp`, `continuous_cubicGridInterp`, `abs_sub_cubicGridInterp_le`, `hasInterpolationOrder_three_cubicGridInterp`.
- **Maximum principles and $\ell^2_{\Delta x}$ nonexpansivity**: `le_interpolator_of_forall_le`, `interpolator_le_of_forall_le`, `convexComb_interpolator_mem_Icc`, `abs_interpolator_sub_le`, `convexComb_interpolator_sub_le`, `linearGridInterp_mem_Icc`, `abs_linearGridInterp_sub_le`, `summable_sq_linearGridInterp_uniformGridNode_add`, `summable_sq_linearGridInterp_uniformGridNode_sub`, `gridL2Norm_linearGridInterp_uniformGridNode_add_le`, `gridL2Norm_linearGridInterp_uniformGridNode_sub_le`, `periodicGridIndex`, `periodicGridExtend`, `periodicLinearInterpShift`, `isPeriodicL2NonExpansive_periodicLinearInterpShift`, `summable_sq_cubicGridInterp_uniformGridNode_add`, `gridL2Norm_cubicGridInterp_uniformGridNode_add_le`, `periodicCubicInterpShift`, `isPeriodicL2NonExpansive_periodicCubicInterpShift`.

**Literature-linked results**

- *theorem, exact match* — Abstract uniform-grid spatial interpolation predicates, P₁ and 4-point P₃ Lagrange interpolators, polynomial reproduction, Rolle error bounds (1/8 and 3/128), monotonicity vs. oscillation, and ℓ²_{Δx} nonexpansivity. (86 declarations; Falcone & Ferretti 2013; Sonnendrücker, Roche, Bertrand & Ghizzo 1999; LeVeque 2007)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Sonnendrücker, Roche, Bertrand & Ghizzo 1999](https://doi.org/10.1006/jcph.1998.6148), *The Semi-Lagrangian Method for the Numerical Resolution of the Vlasov Equation*


### Conservative Cell Mean-Shift Remapping

`PaperLib.NumericalAnalysis.SemiLagrangian.MeanShiftRemap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/MeanShiftRemap.lean) · 11 public theorems · 1 definitions · 239 lines

This module develops the conservative cell mean-shift remapping operator `cellMeanShiftRemap` on measurable subsets `K ⊆ ℝ × ℝ` of positive finite Lebesgue measure:

1. **Definition (`cellMeanShiftRemap`)**: shifting a candidate reconstruction `p` by the unique constant `(M - ∫_K p) / volume.real K` so that its cell integral matches a target mass `M`.
2. **Invariance and exact conservation**: constant-shift invariance (`cellMeanShiftRemap_add_const`), exact reproduction of mass-matching candidates (`cellMeanShiftRemap_of_integral_eq`), integrability on `K` (`integrableOn_cellMeanShiftRemap`), and exact mass conservation (`integral_cellMeanShiftRemap`).
3. **Accuracy transfer and minimum-discrepancy optimality**: pointwise `2 * ε₁ + ε₀` accuracy transfer (`abs_cellMeanShiftRemap_sub_le_of_mean_error`, `abs_cellMeanShiftRemap_integral_sub_le`), $L^\infty(K)$ minimum-discrepancy candidate bound (`abs_cellMeanShiftRemap_sub_self_le_of_integral_eq`), exact $L^2(K)$ Pythagorean decomposition (`integral_sq_sub_eq_add_cellMeanShiftRemap`), and $L^2(K)$ optimality (`integral_sq_cellMeanShiftRemap_sub_le`).

**Main declarations**

- `NumericalAnalysis.cellMeanShiftRemap`, `NumericalAnalysis.cellMeanShiftRemap_def`, `NumericalAnalysis.cellMeanShiftRemap_of_integral_eq`, `NumericalAnalysis.cellMeanShiftRemap_self_integral`, `NumericalAnalysis.cellMeanShiftRemap_add_const`, `NumericalAnalysis.integrableOn_cellMeanShiftRemap`, `NumericalAnalysis.integral_cellMeanShiftRemap`, `NumericalAnalysis.abs_cellMeanShiftRemap_sub_le_of_mean_error`, `NumericalAnalysis.abs_cellMeanShiftRemap_integral_sub_le`, `NumericalAnalysis.abs_cellMeanShiftRemap_sub_self_le_of_integral_eq`, `NumericalAnalysis.integral_sq_sub_eq_add_cellMeanShiftRemap`, `NumericalAnalysis.integral_sq_cellMeanShiftRemap_sub_le`.

**Literature-linked results**

- *theorem, exact match* — Conservative cell mean-shift remapping operator cellMeanShiftRemap shifting a reconstruction by (M - ∫_K p) / |K| to enforce exact cell mass conservation. (11 declarations; Crouseilles, Mehrenberger & Sonnendrücker 2009; LeVeque 2002)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Crouseilles, Mehrenberger & Sonnendrücker 2009](https://doi.org/10.1016/j.jcp.2009.11.007), *Conservative semi-Lagrangian schemes for Vlasov equations*


### Euclidean MPE Bridge and Monotone Quadratic-Accurate Spatial Interpolators

`PaperLib.NumericalAnalysis.SemiLagrangian.MonotoneInterpolator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/MonotoneInterpolator.lean) · 49 public theorems · 11 definitions · 1,076 lines

This module bridges the Modified Patankar–Euler (MPE) time-marching operator from `PaperLib.NumericalAnalysis.TimeIntegration.Patankar` onto `EuclideanSpace ℝ ι`, develops compact positively invariant subsimplex (`NumericalAnalysis.subsimplex`) and hypercube (`NumericalAnalysis.omegaBox`) domains with Euclidean norm and $O(\Delta t^2)$ local consistency bounds, and establishes monotone quadratic-accurate spatial interpolation (`NumericalAnalysis.IsMonotoneQuadraticInterpolatorOn`) together with a general barycentric convex-combination constructor and two concrete multi-dimensional realizations:

1. **Multilinear $\mathbb{Q}_1$ box interpolation** (`NumericalAnalysis.multilinearBoxInterp`) on `omegaBox ι M` built over `PaperLib.NumericalAnalysis.Interpolation.TensorHat`.
2. **Kuhn–Freudenthal simplicial $\mathbb{P}_1$ interpolation** (`NumericalAnalysis.kuhnSimplexInterp`) on `subsimplex ι M`, where every grid node `simplexGridNode ι M m k` remains inside `subsimplex ι M`.

**Main declarations**

- **Euclidean MPE bridge & invariant domains**: `NumericalAnalysis.subsimplex`, `NumericalAnalysis.omegaBox`, `NumericalAnalysis.subsimplex_subset_omegaBox`, `NumericalAnalysis.zero_mem_subsimplex`, `NumericalAnalysis.norm_le_sum_abs`, `NumericalAnalysis.norm_le_of_mem_subsimplex`, `NumericalAnalysis.isCompact_omegaBox`, `NumericalAnalysis.isCompact_subsimplex`, `NumericalAnalysis.abs_le_mul_abs_coord_of_subsimplex`, `NumericalAnalysis.eucMpeStep`, `NumericalAnalysis.eucMpeStep_nonneg`, `NumericalAnalysis.eucMpeStep_pos`, `NumericalAnalysis.sum_eucMpeStep`, `NumericalAnalysis.eucMpeStep_mem_subsimplex`, `NumericalAnalysis.eucMpeStep_mem_omegaBox`, `NumericalAnalysis.continuousOn_eucMpeStep_param`, `NumericalAnalysis.norm_eucMpeStep_sub_euler_le`.
- **Monotone quadratic interpolators & concrete realizations**: `NumericalAnalysis.IsMonotoneQuadraticInterpolatorOn`, `NumericalAnalysis.isMonotoneQuadraticInterpolatorOn_of_barycentric`, `NumericalAnalysis.abs_barycentric_sub_le_of_lipschitzOnWith`, `NumericalAnalysis.boxGridNode`, `NumericalAnalysis.multilinearBoxInterp`, `NumericalAnalysis.continuous_multilinearBoxInterp`, `NumericalAnalysis.continuousOn_multilinearBoxInterp`, `NumericalAnalysis.multilinearBoxInterp_boxGridNode`, `NumericalAnalysis.isMonotoneQuadraticInterpolatorOn_multilinearBoxInterp`, `NumericalAnalysis.SimplexGridIndex`, `NumericalAnalysis.simplexGridNode`, `NumericalAnalysis.simplexGridNode_mem_subsimplex`, `NumericalAnalysis.simplexGridWeight`, `NumericalAnalysis.kuhnSimplexInterp`, `NumericalAnalysis.continuous_kuhnSimplexInterp`, `NumericalAnalysis.continuousOn_kuhnSimplexInterp`, `NumericalAnalysis.kuhnSimplexInterp_simplexGridNode`, `NumericalAnalysis.isMonotoneQuadraticInterpolatorOn_kuhnSimplexInterp`.

**Literature-linked results**

- *theorem, exact match* — Euclidean Modified Patankar–Euler (MPE) time-marching operator, invariant subsimplex bounds, and O(Δt²) local consistency. (18 declarations; Burchard, Deleersnijder & Meister 2003; Hairer & Wanner 1996)
- *theorem, exact match* — Monotone quadratic-accurate spatial interpolators on hypercube domains, barycentric convex-combination constructor, and multilinear Q₁ box interpolation. (31 declarations; Falcone & Ferretti 2013)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Burchard, Deleersnijder & Meister 2003](https://doi.org/10.1016/s0168-9274(03)00101-6), *A high-order conservative Patankar-type discretisation for stiff systems of production–destruction equations*


### Modified Patankar Semi-Lagrangian Schemes, Kružkov Doubling, and Feedback Reconstruction

`PaperLib.NumericalAnalysis.SemiLagrangian.PatankarBellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/PatankarBellman.lean) · 21 public theorems · 8 definitions · 1,316 lines

Flags: 1 formalization caveat

This module develops the backward semi-Lagrangian Hamilton–Jacobi–Bellman (HJB) scheme and its Modified Patankar Semi-Lagrangian (MPSL) specialization on `EuclideanSpace ℝ ι`, proves $O(\sqrt{\Delta t} + \Delta x / \sqrt{\Delta t})$ convergence under standard Lean axioms via spatial Kružkov variable doubling (`NumericalAnalysis.slBellmanGrid_error_le` and `NumericalAnalysis.mpslGrid_error_le`), and formalizes the fully discrete finite-control-grid MPSL scheme and unconditionally positive, mass-conserving MPE optimal control-trajectory reconstruction with concrete `Fin 2` and `Fin 3` witnesses.

**Main declarations**

- **Backward semi-Lagrangian Bellman scheme & Kružkov doubling convergence**: `NumericalAnalysis.slBellmanGrid`, `NumericalAnalysis.slBellmanGrid_terminal`, `NumericalAnalysis.slBellmanGrid_step`, `NumericalAnalysis.mpslGrid`, `NumericalAnalysis.mpslGrid_def`, `NumericalAnalysis.abs_slBellmanGrid_le`, `NumericalAnalysis.slBellmanGrid_error_le`, `NumericalAnalysis.mpslGrid_error_le`.
- **Discrete finite-control MPSL & MPE optimal control-trajectory reconstruction**: `NumericalAnalysis.discreteMPSLGrid`, `NumericalAnalysis.discreteMPSLGrid_terminal`, `NumericalAnalysis.discreteMPSLGrid_step`, `NumericalAnalysis.discreteMPSLGrid_node_indep`, `NumericalAnalysis.mpeFeedbackControl`, `NumericalAnalysis.mpeFeedbackTrajectory`, `NumericalAnalysis.mpeFeedbackTrajectory_nonneg`, `NumericalAnalysis.mpeFeedbackTrajectory_pos`, `NumericalAnalysis.sum_mpeFeedbackTrajectory`, `NumericalAnalysis.mpeFeedbackTrajectory_mem_subsimplex`, `NumericalAnalysis.mpeFeedbackTrajectory_mem_omegaBox`, `NumericalAnalysis.mpeFeedbackTrajectory_cached_eq`.
- **Concrete witnesses**: `NumericalAnalysis.mpsl_finTwo_exact_convergence_witness`, `NumericalAnalysis.mpsl_finThree_feedback_witness`.

**Literature-linked results**

- *theorem, exact match* — Backward semi-Lagrangian HJB scheme and Modified Patankar Semi-Lagrangian (MPSL) specialization, O(√Δt + Δx/√Δt) convergence via spatial Kružkov variable doubling, and unconditionally positive mass-conserving feedback trajectory reconstruction. (21 declarations; Falcone & Ferretti 2013; Crandall & Lions 1984; Crandall & Lions 1983; Burchard, Deleersnijder & Meister 2003)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall & Lions 1984](https://doi.org/10.1090/s0025-5718-1984-0744921-8), *Two approximations of solutions of Hamilton-Jacobi equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*; [Burchard, Deleersnijder & Meister 2003](https://doi.org/10.1016/s0168-9274(03)00101-6), *A high-order conservative Patankar-type discretisation for stiff systems of production–destruction equations*


### Two-Step Picard Characteristic Footpoints for Multidimensional Nonlinear Advection

`PaperLib.NumericalAnalysis.SemiLagrangian.PicardFootpoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/PicardFootpoint.lean) · 33 public theorems · 5 definitions · 872 lines

Semi-Lagrangian characteristic footpoint iteration and third-order local temporal accuracy for the multidimensional nonlinear advection equation $\partial_t W(t, x) + (u(W(t, x)) \cdot \nabla_x) W(t, x) = 0$ on $\mathbb{R}^d$ (`Fin d → ℝ`) with values in an arbitrary real normed vector space `E` (cf. Staniforth and Côté, *Mon. Weather Rev.* 119 (1991), 2206–2223; Falcone and Ferretti, *Semi-Lagrangian Approximation Schemes for Linear and Hamilton–Jacobi Equations*, SIAM, 2013):

1. **Backward Euler and two-step Picard characteristic footpoints and updates**: `eulerFootpoint`, `picardFootpoint`, `eulerAdvectionUpdate`, and `picardAdvectionUpdate`, with zero-step and constant-velocity / constant-state reductions and the composition identity `picardFootpoint_eq_sub_eulerFootpoint`.
2. **Second-order jet matching and third-order local temporal accuracy**: exact first and second time derivatives at $\tau = 0$ (`hasDerivAt_picardFootpoint_zero`, `iteratedDeriv_two_picardFootpoint_zero`, `deriv_picardAdvectionUpdate_eq_deriv_zero`, `iteratedDeriv_two_picardAdvectionUpdate_eq_zero`), third-order local error $W(\tau, P) - S_{\mathrm{adv}}(\tau) W_0(P) = O(\tau^3)$ as $\tau \to 0$ (`picardAdvectionUpdate_sub_isBigO`) requiring only $C^3$ regularity of $W$ and $C^2$ regularity of $u$ via a $C^\infty$ quadratic characteristic surrogate, and the exact multidimensional second-derivative defect of single-step backward Euler tracing (`iteratedDeriv_two_sub_eulerAdvectionUpdate_zero`).
3. **Inviscid Burgers rarefaction witness and single-step Euler order-2 barrier**: `burgersRarefaction`, `contDiffAt_burgersRarefaction`, `burgersRarefaction_pde_eventually`, and `eulerAdvectionUpdate_not_third_order` proving that on 1D Burgers rarefaction single-step Euler incurs nonzero $\tau^2$ error whenever $P_0 \ne 0$ while two-step Picard achieves $O(\tau^3)$.

**Main declarations**

- **Characteristic footpoints & updates**: `NumericalAnalysis.eulerFootpoint`, `NumericalAnalysis.picardFootpoint`, `NumericalAnalysis.picardFootpoint_eq_sub_eulerFootpoint`, `NumericalAnalysis.eulerAdvectionUpdate`, `NumericalAnalysis.picardAdvectionUpdate`.
- **Jet matching & third-order accuracy**: `NumericalAnalysis.hasDerivAt_picardFootpoint_zero`, `NumericalAnalysis.iteratedDeriv_two_picardFootpoint_zero`, `NumericalAnalysis.deriv_advectionSolution_zero`, `NumericalAnalysis.deriv_picardAdvectionUpdate_zero`, `NumericalAnalysis.deriv_picardAdvectionUpdate_eq_deriv_zero`, `NumericalAnalysis.iteratedDeriv_two_advectionSolution_zero`, `NumericalAnalysis.iteratedDeriv_two_advectionSolution_zero'`, `NumericalAnalysis.iteratedDeriv_two_picardAdvectionUpdate_zero`, `NumericalAnalysis.iteratedDeriv_two_picardAdvectionUpdate_zero'`, `NumericalAnalysis.iteratedDeriv_two_picardAdvectionUpdate_eq_zero`, `NumericalAnalysis.iteratedDeriv_two_eulerAdvectionUpdate_zero`, `NumericalAnalysis.iteratedDeriv_two_sub_eulerAdvectionUpdate_zero`, `NumericalAnalysis.picardAdvectionUpdate_sub_isBigO`.
- **Burgers rarefaction & Euler order-2 barrier**: `NumericalAnalysis.burgersRarefaction`, `NumericalAnalysis.contDiffAt_burgersRarefaction`, `NumericalAnalysis.burgersRarefaction_pde_eventually`, `NumericalAnalysis.eulerAdvectionUpdate_not_third_order`.

**Literature-linked results**

- *theorem, exact match* — Backward Euler and two-step Picard characteristic footpoint iteration and third-order local temporal accuracy for multidimensional nonlinear advection (also surveyed in Staniforth–Côté 1991). (33 declarations; Falcone & Ferretti 2013; Sonnendrücker, Roche, Bertrand & Ghizzo 1999)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Sonnendrücker, Roche, Bertrand & Ghizzo 1999](https://doi.org/10.1006/jcph.1998.6148), *The Semi-Lagrangian Method for the Numerical Resolution of the Vlasov Equation*


### Deformed Quadrilateral Piola–Gauss–Green Theorem and 2D Reynolds Transport

`PaperLib.NumericalAnalysis.SemiLagrangian.PiolaReynolds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/PiolaReynolds.lean) · 31 public theorems · 7 definitions · 1,376 lines

This module develops oriented counterclockwise boundary-flux calculus, the two-dimensional Piola divergence identity and Gauss–Green theorem on bilinearly deformed quadrilaterals, and the two-dimensional Reynolds transport theorem on moving bilinear quadrilaterals (together with linear advection–diffusion and nonlinear conservation–diffusion moving-cell balance laws) on `ℝ × ℝ`:

1. **Oriented quadrilateral boundary flux (`quadBoundaryFlux`) and affine edge normals**: individual edge outward-flux functionals (`bottomEdgeFlux`, `rightEdgeFlux`, `topEdgeFlux`, `leftEdgeFlux`), clockwise-rotated Euclidean unit normals (`edgeEuclideanLength`, `outwardUnitNormal`), unit-normal arc-length representation along the four straight edges of a bilinearly deformed cell, linearity in the vector field, and shared-edge cancellation across horizontally and vertically adjacent cells.
2. **Two-dimensional Piola identity and deformed quadrilateral Gauss–Green theorem (`integral_div_bilinearDeformMap_eq_quadBoundaryFlux`)**: exact divergence-to-boundary-flux identity on `bilinearDeformMap α β τ '' rectSet xL xR yB yT` for any `ContDiff ℝ 1` planar vector field `V` under `InjOn` and nonnegative Jacobian determinant.
3. **Two-dimensional Reynolds transport theorem on moving bilinear quadrilaterals (`hasDerivWithinAt_integral_bilinearDeformMap`, `hasDerivAt_integral_bilinearDeformMap`)**: both `HasDerivWithinAt` on arbitrary admissible time sets `J` (`t₀ ∈ J`) and two-sided `HasDerivAt` under local `nhds t₀` admissibility, together with the linear advection–diffusion and nonlinear scalar conservation–diffusion moving-cell identities.

**Main declarations**

- `NumericalAnalysis.bottomEdgeFlux`, `NumericalAnalysis.rightEdgeFlux`, `NumericalAnalysis.topEdgeFlux`, `NumericalAnalysis.leftEdgeFlux`, `NumericalAnalysis.quadBoundaryFlux`, `NumericalAnalysis.edgeEuclideanLength`, `NumericalAnalysis.outwardUnitNormal`, `NumericalAnalysis.outwardUnitNormal_unit_sq`, `NumericalAnalysis.rotClockwise_eq_edgeEuclideanLength_smul_outwardUnitNormal`, `NumericalAnalysis.quadBoundaryFlux_bilinearDeformMap_eq_sum_arcLength_normal`, `NumericalAnalysis.quadBoundaryFlux_smul`, `NumericalAnalysis.quadBoundaryFlux_add`, `NumericalAnalysis.quadBoundaryFlux_sub`, `NumericalAnalysis.rightEdgeFlux_add_leftEdgeFlux_eq_zero`, `NumericalAnalysis.topEdgeFlux_add_bottomEdgeFlux_eq_zero`, `NumericalAnalysis.quadBoundaryFlux_add_horizontal_adj`, `NumericalAnalysis.quadBoundaryFlux_add_vertical_adj`.
- `NumericalAnalysis.integral_div_bilinearDeformMap_eq_quadBoundaryFlux`.
- `NumericalAnalysis.hasDerivWithinAt_integral_bilinearDeformMap`, `NumericalAnalysis.hasDerivAt_integral_bilinearDeformMap`, `NumericalAnalysis.hasDerivWithinAt_integral_linearAdvDiff_bilinearDeformMap`, `NumericalAnalysis.hasDerivAt_integral_linearAdvDiff_bilinearDeformMap`, `NumericalAnalysis.hasDerivAt_integral_lagrangianAdv_eq_zero`, `NumericalAnalysis.hasDerivWithinAt_integral_nonlinearConsDiff_bilinearDeformMap`, `NumericalAnalysis.hasDerivAt_integral_nonlinearConsDiff_bilinearDeformMap`.

**Literature-linked results**

- *theorem, exact match* — Oriented counterclockwise quadrilateral boundary-flux calculus, 2D Piola divergence identity and Gauss–Green theorem on bilinearly deformed quadrilaterals, and 2D moving-cell Reynolds transport balance laws. (31 declarations; Crouseilles, Mehrenberger & Sonnendrücker 2009; LeVeque 2002; Falcone & Ferretti 2013)

**Sources**: [LeVeque 2002](https://doi.org/10.1017/cbo9780511791253), *Finite Volume Methods for Hyperbolic Problems*; [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Crouseilles, Mehrenberger & Sonnendrücker 2009](https://doi.org/10.1016/j.jcp.2009.11.007), *Conservative semi-Lagrangian schemes for Vlasov equations*


### General Stencil Lagrange and Periodic Trigonometric Cardinal Interpolation

`PaperLib.NumericalAnalysis.SemiLagrangian.Trigonometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SemiLagrangian/Trigonometric.lean) · 76 public theorems · 16 definitions · 1,331 lines

Flags: 3 formalization caveats

This module develops two general spatial interpolation families for semi-Lagrangian schemes:

1. Arbitrary $q$-point centered/upwind polynomial Lagrange interpolation (`stencilLagrangeInterp`) on uniform infinite grids `x_i = i Δx`, unifying symmetric odd-width stencils and upwind-biased even-width stencils with Kronecker nodality, translation covariance, partition of unity, and exact polynomial reproduction up to degree `q - 1`.
2. Periodic $N$-point trigonometric cardinal and closed-form `Real.sinc` interpolation (`trigCardinalKernel`, `trigSincKernel`, `periodicTrigInterp`, `periodicTrigInterpOne`, `periodicTrigInterpShift`) on `[0, L]` with exact telescoping identities, sharp `±2π` totalized division singularity characterization, discrete Fourier orthogonality, exact trigonometric mode reproduction, unconditional discrete $\ell^2_{\Delta x}$ nonexpansiveness for all `N ≥ 1`, exact $\ell^2_{\Delta x}$ isometric invariance for odd `N`, and explicit Nyquist half-cell annihilation witnessing failure of isometric invariance for even `N = 2 M`.

**Main declarations**

- **General stencil Lagrange interpolation**: `evenLagrangeStencilLeft`, `evenLagrangeStencilRight`, `centeredLagrangeStencil`, `centeredLagrangeStencil_def`, `card_centeredLagrangeStencil`, `mem_centeredLagrangeStencil_self`, `centeredLagrangeStencil_add_int`, `stencilLagrangeBasis`, `finsetLagrangeInterp`, `stencilLagrangeWeight`, `stencilLagrangeInterp`, `stencilLagrangeBasis_self`, `stencilLagrangeBasis_of_ne`, `finsetLagrangeInterp_uniformGridNode`, `stencilLagrangeWeight_zero_self`, `stencilLagrangeWeight_zero_of_ne`, `stencilLagrangeInterp_zero`, `finsetLagrangeInterp_linearComb`, `stencilLagrangeInterp_linearComb`, `sum_stencilLagrangeBasis_eq_one`, `finsetLagrangeInterp_const`, `sum_stencilLagrangeWeight_eq_one`, `stencilLagrangeInterp_const`, `stencilLagrangeBasis_image_add_int`, `finsetLagrangeInterp_image_add_int`, `stencilLagrangeWeight_add_int`, `stencilLagrangeInterp_add_int`, `finsetLagrangeInterp_eval_poly_eq`, `stencilLagrangeInterp_eval_poly_eq`.
- **Trigonometric cardinal and sinc kernels & periodic interpolants**: `trigCardinalKernel`, `trigCardinalKernel_def`, `trigSincKernel`, `trigSincKernel_def`, `contDiff_trigCardinalKernel`, `trigCardinalKernel_neg`, `trigCardinalKernel_add_two_pi`, `trigCardinalKernel_apply_zero`, `trigSincKernel_apply_zero`, `mul_sin_half_trigCardinalKernel_of_odd`, `mul_sin_half_trigCardinalKernel_of_even`, `sinc_half_pos_of_mem_Ioo`, `trigSincKernel_eq_trigCardinalKernel_of_mem_Ioo`, `trigCardinalKernel_two_pi`, `trigCardinalKernel_neg_two_pi`, `trigSincKernel_two_pi`, `trigSincKernel_neg_two_pi`, `periodicGridNode`, `periodicGridNodeOne`, `periodicTrigInterp`, `periodicTrigInterpOne`, `periodicTrigInterpOne_eq_sub_div`, `periodicTrigInterpOne_eq_sum_trigSincKernel`, `sum_exp_two_pi_I_mul_div`, `sum_cos_two_pi_mul_div`, `sum_sin_two_pi_mul_div`, `trigCardinalKernel_two_pi_sub_div`, `trigSincKernel_two_pi_sub_div`, `periodicTrigInterp_periodicGridNode`, `periodicTrigInterpOne_periodicGridNodeOne`, `periodicTrigInterp_linearComb`, `periodicTrigInterpOne_linearComb`, `periodicTrigInterp_add_period`, `periodicTrigInterpOne_add_period`, `periodicTrigInterp_cos_of_odd`, `periodicTrigInterp_sin_of_odd`, `periodicTrigInterp_cos_of_even`, `periodicTrigInterp_sin_of_even`, `sin_nyquist_periodicGridNode_two_mul`, `periodicTrigInterp_sin_nyquist_two_mul`, `periodicTrigInterp_const`, `periodicTrigInterpOne_const`.
- **Constant-shift periodic trigonometric $\ell^2_{\Delta x}$ stability**: `periodicTrigInterpShift`, `isPeriodicL2Isometry_periodicTrigInterpShift_of_odd`, `isPeriodicL2NonExpansive_periodicTrigInterpShift`, `periodicTrigInterpShift_two_mul_half_cell_alternating`, `not_isPeriodicL2Isometry_periodicTrigInterpShift_two_mul`.

**Literature-linked results**

- *theorem, exact match* — General q-point centered/upwind Lagrange interpolation stencils on uniform infinite grids and periodic N-point trigonometric cardinal and closed-form sinc interpolation kernels. (76 declarations; Falcone & Ferretti 2013; Trefethen 2013)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


