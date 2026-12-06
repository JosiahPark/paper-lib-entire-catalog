# Dependence

Area `PaperLib.Statistics.Dependence` of DeepMind's PaperLib: 43 modules, 1,337 public theorems, 181 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AhlswedeDaykin` | 2 | Continuous Ahlswede–Daykin Four-Functions Theorem on Product Measures |
| `BivariateDependence` | 49 | Bivariate Dependence Orderings, Holland--Wang Criterion, and Dependence Hierarchy |
| `CanonicalCorrelation` | 44 | Canonical Correlation Analysis: Block Covariance Bounds, Whitened SVD, and Uniqueness |
| `Chatterjee` | 60 | Dette–Siburg–Stoimenov Regression Dependence and Chatterjee's Coefficient |
| `Concordance/ArchimedeanKendall` | 21 | Survival Representation and Genest–MacKay Theorem for Archimedean Kendall's Tau |
| `Concordance/CaperaaGenest` | 22 | Capéraà--Genest Concordance Inequality for Positively Dependent Laws |
| `Concordance/GaussianConcordance` | 6 | Greiner's Equality, Moran's Equality, and Monotone Invariance of Rank Correlations |
| `Concordance/GaussianKendall` | 46 | Bivariate Normal Law, Plackett–Slepian Identity, Greiner's Formula, and Gaussian Kendall Tau |
| `Concordance/GradeCorrelation` | 12 | Boundary Characterizations, Population Grade Correlation, and Hoeffding's Grade Identity |
| `Concordance/Kendall` | 29 | Kendall's Tau, Strict Monotone Invariance, Extremal Couplings, and U-Statistics |
| `Concordance/KendallTauB` | 21 | Tie-Adjusted Finite Kendall's Tau-b Rank Correlation |
| `Concordance/Spearman` | 23 | Copula Spearman's Rho and Schweizer–Wolff's Sigma |
| `Concordance/SpearmanMatrix` | 52 | Spearman Grade Correlation Matrices, Topology, Convexity, and Latent Uniform Factors |
| `Copula/Basic` | 65 | Bivariate Copulas, Fréchet–Hoeffding Bounds, Lipschitz Continuity, and Duality |
| `Copula/Gaussian` | 39 | Bivariate Gaussian Copula, Greiner's Identity, and Conditional CDF Kernel |
| `Copula/InvertedExtremeValue` | 39 | Inverted-Logistic Extreme-Value Survival Copula on Standard Laplace Margins |
| `Copula/Reflection` | 26 | Coordinate Reflections of Bivariate Copulas and Mixed-Monotonicity Sklar Duality |
| `Copula/Sklar` | 34 | Bivariate CDFs, Quantile Couplings, and Sklar's Theorem |
| `Copula/SurvivalSklar` | 41 | Survival Sklar's Theorem, Density Factorization, and Copula Convolutions |
| `CopulaFunctionals` | 36 | Copula Rank and Regression Dependence Functionals |
| `Correlation` | 59 | Linear Correlation, Independent-Copy Symmetrization, and Monotone Association |
| `DistanceCorrelation` | 71 | Empirical Distance Covariance and Distance Correlation |
| `DistanceCovariance` | 28 | Székely–Rizzo–Bakirov Distance Covariance and Independence Characterization |
| `DistanceCovariance/Basic` | 25 | Population Distance Covariance, Independence Characterization, and Empirical Identity |
| `DistanceCovariance/Consistency` | 4 | Strong and Perturbed Consistency of Sample Distance Covariance |
| `DistanceCovariance/Continuity` | 7 | Sequential Continuity and $L^1$-Perturbation Stability of Distance Covariance |
| `DistanceCovariance/Sample` | 5 | Reindexing Invariance and $V$-Statistic Expansion of Sample Distance Covariance |
| `DistanceCovariance/Weight` | 18 | Singular Cosine-Weight Subordination Identity for Distance Covariance |
| `LowerOrthant` | 66 | Multidimensional Lower and Upper Orthant Dependence |
| `MaximalCorrelation` | 26 | Hirschfeld–Gebelein–Rényi Maximal Correlation and Standardized Least Squares |
| `OrderStatisticMarginals` | 2 | Marginal Pushforward Densities of Order Statistics |
| `OrderStatistics` | 42 | Order Statistics Joint Densities and Conditional Dependence |
| `OrderStatisticsAssociation` | 21 | Association of Order Statistics and Parametric Stochastic Domination |
| `Quadrant/Basic` | 38 | Positive and Negative Quadrant Dependence, Survival Duality, and Copula Order |
| `Quadrant/Examples` | 38 | Quadrant Dependence Counterexamples, Nontrivial Witnesses, and Hierarchy Strictness |
| `Quadrant/Hoeffding` | 12 | Hoeffding's Covariance Identity and Lehmann's Uncorrelatedness–Independence Theorem |
| `Quadrant/Orthant` | 67 | Multivariate Orthant Dependence, Bivariate Duality, and Parallel Inclusion–Exclusion |
| `RadialCosineKernel` | 19 | Székely Radial Cosine and Capped Singular Kernels |
| `RegressionDependence` | 47 | Positive Regression Dependence on a Subset (PRDS) |
| `SampleSpearman` | 37 | Finite-Sample Midranks and Spearman Rank Correlation |
| `TotalPositivity` | 25 | Bivariate and Multivariate Total Positivity of Order Two ($\mathrm{TP}_2$ / $\mathrm{MTP}_2$) |
| `TotalPositivityClosure` | 7 | Closure Properties of Multivariate Total Positivity of Order Two ($\mathrm{MTP}_2$) |
| `UniformSpacings` | 6 | Uniform Order-Statistic Marginal and Spacing Distributions |

### Continuous Ahlswede–Daykin Four-Functions Theorem on Product Measures

`PaperLib.Statistics.Dependence.AhlswedeDaykin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/AhlswedeDaykin.lean) · 2 public theorems · 1 definitions · 1,245 lines

Continuous extensions of the Ahlswede–Daykin four-functions inequality (Ahlswede and Daykin 1978) to $\sigma$-finite Borel measures on $\mathbb{R}$ and product measures $\bigotimes_{i=0}^{d-1} \mu_i$ on $\mathbb{R}^d$:

- `ProbabilityTheory.lintegral_mul_le_of_four_functions_one`: one-dimensional continuous Ahlswede–Daykin inequality for measurable functions $f_1, f_2, f_3, f_4 : \mathbb{R} \to [0, \infty]$ with respect to any $\sigma$-finite measure $\mu$ on $\mathbb{R}$.
- `ProbabilityTheory.lintegral_pi_mul_le_of_four_functions`: multivariate continuous Ahlswede–Daykin inequality on `(Fin d → ℝ, Measure.pi μ)` for any family of $\sigma$-finite Borel measures $\mu : \mathrm{Fin}\,d \to \mathrm{Measure}\,\mathbb{R}$.

**Public declarations** (extracted from source; the module docstring lists none)

`lintegral_mul_le_of_four_functions_one`, `lintegral_pi_mul_le_of_four_functions`

**Sources**: [Ahlswede & Daykin 1978](https://doi.org/10.1007/bf00536201), *An inequality for the weights of two families of sets, their unions and intersections*; [Karlin & Rinott 1980](https://doi.org/10.1016/0047-259x(80)90065-2), *Classes of orderings of measures and related correlation inequalities. I. Multivariate totally positive distributions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Bivariate Dependence Orderings, Holland--Wang Criterion, and Dependence Hierarchy

`PaperLib.Statistics.Dependence.BivariateDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/BivariateDependence.lean) · 49 public theorems · 9 definitions · 875 lines

Flags: 1 formalization caveat

This module develops planar positive dependence orderings beyond quadrant dependence, the Holland--Wang mixed partial derivative criterion for total positivity of order 2 (`TP₂`), the implication chain from `TP₂` densities and CDFs through left-corner-set decreasing (`LCSD`), left-tail decreasing (`LTD`), and positive regression dependence (`PRD`) down to positive quadrant dependence (`PQD`), and concrete continuous bivariate FGM exponential witnesses:

1. **Planar Dependence Orderings (`TP₂`, `LCSD`, `LTD`, `PRD`)**: `IsTP2Density` (bridged to `TauCeti.IsTP2On`), `IsTP2Cdf`, `IsLeftTailDecreasing`, `IsLeftCornerSetDecreasing`, conditional-probability division equivalences, product/swap closure laws, and `IsPosRegressionDepKernel`.
2. **Holland--Wang Criterion and Dependence Hierarchy**: `isTP2Density_of_nonneg_mixedDeriv_log`, `isTP2Cdf_of_withDensity`, and `TP₂ density → TP₂ CDF → LCSD → LTD → PQD` plus `PRD → LTD → PQD`.
3. **Concrete Continuous Witnesses**: Bivariate exponential FGM densities `fgmExpDensity` and probability measures `fgmExpMeasure` realizing the `TP₂ → LCSD → LTD → PQD` hierarchy.

**Main declarations**

- `ProbabilityTheory.IsTP2Density`, `ProbabilityTheory.IsTP2Cdf`, `ProbabilityTheory.IsLeftTailDecreasing`, `ProbabilityTheory.IsLeftCornerSetDecreasing`, `ProbabilityTheory.IsPosRegressionDepKernel`: planar dependence orderings and kernels.
- `ProbabilityTheory.isTP2Density_iff_isTP2On`, `ProbabilityTheory.isTP2Cdf_iff_isTP2On`: equivalences with `TauCeti.IsTP2On` on `Set.univ × Set.univ`.
- `ProbabilityTheory.isLeftTailDecreasing_iff_div`, `ProbabilityTheory.isLeftCornerSetDecreasing_iff_div`: conditional probability ratio equivalences.
- `ProbabilityTheory.isTP2Density_of_nonneg_mixedDeriv_log`, `ProbabilityTheory.isTP2Cdf_of_withDensity`: Holland--Wang criterion and density-to-CDF theorem.
- `ProbabilityTheory.isLeftCornerSetDecreasing_of_isTP2Cdf`, `ProbabilityTheory.isLeftTailDecreasing_of_isLeftCornerSetDecreasing`, `ProbabilityTheory.isPosQuadrantDep_of_isLeftTailDecreasing`: planar dependence hierarchy.
- `ProbabilityTheory.isLeftTailDecreasing_of_isPosRegressionDepKernel`, `ProbabilityTheory.isPosQuadrantDep_of_isPosRegressionDepKernel`: PRD-to-LTD-to-PQD bridges.
- `ProbabilityTheory.fgmExpDensity`, `ProbabilityTheory.fgmExpMeasure`, `ProbabilityTheory.fgmExpMeasure_hierarchy`: concrete `TP₂ → LCSD → LTD → PQD` witnesses.

**Sources**: [Holland & Wang 1987](https://doi.org/10.1080/03610928708829408), *Dependence function for continuous bivariate densities*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Karlin & Rinott 1980](https://doi.org/10.1016/0047-259x(80)90065-2), *Classes of orderings of measures and related correlation inequalities. I. Multivariate totally positive distributions*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*


### Canonical Correlation Analysis: Block Covariance Bounds, Whitened SVD, and Uniqueness

`PaperLib.Statistics.Dependence.CanonicalCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/CanonicalCorrelation.lean) · 44 public theorems · 4 definitions · 983 lines

Flags: 1 formalization caveat

This module formalizes the finite-dimensional matrix theory of Canonical Correlation Analysis (CCA) for pairs of real vectors inside `namespace Matrix`:

1. **Variational CCA objective and block PSD Cauchy–Schwarz**: `Matrix.ccaVariationalObj`, `(fromBlocks SX SXY SXYᵀ SY).PosSemidef → (α ⬝ᵥ SXY *ᵥ β) ^ 2 ≤ (α ⬝ᵥ SX *ᵥ α) * (β ⬝ᵥ SY *ᵥ β)`, and `|Matrix.ccaVariationalObj SX SY SXY α β| ≤ 1`.
2. **Rank-`r` CCA decomposition and canonical correlations**: `Matrix.ccaCorrelation`, `Matrix.IsCCADecomp`, and the leading eigengap predicate `Matrix.HasLeadingCCAGap` (handling both `r = 1` via `ε < Λ 0` and `r ≥ 2` via `ε < Λ 0 - Λ 1`).
3. **Whitening equivalence, existence, variational optimality, and sign-flip uniqueness**: bridging `IsCCADecomp` on `(SX, SY, SXY)` to `CompactSVD.IsOrderedThinSVD` of the whitened cross-covariance `posDefInvSqrt SX * SXY * posDefInvSqrt SY` via `Matrix.covSqrt`, giving rank equality, unconditional existence `Matrix.exists_isCCADecomp_of_rank`, canonical correlation uniqueness, variational optimality of `(U · 0, V · 0)`, and uniqueness of the leading canonical direction pair up to a simultaneous sign flip under `HasLeadingCCAGap`.
4. **Non-vacuity and sharpness witnesses (`Fin 2`)**: an explicit `2 × 2` strictly gapped PSD CCA system and a tied-spectrum `Fin 2` counterexample showing necessity of the eigengap.

**Public declarations** (extracted from source; the module docstring lists none)

`ccaVariationalObj`, `ccaVariationalObj_def`, `ccaVariationalObj_neg_left`, `ccaVariationalObj_neg_right`, `ccaVariationalObj_neg_neg`, `PosSemidef.dotProduct_mulVec_fromBlocks_left_nonneg`, `PosSemidef.dotProduct_mulVec_fromBlocks_right_nonneg`, `PosSemidef.dotProduct_mulVec_offDiag_sq_le`, `PosSemidef.abs_dotProduct_mulVec_offDiag_le_sqrt_mul`, `PosSemidef.abs_ccaVariationalObj_le_one`, `ccaCorrelation`, `ccaCorrelation_def`, `ccaCorrelation_nonneg`, `ccaCorrelation_antitone`, `ccaCorrelation_zero_eq_spectralNorm`, `IsCCADecomp`, `isCCADecomp_def`, `isCCADecomp_iff`, `HasLeadingCCAGap`, `hasLeadingCCAGap_zero`, `hasLeadingCCAGap_one`, `hasLeadingCCAGap_add_two`, `HasLeadingCCAGap.rank_pos`, `HasLeadingCCAGap.mono`, `HasLeadingCCAGap.leading_gt`, `HasLeadingCCAGap.sub_lt`, `IsCCADecomp.isOrthonormalCols_covSqrt_mul_left`, `IsCCADecomp.isOrthonormalCols_covSqrt_mul_right`, `IsCCADecomp.le_height`, `IsCCADecomp.le_width`, `IsCCADecomp.le_min`, `IsCCADecomp.whiten_eq_eval`, `IsCCADecomp.whiten_isCompactSVD`, `IsCCADecomp.exists_isOrderedThinSVD_whiten`, `IsCCADecomp.rank_eq`, `IsCCADecomp.singularValues_eq`, `IsCCADecomp.singularValues_unique`, `exists_isCCADecomp_of_rank`, `IsCCADecomp.abs_dotProduct_mulVec_le`, `IsCCADecomp.abs_ccaVariationalObj_le` …

**Sources**: [Hotelling 1936](https://doi.org/10.1093/biomet/28.3-4.321), *RELATIONS BETWEEN TWO SETS OF VARIATES*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Dette–Siburg–Stoimenov Regression Dependence and Chatterjee's Coefficient

`PaperLib.Statistics.Dependence.Chatterjee` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Chatterjee.lean) · 60 public theorems · 7 definitions · 1,382 lines

Flags: 1 formalization caveat

This module develops the Dette–Siburg–Stoimenov copula regression dependence coefficient `ProbabilityTheory.Copula.detteSiburgStoimenov` and Chatterjee's population dependence coefficient `ProbabilityTheory.chatterjeeXi`, proving their sharp `[0, 1]` bounds, independence and functional dependence characterizations, canonical evaluations, and population coincidence under atom-free marginals:

1. **Copula Horizontal Partials and Dette–Siburg–Stoimenov Dependence**: Pointwise horizontal derivative `ProbabilityTheory.Copula.firstPartial`, joint Borel measurability, `[0, 1]` bounds, horizontal fundamental theorem of calculus via `1`-Lipschitz absolute continuity, squared-partial energy `ProbabilityTheory.Copula.firstPartialSqIntegral`, iterated-integral representations, unconditional sharp `[0, 1]` bounds and independence characterization `C.detteSiburgStoimenov = 0 ↔ C = Copula.indep`, bivariate law wrapper `ProbabilityTheory.detteSiburgStoimenovCorr`, and closed-form evaluations on `indep`, `frechetUpper`, `frechetLower`, and `fgm`.
2. **Chatterjee's Population Dependence Coefficient**: Conditional-variance numerator `ProbabilityTheory.chatterjeeNumer`, marginal-variance denominator `ProbabilityTheory.chatterjeeDenom`, ratio `ProbabilityTheory.chatterjeeXi`, Pythagorean law of total variance and conditional variance contraction, `[0, 1]` range bounds, exact atom-free denominator `1 / 6`, vanishing under independence, and attainment of `1` under measurable functional dependence `Y =ᵐ[P] f ∘ X`.
3. **Coincidence with Dette–Siburg–Stoimenov Dependence**: Identification `chatterjeeXi P X Y = C.detteSiburgStoimenov` when `C.firstPartial` realizes the conditional CDF given `X` under atom-free marginals, instantiated unconditionally on independent atom-free pairs and on comonotonic `(X, X)`.

**Main declarations**

- `ProbabilityTheory.Copula.firstPartial`, `ProbabilityTheory.Copula.firstPartialSqIntegral`, `ProbabilityTheory.Copula.detteSiburgStoimenov`, `ProbabilityTheory.detteSiburgStoimenovCorr`: horizontal copula partial derivative, squared-partial energy, and Dette–Siburg–Stoimenov regression dependence.
- `ProbabilityTheory.Copula.firstPartial_nonneg`, `ProbabilityTheory.Copula.firstPartial_le_one`, `ProbabilityTheory.Copula.setIntegral_firstPartial_Icc`, `ProbabilityTheory.Copula.detteSiburgStoimenov_mem_Icc`, `ProbabilityTheory.Copula.detteSiburgStoimenov_eq_zero_iff`: pointwise `[0, 1]` bounds, horizontal fundamental theorem of calculus, sharp `[0, 1]` range, and unconditional independence characterization.
- `ProbabilityTheory.Copula.detteSiburgStoimenov_indep`, `ProbabilityTheory.Copula.detteSiburgStoimenov_frechetUpper`, `ProbabilityTheory.Copula.detteSiburgStoimenov_frechetLower`, `ProbabilityTheory.Copula.detteSiburgStoimenov_fgm`: exact values on canonical copulas.
- `ProbabilityTheory.chatterjeeNumer`, `ProbabilityTheory.chatterjeeDenom`, `ProbabilityTheory.chatterjeeXi`: Chatterjee's population dependence coefficient.
- `ProbabilityTheory.variance_condExp_add_variance_sub`, `ProbabilityTheory.variance_condExp_le`, `ProbabilityTheory.chatterjeeXi_mem_Icc`, `ProbabilityTheory.chatterjeeDenom_eq_one_div_six`, `ProbabilityTheory.IndepFun.chatterjeeXi_eq_zero`, `ProbabilityTheory.chatterjeeXi_eq_one_of_ae_eq_comp`: total variance contraction, `[0, 1]` bounds, atom-free denominator `1 / 6`, independence vanishing, and functional dependence `= 1`.
- `ProbabilityTheory.chatterjeeXi_eq_detteSiburgStoimenov`, `ProbabilityTheory.chatterjeeXi_eq_detteSiburgStoimenov_of_indepFun`, `ProbabilityTheory.chatterjeeXi_self_eq_detteSiburgStoimenov_frechetUpper`: coincidence between Chatterjee's coefficient and Dette–Siburg–Stoimenov dependence with independent and comonotonic instantiations.

**Sources**: [Dette, Siburg & Stoimenov 2012](https://doi.org/10.1111/j.1467-9469.2011.00767.x), *A Copula‐Based Non‐parametric Measure of Regression Dependence*; [Chatterjee 2020](https://doi.org/10.1080/01621459.2020.1758115), *A New Coefficient of Correlation*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Survival Representation and Genest–MacKay Theorem for Archimedean Kendall's Tau

`PaperLib.Statistics.Dependence.Concordance.ArchimedeanKendall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/ArchimedeanKendall.lean) · 21 public theorems · 1 definitions · 1,066 lines

Flags: 1 formalization caveat

This module establishes the upper-quadrant survival and lower-quadrant CDF expectation formulas for population Kendall's tau under atom-free marginals, survival-copula determination of Kendall's tau, derivative asymptotics for `C²` strict Laplace-type Archimedean generators, the canonical Archimedean survival-density law, the Genest–MacKay integral formula for Kendall's tau of strict Archimedean copulas, and explicit evaluations for the Clayton and independence families.

**Main declarations**

- `ProbabilityTheory.kendallTau_eq_four_mul_integral_jointSurvival_sub_one`, `ProbabilityTheory.kendallTau_eq_four_mul_integral_jointCdf_sub_one`: expectation representations `τ(π) = 4 ∫ S_π dπ - 1 = 4 ∫ F_π dπ - 1` for atom-free marginals.
- `ProbabilityTheory.eq_kendallTau_of_sklarCopula_eq_survival`, `ProbabilityTheory.eq_kendallTau_of_sklarCopula_survival_eq`: survival-copula invariance and determination of Kendall's tau.
- `ProbabilityTheory.IsStrictLaplaceGenerator.deriv_nonpos`, `ProbabilityTheory.IsStrictLaplaceGenerator.monotoneOn_deriv`, `ProbabilityTheory.IsStrictLaplaceGenerator.deriv2_nonneg`, `ProbabilityTheory.IsStrictLaplaceGenerator.tendsto_deriv_atTop`, `ProbabilityTheory.IsStrictLaplaceGenerator.tendsto_mul_deriv_atTop`, `ProbabilityTheory.IsStrictLaplaceGenerator.tendsto_mul_deriv_nhdsGT_zero`: automatic sign and boundary-decay asymptotics for `C²` strict Laplace-type generators.
- `ProbabilityTheory.archimedeanSurvivalMeasure`, `ProbabilityTheory.jointSurvival_archimedeanSurvivalMeasure`, `ProbabilityTheory.isProbabilityMeasure_archimedeanSurvivalMeasure`, `ProbabilityTheory.sklarCopula_survival_archimedeanSurvivalMeasure`: canonical planar law with density `ψ''(x + y)` on `(0, ∞)²` realizing `Copula.ofStrictLaplace ψ hψ` as its survival copula.
- `ProbabilityTheory.kendallTau_of_sklarCopula_ofStrictLaplace`, `ProbabilityTheory.kendallTau_of_sklarCopula_survival_ofStrictLaplace`: Genest–MacKay theorem `τ(π) = 1 - 4 ∫_0^∞ s (ψ'(s))² ds` for Sklar copulas and survival copulas.
- `ProbabilityTheory.kendallTau_of_sklarCopula_clayton`, `ProbabilityTheory.kendallTau_of_sklarCopula_survival_clayton`, `ProbabilityTheory.kendallTau_of_sklarCopula_survival_clayton_inv`, `ProbabilityTheory.one_sub_four_mul_integral_expLaplaceGen_deriv_sq`: explicit Clayton evaluations `θ / (2 + θ)` and `1 / (1 + 2 γ)`, and independence verification on `expLaplaceGen`.

**Sources**: [Genest & MacKay 1986](https://doi.org/10.1080/00031305.1986.10475414), *The Joy of Copulas: Bivariate Distributions with Uniform Marginals*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Kendall 1938](https://doi.org/10.1093/biomet/30.1-2.81), *A NEW MEASURE OF RANK CORRELATION*


### Capéraà--Genest Concordance Inequality for Positively Dependent Laws

`PaperLib.Statistics.Dependence.Concordance.CaperaaGenest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/CaperaaGenest.lean) · 22 public theorems · 4 definitions · 1,253 lines

This module formalizes the Capéraà--Genest concordance identity and inequality comparing Kendall's `τ` and Spearman's `ρ` for bivariate copulas and continuous bivariate probability laws under tail-monotonicity and total positivity of order 2 (`TP₂`):

1. **Copula Tail-Monotonicity Predicates**: Left-tail decreasing (`Copula.IsLeftTailDecreasing`) and right-tail increasing (`Copula.IsRightTailIncreasing`) copulas, survival-copula duality, positive quadrant dominance `Copula.indep ≤ C`, and measure-to-copula bridges via Sklar's theorem.
2. **Capéraà--Genest Gap Kernel and Exact Concordance Identity**: The continuous kernel `Copula.caperaaGenestGap`, its pointwise nonnegativity and strict interior positivity away from independence under `LTD + RTI`, and the exact integral representation `(sklarCopula π).spearmanRho - kendallTau π = 8 * ∫ z, G(F₁(z₁), F₂(z₂)) dπ(z)`.
3. **Concordance Bounds and `TP₂` Consequences**: Nonnegativity `0 ≤ kendallTau π` under `Copula.indep ≤ sklarCopula π`, the non-strict and strict inequalities `0 ≤ kendallTau π ≤ (sklarCopula π).spearmanRho` and `0 < kendallTau π < (sklarCopula π).spearmanRho` under `LTD + RTI` and under planar `TP₂` densities, together with Farlie--Gumbel--Morgenstern exponential witnesses and sharpness at independence and countermonotonicity.

**Main declarations**

- `ProbabilityTheory.Copula.IsLeftTailDecreasing`, `ProbabilityTheory.Copula.IsRightTailIncreasing`, `ProbabilityTheory.Copula.isRightTailIncreasing_iff_survival`: copula tail-monotonicity predicates and survival duality.
- `ProbabilityTheory.isLeftTailDecreasing_sklarCopula`, `ProbabilityTheory.isRightTailIncreasing_sklarCopula_of_neg`: measure-to-copula tail bridges.
- `ProbabilityTheory.Copula.caperaaGenestGap`, `ProbabilityTheory.Copula.caperaaGenestGap_nonneg`, `ProbabilityTheory.Copula.exists_pos_caperaaGenestGap`: Capéraà--Genest gap kernel, pointwise nonnegativity, and strict interior positivity away from `Copula.indep`.
- `ProbabilityTheory.spearmanRho_sub_kendallTau_eq`: exact Capéraà--Genest integral identity.
- `ProbabilityTheory.kendallTau_nonneg_of_indep_le_sklarCopula`, `ProbabilityTheory.kendallTau_le_spearmanRho_of_ltd_rti`, `ProbabilityTheory.kendallTau_lt_spearmanRho_of_ltd_rti`, `ProbabilityTheory.kendallTau_le_spearmanRho_of_isTP2Density`, `ProbabilityTheory.kendallTau_lt_spearmanRho_of_isTP2Density`: main concordance inequalities.
- `ProbabilityTheory.sklarCopula_fgmExpMeasure`, `ProbabilityTheory.fgmExpMeasure_kendallTau_lt_spearmanRho`, `ProbabilityTheory.caperaaGenest_sharpness_witnesses`: concrete `TP₂` and sharpness witnesses.

**Sources**: [Capéraà & Genest 1993](https://doi.org/10.1080/10485259308832551), *Spearman's ρ is larger than kendall's τ for positively dependent random variables*; [Fredricks & Nelsen 2006](https://doi.org/10.1016/j.jspi.2006.06.045), *On the relationship between Spearman's rho and Kendall's tau for pairs of continuous random variables*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Holland & Wang 1987](https://doi.org/10.1080/03610928708829408), *Dependence function for continuous bivariate densities*


### Greiner's Equality, Moran's Equality, and Monotone Invariance of Rank Correlations

`PaperLib.Statistics.Dependence.Concordance.GaussianConcordance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/GaussianConcordance.lean) · 6 public theorems · 0 definitions · 594 lines

This module establishes, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the classical closed-form concordance evaluations for the standard bivariate normal distribution and the strict monotone and antitone invariance of population Kendall's tau and Spearman's grade correlation on real random variables:

1. **Greiner's Equality for Bivariate Normal Kendall's Tau**: For every correlation parameter `|ρ| ≤ 1`, independent-copy differencing `(Y₁ - Y₂) / √2` preserves the standard bivariate normal law, reducing Kendall's tau to `4 * Φ₂(0, 0; ρ) - 1 = (2 / π) * arcsin ρ`.
2. **Moran's Equality for Bivariate Normal Spearman's Grade Correlation**: For every `|ρ| ≤ 1`, the probability integral transforms `Φ(Y₁)` and `Φ(Y₂)` have uniform `[0, 1]` laws with mean `1 / 2`, variance `1 / 12`, and product expectation `Φ₂(0, 0; ρ / 2)`, yielding `spearmanGradeCorr Prod.fst Prod.snd (bivariateStdNormal ρ) = (6 / π) * arcsin (ρ / 2)`.
3. **Strict Monotone and Antitone Invariance on Random Variables**: Under strictly increasing or strictly decreasing coordinate transformations `f, g : ℝ → ℝ`, both `kendallTauFun (f ∘ X) (g ∘ Y) μ` and (under atom-free marginals for antitone maps) `spearmanGradeCorr (f ∘ X) (g ∘ Y) μ` coincide with their untransformed counterparts.

**Main results**

- `ProbabilityTheory.kendallTau_bivariateStdNormal`: Greiner's equality `kendallTau (bivariateStdNormal ρ) = (2 / π) * Real.arcsin ρ` for `|ρ| ≤ 1`.
- `ProbabilityTheory.spearmanGradeCorr_bivariateStdNormal`: Moran's equality `spearmanGradeCorr Prod.fst Prod.snd (bivariateStdNormal ρ) = (6 / π) * Real.arcsin (ρ / 2)` for `|ρ| ≤ 1`.
- `ProbabilityTheory.kendallTauFun_comp_strictMono`, `ProbabilityTheory.kendallTauFun_comp_strictAnti`: strict monotone and strict antitone invariance of population Kendall's tau on random variables.
- `ProbabilityTheory.spearmanGradeCorr_comp_strictMono`, `ProbabilityTheory.spearmanGradeCorr_comp_strictAnti`: strict monotone and strict antitone invariance of population Spearman grade correlation (with atom-free marginals in the antitone case).

**Sources**: [Kruskal 1958](https://doi.org/10.1080/01621459.1958.10501481), *Ordinal Measures of Association*; [Moran 1948](https://doi.org/10.1093/biomet/35.1-2.203), *Rank Correlation and Product-Moment Correlation*; [Kendall 1938](https://doi.org/10.1093/biomet/30.1-2.81), *A NEW MEASURE OF RANK CORRELATION*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Bivariate Normal Law, Plackett–Slepian Identity, Greiner's Formula, and Gaussian Kendall Tau

`PaperLib.Statistics.Dependence.Concordance.GaussianKendall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/GaussianKendall.lean) · 46 public theorems · 6 definitions · 1,475 lines

Flags: 2 formalization caveats

This module develops the bivariate standard normal distribution, Plackett's differential identity and strict correlation monotonicity, Sheppard's quadrant probability formula, Greiner's arcsine formula for Kendall's tau on bivariate normal and Gaussian-copula laws, and the almost-sure consistency of the disjoint-pair rank Kendall sine estimator under complete-case and MCAR masking.

**Main declarations**

- `ProbabilityTheory.bivariateStdNormalMeasure`, `ProbabilityTheory.bivariateStdNormalMeasure_fst`, `ProbabilityTheory.bivariateStdNormalMeasure_snd`, `ProbabilityTheory.latentGaussianMeasure`, `ProbabilityTheory.map_ofLp_pair_multivariateGaussian_two`, `ProbabilityTheory.map_pair_multivariateGaussian_corr`, `ProbabilityTheory.map_pair_latentGaussianMeasure`: bivariate normal law and Gaussian bridges.
- `ProbabilityTheory.bivariateStdNormalCDF`, `ProbabilityTheory.bivariateStdNormalDensity`, `ProbabilityTheory.bivariateStdNormalCDF_eq_integral`, `ProbabilityTheory.hasDerivAt_bivariateStdNormalCDF`, `ProbabilityTheory.continuous_bivariateStdNormalCDF`, `ProbabilityTheory.strictMonoOn_bivariateStdNormalCDF`: Plackett–Slepian derivative formula, continuity, and strict correlation monotonicity.
- `ProbabilityTheory.bivariateStdNormalCDF_zero_zero`, `ProbabilityTheory.measureReal_Ioi_Ioi_bivariateStdNormalMeasure`, `ProbabilityTheory.kendallTau_bivariateStdNormalMeasure`, `ProbabilityTheory.kendallTau_map_pit_bivariateStdNormal`, `ProbabilityTheory.kendallTau_eq_of_sklarCopula_eq_bivariateStdNormal`: Sheppard's quadrant formula, Greiner's identity `τ = (2 / π) arcsin ρ`, and Gaussian-copula determination.
- `ProbabilityTheory.kendallPairEstimator`, `ProbabilityTheory.kendallPairSinEstimator`, `ProbabilityTheory.tendsto_kendallPairEstimator_ae`, `ProbabilityTheory.tendsto_kendallPairSinEstimator_ae`, `ProbabilityTheory.tendsto_kendallPairSinEstimator_ae_complete`, `ProbabilityTheory.exists_gaussianKendall_witness`: disjoint-pair rank Kendall sine strong laws and a non-degenerate `ρ = 1 / 2` witness.

**Sources**: [Plackett 1954](https://doi.org/10.1093/biomet/41.3-4.351), *A REDUCTION FORMULA FOR NORMAL MULTIVARIATE INTEGRALS*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Kruskal 1958](https://doi.org/10.1080/01621459.1958.10501481), *Ordinal Measures of Association*; [Kendall 1938](https://doi.org/10.1093/biomet/30.1-2.81), *A NEW MEASURE OF RANK CORRELATION*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Boundary Characterizations, Population Grade Correlation, and Hoeffding's Grade Identity

`PaperLib.Statistics.Dependence.Concordance.GradeCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/GradeCorrelation.lean) · 12 public theorems · 1 definitions · 376 lines

This module establishes the sharp boundary and independence characterizations for copula Spearman's rho and Schweizer–Wolff's sigma, develops population Spearman grade correlation, and proves Hoeffding's grade-correlation copula identity and the Schweizer–Wolff independence criterion:

1. **Sharp Boundary and Independence Characterizations**: Uniqueness of extremal copulas `C.spearmanRho = 1 ↔ C = Copula.frechetUpper`, `C.spearmanRho = -1 ↔ C = Copula.frechetLower`, and `C.schweizerWolffSigma = 0 ↔ C = Copula.indep`.
2. **Population Spearman Grade Correlation**: Definition `ProbabilityTheory.spearmanGradeCorr` as the Pearson correlation of marginal grade transforms, symmetry, almost-everywhere congruence, and `[-1, 1]` range bounds.
3. **Hoeffding's Grade-Correlation Identity and Copula Independence Criterion**: Marginal atom-freeness propagation (`nullSingletonClass_fst_map_prodMk`, `nullSingletonClass_snd_map_prodMk`), exact identification of `spearmanGradeCorr X Y μ` with `spearmanRho` of `sklarCopula`, and equivalence of vanishing `schweizerWolffSigma` of `sklarCopula` with `X ⟂ᵢ[μ] Y`.

**Main declarations**

- `ProbabilityTheory.Copula.spearmanRho_eq_one_iff`, `ProbabilityTheory.Copula.spearmanRho_eq_neg_one_iff`, `ProbabilityTheory.Copula.schweizerWolffSigma_eq_zero_iff`: boundary and independence characterizations of `M`, `W`, and `Π`.
- `ProbabilityTheory.spearmanGradeCorr`, `ProbabilityTheory.spearmanGradeCorr_comm`, `ProbabilityTheory.spearmanGradeCorr_congr_ae`, `ProbabilityTheory.abs_spearmanGradeCorr_le_one`, `ProbabilityTheory.spearmanGradeCorr_mem_Icc`: population Spearman grade correlation and its basic properties.
- `ProbabilityTheory.nullSingletonClass_fst_map_prodMk`, `ProbabilityTheory.nullSingletonClass_snd_map_prodMk`, `ProbabilityTheory.spearmanGradeCorr_eq_spearmanRho_sklarCopula`, `ProbabilityTheory.schweizerWolffSigma_sklarCopula_eq_zero_iff_indepFun`: Hoeffding's grade-correlation identity and the Schweizer–Wolff independence criterion.

**Sources**: [Schweizer & Wolff 1981](https://doi.org/10.1214/aos/1176345528), *On Nonparametric Measures of Dependence for Random Variables*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*; [Spearman 1904](https://doi.org/10.2307/1412159), *The Proof and Measurement of Association between Two Things*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Kendall's Tau, Strict Monotone Invariance, Extremal Couplings, and U-Statistics

`PaperLib.Statistics.Dependence.Concordance.Kendall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/Kendall.lean) · 29 public theorems · 4 definitions · 533 lines

This module develops Kendall's rank correlation and its finite-sample U-statistic on planar probability laws and real random variables:

1. **Concordance Kernel and Population Kendall's Tau**: Pairwise sign kernel `ProbabilityTheory.concordanceKernel`, population `ProbabilityTheory.kendallTau` and `ProbabilityTheory.kendallTauFun`, finite-sample U-statistic `ProbabilityTheory.kendallUStat`, and the exact integral representation `ProbabilityTheory.kendallTau_eq_integral`.
2. **Invariance, Independence, and Extremal Attainment**: Swap symmetry, strict monotone and strict antitone coordinate transformations, unconditional vanishing on product measures (atoms permitted), `±1` attainment on diagonal, quantile, and antithetic couplings under atom-free marginals, and Dirac tie witnesses.
3. **Sklar Copula Determination and U-Statistic Unbiasedness**: Invariance of `kendallTau` under equal Sklar copulas for atom-free marginals (`ProbabilityTheory.eq_kendallTau_of_sklarCopula_eq`) and exact unbiasedness of `ProbabilityTheory.kendallUStat` for `n ≥ 2` (`ProbabilityTheory.integral_kendallUStat`).

**Main declarations**

- `ProbabilityTheory.concordanceKernel`, `ProbabilityTheory.kendallTau`, `ProbabilityTheory.kendallTauFun`, `ProbabilityTheory.kendallUStat`: pairwise concordance kernel, population Kendall's tau, and finite-sample Kendall U-statistic.
- `ProbabilityTheory.integrable_concordanceKernel`, `ProbabilityTheory.kendallTau_eq_integral`, `ProbabilityTheory.abs_kendallTau_le_one`, `ProbabilityTheory.kendallTau_mem_Icc`: integrability, integral formula, and unit-interval bounds.
- `ProbabilityTheory.kendallTau_map_swap`, `ProbabilityTheory.kendallTau_map_prodMap_of_strictMono`, `ProbabilityTheory.kendallTau_map_prodMap_of_strictAnti`, `ProbabilityTheory.kendallTau_map_prodMap_of_strictMono_strictAnti`, `ProbabilityTheory.kendallTau_map_prodMap_of_strictAnti_strictMono`: swap and strict monotone / antitone transformation laws.
- `ProbabilityTheory.kendallTau_prod`, `ProbabilityTheory.IndepFun.kendallTauFun_eq_zero`, `ProbabilityTheory.kendallTau_map_diag`, `ProbabilityTheory.kendallTau_quantileCoupling`, `ProbabilityTheory.kendallTau_antitheticCoupling`, `ProbabilityTheory.kendallTau_dirac`, `ProbabilityTheory.kendallTau_map_diag_dirac`: independence vanishing, extremal attainment, and atomic tie witnesses.
- `ProbabilityTheory.eq_kendallTau_of_sklarCopula_eq`, `ProbabilityTheory.integrable_kendallUStat`, `ProbabilityTheory.integral_kendallUStat`: Sklar copula determination and U-statistic unbiasedness.

**Sources**: [Kendall 1938](https://doi.org/10.1093/biomet/30.1-2.81), *A NEW MEASURE OF RANK CORRELATION*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*; [Kruskal 1958](https://doi.org/10.1080/01621459.1958.10501481), *Ordinal Measures of Association*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Tie-Adjusted Finite Kendall's Tau-b Rank Correlation

`PaperLib.Statistics.Dependence.Concordance.KendallTauB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/KendallTauB.lean) · 21 public theorems · 3 definitions · 400 lines

Flags: 1 formalization caveat

This module formalizes the finite-sample tie-adjusted Kendall's $\tau_b$ rank correlation between two real-valued score functions $x, y : \iota \to \mathbb{R}$ over a finite type $\iota$:

**Main definitions**

- `PaperLib.ProbabilityTheory.kendallConcordanceDiff`: sum of pairwise sign products.
- `PaperLib.ProbabilityTheory.kendallPairNonTies`: count of ordered non-tied pairs.
- `PaperLib.ProbabilityTheory.kendallTauB`: tie-adjusted finite Kendall's $\tau_b$ rank correlation.

**Main results**

- `PaperLib.ProbabilityTheory.kendallPairNonTies_nonneg`, `PaperLib.ProbabilityTheory.kendallPairNonTies_pos_iff`, `PaperLib.ProbabilityTheory.kendallPairNonTies_neg`: nonnegativity, non-constancy characterization, and negation invariance for non-tie pair counts.
- `PaperLib.ProbabilityTheory.kendallTauB_symm`, `PaperLib.ProbabilityTheory.kendallTauB_neg_right`, `PaperLib.ProbabilityTheory.kendallTauB_neg_left`, `PaperLib.ProbabilityTheory.kendallTauB_self`, `PaperLib.ProbabilityTheory.abs_kendallTauB_le_one`, `PaperLib.ProbabilityTheory.kendallTauB_mem_Icc`: algebraic symmetries and Cauchy–Schwarz unit interval bounds.
- `PaperLib.ProbabilityTheory.kendallTauB_eq_one_iff`, `PaperLib.ProbabilityTheory.kendallTauB_eq_neg_one_iff`, `PaperLib.ProbabilityTheory.kendallTauB_strictMono_comp`, `PaperLib.ProbabilityTheory.kendallTauB_strictMono_comp_right`: exact weak-order agreement/reversal characterizations and invariance under strictly increasing transformations.

**Sources**: [Hollander, Wolfe & Chicken 2015](https://doi.org/10.1002/9781119196037), *Nonparametric Statistical Methods*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Kendall 1945](https://doi.org/10.1093/biomet/33.3.239), *The treatment of ties in ranking problems*; [Kendall 1938](https://doi.org/10.1093/biomet/30.1-2.81), *A NEW MEASURE OF RANK CORRELATION*


### Copula Spearman's Rho and Schweizer–Wolff's Sigma

`PaperLib.Statistics.Dependence.Concordance.Spearman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/Spearman.lean) · 23 public theorems · 2 definitions · 624 lines

This module develops the copula-level concordance and dependence functionals `ProbabilityTheory.Copula.spearmanRho` and `ProbabilityTheory.Copula.schweizerWolffSigma`:

1. **Definitions and Set-Integral Bridges**: Planar unit-square integrals on `unitInterval × unitInterval` together with their `[0, 1] × [0, 1]` set-integral representations.
2. **Symmetries, Monotonicity, and Universal Bounds**: Centered integral representation `C.spearmanRho = 12 * ∫ p, (C p.1 p.2 - p.1 * p.2)`, concordance monotonicity, transpose and survival invariance, nonnegativity, `|C.spearmanRho| ≤ C.schweizerWolffSigma`, the sharp excursion-kernel upper bound `C.schweizerWolffSigma ≤ 1`, and unit-interval range inclusions.
3. **Closed-Form Evaluations**: Exact values of Spearman's rho and Schweizer–Wolff's sigma on the independence copula `Copula.indep`, the Fréchet–Hoeffding bounds `Copula.frechetUpper` and `Copula.frechetLower`, and the Farlie–Gumbel–Morgenstern family `Copula.fgm`.

**Main declarations**

- `ProbabilityTheory.Copula.spearmanRho`, `ProbabilityTheory.Copula.schweizerWolffSigma`: copula Spearman's rho and Schweizer–Wolff's sigma.
- `ProbabilityTheory.Copula.spearmanRho_eq_setIntegral`, `ProbabilityTheory.Copula.schweizerWolffSigma_eq_setIntegral`, `ProbabilityTheory.Copula.spearmanRho_eq_integral_sub`: set-integral and centered-integral identities.
- `ProbabilityTheory.Copula.spearmanRho_mono`, `ProbabilityTheory.Copula.spearmanRho_swap`, `ProbabilityTheory.Copula.spearmanRho_survival`, `ProbabilityTheory.Copula.schweizerWolffSigma_swap`, `ProbabilityTheory.Copula.schweizerWolffSigma_survival`: concordance monotonicity and transpose/survival invariance.
- `ProbabilityTheory.Copula.abs_spearmanRho_le_schweizerWolffSigma`, `ProbabilityTheory.Copula.schweizerWolffSigma_le_one`, `ProbabilityTheory.Copula.spearmanRho_mem_Icc`, `ProbabilityTheory.Copula.schweizerWolffSigma_mem_Icc`: universal bounds.
- `ProbabilityTheory.Copula.spearmanRho_indep`, `ProbabilityTheory.Copula.schweizerWolffSigma_indep`, `ProbabilityTheory.Copula.spearmanRho_frechetUpper`, `ProbabilityTheory.Copula.schweizerWolffSigma_frechetUpper`, `ProbabilityTheory.Copula.spearmanRho_frechetLower`, `ProbabilityTheory.Copula.schweizerWolffSigma_frechetLower`, `ProbabilityTheory.Copula.spearmanRho_fgm`, `ProbabilityTheory.Copula.schweizerWolffSigma_fgm`: exact values on canonical copulas.

**Sources**: [Schweizer & Wolff 1981](https://doi.org/10.1214/aos/1176345528), *On Nonparametric Measures of Dependence for Random Variables*; [Spearman 1904](https://doi.org/10.2307/1412159), *The Proof and Measurement of Association between Two Things*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Spearman Grade Correlation Matrices, Topology, Convexity, and Latent Uniform Factors

`PaperLib.Statistics.Dependence.Concordance.SpearmanMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Concordance/SpearmanMatrix.lean) · 52 public theorems · 6 definitions · 1,048 lines

This module develops the multivariate geometry of Spearman's rank correlation matrices and their latent uniform factorizations on top of `ProbabilityTheory.spearmanGradeCorr`, `ProbabilityTheory.HasContinuousCDF`, `Matrix.elliptope`, and `ProbabilityTheory.unitSphereUniformMeasure3`:

1. **Spearman grade correlation formulas**: rescaled `U[-√3, √3]` and `U[0, 1]` integral identities under `ProbabilityTheory.HasContinuousCDF`, specializations for `U[-√3, √3]` and `U[0, 1]` marginals, and unit self-correlation `spearmanGradeCorr X X P = 1`.
2. **Spearman matrices and $\mathcal{S}_d$**: `ProbabilityTheory.spearmanMatrix` and the set `ProbabilityTheory.spearmanMatrices d` of Spearman rank correlation matrices realized on atomless probability spaces (`MeasureTheory.IsAtomless`), positive semidefiniteness and elliptope inclusion `spearmanMatrices d ⊆ Matrix.elliptope d`, principal submatrix closure, universe-polymorphic realization via `(P.map X).prod (TauCeti.Probability.uniformMeasure 0 1)`, and uniform-marginal characterizations on `[0, 1]` and `[-√3, √3]`.
3. **Topology and convexity of `spearmanMatrices d`**: realization as the continuous image of uniform-marginal couplings `ProbabilityTheory.unitCubeCouplings d` on `Fin d → Set.Icc (0 : ℝ) 1` under `ProbabilityTheory.spearmanEvalMap d`, proving compactness, closedness, and convexity via Prokhorov's theorem.
4. **Latent uniform factors and Archimedes' theorem**: `ProbabilityTheory.IsLatentUniformFactor` and `ProbabilityTheory.HasLatentUniformFactor`, universe-polymorphic atomless realization, second-moment and Spearman-matrix factorization `A * Aᵀ ∈ spearmanMatrices d`, unit-row inclusion `A ∈ Matrix.unitRowMatrices d k`, zero-column padding and orthogonal equivariance, and construction of latent uniform factors for `k ≤ 3` from `unitSphereUniformMeasure3`.
5. **Nontrivial `Fin 2` witnesses**: positive witnesses `1 ∈ spearmanMatrices 2` and `HasLatentUniformFactor (1 : Matrix (Fin 2) (Fin 2) ℝ)` together with negative separation witnesses `0 ∉ spearmanMatrices 2` and `¬ HasLatentUniformFactor (0 : Matrix (Fin 2) (Fin 2) ℝ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`spearmanGradeCorr_eq_integral_rescaled`, `spearmanGradeCorr_eq_twelve_mul_integral_sub_three`, `spearmanGradeCorr_eq_integral_of_isUniform_Icc_neg_sqrt_three`, `spearmanGradeCorr_eq_twelve_mul_integral_sub_three_of_isUniform_Icc_zero_one`, `spearmanGradeCorr_self`, `spearmanMatrix`, `spearmanMatrix_def`, `spearmanMatrix_apply`, `spearmanMatrix_isStandardized`, `spearmanMatrix_posSemidef`, `spearmanMatrix_mem_elliptope`, `spearmanMatrices`, `spearmanMatrices_def`, `mem_spearmanMatrices_iff`, `spearmanMatrices_subset_elliptope`, `submatrix_mem_spearmanMatrices`, `spearmanMatrix_mem_spearmanMatrices`, `mem_spearmanMatrices_iff_exists_probSpace`, `mem_spearmanMatrices_iff_exists_uniform_unitInterval`, `mem_spearmanMatrices_iff_exists_uniform_neg_sqrt_three`, `unitCubeCouplings`, `unitCubeCouplings_def`, `mem_unitCubeCouplings_iff`, `spearmanEvalMap`, `spearmanEvalMap_def`, `spearmanEvalMap_apply`, `continuous_spearmanEvalMap`, `isClosed_unitCubeCouplings`, `isCompact_unitCubeCouplings`, `image_spearmanEvalMap_unitCubeCouplings`, `isCompact_spearmanMatrices`, `isClosed_spearmanMatrices`, `convex_spearmanMatrices`, `IsLatentUniformFactor`, `isLatentUniformFactor_def`, `isLatentUniformFactor_iff`, `HasLatentUniformFactor`, `hasLatentUniformFactor_def`, `hasLatentUniformFactor_iff`, `HasLatentUniformFactor.of_isLatentUniformFactor` …

**Sources**: [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Joe 2014](https://doi.org/10.1201/b17116), *Dependence Modeling with Copulas*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Bao, Lin, Pan & Zhou 2015](https://doi.org/10.1214/15-aos1353), *Spectral statistics of large dimensional Spearman’s rank correlation matrix and its application*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Bivariate Copulas, Fréchet–Hoeffding Bounds, Lipschitz Continuity, and Duality

`PaperLib.Statistics.Dependence.Copula.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Copula/Basic.lean) · 65 public theorems · 16 definitions · 606 lines

This module develops bivariate copulas on `unitInterval × unitInterval` (`[0, 1]²`), their concordance order and Fréchet–Hoeffding bounds, canonical copula families (`indep`, `frechetUpper`, `frechetLower`, `fgm`), `ℓ¹` `1`-Lipschitz continuity and clamped `ℝ × ℝ` extensions, convex mixtures, and transpose and survival order automorphisms.

**Main declarations**

- `ProbabilityTheory.IsCopula`, `ProbabilityTheory.Copula`, `ProbabilityTheory.Copula.rectVol`: bivariate copula predicate, bundled structure, and planar rectangle volume.
- `ProbabilityTheory.Copula.indep`, `ProbabilityTheory.Copula.frechetUpper`, `ProbabilityTheory.Copula.frechetLower`, `ProbabilityTheory.Copula.fgm`: canonical copulas.
- `ProbabilityTheory.Copula.frechetLower_le`, `ProbabilityTheory.Copula.le_frechetUpper`, `ProbabilityTheory.Copula.instBoundedOrder`: Fréchet–Hoeffding bounds and bounded poset.
- `ProbabilityTheory.Copula.abs_sub_le`, `ProbabilityTheory.Copula.continuous_uncurry`, `ProbabilityTheory.Copula.cdf`: `ℓ¹` `1`-Lipschitz bound, joint continuity, and `ℝ × ℝ` extension.
- `ProbabilityTheory.Copula.mix`, `ProbabilityTheory.Copula.swapOrderIso`, `ProbabilityTheory.Copula.survivalOrderIso`: convex mixtures and transpose/survival automorphisms.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Sklar 1959](https://openalex.org/W2907233437), *Fonctions de répartition à N dimensions et leurs marges*


### Bivariate Gaussian Copula, Greiner's Identity, and Conditional CDF Kernel

`PaperLib.Statistics.Dependence.Copula.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Copula/Gaussian.lean) · 39 public theorems · 1 definitions · 1,008 lines

This module develops the bivariate Gaussian copula `ProbabilityTheory.gaussianCopula ρ` extracted via Sklar's theorem from the standard bivariate Gaussian law `bivariateStdGaussian ρ`, together with its extremal limits, Greiner's identity for Kendall's tau, its explicit integral representation, and closed-form conditional cumulative distribution kernel `Copula.condCdf`.

**Main declarations**

- `ProbabilityTheory.nullSingletonClass_fst_bivariateStdGaussian`, `ProbabilityTheory.nullSingletonClass_snd_bivariateStdGaussian`: atomless marginals of `bivariateStdGaussian ρ`.
- `ProbabilityTheory.gaussianCopula`, `ProbabilityTheory.gaussianCopula_def`, `ProbabilityTheory.gaussianCopula_eq_sklarCopula`, `ProbabilityTheory.gaussianCopula_swap`, `ProbabilityTheory.gaussianCopula_zero`, `ProbabilityTheory.gaussianCopula_one`, `ProbabilityTheory.gaussianCopula_neg_one`, `ProbabilityTheory.jointCdf_bivariateStdGaussian`: bivariate Gaussian copula, symmetry, extremal identifications with `Copula.indep`, `Copula.frechetUpper`, and `Copula.frechetLower`, and Sklar representation.
- `ProbabilityTheory.kendallTau_bivariateStdGaussian`, `ProbabilityTheory.eq_sin_pi_div_two_mul_kendallTau_bivariateStdGaussian`, `ProbabilityTheory.kendallTau_gaussianCopula_measure`, `ProbabilityTheory.eq_sin_pi_div_two_mul_kendallTau_gaussianCopula_measure`: Greiner's arcsine identity `τ = (2 / π) * arcsin ρ` and inverse sine identity `ρ = sin ((π / 2) * τ)`.
- `ProbabilityTheory.hasDerivAt_quantile_gaussianReal_zero_one_inv_pdf`, `ProbabilityTheory.jointCdf_bivariateStdGaussian_eq_integral`, `ProbabilityTheory.gaussianCopula_cdf_eq_integral`, `ProbabilityTheory.hasDerivAt_gaussianCopula_cdf_left`, `ProbabilityTheory.gaussianCopula_condCdf_eq`, `ProbabilityTheory.gaussianCopula_condCdf_zero`, `ProbabilityTheory.antitoneOn_gaussianCopula_condCdf`, `ProbabilityTheory.monotoneOn_gaussianCopula_condCdf`, `ProbabilityTheory.Copula.condCdf_frechetUpper`, `ProbabilityTheory.Copula.condCdf_frechetLower`, `ProbabilityTheory.Copula.condCdf_indep`, `ProbabilityTheory.gaussianCopula_one_condCdf_eq`: standard normal quantile derivative, integral formula, conditional CDF kernel, monotonicity, and degenerate comonotone/countermonotone/independence conditional CDFs.
- `ProbabilityTheory.kendallTau_gaussianCopula_measure_half`, `ProbabilityTheory.gaussianCopula_half_ne_indep`, `ProbabilityTheory.gaussianCopula_half_ne_frechetUpper`, `ProbabilityTheory.map_snd_bivariateStdGaussian_two_ne`: exact evaluations and separation witnesses.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Joe 2014](https://doi.org/10.1201/b17116), *Dependence Modeling with Copulas*; [Kruskal 1958](https://doi.org/10.1080/01621459.1958.10501481), *Ordinal Measures of Association*


### Inverted-Logistic Extreme-Value Survival Copula on Standard Laplace Margins

`PaperLib.Statistics.Dependence.Copula.InvertedExtremeValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Copula/InvertedExtremeValue.lean) · 39 public theorems · 7 definitions · 1,078 lines

Flags: 2 formalization caveats

This module defines the bivariate inverted-logistic (asymmetric/logistic extreme-value survival) distribution with standard Laplace margins `TauCeti.Probability.laplaceMeasure 0 1` and dependence parameter `ξ ∈ (0, 1]`, together with its closed-form mixed partial density, probability measure on `ℝ × ℝ`, marginal identifications, and residual tail-dependence coefficient.

**Main declarations**

- `ProbabilityTheory.laplaceExpTransform`: the cumulative hazard transformation `t(x) = -log S_Laplace(x)` mapping `ℝ` onto `(0, ∞)` (`Real.log 2 - Real.log (2 - Real.exp x)` for `x < 0` and `Real.log 2 + x` for `0 ≤ x`), together with positivity, continuity, strict monotonicity, endpoint limits, survival identity `survivalFun_laplaceMeasure_zero_one`, and derivative `hasDerivAt_laplaceExpTransform`.
- `ProbabilityTheory.invLogisticLaplaceJointSurvival`: the bivariate survival function `exp (-((t(x))^(1/ξ) + (t(y))^(1/ξ))^ξ)` and its diagonal specialization `invLogisticLaplaceJointSurvival_diag`.
- `ProbabilityTheory.invLogisticLaplaceDensityReal` and `ProbabilityTheory.invLogisticLaplaceMeasure`: the closed-form mixed partial derivative density and induced Borel measure on `ℝ × ℝ`, together with upper-orthant evaluation `invLogisticLaplaceMeasure_measureReal_Ioi_prod_Ioi`, total probability mass `isProbabilityMeasure_invLogisticLaplaceMeasure`, standard Laplace marginals `invLogisticLaplaceMeasure_fst` and `invLogisticLaplaceMeasure_snd`, and asymptotic independence rate `tendsto_invLogisticLaplace_asympIndep` with residual tail-dependence coefficient `2 ^ (-ξ)`.

**Sources**: [Ledford & Tawn 1997](https://doi.org/10.1111/1467-9868.00080), *Modelling Dependence within Joint Tail Regions*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Joe 2014](https://doi.org/10.1201/b17116), *Dependence Modeling with Copulas*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Coordinate Reflections of Bivariate Copulas and Mixed-Monotonicity Sklar Duality

`PaperLib.Statistics.Dependence.Copula.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Copula/Reflection.lean) · 26 public theorems · 4 definitions · 477 lines

This module defines the single-coordinate reflections `ProbabilityTheory.Copula.flipLeft` and `ProbabilityTheory.Copula.flipRight` on bivariate copulas (`C_L(u, v) = v - C(1 - u, v)` and `C_R(u, v) = u - C(u, 1 - v)`), establishes their Klein four-group and dihedral $D_4$ algebraic relations with `Copula.survival` and `Copula.swap`, order-reversing concordance isomorphisms, closed-form action on canonical families (`indep`, `frechetUpper`, `frechetLower`, `fgm`, `mix`), and mixed strictly monotone / strictly antitone Sklar pushforward dualities under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.Copula.flipLeft`, `ProbabilityTheory.Copula.flipRight`: single-coordinate reflections of a bivariate copula.
- `ProbabilityTheory.Copula.flipLeftOrderIso`, `ProbabilityTheory.Copula.flipRightOrderIso`: involutive order-reversing concordance isomorphisms `Copula ≃o Copulaᵒᵈ`.

**Main results**

- `ProbabilityTheory.Copula.flipLeft_flipLeft`, `ProbabilityTheory.Copula.flipRight_flipRight`, `ProbabilityTheory.Copula.flipLeft_flipRight`, `ProbabilityTheory.Copula.flipRight_flipLeft`, `ProbabilityTheory.Copula.flipLeft_survival`, `ProbabilityTheory.Copula.survival_flipLeft`, `ProbabilityTheory.Copula.flipRight_survival`, `ProbabilityTheory.Copula.survival_flipRight`, `ProbabilityTheory.Copula.swap_flipLeft`, `ProbabilityTheory.Copula.swap_flipRight`: involutive, Klein-4, and dihedral $D_4$ commutation relations with survival and transpose.
- `ProbabilityTheory.Copula.flipLeft_indep`, `ProbabilityTheory.Copula.flipRight_indep`, `ProbabilityTheory.Copula.flipLeft_frechetUpper`, `ProbabilityTheory.Copula.flipLeft_frechetLower`, `ProbabilityTheory.Copula.flipRight_frechetUpper`, `ProbabilityTheory.Copula.flipRight_frechetLower`, `ProbabilityTheory.Copula.flipLeft_fgm`, `ProbabilityTheory.Copula.flipRight_fgm`, `ProbabilityTheory.Copula.flipLeft_mix`, `ProbabilityTheory.Copula.flipRight_mix`: action on canonical copula families and mixtures.
- `ProbabilityTheory.sklarCopula_map_prodMap_of_strictAnti_fst`, `ProbabilityTheory.sklarCopula_map_prodMap_of_strictMono_fst_strictAnti_snd`: mixed strictly monotone / strictly antitone Sklar pushforward dualities for atomless-marginal laws.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Genest, Nešlehová & Quessy 2011](https://doi.org/10.1007/s10463-011-0337-6), *Tests of symmetry for bivariate copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*


### Bivariate CDFs, Quantile Couplings, and Sklar's Theorem

`PaperLib.Statistics.Dependence.Copula.Sklar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Copula/Sklar.lean) · 34 public theorems · 5 definitions · 634 lines

This module develops bivariate cumulative distribution and survival functions on `ℝ × ℝ`, monotone and antithetic quantile couplings achieving the coupling Fréchet–Hoeffding bounds, density of atomless CDF ranges in `unitInterval`, and Sklar's representation, uniqueness, and strict monotone invariance theorem for bivariate probability measures with atomless marginals.

**Main declarations**

- `ProbabilityTheory.cdfUnit`, `ProbabilityTheory.jointCdf`, `ProbabilityTheory.eq_of_jointCdf_eq`, `ProbabilityTheory.jointSurvival`, `ProbabilityTheory.jointSurvival_eq`: unit-interval CDF, bivariate CDF, measure uniqueness, bivariate survival function, and inclusion–exclusion identity.
- `MeasureTheory.Measure.antitheticCoupling`, `MeasureTheory.Measure.isCoupling_antitheticCoupling`, `ProbabilityTheory.frechetLower_le_jointCdf`, `ProbabilityTheory.jointCdf_le_frechetUpper`, `ProbabilityTheory.jointCdf_quantileCoupling`, `ProbabilityTheory.jointCdf_antitheticCoupling`: antithetic quantile coupling and exact attainment of coupling Fréchet–Hoeffding bounds.
- `ProbabilityTheory.dense_range_cdfUnit`, `ProbabilityTheory.sklarCopula`, `ProbabilityTheory.jointCdf_eq_sklarCopula`, `ProbabilityTheory.existsUnique_copula_jointCdf`, `ProbabilityTheory.sklarCopula_map_prodMap`: dense range of atomless CDFs and Sklar's representation, uniqueness, and strict monotone invariance for atomless marginals.

**Sources**: [Sklar 1959](https://openalex.org/W2907233437), *Fonctions de répartition à N dimensions et leurs marges*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*


### Survival Sklar's Theorem, Density Factorization, and Copula Convolutions

`PaperLib.Statistics.Dependence.Copula.SurvivalSklar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Copula/SurvivalSklar.lean) · 41 public theorems · 2 definitions · 721 lines

This module develops the survival counterpart of Sklar's representation, uniqueness, and monotone invariance theorem, strict-antitone duality between `sklarCopula` and `survivalCopula`, mixed-partial copula density factorization, and C-convolution survival integral representations on `ℝ` and `[0, ∞)` for bivariate random vectors admitting a joint Lebesgue density.

**Main declarations**

- `ProbabilityTheory.survivalUnit`, `ProbabilityTheory.dense_range_survivalUnit`: unit-interval survival function and density of its range in `unitInterval` for atomless laws.
- `ProbabilityTheory.survivalCopula`, `ProbabilityTheory.jointSurvival_eq_survivalCopula`, `ProbabilityTheory.eq_survivalCopula_of_jointSurvival_eq`, `ProbabilityTheory.existsUnique_copula_jointSurvival`: survival Sklar representation and uniqueness theorem for atomless marginals.
- `ProbabilityTheory.survivalCopula_map_prodMap`, `ProbabilityTheory.sklarCopula_map_prodMap_of_strictAnti`, `ProbabilityTheory.survivalCopula_map_prodMap_of_strictAnti`: strict-monotone invariance and strict-antitone duality swapping `sklarCopula` and `survivalCopula`.
- `ProbabilityTheory.hasDerivAt_deriv_jointCdf_of_copula`, `ProbabilityTheory.deriv_deriv_jointCdf_of_copula`, `ProbabilityTheory.hasDerivAt_deriv_jointSurvival_of_survivalCopula`, `ProbabilityTheory.deriv_deriv_jointSurvival_of_survivalCopula`: mixed-partial copula density factorization for joint CDFs and joint survival functions.
- `ProbabilityTheory.setIntegral_Ioi_of_hasDerivAt_comp_survival`, `ProbabilityTheory.survivalFun_add_eq_integral_copulaPartial`, `ProbabilityTheory.survivalFun_add_eq_integral_of_copulaDensity`, `ProbabilityTheory.survivalFun_add_eq_add_setIntegral_Icc_copulaPartial`, `ProbabilityTheory.survivalFun_add_eq_add_setIntegral_Icc_of_copulaDensity`, `ProbabilityTheory.survivalFun_add_eq_integral_of_prodPDF`, `ProbabilityTheory.survivalFun_add_eq_add_setIntegral_Icc_of_prodPDF`: tail-FTC reduction, general and nonnegative C-convolution survival integrals, and independence specializations.

**Sources**: [Sklar 1959](https://openalex.org/W2907233437), *Fonctions de répartition à N dimensions et leurs marges*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Joe 2014](https://doi.org/10.1201/b17116), *Dependence Modeling with Copulas*


### Copula Rank and Regression Dependence Functionals

`PaperLib.Statistics.Dependence.CopulaFunctionals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/CopulaFunctionals.lean) · 36 public theorems · 4 definitions · 876 lines

This module develops copula-level rank concordance and regression dependence functionals on `unitInterval × unitInterval` (`[0, 1]²`):

1. **Spearman's Footrule**: `Copula.spearmanFootrule`, set-integral representation, concordance monotonicity, transpose and survival invariance, sharp range `[-1 / 2, 1]`, and closed-form evaluations on `indep`, `frechetUpper`, `frechetLower`, and `fgm`.
2. **Blest's Measure of Rank Correlation**: `Copula.blestMeasure`, centered and uncentered integral forms, concordance monotonicity, survival complementarity `C.blestMeasure + C.survival.blestMeasure = 2 * C.spearmanRho`, sharp range `[-1, 1]`, and exact values on `indep`, `frechetUpper`, `frechetLower`, and `fgm`.
3. **Dette--Siburg--Stoimenov Regression Dependence**: `Copula.detteRegDep`, set-integral representation, almost-everywhere Lipschitz differentiability of marginal slices, sharp range `[0, 1]`, survival invariance, and exact evaluations on `indep`, `frechetUpper`, `frechetLower`, and `fgm`.
4. **Asymmetric Cubic Copula Witness**: `Copula.asymCubic` separating `blestMeasure` from `spearmanRho` and illustrating asymmetry under coordinate transposition.

**Main declarations**

- `ProbabilityTheory.Copula.spearmanFootrule`, `ProbabilityTheory.Copula.spearmanFootrule_mem_Icc`: Spearman's footrule and sharp range.
- `ProbabilityTheory.Copula.blestMeasure`, `ProbabilityTheory.Copula.blestMeasure_add_survival`, `ProbabilityTheory.Copula.blestMeasure_mem_Icc`: Blest's measure, survival complementarity, and sharp range.
- `ProbabilityTheory.Copula.detteRegDep`, `ProbabilityTheory.Copula.detteRegDep_mem_Icc`, `ProbabilityTheory.Copula.detteRegDep_survival`: Dette--Siburg--Stoimenov regression dependence.
- `ProbabilityTheory.Copula.asymCubic`, `ProbabilityTheory.copulaFunctionals_witnesses`: asymmetric cubic copula and interior/boundary witnesses.

**Sources**: [Diaconis & Graham 1977](https://doi.org/10.1111/j.2517-6161.1977.tb01624.x), *Spearman's Footrule as a Measure of Disarray*; [Spearman 1906](https://doi.org/10.1111/j.2044-8295.1906.tb00174.x), *‘FOOTRULE’ FOR MEASURING CORRELATION*; [Blest 2000](https://doi.org/10.1111/1467-842x.00110), *Theory & Methods: Rank Correlation — an Alternative Measure*; [Genest & Plante 2003](https://doi.org/10.2307/3315902), *On blest's measure of rank correlation*; [Dette, Siburg & Stoimenov 2012](https://doi.org/10.1111/j.1467-9469.2011.00767.x), *A Copula‐Based Non‐parametric Measure of Regression Dependence*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Linear Correlation, Independent-Copy Symmetrization, and Monotone Association

`PaperLib.Statistics.Dependence.Correlation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Correlation.lean) · 59 public theorems · 5 definitions · 844 lines

Flags: 1 formalization caveat

This module develops the foundational second-moment and order-theoretic dependence theory for real-valued and preordered random variables:

1. **Covariance Cauchy–Schwarz and Pearson Correlation**: The variance-discriminant proof of `cov[X, Y; μ] ^ 2 ≤ Var[X; μ] * Var[Y; μ]`, the normalized Pearson correlation coefficient `ProbabilityTheory.pearsonCorr`, its algebraic and affine invariance laws, independence vanishing, `[-1, 1]` range bounds, and the exact almost-everywhere affine characterizations of `pearsonCorr X Y μ = 1` and `pearsonCorr X Y μ = -1`.
2. **Independent-Copy Symmetrization and Chebyshev's Monotone Covariance Inequality**: Integrability and exact product-space expectation identity `∫ p, (X p.1 - X p.2) * (Y p.1 - Y p.2) ∂(μ.prod μ) = 2 * cov[X, Y; μ]`, implying nonnegativity (resp. nonpositivity) of covariance for monovarying (resp. antivarying) pairs and for comonotonic (resp. countermonotonic) compositions with a linearly ordered random variable.
3. **Positive Association and the Harris–Esary–Proschan–Walkup Product Theorem**: The predicate `ProbabilityTheory.IsAssociated` testing covariance nonnegativity over all square-integrable monotone measurable functionals, pushforward and monotone-map functoriality, automatic association on linear orders, preservation under product measures via conditional expectation and bounded monotone truncation, association of independent pairs, finite product measures, and mutually independent tuples on `Fin n → ℝ`, and concrete two-point Rademacher positive and negative witnesses on `Bool`.

**Main declarations**

- `ProbabilityTheory.covariance_sq_le_variance_mul`, `ProbabilityTheory.abs_covariance_le_sqrt_variance_mul`: covariance Cauchy–Schwarz inequalities.
- `ProbabilityTheory.pearsonCorr`: Pearson linear correlation coefficient `cov[X, Y; μ] / (√Var[X; μ] * √Var[Y; μ])`.
- `ProbabilityTheory.pearsonCorr_congr`, `ProbabilityTheory.pearsonCorr_affine`, `ProbabilityTheory.pearsonCorr_affine_pos`: almost-everywhere congruence and affine invariance of Pearson correlation.
- `ProbabilityTheory.abs_pearsonCorr_le_one`, `ProbabilityTheory.pearsonCorr_mem_Icc`: unit-interval bounds for Pearson correlation.
- `ProbabilityTheory.pearsonCorr_eq_one_iff`, `ProbabilityTheory.pearsonCorr_eq_neg_one_iff`: characterizations of extremal correlation `±1` by almost-everywhere affine dependence.
- `ProbabilityTheory.integrable_sub_mul_sub_prod`, `ProbabilityTheory.integral_sub_mul_sub_prod_eq_two_mul_covariance`: independent-copy symmetrization of covariance on `μ.prod μ`.
- `ProbabilityTheory.covariance_nonneg_of_monovary`, `ProbabilityTheory.covariance_nonpos_of_antivary`, `ProbabilityTheory.covariance_comp_nonneg_of_monotone`, `ProbabilityTheory.covariance_comp_nonpos_of_monotone_antitone`: Chebyshev monotone and countermonotonic covariance inequalities.
- `ProbabilityTheory.IsAssociated`: positive association of a preordered random element.
- `ProbabilityTheory.isAssociated_of_linearOrder`, `ProbabilityTheory.isAssociated_id_prod`, `ProbabilityTheory.isAssociated_id_prod_real`, `ProbabilityTheory.IndepFun.isAssociated_prodMk`, `ProbabilityTheory.isAssociated_id_pi_of_linearOrder`, `ProbabilityTheory.isAssociated_id_pi`, `ProbabilityTheory.iIndepFun.isAssociated_pi_of_linearOrder`, `ProbabilityTheory.iIndepFun.isAssociated_pi`: association on linear orders, product measures, and mutually independent tuples (Harris–Esary–Proschan–Walkup theorems).
- `ProbabilityTheory.fairBoolMeasure`, `ProbabilityTheory.rademacherBool`, `ProbabilityTheory.isAssociated_rademacherBool_self`, `ProbabilityTheory.not_isAssociated_rademacherBool_neg`: nontrivial two-point positive and negative witnesses for association and extremal correlation.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*


### Empirical Distance Covariance and Distance Correlation

`PaperLib.Statistics.Dependence.DistanceCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCorrelation.lean) · 71 public theorems · 11 definitions · 936 lines

Flags: 2 formalization caveats

This module develops finite-sample distance covariance and distance correlation theory on pseudometric, metric, and real normed spaces, together with one-dimensional real nonnegativity and non-degeneracy via sorted cut-metric decompositions:

1. **Double Centering of Matrices**: The operator `ProbabilityTheory.doubleCenter` subtracting row, column, and grand means from square real matrices, its linearity, transpose commutation, symmetry preservation, zero row and column sums, annihilation of additive matrices `(i, l) ↦ f i + g l`, idempotence, and Frobenius projection symmetry.
2. **Empirical Distance Covariance and Distance Correlation**: Pairwise distance matrices `ProbabilityTheory.distMatrix`, squared empirical distance covariance `ProbabilityTheory.empiricalDistCovSq`, empirical distance variance `ProbabilityTheory.empiricalDistVarSq`, empirical distance covariance `ProbabilityTheory.empiricalDistCov`, empirical distance standard-deviation normalization `ProbabilityTheory.empiricalDistStd`, distance correlation `ProbabilityTheory.empiricalDistCorr`, and squared distance correlation `ProbabilityTheory.empiricalDistCorrSq`, with Cauchy–Schwarz bounds, `[0, 1]` range containment, constant-sample vanishing, isometry invariance, and scaling and translation laws on real normed spaces.
3. **One-Dimensional Cut-Metric Decomposition, Nonnegativity, and Non-Degeneracy**: The recursive sorted-list cut-metric decomposition `ProbabilityTheory.cutMetricSum` representing `|u - v|` on strictly increasing lists, implying unconditional nonnegativity `ProbabilityTheory.empiricalDistCovSq_nonneg_real` on `ℝ`, exact zero-variance characterization `ProbabilityTheory.empiricalDistVarSq_eq_zero_iff` and `ProbabilityTheory.empiricalDistVarSq_eq_zero_iff_real`, and unit self- and affine-correlation for nonconstant real samples.
4. **Concrete Separation Examples**: Explicit three-point example `![(-1 : ℝ), 0, 1]` versus `![(1 : ℝ), 0, 1]` exhibiting zero sample mean and zero centered sample covariance alongside strictly positive empirical distance covariance and distance correlation, together with a constant-sample zero-correlation example.

**Main declarations**

- `ProbabilityTheory.doubleCenter`, `ProbabilityTheory.doubleCenter_transpose`, `ProbabilityTheory.doubleCenter_symm`, `ProbabilityTheory.sum_doubleCenter_row`, `ProbabilityTheory.sum_doubleCenter_col`, `ProbabilityTheory.doubleCenter_eq_zero_of_add`, `ProbabilityTheory.doubleCenter_doubleCenter`, `ProbabilityTheory.sum_mul_doubleCenter`: double centering of square matrices and its algebraic projection laws.
- `ProbabilityTheory.distMatrix`, `ProbabilityTheory.empiricalDistCovSq`, `ProbabilityTheory.empiricalDistVarSq`, `ProbabilityTheory.empiricalDistCov`, `ProbabilityTheory.empiricalDistStd`, `ProbabilityTheory.empiricalDistCorr`, `ProbabilityTheory.empiricalDistCorrSq`: pairwise distance matrices and empirical distance dependence functionals.
- `ProbabilityTheory.empiricalDistCovSq_sq_le_mul`, `ProbabilityTheory.abs_empiricalDistCovSq_le_sqrt_mul`, `ProbabilityTheory.empiricalDistCorr_mem_Icc`, `ProbabilityTheory.empiricalDistCorr_le_one`, `ProbabilityTheory.empiricalDistCorr_nonneg`, `ProbabilityTheory.empiricalDistCorr_const_left`, `ProbabilityTheory.empiricalDistCorr_const_right`, `ProbabilityTheory.empiricalDistCovSq_map_isometry`, `ProbabilityTheory.empiricalDistCovSq_smul_add`, `ProbabilityTheory.empiricalDistCorr_smul_add`: Cauchy–Schwarz inequalities, unit-interval bounds, degeneracy, isometry invariance, and affine equivariance.
- `ProbabilityTheory.cutMetricSum`, `ProbabilityTheory.cutMetricSum_eq_abs_sub`, `ProbabilityTheory.empiricalDistCovSq_nonneg_real`, `ProbabilityTheory.empiricalDistCov_sq_eq_real`, `ProbabilityTheory.empiricalDistVarSq_eq_zero_iff`, `ProbabilityTheory.empiricalDistVarSq_eq_zero_iff_real`, `ProbabilityTheory.empiricalDistCorr_self`, `ProbabilityTheory.empiricalDistCorr_self_real`, `ProbabilityTheory.empiricalDistCorr_affine_self_real`: sorted cut-metric decomposition, one-dimensional nonnegativity, non-degeneracy, and extremal self-correlation.
- `ProbabilityTheory.empiricalDistCovSq_finThree_witness`, `ProbabilityTheory.empiricalDistCorr_separation_finThree`, `ProbabilityTheory.empiricalDistCorr_const_finThree`: concrete three-point nonlinear dependence separation and constant-sample examples.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Székely & Rizzo 2009](https://doi.org/10.1214/09-aoas312), *Brownian distance covariance*; [Lyons 2016](https://openalex.org/W3103827447), *Distance covariance in metric spaces*


### Székely–Rizzo–Bakirov Distance Covariance and Independence Characterization

`PaperLib.Statistics.Dependence.DistanceCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCovariance.lean) · 28 public theorems · 7 definitions · 1,449 lines

Flags: 1 formalization caveat

Fourier-analytic theory of population distance covariance, distance variance, and distance correlation for random vectors in Euclidean spaces following Székely, Rizzo, and Bakirov (2007) and Székely and Rizzo (2013), proved under standard Lean axioms on top of the radial singular kernels in `PaperLib.Statistics.Dependence.RadialCosineKernel`.

**Main declarations**

- `ProbabilityTheory.jointCharDeficit`, `ProbabilityTheory.distanceCovSq`, `ProbabilityTheory.distanceVarSq`, `ProbabilityTheory.distanceCorrSq`, `ProbabilityTheory.scalarVecDistanceCovSq`: characteristic-function deficit and weighted $L^2$ population distance covariance, variance, correlation, and scalar-against-vector specialization, with `@[simp]` zero-frequency and zero-measure lemmas, `ProbabilityTheory.scalarVecDistanceCovSq_eq_integral`, `ProbabilityTheory.distanceCovSq_symm`, `ProbabilityTheory.distanceCovSq_nonneg`, `ProbabilityTheory.distanceVarSq_nonneg`, `ProbabilityTheory.distanceCorrSq_nonneg`, and `ProbabilityTheory.scalarVecDistanceCovSq_nonneg`.
- `ProbabilityTheory.integrable_jointCharDeficit_norm_sq_div`, `ProbabilityTheory.distanceCovSq_eq_zero_of_indepFun`, `ProbabilityTheory.distanceCovSq_eq_zero_iff_indepFun`, `ProbabilityTheory.scalarVecDistanceCovSq_eq_zero_iff_indepFun`: finiteness under finite first moments and exact independence characterization $\mathcal{V}^2(X, Y) = 0 \iff X \perp Y$.
- `ProbabilityTheory.distanceCovSq_eq_threeCopy`, `ProbabilityTheory.scalarVecDistanceCovSq_eq_threeCopy`: three-copy expectation identity expressing $\mathcal{V}^2(X, Y)$ in terms of pairwise Euclidean distances of i.i.d. copies.
- `ProbabilityTheory.distanceCovSq_rademacher_indep_eq_zero`, `ProbabilityTheory.distanceCovSq_rademacher_self_eq_one`, `ProbabilityTheory.distanceCovSq_rademacher_self_pos`, `ProbabilityTheory.distanceCorrSq_rademacher_self_eq_one`: concrete independent and identical Rademacher witnesses.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Székely & Rizzo 2009](https://doi.org/10.1214/09-aoas312), *Brownian distance covariance*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*


### Population Distance Covariance, Independence Characterization, and Empirical Identity

`PaperLib.Statistics.Dependence.DistanceCovariance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCovariance/Basic.lean) · 25 public theorems · 2 definitions · 1,015 lines

This module develops population distance covariance on Euclidean spaces (`p ≥ 1`, `q ≥ 1`), re-exporting the sample distance covariance API (`PaperLib.Statistics.Dependence.DistanceCovariance.Sample`) and the cosine-weight subordination identity (`PaperLib.Statistics.Dependence.DistanceCovariance.Weight`):

- Joint characteristic functions `ProbabilityTheory.jointCharFun` and squared population distance covariance `ProbabilityTheory.distCovSq`.
- Complex covariance Cauchy–Schwarz inequality and variance-norm identity (`ProbabilityTheory.norm_integral_mul_sub_mul_sq_le`, `ProbabilityTheory.integral_norm_sub_integral_sq`).
- Integrability and first-moment finiteness bound `distCovSq X Y μ ≤ 4 * (∫ ω, ‖X ω‖ ∂μ) * (∫ ω, ‖Y ω‖ ∂μ)`.
- Székely–Rizzo–Bakirov independence characterization (`distCovSq X Y μ = 0 ↔ X ⟂ᵢ[μ] Y`).
- Exact empirical identity (`empiricalDistCovSq x y = distCovSq Prod.fst Prod.snd μ̂`), yielding nonnegativity of `empiricalDistCovSq` on Euclidean spaces.

**Main declarations**

- `ProbabilityTheory.jointCharFun`, `ProbabilityTheory.distCovSq`: joint characteristic function and squared population distance covariance.
- `ProbabilityTheory.distCovSq_nonneg`, `ProbabilityTheory.distCovSq_comm`, `ProbabilityTheory.distCovSq_zero_measure`, `ProbabilityTheory.distCovSq_const_left`, `ProbabilityTheory.distCovSq_const_right`: fundamental structural properties.
- `ProbabilityTheory.norm_integral_mul_sub_mul_sq_le`, `ProbabilityTheory.integral_norm_sub_integral_sq`, `ProbabilityTheory.norm_jointCharFun_sub_mul_sq_le`: complex covariance Cauchy–Schwarz bounds.
- `ProbabilityTheory.one_sub_norm_charFun_sq_eq_integral_prod`, `ProbabilityTheory.integrable_one_sub_norm_sq_charFun_mul_distCovWeight`, `ProbabilityTheory.integral_one_sub_norm_sq_charFun_mul_distCovWeight`, `ProbabilityTheory.integral_one_sub_norm_sq_charFun_mul_distCovWeight_le`: marginal singular integral identities and bounds.
- `ProbabilityTheory.integrable_distCovSq_integrand`, `ProbabilityTheory.distCovSq_le`: integrability and Cauchy–Schwarz first-moment bound.
- `ProbabilityTheory.distCovSq_eq_zero_iff_indepFun`: characterization of independence.
- `ProbabilityTheory.empiricalDistCovSq_eq_distCovSq_empirical`, `ProbabilityTheory.empiricalDistCovSq_nonneg_euclidean`: exact empirical identity and Euclidean sample nonnegativity.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Székely & Rizzo 2009](https://doi.org/10.1214/09-aoas312), *Brownian distance covariance*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*


### Strong and Perturbed Consistency of Sample Distance Covariance

`PaperLib.Statistics.Dependence.DistanceCovariance.Consistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCovariance/Consistency.lean) · 4 public theorems · 4 definitions · 1,071 lines

This module proves the Székely–Rizzo–Bakirov strong consistency theorem for sample distance covariance on Euclidean spaces (`p ≥ 1`, `q ≥ 1`) under pairwise independence and finite first moments, together with almost-sure and in-probability consistency under $L^1$-vanishing triangular sample perturbations.

**Main results**

- `ProbabilityTheory.tendsto_empiricalDistCovSq_ae`: Székely–Rizzo–Bakirov almost-sure consistency of `empiricalDistCovSq` for pairwise independent, identically distributed Euclidean random vectors with finite first moments.
- `ProbabilityTheory.tendsto_empiricalDistCovSq_perturbed_ae`: almost-sure consistency of `empiricalDistCovSq` under empirical $L^1$-vanishing triangular sample perturbations.
- `ProbabilityTheory.tendstoInMeasure_empiricalDistCovSq_perturbed`, `ProbabilityTheory.tendsto_empiricalDistCovSq_perturbed_prob`: convergence in measure and in probability of `empiricalDistCovSq` under empirical $L^1$-vanishing triangular perturbations.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Sequential Continuity and $L^1$-Perturbation Stability of Distance Covariance

`PaperLib.Statistics.Dependence.DistanceCovariance.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCovariance/Continuity.lean) · 7 public theorems · 0 definitions · 586 lines

This module establishes Pratt's sequential dominated convergence theorem, pushforward invariance, joint characteristic function Lipschitz continuity, measure-sequence continuity, and coupled $L^1$-perturbation stability for population and finite-sample distance covariance on Euclidean spaces (`p ≥ 1`, `q ≥ 1`) under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.tendsto_integral_of_dominated_convergence_seq`: Pratt's sequential dominated convergence theorem for Bochner integrals of real-valued functions.
- `ProbabilityTheory.distCovSq_eq_map_prod`: pushforward invariance of `distCovSq` onto the joint law `μ.map (fun ω ↦ (X ω, Y ω))`.
- `ProbabilityTheory.continuous_empiricalDistCovSq`: continuity of `empiricalDistCovSq` on finite product pseudo-metric spaces.
- `ProbabilityTheory.tendsto_distCovSq_of_charFun_of_dist`: general measure-sequence continuity criterion for `distCovSq`.
- `ProbabilityTheory.norm_jointCharFun_sub_le`: first-moment Lipschitz bound for `jointCharFun`.
- `ProbabilityTheory.tendsto_distCovSq_of_coupled_l1`, `ProbabilityTheory.tendsto_distCovSq_of_tendsto_l1`: coupled $L^1$-perturbation continuity.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Pratt 1960](https://doi.org/10.1214/aoms/1177705988), *On Interchanging Limits and Integrals*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Reindexing Invariance and $V$-Statistic Expansion of Sample Distance Covariance

`PaperLib.Statistics.Dependence.DistanceCovariance.Sample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCovariance/Sample.lean) · 5 public theorems · 0 definitions · 175 lines

Building on the canonical doubly centered pairwise distance matrix `ProbabilityTheory.doubleCenter (ProbabilityTheory.distMatrix x)` and squared sample distance covariance `ProbabilityTheory.empiricalDistCovSq` from `PaperLib.Statistics.Dependence.DistanceCorrelation`, this module establishes:

- Reindexing (permutation) invariance under equivalences of finite index sets (`ProbabilityTheory.doubleCenter_distMatrix_comp_equiv`, `ProbabilityTheory.empiricalDistCovSq_comp_equiv`).
- The fourth-order $V$-statistic expansion `S₁ + S₂ - 2 S₃` on arbitrary pseudo-metric spaces (`ProbabilityTheory.empiricalDistCovSq_eq_vStat`).
- The explicit closed form `dist x₀ x₁ * dist y₀ y₁ / 4` for two-point samples (`ProbabilityTheory.empiricalDistCovSq_fin_two`).

**Main declarations**

- `ProbabilityTheory.doubleCenter_comp_equiv`, `ProbabilityTheory.doubleCenter_distMatrix_comp_equiv`: equivariance of double centering under index equivalences.
- `ProbabilityTheory.empiricalDistCovSq_comp_equiv`: invariance of `empiricalDistCovSq` under reindexing equivalences.
- `ProbabilityTheory.empiricalDistCovSq_eq_vStat`: algebraic $V$-statistic expansion `S₁ + S₂ - 2 S₃`.
- `ProbabilityTheory.empiricalDistCovSq_fin_two`: closed form for two-point samples.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Székely & Rizzo 2009](https://doi.org/10.1214/09-aoas312), *Brownian distance covariance*; [Lyons 2016](https://openalex.org/W3103827447), *Distance covariance in metric spaces*


### Singular Cosine-Weight Subordination Identity for Distance Covariance

`PaperLib.Statistics.Dependence.DistanceCovariance.Weight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/DistanceCovariance/Weight.lean) · 18 public theorems · 3 definitions · 631 lines

This module defines the Székely–Rizzo–Bakirov singular weight function on `EuclideanSpace ℝ (Fin p)` and proves the fundamental cosine-weight subordination identity `∫ t, (1 - Real.cos ⟪t, x⟫_ℝ) * distCovWeight p t = ‖x‖` for every `p ≥ 1` and every `x : EuclideanSpace ℝ (Fin p)`, together with integrability and the one-dimensional specialization via the linear isometry equivalence `ProbabilityTheory.realEquivEuclideanFinOne`.

**Main declarations**

- `ProbabilityTheory.distCovWeightConst`: normalizing constant `c_p = π ^ ((p + 1) / 2) / Γ((p + 1) / 2)`.
- `ProbabilityTheory.distCovWeight`: singular weight `w_p(t) = (c_p * ‖t‖ ^ (p + 1))⁻¹`.
- `ProbabilityTheory.realEquivEuclideanFinOne`: canonical linear isometry equivalence `ℝ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 1)`.
- `ProbabilityTheory.integrable_one_sub_cos_mul_distCovWeight`: Bochner integrability of `t ↦ (1 - Real.cos ⟪t, x⟫_ℝ) * distCovWeight p t` for `p ≥ 1`.
- `ProbabilityTheory.integral_one_sub_cos_mul_distCovWeight`: Székely–Rizzo–Bakirov cosine-weight identity `∫ t, (1 - Real.cos ⟪t, x⟫_ℝ) * distCovWeight p t = ‖x‖` for `p ≥ 1`.
- `ProbabilityTheory.integrable_one_sub_cos_div_pi_sq`, `ProbabilityTheory.integral_one_sub_cos_div_pi_sq`: one-dimensional specialization on `ℝ`.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*; Rudin 1987, *Real and Complex Analysis*


### Multidimensional Lower and Upper Orthant Dependence

`PaperLib.Statistics.Dependence.LowerOrthant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/LowerOrthant.lean) · 66 public theorems · 11 definitions · 890 lines

This module develops multidimensional positive and negative lower and upper orthant dependence (`PLOD`, `NLOD`, `PUOD`, `NUOD`) for measures on `ι → ℝ` and random vectors `X : Ω → ι → ℝ` indexed by an arbitrary finite type `ι`:

1. **Definitions & Equivalences**: `IsPosLowerOrthantDep`, `IsNegLowerOrthantDep`, `IsPosUpperOrthantDepMeasure`, `IsNegUpperOrthantDepMeasure`, and `*Fun` forms, with `_def`, `_iff`, `cdf`, `congr_ae`, and `_iff_map` bridges.
2. **Bivariate Quadrant Bridges**: `finTwoMeasurableEquiv` and equivalences with bivariate `IsPosQuadrantDep`, `IsNegQuadrantDep`, `IsPosQuadrantDepFun`, and `IsNegQuadrantDepFun`.
3. **Association, Product Measures & Independence**: Esary–Proschan–Walkup induction (`IsAssociated` implies `PUOD` and `PLOD`), `Measure.pi` / `iIndepFun` factorization, and mutual independence as `PLOD ∧ NLOD`.
4. **Stochastic Dominance & Witnesses**: orthant bounds under `StochasticallyLe`, plus 3D diagonal (`PLOD`, `PUOD`, not `NLOD`) and 2D antithetic (`NLOD`, not `PLOD`) witnesses.

**Main declarations**

- `ProbabilityTheory.IsPosLowerOrthantDep`, `ProbabilityTheory.IsNegLowerOrthantDep`, `ProbabilityTheory.IsPosUpperOrthantDepMeasure`, `ProbabilityTheory.IsNegUpperOrthantDepMeasure`, `ProbabilityTheory.IsPosLowerOrthantDepFun`, `ProbabilityTheory.IsNegLowerOrthantDepFun`, `ProbabilityTheory.IsPosUpperOrthantDepFun`, `ProbabilityTheory.IsNegUpperOrthantDepFun`.
- `ProbabilityTheory.finTwoMeasurableEquiv`, `ProbabilityTheory.isPosLowerOrthantDep_finTwo_iff`, `ProbabilityTheory.isNegLowerOrthantDep_finTwo_iff`, `ProbabilityTheory.isPosUpperOrthantDepMeasure_finTwo_iff`, `ProbabilityTheory.isNegUpperOrthantDepMeasure_finTwo_iff`, `ProbabilityTheory.isPosLowerOrthantDepFun_finTwo_iff`, `ProbabilityTheory.isNegLowerOrthantDepFun_finTwo_iff`.
- `ProbabilityTheory.IsAssociated.isPosUpperOrthantDepMeasure`, `ProbabilityTheory.IsAssociated.isPosLowerOrthantDep`, `ProbabilityTheory.IsAssociated.isPosUpperOrthantDepFun`, `ProbabilityTheory.IsAssociated.isPosLowerOrthantDepFun`.
- `ProbabilityTheory.isPosLowerOrthantDep_pi`, `ProbabilityTheory.isNegLowerOrthantDep_pi`, `ProbabilityTheory.IsPosLowerOrthantDepFun.of_iIndepFun`, `ProbabilityTheory.IsNegLowerOrthantDepFun.of_iIndepFun`, `ProbabilityTheory.isPosLowerOrthantDep_and_isNegLowerOrthantDep_iff_pi`, `ProbabilityTheory.isPosLowerOrthantDepFun_and_isNegLowerOrthantDepFun_iff_iIndepFun`.
- `ProbabilityTheory.IsPosLowerOrthantDep.prod_cdf_le_of_stochasticallyLe`, `ProbabilityTheory.exists_isPosLowerOrthantDep_finThree`, `ProbabilityTheory.exists_not_isPosLowerOrthantDep_finTwo`.

**Sources**: [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*


### Hirschfeld–Gebelein–Rényi Maximal Correlation and Standardized Least Squares

`PaperLib.Statistics.Dependence.MaximalCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/MaximalCorrelation.lean) · 26 public theorems · 2 definitions · 605 lines

This module develops the Hirschfeld–Gebelein–Rényi (HGR) maximal correlation coefficient for pairs of measurable random elements taking values in arbitrary measurable spaces, together with the standardized univariate least-squares characterization of Pearson linear correlation:

1. **HGR Maximal Correlation and Range Bounds**: Defines `ProbabilityTheory.hgrCorr` as the supremum of Pearson linear correlations `pearsonCorr (f ∘ A) (g ∘ B) μ` over all measurable real-valued transformations `f` and `g` with `f ∘ A, g ∘ B ∈ L²(μ)`, establishes nonnegativity, unit-interval bounds `[0, 1]` under finite measures, symmetry, constant-map vanishing, domination of `|pearsonCorr X Y μ|`, and attainment of the maximum value `1` whenever two non-degenerate measurable transformations agree almost everywhere.
2. **Independence Characterization and Data Processing**: Proves that independent random elements have vanishing HGR maximal correlation, establishes the converse on probability spaces by testing indicator functions of measurable preimages, and derives the data-processing inequality `hgrCorr (φ ∘ A) (ψ ∘ B) μ ≤ hgrCorr A B μ` for measurable post-compositions as well as invariance under measurable equivalences.
3. **Standardized Univariate Least-Squares Equivalence**: Proves the exact variance-normalized regression identity `∫ ω, (r * ((X ω - μ[X]) / √Var[X; μ]) - (Y ω - μ[Y]) / √Var[Y; μ]) ^ 2 ∂μ =` `(r - pearsonCorr X Y μ) ^ 2 + (1 - pearsonCorr X Y μ ^ 2)`, showing that `pearsonCorr X Y μ` minimizes standardized squared prediction error and that squared correlation exceeds a threshold `c` if and only if the minimum standardized squared error is strictly less than `1 - c`.
4. **Nontrivial Two-Point Witnesses**: Constructs explicit positive, nonlinearly-inverted, and independent witnesses on `Bool` and `Bool × Bool` under `fairBoolMeasure`.

**Main declarations**

- `ProbabilityTheory.hgrCorr`, `ProbabilityTheory.hgrCorr_def`: Hirschfeld–Gebelein–Rényi maximal correlation coefficient and its definitional unfolding.
- `ProbabilityTheory.hgrCorr_nonneg`, `ProbabilityTheory.hgrCorr_le_one`, `ProbabilityTheory.hgrCorr_mem_Icc`, `ProbabilityTheory.hgrCorr_comm`: nonnegativity, `[0, 1]` bounds, and symmetry of maximal correlation.
- `ProbabilityTheory.pearsonCorr_le_hgrCorr`, `ProbabilityTheory.abs_pearsonCorr_le_hgrCorr`, `ProbabilityTheory.hgrCorr_eq_one_of_ae_eq`: comparison with Pearson correlation and saturation at `1` under almost-everywhere functional agreement.
- `ProbabilityTheory.IndepFun.hgrCorr_eq_zero`, `ProbabilityTheory.hgrCorr_eq_zero_iff_indepFun`: equivalence between vanishing HGR maximal correlation and stochastic independence on probability spaces.
- `ProbabilityTheory.hgrCorr_comp_le`, `ProbabilityTheory.hgrCorr_comp_equiv`: data-processing inequality under measurable transformations and invariance under measurable equivalences.
- `ProbabilityTheory.integral_standardized_sub_sq`, `ProbabilityTheory.pearsonCorr_eq_argmin_leastSquares`, `ProbabilityTheory.pearsonCorr_sq_gt_iff_leastSquares_lt`, `ProbabilityTheory.pearsonCorr_sq_pos_iff_leastSquares_lt_one`: standardized univariate least-squares identity, optimality of Pearson correlation, and risk-threshold equivalence.
- `ProbabilityTheory.hgrCorr_rademacherBool_self`, `ProbabilityTheory.hgrCorr_rademacherBool_neg`, `ProbabilityTheory.hgrCorr_indep_prod`: nontrivial two-point witnesses on `Bool`.

**Sources**: [Rényi 1959](https://doi.org/10.1007/bf02024507), *On measures of dependence*; [Bell 1962](https://doi.org/10.1214/aoms/1177704583), *Mutual Information and Maximal Correlation as Measures of Dependence*; [Yu 2007](https://doi.org/10.1016/j.spl.2007.10.006), *On the maximal correlation coefficient*; [Anantharam, Gohari, Kamath & Nair 2013](https://doi.org/10.4230/lipics.approx-random.2017.4), *On Maximal Correlation, Hypercontractivity, and the Data Processing Inequality studied by Erkip and Cover*


### Marginal Pushforward Densities of Order Statistics

`PaperLib.Statistics.Dependence.OrderStatisticMarginals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/OrderStatisticMarginals.lean) · 2 public theorems · 0 definitions · 729 lines

Exact joint Lebesgue pushforward density theorems for lower-dimensional marginals of order statistics of an independent and identically distributed continuous real sample:

1. **Initial `r`-Tuple of Order Statistics** (`ProbabilityTheory.map_orderStatVec_init_eq_withDensity`): For `0 < r ≤ d`, the pushforward law of `(X_{(0)}, ..., X_{(r-1)})` has Lebesgue density `orderStatInitDensity d r μ f`, obtained by integrating out the upper `d - r` coordinates over the shifted monotone simplex `{z : Fin (d - r) → ℝ | (∀ m, y_{r-1} ≤ z m) ∧ Monotone z}`.
2. **Bivariate Pair of Order Statistics** (`ProbabilityTheory.map_orderStatVec_pair_eq_withDensity`): For `i < j < d`, the pushforward law of `(X_{(i)}, X_{(j)})` has Lebesgue density `orderStatPairDensity d i j μ f`, obtained by splitting the remaining `d - 2` order statistics into the three independent monotone simplices below `u`, between `u` and `v`, and above `v`.

**Main declarations**

- `ProbabilityTheory.map_orderStatVec_init_eq_withDensity`: exact Lebesgue pushforward density of `(X_{(0)}, ..., X_{(r-1)})` for `0 < r ≤ d`.
- `ProbabilityTheory.map_orderStatVec_pair_eq_withDensity`: exact Lebesgue pushforward density of `(X_{(i)}, X_{(j)})` for `i < j < d`.

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Arnold, Balakrishnan & Nagaraja 2008](https://doi.org/10.1137/1.9780898719062), *A First Course in Order Statistics*


### Order Statistics Joint Densities and Conditional Dependence

`PaperLib.Statistics.Dependence.OrderStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/OrderStatistics.lean) · 42 public theorems · 9 definitions · 891 lines

Flags: 3 formalization caveats

Foundational definitions and exact pushforward density theorems for order statistics of independent and identically distributed real random variables, together with positive regression dependence (`IsPosRegressionDep`) and conditional increasingness in sequence (`IsCondIncInSeq`):

1. **Conditional Dependence Concepts**:
- `ProbabilityTheory.IsStochInc`: canonical positive regression dependence / stochastic increasingness (Lehmann 1966), requiring the conditional upper-tail probability `x ↦ (κ x).real (Set.Ioi y)` to be monotone on `ℝ` for every real threshold `y : ℝ`.
- `ProbabilityTheory.IsPosRegressionDep`: nonnegative-threshold variant of positive regression dependence restricting the threshold `y` to `0 ≤ y` (implied by `IsStochInc`, and equivalent when the conditional kernel is supported on `[0, ∞)`).
- `ProbabilityTheory.IsCondIncInSeq`: conditionally increasing in sequence (CIS), requiring each coordinate `X i` (`i > 0`) to have a Markov conditional distribution kernel given `(X 0, ..., X (i - 1))` whose upper-tail probability `z ↦ (κ z).real (Set.Ioi t)` is coordinatewise monotone for every `t : ℝ`.
2. **Order-Statistic Joint Density Formulas**:
- `ProbabilityTheory.orderStatDensity`: joint Lebesgue density `d! * ∏ k, f (x k)` on the monotone simplex `{x : Fin d → ℝ | Monotone x}` for a sample of size `d`.
- `ProbabilityTheory.orderStatInitDensity`: joint Lebesgue density of the first `r` order statistics (`0 < r ≤ d`), `(d! / (d - r)!) * S_μ(x_{r-1})^{d - r} * ∏_{k < r} f(x_k)`.
- `ProbabilityTheory.orderStatPairDensity`: joint Lebesgue density of a pair `(X_{(i)}, X_{(j)})` (`i < j < d`), `(d! / (i! * (j - i - 1)! * (d - j - 1)!)) * F_μ(u)^i * (F_μ(v) - F_μ(u))^{j - i - 1} * S_μ(v)^{d - j - 1} * f(u) * f(v)`.
3. **Full Order-Statistic Vector Pushforward Density**:
- `ProbabilityTheory.orderStatVec`: the sorted vector `fun k ↦ TauCeti.orderStatistic k (X · ω)`.
- `ProbabilityTheory.map_orderStatVec_eq_withDensity`: pushforward law of `orderStatVec X`.

**Main declarations**

- `ProbabilityTheory.IsStochInc`, `ProbabilityTheory.isStochInc_def`, `ProbabilityTheory.IsStochInc.of_hasCondDistrib`, `ProbabilityTheory.IsStochInc.of_hasCondDistrib_nonneg`, `ProbabilityTheory.IsStochInc.of_indepFun`, `ProbabilityTheory.IsStochInc.isPosRegressionDep`: canonical full-threshold stochastic increasingness / positive regression dependence.
- `ProbabilityTheory.IsPosRegressionDep`, `ProbabilityTheory.isPosRegressionDep_def`, `ProbabilityTheory.isPosRegressionDep_iff`, `ProbabilityTheory.IsPosRegressionDep.of_hasCondDistrib`, `ProbabilityTheory.IsPosRegressionDep.of_indepFun`: nonnegative-threshold positive regression dependence.
- `ProbabilityTheory.IsCondIncInSeq`, `ProbabilityTheory.isCondIncInSeq_def`, `ProbabilityTheory.isCondIncInSeq_iff`, `ProbabilityTheory.IsCondIncInSeq.of_hasCondDistrib`, `ProbabilityTheory.isCondIncInSeq_of_le_one`, `ProbabilityTheory.IsCondIncInSeq.of_iIndepFun`: conditionally increasing in sequence.
- `ProbabilityTheory.orderStatDensity`, `ProbabilityTheory.orderStatInitDensity`, `ProbabilityTheory.orderStatPairDensity`: explicit order-statistic joint densities and their nonnegativity, measurability, and support properties.
- `ProbabilityTheory.orderStatVec`, `ProbabilityTheory.map_orderStatVec_eq_withDensity`: full order-statistic vector and its exact pushforward Lebesgue density.

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Arnold, Balakrishnan & Nagaraja 2008](https://doi.org/10.1137/1.9780898719062), *A First Course in Order Statistics*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*


### Association of Order Statistics and Parametric Stochastic Domination

`PaperLib.Statistics.Dependence.OrderStatisticsAssociation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/OrderStatisticsAssociation.lean) · 21 public theorems · 3 definitions · 499 lines

This module develops two complementary positivity tools in probability and statistics:

1. **Association of order statistics (Esary–Proschan–Walkup, 1967):** the coordinatewise sorting map `orderStatTuple` is monotone, preserves positive association of random vectors, and in particular implies that the vector of order statistics of independent random variables is positively associated. We also extend the covariance inequality for associated random vectors from square-integrable to arbitrary integrable monotone functions with integrable product via truncation and dominated convergence.
2. **Uniform distribution on the order simplex:** we define `MeasureTheory.orderSimplexUniform`, show directly via permutation symmetry of Lebesgue measure that it is the pushforward law of the order statistics of i.i.d. uniform random variables on `(a, b]`, and deduce that it is positively associated.
3. **Parametric stochastic domination:** we prove first-order stochastic domination for the geometric and exponential families with respect to their success/rate parameters.

**Public declarations** (extracted from source; the module docstring lists none)

`orderStatTuple`, `orderStatTuple_def`, `orderStatTuple_apply`, `monotone_orderStatTuple`, `orderStatTuple_comp_perm`, `orderStatTuple_of_monotone`, `orderStatTuple_monotone`, `measurable_orderStatTuple`, `IsAssociated.orderStatTuple`, `isAssociated_orderStatTuple_pi`, `IsAssociated.integral_mul_ge_mul_integral`, `orderSimplexUniform`, `orderSimplexUniform_def`, `orderSimplexUniform_apply`, `isProbabilityMeasure_orderSimplexUniform`, `integral_orderSimplexUniform`, `map_orderStatTuple_pi_uniformMeasure`, `isAssociated_orderSimplexUniform`, `stochasticallyDominates_geometricMeasure`, `stochasticallyDominates_expMeasure`, `witness_isAssociated_orderSimplexUniform`, `witness_stochasticallyDominates_geometricMeasure`, `witness_stochasticallyDominates_expMeasure`

**Sources**: [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*


### Positive and Negative Quadrant Dependence, Survival Duality, and Copula Order

`PaperLib.Statistics.Dependence.Quadrant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Quadrant/Basic.lean) · 38 public theorems · 4 definitions · 484 lines

This module develops Lehmann's bivariate positive and negative quadrant dependence on `ℝ × ℝ` and on general probability spaces, symmetry and almost-everywhere congruence, pushforward bridges, quadrant indicator covariance and survival equivalences, independence as the intersection of PQD and NQD, polarity of monotone and antithetic quantile couplings, implication from positive association, and concordance characterizations via Sklar's copula for atomless marginals.

**Main declarations**

- `ProbabilityTheory.IsPosQuadrantDep`, `ProbabilityTheory.IsNegQuadrantDep`: measure-level positive and negative quadrant dependence on `Measure (ℝ × ℝ)`.
- `ProbabilityTheory.IsPosQuadrantDepFun`, `ProbabilityTheory.IsNegQuadrantDepFun`: random-variable positive and negative quadrant dependence on `(Ω, μ)`.
- `ProbabilityTheory.isPosQuadrantDepFun_iff_map`, `ProbabilityTheory.isNegQuadrantDepFun_iff_map`: pushforward characterizations on `ℝ × ℝ`.
- `ProbabilityTheory.jointSurvival_sub_eq_jointCdf_sub`, `ProbabilityTheory.covariance_indicator_Iic`, `ProbabilityTheory.covariance_indicator_Ioi`, `ProbabilityTheory.covariance_indicator_Iic_eq_Ioi`: quadrant indicator covariance and survival surplus identities.
- `ProbabilityTheory.isPosQuadrantDep_iff_jointSurvival`, `ProbabilityTheory.isNegQuadrantDep_iff_jointSurvival`: survival equivalences.
- `ProbabilityTheory.isPosQuadrantDep_and_isNegQuadrantDep_iff`, `ProbabilityTheory.isPosQuadrantDepFun_and_isNegQuadrantDepFun_iff_indepFun`: independence as the intersection of positive and negative quadrant dependence.
- `ProbabilityTheory.isPosQuadrantDep_quantileCoupling`, `ProbabilityTheory.isNegQuadrantDep_antitheticCoupling`: polarity of monotone and antithetic quantile couplings.
- `ProbabilityTheory.IsAssociated.isPosQuadrantDep`, `ProbabilityTheory.IsAssociated.isPosQuadrantDepFun`: positive association implies positive quadrant dependence.
- `ProbabilityTheory.isPosQuadrantDep_iff_indep_le_sklarCopula`, `ProbabilityTheory.isNegQuadrantDep_iff_sklarCopula_le_indep`: concordance comparisons against `Copula.indep` for atomless marginals.

**Sources**: [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Esary, Proschan & Walkup 1967](https://doi.org/10.1214/aoms/1177698701), *Association of Random Variables, with Applications*


### Quadrant Dependence Counterexamples, Nontrivial Witnesses, and Hierarchy Strictness

`PaperLib.Statistics.Dependence.Quadrant.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Quadrant/Examples.lean) · 38 public theorems · 3 definitions · 449 lines

This module provides finite-space witnesses and counterexamples for the positive and negative quadrant dependence hierarchy, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Three-point uncorrelated dependent counterexample**: the symmetric–squared pair `(symFinThree, sqFinThree)` on `(Fin 3, uniformFinThreeMeasure)` has zero covariance and zero Pearson correlation yet fails both positive quadrant dependence (`PQD`) and negative quadrant dependence (`NQD`), hence is not independent.
2. **Rademacher non-vacuity and non-tautology witnesses**: comonotonic and countermonotonic Rademacher pairs `(rademacherBool, rademacherBool)` and `(rademacherBool, -rademacherBool)` on `(Bool, fairBoolMeasure)` witness non-vacuity and non-tautology of `PQD` and `NQD` at both the measure and random-variable levels.
3. **Comonotonicity and hierarchy strictness**: comonotonicity (`Monovary`) implies positive association and hence `PQD`, while independent Rademacher coordinates on `Bool × Bool` and the three-point counterexample separate the outer implications of the hierarchy: comonotonicity ⟹ positive association and `PQD` ⟹ nonnegative covariance.

**Main definitions**

- `PaperLib.Statistics.Dependence.uniformFinThreeMeasure`: uniform probability measure on `Fin 3`.
- `PaperLib.Statistics.Dependence.symFinThree`: symmetric centered observable mapping `0 ↦ -1`, `1 ↦ 0`, `2 ↦ 1`.
- `PaperLib.Statistics.Dependence.sqFinThree`: squared observable `i ↦ symFinThree i ^ 2`.

**Main results**

- `PaperLib.Statistics.Dependence.integral_uniformFinThreeMeasure`, `PaperLib.Statistics.Dependence.memLp_symFinThree`, `PaperLib.Statistics.Dependence.memLp_sqFinThree`, `PaperLib.Statistics.Dependence.integral_symFinThree`, `PaperLib.Statistics.Dependence.integral_sqFinThree`: integration and `L²` integrability on the uniform three-point space.
- `PaperLib.Statistics.Dependence.covariance_symFinThree_sqFinThree`, `PaperLib.Statistics.Dependence.pearsonCorr_symFinThree_sqFinThree`, `PaperLib.Statistics.Dependence.not_isPosQuadrantDepFun_symFinThree_sqFinThree`, `PaperLib.Statistics.Dependence.not_isNegQuadrantDepFun_symFinThree_sqFinThree`, `PaperLib.Statistics.Dependence.not_indepFun_symFinThree_sqFinThree`: uncorrelated dependent three-point counterexample.
- `PaperLib.Statistics.Dependence.isPosQuadrantDepFun_rademacherBool_self`, `PaperLib.Statistics.Dependence.not_isNegQuadrantDepFun_rademacherBool_self`, `PaperLib.Statistics.Dependence.isNegQuadrantDepFun_rademacherBool_neg`, `PaperLib.Statistics.Dependence.not_isPosQuadrantDepFun_rademacherBool_neg`, `PaperLib.Statistics.Dependence.exists_isPosQuadrantDep`, `PaperLib.Statistics.Dependence.exists_isNegQuadrantDep`, `PaperLib.Statistics.Dependence.exists_not_isPosQuadrantDep`, `PaperLib.Statistics.Dependence.exists_not_isNegQuadrantDep`, `PaperLib.Statistics.Dependence.exists_isPosQuadrantDepFun`, `PaperLib.Statistics.Dependence.exists_not_isPosQuadrantDepFun`, `PaperLib.Statistics.Dependence.exists_isNegQuadrantDepFun`, `PaperLib.Statistics.Dependence.exists_not_isNegQuadrantDepFun`: Rademacher polarity and measure- and variable-level non-vacuity witnesses.
- `PaperLib.Statistics.Dependence.Monovary.isAssociated_prodMk`, `PaperLib.Statistics.Dependence.Monovary.isPosQuadrantDepFun`, `PaperLib.Statistics.Dependence.isAssociated_rademacherBool_prod`, `PaperLib.Statistics.Dependence.not_monovary_rademacherBool_prod`, `PaperLib.Statistics.Dependence.exists_isAssociated_not_monovary`, `PaperLib.Statistics.Dependence.exists_covariance_nonneg_not_isPosQuadrantDepFun`: comonotonicity-to-association implication and strictness separations.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Hoeffding's Covariance Identity and Lehmann's Uncorrelatedness–Independence Theorem

`PaperLib.Statistics.Dependence.Quadrant.Hoeffding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Quadrant/Hoeffding.lean) · 12 public theorems · 2 definitions · 464 lines

This module proves Hoeffding's planar Lebesgue integral representation for the covariance of square-integrable real random variables (`cov[X, Y; μ] = ∫ (F_{X,Y}(x, y) - F_X(x) F_Y(y)) dx dy`) together with its measure-level specialization on `(ℝ × ℝ, π)`, and deduces Lehmann's theorem characterizing independence by vanishing covariance under either positive or negative quadrant dependence.

**Main declarations**

- `ProbabilityTheory.integrable_jointCdf_sub_cdf_mul`, `ProbabilityTheory.covariance_eq_integral_jointCdf_sub`, `ProbabilityTheory.integrable_jointCdf_sub`, `ProbabilityTheory.covariance_fst_snd_eq_integral_jointCdf_sub`: Hoeffding's covariance identity.
- `ProbabilityTheory.IsPosQuadrantDepFun.covariance_nonneg`, `ProbabilityTheory.IsPosQuadrantDepFun.covariance_eq_zero_iff_indepFun`, `ProbabilityTheory.IsNegQuadrantDepFun.covariance_nonpos`, `ProbabilityTheory.IsNegQuadrantDepFun.covariance_eq_zero_iff_indepFun`: Lehmann's theorem and its negative-dependence dual.
- `ProbabilityTheory.IsPosQuadrantDep.covariance_fst_snd_nonneg`, `ProbabilityTheory.IsPosQuadrantDep.covariance_fst_snd_eq_zero_iff`, `ProbabilityTheory.IsNegQuadrantDep.covariance_fst_snd_nonpos`, `ProbabilityTheory.IsNegQuadrantDep.covariance_fst_snd_eq_zero_iff`: measure-level Lehmann criteria on `(ℝ × ℝ, π)`.

**Sources**: [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Multivariate Orthant Dependence, Bivariate Duality, and Parallel Inclusion–Exclusion

`PaperLib.Statistics.Dependence.Quadrant.Orthant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/Quadrant/Orthant.lean) · 67 public theorems · 12 definitions · 1,088 lines

This module develops multivariate joint survival functions and cumulative distribution functions on `ι → ℝ`, positive and negative upper/lower orthant dependence (`IsPUOD`, `IsNUOD`, `IsPLOD`, `IsNLOD`) at both the measure level and the random-variable level, diagonal series and parallel system comparisons against independent marginals, equivalence with bivariate quadrant dependence (`PQD`/`NQD`) and opposite-sign surplus duality on `Fin 2`, Poincaré's inclusion–exclusion formula for the survival function of finite parallel systems, and strict separation witnesses showing that diagonal survival comparison does not imply orthant dependence.

**Main declarations**

- `ProbabilityTheory.jointSurvivalPi`, `ProbabilityTheory.jointCdfPi`: multivariate joint survival function and joint cumulative distribution function on `Measure (ι → ℝ)`.
- `ProbabilityTheory.IsPUOD`, `ProbabilityTheory.IsNUOD`, `ProbabilityTheory.IsPLOD`, `ProbabilityTheory.IsNLOD`: measure-level positive/negative upper/lower orthant dependence.
- `ProbabilityTheory.IsPUODFun`, `ProbabilityTheory.IsNUODFun`, `ProbabilityTheory.IsPLODFun`, `ProbabilityTheory.IsNLODFun`: random-variable orthant dependence predicates and pushforward equivalences.
- `ProbabilityTheory.IsPUOD.prod_survivalFun_le_series`, `ProbabilityTheory.IsNUOD.series_le_prod_survivalFun`, `ProbabilityTheory.IsPLOD.parallel_le_one_sub_prod_cdf`, `ProbabilityTheory.IsNLOD.one_sub_prod_cdf_le_parallel`: diagonal series and parallel system survival inequalities.
- `ProbabilityTheory.isPUOD_finTwo_iff_isPosQuadrantDep`, `ProbabilityTheory.isNUOD_finTwo_iff_isNegQuadrantDep`, `ProbabilityTheory.isPLOD_finTwo_iff_isPosQuadrantDep`, `ProbabilityTheory.isNLOD_finTwo_iff_isNegQuadrantDep`, `ProbabilityTheory.isPUOD_finTwo_iff_isPLOD`, `ProbabilityTheory.isNUOD_finTwo_iff_isNLOD`, `ProbabilityTheory.survivalFun_max_finTwo_sub_eq`: bivariate `Fin 2` quadrant equivalences and opposite-sign series–parallel duality.
- `ProbabilityTheory.survivalFun_max_eq_sum_powerset`, `ProbabilityTheory.measureReal_forall_mem_lt_eq_jointSurvivalPi`, `ProbabilityTheory.survivalFun_max_eq_sum_powerset_zero`: Poincaré inclusion–exclusion survival formulas for finite parallel systems.
- `ProbabilityTheory.exists_isPUOD_and_isPLOD_not_indep`, `ProbabilityTheory.exists_isNUOD_and_isNLOD_not_indep`, `ProbabilityTheory.exists_not_isPUOD`, `ProbabilityTheory.orthantDiagWitnessMeasure`, `ProbabilityTheory.exists_series_diag_le_and_not_isPUOD`: non-vacuity and strict separation witnesses showing diagonal series dominance does not imply `IsPUOD` or `IsPLOD`.

**Sources**: [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Joe 1997](https://doi.org/10.1201/b13150), *Multivariate Models and Multivariate Dependence Concepts*; [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*


### Székely Radial Cosine and Capped Singular Kernels

`PaperLib.Statistics.Dependence.RadialCosineKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/RadialCosineKernel.lean) · 19 public theorems · 4 definitions · 1,026 lines

Schwinger-parameter theory of radial singular-kernel integrals on finite-dimensional Euclidean spaces underlying population distance covariance and energy statistics, following Székely, Rizzo, and Bakirov (2007) and Székely and Rizzo (2013), proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.szekelyConstant`: normalizing constant $c_p = \pi^{(p+1)/2} / \Gamma((p+1)/2)$, with `ProbabilityTheory.szekelyConstant_def`, `ProbabilityTheory.szekelyConstant_one`, `ProbabilityTheory.szekelyConstant_pos`, `ProbabilityTheory.szekelyConstant_ne_zero`, and `ProbabilityTheory.inv_szekelyConstant_one_mul`.
- `ProbabilityTheory.integrable_one_sub_cos_inner_div_norm_pow`, `ProbabilityTheory.integral_one_sub_cos_inner_div_norm_pow`: radial cosine singular integral $\int_{\mathbb{R}^p} (1 - \cos\langle s, x\rangle) / \|s\|^{p+1}\,\mathrm{d}s = c_p \|x\|$.
- `ProbabilityTheory.cappedRadialConstant`, `ProbabilityTheory.integrable_min_four_mul_sq_div_norm_pow`, `ProbabilityTheory.integral_min_four_mul_sq_div_norm_pow`: integrability and homogeneous linear scaling of the radial capped-quadratic singular kernel $s \mapsto \min(4, \|s\|^2 a^2) / \|s\|^{p+1}$.
- `ProbabilityTheory.szekelyFourPointFactor`, `ProbabilityTheory.szekelyFourPointKernel`, `ProbabilityTheory.integrable_szekelyFourPointKernel_slice`, `ProbabilityTheory.integral_norm_szekelyFourPointKernel_le`, `ProbabilityTheory.integral_szekelyFourPointKernel_slice`: four-point product Fourier cosine kernel and its exact Euclidean slice integral and first-moment norm bound.

**Sources**: [Székely, Rizzo & Bakirov 2007](https://doi.org/10.1214/009053607000000505), *Measuring and testing dependence by correlation of distances*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*; Rudin 1987, *Real and Complex Analysis*


### Positive Regression Dependence on a Subset (PRDS)

`PaperLib.Statistics.Dependence.RegressionDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/RegressionDependence.lean) · 47 public theorems · 5 definitions · 1,445 lines

This module formalizes Positive Regression Dependence on a Subset (`ProbabilityTheory.IsPRDSOn` and `ProbabilityTheory.IsPRDS`) in the sense of Benjamini and Yekutieli (2001) and Sarkar (2002), together with kernel disintegration criteria, structural closure laws, two-component stochastically ordered mixtures, positively correlated one-sided Gaussian `p`-values, and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.IsPRDSOn`, `ProbabilityTheory.IsPRDS`, `ProbabilityTheory.isPRDSOn_iff_exists_monotone_real`: PRDS via `ProbabilityTheory.condDistrib` and its `.real` characterization.
- `ProbabilityTheory.exists_monotone_condDistrib_of_condKernel`, `ProbabilityTheory.isPRDSOn_of_condKernel`: explicit Markov-kernel disintegration criteria on a full-measure support set.
- `ProbabilityTheory.IsPRDSOn.mono`, `ProbabilityTheory.IsPRDSOn.comp_equiv`, `ProbabilityTheory.IsPRDSOn.comp_strictMono`, `ProbabilityTheory.iIndepFun.isPRDS`, `ProbabilityTheory.IsPRDSOn.sumElim_indep`, `ProbabilityTheory.IsPRDS.snoc_indep`: subset monotonicity, strictly monotone invariance, mutual independence, and independent extensions.
- `ProbabilityTheory.twoComponentMixture`, `ProbabilityTheory.isPRDS_twoComponentMixture`, `ProbabilityTheory.isPRDS_twoComponentMixture_of_maps`: stochastically ordered latent mixtures.
- `ProbabilityTheory.hasLaw_gaussianQ_uniformMeasure`, `ProbabilityTheory.isPRDS_gaussianQ_commonFactor`, `ProbabilityTheory.isPRDS_gaussianQ_equicorr`: uniform marginals and PRDS for one-sided positively correlated Gaussian `p`-values.
- `ProbabilityTheory.isPRDS_id_pi_uniform_fin_two`, `ProbabilityTheory.isPRDS_gaussianQ_equicorr_half_fin_two`, `ProbabilityTheory.not_isPRDS_countermonotonic_uniform_fin_two`, `ProbabilityTheory.not_isPRDS_gaussianQ_signOpposite`: base-case and sharpness examples.

**Sources**: [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*; [Sarkar 2002](https://doi.org/10.1214/aos/1015362192), *Some Results on False Discovery Rate in Stepwise multiple testing procedures*; [Lehmann 1966](https://doi.org/10.1214/aoms/1177699260), *Some Concepts of Dependence*


### Finite-Sample Midranks and Spearman Rank Correlation

`PaperLib.Statistics.Dependence.SampleSpearman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/SampleSpearman.lean) · 37 public theorems · 2 definitions · 709 lines

Flags: 1 formalization caveat

This module develops finite-sample midranks (average ranks for ties) and the finite-sample Spearman rank correlation coefficient on real tuples `Fin W → ℝ`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite-Sample Midranks**: Definition `PaperLib.ProbabilityTheory.sampleMidrank` assigning to index `k : Fin W` the average 1-based rank `(#{i | u i < u k} + #{i | u i ≤ u k} + 1) / 2`, constant evaluation, permutation equivariance, strict monotone invariance, strict antitone reflection, order monotonicity and strict monotonicity, identification with `((Tuple.sort u).symm k : ℝ) + 1` on injective tuples, exact tie-invariant rank sum `W * (W + 1) / 2`, unit-interval `[1, W]` bounds, and the tie-free sum-of-squares identity.
2. **Finite-Sample Spearman Rank Correlation**: Definition `PaperLib.ProbabilityTheory.sampleSpearmanCorr` as the Pearson linear correlation of `sampleMidrank u` and `sampleMidrank v` under the uniform discrete probability measure `Measure.uniformOfFinset Finset.univ` on `Fin W` (evaluating to `0` when `W = 0`), symmetry, `[-1, 1]` range bounds, vanishing on constant samples, strict monotone invariance, strict antitone sign reversal, simultaneous permutation invariance, unit self-correlation on non-constant samples, and the classical tie-free rank-difference formula `1 - 6 * ∑ k, (R k - S k) ^ 2 / (W * (W ^ 2 - 1))` for `W ≥ 2`.
3. **Concrete Non-Degenerate `Fin 4` Examples**: Exact evaluations on strictly monotone, strictly antitone, interior tie-free, and tied `Fin 4` samples (including separation from the tie-free formula in the presence of ties).

**Main definitions**

- `PaperLib.ProbabilityTheory.sampleMidrank`: finite-sample midrank with ties resolved by averaging.
- `PaperLib.ProbabilityTheory.sampleSpearmanCorr`: finite-sample Spearman rank correlation.

**Main results**

- `PaperLib.ProbabilityTheory.sampleMidrank_const`, `PaperLib.ProbabilityTheory.sampleMidrank_comp_perm`, `PaperLib.ProbabilityTheory.sampleMidrank_comp_strictMono`, `PaperLib.ProbabilityTheory.sampleMidrank_comp_strictAnti`: constant, permutation, and monotone/antitone laws for midranks.
- `PaperLib.ProbabilityTheory.sampleMidrank_mono_of_le`, `PaperLib.ProbabilityTheory.sampleMidrank_strictMono_of_lt`, `PaperLib.ProbabilityTheory.sampleMidrank_le_iff_le`, `PaperLib.ProbabilityTheory.sampleMidrank_lt_iff_lt`, `PaperLib.ProbabilityTheory.sampleMidrank_eq_of_injective`, `PaperLib.ProbabilityTheory.sum_sampleMidrank`, `PaperLib.ProbabilityTheory.sampleMidrank_mem_Icc`, `PaperLib.ProbabilityTheory.sum_sampleMidrank_sq_of_injective`: order preservation, injective sort formula, tie-invariant rank sum, `[1, W]` bounds, and injective sum of squares.
- `PaperLib.ProbabilityTheory.sampleSpearmanCorr_eq_pearsonCorr`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comm`, `PaperLib.ProbabilityTheory.abs_sampleSpearmanCorr_le_one`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_mem_Icc`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_const_left`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_const_right`: Pearson characterization, symmetry, `[-1, 1]` bounds, and constant vanishing.
- `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_strictMono_left`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_strictMono_right`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_strictMono`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_strictAnti_left`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_strictAnti_right`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_strictAnti`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_comp_perm`: monotone, antitone, and permutation laws.
- `PaperLib.ProbabilityTheory.sampleSpearmanCorr_self_of_not_const`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_eq_one_sub_of_injective`: non-constant self-correlation and classical tie-free rank-difference formula.
- `PaperLib.ProbabilityTheory.sampleSpearmanCorr_fin4_monotone`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_fin4_antitone`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_fin4_interior`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_fin4_ties`, `PaperLib.ProbabilityTheory.sampleSpearmanCorr_fin4_ties_ne_tieFree`: concrete `Fin 4` evaluations and tie separation.

**Sources**: [Spearman 1904](https://doi.org/10.2307/1412159), *The Proof and Measurement of Association between Two Things*; [Lehmann 2006](https://zbmath.org/1217.62061), *Nonparametrics: Statistical Methods Based on Ranks*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Bivariate and Multivariate Total Positivity of Order Two ($\mathrm{TP}_2$ / $\mathrm{MTP}_2$)

`PaperLib.Statistics.Dependence.TotalPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/TotalPositivity.lean) · 25 public theorems · 5 definitions · 702 lines

Bivariate total positivity of order two ($\mathrm{TP}_2$, Karlin 1968), multivariate total positivity of order two ($\mathrm{MTP}_2$) and pairwise $\mathrm{TP}_2$ on product lattices (Karlin and Rinott 1980), the Karlin–Rinott equivalence between pairwise $\mathrm{TP}_2$ and $\mathrm{MTP}_2$ for strictly positive functions, and a continuous compactly supported probability-density counterexample on $\mathbb{R}^3$ showing that strict positivity cannot be omitted.

**Main declarations**

- Bivariate $\mathrm{TP}_2$: `ProbabilityTheory.IsTotallyPositiveTwo`, `ProbabilityTheory.isTotallyPositiveTwo_def`, `ProbabilityTheory.isTotallyPositiveTwo_iff`, `ProbabilityTheory.IsTotallyPositiveTwo.swap`, `ProbabilityTheory.isTotallyPositiveTwo_swap_iff`, `ProbabilityTheory.IsTotallyPositiveTwo.mul_const`, `ProbabilityTheory.IsTotallyPositiveTwo.const_mul`, `ProbabilityTheory.IsTotallyPositiveTwo.comp_monotone`, `ProbabilityTheory.isTotallyPositiveTwo_of_nonneg_prod`, `ProbabilityTheory.isTotallyPositiveTwo_exp_mul`.
- Multivariate $\mathrm{MTP}_2$ and pairwise $\mathrm{TP}_2$: `ProbabilityTheory.IsMultivariateTP2`, `ProbabilityTheory.isMultivariateTP2_def`, `ProbabilityTheory.isMultivariateTP2_iff`, `ProbabilityTheory.isMultivariateTP2_of_subsingleton`, `ProbabilityTheory.IsMultivariateTP2.comp_equiv`, `ProbabilityTheory.IsMultivariateTP2.mul`, `ProbabilityTheory.IsMultivariateTP2.comp_monotone`, `ProbabilityTheory.isMultivariateTP2_pi_prod`, `ProbabilityTheory.IsPairwiseTP2`, `ProbabilityTheory.isPairwiseTP2_def`, `ProbabilityTheory.isPairwiseTP2_iff`, `ProbabilityTheory.IsMultivariateTP2.isPairwiseTP2`, `ProbabilityTheory.IsPairwiseTP2.comp_equiv`, `ProbabilityTheory.IsPairwiseTP2.mul`, `ProbabilityTheory.IsPairwiseTP2.comp_monotone`.
- Karlin–Rinott equivalence and counterexample: `ProbabilityTheory.IsPairwiseTP2.isMultivariateTP2_of_pos`, `ProbabilityTheory.isMultivariateTP2_iff_isPairwiseTP2_of_pos`, `ProbabilityTheory.exists_isPairwiseTP2_and_not_isMultivariateTP2`.

**Sources**: [Karlin 1968](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0230102), *Total Positivity. Volume I*; [Karlin & Rinott 1980](https://doi.org/10.1016/0047-259x(80)90065-2), *Classes of orderings of measures and related correlation inequalities. I. Multivariate totally positive distributions*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*


### Closure Properties of Multivariate Total Positivity of Order Two ($\mathrm{MTP}_2$)

`PaperLib.Statistics.Dependence.TotalPositivityClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/TotalPositivityClosure.lean) · 7 public theorems · 0 definitions · 265 lines

Closure theorems for $\mathrm{MTP}_2$ and pairwise $\mathrm{TP}_2$ derived from the continuous Ahlswede–Daykin four-functions inequality (`PaperLib.Statistics.Dependence.AhlswedeDaykin`):

- `ProbabilityTheory.IsMultivariateTP2.lintegral_drop`, `ProbabilityTheory.IsMultivariateTP2.integral_drop`: coordinate marginalization preserves $\mathrm{MTP}_2$ with respect to any $\sigma$-finite measure on $\mathbb{R}$.
- `ProbabilityTheory.IsMultivariateTP2.jointSurvival_pi`: upper-orthant joint survival function $x \mapsto \int_{\prod_i (x_i, \infty)} f(z)\,dz$ of an integrable nonnegative $\mathrm{MTP}_2$ density is $\mathrm{MTP}_2$.
- `ProbabilityTheory.isMultivariateTP2_append_mul`, `ProbabilityTheory.isPairwiseTP2_append_mul`: independent concatenation of nonnegative $\mathrm{MTP}_2$ / pairwise $\mathrm{TP}_2$ functions.
- `ProbabilityTheory.IsMultivariateTP2.kernelMixture`, `ProbabilityTheory.IsPairwiseTP2.kernelMixture`: conditional-independence mixtures $\int \prod_i q_i(x_i, y)\,d\nu(y)$ of measurable bivariate $\mathrm{TP}_2$ kernels are $\mathrm{MTP}_2$ and pairwise $\mathrm{TP}_2$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsMultivariateTP2.lintegral_drop`, `IsMultivariateTP2.integral_drop`, `IsMultivariateTP2.jointSurvival_pi`, `isMultivariateTP2_append_mul`, `isPairwiseTP2_append_mul`, `IsMultivariateTP2.kernelMixture`, `IsPairwiseTP2.kernelMixture`

**Sources**: [Karlin & Rinott 1980](https://doi.org/10.1016/0047-259x(80)90065-2), *Classes of orderings of measures and related correlation inequalities. I. Multivariate totally positive distributions*; [Ahlswede & Daykin 1978](https://doi.org/10.1007/bf00536201), *An inequality for the weights of two families of sets, their unions and intersections*; [Karlin 1968](https://mathscinet.ams.org/mathscinet-getitem?mr=MR0230102), *Total Positivity. Volume I*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*


### Uniform Order-Statistic Marginal and Spacing Distributions

`PaperLib.Statistics.Dependence.UniformSpacings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Dependence/UniformSpacings.lean) · 6 public theorems · 0 definitions · 760 lines

Exact binomial tail formulas and multiplicative Chernoff concentration bounds for order statistics and spacings of independent standard uniform random variables on `(0, 1]`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ProbabilityTheory.integral_beta_density_Icc_eq_sum_binomial`: beta survival integral to binomial cumulative sum identity.
- `PaperLib.ProbabilityTheory.uniform_orderStat_le_eq_binomial`, `PaperLib.ProbabilityTheory.uniform_orderStat_ge_eq_binomial`: exact binomial tail formulas for single uniform order statistics.
- `PaperLib.ProbabilityTheory.uniform_orderStat_diff_ge_eq_binomial`: exact binomial tail formula for uniform order-statistic spacings.
- `PaperLib.ProbabilityTheory.uniform_orderStat_diff_ge_le_exp`: multiplicative Chernoff tail bound for uniform order-statistic spacings.
- `PaperLib.ProbabilityTheory.uniform_orderStat_diff_ge_finTwo_eq`: exact `n = 2` uniform spacing probability evaluation.

**Sources**: [Pyke 1965](https://doi.org/10.1111/j.2517-6161.1965.tb00602.x), *Spacings*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


