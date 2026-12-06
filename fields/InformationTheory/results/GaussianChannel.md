# Gaussian Channel

Area `PaperLib.InformationTheory.GaussianChannel` of DeepMind's PaperLib: 1 modules, 58 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussianChannel` | 58 | Complex Scalar Gaussian Channels and AWGN Capacity |

### Complex Scalar Gaussian Channels and AWGN Capacity

`PaperLib.InformationTheory.GaussianChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/GaussianChannel.lean) · 58 public theorems · 5 definitions · 851 lines

Flags: 3 formalization caveats

This module formalizes the scalar complex additive white Gaussian noise (AWGN) channel and proves its Shannon capacity theorem under an average second-moment input power constraint via Kemperman's variational identity and multivariate Gaussian relative entropy.

**Main declarations**

- `InformationTheory.complexToR2`, `InformationTheory.complexToR2_def`, `InformationTheory.complexToR2_apply`, `InformationTheory.complexToR2_symm_apply`, `InformationTheory.norm_complexToR2`, `InformationTheory.inner_complexToR2_self`: measurable isomorphism between `ℂ` and `EuclideanSpace ℝ (Fin 2)` preserving the Euclidean inner product and norm.
- `InformationTheory.complexGaussian1D`, `InformationTheory.complexGaussian1D_def`, `InformationTheory.isProbabilityMeasure_complexGaussian1D`, `InformationTheory.isGaussian_complexGaussian1D`, `InformationTheory.complexGaussian1D_zero_var`, `InformationTheory.complexGaussian1D_of_nonpos`, `InformationTheory.memLp_id_complexGaussian1D`, `InformationTheory.integrable_norm_sq_complexGaussian1D`, `InformationTheory.integral_id_complexGaussian1D`, `InformationTheory.integral_norm_sq_sub_complexGaussian1D`, `InformationTheory.integral_norm_sq_complexGaussian1D`, `InformationTheory.map_complexToR2_complexGaussian1D`, `InformationTheory.map_const_mul_complexGaussian1D`: scalar proper complex Gaussian probability measure $\mathcal{CN}(m, v)$ on `ℂ` with variance split `(v / 2) • 1` in planar coordinates.
- `InformationTheory.complexAWGNKernel`, `InformationTheory.complexAWGNKernel_def`, `InformationTheory.complexAWGNKernel_apply`, `InformationTheory.isMarkovKernel_complexAWGNKernel`, `InformationTheory.map_complexToR2_comp_complexAWGNKernel`, `InformationTheory.comp_complexAWGNKernel_complexGaussian1D`: complex scalar AWGN Markov kernel $x \mapsto \mathcal{CN}(g x, \sigma^2)$ and exact Gaussian output convolution law.
- `InformationTheory.klDiv_complexGaussian1D_ne_top`, `InformationTheory.toReal_klDiv_complexGaussian1D`, `InformationTheory.klDiv_complexGaussian1D`, `InformationTheory.toReal_klDiv_complexGaussian1D_awgn`, `InformationTheory.klDiv_complexGaussian1D_awgn`: closed-form Kullback–Leibler divergence between nondegenerate scalar complex Gaussian laws.
- `InformationTheory.complexAWGNCapacityNats`, `InformationTheory.complexAWGNCapacityBits`: complex AWGN channel capacity $\log(1 + P \|g\|^2 / \sigma^2)$ in nats and $\log_2(1 + P \|g\|^2 / \sigma^2)$ in bits, with zero, nonnegativity, positivity, and monotonicity API.
- `InformationTheory.channelMutualInfo_add_klDiv_comp_complexAWGNKernel`, `InformationTheory.channelMutualInfo_complexAWGNKernel_le`, `InformationTheory.toReal_channelMutualInfo_complexAWGNKernel_div_log_two_le`, `InformationTheory.channelMutualInfo_complexGaussian1D_complexAWGNKernel`, `InformationTheory.toReal_channelMutualInfo_complexGaussian1D_complexAWGNKernel_div_log_two`: Kemperman converse under $\int \|x\|^2\,d\mu \le P$ and exact attainment at $\mathcal{CN}(0, P)$.
- `InformationTheory.complexAWGNCapacityBits_one_one_one`, `InformationTheory.channelMutualInfo_complexGaussian1D_zero_one_awgn_one_one`, `InformationTheory.complexAWGN_sharp_witness`: concrete non-vacuity and sharpness witnesses at $g = 1, P = 1, \sigma^2 = 1$ alongside a strictly sub-capacity deterministic Dirac input.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Neeser & Massey 1993](https://doi.org/10.1109/18.243446), *Proper complex random processes with applications to information theory*; [Kemperman 1974](https://doi.org/10.1016/1385-7258(74)90000-6), *On the Shannon capacity of an arbitrary channel*; [Slepian 1968](https://doi.org/10.1002/j.1538-7305.1968.tb02486.x), *Group Codes for the Gaussian Channel*


