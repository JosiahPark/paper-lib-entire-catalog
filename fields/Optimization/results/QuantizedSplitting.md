# Quantized Splitting

Area `PaperLib.Optimization.QuantizedSplitting` of DeepMind's PaperLib: 1 modules, 51 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Scaled Quantization Subspaces and Relaxed Variable Splitting |

### Scaled Quantization Subspaces and Relaxed Variable Splitting

`PaperLib.Optimization.QuantizedSplitting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/QuantizedSplitting/Basic.lean) · 51 public theorems · 8 definitions · 730 lines

Flags: 2 formalization caveats

This module develops reusable optimization infrastructure for scaled quantization cones (often termed quantization subspaces in the variable-splitting literature), finite-dimensional nearest-point projections onto unions of $1$-dimensional codeword rays, signed $m$-bit integer codebooks, and the Relaxed Variable Splitting Method (RVSM) augmented Lagrangian and contraction step.

**Main declarations**

- **Scaled quantization sets and nearest-point projections**: `Optimization.scaledQuantizedSet`, `Optimization.mem_scaledQuantizedSet_iff`, `Optimization.zero_mem_scaledQuantizedSet`, `Optimization.smul_mem_scaledQuantizedSet`, `Optimization.scaledQuantizedSet_eq_biUnion_span`, `Optimization.isClosed_scaledQuantizedSet`, `Optimization.exists_nearestPoint_scaledQuantizedSet`, `Optimization.projScaledQuantized`, `Optimization.projScaledQuantized_mem`, `Optimization.norm_sub_projScaledQuantized_le`, `Optimization.projScaledQuantized_eq_self`, `Optimization.projScaledQuantized_idempotent`, `Optimization.optimalLineScale`, `Optimization.norm_smul_sub_sq_eq`, `Optimization.norm_optimalLineScale_smul_sub_le`, `Optimization.inner_sub_projScaledQuantized_self`, `Optimization.norm_sub_projScaledQuantized_sq_add_norm_sq`, `Optimization.exists_codeword_projScaledQuantized_eq`.
- **Signed $m$-bit quantization codewords and non-subspace sharpness**: `Optimization.signedBitCodewords`, `Optimization.mem_signedBitCodewords_iff`, `Optimization.zero_mem_signedBitCodewords`, `Optimization.card_signedBitCodewords`, `Optimization.quantizedSubspace`, `Optimization.mem_quantizedSubspace_iff`, `Optimization.isClosed_quantizedSubspace`, `Optimization.exists_nearestPoint_quantizedSubspace`, `Optimization.projQuantizedSubspace`, `Optimization.exists_add_notMem_quantizedSubspace`.
- **RVSM augmented Lagrangian and quadratic splitting contraction**: `Optimization.rvsmLagrangian`, `Optimization.rvsmLagrangian_def`, `Optimization.rvsmLagrangian_self`, `Optimization.hasGradientAt_rvsmLagrangian_fst`, `Optimization.isMinOn_rvsmLagrangian_l1_snd_iff`, `Optimization.isMinOn_rvsmLagrangian_l1_softThreshold`, `Optimization.isMinOn_rvsmLagrangian_indicator_projScaledQuantized`, `Optimization.splittingStep`, `Optimization.splittingStep_def`, `Optimization.splittingStep_sub`, `Optimization.splittingStep_eq_convexCombo`, `Optimization.norm_splittingStep_sub`, `Optimization.norm_splittingStep_sub_le`, `Optimization.norm_splittingStep_sub_lt`, `Optimization.norm_splittingStep_sub_sq`, `Optimization.sub_smul_grad_rvsmLagrangian_eq_splittingStep_sub`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nedić, Olshevsky, Ozdaglar & Tsitsiklis 2008](https://doi.org/10.1109/cdc.2008.4738860), *Distributed subgradient methods and quantization effects*; [Eckstein & Bertsekas 1992](https://doi.org/10.1007/bf01581204), *On the Douglas–Rachford splitting method and the proximal point algorithm for maximal monotone operators*


