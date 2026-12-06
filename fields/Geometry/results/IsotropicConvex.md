# Isotropic Convex

Area `PaperLib.Geometry.IsotropicConvex` of DeepMind's PaperLib: 30 modules, 852 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallBody` | 59 | Keith Ball's Convex Bodies $K_p(g)$ |
| `Berwald/Basic` | 31 | Real Binomial Coefficients, Harmonic-Mean Inequality, and Ball-Body Monotonicity |
| `Berwald/FullRange` | 5 | Full-Range Continuous Berwald's Inequality (`-1 < p ≤ q`, `p, q ≠ 0`) |
| `Berwald/HarmonicMean` | 7 | One-Dimensional Harmonic-Mean Inequality for Antitone Profiles |
| `Berwald/Inequality` | 13 | Continuous Berwald's Inequality and Radial Mean Bodies |
| `Covariogram` | 39 | The Covariogram Function of a Convex Body |
| `GaussianHeatFlow` | 34 | Gaussian Heat Semigroup, Heat Equation, and 1D Variational Inequalities |
| `GaussianSandwiched` | 22 | Gaussian-Sandwiched Log-Concave Functions and Unconditional Base Cases |
| `GaussianTruncationCovariance` | 7 | Directional Variance Bound for Log-Concave Gaussian Truncations |
| `HeatSupport` | 7 | Volume-Contraction Divergence Bounds and Heat-Flow Mean-Width Inequalities |
| `HessianBrascampLieb` | 28 | Potential Hessians, Inverse Hessian Carré du Champ, and the Brascamp–Lieb Inequality |
| `Isotropic` | 75 | Barycenters, Covariance Operators, Isotropic Position, and Regular Simplices |
| `LogConcaveApprox` | 11 | Smooth Strictly Convex Domains and Log-Concave Approximation Reduction |
| `LogConcaveDensity` | 53 | Centered and Isotropic Log-Concave Probability Densities |
| `LogConcaveIntegration` | 3 | Lovász–Vempala Randomized Log-Concave Integration and Confidence Amplification |
| `LogConcaveIsotropic` | 44 | Probabilistic Isotropy, Isotropic Constant Lower Bound, and Log-Concave Measures |
| `LogConcaveMarginals` | 29 | Log-Concave Marginals, 1D Anti-Concentration, Polar Ball-Body Integration, and Ball-Body Bounds |
| `LogConcavePillars` | 16 | Quadratic-Form Variance Bounds, Third-Moment Bound, KLS, Banach–Mazur, and Flatness |
| `MeanNorm` | 36 | Mean Norm, $MM^*$ Product, Spherical–Gaussian Identities, and Volume Bounds |
| `MilmanPajor` | 41 | Brunn's Intersection Concavity and the Milman–Pajor Inequality |
| `MinMeanPosition` | 19 | Minimal Mean-Width and Minimal Mean-Norm Positions, $1$-Symmetry, and the $MM^*$ Conjecture |
| `MomentMeasureEnergy` | 15 | Moment-Measure Energy Identity, Global Bound, and Explicit 1D Witness |
| `MomentMeasureGenerator` | 22 | Moment-Measure Weighted Generator, Integration by Parts, and Chen–Klartag PDE |
| `MomentMeasureMap` | 34 | Moment Measure Maps, Radial Cutoffs, and the Moment Stein Kernel |
| `OriginBound` | 27 | Origin Lower Bounds and Thin-Shell Concentration for Isotropic Log-Concave Densities |
| `PConcave` | 80 | Coordinate-Free Theory of $\alpha$-Concave Functions |
| `PoincareConcentration` | 10 | Isotropic Norm Concentration under Poincaré Inequalities and KLS Sharpness |
| `SimplexMMStar` | 6 | Banaszczyk–Litvak–Pajor–Szarek Simplex $MM^*$ Lower Bound |
| `SteinKernel` | 56 | Centered/Isotropic Measures, Stein Kernels, Third-Moment Tensors, and Thin-Shell Sharpness |
| `SudakovThinShell` | 23 | Sudakov's Thin-Shell Central Limit Theorem |

### Keith Ball's Convex Bodies $K_p(g)$

`PaperLib.Geometry.IsotropicConvex.BallBody` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/BallBody.lean) · 59 public theorems · 2 definitions · 1,396 lines

Coordinate-free theory of Keith Ball's bodies $K_p(g)$ for $g \colon E \to \mathbb{R}$ and $p > 0$, defined via `lintegral` (`ℝ≥0∞`) to eliminate Bochner totalization junk values on divergent rays ($g \equiv 1$, $\mathbf{1}_{\{0\} \times \mathbb{R}}$, $g \equiv 0$): $$ K_p(g) := \Bigl\{ x \in E \;\Big|\; \mathrm{ofReal}(g(0)) \le \int_{(0,\infty)}^- \mathrm{ofReal}\bigl(p t^{p-1} g(t x)\bigr)\,dt \Bigr\}. $$

**Main declarations**

- **Core API**: `Convex.ballBodyIntegral`, `Convex.ballBody`, `Convex.mem_ballBody_iff`, `Convex.ballBodyIntegral_smul`, `Convex.smul_mem_ballBody_iff`, `Convex.starConvex_ballBody`, `Convex.ballBody_comp_linearMap`, `Convex.image_ballBody_comp_linearEquiv`, `Convex.neg_mem_ballBody_iff`, Bochner bridges (`Convex.ballBodyIntegral_eq_ofReal_integral`, `Convex.toReal_ballBodyIntegral_eq_integral`).
- **Radial formulas**: `Convex.radialFun_ballBody_eq_toReal`, `Convex.radialFun_ballBody_rpow_eq_toReal`, `Convex.radialFun_ballBody_eq_integral`, `Convex.radialFun_ballBody_rpow`, `Convex.smul_mem_ballBody_iff_le_radialFun`, `Convex.mem_ballBody_iff_one_le_radialFun`, `Convex.radialFun_ballBody_neg`.
- **Convexity**: `Convex.min_ballBodyIntegral_le_of_logConcave`, `Convex.convex_ballBody`.
- **Topology & body classes**: `Convex.zero_mem_interior_ballBody`, `Convex.isBounded_ballBody_of_isBounded_support`, `Convex.isClosed_ballBody_of_continuous_isBounded_support`, `Convex.isCompact_ballBody_of_continuous_isBounded_support`, `Convex.isStarBody_ballBody_of_continuous_isBounded_support`, `Convex.isCenteredSymmetricConvexBody_ballBody_of_continuous_isBounded_support`, and compact support corollaries `*_of_hasCompactSupport`.
- **Polar moments**: `Convex.measurable_ballBodyIntegral`, `Convex.measurableSet_ballBody`, `Convex.lintegral_ballBody_of_homogeneous`, `Convex.measure_ballBody_finrank`, `Convex.measureReal_ballBody_finrank`, `Convex.volume_ballBody_finrank`, `Convex.volume_real_ballBody_finrank`, `Convex.lintegral_ballBody_abs_inner_rpow`, `Convex.integrableOn_ballBody_abs_inner_rpow_iff`, `Convex.integral_ballBody_abs_inner_rpow`, `Convex.integral_ballBody_sq_inner`.
- **Witnesses**: `Convex.ballBody_indicator_Icc_neg_one_one`, `Convex.ballBody_one_const_one`, `Convex.not_isBounded_ballBody_one_const_one`, `Convex.not_isCompact_ballBody_one_const_one`, `Convex.ballBody_one_const_zero`, `Convex.volume_ballBody_one_const_zero`.

**Literature-linked results**

- *theorem, exact match* — Keith Ball's convex bodies K_p(g), ray integrals, monotonicity, homogeneity, and convexity properties. (59 declarations; Ball 1988; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Ball 1988](https://doi.org/10.4064/sm-88-1-69-84), *Logarithmically concave functions and sections of convex sets in R^n*


### Real Binomial Coefficients, Harmonic-Mean Inequality, and Ball-Body Monotonicity

`PaperLib.Geometry.IsotropicConvex.Berwald.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/Berwald/Basic.lean) · 31 public theorems · 2 definitions · 1,382 lines

Flags: 1 formalization caveat

This module develops three foundational components of convex-geometric analysis under standard Lean axioms (upon which `PaperLib.Geometry.IsotropicConvex.Berwald.Inequality` and `PaperLib.Geometry.IsotropicConvex.Berwald.FullRange` build continuous Berwald's inequality):

- **Real binomial extension (`Convex.realBinom`)**: $\binom{n + p}{n}$ defined via `Ring.choose ((n : ℝ) + p) n`, with product, Gamma, and Beta representations, positivity and monotonicity for $p > -1$, the asymptotic $\binom{n + q}{n}^{1/q} \to 1$ as $q \to \infty$, exact cone-moment integrals on $(0, 1)$ and $(0, m)$, and Zhang-type identities.
- **One-dimensional harmonic-mean integral inequality (`Convex.negPowerMean_lintegral_Ioi_le`, `Convex.negPowerMean_integral_Ioi_le`)**: the Borell--Brascamp--Lieb / BGVV 1D inequality for weighted negative power means $M_{-\gamma}^{(\lambda)}(r, s) = (\lambda r^{-\gamma} + (1 - \lambda) s^{-\gamma})^{-1/\gamma}$ ($\gamma > 0$), proved via quantile transport and 1D monotone change of variables without requiring log-concavity or measurability of the target function.
- **Ball-body $L_{-1/p}$-concavity and moment monotonicity**: sharp $L_{-1/p}$-concavity of Keith Ball's ray integral $x \mapsto I_p(g, x)$ for log-concave $g$, normalized exponential crossing moment monotonicity on $(0, \infty)$, and Gamma-normalized inclusion monotonicity $\Gamma(q + 1)^{-1/q} K_q(g) \subseteq \Gamma(p + 1)^{-1/p} K_p(g)$.

**Main declarations**

- **Part 1 (Real binomial coefficients)**: `Convex.realBinom`, `Convex.realBinom_eq_prod_div_factorial`, `Convex.realBinom_eq_gamma_div`, `Convex.realBinom_pos`, `Convex.tendsto_realBinom_rpow_inv_atTop`, `Convex.realBinom_mul_integral_cone`, `Convex.realBinom_mul_integral_Ioi_cone`, `Convex.realBinom_mul_integral_dual_cone`.
- **Part 2 (1D harmonic-mean integral inequality)**: `Convex.negPowerMean`, `Convex.negPowerMean_lintegral_Ioi_le`, `Convex.negPowerMean_integral_Ioi_le`.
- **Part 3 (Ball-body monotonicity for log-concave functions)**: `Convex.ballBodyIntegral_negPowerMean_le_of_logConcave`, `Convex.rpow_inv_gamma_integral_Ioi_le_of_logConcave`, `Convex.ballBodyIntegral_rpow_inv_gamma_le_of_logConcave`, `Convex.ballBody_norm_subset_of_logConcave`.

**Literature-linked results**

- *theorem, close match* — Real binomial extension (n + p choose n) and positivity/recurrence identities for Berwald's inequality. (21 declarations; Berwald 1947; Gardner & Zhang 1998; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, close match* — Negative power-mean inequality for log-concave ray integrals and ball-body monotonicity. (10 declarations; Berwald 1947; Borell 1975; Gardner & Zhang 1998; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Berwald 1947](https://doi.org/10.1007/bf02404692), *Verallgemeinerung eines Mittelwertsatzes von J. Favard für Positive Konkave Funktionen*; [Gardner & Zhang 1998](https://doi.org/10.1353/ajm.1998.0021), *Affine inequalities and radial mean bodies*; [Borell 1975](https://doi.org/10.1007/bf02018814), *Convex set functions in d-space*


### Full-Range Continuous Berwald's Inequality (`-1 < p ≤ q`, `p, q ≠ 0`)

`PaperLib.Geometry.IsotropicConvex.Berwald.FullRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/Berwald/FullRange.lean) · 5 public theorems · 0 definitions · 1,464 lines

This module extends `PaperLib.Geometry.IsotropicConvex.Berwald.Inequality` from the positive exponent range $0 < p \le q$ to the full Berwald range $p, q \in (-1, 0) \cup (0, \infty)$ with $p \le q$:

- **Automatic interior strict positivity**: if $f$ is nonnegative and concave on a convex set $K \subseteq E$ and $f(x_0) > 0$ at some $x_0 \in K$, then $f(x) > 0$ at every $x \in \mathrm{int}(K)$ (`Convex.pos_on_interior_of_concaveOn_nonneg`).
- **Power-tail superlevel lower bound**: passing $M \to M_0^-$ in Brunn's superlevel concavity yields $\psi(t) = \mu_{\mathbb{R}}(\{x \in K \mid t \le f(x)\}) / \mu_{\mathbb{R}}(K) \ge (1 - t / M_0)^n$ on $(0, M_0)$, whence $0 \le 1 - \psi(t) \le (n / M_0) t$ near $t = 0$.
- **Negative-exponent integrability and layer-cake identity**: for $-1 < p < 0$, $x \mapsto f(x)^p$ is integrable on $K$ (`Convex.integrableOn_rpow_and_layercake_of_neg`) and \[ \frac{1}{\mu(K)} \int_K f(x)^p\,\mathrm{d}\mu(x) = \int_{(0, \infty)} (-p)\,t^{p - 1}\,(1 - \psi(t))\,\mathrm{d}t. \]
- **Negative-exponent cone normalization**: for $m > 0$, $n \ge 1$, and $-1 < p < 0$, \[ \binom{n + p}{n} \int_{(0, \infty)} (-p)\,t^{p - 1}\, \bigl(1 - \mathbf{1}_{[0, m]}(t)(1 - t / m)^n\bigr)\,\mathrm{d}t = m^p. \]
- **Full-range Continuous Berwald's inequality** (`Convex.berwald_integral_rpow_le_of_neg_one_lt` and `Convex.berwald_integral_rpow_le_of_neg_one_lt_of_isAddHaarMeasure`): for every compact convex body $K \subseteq E$ with $0 < \mu_{\mathbb{R}}(K)$, nonnegative concave $f$ on $K$, and $-1 < p \le q$ with $p \ne 0$ and $q \ne 0$, \[ \Bigl(\binom{n + q}{n}\,\mu(K)^{-1} \int_K f(x)^q\,\mathrm{d}\mu(x)\Bigr)^{1/q} \le \Bigl(\binom{n + p}{n}\,\mu(K)^{-1} \int_K f(x)^p\,\mathrm{d}\mu(x)\Bigr)^{1/p}. \]

**Public declarations** (extracted from source; the module docstring lists none)

`pos_on_interior_of_concaveOn_nonneg`, `integrableOn_rpow_and_layercake_of_neg`, `realBinom_mul_integral_neg_cone`, `berwald_integral_rpow_le_of_neg_one_lt`, `berwald_integral_rpow_le_of_neg_one_lt_of_isAddHaarMeasure`

**Literature-linked results**

- *theorem, exact match* — Full-range continuous Berwald's inequality for nonnegative concave functions on convex bodies across negative and positive exponents. (5 declarations; Berwald 1947; Gardner & Zhang 1998; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Berwald 1947](https://doi.org/10.1007/bf02404692), *Verallgemeinerung eines Mittelwertsatzes von J. Favard für Positive Konkave Funktionen*; [Gardner & Zhang 1998](https://doi.org/10.1353/ajm.1998.0021), *Affine inequalities and radial mean bodies*


### One-Dimensional Harmonic-Mean Inequality for Antitone Profiles

`PaperLib.Geometry.IsotropicConvex.Berwald.HarmonicMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/Berwald/HarmonicMean.lean) · 7 public theorems · 0 definitions · 1,310 lines

This module extends `Convex.negPowerMean_lintegral_Ioi_le` (from `PaperLib.Geometry.IsotropicConvex.Berwald.Basic`, where log-concavity was assumed) to general nonnegative antitone functions $h_1, h_2$ (and finite convex families $\{h_i\}_{i \in s}$) on $(0, \infty)$ and an arbitrary nonnegative target function $h_3$ (`Convex.negPowerMean_lintegral_Ioi_le_of_antitone`, `Convex.negPowerMean_integral_Ioi_le_of_antitone`, `Convex.negPowerMean_finset_lintegral_Ioi_le_of_antitone`), together with the power-substitution bridge `Convex.ballBodyIntegral_eq_lintegral_rpow_inv` and ray-mixing inequalities `Convex.ballBodyIntegral_negPowerMean_le_of_antitone` and `Convex.ballBodyIntegral_negPowerMean_finset_le_of_antitone`.

**Main declarations**

- `Convex.negPowerMean_lintegral_Ioi_le_of_antitone`: $\mathbb{R}_{\ge 0}^\infty$ harmonic-mean integral inequality for antitone $h_1, h_2$ on $(0, \infty)$.
- `Convex.negPowerMean_integral_Ioi_le_of_antitone`: Bochner integral form for integrable $h_1, h_2, h_3$.
- `Convex.negPowerMean_finset_lintegral_Ioi_le_of_antitone` and `Convex.negPowerMean_finset_rpow_lintegral_Ioi_le_of_antitone`: finite-family $\mathbb{R}_{\ge 0}^\infty$ harmonic-mean integral inequalities (uniform lower bound and sharp negative-power-mean bound) for antitone $\{h_i\}_{i \in s}$ on $(0, \infty)$.
- `Convex.ballBodyIntegral_eq_lintegral_rpow_inv`: $p$-th power change of variables $I_p(g, x) = \int_{(0, \infty)}^- \mathrm{ofReal}(g(r^{1/p} x))\,\mathrm{d}r$.
- `Convex.ballBodyIntegral_negPowerMean_le_of_antitone` and `Convex.ballBodyIntegral_negPowerMean_finset_le_of_antitone`: $L_{-1/p}$-mean inequalities for Keith Ball ray integrals of antitone ray profiles.

**Literature-linked results**

- *theorem, close match* — Harmonic-mean inequalities for antitone profiles on (0, ∞) and finite convex families of Ball-body integrals. (7 declarations; Berwald 1947; Ball 1988; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Berwald 1947](https://doi.org/10.1007/bf02404692), *Verallgemeinerung eines Mittelwertsatzes von J. Favard für Positive Konkave Funktionen*; [Ball 1988](https://doi.org/10.4064/sm-88-1-69-84), *Logarithmically concave functions and sections of convex sets in R^n*


### Continuous Berwald's Inequality and Radial Mean Bodies

`PaperLib.Geometry.IsotropicConvex.Berwald.Inequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/Berwald/Inequality.lean) · 13 public theorems · 0 definitions · 1,346 lines

This module builds directly on `PaperLib.Geometry.IsotropicConvex.Berwald.Basic` to prove:

- **Brunn's superlevel concavity** (`Convex.isAlphaConcaveOn_volumeReal_superlevel_of_concaveOn` and `Convex.isAlphaConcaveOn_measureReal_superlevel_of_concaveOn`): for a compact convex body $K \subseteq E$ and concave $f \colon K \to \mathbb{R}$, $t \mapsto \mu_{\mathbb{R}}(\{x \in K \mid t \le f(x)\})$ is $(1/\dim E)$-concave on $[0, M]$ whenever $M \le f(x_0)$ on $K$.
- **One-dimensional Berwald inequality** (`Convex.one_dim_berwald_pos`): for any $(1/n)$-concave measurable function $\psi$ on $[0, M]$ with $\psi(0) > 0$ and $0 < p \le q$, \[ \Bigl(\binom{n + q}{n} \frac{1}{\psi(0)} \int_{(0, M]} q t^{q - 1} \psi(t)\,\mathrm{d}t\Bigr)^{1/q} \le \Bigl(\binom{n + p}{n} \frac{1}{\psi(0)} \int_{(0, M]} p t^{p - 1} \psi(t)\,\mathrm{d}t\Bigr)^{1/p}. \]
- **Continuous Berwald's inequality** (`Convex.berwald_integral_rpow_le`, `Convex.berwald_integral_rpow_le_one`, `Convex.berwald_apply_le_integral_rpow_of_mem_interior`, `Convex.berwald_apply_le_integral_rpow_of_continuousOn`, and the general additive Haar measure form `Convex.berwald_integral_rpow_le_of_isAddHaarMeasure`): for a full-dimensional compact convex body $K \subseteq E$ ($0 < \mu(K)$), a nonnegative concave function $f$ on $K$, and $0 < p \le q$, \[ \Bigl(\binom{n + q}{n}\,\mu(K)^{-1} \int_K f(x)^q\,\mathrm{d}\mu(x)\Bigr)^{1/q} \le \Bigl(\binom{n + p}{n}\,\mu(K)^{-1} \int_K f(x)^p\,\mathrm{d}\mu(x)\Bigr)^{1/p}, \] together with the $p = 1$ specialization and the $q \to \infty$ supremum limit.
- **Gardner--Zhang and $(1/k)$-concave Ball-body inclusions** (`Convex.ballBodyIntegral_realBinom_le_of_isAlphaConcave`, `Convex.ballBody_realBinom_subset_of_isAlphaConcave`, and `Convex.ballBody_covariogram_subset`): for $0 < p \le q$ and a compact convex body $K$ with positive volume, \[ \binom{n + q}{n}^{1/q} K_q(g_K) \subseteq \binom{n + p}{n}^{1/p} K_p(g_K). \]

**Public declarations** (extracted from source; the module docstring lists none)

`isAlphaConcaveOn_volumeReal_superlevel_of_concaveOn`, `isAlphaConcaveOn_measureReal_superlevel_of_concaveOn`, `measurable_measureReal_superlevel`, `one_dim_berwald_pos`, `setIntegral_rpow_eq_integral_Ioc_superlevel`, `berwald_integral_rpow_le`, `berwald_integral_rpow_le_one`, `berwald_apply_le_integral_rpow_of_mem_interior`, `berwald_apply_le_integral_rpow_of_continuousOn`, `berwald_integral_rpow_le_of_isAddHaarMeasure`, `ballBodyIntegral_realBinom_le_of_isAlphaConcave`, `ballBody_realBinom_subset_of_isAlphaConcave`, `ballBody_covariogram_subset`

**Literature-linked results**

- *theorem, close match* — Brunn-Minkowski (1/n)-concavity of superlevel-set volumes for nonnegative concave functions on convex bodies. (4 declarations; Gardner 2002; Schneider 2014; Borell 1975)
- *theorem, exact match* — Continuous Berwald's inequality comparing normalized p-th and q-th integral means of nonnegative concave functions on convex bodies. (9 declarations; Berwald 1947; Gardner & Zhang 1998; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Gardner 2002](https://doi.org/10.1090/s0273-0979-02-00941-2), *The Brunn-Minkowski inequality*; [Borell 1975](https://doi.org/10.1007/bf02018814), *Convex set functions in d-space*; [Berwald 1947](https://doi.org/10.1007/bf02404692), *Verallgemeinerung eines Mittelwertsatzes von J. Favard für Positive Konkave Funktionen*; [Gardner & Zhang 1998](https://doi.org/10.1353/ajm.1998.0021), *Affine inequalities and radial mean bodies*


### The Covariogram Function of a Convex Body

`PaperLib.Geometry.IsotropicConvex.Covariogram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/Covariogram.lean) · 39 public theorems · 2 definitions · 1,126 lines

Coordinate-free theory of the covariogram $g_K(x) = \mathrm{vol}(K \cap (x + K))$ for sets in additive measure spaces and convex bodies in finite-dimensional real inner product spaces: basic algebraic/measure API, `L²`-translation continuity, difference-body support and `tsupport`, total mass $\int_E g_K = |K|^2$, Brunn–Minkowski $(1/n)$-concavity, bilinear and quadratic second-moment (inertia) identities, Rogers–Shephard / Soltan simplex characterizations, and concrete positive and negative witnesses.

**Main declarations**

- `Convex.covariogram`, `Convex.covariogram_def`, `Convex.covariogram_nonneg`, `Convex.covariogram_zero`, `Convex.covariogram_empty`, `Convex.covariogram_mono`, `Convex.covariogram_le_zero`, `Convex.covariogram_eq_zero_of_notMem_sub`, `Convex.support_covariogram_subset_sub`, `Convex.sSup_range_covariogram`, `Convex.iSup_covariogram`, `Convex.covariogram_neg`, `Convex.covariogram_even`, `Convex.covariogram_vadd`, `Convex.covariogram_neg_set`, `Convex.covariogram_eq_integral_indicator`, `Convex.covariogram_image_linearEquiv`, `Convex.covariogram_smul`.
- `Convex.isCenteredSymmetricConvexBody_sub_self`, `Convex.exists_homothet_subset_inter_vadd`, `Convex.continuous_covariogram`, `Convex.integrable_covariogram`, `Convex.integral_covariogram`, `Convex.volume_real_mul_one_sub_gauge_pow_le_covariogram`, `Convex.support_covariogram_eq_interior_sub`, `Convex.tsupport_covariogram_eq_sub`.
- `Convex.concaveOn_covariogram_rpow`.
- `Convex.integrable_inner_mul_inner_mul_covariogram`, `Convex.integrable_inner_sq_mul_covariogram`, `Convex.integral_inner_mul_inner_mul_covariogram`, `Convex.integral_inner_mul_inner_mul_covariogram_of_centered`, `Convex.integral_inner_sq_mul_covariogram`, `Convex.integral_inner_sq_mul_covariogram_of_volume_eq_one`.
- `Convex.covariogram_fullSimplex`, `Convex.isSimplex_iff_covariogram_eq`, `Convex.isSimplex_iff_superlevel_covariogram`.
- `Convex.covariogram_Icc`, `Convex.covariogram_Icc_zero_one`, `Convex.Icc_zero_one_superlevel_covariogram`, `Convex.unitSquare_covariogram_ne_simplex_formula`.

**Literature-linked results**

- *theorem, exact match* — Covariogram of a convex body, difference-body support, total mass, Brunn-Minkowski concavity, second-moment identities, and Rogers-Shephard inequality. (39 declarations; Rogers & Shephard 1957; Rogers & Shephard 1958; Averkov & Bianchi 2009; Gardner 2006)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Gardner 2006](https://doi.org/10.1017/cbo9781107341029), *Geometric Tomography*; [Rogers & Shephard 1957](https://doi.org/10.1007/bf01899997), *The difference body of a convex body*; [Rogers & Shephard 1958](https://doi.org/10.1112/jlms/s1-33.3.270), *Convex Bodies Associated with a Given Convex Body*; [Averkov & Bianchi 2009](https://doi.org/10.4171/jems/179), *Confirmation of Matheron's conjecture on the covariogram of a planar convex body*


### Gaussian Heat Semigroup, Heat Equation, and 1D Variational Inequalities

`PaperLib.Geometry.IsotropicConvex.GaussianHeatFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/GaussianHeatFlow.lean) · 34 public theorems · 4 definitions · 1,477 lines

Flags: 1 formalization caveat

Coordinate-free (under standard Lean axioms) theory of the Gaussian heat semigroup $(P_s f)(x) = \int_E f(x + \sqrt{s}\,y)\,\mathrm{d}\gamma(y)$ on finite-dimensional real inner product spaces $E$, together with its 1D Gaussian-density and variational-inequality theory: algebraic API, affine/quadratic moments, 1D `gaussianReal`/`gaussianPDFReal` bridges, short-time continuity at $s = 0^+$, multivariate gradient/Laplacian heat equation and compact set-integral differentiation under linear growth, and 1D piecewise-$C^2$ discounted variational inequalities.

**Main declarations**

- **Semigroup & moments (`ProbabilityTheory`)**: `gaussianHeatSemigroup`, `_def`, `_of_nonpos`, `_zero`, `_const`, `_smul`, `_neg`, `_add`, `_mono`, `_const_add_inner`, `_norm_sq`.
- **1D bridges & continuity (`ProbabilityTheory`)**: `gaussianHeatSemigroup_const_mul`, `_eq_integral_standard`, `_eq_integral_add`, `_eq_integral_gaussianReal`, `_of_pos`, `_id`, `_sq`, `_mul_sq`, `integrable_gaussianReal_of_quad_bound`, `integrable_gaussianPDFReal_mul_of_quad_bound`, `tendsto_gaussianHeatSemigroup_zero`, `continuous_gaussianHeatSemigroup`.
- **Multivariate heat equation (`ProbabilityTheory`)**: `gaussianHeatSemigroup_eq_integral_mul_exp`, `hasGradientAt_gaussianHeatSemigroup`, `contDiff_one_gradient_gaussianHeatSemigroup`, `hasDerivAt_gaussianHeatSemigroup_time`, `hasDerivAt_setIntegral_gaussianHeatSemigroup`.
- **1D PDE & variational inequalities (`ProbabilityTheory`)**: `hasDerivAt_gaussianPDFReal_space`, `hasDerivAt_gaussianPDFReal_space_deriv`, `hasDerivAt_gaussianPDFReal_time`, `hasDerivAt_gaussianHeatSemigroup`, `deriv_gaussianHeatSemigroup_ge_of_variational_ineq`, `discounted_gaussianHeatSemigroup_sub_ge`, `discounted_gaussianHeatSemigroup_sub_ge_quad`.

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Karatzas & Shreve 1984](https://doi.org/10.1137/0322054), *Connections between Optimal Stopping and Singular Stochastic Control I. Monotone Follower Problems*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Gaussian-Sandwiched Log-Concave Functions and Unconditional Base Cases

`PaperLib.Geometry.IsotropicConvex.GaussianSandwiched` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/GaussianSandwiched.lean) · 22 public theorems · 4 definitions · 1,041 lines

This module develops the analytical properties, unconditional low-dimensional and zero-radius quadrature algorithms, and hypothesis-sharpness counterexample for positive log-concave functions uniformly sandwiched around the standard Gaussian density on finite-dimensional real inner product spaces, all proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.IsGaussianSandwichedLogConcave`, `MeasureTheory.isGaussianSandwichedLogConcave_def`, `MeasureTheory.isGaussianSandwichedLogConcave_iff`, `MeasureTheory.IsGaussianSandwichedLogConcave.pos`, `MeasureTheory.IsGaussianSandwichedLogConcave.nonneg`, `MeasureTheory.IsGaussianSandwichedLogConcave.concaveOn_log`, `MeasureTheory.IsGaussianSandwichedLogConcave.abs_log_add_norm_sq_div_two_le`, `MeasureTheory.IsGaussianSandwichedLogConcave.nonneg_radius`, `MeasureTheory.IsGaussianSandwichedLogConcave.exp_neg_le`, `MeasureTheory.IsGaussianSandwichedLogConcave.le_exp`, `MeasureTheory.IsGaussianSandwichedLogConcave.mono`, `MeasureTheory.IsGaussianSandwichedLogConcave.comp_linearIsometryEquiv`, `MeasureTheory.IsGaussianSandwichedLogConcave.continuous_log`, `MeasureTheory.IsGaussianSandwichedLogConcave.continuous`, `MeasureTheory.IsGaussianSandwichedLogConcave.integrable`, `MeasureTheory.IsGaussianSandwichedLogConcave.integral_ge`, `MeasureTheory.IsGaussianSandwichedLogConcave.integral_le`, `MeasureTheory.IsGaussianSandwichedLogConcave.integral_pos`, `MeasureTheory.isGaussianSandwichedLogConcave_zero_stdGaussian`.
- `MeasureTheory.lovasz_vempala_logConcave_integration_zero`, `MeasureTheory.lovasz_vempala_logConcave_integration_radius_zero`, `MeasureTheory.lovasz_vempala_logConcave_integration_dim_one`.
- `MeasureTheory.not_exists_logConcave_integration_without_gaussianEnvelope`.

**Literature-linked results**

- *theorem, close match* — Positive log-concave functions uniformly sandwiched around the standard Gaussian density, basic properties, and quadrature bounds. (22 declarations; Lovász & Vempala 2007; Applegate & Kannan 1991; Frieze & Kannan 1999)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Lovász & Vempala 2007](https://doi.org/10.1002/rsa.20135), *The geometry of logconcave functions and sampling algorithms*; [Applegate & Kannan 1991](https://doi.org/10.1145/103418.103439), *Sampling and integration of near log-concave functions*; [Frieze & Kannan 1999](https://doi.org/10.1214/aoap/1029962595), *Log-Sobolev inequalities and sampling from log-concave distributions*


### Directional Variance Bound for Log-Concave Gaussian Truncations

`PaperLib.Geometry.IsotropicConvex.GaussianTruncationCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/GaussianTruncationCovariance.lean) · 7 public theorems · 0 definitions · 949 lines

Coordinate-free formalization of Kanter and Proppe (1977), Corollary 2.1: conditioning a standard or multivariate Gaussian measure on a measurable convex set `K` of positive measure does not increase the directional variance along any vector `u`.

**Main declarations**

- **One-dimensional log-concave Gaussian perturbations (`MeasureTheory`)**: `MeasureTheory.variance_le_one_of_logConcave_mul_gaussianReal`, `MeasureTheory.variance_le_of_logConcave_mul_gaussianReal`.
- **Multidimensional Gaussian truncations (`ProbabilityTheory`)**: `ProbabilityTheory.variance_inner_le_of_convex_stdGaussian`, `ProbabilityTheory.variance_inner_le_of_isOpen_convex_stdGaussian`, `ProbabilityTheory.variance_dual_le_of_convex_stdGaussian`, `ProbabilityTheory.variance_inner_le_of_convex_multivariateGaussian_of_posSemidef`, `ProbabilityTheory.variance_inner_le_of_convex_multivariateGaussian`.

**Literature-linked results**

- *theorem, exact match* — Conditioning a standard or multivariate Gaussian measure on a measurable convex set of positive measure does not increase directional variance. (7 declarations; Kanter & Proppe 1977; Brascamp & Lieb 1976)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure theory. Vol. I, II*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Kanter & Proppe 1977](https://doi.org/10.1016/0047-259x(77)90032-x), *Reduction of variance for Gaussian densities via restriction to convex sets*; [Brascamp & Lieb 1976](https://doi.org/10.1016/0022-1236(76)90004-5), *On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation*


### Volume-Contraction Divergence Bounds and Heat-Flow Mean-Width Inequalities

`PaperLib.Geometry.IsotropicConvex.HeatSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/HeatSupport.lean) · 7 public theorems · 0 definitions · 953 lines

Coordinate-free theory connecting the Gaussian heat semigroup (`GaussianHeatFlow`) to convex bodies: Hahn–Banach dual characterization of convex body membership, inclusion of the heat-smoothed support function gradient $\nabla (P_s h_K)(x) \in K$, an unconditional Jacobian volume-contraction bound on the integrated divergence of $C^1$ self-maps of compact convex sets, and Bizeul's heat-flow Gaussian mean-width inequality comparing the Gaussian mean width of a convex body to its average support function over the body.

**Main declarations**

- **Support-function smoothing (`ConvexBody`)**: `ConvexBody.mem_iff_forall_inner_le_innerSupportFun`, `ConvexBody.gradient_gaussianHeatSemigroup_innerSupportFun_mem`.
- **Volume-contraction divergence bound (`Convex`)**: `Convex.integral_trace_fderiv_le_of_mapsTo`.
- **Gaussian mean-width inequality (`ConvexBody`)**: `ConvexBody.sq_integral_innerSupportFun_stdGaussian_le`, `ConvexBody.sq_integral_innerSupportFun_stdGaussian_le_sub_barycenter`.
- **One-dimensional evaluations (`ConvexBody`)**: `ConvexBody.integral_innerSupportFun_closedBall_zero_one_real_stdGaussian`, `ConvexBody.average_innerSupportFun_closedBall_zero_one_real`.

**Literature-linked results**

- *theorem, close match* — Hahn-Banach support-function characterization, heat-smoothed support gradient inclusion, divergence volume-contraction, and Gaussian mean-width bounds. (7 declarations; Schneider 2014; Artstein-Avidan, Giannopoulos & Milman 2015; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*


### Potential Hessians, Inverse Hessian Carré du Champ, and the Brascamp–Lieb Inequality

`PaperLib.Geometry.IsotropicConvex.HessianBrascampLieb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/HessianBrascampLieb.lean) · 28 public theorems · 6 definitions · 1,323 lines

Flags: 1 formalization caveat

Coordinate-free, 100% theory (under standard Lean axioms) of potential Hessians $\nabla^2 \psi(y)$, inverse potential Hessians $(\nabla^2 \psi(y))^{-1}$, Boltzmann–Gibbs potential measures $\mathrm{d}\nu_\psi(y) = \mathrm{e}^{-\psi(y)}\,\mathrm{d}y$, the inverse-Hessian carré du champ $\Gamma_\psi(f, g)(y) = \langle (\nabla^2 \psi(y))^{-1} \nabla f(y), \nabla g(y)\rangle$, and the multidimensional Brascamp–Lieb variance inequality $\mathrm{Var}_{\nu_\psi}(f) \le \int_E \Gamma_\psi(f, f)\,\mathrm{d}\nu_\psi$ proved via the Bobkov–Ledoux Prékopa–Leindler functional method together with smooth cutoff extension in $L^2(\nu_\psi)$.

**Main declarations**

- `MeasureTheory.potentialHessian`, `MeasureTheory.potentialHessian_def`, `MeasureTheory.potentialHessian_apply`, `MeasureTheory.inner_potentialHessian_eq_fderiv_snd`, `MeasureTheory.potentialHessian_isSymmetric`, `MeasureTheory.injective_potentialHessian_of_pos`.
- `MeasureTheory.potentialHessianInv`, `MeasureTheory.potentialHessianInv_def`, `MeasureTheory.potentialHessian_comp_potentialHessianInv`, `MeasureTheory.potentialHessianInv_comp_potentialHessian`, `MeasureTheory.potentialHessianInv_isSymmetric`, `MeasureTheory.inner_potentialHessianInv_pos_of_pos`, `MeasureTheory.inner_potentialHessianInv_nonneg_of_pos`.
- `MeasureTheory.potentialMeasure`, `MeasureTheory.potentialMeasure_def`.
- `MeasureTheory.potentialCarreDuChamp`, `MeasureTheory.potentialCarreDuChamp_def`, `MeasureTheory.potentialCarreDuChamp_comm`, `MeasureTheory.potentialCarreDuChamp_self_nonneg`, `MeasureTheory.potentialCarreDuChamp_mul_self_le`.
- `MeasureTheory.variance_le_integral_potentialCarreDuChamp_of_hasCompactSupport`, `MeasureTheory.variance_le_integral_potentialCarreDuChamp`.
- `MeasureTheory.stdGaussianPotential1D`, `MeasureTheory.stdGaussianPotential1D_def`, `MeasureTheory.contDiff_stdGaussianPotential1D`, `MeasureTheory.inner_potentialHessian_stdGaussianPotential1D_pos`, `MeasureTheory.potentialMeasure_stdGaussianPotential1D`, `MeasureTheory.isProbabilityMeasure_potentialMeasure_stdGaussianPotential1D`, `MeasureTheory.potentialHessian_stdGaussianPotential1D`, `MeasureTheory.potentialCarreDuChamp_stdGaussianPotential1D_id`, `MeasureTheory.variance_id_eq_integral_potentialCarreDuChamp_stdGaussianPotential1D`, `MeasureTheory.potentialHessian_const`, `MeasureTheory.not_injective_potentialHessian_const`.

**Literature-linked results**

- *theorem, exact match* — Brascamp-Lieb variance inequality and Gaussian sharpness equality for strictly log-concave Boltzmann-Gibbs measures. (3 declarations; Brascamp & Lieb 1976; Bobkov & Ledoux 2000; Ledoux 2005)
- *theorem, close match* — Potential Hessians, inverse potential Hessians, inverse-Hessian carré du champ, and Boltzmann-Gibbs measures. (25 declarations; Brascamp & Lieb 1976; Bobkov & Ledoux 2000; Bakry & Émery 1985)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Brascamp & Lieb 1976](https://doi.org/10.1016/0022-1236(76)90004-5), *On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation*; [Bobkov & Ledoux 2000](https://doi.org/10.1007/pl00001645), *From Brunn-Minkowski to Brascamp-Lieb and to logarithmic Sobolev inequalities*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Barycenters, Covariance Operators, Isotropic Position, and Regular Simplices

`PaperLib.Geometry.IsotropicConvex.Isotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/Isotropic.lean) · 75 public theorems · 8 definitions · 1,457 lines

Flags: 2 formalization caveats · states conjecture(s)

Coordinate-free, choice-free theory of barycenters, covariance operators, isotropic constants $L_K$, isotropic position, regular simplices, and the (under standard Lean axioms) statement of Bourgain's slicing conjecture on finite-dimensional real inner product spaces $E$.

**Main declarations**

- **Barycenter**: `Convex.barycenter`, `Convex.barycenter_vadd`, `Convex.barycenter_image_linearEquiv`, `Convex.barycenter_eq_zero_of_neg_eq`.
- **Covariance operator**: `Convex.covarianceOp`, `Convex.covarianceOp_isSymmetric`, `Convex.inner_covarianceOp_self_nonneg`, `Convex.covarianceOp_det_nonneg`, `Convex.inner_covarianceOp_self_pos`, `Convex.covarianceOp_det_pos`, `Convex.covarianceOp_vadd`, `Convex.covarianceOp_image_linearEquiv`, `Convex.covarianceOp_eq_smul_id_iff`.
- **Isotropic constant & position**: `Convex.isotropicConstant`, `Convex.isotropicConstant_vadd`, `Convex.isotropicConstant_image_linearEquiv`, `Convex.isotropicConstant_image_affineEquiv`, `Convex.isotropicConstant_sq_of_forall_inner_sq_eq`, `Convex.IsIsotropic`, `Convex.isIsotropic_iff_covarianceOp`, `Convex.IsIsotropic.isotropicConstant_eq`, `Convex.exists_affineEquiv_isIsotropic`, `Convex.isLinearIsometry_of_isIsotropic_image`.
- **Simplices**: `Convex.barycenter_closedSimplex`, `Convex.covarianceOp_closedSimplex`, `Convex.IsRegularSimplex`, `Convex.isIsotropic_iff_isRegularSimplex_of_isSimplex`, `Convex.isRegularSimplex_of_isSimplex_of_isIsotropic`, `Convex.isIsotropic_of_isRegularSimplex`, `Convex.exists_isRegularSimplex_and_isIsotropic`.
- **Bourgain's slicing conjecture** ((under standard Lean axioms) `Prop`): `Convex.BourgainSlicingConjecture`, `Convex.SymmetricBourgainSlicingConjecture`, `Convex.bourgainSlicingConjecture_iff_isIsotropic`, `Convex.symmetricBourgainSlicingConjecture_of_bourgainSlicingConjecture`.
- **Witnesses**: `Convex.barycenter_Icc`, `Convex.covarianceOp_Icc`, `Convex.isotropicConstant_Icc`, `Convex.isIsotropic_Icc_neg_half_half`, `Convex.isRegularSimplex_Icc`, `Convex.not_isIsotropic_Icc_zero_one`, `Convex.not_isIsotropic_Icc_neg_one_one`, `Convex.not_isRegularSimplex_empty`, `Convex.not_isRegularSimplex_fullSimplex_two`.

**Literature-linked results**

- *conjecture, exact match* — Canonical statement of Bourgain's slicing conjecture (hyperplane conjecture): uniform dimension-free upper bound on the isotropic constant L_K of convex bodies. (1 declaration; Bourgain 1986; Bourgain 1991; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *conjecture, exact match* — Origin-symmetric restriction of Bourgain's slicing conjecture for centrally symmetric convex bodies. (1 declaration; Bourgain 1986; Milman & Pajor 2006; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, close match* — Coordinate-free barycenter of sets in finite-dimensional real inner product spaces and affine equivariance. (12 declarations; Milman & Pajor 2006; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Schneider 2014)
- *theorem, close match* — Regular simplices and their isotropic position properties. (15 declarations; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Schneider 2014)
- *theorem, exact match* — Equivalence theorems and unfolding lemmas for Bourgain's slicing conjecture and its symmetric restriction. (6 declarations; Bourgain 1986; Bourgain 1991; Milman & Pajor 2006; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, exact match* — Covariance operators, isotropic constants L_K, and isotropic position of convex bodies. (42 declarations; Milman & Pajor 2006; Bourgain 1986; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Bourgain 1986](https://doi.org/10.2307/2374532), *On High Dimensional Maximal Functions Associated to Convex Bodies*; [Bourgain 1991](https://doi.org/10.1007/bfb0089219), *On the distribution of polynomials on high dimensional convex sets*; [Milman & Pajor 2006](https://doi.org/10.1007/bfb0090049), *Isotropic position and inertia ellipsoids and zonoids of the unit ball of a normed n-dimensional space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Smooth Strictly Convex Domains and Log-Concave Approximation Reduction

`PaperLib.Geometry.IsotropicConvex.LogConcaveApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/LogConcaveApprox.lean) · 11 public theorems · 2 definitions · 928 lines

Coordinate-free, 100% theory (under standard Lean axioms) of smooth strictly convex bounded domains (`Convex.IsSmoothStrictlyConvexDomain`) and the Gaussian-convolution plus ball-truncation approximation reduction (`MeasureTheory.IsLogConcaveMeasure.variance_norm_sq_le_of_smooth_ball`) reducing thin-shell quadratic variance bounds for arbitrary centered log-concave probability measures on finite-dimensional real inner product spaces $E$ to centered measures with smooth log-concave densities $\mathrm{e}^{-V}$ restricted to Euclidean balls.

**Main declarations**

- **Smooth strictly convex bounded domains (`Convex`)**: `Convex.IsSmoothStrictlyConvexDomain`, `Convex.isSmoothStrictlyConvexDomain_def`, `Convex.isSmoothStrictlyConvexDomain_iff`, `Convex.IsSmoothStrictlyConvexDomain.isOpen`, `Convex.IsSmoothStrictlyConvexDomain.convex`, `Convex.IsSmoothStrictlyConvexDomain.nonempty`, `Convex.IsSmoothStrictlyConvexDomain.isBounded`, `Convex.IsSmoothStrictlyConvexDomain.isCompact_closure`, `Convex.isSmoothStrictlyConvexDomain_ball`, `Convex.not_isSmoothStrictlyConvexDomain_empty`, `Convex.not_isSmoothStrictlyConvexDomain_univ`.
- **Log-concave approximation reduction (`MeasureTheory`)**: `MeasureTheory.IsLogConcaveMeasure.variance_norm_sq_le_of_smooth_ball`.

**Literature-linked results**

- *theorem, close match* — Smooth strictly convex bounded domains and reduction of quadratic thin-shell variance bounds to smooth compactly supported log-concave densities. (11 declarations; Klartag 2007; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Schneider 2014)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Klartag 2007](https://doi.org/10.1007/s00222-006-0028-8), *A central limit theorem for convex sets*


### Centered and Isotropic Log-Concave Probability Densities

`PaperLib.Geometry.IsotropicConvex.LogConcaveDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/LogConcaveDensity.lean) · 53 public theorems · 3 definitions · 1,315 lines

Coordinate-free theory of centered, isotropic, and log-concave Lebesgue probability densities on finite-dimensional real inner product spaces `E`, including interior support regularity, Grünbaum's halfspace mass lower bound (`exp (-1)`), and supporting halfspaces bounded above by the origin value.

**Main declarations**

- **Density predicates and API**: `MeasureTheory.IsCenteredDensity`, `MeasureTheory.IsIsotropicDensity`, `MeasureTheory.IsLogConcaveDensity`, `MeasureTheory.IsIsotropicDensity.integral_norm_sq_mul_eq_finrank`, `MeasureTheory.IsIsotropicDensity.densitySecondMoment_eq_finrank`, `MeasureTheory.isIsotropicDensity_iff_euclidean`, `MeasureTheory.isLogConcaveDensity_iff_concaveOn_log`, `comp_linearIsometryEquiv`.
- **Interior support regularity**: `MeasureTheory.IsLogConcaveDensity.zero_mem_interior_support_of_isCentered`, `MeasureTheory.IsLogConcaveDensity.pos_at_zero_of_isCentered`, `MeasureTheory.IsLogConcaveDensity.continuousOn_interior_support`, `MeasureTheory.IsLogConcaveDensity.measurable_indicator_interior_support`, `MeasureTheory.IsLogConcaveDensity.logConcave_indicator_interior_support`, `MeasureTheory.IsLogConcaveDensity.indicator_interior_support_ae_eq`.
- **Grünbaum's inequality & halfspace separation**: `MeasureTheory.grunbaum_centered_logConcave`, `MeasureTheory.grunbaum_centered_logConcave_zero`, `MeasureTheory.grunbaum_centered_logConcave_lt`, `MeasureTheory.IsCenteredDensity.exists_halfspace_le_origin`, `MeasureTheory.IsIsotropicDensity.exists_halfspace_le_origin`, and positive/negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Grünbaum's exp(-1) halfspace mass lower bound for centered log-concave probability densities. (5 declarations; Grünbaum 1960; Lovász & Vempala 2007; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, close match* — Centered, isotropic, and log-concave probability densities, support regularity, and origin-value bounds. (48 declarations; Borell 1974; Lovász & Vempala 2007; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Grünbaum 1960](https://doi.org/10.2140/pjm.1960.10.1257), *Partitions of mass-distributions and of convex bodies by hyperplanes*; [Lovász & Vempala 2007](https://doi.org/10.1002/rsa.20135), *The geometry of logconcave functions and sampling algorithms*; [Borell 1974](https://doi.org/10.1007/bf02384761), *Convex measures on locally convex spaces*


### Lovász–Vempala Randomized Log-Concave Integration and Confidence Amplification

`PaperLib.Geometry.IsotropicConvex.LogConcaveIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/LogConcaveIntegration.lean) · 3 public theorems · 10 definitions · 765 lines

This module proves the randomized polynomial-query integration theorem `MeasureTheory.lovasz_vempala_logConcave_integration` (Lovász and Vempala, *Random Structures & Algorithms* 30(3), 307–358, 2007, Theorem 1.1 and Section 5; building on Applegate and Kannan, *STOC '91*, 156–163, 1991, and Frieze and Kannan, *Ann. Appl. Probab.* 9(1), 14–26, 1999) for functions satisfying `MeasureTheory.IsGaussianSandwichedLogConcave` unconditionally under standard Lean axioms, together with its coordinate-free inner-product transfer (`MeasureTheory.exists_logConcave_integration`) and median-of-$(2r+1)$ confidence amplification (`MeasureTheory.exists_amplified_logConcave_integration`).

**Main declarations**

- `MeasureTheory.lovasz_vempala_logConcave_integration`: unconditional randomized polynomial-query integration on `EuclideanSpace ℝ (Fin m)` for all dimensions `m : ℕ`.
- `MeasureTheory.exists_logConcave_integration`: coordinate-free transfer to arbitrary finite-dimensional Borel real inner product spaces.
- `MeasureTheory.exists_amplified_logConcave_integration`: confidence-amplified randomized integration with arbitrary failure tolerance `0 < δ ≤ 1` via median-of-`(2r + 1)` boosting.

**Literature-linked results**

- *theorem, exact match* — Randomized polynomial-query integration of Gaussian-sandwiched log-concave functions and median confidence amplification. (3 declarations; Lovász & Vempala 2007; Applegate & Kannan 1991; Frieze & Kannan 1999)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2021](https://doi.org/10.1090/surv/261), *Asymptotic Geometric Analysis, Part II*; [Lovász & Vempala 2007](https://doi.org/10.1002/rsa.20135), *The geometry of logconcave functions and sampling algorithms*; [Applegate & Kannan 1991](https://doi.org/10.1145/103418.103439), *Sampling and integration of near log-concave functions*; [Frieze & Kannan 1999](https://doi.org/10.1214/aoap/1029962595), *Log-Sobolev inequalities and sampling from log-concave distributions*


### Probabilistic Isotropy, Isotropic Constant Lower Bound, and Log-Concave Measures

`PaperLib.Geometry.IsotropicConvex.LogConcaveIsotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/LogConcaveIsotropic.lean) · 44 public theorems · 4 definitions · 994 lines

Coordinate-free, (under standard Lean axioms) theory of probabilistic isotropic position (`Convex.IsProbIsotropic`), universal lower bounds on the isotropic constant $L_K$, squared Hilbert--Schmidt norms (`LinearMap.hsNormSq`), uniform convex-body measures (`Convex.uniformBodyMeasure`), and log-concave probability measures (`MeasureTheory.IsLogConcaveMeasure`) with Borell's exponential tail decay and finiteness of all polynomial moments on finite-dimensional real inner product spaces $E$.

**Main declarations**

- `Convex.IsProbIsotropic`, `Convex.isProbIsotropic_iff_forall_inner_sq`, `Convex.IsProbIsotropic.image_linearIsometryEquiv`, `Convex.isProbIsotropic_neg_iff`, `Convex.isProbIsotropic_smul_inv_isotropicConstant_of_isIsotropic`, `Convex.isIsotropic_smul_isotropicConstant_of_isProbIsotropic`, `Convex.exists_affineEquiv_isProbIsotropic`, `Convex.exists_affineEquiv_isProbIsotropic_of_convex`, `Convex.zero_mem_interior_of_barycenter_eq_zero`, `Convex.inv_four_sqrt_pi_exp_le_isotropicConstant`, `Convex.exists_pos_le_isotropicConstant`.
- `Convex.uniformBodyMeasure`, `Convex.isProbabilityMeasure_uniformBodyMeasure`, `Convex.integral_uniformBodyMeasure_eq`, `Convex.isLogConcaveMeasure_uniformBodyMeasure`.
- `LinearMap.hsNormSq`, `LinearMap.hsNormSq_eq_sum_sq_basis`, `LinearMap.hsNormSq_nonneg`, `LinearMap.hsNormSq_adjoint`, `LinearMap.hsNormSq_eq_zero_iff`, `LinearMap.hsNormSq_of_isSymmetric`, `LinearMap.trace_adjoint_comp_eq_sum_inner`.
- `MeasureTheory.IsLogConcaveMeasure`, `MeasureTheory.IsLogConcaveMeasure.exists_exp_decay_density`, `MeasureTheory.IsLogConcaveMeasure.integrable_norm_pow`, `MeasureTheory.IsLogConcaveMeasure.memLp_id_nat`, `MeasureTheory.IsLogConcaveMeasure.integrable_id`, `MeasureTheory.IsLogConcaveMeasure.map_affine`, `MeasureTheory.IsLogConcaveMeasure.map_linearEquiv`, `MeasureTheory.IsLogConcaveMeasure.map_add_left`, `MeasureTheory.isLogConcaveMeasure_uniform`, `MeasureTheory.isLogConcaveMeasure_stdGaussian`, `MeasureTheory.isLogConcaveMeasure_multivariateGaussian`, `MeasureTheory.not_isLogConcaveMeasure_dirac`.
- Witnesses: `Convex.isProbIsotropic_Icc_neg_sqrt_three_sqrt_three`, `Convex.not_isProbIsotropic_Icc_zero_one`, `Convex.not_isProbIsotropic_Icc_neg_one_one`.

**Literature-linked results**

- *theorem, exact match* — Log-concave probability measures and Borell's characterization and dimensional tail bounds. (14 declarations; Borell 1974; Borell 1975; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, close match* — Probabilistic isotropic position, Hilbert-Schmidt operator norms, uniform convex-body measures, and isotropic constant lower bounds. (30 declarations; Milman & Pajor 2006; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Borell 1974](https://doi.org/10.1007/bf02384761), *Convex measures on locally convex spaces*; [Borell 1975](https://doi.org/10.1007/bf02018814), *Convex set functions in d-space*; [Milman & Pajor 2006](https://doi.org/10.1007/bfb0090049), *Isotropic position and inertia ellipsoids and zonoids of the unit ball of a normed n-dimensional space*


### Log-Concave Marginals, 1D Anti-Concentration, Polar Ball-Body Integration, and Ball-Body Bounds

`PaperLib.Geometry.IsotropicConvex.LogConcaveMarginals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/LogConcaveMarginals.lean) · 29 public theorems · 1 definitions · 1,222 lines

Coordinate-free theory of linear projections of log-concave and isotropic probability measures, sharp one-dimensional supremum and anti-concentration bounds, polar ball-body integration of homogeneous functions (with exact Gaussian evaluation), and real-exponent ball-body comparison and volume bounds.

**Main declarations**

- **Projection heredity**: `PaperLib.EuclideanSpace.coordRestrict`, `PaperLib.EuclideanSpace.coordRestrict_apply`, `PaperLib.EuclideanSpace.surjective_coordRestrict`, `PaperLib.MeasureTheory.IsLogConcaveMeasure.map_surjective_linearMap`, `PaperLib.MeasureTheory.IsLogConcaveMeasure.map_orthogonalProjectionOnto`, `PaperLib.MeasureTheory.IsLogConcaveMeasure.map_inner`, `PaperLib.MeasureTheory.IsLogConcaveMeasure.map_restrict_coord`, `PaperLib.MeasureTheory.IsProbIsotropicMeasure.map_linearMap_of_isCoisometry`, `PaperLib.MeasureTheory.IsProbIsotropicMeasure.map_orthogonalProjectionOnto`, `PaperLib.MeasureTheory.IsProbIsotropicMeasure.map_inner_unit`, `PaperLib.MeasureTheory.IsProbIsotropicMeasure.map_restrict_coord`.
- **1D supremum & anti-concentration**: `PaperLib.MeasureTheory.isIsotropicDensity_real_le_one`, `PaperLib.MeasureTheory.IsProbIsotropicMeasure.antiConcentration_inner`, `PaperLib.MeasureTheory.antiConcentration_uniformBodyMeasure_sqrt_three`, `PaperLib.MeasureTheory.not_antiConcentration_dirac_zero`, `PaperLib.MeasureTheory.not_antiConcentration_uniformBodyMeasure_small_interval`.
- **Polar ball-body integration**: `PaperLib.Convex.ballBodyIntegral_lt_top_of_isLogConcaveDensity`, `PaperLib.Convex.integral_homogeneous_mul_density_eq_ballBody`, `PaperLib.Convex.radialFun_ballBody_isotropicGaussianPDF`, `PaperLib.Convex.ballBody_isotropicGaussianPDF_eq_closedBall`, `PaperLib.Convex.integral_homogeneous_stdGaussian_eq_sphere`.
- **Ball-body comparisons & Gaussian bounds**: `PaperLib.Convex.radialFun_ballBody_le_of_le_mul_origin`, `PaperLib.Convex.isBounded_ballBody_of_isLogConcaveDensity`, `PaperLib.Convex.smul_ballBody_subset_ballBody_of_le_mul_origin`, `PaperLib.Convex.volume_real_ballBody_ge_of_le_mul_origin`, `PaperLib.Convex.radialFun_ballBody_isotropicGaussianPDF_mono`, `PaperLib.Convex.ballBody_isotropicGaussianPDF_subset`, `PaperLib.Convex.inv_origin_le_volume_real_ballBody_isotropicGaussianPDF`, `PaperLib.Convex.origin_rpow_le_volume_real_ballBody_rpow_mul_radialFun_isotropicGaussianPDF`, `PaperLib.Convex.bgvvBounds_isotropicGaussianPDF`.

**Literature-linked results**

- *theorem, close match* — Stability of log-concave and probabilistically isotropic measures under surjective linear maps, linear coisometries, orthogonal projections, linear functionals, and coordinate restrictions. (10 declarations; Bobkov 1999; Lovász & Vempala 2007; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)
- *theorem, close match* — Sharp one-dimensional supremum bound (phi &lt;= 1), small-ball anti-concentration (mu{|x, theta - a| &lt; eps} &lt;= 2*eps) for marginals of isotropic log-concave measures, and boundary examples. (5 declarations; Ball 1986; Carbery & Wright 2001; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)
- *theorem, close match* — Polar ball-body integration of homogeneous functions, boundedness and real-exponent ball-body comparison and volume bounds, and Gaussian ball-body estimates. (14 declarations; Ball 1988; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Bobkov 1999](https://doi.org/10.1214/aop/1022874820), *Isoperimetric and Analytic Inequalities for Log-Concave Probability Measures*; [Lovász & Vempala 2007](https://doi.org/10.1002/rsa.20135), *The geometry of logconcave functions and sampling algorithms*; [Ball 1986](https://doi.org/10.1090/s0002-9939-1986-0840631-0), *Cube slicing in ℝⁿ*; [Carbery & Wright 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a1), *Distributional and L^q norm inequalities for polynomials over convex bodies in R^n*; [Ball 1988](https://doi.org/10.4064/sm-88-1-69-84), *Logarithmically concave functions and sections of convex sets in R^n*


### Quadratic-Form Variance Bounds, Third-Moment Bound, KLS, Banach–Mazur, and Flatness

`PaperLib.Geometry.IsotropicConvex.LogConcavePillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/LogConcavePillars.lean) · 16 public theorems · 7 definitions · 615 lines

Coordinate-free, proved under standard Lean axioms theory building on `PaperLib.Geometry.IsotropicConvex.SteinKernel` and `PaperLib.Geometry.IsotropicConvex.MeanNorm` for isotropic log-concave probability measures and convex bodies on finite-dimensional real inner product spaces:

1. **Quadratic-form variance bounds and universal third-moment bound**: under `MeasureTheory.HasAnisotropicThinShellBound E 8`, every probabilistically isotropic log-concave probability measure $\mu$ satisfies $\mathrm{Var}_\mu(\langle A X, X\rangle) \le 8\,\|A\|_{\mathrm{HS}}^2$ for symmetric positive semidefinite $A \succeq 0$ (`HasAnisotropicThinShellBound.variance_inner_self_le_of_posSemidef`), $\mathrm{Var}_\mu(\langle A X, X\rangle) \le 16\,\|A\|_{\mathrm{HS}}^2$ for arbitrary symmetric $A$ (`HasAnisotropicThinShellBound.variance_inner_self_le_of_isSymmetric`), and consequently $\kappa_n \le 4$ (`HasAnisotropicThinShellBound.thirdMomentParam_le_four`).
2. **Poincaré and Kannan–Lovász–Simonovits (KLS) constants**: `MeasureTheory.klsConstantSq` built directly on `MeasureTheory.Measure.poincareConstant`, the Gaussian evaluation `MeasureTheory.poincareConstant_stdGaussian`, and Klartag's Lichnerowicz–KLS bridge predicate `MeasureTheory.HasKlartagKLSFromKappa`.
3. **Affine Banach–Mazur distance and Khinchine flatness**: `ConvexBody.banachMazurDist` (with reflexivity `ConvexBody.banachMazurDist_self` and lower bound `ConvexBody.one_le_banachMazurDist`), `ConvexBody.latticeWidth`, `ConvexBody.flatnessConstant`, and the canonical (under standard Lean axioms) external-pillar interfaces `ConvexBody.HasBizeulKlartagBanachMazurBound` and `ConvexBody.HasBLPSFlatnessFromMMStar`, accompanied by unconditional 1D witnesses.

**Main declarations**

- `MeasureTheory.HasAnisotropicThinShellBound.variance_inner_self_le_of_posSemidef`, `MeasureTheory.HasAnisotropicThinShellBound.variance_inner_self_le_of_isSymmetric`, `MeasureTheory.HasAnisotropicThinShellBound.thirdMomentParam_le_four`.
- `MeasureTheory.poincareConstant_stdGaussian`, `MeasureTheory.klsConstantSq`, `MeasureTheory.le_klsConstantSq`, `MeasureTheory.HasKlartagKLSFromKappa`.
- `ConvexBody.banachMazurDist`, `ConvexBody.banachMazurDist_self`, `ConvexBody.one_le_banachMazurDist`, `ConvexBody.latticeWidth`, `ConvexBody.flatnessConstant`.
- `ConvexBody.HasBizeulKlartagBanachMazurBound`, `ConvexBody.HasBLPSFlatnessFromMMStar`.
- Witness: `ConvexBody.latticeWidth_Icc_finOne`.

**Literature-linked results**

- *theorem, close match* — Banach-Mazur distance, lattice width, flatness constant, and pillar interfaces linking MM* bounds to flatness. (8 declarations; Rudelson 2000; Banaszczyk, Litvak, Pajor & Szarek 1999; Banaszczyk 1993; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, close match* — Quadratic-form variance bounds, dimension-free third-moment bound, Gaussian Poincaré constant, and KLS constant definitions. (8 declarations; Kannan, Lovász & Simonovits 1995; Chen 2021; Klartag & Lehec 2022; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2021](https://doi.org/10.1090/surv/261), *Asymptotic Geometric Analysis, Part II*; [Rudelson 2000](https://doi.org/10.1023/a:1009842406728), *Distances Between Non-symmetric Convex Bodies and the MM*-estimate*; [Banaszczyk, Litvak, Pajor & Szarek 1999](https://doi.org/10.1287/moor.24.3.728), *The Flatness Theorem for Nonsymmetric Convex Bodies via the Local Theory of Banach Spaces*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*; [Kannan, Lovász & Simonovits 1995](https://doi.org/10.1007/bf02574061), *Isoperimetric problems for convex bodies and a localization lemma*; [Chen 2021](https://doi.org/10.1007/s00039-021-00558-4), *An Almost Constant Lower Bound of the Isoperimetric Coefficient in the KLS Conjecture*; [Klartag & Lehec 2022](https://doi.org/10.1007/s00039-022-00612-9), *Bourgain’s slicing problem and KLS isoperimetry up to polylog*


### Mean Norm, $MM^*$ Product, Spherical–Gaussian Identities, and Volume Bounds

`PaperLib.Geometry.IsotropicConvex.MeanNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/MeanNorm.lean) · 36 public theorems · 3 definitions · 796 lines

This module develops the mean norm $M(K)$, the scale- and polarity-invariant $MM^*$ product $\ell(K) = M(K) M^*(K)$, spherical–Gaussian radial-angular factorization (degrees $1$ and $3$) and Gaussian norm expectation bounds, the polar-coordinate Jensen lower bound $M(K) \ge r(K)^{-1}$ and universal lower bound $\ell(K) \ge 1$, and translation monotonicity of $M(K)$ and $\ell(K)$ for origin-symmetric convex bodies on finite-dimensional real inner product spaces.

**Main declarations**

- **Linear-equivalence adjoint and polarity**: `ConvexBody.adjointLinearEquiv`, `ConvexBody.adjointLinearEquiv_def`, `ConvexBody.adjointLinearEquiv_apply`, `ConvexBody.adjointLinearEquiv_symm`, `ConvexBody.det_adjointLinearEquiv`, `ConvexBody.zero_mem_interior_map_linearEquiv`, `ConvexBody.polarBody_map_linearEquiv`, `ConvexBody.innerSupportFun_map_linearEquiv`.
- **Mean norm and $MM^*$ product**: `ConvexBody.meanNorm`, `ConvexBody.meanNorm_def`, `ConvexBody.meanNorm_nonneg`, `ConvexBody.meanNorm_polarBody_eq_meanRadius`, `ConvexBody.meanRadius_polarBody_eq_meanNorm`, `ConvexBody.meanNorm_closedBall`, `ConvexBody.meanNorm_smul_of_pos`, `ConvexBody.meanNorm_antitone`, `ConvexBody.meanNorm_map_linearIsometryEquiv`, `ConvexBody.meanNorm_map_linearEquiv`, `ConvexBody.mmStarProduct`, `ConvexBody.mmStarProduct_def`, `ConvexBody.mmStarProduct_nonneg`, `ConvexBody.mmStarProduct_smul_of_pos`, `ConvexBody.mmStarProduct_polarBody`, `ConvexBody.mmStarProduct_map_linearIsometryEquiv`, `ConvexBody.mmStarProduct_closedBall`.
- **Spherical–Gaussian integral identities and Gaussian norm bounds**: `ConvexBody.integral_stdGaussian_eq_integral_norm_mul_uniformSphere`, `ConvexBody.integral_innerSupportFun_stdGaussian_eq`, `ConvexBody.integral_gauge_stdGaussian_eq`, `ConvexBody.integral_stdGaussian_posHomog3`, `ConvexBody.integral_norm_cube_stdGaussian_eq`, `ConvexBody.integrable_stdGaussian_norm_pow`, `ConvexBody.integrable_exp_neg_mul_norm_sq`, `ConvexBody.integral_norm_stdGaussian_le_sqrt_finrank`, `ConvexBody.sqrt_finrank_div_two_le_integral_norm_stdGaussian`, `ConvexBody.sqrt_finrank_div_three_le_integral_norm_stdGaussian`.
- **Polar-coordinate dual volume lower bound and $1 \le \ell(K)$**: `ConvexBody.inv_volumeRadius_le_meanNorm`, `ConvexBody.one_le_mmStarProduct`.
- **Translation monotonicity for origin-symmetric bodies**: `ConvexBody.meanNorm_le_meanNorm_vadd`, `ConvexBody.mmStarProduct_le_mmStarProduct_vadd`.

**Literature-linked results**

- *theorem, close match* — Mean norm M(K), MM* product, adjoint linear equivalences, polar duality, and spherical-Gaussian radial-angular factorization. (36 declarations; Milman & Schechtman 1986; Pisier 1989; Artstein-Avidan, Giannopoulos & Milman 2015; Ball 1997)

**Sources**: [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*; [Milman & Schechtman 1986](https://doi.org/10.1007/bfb0075912), *Asymptotic Theory of Finite Dimensional Normed Spaces*; [Ball 1997](https://doi.org/10.1017/9781009701853.002), *An Elementary Introduction to Modern Convex Geometry*


### Brunn's Intersection Concavity and the Milman–Pajor Inequality

`PaperLib.Geometry.IsotropicConvex.MilmanPajor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/MilmanPajor.lean) · 41 public theorems · 1 definitions · 1,270 lines

Coordinate-free theory of Brunn's intersection concavity principle, the reflection-intersection volume profile $f_K(z) = \mathrm{vol}(K \cap (2z - K))$, interior barycenter membership, and the Milman–Pajor symmetrizer volume inequality $\mathrm{vol}\bigl((K - b(K)) \cap -(K - b(K))\bigr) \ge 2^{-\dim E}\,\mathrm{vol}(K)$ on finite-dimensional real inner product spaces $E$.

**Main declarations**

- **Brunn's intersection concavity**: `Convex.support_volume_real_inter_vadd_eq`, `Convex.support_volume_real_inter_vadd_rpow`, `Convex.support_volume_real_inter_vadd_rpow_eq_setOf_pos`, `Convex.concaveOn_setOf_nonempty_volume_real_inter_vadd_rpow`, `Convex.concaveOn_volume_real_inter_vadd_rpow`, `Convex.concaveOn_volume_real_inter_vadd_rpow_of_volume_ne_top`, `Convex.concaveOn_volume_real_inter_vadd_rpow_of_isBounded`, `Convex.concaveOn_volume_real_inter_vadd_rpow_of_isCompact`, `Convex.continuous_volume_real_inter_vadd`.
- **Reflection-intersection volume profile**: `Convex.reflectionInterVol`, `Convex.reflectionInterVol_def`, `Convex.reflectionInterVol_zero`, `Convex.reflectionInterVol_empty`, `Convex.reflectionInterVol_nonneg`, `Convex.reflectionInterVol_mono`, `Convex.reflectionInterVol_le_volume_real`, `Convex.reflectionInterVol_vadd`, `Convex.reflectionInterVol_neg_vadd_self`, `Convex.reflectionInterVol_eq_zero_of_notMem`, `Convex.support_reflectionInterVol_subset`, `Convex.continuous_reflectionInterVol_of_nullMeasurableSet`, `Convex.continuous_reflectionInterVol`, `Convex.integrable_reflectionInterVol_of_nullMeasurableSet`, `Convex.integrable_reflectionInterVol`, `Convex.integral_reflectionInterVol_of_nullMeasurableSet`, `Convex.integral_reflectionInterVol`, `Convex.setIntegral_reflectionInterVol`, `Convex.two_inv_pow_mul_reflectionInterVol_le_volume_real_inter_neg`, `Convex.convex_sep_le_reflectionInterVol`, `Convex.convex_setOf_le_reflectionInterVol`.
- **Barycenter membership & Milman–Pajor theorem**: `Convex.isBounded_of_volume_real_pos`, `Convex.barycenter_mem_interior`, `Convex.barycenter_mem`, `Convex.milman_pajor_volume_real_inter_neg`, `Convex.milman_pajor_volume_real_inter_neg_of_barycenter_eq_zero`, `Convex.two_inv_pow_mul_volume_real_le_reflectionInterVol_barycenter`, `Convex.exists_mem_two_inv_pow_mul_volume_real_le_reflectionInterVol`.
- **Concrete examples and sharpness witnesses**: `Convex.reflectionInterVol_Icc_two_four_barycenter`, `Convex.not_milman_pajor_unshifted_Icc_two_four`, `Convex.pos_milman_pajor_fullSimplex_two`, `Convex.not_milman_pajor_unshifted_fullSimplex_two`, `Convex.not_barycenter_mem_singleton_one`, `Convex.support_volume_real_inter_vadd_rpow_ne_of_finrank_zero`, `Convex.setIntegral_reflectionInterVol_ne_of_not_convex`.

**Literature-linked results**

- *theorem, exact match* — Reflection-intersection volume profile, interior barycenter membership, and Milman-Pajor symmetrizer volume lower bound. (26 declarations; Milman & Pajor 2000; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Schneider 2014)
- *theorem, close match* — Brunn-Minkowski (1/n)-concavity of translate-intersection volumes of convex bodies. (15 declarations; Rogers & Shephard 1957; Gardner 2002; Schneider 2014)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Milman & Pajor 2000](https://doi.org/10.1006/aima.1999.1903), *Entropy and Asymptotic Geometry of Non-Symmetric Convex Bodies*; [Rogers & Shephard 1957](https://doi.org/10.1007/bf01899997), *The difference body of a convex body*; [Gardner 2002](https://doi.org/10.1090/s0273-0979-02-00941-2), *The Brunn-Minkowski inequality*


### Minimal Mean-Width and Minimal Mean-Norm Positions, $1$-Symmetry, and the $MM^*$ Conjecture

`PaperLib.Geometry.IsotropicConvex.MinMeanPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/MinMeanPosition.lean) · 19 public theorems · 7 definitions · 1,440 lines

Flags: states conjecture(s)

This module develops minimal mean-width and minimal mean-norm positions of convex bodies under volume-preserving linear maps (`ConvexBody.IsMinMeanWidthPosition`, `ConvexBody.IsMinMeanNormPosition`), their polarity duality, the Giannopoulos–Milman variational characterization (`ConvexBody.isMinMeanWidthPosition_iff_integral_innerSupportFun_inner_sq`), $1$-symmetric convex bodies (`ConvexBody.IsOneSymmetric`) and their unconditional minimal mean-width and minimal mean-norm optimality, the canonical (under standard Lean axioms) symmetric $MM^*$ conjecture (`ConvexBody.SymmetricMMStarConjecture`), and positive and negative witnesses.

**Main declarations**

- **Minimal mean-width and minimal mean-norm positions**: `ConvexBody.IsMinMeanWidthPosition`, `ConvexBody.isMinMeanWidthPosition_def`, `ConvexBody.isMinMeanWidthPosition_iff`, `ConvexBody.IsMinMeanNormPosition`, `ConvexBody.isMinMeanNormPosition_def`, `ConvexBody.isMinMeanNormPosition_iff`, `ConvexBody.isMinMeanWidthPosition_polarBody_iff_isMinMeanNormPosition`, `ConvexBody.isMinMeanWidthPosition_iff_integral_innerSupportFun_inner_sq`, `ConvexBody.isMinMeanWidthPosition_closedBall`, `ConvexBody.isMinMeanNormPosition_closedBall`.
- **$1$-symmetric convex bodies on `EuclideanSpace ℝ (Fin n)`**: `ConvexBody.IsOneSymmetric`, `ConvexBody.isOneSymmetric_def`, `ConvexBody.isOneSymmetric_iff`, `ConvexBody.IsOneSymmetric.isOriginSymmetric`, `ConvexBody.IsOneSymmetric.polarBody`, `ConvexBody.isOneSymmetric_closedBall`, `ConvexBody.IsOneSymmetric.isMinMeanWidthPosition`, `ConvexBody.IsOneSymmetric.isMinMeanNormPosition`.
- **Canonical open conjecture and negative witnesses**: `ConvexBody.SymmetricMMStarConjecture`, `ConvexBody.symmetricMMStarConjecture_def`, `ConvexBody.not_isOneSymmetric_singleton_finTwo`, `ConvexBody.exists_not_isMinMeanWidthPosition_finTwo`, `ConvexBody.exists_not_isMinMeanNormPosition_finTwo`.

**Literature-linked results**

- *conjecture, exact match* — Canonical statement of the symmetric MM* conjecture bounding the minimal MM* product of centrally symmetric convex bodies. (1 declaration; Giannopoulos & Milman 2000; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)
- *theorem, exact match* — Minimal mean-width and minimal mean-norm positions, polarity duality, Giannopoulos-Milman variational characterization, and 1-symmetry. (19 declarations; Giannopoulos & Milman 2000; Pisier 1989; Artstein-Avidan, Giannopoulos & Milman 2015; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)

**Sources**: [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Giannopoulos & Milman 2000](https://doi.org/10.1007/bf02773562), *Extremal problems and isotropic positions of convex bodies*; [Pisier 1989](https://doi.org/10.1017/cbo9780511662454), *The Volume of Convex Bodies and Banach Space Geometry*


### Moment-Measure Energy Identity, Global Bound, and Explicit 1D Witness

`PaperLib.Geometry.IsotropicConvex.MomentMeasureEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/MomentMeasureEnergy.lean) · 15 public theorems · 7 definitions · 1,472 lines

Flags: 2 formalization caveats

Coordinate-free, 100% theory (under standard Lean axioms) building on `PaperLib.Geometry.IsotropicConvex.MomentMeasureGenerator` for the global Chen–Klartag energy identity and Hilbert–Schmidt Stein-kernel energy bound:

1. **Symmetric 3-tensor energy algebra** (`MeasureTheory.chenKlartagD2`, `MeasureTheory.chenKlartagQ2`, `MeasureTheory.chenKlartagQ2_sub_chenKlartagD2`, `MeasureTheory.chenKlartagD2_le_chenKlartagQ2`): exact identity $$q_2(\lambda, T) - d_2(\lambda, T) = \frac{1}{6} \sum_{a, i, j} \frac{T_{aij}^2}{\lambda_a \lambda_i \lambda_j} \bigl((\lambda_a - \lambda_i)^2 + (\lambda_i - \lambda_j)^2 + (\lambda_j - \lambda_a)^2\bigr) \ge 0.$$
2. **Global energy identity and bounds**: combining `chenKlartagPDE` and `integral_mul_potentialGenerator` against `momentMeasureCutoff` via Fatou's lemma and dominated convergence to establish $L^1(\nu_\psi)$ integrability and $N_2 = D_2 + A_2 + Q_2$ with $A_2 \ge 0$ and $D_2 \le Q_2$ (`MeasureTheory.momentMeasure_energy_identity`), then applying the multidimensional Hessian Brascamp–Lieb inequality (`variance_le_integral_potentialCarreDuChamp`) to every coordinate entry of $\nabla^2\psi$ to obtain $N_2 \le 2\|\Sigma_\mu\|_{\mathrm{HS}}^2$ (`MeasureTheory.momentMeasure_energy_le`), the Stein-kernel energy bound $\int \|\tau_M\|_{\mathrm{HS}}^2\,\mathrm{d}\mu \le 2\|\Sigma_\mu\|_{\mathrm{HS}}^2$ (`MeasureTheory.momentMeasure_steinKernel_energy_le`), and the isotropic specialization $N_2 \le 2\dim_{\mathbb{R}} E$ (`MeasureTheory.momentMeasure_isotropic_energy_le`).
3. **Explicit 1D non-vacuity witness**: $\psi(y) = 2\log(\mathrm{e}^{y/2} + \mathrm{e}^{-y/2})$ mapping $\mathbb{R}$ bijectively onto $K = (-1, 1)$ with constant potential $V \equiv \log 2$ on $U = \mathbb{R}$, jointly satisfying every hypothesis of `MeasureTheory.momentMeasure_energy_le` (`MeasureTheory.momentMeasure_energy_le_witness1D`).

**Main declarations**

- `MeasureTheory.chenKlartagD2`, `MeasureTheory.chenKlartagD2_def`, `MeasureTheory.chenKlartagD2_zero`, `MeasureTheory.chenKlartagD2_nonneg`, `MeasureTheory.chenKlartagQ2`, `MeasureTheory.chenKlartagQ2_def`, `MeasureTheory.chenKlartagQ2_zero`, `MeasureTheory.chenKlartagQ2_nonneg`, `MeasureTheory.chenKlartagQ2_sub_chenKlartagD2`, `MeasureTheory.chenKlartagD2_le_chenKlartagQ2`.
- `MeasureTheory.isProbabilityMeasure_potentialMeasure_of_map`, `MeasureTheory.momentMeasure_energy_identity`, `MeasureTheory.momentMeasure_energy_le`, `MeasureTheory.momentMeasure_steinKernel_energy_le`, `MeasureTheory.momentMeasure_isotropic_energy_le`.
- `MeasureTheory.momentMeasure1DPotential`, `MeasureTheory.momentMeasure1DPotential_def`, `MeasureTheory.momentMeasure_energy_le_witness1D`.

**Literature-linked results**

- *theorem, close match* — Symmetric 3-tensor spectral quadratic forms D2 and Q2 and their pointwise algebraic inequality. (8 declarations; Klartag 2014; Cordero-Erausquin & Klartag 2015; Klartag 2023; Fathi 2019)
- *theorem, exact match* — Global moment-measure energy identity, Hilbert-Schmidt Stein-kernel energy bound, and explicit 1D witness potential. (7 declarations; Klartag 2014; Cordero-Erausquin & Klartag 2015; Fathi 2019; Klartag 2023)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Figalli 2016](https://doi.org/10.4171/170), *The Monge-Ampère Equation and Its Applications*; [Klartag 2014](https://doi.org/10.1007/978-3-319-09477-9_16), *Logarithmically-Concave Moment Measures I*; [Cordero-Erausquin & Klartag 2015](https://doi.org/10.1016/j.jfa.2015.04.001), *Moment measures*; [Klartag 2023](https://doi.org/10.15781/jsjy-0b06), *Logarithmic bounds for isoperimetry and slices of convex sets*; [Fathi 2019](https://doi.org/10.1214/18-aop1305), *Stein kernels and moment maps*


### Moment-Measure Weighted Generator, Integration by Parts, and Chen–Klartag PDE

`PaperLib.Geometry.IsotropicConvex.MomentMeasureGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/MomentMeasureGenerator.lean) · 22 public theorems · 4 definitions · 988 lines

Coordinate-free, 100% theory (under standard Lean axioms) building on `PaperLib.Geometry.IsotropicConvex.MomentMeasureMap`:

1. **Smooth calculus of $\nabla^2\psi$, $(\nabla^2\psi)^{-1}$, and $\log\det\nabla^2\psi$**: higher-derivative symmetry of $D^3\psi$ and $D^4\psi$, Fréchet derivatives of `potentialHessianInv` via `hasFDerivAt_ringInverse`, Jacobi's formula for $\det\nabla^2\psi$ and $\log\det\nabla^2\psi$, and the divergence-inverse cancellation identity.
2. **Weighted Riemannian generator $\mathcal{L}_\psi$, integration by parts, and Chen–Klartag PDE**: `MeasureTheory.potentialGenerator`, integration by parts against compactly supported $C^2$ observables (`MeasureTheory.integral_mul_potentialGenerator`), the logarithmic Monge–Ampère identity $\psi + \log\det H = V \circ \nabla\psi$ (`MeasureTheory.log_det_potentialHessian_eq_of_momentMap`), the drift formula $\mathcal{L}_\psi f = \mathrm{tr}(H^{-1}\nabla^2 f) - \langle \nabla V \circ \nabla\psi, \nabla f\rangle$ (`MeasureTheory.potentialGenerator_eq_of_momentMap`), positive semidefinite operator `MeasureTheory.momentMeasureA`, curvature-drift operator `MeasureTheory.momentMeasureQ`, and the pointwise Chen–Klartag equation $\mathcal{L}_\psi H + H = A + Q$ (`MeasureTheory.chenKlartagPDE`).

**Main declarations**

- `MeasureTheory.hasFDerivAt_potentialHessianInv_apply`, `MeasureTheory.contDiff_potentialHessianInv_apply`, `MeasureTheory.hasFDerivAt_det_potentialHessian`, `MeasureTheory.hasFDerivAt_log_det_potentialHessian`, `MeasureTheory.contDiff_log_det_potentialHessian`.
- `MeasureTheory.potentialGenerator`, `MeasureTheory.potentialGenerator_def`, `MeasureTheory.potentialGenerator_zero`, `MeasureTheory.potentialGenerator_const`, `MeasureTheory.continuous_potentialGenerator`, `MeasureTheory.integral_mul_potentialGenerator`, `MeasureTheory.log_det_potentialHessian_eq_of_momentMap`, `MeasureTheory.potentialGenerator_eq_of_momentMap`.
- `MeasureTheory.momentMeasureA`, `MeasureTheory.momentMeasureA_def`, `MeasureTheory.momentMeasureA_zero`, `MeasureTheory.momentMeasureA_const`, `MeasureTheory.momentMeasureA_isSymmetric`, `MeasureTheory.inner_momentMeasureA_nonneg`.
- `MeasureTheory.momentMeasureQ`, `MeasureTheory.momentMeasureQ_def`, `MeasureTheory.momentMeasureQ_zero`, `MeasureTheory.momentMeasureQ_const`, `MeasureTheory.momentMeasureQ_isSymmetric`, `MeasureTheory.chenKlartagPDE`.

**Literature-linked results**

- *theorem, close match* — Fréchet derivatives of inverse potential Hessians and log-determinants, weighted generator integration by parts, and the moment-measure PDE. (22 declarations; Klartag 2014; Cordero-Erausquin & Klartag 2015; Fathi 2019; Klartag 2023)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Klartag 2014](https://doi.org/10.1007/978-3-319-09477-9_16), *Logarithmically-Concave Moment Measures I*; [Cordero-Erausquin & Klartag 2015](https://doi.org/10.1016/j.jfa.2015.04.001), *Moment measures*; [Fathi 2019](https://doi.org/10.1214/18-aop1305), *Stein kernels and moment maps*; [Klartag 2023](https://doi.org/10.15781/jsjy-0b06), *Logarithmic bounds for isoperimetry and slices of convex sets*


### Moment Measure Maps, Radial Cutoffs, and the Moment Stein Kernel

`PaperLib.Geometry.IsotropicConvex.MomentMeasureMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/MomentMeasureMap.lean) · 34 public theorems · 3 definitions · 1,478 lines

Flags: 1 formalization caveat

Coordinate-free, 100% theory (under standard Lean axioms) of smooth radial cutoffs `momentMeasureCutoff`, multivariate divergence integration by parts on $E$ and under Boltzmann–Gibbs potential measures $\mathrm{d}\nu_\psi(y) = \mathrm{e}^{-\psi(y)}\,\mathrm{d}y$, the pointwise Monge–Ampère identity $\mathrm{e}^{-\psi} = (\mathrm{e}^{-V} \circ \nabla\psi)\det\nabla^2\psi$, linear ball-growth of $\int_{B(0, R)} \mathrm{tr}((\nabla^2\psi)^{-1})\,\mathrm{d}\nu_\psi$ via the globally injective mixed coordinate map `momentMapCoordMap`, vanishing of cutoff inverse-Hessian carré du champ error terms, centeredness, the Stein kernel `momentSteinKernel`, and the covariance identity $\int_E \nabla^2\psi\,\mathrm{d}\nu_\psi = \Sigma_\mu$.

**Main declarations**

- `MeasureTheory.momentMeasureCutoff`, `MeasureTheory.momentMeasureCutoff_def`, `MeasureTheory.momentMeasureCutoff_zero_apply`, `MeasureTheory.momentMeasureCutoff_nonneg`, `MeasureTheory.momentMeasureCutoff_le_one`, `MeasureTheory.momentMeasureCutoff_one_of_norm_le`, `MeasureTheory.momentMeasureCutoff_zero_of_norm_ge`, `MeasureTheory.contDiff_momentMeasureCutoff`, `MeasureTheory.tsupport_momentMeasureCutoff_subset`, `MeasureTheory.hasCompactSupport_momentMeasureCutoff`, `MeasureTheory.tendsto_momentMeasureCutoff`, `MeasureTheory.gradient_momentMeasureCutoff_eq_zero_of_notMem_closedBall`, `MeasureTheory.exists_bound_gradient_momentMeasureCutoff`.
- `MeasureTheory.integral_trace_fderiv_eq_zero`, `MeasureTheory.integral_inner_gradient_eq_trace_fderiv_of_compact`, `MeasureTheory.integral_inner_gradient_eq_trace_potentialMeasure_of_compact`, `MeasureTheory.integral_inner_gradient_eq_trace_potentialMeasure_of_bdd`.
- `MeasureTheory.potentialHessian_det_pos`, `MeasureTheory.continuous_potentialHessian_det`, `MeasureTheory.continuous_inner_potentialHessianInv`, `MeasureTheory.inner_le_trace_mul_norm_sq_of_isSymmetric_nonneg`, `MeasureTheory.potentialCarreDuChamp_le_trace_potentialHessianInv_mul_sq_norm_gradient`, `MeasureTheory.strictMono_gradient_of_pos_hessian`, `MeasureTheory.injective_gradient_of_pos_hessian`.
- `MeasureTheory.momentMapCoordMap`, `MeasureTheory.momentMapCoordMap_apply`, `MeasureTheory.injective_momentMapCoordMap`, `MeasureTheory.det_fderiv_momentMapCoordMap`.
- `MeasureTheory.mongeAmpere_eq_of_momentMap`, `MeasureTheory.exists_bound_setIntegral_trace_potentialHessianInv_closedBall`, `MeasureTheory.tendsto_integral_mul_sq_potentialCarreDuChamp_momentMeasureCutoff`, `MeasureTheory.isCenteredMeasure_of_momentMap`.
- `MeasureTheory.momentSteinKernel`, `MeasureTheory.momentSteinKernel_gradient`, `MeasureTheory.isSteinKernel_momentSteinKernel`, `MeasureTheory.integral_hsNormSq_momentSteinKernel`, `MeasureTheory.integral_potentialHessian_eq_measureCovarianceOp`.

**Literature-linked results**

- *theorem, exact match* — Moment Stein kernel constructed via the Hessian of the moment-measure potential along the inverse gradient map. (3 declarations; Fathi 2019; Klartag 2014; Cordero-Erausquin & Klartag 2015)
- *theorem, close match* — Smooth radial cutoffs, divergence integration by parts under Boltzmann-Gibbs measures, and pointwise Monge-Ampère identity. (31 declarations; Klartag 2014; Cordero-Erausquin & Klartag 2015; Figalli 2016)

**Sources**: [Figalli 2016](https://doi.org/10.4171/170), *The Monge-Ampère Equation and Its Applications*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Fathi 2019](https://doi.org/10.1214/18-aop1305), *Stein kernels and moment maps*; [Klartag 2014](https://doi.org/10.1007/978-3-319-09477-9_16), *Logarithmically-Concave Moment Measures I*; [Cordero-Erausquin & Klartag 2015](https://doi.org/10.1016/j.jfa.2015.04.001), *Moment measures*


### Origin Lower Bounds and Thin-Shell Concentration for Isotropic Log-Concave Densities

`PaperLib.Geometry.IsotropicConvex.OriginBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/OriginBound.lean) · 27 public theorems · 2 definitions · 1,226 lines

Origin density lower bounds and radial thin-shell concentration inequalities for isotropic log-concave probability densities on finite-dimensional real inner product spaces `E`.

**Main declarations**

- **Unconditional layer-cake & Stirling origin lower bounds**: `MeasureTheory.isIsotropicDensity_origin_ge` (`2 * Γ((m + 2) / 2) / (π ^ (m / 2) * exp ((m + 2) / 2) * (m + 2) ^ (m / 2)) ≤ φ 0`), `MeasureTheory.stirling_origin_lower_bound`, `MeasureTheory.isIsotropicDensity_origin_ge_stirling`.
- **Unconditional Gibbs–Jensen `(2πe) ^ (-m / 2)` & `0.24 ^ m` origin lower bounds**: `MeasureTheory.isIsotropicDensity_origin_ge_inv_sqrt_two_pi_exp`, `MeasureTheory.point_two_four_le_inv_sqrt_two_pi_exp`, `MeasureTheory.isIsotropicDensity_origin_ge_point_two_four`, `MeasureTheory.isIsotropicDensity_origin_ge_exp_sqrt_log`, `MeasureTheory.isIsotropicDensity_origin_ge_exp_sqrt_log_point_two_four`, `MeasureTheory.exists_pos_isIsotropicDensity_origin_ge`.
- **Coordinate-free per-density thin-shell predicate, Chebyshev tail & radial truncation bounds**: `MeasureTheory.HasThinShellVariance`, `MeasureTheory.hasThinShellVariance_def`, `MeasureTheory.hasThinShellVariance_iff`, `MeasureTheory.HasThinShellVariance.mono`, `MeasureTheory.HasThinShellVariance.comp_linearIsometryEquiv`, `MeasureTheory.hasThinShellVariance_comp_linearIsometryEquiv_iff`, `MeasureTheory.thinShell_tail_le`, `MeasureTheory.withDensity_real_tail_le`, `MeasureTheory.HasThinShellVariance.tail_le`, `MeasureTheory.HasThinShellVariance.withDensity_real_tail_le`, `MeasureTheory.isIsotropicDensity_origin_ge_of_hasThinShellVariance`.
- **Positive and negative `[Nontrivial]` witnesses**: `MeasureTheory.hasThinShellVariance_prod_uniform_sqrt_three` (isotropic log-concave product uniform on `[-√3, √3]²` in `EuclideanSpace ℝ (Fin 2)` with `γ = 1000`), `MeasureTheory.not_hasThinShellVariance_prod_uniform_sqrt_three_half` (sharp constant failure at `γ = 1 / 2`), `MeasureTheory.not_hasThinShellVariance_of_nonpos`, `MeasureTheory.not_isIsotropicDensity_uniform_ten_origin_lt` (non-isotropic centered log-concave uniform on `[-10, 10]` violating `0.24 ^ m`), `MeasureTheory.not_origin_ge_exp_sqrt_log_neg_gamma` (sharpness of `0 ≤ γ` at `γ = -10`).

**Literature-linked results**

- *theorem, close match* — Layer-cake and Stirling lower bounds for the origin value of isotropic log-concave densities and thin-shell variance predicates. (27 declarations; Ball 1988; Klartag 2007; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Ball 1988](https://doi.org/10.4064/sm-88-1-69-84), *Logarithmically concave functions and sections of convex sets in R^n*; [Klartag 2007](https://doi.org/10.1007/s00222-006-0028-8), *A central limit theorem for convex sets*


### Coordinate-Free Theory of $\alpha$-Concave Functions

`PaperLib.Geometry.IsotropicConvex.PConcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/PConcave.lean) · 80 public theorems · 2 definitions · 932 lines

Coordinate-free theory of $\alpha$-concave functions ($\alpha > 0$) on real vector spaces, topological vector spaces, finite-dimensional normed spaces, and $[0, \infty)$, bridging directly to `ConcaveOn` and `TauCeti.LogConcave`.

**Main declarations**

- `Convex.IsAlphaConcaveOn`, `Convex.IsAlphaConcave`, `Convex.isAlphaConcaveOn_iff`, `Convex.isAlphaConcave_iff`, `Convex.isAlphaConcave_indicator_iff`, `Convex.isAlphaConcaveOn_of_concaveOn`, `Convex.isAlphaConcave_of_concaveOn_subset`.
- `Convex.IsAlphaConcaveOn.mono_alpha`, `Convex.IsAlphaConcave.logConcave`, `Convex.IsAlphaConcaveOn.logConcave_indicator`, `Convex.IsAlphaConcave.apply_le_zero_of_even`.
- `Convex.IsAlphaConcave.convex_tsupport`, `Convex.IsAlphaConcave.concaveOn_tsupport`, `Convex.IsAlphaConcave.interior_tsupport_eq_support`, `Convex.IsAlphaConcaveOn.continuousOn_interior_inter_support`.
- `Convex.IsAlphaConcaveOn.monotoneOn_Ici_of_forall_pos`, `Convex.IsAlphaConcaveOn.bddAbove_support_inter_Ici_of_integrableOn`, `Convex.IsAlphaConcaveOn.eq_zero_of_gt_sSup`, `Convex.IsAlphaConcaveOn.pos_of_mem_Ico_sSup`, `Convex.IsAlphaConcaveOn.concaveOn_Icc_sSup`, `Convex.IsAlphaConcaveOn.continuousOn_Ioo_sSup`, `Convex.IsAlphaConcaveOn.exists_bound_on_Ici_of_integrableOn`, `Convex.IsAlphaConcaveOn.integrableOn_Ioi_rpow_mul`.
- `Convex.isAlphaConcaveOn_rpow_inv`, `Convex.isAlphaConcaveOn_max_zero_rpow`, `Convex.isAlphaConcave_indicator_Icc_cone`, `Convex.isAlphaConcaveOn_Ici_max_sub_div`, `Convex.isAlphaConcave_indicator_gauge_cone`, `Convex.isAlphaConcave_max_sub_gauge_cone`.
- `Convex.isAlphaConcave_max_one_sub_abs_rpow`, `Convex.isAlphaConcave_indicator_Icc_zero_one`, `Convex.not_isAlphaConcave_sq`, `Convex.not_isAlphaConcave_exp_neg`, `Convex.logConcave_exp_neg_not_isAlphaConcave`, `Convex.not_isAlphaConcaveOn_zero_const_one`, `Convex.isAlphaConcave_half_not_one_sq_tent`.

**Literature-linked results**

- *theorem, exact match* — Definition, algebraic closure, monotonicity, and geometric properties of α-concave functions. (80 declarations; Borell 1974; Borell 1975; Brascamp & Lieb 1976; Gardner 2002)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Borell 1974](https://doi.org/10.1007/bf02384761), *Convex measures on locally convex spaces*; [Borell 1975](https://doi.org/10.1007/bf02018814), *Convex set functions in d-space*; [Brascamp & Lieb 1976](https://doi.org/10.1016/0022-1236(76)90004-5), *On extensions of the Brunn-Minkowski and Prékopa-Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation*; [Gardner 2002](https://doi.org/10.1090/s0273-0979-02-00941-2), *The Brunn-Minkowski inequality*


### Isotropic Norm Concentration under Poincaré Inequalities and KLS Sharpness

`PaperLib.Geometry.IsotropicConvex.PoincareConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/PoincareConcentration.lean) · 10 public theorems · 0 definitions · 729 lines

Radial concentration theory (proved under standard Lean axioms) for probabilistically isotropic measures under a Poincaré inequality (`MeasureTheory.Measure.PoincareInequality`) on finite-dimensional real inner product spaces, building on `PaperLib.Probability.Concentration.PoincareExponential`, `TauCeti.Probability.Concentration.Poincare.Lipschitz`, and `PaperLib.Geometry.IsotropicConvex.LogConcavePillars`, together with dimension-$0$ base cases, $1$D-to-$2$D tensorization monotonicity, and hypothesis-sharpness witnesses for `MeasureTheory.klsConstantSq`:

1. **Isotropic norm expectation proximity, linear norm concentration, and thin-shell bounds**: for any probability measure $\mu$ on $E$ ($d = \dim_{\mathbb{R}} E \ge 1$) satisfying `MeasureTheory.Measure.PoincareInequality μ C` ($C \ge 0$) and $\int \|x\|^2\,d\mu = d$ (automatic under `MeasureTheory.IsProbIsotropicMeasure μ` via `MeasureTheory.IsProbIsotropicMeasure.integral_norm_sq`), the Poincaré variance bound on the $1$-Lipschitz Euclidean norm $x \mapsto \|x\|$ yields $$0 \le \sqrt{d} - \int_E \|x\|\,d\mu(x) \le \sqrt{C},$$ and combining this with the Gromov–Milman / Bobkov–Ledoux sub-gamma quantile bound from `PaperLib.Probability.Concentration.PoincareExponential` gives:
- an **all-$u \ge 1$** linear radial tail bound $\mu(\{x \mid |\|x\|/\sqrt{d} - 1| > 3 u \sqrt{C/d}\}) \le 2\exp(-u)$ (with no upper cap on the deviation level),
- a **bounded-regime** squared thin-shell tail bound $\mu(\{x \mid |\|x\|^2/d - 1| > 9 u \sqrt{C/d}\}) \le 2\exp(-u)$ whenever $9 u \sqrt{C/d} \le 1$, and
- finite i.i.d. product concentration bounds under `MeasureTheory.Measure.pi`.
2. **Base cases, $1$D-to-$2$D monotonicity, and hypothesis-sharpness witnesses for `klsConstantSq`** (under standard Lean axioms):
- `MeasureTheory.klsConstantSq_zero` ($m = 0$),
- `MeasureTheory.klsConstantSq_one_le_two` ($\Psi_1^2 \le \Psi_2^2$ via product lifting $\mu \mapsto \mu \otimes \mu$ on $\mathbb{R}^2$ and marginal projection),
- `MeasureTheory.exists_isProbIsotropicMeasure_poincareConstant_eq_top` (symmetric Rademacher law on $\mathbb{R}^1$ refuting KLS finiteness when `IsLogConcaveMeasure` is omitted), and
- `MeasureTheory.iSup_poincareConstant_isLogConcave_isCentered_eq_top` (dilated Gaussians refuting KLS finiteness when `IsProbIsotropicMeasure` is weakened to `IsCenteredMeasure`).

**Main declarations**

- `MeasureTheory.Measure.PoincareInequality.sqrt_sub_integral_norm_le`, `MeasureTheory.Measure.PoincareInequality.abs_integral_norm_sub_sqrt_le`.
- `MeasureTheory.Measure.PoincareInequality.measureReal_norm_div_sqrt_sub_one_gt_le`, `MeasureTheory.Measure.PoincareInequality.measureReal_norm_sq_div_sub_one_gt_le`, `MeasureTheory.Measure.PoincareInequality.pi_measureReal_norm_div_sqrt_le`, `MeasureTheory.Measure.PoincareInequality.pi_measureReal_norm_sq_div_le`.
- Base cases, dimension monotonicity, and sharpness witnesses: `MeasureTheory.klsConstantSq_zero`, `MeasureTheory.klsConstantSq_one_le_two`, `MeasureTheory.exists_isProbIsotropicMeasure_poincareConstant_eq_top`, `MeasureTheory.iSup_poincareConstant_isLogConcave_isCentered_eq_top`.

**Literature-linked results**

- *theorem, close match* — Radial norm concentration for isotropic measures satisfying a Poincaré inequality, tensorization monotonicity, and sharpness witnesses. (10 declarations; Bobkov 1999; Bobkov 2003; Kannan, Lovász & Simonovits 1995; Ledoux 2005)

**Sources**: [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Bobkov 1999](https://doi.org/10.1214/aop/1022874820), *Isoperimetric and Analytic Inequalities for Log-Concave Probability Measures*; [Bobkov 2003](https://doi.org/10.1007/978-3-540-36428-3_4), *Spectral Gap and Concentration for Some Spherically Symmetric Probability Measures*; [Kannan, Lovász & Simonovits 1995](https://doi.org/10.1007/bf02574061), *Isoperimetric problems for convex bodies and a localization lemma*


### Banaszczyk–Litvak–Pajor–Szarek Simplex $MM^*$ Lower Bound

`PaperLib.Geometry.IsotropicConvex.SimplexMMStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/SimplexMMStar.lean) · 6 public theorems · 2 definitions · 644 lines

This module gives a self-contained, 100% unconditional proof under standard Lean axioms of the Banaszczyk–Litvak–Pajor–Szarek (1999) logarithmic lower bound on the $MM^*$ product $\ell(\Delta) = M(\Delta)\,M^*(\Delta)$ for arbitrary $n$-simplices $\Delta \subseteq \mathbb{R}^n$ ($n \ge 2$) containing the origin in their interior.

**Main declarations**

- `ConvexBody.blpsSimplexConst`, `ConvexBody.blpsSimplexConst_def`, `ConvexBody.blpsSimplexConst_pos`: explicit universal rational constant $1 / 7056 > 0$.
- `ConvexBody.blpsSimplexConst_mul_log_le_mmStarProduct_of_isSimplex`: explicit-constant unconditional $MM^*$ lower bound $\frac{1}{7056} \log n \le \ell(\Delta)$ for every $n$-simplex $\Delta \subseteq \mathbb{R}^n$ ($n \ge 2$) with $0 \in \mathrm{int}(\Delta)$.
- `ConvexBody.exists_pos_mul_log_le_mmStarProduct_of_isSimplex`: existential form of the simplex logarithmic lower bound.
- `ConvexBody.exists_regularSimplex_fin_two_mmStarProduct_ge`: concrete 2D isotropic regular simplex non-vacuity witness, paired with the Euclidean ball sharpness witness `ConvexBody.not_forall_convexBody_log_lower_bound`.

**Literature-linked results**

- *theorem, exact match* — Logarithmic lower bound on the MM* product of n-simplices containing the origin in their interior, with low-dimensional and counterexample witnesses. (6 declarations; Banaszczyk, Litvak, Pajor & Szarek 1999; Banaszczyk 1993; Artstein-Avidan, Giannopoulos & Milman 2015)

**Sources**: [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Banaszczyk, Litvak, Pajor & Szarek 1999](https://doi.org/10.1287/moor.24.3.728), *The Flatness Theorem for Nonsymmetric Convex Bodies via the Local Theory of Banach Spaces*; [Banaszczyk 1993](https://doi.org/10.1007/bf01445125), *New bounds in some transference theorems in the geometry of numbers*


### Centered/Isotropic Measures, Stein Kernels, Third-Moment Tensors, and Thin-Shell Sharpness

`PaperLib.Geometry.IsotropicConvex.SteinKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/SteinKernel.lean) · 56 public theorems · 14 definitions · 1,370 lines

Flags: 2 formalization caveats

Coordinate-free, proved under standard Lean axioms theory of centered and probabilistically isotropic probability measures, exact Gaussian quadratic variance, the product centered exponential sharpness witness, the $H^{-1}$ seminorm, Stein kernels, third-moment matrices $\mathbb{E}[\langle X, \theta\rangle X \otimes X]$, and canonical (under standard Lean axioms) external-pillar interfaces for thin-shell and stochastic-localization gauge comparison estimates.

**Main declarations**

- `MeasureTheory.IsCenteredMeasure`, `MeasureTheory.measureCovarianceOp`, `MeasureTheory.toMatrix_measureCovarianceOp_eq_covMatrix`, `MeasureTheory.measureCovarianceOp_uniformBodyMeasure`, `MeasureTheory.IsProbIsotropicMeasure`, `MeasureTheory.IsProbIsotropicMeasure.integral_norm_sq`, `MeasureTheory.isProbIsotropicMeasure_stdGaussian`, `MeasureTheory.isProbIsotropicMeasure_uniformBodyMeasure_iff`.
- `ProbabilityTheory.variance_norm_sq_linearMap_stdGaussian`.
- `MeasureTheory.centeredExpMeasure1D`, `MeasureTheory.centeredExpMeasure`, `MeasureTheory.isLogConcaveMeasure_centeredExpMeasure`, `MeasureTheory.isProbIsotropicMeasure_centeredExpMeasure`, `MeasureTheory.variance_weighted_norm_sq_centeredExpMeasure`, `MeasureTheory.variance_norm_sq_diag_centeredExpMeasure`, `MeasureTheory.variance_norm_sq_centeredExpMeasure`.
- `MeasureTheory.hMinusOneNormSq`, `MeasureTheory.hMinusOneNormSq_const_mul`, `MeasureTheory.IsSteinKernel`, `MeasureTheory.IsSteinKernel.hMinusOneNormSq_coord_le`, `MeasureTheory.IsSteinKernel.sum_hMinusOneNormSq_le`, `MeasureTheory.isSteinKernel_id_stdGaussian`, `MeasureTheory.not_isSteinKernel_zero_stdGaussian`.
- `MeasureTheory.thirdMomentMatrix`, `MeasureTheory.thirdMomentMatrix_stdGaussian`, `MeasureTheory.hsNormSq_thirdMomentMatrix_eq_integral`, `MeasureTheory.sum_hsNormSq_thirdMomentMatrix_eq_integral_inner_cube`, `MeasureTheory.thirdMomentParam`.
- Canonical external-pillar interfaces: `MeasureTheory.HasLogConcaveHMinusOne`, `MeasureTheory.HasLogConcaveHMinusOne.variance_norm_sq_le`, `MeasureTheory.HasLogConcaveSteinKernelBound`, `MeasureTheory.HasAnisotropicThinShellBound`, `MeasureTheory.hasAnisotropicThinShellBound_of_hMinusOne_and_steinKernel`, `MeasureTheory.not_hasAnisotropicThinShellBound_of_lt_eight`, `MeasureTheory.HasStochasticLocGaugeComparison`.

**Literature-linked results**

- *theorem, close match* — H⁻¹ seminorms, Stein kernels, third-moment matrices, and canonical thin-shell and stochastic-localization pillar predicates. (23 declarations; Fathi 2019; Courtade, Fathi & Pananjady 2019; Klartag 2009; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014)
- *theorem, close match* — Centered and probabilistically isotropic probability measures, covariance operators, Gaussian quadratic variance, and product centered exponential witnesses. (33 declarations; Bobkov 1999; Brazitikos, Giannopoulos, Valettas & Vritsiou 2014; Ledoux 2005)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Ledoux 2005](https://doi.org/10.1090/surv/089), *The Concentration of Measure Phenomenon*; [Fathi 2019](https://doi.org/10.1214/18-aop1305), *Stein kernels and moment maps*; [Courtade, Fathi & Pananjady 2019](https://doi.org/10.1214/18-aihp898), *Existence of Stein kernels under a spectral gap, and discrepancy bounds*; [Klartag 2009](https://doi.org/10.1007/s00440-008-0158-6), *A Berry-Esseen type inequality for convex bodies with an unconditional basis*; [Bobkov 1999](https://doi.org/10.1214/aop/1022874820), *Isoperimetric and Analytic Inequalities for Log-Concave Probability Measures*


### Sudakov's Thin-Shell Central Limit Theorem

`PaperLib.Geometry.IsotropicConvex.SudakovThinShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/IsotropicConvex/SudakovThinShell.lean) · 23 public theorems · 1 definitions · 1,428 lines

Coordinate-free and high-dimensional theory of Sudakov's thin-shell central limit theorem for probabilistically isotropic Borel probability measures, proved in Lean under standard Lean axioms. Under radial concentration of $\|Y\| / \sqrt{n}$ near $1$ in probability, almost all one-dimensional marginals $\langle v, Y\rangle$ ($v \in S^{n-1}$) converge uniformly in cumulative distribution function (Kolmogorov–Smirnov distance) to the standard normal law $\mathcal{N}(0, 1)$.

**Main declarations**

- **Directional characteristic function estimates**: `MeasureTheory.charFun_map_inner_eq`, `MeasureTheory.IsProbIsotropicMeasure.norm_charFun_map_inner_sub_le`, `MeasureTheory.IsProbIsotropicMeasure.norm_charFun_map_inner_sub_one_le`, `MeasureTheory.IsProbIsotropicMeasure.norm_charFun_map_inner_sub_cexp_le`.
- **Gaussian-averaged characteristic function identities**: `MeasureTheory.integral_charFun_smul_stdGaussian`, `MeasureTheory.integral_norm_sq_charFun_smul_stdGaussian`, `MeasureTheory.IsProbIsotropicMeasure.integral_inner_sq_prod`.
- **Gaussian-to-sphere transfer and non-asymptotic Sudakov inequality**: `MeasureTheory.integral_abs_one_sub_norm_div_sqrt_stdGaussian_le`, `MeasureTheory.IsProbIsotropicMeasure.integral_sphere_norm_charFun_sub_cexp_le`, `MeasureTheory.measurable_kolmogorovSmirnovDist_map_inner`, `MeasureTheory.IsProbIsotropicMeasure.sphereAverage_kolmogorovSmirnovDist_le`.
- **Asymptotic Sudakov thin-shell central limit theorems**: `MeasureTheory.tendsto_sphereAverage_kolmogorovSmirnovDist_stdNormal`, `MeasureTheory.exists_sudakov_thinShell_directions`, `MeasureTheory.sudakov_thinShell_kolmogorovSmirnovDist`.
- **Positive Gaussian witness and scale-mixture sharpness counterexample**: `MeasureTheory.measureReal_thinShell_stdGaussian_le`, `MeasureTheory.tendsto_thinShell_stdGaussian`, `MeasureTheory.isotropicScaleMixture`, `MeasureTheory.isotropicScaleMixture_def`, `MeasureTheory.isotropicScaleMixture_apply`, `MeasureTheory.isProbabilityMeasure_isotropicScaleMixture`, `MeasureTheory.isProbIsotropicMeasure_isotropicScaleMixture`, `MeasureTheory.half_le_measureReal_thinShell_isotropicScaleMixture`, `MeasureTheory.not_tendsto_thinShell_isotropicScaleMixture`, `MeasureTheory.one_fourth_le_kolmogorovSmirnovDist_isotropicScaleMixture`, `MeasureTheory.not_tendsto_sphereAverage_isotropicScaleMixture`.
- ##(Sudakov (1978), *Dokl. Akad. Nauk SSSR* 243:1402–1405; Anttila, Ball & Perissinaki (2003), *Trans. Amer. Math. Soc.* 355(12):4723–4738; Brazitikos, Giannopoulos, Valettas & Vritsiou (2014), *Geometry of Isotropic Convex Bodies*, AMS Math. Surveys Monogr. 196, Ch. 12):
- `\label{lem:sts-charfun-bounds}`: Lipschitz and quadratic Taylor bounds for directional characteristic functions
- `\label{prop:sts-gaussian-average}`: Gaussian-averaged characteristic function $L^2$ identities
- `\label{lem:sts-sphere-transfer}`: radial Gaussian-to-sphere transfer bound
- `\label{thm:sts-nonasymptotic}`: non-asymptotic sphere-averaged Kolmogorov–Smirnov bound
- `\label{thm:sts-sudakov-clt}`: Sudakov's thin-shell central limit theorem and high-probability normal directions
- `\label{prop:sts-witnesses}`: standard Gaussian thin-shell witness and Dirac–Gaussian scale-mixture counterexample

**Literature-linked results**

- *theorem, exact match* — Characteristic-function and Kolmogorov-Smirnov estimates proving Sudakov's thin-shell central limit theorem for typical one-dimensional marginals. (23 declarations; Anttila, Ball & Perissinaki 2003; Diaconis & Freedman 1984; Klartag 2007; Meckes 2012)

**Sources**: [Brazitikos, Giannopoulos, Valettas & Vritsiou 2014](https://doi.org/10.1090/surv/196), *Geometry of Isotropic Convex Bodies*; [Artstein-Avidan, Giannopoulos & Milman 2015](https://doi.org/10.1090/surv/202), *Asymptotic Geometric Analysis, Part I*; [Anttila, Ball & Perissinaki 2003](https://doi.org/10.1090/s0002-9947-03-03085-x), *The central limit problem for convex bodies*; [Diaconis & Freedman 1984](https://doi.org/10.1214/aos/1176346703), *Asymptotics of Graphical Projection Pursuit*; [Klartag 2007](https://doi.org/10.1007/s00222-006-0028-8), *A central limit theorem for convex sets*; [Meckes 2012](https://doi.org/10.1007/978-3-642-29849-3_18), *Projections of Probability Distributions: A Measure-Theoretic Dvoretzky Theorem*


