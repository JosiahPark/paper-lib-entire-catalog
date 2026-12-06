# Chang Cooper

Area `PaperLib.NumericalAnalysis.ChangCooper` of DeepMind's PaperLib: 1 modules, 79 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Chang–Cooper and Scharfetter–Gummel Structure-Preserving Schemes |

### Chang–Cooper and Scharfetter–Gummel Structure-Preserving Schemes

`PaperLib.NumericalAnalysis.ChangCooper.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/ChangCooper/Basic.lean) · 79 public theorems · 10 definitions · 1,425 lines

Analytic and matrix-theoretic foundations of the Chang–Cooper (1970) and Scharfetter–Gummel (1969) exponential-fitting discretizations for linear drift-diffusion and Fokker–Planck equations:

1. **Unconditional resolvent positivity for column-zero-sum Metzler matrices (`Matrix.*`)**: strict column diagonal dominance, invertibility, entrywise nonnegativity, and mass conservation of `(1 - τ • L)⁻¹` for all `τ ≥ 0`.
2. **Bernoulli function and Chang–Cooper convex weight (`NumericalAnalysis.*`)**: `bernoulliFun` and `changCooperWeight`, with functional equations, continuity, sharp hyperbolic quadratic bounds `0 ≤ B(z) - (1 - z / 2) ≤ z ^ 2 / 12`, strict convex enclosure `0 < δ(z) < 1`, and midpoint proximity `|δ(z) - 1 / 2| ≤ |z| / 12`.
3. **Two-point numerical flux, equilibrium capture, and midpoint consistency**: `changCooperInterp` and `changCooperFlux`, Scharfetter–Gummel Bernoulli representation, constant- and variable-coefficient zero-flux Gibbs equilibrium characterizations, and quantitative `O(h ^ 2)` midpoint consistency for `C^3` profiles.
4. **One-dimensional `(N + 1)`-cell zero-flux Chang–Cooper operator**: `changCooper1DMatrix`, summation by parts, Metzler and zero-column-sum conservation laws, exact stationary profile `changCooperGibbsProfile` spanning `ker L`, inverse-Gibbs weighted Dirichlet form, unconditional backward-Euler positivity and Crank–Nicolson weighted-`ℓ²` contractivity, conditional Crank–Nicolson positivity under the diagonal step bound, and three-cell witnesses.

**Main declarations**

- `Matrix.IsMetzler.isStrictlyColDiagDominant_one_sub_smul_of_colSum_eq_zero`, `Matrix.IsMetzler.isUnit_one_sub_smul_of_colSum_eq_zero`, `Matrix.IsMetzler.isEntrywiseNonneg_inv_one_sub_smul_of_colSum_eq_zero`, `Matrix.IsMetzler.sum_inv_one_sub_smul_mulVec_of_colSum_eq_zero`.
- `NumericalAnalysis.bernoulliFun`, `NumericalAnalysis.bernoulliFun_pos`, `NumericalAnalysis.bernoulliFun_neg_sub_self`, `NumericalAnalysis.bernoulliFun_neg_eq_exp_mul`, `NumericalAnalysis.bernoulliFun_sub_one_add_half_nonneg`, `NumericalAnalysis.bernoulliFun_sub_one_add_half_le`, `NumericalAnalysis.abs_bernoulliFun_sub_one_sub_half_le`, `NumericalAnalysis.continuous_bernoulliFun`.
- `NumericalAnalysis.changCooperWeight`, `NumericalAnalysis.one_sub_mul_changCooperWeight_eq_bernoulliFun`, `NumericalAnalysis.one_add_mul_one_sub_changCooperWeight_eq_bernoulliFun_neg`, `NumericalAnalysis.changCooperWeight_neg`, `NumericalAnalysis.abs_changCooperWeight_sub_half_le`, `NumericalAnalysis.changCooperWeight_mem_Ioo`, `NumericalAnalysis.continuous_changCooperWeight`.
- `NumericalAnalysis.changCooperInterp`, `NumericalAnalysis.changCooperFlux`, `NumericalAnalysis.changCooperInterp_mem_Icc`, `NumericalAnalysis.changCooperFlux_eq_bernoulli`, `NumericalAnalysis.changCooperFlux_eq_zero_iff`, `NumericalAnalysis.changCooperFlux_integral_eq_zero_iff`, `NumericalAnalysis.abs_changCooperFlux_sub_exact_le`.
- `NumericalAnalysis.changCooper1DFluxVec`, `NumericalAnalysis.changCooper1DMatrix`, `NumericalAnalysis.isMetzler_changCooper1DMatrix`, `NumericalAnalysis.colSum_changCooper1DMatrix_eq_zero`, `NumericalAnalysis.sum_changCooper1DMatrix_mulVec_eq_zero`, `NumericalAnalysis.changCooperGibbsProfile`, `NumericalAnalysis.changCooper1DMatrix_mulVec_gibbsProfile`, `NumericalAnalysis.changCooper1DMatrix_mulVec_eq_zero_iff`, `NumericalAnalysis.changCooperWeightedInner`, `NumericalAnalysis.changCooperWeightedNorm`, `NumericalAnalysis.changCooperWeightedInner_mulVec`, `NumericalAnalysis.changCooperCrankNicolsonMatrix`, `NumericalAnalysis.changCooperCrankNicolson_weightedNorm_le`, `NumericalAnalysis.changCooperCrankNicolson_nonneg_of_diag_bound`, `NumericalAnalysis.exists_changCooperCrankNicolson_neg_fin3`.

**Literature-linked results**

- *theorem, exact match* — Column-zero-sum Metzler resolvent positivity and mass conservation, Bernoulli functional identities, exact discrete Maxwell-Boltzmann/Gibbs kernel preservation, detailed-balance self-adjointness, and quadratic entropy decay. (79 declarations; Chang & Cooper 1970; Markowich, Ringhofer & Schmeiser 1990)

**Sources**: [Markowich, Ringhofer & Schmeiser 1990](https://doi.org/10.1007/978-3-7091-6961-2), *Semiconductor Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Chang & Cooper 1970](https://doi.org/10.1016/0021-9991(70)90001-x), *A practical difference scheme for Fokker-Planck equations*


