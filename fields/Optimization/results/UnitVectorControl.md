# Unit Vector Control

Area `PaperLib.Optimization.UnitVectorControl` of DeepMind's PaperLib: 2 modules, 118 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LyapunovLMI` | 59 | Spectral Quadratic Bounds, Schur Complements, and Unit-Vector Lyapunov Calculus |
| `Saturation` | 59 | Componentwise Actuator Saturation, Deadzone Sector Bounds, and Polytopic Matrix Hulls |

### Spectral Quadratic Bounds, Schur Complements, and Unit-Vector Lyapunov Calculus

`PaperLib.Optimization.UnitVectorControl.LyapunovLMI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/UnitVectorControl/LyapunovLMI.lean) · 59 public theorems · 5 definitions · 1,171 lines

This module develops spectral Rayleigh quotient bounds, positive-definiteness Schur complement and block congruence criteria, and homogeneous unit-vector lifting Lyapunov calculus on real Euclidean space in `Dynamics`:

1. **Spectral Rayleigh quotient bounds**: lower and upper quadratic form bounds for real Hermitian matrices via spectral diagonalization, minimum eigenvalue extraction `Dynamics.posDefMinEigenvalue` for positive-definite matrices, Loewner order characterization via quadratic forms, and the inverse bound $X \succeq I \implies X^{-1} \preceq I$.
2. **Schur complement and block congruence criteria**: rank-one off-diagonal row bounds from block positive semidefiniteness, positive definiteness of $2 \times 2$ and $3 \times 3$ symmetric block matrices via LDU congruence and Schur complements.
3. **Unit-vector lifting and homogeneous Lyapunov calculus**: radial square-root scaling `Dynamics.uvcScale`, lifted state `Dynamics.uvcLift`, rank-one unit-vector projection `Dynamics.uvcProj`, homogeneous Lyapunov function `Dynamics.uvcLyapunov`, continuity and exact radial-projection derivative along differentiable trajectories, and finite-time convergence to the origin on the unit sublevel set.

**Main declarations**

- `Dynamics.posSemidef_sub_smul_one_of_le_eigenvalues`, `Dynamics.dotProduct_mulVec_ge_of_le_eigenvalues`, `Dynamics.posSemidef_smul_one_sub_of_eigenvalues_le`, `Dynamics.dotProduct_mulVec_le_of_eigenvalues_le`, `Dynamics.posDefMinEigenvalue`, `Dynamics.posDefMinEigenvalue_def`, `Dynamics.posDefMinEigenvalue_pos`, `Dynamics.posDefMinEigenvalue_mul_dotProduct_le`, `Dynamics.posSemidef_sub_smul_one_iff_dotProduct`, `Dynamics.posSemidef_sub_smul_one_iff`, `Dynamics.inv_posDef_le_one_of_one_le`, `Dynamics.dotProduct_inv_mulVec_le_of_one_le`.
- `Dynamics.dotProduct_inv_mulVec_le_of_posSemidef_fromBlocks`, `Dynamics.posSemidef_fromBlocks_row_bound`, `Dynamics.abs_dotProduct_le_of_posSemidef_fromBlocks`, `Dynamics.posSemidef_fromBlocks_inv_row_bound`, `Dynamics.abs_dotProduct_le_of_posSemidef_fromBlocks_inv`, `Dynamics.posDef_fromBlocks₂₂`, `Dynamics.posDef_schur_upperLeft_of_fromBlocks`, `Dynamics.posDef_fromBlocks₂₂_iff`, `Dynamics.posDef_schur_upperLeft_of_fromBlocks₃`, `Dynamics.posDef_fromBlocks₃`, `Dynamics.posDef_schur_upperLeft_of_nested_fromBlocks`.
- `Dynamics.uvcScale`, `Dynamics.uvcScale_def`, `Dynamics.uvcScale_zero`, `Dynamics.uvcScale_of_ne_zero`, `Dynamics.uvcScale_eq_inv_sqrt`, `Dynamics.uvcScale_nonneg`, `Dynamics.uvcScale_pos`, `Dynamics.uvcScale_sq`, `Dynamics.uvcLift`, `Dynamics.uvcLift_def`, `Dynamics.uvcLift_zero`, `Dynamics.uvcLift_apply`, `Dynamics.norm_uvcLift`, `Dynamics.norm_sq_uvcLift`, `Dynamics.uvcScale_smul_uvcLift`, `Dynamics.uvcLift_eq_zero_iff`, `Dynamics.continuous_uvcLift`, `Dynamics.uvcProj`, `Dynamics.uvcProj_def`, `Dynamics.uvcProj_zero`, `Dynamics.uvcProj_apply`, `Dynamics.uvcProj_isSymm`, `Dynamics.uvcProj_isHermitian`, `Dynamics.toEuclideanLin_uvcProj_apply`, `Dynamics.uvcProj_mul_self`, `Dynamics.norm_toEuclideanLin_uvcProj`, `Dynamics.hasDerivAt_uvcLift`.
- `Dynamics.uvcLyapunov`, `Dynamics.uvcLyapunov_def`, `Dynamics.uvcLyapunov_zero`, `Dynamics.uvcLyapunov_of_ne_zero`, `Dynamics.uvcLyapunov_eq_quadratic`, `Dynamics.uvcLyapunov_ge_minEigenvalue_mul_norm`, `Dynamics.uvcLyapunov_pos_of_ne_zero`, `Dynamics.uvcLyapunov_nonneg`, `Dynamics.uvcLyapunov_eq_zero_iff`, `Dynamics.continuous_uvcLyapunov`, `Dynamics.hasDerivAt_uvcLyapunov`, `Dynamics.exists_eq_zero_of_uvcLyapunov_deriv_le`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [LaSalle 1960](https://doi.org/10.1109/tct.1960.1086720), *Some Extensions of Liapunov's Second Method*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*; [Fazlyab, Ribeiro, Morari & Preciado 2018](https://doi.org/10.1137/17m1136845), *Analysis of Optimization Algorithms via Integral Quadratic Constraints: Nonstrongly Convex Problems*


### Componentwise Actuator Saturation, Deadzone Sector Bounds, and Polytopic Matrix Hulls

`PaperLib.Optimization.UnitVectorControl.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/UnitVectorControl/Saturation.lean) · 59 public theorems · 6 definitions · 568 lines

Symmetric componentwise actuator saturation, deadzone nonlinearities, sector inequalities for linear feedback differences, standard simplices, polytopic convex hulls of matrices, and positive (semi)definite convex combination stability for Linear Matrix Inequality (LMI) synthesis.

**Main declarations**

- **Scalar saturation and deadzone**: `Dynamics.satScalar`, `Dynamics.deadzoneScalar`, `Dynamics.satScalar_def`, `Dynamics.deadzoneScalar_def`, `Dynamics.satScalar_add_deadzoneScalar`, `Dynamics.deadzoneScalar_add_satScalar`, `Dynamics.satScalar_zero_left`, `Dynamics.deadzoneScalar_zero_left`, `Dynamics.abs_satScalar_le`, `Dynamics.satScalar_mem_Icc`, `Dynamics.satScalar_eq_self_of_abs_le`, `Dynamics.satScalar_eq_of_le`, `Dynamics.satScalar_eq_neg_of_le_neg`, `Dynamics.deadzoneScalar_eq_zero_of_abs_le`, `Dynamics.deadzoneScalar_eq_sub_of_le`, `Dynamics.deadzoneScalar_eq_add_of_le_neg`, `Dynamics.satScalar_neg`, `Dynamics.deadzoneScalar_neg`, `Dynamics.deadzoneScalar_eq_zero_iff`, `Dynamics.deadzoneScalar_mul_sub_nonpos`, `Dynamics.deadzoneScalar_mul_sub_neg_of_lt`, `Dynamics.deadzoneScalar_mul_sub_neg_of_lt_neg`.
- **Vector saturation and deadzone**: `Dynamics.satVec`, `Dynamics.deadzoneVec`, `Dynamics.satVec_def`, `Dynamics.deadzoneVec_def`, `Dynamics.satVec_apply`, `Dynamics.deadzoneVec_apply`, `Dynamics.satVec_add_deadzoneVec`, `Dynamics.deadzoneVec_add_satVec`, `Dynamics.abs_satVec_le`, `Dynamics.deadzoneVec_eq_zero_of_forall_abs_le`, `Dynamics.deadzoneVec_eq_zero_iff`, `Dynamics.deadzoneVec_sum_mul_sub_nonpos`, `Dynamics.deadzoneVec_sector_sum_nonpos`, `Dynamics.deadzoneVec_sector_sum_nonpos_sub`, `Dynamics.dotProduct_diagonal_mulVec_eq_sum`, `Dynamics.deadzoneVec_sector_dotProduct_nonpos`, `Dynamics.deadzoneVec_sector_dotProduct_nonpos_sub`, `Dynamics.deadzoneVec_dotProduct_diagonal_le`.
- **Polytopic matrix hulls and LMI convexity**: `Dynamics.unitSimplex`, `Dynamics.unitSimplex_def`, `Dynamics.mem_unitSimplex_iff`, `Dynamics.unitSimplex_zero_eq_empty`, `Dynamics.exists_pos_of_mem_unitSimplex`, `Dynamics.single_mem_unitSimplex`, `Dynamics.unitSimplex_nonempty_iff`, `Dynamics.convex_unitSimplex`, `Dynamics.polytopeHull`, `Dynamics.polytopeHull_def`, `Dynamics.mem_polytopeHull_iff`, `Dynamics.vertex_mem_polytopeHull`, `Dynamics.convex_polytopeHull`, `Dynamics.posSemidef_convex_sum`, `Dynamics.posDef_convex_sum`, `Dynamics.negPosDef_convex_sum`, `Dynamics.negPosSemidef_convex_sum`, `Dynamics.posSemidef_of_mem_polytopeHull`, `Dynamics.posDef_of_mem_polytopeHull`, `Dynamics.negPosDef_of_mem_polytopeHull`, `Dynamics.negPosSemidef_of_mem_polytopeHull`.
- **Benchmark and sharpness witnesses**: `Dynamics.deadzoneScalar_active_saturation_witness`, `Dynamics.deadzoneScalar_sector_sharpness_witness`, `Dynamics.deadzoneVec_sector_witness`, `Dynamics.polytopeHull_negPosDef_witness`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*; [Fazlyab, Ribeiro, Morari & Preciado 2018](https://doi.org/10.1137/17m1136845), *Analysis of Optimization Algorithms via Integral Quadratic Constraints: Nonstrongly Convex Problems*


