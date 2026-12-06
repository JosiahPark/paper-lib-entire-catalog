# Sparse Sphere

Area `PaperLib.Optimization.SparseSphere` of DeepMind's PaperLib: 1 modules, 70 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 70 | Sparse Optimization on the Euclidean Unit Sphere |

### Sparse Optimization on the Euclidean Unit Sphere

`PaperLib.Optimization.SparseSphere.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SparseSphere/Basic.lean) · 70 public theorems · 9 definitions · 921 lines

Flags: 2 formalization caveats

This module develops closed-form $\ell_1$-regularized maximization on the Euclidean unit sphere and closed unit ball over a general finite index type `ι`, together with the sharp soft-thresholding energy lower bound and its Karush–Kuhn–Tucker (KKT) stationarity analysis.

**Main declarations**

- `Real.signOne`, `Real.softThreshold_eq_sign_mul_max`: tie-breaking real sign function with `signOne 0 = 1` and sign-magnitude factorization of `Real.softThreshold`.
- `EuclideanSpace.l1Norm`, `EuclideanSpace.l0Norm`: coordinate $\ell_1$ norm and $\ell_0$ support cardinality on `EuclideanSpace ℝ ι`, together with Cauchy–Schwarz and $\ell_\infty$ bridges for `‖WithLp.ofLp x‖`.
- `EuclideanSpace.l1SphereObj`, `EuclideanSpace.sphereSoftThreshold`, `EuclideanSpace.inner_sphereSoftThreshold_pos`, `EuclideanSpace.isMaxOn_l1SphereObj_closedBall_of_ne_zero`, `EuclideanSpace.isMaxOn_l1SphereObj_sphereSoftThreshold`, `EuclideanSpace.sSup_l1SphereObj_sphere`: two-branch closed-form maximizer of $x \mapsto \langle a, x \rangle - \omega \|x\|_1$ on the unit sphere (Luss–Teboulle), active-regime uniqueness on the unit ball and unit sphere, and unconditional inner-product positivity for all $a \ne 0$ and $\omega \ge 0$.
- `EuclideanSpace.softThresholdEnergy`, `EuclideanSpace.sphereSoftThresholdInf`, `EuclideanSpace.one_sub_mul_sqrt_le_norm_softThreshold`, `EuclideanSpace.sphereSoftThresholdInf_eq_of_le`, `EuclideanSpace.sphereSoftThresholdInf_eq_zero_of_ge`: exact minimum soft-thresholding energy $\xi(\iota, \omega)$ on the Euclidean unit sphere.
- `Real.hasDerivAt_sq_max_abs_sub`, `EuclideanSpace.IsSphereEnergyKKT`, `EuclideanSpace.IsSphereEnergyKKT.abs_eq_inv_sqrt_l0Norm`, `Real.hasDerivAt_energyScaleFun`, `Real.antitoneOn_energyScaleFun`: $C^1$ derivative of $u \mapsto (\max(|u| - \omega, 0))^2$, KKT characterization of stationary points on the unit sphere, and monotonicity of the scale energy $y \mapsto y (y^{-1/2} - \omega)^2$.
- `EuclideanSpace.one_sub_mul_sqrt_add_le_inner_sphereSoftThreshold`, `EuclideanSpace.exists_fin_two_sphereSoftThreshold_witness`: sparsified inner-product lower bound and concrete `Fin 2` witnesses confirming both active and deadzone branches as well as sharpness at $\omega = 1 / \sqrt{2}$.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Luss & Teboulle 2013](https://doi.org/10.1137/110839072), *Conditional Gradient Algorithms for Rank-One Matrix Approximations with a Sparsity Constraint*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*


