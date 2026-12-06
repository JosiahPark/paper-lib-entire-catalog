# Transformer

Area `PaperLib.NumericalAnalysis.Transformer` of DeepMind's PaperLib: 10 modules, 650 public theorems, 218 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Architecture` | 88 | Transformer Encoder-Decoder Architecture |
| `Attention` | 65 | Scaled Dot-Product and Multi-Head Attention |
| `ContextualMapping` | 58 | Selective-Shift Broadcast, Contextual Hash Mapping, and Tokenwise Value Lookup |
| `Diffusion` | 50 | Pre-Normalization Diffusion Transformer Blocks and Steered Stacks |
| `GridQuantization` | 22 | Coordinatewise Grid Quantization and Base-`K` Out-of-Bounds Token Packing |
| `LipschitzSensitivity` | 19 | Softmax Lipschitz Continuity and Single-Head Attention Perturbation Sensitivity |
| `MatrixResidual` | 150 | Matrix-Column Residual Transformers, Diamond-Free Frobenius Bounds, and Softmax Lipschitzity |
| `PiecewiseLinearBlocks` | 84 | Piecewise-Linear Residual ReLU Blocks and One-Dimensional Gadgets |
| `ResidualSoftmax` | 75 | Residual Softmax Attention and Transformer Blocks |
| `UniversalApproximation` | 39 | Universal Approximation of Sequence-to-Sequence Functions by Transformers |

### Transformer Encoder-Decoder Architecture

`PaperLib.NumericalAnalysis.Transformer.Architecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/Architecture.lean) · 88 public theorems · 38 definitions · 985 lines

Flags: 3 formalization caveats

This module formalizes layer normalization, positionwise feed-forward and residual sublayers, encoder and decoder layers and stacks, and the full sequence-to-sequence Transformer encoder-decoder architecture with sigmoid output bounds, `ContDiff` smoothness, and exact autoregressive causal invariance:

1. **Layer normalization (`coordMean`, `coordVar`, `layerNorm`, `LayerNormAffine`)**: per-token mean and variance, affine normalization `(γ, β)`, `0 < coordVar x + eps` (`0 < eps`), `ContDiff ℝ r` smoothness, shift invariance (`0 < d`), zero-sum centering (`0 < d`), and `ℓ²` norm bound `‖WithLp.toLp 2 (layerNorm eps 1 0 x)‖ ≤ √d` (`0 < eps`).
2. **Feed-forward and residual sublayers (`residualSublayer`, `residualSublayerSeq`, `FeedForwardSublayer`)**: Post-LN residual wrappers `norm (x + sub)` and two-layer positionwise networks `fc2 ∘ act ∘ fc1`, with `ContDiff ℝ r` smoothness.
3. **Encoder and decoder layers and stacks (`TransformerEncoderLayer`, `TransformerDecoderLayer`)**: Post-LN encoder blocks (`fullMask m m`), Post-LN decoder blocks (`causalMask m` self-attention and `fullMask m n` cross-attention), `List` stacks `evalStack`, joint `ContDiff ℝ r` smoothness, and causal invariance `eval_causal_congr` / `evalStack_causal_congr`.
4. **Full encoder-decoder Transformer (`SequenceTransformer`)**: affine embeddings, additive positional encodings, encoder/decoder stacks, linear output `eval`, sigmoid output `evalSigmoid` in `(0, 1)` (`[0, 1]`), joint `ContDiff ℝ r` and `ContDiff ℝ ⊤` (`Real.tanh`) smoothness, and exact causal invariance.
5. **Non-vacuity witness (`exists_sequenceTransformer_evalSigmoid_causal_invariant`)**: nontrivial `SequenceTransformer 2 2 2 1 2 2 2 2 2` with `Real.tanh` and `eps = 1`.

**Main declarations**

- `NeuralNetwork.coordMean`, `NeuralNetwork.coordMean_def`, `NeuralNetwork.coordMean_add_const`, `NeuralNetwork.contDiff_coordMean`, `NeuralNetwork.coordVar`, `NeuralNetwork.coordVar_def`, `NeuralNetwork.coordVar_nonneg`, `NeuralNetwork.coordVar_add_pos`, `NeuralNetwork.coordVar_add_const`, `NeuralNetwork.contDiff_coordVar`.
- `NeuralNetwork.layerNorm`, `NeuralNetwork.layerNorm_def`, `NeuralNetwork.layerNorm_apply`, `NeuralNetwork.contDiff_layerNorm`, `NeuralNetwork.layerNorm_add_const`, `NeuralNetwork.sum_layerNorm_unit_eq_zero`, `NeuralNetwork.norm_toLp_layerNorm_unit_le`, `NeuralNetwork.LayerNormAffine`, `NeuralNetwork.LayerNormAffine.eval`, `NeuralNetwork.LayerNormAffine.contDiff_eval`.
- `NeuralNetwork.residualSublayer`, `NeuralNetwork.residualSublayerSeq`, `NeuralNetwork.FeedForwardSublayer`, `NeuralNetwork.FeedForwardSublayer.eval`, `NeuralNetwork.FeedForwardSublayer.evalSeq`, `NeuralNetwork.FeedForwardSublayer.contDiff_eval`, `NeuralNetwork.FeedForwardSublayer.contDiff_evalSeq`.
- `NeuralNetwork.TransformerEncoderLayer`, `NeuralNetwork.TransformerEncoderLayer.eval`, `NeuralNetwork.TransformerEncoderLayer.evalStack`, `NeuralNetwork.TransformerEncoderLayer.contDiff_eval`, `NeuralNetwork.TransformerEncoderLayer.contDiff_evalStack`.
- `NeuralNetwork.TransformerDecoderLayer`, `NeuralNetwork.TransformerDecoderLayer.eval`, `NeuralNetwork.TransformerDecoderLayer.evalStack`, `NeuralNetwork.TransformerDecoderLayer.contDiff_eval`, `NeuralNetwork.TransformerDecoderLayer.contDiff_evalStack`, `NeuralNetwork.TransformerDecoderLayer.eval_causal_congr`, `NeuralNetwork.TransformerDecoderLayer.evalStack_causal_congr`.
- `NeuralNetwork.SequenceTransformer`, `NeuralNetwork.SequenceTransformer.encode`, `NeuralNetwork.SequenceTransformer.decode`, `NeuralNetwork.SequenceTransformer.eval`, `NeuralNetwork.SequenceTransformer.evalSigmoid`, `NeuralNetwork.SequenceTransformer.evalSigmoid_pos`, `NeuralNetwork.SequenceTransformer.evalSigmoid_lt_one`, `NeuralNetwork.SequenceTransformer.evalSigmoid_mem_Icc`, `NeuralNetwork.SequenceTransformer.contDiff_eval`, `NeuralNetwork.SequenceTransformer.contDiff_evalSigmoid`, `NeuralNetwork.SequenceTransformer.contDiff_evalSigmoid_tanh`, `NeuralNetwork.SequenceTransformer.eval_causal_congr`, `NeuralNetwork.SequenceTransformer.evalSigmoid_causal_congr`.
- `NeuralNetwork.exists_sequenceTransformer_evalSigmoid_causal_invariant`.

**Sources**: [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Ba, Kiros & Hinton 2016](https://doi.org/10.48550/arxiv.1607.06450), *Layer Normalization*; [Phuong & Hutter 2022](https://doi.org/10.48550/arxiv.2207.09238), *Formal Algorithms for Transformers*


### Scaled Dot-Product and Multi-Head Attention

`PaperLib.NumericalAnalysis.Transformer.Attention` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/Attention.lean) · 65 public theorems · 18 definitions · 928 lines

This module formalizes scaled dot-product attention, masked softmax attention weights, convex-hull and Euclidean norm-preservation invariants, causal masking, and smooth multi-head attention modules:

1. **Scaled dot-product scores (`NeuralNetwork.attentionScore`)**: normalized inner product $\langle q, k \rangle / \sqrt{d_k}$ on `Fin d_k → ℝ`, linearity, symmetry, positivity and scaling identities guarded by `0 < d_k`, Cauchy–Schwarz bound on `EuclideanSpace ℝ (Fin d_k)`, and `ContDiff ℝ r` smoothness.
2. **Masked softmax attention weights (`NeuralNetwork.attentionWeights`)**: row-wise masked `Finset.softmax` probabilities over allowed key indices `allowed i : Finset (Fin n)`, vanishing outside the mask, probability-simplex membership on nonempty masks, congruence, and `ContDiff ℝ r` smoothness.
3. **Scaled dot-product attention (`NeuralNetwork.scaledDotProductAttention`)**: mask-restricted weighted average of value vectors, convex-hull containment in the allowed values, Euclidean `ℓ²` norm bound via `WithLp.toLp 2`, mask congruence, and joint `ContDiff ℝ r` smoothness in `(Q, K, V)`.
4. **Causal and full masks (`NeuralNetwork.causalMask`, `NeuralNetwork.fullMask`)**: lower-triangular autoregressive mask `{j | j.val ≤ i.val}` and full bipartite mask `Finset.univ`, nonemptiness lemmas, and exact causal invariance `scaledDotProductAttention_causalMask_congr` showing row `i` is unaltered by changes at future indices `j > i`.
5. **Single-head and multi-head attention (`NeuralNetwork.AttentionHead`, `NeuralNetwork.MultiHeadAttention`)**: affine query/key/value projections (`AffineLayer`), multi-head concatenation via `finProdFinEquiv`, output projection `wo`, `ContDiff ℝ r` smoothness on nonempty masks, and exact causal invariance.
6. **Non-vacuity and causal-vs-full separation witness**: an explicit nontrivial `MultiHeadAttention 2 2 2 2` on `m = 2` tokens exhibiting causal invariance at row `0` alongside strict sensitivity of `fullMask` row `0` to perturbations of token `1`.

**Main declarations**

- `NeuralNetwork.attentionScore`, `NeuralNetwork.attentionScore_def`, `NeuralNetwork.sqrt_mul_attentionScore`, `NeuralNetwork.attentionScore_pos_iff`, `NeuralNetwork.attentionScore_self_pos`, `NeuralNetwork.abs_attentionScore_le`, `NeuralNetwork.contDiff_attentionScore`: scaled dot-product similarity score and smoothness.
- `NeuralNetwork.attentionWeights`, `NeuralNetwork.attentionWeights_def`, `NeuralNetwork.attentionWeights_of_mem`, `NeuralNetwork.attentionWeights_of_notMem`, `NeuralNetwork.attentionWeights_nonneg`, `NeuralNetwork.attentionWeights_pos`, `NeuralNetwork.attentionWeights_le_one`, `NeuralNetwork.sum_attentionWeights_eq_one`, `NeuralNetwork.sum_univ_attentionWeights_eq_one`, `NeuralNetwork.isSimplexWeightOn_attentionWeights`, `NeuralNetwork.contDiff_attentionWeights`: masked softmax weights, simplex bounds, and smoothness.
- `NeuralNetwork.scaledDotProductAttention`, `NeuralNetwork.scaledDotProductAttention_def`, `NeuralNetwork.scaledDotProductAttention_apply`, `NeuralNetwork.scaledDotProductAttention_mem_convexHull`, `NeuralNetwork.norm_toLp_scaledDotProductAttention_le`, `NeuralNetwork.scaledDotProductAttention_congr`, `NeuralNetwork.contDiff_scaledDotProductAttention`: masked scaled dot-product attention, convex hull containment, `ℓ²` norm bound, and smoothness.
- `NeuralNetwork.causalMask`, `NeuralNetwork.fullMask`, `NeuralNetwork.mem_causalMask_iff`, `NeuralNetwork.mem_fullMask`, `NeuralNetwork.self_mem_causalMask`, `NeuralNetwork.causalMask_nonempty`, `NeuralNetwork.fullMask_nonempty`, `NeuralNetwork.scaledDotProductAttention_causalMask_congr`: autoregressive causal and full masks.
- `NeuralNetwork.AttentionHead`, `NeuralNetwork.AttentionHead.eval`, `NeuralNetwork.AttentionHead.contDiff_eval`, `NeuralNetwork.AttentionHead.causalMask_congr`: single attention head with affine projections.
- `NeuralNetwork.MultiHeadAttention`, `NeuralNetwork.MultiHeadAttention.concatHeads`, `NeuralNetwork.MultiHeadAttention.eval`, `NeuralNetwork.MultiHeadAttention.contDiff_eval`, `NeuralNetwork.MultiHeadAttention.causalMask_congr`: multi-head attention module.
- `NeuralNetwork.exists_multiHeadAttention_causalMask_invariant_and_fullMask_sensitive`: nontrivial `h = 2, d_model = 2, d_k = 2, d_v = 2, m = 2` causal invariance vs full-attention sensitivity witness.

**Sources**: [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Phuong & Hutter 2022](https://doi.org/10.48550/arxiv.2207.09238), *Formal Algorithms for Transformers*


### Selective-Shift Broadcast, Contextual Hash Mapping, and Tokenwise Value Lookup

`PaperLib.NumericalAnalysis.Transformer.ContextualMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/ContextualMapping.lean) · 58 public theorems · 18 definitions · 1,207 lines

This module constructs three transformer approximation stages on `ℝ^d` (`0 < d`) from layer-norm-free two-head self-attention (`Function.multiHeadAttention`) and width-`4` residual `relu` feed-forward stacks (`FeedForwardSublayer d 4`):

1. **Stage 3 — Selective-shift global OOB broadcast** (`oobBroadcastWQ`, `coordZeroProj`, `coordZeroOut`, `oobBroadcastAttn`, `oobCleanupFFNs`, `globalOOBBroadcastStep`): preserves in-range labels `L j ∈ Finset.Icc 1 n` while broadcasting any `10000 * n ^ 2` sentinel across all `m` tokens as `125 * n`, mapping `Set.Icc 1 (10000 * n ^ 2)` into `Set.Icc 1 (125 * n)`.
2. **Stage 4 — Contextual spikes, uniform attention, and base-`(m + 2)` hash** (`contextualSpikeHeight`, `contextualSpikeFFNs`, `uniformAvgCoordAttn`, `contextualHash`, `contextualOOBVal`, `contextualMapStep`, `finsetMinGap`): separates distinct token-multiset pairs up to a token-fixing permutation (`contextualHash_inj_perm`) while locking OOB sequences at `contextualOOBVal n`.
3. **Stage 5 — Tokenwise value lookup and final kill-switch** (`finalLookupClampFFN`, `valueLookupFFNs`): maps separated keys `v ∈ vals` to `val v`, maps `Q_oob` to `0`, and bounds every output coordinate globally by `M_f`.

**Main declarations**

- `NeuralNetwork.oobBroadcastWQ`, `NeuralNetwork.coordZeroProj`, `NeuralNetwork.coordZeroOut`, `NeuralNetwork.oobBroadcastAttn`, `NeuralNetwork.oobCleanupFFNs`, `NeuralNetwork.globalOOBBroadcastStep`, `NeuralNetwork.globalOOBBroadcastStep_mem_Icc`, `NeuralNetwork.globalOOBBroadcastStep_good`, `NeuralNetwork.globalOOBBroadcastStep_oob`.
- `NeuralNetwork.contextualSpikeHeight`, `NeuralNetwork.contextualSpikeFFNs`, `NeuralNetwork.uniformAvgCoordAttn`, `NeuralNetwork.contextualHash`, `NeuralNetwork.contextualOOBVal`, `NeuralNetwork.contextualMapStep`, `NeuralNetwork.finsetMinGap`, `NeuralNetwork.contextualHash_perm`, `NeuralNetwork.contextualHash_mem_Ioo`, `NeuralNetwork.contextualHash_lt_oob`, `NeuralNetwork.contextualHash_inj_perm`, `NeuralNetwork.contextualMapStep_mem_Icc`, `NeuralNetwork.contextualMapStep_good`, `NeuralNetwork.contextualMapStep_oob`.
- `NeuralNetwork.finalLookupClampFFN`, `NeuralNetwork.valueLookupFFNs`, `NeuralNetwork.evalFFNResidualVec_valueLookupFFNs_bound`, `NeuralNetwork.evalFFNResidualVec_valueLookupFFNs_good`, `NeuralNetwork.evalFFNResidualVec_valueLookupFFNs_oob`, `NeuralNetwork.evalFFNResidualStack_valueLookupFFNs_bound`, `NeuralNetwork.evalFFNResidualStack_valueLookupFFNs_good`, `NeuralNetwork.evalFFNResidualStack_valueLookupFFNs_oob`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Yun, Bhojanapalli, Rawat et al. 2020](https://doi.org/10.48550/arxiv.1912.10077), *Are Transformers universal approximators of sequence-to-sequence functions?*


### Pre-Normalization Diffusion Transformer Blocks and Steered Stacks

`PaperLib.NumericalAnalysis.Transformer.Diffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/Diffusion.lean) · 50 public theorems · 24 definitions · 703 lines

This module formalizes pre-normalization (Pre-LN) sequence residual sublayers, Diffusion Transformer blocks (`DiTBlock`) with multi-head self-attention, conditioning-projected multi-head cross-attention, and feed-forward sublayers, latent/conditioning steering controls (`evalSteered`), arbitrary-depth stacks (`evalStack`, `evalSteeredStack`), joint `ContDiff ℝ r` smoothness, feature-wise shift equivariance, and steering-sensitivity witnesses.

**Main declarations**

- `NeuralNetwork.preLNResidualSeq`, `NeuralNetwork.preLNResidualSeq_def`, `NeuralNetwork.preLNResidualSeq_apply`, `NeuralNetwork.preLNResidualSeq_zero`, `NeuralNetwork.preLNResidualSeq_add_const`, `NeuralNetwork.contDiff_preLNResidualSeq`.
- `NeuralNetwork.DiTBlock`, `NeuralNetwork.DiTBlock.selfAttnStep`, `NeuralNetwork.DiTBlock.crossAttnStep`, `NeuralNetwork.DiTBlock.mlpStep`, `NeuralNetwork.DiTBlock.eval`, `NeuralNetwork.DiTBlock.evalSteered`, `NeuralNetwork.DiTBlock.evalSteered_zero`, `NeuralNetwork.DiTBlock.contDiff_selfAttnStep`, `NeuralNetwork.DiTBlock.contDiff_crossAttnStep`, `NeuralNetwork.DiTBlock.contDiff_mlpStep`, `NeuralNetwork.DiTBlock.contDiff_eval`, `NeuralNetwork.DiTBlock.contDiff_eval_tanh`, `NeuralNetwork.DiTBlock.contDiff_evalSteered`, `NeuralNetwork.DiTBlock.contDiff_evalSteered_tanh`.
- `NeuralNetwork.DiTBlock.evalStack`, `NeuralNetwork.DiTBlock.evalStack_nil`, `NeuralNetwork.DiTBlock.evalStack_cons`, `NeuralNetwork.DiTBlock.evalStack_append`, `NeuralNetwork.DiTBlock.contDiff_evalStack`, `NeuralNetwork.DiTBlock.evalSteeredStack`, `NeuralNetwork.DiTBlock.evalSteeredStack_nil`, `NeuralNetwork.DiTBlock.evalSteeredStack_cons`, `NeuralNetwork.DiTBlock.evalSteeredStack_zero`, `NeuralNetwork.DiTBlock.contDiff_evalSteeredStack`, `NeuralNetwork.DiTBlock.contDiff_evalSteeredStack_tanh`, `NeuralNetwork.DiTBlock.eval_add_const`, `NeuralNetwork.DiTBlock.evalSteered_add_const`, `NeuralNetwork.DiTBlock.evalStack_add_const`, `NeuralNetwork.DiTBlock.evalSteeredStack_add_const`, `NeuralNetwork.exists_diTBlock_smooth_and_steering_sensitive`.

**Sources**: [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Peebles & Xie 2023](https://doi.org/10.1109/iccv51070.2023.00387), *Scalable Diffusion Models with Transformers*; [Xiong, Yang, He et al. 2020](https://doi.org/10.48550/arxiv.2002.04745), *On Layer Normalization in the Transformer Architecture*


### Coordinatewise Grid Quantization and Base-`K` Out-of-Bounds Token Packing

`PaperLib.NumericalAnalysis.Transformer.GridQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/GridQuantization.lean) · 22 public theorems · 15 definitions · 1,114 lines

This module builds the coordinatewise grid quantizer and token-level base-`K` out-of-bounds aggregator out of width-`4` residual `relu` feed-forward blocks (`FeedForwardSublayer d 4`):

1. **Good bins and bad transition strips (`goodBin`, `badCoordStrip`)**: partitions `[-B, B]` into `K` interior subintervals `goodBin B K η k` (`k < K`) separated by `η`-width transition strips `badCoordStrip B K η` of total Lebesgue measure at most `(K + 1) * η`, proving the grid error bound `abs_sub_gridPoint_le_of_mem_goodBin` and trichotomy `mem_goodBin_or_abs_ge_of_notMem_badCoordStrip`.
2. **Coordinatewise quantizer (`quantizeOOBVal`, `coordQuantizeFFNs`, `allCoordsQuantizeFFNs`)**: maps every `goodBin B K η k` to `(k : ℝ)`, out-of-bounds coordinates `|x r| ≥ B + η` to `quantizeOOBVal B K > K`, and all of `ℝ^d` coordinatewise into `[0, quantizeOOBVal B K]`.
3. **Tokenwise base-`K` packing and out-of-bounds sentinel (`tokenPackOOBFFNs`)**: aggregates quantized coordinates into `1 + flatGridIndex K k ∈ {1, ..., K ^ d}` in coordinate `0` when every coordinate is a grid digit `< K`, collapses any out-of-bounds token (`∃ r₀, K ≤ x r₀`) to `10000 * (K ^ d) ^ 2` in coordinate `0`, and preserves `[1, 10000 * (K ^ d) ^ 2]` globally on nonnegative inputs while leaving coordinates `r ≠ ⟨0, hd⟩` invariant.

**Main declarations**

- `NeuralNetwork.goodBin`, `NeuralNetwork.goodBin_subset_Icc`, `NeuralNetwork.abs_sub_gridPoint_le_of_mem_goodBin`, `NeuralNetwork.badCoordStrip`, `NeuralNetwork.measurableSet_badCoordStrip`, `NeuralNetwork.volume_badCoordStrip_le`, `NeuralNetwork.mem_goodBin_or_abs_ge_of_notMem_badCoordStrip`.
- `NeuralNetwork.quantizeOOBVal`, `NeuralNetwork.lt_quantizeOOBVal`, `NeuralNetwork.coordQuantizeFFNs`, `NeuralNetwork.evalFFNResidualVec_coordQuantizeFFNs_ne`, `NeuralNetwork.evalFFNResidualVec_coordQuantizeFFNs_mem_Icc`, `NeuralNetwork.evalFFNResidualVec_coordQuantizeFFNs_good`, `NeuralNetwork.evalFFNResidualVec_coordQuantizeFFNs_oob`.
- `NeuralNetwork.allCoordsQuantizeFFNs`, `NeuralNetwork.evalFFNResidualVec_allCoordsQuantizeFFNs_mem_Icc`, `NeuralNetwork.evalFFNResidualVec_allCoordsQuantizeFFNs_good`, `NeuralNetwork.evalFFNResidualVec_allCoordsQuantizeFFNs_oob`.
- `NeuralNetwork.tokenPackOOBFFNs`, `NeuralNetwork.evalFFNResidualVec_tokenPackOOBFFNs_ne`, `NeuralNetwork.evalFFNResidualVec_tokenPackOOBFFNs_mem_Icc`, `NeuralNetwork.evalFFNResidualVec_tokenPackOOBFFNs_good`, `NeuralNetwork.evalFFNResidualVec_tokenPackOOBFFNs_oob`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Yun, Bhojanapalli, Rawat et al. 2020](https://doi.org/10.48550/arxiv.1912.10077), *Are Transformers universal approximators of sequence-to-sequence functions?*


### Softmax Lipschitz Continuity and Single-Head Attention Perturbation Sensitivity

`PaperLib.NumericalAnalysis.Transformer.LipschitzSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/LipschitzSensitivity.lean) · 19 public theorems · 1 definitions · 867 lines

This module develops quantitative Lipschitz continuity estimates for finite-set softmax weights, Frobenius and Euclidean operator-norm bounds for `Matrix.rowSoftmax` and bilinear congruence maps, perturbation bounds for single-head self-attention blocks over arbitrary finite index sets, and concrete `Fin 2` non-vacuity witnesses:

1. **Finite-set softmax Lipschitz continuity (`NeuralNetwork.norm_toLp2_softmax_sub_le`, `NeuralNetwork.sum_abs_softmax_sub_le_two_mul_sup`, `NeuralNetwork.sum_abs_softmax_sub_le_two_mul_fold`)**: along line segments $z(t) = z' + t (z - z')$, the softmax Jacobian $J(p) = \mathrm{diag}(p) - p p^\top$ satisfies $\|J(p) h\|_2 \le \|h\|_2$ ($L_{\mathrm{sm}} = 1$ in $\ell^2$) and $\|J(p) h\|_1 \le 2 \|h\|_\infty$, yielding global $\ell^2$ non-expansiveness and $\ell^\infty \to \ell^1$ Lipschitz constant $2$ on arbitrary finite index sets.
2. **Row-wise matrix softmax and bilinear congruence estimates (`Matrix.rowSoftmax_nonneg`, `Matrix.rowSoftmax_le_one`, `Matrix.frobenius_norm_rowSoftmax_sub_le`, `Matrix.frobenius_norm_rowSoftmax_le_sqrt`, `Matrix.l2_opNorm_rowSoftmax_le_sqrt`, `Matrix.frobenius_norm_conj_sub_le`)**: row-wise application of `Matrix.rowSoftmax` is $1$-Lipschitz in Frobenius norm, has Frobenius and Euclidean operator norms bounded by $\sqrt{|\iota|}$, and combines with mixed operator--Frobenius submultiplicativity to give $\|X (W - W') X^\top\|_F \le \|X\|_{\mathrm{op}}^2 \|W - W'\|_F$.
3. **Single-head attention perturbation bounds (`NeuralNetwork.attentionHeadMatrix`, `NeuralNetwork.frobenius_norm_rowSoftmax_bilinear_sub_le`, `NeuralNetwork.frobenius_norm_attention_value_sub_le`, `NeuralNetwork.frobenius_norm_attentionHeadMatrix_sub_le`)**: quantitative Frobenius-norm perturbation bounds for single-head self-attention $(\mathrm{rowSoftmax}(X W_{qk} X^\top) X W_v)_\sigma W_c$ over arbitrary finite index sets $(\iota, \kappa, \mu)$ under simultaneous perturbations of $(W_{qk}, W_v, W_c)$ when $\sigma$ is $L_\sigma$-Lipschitz with $\sigma(0) = 0$.
4. **Non-vacuity witnesses (`NeuralNetwork.softmax_fin2_lipschitz_witness`, `NeuralNetwork.attentionHeadMatrix_perturbation_witness`)**: explicit `Fin 2` witnesses verifying strict positivity and joint satisfiability of the Lipschitz and attention perturbation bounds.

**Main declarations**

- `NeuralNetwork.norm_toLp2_softmax_sub_le`, `NeuralNetwork.norm_toLp2_univ_softmax_sub_le`, `NeuralNetwork.norm_toLp2_masked_softmax_sub_le`, `NeuralNetwork.sum_abs_softmax_sub_le_two_mul_sup`, `NeuralNetwork.sum_abs_softmax_sub_le_two_mul_fold`: $\ell^2$ and $\ell^\infty \to \ell^1$ Lipschitz bounds for `Finset.softmax`.
- `Matrix.rowSoftmax_nonneg`, `Matrix.rowSoftmax_le_one`, `Matrix.frobenius_norm_rowSoftmax_sub_le`, `Matrix.frobenius_norm_rowSoftmax_le_sqrt`, `Matrix.l2_opNorm_rowSoftmax_le_sqrt`, `Matrix.frobenius_norm_conj_sub_le`: entrywise bounds, Frobenius Lipschitz continuity, norm bounds for `Matrix.rowSoftmax`, and bilinear congruence sensitivity.
- `NeuralNetwork.attentionHeadMatrix`, `NeuralNetwork.attentionHeadMatrix_def`, `NeuralNetwork.attentionHeadMatrix_apply`, `NeuralNetwork.frobenius_norm_rowSoftmax_bilinear_sub_le`, `NeuralNetwork.frobenius_norm_attention_value_sub_le`, `NeuralNetwork.frobenius_norm_attentionHeadMatrix_sub_le`, `NeuralNetwork.frobenius_norm_attentionHeadMatrix_sub_le_lipschitzWith`: single-head attention operator and perturbation bounds over finite index sets.
- `NeuralNetwork.softmax_fin2_lipschitz_witness`, `NeuralNetwork.attentionHeadMatrix_perturbation_witness`: concrete `Fin 2` witnesses.

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning*; [Kim, Papamakarios & Mnih 2021](https://doi.org/10.48550/arxiv.2006.04710), *The Lipschitz Constant of Self-Attention*; [Gao & Pavel 2017](https://doi.org/10.48550/arxiv.1704.00805), *On the Properties of the Softmax Function with Application in Game Theory and Reinforcement Learning*


### Matrix-Column Residual Transformers, Diamond-Free Frobenius Bounds, and Softmax Lipschitzity

`PaperLib.NumericalAnalysis.Transformer.MatrixResidual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/MatrixResidual.lean) · 150 public theorems · 42 definitions · 1,466 lines

Formalizes diamond-free matrix Frobenius and vector Euclidean norms, entrywise matrix activations (including ReLU), column-wise softmax and its `1`-Lipschitz regularity on `EuclideanSpace`, column-broadcast vector bias matrices, Euclidean norm clipping, and matrix-column residual Transformer blocks (`ResidualAttnHead`, `ResidualMultiHeadAttn`, `ResidualFFNLayer`, `ResidualTransformerBlock`, `RawMatrixTransformer`, and `MatrixTransformer`).

**Main declarations**

- Diamond-free norms: `NeuralNetwork.vecL2Norm`, `NeuralNetwork.matFrobNorm`, `NeuralNetwork.matFrobNorm_eq_norm`, `NeuralNetwork.matFrobNorm_mul_le`, `NeuralNetwork.matFrobNorm_mul_le_opNorm_left`, `NeuralNetwork.matFrobNorm_mul_le_opNorm_right`, `NeuralNetwork.matFrobNorm_sq_eq_sum_row`, `NeuralNetwork.matFrobNorm_sq_eq_sum_col`, `NeuralNetwork.abs_apply_le_matFrobNorm`.
- Matrix activations & column softmax: `NeuralNetwork.matrixEntryMap`, `NeuralNetwork.matrixRelu`, `NeuralNetwork.matFrobNorm_matrixRelu_sub_le`, `NeuralNetwork.matFrobNorm_matrixRelu_le`, `NeuralNetwork.matrixColSoftmax`, `NeuralNetwork.lipschitzWith_one_softmax`, `NeuralNetwork.matFrobNorm_matrixColSoftmax_sub_le`, `NeuralNetwork.matFrobNorm_matrixColSoftmax_le`, `NeuralNetwork.softmaxJacobianMatrix`, `NeuralNetwork.matFrobNorm_softmaxJacobianMatrix_sq_le`.
- Broadcast bias & clipping: `NeuralNetwork.replicateColVec`, `NeuralNetwork.matFrobNorm_replicateColVec`, `NeuralNetwork.clipEuclideanNorm`, `NeuralNetwork.norm_clipEuclideanNorm_le`, `NeuralNetwork.norm_clipEuclideanNorm_sub_le_of_norm_le`, `NeuralNetwork.lipschitzWith_one_clipEuclideanNorm`.
- Residual Transformer architectures: `NeuralNetwork.ResidualAttnHead`, `NeuralNetwork.ResidualMultiHeadAttn`, `NeuralNetwork.ResidualFFNLayer`, `NeuralNetwork.ResidualTransformerBlock`, `NeuralNetwork.RawMatrixTransformer`, `NeuralNetwork.MatrixTransformer`, `NeuralNetwork.IsInRawTransformerClass`, `NeuralNetwork.RawTransformerClass`.
- Witnesses: `NeuralNetwork.matrixTransformer_witness`, `NeuralNetwork.softmax_fin3_uniform_witness`.

**Sources**: [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning*; [Phuong & Hutter 2022](https://doi.org/10.48550/arxiv.2207.09238), *Formal Algorithms for Transformers*; [Gao & Pavel 2017](https://doi.org/10.48550/arxiv.1704.00805), *On the Properties of the Softmax Function with Application in Game Theory and Reinforcement Learning*; [Kim, Papamakarios & Mnih 2021](https://doi.org/10.48550/arxiv.2006.04710), *The Lipschitz Constant of Self-Attention*


### Piecewise-Linear Residual ReLU Blocks and One-Dimensional Gadgets

`PaperLib.NumericalAnalysis.Transformer.PiecewiseLinearBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/PiecewiseLinearBlocks.lean) · 84 public theorems · 22 definitions · 907 lines

This module develops reusable pure-feed-forward residual ReLU blocks (`FeedForwardSublayer d 4`) together with exact one-dimensional piecewise-linear realizations and coordinate-locality lemmas:

1. **Residual feed-forward stack evaluation (`residualFFNStep`, `evalFFNResidualVec`, `evalFFNResidualStack`)**: sequential left-to-right composition of residual blocks `x ↦ x + F.eval relu x`, tokenwise reduction `evalFFNResidualStack_apply`, and concatenation laws.
2. **Coordinate-targeted 4-unit `relu` templates (`twoCoordFFN`, `singleCoordFFN`, `shiftCoordFFN`, `upperClampFFN`, `zeroNonnegCoordFFN`, `oobLiftCoordZeroFFN`, `packCoordStepFFN`)**: minimal single-coordinate and two-coordinate residual FFN blocks, together with coordinate-preservation and `flatMap` locality lemmas.
3. **One-dimensional piecewise-linear 4-ReLU gadgets**: exact realizations on `ℝ` and `FeedForwardSublayer d 4` wrappers for symmetric out-of-bounds clamping (`clampSymmetric`), monotone threshold separation (`separatorRamp`), monotone interval flattening (`flattenInterval`), localized point transport (`pointMover`), symmetric tent spikes (`spikeTent`), and compact-support kill-switching (`killSwitch`).

**Main declarations**

- `NeuralNetwork.residualFFNStep`, `NeuralNetwork.evalFFNResidualVec`, `NeuralNetwork.evalFFNResidualStack`, `NeuralNetwork.evalFFNResidualStack_apply`, `NeuralNetwork.evalFFNResidualStack_append`, `NeuralNetwork.evalFFNResidualVec_append`.
- `NeuralNetwork.singleCoordFFN`, `NeuralNetwork.twoCoordFFN`, `NeuralNetwork.shiftCoordFFN`, `NeuralNetwork.upperClampFFN`, `NeuralNetwork.zeroNonnegCoordFFN`, `NeuralNetwork.oobLiftCoordZeroFFN`, `NeuralNetwork.packCoordStepFFN`, `NeuralNetwork.evalFFNResidualVec_eq_of_forall_eval_eq_zero`, `NeuralNetwork.evalFFNResidualVec_eq_of_coord_congr`, `NeuralNetwork.evalFFNResidualVec_flatMap_coord`.
- `NeuralNetwork.clampSymmetric`, `NeuralNetwork.clampSymmetricFFN`, `NeuralNetwork.separatorRamp`, `NeuralNetwork.separatorFFN`, `NeuralNetwork.flattenInterval`, `NeuralNetwork.flattenIntervalFFN`, `NeuralNetwork.pointMover`, `NeuralNetwork.pointMoverFFN`, `NeuralNetwork.spikeTent`, `NeuralNetwork.spikeTentFFN`, `NeuralNetwork.killSwitch`, `NeuralNetwork.killSwitchFFN`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Yun, Bhojanapalli, Rawat et al. 2020](https://doi.org/10.48550/arxiv.1912.10077), *Are Transformers universal approximators of sequence-to-sequence functions?*; [Daubechies, DeVore, Foucart et al. 2022](https://doi.org/10.1007/s00365-021-09548-z), *Nonlinear Approximation and (Deep) ReLU Networks*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*; [Hanin 2019](https://doi.org/10.3390/math7100992), *Universal Function Approximation by Deep Neural Nets with Bounded Width and ReLU Activations*


### Residual Softmax Attention and Transformer Blocks

`PaperLib.NumericalAnalysis.Transformer.ResidualSoftmax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/ResidualSoftmax.lean) · 75 public theorems · 19 definitions · 796 lines

Matrix-valued residual multi-head softmax attention, row-wise two-layer ReLU feed-forward sublayers, residual transformer blocks, and depth-`L` residual transformer stacks acting on token matrices `Z : Matrix (Fin N) (Fin dE) ℝ`.

**Main definitions**

- `NeuralNetwork.rowSoftmax`: row-wise unit-temperature softmax on `N × N` real matrices.
- `NeuralNetwork.matrixMaxNorm`: entrywise maximum-absolute-value norm (`ℓ^∞` matrix norm).
- `NeuralNetwork.ResidualMHAHead`, `NeuralNetwork.ResidualMHA`: single-head and multi-head scaled dot-product softmax attention with square projections `Q, K, V`.
- `NeuralNetwork.RowwiseReLUFFN`: row-wise two-layer ReLU feed-forward sublayer.
- `NeuralNetwork.ResidualSoftmaxBlock`, `NeuralNetwork.ResidualTransformer`: residual attention-plus-FFN blocks and their `L`-fold sequential composition via `Fin.foldl`.
- `ParamBounded`: entrywise bound `|entry| ≤ B` on every weight matrix and bias vector.

**Main results**

- Row-stochasticity, uniform zero-matrix identity, and continuity of `rowSoftmax`.
- Subadditivity, submultiplicativity (`matrixMaxNorm_mul_le`), and row-stochastic contraction (`matrixMaxNorm_rowStochastic_mul_le`) of `matrixMaxNorm`.
- Uniform token averaging when `Q = 0`, zero-parameter vanishing / identity identities, and depth-`0` / depth-`(L + 1)` recursion formulas.
- Quantitative hidden-state max-norm growth bounds under `ParamBounded B`.
- Continuity of every sublayer, block, and `L`-layer stack, and Borel measurability of `ResidualTransformer.eval`.

**Sources**: [Bishop 2006](https://openalex.org/W1506806321), *Pattern Recognition and Machine Learning*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Phuong & Hutter 2022](https://doi.org/10.48550/arxiv.2207.09238), *Formal Algorithms for Transformers*; [Yun, Bhojanapalli, Rawat et al. 2020](https://doi.org/10.48550/arxiv.1912.10077), *Are Transformers universal approximators of sequence-to-sequence functions?*


### Universal Approximation of Sequence-to-Sequence Functions by Transformers

`PaperLib.NumericalAnalysis.Transformer.UniversalApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Transformer/UniversalApproximation.lean) · 39 public theorems · 21 definitions · 1,432 lines

Flags: 2 formalization caveats

This module formalizes layer-norm-free residual Transformer blocks and finite stacks on real token sequences `Fin m → Fin d → ℝ`, entrywise sequence `ℓ^p` norms and Lebesgue `L^p` approximation distances, permutation equivariance and global continuity of Transformer stacks, exact base cases, a quantitative non-equivariant `L^p` approximation lower bound, and the unconditional constructive universal approximation theorem of Yun, Bhojanapalli, Rawat, Reddi, and Kumar (*ICLR*, 2020):

1. **Layer-norm-free residual Transformer blocks and stacks (`TransformerBlock`)**: multi-head scaled dot-product self-attention residual sublayer `attnSublayer` with unit head scaling, positionwise `relu` feed-forward residual block `eval`, and left-to-right finite stack composition `evalStack`.
2. **Entrywise sequence `ℓ^p` norm and `L^p` distance (`seqLpNorm`, `seqLpIntegrand`, `seqLpDist`)**: entrywise `ℓ^p` norm on `Fin m → Fin d → ℝ`, pointwise `ℓ^p` discrepancy `seqLpIntegrand`, Lebesgue `L^p` sequence-map distance `seqLpDist`, and Lebesgue integrability `integrable_seqLpIntegrand_of_hasCompactSupport` for continuous compactly supported maps when `1 ≤ p`.
3. **Symmetry, continuity, base cases, and sharpness under standard Lean axioms**: permutation equivariance (`isPermEquivariant_attnSublayer`, `isPermEquivariant_eval`, `isPermEquivariant_evalStack`), continuity (`continuous_attnSublayer`, `continuous_eval`, `continuous_evalStack`), degenerate dimension/length base cases (`exists_transformerStack_seqLpDist_lt_of_m_zero`, `exists_transformerStack_seqLpDist_lt_of_d_zero`), and the explicit continuous compactly supported non-equivariant sequence map `nonEquivariantTent` satisfying the uniform `L^p` lower bound `1 / 64 ≤ seqLpDist p (TransformerBlock.evalStack layers (m := 2)) nonEquivariantTent` for every `1 ≤ p` and every finite Transformer stack `layers`.
4. **Constructive universal approximation (`yun_transformer_universal_approx_lp`) and unrestricted corollary (`exists_transformerStack_seqLpDist_lt`)**: proved unconditionally under standard Lean axioms for `0 < d`, `0 < m`, `1 ≤ p`, `0 < ε` on continuous, permutation-equivariant, compactly supported maps into stacks of `TransformerBlock d 2 1 4`, together with its unrestricted extension to arbitrary `d, m : ℕ`.

**Main declarations**

- `NeuralNetwork.TransformerBlock`, `NeuralNetwork.TransformerBlock.attnSublayer`, `NeuralNetwork.TransformerBlock.eval`, `NeuralNetwork.TransformerBlock.evalStack`, `NeuralNetwork.TransformerBlock.evalStack_append`.
- `NeuralNetwork.seqLpNorm`, `NeuralNetwork.seqLpNorm_nonneg`, `NeuralNetwork.seqLpNorm_zero`, `NeuralNetwork.seqLpIntegrand`, `NeuralNetwork.seqLpIntegrand_nonneg`, `NeuralNetwork.seqLpDist`, `NeuralNetwork.seqLpDist_nonneg`, `NeuralNetwork.seqLpDist_self`, `NeuralNetwork.integrable_seqLpIntegrand_of_hasCompactSupport`.
- `NeuralNetwork.TransformerBlock.isPermEquivariant_attnSublayer`, `NeuralNetwork.TransformerBlock.isPermEquivariant_eval`, `NeuralNetwork.TransformerBlock.isPermEquivariant_evalStack`, `NeuralNetwork.TransformerBlock.continuous_attnSublayer`, `NeuralNetwork.TransformerBlock.continuous_eval`, `NeuralNetwork.TransformerBlock.continuous_evalStack`.
- `NeuralNetwork.exists_transformerStack_seqLpDist_lt_of_m_zero`, `NeuralNetwork.exists_transformerStack_seqLpDist_lt_of_d_zero`.
- `NeuralNetwork.nonEquivariantTent`, `NeuralNetwork.continuous_nonEquivariantTent`, `NeuralNetwork.hasCompactSupport_nonEquivariantTent`, `NeuralNetwork.not_isPermEquivariant_nonEquivariantTent`, `NeuralNetwork.seqLpDist_nonEquivariantTent_ge_of_isPermEquivariant`, `NeuralNetwork.seqLpDist_evalStack_nonEquivariantTent_ge`, `NeuralNetwork.not_exists_transformerStack_seqLpDist_lt_nonEquivariantTent`.
- `NeuralNetwork.yun_transformer_universal_approx_lp`, `NeuralNetwork.exists_transformerStack_seqLpDist_lt`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Yun, Bhojanapalli, Rawat et al. 2020](https://doi.org/10.48550/arxiv.1912.10077), *Are Transformers universal approximators of sequence-to-sequence functions?*


