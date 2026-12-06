# Coin Betting

Area `PaperLib.Statistics.CoinBetting` of DeepMind's PaperLib: 7 modules, 456 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryInverse` | 70 | Binary Relative Entropy Inverses and Analytic Bounds |
| `BinaryInverseTolstikhin` | 31 | Tolstikhin–Seldin Multiplicative Quadratic Binary KL Bounds and Inverses |
| `KrichevskyTrofimov` | 87 | Continuous Coin-Betting Game and the Krichevsky–Trofimov Mixture Forecaster |
| `MixtureMartingale` | 52 | Extended Donsker–Varadhan Inequality, Prior-Mixture Martingales, and Uniform Interval KL |
| `OnlineNewton` | 71 | Online Newton Step Coin Betting and Quadratic Log-Wealth Bounds |
| `Potential` | 68 | Coin-Betting Log-Wealth Potential and Binary Relative Entropy Bridge |
| `PotentialInverse` | 77 | Coin-Betting Log-Wealth Potential Sublevel Inverses and Empirical-Variance Bounds |

### Binary Relative Entropy Inverses and Analytic Bounds

`PaperLib.Statistics.CoinBetting.BinaryInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/BinaryInverse.lean) · 70 public theorems · 4 definitions · 983 lines

Analytic properties of `InformationTheory.binaryKL` on `unitInterval` and its upper and lower sublevel inverses `binaryKLUpperInv` and `binaryKLLowerInv`: monotonicity, joint continuity, right-limit formulas, Pinsker relaxations, and reverse `χ²` variance-dependent width lower bounds.

**Main declarations**

- `InformationTheory.binaryKL_strictAnti_right`, `InformationTheory.binaryKL_strictMono_right`, `InformationTheory.binaryKL_anti_right_of_le`, `InformationTheory.binaryKL_mono_right_of_le`, `InformationTheory.binaryKL_strictAnti_left`, `InformationTheory.binaryKL_strictMono_left`, `InformationTheory.binaryKL_anti_left_of_le`, `InformationTheory.binaryKL_mono_left_of_le`: monotonicity and strict monotonicity of `binaryKL` in both arguments.
- `InformationTheory.continuous_binaryKL_right`, `InformationTheory.isClosed_binaryKL_sublevel`, `InformationTheory.isCompact_binaryKL_sublevel_real`, `InformationTheory.lowerSemicontinuous_binaryKL`, `InformationTheory.binaryKL_le_ofReal_sq_sub_div`: continuity, compactness of sublevels, joint lower semicontinuity, and the reverse `χ²` quadratic upper bound.
- `InformationTheory.binaryKLUpperInv`, `InformationTheory.binaryKLLowerInv`, `InformationTheory.binaryKL_le_iff_mem_Icc`, `InformationTheory.le_binaryKLUpperInv_iff`, `InformationTheory.binaryKLLowerInv_le_iff`, `InformationTheory.binaryKL_binaryKLUpperInv_eq`, `InformationTheory.binaryKL_binaryKLLowerInv_eq`: sublevel inverses, exact `iff` characterizations, reflection symmetry, boundary formulas, and attainment.
- `InformationTheory.binaryKLUpperInv_mono_left`, `InformationTheory.binaryKLLowerInv_mono_left`, `InformationTheory.binaryKLUpperInv_mono_right`, `InformationTheory.binaryKLLowerInv_anti_right`, `InformationTheory.continuous_binaryKLUpperInv`, `InformationTheory.continuous_binaryKLLowerInv`, `InformationTheory.binaryKLUpperInv_eq_sInf_gt`, `InformationTheory.binaryKLLowerInv_eq_sSup_gt`: monotonicity, joint continuity, measurability, and right-limit formulas.
- `InformationTheory.binaryKLUpperInv_le_add_sqrt`, `InformationTheory.sub_sqrt_le_binaryKLLowerInv`, `InformationTheory.le_binaryKLUpperInv_sub`, `InformationTheory.le_sub_binaryKLLowerInv`, `InformationTheory.min_le_binaryKLUpperInv_sub_binaryKLLowerInv`: Pinsker inverse relaxations and variance-dependent width lower bounds.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Waudby-Smith & Ramdas 2023](https://doi.org/10.1093/jrsssb/qkad009), *Estimating means of bounded random variables by betting*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


### Tolstikhin–Seldin Multiplicative Quadratic Binary KL Bounds and Inverses

`PaperLib.Statistics.CoinBetting.BinaryInverseTolstikhin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/BinaryInverseTolstikhin.lean) · 31 public theorems · 0 definitions · 582 lines

This module establishes the symmetric quadratic–binary-KL inequalities of Tolstikhin and Seldin (2013, Lemma 1) on `unitInterval`, the resulting multiplicative-additive upper and lower inverse bounds for `InformationTheory.binaryKL`, `InformationTheory.binaryKLUpperInv`, and `InformationTheory.binaryKLLowerInv`, and endpoint-guarded versions for the real-valued `InformationTheory.binaryKLDiv`.

**Main declarations**

- `InformationTheory.sq_sub_le_two_mul_mul_binaryKL`, `InformationTheory.sq_sub_le_two_mul_mul_binaryKL_left`, `InformationTheory.sq_sub_le_two_mul_mul_binaryKL_of_le`, `InformationTheory.sq_sub_le_two_mul_mul_binaryKL_left_of_le`, `InformationTheory.sq_sub_le_two_mul_one_sub_mul_binaryKL`, `InformationTheory.sq_sub_le_two_mul_one_sub_mul_binaryKL_left`, `InformationTheory.sq_sub_le_two_mul_one_sub_mul_binaryKL_of_le`, `InformationTheory.sq_sub_le_two_mul_one_sub_mul_binaryKL_left_of_le`: symmetric multiplicative quadratic–binary-KL inequalities on `unitInterval`.
- `InformationTheory.le_add_sqrt_add_two_mul_of_binaryKL_le`, `InformationTheory.le_add_sqrt_add_two_mul_of_binaryKL_symm_le`, `InformationTheory.sub_sqrt_le_of_binaryKL_le`, `InformationTheory.sub_sqrt_le_of_binaryKL_symm_le`, `InformationTheory.le_add_sqrt_one_sub_of_binaryKL_le`, `InformationTheory.le_add_sqrt_one_sub_of_binaryKL_symm_le`, `InformationTheory.sub_sqrt_sub_two_mul_le_of_binaryKL_le`, `InformationTheory.sub_sqrt_sub_two_mul_le_of_binaryKL_symm_le`: Tolstikhin–Seldin (2013) Lemma 1 upper and lower bounds for `binaryKL` sublevels.
- `InformationTheory.binaryKLUpperInv_le_add_sqrt_add_two_mul`, `InformationTheory.binaryKLUpperInv_le_add_sqrt_one_sub`, `InformationTheory.sub_sqrt_two_mul_le_binaryKLLowerInv`, `InformationTheory.sub_sqrt_sub_two_mul_le_binaryKLLowerInv`, `InformationTheory.binaryKLUpperInv_sub_binaryKLLowerInv_le_two_mul_sqrt_min`: Tolstikhin–Seldin upper, lower, and width bounds for `binaryKLUpperInv` and `binaryKLLowerInv` (plus `*_of_ne_top` forms for `C : ℝ≥0∞`).
- `InformationTheory.binaryKL_eq_ofReal_binaryKLDiv_of_mem_Icc`, `InformationTheory.binaryKLDiv_upper_le`, `InformationTheory.binaryKLDiv_lower_le`, `InformationTheory.binaryKLDiv_symm_upper_le`, `InformationTheory.binaryKLDiv_symm_lower_le`: guarded real `binaryKLDiv` variants respecting `Real.log (_ / 0) = 0`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Maurer & Pontil 2009](https://doi.org/10.48550/arxiv.0907.3740), *Empirical Bernstein Bounds and Sample Variance Penalization*; [Mhammedi, Grünwald & Guedj 2019](https://arxiv.org/abs/1905.13367), *PAC-Bayes Un-Expected Bernstein Inequality*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Continuous Coin-Betting Game and the Krichevsky–Trofimov Mixture Forecaster

`PaperLib.Statistics.CoinBetting.KrichevskyTrofimov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/KrichevskyTrofimov.lean) · 87 public theorems · 15 definitions · 934 lines

Flags: 4 formalization caveats

Formalizes the continuous coin-betting game on `[-a, b]` (`a, b ≥ 0`) with extended betting fractions in `[-1 / b, 1 / a] ⊆ EReal` (`1 / 0 = +∞`, `0 * ∞ = 0`, `∞ / ∞ = 0 / 0 = 1`), and the Krichevsky–Trofimov (KT) `Beta(1/2, 1/2)` mixture forecaster, its sharp `2 * √T` regret bound, and joint measurability. Substituting `p = sin² θ` converts integrals against `ktDensity` into proper integrals on `[0, π / 2]`; integration by parts and Stirling bounds yield the Wallis–KT monomial lower bound. Expanding `ktIntegrand` over `Finset.powerset (Finset.range t)` gives polynomial joint measurability (without range hypotheses), `ktMixtureProb ∈ (0, 1)`, the telescoping identity `ktWealth a b c T = ENNReal.ofReal (ktDenominator a b c T / π)`, and `ktRegret a b c T ≤ ENNReal.ofReal (2 * √T)` for all `0 ≤ a`, `0 ≤ b` (including `a = b = 0`, avoiding an unused `0 < a + b` hypothesis).

**Public declarations** (extracted from source; the module docstring lists none)

`coinBetDomain`, `coinFactor`, `coinWealth`, `coinOptimalWealth`, `coinRegret`, `ktDensity`, `ktWeight`, `integral_ktDensity_eq_pi`, `ktWeight_succ_left`, `ktWeight_succ_right`, `one_div_two_sqrt_mul_le_ktWeight`, `one_div_two_sqrt_mul_le_integral_ktDensity_div_pi`, `ktIntegrand`, `ktDenominator`, `ktNumerator`, `ktMixtureProb`, `ktBetFraction`, `ktWealth`, `ktRegret`, `coinOptimalWealth_eq_iSup_ktIntegrand`, `ktDenominator_pos`, `ktMixtureProb_mem_Ioo`, `ktBetFraction_mem_Ioo`, `ktBetFraction_mem_coinBetDomain`, `ktWealth_eq_ofReal_ktDenominator_div_pi`, `coinOptimalWealth_le_two_mul_sqrt_mul_ktWealth`, `ktRegret_le_two_mul_sqrt`, `ktRegret_ne_top`, `ktRegret_one_one_le_two_mul_sqrt`, `measurable_coinFactor`, `measurable_coinWealth`, `measurable_ktDenominator`, `measurable_ktNumerator`, `measurable_ktMixtureProb`, `measurable_ktBetFraction`, `measurable_ktWealth`, `ktRegret_one_one_const_one_eq`, `coinWealth_neg_one_const_one_eq_zero`, `coinRegret_neg_one_const_one_eq_top`, `ktRegret_zero_eq_one` …

**Sources**: [Krichevsky & Trofimov 1981](https://doi.org/10.1109/tit.1981.1056331), *The performance of universal encoding*; [Cesa-Bianchi & Lugosi 2006](https://doi.org/10.1017/cbo9780511546921), *Prediction, Learning, and Games*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Krichevskiy 1998](https://doi.org/10.1109/18.651051), *Laplace's law of succession and universal encoding*; [Waudby-Smith & Ramdas 2023](https://doi.org/10.1093/jrsssb/qkad009), *Estimating means of bounded random variables by betting*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*


### Extended Donsker–Varadhan Inequality, Prior-Mixture Martingales, and Uniform Interval KL

`PaperLib.Statistics.CoinBetting.MixtureMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/MixtureMartingale.lean) · 52 public theorems · 6 definitions · 851 lines

Flags: 1 formalization caveat

PAC-Bayesian variational bounds, parameterized prior-mixture martingales, and uniform interval relative entropy for time-uniform coin-betting confidence bands:

- **Extended `ℝ≥0∞` Donsker–Varadhan inequality**: monotone truncation `min (g y) n` over `TauCeti.ofReal_integral_sub_log_integral_exp_le_klDiv` (`ℝ≥0∞`, `EReal`, and finite `ENNReal.ofReal` forms), multiplicative PAC-Bayes corollaries under `EReal.exp (g y) ≤ c * M y` (automatically avoiding `Real.log 0`), and the average-exceeds-infimum lemma.
- **Prior-mixture martingales and Ville's inequality**: `mixtureLProcess π M` and its real projection `mixtureProcess π M`, proved via Tonelli to preserve `IsTestSupermartingale`, `IsEProcess`, and `IsTestMartingale`, coinciding `P`-a.e. with `∫ y, M y n ω ∂π`, with infinite-horizon Ville and coverage bounds on measurable events.
- **Uniform interval probability measure and exact KL divergence**: `uniformIccMeasure a b` on `[a, b]` (Dirac at `a` for `b ≤ a`), Radon–Nikodym density, and exact KL divergence formulas.

**Main declarations**

- `ProbabilityTheory.lintegral_le_klDiv_add_toENNReal_log_lintegral_exp`, `ProbabilityTheory.lintegral_le_klDiv_add_log_lintegral_exp`, `ProbabilityTheory.lintegral_le_klDiv_add_ofReal_log_lintegral_exp`, `ProbabilityTheory.lintegral_le_klDiv_add_toENNReal_log_mul`, `ProbabilityTheory.lintegral_le_klDiv_add_log_add_log`, `ProbabilityTheory.lintegral_le_klDiv_add_ofReal_log_mul`, `ProbabilityTheory.lintegral_le_klDiv_add_ofReal_log_div`, `ProbabilityTheory.exists_mem_le_lintegral_of_ae`, `ProbabilityTheory.exists_mem_le_lintegral`.
- `ProbabilityTheory.mixtureLProcess`, `ProbabilityTheory.mixtureProcess`, `ProbabilityTheory.stronglyAdapted_mixtureProcess`, `ProbabilityTheory.ae_mixtureProcess_eq_integral`, `ProbabilityTheory.lintegral_mixtureLProcess_le_one`, `ProbabilityTheory.lintegral_mixtureLProcess_eq_one`, `ProbabilityTheory.isTestSupermartingale_mixtureProcess`, `ProbabilityTheory.isEProcess_mixtureProcess`, `ProbabilityTheory.isTestMartingale_mixtureProcess`, `ProbabilityTheory.measure_exists_one_div_le_mixtureProcess`, `ProbabilityTheory.measureReal_exists_one_div_le_mixtureProcess`, `ProbabilityTheory.measure_exists_ofReal_one_div_le_mixtureLProcess`, `ProbabilityTheory.one_sub_le_measureReal_forall_mixtureLProcess_lt`, `ProbabilityTheory.one_sub_le_measureReal_forall_mixtureLProcess_le`.
- `ProbabilityTheory.uniformIccMeasure`, `ProbabilityTheory.uniformIccMeasure_eq_withDensity`, `ProbabilityTheory.klDiv_uniformIccMeasure_of_subset`, `ProbabilityTheory.klDiv_uniformIccMeasure_unitInterval`, `ProbabilityTheory.klDiv_uniformIccMeasure_of_le`, `ProbabilityTheory.klDiv_uniformIccMeasure_self_unitInterval`.
- `ProbabilityTheory.klDiv_uniformIccMeasure_half`, `ProbabilityTheory.klDiv_uniformIccMeasure_zero_zero`, `ProbabilityTheory.exists_nontrivial_donsker_varadhan_sharp`, `ProbabilityTheory.exists_nontrivial_mixtureProcess_martingale_and_supermartingale`.

**Sources**: [Donsker & Varadhan 1975](https://doi.org/10.1002/cpa.3160280206), *Asymptotic evaluation of certain markov process expectations for large time, II*; [Robbins 1970](https://doi.org/10.1214/aoms/1177696786), *Statistical Methods Related to the Law of the Iterated Logarithm*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Howard, Ramdas, McAuliffe & Sekhon 2020](https://doi.org/10.1214/18-ps321), *Time-uniform Chernoff bounds via nonnegative supermartingales*


### Online Newton Step Coin Betting and Quadratic Log-Wealth Bounds

`PaperLib.Statistics.CoinBetting.OnlineNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/OnlineNewton.lean) · 71 public theorems · 10 definitions · 1,221 lines

Flags: 3 formalization caveats

Reusable coin-betting infrastructure for the Online Newton Step (ONS) sequential bettor on bounded outcomes `v t ∈ [-1, 1]` over the symmetric betting interval `[-1 / 2, 1 / 2]`:

1. **ONS recursion and betting-game bridges** (`onsEta`, `onsClip`, `onsStep`, `onsState`, `onsBet`, `onsQuadSum`, `onsGrad`, `onsWealth`, `onsLogWealth`): explicit `0`-indexed state recursion starting from `(lam 0, a 0) = (0, 1)` with gradient ascent step `lam (t + 1) = clip_{[-1/2, 1/2]}(lam t + onsEta * z t / a (t + 1))` where `onsEta = 2 / (2 - log 3)` and `z t = v t / (1 + v t * lam t)`, together with `@[simp, grind =]` unfoldings, prefix congruence, `bettingWealthProcess` / `coinWealth` bridges, and measurability / filtration-adaptedness under observable outcome processes.
2. **Cutkosky–Orabona logarithmic regret bound** (`sub_log_one_add_le_expConcave`, `ons_sum_log_sub_onsLogWealth_le_quadSum`, `ons_sum_log_sub_onsLogWealth_le`, `ons_logWealth_ge_sub_twelve_log`, `ons_logWealth_ge_iSup_sub_twelve_log`): proving the `(2 - log 3) / 2`-exp-concavity inequality for `-log(1 + ·)` on `[-1 / 2, 1 / 2]`, the exact logarithmic regret bound `(2 - log 3) / 16 + (2 - log 3)⁻¹ * log (1 + 4 * T)`, and the `12 * log T` relaxation valid for all `T ≥ 2`.
3. **Quadratic hindsight log-wealth lower bounds** (`log_one_add_ge_sub_sq`, `hindsight_logWealth_quad_lower_bound`, `onsWealth_ge_exp_quad_sub_twelve_log`, and explicit self-normalized variance-split bounds): deriving the `(T / 4) * (v̄_T)^2` and `(T / 8) * (v̄_T)^2` quadratic log-wealth bounds for all `[-1, 1]`-valued outcome sequences.
4. **Sharpness and sign-error witnesses** (`exists_ons_sign_flip_decay_and_const_one_growth`, `exists_ons_unit_step_lt_uncorrected_bounds`): exhibiting exponential wealth growth under constant `v = 1` versus exponential decay `(1 / 2) ^ (T - 1)` when subtracting `z t` instead of adding, together with strict `T = 1` counterexamples to unshifted `- log T` and unguarded `(∑ v ^ 2)⁻¹ * exp(...)` lower bounds.

**Main declarations**

- `ProbabilityTheory.onsEta`, `ProbabilityTheory.onsClip`, `ProbabilityTheory.onsStep`, `ProbabilityTheory.onsState`, `ProbabilityTheory.onsBet`, `ProbabilityTheory.onsQuadSum`, `ProbabilityTheory.onsGrad`, `ProbabilityTheory.onsWealth`, `ProbabilityTheory.onsLogWealth`.
- `ProbabilityTheory.onsWealth_eq_bettingWealthProcess`, `ProbabilityTheory.ofReal_onsWealth_eq_coinWealth`, `ProbabilityTheory.measurable_onsBet_comp`, `ProbabilityTheory.stronglyAdapted_onsBet`, `ProbabilityTheory.stronglyAdapted_onsWealth`.
- `ProbabilityTheory.sub_log_one_add_le_expConcave`, `ProbabilityTheory.ons_sum_log_sub_onsLogWealth_le_quadSum`, `ProbabilityTheory.ons_sum_log_sub_onsLogWealth_le`, `ProbabilityTheory.ons_logWealth_ge_sub_twelve_log`, `ProbabilityTheory.ons_logWealth_ge_iSup_sub_twelve_log`.
- `ProbabilityTheory.log_one_add_ge_sub_sq`, `ProbabilityTheory.hindsight_logWealth_quad_lower_bound`, `ProbabilityTheory.ons_logWealth_ge_div_sum_sq_sub_twelve_log`, `ProbabilityTheory.ons_logWealth_ge_quarter_sum_sub_twelve_log`, `ProbabilityTheory.onsWealth_ge_exp_quad_sub_twelve_log`.
- `ProbabilityTheory.exists_ons_sign_flip_decay_and_const_one_growth`, `ProbabilityTheory.exists_ons_unit_step_lt_uncorrected_bounds`.

**Sources**: [Cutkosky & Orabona 2018](https://doi.org/10.48550/arxiv.1802.06293), *Black-Box Reductions for Parameter-free Online Learning in Banach Spaces*; [Hazan, Agarwal & Kale 2007](https://doi.org/10.1007/s10994-007-5016-8), *Logarithmic regret algorithms for online convex optimization*; [Orabona & Pál 2016](https://doi.org/10.48550/arxiv.1602.04128), *Coin Betting and Parameter-Free Online Learning*; [Cesa-Bianchi & Lugosi 2006](https://doi.org/10.1017/cbo9780511546921), *Prediction, Learning, and Games*


### Coin-Betting Log-Wealth Potential and Binary Relative Entropy Bridge

`PaperLib.Statistics.CoinBetting.Potential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/Potential.lean) · 68 public theorems · 3 definitions · 815 lines

Flags: 2 formalization caveats

Formalizes the Orabona–Jun normalized coin-betting log-wealth potential $\Psi(z, \mu)$ and its cumulative form $\psi_T(z, \mu) = T \cdot \Psi(z, \mu)$ for $z : \mathrm{Fin}\,T \to \mathbb{R}$, along with parallel-axis and Popoviciu identities for `ProbabilityTheory.sampleVariance` (reused from `PaperLib.Statistics.Nonparametric.HigherMoments`), Jensen half-interval reductions, rational-grid suprema, joint Borel measurability, quasiconvexity in $\mu$, coordinatewise sample monotonicity, and bridges to `binaryKL`.

**Main declarations**

- `ProbabilityTheory.div_card_sum_sq_sub`, `ProbabilityTheory.inv_mul_sum_sq_sub`, `ProbabilityTheory.sampleVariance_le_mean_mul_one_sub`, `ProbabilityTheory.sampleVariance_le_quarter`, `ProbabilityTheory.sampleVariance_eq_of_binary`.
- `ProbabilityTheory.coinBettingObj`, `ProbabilityTheory.coinLogPotential`, `ProbabilityTheory.coinCumLogPotential`, `ProbabilityTheory.coinLogPotential_symm`, `ProbabilityTheory.coinCumLogPotential_symm`, `ProbabilityTheory.coinCumLogPotential_le_iff`.
- `ProbabilityTheory.avg_log_one_add_mul_sub_le_log_sampleMean`, `ProbabilityTheory.coinLogPotential_sampleMean`, `ProbabilityTheory.coinLogPotential_ne_top_of_mem_Ioo`, `ProbabilityTheory.coinLogPotential_eq_iSup_rat_Ioo`, `ProbabilityTheory.coinLogPotential_eq_iSup_rat`, `ProbabilityTheory.measurable_coinBettingObj`, `ProbabilityTheory.measurable_coinLogPotential`, `ProbabilityTheory.measurable_coinCumLogPotential`.
- `ProbabilityTheory.coinLogPotential_eq_iSup_nonpos_of_sampleMean_le`, `ProbabilityTheory.coinLogPotential_eq_iSup_nonneg_of_le_sampleMean`, `ProbabilityTheory.monotoneOn_coinLogPotential_Icc_one`, `ProbabilityTheory.antitoneOn_coinLogPotential_zero_Icc`, `ProbabilityTheory.quasiconvexOn_coinLogPotential`, `ProbabilityTheory.coinLogPotential_le_of_le_of_sampleMean_le`, `ProbabilityTheory.coinLogPotential_ge_of_le_of_le_sampleMean`.
- `ProbabilityTheory.binaryKL_sampleMean_le_coinLogPotential`, `ProbabilityTheory.coinLogPotential_eq_zero_iff`, `ProbabilityTheory.coinCumLogPotential_eq_zero_iff`, `ProbabilityTheory.coinLogPotential_eq_binaryKL_of_binary`, `ProbabilityTheory.mul_binaryKL_sampleMean_le_coinCumLogPotential`, `ProbabilityTheory.coinCumLogPotential_eq_mul_binaryKL_of_binary`, `ProbabilityTheory.exists_nontrivial_coinLogPotential_pos_and_top`.

**Sources**: [Orabona & Jun 2023](https://doi.org/10.1109/tit.2023.3330187), *Tight Concentrations and Confidence Sequences From the Regret of Universal Portfolio*; [Orabona & Pál 2016](https://doi.org/10.48550/arxiv.1602.04128), *Coin Betting and Parameter-Free Online Learning*; [Waudby-Smith & Ramdas 2023](https://doi.org/10.1093/jrsssb/qkad009), *Estimating means of bounded random variables by betting*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Coin-Betting Log-Wealth Potential Sublevel Inverses and Empirical-Variance Bounds

`PaperLib.Statistics.CoinBetting.PotentialInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/CoinBetting/PotentialInverse.lean) · 77 public theorems · 4 definitions · 915 lines

Formalizes the upper and lower sublevel inverses `coinLogPotentialUpperInv`, `coinLogPotentialLowerInv`, `coinCumLogPotentialUpperInv`, and `coinCumLogPotentialLowerInv` of the Orabona–Jun coin-betting log-wealth potentials: reflection duality, threshold monotonicity, closed sublevel sets (lower semicontinuity) and boundary attainment, coordinatewise sample monotonicity, direct inequality and binary-equality bridges to `InformationTheory.binaryKLUpperInv` and `InformationTheory.binaryKLLowerInv`, Borel measurability under random `[0, 1]^T`-valued samples, and empirical-variance Bernstein upper bounds with matching variance-adaptive width lower bounds.

**Main declarations**

- `coinLogPotentialUpperInv`, `coinLogPotentialLowerInv`, `coinCumLogPotentialUpperInv`, `coinCumLogPotentialLowerInv`, `coinLogPotentialLowerInv_eq_one_sub`, `coinLogPotentialUpperInv_symm`, `coinCumLogPotentialLowerInv_eq_one_sub`, `coinCumLogPotentialUpperInv_symm`.
- `isClosed_coinLogPotential_sublevel`, `coinLogPotential_upperInv_le`, `coinLogPotential_lowerInv_le`, `coinLogPotential_le_iff_mem_Icc`, `coinCumLogPotential_le_iff_mem_Icc`, `coinCumLogPotential_upperInv_le`, `coinCumLogPotential_lowerInv_le`.
- `coinLogPotentialUpperInv_mono_sample`, `coinLogPotentialLowerInv_mono_sample`, `coinCumLogPotentialUpperInv_mono_sample`, `coinCumLogPotentialLowerInv_mono_sample`, `coinLogPotentialUpperInv_le_binaryKLUpperInv`, `binaryKLLowerInv_le_coinLogPotentialLowerInv`, `coinLogPotentialUpperInv_eq_binaryKLUpperInv_of_binary`, `coinLogPotentialLowerInv_eq_binaryKLLowerInv_of_binary`.
- `measurable_coinLogPotentialUpperInv_comp`, `measurable_coinLogPotentialLowerInv_comp`, `measurable_coinCumLogPotentialUpperInv_comp`, `measurable_coinCumLogPotentialLowerInv_comp`.
- `abs_sub_sampleMean_le_of_coinLogPotential_le`, `coinCumLogPotentialUpperInv_sub_sampleMean_le`, `sampleMean_sub_coinCumLogPotentialLowerInv_le`, `coinLogPotential_add_le_of_le_sampleVariance_div`, `le_coinLogPotentialUpperInv_sub_sampleMean`, `two_mul_min_le_coinLogPotentialUpperInv_sub_lowerInv`, `two_mul_min_le_coinCumLogPotentialUpperInv_sub_lowerInv`, `exists_nontrivial_coinLogPotential_witness`.

**Sources**: [Waudby-Smith & Ramdas 2023](https://doi.org/10.1093/jrsssb/qkad009), *Estimating means of bounded random variables by betting*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Cesa-Bianchi & Lugosi 2006](https://doi.org/10.1017/cbo9780511546921), *Prediction, Learning, and Games*; [Maurer & Pontil 2009](https://doi.org/10.48550/arxiv.0907.3740), *Empirical Bernstein Bounds and Sample Variance Penalization*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


