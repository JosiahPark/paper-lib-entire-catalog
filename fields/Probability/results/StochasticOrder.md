# Stochastic Order

Area `PaperLib.Probability.StochasticOrder` of DeepMind's PaperLib: 10 modules, 261 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrayStochasticOrder` | 54 | Triangular-Array Stochastic Order Calculus and Asymptotic Rate Relations |
| `ConvexOrder/Dupire` | 35 | Breeden–Litzenberger Identities and Dupire's Local Volatility Formula |
| `ConvexOrder/Kellerer` | 39 | Kellerer Markov Realizations, Trajectory Martingales, and Scaling Peacocks |
| `DensityTwoCrossing` | 25 | Continuous One-Dimensional Two-Crossing and Log-Concave Ratio Criteria for Convex Order |
| `MeasurableMartingaleSelection` | 16 | Measurable Selection of Martingale Couplings and Martingale Markov Kernels |
| `StochasticDifferentialEquation/DossSussmann/Examples` | 6 | Doss–Sussmann Canonical Examples and Diffusion/Geometric Bridges |
| `StochasticDifferentialEquation/YamadaWatanabe` | 30 | Yamada–Watanabe Smooth Mollifiers and Pathwise Uniqueness |
| `UniformAsymptotic` | 35 | Uniform Stochastic Order Notation ($o_{\mathcal{R}}$ and $O_{\mathcal{R}}$): |
| `UniformAsymptoticAlgebra` | 15 | Uniform Stochastic Order: Products, Quotients, and Coordinatewise Characterizations |
| `UniformAsymptoticCriteria` | 6 | Uniform Stochastic Order: Moment Criteria and Gaussian Separation |

### Triangular-Array Stochastic Order Calculus and Asymptotic Rate Relations

`PaperLib.Probability.StochasticOrder.ArrayStochasticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/ArrayStochasticOrder.lean) · 54 public theorems · 9 definitions · 679 lines

Asymptotic order calculus in probability ($o_p$, $O_p$) and deterministic asymptotic rate relations ($\ll$, $\gg$, $\asymp$) for sequences and triangular arrays of seminormed-space-valued random variables, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsAsympNegligible`, `ProbabilityTheory.IsAsympDominant`, `ProbabilityTheory.IsAsympEquivRate`: rate relations $a_n \ll b_n$, $a_n \gg b_n$, and $a_n \asymp b_n$.
- `ProbabilityTheory.IsLittleOProbArray`, `ProbabilityTheory.IsBigOProbArray`, `ProbabilityTheory.IsLittleOInProb`, `ProbabilityTheory.IsBigOInProb`: $o_p(a_n)$ and $O_p(a_n)$ for triangular arrays and fixed-space sequences.
- `ProbabilityTheory.isLittleOInProb_one_iff_tendstoInMeasure`: equivalence of $o_p(1)$ with `MeasureTheory.TendstoInMeasure` to $0$.
- Calculus (`isBigOProbArray`, `add`, `neg`, `sub`, `const_smul`, `smul`, `mul`, `of_isAsympNegligible`, `of_isAsympEquivRate`) and moment criteria (`of_lintegral_le`, `of_integral_norm_le`, `of_integral_norm_tendsto_zero`, `of_integral_norm_sq_tendsto_zero`).
- `ProbabilityTheory.exists_isLittleOInProb_witness`, `ProbabilityTheory.exists_isBigOInProb_not_isLittleOInProb`: Rademacher witnesses.

**Literature-linked results**

- *theorem, close match* — Algebraic closure, Slutsky-type product and continuous-mapping rules, Markov/L^p bounds, and sequence-versus-array stochastic order calculus. (52 declarations; Mann & Wald 1943; Giné & Zinn 1990)

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*; [Giné & Zinn 1990](https://doi.org/10.1214/aop/1176990862), *Bootstrapping General Empirical Measures*


### Breeden–Litzenberger Identities and Dupire's Local Volatility Formula

`PaperLib.Probability.StochasticOrder.ConvexOrder.Dupire` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/ConvexOrder/Dupire.lean) · 35 public theorems · 4 definitions · 623 lines

Flags: 1 formalization caveat

This module develops European call-price surfaces for peacocks and Lebesgue marginal densities on `ℝ`, the Breeden–Litzenberger strike-derivative formulas, and Dupire's forward partial differential equation and local volatility formula (under standard Lean axioms):

1. Peacock call-price surfaces (`PaperLib.ProbabilityTheory.peacockCallPrice`), strike convexity, strike antitonicity, maturity monotonicity along `ProbabilityTheory.IsPeacock`, and the Radon–Nikodym bridge from `MeasureTheory.Measure.withDensity` call prices to Lebesgue density call prices (`PaperLib.ProbabilityTheory.densityCallPrice`).
2. First and second Breeden–Litzenberger strike-derivative identities for Lebesgue integrable densities with finite first absolute moment, recovering the complementary tail integral `-∫ x in Ioi K, f x` and, at continuity points of `f`, the density value `f K`.
3. Dupire's squared local volatility quotient (`PaperLib.ProbabilityTheory.dupireLocalVolSq`) and regularity-guarded forward partial differential equation predicate (`PaperLib.ProbabilityTheory.SatisfiesDupireForwardPDE`), proving domain monotonicity, forward PDE satisfaction under non-vanishing strike curvature, uniqueness of the volatility surface, nonnegativity along peacocks, and the Lebesgue density representation.
4. Smooth quadratic positive witnesses and zero-curvature / non-differentiable negative witnesses on `Set.univ`.

**Main definitions**

- `PaperLib.ProbabilityTheory.peacockCallPrice`, `PaperLib.ProbabilityTheory.densityCallPrice`: European call-price surface `C_μ(t, K)` of a family of Borel measures on `ℝ` and Lebesgue density call-price transform `C_f(K)`.
- `PaperLib.ProbabilityTheory.dupireLocalVolSq`, `PaperLib.ProbabilityTheory.SatisfiesDupireForwardPDE`: Dupire's squared local volatility quotient and regularity-guarded forward PDE predicate.

**Main results**

- `PaperLib.ProbabilityTheory.IsPeacock.monotone_peacockCallPrice`, `PaperLib.ProbabilityTheory.convexOn_peacockCallPrice_strike`, `PaperLib.ProbabilityTheory.antitone_peacockCallPrice_strike`: maturity monotonicity, strike convexity, and strike antitonicity of peacock call-price surfaces.
- `PaperLib.ProbabilityTheory.callPriceMeasure_withDensity_eq_densityCallPrice`, `PaperLib.ProbabilityTheory.peacockCallPrice_withDensity_eq_densityCallPrice`: Radon–Nikodym bridge between `MeasureTheory.Measure.withDensity` call prices and `PaperLib.ProbabilityTheory.densityCallPrice`.
- `PaperLib.ProbabilityTheory.hasDerivAt_densityCallPrice`, `PaperLib.ProbabilityTheory.deriv_densityCallPrice_eq`, `PaperLib.ProbabilityTheory.hasDerivAt_deriv_densityCallPrice`, `PaperLib.ProbabilityTheory.deriv_deriv_densityCallPrice_eq`: first and second Breeden–Litzenberger strike-derivative identities.
- `PaperLib.ProbabilityTheory.satisfiesDupireForwardPDE_dupireLocalVolSq`, `PaperLib.ProbabilityTheory.eq_dupireLocalVolSq_of_satisfiesDupireForwardPDE`, `PaperLib.ProbabilityTheory.dupireLocalVolSq_nonneg_of_isPeacock`, `PaperLib.ProbabilityTheory.satisfiesDupireForwardPDE_densityCallPrice`, `PaperLib.ProbabilityTheory.dupireLocalVolSq_densityCallPrice_eq`, `PaperLib.ProbabilityTheory.dupireLocalVolSq_peacockCallPrice_withDensity_eq`: Dupire forward PDE equivalence, uniqueness, peacock nonnegativity, and Lebesgue density formula.

**Literature-linked results**

- *theorem, close match* — Maturity monotonicity and strike convexity of peacock call prices, Breeden–Litzenberger first- and second-derivative density identities, and Dupire's local volatility formula. (35 declarations; Gyöngy 1986; Crépey 2003; Källblad, Tan & Touzi 2017)

**Sources**: [Hirsch, Profeta, Roynette & Yor 2011](https://doi.org/10.1007/978-88-470-1908-9), *Peacocks and Associated Martingales, with Explicit Constructions*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Gyöngy 1986](https://doi.org/10.1007/bf00699039), *Mimicking the one-dimensional marginal distributions of processes having an Itô differential*; [Crépey 2003](https://doi.org/10.1137/s0036141001400202), *Calibration of the Local Volatility in a Generalized Black–Scholes Model Using Tikhonov Regularization*; [Källblad, Tan & Touzi 2017](https://doi.org/10.1214/16-aap1191), *Optimal Skorokhod embedding given full marginals and Azéma–Yor peacocks*


### Kellerer Markov Realizations, Trajectory Martingales, and Scaling Peacocks

`PaperLib.Probability.StochasticOrder.ConvexOrder.Kellerer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/ConvexOrder/Kellerer.lean) · 39 public theorems · 6 definitions · 649 lines

Flags: 2 formalization caveats

This module develops Kellerer Markov realizations of peacocks, discrete-time Ionescu–Tulcea trajectory martingales generated by one-step dilation kernels, and the spatial-scaling and time-inversion peacock constructions of Hirsch, Profeta, Roynette, and Yor on real normed and Banach spaces:

1. Martingale necessity (`PaperLib.ProbabilityTheory.isPeacock_map_of_martingale`): on a Borel real Banach space `E`, the marginal laws `t ↦ P.map (X t)` of any filtration martingale `X` on a probability space form a peacock via Banach-valued conditional Jensen contraction.
2. Kellerer Markov realizations (`PaperLib.ProbabilityTheory.IsKellererRealization`) pairing a martingale transition family `P : T → T → Kernel E E` with a peacock `μ : T → Measure E` via `P s t ∘ₘ μ s = μ t` (`s ≤ t`), with monotone time-change pullback, synthesis from an initial law `μ₀` at a bottom time `t₀`, constant Dirac realizations, and witnesses on `ℝ`.
3. History-lifted Markov kernels (`PaperLib.ProbabilityTheory.markovHistoryKernel`) and Ionescu–Tulcea trajectory measures (`PaperLib.ProbabilityTheory.kellererTrajectoryMeasure`) on `ℕ → E`, establishing prefix disintegration, regular conditional distributions, marginal identification with `ProbabilityTheory.multiStepTransitionKernel`, the coordinate martingale property under `MeasureTheory.Filtration.piLE`, and induced Kellerer realizations.
4. Spatial scaling pushforwards (`PaperLib.ProbabilityTheory.scaledMeasure`), time-inverted scale factors (`PaperLib.ProbabilityTheory.timeInvertedScale`), and time-inverted measure families (`PaperLib.ProbabilityTheory.timeInvertedPeacock`), proving convex-order monotonicity of centered laws across `0 ≤ a ≤ b` and the Hirsch–Profeta–Roynette–Yor scaling and time-inversion peacock theorems with concrete witnesses on `ℝ`.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsKellererRealization`: Kellerer Markov realization of a peacock by a martingale transition family.
- `PaperLib.ProbabilityTheory.markovHistoryKernel`, `PaperLib.ProbabilityTheory.kellererTrajectoryMeasure`: history-lifted one-step Markov kernels and canonical Ionescu–Tulcea trajectory measures on `ℕ → E`.
- `PaperLib.ProbabilityTheory.scaledMeasure`, `PaperLib.ProbabilityTheory.timeInvertedScale`, `PaperLib.ProbabilityTheory.timeInvertedPeacock`: spatial scaling pushforwards and time-inverted scale/measure families.

**Main results**

- `PaperLib.ProbabilityTheory.isPeacock_map_of_martingale`: marginal laws of a Banach-valued martingale on a probability space form a peacock.
- `PaperLib.ProbabilityTheory.IsKellererRealization.comp_monotone`, `PaperLib.ProbabilityTheory.isPeacock_comp_of_isMartingaleTransitionFamily`, `PaperLib.ProbabilityTheory.isKellererRealization_of_isMartingaleTransitionFamily`, `PaperLib.ProbabilityTheory.isKellererRealization_const_id_dirac`: time-change pullback, transition-family synthesis, and constant Dirac realizations.
- `PaperLib.ProbabilityTheory.condDistrib_kellererTrajectoryMeasure`, `PaperLib.ProbabilityTheory.map_eval_kellererTrajectoryMeasure`, `PaperLib.ProbabilityTheory.martingale_eval_kellererTrajectoryMeasure`, `PaperLib.ProbabilityTheory.isPeacock_map_eval_kellererTrajectoryMeasure`, `PaperLib.ProbabilityTheory.isKellererRealization_kellererTrajectoryMeasure`: discrete-time trajectory measures, coordinate martingales, and induced Kellerer realizations.
- `PaperLib.ProbabilityTheory.convexOrder_scaledMeasure_of_le`, `PaperLib.ProbabilityTheory.isPeacock_scaledMeasure`, `PaperLib.ProbabilityTheory.isPeacock_timeInvertedPeacock`: Hirsch–Profeta–Roynette–Yor spatial scaling and time-inversion peacock theorems.

**Literature-linked results**

- *theorem, close match* — Martingale marginal necessity via conditional Jensen inequality, discrete-time Markov martingale realization of peacocks, and scaling/time-inversion peacock criteria. (41 declarations; Kellerer 1972; Strassen 1965; Källblad, Tan & Touzi 2017)

**Sources**: [Hirsch, Profeta, Roynette & Yor 2011](https://doi.org/10.1007/978-88-470-1908-9), *Peacocks and Associated Martingales, with Explicit Constructions*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Kellerer 1972](https://doi.org/10.1007/bf01432281), *Markov-Komposition und eine Anwendung auf Martingale*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Källblad, Tan & Touzi 2017](https://doi.org/10.1214/16-aap1191), *Optimal Skorokhod embedding given full marginals and Azéma–Yor peacocks*


### Continuous One-Dimensional Two-Crossing and Log-Concave Ratio Criteria for Convex Order

`PaperLib.Probability.StochasticOrder.DensityTwoCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/DensityTwoCrossing.lean) · 25 public theorems · 5 definitions · 1,446 lines

This module develops continuous one-dimensional two-crossing and ratio criteria for convex stochastic orders on Borel probability measures given by Lebesgue densities `f, g : ℝ → ℝ`, complementing `PaperLib.Probability.ConvexOrder.DiscreteTwoCrossing`:

1. **Density-measure convex-order bridge**: probability measure, first-moment integrability, and stop-loss call-price formula `callPriceMeasure μ t = ∫ x in Set.Ioi t, (x - t) * f x` for `μ = volume.withDensity (ENNReal.ofReal ∘ f)`.
2. **General `(+, -, +)` two-crossing criterion**: for integrable `f, g : ℝ → ℝ` with equal total integrals, integrable first moments, equal means, and `a ≤ b` such that `f ≤ g` on `(-∞, a)`, `g ≤ f` on `(a, b)`, and `f ≤ g` on `(b, ∞)`, we have `0 ≤ ∫ x in Set.Ioi t, (x - t) * (g x - f x)` for all `t : ℝ`, yielding `IsCallConvexOrder`, `ConvexOrder`, and `IsConvexOrderLe` for nonnegative probability densities.
3. **Symmetric half-line `(+, -, +)` two-crossing criterion**: for even nonnegative probability densities `f, g` with equal half-line first moments `∫ x in Set.Ioi 0, x * f x = ∫ x in Set.Ioi 0, x * g x` and `(+, -, +)` sign pattern on `(0, a)`, `(a, b)`, `(b, ∞)` with `0 ≤ a ≤ b`, we deduce stop-loss dominance on `[0, ∞)` by half-line affine minorants and extend to `(-∞, 0)` by reflection symmetry, concluding `IsCallConvexOrder`, `ConvexOrder`, and `IsConvexOrderLe`.
4. **Ratio two-crossing extraction lemmas**: extracting `(+, -, +)` crossing points on `(0, ∞)` from (a) a monotone truncated likelihood ratio `f / g` on `[0, b)` with `f = 0` on `[b, ∞)`, (b) a positive derivative of `log (f / g)` on `(0, b)`, (c) a unimodal interior-maximum ratio increasing on `[0, c]` and decreasing on `[c, b]`, and (d) a logarithmically concave likelihood ratio (`Convex.LogConcaveOn`) on `[0, b)` or `[0, ∞)`.
5. **Non-vacuity and strictness witnesses**: concrete symmetric two-crossing step-density, continuous monotone-ratio, and unimodal-ratio witnesses establishing strictness and non-reversibility.

**Main declarations**

- `ProbabilityTheory.isProbabilityMeasure_volume_withDensity_ofReal`, `ProbabilityTheory.integrable_id_withDensity_ofReal`, `ProbabilityTheory.integral_id_withDensity_ofReal`, `ProbabilityTheory.callPriceMeasure_withDensity_ofReal`: Lebesgue-density bridge for probability measures, first moments, and stop-loss transforms.
- `ProbabilityTheory.setIntegral_Ioi_sub_mul_sub_nonneg_of_two_crossing`, `ProbabilityTheory.callPriceMeasure_withDensity_le_of_two_crossing`, `ProbabilityTheory.isCallConvexOrder_withDensity_of_two_crossing`, `ProbabilityTheory.convexOrder_withDensity_of_two_crossing`, `ProbabilityTheory.isConvexOrderLe_withDensity_of_two_crossing`: general `(+, -, +)` two-crossing convex-order criteria.
- `ProbabilityTheory.setIntegral_Ioi_sub_mul_sub_nonneg_of_even_two_crossing`, `ProbabilityTheory.callPriceMeasure_withDensity_le_of_even_two_crossing`, `ProbabilityTheory.isCallConvexOrder_withDensity_of_even_two_crossing`, `ProbabilityTheory.convexOrder_withDensity_of_even_two_crossing`, `ProbabilityTheory.isConvexOrderLe_withDensity_of_even_two_crossing`: symmetric half-line `(+, -, +)` two-crossing convex-order criteria.
- `ProbabilityTheory.exists_two_crossing_of_monotoneOn_ratio`, `ProbabilityTheory.exists_two_crossing_of_monotoneOn_ratio_of_integral_eq`, `ProbabilityTheory.exists_two_crossing_of_deriv_log_ratio_pos`, `ProbabilityTheory.exists_two_crossing_of_unimodal_ratio`, `ProbabilityTheory.exists_two_crossing_of_logConcaveOn_ratio_trunc`, `ProbabilityTheory.exists_two_crossing_of_logConcaveOn_ratio`, `ProbabilityTheory.convexOrder_withDensity_of_even_monotoneOn_ratio`, `ProbabilityTheory.convexOrder_withDensity_of_even_logConcaveOn_ratio`: ratio two-crossing extraction and convex-order corollaries.
- `ProbabilityTheory.exists_ne_convexOrder_withDensity_even_step`, `ProbabilityTheory.exists_ne_convexOrder_withDensity_monotone_ratio`, `ProbabilityTheory.exists_two_crossing_unimodal_ratio_witness`: concrete non-vacuity and non-reversibility witnesses.

**Literature-linked results**

- *theorem, exact match* — Stop-loss call-price representation for Lebesgue densities, (+, -, +) two-crossing sufficiency for convex order, and symmetric/log-concave density ratio criteria. (25 declarations; Karlin & Novikoff 1963; Whitt 1985)

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Hirsch, Profeta, Roynette & Yor 2011](https://doi.org/10.1007/978-88-470-1908-9), *Peacocks and Associated Martingales, with Explicit Constructions*; [Karlin & Novikoff 1963](https://doi.org/10.2140/pjm.1963.13.1251), *Generalized convex inequalities*; [Whitt 1985](https://doi.org/10.1017/s0021900200029375), *Uniform conditional variability ordering of probability distributions*


### Measurable Selection of Martingale Couplings and Martingale Markov Kernels

`PaperLib.Probability.StochasticOrder.MeasurableMartingaleSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/MeasurableMartingaleSelection.lean) · 16 public theorems · 8 definitions · 1,324 lines

This module develops measurable selection of one-step martingale couplings on finite-dimensional real inner product spaces (building on `PaperLib.Probability.ConvexOrder.MultidimStrassen` and `PaperLib.MeasureTheory.OptimalTransport.MeasurablePlanSelection`, following Leskelä–Vihola 2017):

1. **Fiber compactness and Effros measurability**: for any measurable marginal family $\omega \mapsto (\mu_\omega, \nu_\omega) \in \mathcal{P}(E) \times \mathcal{P}(E)$ with finite first moments, the martingale coupling fiber $M(\omega) = \{\pi \in \mathcal{P}(E \times E) \mid \mathrm{IsMartingaleCouplingMeasure}(\pi, \mu_\omega, \nu_\omega)\}$ is compact and Effros-measurable in $\omega$. The proof tests against a countable dense family of bounded continuous compactly supported tent functions paired with an orthonormal basis, uses uniform tail-retraction approximation together with upper hemicontinuity of the coupling correspondence, and recovers full cylinder set-integral equality via the $\pi$-$\lambda$ theorem.
2. **Measurable martingale coupling selection**: whenever $\mu_\omega \preceq_{\mathrm{cx}} \nu_\omega$ for every $\omega \in \Omega$, multidimensional Strassen's theorem makes $M(\omega)$ nonempty, and Kuratowski–Ryll-Nardzewski selection produces a Borel measurable map $\pi : \Omega \to \mathcal{P}(E \times E)$ and a Markov kernel `ProbabilityTheory.martingaleCouplingKernel` realizing a martingale coupling between $\kappa_1(\omega)$ and $\kappa_2(\omega)$ for every $\omega \in \Omega$.
3. **Non-vacuity and sharpness witnesses**: an explicit symmetric two-point Markov kernel family on $[0, 1]$ into $\mathbb{R}^2$ admitting a nontrivial martingale coupling kernel, together with a negative witness when convex order fails at a parameter value.

**Main declarations**

- `ProbabilityTheory.isCompact_setOfPred_isMartingaleCouplingMeasure`, `ProbabilityTheory.isClosed_setOfPred_isMartingaleCouplingMeasure`, `ProbabilityTheory.isEffrosMeasurable_setOfPred_isMartingaleCouplingMeasure`: compactness, closedness, and Effros measurability of the set-valued martingale coupling correspondence.
- `ProbabilityTheory.exists_measurable_isMartingaleCouplingMeasure`, `ProbabilityTheory.exists_measurable_isMartingaleCouplingMeasure_pair`, `ProbabilityTheory.measurableMartingaleCoupling`, `ProbabilityTheory.measurableMartingaleCoupling_def`, `ProbabilityTheory.measurableMartingaleCoupling_measurable`, `ProbabilityTheory.measurableMartingaleCoupling_isMartingaleCouplingMeasure`: measurable selection of martingale couplings as maps into `ProbabilityMeasure (E × E)`.
- `ProbabilityTheory.exists_martingaleCouplingKernel`, `ProbabilityTheory.martingaleCouplingKernel`, `ProbabilityTheory.martingaleCouplingKernel_def`, `ProbabilityTheory.martingaleCouplingKernel_apply`, `ProbabilityTheory.isMarkovKernel_martingaleCouplingKernel`, `ProbabilityTheory.martingaleCouplingKernel_isMartingaleCouplingMeasure`, `ProbabilityTheory.martingaleCouplingKernel_fst`, `ProbabilityTheory.martingaleCouplingKernel_snd`: measurable martingale coupling Markov kernel for two Markov kernels in pointwise convex order.
- `ProbabilityTheory.exists_ne_martingaleCouplingKernel_Icc`, `ProbabilityTheory.exists_not_exists_martingaleCouplingKernel_Icc`: non-vacuity and sharpness witnesses over `[0, 1]`.

**Literature-linked results**

- *theorem, close match* — Compactness and Effros measurability of the martingale-coupling fiber and measurable selection of martingale couplings and Markov kernels. (17 declarations; Strassen 1965; Beiglböck & Juillet 2016; Nutz & Stebegg 2018)

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Beiglböck & Juillet 2016](https://doi.org/10.1214/14-aop966), *On a problem of optimal transport under marginal martingale constraints*; [Nutz & Stebegg 2018](https://doi.org/10.1214/17-aop1249), *Canonical supermartingale couplings*


### Doss–Sussmann Canonical Examples and Diffusion/Geometric Bridges

`PaperLib.Probability.StochasticOrder.StochasticDifferentialEquation.DossSussmann.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/StochasticDifferentialEquation/DossSussmann/Examples.lean) · 6 public theorems · 1 definitions · 185 lines

Formalizes the Itô-form Doss–Sussmann reduced equation (`PaperLib.ProbabilityTheory.SolvesItoDossSussmannReduced`), the equivalence between constant unit-dispersion Doss–Sussmann flows and pathwise additive-noise equations (`PaperLib.Probability.Diffusion.AdditiveNoise`), the linear-volatility Stratonovich drift reduction (`PaperLib.Probability.Diffusion.Generator`), and the sample-path bridge to geometric Brownian motion (`TauCeti.Probability.geometricBrownianMotion`) when the driving path starts at zero.

**Main definitions**

- `PaperLib.ProbabilityTheory.SolvesItoDossSussmannReduced`: Itô-form Doss–Sussmann reduced integral equation formed via `itoToStratonovichDrift`.

**Main results**

- `PaperLib.ProbabilityTheory.solvesItoDossSussmannReduced_iff`: definitional characterization of `SolvesItoDossSussmannReduced`.
- `PaperLib.ProbabilityTheory.solvesDossSussmannReduced_constDispersionFlow_one_iff`: equivalence between constant unit-dispersion reduced solutions and pathwise additive-noise SDE solutions for continuous driving paths.
- `PaperLib.ProbabilityTheory.itoToStratonovichDrift_linear`, `PaperLib.ProbabilityTheory.dossSussmannReducedField_linDispersionFlow`, `PaperLib.ProbabilityTheory.solvesItoDossSussmannReduced_linDispersionFlow_iff`: linear Stratonovich drift identity, autonomous linear reduced field, and closed-form exponential solution.
- `PaperLib.ProbabilityTheory.dossSussmannReconstruct_linDispersionFlow_eq_geometricBrownianMotion`: sample-path reconstruction identity with `TauCeti.Probability.geometricBrownianMotion` when `W 0 ω₀ = 0`.

**Literature-linked results**

- *theorem, close match* — Additive-noise equivalence under unit dispersion, linear-volatility Stratonovich drift reduction, and exact Doss–Sussmann reconstruction of geometric Brownian motion. (6 declarations; Sussmann 1978)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Sussmann 1978](https://doi.org/10.1214/aop/1176995608), *On the Gap Between Deterministic and Stochastic Ordinary Differential Equations*


### Yamada–Watanabe Smooth Mollifiers and Pathwise Uniqueness

`PaperLib.Probability.StochasticOrder.StochasticDifferentialEquation.YamadaWatanabe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/StochasticDifferentialEquation/YamadaWatanabe.lean) · 30 public theorems · 7 definitions · 1,120 lines

Formalizes explicit nested Yamada–Watanabe cutoffs, $C^2(\mathbb{R})$ even absolute-value mollifiers with localized quadratic-variation bounds, the Yamada–Watanabe $L^1$ expectation smoothing estimate, and simultaneous pathwise uniqueness (`ProbabilityTheory.Indistinguishable` and probability-one global trajectory agreement) for one-dimensional Itô diffusions.

**Main definitions**

- `PaperLib.ProbabilityTheory.yamadaWatanabeCutoff`: nested cutoff sequence $(a_n)_{n \in \mathbb{N}}$ in $(0, 1]$ anchored at $a_0 = 1$ with $\int_{a_n}^{a_{n-1}} \rho(u)^{-2}\,\mathrm{d}u = n$.
- `PaperLib.ProbabilityTheory.yamadaWatanabeMollifier`: explicit $C^2(\mathbb{R})$ even approximation $\psi_n$ of $|\cdot|$.
- `PaperLib.ProbabilityTheory.SatisfiesSmoothItoExpectation`: smooth-test-function Itô expectation identity for the difference of two diffusion solutions.

**Main results**

- `PaperLib.ProbabilityTheory.yamadaWatanabeCutoff_zero`, `PaperLib.ProbabilityTheory.yamadaWatanabeCutoff_pos`, `PaperLib.ProbabilityTheory.yamadaWatanabeCutoff_succ_lt`, `PaperLib.ProbabilityTheory.strictAnti_yamadaWatanabeCutoff`, `PaperLib.ProbabilityTheory.yamadaWatanabeCutoff_le_one`, `PaperLib.ProbabilityTheory.integral_yamadaWatanabeCutoff`, `PaperLib.ProbabilityTheory.tendsto_yamadaWatanabeCutoff`: positivity, strict decay to $0$, and normalization of the nested cutoffs.
- `PaperLib.ProbabilityTheory.contDiff_yamadaWatanabeMollifier`, `PaperLib.ProbabilityTheory.yamadaWatanabeMollifier_zero`, `PaperLib.ProbabilityTheory.yamadaWatanabeMollifier_neg`, `PaperLib.ProbabilityTheory.yamadaWatanabeMollifier_nonneg`, `PaperLib.ProbabilityTheory.abs_sub_le_yamadaWatanabeMollifier`, `PaperLib.ProbabilityTheory.yamadaWatanabeMollifier_le_abs`, `PaperLib.ProbabilityTheory.abs_deriv_yamadaWatanabeMollifier_le_one`, `PaperLib.ProbabilityTheory.exists_abs_deriv_deriv_yamadaWatanabeMollifier_le`, `PaperLib.ProbabilityTheory.deriv_yamadaWatanabeMollifier_eq_zero_of_abs_le`, `PaperLib.ProbabilityTheory.deriv_yamadaWatanabeMollifier_eq_sign_of_le_abs`, `PaperLib.ProbabilityTheory.deriv_deriv_yamadaWatanabeMollifier_nonneg`, `PaperLib.ProbabilityTheory.deriv_deriv_yamadaWatanabeMollifier_eq_zero_of_notMem_Ioo`, `PaperLib.ProbabilityTheory.deriv_deriv_yamadaWatanabeMollifier_le`, `PaperLib.ProbabilityTheory.quadratic_bound_yamadaWatanabeMollifier`: $C^2$ regularity, approximation bounds, derivative localization, and global quadratic-variation bound.
- `PaperLib.ProbabilityTheory.satisfiesSmoothItoExpectation_iff`, `PaperLib.ProbabilityTheory.SatisfiesSmoothItoExpectation.symm`, `PaperLib.ProbabilityTheory.integral_abs_sub_le_yamadaWatanabe`, `PaperLib.ProbabilityTheory.integral_abs_sub_le_integral_isOsgoodModulus_of_yamadaWatanabe`, `PaperLib.ProbabilityTheory.integral_abs_sub_eq_zero_of_yamadaWatanabe`, `PaperLib.ProbabilityTheory.indistinguishable_of_yamadaWatanabe`, `PaperLib.ProbabilityTheory.measure_forall_eq_one_of_yamadaWatanabe`, `PaperLib.ProbabilityTheory.satisfiesSmoothItoExpectation_self`: Yamada–Watanabe $L^1$ estimate and pathwise uniqueness.

**Sources**: [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Uniform Stochastic Order Notation ($o_{\mathcal{R}}$ and $O_{\mathcal{R}}$):

`PaperLib.Probability.StochasticOrder.UniformAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/UniformAsymptotic.lean) · 35 public theorems · 2 definitions · 632 lines

**Main declarations**

- `ProbabilityTheory.IsUniformStochasticLittleO`, `ProbabilityTheory.isUniformStochasticLittleO_def`, `ProbabilityTheory.isUniformStochasticLittleO_iff`
- `ProbabilityTheory.IsUniformStochasticBigO`, `ProbabilityTheory.isUniformStochasticBigO_def`, `ProbabilityTheory.isUniformStochasticBigO_iff`, `ProbabilityTheory.isUniformStochasticBigO_iff_lt`, `ProbabilityTheory.isUniformStochasticBigO_iff_forall_toReal`, `ProbabilityTheory.isUniformStochasticLittleO_atTop_iff_toReal_div`, `ProbabilityTheory.isUniformStochasticBigO_atTop_iff_toReal_div`
- `ProbabilityTheory.IsUniformStochasticLittleO.of_norm_le_mul`, `ProbabilityTheory.IsUniformStochasticBigO.of_norm_le_mul`, `ProbabilityTheory.IsUniformStochasticLittleO.isOuterLittleO`, `ProbabilityTheory.IsUniformStochasticBigO.isOuterBigO`, `ProbabilityTheory.IsUniformStochasticLittleO.isUniformStochasticBigO`, `ProbabilityTheory.IsUniformStochasticLittleO.mono_set`, `ProbabilityTheory.IsUniformStochasticBigO.mono_set`, `ProbabilityTheory.IsUniformStochasticLittleO.mono_filter`, `ProbabilityTheory.IsUniformStochasticBigO.mono_filter`, `ProbabilityTheory.isUniformStochasticLittleO_empty`, `ProbabilityTheory.isUniformStochasticBigO_empty`, `ProbabilityTheory.IsUniformStochasticLittleO.mono_rate`, `ProbabilityTheory.IsUniformStochasticBigO.mono_rate`
- `ProbabilityTheory.isUniformStochasticLittleO_of_norm_le`, `ProbabilityTheory.isUniformStochasticLittleO_of_deterministic`, `ProbabilityTheory.isUniformStochasticBigO_of_norm_le`, `ProbabilityTheory.isUniformStochasticBigO_of_deterministic`
- `ProbabilityTheory.IsUniformStochasticLittleO.add`, `ProbabilityTheory.IsUniformStochasticLittleO.neg`, `ProbabilityTheory.IsUniformStochasticLittleO.sub`, `ProbabilityTheory.IsUniformStochasticLittleO.const_smul`, `ProbabilityTheory.IsUniformStochasticLittleO.smul_fun`, `ProbabilityTheory.IsUniformStochasticBigO.add`, `ProbabilityTheory.IsUniformStochasticBigO.neg`, `ProbabilityTheory.IsUniformStochasticBigO.sub`, `ProbabilityTheory.IsUniformStochasticBigO.const_smul`, `ProbabilityTheory.IsUniformStochasticBigO.smul_fun`

**Literature-linked results**

- *theorem, close match* — Equivalent threshold characterizations, monotonicity in parameter families, linear-space closure, and uniform Markov/L^p stochastic order bounds. (35 declarations; Mann & Wald 1943; Giné & Zinn 1990)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Mann & Wald 1943](https://doi.org/10.1214/aoms/1177731415), *On Stochastic Limit and Order Relationships*; [Giné & Zinn 1990](https://doi.org/10.1214/aop/1176990862), *Bootstrapping General Empirical Measures*


### Uniform Stochastic Order: Products, Quotients, and Coordinatewise Characterizations

`PaperLib.Probability.StochasticOrder.UniformAsymptoticAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/UniformAsymptoticAlgebra.lean) · 15 public theorems · 0 definitions · 451 lines

This module extends `PaperLib.Probability.StochasticOrder.UniformAsymptotic` with multiplicative, reciprocal/quotient, finite-product, and `EuclideanSpace` characterizations of the uniform outer stochastic orders `ProbabilityTheory.IsUniformStochasticLittleO` ($o_{\mathcal{R}}$) and `ProbabilityTheory.IsUniformStochasticBigO` ($O_{\mathcal{R}}$), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Scalar-vector and real product rules**: closure of $o_{\mathcal{R}}$ and $O_{\mathcal{R}}$ under scalar multiplication and real multiplication ($o \cdot O = o$, $O \cdot o = o$, $O \cdot O = O$, and $o \cdot o = o$).
2. **Reciprocal stability under $1 + o_{\mathcal{R}}(1)$**: if $Y - 1 = o_{\mathcal{R}}(1)$, then $Y^{-1} = O_{\mathcal{R}}(1)$ and $Y^{-1} - 1 = o_{\mathcal{R}}(1)$, yielding quotient stability under dividing $O_{\mathcal{R}}(a)$ or $o_{\mathcal{R}}(a)$ by $Y$.
3. **Finite-product and `EuclideanSpace` characterizations**: equivalence of $o_{\mathcal{R}}(a)$ and $O_{\mathcal{R}}(a)$ on finite products `∀ k : κ, E k` and `EuclideanSpace ℝ κ` with coordinatewise bounds.

**Main results**

- `PaperLib.ProbabilityTheory.IsUniformStochasticLittleO.smul_isUniformStochasticBigO`, `PaperLib.ProbabilityTheory.IsUniformStochasticBigO.smul_isUniformStochasticLittleO`, `PaperLib.ProbabilityTheory.IsUniformStochasticBigO.smul`: scalar-vector product rules.
- `PaperLib.ProbabilityTheory.IsUniformStochasticLittleO.mul_isUniformStochasticBigO`, `PaperLib.ProbabilityTheory.IsUniformStochasticBigO.mul_isUniformStochasticLittleO`, `PaperLib.ProbabilityTheory.IsUniformStochasticBigO.mul`, `PaperLib.ProbabilityTheory.IsUniformStochasticLittleO.mul`: real-valued product rules.
- `PaperLib.ProbabilityTheory.isUniformStochasticBigO_inv_of_sub_one_littleO`, `PaperLib.ProbabilityTheory.isUniformStochasticLittleO_inv_sub_one_of_sub_one_littleO`, `PaperLib.ProbabilityTheory.IsUniformStochasticBigO.div_one_add_littleO`, `PaperLib.ProbabilityTheory.IsUniformStochasticLittleO.div_one_add_littleO`: reciprocal stability and quotient rules under $1 + o_{\mathcal{R}}(1)$.
- `PaperLib.ProbabilityTheory.isUniformStochasticLittleO_pi_iff`, `PaperLib.ProbabilityTheory.isUniformStochasticBigO_pi_iff`, `PaperLib.ProbabilityTheory.isUniformStochasticLittleO_euclideanSpace_iff`, `PaperLib.ProbabilityTheory.isUniformStochasticBigO_euclideanSpace_iff`: coordinatewise characterizations on finite products and `EuclideanSpace ℝ κ`.

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Uniform Stochastic Order: Moment Criteria and Gaussian Separation

`PaperLib.Probability.StochasticOrder.UniformAsymptoticCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticOrder/UniformAsymptoticCriteria.lean) · 6 public theorems · 1 definitions · 553 lines

This module establishes uniform $L^p$ Markov and $L^2$ Chebyshev moment criteria for `ProbabilityTheory.IsUniformStochasticLittleO` and `ProbabilityTheory.IsUniformStochasticBigO`, together with concrete `ProbabilityTheory.gaussianReal` separation examples over $\mathcal{R} = [1, 2]$ separating pointwise stochastic little-oh, uniform stochastic big-oh, and uniform stochastic little-oh. All results are proved unconditionally under standard Lean axioms:

1. **Uniform moment criteria**: general $L^p$ ($p > 0$) Lebesgue-integral Markov criteria and Bochner $L^2$ Chebyshev criteria (reusing `TauCeti.meas_ge_le_integral_norm_sq_div_sq`) for both $o_{\mathcal{R}}(a)$ and $O_{\mathcal{R}}(a)$.
2. **Gaussian separation**: concrete centered Gaussian families over $\mathcal{R} = [1, 2]$ demonstrating uniform $o_{\mathcal{R}}(1)$, uniform $O_{\mathcal{R}}(1)$ failing $o_{\mathcal{R}}(1)$, pointwise $o_{P_r}(1)$ plus uniform $O_{\mathcal{R}}(1)$ failing uniform $o_{\mathcal{R}}(1)$, and failure of $O_{\mathcal{R}}(1)$.

**Main results**

- `PaperLib.ProbabilityTheory.isUniformStochasticLittleO_of_tendsto_lintegral_rpow`, `PaperLib.ProbabilityTheory.isUniformStochasticBigO_of_bounded_lintegral_rpow`, `PaperLib.ProbabilityTheory.isUniformStochasticLittleO_of_tendsto_integral_sq`, `PaperLib.ProbabilityTheory.isUniformStochasticLittleO_of_integral_sq_le`, `PaperLib.ProbabilityTheory.isUniformStochasticBigO_of_bounded_integral_sq`: uniform $L^p$ Markov and $L^2$ Chebyshev criteria for uniform stochastic orders.
- `PaperLib.ProbabilityTheory.uniformStochastic_gaussian_separation`: centered Gaussian separation examples over $\mathcal{R} = [1, 2]$ distinguishing pointwise $o_P(1)$, uniform $O_{\mathcal{R}}(1)$, and uniform $o_{\mathcal{R}}(1)$.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


