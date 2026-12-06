# Gaussian Correlation

Area `PaperLib.Probability.GaussianCorrelation` of DeepMind's PaperLib: 13 modules, 177 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Anderson` | 16 | Anderson's Inequality for Centered Gaussian Measures |
| `GordonComparison` | 25 | Gordon's Monotone Functional Comparison and Exponential-Moment Slepian Inequalities |
| `Laplace` | 2 | Multi-Variable Laplace Transform Uniqueness and Squared-Gaussian Transforms |
| `LogConcaveEquality` | 7 | Gaussian Log-Concavity and Its Equality Characterization |
| `MultivariateGamma` | 2 | Royen's Multivariate Gamma Correlation Inequality |
| `MultivariateGammaLaplace` | 13 | Block-Partition Interpolation and Laplace Transform for Multivariate Gamma Laws |
| `Quasiconcave` | 11 | Functional Gaussian Correlation Inequalities for Quasiconcave and Quasiconvex Functions |
| `Rectangles` | 1 | Coordinate-Rectangle Gaussian Correlation Inequality |
| `Royen` | 8 | Royen's Gaussian Correlation Inequality |
| `Slepian` | 11 | Slepian's Normal Comparison Inequality |
| `SphericalRounding` | 63 | Spherical Gaussian Rounding and Hypergeometric Correlation Identity |
| `Tehranchi` | 13 | Tehranchi's Strong Gaussian Correlation Conjecture |
| `WishartNegativeMoments` | 5 | Negative-Moment Integrability for Diagonal Entries of Nonsingular Wishart Matrices |

### Anderson's Inequality for Centered Gaussian Measures

`PaperLib.Probability.GaussianCorrelation.Anderson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Anderson.lean) · 16 public theorems · 0 definitions · 608 lines

Anderson's inequality states that translating a measurable, convex, origin-symmetric set $K$ in a real vector space cannot increase its measure under a centered Gaussian distribution $\mu$: for every shift $y$, $$ \mu(y + K) \le \mu(K). $$ More generally, for any measurable, even, quasiconcave function $f \colon E \to [0, \infty]$ and any shift $y \in E$, $$ \int_E f(x + y)\,\mathrm{d}\mu(x) \le \int_E f(x)\,\mathrm{d}\mu(x), $$ with the opposite inequality when $f$ is even and quasiconvex.

**Main declarations**

- `MeasureTheory.Measure.HasPrekopaLeindler.measure_map_vadd_le_of_convex_symmetric`: Anderson's inequality for continuous linear images of negation-invariant Prékopa--Leindler measures at weight $1/2$.
- `ProbabilityTheory.hasPrekopaLeindler_stdGaussian`: `stdGaussian E` satisfies Prékopa--Leindler for every weight $0 \le \theta \le 1$.
- `ProbabilityTheory.stdGaussian_vadd_le_of_convex_symmetric`: Anderson's inequality for `stdGaussian E`.
- `ProbabilityTheory.multivariateGaussian_vadd_le_of_convex_symmetric`: Anderson's inequality for `multivariateGaussian 0 S` for arbitrary (possibly singular) matrices `S`.
- `ProbabilityTheory.IsGaussian.measure_vadd_le_of_convex_symmetric`: Anderson's inequality for arbitrary centered `IsGaussian` measures on finite-dimensional real inner product spaces.
- `ProbabilityTheory.IsGaussian.lintegral_add_le_of_quasiconcave`: functional Anderson inequality for `ℝ≥0∞`-valued measurable even quasiconcave functions.
- `ProbabilityTheory.IsGaussian.le_lintegral_add_of_quasiconvex`: dual functional Anderson inequality for `ℝ≥0∞`-valued measurable even quasiconvex functions.
- `ProbabilityTheory.IsGaussian.integral_add_le_of_quasiconcave`: real-valued Bochner integral Anderson inequality for integrable even quasiconcave functions.
- `ProbabilityTheory.HasGaussianLaw.measure_vadd_le_of_convex_symmetric`: random-vector form of Anderson's inequality.
- `ProbabilityTheory.anderson_gaussianReal_witness` and `ProbabilityTheory.anderson_not_symmetric_witness`: `[Nontrivial]` positive and sharpness witnesses on $\mathbb{R}$.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Anderson 1955](https://doi.org/10.1090/s0002-9939-1955-0069229-1), *The Integral of a Symmetric Unimodal Function over a Symmetric Convex Set and Some Probability Inequalities*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*


### Gordon's Monotone Functional Comparison and Exponential-Moment Slepian Inequalities

`PaperLib.Probability.GaussianCorrelation.GordonComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/GordonComparison.lean) · 25 public theorems · 0 definitions · 897 lines

This module extends Slepian's orthant comparison inequality (`PaperLib.Probability.GaussianCorrelation.Slepian`) to general function-space Gaussian processes `Ω → I → ℝ` and develops first-order stochastic dominance of finite extrema, Gordon's (1985, Corollary 1.3) comparison inequality for arbitrary nondecreasing observables $\psi$, Slepian's linear expectation comparison for maxima and minima, and exponential-moment comparison inequalities $\mathbb{E}_2[\exp(c \max_i Y_i)] \le \mathbb{E}_1[\exp(c \max_i X_i)]$ for $c \ge 0$ (including linear forms of independent standard Gaussians), together with strict-separation and hypothesis-sharpness witnesses.

**Main declarations**

- **Function-space and second-moment Slepian orthant comparisons**: `ProbabilityTheory.slepian_measureReal_forall_le`, `ProbabilityTheory.slepian_measureReal_forall_le_of_integral_mul`, `ProbabilityTheory.slepian_measureReal_forall_ge`, `ProbabilityTheory.HasGaussianLaw.measureReal_forall_ge_of_cov_le`.
- **First-order stochastic dominance of extrema**: `ProbabilityTheory.slepian_measureReal_sup'_le`, `ProbabilityTheory.isStochasticallyDominated_map_sup'_of_slepian`, `ProbabilityTheory.isStochasticallyDominated_map_inf'_of_slepian`, `ProbabilityTheory.HasGaussianLaw.isStochasticallyDominated_map_sup'_of_cov_le`, `ProbabilityTheory.HasGaussianLaw.isStochasticallyDominated_map_inf'_of_cov_le`.
- **Gordon's monotone comparison for extrema (1985)**: `ProbabilityTheory.slepian_integral_sup'_comp_ge`, `ProbabilityTheory.slepian_integral_inf'_comp_le`, `ProbabilityTheory.slepian_integral_sup'_comp_ge_of_integral_mul`, `ProbabilityTheory.slepian_integral_inf'_comp_le_of_integral_mul`, `ProbabilityTheory.HasGaussianLaw.integral_sup'_comp_ge_of_cov_le`, `ProbabilityTheory.HasGaussianLaw.integral_inf'_comp_le_of_cov_le`.
- **Slepian's expectation and exponential-moment comparisons**: `ProbabilityTheory.slepian_integral_sup'_ge`, `ProbabilityTheory.slepian_integral_inf'_le`, `ProbabilityTheory.slepian_integral_sup'_ge_of_integral_mul`, `ProbabilityTheory.slepian_integral_inf'_le_of_integral_mul`, `ProbabilityTheory.slepian_integral_exp_mul_sup'_ge`, `ProbabilityTheory.HasGaussianLaw.integral_exp_mul_sup'_ge_of_cov_le`, `ProbabilityTheory.slepian_integral_exp_mul_sup'_ge_of_integral_mul`, `ProbabilityTheory.slepian_integral_exp_mul_sup'_linear_pi_gaussianReal`.
- **Strict-separation and hypothesis-sharpness witnesses**: `ProbabilityTheory.slepian_strict_fin_two_witness`, `ProbabilityTheory.slepian_not_without_diag_eq_witness`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Gordon 1985](https://doi.org/10.1007/bf02759761), *Some inequalities for Gaussian processes and applications*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Vitale 2000](https://doi.org/10.1090/s0002-9939-00-05367-3), *Some comparisons for Gaussian processes*


### Multi-Variable Laplace Transform Uniqueness and Squared-Gaussian Transforms

`PaperLib.Probability.GaussianCorrelation.Laplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Laplace.lean) · 2 public theorems · 3 definitions · 300 lines

This module collects two foundational Laplace-transform results used in the Royen--Latała--Matlak proof of the Gaussian correlation inequality:

1. **Multi-variable Laplace transform uniqueness on $[0, \infty)^\iota$**: two finite Borel measures supported almost everywhere on the nonnegative orthant $[0, \infty)^\iota$ agree whenever their Laplace transforms coincide at every nonnegative exponent vector $\lambda \in [0, \infty)^\iota$.
2. **Squared-Gaussian Laplace transform**: for any centered multivariate Gaussian distribution $\mathcal{N}(0, S)$ on $\mathbb{R}^\iota$ with positive-semidefinite covariance $S$ and any $\lambda \in [0, \infty)^\iota$, $$ \int_{\mathbb{R}^\iota} \exp\!\left(-\sum_{i \in \iota} \lambda_i \frac{x_i^2}{2}\right) \mathrm{d}\mathcal{N}(0, S)(x) = \det\!\bigl(I + \mathrm{diag}(\lambda)\,S\bigr)^{-1/2}. $$

**Main declarations**

- `ProbabilityTheory.eq_of_laplace_nonneg_orthant`: multi-variable Laplace uniqueness on $[0, \infty)^\iota$.
- `ProbabilityTheory.laplace_half_sq_multivariateGaussian`: Laplace transform of $(x_i^2 / 2)_{i \in \iota}$ under `multivariateGaussian 0 S`.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*; [Krishnamoorthy & Parthasarathy 1951](https://doi.org/10.1214/aoms/1177729544), *A Multivariate Gamma-Type Distribution*


### Gaussian Log-Concavity and Its Equality Characterization

`PaperLib.Probability.GaussianCorrelation.LogConcaveEquality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/LogConcaveEquality.lean) · 7 public theorems · 2 definitions · 1,442 lines

This module proves the Gaussian log-concavity (Brunn--Minkowski) inequality for the standard Gaussian measure $\gamma_E$ on an arbitrary finite-dimensional real inner product space $E$ and establishes its complete equality characterization for closed convex sets of positive measure.

**Main declarations**

- `ProbabilityTheory.stdGaussian_real_pos_iff_interior_nonempty_of_convex`: a convex set has positive `stdGaussian E`-measure if and only if its interior is nonempty.
- `ProbabilityTheory.stdGaussian_convex_combo_rpow_le`: Gaussian log-concavity for nonempty convex sets in $E$.
- `ProbabilityTheory.gaussian_transport_eq_of_convex_combo_rpow_eq`: one-dimensional Gaussian transport equality theorem.
- `ProbabilityTheory.stdGaussian_convex_combo_rpow_eq_iff`: equality holds for closed convex sets of positive measure at $t \in (0, 1)$ if and only if $K = L$.
- `ProbabilityTheory.stdGaussian_convex_combo_rpow_closure_eq_iff`: general convex-set form characterizing equality by $\overline{K} = \overline{L}$.
- `ProbabilityTheory.stdGaussian_convex_combo_rpow_strict_witness` and `ProbabilityTheory.stdGaussian_convex_combo_rpow_eq_zero_witness`: non-vacuity and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hargé 2004](https://doi.org/10.1007/s00440-004-0365-8), *A convex/log-concave correlation inequality for Gaussian measure and an application to abstract Wiener spaces*; [Borell 1975](https://doi.org/10.1007/bf01425510), *The Brunn-Minkowski inequality in Gauss space*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*


### Royen's Multivariate Gamma Correlation Inequality

`PaperLib.Probability.GaussianCorrelation.MultivariateGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/MultivariateGamma.lean) · 2 public theorems · 13 definitions · 1,220 lines

This module proves Royen's correlation inequality for multivariate gamma distributions and its unconditional continuous-parameter Wishart specialization under standard Lean axioms, building on the block-partition interpolation and Laplace transform machinery in `PaperLib.Probability.GaussianCorrelation.MultivariateGammaLaplace`:

1. **Royen's multivariate gamma correlation inequality (`ProbabilityTheory.HasMultivariateGammaLaw.isStrongPosLowerOrthantDepPos_of_interp`)**: if `A.PosDef` and the block-interpolated laws along every bipartition `(I, Iᶜ)` exist for `t ∈ [0, 1]`, then `IsStrongPosLowerOrthantDepPos X P`.
2. **Unconditional Wishart specialization (`ProbabilityTheory.isStrongPosLowerOrthantDepPos_half_diag_nonsingularWishartMeasure`)**: for `d : ℕ`, `A.PosDef`, and `(d : ℝ) - 1 < n`, the halved diagonal entries `(W j j / 2)` under `TauCeti.Probability.nonsingularWishartMeasure n A` satisfy `IsStrongPosLowerOrthantDepPos`.

**Main declarations**

- `ProbabilityTheory.HasMultivariateGammaLaw.isStrongPosLowerOrthantDepPos_of_interp`
- `ProbabilityTheory.isStrongPosLowerOrthantDepPos_half_diag_nonsingularWishartMeasure`

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*; [Krishnamoorthy & Parthasarathy 1951](https://doi.org/10.1214/aoms/1177729544), *A Multivariate Gamma-Type Distribution*


### Block-Partition Interpolation and Laplace Transform for Multivariate Gamma Laws

`PaperLib.Probability.GaussianCorrelation.MultivariateGammaLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/MultivariateGammaLaplace.lean) · 13 public theorems · 4 definitions · 530 lines

This module provides block-partition interpolation (`Matrix.blockInterpOn`), the global Laplace transform (`ProbabilityTheory.HasMultivariateGammaLaw.laplace_eq`), and principal-minor derivatives (`ProbabilityTheory.blockInterpMinorDeriv`) for multivariate gamma laws under standard Lean axioms.

**Main declarations**

- `Matrix.blockInterpOn`, `Matrix.blockInterpOn_def`, `Matrix.blockInterpOn_apply`, `Matrix.PosSemidef.blockInterpOn`, `Matrix.PosDef.blockInterpOn`
- `ProbabilityTheory.det_one_add_diag_pos`, `ProbabilityTheory.HasMultivariateGammaLaw.laplace_eq`
- `ProbabilityTheory.blockInterpMinorDeriv`, `ProbabilityTheory.blockInterpMinorDeriv_def`, `ProbabilityTheory.blockInterpMinorDeriv_apply`, `ProbabilityTheory.continuous_blockInterpMinorDeriv`, `ProbabilityTheory.blockInterpMinorDeriv_nonneg`
- `ProbabilityTheory.hasDerivAt_det_one_add_diag_blockInterpOn_rpow_neg`, `ProbabilityTheory.continuousOn_det_one_add_diag_blockInterpOn_rpow`, `ProbabilityTheory.det_one_add_diag_blockInterpOn_zero`

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*; [Krishnamoorthy & Parthasarathy 1951](https://doi.org/10.1214/aoms/1177729544), *A Multivariate Gamma-Type Distribution*


### Functional Gaussian Correlation Inequalities for Quasiconcave and Quasiconvex Functions

`PaperLib.Probability.GaussianCorrelation.Quasiconcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Quasiconcave.lean) · 11 public theorems · 1 definitions · 840 lines

This module lifts Royen's Gaussian correlation inequality from convex origin-symmetric sets to measurable, even, quasiconcave and quasiconvex functions $E \to [0, \infty]$ via the layer-cake representation and Tonelli's theorem (cf. Betz--Polzer, Proposition 5.1):

1. **Mixed quasiconcave--quasiconvex correlation**: if $\mu$ is a centered Gaussian measure on a finite-dimensional real inner product space $E$, $f_1, \dots, f_k \colon E \to [0, \infty]$ are measurable, even, and quasiconcave, and $g \colon E \to [0, \infty]$ is measurable, even, and quasiconvex, then $$ \int_E \left(\prod_{i \in s} f_i(x)\right) g(x)\,\mathrm{d}\mu(x) \le \left(\int_E \prod_{i \in s} f_i(x)\,\mathrm{d}\mu(x)\right) \left(\int_E g(x)\,\mathrm{d}\mu(x)\right). $$
2. **Quasiconcave product and partition correlation**: if $f_i \colon E \to [0, \infty]$ are measurable, even, and quasiconcave, then for every finite index set $t$ and family of finite index sets $(J_j)_{j \in t}$, $$ \prod_{j \in t} \int_E \prod_{i \in J_j} f_i(x)\,\mathrm{d}\mu(x) \le \int_E \prod_{j \in t} \prod_{i \in J_j} f_i(x)\,\mathrm{d}\mu(x). $$ In particular, $\left(\int_E f\,\mathrm{d}\mu\right)\left(\int_E g\,\mathrm{d}\mu\right) \le \int_E f g\,\mathrm{d}\mu$ for any two measurable, even, quasiconcave functions $f, g \colon E \to [0, \infty]$.

**Main declarations**

- `ProbabilityTheory.IsGaussian.measure_inter_compl_le_mul_of_convex_symmetric`: complementary-set Gaussian correlation inequality $\mu(K \cap L^c) \le \mu(K)\,\mu(L^c)$.
- `ProbabilityTheory.IsGaussian.lintegral_prod_mul_le_of_quasiconcave_quasiconvex` and `ProbabilityTheory.IsGaussian.lintegral_mul_le_of_quasiconcave_quasiconvex`: mixed quasiconcave--quasiconvex functional GCI for centered `IsGaussian` measures.
- `ProbabilityTheory.HasGaussianLaw.lintegral_prod_mul_le_of_quasiconcave_quasiconvex`: random-vector form of the mixed quasiconcave--quasiconvex GCI.
- `ProbabilityTheory.IsGaussian.prod_lintegral_prod_le_of_quasiconcave`, `ProbabilityTheory.IsGaussian.prod_lintegral_le_lintegral_prod_of_quasiconcave`, and `ProbabilityTheory.IsGaussian.mul_lintegral_le_lintegral_mul_of_quasiconcave`: quasiconcave partition, finite-product, and binary functional GCI for centered `IsGaussian` measures.
- `ProbabilityTheory.HasGaussianLaw.prod_lintegral_prod_le_of_quasiconcave` and `ProbabilityTheory.HasGaussianLaw.mul_lintegral_le_lintegral_mul_of_quasiconcave`: random-vector forms.
- `ProbabilityTheory.quasiconcave_gci_witness` and `ProbabilityTheory.quasiconcave_gci_not_even_witness`: positive and sharpness witnesses showing that evenness is essential.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Anderson 1955](https://doi.org/10.1090/s0002-9939-1955-0069229-1), *The Integral of a Symmetric Unimodal Function over a Symmetric Convex Set and Some Probability Inequalities*; [Pitt 1977](https://doi.org/10.1214/aop/1176995808), *A Gaussian Correlation Inequality for Symmetric Convex Sets*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*


### Coordinate-Rectangle Gaussian Correlation Inequality

`PaperLib.Probability.GaussianCorrelation.Rectangles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Rectangles.lean) · 1 public theorems · 13 definitions · 1,468 lines

This module proves the coordinate-rectangle case of Royen's Gaussian correlation inequality via the Latała--Matlak block-covariance interpolation and Laplace--CDF positivity method: for any centered multivariate Gaussian distribution $\mathcal{N}(0, S)$ on $\mathbb{R}^{\iota_1 \oplus \iota_2}$ with positive-semidefinite covariance $S$ (possibly singular) and any nonnegative thresholds $a_i, b_j \ge 0$, $$ \mathcal{N}(0, S)\!\left(\forall i,\, |x_{\mathrm{inl}\,i}| \le a_i\right) \cdot \mathcal{N}(0, S)\!\left(\forall j,\, |x_{\mathrm{inr}\,j}| \le b_j\right) \le \mathcal{N}(0, S)\!\left( \forall i,\, |x_{\mathrm{inl}\,i}| \le a_i \text{ and } \forall j,\, |x_{\mathrm{inr}\,j}| \le b_j \right). $$

**Main declarations**

- `ProbabilityTheory.multivariateGaussian_rect_mul_le_inter`: coordinate-rectangle Gaussian correlation inequality for arbitrary positive-semidefinite covariance matrices `S`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Šidák 1967](https://doi.org/10.1080/01621459.1967.10482935), *Rectangular Confidence Regions for the Means of Multivariate Normal Distributions*; [Pitt 1977](https://doi.org/10.1214/aop/1176995808), *A Gaussian Correlation Inequality for Symmetric Convex Sets*


### Royen's Gaussian Correlation Inequality

`PaperLib.Probability.GaussianCorrelation.Royen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Royen.lean) · 8 public theorems · 0 definitions · 602 lines

Royen's Gaussian correlation inequality (2014), with the streamlined proof of Latała--Matlak (2017), states that any two measurable, convex, origin-symmetric sets $K, L$ in a finite-dimensional real inner product space $E$ are positively correlated under every centered Gaussian measure $\mu$: $$ \mu(K)\,\mu(L) \le \mu(K \cap L). $$ By finite induction, the same holds for every finite family of measurable, convex, origin-symmetric sets $K_1, \dots, K_m$: $$ \prod_{i=1}^m \mu(K_i) \le \mu\!\left(\bigcap_{i=1}^m K_i\right). $$

**Main declarations**

- `ProbabilityTheory.stdGaussian_mul_le_inter_of_convex_symmetric`: Royen's inequality for `stdGaussian E`.
- `ProbabilityTheory.IsGaussian.measure_mul_le_measure_inter_of_convex_symmetric`: Royen's inequality for any centered `IsGaussian` measure (including degenerate covariances).
- `ProbabilityTheory.multivariateGaussian_mul_le_inter_of_convex_symmetric`: Royen's inequality for `multivariateGaussian 0 S`.
- `ProbabilityTheory.IsGaussian.measure_finset_prod_le_iInter_of_convex_symmetric`: finite-family product form of Royen's inequality.
- `ProbabilityTheory.HasGaussianLaw.measure_mul_le_measure_inter_of_convex_symmetric` and `ProbabilityTheory.HasGaussianLaw.measure_finset_prod_le_iInter_of_convex_symmetric`: random-vector forms.
- `ProbabilityTheory.royen_gaussianReal_witness` and `ProbabilityTheory.royen_not_centered_witness`: `[Nontrivial]` positive and sharpness witnesses (showing that centering is essential in dimension $\ge 2$).

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*; [Pitt 1977](https://doi.org/10.1214/aop/1176995808), *A Gaussian Correlation Inequality for Symmetric Convex Sets*; [Šidák 1967](https://doi.org/10.1080/01621459.1967.10482935), *Rectangular Confidence Regions for the Means of Multivariate Normal Distributions*


### Slepian's Normal Comparison Inequality

`PaperLib.Probability.GaussianCorrelation.Slepian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Slepian.lean) · 11 public theorems · 5 definitions · 1,169 lines

Slepian's normal comparison inequality (1962) compares two centered Gaussian distributions on $\mathbb{R}^\iota$ with equal coordinate variances and ordered off-diagonal covariances: if $S, S' \in \mathbb{R}^{\iota \times \iota}$ are positive semidefinite (possibly singular) with $S_{ii} = S'_{ii}$ for all $i$ and $S_{ij} \le S'_{ij}$ for all $i \ne j$, then $\mathcal{N}(0, S)(\{x : \forall i,\, x_i \le t_i\}) \le \mathcal{N}(0, S')(\{x : \forall i,\, x_i \le t_i\})$ for every $t \in \mathbb{R}^\iota$. We establish Kahane's separable smooth comparison inequality via trigonometric Gaussian interpolation and coordinatewise Gaussian integration by parts, approximate orthant indicators pointwise everywhere by an explicit $C^2$ quintic Hermite unit-step spline, and deduce `HasGaussianLaw` orthant, maximum-tail, and expected-maximum inequalities plus sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.multivariateGaussian_integral_prod_le_of_cov_le`: Kahane's separable Gaussian comparison inequality for products of bounded nonincreasing $C^2$ coordinate functions.
- `ProbabilityTheory.multivariateGaussian_real_orthant_le_of_cov_le`, `ProbabilityTheory.multivariateGaussian_orthant_le_of_cov_le`, and `ProbabilityTheory.multivariateGaussian_upperOrthant_le_of_cov_le`: Slepian's lower- and upper-orthant comparison inequalities for `multivariateGaussian 0 S`.
- `ProbabilityTheory.HasGaussianLaw.measureReal_forall_le_of_cov_le`, `ProbabilityTheory.HasGaussianLaw.measure_forall_le_of_cov_le`, `ProbabilityTheory.HasGaussianLaw.measureReal_sSup_range_le_of_cov_le`, and `ProbabilityTheory.HasGaussianLaw.integral_sSup_range_ge_of_cov_le`: random-vector orthant, maximum-tail, and expected-maximum Slepian inequalities on `EuclideanSpace ℝ ι`.
- `ProbabilityTheory.slepian_fin_two_witness`, `ProbabilityTheory.slepian_offDiag_sharpness_witness`, and `ProbabilityTheory.slepian_diag_sharpness_witness`: benchmark and hypothesis-sharpness witnesses.

**Sources**: [Adler & Taylor 2007](https://doi.org/10.1007/978-0-387-48116-6), *Random Fields and Geometry*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Slepian 1962](https://doi.org/10.1002/j.1538-7305.1962.tb02419.x), *The One-Sided Barrier Problem for Gaussian Noise*; [Joag-Dev, Perlman & Pitt 1983](https://doi.org/10.1214/aop/1176993610), *Association of Normal Random Variables and Slepian's Inequality*


### Spherical Gaussian Rounding and Hypergeometric Correlation Identity

`PaperLib.Probability.GaussianCorrelation.SphericalRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/SphericalRounding.lean) · 63 public theorems · 5 definitions · 1,477 lines

Flags: 3 formalization caveats

Let $Z \in \mathbb{R}^{r \times n}$ have i.i.d. standard Gaussian entries (`MeasureTheory.stdGaussianMatrixMeasure r n`), and let $\mathrm{gaussianSphereProj}(Z, u) = \|Z u\|_2^{-1} Z u \in \mathbb{R}^r$ be the radial projection onto $S^{r - 1}$ (equal to $0$ when $Z u = 0$). For unit vectors $u, v \in S^{n - 1}$ with $t = \langle u, v \rangle$, Briët, de Oliveira Filho, and Vallentin (*Theory of Computing* 10(4):77–105, 2014) proved $$ \mathbb{E}\bigl[\langle \mathrm{gaussianSphereProj}(Z, u), \mathrm{gaussianSphereProj}(Z, v) \rangle\bigr] = \gamma_r \, t \, {}_2F_1\!\left(\tfrac{1}{2}, \tfrac{1}{2}; \tfrac{r}{2} + 1; t^2\right), \qquad \gamma_r = \frac{2}{r}\left(\frac{\Gamma((r + 1) / 2)}{\Gamma(r / 2)}\right)^2, $$ generalizing Grothendieck's arcsine identity at $r = 1$. Every result is proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.sphericalRoundingCoeff`, `ProbabilityTheory.sphericalRoundingFunc`: hypergeometric coefficients, odd correlation series, summability, boundary divergence, linear comparison bounds, and `sphericalRoundingFunc_one_eq_arcsin`.
- `ProbabilityTheory.sphericalRoundingGammaFactor`: rank-$r$ Gamma prefactor, closed forms at $r = 1, 2, 3$, strict ordering (`sphericalRoundingGammaFactor_one_lt_two`, `sphericalRoundingGammaFactor_two_lt_three`, `sphericalRoundingGammaFactor_three_lt_one`, `sphericalRoundingGammaFactor_one_lt_three`), and `arcsin_le_self_of_nonpos`.
- `ProbabilityTheory.gaussianSphereProj`, `ProbabilityTheory.integral_inner_gaussianSphereProj_eq`: radial Gaussian projection, almost-sure unit norm, Briët–de Oliveira Filho–Vallentin identity, Grothendieck's arcsine identity (`integral_inner_gaussianSphereProj_one_eq_arcsin`, `integral_sign_mul_sign_stdGaussianMatrixMeasure_one_eq_arcsin`), and $r = 1, 2, 3$ bounds.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Goemans & Williamson 1995](https://doi.org/10.1145/227683.227684), *Improved approximation algorithms for maximum cut and satisfiability problems using semidefinite programming*; [Nesterov 1998](https://doi.org/10.1080/10556789808805690), *Semidefinite relaxation and nonconvex quadratic optimization*


### Tehranchi's Strong Gaussian Correlation Conjecture

`PaperLib.Probability.GaussianCorrelation.Tehranchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/Tehranchi.lean) · 13 public theorems · 2 definitions · 420 lines

Flags: states conjecture(s)

Royen's Gaussian correlation inequality (2014) states that any two origin-symmetric convex sets $K, T \subseteq \mathbb{R}^d$ satisfy $\gamma_d(K)\,\gamma_d(T) \le \gamma_d(K \cap T)$ under the standard Gaussian probability measure $\gamma_d$. Tehranchi (2017) proposed a sharper inequality incorporating the Minkowski sum $K + T$: for every $d > 0$ and all origin-symmetric convex sets $K, T \subseteq \mathbb{R}^d$, $$ \gamma_d(K)\,\gamma_d(T) \le \gamma_d(K + T)\,\gamma_d(K \cap T). $$ Since $\gamma_d(K + T) \le 1$, this conjectural inequality strengthens Royen's theorem whenever $K + T$ has Gaussian measure strictly less than $1$.

**Main declarations**

- `ProbabilityTheory.TehranchiGaussianCorrelationConjectureAt`, `ProbabilityTheory.tehranchiGaussianCorrelationConjectureAt_def`, `ProbabilityTheory.tehranchiGaussianCorrelationConjectureAt_iff`: fixed-dimension Tehranchi strong Gaussian correlation predicate on `EuclideanSpace ℝ (Fin d)`.
- `ProbabilityTheory.TehranchiGaussianCorrelationConjecture`, `ProbabilityTheory.tehranchiGaussianCorrelationConjecture_def`, `ProbabilityTheory.tehranchiGaussianCorrelationConjecture_iff`: Tehranchi's strong Gaussian correlation conjecture across all positive dimensions `d > 0`.
- `ProbabilityTheory.stdGaussian_mul_le_add_mul_inter_fin_zero`, `ProbabilityTheory.tehranchiGaussianCorrelationConjectureAt_zero`, `ProbabilityTheory.tehranchiGaussianCorrelationConjecture_iff_forall`, `ProbabilityTheory.stdGaussian_mul_le_add_mul_inter_fin_one`, `ProbabilityTheory.tehranchiGaussianCorrelationConjectureAt_one`: unconditional proofs in dimensions `0` and `1` and equivalence across all `d : ℕ`.
- `ProbabilityTheory.TehranchiGaussianCorrelationConjecture.stdGaussian_mul_le_add_mul_inter`, `ProbabilityTheory.TehranchiGaussianCorrelationConjecture.stdGaussian_mul_le_inter`, `ProbabilityTheory.TehranchiGaussianCorrelationConjecture.quantitative_gap_le`: conditional coordinate-free transfer, recovery of Royen's inequality, and quantitative correlation gap bound.
- `ProbabilityTheory.tehranchi_not_symmetric_counterexample`: non-symmetric sharpness counterexample on `EuclideanSpace ℝ (Fin 1)`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Tehranchi 2017](https://doi.org/10.1214/17-ecp89), *Inequalities for the Gaussian measure of convex sets*; [Latała & Matlak 2017](https://doi.org/10.1007/978-3-319-45282-1_17), *Royen’s Proof of the Gaussian Correlation Inequality*; [Hargé 2004](https://doi.org/10.1007/s00440-004-0365-8), *A convex/log-concave correlation inequality for Gaussian measure and an application to abstract Wiener spaces*


### Negative-Moment Integrability for Diagonal Entries of Nonsingular Wishart Matrices

`PaperLib.Probability.GaussianCorrelation.WishartNegativeMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GaussianCorrelation/WishartNegativeMoments.lean) · 5 public theorems · 0 definitions · 505 lines

This module proves almost-sure positivity and sharp joint negative-moment integrability for the half-diagonal entries `(W j j / 2) ^ (-k j)` of a nonsingular Wishart random matrix `W` distributed according to `TauCeti.Probability.nonsingularWishartMeasure n A` for real degree `n > d - 1` and positive-definite scale `A`.

**Main results**

- `ProbabilityTheory.ae_pos_half_diag_nonsingularWishartMeasure` — every half-diagonal entry `W j j / 2` is almost surely positive.
- `ProbabilityTheory.iIndepFun_diag_nonsingularWishartMeasure_one` — at the identity scale `1`, the diagonal entries `W j j` are mutually independent.
- `ProbabilityTheory.integrable_prod_half_diag_rpow_neg_nonsingularWishartMeasure` — the product `∏ j, (W j j / 2) ^ (-k j)` is integrable whenever `0 < k j ∧ k j < n / 2` for every `j`.
- `ProbabilityTheory.integrable_prod_half_diag_rpow_neg_hasLaw_nonsingularWishartMeasure` — the `HasLaw` form of the integrability result.
- `ProbabilityTheory.nonsingularWishartMeasure_half_diag_rpow_neg_witness` — a non-degenerate witness in dimension `2` with non-integer degree `5 / 2`, correlated scale matrix, and `k ≡ 1`.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Von Rosen 1997](https://doi.org/10.1080/02331889708802613), *On Moments of the Inverted Wishart Distribution*; [Siskind 1972](https://doi.org/10.1093/biomet/59.3.690), *Second moments of inverse Wishart-matrix elements*; [Edelman 1988](https://doi.org/10.1137/0609045), *Eigenvalues and Condition Numbers of Random Matrices*


