# Compression

Area `PaperLib.Optimization.Compression` of DeepMind's PaperLib: 14 modules, 468 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Absolute` | 41 | Absolute Compression Operators |
| `Biased` | 26 | Biased $q$-Deviate, Grouped Sign, and Heavy-Sign Compression Operators |
| `Cocoercive` | 59 | Cocoercive Finite-Sum Operators, Variational Inequalities, and Bilinear Saddle Points |
| `Contractive` | 53 | Contractive Compression Operators |
| `LayerSmooth` | 28 | Layer-Wise Smoothness and Block Descent Inequalities |
| `MatrixUnbiased` | 19 | Matrix-Weighted Unbiased Compression Operators |
| `MidTreadQuantizer` | 32 | Uniform Asymmetric Mid-Tread Scalar and Vector Quantizers |
| `MultiWorkerUnbiased` | 36 | Multi-Worker Unbiased Compression and Conditional Variance Reduction |
| `RandK` | 22 | Rand-K Random Coordinate Sparsification Compressor |
| `Repeated` | 15 | Repeated Residual Compression Operators |
| `ScaledSign` | 37 | Scaled Sign Compression Operators |
| `StochasticQuantization` | 24 | Multi-Level Stochastic Quantization (QSGD) Compressors |
| `TopK` | 33 | Top-K Coordinate Sparsification Compressor |
| `Unbiased` | 43 | Unbiased Stochastic Compression Operators |

### Absolute Compression Operators

`PaperLib.Optimization.Compression.Absolute` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/Absolute.lean) · 41 public theorems · 3 definitions · 568 lines

Reusable theory of deterministic and stochastic $\Delta$-absolute (bounded-error) compression operators on real normed and Hilbert spaces $H$, including finite-sum averaging, product-measure lifting, independent multi-client averaging, and sharpness and class-separation witnesses:

- **Deterministic (`Optimization.IsDetAbsoluteCompressor`)**: $\Delta \ge 0$ and $\|C(u) - u\|^2 \le \Delta^2$, monotonicity, identity ($\Delta = 0$), shift ($\Delta = \|e\|$), and finite uniform averaging via Jensen's inequality.
- **Stochastic (`Optimization.IsAbsoluteCompressor`)**: $\Delta \ge 0$, $L^2(\mu)$ membership, uniform error bound $\int \|C(\xi, u) - u\|^2\,d\mu(\xi) \le \Delta^2$, second-moment bound $\le 2\Delta^2 + 2\|u\|^2$, and deterministic liftings.
- **Product lifting & multi-client averaging**: $L^2(P_0 \otimes \mu)$ lifting and uniform bound $\le \Delta^2$ over $L^2(P_0)$ inputs, product averaging on $\bigotimes_i \mu_i$, and $n$-client random-input averaging on $P_0 \otimes \bigotimes_{i=0}^{n-1} \mu_i$.
- **Witnesses & separation**: Rademacher additive dithering (`Optimization.rademacherDither`) under `Optimization.fairCoinMeasure`, sharpness, separation at $0$ from contractive compressors, and a witness on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- **Deterministic**: `IsDetAbsoluteCompressor`, `isDetAbsoluteCompressor_def`, `isDetAbsoluteCompressor_iff`, `IsDetAbsoluteCompressor.nonneg`, `IsDetAbsoluteCompressor.apply`, `IsDetAbsoluteCompressor.mono`, `isDetAbsoluteCompressor_id`, `isDetAbsoluteCompressor_shift`, `isDetAbsoluteCompressor_finset_avg`.
- **Stochastic**: `IsAbsoluteCompressor`, `isAbsoluteCompressor_def`, `isAbsoluteCompressor_iff`, `IsAbsoluteCompressor.nonneg`, `IsAbsoluteCompressor.memLp_apply`, `IsAbsoluteCompressor.aestronglyMeasurable`, `IsAbsoluteCompressor.integrable`, `IsAbsoluteCompressor.memLp_sub`, `IsAbsoluteCompressor.integrable_sub`, `IsAbsoluteCompressor.integral_norm_sub_sq_le`, `IsAbsoluteCompressor.integral_norm_sq_le`, `IsAbsoluteCompressor.mono`, `isAbsoluteCompressor_id`, `IsDetAbsoluteCompressor.isAbsoluteCompressor`, `isAbsoluteCompressor_of_det`.
- **Product lifting & multi-client averaging**: `IsAbsoluteCompressor.memLp_prod_comp`, `IsAbsoluteCompressor.memLp_prod_comp_sub`, `IsAbsoluteCompressor.integral_prod_norm_comp_sub_sq_le`, `isAbsoluteCompressor_pi_avg`, `memLp_prod_pi_avg_of_isAbsoluteCompressor`, `memLp_prod_pi_avg_sub_of_isAbsoluteCompressor`, `integral_prod_pi_norm_avg_sub_sq_le_of_isAbsoluteCompressor`.
- **Witnesses & separation**: `not_isDetContractiveCompressor_of_apply_zero_ne_zero`, `IsContractiveCompressor.ae_apply_zero_eq_zero`, `not_isContractiveCompressor_of_apply_zero_ne_zero`, `rademacherDither`, `rademacherDither_def`, `rademacherDither_true`, `rademacherDither_false`, `stronglyMeasurable_rademacherDither`, `stronglyMeasurable_uncurry_rademacherDither`, `integral_norm_rademacherDither_sub_sq`, `isAbsoluteCompressor_rademacherDither`, `not_isAbsoluteCompressor_of_lt`, `exists_nontrivial_absoluteCompressor_witness`.

**Literature-linked results**

- *theorem, close match* — Jensen averaging and second-moment bounds `≤ 2Δ^2 + 2‖u‖^2`, Fubini product-measure lifting over `L^2(P_0)` random inputs, multi-client independent averaging, and separation of additive dithering from contractive compressors at `u = 0`. (41 declarations; Alistarh, Grubic, Li et al. 2017; Stich, Cordonnier & Jaggi 2018; Beznosikov, Horváth, Richtárik & Safaryan 2020)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Alistarh, Grubic, Li et al. 2017](https://arxiv.org/abs/1610.02132), *QSGD: Communication-Efficient SGD via Gradient Quantization and Encoding*; [Stich, Cordonnier & Jaggi 2018](https://arxiv.org/abs/1809.07599), *Sparsified SGD with Memory*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*


### Biased $q$-Deviate, Grouped Sign, and Heavy-Sign Compression Operators

`PaperLib.Optimization.Compression.Biased` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/Biased.lean) · 26 public theorems · 4 definitions · 550 lines

Reusable theory of deterministic biased $q$-deviate compression operators $C : H \to H$ on real normed and inner product spaces $H$, extending `Optimization.IsDetContractiveCompressor` and `Optimization.topKApply` with blockwise Grouped Sign and composed Heavy-Sign compressors:

- **Biased $q$-deviate compressors (`Optimization.IsDeviateCompressor`)**: $0 \le q < 1$ and $\|C(x) - x\|^2 \le q^2 \|x\|^2$ for all $x \in H$, equivalence with `Optimization.IsDetContractiveCompressor C (1 - q ^ 2)`, parameter monotonicity, and identity compression ($q = 0$).
- **Top-$K$ energy retention & deviate-compressor bridge**: energy lower bound $(r / d)\|x\|^2 \le \|C_{\mathrm{Top}K}(x)\|^2$ (`Optimization.mul_norm_sq_le_norm_topKApply_sq`) and `Optimization.isDeviateCompressor_topK` ($q = \sqrt{1 - r / d}$).
- **Grouped Sign compressor (`Optimization.blockSize`, `Optimization.groupedSignApply`)**: maps each block $I_g$ of a coordinate partition `grp : ι → κ` to $(\|x_{I_g}\|_1 / |I_g|)\,\mathrm{sign}(x_{I_g})$, with Borel measurability and $q$-deviate contraction $q = \sqrt{1 - 1 / D}$ where $D \ge \max_g |I_g|$.
- **Heavy-Sign compressor (`Optimization.heavySignApply`)**: composition $C_{\mathrm{hv}}(x) = C_s(C_{\mathrm{Top}K}(x))$, exploiting coordinate orthogonality $\langle C_s(C_{\mathrm{Top}K}(x)) - C_{\mathrm{Top}K}(x), C_{\mathrm{Top}K}(x) - x\rangle = 0$ (preserved by $\mathrm{sign}(0) = 0$) to establish Borel measurability and $q$-deviate contraction with $q = \sqrt{1 - r / (d \cdot D)}$.
- **Sharpness and counterexample witnesses**: Top-$K$ contraction sharpness and failure of contraction under an unzeroed $\pm 1$ sign map.

**Main declarations**

- **Biased $q$-deviate predicate & bridges**: `Optimization.IsDeviateCompressor`, `Optimization.isDeviateCompressor_def`, `Optimization.isDeviateCompressor_iff`, `Optimization.IsDeviateCompressor.nonneg`, `Optimization.IsDeviateCompressor.lt_one`, `Optimization.IsDeviateCompressor.norm_sub_sq_le`, `Optimization.IsDeviateCompressor.isDetContractiveCompressor`, `Optimization.isDeviateCompressor_iff_isDetContractiveCompressor`, `Optimization.IsDeviateCompressor.mono`, `Optimization.isDeviateCompressor_id`.
- **Top-$K$ energy & deviate bound**: `Optimization.mul_norm_sq_le_norm_topKApply_sq`, `Optimization.isDeviateCompressor_topK`.
- **Grouped Sign compressor**: `Optimization.blockSize`, `Optimization.blockSize_def`, `Optimization.blockSize_pos_of_mem`, `Optimization.groupedSignApply`, `Optimization.groupedSignApply_def`, `Optimization.groupedSignApply_apply`, `Optimization.measurable_groupedSignApply`, `Optimization.norm_groupedSignApply_sub_sq_le`, `Optimization.isDeviateCompressor_groupedSign`.
- **Heavy-Sign compressor**: `Optimization.heavySignApply`, `Optimization.heavySignApply_def`, `Optimization.heavySignApply_apply`, `Optimization.measurable_heavySignApply`, `Optimization.inner_heavySignApply_sub_topKApply_sub`, `Optimization.norm_heavySignApply_sub_sq_le`, `Optimization.isDeviateCompressor_heavySign`.
- **Witnesses**: `Optimization.not_isDeviateCompressor_topK_of_lt`, `Optimization.exists_unitSign_heavySign_noncontraction`.

**Literature-linked results**

- *theorem, close match* — Equivalence `IsDeviateCompressor C q ↔ IsDetContractiveCompressor C (1 - q^2)`, Top-`K` energy retention `(r/d)‖x‖^2 ≤ ‖TopK(x)‖^2`, `√(1 - 1/D)`-deviate contraction of `groupedSignApply`, and Pythagorean `√(1 - r/(d D))`-contraction of `heavySignApply`. (27 declarations; Beznosikov, Horváth, Richtárik & Safaryan 2020; Karimireddy, Rebjock, Stich & Jaggi 2019; Bernstein, Wang, Azizzadenesheli & Anandkumar 2018)

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Karimireddy, Rebjock, Stich & Jaggi 2019](https://arxiv.org/abs/1901.09847), *Error Feedback Fixes SignSGD and other Gradient Compression Schemes*; [Bernstein, Wang, Azizzadenesheli & Anandkumar 2018](https://arxiv.org/abs/1802.04434), *signSGD: Compressed Optimisation for Non-Convex Problems*


### Cocoercive Finite-Sum Operators, Variational Inequalities, and Bilinear Saddle Points

`PaperLib.Optimization.Compression.Cocoercive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/Cocoercive.lean) · 59 public theorems · 5 definitions · 1,088 lines

General theory for finite-sum cocoercive operators, unconstrained variational inequality equivalences, convex-concave saddle-point gradient equivalences, and strongly monotone cocoercive bilinear saddle-point operators in real Hilbert spaces:

1. **Inverse-modulus cocoercivity and finite-sum averaging**: equivalence `isCocoercive_inv_iff` relating `IsCocoercive (1 / ℓ) T` to the squared-norm bound `‖T x - T y‖ ^ 2 ≤ ℓ * ⟪T x - T y, x - y⟫_ℝ`, Jensen-type norm-averaging bound `norm_finset_avg_sq_le`, preservation of cocoercivity under `Finset` and `Fintype` averaging (`norm_avg_sub_sq_le_of_cocoercive`, `IsCocoercive.finset_avg`, `IsCocoercive.fintype_avg`), and positivity and modulus comparison `μ ≤ ℓ` against `μ`-strong monotonicity (`pos_and_le_of_isStronglyMonotone_of_cocoercive` and its `Finset`/`Fintype` average forms).
2. **Unconstrained variational inequalities and convex-concave saddle-point operators**: equivalence `GameTheory.isVariationalInequalitySol_univ_iff_eq_zero` between unconstrained variational inequality solutions and zeros of the operator, the product saddle-point gradient operator `Optimization.saddleGradOp`, and the characterization `Optimization.isSaddlePointOn_univ_iff_saddleGradOp_eq_zero` equating global saddle points of convex-concave functions with zeros of `saddleGradOp`.
3. **Strongly monotone cocoercive bilinear saddle-point operators**: the regularized bilinear saddle-point objective `Optimization.bilinearSaddleObj` and operator `Optimization.bilinearSaddleOp` on `WithLp 2 (H₁ × H₂)` for a bounded linear coupling `A : H₂ →L[ℝ] H₁`, partial gradient formulas, convexity/concavity, exact inner-product and squared-norm identities, `lam`-strong monotonicity (`Optimization.isStronglyMonotoneOperator_bilinearSaddleOp`), `(lam + ‖A‖ ^ 2 / lam)`-cocoercivity (`Optimization.isCocoercive_bilinearSaddleOp`), and finite-dimensional matrix specializations `Optimization.matrixBilinearSaddleObj` and `Optimization.matrixBilinearSaddleOp`.
4. **Nontrivial positive and sharpness witnesses**: concrete nonzero coupled Hilbert-space and `2 × 2` matrix saddle-point witnesses, failure of cocoercivity and strong monotonicity at `lam = 0`, and non-cocoercivity of the monotone `1`-Lipschitz rotation `GameTheory.planarSkew` (`not_isCocoercive_planarSkew`).

**Main declarations**

- `isCocoercive_inv_iff`, `norm_finset_avg_sq_le`, `norm_avg_sub_sq_le_of_cocoercive`, `IsCocoercive.finset_avg`, `IsCocoercive.fintype_avg`, `isCocoercive_inv_finset_avg`, `isCocoercive_inv_fintype_avg`, `nonempty_of_isStronglyMonotoneOperator_finset_avg`, `pos_and_le_of_isStronglyMonotone_of_cocoercive`, `pos_and_le_of_isStronglyMonotone_of_cocoercive_avg`, `pos_and_le_of_isStronglyMonotone_of_cocoercive_fintype_avg`.
- `GameTheory.isVariationalInequalitySol_univ_iff_eq_zero`, `isSaddlePointOn_univ_iff`.
- `Optimization.saddleGradOp`, `Optimization.saddleGradOp_def`, `Optimization.saddleGradOp_apply`, `Optimization.saddleGradOp_fst`, `Optimization.saddleGradOp_snd`, `Optimization.saddleGradOp_eq_zero_iff`, `Optimization.isSaddlePointOn_univ_iff_saddleGradOp_eq_zero`, `Optimization.isVariationalInequalitySol_univ_saddleGradOp_iff_isSaddlePointOn`.
- `Optimization.bilinearSaddleObj`, `Optimization.bilinearSaddleObj_def`, `Optimization.bilinearSaddleObj_zero`, `Optimization.bilinearSaddleOp`, `Optimization.bilinearSaddleOp_def`, `Optimization.bilinearSaddleOp_apply`, `Optimization.bilinearSaddleOp_fst`, `Optimization.bilinearSaddleOp_snd`, `Optimization.bilinearSaddleOp_sub`, `Optimization.hasGradientAt_bilinearSaddleObj_fst`, `Optimization.hasGradientAt_bilinearSaddleObj_snd`, `Optimization.strongConvexOn_bilinearSaddleObj_fst`, `Optimization.convexOn_bilinearSaddleObj_fst`, `Optimization.strongConvexOn_neg_bilinearSaddleObj_snd`, `Optimization.concaveOn_bilinearSaddleObj_snd`, `Optimization.bilinearSaddleOp_eq_saddleGradOp`, `Optimization.isSaddlePointOn_univ_iff_bilinearSaddleOp_eq_zero`, `Optimization.isVariationalInequalitySol_univ_bilinearSaddleOp_iff_isSaddlePointOn`, `Optimization.inner_bilinearSaddleOp_sub`, `Optimization.isStronglyMonotoneOperator_bilinearSaddleOp`, `Optimization.norm_bilinearSaddleOp_sub_sq_eq`, `Optimization.norm_bilinearSaddleOp_sub_sq_le`, `Optimization.lipschitzWith_bilinearSaddleOp`, `Optimization.isCocoercive_bilinearSaddleOp`.
- `Optimization.matrixBilinearSaddleObj`, `Optimization.matrixBilinearSaddleObj_def`, `Optimization.matrixBilinearSaddleOp`, `Optimization.matrixBilinearSaddleOp_def`, `Optimization.matrixBilinearSaddleOp_apply`, `Optimization.matrixBilinearSaddleOp_fst`, `Optimization.matrixBilinearSaddleOp_snd`, `Optimization.matrixBilinearSaddleObj_eq_bilinearSaddleObj`, `Optimization.matrixBilinearSaddleOp_eq_bilinearSaddleOp`, `Optimization.isStronglyMonotoneOperator_matrixBilinearSaddleOp`, `Optimization.isCocoercive_matrixBilinearSaddleOp`, `Optimization.isSaddlePointOn_univ_iff_matrixBilinearSaddleOp_eq_zero`.
- `Optimization.exists_nontrivial_bilinearSaddleOp_witness`, `Optimization.not_isCocoercive_bilinearSaddleOp_zero`, `Optimization.not_isStronglyMonotoneOperator_bilinearSaddleOp_zero`, `isMonotoneOperator_planarSkew`, `not_isCocoercive_planarSkew`, `not_isStronglyMonotoneOperator_planarSkew`, `Optimization.matrixBilinearSaddleOp_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Preservation of `(1/ℓ)`-cocoercivity under `Finset`/`Fintype` averaging, modulus bound `μ ≤ ℓ` against `μ`-strong monotonicity, equivalence of global convex-concave saddle points with zeros of `saddleGradOp`, and `λ`-strong monotonicity + `(λ + ‖A‖^2 / λ)`-cocoercivity of `bilinearSaddleOp`. (59 declarations; Vũ 2013; Rockafellar 1976; Rockafellar & Wets 1998)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Vũ 2013](https://doi.org/10.1007/s10444-011-9254-8), *A splitting algorithm for dual monotone inclusions involving cocoercive operators*; [Rockafellar 1976](https://doi.org/10.1287/moor.1.2.97), *Augmented Lagrangians and Applications of the Proximal Point Algorithm in Convex Programming*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Contractive Compression Operators

`PaperLib.Optimization.Compression.Contractive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/Contractive.lean) · 53 public theorems · 4 definitions · 1,185 lines

Reusable theory of deterministic, stochastic, and conditional $\alpha$-contractive compression operators $\mathbb{C}(\alpha)$ on real normed, inner product, and Hilbert spaces $H$, including three-point contraction (3PC) inequalities, bridges from unbiased compressors and Rand-$K$ sparsification, product-measure lifting, conditional contractive compressors on filtrations and infinite product spaces, and positive and sharpness witnesses:

- **Deterministic contractive compressors (`Optimization.IsDetContractiveCompressor`)**: pointwise contraction $\|C(u) - u\|^2 \le (1 - \alpha)\|u\|^2$, parameter monotonicity, upper bound $\alpha \le 1$ on nontrivial spaces, identity ($\alpha = 1$) and zero ($\alpha = 0$) compressors, block-diagonal product compression on `PiLp 2 H` with minimum contraction parameter `Finset.univ.inf' Finset.univ_nonempty α` (and `⨅ i, α i`), and the deterministic three-point contraction (3PC) inequality (`IsDetContractiveCompressor.three_point_bound`).
- **Stochastic contractive compressors (`Optimization.IsContractiveCompressor`)**: $L^2(\mu)$ membership and expected squared-error contraction $\int \|C(\xi, u) - u\|^2\,d\mu(\xi) \le (1 - \alpha)\|u\|^2$, second-moment bound $\int \|C(\xi, u)\|^2\,d\mu(\xi) \le 2(2 - \alpha)\|u\|^2$, parameter monotonicity, upper bound $\alpha \le 1$ on nontrivial spaces, identity and deterministic liftings.
- **Bridges from unbiased compressors**: scaling an unbiased $\omega$-compressor by $(\omega + 1)^{-1}$ yields a contractive $(\omega + 1)^{-1}$-compressor (`IsUnbiasedCompressor.isContractiveCompressor_smul`), specializing to unscaled Rand-$K$ coordinate projection with parameter $k / d$ (`Optimization.isContractiveCompressor_unscaled_randK`).
- **Product-measure lifting and conditional contractive compressors (`Optimization.IsCondContractiveCompressor`)**: $L^2(P_0 \otimes \mu)$ lifting for jointly strongly measurable compressors over $L^2(P_0)$ random vectors, conditional contractive compressors with respect to a sub-$\sigma$-algebra $\mathcal{G}$, the conditional three-point contraction inequality (`IsCondContractiveCompressor.condExp_three_point_bound`), state-adaptive measurable deterministic compressors (`Optimization.isCondContractiveCompressor_of_det`), independent product-space lifting (`IsContractiveCompressor.isCondContractiveCompressor_prod`), and infinite-product filtration lifting with respect to `MeasureTheory.Filtration.piFinset` (`IsContractiveCompressor.isCondContractiveCompressor_infinitePi`).
- **Positive and sharpness witnesses**: the unscaled fair-coin Bernoulli sparsifier on `EuclideanSpace ℝ (Fin 2)` with $\alpha = 1 / 2$ (`Optimization.exists_nontrivial_contractiveCompressor_witness`), failure of contraction for $\alpha > 1 / 2$ (`Optimization.not_isContractiveCompressor_of_gt`) and $\alpha > 1$ (`Optimization.not_isContractiveCompressor_of_one_lt`), and a conditional witness on `Measure.infinitePi`.

**Main declarations**

- **Deterministic contractive compressors**: `Optimization.IsDetContractiveCompressor`, `Optimization.isDetContractiveCompressor_def`, `Optimization.isDetContractiveCompressor_iff`, `Optimization.IsDetContractiveCompressor.apply`, `Optimization.IsDetContractiveCompressor.mono`, `Optimization.IsDetContractiveCompressor.le_one`, `Optimization.isDetContractiveCompressor_id`, `Optimization.isDetContractiveCompressor_zero`, `Optimization.isDetContractiveCompressor_piLp`, `Optimization.isDetContractiveCompressor_piLp_ciInf`, `Optimization.IsDetContractiveCompressor.three_point_bound`.
- **Stochastic contractive compressors**: `Optimization.IsContractiveCompressor`, `Optimization.isContractiveCompressor_def`, `Optimization.isContractiveCompressor_iff`, `Optimization.IsContractiveCompressor.memLp_apply`, `Optimization.IsContractiveCompressor.aestronglyMeasurable`, `Optimization.IsContractiveCompressor.integrable`, `Optimization.IsContractiveCompressor.integral_norm_sub_sq_le`, `Optimization.IsContractiveCompressor.memLp_sub`, `Optimization.IsContractiveCompressor.integrable_sub`, `Optimization.IsContractiveCompressor.integral_norm_sq_le`, `Optimization.IsContractiveCompressor.mono`, `Optimization.IsContractiveCompressor.le_one`, `Optimization.isContractiveCompressor_id`, `Optimization.IsDetContractiveCompressor.isContractiveCompressor`, `Optimization.isContractiveCompressor_of_det`.
- **Bridges from unbiased compressors**: `Optimization.IsUnbiasedCompressor.isContractiveCompressor_smul`, `Optimization.isContractiveCompressor_unscaled_randK`, `Optimization.unscaled_randKApply_eq`.
- **Product-measure lifting**: `Optimization.IsContractiveCompressor.memLp_prod_comp`, `Optimization.IsContractiveCompressor.memLp_prod_comp_sub`, `Optimization.IsContractiveCompressor.integral_prod_norm_comp_sub_sq_le`.
- **Conditional contractive compressors**: `Optimization.IsCondContractiveCompressor`, `Optimization.isCondContractiveCompressor_def`, `Optimization.isCondContractiveCompressor_iff`, `Optimization.IsCondContractiveCompressor.memLp_comp`, `Optimization.IsCondContractiveCompressor.memLp_comp_sub`, `Optimization.IsCondContractiveCompressor.condExp_norm_sub_sq_ae_le`, `Optimization.IsCondContractiveCompressor.mono`, `Optimization.IsCondContractiveCompressor.integral_norm_sub_sq_le`, `Optimization.IsCondContractiveCompressor.condExp_three_point_bound`, `Optimization.isCondContractiveCompressor_of_det`, `Optimization.IsContractiveCompressor.isCondContractiveCompressor_prod`, `Optimization.IsContractiveCompressor.isCondContractiveCompressor_infinitePi`.
- **Witnesses**: `Optimization.bernoulliSparsifier`, `Optimization.bernoulliSparsifier_def`, `Optimization.bernoulliSparsifier_true`, `Optimization.bernoulliSparsifier_false`, `Optimization.stronglyMeasurable_bernoulliSparsifier`, `Optimization.stronglyMeasurable_uncurry_bernoulliSparsifier`, `Optimization.integral_norm_bernoulliSparsifier_sub_sq`, `Optimization.isContractiveCompressor_bernoulliSparsifier`, `Optimization.exists_nontrivial_contractiveCompressor_witness`, `Optimization.not_isContractiveCompressor_of_gt`, `Optimization.not_isContractiveCompressor_of_one_lt`, `Optimization.not_isDetContractiveCompressor_of_one_lt`, `Optimization.exists_nontrivial_condContractiveCompressor_witness`.

**Literature-linked results**

- *theorem, exact match* — Three-point contraction (3PC) inequalities, block-`PiLp 2` minimum-parameter preservation, `(ω + 1)⁻¹` rescaling bridge from `ω`-unbiased compressors (specializing to unscaled Rand-`K`), and Fubini / filtration lifting. (53 declarations; Stich, Cordonnier & Jaggi 2018; Beznosikov, Horváth, Richtárik & Safaryan 2020; Richtárik, Sokolov & Fatkhullin 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Stich, Cordonnier & Jaggi 2018](https://arxiv.org/abs/1809.07599), *Sparsified SGD with Memory*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Richtárik, Sokolov & Fatkhullin 2021](https://arxiv.org/abs/2106.05203), *EF21: A New, Simpler, Theoretically Better, and Practically Faster Error Feedback*


### Layer-Wise Smoothness and Block Descent Inequalities

`PaperLib.Optimization.Compression.LayerSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/LayerSmooth.lean) · 28 public theorems · 1 definitions · 616 lines

Theory of block- and layer-wise $L_i$-smooth functions on finite Euclidean $\ell^2$-product Hilbert spaces `PiLp 2 H`, bridges with coordinate-free global smoothness `TauCeti.HasLipschitzGrad` and separable/quadratic objectives, Young's squared-norm inequality, and one-step block-coordinate gradient descent inequalities:

- **Layer-wise smoothness (`Optimization.IsLayerSmooth`)**: for a coordinate family of smoothness moduli `L : ι → ℝ`, `IsLayerSmooth L f g` requires `0 ≤ L i` for every `i : ι`, Fréchet differentiability `HasFDerivAt f (innerSL ℝ (g x)) x` at every `x : PiLp 2 H`, and the anisotropic quadratic upper bound `f (x + s) ≤ f x + ⟪g x, s⟫_ℝ + (1 / 2) * ∑ i, L i * ‖s i‖ ^ 2`.
- **Global and separable bridges**:
- `Optimization.isLayerSmooth_const_of_hasLipschitzGrad`: every globally `L`-smooth function on `PiLp 2 H` is layer-wise smooth with constant weight `fun _ ↦ L`.
- `Optimization.IsLayerSmooth.apply_le_const` and `Optimization.IsLayerSmooth.mono_const`: when `[Nonempty ι]`, `IsLayerSmooth L f g` yields a global quadratic upper bound with constant `Finset.univ.sup' Finset.univ_nonempty L`.
- `Optimization.isLayerSmooth_of_separable` and `Optimization.hasLipschitzGrad_of_separable`: a separable sum `∑ i, f_i (x i)` of `L i`-smooth components satisfies `IsLayerSmooth L` and `TauCeti.HasLipschitzGrad (Finset.univ.fold max 0 L)`.
- `Optimization.isLayerSmooth_half_norm_sq_weighted`, `Optimization.hasLipschitzGrad_half_norm_sq_weighted`, and `Optimization.isLayerSmooth_half_norm_sq`: weighted and unweighted quadratic potentials `(1 / 2) * ∑ i, w i * ‖x i‖ ^ 2`.
- **Young's inequality and one-step layer-wise descent**:
- `Optimization.norm_add_sq_le_young` and `Optimization.norm_sub_sq_le_young`: `‖x + y‖ ^ 2 ≤ (1 + ζ) * ‖x‖ ^ 2 + (1 + ζ⁻¹) * ‖y‖ ^ 2` for `0 < ζ` in any real seminormed additive commutative group.
- `Optimization.inner_add_half_norm_sq_step_eq`: exact Hilbert-space completion-of-squares identity for a step `xNext = x - γ • uHat` (`γ ≠ 0`).
- `Optimization.IsLayerSmooth.descent_step_le`, `Optimization.IsLayerSmooth.descent_step_exact_le`, and `Optimization.IsLayerSmooth.descent_step_young_le`: one-step descent bounds for block-wise step sizes `γ : ι → ℝ` (`∀ i, 0 < γ i`) and arbitrary gradient estimators `uHat`.
- **Nontrivial positive and sharpness witnesses**:
- `Optimization.exists_nontrivial_isLayerSmooth_witness`: anisotropic quadratic on `PiLp 2 (fun _ : Fin 2 ↦ EuclideanSpace ℝ (Fin 2))` with weights `(1, 4)` that is `IsLayerSmooth ![1, 4]` and `TauCeti.HasLipschitzGrad 4` and achieves strict descent under a coordinate-weighted step.
- `Optimization.not_isLayerSmooth_half_norm_sq_of_lt`: sharpness showing `(1 / 2) * ‖x‖ ^ 2` fails `IsLayerSmooth ![L₀, L₁]` whenever `L₀ < 1`.

**Main declarations**

- **Layer-wise smoothness**: `Optimization.IsLayerSmooth`, `Optimization.isLayerSmooth_def`, `Optimization.isLayerSmooth_iff`, `Optimization.IsLayerSmooth.nonneg`, `Optimization.IsLayerSmooth.hasFDerivAt`, `Optimization.IsLayerSmooth.differentiable`, `Optimization.IsLayerSmooth.continuous`, `Optimization.IsLayerSmooth.apply_add_le`, `Optimization.IsLayerSmooth.apply_le`, `Optimization.IsLayerSmooth.mono`, `Optimization.IsLayerSmooth.add`, `Optimization.IsLayerSmooth.smul`, `Optimization.isLayerSmooth_zero`.
- **Global & separable bridges**: `Optimization.isLayerSmooth_const_of_hasLipschitzGrad`, `Optimization.IsLayerSmooth.apply_le_const`, `Optimization.IsLayerSmooth.mono_const`, `Optimization.isLayerSmooth_of_separable`, `Optimization.hasLipschitzGrad_of_separable`, `Optimization.isLayerSmooth_half_norm_sq_weighted`, `Optimization.hasLipschitzGrad_half_norm_sq_weighted`, `Optimization.isLayerSmooth_half_norm_sq`.
- **Young's inequality & block descent**: `Optimization.norm_add_sq_le_young`, `Optimization.norm_sub_sq_le_young`, `Optimization.inner_add_half_norm_sq_step_eq`, `Optimization.IsLayerSmooth.descent_step_le`, `Optimization.IsLayerSmooth.descent_step_exact_le`, `Optimization.IsLayerSmooth.descent_step_young_le`.
- **Witnesses**: `Optimization.exists_nontrivial_isLayerSmooth_witness`, `Optimization.not_isLayerSmooth_half_norm_sq_of_lt`.

**Literature-linked results**

- *theorem, close match* — Two-way bridges between `IsLayerSmooth` and global `HasLipschitzGrad`, separable sum and weighted quadratic certifications, Young's `(1 + ζ)`/`(1 + ζ⁻¹)` squared-norm inequality, and one-step block-coordinate gradient descent bounds. (28 declarations; Richtárik, Sokolov & Fatkhullin 2021; Beznosikov, Horváth, Richtárik & Safaryan 2020; Nesterov 2004)

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Richtárik, Sokolov & Fatkhullin 2021](https://arxiv.org/abs/2106.05203), *EF21: A New, Simpler, Theoretically Better, and Practically Faster Error Feedback*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*


### Matrix-Weighted Unbiased Compression Operators

`PaperLib.Optimization.Compression.MatrixUnbiased` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/MatrixUnbiased.lean) · 19 public theorems · 4 definitions · 566 lines

Flags: 2 formalization caveats

Reusable theory of matrix-weighted unbiased stochastic compression operators $C : \Xi \to \mathbb{R}^\iota \to \mathbb{R}^\iota$ parameterized by a positive-semidefinite variance matrix $\Omega \in M_{\iota \times \iota}(\mathbb{R})$ on the finite-dimensional Euclidean space $\ell^2(\iota, \mathbb{R})$.

**Main declarations**

- **Matrix-weighted unbiased compressor API**: `Optimization.IsMatrixUnbiasedCompressor`, `Optimization.isMatrixUnbiasedCompressor_def`, `Optimization.isMatrixUnbiasedCompressor_iff`, `Optimization.IsMatrixUnbiasedCompressor.posSemidef`, `Optimization.IsMatrixUnbiasedCompressor.memLp_apply`, `Optimization.IsMatrixUnbiasedCompressor.integral_eq`, `Optimization.IsMatrixUnbiasedCompressor.integral_norm_inv_add_sq_le`, `Optimization.isMatrixUnbiasedCompressor_smul_one_iff`, `Optimization.IsMatrixUnbiasedCompressor.isUnbiasedCompressor_of_eigenvalues₀_bounds`, `Optimization.IsMatrixUnbiasedCompressor.isUnbiasedCompressor_eigenvalues₀`, `Optimization.IsMatrixUnbiasedCompressor.integral_norm_inv_add_sub_sq_le`.
- **Bernoulli and coordinatewise diagonal Bernoulli compressors**: `Optimization.bernoulliMeasureBool`, `Optimization.bernoulliMeasureBool_def`, `Optimization.instIsProbabilityMeasureBernoulliMeasureBool`, `Optimization.integral_bernoulliMeasureBool`, `Optimization.bernoulliCompressor`, `Optimization.bernoulliCompressor_def`, `Optimization.bernoulliCompressor_true`, `Optimization.bernoulliCompressor_false`, `Optimization.isUnbiasedCompressor_bernoulliCompressor`, `Optimization.diagBernoulliCompressor`, `Optimization.diagBernoulliCompressor_def`, `Optimization.diagBernoulliCompressor_ofLp`, `Optimization.isMatrixUnbiasedCompressor_diagBernoulliCompressor`.

**Literature-linked results**

- *theorem, close match* — Scalar `Ω = ω I` equivalence with `IsUnbiasedCompressor`, spectral eigenvalue reduction to scalar unbiasedness, and exact diagonal variance-matrix certification `Ω = diag(p⁻¹ - 1)` for `diagBernoulliCompressor`. (19 declarations; Beznosikov, Horváth, Richtárik & Safaryan 2020; Alistarh, Grubic, Li et al. 2017)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Alistarh, Grubic, Li et al. 2017](https://arxiv.org/abs/1610.02132), *QSGD: Communication-Efficient SGD via Gradient Quantization and Encoding*


### Uniform Asymmetric Mid-Tread Scalar and Vector Quantizers

`PaperLib.Optimization.Compression.MidTreadQuantizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/MidTreadQuantizer.lean) · 32 public theorems · 2 definitions · 532 lines

Flags: 1 formalization caveat

This module develops scalar and Euclidean vector uniform asymmetric mid-tread quantization operators and rounding-error bounds under standard Lean axioms inside `namespace Optimization`:

- **Scalar and vector mid-tread quantizers**: `Optimization.midTreadQuant` ($q_\Delta(x) = \Delta \lfloor x / \Delta \rfloor$) and its componentwise Euclidean lifting `Optimization.midTreadQuantVec` on `EuclideanSpace ℝ ι`, together with `_def` and `@[simp]` API lemmas (`Optimization.midTreadQuant_zero`, `Optimization.midTreadQuantVec_apply`, `Optimization.midTreadQuantVec_zero`, `Optimization.midTreadQuant_int_mul`, `Optimization.midTreadQuant_idem`), scaling equivariance, monotonicity, and cell membership.
- **Scalar half-open residual bounds**: `Optimization.midTreadQuant_le`, `Optimization.lt_midTreadQuant_add`, `Optimization.sub_midTreadQuant_nonneg`, `Optimization.sub_midTreadQuant_lt`, `Optimization.abs_sub_midTreadQuant_lt`, and `Optimization.abs_sub_midTreadQuant_le` for `0 < Δ`.
- **Euclidean vector and finite-average error bounds**: `Optimization.norm_sub_midTreadQuantVec_le`, `Optimization.norm_sub_midTreadQuantVec_lt`, `Optimization.norm_finset_avg_midTreadQuantVec_sub_le`, and `Optimization.norm_perturbed_finset_avg_midTreadQuantVec_sub_le` (plus strict nonempty-index variants).
- **Non-vacuity and sharpness witnesses**: exact half-grid evaluations and asymptotic tightness of $\sqrt{2}\,\Delta$ and $2\sqrt{2}\,\Delta$ on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Optimization.midTreadQuant`, `Optimization.midTreadQuant_def`, `Optimization.midTreadQuant_zero`, `Optimization.midTreadQuant_int_mul`, `Optimization.midTreadQuant_idem`, `Optimization.monotone_midTreadQuant`
- `Optimization.midTreadQuantVec`, `Optimization.midTreadQuantVec_def`, `Optimization.midTreadQuantVec_apply`, `Optimization.midTreadQuantVec_zero`, `Optimization.midTreadQuantVec_idem`
- `Optimization.midTreadQuant_le`, `Optimization.lt_midTreadQuant_add`, `Optimization.sub_midTreadQuant_nonneg`, `Optimization.sub_midTreadQuant_lt`, `Optimization.abs_sub_midTreadQuant_le`
- `Optimization.norm_sub_midTreadQuantVec_le`, `Optimization.norm_sub_midTreadQuantVec_lt`, `Optimization.norm_finset_avg_midTreadQuantVec_sub_le`, `Optimization.norm_perturbed_finset_avg_midTreadQuantVec_sub_le`
- `Optimization.norm_sub_midTreadQuantVec_half_step_fin2`, `Optimization.exists_norm_perturbed_finset_avg_gt_fin2`

**Literature-linked results**

- *theorem, close match* — Idempotence, integer-multiple translation equivariance, monotonicity, half-open residual sandwich `0 ≤ x - q_Δ(x) < Δ`, Euclidean `√d Δ` and finite-average quantization error bounds, and `Fin 2` tightness witnesses. (32 declarations; Alistarh, Grubic, Li et al. 2017; Stich, Cordonnier & Jaggi 2018)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Alistarh, Grubic, Li et al. 2017](https://arxiv.org/abs/1610.02132), *QSGD: Communication-Efficient SGD via Gradient Quantization and Encoding*; [Stich, Cordonnier & Jaggi 2018](https://arxiv.org/abs/1809.07599), *Sparsified SGD with Memory*


### Multi-Worker Unbiased Compression and Conditional Variance Reduction

`PaperLib.Optimization.Compression.MultiWorkerUnbiased` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/MultiWorkerUnbiased.lean) · 36 public theorems · 1 definitions · 1,252 lines

Reusable theory of conditional unbiased $\alpha$-compressors, pairwise conditionally orthogonal multi-worker averaging, and heterogeneous product-space variance reduction on real normed and Hilbert spaces, proved from standard Lean axioms.

**Main declarations**

- `Optimization.IsCondUnbiasedCompressor`, `Optimization.isCondUnbiasedCompressor_def`, `Optimization.isCondUnbiasedCompressor_iff`: conditional unbiased $\alpha$-compression with respect to a sub-$\sigma$-algebra $\mathcal{G}$, together with $L^2$ stability, conditional expectation identities, nonnegativity, monotonicity, conditional second-moment identity, and the conditional contractive bridge `Optimization.IsCondUnbiasedCompressor.isCondContractiveCompressor_smul`.
- `Optimization.condExp_norm_sum_sq_ae_eq_of_condOrthogonal`, `Optimization.condExp_norm_avg_sq_ae_eq_of_condOrthogonal`, `Optimization.integral_norm_avg_eq_of_condOrthogonal`: conditional Pythagorean and averaged variance reduction identities for pairwise conditionally orthogonal $L^2$ vectors.
- `Optimization.IsCondUnbiasedCompressor.condExp_norm_avg_sub_sq_ae_le`, `Optimization.IsCondUnbiasedCompressor.integral_norm_avg_sub_sq_le`, `Optimization.IsCondUnbiasedCompressor.integral_norm_add_avg_sub_sq_le` (and uniform-$\alpha$ corollaries): conditional, unconditional, and signal-plus-error multi-worker variance bounds.
- `Optimization.IsUnbiasedCompressor.integral_pi_heteroInner_worker_error_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_pi_heteroNorm_avg_sub_sq_eq`, `Optimization.IsUnbiasedCompressor.integral_pi_heteroNorm_avg_sub_sq_le`, `Optimization.IsUnbiasedCompressor.integral_prod_pi_heteroNorm_add_avg_sub_sq_le`: heterogeneous multi-worker variance reduction on product probability spaces.
- `Optimization.isCondUnbiasedCompressor_prod_pi`, `Optimization.condExp_inner_prod_pi_worker_error_eq_zero`: product-space conditional unbiasedness and cross-worker conditional orthogonality bridge.
- `Optimization.exists_nontrivial_heteroMultiWorker_unbiasedCompressor`, `Optimization.exists_correlated_workers_violating_variance_reduction`: positive heterogeneous multi-worker witness and correlated sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Conditional Pythagorean variance identity for pairwise conditionally orthogonal `L^2` vectors, `1/n` multi-worker variance reduction on conditional and heterogeneous product probability spaces, and rescaling bridge to `IsCondContractiveCompressor`. (36 declarations; Alistarh, Grubic, Li et al. 2017; Beznosikov, Horváth, Richtárik & Safaryan 2020; Richtárik, Sokolov & Fatkhullin 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Alistarh, Grubic, Li et al. 2017](https://arxiv.org/abs/1610.02132), *QSGD: Communication-Efficient SGD via Gradient Quantization and Encoding*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Richtárik, Sokolov & Fatkhullin 2021](https://arxiv.org/abs/2106.05203), *EF21: A New, Simpler, Theoretically Better, and Practically Faster Error Feedback*


### Rand-K Random Coordinate Sparsification Compressor

`PaperLib.Optimization.Compression.RandK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/RandK.lean) · 22 public theorems · 4 definitions · 538 lines

Flags: 2 formalization caveats

Reusable theory of the unbiased Rand-$K$ random coordinate sparsification compressor on finite real Euclidean spaces `EuclideanSpace ℝ ι`:

- Uniform probability mass function `Optimization.randKPMF` and induced probability measure `Optimization.randKMeasure` on $k$-element subsets `S ∈ Finset.univ.powersetCard k` of a finite coordinate index type `ι` with `k ≤ Fintype.card ι`.
- Scaled coordinate projection operator `Optimization.randKApply` sending $u$ to $(d / k) \sum_{j \in S} u_j e_j$ (where $d = \mathrm{card}(\iota)$), together with its linearity and joint strong measurability API.
- Unbiasedness $\int C_K(S, u)\,d\mu_K(S) = u$ (`Optimization.integral_randKApply`), exact relative compression error variance $\int \|C_K(S, u) - u\|^2\,d\mu_K(S) = (d / k - 1)\|u\|^2$ (`Optimization.integral_norm_randKApply_sub_sq`), and `Optimization.IsUnbiasedCompressor` certification (`Optimization.isUnbiasedCompressor_randK`) for `1 ≤ k ≤ d`.
- Compression ratio `Optimization.randKRatio` ($\delta = k / d$), identity $\delta \alpha = 1 - \delta$, and inverse-variance bound $\delta \le 1 / \alpha$ when $1 \le k < d$ (`Optimization.randKRatio_le_inv_variance`).
- Nontrivial positive witness on `Fin 4` with `k = 2` (`Optimization.exists_nontrivial_randK_witness`) and sharpness / unscaled-bias counterexamples (`Optimization.not_isUnbiasedCompressor_randK_of_lt`, `Optimization.not_isUnbiasedCompressor_unscaled_randK`).

**Main declarations**

- **Rand-K sampling distribution & measure**: `Optimization.randKPMF`, `Optimization.randKPMF_def`, `Optimization.randKPMF_apply_of_mem`, `Optimization.randKPMF_apply_of_notMem`, `Optimization.randKMeasure`, `Optimization.randKMeasure_def`, `Optimization.instIsProbabilityMeasureRandKMeasure`, `Optimization.integral_randKMeasure`.
- **Rand-K operator & measurability**: `Optimization.randKApply`, `Optimization.randKApply_def`, `Optimization.randKApply_apply`, `Optimization.randKApply_zero_vec`, `Optimization.randKApply_add`, `Optimization.randKApply_smul`, `Optimization.stronglyMeasurable_randKApply`, `Optimization.stronglyMeasurable_uncurry_randKApply`.
- **Unbiasedness & exact variance**: `Optimization.integral_randKApply`, `Optimization.integral_norm_randKApply_sub_sq`, `Optimization.isUnbiasedCompressor_randK`.
- **Compression ratio & inverse-variance bound**: `Optimization.randKRatio`, `Optimization.randKRatio_def`, `Optimization.randKRatio_mem_Ioc`, `Optimization.randKRatio_mul_variance_eq`, `Optimization.randKRatio_le_inv_variance`.
- **Witnesses**: `Optimization.exists_nontrivial_randK_witness`, `Optimization.not_isUnbiasedCompressor_randK_of_lt`, `Optimization.not_isUnbiasedCompressor_unscaled_randK`.

**Literature-linked results**

- *theorem, exact match* — Unbiasedness `∫ C_K(S, u) dμ_K = u`, exact variance identity `∫ ‖C_K(S, u) - u‖^2 dμ_K = (d/k - 1)‖u‖^2`, `IsUnbiasedCompressor` certification for `1 ≤ k ≤ d`, and `Fin 4` / unscaled-bias sharpness witnesses. (22 declarations; Stich, Cordonnier & Jaggi 2018; Beznosikov, Horváth, Richtárik & Safaryan 2020; Richtárik, Sokolov & Fatkhullin 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Stich, Cordonnier & Jaggi 2018](https://arxiv.org/abs/1809.07599), *Sparsified SGD with Memory*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Richtárik, Sokolov & Fatkhullin 2021](https://arxiv.org/abs/2106.05203), *EF21: A New, Simpler, Theoretically Better, and Practically Faster Error Feedback*


### Repeated Residual Compression Operators

`PaperLib.Optimization.Compression.Repeated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/Repeated.lean) · 15 public theorems · 4 definitions · 556 lines

Multi-round deterministic and stochastic repeated residual compression (error-refinement boosting) on additive groups, real normed spaces, and finite-dimensional Euclidean spaces:

- **Deterministic (`Optimization.repeatedDetCompressor`, `Optimization.repeatedDetDelta`)**: telescoping sum $\sum_{q=0}^{R-1} \Delta_q(u) = c_R(u)$, Borel measurability, geometric contraction $\|c_R(u) - u\|^2 \le (1 - \alpha)^R \|u\|^2$, and linear rate sandwich $1 - R\alpha \le (1 - \alpha)^R \le 1 - \frac{1}{2} R\alpha$ ($0 \le \alpha \le 1$, $R\alpha \le 1$).
- **Stochastic (`Optimization.repeatedCompressor`, `Optimization.repeatedDelta`)**: telescoping sum over $\omega : \mathrm{Fin}\,R \to \Xi$, pointwise and joint strong measurability, and $\mu^{\otimes R}$-contraction $\int \|c_R(\omega, u) - u\|^2\,d\mu^{\otimes R} \le (1 - \alpha)^R \|u\|^2$.
- **Top-$K$ exact recovery & Bernoulli witnesses**: sparsity $\le R K$, exact recovery $c_R(u) = u$ for $\mathrm{card}(\iota) \le R K$, all-ones sharpness for $R K < \mathrm{card}(\iota)$, and exact $2^{-R}\|u\|^2$ fair-coin Bernoulli error and sharpness.

**Main declarations**

- `Optimization.repeatedDetCompressor`, `Optimization.repeatedDetDelta`, `Optimization.repeatedDetCompressor_eq_sum_delta`, `Optimization.IsDetContractiveCompressor.repeatedDetCompressor`, `Optimization.one_sub_pow_sandwich_of_mul_le_half`, `Optimization.repeatedCompressor`, `Optimization.repeatedDelta`, `Optimization.repeatedCompressor_eq_sum_delta`, `Optimization.stronglyMeasurable_uncurry_repeatedCompressor`, `Optimization.IsContractiveCompressor.repeatedCompressor`, `Optimization.IsContractiveCompressor.integral_repeatedCompressor_sub_sq_le`, `Optimization.repeatedDetCompressor_topKApply_eq_self`, `Optimization.integral_norm_repeatedCompressor_bernoulliSparsifier_sub_sq`.

**Literature-linked results**

- *theorem, close match* — Telescoping residual-sum decomposition, geometric error decay `(1 - α)^R ‖u‖^2` in both deterministic and `μ^{⊗ R}` stochastic settings, `R`-round Top-`K` sparsity `≤ R K` with exact recovery when `d ≤ R K`, and `2^{-R}` Bernoulli sharpness. (37 declarations; Beznosikov, Horváth, Richtárik & Safaryan 2020; Stich, Cordonnier & Jaggi 2018; Karimireddy, Rebjock, Stich & Jaggi 2019)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Stich, Cordonnier & Jaggi 2018](https://arxiv.org/abs/1809.07599), *Sparsified SGD with Memory*; [Karimireddy, Rebjock, Stich & Jaggi 2019](https://arxiv.org/abs/1901.09847), *Error Feedback Fixes SignSGD and other Gradient Compression Schemes*


### Scaled Sign Compression Operators

`PaperLib.Optimization.Compression.ScaledSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/ScaledSign.lean) · 37 public theorems · 10 definitions · 836 lines

Reusable theory of the binary scaled-sign compressor on real finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι` and matrix spaces `Matrix m n ℝ`, with arbitrary tie-breaking at zero coordinates:

- **Binary and scaled-sign operators (`Optimization.binarySignBit`, `Optimization.binarySignVec`, `Optimization.scaledSignCompress`)**: maps each coordinate to $\pm 1$ (`binarySignBit (tie i)` at zero, `Real.sign` otherwise) and scales by the average $\ell_1$ magnitude `(\sum_i |u_i|) / |ι|`.
- **Exact squared-error identity & deterministic/stochastic contractivity**: $\|\mathcal{C}(u) - u\|^2 = \|u\|^2 - \|u\|_1^2 / d \le (1 - 1 / d)\|u\|^2$ for every tie-breaking vector (`Optimization.norm_scaledSignCompress_sub_sq`, `Optimization.isDetContractiveCompressor_scaledSignCompress`), uniformly lifting to the fair-coin probability measure (`Optimization.scaledSignMeasure`, `Optimization.isContractiveCompressor_scaledSignCompress`).
- **Matrix Frobenius lift (`Matrix.entryBinarySign`, `Matrix.scaledSignCompress`)**: Frobenius norm identity, nonexpansiveness $\|\mathcal{C}(A)\|_F \le \|A\|_F$, deterministic and stochastic $(1 / (mn))$-contractivity under `Matrix.Norms.Frobenius`.
- **Sharpness & negative witnesses**: $1$-sparse sharpness attaining equality at $1 / d$, failure of contractivity for unscaled `binarySignVec` (`Optimization.not_isDetContractiveCompressor_binarySignVec`), and failure of spectral-norm contractivity for `Matrix.scaledSignCompress` on $n \times n$ matrices ($n \ge 2$) via $Y_\delta = (1 - \delta) I_n + \delta J_n$ (`Matrix.not_isDetContractiveCompressor_spectralNorm_scaledSignCompress`).

**Main declarations**

- **Vector operators & contractivity**: `Optimization.binarySignBit`, `Optimization.binarySignBit_def`, `Optimization.binarySignBit_sq`, `Optimization.abs_binarySignBit`, `Optimization.binarySignVec`, `Optimization.binarySignVec_def`, `Optimization.binarySignVec_apply`, `Optimization.binarySignVec_smul_pos`, `Optimization.scaledSignCompress`, `Optimization.scaledSignCompress_def`, `Optimization.scaledSignCompress_apply`, `Optimization.scaledSignCompress_zero`, `Optimization.scaledSignCompress_smul`, `Optimization.norm_scaledSignCompress_sub_sq`, `Optimization.norm_scaledSignCompress_le`, `Optimization.isDetContractiveCompressor_scaledSignCompress`, `Optimization.scaledSignPMF`, `Optimization.scaledSignPMF_def`, `Optimization.scaledSignMeasure`, `Optimization.scaledSignMeasure_def`, `Optimization.instIsProbabilityMeasureScaledSignMeasure`, `Optimization.isContractiveCompressor_scaledSignCompress`, `Optimization.stronglyMeasurable_uncurry_scaledSignCompress`.
- **Matrix operators & Frobenius contractivity**: `Matrix.entryBinarySign`, `Matrix.entryBinarySign_def`, `Matrix.entryBinarySign_apply`, `Matrix.entryBinarySign_smul_pos`, `Matrix.scaledSignCompress`, `Matrix.scaledSignCompress_def`, `Matrix.scaledSignCompress_apply`, `Matrix.scaledSignCompress_zero`, `Matrix.frobenius_norm_scaledSignCompress_sub_sq`, `Matrix.frobenius_norm_scaledSignCompress_le`, `Matrix.isDetContractiveCompressor_matrix_scaledSignCompress`, `Matrix.scaledSignMatrixPMF`, `Matrix.scaledSignMatrixMeasure`, `Matrix.instIsProbabilityMeasureScaledSignMatrixMeasure`, `Matrix.isContractiveCompressor_matrix_scaledSignCompress`.
- **Sharpness & non-contractivity witnesses**: `Optimization.exists_scaledSignCompress_sharpness`, `Optimization.not_isDetContractiveCompressor_scaledSignCompress_of_gt`, `Optimization.not_isDetContractiveCompressor_binarySignVec`, `Matrix.not_isDetContractiveCompressor_spectralNorm_scaledSignCompress`.

**Literature-linked results**

- *theorem, exact match* — Exact squared-error identity `‖C(u) - u‖^2 = ‖u‖^2 - ‖u‖_1^2 / d ≤ (1 - 1/d)‖u‖^2`, `(1/(m n))`-Frobenius contractivity of `Matrix.scaledSignCompress`, `1`-sparse sharpness, non-contractivity of unscaled `binarySignVec`, and spectral-norm counterexample for `n ≥ 2`. (37 declarations; Karimireddy, Rebjock, Stich & Jaggi 2019; Bernstein, Wang, Azizzadenesheli & Anandkumar 2018; Beznosikov, Horváth, Richtárik & Safaryan 2020)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Karimireddy, Rebjock, Stich & Jaggi 2019](https://arxiv.org/abs/1901.09847), *Error Feedback Fixes SignSGD and other Gradient Compression Schemes*; [Bernstein, Wang, Azizzadenesheli & Anandkumar 2018](https://arxiv.org/abs/1802.04434), *signSGD: Compressed Optimisation for Non-Convex Problems*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*


### Multi-Level Stochastic Quantization (QSGD) Compressors

`PaperLib.Optimization.Compression.StochasticQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/StochasticQuantization.lean) · 24 public theorems · 5 definitions · 776 lines

Flags: 3 formalization caveats

Reusable theory of multi-level stochastic quantization (`QSGD`) compression operators on finite-dimensional real Euclidean spaces `EuclideanSpace ℝ ι` (`[Fintype ι]`), formalized under standard Lean axioms:

- **Uniform probability measures on `[0, 1]` and `[0, 1]^ι`**: `Optimization.unitIntervalMeasure` (`volume.restrict (Set.Icc 0 1)`) and its finite product measure `Optimization.unitCubeMeasure ι`, together with `IsProbabilityMeasure` instances and exact scalar expectation and variance identities for randomized floor rounding `⌊r + ξ⌋`.
- **QSGD scaling factor and operators**: the normalization factor `Optimization.qsgdScale d s = 1 + min (d / s^2) (√d / s)`, the unscaled multi-level stochastic quantizer `Optimization.unscaledQsgdApply` sending `v` to `i ↦ (‖v‖ / s) * Real.sign (v i) * ⌊s * |v i| / ‖v‖ + ξ i⌋`, and the contractive rescaled quantizer `Optimization.qsgdApply` (`(qsgdScale d s)⁻¹ • unscaledQsgdApply s ξ v`), together with joint strong measurability of their uncurried maps on `(ι → ℝ) × EuclideanSpace ℝ ι`.
- **Unbiasedness, variance bound, and contractive compression guarantees**: for every `0 < s`, `unscaledQsgdApply s` is an unbiased compressor under `unitCubeMeasure ι` with relative variance parameter `min (d / s^2) (√d / s)` (`Optimization.isUnbiasedCompressor_unscaledQsgd`), and `qsgdApply s` is a stochastic `(qsgdScale d s)⁻¹`-contractive compressor (`Optimization.isContractiveCompressor_qsgd`) with `(qsgdScale d s)⁻¹ ∈ Set.Ioc 0 1`.
- **Strict scaling and impossibility of unbiasedness / `1`-contractivity**: strict inequality `1 < qsgdScale d s` for `1 ≤ d` and `0 < s`, together with impossibility of unbiasedness and of `1`-contractivity for `qsgdApply s` on any nonempty finite index type.

**Main declarations**

- **Uniform `[0, 1]` and `[0, 1]^ι` measures**: `Optimization.unitIntervalMeasure`, `Optimization.unitIntervalMeasure_def`, `Optimization.instIsProbabilityMeasureUnitIntervalMeasure`, `Optimization.unitCubeMeasure`, `Optimization.unitCubeMeasure_def`, `Optimization.instIsProbabilityMeasureUnitCubeMeasure`.
- **QSGD scale & operators**: `Optimization.qsgdScale`, `Optimization.qsgdScale_def`, `Optimization.one_le_qsgdScale`, `Optimization.qsgdScale_pos`, `Optimization.qsgdScale_inv_mem_Ioc`, `Optimization.unscaledQsgdApply`, `Optimization.unscaledQsgdApply_def`, `Optimization.unscaledQsgdApply_apply`, `Optimization.unscaledQsgdApply_zero`, `Optimization.qsgdApply`, `Optimization.qsgdApply_def`, `Optimization.qsgdApply_apply`, `Optimization.qsgdApply_zero`.
- **Measurability, unbiasedness & contractive guarantees**: `Optimization.stronglyMeasurable_unscaledQsgdApply`, `Optimization.stronglyMeasurable_uncurry_unscaledQsgdApply`, `Optimization.stronglyMeasurable_qsgdApply`, `Optimization.stronglyMeasurable_uncurry_qsgdApply`, `Optimization.integral_unscaledQsgdApply`, `Optimization.integral_norm_unscaledQsgdApply_sub_sq_le`, `Optimization.isUnbiasedCompressor_unscaledQsgd`, `Optimization.integral_qsgdApply`, `Optimization.isContractiveCompressor_qsgd`.
- **Strict scaling & sharpness**: `Optimization.one_lt_qsgdScale`, `Optimization.not_isUnbiasedCompressor_qsgd`, `Optimization.not_isContractiveCompressor_qsgd_one`.

**Literature-linked results**

- *theorem, exact match* — Exact expectation and variance of randomized floor rounding `⌊r + ξ⌋`, Alistarh et al. unbiasedness and `min(d/s^2, √d/s)` variance bound for `unscaledQsgdApply`, `(qsgdScale d s)⁻¹`-contractivity of `qsgdApply`, and `Fin 4` sharpness witnesses. (28 declarations; Alistarh, Grubic, Li et al. 2017; Beznosikov, Horváth, Richtárik & Safaryan 2020)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Alistarh, Grubic, Li et al. 2017](https://arxiv.org/abs/1610.02132), *QSGD: Communication-Efficient SGD via Gradient Quantization and Encoding*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*


### Top-K Coordinate Sparsification Compressor

`PaperLib.Optimization.Compression.TopK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/TopK.lean) · 33 public theorems · 5 definitions · 621 lines

Flags: 1 formalization caveat

Reusable theory of the deterministic Top-$K$ coordinate sparsification compressor on finite-dimensional real Euclidean spaces `EuclideanSpace ℝ ι`:

- Deterministic tie-breaking rank `Optimization.topKRankFin` on `Fin d`, counting the number of coordinates strictly exceeding $u_j$ in the strict total order $(|u_i|, -i) > (|u_j|, -j)$, together with its strict range bound `< d`, injectivity, bijectivity onto `Fin d`, magnitude monotonicity, and Borel measurability.
- Top-$K$ coordinate support `Optimization.topKSupport` on arbitrary finite index types `[Fintype ι] [DecidableEq ι]` via `Fintype.equivFin ι`, exact cardinality $\min(K, \mathrm{card}(\iota))$, and entrywise / squared-entry dominance between retained and discarded coordinates.
- Deterministic Top-$K$ sparsification operator `Optimization.topKApply`, its boundary identities ($K = 0$, $u = 0$, $\mathrm{card}(\iota) \le K$), orthogonality $\langle C_{\mathrm{Top}K}(u), u - C_{\mathrm{Top}K}(u) \rangle = 0$, Pythagorean norm decomposition $\|C_{\mathrm{Top}K}(u)\|^2 + \|C_{\mathrm{Top}K}(u) - u\|^2 = \|u\|^2$, nonexpansiveness $\|C_{\mathrm{Top}K}(u)\| \le \|u\|$, and Borel measurability.
- Compression fraction `Optimization.topKRatio` ($\delta = K / d \in (0, 1]$ for $1 \le K \le d$) and exact deterministic contraction inequality $\|C_{\mathrm{Top}K}(u) - u\|^2 \le (1 - K / d) \|u\|^2$.
- Nontrivial positive witness on `EuclideanSpace ℝ (Fin 4)` with $K = 2$ (`Optimization.exists_nontrivial_topK_witness`) and sharpness on the all-ones vector (`Optimization.topKApply_sharpness_allOnes`, `Optimization.not_topKApply_contraction_of_gt`).

**Main declarations**

- **Deterministic rank on `Fin d`**: `Optimization.topKRankFin`, `Optimization.topKRankFin_def`, `Optimization.topKRankFin_lt`, `Optimization.topKRankFin_injective`, `Optimization.topKRankFin_bijective`, `Optimization.exists_topKRankFin_eq`, `Optimization.image_topKRankFin_univ`, `Optimization.le_abs_of_topKRankFin_lt`, `Optimization.measurable_topKRankFin`.
- **Top-K coordinate support**: `Optimization.topKSupport`, `Optimization.topKSupport_def`, `Optimization.mem_topKSupport`, `Optimization.card_topKSupport`, `Optimization.card_topKSupport_of_le`, `Optimization.abs_le_abs_of_mem_topKSupport`, `Optimization.sq_le_sq_of_mem_topKSupport`.
- **Top-K sparsification operator & measurability**: `Optimization.topKApply`, `Optimization.topKApply_def`, `Optimization.topKApply_apply`, `Optimization.topKApply_zero_k`, `Optimization.topKApply_zero_vec`, `Optimization.topKApply_of_card_le`, `Optimization.inner_topKApply_sub_self`, `Optimization.norm_topKApply_sq_eq`, `Optimization.norm_topKApply_sub_sq_eq`, `Optimization.norm_topKApply_sq_add_norm_sub_sq`, `Optimization.norm_topKApply_le`, `Optimization.measurable_topKApply`.
- **Compression ratio & contraction bound**: `Optimization.topKRatio`, `Optimization.topKRatio_def`, `Optimization.topKRatio_mem_Ioc`, `Optimization.card_mul_norm_topKApply_sub_sq_le`, `Optimization.norm_topKApply_sub_sq_le`, `Optimization.norm_topKApply_sub_sq_le_div`.
- **Positive and sharpness witnesses**: `Optimization.exists_nontrivial_topK_witness`, `Optimization.topKApply_sharpness_allOnes`, `Optimization.not_topKApply_contraction_of_gt`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity and Borel measurability of `topKRankFin`, exact cardinality `min(K, d)` and coordinate-magnitude dominance of `topKSupport`, Pythagorean norm decomposition, sharp `(1 - K/d)‖u‖^2` contraction bound, and all-ones tightness. (33 declarations; Stich, Cordonnier & Jaggi 2018; Beznosikov, Horváth, Richtárik & Safaryan 2020; Karimireddy, Rebjock, Stich & Jaggi 2019)

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Stich, Cordonnier & Jaggi 2018](https://arxiv.org/abs/1809.07599), *Sparsified SGD with Memory*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Karimireddy, Rebjock, Stich & Jaggi 2019](https://arxiv.org/abs/1901.09847), *Error Feedback Fixes SignSGD and other Gradient Compression Schemes*


### Unbiased Stochastic Compression Operators

`PaperLib.Optimization.Compression.Unbiased` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Compression/Unbiased.lean) · 43 public theorems · 3 definitions · 827 lines

Reusable theory of unbiased $\alpha$-variance-bounded stochastic compression operators $C : \Xi \to H \to H$ on real inner product and Hilbert spaces $H$, including elementary instances, product-measure lifting over random vectors, independent $n$-worker variance reduction, and nontrivial positive and sharpness witnesses:

- Definition and basic Hilbert-space calculus (`Optimization.IsUnbiasedCompressor`): $L^2(\mu)$ membership, unbiasedness $\int C(\xi, u)\,d\mu(\xi) = u$, relative variance bound $\int \|C(\xi, u) - u\|^2\,d\mu(\xi) \le \alpha \|u\|^2$, orthogonality of compression error $\int \langle v, C(\xi, u) - u\rangle\,d\mu(\xi) = 0$, second-moment identity $\int \|C(\xi, u)\|^2\,d\mu(\xi) = \|u\|^2 + \int \|C(\xi, u) - u\|^2\,d\mu(\xi)$, and second-moment bound $\le (1 + \alpha)\|u\|^2$.
- Elementary compressors: the zero-variance identity compressor (`Optimization.isUnbiasedCompressor_id`), the fair-coin probability measure on `Bool` (`Optimization.fairCoinMeasure`), and the Rademacher scaling compressor (`Optimization.rademacherCompressor`) with exact variance parameter $\alpha = 1$.
- Product-measure lifting (`IsUnbiasedCompressor.memLp_prod_comp`, `IsUnbiasedCompressor.integral_prod_comp_eq`, `IsUnbiasedCompressor.integral_prod_inner_comp_sub_eq_zero`, `IsUnbiasedCompressor.integral_prod_norm_comp_sub_sq_le`) for jointly strongly measurable compressors applied to $L^2(P_0)$ random vectors on $P_0 \otimes \mu$.
- Independent $n$-worker (`Fin n`) variance reduction on $P_{\mathrm{workers}} = \mu^{\otimes n}$ for both deterministic inputs and $L^2(P_0)$ random inputs (`IsUnbiasedCompressor.integral_pi_norm_avg_sub_sq_le`, `IsUnbiasedCompressor.memLp_prod_pi_add_avg`, `IsUnbiasedCompressor.memLp_prod_pi_add_avg_sub`, `IsUnbiasedCompressor.integral_prod_pi_inner_avg_sub_eq_zero`, `IsUnbiasedCompressor.integral_prod_pi_norm_add_avg_sub_sq_le`).
- Nontrivial positive variance-reduction and biased-compressor separation witnesses (`Optimization.exists_nontrivial_unbiasedCompressor_variance_reduction`, `Optimization.exists_biased_compressor_not_unbiased`).

**Main declarations**

- **Unbiased compressor definition & basic API**: `Optimization.IsUnbiasedCompressor`, `Optimization.isUnbiasedCompressor_def`, `Optimization.isUnbiasedCompressor_iff`, `Optimization.IsUnbiasedCompressor.memLp_apply`, `Optimization.IsUnbiasedCompressor.aestronglyMeasurable`, `Optimization.IsUnbiasedCompressor.integrable`, `Optimization.IsUnbiasedCompressor.integral_eq`, `Optimization.IsUnbiasedCompressor.integral_norm_sub_sq_le`, `Optimization.IsUnbiasedCompressor.memLp_sub`, `Optimization.IsUnbiasedCompressor.integrable_sub`, `Optimization.IsUnbiasedCompressor.integral_sub_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_inner_sub_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_norm_sq_eq`, `Optimization.IsUnbiasedCompressor.integral_norm_sq_le`, `Optimization.IsUnbiasedCompressor.mono`, `Optimization.IsUnbiasedCompressor.nonneg`.
- **Elementary compressors**: `Optimization.isUnbiasedCompressor_id`, `Optimization.fairCoinMeasure`, `Optimization.fairCoinMeasure_def`, `Optimization.instIsProbabilityMeasureFairCoinMeasure`, `Optimization.integral_fairCoinMeasure`, `Optimization.rademacherCompressor`, `Optimization.rademacherCompressor_def`, `Optimization.rademacherCompressor_true`, `Optimization.rademacherCompressor_false`, `Optimization.stronglyMeasurable_rademacherCompressor`, `Optimization.stronglyMeasurable_uncurry_rademacherCompressor`, `Optimization.integral_norm_rademacherCompressor_sub_sq`, `Optimization.isUnbiasedCompressor_rademacherCompressor`, `Optimization.not_isUnbiasedCompressor_rademacherCompressor_of_lt`.
- **Product-measure lifting**: `Optimization.IsUnbiasedCompressor.memLp_prod_comp`, `Optimization.IsUnbiasedCompressor.memLp_prod_comp_sub`, `Optimization.IsUnbiasedCompressor.integral_prod_comp_eq`, `Optimization.IsUnbiasedCompressor.integral_prod_inner_comp_sub_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_prod_norm_comp_sub_sq_le`.
- **Independent multi-worker variance reduction**: `Optimization.IsUnbiasedCompressor.memLp_pi_worker_error`, `Optimization.IsUnbiasedCompressor.integral_pi_worker_error_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_pi_inner_worker_error_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_pi_norm_avg_sub_sq_eq`, `Optimization.IsUnbiasedCompressor.integral_pi_norm_avg_sub_sq_le`, `Optimization.IsUnbiasedCompressor.memLp_prod_pi_avg_sub`, `Optimization.IsUnbiasedCompressor.memLp_prod_pi_add_avg`, `Optimization.IsUnbiasedCompressor.memLp_prod_pi_add_avg_sub`, `Optimization.IsUnbiasedCompressor.integral_prod_pi_inner_avg_sub_eq_zero`, `Optimization.IsUnbiasedCompressor.integral_prod_pi_norm_add_avg_sub_sq_le`.
- **Witnesses**: `Optimization.exists_nontrivial_unbiasedCompressor_variance_reduction`, `Optimization.exists_biased_compressor_not_unbiased`.

**Literature-linked results**

- *theorem, exact match* — Error orthogonality `∫ ⟪v, C(ξ, u) - u⟫ dμ = 0`, second-moment identity `∫ ‖C(ξ, u)‖^2 dμ = ‖u‖^2 + ∫ ‖C(ξ, u) - u‖^2 dμ ≤ (1 + α)‖u‖^2`, Fubini `P_0 ⊗ μ` lifting, and `α / n` variance reduction for `n`-worker averages on `μ^{⊗ n}`. (43 declarations; Alistarh, Grubic, Li et al. 2017; Beznosikov, Horváth, Richtárik & Safaryan 2020; Richtárik, Sokolov & Fatkhullin 2021)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Alistarh, Grubic, Li et al. 2017](https://arxiv.org/abs/1610.02132), *QSGD: Communication-Efficient SGD via Gradient Quantization and Encoding*; [Beznosikov, Horváth, Richtárik & Safaryan 2020](https://arxiv.org/abs/2002.12410), *On Biased Compression for Distributed Learning*; [Richtárik, Sokolov & Fatkhullin 2021](https://arxiv.org/abs/2106.05203), *EF21: A New, Simpler, Theoretically Better, and Practically Faster Error Feedback*


