# Pac Bayes

Area `PaperLib.Probability.PacBayes` of DeepMind's PaperLib: 10 modules, 156 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 12 | PAC-Bayes Generalization Bounds and Importance-Weighted Concentration |
| `BernoulliKL` | 13 | Maurer's Bernoulli-KL PAC-Bayes Generalization Inequality |
| `Catoni` | 29 | Catoni's PAC-Bayes Generalization Inequality |
| `CatoniComparator` | 17 | Catoni Comparator Function and Variational Binary KL Representation |
| `CovarianceLowerTail` | 6 | Sample-Covariance Lower Tails under Marginal `L⁴`–`L²` Hypercontractivity |
| `MarginDerandomization` | 25 | PAC-Bayes Margin Derandomization and Heterogeneous-Sample Generalization Bounds |
| `MaurerBinomial` | 14 | Maurer's Convex Dominance Lemma and the Binomial Relative-Entropy MGF Bound |
| `PsdLowerTail` | 4 | Lower-Tail Concentration for Empirical PSD Quadratic Forms |
| `RankOneQuadratic` | 7 | Rank-One Quadratic Concentration on the Euclidean Unit Ball |
| `RankOneRademacher` | 29 | Rank-One Quadratic Discrepancy, Subspace Reduction, and Rademacher Tail Bounds |

### PAC-Bayes Generalization Bounds and Importance-Weighted Concentration

`PaperLib.Probability.PacBayes.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/Basic.lean) · 12 public theorems · 0 definitions · 1,350 lines

Non-asymptotic PAC-Bayes generalization inequalities on general measurable spaces via the Donsker–Varadhan variational formula for Kullback–Leibler divergence `InformationTheory.klDiv`: the master exponential-moment and two-sided PAC-Bayes inequalities, fixed-temperature and dyadic square-root McAllester–Hoeffding bounds for bounded losses, centered second-moment CGF and Bernstein-type importance-weighted PAC-Bayes bounds, self-normalized importance-weighted risk bounds, and a concrete non-uniform two-point witness on `Bool`.

**Main declarations**

- `ProbabilityTheory.donskerVaradhan_integral_le`, `ProbabilityTheory.donskerVaradhan_mul_integral_le`: Donsker–Varadhan variational expectation upper bounds for probability measures with finite relative entropy.
- `ProbabilityTheory.pacBayes_master_exponential`, `ProbabilityTheory.pacBayes_master_abs_exponential`: one- and two-sided master PAC-Bayes exponential-moment inequalities.
- `ProbabilityTheory.pacBayes_hoeffding_abs_fixed_temp`, `ProbabilityTheory.pacBayes_hoeffding_abs_sqrt`: fixed-temperature and temperature-free dyadic square-root Hoeffding–McAllester PAC-Bayes generalization inequalities.
- `ProbabilityTheory.exp_le_one_add_add_sq`, `ProbabilityTheory.log_integral_exp_mul_sub_le_of_nonneg_le`, `ProbabilityTheory.pacBayes_importance_bernstein_fixed_temp`, `ProbabilityTheory.pacBayes_importance_bernstein_sqrt`, `ProbabilityTheory.pacBayes_selfNormalized_importance`: quadratic exponential bound, centered second-moment CGF bound, fixed-temperature and dyadic importance-weighted Bernstein PAC-Bayes inequalities, and self-normalized importance-weighted risk generalization bound.
- `ProbabilityTheory.exists_pacBayes_nontrivial_witness`: non-vacuity witness on `Bool` with non-uniform prior and posterior, strictly positive finite KL divergence, and simultaneous satisfaction of the Hoeffding and self-normalized importance-weighted bounds.

**Sources**: [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Seeger 2003](https://doi.org/10.1162/153244303765208386), *PAC-Bayesian Generalisation Error Bounds for Gaussian Process Classification*; [Dalalyan & Tsybakov 2008](https://doi.org/10.1007/s10994-008-5051-0), *Aggregation by exponential weighting, sharp PAC-Bayesian bounds and sparsity*; [Seldin, Laviolette, Cesa-Bianchi et al. 2012](https://doi.org/10.1109/tit.2012.2211334), *PAC-Bayesian Inequalities for Martingales*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*


### Maurer's Bernoulli-KL PAC-Bayes Generalization Inequality

`PaperLib.Probability.PacBayes.BernoulliKL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/BernoulliKL.lean) · 13 public theorems · 0 definitions · 1,428 lines

This module formalizes Maurer's (2004) non-asymptotic PAC-Bayes-kl generalization bound and its explicit `binaryKLUpperInv` form for `[0, 1]`-valued losses on general measurable spaces:

1. **Stirling and binomial MGF bound**: pointwise Stirling bound on `\binom{N}{m}(m/N)^m(1 - m/N)^{N-m}` and Maurer's `2 * √N` binomial sum estimate for `N ≥ 8`.
2. **Single-hypothesis exponential binary-KL moment bound**: for any `[0, 1]`-valued measurable function `f` and sample size `N ≥ 8`, `∫⁻ x, EReal.exp (N * binaryKL (empiricalExpectation x f) (∫ z, f z ∂P_X)) ∂P_X^⊗N ≤ 2 * √N`.
3. **Posterior Jensen inequality for `binaryKL`**: joint convexity of `binaryKL` over probability measures `Q`.
4. **Simultaneous PAC-Bayes-kl and `binaryKLUpperInv` inequalities**: measurable-event finite-KL form (`pacBayes_binaryKL`), unconditional `ℝ≥0∞` extended form (`pacBayes_binaryKL_top`), unconditional inverse form (`pacBayes_binaryKLInv`), and outer-measure simultaneous bounds (`pacBayes_binaryKL_outer`, `pacBayes_binaryKLInv_outer`).

**Main declarations**

- `ProbabilityTheory.integral_mem_Icc`, `ProbabilityTheory.empiricalExpectation_mem_Icc`
- `ProbabilityTheory.choose_mul_div_pow_le_inv_sqrt_two_pi`, `ProbabilityTheory.sum_choose_mul_div_pow_le_two_mul_sqrt`
- `ProbabilityTheory.lintegral_erealExp_mul_binaryKL_le`, `ProbabilityTheory.lintegral_exp_mul_toReal_binaryKL_le`
- `ProbabilityTheory.binaryKL_integral_le_lintegral`
- `ProbabilityTheory.pacBayes_binaryKL`, `ProbabilityTheory.pacBayes_binaryKL_top`, `ProbabilityTheory.pacBayes_binaryKLInv`, `ProbabilityTheory.pacBayes_binaryKL_outer`, `ProbabilityTheory.pacBayes_binaryKLInv_outer`

**Sources**: [Maurer 2004](https://doi.org/10.48550/arxiv.cs/0411099), *A Note on the PAC Bayesian Theorem*; [Seeger 2003](https://doi.org/10.1162/153244303765208386), *PAC-Bayesian Generalisation Error Bounds for Gaussian Process Classification*; [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Massart 2007](https://doi.org/10.1007/978-3-540-48503-2), *Concentration Inequalities and Model Selection*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*


### Catoni's PAC-Bayes Generalization Inequality

`PaperLib.Probability.PacBayes.Catoni` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/Catoni.lean) · 29 public theorems · 3 definitions · 751 lines

Catoni's nonlinear-temperature PAC-Bayes generalization bound for `[0, 1]`-valued losses on general measurable spaces. Given inverse-temperature parameter `a = λ / N > 0`, the convex Catoni comparison function `Φ_a(p) = -log(1 - p (1 - exp(-a))) / a` on `[0, 1]` and its concave inverse `Φ_a⁻¹(q) = (1 - exp(-a q)) / (1 - exp(-a))` yield a tighter risk-sensitive generalization bound without additive Hoeffding slack `λ / (8 N)` at the cost of a nonlinear inverse transform, together with an extended `WithTop ℝ` inverse `catoniPhiInvTop` covering `klDiv Q P = ∞`, an outer-measure formulation avoiding measurability of the uncountable intersection over posteriors, small-temperature asymptotic convergence `Φ_a⁻¹(q) → q` as `a → 0⁺`, and concrete witnesses.

**Main declarations**

- `ProbabilityTheory.catoniPhi`, `ProbabilityTheory.catoniPhiInv`, `ProbabilityTheory.catoniPhiInvTop`: Catoni's scalar comparison function, its real inverse, and its `WithTop ℝ` extension.
- `ProbabilityTheory.exp_neg_le_one_sub_mul`, `ProbabilityTheory.convexOn_catoniPhi`, `ProbabilityTheory.strictMonoOn_catoniPhi`, `ProbabilityTheory.strictMono_catoniPhiInv`, `ProbabilityTheory.catoniPhiInv_lt_top`, `ProbabilityTheory.monotone_catoniPhiInvTop`, `ProbabilityTheory.catoniPhiInv_comp`, `ProbabilityTheory.catoniPhi_comp_inv`, `ProbabilityTheory.catoniPhi_le_iff`, `ProbabilityTheory.catoniPhi_mem_Icc`, `ProbabilityTheory.tendsto_catoniPhiInv_right`, `ProbabilityTheory.catoniPhiInv_le_div_one_sub_exp`, `ProbabilityTheory.catoniPhiInv_lt_self_of_one_lt`, `ProbabilityTheory.self_lt_catoniPhiInv_of_mem_Ioo`: convexity, monotonicity, inverse identities, order equivalence, strict concavity comparisons, and `a → 0⁺` asymptotics.
- `ProbabilityTheory.pacBayes_catoni`, `ProbabilityTheory.pacBayes_catoni_top`, `ProbabilityTheory.pacBayes_catoni_outer`: Catoni's PAC-Bayes generalization inequality for `klDiv Q P ≠ ∞`, unconditional `WithTop ℝ` extension, and outer-measure lower bound.
- `ProbabilityTheory.exists_pacBayes_catoni_nontrivial_witness`, `ProbabilityTheory.exists_catoniPhiInv_lt_of_unit`: non-uniform two-point PAC-Bayes witness on `Bool` and strict improvement over the fixed-temperature Hoeffding bound on `(0, 1)`.

**Sources**: [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Dalalyan & Tsybakov 2008](https://doi.org/10.1007/s10994-008-5051-0), *Aggregation by exponential weighting, sharp PAC-Bayesian bounds and sparsity*; [Seldin, Laviolette, Cesa-Bianchi et al. 2012](https://doi.org/10.1109/tit.2012.2211334), *PAC-Bayesian Inequalities for Martingales*; [Seeger 2003](https://doi.org/10.1162/153244303765208386), *PAC-Bayesian Generalisation Error Bounds for Gaussian Process Classification*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Massart 2007](https://doi.org/10.1007/978-3-540-48503-2), *Concentration Inequalities and Model Selection*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*


### Catoni Comparator Function and Variational Binary KL Representation

`PaperLib.Probability.PacBayes.CatoniComparator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/CatoniComparator.lean) · 17 public theorems · 1 definitions · 534 lines

The Catoni comparator function (Catoni, 2007) and its core analytic, probabilistic, and information-theoretic properties used in PAC-Bayes generalization bounds:

- `ProbabilityTheory.catoniFunction`: the two-variable comparator `Φ_β(r, s) = -log (1 - (1 - e^(-β)) * s) - β * r`, together with its defining identity `catoniFunction_def`, boundary evaluations (`catoniFunction_zero_left`, `catoniFunction_zero_right`, `catoniFunction_one_right`), and reflection symmetry `catoniFunction_neg_beta`.
- `ProbabilityTheory.one_sub_one_sub_exp_mul_pos`, `ProbabilityTheory.convexOn_catoniFunction`, `ProbabilityTheory.continuousOn_catoniFunction`: strict positivity of the logarithmic argument on `[0, 1]`, joint convexity, and joint continuity on `ℝ × [0, 1]` for all `β : ℝ`.
- `ProbabilityTheory.convexOn_exp_mul_catoniFunction_mean`, `ProbabilityTheory.continuousOn_exp_mul_catoniFunction_mean`: convexity and continuity on the unit hypercube `[0, 1]^m` of the exponentiated comparator applied to the empirical mean.
- `ProbabilityTheory.integral_exp_neg_mul_bernoulliMeasure`, `ProbabilityTheory.integral_exp_catoniFunction_bernoulli_pi`: exact Bernoulli moment generating function identity showing `𝔼[exp(m · Φ_β(r̂, s))] = 1` under `m` i.i.d. `Ber(s)` draws.
- `ProbabilityTheory.catoniFunction_le_binaryKL`, `ProbabilityTheory.catoniFunction_le_zero_of_le`, `ProbabilityTheory.iSup_catoniFunction_pos_eq_zero_of_le`, `ProbabilityTheory.binaryKL_eq_iSup_catoniFunction_of_le`, `ProbabilityTheory.binaryKL_eq_iSup_catoniFunction`: the variational characterization of binary Kullback–Leibler divergence (Foong–Bruinsma–Burt–Turner, 2021, Lemma E.1) showing that `binaryKL r s = ⨆ β : ℝ, ENNReal.ofReal (catoniFunction β r s)` for all `r, s ∈ [0, 1]`, and restricting to `β > 0` recovers `binaryKL r s` precisely when `r ≤ s` while collapsing to `0` for `s ≤ r`.

**Public declarations** (extracted from source; the module docstring lists none)

`catoniFunction`, `catoniFunction_def`, `one_sub_one_sub_exp_mul_pos`, `catoniFunction_zero_left`, `catoniFunction_zero_right`, `catoniFunction_one_right`, `catoniFunction_neg_beta`, `convexOn_catoniFunction`, `continuousOn_catoniFunction`, `convexOn_exp_mul_catoniFunction_mean`, `continuousOn_exp_mul_catoniFunction_mean`, `integral_exp_neg_mul_bernoulliMeasure`, `integral_exp_catoniFunction_bernoulli_pi`, `catoniFunction_le_binaryKL`, `catoniFunction_le_zero_of_le`, `iSup_catoniFunction_pos_eq_zero_of_le`, `binaryKL_eq_iSup_catoniFunction_of_le`, `binaryKL_eq_iSup_catoniFunction`

**Sources**: [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Dalalyan & Tsybakov 2008](https://doi.org/10.1007/s10994-008-5051-0), *Aggregation by exponential weighting, sharp PAC-Bayesian bounds and sparsity*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Massart 2007](https://doi.org/10.1007/978-3-540-48503-2), *Concentration Inequalities and Model Selection*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*


### Sample-Covariance Lower Tails under Marginal `L⁴`–`L²` Hypercontractivity

`PaperLib.Probability.PacBayes.CovarianceLowerTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/CovarianceLowerTail.lean) · 6 public theorems · 2 definitions · 1,154 lines

Uniform non-asymptotic lower-tail concentration for empirical second-moment quadratic forms `(n : ℝ)⁻¹ * ∑ i : Fin n, ⟪X i ω, v⟫ ^ 2` on `EuclideanSpace ℝ (Fin d)` via Gaussian PAC-Bayes variational bounds on symmetrized truncated directional squares (Oliveira 2016):

1. **Symmetrized quadratic truncation and isotropic fourth-moment norm bounds**: `ProbabilityTheory.half_min_add_sq_add_min_sub_sq_le` bounds symmetrized shifts inside a concave quadratic truncation, and `ProbabilityTheory.integral_norm_pow_four_le_of_isotropic_fourth_moment` controls fourth Euclidean norm moments from coordinate fourth moments.
2. **Uniform sample-covariance lower tail for general (possibly singular) covariance laws**: combining Gaussian Donsker–Varadhan smoothing over `Q_u = 𝒩(u, r⁻¹ I_r)`, importance-weighted Bernstein control of the Gaussian truncation remainder, and spectral whitening on the positive eigenspace yields `ProbabilityTheory.oliveira_sampleCov_lower_tail_pi`, `ProbabilityTheory.oliveira_sampleCov_lower_tail`, and `ProbabilityTheory.oliveira_sampleCov_lower_tail_linear`.
3. **Planar spiky sharpness witness**: `ProbabilityTheory.exists_fin_two_spiky_lowerTail_counterexample` exhibits a centered isotropic law on `EuclideanSpace ℝ (Fin 2)` with bounded support and directional fourth moment `2 * n` whose empirical covariance is singular with probability at least `1 / 2`, demonstrating necessity of bounded `L⁴`–`L²` moment ratios.

**Main declarations**

- `ProbabilityTheory.half_min_add_sq_add_min_sub_sq_le`
- `ProbabilityTheory.integral_norm_pow_four_le_of_isotropic_fourth_moment`
- `ProbabilityTheory.oliveira_sampleCov_lower_tail_pi`
- `ProbabilityTheory.oliveira_sampleCov_lower_tail`
- `ProbabilityTheory.oliveira_sampleCov_lower_tail_linear`
- `ProbabilityTheory.exists_fin_two_spiky_lowerTail_counterexample`

**Sources**: [Oliveira 2016](https://doi.org/10.1007/s00440-016-0738-9), *The lower tail of random quadratic forms with applications to ordinary least squares*; [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### PAC-Bayes Margin Derandomization and Heterogeneous-Sample Generalization Bounds

`PaperLib.Probability.PacBayes.MarginDerandomization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/MarginDerandomization.lean) · 25 public theorems · 2 definitions · 1,265 lines

Relative-entropy conditioning inequalities, independent heterogeneous-sample Hoeffding–McAllester PAC-Bayes concentration, multi-class margin loss perturbation stability, and the McAllester–Neyshabur–Bhojanapalli–Srebro PAC-Bayes margin derandomization theorem under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.klDiv_cond_ne_top`, `ProbabilityTheory.toReal_klDiv_cond_le`, `ProbabilityTheory.toReal_klDiv_cond_le_of_one_half_le`: finiteness and linear relative-entropy upper bounds under conditioning `Q[|A]` on a positive-probability measurable event.
- `ProbabilityTheory.indepPopExpectation`, `ProbabilityTheory.indepPopExpectation_def`, `ProbabilityTheory.indepPopExpectation_apply`, `ProbabilityTheory.indepPopExpectation_const_measure`: sample-averaged population expectation across an independent heterogeneous family `𝒟 : Fin n → Measure α`.
- `ProbabilityTheory.pacBayes_hoeffding_indep_fixed_temp`, `ProbabilityTheory.pacBayes_hoeffding_indep_sqrt`: fixed-temperature and temperature-free dyadic square-root Hoeffding–McAllester PAC-Bayes inequalities for independent heterogeneous samples.
- `ProbabilityTheory.marginLoss`, `ProbabilityTheory.marginLoss_def`, `ProbabilityTheory.marginLoss_apply`, `ProbabilityTheory.marginLoss_eq_one_iff`, `ProbabilityTheory.marginLoss_eq_zero_iff`, `ProbabilityTheory.marginLoss_eq_one_iff_le_sup'`, `ProbabilityTheory.marginLoss_mem_Icc`, `ProbabilityTheory.marginLoss_mono`, `ProbabilityTheory.measurable_uncurry_marginLoss`, `ProbabilityTheory.marginLoss_zero_le_half_of_abs_sub_le`, `ProbabilityTheory.marginLoss_half_le_of_abs_sub_le`: multi-class ramp/indicator margin loss, maximum-competitor characterization, measurability, monotonicity, and `ℓ_∞` score-perturbation transfer inequalities.
- `ProbabilityTheory.pacBayes_perturbed_margin_bound`: high-probability margin generalization bound for randomized predictors over independent heterogeneous samples.
- `ProbabilityTheory.pacBayes_margin_derandomization`, `ProbabilityTheory.pacBayes_margin_derandomization_family`: single-prior and finite-family PAC-Bayes margin derandomization bounds for deterministic multi-class predictors (McAllester, COLT 2003; Neyshabur, Bhojanapalli, and Srebro, ICLR 2018).
- `ProbabilityTheory.toReal_klDiv_cond_dirac_mix_exact`, `ProbabilityTheory.exists_marginDerandomization_nontrivial_witness`: exact conditional KL attainment identity showing sharpness of the `-log (Q.real A)` term and a concrete multi-class heterogeneous-sample non-vacuity witness.

**Sources**: [Neyshabur, Bhojanapalli & Srebro 2017](https://doi.org/10.48550/arxiv.1707.09564), *A PAC-Bayesian Approach to Spectrally-Normalized Margin Bounds for Neural Networks*; [Germain, Lacasse, Laviolette et al. 2015](https://doi.org/10.48550/arxiv.1503.08329), *Risk Bounds for the Majority Vote: From a PAC-Bayesian Analysis to a Learning Algorithm*; [Sun, Shawe-Taylor & Mao 2016](https://doi.org/10.1016/j.inffus.2016.09.008), *PAC-Bayes analysis of multi-view learning*; [Seldin, Laviolette, Cesa-Bianchi et al. 2012](https://doi.org/10.1109/tit.2012.2211334), *PAC-Bayesian Inequalities for Martingales*; [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Devroye, Györfi & Lugosi 1996](https://doi.org/10.1007/978-1-4612-0711-5), *A Probabilistic Theory of Pattern Recognition*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Maurer's Convex Dominance Lemma and the Binomial Relative-Entropy MGF Bound

`PaperLib.Probability.PacBayes.MaurerBinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/MaurerBinomial.lean) · 14 public theorems · 1 definitions · 1,296 lines

This module formalizes two foundational non-asymptotic tools in PAC-Bayes generalization theory:

1. **Maurer's convex dominance lemma** (Maurer, 2004): for any continuous convex functional `f : (Fin k → ℝ) → ℝ` on the unit hypercube `[0, 1]^k`, the expectation of `f` under a product of i.i.d. `[0, 1]`-supported probability distributions with mean `p` is bounded above by its expectation under i.i.d. Bernoulli(`p`) random variables.
2. **The Maurer–Germain binomial relative-entropy MGF bound** (Maurer, 2004; Germain et al., 2015): for every sample size `m ≥ 1` and parameter `r ∈ [0, 1]`, `𝔼_{K ~ Bin(m, r)}[exp(m · kl(K / m ‖ r))] ≤ 2 √m`, with equality at `m = 1` for `r ∈ (0, 1)`. Combining the two results yields the same `2 √m` exponential-moment bound for arbitrary i.i.d. `[0, 1]`-valued random variables.

**Main declarations**

- `ProbabilityTheory.integral_mem_unitInterval_of_ae_mem_Icc`, `ProbabilityTheory.integral_id_mem_unitInterval`: the mean of an a.e. `[0, 1]`-valued random variable lies in `[0, 1]`.
- `ProbabilityTheory.integral_convex_pi_le_bernoulli_pi`, `ProbabilityTheory.integral_convex_le_bernoulli_pi`, `ProbabilityTheory.integral_convex_pi_comp_le_bernoulli_pi`: Maurer's convex dominance lemma on product measures on `Fin k → ℝ`, general `iIndepFun` i.i.d. families, and pushforward products `s ↦ (g (s i))_i`.
- `ProbabilityTheory.map_boolToReal_pi_bernoulliMeasure`, `ProbabilityTheory.integral_pi_bernoulliMeasure_real_eq_bool`, `ProbabilityTheory.map_sum_pi_bernoulliMeasure_real`, `ProbabilityTheory.integral_sum_pi_bernoulliMeasure_real`: measure-theoretic bridges between `{0, 1}`-valued real Bernoulli products, `Bool`-valued Bernoulli products, and `binomial m p`.
- `ProbabilityTheory.binomial_klDiv_mgf_sum_le_two_sqrt`, `ProbabilityTheory.binomial_klDiv_mgf_le_two_sqrt`, `ProbabilityTheory.integral_exp_mul_binaryKL_pi_bernoulli_le_two_sqrt`: the Maurer–Germain `2 √m` binomial relative-entropy MGF bound in finite-sum, `binomial m r`, and Bernoulli-product forms.
- `ProbabilityTheory.integral_exp_mul_binaryKL_pi_le_two_sqrt`: Maurer's `2 √m` exponential-moment bound for general i.i.d. `[0, 1]`-valued random variables.
- `ProbabilityTheory.binomial_klDiv_mgf_one_eq_two`: sharpness witness at `m = 1`.

**Sources**: [Maurer 2004](https://doi.org/10.48550/arxiv.cs/0411099), *A Note on the PAC Bayesian Theorem*; [Germain, Lacasse, Laviolette et al. 2015](https://doi.org/10.48550/arxiv.1503.08329), *Risk Bounds for the Majority Vote: From a PAC-Bayesian Analysis to a Learning Algorithm*; [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Massart 2007](https://doi.org/10.1007/978-3-540-48503-2), *Concentration Inequalities and Model Selection*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Lower-Tail Concentration for Empirical PSD Quadratic Forms

`PaperLib.Probability.PacBayes.PsdLowerTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/PsdLowerTail.lean) · 4 public theorems · 0 definitions · 1,470 lines

Uniform non-asymptotic lower-tail concentration for empirical averages of i.i.d. random positive-semidefinite matrices `(d : ℝ)⁻¹ * ∑ ℓ : Fin d, ⟪u, (A ℓ ω).toEuclideanLin u⟫` on `EuclideanSpace ℝ (Fin n)` under uniform directional `L²`–`L¹` hypercontractivity (Oliveira 2016):

1. **Product-measure and general `iIndepFun` PSD quadratic-form lower tails**: `ProbabilityTheory.oliveira_psd_quadratic_lower_tail_pi` and `ProbabilityTheory.oliveira_psd_quadratic_lower_tail` establish with probability at least `1 - δ` simultaneously for all `u : EuclideanSpace ℝ (Fin n)` that `(1 - 7 * h * √((n + 2 * log (2 / δ)) / d)) * ⟪u, Σ u⟫ ≤ d⁻¹ * ∑ ℓ, ⟪u, (A ℓ ω) u⟫`, reducing singular population expectations `Σ` via spectral whitening and combining trace-cutoff truncation with Bennett/Bernstein concentration and Gaussian Donsker–Varadhan smoothing.
2. **Planar non-vacuity and spiky sharpness witnesses**: `ProbabilityTheory.exists_fin_two_psd_lower_tail_witness` constructs a non-degenerate `2 × 2` rank-one PSD matrix law with `Σ = I₂`, `h = 2`, and strictly positive lower-tail bound at `d = 2000`, while `ProbabilityTheory.exists_fin_two_spiky_psd_lower_tail_counterexample` shows that a spiky rank-one PSD law with growing `L²`–`L¹` ratio `√(2 d)` exhibits singular empirical averages with probability at least `1 / 2`.

**Main declarations**

- `ProbabilityTheory.oliveira_psd_quadratic_lower_tail_pi`
- `ProbabilityTheory.oliveira_psd_quadratic_lower_tail`
- `ProbabilityTheory.exists_fin_two_psd_lower_tail_witness`
- `ProbabilityTheory.exists_fin_two_spiky_psd_lower_tail_counterexample`

**Sources**: [Oliveira 2016](https://doi.org/10.1007/s00440-016-0738-9), *The lower tail of random quadratic forms with applications to ordinary least squares*; [Alquier 2024](https://doi.org/10.1561/2200000100), *User-friendly Introduction to PAC-Bayes Bounds*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Rank-One Quadratic Concentration on the Euclidean Unit Ball

`PaperLib.Probability.PacBayes.RankOneQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/RankOneQuadratic.lean) · 7 public theorems · 1 definitions · 1,236 lines

Non-asymptotic rank-aware (`min n d`) concentration inequalities for empirical averages of rank-one positive-semidefinite quadratic forms on `EuclideanSpace ℝ (Fin d)` (Oliveira 2010), built on `PaperLib.Probability.PacBayes.RankOneRademacher`:

1. **Ghost symmetrization and finite downward induction**: `ProbabilityTheory.oliveira_rankOne_quadratic_tail` and `ProbabilityTheory.oliveira_rankOne_quadratic_tail_pi`.
2. **High-probability uniform bounds and expected discrepancy**: `ProbabilityTheory.oliveira_rankOne_quadratic_highProb`, `ProbabilityTheory.oliveira_rankOne_quadratic_highProb_sqrt`, `ProbabilityTheory.oliveira_rankOne_quadratic_highProb_pi`, and `ProbabilityTheory.integral_empiricalQuadDiscrepancy_le`.
3. **Planar Rademacher witness**: `ProbabilityTheory.exists_fin_two_rankOne_and_lowerTail_witness` exhibits a planar Rademacher product law on `EuclideanSpace ℝ (Fin 2)` simultaneously satisfying the bounded-norm and second-moment hypotheses of `oliveira_rankOne_quadratic_tail` and the `L⁴`–`L²` hypercontractivity hypotheses of `oliveira_sampleCov_lower_tail`.

**Main declarations**

- `ProbabilityTheory.oliveira_rankOne_quadratic_tail`
- `ProbabilityTheory.oliveira_rankOne_quadratic_tail_pi`
- `ProbabilityTheory.oliveira_rankOne_quadratic_highProb`
- `ProbabilityTheory.oliveira_rankOne_quadratic_highProb_sqrt`
- `ProbabilityTheory.oliveira_rankOne_quadratic_highProb_pi`
- `ProbabilityTheory.integral_empiricalQuadDiscrepancy_le`
- `ProbabilityTheory.exists_fin_two_rankOne_and_lowerTail_witness`

**Sources**: [Oliveira 2016](https://doi.org/10.1007/s00440-016-0738-9), *The lower tail of random quadratic forms with applications to ordinary least squares*; [Oliveira 2010](https://doi.org/10.1214/ecp.v15-1544), *Sums of random Hermitian matrices and an inequality by Rudelson*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Rank-One Quadratic Discrepancy, Subspace Reduction, and Rademacher Tail Bounds

`PaperLib.Probability.PacBayes.RankOneRademacher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/PacBayes/RankOneRademacher.lean) · 29 public theorems · 3 definitions · 1,350 lines

Core structural ingredients for Oliveira's rank-aware (`min n d`) concentration inequality:

1. **Empirical quadratic discrepancy and sub-exponential layer-cake integration**: `ProbabilityTheory.empiricalQuadDiscrepancy` and `ProbabilityTheory.integral_le_of_measureReal_gt_le_exp`.
2. **Isometric `min (2 * n) d` subspace reduction and Rademacher rank-one difference tail**: `ProbabilityTheory.rademacher_rankOne_diff_tail`.
3. **Outer-product mean operators, measurable unit-ball witnesses, and directional Chebyshev**: `ProbabilityTheory.rankOneOuterMatrix`, `ProbabilityTheory.rankOneOuterMean`, `ProbabilityTheory.empiricalQuadDiscrepancy_pi_eq_norm`, `ProbabilityTheory.exists_measurable_unitBall_witness`, and `ProbabilityTheory.rankOne_cheb_fixed_dir`.

**Main declarations**

- `ProbabilityTheory.empiricalQuadDiscrepancy`, `ProbabilityTheory.empiricalQuadDiscrepancy_def`
- `ProbabilityTheory.empiricalQuadDiscrepancy_nonneg`
- `ProbabilityTheory.abs_empirical_quadForm_sub_le_empiricalQuadDiscrepancy`
- `ProbabilityTheory.integral_le_of_measureReal_gt_le_exp`
- `ProbabilityTheory.rademacher_rankOne_diff_tail`
- `ProbabilityTheory.rankOneOuterMatrix`, `ProbabilityTheory.rankOneOuterMean`
- `ProbabilityTheory.empiricalQuadDiscrepancy_pi_eq_norm`
- `ProbabilityTheory.exists_measurable_unitBall_witness`, `ProbabilityTheory.rankOne_cheb_fixed_dir`

**Sources**: [Oliveira 2016](https://doi.org/10.1007/s00440-016-0738-9), *The lower tail of random quadratic forms with applications to ordinary least squares*; [Oliveira 2010](https://doi.org/10.1214/ecp.v15-1544), *Sums of random Hermitian matrices and an inequality by Rudelson*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


