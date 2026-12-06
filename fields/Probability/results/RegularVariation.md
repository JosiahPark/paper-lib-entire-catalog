# Regular Variation

Area `PaperLib.Probability.RegularVariation` of DeepMind's PaperLib: 10 modules, 252 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 64 | Two-Sided Regularly Varying Probability Laws, Transformations, and Subexponentiality |
| `Convolution` | 11 | Feller's Convolution Lemma, Additive Closure, and Tail-Balance Obstructions |
| `HeavyTailedWalk` | 17 | Metric Thickening Calculus and Heavy-Tailed Window Weak Law |
| `LogTail` | 7 | Logarithmic Product-Tail Asymptotics for Regularly Varying Laws |
| `Multivariate` | 15 | Multivariate Regular Variation: Equivariance, Conditional Scaling, and Witnesses |
| `MultivariateTail` | 59 | Multivariate Regular Variation: Punctured Space, Tail Measures, and Portmanteau Scaling |
| `Product` | 8 | Embrechts–Goldie Product Closure and Breiman's Lemma for Regularly Varying Laws |
| `SingleBigJump` | 14 | Single-Big-Jump Principle for Heavy-Tailed Multivariate Random Walks |
| `Univariate` | 40 | Univariate Regular Variation and Karamata's Truncated Variance Theorem |
| `WeightedSeries` | 17 | Prokhorov Concentration and Weighted Heavy-Tailed Series Bounds |

### Two-Sided Regularly Varying Probability Laws, Transformations, and Subexponentiality

`PaperLib.Probability.RegularVariation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/Basic.lean) · 64 public theorems · 2 definitions · 885 lines

This module develops two-sided regular variation with tail balance for Borel probability measures on $\mathbb{R}$ and real-valued random variables, slowly varying representation and one-sided tail regular variation, bridges to `MeasureTheory.Measure.HasRegularlyVaryingRightTail`, closure under reflection, positive scaling, and positive real powers, canonical Pareto and exponential witnesses, and subexponentiality with the single-big-jump asymptotic for positive regularly varying laws.

**Main declarations**

- `MeasureTheory.Measure.HasRegularlyVaryingTail`, `MeasureTheory.Measure.hasRegularlyVaryingTail_def`, `MeasureTheory.Measure.hasRegularlyVaryingTail_iff`, `MeasureTheory.Measure.hasRegularlyVaryingTail_iff_exists_isSlowlyVarying`: two-sided regularly varying tail predicate on `Measure ℝ` and its slowly varying representation equivalence.
- `MeasureTheory.Measure.measurable_abs_tail`, `MeasureTheory.Measure.HasRegularlyVaryingTail.abs_tail_pos`, `MeasureTheory.Measure.HasRegularlyVaryingTail.isRegularlyVarying_Ioi`, `MeasureTheory.Measure.HasRegularlyVaryingTail.isRegularlyVarying_Iio`: Borel measurability and strict positivity of the two-sided survival tail, and one-sided regular variation when the corresponding balance weight is positive.
- `MeasureTheory.Measure.HasRegularlyVaryingRightTail.hasRegularlyVaryingTail`: bridge from one-sided regularly varying right tails to `HasRegularlyVaryingTail α 1 0`.
- `MeasureTheory.Measure.HasRegularlyVaryingTail.neg`, `MeasureTheory.Measure.HasRegularlyVaryingTail.const_mul_pos`, `MeasureTheory.Measure.HasRegularlyVaryingTail.rpow_pos`: transformation closure under reflection, positive dilation, and positive real powers.
- `ProbabilityTheory.HasRegularlyVaryingTail`, `ProbabilityTheory.hasRegularlyVaryingTail_def`, `ProbabilityTheory.hasRegularlyVaryingTail_iff`, `ProbabilityTheory.HasLaw.hasRegularlyVaryingTail_iff`, `ProbabilityTheory.HasLaw.hasRegularlyVaryingTail`: random-variable regular variation and `HasLaw` transfer API.
- `ProbabilityTheory.hasRegularlyVaryingTail_paretoMeasure`, `ProbabilityTheory.not_exists_hasRegularlyVaryingTail_expMeasure`: Pareto witness and exponential obstruction.
- `MeasureTheory.Measure.HasRegularlyVaryingTail.isSubexponentialMeasure`, `MeasureTheory.Measure.HasRegularlyVaryingTail.tendsto_convolutionPower_div_mul`, `MeasureTheory.Measure.HasRegularlyVaryingTail.tendsto_convolutionPower_div_max`: subexponentiality and the $n$-fold single-big-jump principle for positive laws in $\mathrm{RV}(\alpha; 1, 0)$.

**Sources**: [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Embrechts & Goldie 1980](https://doi.org/10.1017/s1446788700021224), *On closure and factorization properties of subexponential and related distributions*


### Feller's Convolution Lemma, Additive Closure, and Tail-Balance Obstructions

`PaperLib.Probability.RegularVariation.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/Convolution.lean) · 11 public theorems · 6 definitions · 1,182 lines

This module develops Feller's convolution lemma for regularly varying probability laws on $\mathbb{R}$ and real-valued random variables (both in the independent same-index regime and in the unbalanced tail-dominance regime without independence), additive closure under heavier-tail dominance and independent positive summation, and sharp obstructions showing necessity of the independence and tail-dominance hypotheses.

**Main declarations**

- `MeasureTheory.Measure.HasRegularlyVaryingTail.tendsto_conv_Ioi_div_add`: Feller's convolution lemma for two independent regularly varying probability measures of common index $\alpha > 0$ with $p_{+,1} > 0$ and either $p_{+,2} > 0$ or $T_\nu = O(T_\mu)$.
- `MeasureTheory.Measure.HasRegularlyVaryingTail.conv_of_measure_Iic_zero`: additive closure of positive laws in $\mathrm{RV}(\alpha; 1, 0)$ under convolution.
- `MeasureTheory.Measure.exists_hasRegularlyVaryingTail_not_tendsto_conv_Ioi_div_add`: sharp counterexample to Feller's convolution lemma when $p_{+,2} = 0$ and two-sided $O$-dominance fails.
- `ProbabilityTheory.HasRegularlyVaryingTail.tendsto_measureReal_add_div_of_tendsto_abs_div`: Feller's convolution lemma in the unbalanced regime $T_Y = o(T_X)$ without independence.
- `ProbabilityTheory.IndepFun.tendsto_measureReal_add_div`: random-variable lift of Feller's convolution lemma for independent same-index summands.
- `ProbabilityTheory.HasRegularlyVaryingTail.tendsto_abs_div_nhds_zero_of_lt`, `ProbabilityTheory.HasRegularlyVaryingTail.add_of_tendsto_abs_div`, `ProbabilityTheory.HasRegularlyVaryingTail.add_of_lt`: two-sided tail dominance for $\alpha < \beta$ via Karamata--Potter polynomial decay and additive closure without independence.
- `ProbabilityTheory.IndepFun.hasRegularlyVaryingTail_add`: additive closure for independent a.s. positive regularly varying random variables of the same index.
- `ProbabilityTheory.exists_hasRegularlyVaryingTail_add_not_hasRegularlyVaryingTail`, `ProbabilityTheory.exists_indepFun_hasRegularlyVaryingTail_not_tendsto_add_div`: dependent cancellation obstruction ($Y = -X$) and independent random-variable Feller obstruction.

**Sources**: [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Embrechts & Goldie 1980](https://doi.org/10.1017/s1446788700021224), *On closure and factorization properties of subexponential and related distributions*


### Metric Thickening Calculus and Heavy-Tailed Window Weak Law

`PaperLib.Probability.RegularVariation.HeavyTailedWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/HeavyTailedWalk.lean) · 17 public theorems · 1 definitions · 569 lines

This module develops the metric $\varepsilon$-neighborhood perturbation calculus (outer closed thickenings `Metric.cthickening` and inner open shrinkages `ProbabilityTheory.innerCthickening`), distributional invariance of multivariate regular variation, truncated finite-window tail-ratio decay, linear and quadratic norm-tail scaling asymptotics, and the weak law of large numbers for finite-window sums of centered multivariate regularly varying innovations of index $\alpha > 1$ under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.innerCthickening`, `ProbabilityTheory.innerCthickening_def`, `ProbabilityTheory.mem_innerCthickening_iff`, `ProbabilityTheory.isOpen_innerCthickening`, `ProbabilityTheory.innerCthickening_subset_interior`, `ProbabilityTheory.innerCthickening_subset`, `ProbabilityTheory.innerCthickening_anti`, `ProbabilityTheory.iUnion_innerCthickening_eq_interior`, `ProbabilityTheory.add_mem_of_mem_innerCthickening`, `ProbabilityTheory.mem_cthickening_of_add_mem`, `ProbabilityTheory.smul_cthickening`, `ProbabilityTheory.smul_innerCthickening`, `ProbabilityTheory.cthickening_subset_compl_closedBall`: inner $\varepsilon$-shrinkage and norm-perturbation / scaling properties of metric $\varepsilon$-neighborhoods.
- `ProbabilityTheory.IdentDistrib.isVaguelyRegularlyVarying`: distributional invariance of multivariate regular variation.
- `IsVaguelyRegularlyVarying.tendsto_trunc_finset_sum_norm_gt_div_single_norm_tail`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_nat_mul_norm_tail_zero`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_nat_mul_norm_tail_sq_div`: truncated finite-window tail-ratio decay and norm-tail scaling asymptotics for $\alpha > 1$.
- `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_finset_sum_norm_gt_zero`: weak law of large numbers for linearly bounded finite windows of centered multivariate regularly varying vectors of index $\alpha > 1$.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Hult, Lindskog, Mikosch & Samorodnitsky 2005](https://doi.org/10.1214/105051605000000502), *Functional large deviations for multivariate regularly varying random walks*


### Logarithmic Product-Tail Asymptotics for Regularly Varying Laws

`PaperLib.Probability.RegularVariation.LogTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/LogTail.lean) · 7 public theorems · 0 definitions · 841 lines

This module establishes the logarithmic-factor product-tail asymptotic for regularly varying distributions with identical index $\alpha > 0$ (Cline 1986, Theorem 4 in the $\beta = \gamma = 0$ pure power-law tail regime), its independent random-variable specializations, and unit Pareto non-vacuity and sharpness witnesses. For the resulting $(m \log m)^{1/\alpha}$ symmetric $\alpha$-stable central limit theorem on $\mathbb{R}$, see `PaperLib.Probability.CentralLimitTheorem.LogStableCLT`.

**Main declarations**

- **Measure-level logarithmic product tail**: `MeasureTheory.Measure.tendsto_rpow_div_log_map_mul_Ioi`: for finite Borel measures $\mu, \nu$ on $\mathbb{R}$ with $\nu((-\infty, 0)) = 0$ and $r^\alpha \mu((r, \infty)) \to c_1$, $r^\alpha \nu((r, \infty)) \to c_2$ ($\alpha > 0$), $(r^\alpha / \log r)\,((\mu \otimes \nu) \circ ((x, y) \mapsto x y)^{-1})((r, \infty)) \to c_1 c_2 \alpha$.
- **Random-variable product-tail specializations**: `ProbabilityTheory.IndepFun.tendsto_rpow_div_log_mul_gt` (one a.s. nonnegative factor), `ProbabilityTheory.IndepFun.tendsto_rpow_div_log_abs_mul_gt` (two-sided modulus tails), and `ProbabilityTheory.IndepFun.tendsto_rpow_div_log_signed_mul_gt` (signed upper tail with balance constants $(c_1^+, c_1^-)$ and $(c_2^+, c_2^-)$).
- **Unit Pareto non-vacuity and sharpness witnesses**: `MeasureTheory.Measure.tendsto_div_log_map_mul_Ioi_paretoMeasure_one`, `ProbabilityTheory.IndepFun.tendsto_div_log_mul_gt_paretoMeasure_one`, and `MeasureTheory.Measure.not_tendsto_mul_map_mul_Ioi_paretoMeasure_one` showing that the logarithmic factor $\log r$ cannot be omitted for products of unit Pareto laws.

**Sources**: [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Cline 1986](https://doi.org/10.1007/bf00344720), *Convolution tails, product tails and domains of attraction*; [Embrechts & Goldie 1980](https://doi.org/10.1017/s1446788700021224), *On closure and factorization properties of subexponential and related distributions*


### Multivariate Regular Variation: Equivariance, Conditional Scaling, and Witnesses

`PaperLib.Probability.RegularVariation.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/Multivariate.lean) · 15 public theorems · 6 definitions · 1,032 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Probability.RegularVariation.MultivariateTail` to establish invertible linear equivariance, conditional weak convergence on `EuclideanSpace ℝ (Fin d)`, and separation witnesses (symmetric zero-mean Pareto vectors vs. Gaussian / bounded-norm vectors) for multivariate regular variation $Z \in \mathrm{RV}(\nu, \alpha)$.

**Main declarations**

- `ProbabilityTheory.IsVaguelyRegularlyVarying.le_liminf_map_tail_ratio`, `ProbabilityTheory.IsVaguelyRegularlyVarying.limsup_map_tail_ratio_le`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_map_tail_ratio`: Portmanteau tail-scaling bounds under invertible continuous linear operators.
- `ProbabilityTheory.IsVaguelyRegularlyVarying.eventually_pos_measure_mem_smul_map`, `ProbabilityTheory.isProbabilityMeasure_cond_map_tailMeasureEuclidean`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_probabilityMeasure_cond_smul_map`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_probabilityMeasure_cond_smul`: conditional weak convergence of $u^{-1} \mathcal{A} Z \mid \{\mathcal{A} Z \in u \Gamma\}$ in `ProbabilityMeasure (EuclideanSpace ℝ (Fin d))`.
- `ProbabilityTheory.mapContinuousLinearEquivTailMeasure`, `ProbabilityTheory.IsVaguelyRegularlyVarying.comp_continuousLinearEquiv`: transformed tail measure and invertible linear equivariance of `IsVaguelyRegularlyVarying`.
- `ProbabilityTheory.symmetricParetoProbMeasure`, `ProbabilityTheory.symmetricParetoVec`, `ProbabilityTheory.symmetricParetoTailMeasure`, `ProbabilityTheory.isVaguelyRegularlyVarying_symmetricParetoVec`, `ProbabilityTheory.integral_symmetricParetoVec_eq_zero`, `ProbabilityTheory.exists_isVaguelyRegularlyVarying`, `ProbabilityTheory.not_isVaguelyRegularlyVarying_of_ae_norm_le`, `ProbabilityTheory.gaussianVec`, `ProbabilityTheory.not_isVaguelyRegularlyVarying_gaussianVec`, `ProbabilityTheory.exists_not_isVaguelyRegularlyVarying`: positive zero-mean Pareto witnesses and negative Gaussian / bounded-norm separation witnesses.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Basrak, Davis & Mikosch 2002](https://doi.org/10.1214/aoap/1031863174), *A characterization of multivariate regular variation*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*


### Multivariate Regular Variation: Punctured Space, Tail Measures, and Portmanteau Scaling

`PaperLib.Probability.RegularVariation.MultivariateTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/MultivariateTail.lean) · 59 public theorems · 11 definitions · 1,086 lines

Flags: 1 formalization caveat

This module sets up the foundational geometry and Portmanteau theory for multivariate regular variation $Z \in \mathrm{RV}(\nu, \alpha)$ on `EuclideanSpace ℝ (Fin d)`. It is imported by `PaperLib.Probability.RegularVariation.Multivariate` for linear equivariance, conditional weak convergence, and separation witnesses.

**Main declarations**

- `ProbabilityTheory.PuncturedERealSpace`, `ProbabilityTheory.ofEuclideanNE`, `ProbabilityTheory.infiniteLocus`, `ProbabilityTheory.preimageEuclidean`, `ProbabilityTheory.imageEuclidean`, `ProbabilityTheory.posScale`, `ProbabilityTheory.isCompact_closure_imageEuclidean`: LCSC metrizable Borel structure on $[-\infty, \infty]^d \setminus \{0\}$, open Euclidean embedding, positive scaling homeomorphisms, and compactness characterization away from `0`.
- `ProbabilityTheory.rescaledTailMeasure`, `ProbabilityTheory.IsHomogeneousTailMeasure`, `ProbabilityTheory.IsVaguelyRegularlyVarying`: rescaled empirical tail Radon measures, $(-\alpha)$-homogeneous tail measures, and multivariate regular variation.
- `ProbabilityTheory.infiniteLocus_measure_zero`, `ProbabilityTheory.tailMeasureEuclidean`, `ProbabilityTheory.isRegularlyVarying_norm_tail`, `ProbabilityTheory.IsVaguelyRegularlyVarying.integrable_norm_rpow`, `ProbabilityTheory.IsVaguelyRegularlyVarying.le_liminf_tail_ratio`, `ProbabilityTheory.IsVaguelyRegularlyVarying.limsup_tail_ratio_le`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_tail_ratio`: nullity of the infinite locus, induced Borel tail measure on $\mathbb{R}^d$, Portmanteau tail-scaling bounds, norm tail regular variation, fractional norm moments ($0 \le r < \alpha$), and coordinate tail domination.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Basrak, Davis & Mikosch 2002](https://doi.org/10.1214/aoap/1031863174), *A characterization of multivariate regular variation*


### Embrechts–Goldie Product Closure and Breiman's Lemma for Regularly Varying Laws

`PaperLib.Probability.RegularVariation.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/Product.lean) · 8 public theorems · 0 definitions · 979 lines

This module proves multiplicative product closure (the Embrechts–Goldie theorem) and Breiman's asymptotic moment theorem for positive regularly varying probability laws on $\mathbb{R}$ and independent almost surely positive real-valued random variables.

**Main declarations**

- **Embrechts–Goldie product closure (measure level)**: `MeasureTheory.Measure.HasRegularlyVaryingTail.map_mul_of_tendsto_div_eq_zero`, `MeasureTheory.Measure.HasRegularlyVaryingTail.map_mul_of_lt`, `MeasureTheory.Measure.HasRegularlyVaryingTail.map_mul`: if $\mu \in \mathrm{RV}(\alpha; 1, 0)$ is supported on $(0, \infty)$ and $\nu$ is a probability law supported on $(0, \infty)$ satisfying either $\nu((x, \infty)) / \mu((x, \infty)) \to 0$ (in particular, $\nu \in \mathrm{RV}(\beta; 1, 0)$ with $\beta > \alpha$) or $\nu \in \mathrm{RV}(\alpha; 1, 0)$, then the multiplicative convolution $(\mu \otimes \nu) \circ ((x, y) \mapsto x y)^{-1}$ belongs to $\mathrm{RV}(\alpha; 1, 0)$.
- **Embrechts–Goldie product closure (random-variable level)**: `ProbabilityTheory.HasRegularlyVaryingTail.mul_of_tendsto_div_eq_zero`, `ProbabilityTheory.HasRegularlyVaryingTail.mul_of_lt`, `ProbabilityTheory.HasRegularlyVaryingTail.mul`: corresponding product closure theorems for independent almost surely positive random variables $X, Y$ with $X \in \mathrm{RV}(\alpha; 1, 0)$.
- **Breiman's lemma**: `MeasureTheory.Measure.HasRegularlyVaryingTail.tendsto_map_mul_Ioi_div_Ioi` and `ProbabilityTheory.HasRegularlyVaryingTail.tendsto_measureReal_mul_gt_div`: if $X \in \mathrm{RV}(\alpha; 1, 0)$ and $Y$ are independent and almost surely positive with $\mathbb{E}[Y^{\alpha + \varepsilon}] < \infty$ for some $\varepsilon > 0$, then $\mathbb{P}(X Y > x) / \mathbb{P}(X > x) \to \mathbb{E}[Y^\alpha]$ as $x \to +\infty$.

**Sources**: [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Embrechts & Goldie 1980](https://doi.org/10.1017/s1446788700021224), *On closure and factorization properties of subexponential and related distributions*; [Breiman 1965](https://doi.org/10.1137/1110037), *On Some Limit Theorems Similar to the Arc-Sin Law*


### Single-Big-Jump Principle for Heavy-Tailed Multivariate Random Walks

`PaperLib.Probability.RegularVariation.SingleBigJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/SingleBigJump.lean) · 14 public theorems · 0 definitions · 1,261 lines

This module builds on `PaperLib.Probability.RegularVariation.HeavyTailedWalk` to establish the Hult--Lindskog--Mikosch--Samorodnitsky Portmanteau single-big-jump large-deviation bounds, relative single-jump tail-ratio limits, the general finite-window catastrophe symmetric-difference theorem, and a concrete non-degenerate i.i.d. symmetric Pareto product-measure witness under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsVaguelyRegularlyVarying.le_liminf_finset_sum_tail_ratio`, `ProbabilityTheory.IsVaguelyRegularlyVarying.limsup_finset_sum_tail_ratio_le`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_finset_sum_tail_ratio`, `ProbabilityTheory.IsVaguelyRegularlyVarying.le_liminf_partialSum_tail_ratio`, `ProbabilityTheory.IsVaguelyRegularlyVarying.limsup_partialSum_tail_ratio_le`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_partialSum_tail_ratio`: Portmanteau single-big-jump large-deviation bounds and continuity-set limits for finite windows and random-walk partial sums.
- `ProbabilityTheory.IsVaguelyRegularlyVarying.le_liminf_finset_sum_div_single_tail`, `ProbabilityTheory.IsVaguelyRegularlyVarying.limsup_finset_sum_div_single_tail_le`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_finset_sum_div_single_tail`, `ProbabilityTheory.IsVaguelyRegularlyVarying.le_liminf_partialSum_div_single_tail`, `ProbabilityTheory.IsVaguelyRegularlyVarying.limsup_partialSum_div_single_tail_le`, `ProbabilityTheory.IsVaguelyRegularlyVarying.tendsto_partialSum_div_single_tail`: relative single-big-jump Portmanteau bounds normalized by $|J_n| \mathbb{P}(Y_0 \in n \Gamma)$.
- `IsVaguelyRegularlyVarying.tendsto_symmDiff_finset_sum_mem_smul_div_norm_tail`: general finite-window catastrophe symmetric-difference theorem.
- `ProbabilityTheory.exists_singleBigJump_pareto_witness`: concrete non-degenerate i.i.d. symmetric Pareto random-walk witness on $\mathbb{Z}$.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Hult, Lindskog, Mikosch & Samorodnitsky 2005](https://doi.org/10.1214/105051605000000502), *Functional large deviations for multivariate regularly varying random walks*; [Nagaev 1979](https://doi.org/10.1214/aop/1176994938), *Large Deviations of Sums of Independent Random Variables*


### Univariate Regular Variation and Karamata's Truncated Variance Theorem

`PaperLib.Probability.RegularVariation.Univariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/Univariate.lean) · 40 public theorems · 4 definitions · 982 lines

Tail-balanced univariate regular variation, absolute moment thresholds under dominated regularly varying tails, and Karamata's truncated variance theorem across $\alpha > 2$ and $0 < \alpha \le 2$.

**Main declarations**

- `ProbabilityTheory.HasTailBalancedRegularVariation`, `ProbabilityTheory.IsRegularlyVaryingRV`, `ProbabilityTheory.HasDominatedRegularlyVaryingTail`, `ProbabilityTheory.truncAbs`.
- `ProbabilityTheory.isRegularlyVaryingRV_iff_tail_balance`, `ProbabilityTheory.IsRegularlyVaryingRV.hasDominatedRegularlyVaryingTail`, `ProbabilityTheory.HasDominatedRegularlyVaryingTail.integrable_abs_rpow`, `ProbabilityTheory.isRegularlyVaryingRV_id_paretoMeasure`, `ProbabilityTheory.not_isRegularlyVaryingRV_of_ae_abs_le`.
- `ProbabilityTheory.integral_sq_truncAbs_eq`, `ProbabilityTheory.IsRegularlyVaryingRV.variance_truncAbs_le_integral_sq`, `ProbabilityTheory.IsRegularlyVaryingRV.isRegularlyVarying_variance_truncAbs`, `ProbabilityTheory.HasDominatedRegularlyVaryingTail.exists_variance_truncAbs_le`.

**Sources**: [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Feller 1968](https://openalex.org/W2587926013), *An Introduction to Probability Theory and Its Applications, Vol. 1*


### Prokhorov Concentration and Weighted Heavy-Tailed Series Bounds

`PaperLib.Probability.RegularVariation.WeightedSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RegularVariation/WeightedSeries.lean) · 17 public theorems · 0 definitions · 990 lines

Prokhorov's power-tail concentration inequalities for finite sums and countable series of bounded independent centered random variables, together with tail bounds for weighted $\mathbb{Z}$-series of heavy-tailed innovations across $\alpha > 2$ and $1 < \alpha \le 2$.

**Main declarations**

- `ProbabilityTheory.half_mul_log_lt_bennettRate`, `ProbabilityTheory.two_mul_exp_neg_bennettRate_le_rpow`, `ProbabilityTheory.rpow_div_eq_rpow_neg`, `ProbabilityTheory.iIndepFun.measureReal_sum_gt_le_rpow`, `ProbabilityTheory.iIndepFun.measureReal_abs_sum_gt_le_rpow`, `ProbabilityTheory.iIndepFun.measureReal_tsum_gt_le_rpow`, `ProbabilityTheory.iIndepFun.measureReal_abs_tsum_gt_le_rpow`.
- `ProbabilityTheory.summable_abs_rpow_bound`, `ProbabilityTheory.ae_summable_abs_mul_of_identDistrib`, `ProbabilityTheory.HasDominatedRegularlyVaryingTail` and `ProbabilityTheory.IsRegularlyVaryingRV` weighted $\mathbb{Z}$-series concentration theorems (`1 < α ≤ 2` and `2 < α`).

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Prokhorov 1959](https://doi.org/10.1137/1104017), *An Extremal Problem in Probability Theory*; [Nagaev 1979](https://doi.org/10.1214/aop/1176994938), *Large Deviations of Sums of Independent Random Variables*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*


