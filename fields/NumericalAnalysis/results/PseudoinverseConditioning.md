# Pseudoinverse Conditioning

Area `PaperLib.NumericalAnalysis.PseudoinverseConditioning` of DeepMind's PaperLib: 1 modules, 27 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PseudoinverseConditioning` | 27 | Moore--Penrose Pseudoinverse Conditioning and Relative Map Condition Numbers |

### Moore--Penrose Pseudoinverse Conditioning and Relative Map Condition Numbers

`PaperLib.NumericalAnalysis.PseudoinverseConditioning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PseudoinverseConditioning.lean) · 27 public theorems · 2 definitions · 792 lines

Flags: 1 formalization caveat

This module bridges the algebraic matrix Moore--Penrose pseudoinverse (`Matrix.pinv`) with the Hilbert-space singular-system Moore--Penrose operator (`LinearMap.moorePenroseInverse`), establishes the Euclidean spectral norm and rectangular condition number calculus for `Matrix.pinv`, and proves sharp relative conditioning bounds for differentiable and linear maps on normed and Euclidean spaces.

**Main declarations**

- `Matrix.toEuclideanLin_pinv`: identifies `A.pinv.toEuclideanLin` with `A.toEuclideanLin.moorePenroseInverse`.
- `Matrix.l2_opNorm_pinv`, `Matrix.l2_opNorm_pinv_pos_iff`: proves `‖A.pinv‖ = (A.minPosSingularValue)⁻¹` and `0 < ‖A.pinv‖ ↔ A ≠ 0`.
- `Matrix.pinvL2CondNumber`, `Matrix.pinvL2CondNumber_def`, `Matrix.pinvL2CondNumber_zero`, `Matrix.pinvL2CondNumber_nonneg`, `Matrix.pinvL2CondNumber_conjTranspose`, `Matrix.one_le_pinvL2CondNumber`, `Matrix.pinvL2CondNumber_eq_l2CondNumber_of_isUnit`, `Matrix.pinvL2CondNumber_eq_div_minPosSingularValue`, `Matrix.pinvL2CondNumber_eq_div_singularValues_of_rank_eq`: rectangular pseudoinverse spectral condition number $\kappa_2^+(A) = \|A\|_2 \|A^+\|_2$ and its singular-value formulas.
- `Matrix.norm_le_l2_opNorm_pinv_mul_of_mem_orthogonal_ker`, `Matrix.norm_le_l2_opNorm_pinv_mul_of_injective`, `Matrix.exists_norm_gt_l2_opNorm_pinv_mul_of_ker_ne_bot`: coercivity on $(\ker A)^\perp$ and unboundedness of the norm-to-image ratio when $\ker A \ne \{0\}$.
- `NumericalAnalysis.relCondNumber`, `NumericalAnalysis.relCondNumber_def`, `NumericalAnalysis.relCondNumber_eq_top_of_eq_zero`, `NumericalAnalysis.relCondNumber_eq_of_hasFDerivAt`, `NumericalAnalysis.relCondNumber_eq_of_differentiableAt`, `NumericalAnalysis.relCondNumber_continuousLinearMap_eq`, `NumericalAnalysis.relCondNumber_toEuclideanLin_eq`: pointwise relative condition number of maps between real normed spaces and its exact Fr\'echet-derivative evaluation.
- `NumericalAnalysis.l2_opNorm_mul_norm_div_le_pinvL2CondNumber_of_mem_orthogonal_ker`, `NumericalAnalysis.relCondNumber_toEuclideanLin_le_pinvL2CondNumber_of_mem_orthogonal_ker`, `NumericalAnalysis.relCondNumber_toEuclideanLin_le_pinvL2CondNumber_of_injective`, `NumericalAnalysis.relCondNumber_toEuclideanLin_le_l2CondNumber_of_isUnit`, `NumericalAnalysis.exists_relCondNumber_toEuclideanLin_gt_pinvL2CondNumber_of_ker_ne_bot`: sharp rectangular conditioning bounds on $(\ker A)^\perp$, injective and nonsingular specializations, and kernel-amplification counterexamples.
- `NumericalAnalysis.pinvL2CondNumber_fin_one_two_witness`, `NumericalAnalysis.pinvL2CondNumber_diag_fin_two_witness`: concrete $1 \times 2$ and $2 \times 2$ sharpness and kernel-amplification witnesses.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Björck 1996](https://doi.org/10.1137/1.9781611971484), *Numerical Methods for Least Squares Problems*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Wedin 1973](https://doi.org/10.1007/bf01933494), *Perturbation theory for pseudo-inverses*


