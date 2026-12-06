# Borel Cantelli

Area `PaperLib.Probability.BorelCantelli` of DeepMind's PaperLib: 8 modules, 315 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjacentDiff` | 32 | Barndorff-Nielsen Adjacent-Difference Refinements and Prefix-Parent Union Bounds |
| `Conditional` | 32 | Kronecker's Lemma and Quantitative Conditional Borel–Cantelli Theory |
| `DyadicParameter` | 33 | Quantitative Multi-Parameter Dyadic Borel–Cantelli Bounds |
| `FatouSet` | 39 | Setwise Fatou–Borel–Cantelli Calculus, Reverse Markov, and Paley–Zygmund Lower Tail Bounds |
| `KochenStone` | 55 | Exact Kochen–Stone Limsup Formula and Erdős–Rényi Strong Borel–Cantelli Law |
| `Philipp` | 36 | Philipp's Quantitative Borel–Cantelli Law via Gál–Koksma Dyadic Chaining |
| `Subsigma` | 42 | Single-$\sigma$-Algebra Conditional Borel–Cantelli Calculus and Quantitative Bounds |
| `WindowDiff` | 46 | m-Order Window-Difference Refinements of the First Borel–Cantelli Lemma |

### Barndorff-Nielsen Adjacent-Difference Refinements and Prefix-Parent Union Bounds

`PaperLib.Probability.BorelCantelli.AdjacentDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/AdjacentDiff.lean) · 32 public theorems · 0 definitions · 752 lines

This module develops telescoping set decompositions of tail and finite-window unions, the forward and backward Barndorff-Nielsen refinements of the first Borel–Cantelli lemma (together with a strict separation witness from the classical first Borel–Cantelli hypothesis), and the finite union upper bounds of Kounias and Hunter–Worsley on finite measure spaces:

- Infinite forward first-entry telescoping `(⋃ k ≥ m, E k) = E m ∪ ⋃ k ≥ m, (E (k + 1) \ E k)`, finite-window forward and backward decompositions over `Finset.Icc m N`, and general prefix-parent spanning-tree union decompositions over `Finset.Iic n` (`π k < k` for `1 ≤ k ≤ n`), proved classically via `Nat.find` without decidability assumptions in signatures.
- Forward Barndorff-Nielsen outer-measure refinements (`OuterMeasureClass F Ω`), bounding `μ (⋃ k ≥ m, E k) ≤ μ (E m) + ∑' k : {k // m ≤ k}, μ (E (k.1 + 1) \ E k.1)` and deducing `μ (limsup E atTop) ≤ liminf (fun n ↦ μ (E n)) atTop`, nullity `μ (limsup E atTop) = 0`, and almost-everywhere finite membership `{n | ω ∈ E n}.Finite` whenever `liminf (fun n ↦ μ (E n)) atTop = 0` and `(∑' k, μ (E (k + 1) \ E k)) ≠ ∞`.
- Backward Barndorff-Nielsen measure-space refinements (`Measure Ω`, with zero measurability assumptions on `E k` via monotone continuity along finite-window unions), bounding `μ (⋃ k ≥ m, E k) ≤ liminf (fun N ↦ μ (E N)) atTop + ∑' k : {k // m ≤ k}, μ (E k.1 \ E (k.1 + 1))` and deducing `μ (limsup E atTop) ≤ liminf (fun n ↦ μ (E n)) atTop` whenever `(∑' k, μ (E k \ E (k + 1))) ≠ ∞`.
- Strict separation from the classical first Borel–Cantelli lemma on `ℝ` equipped with restricted Lebesgue measure `volume.restrict (Set.Icc 0 1)` and nested intervals `E n = Set.Ioc 0 (1 / (n + 1))`, where `∑' n, μ (E n) = ∞` diverges harmonically while `Tendsto (fun n ↦ μ (E n)) atTop (𝓝 0)`, `∑' n, μ (E (n + 1) \ E n) = 0`, `∑' n, μ (E n \ E (n + 1)) = 1`, and `μ (limsup E atTop) = 0`.
- Kounias anchor-subtracted finite union bounds (both `[DecidableEq ι]` `s.erase r` forms and decidability-free `s.sup' hs` maximum-anchor forms) and Hunter–Worsley prefix-parent spanning-tree and adjacent-overlap union bounds on finite measure spaces, together with exact equality for monotone event chains and a nontrivial concrete witness on `Bool`.

**Main declarations**

- `Set.biUnion_Ici_eq_union_iUnion_diff_succ`, `Set.biUnion_Icc_eq_left_union_biUnion_Ico_diff_succ`, `Set.biUnion_Icc_eq_right_union_biUnion_Ico_diff_pred`, `Set.biUnion_Iic_eq_zero_union_biUnion_Icc_diff_parent`: telescoping set identities for infinite tail unions, finite windows, and prefix-parent trees.
- `MeasureTheory.measure_biUnion_Ici_le_add_tsum_diff_succ`, `MeasureTheory.measure_biUnion_Ici_le_add_tsum_add_diff_succ`, `MeasureTheory.measure_limsup_le_liminf_of_tsum_diff_succ_ne_top`, `MeasureTheory.measure_limsup_eq_zero_of_liminf_eq_zero_of_tsum_diff_succ_ne_top`, `MeasureTheory.ae_finite_setOfPred_mem_of_liminf_eq_zero_of_tsum_diff_succ_ne_top`: forward Barndorff-Nielsen outer-measure theorems.
- `MeasureTheory.measure_biUnion_Ici_le_liminf_add_tsum_diff_pred`, `MeasureTheory.measure_biUnion_Ici_le_liminf_add_tsum_add_diff_pred`, `MeasureTheory.measure_limsup_le_liminf_of_tsum_diff_pred_ne_top`, `MeasureTheory.measure_limsup_eq_zero_of_liminf_eq_zero_of_tsum_diff_pred_ne_top`, `MeasureTheory.ae_finite_setOfPred_mem_of_liminf_eq_zero_of_tsum_diff_pred_ne_top`: backward Barndorff-Nielsen measure-space theorems.
- `MeasureTheory.tsum_restrict_unitIcc_Ioc_inv_succ_eq_top`, `MeasureTheory.tendsto_restrict_unitIcc_Ioc_inv_succ_zero`, `MeasureTheory.tsum_restrict_unitIcc_Ioc_inv_succ_diff_succ_eq_zero`, `MeasureTheory.tsum_restrict_unitIcc_Ioc_inv_succ_diff_pred_eq_one`, `MeasureTheory.measure_limsup_restrict_unitIcc_Ioc_inv_succ_eq_zero`: strict separation witness on `[0, 1]` from the classical first Borel–Cantelli lemma.
- `ProbabilityTheory.measureReal_biUnion_le_sum_sub_sum_erase_inter`, `ProbabilityTheory.measureReal_biUnion_add_sup_sum_inter_sub_le_sum`, `ProbabilityTheory.measureReal_biUnion_add_sup_sum_erase_inter_le_sum`, `ProbabilityTheory.measureReal_biUnion_Iic_le_sum_sub_sum_inter_parent`, `ProbabilityTheory.measureReal_biUnion_Iic_le_sum_sub_sum_inter_adj`, `ProbabilityTheory.measureReal_biUnion_Iic_eq_sum_sub_sum_inter_adj_of_monotoneOn`, `ProbabilityTheory.measureReal_biUnion_Iic_eq_sum_sub_sum_inter_adj_of_monotone`: Kounias and Hunter–Worsley finite union upper bounds and monotone chain sharpness.

**Literature-linked results**

- *theorem, exact match* — Barndorff-Nielsen forward and backward adjacent-difference Borel-Cantelli lemmas, harmonic-interval sharpness witnesses, and Hunter-Kounias tree-graph union inequalities. (32 declarations; Barndorff-Nielsen 1961; Kounias 1968; Chung & Erdős 1952)

**Sources**: [Chandra 2012](https://doi.org/10.1007/978-81-322-0677-4), *The Borel-Cantelli Lemma*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Barndorff-Nielsen 1961](https://doi.org/10.7146/math.scand.a-10643), *On the Rate of Growth of the Partial Maxima of a Sequence of Independent Identically Distributed Random Variables*; [Kounias 1968](https://doi.org/10.1214/aoms/1177698049), *Bounds for the Probability of a Union, with Applications*; [Chung & Erdős 1952](https://doi.org/10.1090/s0002-9947-1952-0045327-5), *On the application of the Borel-Cantelli lemma*


### Kronecker's Lemma and Quantitative Conditional Borel–Cantelli Theory

`PaperLib.Probability.BorelCantelli.Conditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/Conditional.lean) · 32 public theorems · 5 definitions · 944 lines

This module develops Kronecker's deterministic summation-by-parts lemma for real sequences together with Lévy's conditional Borel–Cantelli summability dichotomy, event-localized conditional comparison principles, and Dubins–Freedman's quantitative almost-sure asymptotic ratio law for adapted event sequences:

1. **Deterministic Kronecker lemma** (`Real.tendsto_inv_mul_sum_range_zero_of_tendsto_sum_div`, `Real.tendsto_inv_mul_sum_range_succ_zero_of_tendsto_sum_div`, `Real.tendsto_inv_mul_sum_range_zero_of_summable_div`, `Real.tendsto_inv_mul_sum_range_succ_zero_of_summable_div`, `Real.exists_nontrivial_kronecker_summable_div`): if `0 < b 0`, `b` is monotone with `b n → +∞`, and `∑ k ∈ range n, x k / b k` converges in `ℝ`, then `(b n)⁻¹ * ∑ k ∈ range n, x k → 0` and `(b n)⁻¹ * ∑ k ∈ range (n + 1), x k → 0`.
2. **One-step conditional event probabilities and predictable compensators** (`MeasureTheory.condEventProb`, `MeasureTheory.cumCondEventProb`, `MeasureTheory.stronglyMeasurable_condEventProb`, `MeasureTheory.integrable_condEventProb`, `MeasureTheory.condEventProb_nonneg_ae`, `MeasureTheory.condEventProb_le_one_ae`, `MeasureTheory.predictablePart_process_eq_cumCondEventProb`, `MeasureTheory.integral_cumCondEventProb`): predictable regularity, almost-everywhere `[0, 1]` bounds, Doob predictable-part identity for `BorelCantelli.process`, and mean formula.
3. **Conditional summability dichotomy and event-localized comparison** (`MeasureTheory.ae_mem_limsup_atTop_iff_not_summable_condEventProb`, `MeasureTheory.ae_finite_mem_iff_summable_condEventProb`, `MeasureTheory.measure_inter_limsup_eq_zero_of_condEventProb_le`, `MeasureTheory.measure_diff_limsup_eq_zero_of_le_condEventProb`): almost-everywhere equivalence between `ω ∈ limsup s atTop` and non-summability of `k ↦ condEventProb ℱ μ s k ω`, plus localized upper and lower comparison criteria on an arbitrary event `G : Set Ω`.
4. **Dubins–Freedman quantitative conditional Borel–Cantelli ratio theorem** (`MeasureTheory.weightedCondMartingale`, `MeasureTheory.martingale_weightedCondMartingale`, `MeasureTheory.integral_sq_weightedCondMartingale_le`, `MeasureTheory.ae_exists_tendsto_weightedCondMartingale`, `MeasureTheory.ae_tendsto_process_div_cumCondEventProb_of_tendsto_atTop`, `MeasureTheory.ae_tendsto_process_div_cumCondEventProb_of_not_summable`, `MeasureTheory.ae_tendsto_process_div_cumCondEventProb_of_mem_limsup`, `MeasureTheory.exists_bernoulli_condEventProb_regime_separation`): uniform `L^2` bound and almost-everywhere convergence of the weighted compensated martingale, yielding `BorelCantelli.process s n ω / cumCondEventProb ℱ μ s n ω → 1` almost everywhere on the divergence locus, together with a fair-Bernoulli regime-separation witness on `Bool`.

**Main declarations**

- `Real.tendsto_inv_mul_sum_range_zero_of_tendsto_sum_div`, `Real.tendsto_inv_mul_sum_range_succ_zero_of_tendsto_sum_div`, `Real.tendsto_inv_mul_sum_range_zero_of_summable_div`, `Real.tendsto_inv_mul_sum_range_succ_zero_of_summable_div`, `Real.exists_nontrivial_kronecker_summable_div`: deterministic Kronecker lemmas and witness.
- `MeasureTheory.condEventProb`, `MeasureTheory.cumCondEventProb`, `MeasureTheory.stronglyMeasurable_condEventProb`, `MeasureTheory.integrable_condEventProb`, `MeasureTheory.condEventProb_nonneg_ae`, `MeasureTheory.condEventProb_le_one_ae`, `MeasureTheory.predictablePart_process_eq_cumCondEventProb`, `MeasureTheory.integral_cumCondEventProb`: one-step conditional event probability, predictable compensator, regularity, `[0, 1]` bounds, Doob predictable-part identity, and mean formula.
- `MeasureTheory.ae_mem_limsup_atTop_iff_not_summable_condEventProb`, `MeasureTheory.ae_finite_mem_iff_summable_condEventProb`, `MeasureTheory.measure_inter_limsup_eq_zero_of_condEventProb_le`, `MeasureTheory.measure_diff_limsup_eq_zero_of_le_condEventProb`: conditional summability dichotomy and localized conditional comparison principles.
- `MeasureTheory.weightedCondMartingale`, `MeasureTheory.martingale_weightedCondMartingale`, `MeasureTheory.integral_sq_weightedCondMartingale_le`, `MeasureTheory.ae_exists_tendsto_weightedCondMartingale`, `MeasureTheory.ae_tendsto_process_div_cumCondEventProb_of_tendsto_atTop`, `MeasureTheory.ae_tendsto_process_div_cumCondEventProb_of_not_summable`, `MeasureTheory.ae_tendsto_process_div_cumCondEventProb_of_mem_limsup`, `MeasureTheory.exists_bernoulli_condEventProb_regime_separation`: Dubins–Freedman weighted martingale, `L^2` bound, quantitative ratio theorems, and Bernoulli separation witness.

**Literature-linked results**

- *theorem, exact match* — Lévy's second conditional Borel-Cantelli equivalence between infinitely many occurrences and divergence of predictable conditional probabilities, plus Dubins-Freedman strong-law ratio convergence. (32 declarations; Dubins & Freedman 1965; Freedman 1973; Chen 1978)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dubins & Freedman 1965](https://doi.org/10.1214/aoms/1177700054), *A Sharper Form of the Borel-Cantelli Lemma and the Strong Law*; [Freedman 1973](https://doi.org/10.1214/aop/1176996800), *Another Note on the Borel-Cantelli Lemma and the Strong Law, with the Poisson Approximation as a By-product*; [Chen 1978](https://doi.org/10.1214/aop/1176995492), *A Short Note on the Conditional Borel-Cantelli Lemma*


### Quantitative Multi-Parameter Dyadic Borel–Cantelli Bounds

`PaperLib.Probability.BorelCantelli.DyadicParameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/DyadicParameter.lean) · 33 public theorems · 3 definitions · 838 lines

This module develops quantitative first Borel–Cantelli bounds upgrading $L^1$ or lower-integral averages $\int_\Omega \lVert \Phi(\omega, p)\rVert\,\mathrm{d}\mu \le \Psi(p)$ across countable weighted parameter sets and multi-parameter dyadic lattices $(2^{\mathbb{Z}})^k$ into uniform almost-everywhere bounds $\lVert \Phi(\omega, p)\rVert \le C(\omega, \varepsilon)\, w(p)^{\varepsilon}\,\Psi(p)$:

- Single-exponent ($\varepsilon \in \mathbb{R}$) and simultaneous all-$\varepsilon > 0$ quantitative Borel–Cantelli theorems over any countable subset $S \subseteq \iota$ with positive weight $w : \iota \to (0, \infty)$ on arbitrary measure spaces $(\Omega, \mathcal{F}, \mu)$, in lower-integral and normed-group / real Bochner-integral forms, via countable null unions on $\{\Psi = 0\}$ and two-sided rational interpolation $0 < q_1 < \varepsilon < q_2$.
- Canonical dyadic lattice tuples `MeasureTheory.dyadicTuple`, explicit base-$2$ integer-logarithm equivalence `MeasureTheory.dyadicTupleEquiv`, and leading-coordinate dyadic Borel–Cantelli laws.
- Summability theorems (`MeasureTheory.summable_dyadicTuple_poly_box`, `MeasureTheory.summable_dyadicTuple_rpow_box`, `MeasureTheory.summable_dyadicTuple_scale_time_freq_box`, `MeasureTheory.summable_dyadicTuple_single_ge_one`, `MeasureTheory.summable_dyadicTuple_pair_rpow_box`) for affine-exponent and power-constrained dyadic boxes, plus a typewriter sharpness counterexample on $[0, 1]$.

**Main declarations**

- `MeasureTheory.ae_exists_forall_mem_le_ofReal_mul_rpow_of_lintegral_le`, `MeasureTheory.ae_forall_pos_exists_forall_mem_le_ofReal_mul_rpow_of_lintegral_le`, `MeasureTheory.ae_exists_forall_mem_norm_le_of_integral_norm_le`, `MeasureTheory.ae_forall_pos_exists_forall_mem_norm_le_of_integral_norm_le`, `MeasureTheory.ae_forall_pos_exists_forall_mem_abs_le_of_integral_abs_le`, `MeasureTheory.ae_forall_pos_exists_forall_mem_le_of_integral_abs_le`.
- `MeasureTheory.dyadicTuple`, `MeasureTheory.dyadicTupleEquiv`, `MeasureTheory.ae_forall_pos_exists_forall_mem_dyadicTuple_norm_le`, `MeasureTheory.ae_forall_pos_exists_forall_mem_dyadicTuple_le`.
- `MeasureTheory.summable_dyadicTuple_poly_box`, `MeasureTheory.summable_dyadicTuple_rpow_box`, `MeasureTheory.summable_dyadicTuple_scale_time_freq_box`, `MeasureTheory.exists_dyadicTuple_not_summable_counterexample`.

**Literature-linked results**

- *theorem, close match* — Almost-everywhere polynomial-loss parameter growth bounds from summable L^p norms over countable and dyadic-tuple parameter families, with critical-exponent divergence counterexamples. (33 declarations; Philipp 1967; Chung & Erdős 1952)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Philipp 1967](https://doi.org/10.2140/pjm.1967.20.109), *Some metrical theorems in number theory*; [Chung & Erdős 1952](https://doi.org/10.1090/s0002-9947-1952-0045327-5), *On the application of the Borel-Cantelli lemma*


### Setwise Fatou–Borel–Cantelli Calculus, Reverse Markov, and Paley–Zygmund Lower Tail Bounds

`PaperLib.Probability.BorelCantelli.FatouSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/FatouSet.lean) · 39 public theorems · 0 definitions · 657 lines

This module develops monotone continuity of measure along head intersections and tail unions, forward and reverse setwise Fatou–Borel–Cantelli inequalities in $[0, \infty]$ and $\mathbb{R}$, Arzelà–Young recurrence lower bounds, the reverse Markov inequality for upper-bounded integrable random variables, the measure-theoretic Paley–Zygmund second-moment lower tail inequality, and the shifted interval integral pairing inequality:

- Unconditional monotone continuity along increasing head intersections $\bigcap_{i \ge m} A_i$ and the forward setwise Fatou inequality $\mu(\liminf A_m) \le \liminf \mu(A_m)$ on arbitrary measure spaces, together with real-measure boundedness, coboundedness, head-intersection continuity, and $\mu_{\mathbb{R}}(\liminf A_m) \le \liminf \mu_{\mathbb{R}}(A_m)$ on finite measure spaces.
- Continuity along decreasing $\mu$-null-measurable tail unions $\bigcup_{i \ge m} A_i$ and the reverse setwise Fatou–Borel–Cantelli inequality $\limsup \mu(A_m) \le \mu(\limsup A_m)$ under an explicit finite-tail-measure guard $\exists m_0, \mu(\bigcup_{i \ge m_0} A_i) \ne \infty$, finite-measure specializations in $[0, \infty]$ and $\mathbb{R}$, Arzelà–Young frequent lower bounds, and the Lebesgue unit-interval translation counterexample $[m, m + 1]$ witnessing the necessity of finite tail measure.
- Finite-measure and probability-space expectation decomposition bounds and reverse Markov lower tail inequalities for integrable random variables $H \le B$ almost everywhere (or pointwise), together with two-point Bernoulli sharpness on `Bool`.
- Measure-theoretic Paley–Zygmund threshold product inequalities on finite measure spaces, fractional-mean product and positivity-guarded ratio inequalities on probability spaces, and two-point Bernoulli sharpness at $\theta = 0$ on `Bool`.
- The shifted interval integral pairing inequality $\delta (b - a - \varepsilon) \le 2 \int_a^b f(p)\,\mathrm{d}p$ for nonnegative interval-integrable profiles on $[a, b]$, together with constant-profile equality at $\varepsilon = 0$.

**Main declarations**

- `MeasureTheory.tendsto_measure_iInter_atTop_liminf`, `MeasureTheory.measure_liminf_le`, `ProbabilityTheory.tendsto_measureReal_iInter_atTop_liminf`, `ProbabilityTheory.measureReal_liminf_le_liminf_measureReal`: forward head-intersection continuity and setwise Fatou inequalities in $[0, \infty]$ and $\mathbb{R}$.
- `MeasureTheory.tendsto_measure_iUnion_atTop_limsup_of_exists_ne_top`, `MeasureTheory.limsup_measure_le_of_exists_ne_top`, `MeasureTheory.tendsto_measure_iUnion_atTop_limsup`, `MeasureTheory.limsup_measure_le`, `ProbabilityTheory.tendsto_measureReal_iUnion_atTop_limsup`, `ProbabilityTheory.limsup_measureReal_le_measureReal_limsup`, `MeasureTheory.le_measure_limsup_of_frequently_le`, `ProbabilityTheory.le_measureReal_limsup_of_frequently_le`, `MeasureTheory.limsup_volume_Icc_nat_gt_volume_limsup`: decreasing tail-union continuity, reverse Fatou–Borel–Cantelli and Arzelà–Young bounds, and infinite-measure sharpness on $\mathbb{R}$.
- `ProbabilityTheory.integral_le_mul_measureReal_univ_add_sub_mul_measureReal_ge`, `ProbabilityTheory.integral_le_mul_measureReal_univ_add_sub_mul_measureReal_gt`, `ProbabilityTheory.integral_le_add_sub_mul_measureReal_ae`, `ProbabilityTheory.integral_le_add_sub_mul_measureReal_gt_ae`, `ProbabilityTheory.sub_div_sub_le_measureReal_gt_ae`, `ProbabilityTheory.sub_div_sub_le_measureReal_ge_ae`, `ProbabilityTheory.integral_le_add_sub_mul_measureReal`, `ProbabilityTheory.sub_div_sub_le_measureReal_ge`: reverse Markov inequalities and expectation decomposition bounds.
- `ProbabilityTheory.sq_max_sub_mul_measureReal_univ_le_measureReal_gt_mul_integral_sq`, `ProbabilityTheory.sq_max_sub_mul_measureReal_univ_le_measureReal_ge_mul_integral_sq`, `ProbabilityTheory.sq_one_sub_mul_integral_le_measureReal_gt_mul_integral_sq`, `ProbabilityTheory.sq_one_sub_mul_integral_le_measureReal_ge_mul_integral_sq`, `ProbabilityTheory.paley_zygmund_gt_of_integral_sq_pos`, `ProbabilityTheory.paley_zygmund_ge_of_integral_sq_pos`, `ProbabilityTheory.paley_zygmund_gt_of_integral_pos`, `ProbabilityTheory.paley_zygmund_ge_of_integral_pos`: measure-theoretic Paley–Zygmund lower tail bounds.
- `Real.mul_sub_le_two_mul_integral_of_le_add_shift`, `Real.mul_sub_eq_two_mul_integral_const`: shifted interval integral pairing inequality and zero-shift constant sharpness.

**Literature-linked results**

- *theorem, close match* — Set-theoretic Fatou inequalities for liminf and finite-measure limsup of events, translation-escaped Lebesgue counterexamples, and reverse Markov / Paley-Zygmund tail lower bounds. (39 declarations; Chung & Erdős 1952; Kochen & Stone 1964)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Chung & Erdős 1952](https://doi.org/10.1090/s0002-9947-1952-0045327-5), *On the application of the Borel-Cantelli lemma*; [Kochen & Stone 1964](https://doi.org/10.1215/ijm/1256059668), *A note on the Borel-Cantelli lemma*


### Exact Kochen–Stone Limsup Formula and Erdős–Rényi Strong Borel–Cantelli Law

`PaperLib.Probability.BorelCantelli.KochenStone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/KochenStone.lean) · 55 public theorems · 2 definitions · 900 lines

This module develops the exact Kochen–Stone correlation-ratio limsup inequality on finite measure spaces, the Erdős–Rényi strong quantitative Borel–Cantelli law under `1`-pairwise quasi-independence, and the pairwise-independent Borel–Cantelli extremal limsup law for sequences of real-valued random variables, together with sharpness and necessity witnesses on `Bool`.

**Main declarations**

- `ProbabilityTheory.prefixEventCount`, `ProbabilityTheory.prefixCorrelationRatio`, `ProbabilityTheory.limsup_prefixCorrelationRatio_le_measureReal_limsup`, `ProbabilityTheory.inv_ofReal_le_measure_limsup_of_isPairwiseQuasiIndepSet`, `ProbabilityTheory.integral_sq_prefixEventCount_sub_le`, `ProbabilityTheory.tendsto_integral_sq_prefixEventCount_div_sub_one`, `ProbabilityTheory.ae_tendsto_prefixEventCount_div_of_isPairwiseQuasiIndepSet`, `ProbabilityTheory.ae_isBoundedUnder_and_ereal_limsup_le_of_tsum_ne_top`, `ProbabilityTheory.ae_limsup_eq_of_pairwise_indepSet`, `ProbabilityTheory.ae_limsup_eq_of_pairwise_indepFun`.

**Literature-linked results**

- *theorem, exact match* — Kochen-Stone correlation-ratio lower bound on P(limsup A_n), pairwise quasi-independent second Borel-Cantelli bounds, Erdős-Rényi strong law for prefix counts, and pairwise-independent limsup zero-one laws. (55 declarations; Kochen & Stone 1964; Chung & Erdős 1952)

**Sources**: [Chandra 2012](https://doi.org/10.1007/978-81-322-0677-4), *The Borel-Cantelli Lemma*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kochen & Stone 1964](https://doi.org/10.1215/ijm/1256059668), *A note on the Borel-Cantelli lemma*; [Chung & Erdős 1952](https://doi.org/10.1090/s0002-9947-1952-0045327-5), *On the application of the Borel-Cantelli lemma*


### Philipp's Quantitative Borel–Cantelli Law via Gál–Koksma Dyadic Chaining

`PaperLib.Probability.BorelCantelli.Philipp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/Philipp.lean) · 36 public theorems · 3 definitions · 1,400 lines

This module develops window event counting `ProbabilityTheory.windowEventCount`, Philipp's window second-moment bound under summable one-sided mixing coefficients, the Gál–Koksma dyadic chaining decomposition `ProbabilityTheory.dyadicBlocks`, and Philipp's (1967) quantitative Borel–Cantelli asymptotic discrepancy theorem (in `IsBigO`, explicit constant, simultaneous all-`ε > 0`, and 1-indexed `Finset.Icc 1 N` forms), together with positive witnesses on `Bool` and `ℕ → Bool` and a divergence-hypothesis sharpness counterexample on `[0, 1]`.

**Main declarations**

- `ProbabilityTheory.windowEventCount`, `ProbabilityTheory.integral_sq_windowEventCount_sub_le`.
- `ProbabilityTheory.dyadicBlocks`, `ProbabilityTheory.dyadicBlocks_nodup`, `ProbabilityTheory.length_dyadicBlocks_le`, `ProbabilityTheory.mem_dyadicBlocks_bound`, `ProbabilityTheory.mem_dyadicBlocks_fst_lt`, `ProbabilityTheory.sum_map_dyadicBlocks`.
- `ProbabilityTheory.ae_exists_forall_abs_prefixEventCount_sub_le_of_philipp`, `ProbabilityTheory.ae_isBigO_prefixEventCount_sub_of_philipp`, `ProbabilityTheory.ae_forall_pos_exists_forall_abs_prefixEventCount_sub_le_of_philipp`, `ProbabilityTheory.ae_forall_pos_isBigO_prefixEventCount_sub_of_philipp`.
- `ProbabilityTheory.ae_exists_forall_abs_sum_Icc_sub_le_of_philipp`, `ProbabilityTheory.ae_isBigO_sum_Icc_sub_of_philipp`, `ProbabilityTheory.ae_forall_pos_exists_forall_abs_sum_Icc_sub_le_of_philipp`, `ProbabilityTheory.ae_forall_pos_isBigO_sum_Icc_sub_of_philipp`.
- `ProbabilityTheory.philipp_bernoulli_one_const_true_witness`, `ProbabilityTheory.philipp_fair_bernoulli_const_univ_witness`, `ProbabilityTheory.philipp_fair_bernoulli_const_true_mixing_counterexample`, `ProbabilityTheory.philipp_infinitePi_fair_bernoulli_witness`, `ProbabilityTheory.philipp_divergent_sum_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Philipp's quantitative Borel-Cantelli theorem giving almost-sure O(Phi(N)^(1/2) (log Phi(N))^(3/2 + eps)) discrepancy under blockwise correlation bounds, with non-mixing sharpness counterexamples. (36 declarations; Philipp 1967; Kochen & Stone 1964)

**Sources**: [Chandra 2012](https://doi.org/10.1007/978-81-322-0677-4), *The Borel-Cantelli Lemma*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Philipp 1967](https://doi.org/10.2140/pjm.1967.20.109), *Some metrical theorems in number theory*; [Kochen & Stone 1964](https://doi.org/10.1215/ijm/1256059668), *A note on the Borel-Cantelli lemma*


### Single-$\sigma$-Algebra Conditional Borel–Cantelli Calculus and Quantitative Bounds

`PaperLib.Probability.BorelCantelli.Subsigma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/Subsigma.lean) · 42 public theorems · 3 definitions · 1,156 lines

Flags: 1 formalization caveat

Conditional event probabilities `MeasureTheory.condSetProb` given $m \le m_0$, conditional essential infima `MeasureTheory.condEssInf`, conditional first Borel–Cantelli and $m_{\mathrm{step}}$-chain Barndorff-Nielsen theorems, conditional event independence `ProbabilityTheory.IsCondIndepEventFamily` (bridged to `ProbabilityTheory.iCondIndepSet`), conditional Chung–Erdős and Cauchy–Schwarz bounds, exponential and variance-ratio conditional union bounds, a finitary conditional Kochen–Stone jump theorem, and a witness on `Bool × (ℕ → Bool)`.

**Main declarations**

- `MeasureTheory.condSetProb`, `_def`, `_apply`, `_empty`, `_univ`, `stronglyMeasurable_condSetProb`, `integrable_condSetProb`, `condSetProb_nonneg_ae`, `condSetProb_le_one_ae`, `condSetProb_compl_ae`, `condSetProb_mono_ae`, `condSetProb_mono_of_ae_subset`, `condSetProb_add_ae`, `condSetProb_biUnion_le_ae`, `condSetProb_eq_zero_of_measure_eq_zero`, `measure_eq_zero_of_condSetProb_eq_zero`, `condSetProb_eq_one_of_measure_compl_eq_zero`, `measure_compl_eq_zero_of_condSetProb_eq_one`, `ae_tendsto_condSetProb_iUnion_of_monotone`, `ae_tendsto_condSetProb_iInter_of_antitone`, `condSetProb_iUnion_le_tsum_ae`, `condSetProb_biUnion_Ici_le_tsum_ae`, `MeasureTheory.condEssInf`, `_def`, `measurable_condEssInf`, `condEssInf_le_ae`, `ae_forall_condEssInf_of_ae`, `condSetProb_limsup_eq_zero_of_summable_ae`, `Set.biUnion_Ici_eq_biUnion_range_chain_union`, `MeasureTheory.condSetProb_limsup_eq_zero_of_tendsto_zero_of_summable_chain`.
- `ProbabilityTheory.IsCondIndepEventFamily`, `isCondIndepEventFamily_def`, `isCondIndepEventFamily_iff`, `IsCondIndepEventFamily.comp_injective`, `IsCondIndepEventFamily.comp_equiv`, `IsCondIndepEventFamily.compl`, `isCondIndepEventFamily_iff_iCondIndepSet`, `sq_sum_condSetProb_le_condSetProb_biUnion_mul_ae`, `sq_sum_condSetProb_le_sum_inter_ae`, `one_sub_exp_neg_le_condSetProb_biUnion_ae`, `sq_max_sub_mul_condSetProb_compl_biUnion_le_var_ae`, `mul_condSetProb_compl_biUnion_le_var_ae`, `condSetProb_compl_biUnion_le_div_ae`, `ae_exists_condSetProb_biUnion_add_ge_ratio`, `exists_prod_bernoulli_condSetProb_separation`.

**Literature-linked results**

- *theorem, close match* — Almost-everywhere subadditivity and monotone continuity of sub-sigma-algebra conditional probabilities, conditional first Borel-Cantelli lemmas, and conditional Chung-Erdős / Paley-Zygmund lower bounds. (42 declarations; Dubins & Freedman 1965; Chung & Erdős 1952; Kochen & Stone 1964)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Dubins & Freedman 1965](https://doi.org/10.1214/aoms/1177700054), *A Sharper Form of the Borel-Cantelli Lemma and the Strong Law*; [Chung & Erdős 1952](https://doi.org/10.1090/s0002-9947-1952-0045327-5), *On the application of the Borel-Cantelli lemma*; [Kochen & Stone 1964](https://doi.org/10.1215/ijm/1256059668), *A note on the Borel-Cantelli lemma*


### m-Order Window-Difference Refinements of the First Borel–Cantelli Lemma

`PaperLib.Probability.BorelCantelli.WindowDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BorelCantelli/WindowDiff.lean) · 46 public theorems · 4 definitions · 906 lines

Flags: 1 formalization caveat

This module develops `m`-order forward and backward window-difference refinements of the first Borel–Cantelli lemma together with finite-horizon last-occurrence partitions and a strict `m`-order separation witness on `[0, 1]`:

- `m`-order forward window differences `Set.forwardWindow E m n = E (n + m) ∩ ⋂ j ∈ Finset.range m, (E (n + j))ᶜ`, `m`-order backward window differences `Set.backwardWindow E m n = E n ∩ ⋂ j ∈ Finset.Icc 1 m, (E (n + j))ᶜ`, and finite-horizon last-occurrence partition events `Set.lastOccur E N i = E i ∩ ⋂ j ∈ Finset.Ioc i N, (E j)ᶜ`, together with their membership equivalences, base/recursive identities, `m`-order inclusion monotonicity, tail-union decomposition, and pairwise-disjoint finite-horizon partition identity.
- Forward `m`-order outer-measure Borel–Cantelli refinements (`OuterMeasureClass F Ω`), bounding `μ (⋃ k ≥ n, E k) ≤ (∑ j ∈ Finset.range m, μ (E (n + j))) + ∑' k : {k // n ≤ k},` `μ (forwardWindow E m k.1)` and deducing `μ (limsup E atTop) ≤ liminf (fun n ↦ ∑ j ∈ Finset.range m, μ (E (n + j))) atTop`, nullity `μ (limsup E atTop) = 0`, and almost-everywhere finite membership `{n | ω ∈ E n}.Finite` whenever `(∑' k, μ (forwardWindow E m k)) ≠ ∞` and either the `m`-window `liminf` vanishes or `μ (E n) → 0`.
- Backward `m`-order Borel–Cantelli refinements: an outer-measure finite-window bound (`OuterMeasureClass F Ω`), an exact finite-horizon partition sum equality `μ (⋃ i ∈ Finset.Icc n N, E i) = ∑ i ∈ Finset.Icc n N, μ (lastOccur E N i)` for measurable events under `Measure Ω`, and tail-union and `limsup` bounds on `Measure Ω` requiring no measurability hypotheses, together with `m`-order monotonicity of both backward and forward window-difference series under any outer measure.
- Strict `m`-order separation witness `MeasureTheory.periodicHarmonicInterval` on `[0, 1]` under `volume.restrict (Set.Icc (0 : ℝ) 1)`, where `E n = (0, 1 / (n / m + 1)]` when `m ∣ n` and `∅` otherwise satisfies `μ (E n) → 0` and `μ (limsup E atTop) = 0`, while both the forward and backward `m'`-order window-difference series diverge to `∞` for every `m' < m`, yet the `m`-order backward series equals `1` and the `m`-order forward series equals `0`.

**Main declarations**

- `Set.forwardWindow`, `Set.backwardWindow`, `Set.lastOccur`: `m`-order forward/backward window differences and finite-horizon last-occurrence events, with `_def`, `mem_*_iff`, `*_zero`, `*_one`, `*_succ`, inclusion/disjointness, and `MeasurableSet` lemmas.
- `Set.biUnion_Ici_eq_biUnion_range_union_iUnion_forwardWindow`, `Set.biUnion_Icc_eq_biUnion_lastOccur`: infinite tail-union and finite-horizon last-occurrence set identities.
- `MeasureTheory.measure_biUnion_Ici_le_sum_range_add_tsum_forwardWindow`, `MeasureTheory.measure_limsup_le_liminf_sum_range_of_tsum_forwardWindow_ne_top`, `MeasureTheory.measure_limsup_eq_zero_of_liminf_sum_range_eq_zero_of_tsum_forwardWindow_ne_top`, `MeasureTheory.measure_limsup_eq_zero_of_tendsto_zero_of_tsum_forwardWindow_ne_top`, `MeasureTheory.ae_finite_setOfPred_mem_of_tendsto_zero_of_tsum_forwardWindow_ne_top`: forward `m`-order outer-measure Borel–Cantelli theorems.
- `MeasureTheory.measure_biUnion_Icc_eq_sum_lastOccur`, `MeasureTheory.measure_biUnion_Icc_le_sum_backwardWindow_add`, `MeasureTheory.measure_biUnion_Ici_le_liminf_sum_range_add_tsum_backwardWindow`, `MeasureTheory.measure_limsup_le_liminf_sum_range_of_tsum_backwardWindow_ne_top`, `MeasureTheory.measure_limsup_eq_zero_of_liminf_sum_range_eq_zero_of_tsum_backwardWindow_ne_top`, `MeasureTheory.measure_limsup_eq_zero_of_tendsto_zero_of_tsum_backwardWindow_ne_top`, `MeasureTheory.ae_finite_setOfPred_mem_of_tendsto_zero_of_tsum_backwardWindow_ne_top`, `MeasureTheory.tsum_backwardWindow_le_of_le`, `MeasureTheory.tsum_forwardWindow_le_of_le`: backward `m`-order measure-space Borel–Cantelli theorems and `m`-order window monotonicity.
- `MeasureTheory.periodicHarmonicInterval`, `MeasureTheory.tendsto_restrict_unitIcc_periodicHarmonicInterval_zero`, `MeasureTheory.tsum_backwardWindow_periodicHarmonicInterval_eq_top_of_lt`, `MeasureTheory.tsum_forwardWindow_periodicHarmonicInterval_eq_top_of_lt`, `MeasureTheory.tsum_backwardWindow_periodicHarmonicInterval_eq_one`, `MeasureTheory.tsum_forwardWindow_periodicHarmonicInterval_eq_zero`, `MeasureTheory.measure_limsup_periodicHarmonicInterval_eq_zero`: strict `m`-order separation witness on `[0, 1]`.

**Literature-linked results**

- *theorem, close match* — Order-m forward and backward window-difference Borel-Cantelli criteria, monotonicity of window residual series in m, and strict hierarchy separation via m-periodic harmonic intervals. (46 declarations; Barndorff-Nielsen 1961; Kounias 1968; Chung & Erdős 1952)

**Sources**: [Chandra 2012](https://doi.org/10.1007/978-81-322-0677-4), *The Borel-Cantelli Lemma*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Barndorff-Nielsen 1961](https://doi.org/10.7146/math.scand.a-10643), *On the Rate of Growth of the Partial Maxima of a Sequence of Independent Identically Distributed Random Variables*; [Kounias 1968](https://doi.org/10.1214/aoms/1177698049), *Bounds for the Probability of a Union, with Applications*; [Chung & Erdős 1952](https://doi.org/10.1090/s0002-9947-1952-0045327-5), *On the application of the Borel-Cantelli lemma*


