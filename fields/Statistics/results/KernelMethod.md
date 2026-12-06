# Kernel Method

Area `PaperLib.Statistics.KernelMethod` of DeepMind's PaperLib: 9 modules, 279 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacteristicHSICMercer/BochnerCharacteristicKernel` | 28 | Bochner Characteristic Kernels, Spectral MMD Metricity, and Concrete Witnesses |
| `CharacteristicHSICMercer/HSICIndependence` | 30 | Gretton's HSIC Independence Criterion, Product Characteristicness, and Unbiased $U$-Statistics |
| `FiniteKernelRidge` | 20 | Finite-Dimensional Kernel Ridge Regression Objectives |
| `MaximumMeanDiscrepancy/BoundedDifferencesMMD` | 35 | Bounded Differences, Efron–Stein Variance, Doob-Exposure McDiarmid, and Kolmogorov Helpers |
| `MaximumMeanDiscrepancy/CharacteristicKernelMMD` | 34 | Maximum Mean Discrepancy, RKHS Duality, and Characteristic Kernels |
| `MaximumMeanDiscrepancy/TwoSampleConcentration` | 43 | Two-Sample MMD U- and V-Statistics, Bias, Variance, and Concentration |
| `RKHSInterop/AronszajnKernelBridge` | 34 | Positive-Definite Functions, Aronszajn Reproducing Kernels, and Gaussian Process Kernels |
| `RKHSInterop/MercerGaussianBridge` | 31 | Mercer Spectral Feature Maps, Kanagawa–Driscoll GP Variance Duality, and Characteristic MMD |
| `RidgeFixedPoint` | 24 | Spectral Representation and Contraction of Normalized Ridge Residual Maps |

### Bochner Characteristic Kernels, Spectral MMD Metricity, and Concrete Witnesses

`PaperLib.Statistics.KernelMethod.CharacteristicHSICMercer.BochnerCharacteristicKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/CharacteristicHSICMercer/BochnerCharacteristicKernel.lean) · 28 public theorems · 2 definitions · 941 lines

Harmonic-analytic theory of characteristic reproducing kernels on finite-dimensional real inner-product spaces and measurable spaces: the signed-measure bridge for `RKHS.mmd`, the Bochner--Fourier spectral representation of squared MMD, the Sriperumbudur--Gretton--Fukumizu-- Schölkopf--Lanckriet $L^1$ Fourier and spectral-density criteria for characteristic kernels, concrete characteristic witnesses (Gaussian RBF, Matérn via its inverse-gamma Gaussian scale mixture, and Laplace via $K_{1/2}$), and non-characteristic sharpness counterexamples. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Statistics.LauritzenHSICTukey.integrable_featureMap_of_bounded`
- `PaperLib.Statistics.LauritzenHSICTukey.mmdSq_eq_signedMeasure_kernelQuadForm`
- `PaperLib.Statistics.LauritzenHSICTukey.mmd_eq_zero_iff_of_characteristicKernel`
- `PaperLib.Statistics.LauritzenHSICTukey.mmdMetricSpace`
- `PaperLib.Statistics.LauritzenHSICTukey.bochnerCharSpectralMeasure`
- `PaperLib.Statistics.LauritzenHSICTukey.kernelMeanEmbedding_bochnerFourier_mmdFormula`
- `PaperLib.Statistics.LauritzenHSICTukey.strictlyPosFourier_kernelIsCharacteristic`
- `PaperLib.Statistics.LauritzenHSICTukey.strictlyPosSpectralDensity_kernelIsCharacteristic`
- `PaperLib.Statistics.LauritzenHSICTukey.gaussianRBF_isCharacteristicKernel`
- `PaperLib.Statistics.LauritzenHSICTukey.maternProfile_posSemidef`
- `PaperLib.Statistics.LauritzenHSICTukey.maternKernel_isCharacteristicKernel`
- `PaperLib.Statistics.LauritzenHSICTukey.laplaceKernel_isCharacteristicKernel`

**Literature-linked results**

- *theorem, exact match* — Bochner spectral representation of translation-invariant MMD², full-support Fourier criterion for characteristic kernels, and characteristicness of Gaussian RBF, Matérn, and Laplace kernels. (6 declarations; Sriperumbudur, Gretton, Fukumizu et al. 2010; Sriperumbudur, Fukumizu & Lanckriet 2011)

**Sources**: [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Sriperumbudur, Fukumizu & Lanckriet 2011](https://doi.org/10.5555/1953048.2021077), *Universality, Characteristic Kernels and RKHS Embedding of Measures*; [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*


### Gretton's HSIC Independence Criterion, Product Characteristicness, and Unbiased $U$-Statistics

`PaperLib.Statistics.KernelMethod.CharacteristicHSICMercer.HSICIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/CharacteristicHSICMercer/HSICIndependence.lean) · 30 public theorems · 11 definitions · 1,410 lines

Hilbert--Schmidt independence criterion (`hsic`, `hsicSq`) on measurable, finite-dimensional real inner-product, and finite spaces, product Bochner spectral measure and characteristicness (`bochnerMeasure_prodKernel`, `prodKernel_isCharacteristicKernel`, `hsicProductKernel_zero_iff_indep_charKernels`, `hsic_zero_iff_indep_finite`), and unbiased order-2 $\mathrm{MMD}^2$ and order-4 $\mathrm{HSIC}$ $U$-statistics (`mmdUStat`, `hsicUStat`) with permutation invariance, $O(1/n)$ variance bounds, and fourth-moment concentration inequalities.

**Public declarations** (extracted from source; the module docstring lists none)

`hsic`, `hsic_def`, `hsicSq`, `hsicSq_def`, `hsic_nonneg`, `hsicSq_nonneg`, `hsicSq_eq_zero_iff`, `hsicSq_eq_kernelQuadForm`, `hsicSq_eq_expectation_formula`, `isCharacteristicKernel_equiv_map`, `bochnerMeasure_prodKernel`, `prodKernel_withLp_isCharacteristicKernel`, `prodKernel_isCharacteristicKernel`, `hsic_zero_iff_indep_of_isCharacteristicKernel`, `hsicProductKernel_zero_iff_indep_charKernels`, `hsic_zero_iff_indep_finite`, `mmdUStatKernel`, `mmdUStatKernel_def`, `mmdUStat`, `mmdUStat_def`, `mmdUStatKernel_perm`, `mmdUStat_comp_equiv`, `integral_mmdUStat_eq`, `variance_mmdUStat_le`, `measureReal_abs_mmdUStat_sub_ge_le`, `hsicOrderedKernel`, `hsicOrderedKernel_def`, `hsicUStatKernel`, `hsicUStatKernel_def`, `hsicUStatKernel_perm`, `hsicUStat`, `hsicUStat_def`, `hsicUStat_comp_equiv`, `integral_hsicOrderedKernel_pi`, `integral_hsicUStat_eq`, `variance_hsicUStat_le`, `measureReal_abs_hsicUStat_sub_ge_le`

**Literature-linked results**

- *theorem, exact match* — Hilbert–Schmidt Independence Criterion (HSIC), characterization of statistical independence via characteristic tensor-product kernels, and unbiased U-statistic estimators with O(1/n) variance bounds. (5 declarations; Gretton, Bousquet, Smola & Schölkopf 2005; Gretton, Borgwardt, Rasch et al. 2012)

**Sources**: [Gretton, Bousquet, Smola & Schölkopf 2005](https://doi.org/10.1007/11564089_7), *Measuring Statistical Dependence with Hilbert-Schmidt Norms*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*


### Finite-Dimensional Kernel Ridge Regression Objectives

`PaperLib.Statistics.KernelMethod.FiniteKernelRidge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/FiniteKernelRidge.lean) · 20 public theorems · 3 definitions · 806 lines

This module develops finite-dimensional Kernel Ridge Regression (KRR) objectives and their variational optimality theory, bridging the abstract vector-valued reproducing kernel Hilbert space theory of `PaperLib.Analysis.PositiveDefinite.HilbertKernelRidge` and `PaperLib.Analysis.PositiveDefinite.Aronszajn` with finite real Gram-matrix and inducing-points formulations:

1. **Half-scaled RKHS objective (`PaperLib.RKHS.halfKrrObjective`)**: connects the unnormalized objective $\frac{1}{2} \sum_{i=1}^n \|f(x_i) - y_i\|^2 + \frac{\lambda}{2} \|f\|^2$ to the mean-scaled objective `RKHS.krrObjective`, the generalized regularizer objective `RKHS.regObjective`, the unique minimizer `RKHS.krrEstimator`, and the finite-sample span `RKHS.sampleSubspace`.
2. **Primal matrix objective (`PaperLib.Matrix.primalKrrObjective`)**: proves the exact evaluation identity relating `PaperLib.RKHS.halfKrrObjective` on finite kernel expansions $\sum_j K(x_j, \cdot) w_j$ to the quadratic matrix objective $\frac{1}{2} \|K w - y\|_2^2 + \frac{\lambda}{2} w^{\mathsf{T}} K w$, establishes quadratic excess decompositions, characterizes global minimizers for positive semidefinite $K$ via the normal equations $K ((K + \lambda I) w - y) = 0$ and for positive definite $K$ via the linear system $(K + \lambda I) w = y$, and links solutions of $(K + \lambda I) w^\star = y$ to `RKHS.krrEstimator`.
3. **Inducing-points matrix objective (`PaperLib.Matrix.inducingKrrObjective`)**: develops the Nyström / inducing-points objective $\frac{1}{2} \|K_{nm} w - y\|_2^2 + \frac{\lambda}{2} w^{\mathsf{T}} K_{mm} w$, proving the exact quadratic excess identity and characterizing global minimizers for positive semidefinite $K_{mm}$ via the normal equations $(K_{nm}^{\mathsf{T}} K_{nm} + \lambda K_{mm}) w = K_{nm}^{\mathsf{T}} y$.
4. **Two-point non-vacuity and sharpness witnesses**: exhibits an explicit strictly positive definite $2 \times 2$ witness linking matrix minimization to `RKHS.OfKernel`, and a singular positive semidefinite $2 \times 2$ witness showing that $(K + \lambda I) w = y$ is strictly stronger than global optimality when $K$ is merely positive semidefinite.

**Main declarations**

- `PaperLib.RKHS.halfKrrObjective`, `PaperLib.RKHS.halfKrrObjective_def`, `PaperLib.RKHS.halfKrrObjective_zero`, `PaperLib.RKHS.halfKrrObjective_eq_mul_krrObjective`, `PaperLib.RKHS.halfKrrObjective_eq_regObjective`, `PaperLib.RKHS.isMinOn_halfKrrObjective_iff_eq_krrEstimator`, `PaperLib.RKHS.mem_sampleSubspace_of_isMinOn_halfKrrObjective`.
- `PaperLib.Matrix.primalKrrObjective`, `PaperLib.Matrix.primalKrrObjective_def`, `PaperLib.Matrix.primalKrrObjective_zero`, `PaperLib.Matrix.primalKrrObjective_nonneg`, `PaperLib.Matrix.halfKrrObjective_sum_kerFun_eq_primalKrrObjective`, `PaperLib.Matrix.primalKrrObjective_eq_add_of_linsys`, `PaperLib.Matrix.isMinOn_primalKrrObjective_of_linsys`, `PaperLib.Matrix.isMinOn_primalKrrObjective_iff_normalEq`, `PaperLib.Matrix.isMinOn_primalKrrObjective_iff_linsys_of_posDef`, `PaperLib.Matrix.primalKrrObjective_representer_krrEstimator`.
- `PaperLib.Matrix.inducingKrrObjective`, `PaperLib.Matrix.inducingKrrObjective_def`, `PaperLib.Matrix.inducingKrrObjective_zero`, `PaperLib.Matrix.inducingKrrObjective_nonneg`, `PaperLib.Matrix.inducingKrrObjective_eq_add_of_normalEq`, `PaperLib.Matrix.isMinOn_inducingKrrObjective_iff_normalEq`.

**Literature-linked results**

- *theorem, exact match* — Kimeldorf–Wahba representer theorem and normal-equation characterization for finite-sample and Nyström/inducing-point kernel ridge regression. (5 declarations; Kimeldorf & Wahba 1971; Hofmann, Schölkopf & Smola 2008)

**Sources**: [Kimeldorf & Wahba 1971](https://doi.org/10.1016/0022-247x(71)90184-3), *Some results on Tchebycheffian spline functions*; [Hofmann, Schölkopf & Smola 2008](https://doi.org/10.1214/009053607000000677), *Kernel methods in machine learning*; [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*


### Bounded Differences, Efron–Stein Variance, Doob-Exposure McDiarmid, and Kolmogorov Helpers

`PaperLib.Statistics.KernelMethod.MaximumMeanDiscrepancy.BoundedDifferencesMMD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/MaximumMeanDiscrepancy/BoundedDifferencesMMD.lean) · 35 public theorems · 6 definitions · 1,216 lines

This module provides self-contained concentration inequalities and Kolmogorov feature helpers used across kernel Maximum Mean Discrepancy (MMD) theory under standard Lean axioms (`0` `sorry`, `0` custom axioms), pairing 1-to-1:

1. **Coordinatewise bounded differences (`PaperLib.ProbabilityTheory.HasBoundedDifferencesMMD`)**: coordinate oscillation predicate, global oscillation bounds, `Lᵖ` membership, and an Efron–Stein variance inequality via `TauCeti.Probability.efronStein`.
2. **Doob-exposure McDiarmid (`PaperLib.ProbabilityTheory.mcdiarmid_pi_ge_of_boundedDifferences`)**: coordinate-prefix filtration, Doob exposure martingale, conditional Hoeffding MGF bound via `TauCeti.Probability.Moments.Azuma`, and finite-product McDiarmid tail bound.
3. **Sample Kolmogorov feature means and product-measure integration**: `PaperLib.ProbabilityTheory.sampleFeatureMean`, Kolmogorov diagonal bounds, boundedness and bounded differences of scaled empirical MMD, and Fubini double-sum formulas on product measures.

**Public declarations** (extracted from source; the module docstring lists none)

`HasBoundedDifferencesMMD`, `hasBoundedDifferencesMMD_iff`, `hasBoundedDifferencesMMD_iff_update`, `HasBoundedDifferencesMMD.nonneg`, `HasBoundedDifferencesMMD.neg`, `HasBoundedDifferencesMMD.abs_sub_le_sum`, `HasBoundedDifferencesMMD.abs_le_sum_add_abs`, `HasBoundedDifferencesMMD.memLp`, `efronStein_variance_le_of_boundedDifferences`, `mcdiarmid_pi_ge_of_boundedDifferences`, `sampleFeatureMean`, `sampleFeatureMean_def`, `sampleFeatureMean_apply`, `sampleFeatureMean_zero`, `norm_kolmogorovFeature_le_sqrt`, `integrable_kolmogorovFeature_of_stronglyMeasurable_of_le`, `abs_apply_le_of_diag_le`, `norm_sum_kolmogorovFeature_sq`, `norm_smul_sampleFeatureMean_sub_sq`, `norm_sampleFeatureMean_le`, `norm_smul_sampleFeatureMean_update_sub_le`, `hasBoundedDifferencesMMD_norm_smul_sampleFeatureMean_sub`, `measurable_prod_pi_double_sum`, `measurable_norm_smul_sampleFeatureMean_sub`, `integrable_pi_pair_eval`, `integral_pi_eval_of_ne`, `integrable_prod_pi_fst`, `integrable_prod_pi_snd`, `integrable_prod_pi_cross`, `integral_prod_pi_cross`, `integral_pi_double_sum_eq`, `integral_prod_pi_fst_sum`, `integral_prod_pi_snd_sum`, `integral_prod_pi_cross_sum`, `variance_prod_pi_le_of_boundedDifferencesMMD`, `memLp_prod_pi_of_boundedDifferencesMMD`, `measureReal_sub_integral_ge_prod_pi_le`

**Literature-linked results**

- *theorem, exact match* — McDiarmid exponential bounded-differences inequality, Efron–Stein variance bound, and finite-sample concentration of empirical RKHS feature means for bounded positive-semidefinite kernels. (5 declarations; McDiarmid 1989; Efron & Stein 1981; Gretton, Borgwardt, Rasch et al. 2012)

**Sources**: [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Maximum Mean Discrepancy, RKHS Duality, and Characteristic Kernels

`PaperLib.Statistics.KernelMethod.MaximumMeanDiscrepancy.CharacteristicKernelMMD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/MaximumMeanDiscrepancy/CharacteristicKernelMMD.lean) · 34 public theorems · 7 definitions · 1,299 lines

This module develops population kernel Maximum Mean Discrepancy (MMD), RKHS unit-ball Integral Probability Metric (IPM) duality, and characteristic scalar kernels under standard Lean axioms (`0` `sorry`, `0` custom axioms), pairing 1-to-1:

1. **Population MMD and symmetry/Dirac API**: Defines `PaperLib.ProbabilityTheory.populationMMDSq` and `PaperLib.ProbabilityTheory.mmd` together with unapplied/pointwise unfolding, self-vanishing, nonnegativity, symmetry (`populationMMDSq_symm_of_posSemidef`, `mmd_comm`, `mmd_comm_of_posSemidef`), and Dirac point-mass formulas.
2. **Pseudometric triangle inequality, Kolmogorov identity, and RKHS unit-ball IPM duality**: Proves nonnegativity of `populationMMDSq` for bounded measurable positive-semidefinite kernels (`populationMMDSq_nonneg_of_posSemidef`), the general pseudometric triangle inequality (`mmd_pseudometric_triangle`), the Kolmogorov norm identity (`mmd_eq_norm_sub_kernelMeanEmbedding`), and dual RKHS unit-ball IPM duality (`mmd_eq_sSup_rkhsUnitBall`).
3. **Characteristic kernels, Bochner full-support theorem, and Gaussian RBF**: Defines `PaperLib.ProbabilityTheory.signedKernelQuadForm` and `PaperLib.ProbabilityTheory.IsCharacteristicScalarKernel` on zero-mass finite signed measures, proves metric definiteness `mmd k P Q = 0 ↔ P = Q` (`mmd_eq_zero_iff_of_characteristic`), the Bochner spectral quadratic-form identity (`signedKernelQuadForm_translationInvariant_eq`), the Bochner full-support criterion (`isCharacteristicScalarKernel_of_support_eq_univ`, `isCharacteristicScalarKernel_of_fourierInv_pos`), and characteristicity of Gaussian RBF kernels on nontrivial finite-dimensional real inner-product spaces (`isCharacteristicScalarKernel_gaussianRBF`).
4. **Non-vacuity and sharpness witnesses**: Provides internal Dirac separation and constant-kernel counterexample witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`populationMMDSq`, `populationMMDSq_def`, `populationMMDSq_apply`, `populationMMDSq_self`, `populationMMDSq_symm`, `populationMMDSq_dirac_dirac`, `populationMMDSq_symm_of_posSemidef`, `mmd`, `mmd_def`, `mmd_apply`, `mmd_self`, `mmd_nonneg`, `mmd_comm`, `mmd_comm_of_posSemidef`, `mmd_dirac_dirac`, `populationMMDSq_nonneg_of_posSemidef`, `mmd_sq_of_posSemidef`, `mmd_pseudometric_triangle`, `mmd_eq_norm_sub_kernelMeanEmbedding`, `mmd_eq_sSup_rkhsUnitBall_of_rkhs`, `mmd_eq_sSup_rkhsUnitBall`, `signedKernelQuadForm`, `signedKernelQuadForm_def`, `signedKernelQuadForm_zero`, `signedKernelQuadForm_neg`, `signedKernelQuadForm_toSignedMeasure_sub`, `IsCharacteristicScalarKernel`, `isCharacteristicScalarKernel_def`, `isCharacteristicScalarKernel_iff`, `mmd_eq_zero_iff_of_characteristic`, `signedMeasureFourierTransform`, `signedMeasureFourierTransform_def`, `signedKernelQuadForm_translationInvariant_eq`, `isCharacteristicScalarKernel_of_support_eq_univ`, `isCharacteristicScalarKernel_of_fourierInv_pos`, `isCharacteristicScalarKernel_gaussianRBF`, `isCharacteristicScalarKernel_gaussianRBF_euclidean`, `isCharacteristicScalarKernel_gaussianRBF_real`, `gaussianRBF_mmd_eq_zero_iff`

**Literature-linked results**

- *theorem, exact match* — Population Maximum Mean Discrepancy, integral probability metric (IPM) unit-ball supremum duality, RKHS mean-embedding distance identity, and Bochner Fourier characterization of characteristic kernels. (5 declarations; Gretton, Borgwardt, Rasch et al. 2012; Sriperumbudur, Gretton, Fukumizu et al. 2010)

**Sources**: [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*


### Two-Sample MMD U- and V-Statistics, Bias, Variance, and Concentration

`PaperLib.Statistics.KernelMethod.MaximumMeanDiscrepancy.TwoSampleConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/MaximumMeanDiscrepancy/TwoSampleConcentration.lean) · 43 public theorems · 7 definitions · 1,064 lines

This module develops finite-sample two-sample MMD estimators and concentration bounds under standard Lean axioms (`0` `sorry`, `0` custom axioms) in `namespace PaperLib.ProbabilityTheory`, extending `PaperLib.ProbabilityTheory.populationMMDSq`, `PaperLib.ProbabilityTheory.mmd`, `PaperLib.ProbabilityTheory.sampleFeatureMean`, and `MeasureTheory.rkhsUnitBall`, pairing 1-to-1:

1. **Two-sample U-statistic and V-statistic estimators**: Defines `twoSampleMMDUStat`, `twoSampleMMDVStat`, `twoSampleMMDVStatGen`, `twoSampleEmpiricalMMD`, and `twoSampleEmpiricalMMDGen`, together with Hilbert-space feature norm identities and sample-permutation/symmetry properties.
2. **Unbiasedness and V-statistic bias**: Proves exact unbiasedness of `twoSampleMMDUStat` (`twoSampleMMDUStat_unbiased`) and exact expectation plus `O(n⁻¹)` non-negative bias bounds for `twoSampleMMDVStat` (`twoSampleMMDVStat_expectation_eq`, `twoSampleMMDVStat_bias_le`).
3. **`O(n⁻¹)` variance bounds**: Proves bounded-differences variance bounds `twoSampleMMDUStat_variance_le` and `twoSampleMMDVStat_variance_le`.
4. **Rademacher complexity and McDiarmid finite-sample concentration**: Defines `sampleAbsRademacherComplexity` and `sampleRademacherComplexity`, proves RKHS unit-ball empirical Rademacher complexity bounds (`empiricalRademacherBound_rkhs`, `oneSidedEmpiricalRademacherBound_rkhs`), null expectation bounds (`twoSampleEmpiricalMMD_expectation_le_of_eq`), and McDiarmid exponential tail concentration (`empiricalMMD_concentration_bound`).
5. **Non-vacuity witness**: Internally verifies the Gaussian RBF sample expectation and null tail bound on standard normal samples.

**Public declarations** (extracted from source; the module docstring lists none)

`twoSampleMMDUStat`, `twoSampleMMDUStat_def`, `twoSampleMMDUStat_apply`, `twoSampleMMDUStat_zero`, `twoSampleMMDUStat_one`, `twoSampleMMDUStat_symm`, `twoSampleMMDVStat`, `twoSampleMMDVStat_def`, `twoSampleMMDVStat_apply`, `twoSampleMMDVStat_zero`, `twoSampleMMDVStat_symm`, `twoSampleMMDVStatGen`, `twoSampleMMDVStatGen_apply`, `twoSampleMMDVStatGen_eq_twoSampleMMDVStat`, `twoSampleMMDVStatGen_eq_norm_sub_sq`, `twoSampleMMDVStat_eq_norm_sub_sq`, `twoSampleMMDVStatGen_nonneg`, `twoSampleMMDVStat_nonneg`, `twoSampleMMDVStat_eq_twoSampleMMDUStat_add_diag`, `twoSampleEmpiricalMMD`, `twoSampleEmpiricalMMD_def`, `twoSampleEmpiricalMMD_apply`, `twoSampleEmpiricalMMD_nonneg`, `twoSampleEmpiricalMMD_eq_norm_sub`, `twoSampleEmpiricalMMD_triangle`, `twoSampleEmpiricalMMDGen`, `twoSampleEmpiricalMMDGen_apply`, `twoSampleEmpiricalMMDGen_nonneg`, `twoSampleEmpiricalMMDGen_eq_twoSampleEmpiricalMMD`, `twoSampleEmpiricalMMDGen_eq_norm_sub`, `twoSampleMMDUStat_unbiased`, `twoSampleMMDVStatGen_expectation_eq`, `twoSampleMMDVStat_expectation_eq`, `twoSampleMMDVStat_bias_nonneg`, `twoSampleMMDVStat_bias_le`, `twoSampleMMDUStat_variance_le`, `twoSampleMMDVStat_variance_le`, `sampleAbsRademacherComplexity`, `sampleAbsRademacherComplexity_def`, `sampleAbsRademacherComplexity_apply` …

**Literature-linked results**

- *theorem, exact match* — Unbiased U-statistic and biased V-statistic two-sample MMD estimators, RKHS unit-ball Rademacher complexity bounds, and finite-sample exponential concentration under general and equal-distribution hypotheses. (6 declarations; Gretton, Borgwardt, Rasch et al. 2012)

**Sources**: [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*


### Positive-Definite Functions, Aronszajn Reproducing Kernels, and Gaussian Process Kernels

`PaperLib.Statistics.KernelMethod.RKHSInterop.AronszajnKernelBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/RKHSInterop/AronszajnKernelBridge.lean) · 34 public theorems · 2 definitions · 665 lines

This module establishes the foundational cross-stack interoperability bridges among:

1. **Star-semigroup positive-definite functions (`TauCeti.IsPositiveDefinite`)** and Hermitian positive-semidefinite kernels (`Matrix.PosSemidef`).
2. **Gaussian-process covariance kernels (`ProbabilityTheory.IsCovarianceKernel`)**, infinite positive-semidefinite matrices, Moore–Aronszajn scalar reproducing kernel Hilbert spaces (`RKHS.OfKernel`), Kolmogorov feature maps (`Matrix.PosSemidef.KolmogorovSpace`), and centered Gaussian processes (`ProbabilityTheory.IsMeanCovGaussianProcess`).
3. **Evaluation-functional operator norms and reproducing identities** (`‖RKHS.eval H x‖ = √(re K(x, x))`, Cauchy–Schwarz pointwise bounds, and sharp attainment on kernel sections).
4. **Conic, Schur–Hadamard product, polynomial, power-series, and exponential closure** transferred uniformly across `TauCeti.IsPositiveDefinite`, `Matrix.PosSemidef`, and `ProbabilityTheory.IsCovarianceKernel`, including `RKHS.polyKernel`, `ProbabilityTheory.rbfKernel`, and `ProbabilityTheory.gaussianRBFKernel`.
5. **Kimeldorf–Wahba finite-dimensional representer equivalence for kernel ridge regression**, identically linking `RKHS.krrEstimator`, `PaperLib.RKHS.halfKrrObjective`, `PaperLib.Matrix.primalKrrObjective`, and the Gaussian-process posterior mean `ProbabilityTheory.gpRegMean`.

**Main declarations**

- `PaperLib.RKHS.RKHSInterop.isPosDefKernel_iff_tauCeti`: equivalence between `Matrix.PosSemidef` of `(x, y) ↦ F (x + star y)` and `TauCeti.IsPositiveDefinite F`.
- `PaperLib.RKHS.RKHSInterop.isCovarianceKernel_iff_posSemidef`: exact equivalence between `ProbabilityTheory.IsCovarianceKernel K` and `Matrix.PosSemidef K` on arbitrary index types.
- `PaperLib.RKHS.RKHSInterop.isCovarianceKernel_tfae`: five-way equivalence linking `ProbabilityTheory.IsCovarianceKernel`, `Matrix.PosSemidef`, operator-kernel positivity, scalar Aronszajn RKHS realization, and centered Gaussian-process realization.
- `PaperLib.RKHS.RKHSInterop.gpKernel_to_aronszajnRKHS`: canonical Moore–Aronszajn scalar RKHS realization and isometric uniqueness from a Gaussian-process covariance kernel.
- `PaperLib.RKHS.RKHSInterop.reproducingProperty_eval_norm_eq`: reproducing identity and exact operator norm `‖RKHS.eval H x‖ = √(K x x)` for scalar reproducing kernel Hilbert spaces.
- `PaperLib.RKHS.RKHSInterop.kernelClosure_schurProduct_bridge`: conic, Schur–Hadamard product, Hadamard power, polynomial, and exponential closure across GP covariance kernels and PSD matrices.
- `PaperLib.RKHS.RKHSInterop.representerTheorem_krr_equiv`: Kimeldorf–Wahba finite-dimensional representer equivalence for kernel ridge regression and exact identity with `ProbabilityTheory.gpRegMean`.

**Literature-linked results**

- *theorem, exact match* — Moore–Aronszajn correspondence and isometric uniqueness between positive-semidefinite covariance kernels and reproducing kernel Hilbert spaces, evaluation-functional norm formulas, and Schur-product/exponential kernel closure. (6 declarations; Aronszajn 1950)
- *theorem, exact match* — Equivalence between the RKHS kernel ridge regression representer solution and the Gaussian process posterior mean. (2 declarations; Kimeldorf & Wahba 1971; Kanagawa, Hennig, Sejdinovic & Sriperumbudur 2018)

**Sources**: [Aronszajn 1950](https://doi.org/10.1090/s0002-9947-1950-0051437-7), *Theory of reproducing kernels*; [Kimeldorf & Wahba 1971](https://doi.org/10.1016/0022-247x(71)90184-3), *Some results on Tchebycheffian spline functions*; [Kanagawa, Hennig, Sejdinovic & Sriperumbudur 2018](https://doi.org/10.48550/arxiv.1807.02582), *Gaussian Processes and Kernel Methods: A Review on Connections and Equivalences*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*


### Mercer Spectral Feature Maps, Kanagawa–Driscoll GP Variance Duality, and Characteristic MMD

`PaperLib.Statistics.KernelMethod.RKHSInterop.MercerGaussianBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/RKHSInterop/MercerGaussianBridge.lean) · 31 public theorems · 8 definitions · 1,244 lines

This module develops the cross-stack interoperability bridges connecting Mercer spectral expansions, Gaussian-process posterior predictive variance, worst-case reproducing kernel Hilbert space (RKHS) approximation error, and kernel maximum mean discrepancy (MMD):

1. **Universal RKHS-to-feature-space isometry and Mercer `ℓ²` feature maps**: constructs the unique linear isometry `rkhsFeatureIsometry : H →ₗᵢ[𝕜] E` sending `RKHS.kerFun H x 1 ↦ Φ x` for any complete feature realization `⟪Φ x, Φ y⟫_𝕜 = K x y`, builds the Mercer sequence-space feature map `mercerFeatureMap : X → lp (fun _ : ι ↦ ℝ) 2` with coordinates `√(ν i) * φ i x`, and bridges both compact-abelian Pontryagin Mercer expansions (`CompactAbelianMercer`) and compact-space Mercer eigenfamilies (`MercerEigenfamily`) into `ℓ²` and `IsCovarianceKernel`.
2. **Exact Kanagawa–Driscoll Gaussian-process variance / RKHS worst-case error duality**:
- In the noisy / ridge-regularized regime (`lam ≠ 0`), proves that for every linear predictor weight vector `u : ι → ℝ`, the squared worst-case error `rkhsRegWorstCaseErrorSq H Z lam u x` over the joint unit ball `{ (f, ξ) | ‖f‖² + ‖ξ‖² ≤ 1 }` equals `‖kerFun H x 1 - ∑ i, u i • kerFun H (Z i) 1‖² + lam² ‖u‖₂²`, decomposes quadratically around `ProbabilityTheory.gpDualWeights`, and attains its strict global minimum over `u : ι → ℝ` at the Gaussian-process posterior variance `ProbabilityTheory.gpRegVar k Z lam x` (`gpPosteriorVariance_eq_rkhsWorstCaseError`).
- In the noiseless interpolation regime, proves that the squared worst-case interpolation error `rkhsInterpWorstCaseErrorSq H Z x` over the RKHS unit ball equals the squared worst-case evaluation `rkhsNullDesignWorstCaseSq H Z x` over unit-ball functions vanishing on `Z`, and equals `gpInterpVar k Z x = k(x, x) - k_Z(x)ᵀ K_{ZZ}⁻¹ k_Z(x)` whenever `K_{ZZ}` is positive definite.
3. **Energy-style signed-measure quadratic form, RKHS unit-ball IPM, and characteristic metricity**: identifies `RKHS.mmd H P Q ^ 2` with `MeasureTheory.SignedMeasure.kernelQuadForm k` on `P.toSignedMeasure - Q.toSignedMeasure`, proves the exact equivalence `mmd_metric_iff_characteristicKernel` between MMD metricity on `ProbabilityMeasure X` and `MeasureTheory.SignedMeasure.IsCharacteristicKernel k`, and packages the induced metric space `characteristicMMDMetricSpace`.

**Main declarations**

- `PaperLib.RKHS.RKHSInterop.rkhsFeatureIsometry`, `PaperLib.RKHS.RKHSInterop.mercerFeatureMap`, `PaperLib.RKHS.RKHSInterop.mercerRKHSIsometry`, `PaperLib.RKHS.RKHSInterop.compactAbelianMercer_rkhsIsometry`, `PaperLib.RKHS.RKHSInterop.mercerEigenfamily_rkhsIsometry`.
- `PaperLib.RKHS.RKHSInterop.rkhsRegWorstCaseErrorSq`, `PaperLib.RKHS.RKHSInterop.gpPosteriorVariance_eq_rkhsWorstCaseError`, `PaperLib.RKHS.RKHSInterop.gpInterpVar`, `PaperLib.RKHS.RKHSInterop.rkhsInterpWorstCaseErrorSq`, `PaperLib.RKHS.RKHSInterop.rkhsNullDesignWorstCaseSq`, `PaperLib.RKHS.RKHSInterop.gpInterpVar_eq_rkhsInterpWorstCaseErrorSq`.
- `PaperLib.RKHS.RKHSInterop.mmd_sq_eq_signedMeasure_kernelQuadForm`, `PaperLib.RKHS.RKHSInterop.mmd_ipm_energy_duality`, `PaperLib.RKHS.RKHSInterop.mmd_metric_iff_characteristicKernel`, `PaperLib.RKHS.RKHSInterop.characteristicMMDMetricSpace`.

**Literature-linked results**

- *theorem, exact match* — Mercer l² spectral feature isometries, exact Kanagawa–Driscoll duality equating Gaussian-process posterior variance to worst-case squared RKHS interpolation/regularization error, and characteristic MMD metric structure. (3 declarations; Kanagawa, Hennig, Sejdinovic & Sriperumbudur 2018; Driscoll & Fornberg 2002)

**Sources**: [Kanagawa, Hennig, Sejdinovic & Sriperumbudur 2018](https://doi.org/10.48550/arxiv.1807.02582), *Gaussian Processes and Kernel Methods: A Review on Connections and Equivalences*; [Driscoll & Fornberg 2002](https://doi.org/10.1016/s0898-1221(01)00295-4), *Interpolation in the limit of increasingly flat radial basis functions*; Rasmussen & Williams 2006, *Gaussian Processes for Machine Learning*; [Steinwart & Christmann 2008](https://doi.org/10.1007/978-0-387-77242-4), *Support Vector Machines*


### Spectral Representation and Contraction of Normalized Ridge Residual Maps

`PaperLib.Statistics.KernelMethod.RidgeFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelMethod/RidgeFixedPoint.lean) · 24 public theorems · 5 definitions · 750 lines

This module develops the spectral representation, elementary rational shrinkage Lipschitz bound, and Banach contraction fixed-point theory for the normalized squared ridge regression residual iteration over finite real positive semidefinite kernel matrices.

**Main declarations**

- `PaperLib.Matrix.ridgeResidualMap`, `PaperLib.Matrix.ridgeResidualMap_def`, `PaperLib.Matrix.ridgeResidualMap_nonneg`: normalized mean squared ridge regression residual `((card n * card m)⁻¹) * ∑ j, ∑ i, (X i j - ((K * (K + (e + κ) • 1)⁻¹) *ᵥ (X · j)) i) ^ 2`.
- `PaperLib.Matrix.ridgeResidualIter`, `PaperLib.Matrix.ridgeResidualIter_zero`, `PaperLib.Matrix.ridgeResidualIter_succ`: Picard iteration `t ↦ ridgeResidualIter K X κ e₀ t` of `e ↦ ridgeResidualMap K X e κ`.
- `PaperLib.Matrix.normalizedTargetEnergy`, `PaperLib.Matrix.normalizedTargetEnergy_def`, `PaperLib.Matrix.normalizedTargetEnergy_nonneg`: normalized squared Frobenius energy of `X`.
- `PaperLib.Matrix.ridgeSpectralWeight`, `PaperLib.Matrix.ridgeSpectralWeight_nonneg`, `PaperLib.Matrix.sum_ridgeSpectralWeight`: spectral decomposition weights along the orthonormal eigenbasis of a positive semidefinite matrix `K`.
- `PaperLib.Matrix.ridgeResidualMap_eq_sum_eigenvalues`, `PaperLib.Matrix.ridgeResidualMap_le`: exact spectral expansion and energy upper bound for `K.PosSemidef` and `0 < e + κ`.
- `PaperLib.Matrix.abs_ridgeShrinkageSq_sub_le`, `PaperLib.Matrix.abs_ridgeResidualMap_sub_le`: sharp `(1 / (2 * κ))` rational Lipschitz bound for `((x + κ) / (μ + x + κ)) ^ 2` and the resulting `(normalizedTargetEnergy X / (2 * κ))` Lipschitz bound on `[0, ∞)`.
- `PaperLib.Matrix.ridgeResidualSubMap`, `PaperLib.Matrix.ridgeResidualMap_contractingWith`, `PaperLib.Matrix.existsUnique_ridgeResidualFixedPoint_of_lt`, `PaperLib.Matrix.tendsto_ridgeResidualIter_of_lt`, `PaperLib.Matrix.existsUnique_ridgeResidualFixedPoint`, `PaperLib.Matrix.tendsto_ridgeResidualIter`: Banach contraction on `Set.Ici (0 : ℝ)`, unique fixed point, and geometric convergence (including the `1 / 4` contraction rate at `κ = 2 * normalizedTargetEnergy X`).

**Literature-linked results**

- *theorem, close match* — Eigenvalue spectral representation, Banach contraction, and geometric convergence of normalized kernel ridge residual fixed-point iterations. (4 declarations; Hoerl & Kennard 1970; Hofmann, Schölkopf & Smola 2008)

**Sources**: [Hoerl & Kennard 1970](https://doi.org/10.1080/00401706.1970.10488634), *Ridge Regression: Biased Estimation for Nonorthogonal Problems*; [Hofmann, Schölkopf & Smola 2008](https://doi.org/10.1214/009053607000000677), *Kernel methods in machine learning*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Golub & Van Loan 2012](https://doi.org/10.56021/9781421407944), *Matrix Computations*


