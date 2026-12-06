# Conditional

Area `PaperLib.Probability.Conditional` of DeepMind's PaperLib: 6 modules, 202 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DoobDynkinBlackwell/RegularConditionalRao` | 43 | Doob–Dynkin Factorization, Regular Conditional Probability Kernels, and Rao–Blackwell Theory |
| `ExchangeableWishartInterop/ArrayWishartBridge` | 20 | Exchangeable Random Arrays, Hewitt–Savage Mixing, and Wishart Congruence–Moment Bridges |
| `OrderStatistic/TopConditional` | 35 | Top Order-Statistic Densities and Conditional Disintegrations |
| `RegularConditional/DisintegrationBlackwellRao` | 63 | Regular Conditional Kernels, Disintegration, Rao–Blackwell, and Conditional Independence |
| `SnellEnvelopeDoobMeyer/DoobSnellStopping` | 35 | Discrete Doob Decomposition, Snell Envelope Optimal Stopping, and Azuma–Freedman Bounds |
| `SubgaussianQuadraticForm/ConditionalProductTail` | 6 | Conditional Product Subgaussian Quadratic-Form Tail Inequalities |

### Doob–Dynkin Factorization, Regular Conditional Probability Kernels, and Rao–Blackwell Theory

`PaperLib.Probability.Conditional.DoobDynkinBlackwell.RegularConditionalRao` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Conditional/DoobDynkinBlackwell/RegularConditionalRao.lean) · 43 public theorems · 9 definitions · 1,358 lines

This module develops Doob–Dynkin factorization, regular conditional probability kernels, Carathéodory joint measurability and disintegration, and conditional Jensen / Rao–Blackwell inequalities:

1. **Doob–Dynkin Factorization Lemma** (`doobDynkin_measurable_factorization`, `doobDynkin_real_factorization`, `doobDynkin_stronglyMeasurable_factorization`, `doobDynkin_comap_le_iff`, `condExp_doobDynkin_factorization`): characterization of `σ(X)`-measurability as Borel factorization `Y = g ∘ X` for standard Borel and completely metrizable codomains, together with `doobDynkin_comap_le_iff` and pointwise Borel factorization of conditional expectations `P[Y | σ(X)]`.
2. **Regular Conditional Probability Kernels** (`IsRegularCondProb`, `regularCondProbKernel`, `exists_regularCondProb`, `isRegularCondProb_iff_condExp_ae_eq`, `IsRegularCondProb.ae_eq_unique`): Markov kernel characterization of regular conditional distributions, equivalence with conditional expectation of indicators, existence on standard Borel spaces via rational-CDF Stieltjes kernels (`condCDF`, `condKernelCDF`, `condKernelReal`), and almost-sure uniqueness on countably generated measurable spaces.
3. **Carathéodory Joint Measurability, Fubini-Style Disintegration & Tower Property** (`IsCaratheodory`, `IsCaratheodory.measurable`, `IsCaratheodory.stronglyMeasurable`, `IsRegularCondProb.condExp_prod_ae_eq_integral`, `regularCondKernel_disintegration_tower`): joint measurability of Carathéodory integrands on separable pseudometric spaces, disintegration of `P[f(X, Y) | G]` via regular conditional kernels, and the nested-`σ`-algebra tower identity.
4. **Conditional Jensen, Rao–Blackwell Risk Reduction & Law of Total Variance** (`lawOfTotalVariance`, `lawOfTotalVariance_kernel`, `conditionalJensen_kernel`, `conditionalJensen_ae`, `raoBlackwell_unbiased`, `raoBlackwell_convexLoss_le`, `raoBlackwell_mse_eq_add`): Eve's law in conditional-variance and regular-kernel forms, conditional Jensen's inequality, `raoBlackwell_unbiased` expectation preservation, and convex-loss / MSE risk reduction under conditioning.
5. **Concrete Examples**: internal examples exhibit an explicit `Bool × Bool` probability space with a non-trivial regular conditional kernel showing strict positivity of both terms in Eve's law, a non-continuous Carathéodory integrand, and Doob–Dynkin factorization examples.

**Public declarations** (extracted from source; the module docstring lists none)

`doobDynkin_measurable_factorization`, `doobDynkin_real_factorization`, `doobDynkin_stronglyMeasurable_factorization`, `doobDynkin_comap_le_iff`, `condExp_doobDynkin_factorization`, `condExp_doobDynkin_factorization_banach`, `IsRegularCondProb`, `isRegularCondProb_def`, `isRegularCondProb_iff`, `IsRegularCondProb.isMarkovKernel`, `IsRegularCondProb.setLIntegral_eq`, `IsRegularCondProb.lintegral_eq`, `IsRegularCondProb.setIntegral_real_eq`, `isRegularCondProb_iff_condExp_ae_eq`, `regularCondProbKernel`, `isMarkovKernel_regularCondProbKernel`, `isRegularCondProb_regularCondProbKernel`, `exists_regularCondProb`, `regularCondProbKernel_real_stieltjes`, `isRegularCondProb_condKernelReal`, `IsRegularCondProb.ae_eq_unique`, `IsRegularCondProb.compProd_trim_eq_map`, `IsRegularCondProb.map_eq`, `IsCaratheodory`, `isCaratheodory_def`, `isCaratheodory_iff`, `IsCaratheodory.measurable_fst`, `IsCaratheodory.continuous_snd`, `IsCaratheodory.measurable`, `IsCaratheodory.stronglyMeasurable`, `stronglyMeasurable_of_continuous_snd_of_stronglyMeasurable_fst`, `IsRegularCondProb.integrable_ae`, `IsRegularCondProb.integrable_integral`, `IsRegularCondProb.condExp_prod_ae_eq_integral`, `IsRegularCondProb.integral_prod_eq_integral_integral`, `IsRegularCondProb.condExp_caratheodory_ae_eq_integral`, `regularCondKernel_disintegration_tower`, `lawOfTotalVariance`, `IsRegularCondProb.condVar_ae_eq_variance_kernel`, `lawOfTotalVariance_kernel` …

**Sources**: [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Blackwell 1947](https://doi.org/10.1214/aoms/1177730497), *Conditional Expectation and Unbiased Sequential Estimation*


### Exchangeable Random Arrays, Hewitt–Savage Mixing, and Wishart Congruence–Moment Bridges

`PaperLib.Probability.Conditional.ExchangeableWishartInterop.ArrayWishartBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Conditional/ExchangeableWishartInterop/ArrayWishartBridge.lean) · 20 public theorems · 0 definitions · 955 lines

Under standard Lean axioms, this module establishes a cross-stack interoperability bridge connecting exchangeable and dissociated random arrays in `TauCeti`, compact Hausdorff Hewitt–Savage Baire weak mixing measures in `PaperLib.Probability.Exchangeability.HewittSavage`, and Gaussian-Gram / nonsingular Wishart laws, Bartlett decompositions, linear congruence equivariance, and exact first- and second-order trace and operator-norm moments across `TauCeti.Probability.Distributions.Wishart.*` and `PaperLib.Probability.RandomMatrix.WishartMoments`.

**Main results**

- ### Part 1: Exchangeable Arrays, De Finetti Disintegration, and Hewitt–Savage Baire Mixing
- `PaperLib.Probability.ExchangeableWishart.separateExchangeable_rowCol_deFinetti`: for a separately exchangeable random array on a standard Borel space under a finite measure, simultaneously establishes row and column exchangeability, conditional i.i.d. row and column disintegrations, and existence of permutation-invariant directing random measures.
- `PaperLib.Probability.ExchangeableWishart.separateExchangeable_rowCol_baireWeak_mixing` and `PaperLib.Probability.ExchangeableWishart.jointlyExchangeable_diag_baireWeak_mixing`: connects separate and joint array exchangeability on compact Hausdorff spaces with unique Hewitt–Savage Baire weak mixing measures for row processes, column processes, individual rows and columns, and diagonal processes.
- `PaperLib.Probability.ExchangeableWishart.jointlyExchangeable_arrayBlockPair_deFinetti` and `PaperLib.Probability.ExchangeableWishart.jointlyExchangeable_arrayBlock_baireWeak_mixing`: disintegration and Hewitt–Savage mixing on disjoint rectangular cross-blocks of jointly exchangeable arrays.
- ### Part 2: Dissociated Arrays and Disjoint Block-Pair Independence
- `dissociatedArray_blockPair_indep`: for a jointly dissociated array and disjoint injections `e, f : ℕ → ℕ`, proves separate dissociation of `arrayBlockPair X e f`, arbitrary disjoint index-block independence, and pairwise entry independence for distinct rows and columns.
- `dissociatedArray_evenOdd_blockPair_indep`, `dissociatedArray_diag_indep_and_symm_zeroOne`, `separatelyExchangeable_dissociated_iff_jointly`, and `dissociatedArray_map_values_functorial`.
- ### Part 3: Wishart Congruence Equivariance, Bartlett Cholesky, and Convolution Transport
- `wishartGram_congruence_equivariance`: unifies deterministic Gram congruence, distributional `wishartGramMeasure` congruence, and simultaneous agreement with `nonsingularWishartMeasure` congruence for invertible `C`.
- `nonsingularWishart_fullRowRank_congruence`, `wishartGram_bartlett_cholesky_bridge`, `wishartGram_bartlett_of_le`, and `wishartGram_conv_congruence`.
- ### Part 4: Wishart First- and Second-Order Trace Moments, Covariances, and Operator-Norm Bounds
- `nonsingularWishart_mean_trace_cov`: complete first- and second-order moment and covariance package (matrix mean, trace mean, bilinear trace covariance, trace variance, and entrywise covariance).
- `nonsingularWishart_trace_secondMoment_opNorm_bridge`, `wishartGram_mean_trace_opNorm_of_posDef`, and `nonsingularWishart_congruence_trace_moments`.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*


### Top Order-Statistic Densities and Conditional Disintegrations

`PaperLib.Probability.Conditional.OrderStatistic.TopConditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Conditional/OrderStatistic/TopConditional.lean) · 35 public theorems · 6 definitions · 1,471 lines

This module develops finite-sample order-statistic chamber decompositions, densities for the top one and top two order statistics, and exact conditional disintegrations of the remaining entries given the maximum or the top two order statistics of an atomless i.i.d. sample.

**Main definitions**

- `PaperLib.ProbabilityTheory.withoutIndex`: delete one entry from a finite tuple via `Fin.succAbove`.
- `PaperLib.ProbabilityTheory.withoutTwoIndices`: delete two distinct entries from a finite tuple in increasing order of the remaining indices.
- `PaperLib.ProbabilityTheory.firstMaxFin`: canonical smallest index attaining the maximum of a nonempty finite tuple.
- `PaperLib.ProbabilityTheory.secondMaxFin`: canonical smallest index distinct from `firstMaxFin` attaining the second largest entry of a tuple of length at least two.
- `PaperLib.ProbabilityTheory.maxOrderStatPDFReal`: marginal density formula `n * F(x₀) ^ (n - 1) * f(x₀)`.
- `PaperLib.ProbabilityTheory.topTwoOrderStatPDFReal`: joint density formula `n * (n - 1) * f(x₀) * f(x₁) * F(x₁) ^ (n - 2)` on `x₁ < x₀`.

**Main results**

- `PaperLib.ProbabilityTheory.lintegral_max_and_rest_pi_eq`, `PaperLib.ProbabilityTheory.lintegral_max_pi_eq`: extended-real chamber disintegration given the maximum and marginal integral identity for the maximum order statistic.
- `PaperLib.ProbabilityTheory.map_max_orderStatistic_pi_eq_withDensity`: Lebesgue density of the maximum order statistic on `ℝ`.
- `PaperLib.ProbabilityTheory.integral_max_and_cond_rest_pi_eq`: Bochner conditional disintegration of the remaining coordinates given the maximum.
- `PaperLib.ProbabilityTheory.lintegral_topTwo_and_rest_pi_eq`: extended-real chamber disintegration given the top two order statistics.
- `PaperLib.ProbabilityTheory.map_topTwo_orderStatistic_pi_eq_withDensity`: joint Lebesgue density of the top two order statistics `(X_{(n+2)}, X_{(n+1)})` on `ℝ × ℝ`.
- `PaperLib.ProbabilityTheory.integral_topTwo_and_cond_rest_pi_eq`: Bochner conditional disintegration of the remaining coordinates given the top two order statistics.

**Sources**: [Rényi 1953](https://doi.org/10.1007/bf02127580), *On the theory of order statistics*; [Ebrahimi, Soofi & Zahedi 2004](https://doi.org/10.1109/tit.2003.821973), *Information Properties of Order Statistics and Spacings*; [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; [Arnold, Balakrishnan & Nagaraja 2008](https://doi.org/10.1137/1.9780898719062), *A First Course in Order Statistics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Regular Conditional Kernels, Disintegration, Rao–Blackwell, and Conditional Independence

`PaperLib.Probability.Conditional.RegularConditional.DisintegrationBlackwellRao` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Conditional/RegularConditional/DisintegrationBlackwellRao.lean) · 63 public theorems · 9 definitions · 1,272 lines

This module develops the measure-theoretic theory of regular conditional probability kernels (disintegrations) on Mathlib's canonical `ProbabilityTheory.Kernel` carrier, under standard Lean axioms.

**Main definitions**

- `PaperLib.Probability.RegularConditional.IsRegularConditionalKernel`: predicate expressing that a Markov kernel `κ : Kernel Y X` disintegrates `P : Measure X` along a measurable map `π : X → Y`, i.e. `(P.map π) ⊗ₘ κ = P.map (fun x ↦ (π x, x))`.
- `PaperLib.Probability.RegularConditional.kernelCondExp`: Banach-space valued conditional expectation `y ↦ ∫ x, Z x ∂(κ y)` with respect to a kernel `κ`.
- `PaperLib.Probability.RegularConditional.kernelCondVar` and `PaperLib.Probability.RegularConditional.kernelCondCov`: kernel conditional variance and covariance.
- `PaperLib.Probability.RegularConditional.KernelCondIndep`: product-kernel conditional independence `HasCondDistrib (fun ω ↦ (X ω, Y ω)) Z (κX ×ₖ κY) P` for Markov kernels `κX`, `κY`.

**Main results**

- Rectangle characterization (`isRegularConditionalKernel_iff_setLIntegral`), existence on standard Borel spaces (`isRegularConditionalKernel_condDistrib`), a.e. uniqueness (`IsRegularConditionalKernel.ae_eq`), fiber concentration (`IsRegularConditionalKernel.ae_fiber_concentrated`), pushforward functoriality (`IsRegularConditionalKernel.map_codomain`), and Doob–Dynkin factorization bridge.
- Disintegration / Fubini formulas (`disintegration_lintegral_eq`, `disintegration_fubini_eq`), identification with `P[Z | mY.comap π]` (`kernelCondExp_comp_ae_eq_condExp`), and pull-out-what-is-known (`kernelCondExp_mul_comp_ae`).
- Tower property for composed regular conditional kernels (`IsRegularConditionalKernel.comp`, `towerProperty_conditionalKernel`).
- Conditional Jensen inequality (`conditionalJensen_kernel_le`) and Rao–Blackwell convex risk reduction (`raoBlackwell_convexRisk_le`).
- Law of total covariance (`lawOfTotalCovariance`), Eve's law (`conditionalVariance_eveLaw`), and Rao–Blackwell variance and MSE reduction.
- Three-way equivalence of `KernelCondIndep`, invariance of `X | (Y, Z)`, and `ProbabilityTheory.SubsigmaCondIndep`, Dawid's semi-graphoid axioms, and connection to `ProbabilityTheory.IsSemiGraphoid` and `ProbabilityTheory.IsGraphoid`.

**Sources**: [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Blackwell 1947](https://doi.org/10.1214/aoms/1177730497), *Conditional Expectation and Unbiased Sequential Estimation*


### Discrete Doob Decomposition, Snell Envelope Optimal Stopping, and Azuma–Freedman Bounds

`PaperLib.Probability.Conditional.SnellEnvelopeDoobMeyer.DoobSnellStopping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Conditional/SnellEnvelopeDoobMeyer/DoobSnellStopping.lean) · 35 public theorems · 8 definitions · 1,345 lines

This module develops a unified discrete-time martingale toolkit:

1. **Discrete Doob decomposition and bounded optional sampling**: `IsDoobDecomposition`, `doobMartingale`, existence/uniqueness `doobDecomposition_uniquePredictableComp`, bounded optional sampling (`martingale_optionalSampling_bounded`, `submartingale_optionalSampling_bounded`, `supermartingale_optionalSampling_bounded`), and `stopped_doobDecomposition_integral_eq`.
2. **Snell envelope and optimal stopping**: `snellEnvelope_minimalSupermartingale_optStop` unifying backward DP recursion, domination, supermartingale property, Snell minimality, Doob decomposition `U_stop = M - A`, admissibility, stopped martingale property, and optimality of `firstOptimalStoppingTime`, plus `snellEnvelope_isOptimalStopping_iff` and `snellEnvelope_isOptimalStopping_zero_iff`.
3. **Azuma–Hoeffding and Freedman concentration**: `supermartingale_freedmanExpProcess`, Ville-based anytime and finite-horizon supermartingale and martingale Freedman bounds, finite-horizon Azuma–Hoeffding bounds, and the unified `azumaFreedman_predictableVariance_tail`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDoobDecomposition`, `isDoobDecomposition_def`, `isDoobDecomposition_iff`, `IsDoobDecomposition.martingale`, `IsDoobDecomposition.martingale_zero_ae`, `IsDoobDecomposition.stronglyAdapted_compensator_succ`, `IsDoobDecomposition.compensator_zero_ae`, `IsDoobDecomposition.integrable_compensator`, `IsDoobDecomposition.ae_eq_add`, `doobMartingale`, `doobMartingale_def`, `doobMartingale_apply`, `doobMartingale_zero`, `doobMartingale_zero_fun`, `doobMartingale_add_predictablePart`, `stronglyAdapted_doobMartingale`, `integrable_doobMartingale`, `martingale_doobMartingale`, `integrable_predictablePart`, `isDoobDecomposition_canonical`, `doobDecomposition_unique_ae`, `doobDecomposition_uniquePredictableComp`, `martingale_optionalSampling_bounded`, `stopped_doobDecomposition_integral_eq`, `submartingale_optionalSampling_bounded`, `supermartingale_optionalSampling_bounded`, `snellEnvelope_minimalSupermartingale_optStop`, `snellEnvelope_isOptimalStopping_iff`, `snellEnvelope_isOptimalStopping_zero_iff`, `supermartingale_freedmanExpProcess`, `supermartingale_freedman_tail_anytime`, `supermartingale_freedman_tail_finite`, `martingale_freedman_tail_anytime`, `martingale_freedman_tail_finite`, `martingale_azuma_hoeffding_one_sided`, `martingale_azuma_hoeffding_two_sided`, `azumaFreedman_predictableVariance_tail`

**Sources**: [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Snell 1952](https://doi.org/10.1090/s0002-9947-1952-0050209-9), *Applications of Martingale System Theorems*; [Freedman 1975](https://doi.org/10.1214/aop/1176996452), *On Tail Probabilities for Martingales*


### Conditional Product Subgaussian Quadratic-Form Tail Inequalities

`PaperLib.Probability.Conditional.SubgaussianQuadraticForm.ConditionalProductTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Conditional/SubgaussianQuadraticForm/ConditionalProductTail.lean) · 6 public theorems · 2 definitions · 789 lines

Product Markov kernels on finite index types `Fin n`, disintegration of finite-horizon i.i.d. product measures `Measure.pi (fun _ : Fin n ↦ P)` into their base-coordinate marginal product and conditional product kernel, extraction of almost-everywhere conditional subgaussian MGFs from bounded-test-function exponential moment assumptions, and sharp dimension-free quadratic-form tail bounds for random positive-semidefinite matrices $K(X_1, \dots, X_n)$ under standard Lean axioms:

1. **Finite product Markov kernels (`Kernel.piFin`)**: recursive definition on `Fin n`, `PaperLib.ProbabilityTheory.isMarkovKernel_piFin`, `PaperLib.ProbabilityTheory.Kernel.piFin_apply`, and `PaperLib.ProbabilityTheory.piFin_map_arrowProdEquivProdArrow`, identifying `(P : Measure (α × β))^{\otimes n}` pushed forward under `MeasurableEquiv.arrowProdEquivProdArrow` with `(P.fst)^{\otimes n} \otimes_m \kappa^{\otimes n}`.
2. **Conditional subgaussian MGF extraction**: `PaperLib.ProbabilityTheory.hasSubgaussianMGF_condKernel_of_testFun`, lifting bounded test function exponential moment bounds on $P$ via countable grids on $\mathbb{Z}$ and $\mathbb{Q}$ and MGF continuity to almost-everywhere `HasSubgaussianMGF` for `P.condKernel` for all $\sigma \in \mathbb{R}$ (including $\sigma = 0$).
3. **Conditional product quadratic-form tail inequality**: `PaperLib.ProbabilityTheory.measureReal_pi_dotProduct_mulVec_gt_le_of_testFun` and its $\sigma = 0$ boundary specializations `PaperLib.ProbabilityTheory.measureReal_pi_dotProduct_mulVec_gt_le_of_testFun_zero` and `PaperLib.ProbabilityTheory.measureReal_pi_dotProduct_mulVec_gt_zero_eq_zero_of_testFun`.

**Main definitions**

- `PaperLib.ProbabilityTheory.Kernel.piFin`

**Main results**

- `PaperLib.ProbabilityTheory.isMarkovKernel_piFin`, `PaperLib.ProbabilityTheory.Kernel.piFin_apply`, `PaperLib.ProbabilityTheory.piFin_map_arrowProdEquivProdArrow`.
- `PaperLib.ProbabilityTheory.hasSubgaussianMGF_condKernel_of_testFun`.
- `PaperLib.ProbabilityTheory.measureReal_pi_dotProduct_mulVec_gt_le_of_testFun`, `PaperLib.ProbabilityTheory.measureReal_pi_dotProduct_mulVec_gt_le_of_testFun_zero`, `PaperLib.ProbabilityTheory.measureReal_pi_dotProduct_mulVec_gt_zero_eq_zero_of_testFun`.

**Sources**: [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Hanson & Wright 1971](https://doi.org/10.1214/aoms/1177693335), *A Bound on Tail Probabilities for Quadratic Forms in Independent Random Variables*


