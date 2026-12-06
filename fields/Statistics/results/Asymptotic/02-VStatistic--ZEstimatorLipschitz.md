# Asymptotic — VStatistic – ZEstimatorLipschitz

Area `PaperLib.Statistics.Asymptotic` of DeepMind's PaperLib: 99 modules, 2,321 public theorems, 406 definitions. This file is part 2 of 2 (9 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `VStatistic/Basic` | 30 | Empirical $V$-Statistics: Decomposition, Strong Laws, and Compact Uniform SLLN |
| `VStatistic/Covariance` | 26 | Non-Degenerate $V$-Statistic CLT, Feature Covariance Operator, and RKHS Separability |
| `VStatistic/Degenerate` | 4 | Degenerate Hilbert-Kernel $V$-Statistic CLT and Sharpness Witnesses |
| `VeroneseWhitney` | 55 | Veronese–Whitney Embedding and Spectral Projections on Complex Projective Space |
| `VeroneseWhitneyDerivative` | 7 | Smoothness and Fréchet Derivative of the Veronese–Whitney Farthest-Point Projection |
| `WaldWilks/Basic` | 44 | Mahalanobis Quadratic Forms, Classical Test Statistics, and Exact Chi-Squared Laws |
| `WaldWilks/Perturbation` | 10 | Matrix Consistency and Quadratic Perturbation Equivalence for Score and Wilks Tests |
| `WaldWilks/Trilogy` | 11 | Asymptotic Equivalence Trilogy and Composite Wald Limits |
| `ZEstimatorLipschitz` | 7 | Equicontinuity via Uniform Derivative Convergence and $C^1$ i.i.d. $Z$-Estimators |

### Empirical $V$-Statistics: Decomposition, Strong Laws, and Compact Uniform SLLN

`PaperLib.Statistics.Asymptotic.VStatistic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/VStatistic/Basic.lean) · 30 public theorems · 2 definitions · 1,135 lines

Flags: 1 formalization caveat

This module defines bivariate empirical $V$-statistics $V_n(h; x) = n^{-2} \sum_{i, j : \mathrm{Fin}\,n} h(x_i, x_j)$ and establishes:

1. Algebraic API, `Matrix.PosSemidef` nonnegativity, Hilbert inner-product norm-square identities, measurability/integrability under `Measure.pi`, and the exact Hoeffding decomposition into `orderedUStatistic` / `empiricalUStat 2` plus the diagonal average.
2. Pointwise continuity of $V_n(V_\theta; x)$ and dominated product-integral continuity of $\theta \mapsto \int V_\theta\,d(\mu \otimes \mu)$.
3. Compact uniform strong law of large numbers (`ae_uniform_tendsto_empiricalVStat_of_isCompact`, `ae_uniform_tendsto_empiricalVStat_of_isCompact_sSup`) and single-kernel strong laws for `empiricalVStat`, `empiricalUStat 2`, and `orderedUStatistic` under integrable diagonal envelopes, via fourth-moment Borel–Cantelli on bounded truncations, Etemadi's SLLN on $\sqrt{E(x)}$, and countable dense sup/inf brackets.

**Main declarations**

- `ProbabilityTheory.empiricalVStat`, `ProbabilityTheory.empiricalVStat_def`, `ProbabilityTheory.empiricalVStat_nonneg_of_posSemidef`, `ProbabilityTheory.empiricalVStat_inner_eq_norm_sq`, `ProbabilityTheory.mul_empiricalVStat_inner_eq_norm_sq`, `ProbabilityTheory.empiricalVStat_eq_orderedUStatistic_add_diag`, `ProbabilityTheory.empiricalVStat_eq_empiricalUStat_add_diag`.
- `ProbabilityTheory.continuousOn_empiricalVStat`, `ProbabilityTheory.continuousOn_integral_prod_of_posSemidef`, `ProbabilityTheory.continuous_integral_prod_of_locallyCompactSpace`.
- `ProbabilityTheory.ae_uniform_tendsto_empiricalVStat_of_isCompact`, `ProbabilityTheory.ae_uniform_tendsto_empiricalVStat_of_isCompact_sSup`, `ProbabilityTheory.ae_tendsto_empiricalVStat_of_posSemidef`, `ProbabilityTheory.ae_tendsto_empiricalUStat_of_posSemidef`, `ProbabilityTheory.ae_tendsto_orderedUStatistic_of_posSemidef`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [von Mises 1947](https://doi.org/10.1214/aoms/1177730385), *On the Asymptotic Distribution of Differentiable Statistical Functions*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*


### Non-Degenerate $V$-Statistic CLT, Feature Covariance Operator, and RKHS Separability

`PaperLib.Statistics.Asymptotic.VStatistic.Covariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/VStatistic/Covariance.lean) · 26 public theorems · 5 definitions · 826 lines

Flags: 3 formalization caveats

This module establishes:

1. **Non-degenerate $\sqrt{n}$-CLT** (`tendstoInDistribution_empiricalVStat`): for a symmetric kernel $h \in L^2(\mu \otimes \mu)$ with integrable diagonal, $\sqrt{n}(V_n(h; x) - \mathbb{E}[h]) \xrightarrow{d} \mathcal{N}(0, 4\,\mathrm{Var}(g_1))$.
2. **RKHS separability** (`RKHS.separableSpace_of_continuous_kernel`, `RKHS.separableSpace_of_continuous_scalar_kernel`): an RKHS over a separable topological domain with continuous kernel is separable.
3. **Trace-class feature covariance operator and spectral matching**: `covOp μ Φ` on a Hilbert space $H$, symmetry/positivity/trace-class/compactness, nonzero eigenvalue correspondence with `hilbertSchmidtIntegralCLM` on $L^2(\mu)$, `ℕ`-indexed spectral enumeration (`covEigenvalues`, `covEigenvector`) on separable $H$, Parseval expansion, and the trace identity $\sum_j \lambda_j = \int \|\Phi\|^2\,d\mu$.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_empiricalVStat`.
- `RKHS.separableSpace_of_continuous_kernel`, `RKHS.separableSpace_of_continuous_scalar_kernel`.
- `ProbabilityTheory.covOp`, `ProbabilityTheory.covOp_apply`, `ProbabilityTheory.inner_covOp`, `ProbabilityTheory.isPositive_covOp`, `ProbabilityTheory.nuclearENorm_covOp_le`, `ProbabilityTheory.covOp_mem_traceClass`, `ProbabilityTheory.isCompactOperator_covOp`.
- `ProbabilityTheory.hasEigenvector_hilbertSchmidtIntegralCLM_of_covOp`, `ProbabilityTheory.hasEigenvector_covOp_of_hilbertSchmidtIntegralCLM`.
- `ProbabilityTheory.covEigenvalues`, `ProbabilityTheory.covEigenvector`, `ProbabilityTheory.covEigenvalues_nonneg`, `ProbabilityTheory.covOp_covEigenvector`, `ProbabilityTheory.hasEigenvalue_hilbertSchmidtIntegralCLM_covEigenvalues`, `ProbabilityTheory.summable_and_tsum_covEigenvalues`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [von Mises 1947](https://doi.org/10.1214/aoms/1177730385), *On the Asymptotic Distribution of Differentiable Statistical Functions*


### Degenerate Hilbert-Kernel $V$-Statistic CLT and Sharpness Witnesses

`PaperLib.Statistics.Asymptotic.VStatistic.Degenerate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/VStatistic/Degenerate.lean) · 4 public theorems · 0 definitions · 789 lines

This module proves the degenerate $n$-scaled $V$-statistic central limit theorem for centered Hilbert-space feature maps (`tendstoInDistribution_mul_empiricalVStat_degenerate`) via finite spectral projection multivariate CLTs, uniform $L^1$ Parseval tail bounds, and Lévy characteristic-function convergence, followed by non-vacuity and sharpness witnesses on $[0, 1]$ under `unitUniformMeasure`.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_mul_empiricalVStat_degenerate`.
- `ProbabilityTheory.exists_empiricalVStat_nondegenerate_witness`, `ProbabilityTheory.exists_empiricalVStat_degenerate_witness`, `ProbabilityTheory.exists_empiricalVStat_uniformSLLN_witness`.

**Sources**: [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Koroljuk & Borovskich 1994](https://doi.org/10.1007/978-94-017-3515-5), *Theory of U-Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [von Mises 1947](https://doi.org/10.1214/aoms/1177730385), *On the Asymptotic Distribution of Differentiable Statistical Functions*; [Gregory 1977](https://doi.org/10.1214/aos/1176343744), *Large Sample Theory for U-Statistics and Tests of Fit*; [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*


### Veronese–Whitney Embedding and Spectral Projections on Complex Projective Space

`PaperLib.Statistics.Asymptotic.VeroneseWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/VeroneseWhitney.lean) · 55 public theorems · 15 definitions · 1,065 lines

This module develops the real Hilbert space of complex Hermitian matrices, Kent's real orthonormal family, the Veronese–Whitney rank-one orthogonal projector embedding of complex projective space `TauCeti.ComplexProjectiveSpace q`, and the Rayleigh–Ritz spectral characterization of Veronese–Whitney Fréchet means, antimeans, and α-nonfocal Hermitian matrices (those with a simple smallest eigenvalue).

**Main declarations**

- **Real Hilbert space of Hermitian matrices**: `ProbabilityTheory.HermitianMatrix`, `ProbabilityTheory.HermitianMatrix.unitaryConj`, `ProbabilityTheory.HermitianMatrix.norm_unitaryConj`, `ProbabilityTheory.kentBasisDiag`, `ProbabilityTheory.kentBasisSym`, `ProbabilityTheory.kentBasisSkew`, `ProbabilityTheory.inner_unitaryConj_kentBasisDiag`, `ProbabilityTheory.inner_unitaryConj_kentBasisSym`, `ProbabilityTheory.inner_unitaryConj_kentBasisSkew`.
- **Veronese–Whitney embedding**: `ProbabilityTheory.veroneseWhitneyEmbed`, `ProbabilityTheory.veroneseWhitneyEmbed_mk`, `ProbabilityTheory.veroneseWhitneyEmbed_mul_self`, `ProbabilityTheory.trace_veroneseWhitneyEmbed`, `ProbabilityTheory.norm_veroneseWhitneyEmbed`, `ProbabilityTheory.norm_veroneseWhitneyEmbed_sub_sq`, `ProbabilityTheory.veroneseWhitneyEmbed_injective`, `ProbabilityTheory.continuous_veroneseWhitneyEmbed`, `ProbabilityTheory.isClosedEmbedding_veroneseWhitneyEmbed`, `ProbabilityTheory.veroneseWhitneyEmbed_unitary_equivariant`, `ProbabilityTheory.veroneseWhitneyEmbed_specialUnitary_equivariant`.
- **Rayleigh–Ritz spectral characterization**: `ProbabilityTheory.norm_sub_veroneseWhitneyEmbed_mk_sq`, `ProbabilityTheory.minEigenvalue_le_re_dotProduct_mulVec`, `ProbabilityTheory.re_dotProduct_mulVec_le_maxEigenvalue`, `ProbabilityTheory.mem_farthestProjSet_veroneseWhitneyEmbed_iff`, `ProbabilityTheory.isAlphaNonfocal_veroneseWhitneyEmbed_iff`, `ProbabilityTheory.farthestProj_veroneseWhitneyEmbed_eq_mk_of_mem_minEigenspace`, `ProbabilityTheory.mem_nearestProjSet_veroneseWhitneyEmbed_iff`, `ProbabilityTheory.isNonfocal_veroneseWhitneyEmbed_iff`, `ProbabilityTheory.nearestProj_veroneseWhitneyEmbed_eq_mk`.

**Sources**: [Dryden & Mardia 2016](https://doi.org/10.1002/9781119072492), *Statistical Shape Analysis, with Applications in R*; [Patrangenaru & Ellingson 2015](https://doi.org/10.1201/b18969), *Nonparametric Statistics on Manifolds and Their Applications to Object Data Analysis*; [Bhattacharya & Bhattacharya 2012](https://doi.org/10.1017/cbo9781139094764), *Nonparametric Inference on Manifolds*; [Kent 1994](https://doi.org/10.1111/j.2517-6161.1994.tb01978.x), *The Complex Bingham Distribution and Shape Analysis*; [Bhattacharya & Patrangenaru 2003](https://doi.org/10.1214/aos/1046294456), *Large sample theory of intrinsic and extrinsic sample means on manifolds*; [Wang, Patrangenaru & Guo 2020](https://doi.org/10.1016/j.jmva.2020.104600), *A Central Limit Theorem for extrinsic antimeans and estimation of Veronese–Whitney means and antimeans on planar Kendall shape spaces*


### Smoothness and Fréchet Derivative of the Veronese–Whitney Farthest-Point Projection

`PaperLib.Statistics.Asymptotic.VeroneseWhitneyDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/VeroneseWhitneyDerivative.lean) · 7 public theorems · 8 definitions · 1,157 lines

Flags: 1 formalization caveat

This module establishes local $\alpha$-nonfocality and Fréchet differentiability of the farthest-point projection onto the Veronese–Whitney image of complex projective space `TauCeti.ComplexProjectiveSpace q` at Hermitian matrices with a simple smallest eigenvalue, together with its explicit spectral-gap differential operator in Kent's real orthonormal basis. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.vwFarthestFDeriv`: explicit continuous `ℝ`-linear differential operator of the farthest-point projection at a Hermitian matrix `v = u diag(eig) uᴴ` with simple smallest eigenvalue `eig 0`.

**Main results**

- `ProbabilityTheory.vwFarthestFDeriv_val`: matrix-entry evaluation of `vwFarthestFDeriv`.
- `ProbabilityTheory.eventually_isAlphaNonfocal_veroneseWhitneyEmbed`: spectral-gap perturbation showing `IsAlphaNonfocal (veroneseWhitneyEmbed q)` holds on a neighborhood of `v`.
- `ProbabilityTheory.hasFDerivAt_farthestProj_veroneseWhitneyEmbed`: Fréchet differentiability of `farthestProj (Set.range (veroneseWhitneyEmbed q))` at `v` with derivative `vwFarthestFDeriv q eig u`.
- `ProbabilityTheory.vwFarthestFDeriv_kentBasisDiag`, `ProbabilityTheory.vwFarthestFDeriv_kentBasisSym`, `ProbabilityTheory.vwFarthestFDeriv_kentBasisSkew`: action and diagonalization of `vwFarthestFDeriv q eig u` on the unitary-rotated Kent orthonormal basis.
- `ProbabilityTheory.exists_vwFarthestFDeriv_witness_cp1`: active non-vacuity witness on `ℂP¹` (`q = 1`) at `v = diag(0, 1)`.

**Sources**: [Patrangenaru & Ellingson 2015](https://doi.org/10.1201/b18969), *Nonparametric Statistics on Manifolds and Their Applications to Object Data Analysis*; [Bhattacharya & Bhattacharya 2012](https://doi.org/10.1017/cbo9781139094764), *Nonparametric Inference on Manifolds*; [Dryden & Mardia 2016](https://doi.org/10.1002/9781119072492), *Statistical Shape Analysis, with Applications in R*; [Wang, Patrangenaru & Guo 2020](https://doi.org/10.1016/j.jmva.2020.104600), *A Central Limit Theorem for extrinsic antimeans and estimation of Veronese–Whitney means and antimeans on planar Kendall shape spaces*; [Bhattacharya & Patrangenaru 2005](https://doi.org/10.1214/009053605000000093), *Large sample theory of intrinsic and extrinsic sample means on manifolds—II*; [Kent 1994](https://doi.org/10.1111/j.2517-6161.1994.tb01978.x), *The Complex Bingham Distribution and Shape Analysis*


### Mahalanobis Quadratic Forms, Classical Test Statistics, and Exact Chi-Squared Laws

`PaperLib.Statistics.Asymptotic.WaldWilks.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/WaldWilks/Basic.lean) · 44 public theorems · 6 definitions · 407 lines

Flags: 3 formalization caveats

This module defines the Euclidean quadratic forms and classical quadratic test statistics for regular finite-dimensional parametric models, together with exact whitening and central/noncentral chi-squared pushforward laws of Gaussian Mahalanobis forms:

1. **Quadratic forms and test statistics**: `matrixQuadForm`, `mahalanobisForm`, `waldStat`, `raoScoreStat`, `wilksLRStat`, and `compositeWaldStat` with definitional and `@[simp, grind =]` evaluation lemmas.
2. **Exact Gaussian whitening and chi-squared laws**: positive definiteness and symmetry of `(CFC.sqrt S)⁻¹`, `mahalanobisForm S x = ‖(CFC.sqrt S)⁻¹ x‖ ^ 2`, strict definiteness, whitening to `multivariateGaussian _ 1`, and pushforward/`HasLaw` identifications with `TauCeti.Probability.noncentralChiSquaredMeasure` and `TauCeti.Probability.chiSquaredMeasure`.

**Main declarations**

- `ProbabilityTheory.matrixQuadForm`, `ProbabilityTheory.mahalanobisForm`, `ProbabilityTheory.waldStat`, `ProbabilityTheory.raoScoreStat`, `ProbabilityTheory.wilksLRStat`, `ProbabilityTheory.compositeWaldStat`.
- `ProbabilityTheory.posDef_inv_cfcSqrt`, `ProbabilityTheory.isSymm_inv_cfcSqrt`, `ProbabilityTheory.mahalanobisForm_eq_norm_sq_inv_cfcSqrt`, `ProbabilityTheory.mahalanobisForm_nonneg`, `ProbabilityTheory.mahalanobisForm_eq_zero_iff`, `ProbabilityTheory.mahalanobisForm_pos_of_ne_zero`.
- `ProbabilityTheory.map_inv_cfcSqrt_multivariateGaussian`, `ProbabilityTheory.hasLaw_inv_cfcSqrt_multivariateGaussian`, `ProbabilityTheory.map_mahalanobisForm_multivariateGaussian`, `ProbabilityTheory.hasLaw_mahalanobisForm_multivariateGaussian`, `ProbabilityTheory.map_mahalanobisForm_multivariateGaussian_zero`, `ProbabilityTheory.hasLaw_mahalanobisForm_multivariateGaussian_zero`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Casella & Berger 1993](https://doi.org/10.1201/9781003456285), *Statistical Inference*; [Wilks 1938](https://doi.org/10.1214/aoms/1177732360), *The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses*; [Wald 1943](https://doi.org/10.1090/s0002-9947-1943-0012401-3), *Tests of Statistical Hypotheses Concerning Several Parameters When the Number of Observations is Large*; [Rao 1948](https://doi.org/10.1017/s0305004100023987), *Large sample tests of statistical hypotheses concerning several parameters with applications to problems of estimation*


### Matrix Consistency and Quadratic Perturbation Equivalence for Score and Wilks Tests

`PaperLib.Statistics.Asymptotic.WaldWilks.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/WaldWilks/Perturbation.lean) · 10 public theorems · 0 definitions · 414 lines

This module provides the convergence-in-probability perturbation toolkit for finite-dimensional matrix and quadratic forms, together with the unconditional asymptotic equivalences of the Rao score and Wilks likelihood-ratio statistics with the oracle score quadratic form and its Pitman noncentral chi-squared limit:

1. **Matrix convergence in probability**: `tendsto_measureReal_matrix_norm_sub_ge_iff_entrywise` bridges elementwise-norm and entrywise convergence in probability, and `tendsto_measureReal_abs_sub_ge_of_continuousAt` transfers entrywise convergence through maps continuous at the limit matrix.
2. **Quadratic perturbation stability**: `tendsto_measureReal_abs_inner_matrix_diff_ge`, `tendsto_measureReal_abs_add_ge`, `tendsto_measureReal_abs_sub_ge_trans`, and `tendstoInDistribution_congr_target_law` control perturbations of random quadratic forms and target laws.
3. **Unconditional score/Wilks equivalences and Pitman oracle limit**: `tendsto_measureReal_abs_raoScoreStat_sub_mahalanobisForm_ge`, `tendsto_measureReal_abs_wilksLRStat_sub_mahalanobisForm_ge`, `tendsto_measureReal_abs_raoScoreStat_sub_wilksLRStat_ge`, and `tendstoInDistribution_mahalanobisForm_score_noncentralChiSquared`.

**Main declarations**

- `ProbabilityTheory.tendsto_measureReal_matrix_norm_sub_ge_iff_entrywise`, `ProbabilityTheory.tendsto_measureReal_abs_sub_ge_of_continuousAt`, `ProbabilityTheory.tendsto_measureReal_abs_inner_matrix_diff_ge`, `ProbabilityTheory.tendsto_measureReal_abs_add_ge`, `ProbabilityTheory.tendsto_measureReal_abs_sub_ge_trans`, `ProbabilityTheory.tendstoInDistribution_congr_target_law`.
- `ProbabilityTheory.tendsto_measureReal_abs_raoScoreStat_sub_mahalanobisForm_ge`, `ProbabilityTheory.tendsto_measureReal_abs_wilksLRStat_sub_mahalanobisForm_ge`, `ProbabilityTheory.tendsto_measureReal_abs_raoScoreStat_sub_wilksLRStat_ge`, `ProbabilityTheory.tendstoInDistribution_mahalanobisForm_score_noncentralChiSquared`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Wilks 1938](https://doi.org/10.1214/aoms/1177732360), *The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses*; [Rao 1948](https://doi.org/10.1017/s0305004100023987), *Large sample tests of statistical hypotheses concerning several parameters with applications to problems of estimation*


### Asymptotic Equivalence Trilogy and Composite Wald Limits

`PaperLib.Statistics.Asymptotic.WaldWilks.Trilogy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/WaldWilks/Trilogy.lean) · 11 public theorems · 0 definitions · 543 lines

This module establishes the asymptotic equivalence of the Wald, Rao score, and Wilks likelihood-ratio tests under both null and Pitman local alternatives, together with smooth composite constraint Wald tests:

1. **Wald equivalence and full pairwise trilogy**: `tendsto_measureReal_abs_waldStat_sub_mahalanobisForm_ge`, `tendsto_measureReal_abs_waldStat_sub_raoScoreStat_ge`, and `tendsto_measureReal_abs_waldStat_sub_wilksLRStat_ge`.
2. **Pitman noncentral and null central chi-squared limits**: `tendstoInDistribution_waldStat_noncentralChiSquared`, `tendstoInDistribution_raoScoreStat_noncentralChiSquared`, `tendstoInDistribution_wilksLRStat_noncentralChiSquared`, their central chi-squared specializations at `h = 0`, and the composite constraint Wald limits `tendstoInDistribution_compositeWaldStat_noncentralChiSquared` and `tendstoInDistribution_compositeWaldStat_chiSquared`.

**Main declarations**

- `ProbabilityTheory.tendsto_measureReal_abs_waldStat_sub_mahalanobisForm_ge`, `ProbabilityTheory.tendsto_measureReal_abs_waldStat_sub_raoScoreStat_ge`, `ProbabilityTheory.tendsto_measureReal_abs_waldStat_sub_wilksLRStat_ge`.
- `ProbabilityTheory.tendstoInDistribution_waldStat_noncentralChiSquared`, `ProbabilityTheory.tendstoInDistribution_raoScoreStat_noncentralChiSquared`, `ProbabilityTheory.tendstoInDistribution_wilksLRStat_noncentralChiSquared`, `ProbabilityTheory.tendstoInDistribution_waldStat_chiSquared`, `ProbabilityTheory.tendstoInDistribution_raoScoreStat_chiSquared`, `ProbabilityTheory.tendstoInDistribution_wilksLRStat_chiSquared`.
- `ProbabilityTheory.tendstoInDistribution_compositeWaldStat_noncentralChiSquared`, `ProbabilityTheory.tendstoInDistribution_compositeWaldStat_chiSquared`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann 1999](https://doi.org/10.1007/b98855), *Elements of Large-Sample Theory*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*; [Wilks 1938](https://doi.org/10.1214/aoms/1177732360), *The Large-Sample Distribution of the Likelihood Ratio for Testing Composite Hypotheses*; [Wald 1943](https://doi.org/10.1090/s0002-9947-1943-0012401-3), *Tests of Statistical Hypotheses Concerning Several Parameters When the Number of Observations is Large*; [Rao 1948](https://doi.org/10.1017/s0305004100023987), *Large sample tests of statistical hypotheses concerning several parameters with applications to problems of estimation*


### Equicontinuity via Uniform Derivative Convergence and $C^1$ i.i.d. $Z$-Estimators

`PaperLib.Statistics.Asymptotic.ZEstimatorLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Asymptotic/ZEstimatorLipschitz.lean) · 7 public theorems · 1 definitions · 1,421 lines

This module bridges continuous-family uniform laws of large numbers and Fréchet mean-value control to establish the Bahadur representation and Huber sandwich asymptotic normality for $C^1$ i.i.d. $Z$-estimators:

1. **Mean-value stochastic equicontinuity bridge**: `ProbabilityTheory.hequicont_of_uniform_tendsto_fderiv` deduces the $o_P(r_i^{-1} + \lVert \hat\theta_i - \theta_0 \rVert)$ stochastic equicontinuity remainder bound from consistency of $\hat\theta_i$ and uniform convergence in probability of Fréchet derivatives on a closed ball around $\theta_0$, without measurability of the supremum event.
2. **Banach-space continuous-family uniform SLLN**: `ProbabilityTheory.ae_uniform_tendsto_sampleAvg_of_continuousOn` and `ProbabilityTheory.tendsto_measureReal_sup_sampleAvg_of_continuousOn` prove Jennrich--Ferguson almost-sure and in-probability uniform convergence of sample averages on compact parameter sets into separable Banach spaces via countable dense oscillations, dominated convergence, and Etemadi's Banach-space strong law.
3. **$C^1$ i.i.d. $Z$-estimator Bahadur and Huber sandwich theorems**: `ProbabilityTheory.tendsto_bahadur_representation_of_c1_iid` and `ProbabilityTheory.tendstoInDistribution_huber_sandwich_of_c1_iid` combine Leibniz differentiation under the expectation, the continuous-family uniform SLLN for derivatives, the mean-value equicontinuity bridge, and the multivariate Lindeberg--Lévy central limit theorem.
4. **Sharpness counterexamples**: counterexamples showing necessity of uniform derivative convergence on a neighborhood and compactness of the parameter domain.

**Main declarations**

- `ProbabilityTheory.hequicont_of_uniform_tendsto_fderiv`
- `ProbabilityTheory.ae_uniform_tendsto_sampleAvg_of_continuousOn`
- `ProbabilityTheory.tendsto_measureReal_sup_sampleAvg_of_continuousOn`
- `ProbabilityTheory.tendsto_bahadur_representation_of_c1_iid`
- `ProbabilityTheory.tendstoInDistribution_huber_sandwich_of_c1_iid`
- `ProbabilityTheory.exists_not_hequicont_of_uniform_tendsto_pointwise_fderiv`
- `ProbabilityTheory.exists_pointwise_slln_not_uniform_noncompact`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Newey & McFadden 1994](https://doi.org/10.1016/s1573-4412(05)80005-4), *Chapter 36 Large sample estimation and hypothesis testing*; [Jennrich 1969](https://doi.org/10.1214/aoms/1177697731), *Asymptotic Properties of Non-Linear Least Squares Estimators*; [Etemadi 1981](https://doi.org/10.1007/bf01013465), *An elementary proof of the strong law of large numbers*


