# Affinely Constrained

Area `PaperLib.Optimization.AffinelyConstrained` of DeepMind's PaperLib: 2 modules, 119 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DualFastGradient` | 76 | Composite Fenchel Dual Regularity, Primal Recovery, and Subspace-Invariant Fast Gradient Methods |
| `PrimalDualAPDG` | 43 | Accelerated Primal-Dual Gradient (APDG) Method for Affinely Constrained Optimization |

### Composite Fenchel Dual Regularity, Primal Recovery, and Subspace-Invariant Fast Gradient Methods

`PaperLib.Optimization.AffinelyConstrained.DualFastGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AffinelyConstrained/DualFastGradient.lean) · 76 public theorems · 15 definitions · 1,111 lines

Flags: 3 formalization caveats

Hilbert-space Fenchel duality, KKT recovery, subspace-invariant Nesterov constant-momentum fast gradient methods, primal-space adjoint dual iterations, and isometric null-space parametrizations for `μ`-strongly convex `L`-smooth optimization under linear equality constraints `A x = 0`.

**Main declarations**

- Conjugate & composite dual: `fenchelConjReal`, `constrainedConjReal`, `dualPrimalMap`, `hasLipschitzGrad_fenchelConjReal`, `strongConvexOn_fenchelConjReal`, `compositeDualObj`, `compositeDualGrad`, `hasLipschitzGrad_compositeDualObj`, `strongConvexOn_compositeDualObj`, `existsUnique_isMinOn_compositeDualObj`, `primal_kkt_of_compositeDualGrad_zero`, `sub_primal_le_two_mul_of_norm_compositeDualGrad_le`, `norm_compositeDualGrad_sq_le_two_mul_sub`.
- Subspace FGM & adjoint method: `DualFGMState`, `dualFGMInit`, `dualFGMExtrap`, `dualFGMStep`, `dualFGMIter`, `dualFGMIter_sub_le`, `dualFGMIter_sub_le_norm_sq`, `norm_dualFGMIter_cur_le_two_mul`, `adjointDualStep`, `adjointDualIter`, `adjointDualIter_cur_eq`, `adjointDualIter_dual_sub_le`, `adjointDualIter_primal_norm_sub_sq_le`.
- Null-space parametrization & sharpness: `reducedObj`, `strongConvexOn_reducedObj`, `hasLipschitzGrad_reducedObj`, `constrainedConjReal_range_eq_fenchelConjReal_reducedObj`, `fenchelConjReal_reducedObj_eq_constrainedConjReal_range`, `not_hasLipschitzGrad_one_reducedObj_two_mul`, `not_strongConvexOn_one_reducedObj_half_mul`, `exists_singular_compositeDual_subspace_witness`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*; [Necoara & Suykens 2008](https://doi.org/10.1109/tac.2008.2007159), *Application of a Smoothing Technique to Decomposition in Convex Optimization*; [Beck & Teboulle 2013](https://doi.org/10.1016/j.orl.2013.10.007), *A fast dual proximal gradient algorithm for convex minimization and applications*


### Accelerated Primal-Dual Gradient (APDG) Method for Affinely Constrained Optimization

`PaperLib.Optimization.AffinelyConstrained.PrimalDualAPDG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AffinelyConstrained/PrimalDualAPDG.lean) · 43 public theorems · 11 definitions · 954 lines

Accelerated Primal-Dual Gradient (APDG) method of Kovalev, Gasnikov, and Richtárik for smooth `μ`-strongly convex optimization under linear equality constraints `A x = 0` (`0 < μ ≤ L`, `0 < μA ≤ LA`).

**Main declarations**

- `Optimization.APDGConfig`, `Optimization.APDGConfig.IsAdmissible`, `Optimization.APDGState`, `Optimization.apdgInit`, `Optimization.apdgYM`, `Optimization.apdgXG`, `Optimization.apdgYG`, `Optimization.apdgStep`, `Optimization.apdgIter`, `Optimization.apdgIter_mem_submodule`.
- `Optimization.apdgCanonicalConfig`, `Optimization.apdgCanonicalConfig_isAdmissible`, `Optimization.apdgCanonicalConfig_theta_mem_Ico`, `Optimization.one_sub_apdgCanonicalConfig_theta_ge`.
- `Optimization.apdgLyapunov`, `Optimization.apdgLyapunov_eq_bregmanDivergence`, `Optimization.le_apdgLyapunov`, `Optimization.apdgLyapunov_coercive`, `Optimization.apdgLyapunov_coercive_bregmanDivergence`, `Optimization.apdgLyapunov_nonneg`, `Optimization.norm_sub_x_sq_le_apdgLyapunov`, `Optimization.norm_sub_y_sq_le_apdgLyapunov`.
- `Optimization.apdgLyapunov_step_le`, `Optimization.apdgLyapunov_iter_le`, `Optimization.apdgIter_accuracy_of_steps`, `Optimization.apdgCanonicalConfig_one`, `Optimization.apdg_real_quadratic_witness`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Malitsky & Pock 2018](https://doi.org/10.1137/16m1092015), *A First-Order Primal-Dual Algorithm with Linesearch*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*; [Necoara & Suykens 2008](https://doi.org/10.1109/tac.2008.2007159), *Application of a Smoothing Technique to Decomposition in Convex Optimization*


