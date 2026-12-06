# Mixing Cutoff

Area `PaperLib.Probability.MixingCutoff` of DeepMind's PaperLib: 10 modules, 301 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 42 | Mixing Times, Aldous–Diaconis Cut-off, Coupon Collector Tails, and Optimal Random Times |
| `ContCutoffCriteria` | 6 | Continuous-Time Cutoff Criteria and Mixing-Time Asymptotic Equivalence |
| `Continuous` | 49 | Continuous-Time Discrepancy Profiles, Cut-off Equivalences, and Metric Transfer |
| `ContinuousChain` | 59 | Continuous-Time Markov Semigroups and Non-Reversible Poincaré–Cheeger Theory |
| `ExpanderCutoff` | 41 | Continuous-Time Matrix Cutoff, Expander Sequences, and the Transitive Expanders Conjecture |
| `LazyCutoffComparison` | 7 | Cutoff Comparison Between Continuous-Time Semigroups and Lazy Markov Chains |
| `LazyCutoffSharpness` | 6 | Sharpness and Concrete Witnesses for Lazy Cutoff Comparison |
| `LazyStepRegularity` | 7 | $\delta$-Lazy Markov Chains and One-Step Total-Variation Regularity |
| `PoissonTauberian` | 19 | Poisson Tail Bounds, Normal Limit, and Tauberian Compactness Bridge |
| `SeparationDistance` | 65 | Markov Chain Separation Distance, Gumbel Cutoff Profile, and Random Transposition Conjectures |

### Mixing Times, Aldous–Diaconis Cut-off, Coupon Collector Tails, and Optimal Random Times

`PaperLib.Probability.MixingCutoff.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/Basic.lean) · 42 public theorems · 7 definitions · 1,075 lines

Flags: 1 formalization caveat

Reusable mixing-time, cut-off, coupon-collector, and optimal random-time infrastructure built on `PaperLib.Probability.MarkovProcess.StrongStationaryTime` and `PaperLib.Probability.ProbabilityMassFunction.Basic`:

1. **Mixing times and Aldous–Diaconis cut-off**: `profileMixingTime`, `stdMixingTime`, `HasCutoff`, asymptotic equivalence $\tau_n(\varepsilon) / t_n \to 1$, window criterion, and non-cut-off obstruction.
2. **Peres product condition necessity**: under cut-off and $c_0 \lambda_n^k \le d_n(k)$ with $c_0 > 0$, both $t_n (1 - \lambda_n) \to \infty$ and $\tau_n(\varepsilon) (1 - \lambda_n) \to \infty$.
3. **Coupon collector tails and cut-off**: `uncoveredEvent`, union and exponential upper bounds, second-moment/Chebyshev lower bound, convergence to $1$, and cut-off at $n \log n$.
4. **Optimal strong stationary and coupling times**: finite-state separation formula and existence of sharp strong stationary times and optimal coupling times for antitone profiles.
5. **Nontrivial witnesses**: step-profile cut-off, exponential-decay non-cut-off, and $n = 2$ coupon-collector witnesses.

**Main declarations**

- `profileMixingTime`, `stdMixingTime`, `HasCutoff`, `HasCutoff.tendsto_profileMixingTime_div`, `HasCutoff.tendsto_stdMixingTime_div`, `hasCutoff_of_window`, `not_exists_hasCutoff_of_antitone`, `HasCutoff.tendsto_mul_one_sub_atTop`, `HasCutoff.tendsto_profileMixingTime_mul_one_sub_atTop`, `uncoveredEvent`, `card_uncovered_div_le`, `card_uncovered_div_le_exp`, `uniformOn_real_uncoveredEvent_le_exp`, `card_surjective_div_mul_le_one`, `card_surjective_div_le_inv`, `one_sub_inv_le_uniformOn_real_uncoveredEvent`, `tendsto_uniformOn_real_uncoveredEvent_one`, `hasCutoff_uncoveredEvent`, `separationDiscrepancy_isProbDist_eq_sup'`, `exists_sharpStrongStationaryTime_of_antitone`, `exists_optimalCouplingTime_of_antitone`, `hasCutoff_stepProfile`, `not_exists_hasCutoff_expDecay`, `uniformOn_real_uncoveredEvent_two_two` (in `ProbabilityTheory`).

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Aldous & Diaconis 1986](https://doi.org/10.1080/00029890.1986.11971821), *Shuffling Cards and Stopping Times*; [Aldous & Diaconis 1987](https://doi.org/10.1016/0196-8858(87)90006-6), *Strong uniform times and finite random walks*; [Diaconis 1996](https://doi.org/10.1073/pnas.93.4.1659), *The cutoff phenomenon in finite Markov chains*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*


### Continuous-Time Cutoff Criteria and Mixing-Time Asymptotic Equivalence

`PaperLib.Probability.MixingCutoff.ContCutoffCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/ContCutoffCriteria.lean) · 6 public theorems · 0 definitions · 258 lines

Scale invariance, symmetric and pairwise mixing-time ratio criteria for continuous-time total variation cutoff (`ProbabilityTheory.HasContCutoff`), asymptotic equivalence between arbitrary threshold mixing times and the cutoff scale, specialization to continuous-time Markov generators (`Matrix.ctmcMaxTvDist`, `Matrix.ctmcMixingTime`), and identification of discrete worst-case profile mixing times with `Matrix.mixingTime`, following Guan-Yu Chen and Laurent Saloff-Coste (2013), *"Comparison of cutoffs between lazy walks and Markovian semigroups"*, *J. Appl. Probab.* **50**(4), 943–959 (Remark 2.1).

**Main declarations**

- `ProbabilityTheory.HasContCutoff.of_tendsto_div_one`: scale invariance of `HasContCutoff` under asymptotically equivalent time scalings `s n / t n → 1`.
- `ProbabilityTheory.hasContCutoff_of_symm_mixingTime_ratio`, `ProbabilityTheory.hasContCutoff_of_mixingTime_ratio`: symmetric and pairwise mixing-time ratio criteria for continuous-time cutoff.
- `ProbabilityTheory.HasContCutoff.tendsto_ctmcMixingTime_div`: `ctmcMixingTime (Q n) (π n) ε / t_c n → 1` for every $\varepsilon \in (0, 1)$ under cutoff.
- `ProbabilityTheory.hasContCutoff_ctmcMaxTvDist_of_ctmcMixingTime_ratio`: ratio criterion specialized to `Matrix.ctmcMaxTvDist` and `Matrix.ctmcMixingTime`.
- `ProbabilityTheory.profileMixingTime_maxTvDist_eq_mixingTime`: `profileMixingTime (P.maxTvDist π) ε = P.mixingTime π ε`.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Chen & Saloff-Coste 2013](https://doi.org/10.1239/jap/1389370092), *Comparison of Cutoffs Between Lazy Walks and Markovian Semigroups*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*


### Continuous-Time Discrepancy Profiles, Cut-off Equivalences, and Metric Transfer

`PaperLib.Probability.MixingCutoff.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/Continuous.lean) · 49 public theorems · 3 definitions · 930 lines

Flags: 1 formalization caveat

Reusable continuous-time mixing-time, scale-invariant cut-off, Peres product condition, unbounded profile cut-off, and metric-transfer infrastructure built on `PaperLib.Probability.MarkovProcess.ContinuousMixing`:

1. **Continuous-time profile mixing time**: `contProfileMixingTime`, closedness, attainment, strict positivity when $\varepsilon < d(0)$, exact threshold equality when $\tau_{\mathrm{cont}}(d, \varepsilon) > 0$, antitone order characterizations on $[0, \infty)$, antitonicity in $\varepsilon$, and exact bridge to `Matrix.ctmcMixingTime`.
2. **Scale-invariant continuous-time cut-off (`HasContinuousCutoff`)**: cut-off for $[0, 1]$-valued profiles at an eventually positive scale $(t_n)$ (without requiring $t_n \to \infty$), characterization via $\tau_{\mathrm{cont}}(d_n, \varepsilon) / t_n \to 1$, intrinsic characterizations via $\tau_{\mathrm{cont}}(d_n, \varepsilon_0)$ and $\tau_{\mathrm{cont}}(d_n, 1 - \varepsilon) / \tau_{\mathrm{cont}}(d_n, \varepsilon) \to 1$, and one-sided and two-sided cut-off window criteria.
3. **Continuous-time Peres product condition necessity**: under cut-off and $c_0 e^{-\gamma_n s} \le d_n(s)$ ($c_0 > 0$), both $\gamma_n t_n \to \infty$ and $\gamma_n \tau_{\mathrm{cont}}(d_n, \varepsilon) \to \infty$.
4. **Unbounded-profile continuous cut-off (`HasUnboundedContinuousCutoff`) and metric transfer**: mixing-time ratio equivalence across all thresholds $\varepsilon > 0$, $[0, 1]$-domination transfer, and blow-up transfer via $\varphi(x) \to \infty$ as $x \to 1^-$.
5. **Nontrivial witnesses**: logistic $[0, 1]$ cut-off at unit scale, exponential unbounded cut-off at unit scale, and pure exponential-decay non-cut-off witnesses.

**Main declarations**

- `contProfileMixingTime`, `isClosed_contProfileMixingTime_set`, `apply_contProfileMixingTime_le`, `contProfileMixingTime_pos`, `apply_contProfileMixingTime_eq`, `contProfileMixingTime_le_iff`, `contProfileMixingTime_antitone_eps`, `contProfileMixingTime_ctmcMaxTvDist`, `HasContinuousCutoff`, `HasContinuousCutoff.tendsto_contProfileMixingTime_div`, `hasContinuousCutoff_iff_tendsto_contProfileMixingTime_div`, `HasContinuousCutoff.congr_scale`, `hasContinuousCutoff_contProfileMixingTime_iff`, `exists_hasContinuousCutoff_iff`, `hasContinuousCutoff_of_abs_sub_le`, `hasContinuousCutoff_of_window_of_mem_Ioo`, `hasContinuousCutoff_of_window`, `HasContinuousCutoff.tendsto_mul_atTop`, `HasContinuousCutoff.tendsto_mul_contProfileMixingTime_atTop`, `HasUnboundedContinuousCutoff`, `HasUnboundedContinuousCutoff.tendsto_contProfileMixingTime_div`, `hasUnboundedContinuousCutoff_iff_tendsto_contProfileMixingTime_div`, `HasContinuousCutoff.of_le_of_tendsto_upper`, `hasUnboundedContinuousCutoff_of_tendsto_nhdsWithin`, `HasContinuousCutoff.hasUnboundedContinuousCutoff_of_lt_one`, `hasContinuousCutoff_logistic`, `hasUnboundedContinuousCutoff_exp`, `contProfileMixingTime_exp_neg`, `not_exists_hasContinuousCutoff_exp_neg`, `not_exists_hasUnboundedContinuousCutoff_exp_neg` (in `ProbabilityTheory`).

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*; [Diaconis 1996](https://doi.org/10.1073/pnas.93.4.1659), *The cutoff phenomenon in finite Markov chains*; [Chen & Saloff-Coste 2013](https://doi.org/10.1239/jap/1389370092), *Comparison of Cutoffs Between Lazy Walks and Markovian Semigroups*


### Continuous-Time Markov Semigroups and Non-Reversible Poincaré–Cheeger Theory

`PaperLib.Probability.MixingCutoff.ContinuousChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/ContinuousChain.lean) · 59 public theorems · 8 definitions · 1,466 lines

Flags: 3 formalization caveats

Continuous-time Markov chain bridges for finite row-stochastic matrices $K \in \mathbb{R}^{S \times S}$, extending `PaperLib.Probability.MarkovChain` and `PaperLib.Probability.MarkovProcess` beyond reversibility:

1. **Matrix-to-kernel bridge, unique stationary distribution, and rate-$1$ generator $K - I$**: `ProbabilityTheory.IsStochasticMatrix.toRowStochastic`, `ProbabilityTheory.IsStochasticMatrix.toKernel`, `Matrix.stationaryDist`, `Matrix.isProbDist_stationaryDist`, `Matrix.isStationaryMeasure_stationaryDist`, `Matrix.eq_stationaryDist_of_isStationaryMeasure`, and rate-$1$ continuization `K - 1`.
2. **Additive reversibilization and non-reversible Cheeger inequalities**: `ProbabilityTheory.Kernel.addReversibilization`, invariance of Dirichlet energy, cut edge flow, spectral gap, and bottleneck conductance under `Kernel.timeReversed` and `Kernel.addReversibilization`, and the non-reversible Cheeger inequalities `ProbabilityTheory.Kernel.Invariant.cheeger_inequality` and `Matrix.cheeger_inequality_of_isIrreducible`.
3. **Non-reversible continuous-time convergence, Lipschitz decay, and varentropy window bounds**: semigroup entry positivity, $1$-Lipschitz continuity of `ctmcMaxTvDist`, convergence via rate-$2$ lazy uniformization, time-reversed $L^2(\pi)$ semigroup duality, and the non-reversible Salez varentropy mixing-window estimate without reversibility or transitivity.

**Main declarations**

- `ProbabilityTheory.IsStochasticMatrix.toRowStochastic`, `ProbabilityTheory.IsStochasticMatrix.toKernel`, `Matrix.stationaryDist`, `Matrix.stationaryDist_pos`, `Matrix.isProbDist_stationaryDist`, `Matrix.isStationaryMeasure_stationaryDist`, `Matrix.eq_stationaryDist_of_isStationaryMeasure`.
- `Matrix.matrixVar`, `Matrix.matrixDirichlet`, `Matrix.poincareConst`, `Matrix.isoperimetricConst`, `Matrix.poincareConst_eq_spectralGap`, `Matrix.isoperimetricConst_eq_bottleneckRatio`.
- `ProbabilityTheory.Kernel.addReversibilization`, `ProbabilityTheory.Kernel.Invariant.isReversible_addReversibilization`, `ProbabilityTheory.Kernel.Invariant.spectralGap_timeReversed`, `ProbabilityTheory.Kernel.Invariant.spectralGap_addReversibilization`, `ProbabilityTheory.Kernel.Invariant.cheeger_inequality`, `Matrix.cheeger_inequality_of_isIrreducible`, `Matrix.poincareConst_pos_of_isIrreducible`.
- `ProbabilityTheory.IsStochasticMatrix.exp_smul_sub_one_pos_of_isIrreducible`, `ProbabilityTheory.IsStochasticMatrix.abs_ctmcMaxTvDist_sub_le`, `ProbabilityTheory.IsStochasticMatrix.tendsto_ctmcMaxTvDist_of_isIrreducible`, `ProbabilityTheory.IsStochasticMatrix.ctmcMaxTvDist_ctmcMixingTime_eq_of_isIrreducible`, `ProbabilityTheory.tvDistVec_vecMul_exp_add_le_of_invariant`, `ProbabilityTheory.IsStochasticMatrix.ctmcMaxTvDist_add_le_of_relVarentropy`.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Lawler & Sokal 1988](https://doi.org/10.2307/2000925), *Bounds on the L 2 Spectrum for Markov Chains and Markov Processes: A Generalization of Cheeger's Inequality*; [Mihail 1989](https://doi.org/10.1109/sfcs.1989.63529), *Conductance and convergence of Markov chains-a combinatorial treatment of expanders*; [Salez 2023](https://doi.org/10.4171/jems/1348), *Cutoff for non-negatively curved Markov chains*


### Continuous-Time Matrix Cutoff, Expander Sequences, and the Transitive Expanders Conjecture

`PaperLib.Probability.MixingCutoff.ExpanderCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/ExpanderCutoff.lean) · 41 public theorems · 6 definitions · 1,437 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops continuous-time cutoff for sequences of finite-state Markov transition matrices, symmetric-support and sparsity invariants, simple random walk transition matrices on finite simple graphs, expander sequences, and the Levin–Peres transitive expanders cutoff conjecture:

1. **Symmetric support and sparsity (`Matrix.HasSymmetricSupport`, `Matrix.minPosEntry`)**: equivalence of positive-entry symmetry, preservation under powers of stochastic matrices, and the inverse-degree row support cardinality bound.
2. **Continuous-time matrix cutoff (`ProbabilityTheory.ExhibitsContChainCutoff`)**: ratio-of-mixing-times definition $t_{\mathrm{mix}}^{(n)}(\varepsilon') / t_{\mathrm{mix}}^{(n)}(\varepsilon) \to 1$, automatic divergence $t_{\mathrm{mix}}^{(n)}(\varepsilon) \to \infty$ and $|S_n| \ge 2$ via $1$-Lipschitz decay of `ctmcMaxTvDist`, equivalence with `ProbabilityTheory.HasContCutoff`, and window sufficiency.
3. **Graph random walks, spectral expanders, and `SimpleGraph.IsExpanderSequence`**: `SimpleGraph.randomWalkMatrix`, isomorphism invariance of mixing times and Poincaré/Cheeger constants, equivalence between `SimpleGraph.IsExpanderSequence` and uniform sparsity/Cheeger assumptions, the Poincaré lower bound $1 - \mu / d \le \gamma(K_G)$ for `(d, μ)`-spectral expanders, and explicit constant-degree expander sequences via `SimpleGraph.exists_isSpectralExpander_family`.
4. **Canonical open conjecture (`SimpleGraph.TransitiveExpanderCutoffConjecture`)**: Levin–Peres conjecture that every vertex-transitive expander sequence exhibits continuous-time cutoff, with universe-polymorphic transfer and constant-$K_2$ sharpness witnesses.

**Main declarations**

- `Matrix.HasSymmetricSupport`, `Matrix.minPosEntry`, `Matrix.minPosEntry_pos_of_isStochasticMatrix`, `Matrix.card_filter_pos_le_inv_minPosEntry`.
- `ProbabilityTheory.ExhibitsContChainCutoff`, `ProbabilityTheory.ExhibitsContChainCutoff.tendsto_ctmcMixingTime_atTop`, `ProbabilityTheory.exhibitsContChainCutoff_iff_hasContCutoff`.
- `SimpleGraph.randomWalkMatrix`, `SimpleGraph.isStochasticMatrix_randomWalkMatrix`, `SimpleGraph.hasSymmetricSupport_randomWalkMatrix`, `SimpleGraph.isIrreducible_randomWalkMatrix_of_connected`, `SimpleGraph.stationaryDist_randomWalkMatrix_of_isRegularOfDegree`, `SimpleGraph.IsExpanderSequence`, `SimpleGraph.isExpanderSequence_iff_cheeger`, `SimpleGraph.isExpanderSequence_iff_minPosEntry_cheeger`, `SimpleGraph.IsSpectralExpander.one_sub_div_le_poincareConst`, `SimpleGraph.exists_isExpanderSequence`.
- `SimpleGraph.TransitiveExpanderCutoffConjecture`, `SimpleGraph.TransitiveExpanderCutoffConjecture.exhibitsCutoff`, `ProbabilityTheory.not_exhibitsContChainCutoff_const_swapMatrixFinTwo`.

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*; [Lawler & Sokal 1988](https://doi.org/10.2307/2000925), *Bounds on the L 2 Spectrum for Markov Chains and Markov Processes: A Generalization of Cheeger's Inequality*; [Salez 2023](https://doi.org/10.4171/jems/1348), *Cutoff for non-negatively curved Markov chains*


### Cutoff Comparison Between Continuous-Time Semigroups and Lazy Markov Chains

`PaperLib.Probability.MixingCutoff.LazyCutoffComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/LazyCutoffComparison.lean) · 7 public theorems · 0 definitions · 825 lines

Establishes the continuous-time time-scaling identity, Poisson uniformization upper tail split, and Tauberian cutoff and mixing-time comparison between a continuous-time Markov semigroup $\exp(t(Q - I))$ and its $\delta$-lazy discrete-time walk $P = \delta I + (1 - \delta) Q$ ($\delta \in (0, 1)$) on finite state spaces, following Guan-Yu Chen and Laurent Saloff-Coste (2013), *"Comparison of cutoffs between lazy walks and Markovian semigroups"*, *J. Appl. Probab.* **50**(4), 943–959 (Theorem 3.1).

**Main declarations**

- `ProbabilityTheory.ctmcMaxTvDist_deltaLazyMatrix_eq`: continuous-time time-scaling identity relating `deltaLazyMatrix δ Q - 1` and `Q - 1`.
- `ProbabilityTheory.ctmcMaxTvDist_sub_one_le_poisson_split`: Poisson uniformization split bounding continuous-time total variation by discrete worst-case total variation at step $N$ plus the lower Poisson tail.
- `ProbabilityTheory.hasCutoff_deltaLazyMatrix_of_hasContCutoff`, `ProbabilityTheory.hasCutoff_of_eq_deltaLazyMatrix_of_hasContCutoff`, `ProbabilityTheory.tendsto_ctmcMixingTime_div_mixingTime_deltaLazyMatrix`, `ProbabilityTheory.tendsto_mixingTime_deltaLazyMatrix_div_ctmcMixingTime`, `ProbabilityTheory.tendsto_ctmcMixingTime_div_mixingTime_of_eq_deltaLazyMatrix`: continuous-to-lazy-discrete cutoff transfer and asymptotic $(1 - \delta)$ mixing-time ratio.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Chen & Saloff-Coste 2013](https://doi.org/10.1239/jap/1389370092), *Comparison of Cutoffs Between Lazy Walks and Markovian Semigroups*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*


### Sharpness and Concrete Witnesses for Lazy Cutoff Comparison

`PaperLib.Probability.MixingCutoff.LazyCutoffSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/LazyCutoffSharpness.lean) · 6 public theorems · 1 definitions · 351 lines

Provides two concrete finite-state witnesses demonstrating the hypotheses and conclusions of `PaperLib.Probability.MixingCutoff.LazyCutoffComparison`:

1. **Sharpness at $\delta = 0$** (`maxTvDist_swapMatrixFinTwo_uniform_and_ctmcMaxTvDist`): the periodic $2$-state swap chain `swapMatrixFinTwo` exhibits continuous-time convergence to $0$ (with exact profile $\frac{1}{2} e^{-2t}$), while its discrete-time total variation distance remains constant at $1/2$ for all $k \in \mathbb{N}$ and fails discrete cutoff at every scale.
2. **Growing-state-space witness** (`transitChainFin`, `hasContCutoff_and_hasCutoff_deltaLazyMatrix_transitChainFin`): the deterministic progression chain on `Fin (n + 2)` with absorbing state $n + 1$, exhibiting both continuous-time cutoff at scale $n + 1$ and $\delta$-lazy discrete-time cutoff at scale $(n + 1) / (1 - \delta)$ for every $\delta \in (0, 1)$.

**Main declarations**

- `ProbabilityTheory.maxTvDist_swapMatrixFinTwo_uniform_and_ctmcMaxTvDist`: sharpness witness showing necessity of $\delta > 0$ in discrete-time cutoff transfer.
- `ProbabilityTheory.transitChainFin`, `ProbabilityTheory.transitChainFin_def`, `ProbabilityTheory.transitChainFin_apply`, `ProbabilityTheory.isStochasticMatrix_transitChainFin`, `ProbabilityTheory.isStationaryMeasure_transitChainFin`, `ProbabilityTheory.hasContCutoff_and_hasCutoff_deltaLazyMatrix_transitChainFin`: explicit non-reversible growing-state-space cutoff witness.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Chen & Saloff-Coste 2013](https://doi.org/10.1239/jap/1389370092), *Comparison of Cutoffs Between Lazy Walks and Markovian Semigroups*; [Diaconis 1996](https://doi.org/10.1073/pnas.93.4.1659), *The cutoff phenomenon in finite Markov chains*


### $\delta$-Lazy Markov Chains and One-Step Total-Variation Regularity

`PaperLib.Probability.MixingCutoff.LazyStepRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/LazyStepRegularity.lean) · 7 public theorems · 2 definitions · 408 lines

Defines the $\delta$-lazy transition matrix `deltaLazyMatrix δ Q = δ I + (1 - \delta) Q` on a finite state space, establishes row-stochasticity, generator scaling, and stationary-measure equivalence, and proves the quantitative $O(k^{-1/2})$ one-step total-variation regularity bound $d_{\mathrm{TV}}(\nu P^{k+1}, \nu P^k) \le (10001 / \delta) / \sqrt{k}$ via binomial weight unimodality and Petrov's quantitative local limit theorem.

**Main declarations**

- `ProbabilityTheory.deltaLazyMatrix`, `ProbabilityTheory.deltaLazyMatrix_def`, `ProbabilityTheory.deltaLazyMatrix_apply`, `ProbabilityTheory.deltaLazyMatrix_sub_one`: $\delta$-lazy transition matrix $\delta I + (1 - \delta) Q$ and rate-$1$ generator scaling.
- `ProbabilityTheory.isStochasticMatrix_deltaLazyMatrix`, `ProbabilityTheory.isStationaryMeasure_deltaLazyMatrix`, `ProbabilityTheory.isStationaryMeasure_deltaLazyMatrix_iff`: row-stochasticity for $\delta \in [0, 1]$ and stationary-measure invariance for $\delta \ne 1$.
- `ProbabilityTheory.tvDistVec_vecMul_pow_succ_deltaLazyMatrix_le`: quantitative $O(k^{-1/2})$ one-step total-variation regularity bound for $k \ge 1$ and $\delta \in (0, 1)$.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Chen & Saloff-Coste 2013](https://doi.org/10.1239/jap/1389370092), *Comparison of Cutoffs Between Lazy Walks and Markovian Semigroups*; [Aldous & Diaconis 1987](https://doi.org/10.1016/0196-8858(87)90006-6), *Strong uniform times and finite random walks*


### Poisson Tail Bounds, Normal Limit, and Tauberian Compactness Bridge

`PaperLib.Probability.MixingCutoff.PoissonTauberian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/PoissonTauberian.lean) · 19 public theorems · 2 definitions · 929 lines

Poisson cumulative tail Chebyshev bounds, discrete total-variation sublevel-set representation, canonical piecewise-linear interpolation (`PaperLib.ProbabilityTheory.natLinInterp`) and interval clamping (`PaperLib.ProbabilityTheory.linInterpClamp`), Gaussian shift convolution injectivity on bounded continuous functions via moment generating functions, the standardized Poisson-to-Gaussian convergence-in-distribution limit, and Arzelà–Ascoli diagonal subsequence extraction on compact subsets of $\mathbb{R}$, all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.ProbabilityTheory.poissonMeasure_Iio_real_eq_sum`, `PaperLib.ProbabilityTheory.poissonMeasure_Iio_real_le_chebyshev`, `PaperLib.ProbabilityTheory.poissonMeasure_abs_sub_ge_le`: Poisson lower-tail and Chebyshev bounds.
- `PaperLib.ProbabilityTheory.tvDistVec_eq_sum_filter_le`, `PaperLib.ProbabilityTheory.integral_abs_le_add_indicator_nat`: total-variation sublevel-set sum identity and integral truncation bound on $\mathbb{N}$.
- `PaperLib.ProbabilityTheory.natLinInterp`, `PaperLib.ProbabilityTheory.natLinInterp_def`, `PaperLib.ProbabilityTheory.natLinInterp_of_nonpos`, `PaperLib.ProbabilityTheory.natLinInterp_natCast`, `PaperLib.ProbabilityTheory.abs_natLinInterp_le`, `PaperLib.ProbabilityTheory.lipschitzOnWith_natLinInterp_Icc`, `PaperLib.ProbabilityTheory.lipschitzWith_natLinInterp`: canonical piecewise-linear extension of discrete sequences `ℕ → ℝ`.
- `PaperLib.ProbabilityTheory.linInterpClamp`, `PaperLib.ProbabilityTheory.linInterpClamp_def`, `PaperLib.ProbabilityTheory.abs_linInterpClamp_le`, `PaperLib.ProbabilityTheory.linInterpClamp_eq_of_mem_Icc`, `PaperLib.ProbabilityTheory.lipschitzWith_linInterpClamp`: horizontally and vertically clamped piecewise-linear interpolation on `[a, b]` and `[-M, M]`.
- `PaperLib.ProbabilityTheory.gaussianPDFReal_shift_integral_eq_zero_implies_zero`, `PaperLib.ProbabilityTheory.tendstoInDistribution_poisson_standardize`, `PaperLib.ProbabilityTheory.exists_subseq_tendstoUniformlyOn_isCompact`, `PaperLib.ProbabilityTheory.exists_subseq_tendstoUniformlyOn_Icc`: Gaussian convolution injectivity, standardized Poisson central limit theorem, and compact-set / compact-interval diagonal subsequence extraction.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Chen & Saloff-Coste 2013](https://doi.org/10.1239/jap/1389370092), *Comparison of Cutoffs Between Lazy Walks and Markovian Semigroups*; [Chen & Saloff-Coste 2008](https://doi.org/10.1214/ejp.v13-474), *The Cutoff Phenomenon for Ergodic Markov Processes*


### Markov Chain Separation Distance, Gumbel Cutoff Profile, and Random Transposition Conjectures

`PaperLib.Probability.MixingCutoff.SeparationDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MixingCutoff/SeparationDistance.lean) · 65 public theorems · 10 definitions · 1,267 lines

Flags: 4 formalization caveats · states conjecture(s)

Reusable discrete-time and continuous-time finite-state Markov chain separation distance theory, the Gumbel cutoff profile, and the random transposition separation conjectures:

1. **Discrete-time separation distance (`Matrix.separationDistFrom`, `Matrix.maxSepDist`)**: totalization-guarded finite-state separation distance, uniform stationary identity $d_{\mathrm{sep}}(t) = 1 - |S| \min_{y \in S} P^t(o, y)$, bridge to `ProbabilityTheory.separationDiscrepancy`, Levin–Peres total-variation upper bound $d_{\mathrm{TV}}(P^t(x, \cdot), \pi) \le d_{\mathrm{sep}}(x, t)$, and antitonicity in $t$.
2. **Continuous-time separation distance (`Matrix.ctmcSeparationDistFrom`, `Matrix.ctmcMaxSepDist`)**: semigroup formulation via `NormedSpace.exp (t • Q)`, uniform stationary formula, continuous-time total-variation comparison, antitonicity on $\mathbb{R}$, and right-translation invariance for `ProbabilityTheory.groupActionGenerator` on a finite group.
3. **Gumbel cutoff profile and random transposition separation conjectures**: `ProbabilityTheory.gumbelCutoffProfile` ($c \mapsto 1 - e^{-e^{-c}}$) with continuity, strict antitonicity, and endpoint limits; `ProbabilityTheory.randomTranspositionMatrix`; the open conjectures `ProbabilityTheory.RandomTranspositionMinLikelihoodConjecture`, `ProbabilityTheory.RandomTranspositionSeparationConjecture`, and `ProbabilityTheory.RandomTranspositionContSeparationConjecture`; conditional reduction of worst-case separation distance to $n$-cycle likelihoods, discrete Aldous–Diaconis cut-off consequence, floor-time equivalence, and unconditional closed-form evaluations on $\mathfrak{S}_2$.

**Main declarations**

- `Matrix.separationDistFrom`, `Matrix.maxSepDist`, `Matrix.separationDistFrom_uniformDist`, `Matrix.tvDistVec_pow_le_separationDistFrom`, `Matrix.maxTvDist_le_maxSepDist`, `Matrix.separationDistFrom_antitone`, `Matrix.maxSepDist_antitone`, `Matrix.separationDistFrom_eq_separationDiscrepancy`.
- `Matrix.ctmcSeparationDistFrom`, `Matrix.ctmcMaxSepDist`, `Matrix.ctmcSeparationDistFrom_uniformDist`, `Matrix.ctmcMaxTvDist_le_ctmcMaxSepDist`, `Matrix.ctmcSeparationDistFrom_antitone`, `Matrix.ctmcMaxSepDist_antitone`, `ProbabilityTheory.ctmcMaxSepDist_groupActionGenerator_uniformDist`.
- `ProbabilityTheory.gumbelCutoffProfile`, `ProbabilityTheory.randomTranspositionMatrix`, `ProbabilityTheory.RandomTranspositionMinLikelihoodConjecture`, `ProbabilityTheory.RandomTranspositionSeparationConjecture`, `ProbabilityTheory.RandomTranspositionContSeparationConjecture`, `ProbabilityTheory.ctmcMaxSepDist_randomTransposition_of_minLikelihood`, `ProbabilityTheory.RandomTranspositionSeparationConjecture.hasCutoff`, `ProbabilityTheory.randomTranspositionContSeparationConjecture_iff_natFloor`, `ProbabilityTheory.minLikelihood_randomTranspositions_two`, `ProbabilityTheory.ctmcMaxSepDist_randomTranspositions_two`, `ProbabilityTheory.maxSepDist_randomTranspositions_two`.

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Teyssier 2026](https://doi.org/10.1214/26-ejp1541), *Every cutoff profile is possible*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*; [Teyssier 2020](https://doi.org/10.1214/20-aop1424), *Limit profile for random transpositions*; [Aldous & Diaconis 1987](https://doi.org/10.1016/0196-8858(87)90006-6), *Strong uniform times and finite random walks*


