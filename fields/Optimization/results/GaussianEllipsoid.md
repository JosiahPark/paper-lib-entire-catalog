# Gaussian Ellipsoid

Area `PaperLib.Optimization.GaussianEllipsoid` of DeepMind's PaperLib: 1 modules, 23 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 23 | Positive-Semidefinite Ellipsoids, Block-LMI Containment, and Gaussian Confidence Ellipsoids |

### Positive-Semidefinite Ellipsoids, Block-LMI Containment, and Gaussian Confidence Ellipsoids

`PaperLib.Optimization.GaussianEllipsoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/GaussianEllipsoid/Basic.lean) · 23 public theorems · 1 definitions · 1,077 lines

This module develops inverse-free positive-semidefinite ellipsoids in `EuclideanSpace ℝ n` via their support-function characterization, together with block linear matrix inequality (LMI) halfspace and covariance upper-bound certificates, multivariate Gaussian chi-squared confidence coverage, and an intersection lower bound for monotone events of mutually independent processes:

1. **Positive-semidefinite ellipsoids and affine transformations (`namespace Matrix`)**:
- `Matrix.psdEllipsoid`: `{x | ∀ η, ⟪η, x - c⟫_ℝ ^ 2 ≤ ⟪η, S.toEuclideanLin η⟫_ℝ}`, with `Matrix.psdEllipsoid_def`, `Matrix.mem_psdEllipsoid_iff`, `Matrix.center_mem_psdEllipsoid`, closedness (`Matrix.isClosed_psdEllipsoid`), measurability (`Matrix.measurableSet_psdEllipsoid`), and compactness (`Matrix.isCompact_psdEllipsoid`).
- Rectangular and square-root generator images (`Matrix.psdEllipsoid_eq_image_mul_transpose`, `Matrix.psdEllipsoid_eq_image_sqrt`), bridges to `Matrix.factorizedEllipsoid` and `Matrix.quadraticEllipsoid` (`Matrix.psdEllipsoid_eq_factorizedEllipsoid`, `Matrix.psdEllipsoid_eq_quadraticEllipsoid`), and rectangular affine image invariance (`Matrix.image_affine_psdEllipsoid`).
2. **Halfspace containment and covariance upper-bound LMIs (`namespace Matrix`)**:
- Exact halfspace containment `Matrix.psdEllipsoid_subset_halfspace_iff`.
- Inverse-free `(1 + m) × (1 + m)` block-PSD halfspace certificate `Matrix.psdEllipsoid_smul_subset_halfspace_of_block_posSemidef` (valid for possibly singular `W` and boundary slack `b - ⟪a, c⟫_ℝ = 0`).
- Block-PSD covariance upper-bound Schur inequality and trace bound `Matrix.posSemidef_sub_of_fromBlocks_posSemidef`.
3. **Gaussian confidence ellipsoids and positive association (`namespace ProbabilityTheory`)**:
- Nonnegativity of chi-squared quantiles (`ProbabilityTheory.chiSquaredMeasure_quantile_nonneg`) and multivariate Gaussian confidence ellipsoid coverage (`ProbabilityTheory.measureReal_psdEllipsoid_ge_of_hasLaw_multivariateGaussian`, `ProbabilityTheory.measureReal_affine_psdEllipsoid_ge`).
- Product lower bound for intersections of monotone Boolean events of mutually independent random variables (`ProbabilityTheory.iIndepFun.measureReal_iInter_ge_prod_of_monotone`).
4. **Non-vacuity witnesses on `Fin 2`**:
- Concrete witnesses `Matrix.exists_image_affine_psdEllipsoid_rect_fin_two`, `Matrix.exists_psdEllipsoid_smul_subset_halfspace_block_fin_two`, `Matrix.exists_posSemidef_sub_of_fromBlocks_fin_two`, `ProbabilityTheory.exists_measureReal_affine_psdEllipsoid_ge_fin_two`, and `ProbabilityTheory.exists_measureReal_iInter_ge_prod_of_monotone_fin_two`.

**Main declarations**

- `Matrix.psdEllipsoid`, `Matrix.psdEllipsoid_def`, `Matrix.mem_psdEllipsoid_iff`, `Matrix.center_mem_psdEllipsoid`, `Matrix.isClosed_psdEllipsoid`, `Matrix.measurableSet_psdEllipsoid`, `Matrix.isCompact_psdEllipsoid`, `Matrix.psdEllipsoid_eq_image_mul_transpose`, `Matrix.psdEllipsoid_eq_image_sqrt`, `Matrix.psdEllipsoid_eq_factorizedEllipsoid`, `Matrix.psdEllipsoid_eq_quadraticEllipsoid`, `Matrix.image_affine_psdEllipsoid`.
- `Matrix.psdEllipsoid_subset_halfspace_iff`, `Matrix.psdEllipsoid_smul_subset_halfspace_of_block_posSemidef`, `Matrix.posSemidef_sub_of_fromBlocks_posSemidef`.
- `ProbabilityTheory.chiSquaredMeasure_quantile_nonneg`, `ProbabilityTheory.measureReal_psdEllipsoid_ge_of_hasLaw_multivariateGaussian`, `ProbabilityTheory.measureReal_affine_psdEllipsoid_ge`, `ProbabilityTheory.iIndepFun.measureReal_iInter_ge_prod_of_monotone`.
- `Matrix.exists_image_affine_psdEllipsoid_rect_fin_two`, `Matrix.exists_psdEllipsoid_smul_subset_halfspace_block_fin_two`, `Matrix.exists_posSemidef_sub_of_fromBlocks_fin_two`, `ProbabilityTheory.exists_measureReal_affine_psdEllipsoid_ge_fin_two`, `ProbabilityTheory.exists_measureReal_iInter_ge_prod_of_monotone_fin_two`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*


