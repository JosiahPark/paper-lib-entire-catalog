# Multivariate

Area `PaperLib.Statistics.Multivariate` of DeepMind's PaperLib: 21 modules, 908 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AitchisonSimplex` | 98 | Aitchison Simplex Geometry, Log-Ratio Transformations, and Contrast Matrices |
| `ComplexElliptical` | 22 | Complex Elliptically Symmetric Scale Mixtures, Huber Calibration, and Complex MVT Kurtosis |
| `ComplexMahalanobis` | 26 | Complex Hermitian Mahalanobis Quadratic Forms and Proper Complex Gaussian Calibration |
| `ComplexPCA` | 23 | Complex Hermitian PCA, Subspace Optimality, and CSCG Karhunen–Loève Diagonalization |
| `CompositionalSimplex` | 67 | Compositional Data Geometry and Power-Transform Calculus on the Open Simplex |
| `FactorCovariance` | 44 | Factor Covariance Matrices, Minimum Right Singular Values, and Gaussian Divergence Bounds |
| `GaussianMixtureMode/Defs` | 60 | Weighted Multivariate Gaussian Mixtures, Critical Points, and Modes |
| `GaussianMixtureMode/OkunoFiniteness` | 16 | Reindexing Equivariance, Base-Case Finiteness, and Simplex Modes for Gaussian Mixtures |
| `GelmanRubin` | 72 | Gelman–Rubin Potential Scale Reduction and Brooks–Gelman Multivariate Diagnostics |
| `HalfspaceDepth/Basic` | 65 | Euclidean Halfspace Depth, Signed Halfspace Depth, and Angular Halfspace Depth |
| `HotellingT2` | 9 | Hotelling's $T^2$ Distribution and Exact Fisher--Snedecor Calibration |
| `LedoitWolf` | 44 | Ledoit–Wolf Linear Covariance Shrinkage and Non-Asymptotic Risk Bounds |
| `MahalanobisCalibration` | 77 | Linear Covariance Shrinkage, Mahalanobis Calibration, and Intersection–Union Testing |
| `MatrixNormalMLE` | 33 | Matrix-Normal Covariance Maximum Likelihood Estimation and Kronecker Calibration |
| `MultivariateRegression` | 20 | Multivariate Gaussian Linear Regression: Estimators and Fixed-Design Calibration |
| `MultivariateRegressionJoint` | 6 | Joint-Design Multivariate Regression Calibration and Separation Witnesses |
| `PCA` | 40 | Principal Component Analysis, Sample Covariance Spectra, and Equivariant Degeneracy |
| `SlicedInverseRegression` | 13 | Sliced Inverse Regression and the Central Subspace |
| `SphericalLikelihood` | 34 | Spherical Gaussian Mixture Likelihoods, Laplace Asymptotics, and Mahalanobis Geometry |
| `TukeyDepth` | 47 | Tukey Halfspace Depth, Empirical Geometry, and Uniform Consistency |
| `TwoDimPCA` | 92 | Rectangular PCA and Two-Directional Two-Dimensional PCA (`(2D)²PCA`) |

### Aitchison Simplex Geometry, Log-Ratio Transformations, and Contrast Matrices

`PaperLib.Statistics.Multivariate.AitchisonSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/AitchisonSimplex.lean) · 98 public theorems · 19 definitions · 1,136 lines

This module develops the Aitchison Hilbert-space geometry of the open $\kappa$-simplex of strictly positive compositions over an arbitrary finite index set $\iota$, together with the centred log-ratio ($\mathrm{clr}$) and isometric log-ratio ($\mathrm{ilr}$) coordinate transformations and explicit Helmert contrast matrices:

1. **Closure operator and open $\kappa$-simplex (`closure`, `Simplex`, `mkOfClosure`)**: scale-invariant normalization $\mathcal{C}_\kappa(x)_i = \kappa x_i / \sum_j x_j$ built on `TauCeti.Probability.dirichletNormalize`, the bundled open $\kappa$-simplex $\mathcal{S}^\iota_\kappa$, and its specialization at $\kappa = 1$ to `StdSimplex ℝ ι`.
2. **Zero-sum hyperplane, geometric mean, and centred log-ratio (`zeroSumSubmodule`, `geomMean`, `clr`, `clrInv`)**: the closed zero-sum subspace $\{v \in \mathbb{R}^\iota \mid \sum_i v_i = 0\}$, the geometric mean $g(x) = \exp(\frac{1}{|\iota|}\sum_i \log x_i) = (\prod_i x_i)^{1/|\iota|}$, the centred log-ratio map $\mathrm{clr}(x)_i = \log(x_i / g(x))$, and mutual inversion between `clr` and exponential closure `clrInv`.
3. **Aitchison vector-space and Hilbert-space structure on `Simplex ι κ`**: perturbation (`+`), uniform neutral composition (`0`), inverse perturbation (`-`), real powering (`•`), the pairwise log-ratio Aitchison inner product `aitchisonInner`, its identity with the Euclidean inner product of $\mathrm{clr}$ images, complete `InnerProductSpace ℝ` instances, and the bundled linear isometric equivalence `clrLinearIsometryEquiv` onto `zeroSumSubmodule ι`.
4. **Contrast matrices, Helmert matrices, and isometric log-ratio (`IsContrastMatrix`, `helmertMatrix`, `ilr`, `ilrInv`, `simplexBasisElem`, `ilrLinearIsometryEquiv`)**: contrast identities $V V^\top = I_p$ and $V^\top V = I_\iota - |\iota|^{-1} J$, zero row sums and dimension relation $|\iota| = p + 1$, the explicit $p \times (p + 1)$ Helmert contrast matrix, orthonormal simplex basis expansions, the linear isometric equivalence onto `EuclideanSpace ℝ (Fin p)`, two-part logit alignment, and a concrete three-part benchmark.

**Main declarations**

- `Statistics.Compositional.closure`, `Statistics.Compositional.Simplex`, `Statistics.Compositional.mkOfClosure`, `Statistics.Compositional.Simplex.toStdSimplex`, `Statistics.Compositional.Simplex.ofStdSimplex`.
- `Statistics.Compositional.zeroSumSubmodule`, `Statistics.Compositional.geomMean`, `Statistics.Compositional.clr`, `Statistics.Compositional.clrMemZeroSum`, `Statistics.Compositional.clrInv`.
- `Statistics.Compositional.aitchisonInner`, `Statistics.Compositional.instAddCommGroupSimplex`, `Statistics.Compositional.instNormedAddCommGroupSimplex`, `Statistics.Compositional.instInnerProductSpaceSimplex`, `Statistics.Compositional.clrLinearIsometryEquiv`, `Statistics.Compositional.instCompleteSpaceSimplex`.
- `Statistics.Compositional.IsContrastMatrix`, `Statistics.Compositional.helmertMatrix`, `Statistics.Compositional.isContrastMatrix_helmertMatrix`, `Statistics.Compositional.ilr`, `Statistics.Compositional.ilrInv`, `Statistics.Compositional.simplexBasisElem`, `Statistics.Compositional.ilrLinearIsometryEquiv`, `Statistics.Compositional.ilr_helmertMatrix_one_apply`, `Statistics.Compositional.fin3BenchmarkComp`.

**Literature-linked results**

- *theorem, exact match* — Isometric properties of clr and ilr maps, orthogonality of the Helmert contrast matrix, and orthonormal basis expansion in the Aitchison simplex. (6 declarations; Aitchison 1986; Egozcue, Pawlowsky-Glahn, Mateu-Figueras & Barceló-Vidal 2003; Pawlowsky-Glahn, Egozcue & Tolosana-Delgado 2015)

**Sources**: [Aitchison 1986](https://doi.org/10.1007/978-94-009-4109-0), *The Statistical Analysis of Compositional Data*; [Pawlowsky-Glahn, Egozcue & Tolosana-Delgado 2015](https://doi.org/10.1002/9781119003144), *Modelling and Analysis of Compositional Data*; [Aitchison 2001](https://openalex.org/W4232780638), *Simplicial inference*; [Egozcue, Pawlowsky-Glahn, Mateu-Figueras & Barceló-Vidal 2003](https://doi.org/10.1023/a:1023818214614), *Isometric Logratio Transformations for Compositional Data Analysis*


### Complex Elliptically Symmetric Scale Mixtures, Huber Calibration, and Complex MVT Kurtosis

`PaperLib.Statistics.Multivariate.ComplexElliptical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/ComplexElliptical.lean) · 22 public theorems · 3 definitions · 791 lines

This module develops reusable multivariate theory for Complex Elliptically Symmetric (CES) Gaussian scale mixtures on `ι → ℂ`, complex multivariate-$t$ (MVT) marginal densities, Huber consistency calibration, and Fisher-information kurtosis parameters:

1. **Gaussian scale-mixture CES density generators and marginal densities**: `cesScaleMixtureDensityGen`, `cesDensity`, Inverse-Gamma mixture evaluation, complex MVT generator `complexMvtDensityGen` and its logarithmic loss, and the scale-mixture pushforward density theorems.
2. **Chi-squared moment shift, Huber consistency factor, and MVT kurtosis $\psi_1^{\mathrm{MVT}}$**: truncated first-moment tail-shift identity, closed-form Huber consistency factor, and $\psi_1^{\mathrm{MVT}} = (2 N + \nu) / (2 (N + 1) + \nu)$.
3. **Nontrivial `Fin 2` sanity example**: non-diagonal complex Hermitian `PosDef` matrix `S` (`S 0 1 ≠ 0`) with exact evaluations of `complexMahalanobisForm`, `complexMvtDensityGen`, and `cesDensity`.

**Main definitions**

- `PaperLib.ProbabilityTheory.cesScaleMixtureDensityGen`: Gaussian scale-mixture CES density generator in complex dimension `N`.
- `PaperLib.ProbabilityTheory.cesDensity`: Complex Elliptically Symmetric density on `ι → ℂ` for scatter matrix `S` and generator `g`.
- `PaperLib.ProbabilityTheory.complexMvtDensityGen`: complex multivariate-$t$ (MVT) density generator with `ν` degrees of freedom in complex dimension `N`.

**Main results**

- `PaperLib.ProbabilityTheory.cesScaleMixtureDensityGen_inverseGammaPDFReal`, `PaperLib.ProbabilityTheory.cesScaleMixtureDensityGen_inverseGammaPDFReal_mvt`, `PaperLib.ProbabilityTheory.neg_log_complexMvtDensityGen`, `PaperLib.ProbabilityTheory.map_scaleMixture_properComplexGaussianMeasure_eq_withDensity`, `PaperLib.ProbabilityTheory.map_mvtScaleMixture_properComplexGaussianMeasure_eq_withDensity`.
- `PaperLib.ProbabilityTheory.integral_Ioo_mul_chiSquaredPDFReal_two_mul`, `PaperLib.ProbabilityTheory.huberConsistency_chiSquared`, `PaperLib.ProbabilityTheory.huberConsistency_properComplexGaussian`, `PaperLib.ProbabilityTheory.psi1_complexMvt`.

**Literature-linked results**

- *theorem, exact match* — Inverse-gamma scale-mixture representation of the complex multivariate-t distribution, Huber M-estimator consistency calibration, and Fisher-information parameter ψ_1. (6 declarations; Ollila, Tyler, Koivunen & Poor 2012; Maronna 1976)

**Sources**: [Schreier & Scharf 2010](https://doi.org/10.1017/cbo9780511815911), *Statistical Signal Processing of Complex-Valued Data*; [Huber 1981](https://doi.org/10.1002/0471725250), *Robust Statistics*; [Kotz & Nadarajah 2004](https://doi.org/10.1017/cbo9780511550683), *Multivariate t-Distributions and Their Applications*; [Ollila, Tyler, Koivunen & Poor 2012](https://doi.org/10.1109/tsp.2012.2212433), *Complex Elliptically Symmetric Distributions: Survey, New Results and Applications*; [Maronna 1976](https://doi.org/10.1214/aos/1176343347), *Robust M-Estimators of Multivariate Location and Scatter*


### Complex Hermitian Mahalanobis Quadratic Forms and Proper Complex Gaussian Calibration

`PaperLib.Statistics.Multivariate.ComplexMahalanobis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/ComplexMahalanobis.lean) · 26 public theorems · 1 definitions · 731 lines

This module develops reusable multivariate theory for complex Hermitian Mahalanobis quadratic forms and their exact chi-squared, moment, and equivariance properties under centered proper complex Gaussian measures on `ι → ℂ`:

1. **Complex Hermitian Mahalanobis quadratic form (`complexMahalanobisForm`)**: `complexMahalanobisForm S y = (star y ⬝ᵥ S⁻¹ *ᵥ y).re`, with zero, negation, complex and real vector-scaling homogeneity, matrix-scaling reciprocity, Euclidean norm-squared specialization at `S = 1`, nonnegativity (`S.PosSemidef`), strict definiteness (`S.PosDef`), congruence invariance under invertible matrices `L`, continuity, and measurability.
2. **Exact chi-squared calibration of proper complex Gaussian quadratic forms**: pushing `TauCeti.Probability.properComplexGaussianMeasure 0 S` (`S.PosDef`) forward along `y ↦ 2 * complexMahalanobisForm S y` yields `TauCeti.Probability.chiSquaredMeasure (2 * |ι|)`, hence `complexMahalanobisForm S y ~ (1 / 2) χ²_{2 |ι|}` (and `∑ i, ‖y i‖ ^ 2 ~ (1 / 2) χ²_{2 |ι|}` at `S = 1`), with exact expectation transfer to `chiSquaredMeasure (2 * |ι|)` and its Lebesgue density on `(0, ∞)`.
3. **Gaussian consistency, second-moment calibration, and radially weighted second moments**: exact Gaussian consistency `|ι|⁻¹ * 𝔼[complexMahalanobisForm S y] = 1`, normalized second-moment calibration `𝔼[(complexMahalanobisForm S y) ^ 2] / (|ι| * (|ι| + 1)) = 1`, and the affine equivariance identity `𝔼[u(complexMahalanobisForm S y) * y_i * conj(y_j)] = (|ι|⁻¹ * 𝔼[t * u(t)]) * S_{i j}` for measurable functions `u : ℝ → ℝ` bounded on `[0, ∞)`.
4. **Nontrivial `Fin 2` witness**: non-diagonal complex Hermitian positive-definite matrix `S` (`S 0 1 = I ≠ 0`, `Re(det S) = 3`) with exact evaluation `complexMahalanobisForm S y = 2` and Gaussian consistency verification.

**Main declarations**

- `ProbabilityTheory.complexMahalanobisForm`, `ProbabilityTheory.complexMahalanobisForm_def`, `ProbabilityTheory.complexMahalanobisForm_zero`, `ProbabilityTheory.complexMahalanobisForm_neg`, `ProbabilityTheory.complexMahalanobisForm_smul`, `ProbabilityTheory.complexMahalanobisForm_real_smul`, `ProbabilityTheory.complexMahalanobisForm_smul_left`, `ProbabilityTheory.complexMahalanobisForm_one`, `ProbabilityTheory.complexMahalanobisForm_nonneg`, `ProbabilityTheory.complexMahalanobisForm_pos_of_ne_zero`, `ProbabilityTheory.complexMahalanobisForm_eq_zero_iff`, `ProbabilityTheory.complexMahalanobisForm_conjTranspose_mul_mul`, `ProbabilityTheory.continuous_complexMahalanobisForm`, `ProbabilityTheory.measurable_complexMahalanobisForm`.
- `ProbabilityTheory.map_two_mul_complexMahalanobisForm_properComplexGaussian`, `ProbabilityTheory.hasLaw_two_mul_complexMahalanobisForm_properComplexGaussian`, `ProbabilityTheory.map_complexMahalanobisForm_properComplexGaussian`, `ProbabilityTheory.hasLaw_complexMahalanobisForm_properComplexGaussian`, `ProbabilityTheory.map_sum_norm_sq_properComplexGaussian`, `ProbabilityTheory.hasLaw_sum_norm_sq_properComplexGaussian`, `ProbabilityTheory.integral_comp_complexMahalanobisForm_properComplexGaussian`, `ProbabilityTheory.integral_comp_complexMahalanobisForm_properComplexGaussian_eq_Ioi`.
- `ProbabilityTheory.gaussConsistency_properComplexGaussian`, `ProbabilityTheory.psi1_properComplexGaussian`, `ProbabilityTheory.integrable_weighted_mul_conj_properComplexGaussian`, `ProbabilityTheory.integral_weighted_mul_conj_properComplexGaussian`.
- `ProbabilityTheory.exists_fin2_complexMahalanobisForm_witness`.

**Literature-linked results**

- *theorem, exact match* — Congruence invariance, exact 2·d² ~ χ²_{2p} law under proper complex Gaussian vectors, Gaussian consistency identity, and weighted outer-product expectation. (6 declarations; Goodman 1963; Ollila, Tyler, Koivunen & Poor 2012; Schreier & Scharf 2010)

**Sources**: [Schreier & Scharf 2010](https://doi.org/10.1017/cbo9780511815911), *Statistical Signal Processing of Complex-Valued Data*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Goodman 1963](https://doi.org/10.1214/aoms/1177704250), *Statistical Analysis Based on a Certain Multivariate Complex Gaussian Distribution (An Introduction)*; [Ollila, Tyler, Koivunen & Poor 2012](https://doi.org/10.1109/tsp.2012.2212433), *Complex Elliptically Symmetric Distributions: Survey, New Results and Applications*


### Complex Hermitian PCA, Subspace Optimality, and CSCG Karhunen–Loève Diagonalization

`PaperLib.Statistics.Multivariate.ComplexPCA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/ComplexPCA.lean) · 23 public theorems · 4 definitions · 867 lines

Foundational theory for Principal Component Analysis (PCA) of complex Hermitian matrices and circularly symmetric proper complex Gaussian (CSCG) random vectors:

1. **Sorted unitary eigendecomposition (`PaperLib.Matrix.IsSortedComplexEigenDecomp`)**:
- Characterization `R = V * diagonal (Complex.ofReal ∘ lam) * Vᴴ` with `V ∈ Matrix.unitaryGroup (Fin M) ℂ` and `Antitone lam`, definitional API (`PaperLib.Matrix.isSortedComplexEigenDecomp_def`, `PaperLib.Matrix.isSortedComplexEigenDecomp_iff`), projections (`.unitary_mem`, `.antitone`, `.eq_conj`, `.isHermitian`, `.eigenvalues_nonneg`, `.trace_eq_sum`), and existence for every complex Hermitian matrix (`PaperLib.Matrix.IsHermitian.exists_isSortedComplexEigenDecomp`).
2. **Complex Ky Fan and Eckart–Young–Mirsky subspace optimality**:
- Trace maximization (`PaperLib.Matrix.IsSortedComplexEigenDecomp.re_trace_mul_le_sum_top`): for any orthonormal `N_P`-frame `W : Matrix (Fin M) (Fin N_P) ℂ` (`Wᴴ * W = 1`, `N_P ≤ M`), `Complex.re (Matrix.trace (Wᴴ * R * W)) ≤ ∑ j : Fin N_P, lam ⟨j.1, lt_of_lt_of_le j.2 hNP⟩`, attained with equality by the leading eigenvector submatrix `V.submatrix id (Fin.castLE hNP)` (`PaperLib.Matrix.IsSortedComplexEigenDecomp.re_trace_mul_submatrix_eq_sum_top`).
- Frobenius low-rank projection optimality (`PaperLib.Matrix.IsSortedComplexEigenDecomp.frobNormSq_sub_proj_ge`): the orthogonal projector onto the top `N_P` eigenvectors of `(c : ℂ) • (Hᴴ * H)` (`0 < c`) minimizes the squared Frobenius reconstruction error `∑ i, ∑ j, ‖(H - H * W * Wᴴ) i j‖ ^ 2` over all frames `W` with `Wᴴ * W = 1`.
3. **Proper complex Gaussian (CSCG) PCA diagonalization and coordinate independence**:
- Unitary modal transformation `z ↦ Vᴴ *ᵥ z` diagonalizes a centered proper complex Gaussian law: `PaperLib.ProbabilityTheory.map_mulVec_conjTranspose_properComplexGaussianMeasure_diagonal` and `PaperLib.ProbabilityTheory.HasLaw.mulVec_conjTranspose_properComplexGaussian_diagonal`, yielding coordinatewise scalar Rayleigh marginal laws (`PaperLib.ProbabilityTheory.HasLaw.eval_mulVec_conjTranspose_properComplexGaussian`) and mutual coordinate independence (`PaperLib.ProbabilityTheory.HasLaw.iIndepFun_mulVec_conjTranspose_properComplexGaussian`).
4. **Concrete `Fin 2` witnesses**:
- Non-diagonal complex Hermitian positive-definite eigendecomposition witness (`PaperLib.Matrix.exists_nontrivial_isSortedComplexEigenDecomp_fin2`) and strict subspace optimality gap witness (`PaperLib.Matrix.exists_nontrivial_complexPCA_subspace_gap_fin2`).

**Main declarations**

- `PaperLib.Matrix.IsSortedComplexEigenDecomp`, `PaperLib.Matrix.isSortedComplexEigenDecomp_def`, `PaperLib.Matrix.isSortedComplexEigenDecomp_iff`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.unitary_mem`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.antitone`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.eq_conj`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.isHermitian`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.eigenvalues_nonneg`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.trace_eq_sum`, `PaperLib.Matrix.IsHermitian.exists_isSortedComplexEigenDecomp`
- `PaperLib.Matrix.IsSortedComplexEigenDecomp.re_trace_mul_le_sum_top`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.re_trace_mul_submatrix_eq_sum_top`, `PaperLib.Matrix.IsSortedComplexEigenDecomp.frobNormSq_sub_proj_ge`
- `PaperLib.ProbabilityTheory.map_mulVec_conjTranspose_properComplexGaussianMeasure_diagonal`, `PaperLib.ProbabilityTheory.map_eval_properComplexGaussianMeasure_diagonal`, `PaperLib.ProbabilityTheory.HasLaw.mulVec_conjTranspose_properComplexGaussian_diagonal`, `PaperLib.ProbabilityTheory.HasLaw.eval_properComplexGaussian_diagonal`, `PaperLib.ProbabilityTheory.HasLaw.iIndepFun_eval_properComplexGaussian_diagonal`, `PaperLib.ProbabilityTheory.HasLaw.eval_mulVec_conjTranspose_properComplexGaussian`, `PaperLib.ProbabilityTheory.HasLaw.iIndepFun_mulVec_conjTranspose_properComplexGaussian`
- `PaperLib.Matrix.exists_nontrivial_isSortedComplexEigenDecomp_fin2`, `PaperLib.Matrix.exists_nontrivial_complexPCA_subspace_gap_fin2`

**Literature-linked results**

- *theorem, exact match* — Existence of sorted unitary diagonalization, Ky Fan maximum-trace and Eckart–Young Frobenius projection optimality, and independence of principal components for proper complex Gaussians. (4 declarations; Horn & Johnson 2012; Fan 1949; Schreier & Scharf 2010; Goodman 1963)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schreier & Scharf 2010](https://doi.org/10.1017/cbo9780511815911), *Statistical Signal Processing of Complex-Valued Data*; [Jolliffe 2002](https://doi.org/10.1007/b98835), *Principal Component Analysis*; [Fan 1949](https://doi.org/10.1073/pnas.35.11.652), *On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I*; [Goodman 1963](https://doi.org/10.1214/aoms/1177704250), *Statistical Analysis Based on a Certain Multivariate Complex Gaussian Distribution (An Introduction)*


### Compositional Data Geometry and Power-Transform Calculus on the Open Simplex

`PaperLib.Statistics.Multivariate.CompositionalSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/CompositionalSimplex.lean) · 67 public theorems · 9 definitions · 929 lines

This module extends `Convexity.openSimplex` and `Convexity.centeredLogRatio` (`PaperLib.Analysis.Convex.CenteredLogRatio`) and bridges `TauCeti.Probability.dirichletNormalize`, `TauCeti.Probability.logisticNormalLogRatio`, and `TauCeti.Probability.logisticNormalChart` (`TauCeti.Probability.Distributions.LogisticNormal.Basic`) with Aitchison vector-space geometry, squared Aitchison distance, Box–Cox and power-transform asymptotics, and partial-derivative calculus on `ι → ℝ`, proved under standard Lean axioms:

1. **Geometric mean and `clr` formula (`geomMean`, `log_geomMean`, `centeredLogRatio_eq_log_div_geomMean`)**: coordinatewise geometric mean `(∏ i, q i) ^ (|ι|⁻¹)`, its arithmetic-mean log identity, and identification of `Convexity.centeredLogRatio q i` with `Real.log (q i / geomMean q)`.
2. **Simplex closure, perturbation, and powering (`simplexClosure`, `simplexPerturb`, `simplexPower`)**: unit-sum normalization bridged to `TauCeti.Probability.dirichletNormalize` (`dirichletNormalize_eq_simplexClosure`), closure onto `Convexity.openSimplex ι`, abelian Aitchison perturbation monoid structure with uniform barycenter identity, real scalar powering laws, and linearity under `Convexity.centeredLogRatio`.
3. **Additive log-ratio bridge (`alr`, `alrInv`)**: coordinatewise additive log-ratio maps on `ι → ℝ` and `{i // i ≠ i₀} → ℝ` bridged directly to `TauCeti.Probability.logisticNormalLogRatio` and `TauCeti.Probability.logisticNormalChart`, with open-simplex bijection and Aitchison linearization laws.
4. **Squared Aitchison distance and power-transform limits (`aitchisonDistSq`, `boxCox`)**: definiteness on `Convexity.openSimplex ι` via `Convexity.centeredLogRatio_injOn_openSimplex`, pairwise and strictly lower-triangular log-ratio representations, zero-exponent Box–Cox limit to `Real.log`, and convergence of rescaled `simplexPower` squared Euclidean distances to `aitchisonDistSq` as `β → 0`.
5. **Coordinate partial derivatives of `Convexity.centeredLogRatio` and `Fin 3` witnesses (`hasDerivAt_centeredLogRatio_update`, `deriv_centeredLogRatio_update`, `hasDerivAt_deriv_centeredLogRatio_update`)**: exact first and second coordinate partial derivatives along `Function.update` on the positive orthant, plus `Fin 3` witnesses.

**Main declarations**

- `Statistics.geomMean`, `Statistics.geomMean_pos`, `Statistics.log_geomMean`, `Statistics.geomMean_const`, `Statistics.geomMean_uniform`.
- `Statistics.simplexClosure`, `Statistics.dirichletNormalize_eq_simplexClosure`, `Statistics.mem_openSimplex_simplexClosure`, `Statistics.simplexClosure_smul_pos`, `Statistics.simplexClosure_of_mem_openSimplex`, `Statistics.simplexPerturb`, `Statistics.simplexPerturb_comm`, `Statistics.simplexPerturb_assoc`, `Statistics.simplexPower`, `Statistics.simplexPower_zero`, `Statistics.simplexPower_one`, `Statistics.simplexPower_mul`.
- `Statistics.centeredLogRatio_eq_log_div_geomMean`, `Statistics.centeredLogRatio_simplexClosure`, `Statistics.centeredLogRatio_simplexPerturb`, `Statistics.centeredLogRatio_simplexPower`, `Statistics.centeredLogRatio_exp_geodesic`.
- `Statistics.alr`, `Statistics.alrInv`, `Statistics.alr_eq_logisticNormalLogRatio`, `Statistics.alrInv_eq_logisticNormalChart`, `Statistics.mem_openSimplex_alrInv`, `Statistics.alr_alrInv`, `Statistics.alrInv_alr`, `Statistics.alr_exp_geodesic`.
- `Statistics.aitchisonDistSq`, `Statistics.aitchisonDistSq_eq_zero_iff`, `Statistics.aitchisonDistSq_eq_pairwise_sum`, `Statistics.aitchisonDistSq_eq_lt_sum`, `Statistics.boxCox`, `Statistics.tendsto_boxCox_zero`, `Statistics.hasDerivAt_simplexPower_zero`, `Statistics.tendsto_inv_sq_mul_weighted_sq_simplexPower`.
- `Statistics.hasDerivAt_centeredLogRatio_update`, `Statistics.deriv_centeredLogRatio_update`, `Statistics.hasDerivAt_deriv_centeredLogRatio_update`, `Statistics.exists_fin3_compositional_witness`.

**Literature-linked results**

- *theorem, exact match* — Invertibility and linearity of alr with respect to perturbation/powering, and Aitchison's pairwise log-ratio distance identity. (6 declarations; Aitchison 1986; Pawlowsky-Glahn, Egozcue & Tolosana-Delgado 2015)

**Sources**: [Aitchison 1986](https://doi.org/10.1007/978-94-009-4109-0), *The Statistical Analysis of Compositional Data*; [Pawlowsky-Glahn, Egozcue & Tolosana-Delgado 2015](https://doi.org/10.1002/9781119003144), *Modelling and Analysis of Compositional Data*; [Box & Cox 1964](https://doi.org/10.1111/j.2517-6161.1964.tb00553.x), *An Analysis of Transformations*


### Factor Covariance Matrices, Minimum Right Singular Values, and Gaussian Divergence Bounds

`PaperLib.Statistics.Multivariate.FactorCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/FactorCovariance.lean) · 44 public theorems · 9 definitions · 1,053 lines

Flags: 1 formalization caveat

Algebraic, spectral, and information-theoretic foundations for structured factor covariance models `Λ * Λᵀ + Δ` and subspace-augmented factor covariances `Λ * (1 + A * Aᵀ) * Λᵀ + Δ` over `ℝ`.

**Main declarations**

- **Factor and subspace factor covariances (`namespace Matrix`)**: `Matrix.factorCovariance`, `Matrix.factorCovariance_isHermitian`, `Matrix.factorCovariance_posDef`, `Matrix.subspaceFactorCovariance`, `Matrix.subspaceFactorCovariance_eq_add`, `Matrix.subspaceFactorCovariance_isHermitian`, `Matrix.subspaceFactorCovariance_posDef`, and Woodbury inverse and determinant formulas `Matrix.factorCovariance_woodbury_inv`, `Matrix.factorCovariance_woodbury_det`, `Matrix.subspaceFactorCovariance_woodbury_inv`, `Matrix.subspaceFactorCovariance_woodbury_det`.
- **Minimum right singular value and multiplicative inequalities (`namespace Matrix`)**: `Matrix.minRightSingularValue`, its variational characterization (`Matrix.minRightSingularValue_mul_norm_le`, `Matrix.exists_norm_toEuclideanLin_eq_minRightSingularValue`, `Matrix.le_minRightSingularValue_iff`), positive-definite and diagonal specializations (`Matrix.minRightSingularValue_posDef_eq_inf_eigenvalues`, `Matrix.minRightSingularValue_pos_of_posDef`, `Matrix.minRightSingularValue_posDef_inv_eq`, `Matrix.minRightSingularValue_diagonal_pos`, `Matrix.minRightSingularValue_add_posSemidef_ge`), the seven multiplicative singular-value and Frobenius inequalities (`Matrix.minRightSingularValue_mul_frobNorm_le`, `Matrix.frobNorm_mul_le_maxSingularValue_mul_frobNorm`, `Matrix.frobNorm_mul_le_frobNorm_mul_maxSingularValue`, `Matrix.minRightSingularValue_mul_maxSingularValue_le`, `Matrix.maxSingularValue_mul_le_mul`, `Matrix.minRightSingularValue_mul_minRightSingularValue_le`, `Matrix.minRightSingularValue_mul_le_maxSingularValue_mul`), and the symmetric outer-product Frobenius perturbation bound `Matrix.frobNorm_mul_transpose_sub_le`.
- **Centered multivariate Gaussian divergence bounds (`namespace InformationTheory`)**: `InformationTheory.gaussianKLFormula`, `InformationTheory.gaussianKLFormula_self`, `InformationTheory.gaussianKLFormula_nonneg`, `InformationTheory.two_mul_gaussianKLFormula_le_frobNorm_sq`, `InformationTheory.gaussianKLVarFormula`, `InformationTheory.gaussianKLVarFormula_self`, `InformationTheory.gaussianKLVarFormula_nonneg`, `InformationTheory.gaussianKLVarFormula_le_frobNorm_sq`, and the concrete `2 × 2` witness `InformationTheory.factorCovariance_gaussianKL_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Woodbury inverse and determinant identities for factor covariances, spectral characterization of σ_min, and Frobenius-norm upper bounds on Gaussian KL divergence. (8 declarations; Horn & Johnson 2012; Muirhead 1982; Kullback & Leibler 1951)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Rencher 2002](https://doi.org/10.1002/0471271357), *Methods of Multivariate Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kullback & Leibler 1951](https://doi.org/10.1214/aoms/1177729694), *On Information and Sufficiency*


### Weighted Multivariate Gaussian Mixtures, Critical Points, and Modes

`PaperLib.Statistics.Multivariate.GaussianMixtureMode.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/GaussianMixtureMode/Defs.lean) · 60 public theorems · 4 definitions · 920 lines

Smoothness, score and Riesz gradient formulas, cocompact decay, critical-point and mode sets, elementary finiteness base cases, Carreira-Perpiñán--Williams isotropic convex-hull confinement, algebraic fiber-merging and positive-support reductions, and hypothesis-sharpness counterexamples for multivariate Gaussian mixture densities on `EuclideanSpace ℝ ι`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.Multivariate.weightedGaussianMixtureReal`: general real-weighted multivariate Gaussian mixture density function.
- `PaperLib.Statistics.Multivariate.gaussianMixtureCriticalSet`, `PaperLib.Statistics.Multivariate.gaussianMixtureModeSet`, `PaperLib.Statistics.Multivariate.gaussianMixtureGlobalMaxSet`: critical-point, local-mode, and global-maximizer sets of a weighted multivariate Gaussian mixture.

**Main results**

- `multivariateGaussianMixturePDFReal_eq_weightedGaussianMixtureReal` (in `PaperLib.Statistics.Multivariate`), `PaperLib.Statistics.Multivariate.exists_injective_weightedGaussianMixtureReal_eq`, `PaperLib.Statistics.Multivariate.exists_pos_weights_weightedGaussianMixtureReal_eq`: exact bridge to `StdSimplex` mixture densities, quotient merging of duplicate component parameters, and restriction to strictly positive weights.
- `PaperLib.Statistics.Multivariate.multivariateGaussianPDFReal_comm`, `PaperLib.Statistics.Multivariate.multivariateGaussianPDFReal_le`, `PaperLib.Statistics.Multivariate.multivariateGaussianPDFReal_eq_max_iff`, `PaperLib.Statistics.Multivariate.tendsto_multivariateGaussianPDFReal_cocompact`, `PaperLib.Statistics.Multivariate.contDiff_multivariateGaussianPDFReal`, `PaperLib.Statistics.Multivariate.hasGradientAt_multivariateGaussianPDFReal`, `PaperLib.Statistics.Multivariate.gradient_multivariateGaussianPDFReal`, `PaperLib.Statistics.Multivariate.toEuclideanLin_gradient_multivariateGaussianPDFReal`, `PaperLib.Statistics.Multivariate.fderiv_multivariateGaussianPDFReal_eq_zero_iff`, `PaperLib.Statistics.Multivariate.gradient_weightedGaussianMixtureReal`: unconditional location-argument symmetry and smoothness, sharp peak bound, cocompact vanishing, exact Riesz gradient, covariance score identity, and unique single-Gaussian stationary point.
- `PaperLib.Statistics.Multivariate.gaussianMixtureGlobalMaxSet_subset_modeSet`, `PaperLib.Statistics.Multivariate.gaussianMixtureModeSet_subset_criticalSet`, `PaperLib.Statistics.Multivariate.gaussianMixtureGlobalMaxSet_nonempty`: critical-set, local-mode, and global-maximizer inclusions and Weierstrass nonemptiness.
- `PaperLib.Statistics.Multivariate.finite_gaussianMixtureCriticalSet_of_isEmpty`, `PaperLib.Statistics.Multivariate.gaussianMixtureCriticalSet_unique`, `PaperLib.Statistics.Multivariate.finite_gaussianMixtureCriticalSet_of_subsingleton`, `PaperLib.Statistics.Multivariate.eq_centerMass_of_mem_gaussianMixtureCriticalSet_scalar`, `PaperLib.Statistics.Multivariate.gaussianMixtureCriticalSet_subset_convexHull_of_scalar`: zero-dimensional and single-component finiteness and isotropic convex-hull confinement.
- `PaperLib.Statistics.Multivariate.infinite_gaussianMixtureCriticalSet_of_isEmpty`, `PaperLib.Statistics.Multivariate.infinite_gaussianMixtureCriticalSet_zero_weights`, `PaperLib.Statistics.Multivariate.infinite_gaussianMixtureCriticalSet_zero_cov`, `PaperLib.Statistics.Multivariate.infinite_gaussianMixtureCriticalSet_signed_cancel`: sharpness of nonemptiness, weight positivity, covariance positive definiteness, and parameter distinctness.

**Literature-linked results**

- *theorem, exact match* — Smoothness, cocompact decay, gradient formula, nonemptiness of modes/global maxima, base-case finiteness, and Carreira-Perpinan-Williams convex-hull confinement for isotropic Gaussian mixtures. (7 declarations; Carreira-Perpiñán & Williams 2003)

**Sources**: [Carreira-Perpiñán & Williams 2003](https://doi.org/10.1007/3-540-44935-3_44), *On the Number of Modes of a Gaussian Mixture*; [Ray & Lindsay 2005](https://doi.org/10.1214/009053605000000417), *The topography of multivariate normal mixtures*; [Améndola, Engström & Haase 2019](https://doi.org/10.1093/imaiai/iaz013), *Maximum number of modes of Gaussian mixtures*


### Reindexing Equivariance, Base-Case Finiteness, and Simplex Modes for Gaussian Mixtures

`PaperLib.Statistics.Multivariate.GaussianMixtureMode.OkunoFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/GaussianMixtureMode/OkunoFiniteness.lean) · 16 public theorems · 0 definitions · 359 lines

Coordinate and component reindexing equivariance, finiteness base cases and single-hypothesis sharpness counterexamples on `Fin m` and `Fin d`, and probability simplex mixture density set identifications and Weierstrass existence for critical points, local modes, and global maximizers on `EuclideanSpace ℝ ι`, all proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Statistics.Multivariate.multivariateGaussianPDFReal_reindex_equiv`, `PaperLib.Statistics.Multivariate.weightedGaussianMixtureReal_reindex_equiv`, `PaperLib.Statistics.Multivariate.gaussianMixtureCriticalSet_reindex_equiv`, `PaperLib.Statistics.Multivariate.gaussianMixtureModeSet_reindex_equiv`, `PaperLib.Statistics.Multivariate.gaussianMixtureGlobalMaxSet_reindex_equiv`: coordinate-isometry and component-bijection equivariance proved under standard Lean axioms.
- `PaperLib.Statistics.Multivariate.finite_gaussianMixtureCriticalSet_fin_zero`, `PaperLib.Statistics.Multivariate.finite_gaussianMixtureCriticalSet_fin_one`, `PaperLib.Statistics.Multivariate.infinite_gaussianMixtureCriticalSet_fin_zero_comp`, `exists_posSemidef_injective_infinite_gaussianMixtureCriticalSet_fin` (in `PaperLib.Statistics.Multivariate`), `PaperLib.Statistics.Multivariate.exists_posDef_signed_infinite_gaussianMixtureCriticalSet_fin`: base-case finiteness and sharpness witnesses on `Fin m` and `Fin d` proved under standard Lean axioms.
- `PaperLib.Statistics.Multivariate.criticalPoints_multivariateGaussianMixturePDFReal_eq`, `PaperLib.Statistics.Multivariate.modes_multivariateGaussianMixturePDFReal_eq`, `PaperLib.Statistics.Multivariate.globalMax_multivariateGaussianMixturePDFReal_eq`, `PaperLib.Statistics.Multivariate.globalMax_multivariateGaussianMixturePDFReal_nonempty`, `PaperLib.Statistics.Multivariate.modes_multivariateGaussianMixturePDFReal_nonempty`, `PaperLib.Statistics.Multivariate.criticalPoints_multivariateGaussianMixturePDFReal_nonempty`: simplex mixture density set identifications and Weierstrass existence proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Reindexing equivariance, base-case finiteness, sharpness counterexamples (degenerate covariance and signed weights), and simplex maximizer/mode/critical-point existence. (8 declarations; Okuno 2026)

**Sources**: [Okuno 2026](https://doi.org/10.48550/arxiv.2608.30334), *Unconditional Finiteness of the Number of Critical Points of Gaussian Mixture Densities*; [Améndola & Rodriguez 2026](https://doi.org/10.48550/arxiv.2608.28558), *A ridgeline correspondence criterion: the number of modes of a Gaussian mixture is finite*; [Wang 2026](https://doi.org/10.48550/arxiv.2608.16675), *On Finite Gaussian Mixtures: Finiteness of the Number of Modes and an Application to NPMLE*; [Carreira-Perpiñán & Williams 2003](https://doi.org/10.1007/3-540-44935-3_44), *On the Number of Modes of a Gaussian Mixture*


### Gelman–Rubin Potential Scale Reduction and Brooks–Gelman Multivariate Diagnostics

`PaperLib.Statistics.Multivariate.GelmanRubin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/GelmanRubin.lean) · 72 public theorems · 13 definitions · 1,048 lines

Flags: 2 formalization caveats

This module formalizes the univariate Gelman–Rubin Potential Scale Reduction Factor (PSRF) and the Brooks–Gelman Multivariate Potential Scale Reduction Factor (MPSRF) for multi-chain arrays `θ : Fin m → Fin l → (ι → ℝ)`:

1. **Multi-chain estimators and rank deficiency**: sample means `chainMean`, `grandMean`, zero-sum centering, empirical covariances `withinChainCov`, `betweenChainCov`, `pooledChainCov`, symmetry, positive (semi)definiteness, zero-between characterization, and structural singularity when `1 < m ≤ Fintype.card ι`.
2. **Generalized Rayleigh quotient, whitening, and MPSRF**: `psrf`, `genRayleighQuotient`, `maxGenRayleigh`, `mpsrf`, symmetric inverse square root `posDefInvSqrtMat`, whitened matrix `whitenedMatrix`, top-eigenvalue characterizations, affine shift-scale law, exact Brooks–Gelman decomposition, coordinatewise PSRF dominance, equal-mean reduction and `l → ∞` limit `1`, and invertible affine reparameterization invariance.
3. **Two-dimensional witnesses**: a concrete `m = 2, l = 3, ι = Fin 2` draw array witnessing strict `sup' psrf < mpsrf` (`√(20 / 3) < √(38 / 3)`) and non-positive-definiteness of `W⁻¹ * ((3 : ℝ)⁻¹ • B)`, together with positive-definite `2 × 2` matrices `W, B` satisfying `¬ (W⁻¹ * B).IsSymm`.

**Main definitions**

- `ProbabilityTheory.chainMean`, `ProbabilityTheory.grandMean`: per-chain and grand sample means.
- `ProbabilityTheory.withinChainCov`, `ProbabilityTheory.betweenChainCov`, `ProbabilityTheory.pooledChainCov`: within-chain, between-chain, and pooled covariance estimators.
- `ProbabilityTheory.psrf`, `ProbabilityTheory.genRayleighQuotient`, `ProbabilityTheory.maxGenRayleigh`, `ProbabilityTheory.mpsrf`: univariate PSRF, generalized Rayleigh quotient, its supremum, and Brooks–Gelman MPSRF.
- `ProbabilityTheory.posDefInvSqrtMat`, `ProbabilityTheory.whitenedMatrix`: symmetric inverse square root `W^(-1/2)` and symmetrically whitened matrix `W^(-1/2) * M * W^(-1/2)`.

**Main results**

- `ProbabilityTheory.sum_sub_chainMean_eq_zero`, `ProbabilityTheory.sum_chainMean_sub_grandMean_eq_zero`, `ProbabilityTheory.posSemidef_withinChainCov`, `ProbabilityTheory.posSemidef_betweenChainCov`, `ProbabilityTheory.posSemidef_pooledChainCov`, `ProbabilityTheory.posDef_pooledChainCov`, `ProbabilityTheory.betweenChainCov_eq_zero_iff`, `ProbabilityTheory.exists_ne_zero_betweenChainCov_mulVec_eq_zero`, `ProbabilityTheory.det_betweenChainCov_eq_zero`, `ProbabilityTheory.not_posDef_inv_mul_smul_betweenChainCov`: centering, PSD/PD preservation, zero-between equivalence, and rank deficiency for `1 < m ≤ Fintype.card ι`.
- `ProbabilityTheory.maxGenRayleigh_eq_sup'_eigenvalues_whitenedMatrix`, `ProbabilityTheory.isGreatest_mulVec_inv_mul_maxGenRayleigh`, `ProbabilityTheory.maxGenRayleigh_smul_add_smul`, `ProbabilityTheory.maxGenRayleigh_withinChainCov_pooledChainCov`, `ProbabilityTheory.mpsrf_eq_sqrt`: whitened spectral characterization and exact Brooks–Gelman decomposition.
- `ProbabilityTheory.psrf_le_mpsrf`, `ProbabilityTheory.sup'_psrf_le_mpsrf`, `ProbabilityTheory.mpsrf_eq_sqrt_of_betweenChainCov_eq_zero`, `ProbabilityTheory.mpsrf_lt_one_of_betweenChainCov_eq_zero`, `ProbabilityTheory.tendsto_sqrt_sub_one_div_atTop`, `ProbabilityTheory.mpsrf_affine`: coordinatewise PSRF dominance, equal-chain-mean reduction and `l → ∞` asymptotics, and nonsingular affine invariance.
- `ProbabilityTheory.exists_fin2_gelmanRubin_mpsrf_witness`, `ProbabilityTheory.exists_fin2_posDef_not_isSymm_inv_mul`: bivariate strict-dominance and non-symmetry witnesses.

**Literature-linked results**

- *theorem, exact match* — Whitened eigenvalue representation of the maximum generalized Rayleigh quotient, coordinatewise domination max_j R̂_j ≤ R̂^p, and affine invariance of MPSRF. (5 declarations; Gelman & Rubin 1992; Brooks & Gelman 1998)

**Sources**: [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gelman & Rubin 1992](https://doi.org/10.1214/ss/1177011136), *Inference from Iterative Simulation Using Multiple Sequences*; [Brooks & Gelman 1998](https://doi.org/10.1080/10618600.1998.10474787), *General Methods for Monitoring Convergence of Iterative Simulations*


### Euclidean Halfspace Depth, Signed Halfspace Depth, and Angular Halfspace Depth

`PaperLib.Statistics.Multivariate.HalfspaceDepth.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/HalfspaceDepth/Basic.lean) · 65 public theorems · 12 definitions · 1,333 lines

Foundational theory for Euclidean halfspace (Tukey) depth, its signed-measure extension, and angular halfspace depth (`ahD`) on unit spheres of real inner product spaces:

1. **Euclidean & signed halfspace depth**: `halfspaceDepth_eq_iInf_closedHalfspace_sphere` (reusing `PaperLib.ProbabilityTheory.halfspaceDepth` from `PaperLib.Statistics.Depth.HalfspaceDepth.Defs`), `signedHalfspaceDepth`, `halfspaceRegion`, equivalence over closed halfspaces containing `x`, and Jordan lower bound.
2. **Angular halfspace depth & predicates**: `angularHalfspaceDepth`, `angularHalfspaceRegion`, `angularHalfspaceMaxDepth`, `angularHalfspaceMedian`, `IsRotSymmetricSphereMeasure`, `IsSmoothSphereMeasure`, `HasDominantHemisphere`.
3. **Invariance**: `angularHalfspaceDepth_map_unitSphereEquiv`, `radialLinearEquiv`, and `angularHalfspaceDepth_map_radialLinearEquiv`.
4. **Central regions & spherical convexity**: `angularHalfspaceRegion_eq_iInter_openHemisphere`, `isSphericalConvex_angularHalfspaceRegion_of_ne_univ`, `isSphericalConvex_angularHalfspaceRegion_of_iInf_lt`, and `iInter_closedHemisphere_subset_angularHalfspaceRegion`.
5. **Flag-halfspace attainment & `(D₄)`**: `exists_flagHalfspace_angularHalfspaceDepth_eq`, `angularHalfspaceDepth_eq_iInf_flagHalfspace`, `exists_flagHalfspace_min_angularHalfspaceDepth`, `min_angularHalfspaceDepth_neg_eq_iInf`, and `angularHalfspaceDepth_neg_eq_iInf_of_isMax`.
6. **Rotational symmetry & `(D₂)`**: `exists_linearIsometryEquiv_fix_apply_eq_of_inner_eq`, `angularHalfspaceDepth_eq_of_inner_eq_of_isRotSymmetric`, and `max_angularHalfspaceDepth_neg_of_isRotSymmetricSphereMeasure`.
7. **Nontrivial `EuclideanSpace ℝ (Fin 2)` witnesses**.

**Main declarations**

- `ProbabilityTheory.halfspaceDepth_eq_iInf_closedHalfspace_sphere`, `ProbabilityTheory.signedHalfspaceDepth`, `ProbabilityTheory.halfspaceRegion`, `ProbabilityTheory.angularHalfspaceDepth`, `ProbabilityTheory.angularHalfspaceRegion`, `ProbabilityTheory.angularHalfspaceMaxDepth`, `ProbabilityTheory.angularHalfspaceMedian`.
- `ProbabilityTheory.IsRotSymmetricSphereMeasure`, `ProbabilityTheory.IsSmoothSphereMeasure`, `ProbabilityTheory.HasDominantHemisphere`, `ProbabilityTheory.radialLinearEquiv`.
- `ProbabilityTheory.angularHalfspaceDepth_map_unitSphereEquiv`, `ProbabilityTheory.angularHalfspaceDepth_map_radialLinearEquiv`, `ProbabilityTheory.angularHalfspaceRegion_eq_iInter_openHemisphere`, `ProbabilityTheory.isSphericalConvex_angularHalfspaceRegion_of_ne_univ`, `ProbabilityTheory.iInter_closedHemisphere_subset_angularHalfspaceRegion`.
- `ProbabilityTheory.exists_flagHalfspace_angularHalfspaceDepth_eq`, `ProbabilityTheory.angularHalfspaceDepth_eq_iInf_flagHalfspace`, `ProbabilityTheory.exists_flagHalfspace_min_angularHalfspaceDepth`, `ProbabilityTheory.min_angularHalfspaceDepth_neg_eq_iInf`, `ProbabilityTheory.angularHalfspaceDepth_neg_eq_iInf_of_isMax`, `ProbabilityTheory.max_angularHalfspaceDepth_neg_of_isRotSymmetricSphereMeasure`.

**Literature-linked results**

- *theorem, exact match* — Radial linear equivariance, spherical convexity of angular depth regions, rotational symmetry invariance, and constant depth 1/2 for the uniform spherical measure. (5 declarations; Small 1987; Liu & Singh 1992; Donoho & Gasko 1992; Zuo & Serfling 2000)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Tukey 1975](https://openalex.org/W3114932062), *Mathematics and the Picturing of Data*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Small 1987](https://doi.org/10.2307/3314859), *Measures of centrality for multivariate and directional distributions*; [Liu & Singh 1992](https://doi.org/10.1214/aos/1176348779), *Ordering Directional Data: Concepts of Data Depth on Circles and Spheres*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*


### Hotelling's $T^2$ Distribution and Exact Fisher--Snedecor Calibration

`PaperLib.Statistics.Multivariate.HotellingT2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/HotellingT2.lean) · 9 public theorems · 2 definitions · 549 lines

This module establishes the finite-sample exact Fisher--Snedecor calibration of Hotelling's $T^2$ statistic:

1. **Hotelling's $T^2$ statistic (`ProbabilityTheory.hotellingT2Stat`)**: the scaled quadratic form $\frac{\nu - p + 1}{p} \langle z, W^{-1} z \rangle$ for $z \in \mathbb{R}^p$ and scatter matrix $W \in \mathbb{R}^{p \times p}$, together with congruence invariance under invertible linear transformations and Borel measurability on $\mathbb{R}^p \times \mathrm{Sym}_p$.
2. **Exact $F_{p, \nu - p + 1}$ law under standard and general positive-definite covariances**: for independent $Z \sim \mathcal{N}_p(0, S)$ and $W \sim \mathcal{W}_p(\nu, S)$ ($S > 0$, $1 \le p \le \nu$), the scaled quadratic form $\frac{\nu - p + 1}{p} \langle Z, W^{-1} Z \rangle$ has the exact Fisher--Snedecor law $F_{p, \nu - p + 1}$.
3. **Exact $(1 - \varepsilon)$ confidence-region coverage**: for every significance level $\varepsilon \in (0, 1)$, the ellipsoid $\langle Z, W^{-1} Z \rangle \le \frac{p}{\nu - p + 1} F_{p, \nu - p + 1}^{-1}(1 - \varepsilon)$ has exact probability $1 - \varepsilon$.

**Main declarations**

- `ProbabilityTheory.hotellingT2Stat`, `ProbabilityTheory.hotellingT2Stat_def`, `ProbabilityTheory.hotellingT2Stat_apply`, `ProbabilityTheory.hotellingT2Stat_congruence`.
- `ProbabilityTheory.measurable_inner_toEuclideanLin_inv`, `ProbabilityTheory.measurable_hotellingT2Stat`.
- `ProbabilityTheory.map_hotellingT2_stdGaussian_wishart`, `ProbabilityTheory.map_hotellingT2_multivariateGaussian_wishart`, `ProbabilityTheory.hasLaw_hotellingT2_of_indep`, `ProbabilityTheory.measureReal_hotellingT2_le_eq`.

**Literature-linked results**

- *theorem, exact match* — Affine congruence invariance and exact finite-sample F_{p, ν - p + 1} distribution of Hotelling's T^2 for independent Gaussian and Wishart inputs. (5 declarations; Hotelling 1931; Muirhead 1982; Rao 1973)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Rencher 2002](https://doi.org/10.1002/0471271357), *Methods of Multivariate Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Hotelling 1931](https://doi.org/10.1214/aoms/1177732979), *The Generalization of Student's Ratio*


### Ledoit–Wolf Linear Covariance Shrinkage and Non-Asymptotic Risk Bounds

`PaperLib.Statistics.Multivariate.LedoitWolf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/LedoitWolf.lean) · 44 public theorems · 10 definitions · 886 lines

Population geometry, oracle risk minimization, plug-in estimation, positive definiteness, and non-asymptotic finite-sample risk bounds (Ledoit and Wolf, *J. Multivariate Anal.* 88(2), 2004, 365–411), corresponding to `\label{sec:mv-ledoit-wolf}`.

**Public declarations** (extracted from source; the module docstring lists none)

`normFrobSq`, `normFrobSq_nonneg`, `normFrobSq_eq_frobenius_norm_sq`, `l2_opNorm_le_sqrt_card_mul_normFrobSq`, `ledoitWolfScale`, `sq_ledoitWolfScale_le_normFrobSq`, `ledoitWolfDispersionSq`, `ledoitWolfDispersionSq_nonneg`, `normFrobSq_sub_smul_one_eq`, `normFrobSq_sub_ledoitWolfScale_smul_one`, `ledoitWolfDispersionSq_eq_zero_iff`, `ledoitWolfDispersionSq_pos_iff`, `oracleShrinkageRisk_eq`, `oracleShrinkageDistSq_eq_add`, `oracleShrinkageRisk_ge_min`, `sampleLedoitWolfScale`, `sampleLedoitWolfScale_nonneg`, `sampleLedoitWolfBetaBarSq`, `sampleLedoitWolfBetaBarSq_nonneg`, `sampleLedoitWolfBetaBarSq_fin2_eq_zero`, `sampleLedoitWolfDistSq`, `sampleLedoitWolfBetaSq`, `sampleLedoitWolfDelta`, `sampleLedoitWolfDelta_nonneg`, `sampleLedoitWolfDelta_le_one`, `sq_sampleLedoitWolfDelta_le`, `ledoitWolfEstimator`, `ledoitWolfEstimator_apply`, `isSymm_ledoitWolfEstimator`, `isHermitian_ledoitWolfEstimator`, `posSemidef_ledoitWolfEstimator`, `posDef_ledoitWolfEstimator`, `ledoitWolfEstimator_translate`, `measurable_ledoitWolfEstimator`, `sum_sq_ledoitWolfEstimator_sub_le`, `sampleLedoitWolfDelta_le_add_indicator`, `sum_sq_ledoitWolfEstimator_sub_le_linear`, `sampleLedoitWolfBetaBarSq_integral_le`, `sampleLedoitWolfDelta_sq_integral_le`, `ledoitWolf_frobSq_integral_le` …

**Literature-linked results**

- *theorem, exact match* — Oracle Frobenius risk identity, positive definiteness of the Ledoit–Wolf estimator, and finite-sample expected squared Frobenius and operator-norm risk bounds. (6 declarations; Ledoit & Wolf 2004)

**Sources**: [Wainwright 2019](https://doi.org/10.1017/9781108627771), *High-Dimensional Statistics*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Shao 2003](https://doi.org/10.1007/b97553), *Mathematical Statistics*; [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*


### Linear Covariance Shrinkage, Mahalanobis Calibration, and Intersection–Union Testing

`PaperLib.Statistics.Multivariate.MahalanobisCalibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/MahalanobisCalibration.lean) · 77 public theorems · 6 definitions · 1,004 lines

This module develops linear covariance shrinkage, Mahalanobis distance geometry, exact finite-sample Fisher–Snedecor calibration of multivariate-$t$ Mahalanobis forms and distances, Fisher–Snedecor upper-tail $p$-values, and intersection–union (IUT) Type I error control:

1. **Linear covariance shrinkage (`covShrinkage`)**: convex combinations `(1 - lam) • S + lam • T` preserving symmetry, Hermitian structure, positive semidefiniteness, and strict positive definiteness when shrinking singular empirical covariances toward positive-definite baselines.
2. **Mahalanobis squared distance and distance (`mahalanobisSq`, `mahalanobisDist`)**: `mahalanobisSq μ S x = ⟪x - μ, S⁻¹.toEuclideanLin (x - μ)⟫_ℝ` and `mahalanobisDist S m x = √(mahalanobisForm S (x - m))` with reflexivity, symmetry, nonnegativity (`S.PosSemidef`), strict definiteness (`S.PosDef`), Euclidean specialization at `S = 1`, translation invariance, matrix-scaling homogeneity, and affine invariance under invertible `L`.
3. **Exact multivariate-$t$ Fisher–Snedecor calibration**: pushforward and `HasLaw` identifications of scale-normalized and covariance-normalized multivariate-$t$ Mahalanobis statistics with `TauCeti.Probability.fisherSnedecorMeasure`, alongside the multivariate Gaussian chi-squared baseline.
4. **Fisher–Snedecor upper-tail $p$-values and intersection–union testing**: general atomless calibration (`measureReal_one_sub_cdf_lt_eq`, `measureReal_one_sub_cdf_lt_le`), exact uniform `[0, 1]` calibration of `fisherSnedecorUpperTail` and `multivariateTMahalanobisPVal`, and penalty-free intersection–union Type I error control via `maxPValue` and `iut_max_pval_typeI_error_le`.
5. **Nontrivial `Fin 2` witnesses**: rank-1 singular PSD matrix stabilized into `PosDef` by `covShrinkage`, positive/negative Mahalanobis separation on `EuclideanSpace ℝ (Fin 2)`, and a `Fin 2` IUT witness showing `P.real {ω | maxPValue p ω < δ} ≤ δ` even when one component fails calibration.

**Main declarations**

- `ProbabilityTheory.covShrinkage`, `ProbabilityTheory.isSymm_covShrinkage`, `ProbabilityTheory.isHermitian_covShrinkage`, `ProbabilityTheory.PosSemidef.covShrinkage`, `ProbabilityTheory.PosSemidef.posDef_covShrinkage_right`, `ProbabilityTheory.PosDef.posDef_covShrinkage_left`, `ProbabilityTheory.PosSemidef.isUnit_det_covShrinkage_right`, `ProbabilityTheory.PosDef.isUnit_det_covShrinkage_left`.
- `ProbabilityTheory.mahalanobisSq`, `ProbabilityTheory.mahalanobisSq_nonneg`, `ProbabilityTheory.mahalanobisSq_eq_zero_iff`, `ProbabilityTheory.mahalanobisSq_translate`, `ProbabilityTheory.mahalanobisSq_affine`, `ProbabilityTheory.mahalanobisDist`, `ProbabilityTheory.mahalanobisDist_eq_zero_iff`, `ProbabilityTheory.sq_mahalanobisDist`, `ProbabilityTheory.mahalanobisDist_translate`, `ProbabilityTheory.mahalanobisDist_affine`, `ProbabilityTheory.mahalanobisForm_smul_left`, `ProbabilityTheory.mahalanobisDist_smul_left`.
- `ProbabilityTheory.map_mahalanobisDist_sq_multivariateGaussian`, `ProbabilityTheory.hasLaw_mahalanobisDist_sq_multivariateGaussian`, `ProbabilityTheory.map_div_card_mahalanobisForm_multivariateTMeasure`, `ProbabilityTheory.hasLaw_div_card_mahalanobisForm_multivariateT`, `ProbabilityTheory.covMatrix_multivariateTMeasure_covScale`, `ProbabilityTheory.map_covScaled_mahalanobisForm_multivariateTMeasure`, `ProbabilityTheory.map_covScaled_mahalanobisDist_sq_multivariateTMeasure`, `ProbabilityTheory.hasLaw_covScaled_mahalanobisForm_multivariateT`, `ProbabilityTheory.hasLaw_covScaled_mahalanobisDist_sq_multivariateT`, `ProbabilityTheory.hasLaw_cov_mahalanobisSq_multivariateT`.
- `ProbabilityTheory.measureReal_one_sub_cdf_lt_eq`, `ProbabilityTheory.measureReal_one_sub_cdf_lt_le`, `ProbabilityTheory.fisherSnedecorUpperTail`, `ProbabilityTheory.multivariateTMahalanobisPVal`, `ProbabilityTheory.measureReal_fisherSnedecorUpperTail_lt_eq`, `ProbabilityTheory.measureReal_fisherSnedecorUpperTail_lt_le`, `ProbabilityTheory.measureReal_fisherSnedecorUpperTail_covScaled_multivariateT_lt_eq`, `ProbabilityTheory.measureReal_fisherSnedecorUpperTail_covScaled_multivariateT_lt_le`, `ProbabilityTheory.measureReal_multivariateTMahalanobisPVal_lt_eq`, `ProbabilityTheory.measureReal_multivariateTMahalanobisPVal_lt_le`, `ProbabilityTheory.measureReal_multivariateTMahalanobisPVal_cov_lt_eq`, `ProbabilityTheory.measureReal_multivariateTMahalanobisPVal_cov_lt_le`, `ProbabilityTheory.maxPValue`, `ProbabilityTheory.measureReal_maxPValue_lt_le`, `ProbabilityTheory.measureReal_maxPValue_lt_le_level`, `ProbabilityTheory.iut_max_pval_typeI_error_le`, `ProbabilityTheory.iut_max_pval_typeI_error_le_measurable`.
- `ProbabilityTheory.exists_fin2_covShrinkage_and_mahalanobisDist_witness`, `ProbabilityTheory.exists_fin2_iut_positive_and_negative_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact finite-sample uniformity / Fisher–Snedecor calibration of Mahalanobis quadratic-form p-values under multivariate-t laws. (3 declarations; Kotz & Nadarajah 2004; Muirhead 1982)
- *theorem, exact match* — Berger's intersection–union test (IUT) level-α Type I error control via the maximum component p-value. (2 declarations; Berger 1982; Lehmann & Romano 2005)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Kotz & Nadarajah 2004](https://doi.org/10.1017/cbo9780511550683), *Multivariate t-Distributions and Their Applications*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Ledoit & Wolf 2004](https://doi.org/10.1016/s0047-259x(03)00096-4), *A well-conditioned estimator for large-dimensional covariance matrices*; [Mahalanobis 1936](https://openalex.org/W1540596182), *On the generalized distance in statistics*; [Berger 1982](https://doi.org/10.1080/00401706.1982.10487790), *Multiparameter Hypothesis Testing and Acceptance Sampling*


### Matrix-Normal Covariance Maximum Likelihood Estimation and Kronecker Calibration

`PaperLib.Statistics.Multivariate.MatrixNormalMLE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/MatrixNormalMLE.lean) · 33 public theorems · 6 definitions · 1,002 lines

This module develops Fréchet calculus on the cone of real symmetric positive-definite matrices, global maximum likelihood optimality and uniqueness for the matrix-normal row-covariance estimator, singularity-induced unboundedness of the likelihood, and exact Kronecker chi-squared calibration:

1. **Matrix Fréchet calculus**: derivatives of matrix inversion `X ↦ X⁻¹`, log-determinant `X ↦ log det X`, trace-inverse `X ↦ tr(X⁻¹ S)`, and the negative log-likelihood objective `matrixNormalNegLogObj N S U = N * log det U + tr(U⁻¹ S)`, together with the first-order stationarity characterization `fderiv ℝ (matrixNormalNegLogObj N S) U = 0 ↔ U = N⁻¹ • S`.
2. **Global information inequality and boundary unboundedness**: the spectral inequality `card ι + log det S ≤ log det U + tr(U⁻¹ S)` for positive-definite `U, S` with equality if and only if `U = S`, global optimality and uniqueness of `N⁻¹ • S` for `matrixNormalNegLogObj`, and unboundedness of `-matrixNormalNegLogObj N S` on `{U | U.PosDef}` whenever `S` is positive semidefinite but not positive definite.
3. **Multi-sample matrix-normal scatter, MLE, and Kronecker calibration**: pooled scatter `matrixNormalScatter`, total sample size `matrixNormalSampleSize`, closed-form covariance MLE `matrixNormalCovMLE`, multi-sample log-likelihood `matrixNormalMultiLogLik`, spanning characterization `posDef_matrixNormalScatter_iff`, global maximality and uniqueness over the positive-definite cone, and exact `chiSquaredMeasure (Fintype.card ι * Fintype.card κ)` law of the Kronecker Mahalanobis trace `tr(U⁻¹ (X - M) V⁻¹ (X - M)ᵀ)`.
4. **Two-dimensional witnesses**: concrete `Fin 2` positive witness (two orthogonal rank-1 observations spanning `ℝ²` with unique positive-definite MLE) and negative witness (a single rank-1 observation yielding singular scatter and an unbounded log-likelihood).

**Main declarations**

- `ProbabilityTheory.traceMulCLM`, `ProbabilityTheory.hasFDerivAt_matrix_inv`, `ProbabilityTheory.fderiv_matrix_inv_apply`, `ProbabilityTheory.hasFDerivAt_log_det_posDef`, `ProbabilityTheory.fderiv_log_det_posDef_apply`, `ProbabilityTheory.hasFDerivAt_trace_inv_mul`, `ProbabilityTheory.fderiv_trace_inv_mul_apply`.
- `ProbabilityTheory.matrixNormalNegLogObj`, `ProbabilityTheory.hasFDerivAt_matrixNormalNegLogObj`, `ProbabilityTheory.fderiv_matrixNormalNegLogObj_apply`, `ProbabilityTheory.fderiv_matrixNormalNegLogObj_eq_zero_iff`.
- `ProbabilityTheory.card_add_log_det_le_log_det_add_trace_inv_mul`, `ProbabilityTheory.trace_inv_mul_add_log_det_eq_iff`, `ProbabilityTheory.posDef_inv_smul_of_posDef`, `ProbabilityTheory.matrixNormalNegLogObj_le`, `ProbabilityTheory.matrixNormalNegLogObj_eq_iff`, `ProbabilityTheory.not_bddAbove_neg_matrixNormalNegLogObj_of_not_posDef`.
- `ProbabilityTheory.matrixNormalScatter`, `ProbabilityTheory.matrixNormalSampleSize`, `ProbabilityTheory.matrixNormalCovMLE`, `ProbabilityTheory.matrixNormalMultiLogLik`, `ProbabilityTheory.posSemidef_matrixNormalScatter`, `ProbabilityTheory.posSemidef_matrixNormalCovMLE`, `ProbabilityTheory.posDef_matrixNormalScatter_iff`, `ProbabilityTheory.posDef_matrixNormalCovMLE`, `ProbabilityTheory.matrixNormalMultiLogLik_eq_of_posDef`, `ProbabilityTheory.isGlobalMaxOn_matrixNormalMultiLogLik`, `ProbabilityTheory.eq_matrixNormalCovMLE_of_isMaxOn`, `ProbabilityTheory.matrixNormalMultiLogLik_lt_of_ne`.
- `ProbabilityTheory.map_trace_inv_mul_matrixNormalMeasure`, `ProbabilityTheory.hasLaw_trace_inv_mul_matrixNormal`.
- `ProbabilityTheory.exists_fin2_matrixNormalCovMLE_witness`, `ProbabilityTheory.exists_fin2_singular_scatter_unbounded_logLik_witness`.

**Literature-linked results**

- *theorem, exact match* — Fréchet derivatives of log det and tr(Σ⁻¹ S), log-det trace inequality, unique global maximum of the matrix-normal likelihood, unboundedness for singular scatter, and Kronecker χ² calibration. (8 declarations; Magnus & Neudecker 2019; Dutilleul 1999; Gupta & Nagar 2018; Muirhead 1982)

**Sources**: [Gupta & Nagar 2018](https://doi.org/10.1201/9780203749289), *Matrix Variate Distributions*; [Magnus & Neudecker 2019](https://doi.org/10.1002/9781119541219), *Matrix Differential Calculus with Applications in Statistics and Econometrics*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Dawid 1981](https://doi.org/10.1093/biomet/68.1.265), *Some Matrix-Variate Distribution Theory: Notational Considerations and a Bayesian Application*; [Dutilleul 1999](https://doi.org/10.1080/00949659908811970), *The mle algorithm for the matrix normal distribution*


### Multivariate Gaussian Linear Regression: Estimators and Fixed-Design Calibration

`PaperLib.Statistics.Multivariate.MultivariateRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/MultivariateRegression.lean) · 20 public theorems · 6 definitions · 1,234 lines

This module develops the estimators, orthogonal projection algebra, and exact finite-sample Fisher--Snedecor calibration for fixed-design multivariate Gaussian linear regression, building on Hotelling's $T^2$ calibration (`PaperLib.Statistics.Multivariate.HotellingT2`). For joint random-design calibration and two-dimensional separation witnesses, see `PaperLib.Statistics.Multivariate.MultivariateRegressionJoint`.

**Main declarations**

- `ProbabilityTheory.multivariateRegressionDesign`, `ProbabilityTheory.multivariateRegressionResponse`, `ProbabilityTheory.multivariateRegressionOLS`, `ProbabilityTheory.multivariateRegressionSampleCov`, `ProbabilityTheory.multivariateRegressionPredStat`.
- `ProbabilityTheory.multivariateRegressionOLS_eq_mul_pinv`, `ProbabilityTheory.multivariateRegressionSampleCov_eq_pinv`, `ProbabilityTheory.multivariateRegressionSampleCov_isHermitian`, `ProbabilityTheory.multivariateRegressionSampleCov_posSemidef`.
- `ProbabilityTheory.ae_posDef_samplePredCov_of_posDef_mul_transpose`, `ProbabilityTheory.hasLaw_multivariateRegressionPredStat`, `ProbabilityTheory.measureReal_multivariateRegressionPredEllipsoid_eq`.

**Literature-linked results**

- *theorem, exact match* — Moore–Penrose OLS formula, orthogonal projection of residuals, exact finite-sample Fisher–Snedecor law of the prediction statistic, and exact prediction-ellipsoid coverage. (4 declarations; Muirhead 1982; Rencher 2002; Hotelling 1931)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Rencher 2002](https://doi.org/10.1002/0471271357), *Methods of Multivariate Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*; [Hotelling 1931](https://doi.org/10.1214/aoms/1177732979), *The Generalization of Student's Ratio*


### Joint-Design Multivariate Regression Calibration and Separation Witnesses

`PaperLib.Statistics.Multivariate.MultivariateRegressionJoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/MultivariateRegressionJoint.lean) · 6 public theorems · 7 definitions · 1,245 lines

This module extends `PaperLib.Statistics.Multivariate.MultivariateRegression` to joint i.i.d. Gaussian sampling and concrete two-dimensional finite-sample calibration witnesses:

1. **Joint random-design exact $F_{p, D - (d + p) + 1}$ calibration**: `ProbabilityTheory.hasLaw_multivariateRegressionPredStat_joint`, `ProbabilityTheory.ae_posDef_samplePredCov_joint`, and `ProbabilityTheory.measureReal_multivariateRegressionPredEllipsoid_joint_eq`.
2. **Two-dimensional witnesses and under-coverage separations**: `ProbabilityTheory.exists_fin2_hotellingT2_and_regression_witness` (exact $3/4$ coverage in $p = 2, \nu = 2$ Hotelling $T^2$ and $d = 1, p = 2, D = 4$ regression), `ProbabilityTheory.exists_fin2_hotellingT2_naiveF_undercoverage_witness` ($18/25 < 3/4$ coverage when swapping numerator d.f. to $F_{d, D - (d + p) + 1}$), and `ProbabilityTheory.exists_fin2_hotellingT2_naiveChiSq_undercoverage_witness` ($\le 14/19 < 3/4$ coverage under asymptotic $\chi^2_p$ quantiles).

**Public declarations** (extracted from source; the module docstring lists none)

`hasLaw_multivariateRegressionPredStat_joint`, `ae_posDef_samplePredCov_joint`, `measureReal_multivariateRegressionPredEllipsoid_joint_eq`, `exists_fin2_hotellingT2_and_regression_witness`, `exists_fin2_hotellingT2_naiveF_undercoverage_witness`, `exists_fin2_hotellingT2_naiveChiSq_undercoverage_witness`

**Literature-linked results**

- *theorem, exact match* — Exact F_{p, D - (d + p) + 1} calibration and prediction-ellipsoid coverage under joint i.i.d. multivariate Gaussian sampling. (3 declarations; Muirhead 1982; Rencher 2002)

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Rencher 2002](https://doi.org/10.1002/0471271357), *Methods of Multivariate Analysis*; [Rao 1973](https://doi.org/10.1002/9780470316436), *Linear Statistical Inference and its Applications*


### Principal Component Analysis, Sample Covariance Spectra, and Equivariant Degeneracy

`PaperLib.Statistics.Multivariate.PCA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/PCA.lean) · 40 public theorems · 5 definitions · 899 lines

Finite-sample and unbiased sample covariance matrices, symmetry, positive semidefiniteness, trace identities, explained and cumulative variance ratios, positive-scaling invariance, observation reindexing invariance, permutation-equivariant covariance commutation, orthogonal eigenbasis conjugation invariance, and equivariant spectral degeneracy on irreducible invariant subspaces, built directly on `Matrix.IsSortedEigenDecomp`, `Matrix.pcaCompVec`, `ProbabilityTheory.sampleMean`, `ProbabilityTheory.centerVec`, `ProbabilityTheory.sampleVariance`, `ProbabilityTheory.sampleCovariance`, and `ProbabilityTheory.empiricalCorrelation`. All results are proved under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.sampleCovMatrix`, `ProbabilityTheory.unbiasedCovMatrix`: population ($n^{-1}$) and Bessel-corrected ($(n - 1)^{-1}$) finite-sample covariance matrices.
- `ProbabilityTheory.pcaExplainedVarianceRatio`, `ProbabilityTheory.pcaCumulativeVarianceRatio`: individual and leading-$k$ cumulative explained variance ratios.
- `ProbabilityTheory.zeroSumSubspace`: the zero-sum contrast subspace $\{v \mid \sum_i v_i = 0\}$.

**Main results**

- `ProbabilityTheory.unbiasedCovMatrix_apply_eq`, `ProbabilityTheory.isSymm_sampleCovMatrix`, `ProbabilityTheory.isHermitian_sampleCovMatrix`, `ProbabilityTheory.posSemidef_sampleCovMatrix`, `ProbabilityTheory.isSymm_unbiasedCovMatrix`, `ProbabilityTheory.isHermitian_unbiasedCovMatrix`, `ProbabilityTheory.posSemidef_unbiasedCovMatrix`, `ProbabilityTheory.trace_sampleCovMatrix_eq_sum_sampleVariance`, `ProbabilityTheory.trace_unbiasedCovMatrix_eq`, `ProbabilityTheory.trace_eq_sum_eigenvalues_of_isSortedEigenDecomp`, `ProbabilityTheory.eigenvalues_nonneg_of_isSortedEigenDecomp`: entrywise formula, symmetry, positive semidefiniteness, trace identities, and spectral nonnegativity.
- `ProbabilityTheory.pcaExplainedVarianceRatio_smul`, `ProbabilityTheory.pcaCumulativeVarianceRatio_smul`, `ProbabilityTheory.sum_pcaExplainedVarianceRatio_eq_one`, `ProbabilityTheory.isSortedEigenDecomp_unbiasedCovMatrix_of_sampleCovMatrix`, `ProbabilityTheory.pcaCumulativeVarianceRatio_kyFan_le`: positive-scaling invariance, unit sum, and Ky Fan compression optimality.
- `ProbabilityTheory.sampleCovMatrix_comp_equiv_obs`, `ProbabilityTheory.unbiasedCovMatrix_comp_equiv_obs`, `ProbabilityTheory.empiricalCorrelation_multiset_eq_of_equivariant`, `ProbabilityTheory.sampleCovMatrix_comm_permMatrix_of_equivariant`, `ProbabilityTheory.unbiasedCovMatrix_comm_permMatrix_of_equivariant`: reindexing and permutation-equivariant covariance/correlation symmetries.
- `ProbabilityTheory.isSortedEigenDecomp_mul_left_of_commute`, `ProbabilityTheory.spectral_degeneracy_of_irreducible_invariant`, `ProbabilityTheory.spectral_degeneracy_of_transitive_zeroSum_subspace`, `ProbabilityTheory.irreducible_zeroSumSubspace_perm`, `ProbabilityTheory.eigenvalue_multiplicity_of_zeroSum_scalar`, `ProbabilityTheory.not_strictAnti_eigenvalues_of_commute_perm`: orthogonal conjugation and equivariant spectral degeneracy on irreducible/zero-sum subspaces.

**Literature-linked results**

- *theorem, exact match* — Unit sum and Ky Fan optimality of PCA cumulative variance ratios, and Schur-lemma-type eigenvalue degeneracy on irreducible permutation-invariant subspaces. (5 declarations; Jolliffe 2002; Fan 1949; Serre 1977)

**Sources**: [Jolliffe 2002](https://doi.org/10.1007/b98835), *Principal Component Analysis*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Pearson 1901](https://doi.org/10.1080/14786440109462720), *On lines and planes of closest fit to systems of points in space*; [Hotelling 1933](https://doi.org/10.1037/h0071325), *Analysis of a complex of statistical variables into principal components*; [Fan 1949](https://doi.org/10.1073/pnas.35.11.652), *On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I*


### Sliced Inverse Regression and the Central Subspace

`PaperLib.Statistics.Multivariate.SlicedInverseRegression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/SlicedInverseRegression.lean) · 13 public theorems · 6 definitions · 580 lines

Foundational definitions and main subspace-recovery theorem for **sliced inverse regression** (SIR; Li 1991, *J. Amer. Statist. Assoc.* 86(414), 316–327):

1. **Linear dimension-reduction subspaces (`IsLinearDRS`) and central subspace**: A subspace `S ⊆ ℝ^ι` is a linear dimension-reduction subspace for `(X, Y)` under `P` if `Y` and `X` are conditionally independent given `S.starProjection ∘ X`. The full space `⊤` is always a linear DRS (`isLinearDRS_top`), and `centralSubspace` is the infimum of all linear DRSs (`centralSubspace_le_of_isLinearDRS`).
2. **Linearity condition (`IsLinearCondExp`)**: For some spanning family `β : Fin d → S`, the conditional expectation `E[X | ⟪β₁, X⟫, …, ⟪β_d, X⟫]` is almost surely an affine function of `(⟪β₁, X⟫, …, ⟪β_d, X⟫)`.
3. **Slice moments and law of total covariance**: Conditional slice means `condSliceMean`, conditional slice covariances `condSliceCov`, pooled within-slice covariance `pooledSliceCov`, and the law of total covariance across slices (`covMatrix_eq_pooledSliceCov_add_between`).
4. **SIR fundamental subspace theorem (`sir_centered_slice_mean_mem_cov_range`)**: Under `IsLinearDRS` and `IsLinearCondExp`, for every measurable slicing map `slice : β → Fin H` and every non-null slice `h`, the centered slice mean `E[X | slice(Y) = h] - E[X]` belongs to the range of `Cov(X)` restricted to `S`.

**Main declarations**

- `IsLinearDRS`, `isLinearDRS_def`
- `centralSubspace`, `centralSubspace_def`, `centralSubspace_le_of_isLinearDRS`, `isLinearDRS_top`
- `IsLinearCondExp`, `isLinearCondExp_def`
- `condSliceMean`, `condSliceMean_def`, `condSliceMean_apply`
- `condSliceCov`, `condSliceCov_def`, `condSliceCov_apply`
- `pooledSliceCov`, `pooledSliceCov_def`, `pooledSliceCov_apply`
- `covMatrix_eq_pooledSliceCov_add_between`
- `sir_centered_slice_mean_mem_cov_range`

**Literature-linked results**

- *theorem, exact match* — Law of total covariance decomposition and Li's (1991) SIR theorem: under the linearity condition, centered inverse-regression means E[X - μ | Y] lie in Σ(S). (3 declarations; Li 1991; Cook 1998)

**Sources**: [Cook 1998](https://doi.org/10.1002/9780470316931), *Regression Graphics: Ideas for Studying Regressions Through Graphics*; [Rencher 2002](https://doi.org/10.1002/0471271357), *Methods of Multivariate Analysis*; [Li 1991](https://doi.org/10.1080/01621459.1991.10475035), *Sliced Inverse Regression for Dimension Reduction*


### Spherical Gaussian Mixture Likelihoods, Laplace Asymptotics, and Mahalanobis Geometry

`PaperLib.Statistics.Multivariate.SphericalLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/SphericalLikelihood.lean) · 34 public theorems · 5 definitions · 1,058 lines

This module develops the special-function and multivariate Gaussian linear-algebra machinery underlying spherical mixture likelihood ratios and direction-invariant multivariate change-point statistics:

1. **Spherical Gaussian mixture Bessel-hypergeometric series (`sphericalMixtureSeries`)**: $$G(a, y) = \sum_{i = 0}^{\infty} \frac{\Gamma(a)\, y^i}{\Gamma(a + i)\, i!},$$ with summability (`summable_sphericalMixtureTerm`), basic positivity and normalization identities, and exact hyperbolic closed forms at $a = 1/2$ (`Real.cosh (2 * √y)`) and $a = 3/2$ (`Real.sinh (2 * √y) / (2 * √y)`).
2. **Poisson/Kummer integral representations and Laplace-method asymptotics**: for $a > 1/2$ and $z \in \mathbb{R}$, $$G\left(a, \frac{z^2}{4}\right) = \frac{\Gamma(a)}{\sqrt{\pi}\,\Gamma(a - 1/2)} \int_{-1}^{1} e^{z t} (1 - t^2)^{a - 3/2}\,dt = \frac{\Gamma(2a - 1)}{\Gamma(a - 1/2)^2} e^z \int_0^1 e^{-2 z u} u^{a - 3/2} (1 - u)^{a - 3/2}\,du,$$ leading via dominated convergence to the exact large-argument asymptotic $G(a, z^2/4)\, e^{-z} (2z)^{a - 1/2} \to \Gamma(2a - 1) / \Gamma(a - 1/2)$ as $z \to \infty$, its logarithmic expansion, and the specialization to $a = N / 2$ for $N \ge 2$.
3. **Mahalanobis norm, direction maximization, and Gaussian whitening invariance**: the quadratic form `mahalanobisNormSq` and norm `mahalanobisNorm`, their factorization through the symmetric inverse square root `Matrix.posDefInvSqrt`, exact direction maximization of $\gamma^\top \Sigma^{-1/2} y$ over unit vectors $\gamma$, multivariate Gaussian log-likelihood ratio identities, and pushforward whitening of `multivariateGaussian 0 Σ` to `multivariateGaussian 0 1`.

**Main declarations**

- `PaperLib.ProbabilityTheory.sphericalMixtureTerm`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries`, `PaperLib.ProbabilityTheory.summable_sphericalMixtureTerm`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries_def`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries_zero`, `PaperLib.ProbabilityTheory.one_le_sphericalMixtureSeries`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries_pos`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries_half`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries_three_halves`.
- `PaperLib.ProbabilityTheory.sphericalMixtureSeries_sq_div_four_eq_integral`, `PaperLib.ProbabilityTheory.sphericalMixtureSeries_sq_div_four_eq_kummer_integral`, `PaperLib.ProbabilityTheory.tendsto_sphericalMixtureSeries_mul_exp_neg_mul_rpow`, `PaperLib.ProbabilityTheory.tendsto_log_sphericalMixtureSeries_sub`, `PaperLib.ProbabilityTheory.tendsto_log_sphericalMixtureSeries_half_natCast_sub`.
- `PaperLib.ProbabilityTheory.mahalanobisNormSq`, `PaperLib.ProbabilityTheory.mahalanobisNorm`, `PaperLib.ProbabilityTheory.mahalanobisNormSq_eq_dotProduct_posDefInvSqrt`, `PaperLib.ProbabilityTheory.mahalanobisNormSq_nonneg`, `PaperLib.ProbabilityTheory.mahalanobisNormSq_eq_zero_iff`, `PaperLib.ProbabilityTheory.mahalanobisNorm_nonneg`, `PaperLib.ProbabilityTheory.mahalanobisNorm_eq_zero_iff`, `PaperLib.ProbabilityTheory.dotProduct_posDefInvSqrt_le_mahalanobisNorm`, `PaperLib.ProbabilityTheory.dotProduct_mahalanobisDirection_self`, `PaperLib.ProbabilityTheory.dotProduct_mahalanobisDirection_posDefInvSqrt`, `PaperLib.ProbabilityTheory.gaussianLogLikelihoodRatio_eq`, `PaperLib.ProbabilityTheory.gaussianLogLikelihoodRatio_smul_covSqrt_eq`, `PaperLib.ProbabilityTheory.map_posDefInvSqrt_multivariateGaussian_zero`, `PaperLib.ProbabilityTheory.hasLaw_posDefInvSqrt_multivariateGaussian_zero`.

**Literature-linked results**

- *theorem, close match* — Entire summability, cosh and sinh/(2√y) closed forms at a = 1/2 and 3/2, Poisson/Kummer integral representations, and Laplace asymptotic expansion of G(a, z²/4). (15 declarations; Siegmund 1985)
- *theorem, close match* — Unit normalization of Mahalanobis direction, direction-norm decomposition of multivariate Gaussian log-likelihood ratios, and standard normal invariance under Σ^{-1/2} whitening. (19 declarations; Anderson 2003)

**Sources**: [Siegmund 1985](https://doi.org/10.1007/978-1-4757-1862-1), *Sequential Analysis: Tests and Confidence Intervals*; Anderson 2003, *An Introduction to Multivariate Statistical Analysis*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; Rudin 1987, *Real and Complex Analysis*


### Tukey Halfspace Depth, Empirical Geometry, and Uniform Consistency

`PaperLib.Statistics.Multivariate.TukeyDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/TukeyDepth.lean) · 47 public theorems · 4 definitions · 1,453 lines

Flags: 3 formalization caveats

This module develops population and empirical Tukey (halfspace) depth on finite-dimensional real inner product spaces `E`:

1. **Population and empirical Tukey depth (`ProbabilityTheory.tukeyDepth`)**: the infimum over unit directions `v ∈ Metric.sphere (0 : E) 1` of the closed halfspace mass `(μ {z : E | 0 ≤ ⟪(v : E), z - u⟫}).toReal`, with nonnegativity, total-mass bound, and the `1 / 2` bound for probability measures absolutely continuous with respect to a Haar measure.
2. **Attainment of minimal halfspaces**: joint continuity and compact attainment (`ProbabilityTheory.exists_sphere_tukeyDepth_eq_of_ac`) in the absolutely continuous regime, and finite-valued attainment (`ProbabilityTheory.exists_sphere_tukeyDepth_eq_empirical`) plus explicit cardinality formulas (`ProbabilityTheory.tukeyDepth_empiricalMeasure_eq`) for empirical measures `TauCeti.Probability.empiricalMeasureOfFintype x`.
3. **Empirical lower Tukey depth and hyperplane multiplicity**: `ProbabilityTheory.lowerTukeyDepth`, its strict-halfspace dual representation (`ProbabilityTheory.lowerTukeyDepth_eq_one_div_add_sInf_strict`), the maximal hyperplane multiplicity `ProbabilityTheory.maxHyperplaneCount`, the general-position predicate `ProbabilityTheory.InGeneralPosition`, and the sandwich inequalities relating `tukeyDepth` and `lowerTukeyDepth`.
4. **Geometry of positive depth and depth regions**: `ProbabilityTheory.setOf_tukeyDepth_pos_subset_interior_convexHull_support`, convexity and closedness of superlevel sets, upper semicontinuity, compactness of positive-level depth regions (`ProbabilityTheory.isCompact_tukeyDepth_ge`), continuity (`ProbabilityTheory.continuous_tukeyDepth_of_ac`), and vanishing at infinity.
5. **Uniform consistency under weak convergence**: uniform convergence over all closed halfspaces and all basepoints (`ProbabilityTheory.tendsto_iSup_abs_tukeyDepth_sub_zero`), and convergence of maximal empirical depth to `1 / 2` (`ProbabilityTheory.tendsto_iSup_tukeyDepth_eq_half`).
6. **Concrete non-degenerate witnesses**: a `Fin 4` general-position diamond configuration and a normalized centrally symmetric uniform ball measure on `EuclideanSpace ℝ (Fin 2)` realizing Tukey depth `1 / 2`.

**Main declarations**

- `ProbabilityTheory.tukeyDepth`, `ProbabilityTheory.tukeyDepth_def`, `ProbabilityTheory.tukeyDepth_eq_iInf`, `ProbabilityTheory.tukeyDepth_nonneg`, `ProbabilityTheory.tukeyDepth_le_one`, `ProbabilityTheory.tukeyDepth_le_half_of_ac`.
- `ProbabilityTheory.exists_sphere_tukeyDepth_eq_of_ac`, `ProbabilityTheory.exists_sphere_tukeyDepth_eq_empirical`, `ProbabilityTheory.tukeyDepth_empiricalMeasure_eq`.
- `ProbabilityTheory.lowerTukeyDepth`, `ProbabilityTheory.lowerTukeyDepth_eq_one_div_add_sInf_strict`, `ProbabilityTheory.maxHyperplaneCount`, `ProbabilityTheory.tukeyDepth_sub_maxHyperplaneCount_le_lowerTukeyDepth_sub`, `ProbabilityTheory.tukeyDepth_sub_maxHyperplaneCount_sub_one_le_lowerTukeyDepth`, `ProbabilityTheory.InGeneralPosition`, `ProbabilityTheory.InGeneralPosition.maxHyperplaneCount_le`.
- `ProbabilityTheory.setOf_tukeyDepth_pos_subset_interior_convexHull_support`, `ProbabilityTheory.convex_setOf_tukeyDepth_ge`, `ProbabilityTheory.upperSemicontinuous_tukeyDepth`, `ProbabilityTheory.isClosed_setOf_tukeyDepth_ge`, `ProbabilityTheory.isCompact_tukeyDepth_ge`, `ProbabilityTheory.continuous_tukeyDepth_of_ac`, `ProbabilityTheory.tendsto_tukeyDepth_cocompact`.
- `ProbabilityTheory.tendsto_iSup_abs_tukeyDepth_sub_zero`, `ProbabilityTheory.tendsto_iSup_tukeyDepth_eq_half`.
- `ProbabilityTheory.exists_fin2_diamond_generalPosition_witness`, `ProbabilityTheory.exists_fin2_ac_tukeyDepth_half_witness`.

**Literature-linked results**

- *theorem, exact match* — Half-mass upper bound, rigid-motion invariance, upper semicontinuity, vanishing at infinity, convexity and compactness of depth contours, continuity for absolutely continuous laws, and uniform halfspace convergence. (10 declarations; Donoho & Gasko 1992; Rousseeuw & Ruts 1999; Zuo & Serfling 2000; Massé 2004)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Tukey 1975](https://openalex.org/W3114932062), *Mathematics and the Picturing of Data*; [Donoho & Gasko 1992](https://doi.org/10.1214/aos/1176348890), *Breakdown properties of location estimates based on halfspace depth and projected outlyingness*; [Rousseeuw & Ruts 1999](https://doi.org/10.1007/pl00020903), *The depth function of a population distribution*; [Zuo & Serfling 2000](https://doi.org/10.1214/aos/1016218226), *General notions of statistical depth function*; [Massé 2004](https://doi.org/10.3150/bj/1089206404), *Asymptotics for the Tukey depth process, with an application to a multivariate trimmed mean*


### Rectangular PCA and Two-Directional Two-Dimensional PCA (`(2D)²PCA`)

`PaperLib.Statistics.Multivariate.TwoDimPCA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Multivariate/TwoDimPCA.lean) · 92 public theorems · 12 definitions · 1,411 lines

Flags: 2 formalization caveats

Foundational theory for rectangular Principal Component Analysis (PCA) via Ky Fan prefix-sum majorization and two-directional two-dimensional PCA (`(2D)²PCA`, Zhang–Zhou 2005) for finite families of real matrices inside `namespace PaperLib.Matrix`:

1. **Orthonormal $k$-frames and Frobenius projection calculus**: reuses `Matrix.IsOrthonormalFrame` from `PaperLib.Probability.RandomMatrix.RandomRoundingNet` and `Matrix.frobInner` from `PaperLib.Analysis.CalculusOfVariations.RankOneConvex`, establishing column-orthonormality equivalences, leading orthogonal spectral frames `PaperLib.Matrix.topEigFrame`, trace formulas `frobInner A A = (Aᵀ * A).trace = (A * Aᵀ).trace`, exact left/right/bilateral Pythagorean residual identities, and Frobenius contraction bounds under orthonormal frames.
2. **Rectangular Ky Fan PCA variance optimality**: defines column centering `PaperLib.Matrix.centerCols` (reusing `ProbabilityTheory.centerVec`) and sample scatter `PaperLib.Matrix.sampleScatterMatrix`, proves that `PaperLib.Matrix.IsSortedEigenDecomp.trace_frame_le_sum_top_eigenvalues` bounds `(Vᵀ * S * V).trace` by the sum of the top `k` eigenvalues with equality at `PaperLib.Matrix.topEigFrame U hk`, and derives the guarded `PaperLib.Matrix.explainedVarianceRatio` API.
3. **Two-directional 2D PCA (`(2D)²PCA`)**: defines `PaperLib.Matrix.meanMatrix`, `PaperLib.Matrix.centeredMatrices`, `PaperLib.Matrix.colScatter`, `PaperLib.Matrix.rowScatter`, block stackings `PaperLib.Matrix.blockStackRows` and `PaperLib.Matrix.blockStackCols`, bilinear projection `PaperLib.Matrix.twoDimPCAProj`, combined Ky Fan upper bounds, exact bilinear reconstruction, and the vectorization linear isometry equivalence `PaperLib.Matrix.matrixToEuclideanVec`.
4. **Concrete `[Nontrivial]` separation**: an asymmetric rank-1 `Fin 2 × Fin 2` separation theorem where `colScatter` selects $e_0$ on the left and `rowScatter` selects $e_1$ on the right while swapping annihilates the projection, alongside private non-degenerate rectangular PCA and `(2D)²PCA` variance witnesses.

**Main declarations**

- `PaperLib.Matrix.isOrthonormalFrame_iff_orthonormal_cols`, `PaperLib.Matrix.topEigFrame`, `PaperLib.Matrix.isOrthonormalFrame_topEigFrame`, `PaperLib.Matrix.frobInner_self_eq_trace_transpose_mul`, `PaperLib.Matrix.frobInner_self_eq_trace_mul_transpose`, `PaperLib.Matrix.frobInner_self_eq_add_sub_mul_transpose_of_isOrthonormalFrame`, `PaperLib.Matrix.frobInner_self_eq_add_sub_transpose_mul_of_isOrthonormalFrame`, `PaperLib.Matrix.frobInner_bilateral_le_right_of_isOrthonormalFrame`, `PaperLib.Matrix.frobInner_bilateral_le_left_of_isOrthonormalFrame`: orthonormal frames, spectral frame extraction, Frobenius trace identities, Pythagorean decomposition, and frame contractions.
- `PaperLib.Matrix.centerCols`, `PaperLib.Matrix.sampleScatterMatrix`, `PaperLib.Matrix.isHermitian_sampleScatterMatrix`, `PaperLib.Matrix.posSemidef_sampleScatterMatrix`, `PaperLib.Matrix.IsSortedEigenDecomp.trace_frame_le_sum_top_eigenvalues`, `PaperLib.Matrix.IsSortedEigenDecomp.trace_topEigFrame_eq_sum_top_eigenvalues`, `PaperLib.Matrix.explainedVarianceRatio`, `PaperLib.Matrix.IsSortedEigenDecomp.explainedVarianceRatio_mem_Icc`, `PaperLib.Matrix.IsSortedEigenDecomp.explainedVarianceRatio_monotone`, `PaperLib.Matrix.IsSortedEigenDecomp.explainedVarianceRatio_self`: column centering, scatter matrix, rectangular Ky Fan optimality, and explained variance ratio.
- `PaperLib.Matrix.meanMatrix`, `PaperLib.Matrix.centeredMatrices`, `PaperLib.Matrix.colScatter`, `PaperLib.Matrix.rowScatter`, `PaperLib.Matrix.blockStackRows`, `PaperLib.Matrix.blockStackCols`, `PaperLib.Matrix.transpose_blockStackRows_mul_self`, `PaperLib.Matrix.transpose_blockStackCols_mul_self`, `PaperLib.Matrix.twoDimPCAProj`, `PaperLib.Matrix.sum_frobInner_twoDimPCAProj_le_trace_colScatter`, `PaperLib.Matrix.sum_frobInner_twoDimPCAProj_le_trace_rowScatter`, `PaperLib.Matrix.sum_frobInner_twoDimPCAProj_le_sum_top_eigenvalues`, `PaperLib.Matrix.twoDimPCAProj_reconstruct`, `PaperLib.Matrix.matrixToEuclideanVec`, `PaperLib.Matrix.norm_matrixToEuclideanVec_sq`: `(2D)²PCA` scatter matrices, block stackings, projected scatter bounds, Ky Fan optimality, reconstruction, and vectorization isometry.
- `PaperLib.Matrix.exists_nontrivial_twoDimPCA_asymmetric_rankOne_separation`: asymmetric rank-1 `Fin 2 × Fin 2` separation theorem.

**Literature-linked results**

- *theorem, close match* — Orthonormal-frame Frobenius Pythagorean identities, Ky Fan prefix-sum trace optimality of top eigenvector frames, and bilateral Frobenius reconstruction bounds for two-directional 2D PCA. (92 declarations; Fan 1949; Jolliffe 2002; Horn & Johnson 2012)

**Sources**: [Jolliffe 2002](https://doi.org/10.1007/b98835), *Principal Component Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Fan 1949](https://doi.org/10.1073/pnas.35.11.652), *On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I*


