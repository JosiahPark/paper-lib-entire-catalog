# Feedback Channel

Area `PaperLib.InformationTheory.FeedbackChannel` of DeepMind's PaperLib: 2 modules, 63 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussianFeedback` | 38 | Gaussian Feedback Channels: Linear Estimation, Ternary MAP Decoding, and Block Error Scaling |
| `PamConstellation` | 25 | Unit-Power PAM Constellations, Nearest-Neighbor Detection, and AWGN Symbol Error Probability |

### Gaussian Feedback Channels: Linear Estimation, Ternary MAP Decoding, and Block Error Scaling

`PaperLib.InformationTheory.FeedbackChannel.GaussianFeedback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackChannel/GaussianFeedback.lean) · 38 public theorems · 12 definitions · 591 lines

Flags: 2 formalization caveats

Foundational estimation, detection, and block-error scaling primitives for scalar additive white Gaussian noise (AWGN) channels with feedback:

- **Scalar AWGN linear estimation (LMMSE and MVUE)** and multi-round variance and effective signal-to-noise ratio (SNR) recursions: optimal LMMSE and MVUE gains (`awgnLmmseGain`, `awgnMvueGain`), posterior error variances (`awgnLmmsePostVar`, `awgnMvuePostVar`), exact pushforward residual distributions under `ProbabilityTheory.gaussianReal` (`gaussianReal_lmmse_residual`, `gaussianReal_mvue_residual`), closed-form $r$-round residual variances (`linearFeedbackVarLMMSE`, `linearFeedbackVarMVUE`), and effective $D$-round SNRs (`effectiveSnrLMMSE`, `effectiveSnrMVUE`) with strict LMMSE dominance for $D \ge 2$.
- **Symmetric ternary constellation $\{-1, 0, +1\}$ over AWGN**: prior $\{p/2, 1 - p, p/2\}$, log-likelihood MAP decision threshold `ternaryMapThreshold` with positivity for $p \le 2/3$, three-region MAP decoder `ternaryMapDecoder` (reducing to binary antipodal detection when $p \ge 1$ or $\gamma \le 0$), and exact Gaussian-tail error probability formula `ternaryMapErrProb_eq`.
- **Independent sub-block product error scaling**: $l$-fold block error probability $p_L = 1 - (1 - p_K)^l$ (`productBlockErrProb`), basic bounds and monotonicity, union bound $1 - (1 - p_K)^l \le l\, p_K$, asymptotic limit $p_L \to 1$ as $l \to \infty$, and exact identification with the product-measure event $\exists r \in \mathrm{Fin}\, l,\, \omega_r \in E$ (`measureReal_exists_mem_pi_eq_productBlockErrProb`).

**Main declarations**

- `InformationTheory.awgnLmmseGain`, `InformationTheory.awgnLmmseGain_def`, `InformationTheory.awgnLmmsePostVar`, `InformationTheory.awgnLmmsePostVar_def`, `InformationTheory.awgnLmmsePostVar_pos`, `InformationTheory.awgnLmmsePostVar_eq_div_snr`, `InformationTheory.awgnMvueGain`, `InformationTheory.awgnMvueGain_def`, `InformationTheory.awgnMvuePostVar`, `InformationTheory.awgnMvuePostVar_def`, `InformationTheory.awgnMvuePostVar_pos`, `InformationTheory.gaussianReal_lmmse_residual`, `InformationTheory.gaussianReal_mvue_residual`.
- `InformationTheory.linearFeedbackVarLMMSE`, `InformationTheory.linearFeedbackVarLMMSE_zero`, `InformationTheory.linearFeedbackVarLMMSE_succ`, `InformationTheory.linearFeedbackVarLMMSE_eq`, `InformationTheory.linearFeedbackVarMVUE`, `InformationTheory.linearFeedbackVarMVUE_zero`, `InformationTheory.linearFeedbackVarMVUE_one`, `InformationTheory.linearFeedbackVarMVUE_succ_succ`, `InformationTheory.linearFeedbackVarMVUE_eq_succ`, `InformationTheory.effectiveSnrLMMSE`, `InformationTheory.effectiveSnrLMMSE_def`, `InformationTheory.effectiveSnrMVUE`, `InformationTheory.effectiveSnrMVUE_def`, `InformationTheory.effectiveSnrLMMSE_sub_effectiveSnrMVUE`, `InformationTheory.effectiveSnrMVUE_lt_effectiveSnrLMMSE`.
- `InformationTheory.ternaryMapThreshold`, `InformationTheory.ternaryMapThreshold_def`, `InformationTheory.ternaryMapThreshold_pos_of_le_two_thirds`, `InformationTheory.ternaryMapDecoder`, `InformationTheory.ternaryMapDecoder_def`, `InformationTheory.ternaryMapErrProb`, `InformationTheory.ternaryMapErrProb_def`, `InformationTheory.ternaryMapErrProb_nonneg`, `InformationTheory.ternaryMapErrProb_le_one`, `InformationTheory.ternaryMapErrProb_eq`, `InformationTheory.ternaryMapErrProb_eq_of_le_two_thirds`.
- `InformationTheory.productBlockErrProb`, `InformationTheory.productBlockErrProb_def`, `InformationTheory.productBlockErrProb_zero`, `InformationTheory.productBlockErrProb_one`, `InformationTheory.productBlockErrProb_nonneg`, `InformationTheory.productBlockErrProb_le_one`, `InformationTheory.productBlockErrProb_le_mul`, `InformationTheory.productBlockErrProb_mono_left`, `InformationTheory.productBlockErrProb_mono_right`, `InformationTheory.tendsto_productBlockErrProb_atTop_one`, `InformationTheory.measureReal_exists_mem_pi_eq_productBlockErrProb`.

**Literature-linked results**

- *theorem, exact match* — Schalkwijk-Kailath-type scalar AWGN LMMSE/MVUE gains, posterior variances, recursive SNR growth, ternary MAP decoder, and product block-error probability. (12 declarations; Schalkwijk & Kailath 1966; El Gamal & Kim 2011; Cover & Thomas 2006)
- *theorem, exact match* — Closed-form Gaussian estimation residuals, exponential variance decay (1 + S)^{-r} under linear AWGN feedback, ternary MAP error probability, and product block-error asymptotics. (7 declarations; Schalkwijk & Kailath 1966; El Gamal & Kim 2011)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Schalkwijk & Kailath 1966](https://zbmath.org/0173.21303), *A coding scheme for additive noise channels with feedback. I: No bandwidth constraint*


### Unit-Power PAM Constellations, Nearest-Neighbor Detection, and AWGN Symbol Error Probability

`PaperLib.InformationTheory.FeedbackChannel.PamConstellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FeedbackChannel/PamConstellation.lean) · 25 public theorems · 6 definitions · 539 lines

Flags: 1 formalization caveat

This module develops unit-power $M$-ary and $2^K$-ary pulse-amplitude modulation (PAM) constellations on $\mathbb{R}$, their minimum-distance (maximum-likelihood) threshold detector, and their exact average symbol error probability over an additive white Gaussian noise (AWGN) channel in terms of `ProbabilityTheory.gaussianQ`.

**Main declarations**

- `InformationTheory.pamSpacing`, `InformationTheory.pamSpacing_def`, `InformationTheory.pamSpacing_pos`, `InformationTheory.sq_pamSpacing`, `InformationTheory.pamSpacing_two`: half-spacing $d_M = \sqrt{3 / (M^2 - 1)}$ for unit-average-power $M$-ary PAM.
- `InformationTheory.pamPoint`, `InformationTheory.pamPoint_def`, `InformationTheory.pamPoint_succ_sub`, `InformationTheory.strictMono_pamPoint`, `InformationTheory.pamPoint_rev`, `InformationTheory.pamPoint_two_zero`, `InformationTheory.pamPoint_two_one`: centered constellation points $x_m = (2m + 1 - M)\,d_M$ for $m \in \mathrm{Fin}\,M$.
- `InformationTheory.pamScale`, `InformationTheory.pamScale_def`, `InformationTheory.pamScale_one`, `InformationTheory.pamBinaryPoint`, `InformationTheory.pamBinaryPoint_def`: $K$-bit binary PAM specialization ($M = 2^K$).
- `InformationTheory.sum_odd_centered_sq`, `InformationTheory.avg_pamPoint_sq_eq_one`, `InformationTheory.avg_pamBinaryPoint_sq_eq_one`: unit average symbol energy $\frac{1}{M} \sum_{m=0}^{M-1} x_m^2 = 1$ for all $M \ge 2$ and $K \ge 1$.
- `InformationTheory.pamThreshold`, `InformationTheory.pamThreshold_def`, `InformationTheory.pamNearestIndex`, `InformationTheory.pamNearestIndex_eq_zero_iff`, `InformationTheory.pamNearestIndex_eq_last_iff`, `InformationTheory.pamNearestIndex_eq_interior_iff`, `InformationTheory.measurableSet_pamNearestIndex_ne`, `InformationTheory.measurable_pamNearestIndex`, `InformationTheory.sq_sub_pamPoint_le_of_pamNearestIndex`: midpoint decision thresholds, threshold-counting detector, exact interval characterizations of all $M$ decision regions, Borel measurability, and nearest-neighbor squared-distance optimality.
- `InformationTheory.pamSymbolErrProb_eq_gaussianQ`, `InformationTheory.pamBinarySymbolErrProb_eq_gaussianQ`: exact AWGN average symbol error probability $P_e(M, v) = 2(1 - 1/M)\,Q(d_M / \sqrt{v})$ and its $2^K$-ary specialization.

**Literature-linked results**

- *theorem, exact match* — Unit-average-energy M-PAM spacing √(3/(M² - 1)), constellation points, decision thresholds, and nearest-neighbor ML detector. (6 declarations; Cover & Thomas 2006; Schalkwijk & Kailath 1966)
- *theorem, exact match* — Unit average power normalization, nearest-neighbor optimality, and exact AWGN symbol error probability 2(1 - 1/M) Q(d_min / 2σ). (5 declarations; Cover & Thomas 2006; Schalkwijk & Kailath 1966)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Schalkwijk & Kailath 1966](https://zbmath.org/0173.21303), *A coding scheme for additive noise channels with feedback. I: No bandwidth constraint*


