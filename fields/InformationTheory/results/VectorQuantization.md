# Vector Quantization

Area `PaperLib.InformationTheory.VectorQuantization` of DeepMind's PaperLib: 9 modules, 270 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CubeApproximation` | 46 | Cube Partitions, Cube-Average Convergence, and Localized Step-Function Lower Bounds |
| `Defs` | 65 | Vector Quantization Distortion, Optimal Codebooks, and Zador Integrability |
| `HypercubeConstant` | 45 | Hypercube Quantization Constant and Subpartition Convergence |
| `HypercubeExact1D` | 11 | Exact One-Dimensional Quantization Formula and Uniqueness on `[0, 1]` |
| `Mahalanobis` | 50 | Mahalanobis Quantization Scaling and Hypercube Affine Pushforwards |
| `Pierce` | 16 | Pierce's Lemma and Uniform Box-Grid Quantization Bounds |
| `SingularDecay` | 22 | Hypercube Bridges and Singular Measure Quantization Decay |
| `Zador` | 11 | Graf–Luschgy's Regular Zador Theorem |
| `ZadorLower` | 4 | Graf–Luschgy Regular Zador Theorem: Universal `liminf` Lower Bound |

### Cube Partitions, Cube-Average Convergence, and Localized Step-Function Lower Bounds

`PaperLib.InformationTheory.VectorQuantization.CubeApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/CubeApproximation.lean) · 46 public theorems · 6 definitions · 1,016 lines

Subcube partition and cube-averaging infrastructure on $\mathbb{R}^d$ for arbitrary origin $x_0$ and side $L > 0$: boxes (`box`, `boxClosed`, `symmBox`), $k^d$-subcube partitions (`boxCell`), cube averages (`cubeAverage`) with $L^1$-contractivity and $L^1$-convergence, quasi-norm $L^p$ ($0 < p \le 1$) convergence, discrete reverse Hölder, and the localized lower bound for cube step densities in terms of `hypercubeConstantENNReal`.

**Main declarations**

- `InformationTheory.symmBox`, `InformationTheory.box`, `InformationTheory.boxClosed`, `InformationTheory.boxCell`
- `InformationTheory.cubeAverage`, `InformationTheory.integral_cubeAverage_eq`, `InformationTheory.integral_abs_cubeAverage_le`, `InformationTheory.tendsto_integral_abs_sub_cubeAverage`
- `InformationTheory.abs_rpow_sub_rpow_le_rpow_abs_sub`, `InformationTheory.tendsto_integral_cubeAverage_rpow`
- `InformationTheory.finset_sum_rpow_le_reverse_holder`, `InformationTheory.localized_cube_step_lower_bound`

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*


### Vector Quantization Distortion, Optimal Codebooks, and Zador Integrability

`PaperLib.InformationTheory.VectorQuantization.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/Defs.lean) · 65 public theorems · 9 definitions · 1,051 lines

Flags: 5 formalization caveats

Foundational definitions and analytic tools for `L^r` vector quantization on measurable spaces, finite-dimensional normed spaces, and inner product spaces:

1. Extended `[0, ∞]`-valued quantization distortion `quantizationDistortion`, quantization error `quantizationError`, and optimal `n`-point quantization distortion/error (`optQuantizationDistortion`, `optQuantizationError`) over an admissible codebook set `S`, together with real-valued projections and Bochner integral bridges under integrability. Using Lebesgue `lintegral` (`∫⁻`) avoids any integrability side-conditions or zero-defaulting on heavy-tailed distributions.
2. Monotonicity in codebook size and set inclusion, cost scaling, pushforward under measurable maps and equivalences, and support restriction to closed convex sets (via Hilbert projection) and closures (via dominated convergence).
3. Positive-definite seminorm equivalence on finite-dimensional real normed spaces and affine scaling laws for Euclidean `edist`.
4. Zador's `L^{d/(d+r)}` integrability lemma for the Radon-Nikodym derivative `P.rnDeriv μ` with respect to an additive Haar measure `μ` under a finite `(r + δ)`-th moment.

**Main declarations**

- `InformationTheory.quantizationDistortion`, `InformationTheory.quantizationError`, `InformationTheory.optQuantizationDistortion`, `InformationTheory.optQuantizationError`
- `InformationTheory.realQuantizationDistortion`, `InformationTheory.realQuantizationError`, `InformationTheory.realOptQuantizationDistortion`, `InformationTheory.realOptQuantizationError`
- `InformationTheory.seminormDist`, `InformationTheory.Seminorm.exists_pos_le_norm_le`
- `InformationTheory.optQuantizationDistortion_edist_subset_closedConvex_eq`, `InformationTheory.optQuantizationDistortion_edist_closure_eq`, `InformationTheory.optQuantizationDistortion_edist_convex_eq`
- `InformationTheory.lintegral_rnDeriv_rpow_lt_top_of_moment`, `InformationTheory.integrable_rnDeriv_toReal_rpow_of_moment`

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*


### Hypercube Quantization Constant and Subpartition Convergence

`PaperLib.InformationTheory.VectorQuantization.HypercubeConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/HypercubeConstant.lean) · 45 public theorems · 9 definitions · 1,068 lines

Flags: 2 formalization caveats

Develops the uniform probability measure on the $d$-dimensional unit hypercube $[0, 1]^d$, norm equivalence for positive-definite seminorms on $\mathbb{R}^d$, $L^r$-optimal quantization distortion on $[0, 1]^d$, ball-packing lower bounds, uniform cubic-grid upper bounds, and Graf–Luschgy subpartition convergence to the hypercube quantization constant $Q_r([0, 1]^d, N)$.

**Main declarations**

- `InformationTheory.unitCube`, `InformationTheory.unitCubeIco`, `InformationTheory.unitCubeMeasure`, `InformationTheory.volume_unitCube`, `InformationTheory.isCompact_unitCube`, `InformationTheory.convex_unitCube`.
- `InformationTheory.seminorm_equiv_norm`, `InformationTheory.absSeminorm1`.
- `InformationTheory.quantDistortion`, `InformationTheory.unitCubeQuantDistortion`, `InformationTheory.unitCubeOptDistortion`, `InformationTheory.unitCubeOptDistortion_mul_pow_le`, `InformationTheory.hypercubeConstantENNReal`, `InformationTheory.hypercubeConstant`, `InformationTheory.hypercubeConstant_pos`, `InformationTheory.tendsto_unitCubeOptDistortion`.

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*


### Exact One-Dimensional Quantization Formula and Uniqueness on `[0, 1]`

`PaperLib.InformationTheory.VectorQuantization.HypercubeExact1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/HypercubeExact1D.lean) · 11 public theorems · 2 definitions · 916 lines

Computes the exact $L^r$-optimal quantization distortion and unique optimal $n$-quantizer for the uniform distribution on $[0, 1]$, and proves the exact value of the 1D hypercube quantization constant $Q_r([0, 1], |\cdot|) = \frac{1}{2^r (r + 1)}$.

**Main declarations**

- `InformationTheory.stdQuantizer1D`, `InformationTheory.stdQuantizerFin1`, `InformationTheory.nonempty_stdQuantizer1D`, `InformationTheory.card_stdQuantizer1D`.
- `InformationTheory.integral_dist_stdQuantizer1D_rpow`, `InformationTheory.le_integral_dist_rpow_of_card_le`, `InformationTheory.eq_stdQuantizer1D_of_integral_eq`.
- `InformationTheory.hypercubeConstant_one_abs`.

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*


### Mahalanobis Quantization Scaling and Hypercube Affine Pushforwards

`PaperLib.InformationTheory.VectorQuantization.Mahalanobis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/Mahalanobis.lean) · 50 public theorems · 3 definitions · 1,033 lines

Develops the Mahalanobis seminorm and extended metric induced by a symmetric positive (semi)definite matrix $S \in \mathbb{R}^{d \times d}$, uniform probability measures on general closed hypercubes $\prod_{i=1}^d [x_{0,i}, x_{0,i} + L]$ and $[A, B]^d$, finite-$n$ homothety and translation scaling laws, and the sharp asymptotic Mahalanobis quantization error scaling $n^{1/d} e_{r,n}(\mathcal{U}([A, B]^d), |\cdot|_S) \to (B - A) Q_r([0,1]^d, \|\cdot\|_2)^{1/r} \det(S)^{1/(2d)}$ via linear pushforward and Graf–Luschgy's regular Zador theorem.

**Main declarations**

- Mahalanobis metric: `InformationTheory.mahalanobisSeminorm`, `InformationTheory.mahalanobisSeminorm_apply`, `InformationTheory.mahalanobisSeminorm_sq`, `InformationTheory.mahalanobisSeminorm_eq_zero_iff`, `InformationTheory.mahalanobisSeminorm_one`, `InformationTheory.mahalanobisDist`, `InformationTheory.mahalanobisDist_apply`, `InformationTheory.mahalanobisDist_eq_ofReal_sqrt_inner`, `InformationTheory.mahalanobisDist_one`.
- Hypercube uniform measures: `InformationTheory.boxUniformMeasure`, `InformationTheory.boxUniformMeasure_zero_one`, `InformationTheory.boxUniformMeasure_eq_smul_volume_restrict`, `InformationTheory.intervalCube_eq_boxClosed`, `InformationTheory.volume_intervalCube`, `InformationTheory.boxUniformMeasure_intervalCube_eq_smul_volume_restrict`.
- Affine and hypercube scaling laws: `InformationTheory.optQuantizationDistortion_seminormDist_map_smul_add`, `InformationTheory.optQuantizationError_seminormDist_map_smul_add`, `InformationTheory.optQuantizationDistortion_mahalanobisDist_boxUniformMeasure`, `InformationTheory.optQuantizationError_mahalanobisDist_boxUniformMeasure`, `InformationTheory.realOptQuantizationError_mahalanobisDist_boxUniformMeasure`, `InformationTheory.realOptQuantizationDistortion_mahalanobisDist_intervalCube`, `InformationTheory.realOptQuantizationError_mahalanobisDist_intervalCube`, `InformationTheory.sideLengthNormalized_realOptQuantizationError_mahalanobisDist_intervalCube`.
- Asymptotic Mahalanobis scaling: `InformationTheory.det_cfcSqrt_eq_sqrt_det`, `InformationTheory.det_cfcSqrt_pos`, `InformationTheory.tendsto_optQuantizationDistortion_mahalanobis_unitCube`, `InformationTheory.tendsto_optQuantizationError_mahalanobis_unitCube`, `InformationTheory.tendsto_realOptQuantizationDistortion_mahalanobis_unitCube`, `InformationTheory.tendsto_realOptQuantizationError_mahalanobis_unitCube`, `InformationTheory.hypercubeConstant_mahalanobisSeminorm`, `InformationTheory.tendsto_realOptQuantizationError_mahalanobis_boxUniformMeasure`, `InformationTheory.tendsto_optQuantizationDistortion_mahalanobis_intervalCube`, `InformationTheory.tendsto_realOptQuantizationDistortion_mahalanobis_intervalCube`, `InformationTheory.tendsto_realOptQuantizationError_mahalanobis_intervalCube`.

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Pierce's Lemma and Uniform Box-Grid Quantization Bounds

`PaperLib.InformationTheory.VectorQuantization.Pierce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/Pierce.lean) · 16 public theorems · 1 definitions · 988 lines

Develops uniform midpoint box grids on closed hypercubes in $\mathbb{R}^d$ together with Pierce's deterministic upper bound on optimal $L^r$-quantization distortion and error under an $(r + \delta)$-moment assumption.

**Main declarations**

- `InformationTheory.cubeMidpointGrid`, `InformationTheory.nonempty_cubeMidpointGrid`, `InformationTheory.card_cubeMidpointGrid_le`, `InformationTheory.card_cubeMidpointGrid_eq`, `InformationTheory.cubeMidpointGrid_subset_closedBox`, `InformationTheory.cubeMidpointGrid_subset_openBox`, `InformationTheory.cubeMidpointGrid_coord_dist_le`, `InformationTheory.cubeMidpointGrid_dist_le`, `InformationTheory.cubeMidpointGrid_seminorm_le`, `InformationTheory.cubeMidpointGrid_centered_coord_dist_le`, `InformationTheory.cubeMidpointGrid_centered_dist_le`.
- `InformationTheory.exists_pierce_bound_subprob`, `InformationTheory.exists_pierce_bound_error`, `InformationTheory.exists_pierce_bound_edist`, `InformationTheory.exists_pierce_bound_edist_centered`, `InformationTheory.exists_pierce_bound_real`.

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Hypercube Bridges and Singular Measure Quantization Decay

`PaperLib.InformationTheory.VectorQuantization.SingularDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/SingularDecay.lean) · 22 public theorems · 1 definitions · 1,076 lines

Establishes the bridges between `unitCubeQuantDistortion` / `unitCubeOptDistortion`, the one-dimensional exact hypercube constant and quantizer uniqueness on `[0, 1] ⊆ ℝ` and `unitCubeMeasure 1`, distortion subadditivity and scaling, moment-finiteness equivalence across positive-definite seminorms, and Graf–Luschgy's singular measure decay lemma.

**Main declarations**

- Hypercube and 1D bridges: `InformationTheory.unitCubeQuantDistortion_eq_quantizationDistortion`, `InformationTheory.unitCubeOptDistortion_eq_optQuantizationDistortion`, `InformationTheory.tendsto_unitCube_optQuantizationDistortion`, `InformationTheory.tendsto_unitCube_realOptQuantizationDistortion`, `InformationTheory.tendsto_unitCube_realOptQuantizationError`, `InformationTheory.hypercubeConstantENNReal_one_normSeminorm`, `InformationTheory.hypercubeConstant_one_normSeminorm`, `InformationTheory.realQuantizationDistortion_unitInterval_stdQuantizer1D`, `InformationTheory.realQuantizationError_unitInterval_stdQuantizer1D`, `InformationTheory.realOptQuantizationDistortion_unitInterval_eq`, `InformationTheory.realOptQuantizationError_unitInterval_eq`, `InformationTheory.eq_stdQuantizer1D_of_realQuantizationError_eq`, `InformationTheory.realQuantizationError_unitCube1_stdQuantizerFin1`, `InformationTheory.realOptQuantizationError_unitCube1_eq`, `InformationTheory.eq_stdQuantizerFin1_of_realQuantizationError_eq`.
- Distortion subadditivity, scaling, and moment equivalence: `InformationTheory.optQuantizationDistortion_add_le`, `InformationTheory.optQuantizationDistortion_sum_le`, `InformationTheory.optQuantizationDistortion_smul_measure`, `InformationTheory.optQuantizationDistortion_mono_measure`, `InformationTheory.lintegral_seminorm_rpow_lt_top_iff_enorm`.
- Singular measure decay: `InformationTheory.tendsto_optQuantizationDistortion_singular`, `InformationTheory.tendsto_optQuantizationDistortion_singular_of_enorm`.

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Bucklew & Wise 1982](https://openalex.org/W7021045771), *Multidimensional asymptotic quantization theory with rth power distortion measures*


### Graf–Luschgy's Regular Zador Theorem

`PaperLib.InformationTheory.VectorQuantization.Zador` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/Zador.lean) · 11 public theorems · 0 definitions · 1,460 lines

Proves the sharp asymptotic limit of Graf–Luschgy's regular Zador theorem under a finite `(r + δ)`-th moment for any finite Borel measure on $\mathbb{R}^d$ ($d \ge 1$) and any positive-definite seminorm $N$, together with real-valued, `‖ξ‖ₑ`-moment, and closed-convex-support corollaries (building on the hypercube/1D bridges in `SingularDecay` and the universal `liminf` lower bound in `ZadorLower`).

**Main declarations**

- Sharp asymptotic Zador theorem (`ℝ≥0∞`-valued and real-valued): `InformationTheory.tendsto_optQuantizationDistortion_zador`, `InformationTheory.tendsto_optQuantizationError_zador`, `InformationTheory.tendsto_realOptQuantizationDistortion_zador`, `InformationTheory.tendsto_realOptQuantizationError_zador`.
- Ambient Euclidean norm (`‖ξ‖ₑ`) variants: `InformationTheory.tendsto_optQuantizationDistortion_zador_of_enorm`, `InformationTheory.tendsto_optQuantizationError_zador_of_enorm`, `InformationTheory.tendsto_realOptQuantizationDistortion_zador_of_enorm`, `InformationTheory.tendsto_realOptQuantizationError_zador_of_enorm`.
- Closed convex codebook-support invariance and Zador corollaries: `InformationTheory.optQuantizationDistortion_edist_closedConvex_eq`, `InformationTheory.tendsto_optQuantizationDistortion_zador_edist_closedConvex`, `InformationTheory.tendsto_realOptQuantizationError_zador_edist_closedConvex`.

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*; [Bucklew & Wise 1982](https://openalex.org/W7021045771), *Multidimensional asymptotic quantization theory with rth power distortion measures*


### Graf–Luschgy Regular Zador Theorem: Universal `liminf` Lower Bound

`PaperLib.InformationTheory.VectorQuantization.ZadorLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/VectorQuantization/ZadorLower.lean) · 4 public theorems · 0 definitions · 848 lines

Proves the unconditional `liminf` asymptotic lower bound of Graf–Luschgy's regular Zador theorem for any finite Borel measure `P` on `ℝ^d` (`1 ≤ d`), any positive-definite seminorm `N`, and any order `r > 0`, in both `ℝ≥0∞`-valued and guarded real-valued forms.

**Main declarations**

- `InformationTheory.le_liminf_optQuantizationDistortion_zador`
- `InformationTheory.le_liminf_optQuantizationError_zador`
- `InformationTheory.le_liminf_realOptQuantizationDistortion_zador`
- `InformationTheory.le_liminf_realOptQuantizationError_zador`

**Sources**: [Graf & Luschgy 2000](https://doi.org/10.1007/bfb0103945), *Foundations of Quantization for Probability Distributions*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Zádor 1982](https://doi.org/10.1109/tit.1982.1056490), *Asymptotic quantization error of continuous signals and the quantization dimension*


