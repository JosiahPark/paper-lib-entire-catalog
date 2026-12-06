# Channel Coding

Area `PaperLib.InformationTheory.ChannelCoding` of DeepMind's PaperLib: 14 modules, 504 public theorems, 121 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 57 | Discrete Memoryless Channels, Error Exponents, and Bhattacharyya Bounds |
| `BasicExt` | 36 | Random Channel Codes, Maximum-Likelihood Decoding, and Feinstein's Bound |
| `BinaryCrossEntropy` | 62 | Base-2 Binary Cross-Entropy, Posterior Bit Probabilities, and Channel Coding Losses |
| `BinaryHypothesisTesting` | 34 | Binary Hypothesis Testing, Data Processing, and Shannon–Gallager–Berlekamp Bounds |
| `BinarySymmetric` | 47 | Binary Symmetric Channel Undetected Error Probability and Base-2 KL Tail Bounds |
| `ExponentialTilting` | 12 | Exponential Tilting, Jensen–Shannon Yield, and Feinstein Random Coding |
| `Expurgation` | 68 | Pairwise-Independent Random Codebooks and Gallager's Expurgation Method |
| `GallagerRandomCoding` | 19 | Gallager's Error Exponent and Random Coding Theorem |
| `Gaussian` | 18 | Additive White Gaussian Noise Channels, Capacity–Cost Optimality, and CDF Curvature |
| `LayeredCompressForward` | 7 | Layered Ordered-Partition Compress-Forward Coding for Discrete Memoryless Relay Networks |
| `MetaConverse` | 11 | Minimum Type II Error, Neyman–Pearson Threshold Bounds, and the PPV Meta-Converse |
| `RelayCompressForward` | 66 | Compress-Forward Joint Distributions, Ordered Relay Partitions, and Rate Regions |
| `RelayNetwork` | 47 | Discrete Memoryless Relay Networks, Causal Block Codes, and Achievable Rates |
| `SymmetricCapacity` | 20 | Memoryless Block Extensions, Operational Decoder Capacity, and Symmetric Channel Capacity |

### Discrete Memoryless Channels, Error Exponents, and Bhattacharyya Bounds

`PaperLib.InformationTheory.ChannelCoding.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/Basic.lean) · 57 public theorems · 10 definitions · 853 lines

Flags: 3 formalization caveats

Foundational infrastructure for finite-alphabet channel coding: the bridge from discrete channels $W : \alpha \to \mathrm{PMF}(\beta)$ to Markov kernels on discrete measurable spaces, codebooks and maximum-likelihood / general decoders with exact error-probability APIs, the extended base-2 error exponent taking values in $\mathrm{WithTop}\,\mathbb{R}$, the Bhattacharyya coefficient $Z(x, x')$ with its identification with extended Hellinger affinity $H_{1/2}$ and pairwise / concave power-subadditive union bounds on decoding error probabilities, and symmetric $q$-ary channels with binary symmetric channel (BSC) and ML-decoder comparison witnesses.

**Main declarations**

- `InformationTheory.discreteChannelToKernel`, `InformationTheory.discreteChannelToKernel_def`, `InformationTheory.discreteChannelToKernel_apply`, `InformationTheory.instIsMarkovKernelDiscreteChannelToKernel`: conversion from discrete channels $W : \alpha \to \mathrm{PMF}(\beta)$ on discrete measurable spaces to Markov kernels.
- `InformationTheory.IsMLDecoder`, `InformationTheory.decoderErrProb`, `InformationTheory.avgDecoderErrProb`, `InformationTheory.mlErrProb`, `InformationTheory.avgMlErrProb`, `InformationTheory.mlErrProb_eq_one_of_exists_ne_eq`, `InformationTheory.IsMLDecoder.decoderErrProb_le_mlErrProb`, `InformationTheory.IsMLDecoder.avgDecoderErrProb_le_avgMlErrProb`: maximum-likelihood decoders, per-message and average error probabilities, collision degeneracy, and ML optimality.
- `InformationTheory.errExponent`, `InformationTheory.errExponent_zero`, `InformationTheory.errExponent_of_pos`, `InformationTheory.errExponent_nonneg_of_le_one`, `InformationTheory.errExponent_antitone`, `InformationTheory.lt_errExponent_iff`: extended base-2 error exponent in $\mathrm{WithTop}\,\mathbb{R}$ and its threshold equivalence.
- `InformationTheory.bhattacharyyaCoeff`, `InformationTheory.bhattacharyyaCoeff_self`, `InformationTheory.bhattacharyyaCoeff_comm`, `InformationTheory.bhattacharyyaCoeff_le_one`, `InformationTheory.bhattacharyyaCoeff_eq_toReal_ehellingerAffinity`, `InformationTheory.pairwiseMLBound`, `InformationTheory.pairwiseMLBound_le_bhattacharyyaCoeff`, `InformationTheory.mlErrProb_le_sum_pairwiseMLBound`, `InformationTheory.mlErrProb_le_sum_bhattacharyyaCoeff`, `InformationTheory.rpow_sum_le_sum_rpow`, `InformationTheory.mlErrProb_rpow_le_sum_bhattacharyyaCoeff_rpow`, `InformationTheory.decoderErrProb_rpow_le_sum_bhattacharyyaCoeff_rpow`: Bhattacharyya coefficient, equivalence with finite-space Hellinger affinity, pairwise ML bound, concave power subadditivity, and Gallager-style power union bounds.
- `InformationTheory.symChannel`, `InformationTheory.symChannel_apply_self`, `InformationTheory.symChannel_apply_ne`, `InformationTheory.bhattacharyyaCoeff_symChannel_ne`, `InformationTheory.bhattacharyyaCoeff_symChannel_two_ne`, `InformationTheory.exists_symChannel_bool_bhattacharyyaCoeff_four_fifths`, `InformationTheory.exists_symChannel_bool_mlDecoder_comparison`: $q$-ary symmetric channels, closed-form Bhattacharyya coefficients, BSC($1/5$) witness $Z(\mathrm{true}, \mathrm{false}) = 4/5$, and ML vs. suboptimal decoder comparison witness.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Gallager 1965](https://doi.org/10.1109/tit.1965.1053730), *A simple derivation of the coding theorem and some applications*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Random Channel Codes, Maximum-Likelihood Decoding, and Feinstein's Bound

`PaperLib.InformationTheory.ChannelCoding.BasicExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/BasicExt.lean) · 36 public theorems · 11 definitions · 1,060 lines

This module develops measure-theoretic random channel codes on arbitrary measurable spaces, the uniform finite message distribution, induced encoder/channel joint distributions, average error probability, measurable tie-breaking maximum-likelihood decoding, the independent random-codebook ensemble, and Feinstein's / maximum-likelihood random-coding error bound (in both threshold and log-likelihood-ratio forms), together with a non-vacuous witness on `Bool`.

**Main declarations**

- `InformationTheory.uniformFinMeasure`: uniform probability measure `(M₀ : ℝ≥0∞)⁻¹ • Measure.count` on `Fin M₀`.
- `InformationTheory.RandomCode`: data-only structure bundling `seedMeasure : Measure Ω`, `enc : Kernel (Ω × Fin M₀) α`, and `dec : Kernel (Ω × β) (Fin M₀)`.
- `InformationTheory.RandomCode.inputJoint`, `InformationTheory.RandomCode.inputDist`, `InformationTheory.RandomCode.channelJoint`, `InformationTheory.RandomCode.avgErrorProb`: induced input joint law, input marginal, channel joint law, and average error probability, with `RandomCode.map_channelJoint_eq_compProd` showing that the `(α × β)` marginal equals `c.inputDist ⊗ₘ W`.
- `InformationTheory.mlDecoder`, `InformationTheory.measurable_mlDecoder`: measurable smallest-index tie-breaking maximum-likelihood decoder.
- `InformationTheory.randomCodebook`, `InformationTheory.inputDist_randomCodebook`, `InformationTheory.avgErrorProb_randomCodebook_ml_le`, `InformationTheory.avgErrorProb_randomCodebook_ml_log_le`: independent i.i.d. random codebook ensemble and Feinstein / ML random-coding upper bounds.
- `InformationTheory.exists_randomCodebook_bool_witness`: nontrivial binary symmetric channel witness on `Bool` achieving `0 < avgErrorProb < 1` and verifying the Feinstein upper bound.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Polyanskiy, Poor & Verdú 2010](https://doi.org/10.1109/tit.2010.2043769), *Channel coding rate in the finite blocklength regime*; [Verdú & Han 1994](https://doi.org/10.1109/18.335960), *A general formula for channel capacity*; [Gallager 1965](https://doi.org/10.1109/tit.1965.1053730), *A simple derivation of the coding theorem and some applications*


### Base-2 Binary Cross-Entropy, Posterior Bit Probabilities, and Channel Coding Losses

`PaperLib.InformationTheory.ChannelCoding.BinaryCrossEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/BinaryCrossEntropy.lean) · 62 public theorems · 15 definitions · 1,009 lines

Extensions to base-2 binary entropy (`concavity`, lower/upper bounds, continuity), extended base-2 Bernoulli Kullback–Leibler divergence and binary cross-entropy loss on `unitInterval`, exact pointwise Bernoulli cross-entropy decomposition, posterior bit probabilities for bit-vector encoders over arbitrary measurable Markov kernels via Radon–Nikodym disintegration, measurable-singleton Bayes' rule closed forms, and canonical definitions of per-bit and average binary cross-entropy, conditional bit entropy, soft-MAP decoder, and bit error rate.

**Main declarations**

- `InformationTheory.binEntropy2_half`, `binEntropy2_nonneg`, `binEntropy2_le_one`, `binEntropy2_continuous`, `concaveOn_binEntropy2`, `two_mul_le_binEntropy2`, `two_mul_min_le_binEntropy2`, `binEntropy2_min_eq`, `binaryKL2`, `binaryKL2_def`, `binaryKL2_self`, `binaryKL2_eq_zero_iff`, `binaryKL2_symm`, `binaryKL2_zero_right`, `binaryKL2_one_right`, `binaryKL2_of_pos_of_lt_one`, `measurable_binaryKL2`, `bitBCELoss`, `bitBCELoss_def`, `measurable_bitBCELoss`, `mul_bitBCELoss_true_add_mul_bitBCELoss_false`.
- `InformationTheory.uniformBitPMF`, `sum_uniformBitPMF`, `channelMarginalMeasure`, `isProbabilityMeasure_channelMarginalMeasure`, `kappa_absolutelyContinuous_channelMarginalMeasure`, `posteriorBitProb`, `measurable_posteriorBitProb`, `lintegral_posteriorBitProb_disintegration`, `integral_posteriorBitProb_disintegration`, `posteriorBitProb_eq_div_of_singleton`, `coe_posteriorBitProb_eq_div_of_singleton`, `coe_posteriorBitProb_uniformBitPMF_eq_div_of_singleton`.
- `InformationTheory.bitCrossEntropy`, `avgCrossEntropy`, `bitCondEntropy`, `bitCondEntropy_nonneg`, `bitCondEntropy_le_one`, `avgCondEntropy`, `avgCondEntropy_nonneg`, `avgCondEntropy_le_one`, `softMAPDecoder`, `measurable_softMAPDecoder`, `bitErrorRate`, `avgBitErrorRate`, `mapBitErrorRate`, `mapAvgBitErrorRate`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Gallager 1968, *Information Theory and Reliable Communication*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Binary Hypothesis Testing, Data Processing, and Shannon–Gallager–Berlekamp Bounds

`PaperLib.InformationTheory.ChannelCoding.BinaryHypothesisTesting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/BinaryHypothesisTesting.lean) · 34 public theorems · 6 definitions · 1,218 lines

Flags: 1 formalization caveat

Finite-alphabet binary hypothesis testing error probabilities $P_p(D_1)$ and $P_q(D_0)$ (with $D_0 = D_1^{\mathrm{c}}$), the post-processing data-processing lower bound against any discrete stochastic kernel, the likelihood-ratio test Chernoff upper bound, the Shannon–Gallager–Berlekamp (1967, Theorem 5) non-asymptotic lower-bound trade-off across $s \in [0, 1]$, its product-channel max-Chernoff specialization for two codewords on a discrete memoryless channel, and the exact 1-hop binary-input channel error exponent characterization $E(W) = \sup_{s \in [0, 1]} \overline{d}_{\mathrm{C}}(W_0 \Vert W_1, s)$.

**Main declarations**

- `InformationTheory.hypothesisErr0`, `InformationTheory.hypothesisErr1`: false-alarm and missed-detection probabilities $P_p(D_1)$ and $P_q(D_1^{\mathrm{c}})$.
- `InformationTheory.hypothesisErr_le_chernoffCoeff`: likelihood-ratio Chernoff upper bound $P_p(D_1^{\star}) + P_q((D_1^{\star})^{\mathrm{c}}) \le C_s(p \Vert q)$ for all $s \in [0, 1]$.
- `InformationTheory.hypothesisErr_bind_ge_sum_min`: data-processing lower bound for testing through an arbitrary discrete channel `K : X → PMF Y`.
- `InformationTheory.sgb_binary_hypothesis_bound`, `InformationTheory.sgb_binary_hypothesis_neg_log_bound`, `InformationTheory.exists_isMaxOn_chernoffDiv_Icc`, `InformationTheory.neg_log_hypothesisErr_add_le_max_chernoffDiv`: Shannon–Gallager–Berlekamp Theorem 5 exponential and log-error bounds for all $s \in [0, 1]$ and at the Chernoff maximizer.
- `InformationTheory.sgb_product_channel_bound`, `InformationTheory.sgb_product_channel_max_bound`: product-channel fixed-$s$ and max-Chernoff lower bounds for pairs of codewords over `dmcExtend n W`.
- `InformationTheory.binaryOneHopDetErr`, `InformationTheory.binaryOneHopRandErr`, `InformationTheory.natErrExponent`, `InformationTheory.oneHopBinaryChannelExponent`, `InformationTheory.oneHopBinaryChannelExponent_eq_sup_chernoffDiv`: deterministic/randomized 1-hop error reduction and exact 1-hop binary-input channel error exponent formula.
- `InformationTheory.exists_bool_sgb_strict_witness`: concrete witness on `Bool`.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Shannon, Gallager & Berlekamp 1967](https://doi.org/10.1016/s0019-9958(67)90052-6), *Lower bounds to error probability for coding on discrete memoryless channels. I, II*


### Binary Symmetric Channel Undetected Error Probability and Base-2 KL Tail Bounds

`PaperLib.InformationTheory.ChannelCoding.BinarySymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/BinarySymmetric.lean) · 47 public theorems · 7 definitions · 865 lines

This module develops word, shell, and upper-tail error probabilities for the memoryless binary symmetric channel $\mathrm{BSC}(\varepsilon)$, undetected error events and probabilities for bounded-distance decoding of binary linear codes, base-2 binary entropy $H_2$ and base-2 binary Kullback--Leibler divergence $D_2$ with their Bregman identity and interval monotonicity, the Chernoff--Sanov binomial tail inequality $T_{\mathrm{BSC}}(n, \varepsilon; k) \le 2^{-n D_2(p \Vert \varepsilon)}$, and `[Nontrivial]` witnesses on `Fin 3 → ZMod 2`.

**Main declarations**

- `InformationTheory.bscWordProb`, `InformationTheory.bscShellProb`, `InformationTheory.bscTailProb`, `InformationTheory.sum_filter_hammingNorm_bscWordProb`, `InformationTheory.sum_bscShellProb_eq_one`, `InformationTheory.sum_bscWordProb_eq_one`, `InformationTheory.bscTailProb_le_one`, `InformationTheory.bscTailProb_antitone`: channel error word probability, Hamming-weight shell probability, upper-tail probability, binomial partition of unity, and antitonicity in the weight threshold.
- `InformationTheory.undetectedErrorEvent`, `InformationTheory.undetectedErrorProb`, `InformationTheory.mem_undetectedErrorEvent_iff`, `InformationTheory.undetectedErrorProb_eq_sum_balls`, `InformationTheory.undetectedErrorProb_le_bscTailProb`: undetected error event and probability for binary linear codes under bounded-distance decoding of radius `t`, disjoint-ball decomposition when `2 * t + 1 ≤ C.hammingMinDist`, and upper bound by `bscTailProb n ε (t + 1)`.
- `InformationTheory.binEntropy2`, `InformationTheory.binKL2`, `InformationTheory.binEntropy2_eq_logb`, `InformationTheory.binKL2_eq_logb`, `InformationTheory.hasDerivAt_binEntropy2`, `InformationTheory.binKL2_eq_bregman`, `InformationTheory.binKL2_nonneg`, `InformationTheory.binKL2_self`, `InformationTheory.binKL2_eq_zero_iff`, `InformationTheory.binKL2_strictMonoOn_right`, `InformationTheory.binKL2_strictAntiOn_left`: base-2 binary entropy and KL divergence, derivative and Bregman divergence representation, Gibbs nonnegativity and equality characterization, and strict monotonicity on `[q, 1)` and strict antitonicity on `(0, q]`.
- `InformationTheory.two_pow_neg_mul_binKL2_eq`, `InformationTheory.bscTailProb_le_two_pow_neg_mul_binKL2`: base-2 exponential KL identity and the Chernoff--Sanov binomial upper-tail inequality.
- `InformationTheory.undetectedErrorProb_repetitionCode_fin_three`, `InformationTheory.exists_repetitionCode_fin_three_undetectedError_witness`, `InformationTheory.exists_singleParityCheckCode_fin_three_sharpness_witness`: active `[Nontrivial]` witnesses on `TauCeti.repetitionCode (ZMod 2) (Fin 3)` and `TauCeti.singleParityCheckCode (ZMod 2) (Fin 3)` at decoding radius `t = 1`.

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; Gallager 1968, *Information Theory and Reliable Communication*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Exponential Tilting, Jensen–Shannon Yield, and Feinstein Random Coding

`PaperLib.InformationTheory.ChannelCoding.ExponentialTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/ExponentialTilting.lean) · 12 public theorems · 2 definitions · 842 lines

Reusable information-theoretic infrastructure for exponential tilting on finite alphabets, exact Kullback–Leibler divergence formulas and intermediate-value target-divergence existence, quadratic $\chi^2$-style relative-entropy upper bounds and Jensen–Shannon reverse-Pinsker lower bounds under uniform positivity, and Feinstein's single-shot threshold random-coding error bound for arbitrary discrete channels.

**Main declarations**

- `InformationTheory.tiltPartition`, `InformationTheory.tiltPartition_def`, `InformationTheory.tiltPartition_nonneg`, `InformationTheory.tiltPartition_pos`, `InformationTheory.tiltPartition_zero`: exponential-tilt normalizing partition function.
- `InformationTheory.expTilt`, `InformationTheory.expTilt_def`, `InformationTheory.expTilt_apply`, `InformationTheory.toReal_expTilt_apply`, `InformationTheory.expTilt_zero`, `InformationTheory.support_expTilt`, `InformationTheory.klDiv_expTilt_ne_top`, `InformationTheory.toReal_klDiv_expTilt`: exponentially tilted probability mass functions and exact Kullback–Leibler identity.
- `InformationTheory.exists_expTilt_indicator_klDiv_eq`, `InformationTheory.exists_pmf_klDiv_eq_of_card_ge_two`: intermediate-value existence of target-divergence exponential tilts along single-atom indicators and universal minimum-atom solvability.
- `InformationTheory.klFun_le_sq_sub_one`, `InformationTheory.toReal_klDiv_le_inv_mul_tvSq`, `InformationTheory.jensenShannonDiv_ge_mul_klDiv`: quadratic upper bound on `klFun`, minimum-atom $\ell_1^2$ bound on `klDiv`, and Jensen–Shannon Pinsker comparison bound.
- `InformationTheory.exists_code_avgDecoderErrProb_le_of_threshold`: Feinstein's threshold random-coding bound on `InformationTheory.avgDecoderErrProb` for arbitrary non-memoryless discrete channels.

**Sources**: [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Tusnády 1984](https://zbmath.org/?q=an:0547.60004), *Information geometry and alternating minimization procedures*


### Pairwise-Independent Random Codebooks and Gallager's Expurgation Method

`PaperLib.InformationTheory.ChannelCoding.Expurgation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/Expurgation.lean) · 68 public theorems · 7 definitions · 1,384 lines

Flags: 1 formalization caveat

Pairwise-independent random codebook ensembles over finite alphabets, Bhattacharyya moments and positive-overlap mass, auxiliary and blocklength-$n$ expurgated error exponents, Gallager's $s$-moment and Markov tail bounds, existence of finite optimal expurgation orders, Gallager's $2M - 1 \to M$ and Scarlett–Peng–Merhav–Martinez–Guill\'en i F\`abregas's $(1 + \epsilon)M \to M$ deterministic subcode expurgation existence theorems, and concrete $\mathrm{BSC}(1/5)$ and Bernstein parity-triple witnesses.

**Main declarations**

- `InformationTheory.IsPairwiseIndepCodebook`, `InformationTheory.bhattacharyyaMoment`, `InformationTheory.bhattacharyyaPosMass`, `InformationTheory.expurgationAuxExponent`, `InformationTheory.expurgationObj`, `InformationTheory.IsOptimalExpurgationOrder`, `InformationTheory.expurgatedExponent`: pairwise-independent codebook ensembles and expurgation functionals.
- `InformationTheory.integral_bhattacharyyaCoeff_rpow_eq`, `InformationTheory.integral_mlErrProb_rpow_le`, `InformationTheory.integral_decoderErrProb_rpow_le`, `InformationTheory.measureReal_lt_errExponent_ge`, `InformationTheory.ofReal_le_measure_lt_errExponent`: Gallager's $s$-moment bound and Markov tail bound for per-message error exponents.
- `InformationTheory.inv_card_le_sum_sq`, `InformationTheory.sum_sq_le_bhattacharyyaMoment`, `InformationTheory.bhattacharyyaMoment_pos`, `InformationTheory.bhattacharyyaMoment_le_bhattacharyyaPosMass`, `InformationTheory.bhattacharyyaPosMass_pos`, `InformationTheory.tendsto_bhattacharyyaMoment_nhdsGT_zero`, `InformationTheory.continuousOn_expurgationObj`, `InformationTheory.tendsto_expurgationObj_atTop`, `InformationTheory.exists_isOptimalExpurgationOrder`: positivity, small-$s$ limit, continuity, coercivity, and attainment of optimal expurgation orders $\hat{\rho} \ge 1$.
- `InformationTheory.subcode_mlErrProb_le`, `InformationTheory.sum_sq_le_integral_mlErrProb_rpow`, `InformationTheory.integral_mlErrProb_rpow_pos`, `InformationTheory.exists_gallager_expurgation`, `InformationTheory.exists_gallager_expurgation_of_pairwise`, `InformationTheory.exists_refined_expurgation`, `InformationTheory.exists_refined_expurgation_of_pairwise`: deterministic subcode monotonicity, automatic strict moment positivity under pairwise independence, and $2M - 1 \to M$ and $(1 + \epsilon)M \to M$ expurgation existence theorems.
- `InformationTheory.bhattacharyyaMoment_symChannel_bool_uniform`, `InformationTheory.bhattacharyyaPosMass_symChannel_bool_uniform`, `InformationTheory.exists_isOptimalExpurgationOrder_symChannel_bool_uniform`, `InformationTheory.isOptimalExpurgationOrder_symChannel_bool_uniform_bounds`, `InformationTheory.isPairwiseIndepCodebook_xorTriple`, `InformationTheory.exists_gallager_expurgation_xorTriple`: $\mathrm{BSC}(1/5)$ and Bernstein parity-triple non-vacuity and separation witnesses.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Gallager 1965](https://doi.org/10.1109/tit.1965.1053730), *A simple derivation of the coding theorem and some applications*; [Scarlett, Peng, Merhav et al. 2014](https://doi.org/10.1109/tit.2014.2322033), *Expurgated Random-Coding Ensembles: Exponents, Refinements, and Connections*; [Shannon, Gallager & Berlekamp 1967](https://doi.org/10.1016/s0019-9958(67)90052-6), *Lower bounds to error probability for coding on discrete memoryless channels. I, II*


### Gallager's Error Exponent and Random Coding Theorem

`PaperLib.InformationTheory.ChannelCoding.GallagerRandomCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/GallagerRandomCoding.lean) · 19 public theorems · 6 definitions · 1,246 lines

Flags: 2 formalization caveats

Gallager's error exponent $E_0(\rho, \mu_X, w, \nu)$ for general measurable channel transition densities $w : X \to Y \to \mathbb{R}$, nonnegativity and normalization bounds via Jensen's inequality, factorization across $n$-fold memoryless product channels, the canonical tie-breaking maximum-likelihood decoder `mlDecoderOfDensity`, Gallager's random coding upper bound `exists_code_avgErr_le_gallager` on average block decoding error probability for $0 \le \rho \le 1$, specialization `exists_channelBlockCode_avgBlockError_le_gallager` to discrete memoryless channels, and the derivative identity $\left.\frac{\partial}{\partial \rho} E_0(\rho, p, W)\right|_{\rho = 0} = I(p, W) \log 2$ (`hasDerivAt_gallagerE0_zero_discrete`).

**Main declarations**

- `InformationTheory.gallagerInnerIntegral`, `InformationTheory.gallagerIntegral`, `InformationTheory.gallagerE0`: Gallager's inner integral $\int_X w(x, y)^{1/(1+\rho)}\, d\mu_X(x)$, outer integral $\int_Y (\int_X w(x, y)^{1/(1+\rho)}\, d\mu_X(x))^{1+\rho}\, d\nu(y)$, and error exponent $E_0(\rho, \mu_X, w, \nu) = -\log \int_Y (\int_X w(x, y)^{1/(1+\rho)}\, d\mu_X(x))^{1+\rho}\, d\nu(y)$.
- `InformationTheory.gallagerInnerIntegral_zero`, `InformationTheory.gallagerInnerIntegral_nonneg`, `InformationTheory.gallagerIntegral_nonneg`, `InformationTheory.gallagerIntegral_zero`, `InformationTheory.gallagerIntegral_le_one`, `InformationTheory.gallagerE0_zero`, `InformationTheory.gallagerE0_nonneg`: normalization and Jensen bounds for $E_0$.
- `InformationTheory.wProd`, `InformationTheory.gallagerIntegral_wProd`, `InformationTheory.mlDecoderOfDensity`, `InformationTheory.le_mlDecoderOfDensity`, `InformationTheory.mlDecoderOfDensity_le_of_forall_le`, `InformationTheory.measurable_mlDecoderOfDensity`, `InformationTheory.exists_code_avgErr_le_gallager`: $n$-fold product transition densities, canonical tie-breaking ML decoder, and Gallager's random coding theorem for $0 \le \rho \le 1$.
- `InformationTheory.exists_channelBlockCode_avgBlockError_le_gallager`, `InformationTheory.hasDerivAt_gallagerE0_zero_discrete`: discrete memoryless channel specialization and derivative of $E_0$ at $\rho = 0$ recovering mutual information in nats.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Gallager 1965](https://doi.org/10.1109/tit.1965.1053730), *A simple derivation of the coding theorem and some applications*


### Additive White Gaussian Noise Channels, Capacity–Cost Optimality, and CDF Curvature

`PaperLib.InformationTheory.ChannelCoding.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/Gaussian.lean) · 18 public theorems · 2 definitions · 619 lines

This module develops additive white Gaussian noise (AWGN) channels in one and finite dimensions, their product factorization, the single-letter Gaussian capacity–cost theorem, and the convexity/concavity profile of the standard Gaussian cumulative distribution function:

1. **Univariate and multivariate AWGN transition kernels**: `InformationTheory.awgnKernelOne` (`x ↦ gaussianReal x N.toNNReal`) and `InformationTheory.awgnVectorKernel` (`x ↦ multivariateGaussian x ((N.toNNReal : ℝ) • 1)`), with `IsMarkovKernel` instances, exact Lebesgue densities (`gaussianPDFReal` and `(2 * π * N) ^ (-(n : ℝ) / 2) * exp (-‖y - x‖ ^ 2 / (2 * N))`), Gaussian convolution composition, and `Measure.pi` / `Measure.compProd` factorization with additive mutual information.
2. **Gaussian Channel Capacity–Cost Theorem**: `InformationTheory.mutualInfo_awgnKernelOne_le` proving `mutualInfo (P ⊗ₘ awgnKernelOne N) ≤ ENNReal.ofReal ((1 / 2 : ℝ) * Real.log (1 + Γ / N))` for any input probability measure `P` with `∫ x, x ^ 2 ∂P ≤ Γ`, together with exact attainment `InformationTheory.mutualInfo_awgnKernelOne_gaussianReal` at `P = gaussianReal 0 Γ.toNNReal` and strict-vs-equality witness `InformationTheory.exists_mutualInfo_awgnKernelOne_lt_and_eq`.
3. **Standard Gaussian CDF convexity and concavity**: `InformationTheory.convexOn_cdf_gaussianReal_zero_one_Iic`, `InformationTheory.strictConvexOn_cdf_gaussianReal_zero_one_Iic`, `InformationTheory.concaveOn_cdf_gaussianReal_zero_one_Ici`, and `InformationTheory.strictConcaveOn_cdf_gaussianReal_zero_one_Ici`.

**Main declarations**

- `InformationTheory.awgnKernelOne`, `InformationTheory.awgnKernelOne_def`, `InformationTheory.awgnKernelOne_apply`, `InformationTheory.awgnKernelOne_eq_withDensity`, `InformationTheory.awgnKernelOne_comp_eq_conv`, `InformationTheory.awgnKernelOne_comp_gaussianReal`.
- `InformationTheory.awgnVectorKernel`, `InformationTheory.awgnVectorKernel_def`, `InformationTheory.awgnVectorKernel_apply`, `InformationTheory.awgnVectorKernel_eq_withDensity`, `InformationTheory.awgnVectorKernel_eq_map_pi`, `InformationTheory.compProd_awgnVectorKernel_map_eq_pi`, `InformationTheory.mutualInfo_compProd_awgnVectorKernel_pi`.
- `InformationTheory.mutualInfo_awgnKernelOne_le`, `InformationTheory.mutualInfo_awgnKernelOne_gaussianReal`, `InformationTheory.exists_mutualInfo_awgnKernelOne_lt_and_eq`.
- `InformationTheory.convexOn_cdf_gaussianReal_zero_one_Iic`, `InformationTheory.strictConvexOn_cdf_gaussianReal_zero_one_Iic`, `InformationTheory.concaveOn_cdf_gaussianReal_zero_one_Ici`, `InformationTheory.strictConcaveOn_cdf_gaussianReal_zero_one_Ici`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Gallager 1968, *Information Theory and Reliable Communication*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Layered Ordered-Partition Compress-Forward Coding for Discrete Memoryless Relay Networks

`PaperLib.InformationTheory.ChannelCoding.LayeredCompressForward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/LayeredCompressForward.lean) · 7 public theorems · 5 definitions · 736 lines

Single-letter compress-forward achievability along ordered relay partitions for $d$-node discrete memoryless relay networks ($3 \le d$): the Yassaee–Aref ordered-partition compress-forward achievability theorem under average block error, its Markov codebook expurgation upgrade to maximum block error, the exact single-relay ($d = 3$) stage-decoding rate-bound identity and Cover–El Gamal compress-forward specialization, unconditional achievability under trivial (`Subsingleton`) compression alphabets, and two concrete $3$-node binary relay network counterexamples establishing hypothesis sharpness when either the source mutual-information bound or the ordered-partition decodability region constraint is omitted — all proved under standard Lean axioms.

**Main declarations**

- `InformationTheory.yassaee_aref_ordered_partition_cf_achievable`, `InformationTheory.yassaee_aref_ordered_partition_cf_achievable_max`, `InformationTheory.cover_el_gamal_single_relay_cf_achievable`, `InformationTheory.orderedPartitionRateBound_singleRelay_sub_relayCondMI`, `InformationTheory.cf_achievable_of_subsingleton_yhat`, `InformationTheory.exists_sharpness_drop_source_rate`, `InformationTheory.exists_sharpness_drop_partition_region`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Minimum Type II Error, Neyman–Pearson Threshold Bounds, and the PPV Meta-Converse

`PaperLib.InformationTheory.ChannelCoding.MetaConverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/MetaConverse.lean) · 11 public theorems · 2 definitions · 686 lines

This module develops hypothesis-testing lower bounds for channel coding on general measurable spaces using `PaperLib.Probability.Decision.NeymanPearson` and `PaperLib.InformationTheory.ChannelCoding.Basic`:

1. **Minimum Type II error probability**: `InformationTheory.minTypeIIError P Q α`, defined as the infimum of $\beta_\varphi(Q)$ over all randomized tests $\varphi : X \to [0, 1]$ achieving power at least $\alpha$ under $P$, with boundary/boundedness API (`_def`, `nonneg`, `le_one`).
2. **Neyman–Pearson threshold inequalities**: `InformationTheory.sub_measureReal_le_mul_minTypeIIError` and its dominating-measure Radon–Nikodym and `Measure.withDensity` variants (`sub_measureReal_le_mul_minTypeIIError_rnDeriv`, `sub_measureReal_le_mul_minTypeIIError_withDensity`), bounding $\max(0, \alpha - P\{\rho\,q < p\}) \le \rho\,\beta_{1-\alpha}(P, Q)$ for every $\rho > 0$ and $\alpha \le 1$.
3. **Polyanskiy–Poor–Verdú Meta-Converse**: `InformationTheory.RandomCode.one_sub_avgErrorProb_le` and its explicit-PDF version `InformationTheory.RandomCode.one_sub_avgErrorProb_le_of_withDensity`, proving for any random code `c : RandomCode α β Ω M₀` (`0 < M₀`) over a channel `W` with $\mu$-density `w`, any auxiliary probability measure `q` on `β`, and any `0 < ρ`: `max 0 (1 - c.avgErrorProb W - (c.inputDist ⊗ₘ W).real {p | ENNReal.ofReal ρ * q.rnDeriv μ p.2 < ENNReal.ofReal (w p.1 p.2)}) ≤ ρ / (M₀ : ℝ)`.
4. **Witnesses on `Bool` under standard Lean axioms**: `InformationTheory.exists_minTypeIIError_bool_witness` and `InformationTheory.exists_metaConverse_bool_witness` establishing both universal converse lower bound `1 / 2 ≤ c.avgErrorProb Kernel.id` for `M₀ = 4` messages over the 1-bit noiseless channel on `Bool` and exact attainment `avgErrorProb = 1 / 2`.

**Main declarations**

- `InformationTheory.minTypeIIError`, `InformationTheory.minTypeIIError_def`, `InformationTheory.minTypeIIError_nonneg`, `InformationTheory.minTypeIIError_le_one`, `InformationTheory.minTypeIIError_le_testPower`.
- `InformationTheory.sub_measureReal_le_mul_minTypeIIError`, `InformationTheory.sub_measureReal_le_mul_minTypeIIError_rnDeriv`, `InformationTheory.sub_measureReal_le_mul_minTypeIIError_withDensity`.
- `InformationTheory.RandomCode.one_sub_avgErrorProb_le`, `InformationTheory.RandomCode.one_sub_avgErrorProb_le_of_withDensity`.
- `InformationTheory.exists_minTypeIIError_bool_witness`, `InformationTheory.exists_metaConverse_bool_witness`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Polyanskiy, Poor & Verdú 2010](https://doi.org/10.1109/tit.2010.2043769), *Channel coding rate in the finite blocklength regime*; [Yang, Collins, Durisi et al. 2018](https://doi.org/10.1109/tit.2018.2837104), *Beta–Beta Bounds: Finite-Blocklength Analog of the Golden Formula*; [Verdú & Han 1994](https://doi.org/10.1109/18.335960), *A general formula for channel capacity*


### Compress-Forward Joint Distributions, Ordered Relay Partitions, and Rate Regions

`PaperLib.InformationTheory.ChannelCoding.RelayCompressForward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/RelayCompressForward.lean) · 66 public theorems · 30 definitions · 787 lines

Flags: 2 formalization caveats

Single-letter information-theoretic carriers and algebraic infrastructure for compress-forward coding over discrete memoryless $d$-node relay networks ($3 \le d$): factored input and joint distributions (`cfInputPMF`, `cfJointPMF`) with marginals; coordinate-subset dependent product equivalences with `@[simp]` forward and inverse APIs; coordinate projections, single-relay conditional mutual information `relayCondMI`, per-node joint entropies, subset compression-rate sums `rateSum`, and stage conditional entropy `stageCondEntropy`; ordered relay partitions `OrderedRelayPartition` and rate regions (`orderedPartitionRateBound`, `orderedPartitionRateRegion`); and the `Subsingleton`-alphabet convex-combination identity and deterministic-relay `constRelayChannel` domination, proved under standard Lean axioms.

**Main declarations**

- `InformationTheory.cfInputPMF`, `InformationTheory.cfJointPMF`, `InformationTheory.piSubtypeSplitEquiv`, `InformationTheory.piFinsetUnionEquiv`, `InformationTheory.yhatSubUnionEquiv`, `InformationTheory.stageCondEntropy`.
- `InformationTheory.OrderedRelayPartition`, `InformationTheory.orderedPartitionRateBound`, `InformationTheory.orderedPartitionRateRegion`, `InformationTheory.exists_constRelay_channelMutualInfo_ge_of_subsingleton_yhat`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Discrete Memoryless Relay Networks, Causal Block Codes, and Achievable Rates

`PaperLib.InformationTheory.ChannelCoding.RelayNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/RelayNetwork.lean) · 47 public theorems · 13 definitions · 754 lines

Flags: 4 formalization caveats

Discrete memoryless $d$-node relay networks ($3 \le d$) with source, $d - 2$ relays, and destination, strictly causal deterministic $(N, M)$ block codes, recursive and product-form output trajectory `PMF` laws, per-message, average, and maximum block decoding error probabilities, achievable communication rates, Markov half-codebook expurgation, constant-relay reduction to Shannon's point-to-point coding theorem, and source-independent or destination-independent positive-rate impossibility converses, proved under standard Lean axioms.

**Main declarations**

- `InformationTheory.sourceNode`, `InformationTheory.destNode`, `InformationTheory.relayNodes`, `InformationTheory.eq_source_or_mem_relayNodes_or_eq_dest`, `InformationTheory.card_relayNodes`.
- `InformationTheory.RelayNetworkBlockCode`, `InformationTheory.relayStepInput`, `InformationTheory.relayTrajectoryPMF`, `InformationTheory.relayTrajectoryPMF_apply`.
- `InformationTheory.relayCodeWordError`, `InformationTheory.relayCodeWordError_eq_dest_map`, `InformationTheory.relayAvgBlockError`, `InformationTheory.relayMaxBlockError`, `InformationTheory.IsAchievableRelayAvgRate`, `InformationTheory.IsAchievableRelayMaxRate`.
- `InformationTheory.exists_expurgated_relayBlockCode`, `InformationTheory.IsAchievableRelayAvgRate.isAchievableRelayMaxRate_of_lt`, `InformationTheory.constRelayChannel`, `InformationTheory.isAchievableRelayMaxRate_of_constRelay_lt_infoCapacity`.
- `InformationTheory.relayAvgBlockError_eq_of_dest_map_const`, `InformationTheory.not_isAchievableRelayAvgRate_of_source_indep`, `InformationTheory.not_isAchievableRelayAvgRate_of_dest_indep`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*


### Memoryless Block Extensions, Operational Decoder Capacity, and Symmetric Channel Capacity

`PaperLib.InformationTheory.ChannelCoding.SymmetricCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCoding/SymmetricCapacity.lean) · 20 public theorems · 5 definitions · 1,414 lines

This module develops the operational average-error block-coding theory built directly on finite-output discrete channels `W : α → PMF β` and the decoder error functionals `decoderErrProb` and `avgDecoderErrProb`. We define the $n$-fold memoryless product channel `pmfBlockChannel`, achievable communication rates `IsAchievableDecoderAvgRate`, and the operational capacity `decoderAvgCapacity`, establishing universal finite-alphabet boundedness (`R ≤ log₂ |β|`) and nonnegativity on nonempty input alphabets. For arbitrary finite $q$-ary alphabets `α` with `2 ≤ Fintype.card α` and crossover probability `ε ∈ [0, 1 - 1 / |α|]`, we prove uniform random-coding achievability and the Chebyshev–likelihood converse for `symChannel α`, showing that the operational capacity equals `(log₂ |α|) * (1 - H_{|α|}(ε))` bits per channel use. Combining the $q = 2$ specialization with output bit complementation extends the characterization to the entire interval `ε ∈ [0, 1]` for the binary symmetric channel `symChannel Bool`.

**Main declarations**

- `InformationTheory.pmfBlockChannel`, `InformationTheory.pmfBlockChannel_apply`, `InformationTheory.pmfBlockChannel_apply_word`, `InformationTheory.toReal_pmfBlockChannel_apply`: $n$-fold memoryless product extension of a discrete channel `W : α → PMF β`.
- `InformationTheory.IsAchievableDecoderAvgRate`, `InformationTheory.IsAchievableDecoderAvgRate.nonneg`, `InformationTheory.IsAchievableDecoderAvgRate.mono`, `InformationTheory.isAchievableDecoderAvgRate_zero`, `InformationTheory.isAchievableDecoderAvgRate_le_logb_card`, `InformationTheory.bddAbove_isAchievableDecoderAvgRate`, `InformationTheory.decoderAvgCapacity`, `InformationTheory.decoderAvgCapacity_nonneg`: operational achievable rates, output-cardinality rate bound, and operational average-error capacity.
- `InformationTheory.isAchievableDecoderAvgRate_symChannel_of_lt`, `InformationTheory.isAchievableDecoderAvgRate_symChannel_le`, `InformationTheory.decoderAvgCapacity_symChannel`: operational achievability, converse, and exact capacity `(log₂ |α|) * (1 - H_{|α|}(ε))` of $q$-ary symmetric channels on `ε ∈ [0, 1 - 1 / |α|]`.
- `InformationTheory.isAchievableDecoderAvgRate_symChannel_bool_of_lt`, `InformationTheory.isAchievableDecoderAvgRate_symChannel_bool_le`, `InformationTheory.decoderAvgCapacity_symChannel_bool`, `InformationTheory.exists_symChannel_bool_achievable_and_unachievable`: exact operational capacity $1 - H_2(\varepsilon)$ of the binary symmetric channel across $\varepsilon \in [0, 1]$ and concrete achievable / unachievable rate witnesses at $\varepsilon = 1 / 4$.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


