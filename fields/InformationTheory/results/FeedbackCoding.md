# Feedback Coding

Area `PaperLib.InformationTheory.FeedbackCoding` of DeepMind's PaperLib: 9 modules, 283 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BscFeedbackFano` | 23 | BSC(p) Information Quantities, Positive Error Probability, and Fano Feedback Bound |
| `BscFeedbackTree` | 47 | Deterministic BSC(p) Continuation Trees, Shift Calculus, and Bayesian Decomposition |
| `BscProtocol` | 56 | Deterministic and Randomized BSC(p) Feedback Coding Protocols |
| `BurnashevConverse` | 3 | Burnashev's Variable-Length BSC(p) Feedback Converse |
| `BurnashevZigangirov/FixedLength` | 52 | Burnashev--Zigangirov Posterior Core and Fixed-Length Noisy Interval Search |
| `BurnashevZigangirov/VariableLength` | 22 | Variable-Length Burnashev--Zigangirov Noisy Interval Search |
| `NoiseRenewal` | 23 | BSC(p) Noise, Uniform Seed Measures, and Stopping-Time Renewal |
| `NoisySearch` | 32 | Adaptive Noisy Interval Search and Reduction to BSC(p) Feedback Coding |
| `SubmartingaleStopping` | 25 | Bounded-Step Linear-Drift Submartingale Hitting-Time Bounds |

### BSC(p) Information Quantities, Positive Error Probability, and Fano Feedback Bound

`PaperLib.InformationTheory.FeedbackCoding.BscFeedbackFano` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/BscFeedbackFano.lean) · 23 public theorems · 6 definitions · 598 lines

Flags: 2 formalization caveats

This module establishes the information-theoretic quantities and variable-length Fano lower bound for coding over a binary symmetric channel $\mathrm{BSC}(p)$ with noiseless feedback:

1. **Channel capacity, symmetric divergence, and converse constant**: `InformationTheory.bscCapacityBits`, `InformationTheory.bscSymmetricKLBits`, and `InformationTheory.burnashevConverseConst`, with reflection symmetry, closed forms, and strict positivity on $p \in (0, 1/2)$.
2. **Strict positivity of decoding error probability**: `InformationTheory.BscFeedbackCode.errorProb_pos` proves $0 < C.\mathrm{errorProb}\ p$ for every randomized $\mathrm{BSC}(p)$ feedback code with $n \ge 2$, $0 < p < 1$, and finite expected length over an arbitrary shared-randomness probability space $(C.\Omega_0, C.\mu_0)$.
3. **Simplex entropy calculus and Fano variable-length feedback lower bound**: `InformationTheory.bscSimplexEntropy` with one-step Bayesian mutual-information reduction `bscSimplexEntropy_bayes_step` and `InformationTheory.BscFeedbackCode.fano_expectedLength_ge`.

**Public declarations** (extracted from source; the module docstring lists none)

`bscCapacityBits`, `bscCapacityBits_def`, `bscCapacityBits_zero`, `bscCapacityBits_one`, `bscCapacityBits_symm`, `bscCapacityBits_nonneg`, `bscCapacityBits_le_one`, `bscCapacityBits_pos_of_ne_half`, `bscCapacityBits_pos`, `bscSymmetricKLBits`, `bscSymmetricKLBits_def`, `bscSymmetricKLBits_symm`, `bscSymmetricKLBits_eq_binaryKL`, `bscSymmetricKLBits_eq_sub_mul_logb`, `bscSymmetricKLBits_pos`, `burnashevConverseConst`, `burnashevConverseConst_def`, `burnashevConverseConst_pos`, `errorProb_pos`, `bscSimplexEntropy`, `bscSimplexEntropy_def`, `bscSimplexEntropy_nonneg`, `bscSimplexEntropy_uniformPrior`, `bscSimplexEntropy_le_log`, `bscSimplexEntropy_le_log_two_add`, `bscSimplexEntropy_bayes_step`, `fano_expectedLength_ge`

**Literature-linked results**

- *theorem, exact match* — BSC(p) capacity C = 1 - h_2(p), symmetric KL divergence, Burnashev converse constant, and posterior simplex Shannon entropy. (4 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009; Cover & Thomas 2006)
- *theorem, exact match* — Strict positivity of variable-length BSC(p) error probability for p ∈ (0, 1), one-step Bayesian entropy drop, and Fano's variable-length expected-length lower bound with noiseless feedback. (3 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009; Cover & Thomas 2006)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Burnashev 1976](https://zbmath.org/0356.94002), *Information transmission over discrete channels with feedback. Random transmission time*; [Berlin, Nakiboğlu, Rimoldi & Telatar 2009](https://doi.org/10.1109/tit.2009.2021322), *A Simple Converse of Burnashev's Reliability Function*


### Deterministic BSC(p) Continuation Trees, Shift Calculus, and Bayesian Decomposition

`PaperLib.InformationTheory.FeedbackCoding.BscFeedbackTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/BscFeedbackTree.lean) · 47 public theorems · 13 definitions · 981 lines

This module provides the measure-theoretic shift calculus, one-step deterministic continuation-tree semantics, and Bayesian simplex decomposition for variable-length $\mathrm{BSC}(p)$ feedback coding:

1. **Shift calculus on `bscNoiseMeasure`**: `bscNoiseMeasure_lintegral_step`, `bscNoiseMeasure_real_step`, and `bscNoiseMeasure_cylinder_ge`.
2. **Deterministic continuation trees (`DetBscFeedbackCode.stepChild`)**: conditioning on the first channel output `b : Bool` via `firstInput`, `firstStep`, and `stepChild`, with one-step recursions `stepChild_stoppingTime` and `stepChild_estimate`.
3. **Bayesian simplex calculus and randomized joint decomposition**: `bscLh`, `IsBscSimplex`, `uniformBscPrior`, `bscBayesWeight`, `bscBayesPost`, `bscDetExpectedLength`, `bscDetErrorProb`, `bscDetTailProb`, `IsBscFiniteOnSupport`, `det_initDecide_some`, `det_initDecide_none_step`, `detTailProb_le_div`, `le_of_forall_sub_tail_le`, and `BscFeedbackCode.joint_decomposition`.

**Public declarations** (extracted from source; the module docstring lists none)

`bscNoiseMeasure_lintegral_step`, `bscNoiseMeasure_real_step`, `bscNoiseMeasure_cylinder_ge`, `firstInput`, `firstInput_def`, `firstStep`, `firstStep_def`, `stepChild`, `stepChild_initFeedback`, `stepChild_initDecide`, `stepChild_stoppingTime`, `stepChild_estimate`, `bscLh`, `bscLh_def`, `bscLh_apply_self`, `bscLh_apply_not`, `bscLh_nonneg`, `bscLh_le_one`, `bscLh_add`, `min_le_bscLh`, `bscLh_xor_combine`, `IsBscSimplex`, `isBscSimplex_iff`, `IsBscSimplex.nonneg`, `IsBscSimplex.sum_eq_one`, `IsBscSimplex.le_one`, `uniformBscPrior`, `uniformBscPrior_def`, `uniformBscPrior_apply`, `isBscSimplex_uniformBscPrior`, `bscBayesWeight`, `bscBayesWeight_def`, `bscBayesWeight_nonneg`, `bscBayesWeight_add`, `bscBayesWeight_le_one`, `bscBayesPost`, `bscBayesPost_def`, `bscBayesPost_apply`, `bscBayesWeight_mul_bscBayesPost`, `isBscSimplex_bscBayesPost` …

**Literature-linked results**

- *theorem, exact match* — One-step continuation tree child, BSC(p) likelihood, Bayesian posterior update on the message simplex, and deterministic conditional expected length / error probability. (6 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009)
- *theorem, exact match* — One-step shift-disintegration of BSC(p) noise integrals, recursive tree decomposition of stopping times, and joint Bayesian decomposition for randomized feedback codes. (3 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Burnashev 1976](https://zbmath.org/0356.94002), *Information transmission over discrete channels with feedback. Random transmission time*; [Berlin, Nakiboğlu, Rimoldi & Telatar 2009](https://doi.org/10.1109/tit.2009.2021322), *A Simple Converse of Burnashev's Reliability Function*


### Deterministic and Randomized BSC(p) Feedback Coding Protocols

`PaperLib.InformationTheory.FeedbackCoding.BscProtocol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/BscProtocol.lean) · 56 public theorems · 20 definitions · 999 lines

Flags: 1 formalization caveat

This module defines deterministic and randomized variable-length coding protocols over a binary symmetric channel $\mathrm{BSC}(p)$ with noiseless feedback:

1. **Deterministic $\mathrm{BSC}(p)$ feedback codes** (`InformationTheory.DetBscFeedbackCode`): causal encoder `encode` taking `(k, m, X^k, W^{k+1})`, causal receiver `decideOrFeedback` taking `(k, Y^{k+1}, W^{k+1})`, full transcript `trace`, receiver transcript `run`, causality reconstructions (`inputsFromFeedback`, `feedbackFromOutputs`, `decisionAt`), `stoppingTime`, `estimate`, and prefix-filtration stopping-time and measurability API.
2. **Randomized $\mathrm{BSC}(p)$ feedback codes** (`InformationTheory.BscFeedbackCode`): measurable mixtures over `(Ω₀, μ₀)` with finite nonempty feedback alphabet `W`, `jointMeasure`, `errorProb`, `IsFiniteExpectedLength`, `expectedLength`, pair measurability, almost-sure finite termination, and Bochner integrability of `(C.stoppingTime x).toNat`.
3. **Nontrivial witness**: 1-bit uncoded code `uncodedDetBscFeedbackTwo` / `uncodedBscFeedbackTwo` on `Fin 2`, attaining `stoppingTime = 1`, `errorProb p = p`, and `expectedLength p = 1`.

**Main declarations**

- `InformationTheory.DetBscFeedbackCode`, `InformationTheory.DetBscFeedbackCode.trace`, `InformationTheory.DetBscFeedbackCode.run`, `InformationTheory.DetBscFeedbackCode.channelInput`, `InformationTheory.DetBscFeedbackCode.channelOutput`, `InformationTheory.DetBscFeedbackCode.feedbackAt`, `InformationTheory.DetBscFeedbackCode.stoppingTime`, `InformationTheory.DetBscFeedbackCode.estimate`, `InformationTheory.DetBscFeedbackCode.isStoppingTime_stoppingTime`.
- `InformationTheory.BscFeedbackCode`, `InformationTheory.BscFeedbackCode.jointMeasure`, `InformationTheory.BscFeedbackCode.stoppingTime`, `InformationTheory.BscFeedbackCode.estimate`, `InformationTheory.BscFeedbackCode.errorProb`, `InformationTheory.BscFeedbackCode.IsFiniteExpectedLength`, `InformationTheory.BscFeedbackCode.expectedLength`, `InformationTheory.BscFeedbackCode.measurable_run_pair`, `InformationTheory.BscFeedbackCode.measurable_decisionAt_pair`, `InformationTheory.BscFeedbackCode.measurable_stoppingTime_pair`, `InformationTheory.BscFeedbackCode.measurable_estimate_pair`, `InformationTheory.BscFeedbackCode.ae_stoppingTime_lt_top`, `InformationTheory.BscFeedbackCode.integrable_and_integral_stoppingTime_eq_expectedLength`.
- `InformationTheory.uncodedDetBscFeedbackTwo`, `InformationTheory.uncodedBscFeedbackTwo`, `InformationTheory.uncodedBscFeedbackTwo_errorProb`, `InformationTheory.uncodedBscFeedbackTwo_expectedLength`.

**Literature-linked results**

- *theorem, exact match* — Deterministic and randomized variable-length BSC(p) feedback protocols, decision stopping time τ, message estimate, error probability, and expected stopping time E[τ]. (7 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009; Li & El Gamal 2015)
- *theorem, exact match* — Measurability of stopping times and estimates, almost-sure finiteness under finite expected length, and Bochner-Lebesgue expectation identity. (4 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Burnashev 1976](https://zbmath.org/0356.94002), *Information transmission over discrete channels with feedback. Random transmission time*; [Berlin, Nakiboğlu, Rimoldi & Telatar 2009](https://doi.org/10.1109/tit.2009.2021322), *A Simple Converse of Burnashev's Reliability Function*; [Li & El Gamal 2015](https://doi.org/10.1109/tit.2015.2428234), *An Efficient Feedback Coding Scheme With Low Error Probability for Discrete Memoryless Channels*


### Burnashev's Variable-Length BSC(p) Feedback Converse

`PaperLib.InformationTheory.FeedbackCoding.BurnashevConverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/BurnashevConverse.lean) · 3 public theorems · 4 definitions · 986 lines

This module proves Burnashev's non-asymptotic variable-length converse bound for coding over a binary symmetric channel $\mathrm{BSC}(p)$ with noiseless feedback, following Burnashev (1976), *Data transmission over a discrete channel with feedback. Random transmission time*, *Problemy Peredachi Informatsii* 12(4), 10–30, and Berlin, Nakiboğlu, Rimoldi, and Telatar (2009), *A simple converse of Burnashev's reliability function*, *IEEE Trans. Inf. Theory* 55(9), 4074–4080, under standard Lean axioms.

**Main declarations**

- `InformationTheory.BscFeedbackCode.burnashev_expectedLength_gt`: Burnashev's strict two-phase lower bound on `C.expectedLength p` for every randomized $\mathrm{BSC}(p)$ feedback code `C` over $n \ge 2$ messages with $p \in (0, 1/2)$ and finite expected length.
- `InformationTheory.uncodedBscFeedbackTwo_burnashev_witness`: interior non-vacuity witness at $p = 1/4$ on `InformationTheory.uncodedBscFeedbackTwo`.
- `InformationTheory.uncodedBscFeedbackTwo_noiseless_rate_witness`: noiseless-rate sharpness witness at $p = 0$ on `InformationTheory.uncodedBscFeedbackTwo`.

**Literature-linked results**

- *theorem, exact match* — Burnashev's non-asymptotic variable-length converse bound E[τ] > (log_2 M)/C + (log_2(1/P_e))/C_1 - c(p) on BSC(p) with noiseless feedback, following Berlin-Nakiboğlu-Rimoldi-Telatar. (2 declarations; Burnashev 1976; Berlin, Nakiboğlu, Rimoldi & Telatar 2009)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Burnashev 1976](https://zbmath.org/0356.94002), *Information transmission over discrete channels with feedback. Random transmission time*; [Berlin, Nakiboğlu, Rimoldi & Telatar 2009](https://doi.org/10.1109/tit.2009.2021322), *A Simple Converse of Burnashev's Reliability Function*


### Burnashev--Zigangirov Posterior Core and Fixed-Length Noisy Interval Search

`PaperLib.InformationTheory.FeedbackCoding.BurnashevZigangirov.FixedLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/BurnashevZigangirov/FixedLength.lean) · 52 public theorems · 19 definitions · 1,314 lines

This module formalizes the shared Burnashev--Zigangirov (BZ) Bayesian posterior and median core together with the fixed-length BZ adaptive noisy interval search algorithm:

1. **Shared BZ posterior/median core**: uniform prior `bzUniformPrior`, canonical median `bzMedian` (`bzMedian_sum_lt_le`, `bzMedian_sum_le_gt`, `bzMedian_pos`), signed bias functionals (`bzLeftTau`, `bzTau₁`, `bzTau₂`), single-step and iterated BZ updates (`bzPosteriorUpdate`, `bzPosterior`), and canonical MAP decoder `bzArgmax`.
2. **Fixed-length BZ noisy interval search**: mismatch parameter `bzFixedAlpha`, randomized split probability `bzFixedSplitProb`, deterministic/randomized protocols `fixedBZDetNoisySearchCode` and `fixedBZNoisySearchCode`, exact stopping time and expected query count `m`, one-step odds-ratio drift and exponential error probability bounds `fixedBZNoisySearchCode_condErrorProb_le` / `fixedBZNoisySearchCode_avgErrorProb_le`, and a concrete nontrivial witness `fixedBZNoisySearchTwo_witness` (`n = 2`, `p = p' = 1 / 8`, `m = 2`).

**Main declarations**

- `InformationTheory.bzUniformPrior`, `InformationTheory.bzUniformPrior_apply`, `InformationTheory.bzUniformPrior_sum_eq_one`, `InformationTheory.bzUniformPrior_pos`.
- `InformationTheory.bzMedian`, `InformationTheory.bzMedian_sum_lt_le`, `InformationTheory.bzMedian_sum_le_gt`, `InformationTheory.bzMedian_pos`, `InformationTheory.bzMedian_sum_le_pos`.
- `InformationTheory.bzLeftTau`, `InformationTheory.bzTau₁`, `InformationTheory.bzTau₂`, `InformationTheory.bzLeftTau_mem_Icc`, `InformationTheory.bzTau₁_nonneg`, `InformationTheory.bzTau₁_le_one`, `InformationTheory.bzTau₂_pos`, `InformationTheory.bzTau₂_le_one`, `InformationTheory.bzTau₁_add_bzTau₂`.
- `InformationTheory.bzPosteriorUpdate`, `InformationTheory.bzPosteriorUpdate_denom_pos`, `InformationTheory.bzPosteriorUpdate_pos`, `InformationTheory.bzPosteriorUpdate_sum_eq_one`, `InformationTheory.one_sub_bzPosteriorUpdate_eq`.
- `InformationTheory.bzPosterior`, `InformationTheory.bzPosterior_zero`, `InformationTheory.bzPosterior_succ`, `InformationTheory.bzPosterior_pos`, `InformationTheory.bzPosterior_sum_eq_one`, `InformationTheory.bzPosterior_history_prefix`.
- `InformationTheory.bzArgmax`, `InformationTheory.le_bzArgmax`, `InformationTheory.bzArgmax_ne_implies_le_half`.
- `InformationTheory.bzFixedAlpha`, `InformationTheory.bzFixedAlpha_pos`, `InformationTheory.bzFixedAlpha_lt_half`, `InformationTheory.one_sub_bzFixedAlpha_div`, `InformationTheory.bzFixedAlpha_div_one_sub`.
- `InformationTheory.bzFixedSplitProb`, `InformationTheory.bzFixedSplitProb_nonneg`, `InformationTheory.bzFixedSplitProb_le_one`, `InformationTheory.one_sub_bzFixedSplitProb`.
- `InformationTheory.fixedBZDetNoisySearchCode`, `InformationTheory.fixedBZNoisySearchCode`, `InformationTheory.fixedBZDetNoisySearchCode_stoppingTime`, `InformationTheory.fixedBZDetNoisySearchCode_estimate`, `InformationTheory.fixedBZNoisySearchCode_isFixedLength`, `InformationTheory.fixedBZNoisySearchCode_isFiniteCondExpectedQueries`, `InformationTheory.fixedBZNoisySearchCode_condExpectedQueries`, `InformationTheory.fixedBZNoisySearchCode_isFiniteExpectedQueries`, `InformationTheory.fixedBZNoisySearchCode_expectedQueries`, `InformationTheory.fixedBZNoisySearchCode_condErrorProb_le`, `InformationTheory.fixedBZNoisySearchCode_avgErrorProb_le`, `InformationTheory.fixedBZNoisySearchTwo_witness`.

**Literature-linked results**

- *theorem, exact match* — Burnashev-Zigangirov posterior median, multiplicative Bayes update, fixed-length splitting parameter α = √p' / (√p' + √(1 - p')), and fixed-length BZ noisy search code. (8 declarations; Burnashev & Zigangirov 1974)
- *theorem, exact match* — Posterior median bracket bounds and conditional/average exponential error-probability upper bounds for fixed-length Burnashev-Zigangirov noisy interval search. (4 declarations; Burnashev & Zigangirov 1974)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Burnashev & Zigangirov 1974](https://zbmath.org/0327.93036), *On the problem of interval estimation under controlled observations*


### Variable-Length Burnashev--Zigangirov Noisy Interval Search

`PaperLib.InformationTheory.FeedbackCoding.BurnashevZigangirov.VariableLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/BurnashevZigangirov/VariableLength.lean) · 22 public theorems · 12 definitions · 1,473 lines

Flags: 1 formalization caveat

This module formalizes the variable-length Burnashev--Zigangirov (BZ) adaptive noisy interval search algorithm over `Fin n` using the shared BZ posterior/median core from `FixedLength.lean` and the bounded-step linear-drift submartingale hitting-time bounds from `SubmartingaleStopping.lean`:

1. **BZ drift functionals**: `bzRho`, `bzVarSplitProb`, `bzLogOdds` with `bzLogOdds_step_bound` and `bzLogOdds_expectedDrift_ge`.
2. **Variable-length BZ code & bounds**: `vlbzDetNoisySearchCode`, `vlbzNoisySearchCode`, `vlbzNoisySearchCode_condExpectedQueries_le`, `vlbzNoisySearchCode_expectedQueries_le`, `vlbzNoisySearchCode_avgErrorProb_le`, and `vlbzNoisySearchTwo_witness`.

**Main declarations**

- `InformationTheory.bzRho`, `InformationTheory.bzRho_def`, `InformationTheory.bzRho_zero`, `InformationTheory.bzRho_zero_left`, `InformationTheory.bzRho_strictMonoOn`, `InformationTheory.bzRho_monotoneOn`, `InformationTheory.bzRho_add_neg_le_zero`, `InformationTheory.bzRho_sub_neg_pos`, `InformationTheory.bzVarSplitProb`, `InformationTheory.bzVarSplitProb_def`, `InformationTheory.bzVarSplitProb_nonneg`, `InformationTheory.bzVarSplitProb_le_one`, `InformationTheory.bzVarSplitProb_balance`, `InformationTheory.bzVarSplitProb_center_le_zero`, `InformationTheory.bzLogOdds`, `InformationTheory.bzLogOdds_def`, `InformationTheory.bzLogOdds_step_bound`, `InformationTheory.bzLogOdds_expectedDrift_ge`.
- `InformationTheory.vlbzDetNoisySearchCode`, `InformationTheory.vlbzNoisySearchCode`, `InformationTheory.vlbzDetNoisySearchCode_one_stoppingTime`, `InformationTheory.vlbzNoisySearchCode_isFiniteCondExpectedQueries`, `InformationTheory.vlbzNoisySearchCode_isFiniteExpectedQueries`, `InformationTheory.vlbzNoisySearchCode_condExpectedQueries_le`, `InformationTheory.vlbzNoisySearchCode_expectedQueries_le`, `InformationTheory.vlbzNoisySearchCode_avgErrorProb_le`, `InformationTheory.vlbzNoisySearchTwo_witness`.

**Literature-linked results**

- *theorem, exact match* — BZ drift functional ρ(p, x), randomized variable-length split probability, posterior log-odds process, and variable-length BZ noisy search protocol. (5 declarations; Burnashev & Zigangirov 1974; Burnashev 1976)
- *theorem, exact match* — Bounded increments and positive linear drift of the BZ posterior log-odds process, expected query-count upper bounds, and average error guarantee ≤ P_e. (5 declarations; Burnashev & Zigangirov 1974; Burnashev 1976)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Burnashev & Zigangirov 1974](https://zbmath.org/0327.93036), *On the problem of interval estimation under controlled observations*; [Burnashev 1976](https://zbmath.org/0356.94002), *Information transmission over discrete channels with feedback. Random transmission time*


### BSC(p) Noise, Uniform Seed Measures, and Stopping-Time Renewal

`PaperLib.InformationTheory.FeedbackCoding.NoiseRenewal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/NoiseRenewal.lean) · 23 public theorems · 2 definitions · 438 lines

This module develops the product probability spaces and strong Markov renewal tools underlying binary symmetric channel ($\mathrm{BSC}(p)$) feedback coding and adaptive noisy interval search:

1. **$\mathrm{BSC}(p)$ noise and unit seed product measures**: `InformationTheory.bscNoiseMeasure` on `ℕ → Bool` and `InformationTheory.unitSeedMeasure` on `ℕ → unitInterval`, with probability normalization, coordinate mutual independence (`ProbabilityTheory.iIndepFun`), marginal laws, singleton probabilities, and uniform interval CDF evaluation.
2. **Countable stopping-time shift independence on `Measure.infinitePi`**: identification of `ProbabilityTheory.strictPrefixFiltration` with `MeasureTheory.Filtration.piFinset` on `Finset.range k`, and strong Markov renewal for any `ℕ∞`-valued stopping time `τ` adapted to a sub-filtration of `ProbabilityTheory.strictPrefixFiltration` with `∀ᵐ z, τ z < ⊤`, proving event factorization `μ (E ∩ postShift ⁻¹' F) = μ E * μ F`, shift invariance, independence, and `lintegral` / Bochner `integral` / `Integrable` factorization.

**Main declarations**

- `InformationTheory.bscNoiseMeasure`, `InformationTheory.bscNoiseMeasure_def`, `InformationTheory.iIndepFun_bscNoiseMeasure`, `InformationTheory.bscNoiseMeasure_map_eval`, `InformationTheory.isIIDSample_eval_bscNoiseMeasure`, `InformationTheory.bernoulliMeasure_bool_real_singleton_true`, `InformationTheory.bernoulliMeasure_bool_real_singleton_false`, `InformationTheory.bscNoiseMeasure_eval_real_singleton_true`, `InformationTheory.bscNoiseMeasure_eval_real_singleton_false`.
- `InformationTheory.unitSeedMeasure`, `InformationTheory.unitSeedMeasure_def`, `InformationTheory.iIndepFun_unitSeedMeasure`, `InformationTheory.unitSeedMeasure_map_eval`, `InformationTheory.isIIDSample_eval_unitSeedMeasure`, `InformationTheory.unitInterval_volume_real_lt`, `InformationTheory.unitSeedMeasure_eval_real_lt`.
- `InformationTheory.strictPrefixFiltration_eval_eq_piFinset_range`, `InformationTheory.infinitePi_measure_inter_postShift_eq_mul_of_le`, `InformationTheory.infinitePi_measure_inter_postShift_eq_mul`, `InformationTheory.infinitePi_map_postShift`, `InformationTheory.infinitePi_indep_postShift`, `InformationTheory.infinitePi_indepFun_postShift`, `InformationTheory.infinitePi_lintegral_mul_postShift`, `InformationTheory.infinitePi_integral_mul_postShift`, `InformationTheory.infinitePi_integrable_mul_postShift`.

**Literature-linked results**

- *theorem, exact match* — I.i.d. Bernoulli(p) channel noise product measure on ℕ → Bool and i.i.d. Uniform([0, 1]) seed measure on ℕ → unitInterval. (2 declarations; Kallenberg 2021; Durrett 2019)
- *theorem, exact match* — Coordinate independence of the noise and seed spaces and independence/product-expectation renewal across coordinate shifts. (4 declarations; Kallenberg 2021; Durrett 2019)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Durrett 2019](https://doi.org/10.1017/9781108591034), *Probability*; [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*


### Adaptive Noisy Interval Search and Reduction to BSC(p) Feedback Coding

`PaperLib.InformationTheory.FeedbackCoding.NoisySearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/NoisySearch.lean) · 32 public theorems · 24 definitions · 859 lines

Flags: 1 formalization caveat

This module defines deterministic and randomized adaptive noisy interval search schemes and proves their exact reduction to variable-length coding over a $\mathrm{BSC}(p)$ channel with noiseless feedback:

1. **Deterministic and randomized noisy search codes** (`InformationTheory.DetNoisySearchCode`, `InformationTheory.NoisySearchCode`): causal endpoint query protocols over `n` sub-intervals receiving noisy binary comparison responses `xor (decide (j.val ≤ l.val)) (z k)`, cumulative decision status `decisionAt`, query-count stopping time `stoppingTime`, decoded interval `estimate`, conditional/average error probabilities (`condErrorProb`, `avgErrorProb`), conditional/average expected query counts (`condExpectedQueries`, `expectedQueries`, `IsFiniteCondExpectedQueries`, `IsFiniteExpectedQueries`), and fixed-length predicate `IsFixedLength`.
2. **Canonical reduction to $\mathrm{BSC}(p)$ feedback coding** (`DetNoisySearchCode.toDetBscFeedbackCode`, `NoisySearchCode.toBscFeedbackCode`): exact step-by-step correspondence and preservation of `decisionAt`, `stoppingTime`, `estimate`, `jointMeasure`, `errorProb`, `IsFiniteExpectedLength`, and `expectedLength`, plus uniform-prior average error and expected-query decompositions.
3. **Nontrivial witnesses**: fixed-length 1-query midpoint binary search `midpointNoisySearchTwo` on `Fin 2` (`avgErrorProb p = p`, `expectedQueries p = 1`) and variable-length `adaptiveNoisySearchTwo` (`¬ IsFixedLength`, `expectedQueries p ≤ 2`).

**Main declarations**

- `InformationTheory.DetNoisySearchCode`, `InformationTheory.DetNoisySearchCode.history`, `InformationTheory.DetNoisySearchCode.decisionAt`, `InformationTheory.DetNoisySearchCode.stoppingTime`, `InformationTheory.DetNoisySearchCode.estimate`, `InformationTheory.DetNoisySearchCode.isStoppingTime_stoppingTime`, `InformationTheory.DetNoisySearchCode.toDetBscFeedbackCode`, `InformationTheory.DetNoisySearchCode.toDetBscFeedbackCode_decisionAt`, `InformationTheory.DetNoisySearchCode.toDetBscFeedbackCode_stoppingTime`, `InformationTheory.DetNoisySearchCode.toDetBscFeedbackCode_estimate`.
- `InformationTheory.NoisySearchCode`, `InformationTheory.NoisySearchCode.jointMeasure`, `InformationTheory.NoisySearchCode.stoppingTime`, `InformationTheory.NoisySearchCode.estimate`, `InformationTheory.NoisySearchCode.condErrorProb`, `InformationTheory.NoisySearchCode.avgErrorProb`, `InformationTheory.NoisySearchCode.condExpectedQueries`, `InformationTheory.NoisySearchCode.IsFiniteCondExpectedQueries`, `InformationTheory.NoisySearchCode.IsFiniteExpectedQueries`, `InformationTheory.NoisySearchCode.expectedQueries`, `InformationTheory.NoisySearchCode.IsFixedLength`, `InformationTheory.NoisySearchCode.toBscFeedbackCode`, `InformationTheory.NoisySearchCode.toBscFeedbackCode_jointMeasure`, `InformationTheory.NoisySearchCode.toBscFeedbackCode_stoppingTime`, `InformationTheory.NoisySearchCode.toBscFeedbackCode_estimate`, `InformationTheory.NoisySearchCode.toBscFeedbackCode_errorProb`, `InformationTheory.NoisySearchCode.toBscFeedbackCode_isFiniteExpectedLength_iff`, `InformationTheory.NoisySearchCode.toBscFeedbackCode_expectedLength`, `InformationTheory.NoisySearchCode.avgErrorProb_eq_sum_condErrorProb`, `InformationTheory.NoisySearchCode.isFiniteExpectedQueries_iff`, `InformationTheory.NoisySearchCode.expectedQueries_eq_sum_condExpectedQueries`.
- `InformationTheory.midpointDetNoisySearchTwo`, `InformationTheory.midpointDetBscFeedbackTwo`, `InformationTheory.midpointNoisySearchTwo`, `InformationTheory.midpointBscFeedbackTwo`, `InformationTheory.midpointNoisySearchTwo_isFixedLength`, `InformationTheory.midpointNoisySearchTwo_errorProb`, `InformationTheory.midpointNoisySearchTwo_expectedLength`, `InformationTheory.adaptiveDetNoisySearchTwo`, `InformationTheory.adaptiveNoisySearchTwo`, `InformationTheory.adaptiveNoisySearchTwo_not_isFixedLength`.

**Literature-linked results**

- *theorem, exact match* — Adaptive noisy interval search protocols over Fin n and their embedding into variable-length BSC(p) feedback codes. (6 declarations; Burnashev & Zigangirov 1974; Burnashev 1976)
- *theorem, exact match* — Exact preservation of expected query/channel-use count under reduction to BSC(p) feedback coding and uniform-prior averaging identities. (3 declarations; Burnashev & Zigangirov 1974; Burnashev 1976)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Burnashev & Zigangirov 1974](https://zbmath.org/0327.93036), *On the problem of interval estimation under controlled observations*; [Burnashev 1976](https://zbmath.org/0356.94002), *Information transmission over discrete channels with feedback. Random transmission time*


### Bounded-Step Linear-Drift Submartingale Hitting-Time Bounds

`PaperLib.InformationTheory.FeedbackCoding.SubmartingaleStopping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackCoding/SubmartingaleStopping.lean) · 25 public theorems · 5 definitions · 806 lines

This module develops discrete-time first-hitting-time stopping tools for real-valued processes exceeding a threshold `B`, together with bounded-step linear-drift expected hitting-time bounds (global, set-integral on `ℱ 0`-events, and conditional on `ℱ 0`) and a Rademacher random-walk sharpness counterexample showing that the initial condition `X 0 ≤ B + A` cannot be omitted without passing to the positive part `max (B - X 0) 0`.

**Main declarations**

- `MeasureTheory.hittingTimeGe`: first time `k : ℕ` with `B ≤ X k ω` (or `⊤`), with complete API (`hittingTimeGe_def`, `hittingTimeGe_le_coe_iff`, `coe_lt_hittingTimeGe_iff`, `hittingTimeGe_eq_zero_iff`, `hittingTimeGe_ne_top_iff`, `hittingTimeGe_eq_top_iff`, `isStoppingTime_hittingTimeGe`, `lt_of_lt_hittingTimeGe`, `le_stoppedValue_of_hittingTimeGe_ne_top`).
- `MeasureTheory.submartingale_sub_const_mul_of_step_drift`: converts a one-step linear-drift conditional inequality `(fun ω ↦ X k ω + C) ≤ᵐ[μ] μ[X (k + 1) | ℱ k]` into `Submartingale (fun k ω ↦ X k ω - C * (k : ℝ)) ℱ μ`.
- `MeasureTheory.Submartingale.restrict_zero`: restriction of a discrete submartingale to an `ℱ 0`-measurable event `G`.
- `MeasureTheory.stoppedValue_minStoppingTime_le`: a.e. overshoot bound `stoppedValue X (minStoppingTime (hittingTimeGe X B) n) ≤ᵐ[μ] B + A` under `X 0 ≤ B + A` and `A`-bounded steps.
- `MeasureTheory.Submartingale.lintegral_hittingTimeGe_le`, `MeasureTheory.Submartingale.toReal_lintegral_hittingTimeGe_le`, `MeasureTheory.Submartingale.lintegral_hittingTimeGe_ne_top`, `MeasureTheory.Submartingale.ae_lt_top_hittingTimeGe`, `MeasureTheory.Submartingale.integrable_toReal_hittingTimeGe`, `MeasureTheory.Submartingale.integral_toReal_hittingTimeGe_le`: global expected hitting-time bounds and almost-sure finiteness for bounded-step submartingales with linear drift `C > 0`.
- `MeasureTheory.Submartingale.setIntegral_hittingTimeGe_le`, `MeasureTheory.Submartingale.condExp_hittingTimeGe_le`, `MeasureTheory.Submartingale.setIntegral_hittingTimeGe_le_max`, `MeasureTheory.Submartingale.integral_toReal_hittingTimeGe_le_max`, `MeasureTheory.Submartingale.condExp_hittingTimeGe_le_max`: set-integral and `ℱ 0`-conditional expectation hitting-time bounds, including the unconditional `max (B - X 0 ω) 0` version.
- `MeasureTheory.exists_submartingale_hittingTimeGe_nonvacuous`: nontrivial Rademacher-walk positive witness satisfying all hypotheses of `Submartingale.integral_toReal_hittingTimeGe_le` and `Submartingale.condExp_hittingTimeGe_le` with `0 < hittingTimeGe X B` everywhere.
- `MeasureTheory.exists_submartingale_hittingTimeGe_gt_of_lt_X0`: Rademacher-walk sharpness counterexample on `(ℕ → Bool, Measure.infinitePi ...)` showing failure of the linear bound `(B - X 0 + A) / C` when `B + A < X 0`.

**Literature-linked results**

- *theorem, exact match* — First-hitting stopping time τ_B = inf {n : X_n ≥ B} valued in ℕ∞. (1 declaration; Williams 1991; Durrett 2019)
- *theorem, exact match* — Stopping-time measurability, almost-sure finiteness, and global/conditional expected hitting-time upper bounds for bounded-step submartingales with uniform positive drift. (4 declarations; Williams 1991; Durrett 2019)

**Sources**: [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*; [Durrett 2019](https://doi.org/10.1017/9781108591034), *Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


