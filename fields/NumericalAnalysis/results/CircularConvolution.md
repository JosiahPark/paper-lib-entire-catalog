# Circular Convolution

Area `PaperLib.NumericalAnalysis.CircularConvolution` of DeepMind's PaperLib: 1 modules, 99 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CircularConvolution` | 99 | Circular Convolutions, Swish Activation, Layer Normalization, and Channel Attention |

### Circular Convolutions, Swish Activation, Layer Normalization, and Channel Attention

`PaperLib.NumericalAnalysis.CircularConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CircularConvolution.lean) · 99 public theorems · 27 definitions · 1,169 lines

Flags: 5 formalization caveats

This module develops smooth discrete-sequence neural-network operators acting on real sequence tensors `Matrix (Fin T) (Fin C) ℝ` equipped with the Frobenius inner product and norm (`open scoped Matrix.Norms.Frobenius`):

1. **Shape isometries, circular padding, and strided 1D circular convolution**: Frobenius identification `matrixFrobeniusEquiv`, channel-major reshape isometry `reshapeChannels`, row-major flattening isometry `flattenSeq`, asymmetric padding widths `leftPadWidth` / `rightPadWidth`, strided output length `convOutLen`, modular wrap-around index `circularIndex`, circular padding `circularPad`, cyclic angular shift `circShiftSeq`, kernel structure `ConvKernel`, raw strided convolution `conv1DRaw`, activated circular convolution `circularConv1D`, and `1 × 1` bottleneck specialization `pointwiseConv1D`, together with index validity, periodic repetition, linearity, `C^k` smoothness, and stride-`1` cyclic shift equivariance.
2. **Swish / SiLU activation**: `swish z = z * Real.sigmoid z`, algebraic symmetry `swish z - swish (-z) = z`, sign and magnitude bounds, derivative formula and `C^k` smoothness, sharp global lower bound `-Real.exp (-1) ≤ swish z` (and `-1 / 2 ≤ swish z`), strict monotonicity on `[0, ∞)` paired with non-monotonicity `swish (-2) < swish (-4)`, and asymptotic limits at `-∞` and `+∞`.
3. **Layer normalization, global average pooling, Squeeze-and-Excitation channel attention, and norm clipping**: `seqSampleMean`, `seqSampleVar`, `layerNormVec`, `layerNormSeq`, `globalAvgPool`, `ChannelAttentionBlock`, `attentionMix`, `attentionNorm`, `attentionPool`, `attentionWeights`, `applyAttention`, and `clipNorm`, together with `C^k` smoothness (`ε > 0`), shift-invariance of layer normalization under constant offsets, zero-mean and strict Euclidean energy bound `‖layerNormVec ε 1 0 x‖ ^ 2 < d`, shift equivariance/invariance of channel attention, and norm-clipping contraction bounds.
4. **Concrete finite witnesses**: non-vacuity and sharpness witnesses `exists_circularConv1D_shift_witness_fin4x2`, `swish_neg_two_lt_swish_neg_four`, and `clipNorm_real_witness`.

**Main declarations**

- **Shape isometries and circular convolution**: `NeuralNetwork.matrixFrobeniusEquiv`, `NeuralNetwork.reshapeChannels`, `NeuralNetwork.flattenSeq`, `NeuralNetwork.leftPadWidth`, `NeuralNetwork.rightPadWidth`, `NeuralNetwork.convOutLen`, `NeuralNetwork.convOutLen_pos`, `NeuralNetwork.convWindow_lt`, `NeuralNetwork.leftPadWidth_add_rightPadWidth`, `NeuralNetwork.circularIndex`, `NeuralNetwork.circularPad`, `NeuralNetwork.circularPad_one`, `NeuralNetwork.circularPad_periodic`, `NeuralNetwork.circularPad_linear`, `NeuralNetwork.continuous_circularPad`, `NeuralNetwork.contDiff_circularPad`, `NeuralNetwork.circShiftEquiv`, `NeuralNetwork.circShiftSeq`, `NeuralNetwork.ConvKernel`, `NeuralNetwork.conv1DRaw`, `NeuralNetwork.contDiff_conv1DRaw`, `NeuralNetwork.circularConv1D`, `NeuralNetwork.contDiff_circularConv1D`, `NeuralNetwork.pointwiseConv1D`, `NeuralNetwork.contDiff_pointwiseConv1D`, `NeuralNetwork.circularConv1D_one_one_eq_pointwiseConv1D`, `NeuralNetwork.circularConv1D_circShiftSeq`.
- **Swish activation**: `NeuralNetwork.swish`, `NeuralNetwork.swish_zero`, `NeuralNetwork.swish_sub_swish_neg`, `NeuralNetwork.abs_swish_le`, `NeuralNetwork.swish_pos_iff`, `NeuralNetwork.swish_neg_iff`, `NeuralNetwork.hasDerivAt_swish`, `NeuralNetwork.contDiff_swish`, `NeuralNetwork.neg_exp_neg_one_le_swish`, `NeuralNetwork.neg_half_le_swish`, `NeuralNetwork.strictMonoOn_swish_nonneg`, `NeuralNetwork.swish_neg_two_lt_swish_neg_four`, `NeuralNetwork.tendsto_swish_atBot`, `NeuralNetwork.tendsto_swish_sub_atTop`.
- **LayerNorm, GAP, SE channel attention, and norm clipping**: `NeuralNetwork.seqSampleMean`, `NeuralNetwork.seqSampleVar`, `NeuralNetwork.layerNormVec`, `NeuralNetwork.contDiff_layerNormVec`, `NeuralNetwork.layerNormVec_add_const`, `NeuralNetwork.sum_layerNormVec_standard`, `NeuralNetwork.norm_sq_layerNormVec_standard_lt`, `NeuralNetwork.layerNormSeq`, `NeuralNetwork.contDiff_layerNormSeq`, `NeuralNetwork.layerNormSeq_circShiftSeq`, `NeuralNetwork.globalAvgPool`, `NeuralNetwork.globalAvgPool_circShiftSeq`, `NeuralNetwork.ChannelAttentionBlock`, `NeuralNetwork.attentionMix`, `NeuralNetwork.attentionNorm`, `NeuralNetwork.attentionPool`, `NeuralNetwork.attentionWeights`, `NeuralNetwork.applyAttention`, `NeuralNetwork.attentionWeights_pos`, `NeuralNetwork.attentionWeights_lt_one`, `NeuralNetwork.attentionWeights_circShiftSeq`, `NeuralNetwork.contDiff_applyAttention`, `NeuralNetwork.applyAttention_circShiftSeq`, `NeuralNetwork.clipNorm`, `NeuralNetwork.norm_clipNorm_le`, `NeuralNetwork.clipNorm_eq_self`.
- **Concrete witnesses**: `NeuralNetwork.exists_circularConv1D_shift_witness_fin4x2`, `NeuralNetwork.clipNorm_real_witness`.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Ramachandran, Zoph & Le 2017](https://doi.org/10.48550/arxiv.1710.05941), *Searching for Activation Functions*; [Ba, Kiros & Hinton 2016](https://doi.org/10.48550/arxiv.1607.06450), *Layer Normalization*; [Hu, Shen, Albanie et al. 2017](https://doi.org/10.48550/arxiv.1709.01507), *Squeeze-and-Excitation Networks*


