# Finance

Area `PaperLib.Probability.Finance` of DeepMind's PaperLib: 17 modules, 437 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinomialModel/Basic` | 34 | Cox--Ross--Rubinstein Binomial Market Definitions and Bernoulli Measure |
| `BinomialModel/Hedging` | 20 | CRR Backward Pricing Tree, Explicit Delta-Hedging, Completeness, and No-Arbitrage |
| `BinomialModel/OptionPricing` | 15 | Closed-Form CRR Option Pricing Formulas, Put--Call Parity, and Stock-Numéraire Esscher Tilt |
| `ContinuousNFLVR/Basic` | 28 | Continuous-Time BV Admissible Trading Strategies, Cones, and BV-NFLVR Definitions |
| `ContinuousNFLVR/JordanMeasure` | 9 | Jordan Decomposition and Predictable Measure Identity for BV Martingales |
| `ContinuousNFLVR/Theorem` | 5 | Continuous-Time BV-NFLVR Sufficiency Theorem and Witnesses |
| `Defs/Arbitrage` | 28 | Predictable Strategies, Equivalent Martingale Measures, and Multi-Asset Arbitrage Equivalences |
| `Defs/MartingaleGains` | 9 | Multi-Asset Martingale Gains, Easy FTAP I, and Fair-Coin Market Witnesses |
| `Defs/Portfolio` | 60 | Multi-Asset Discrete-Time Markets, Self-Financing Portfolios, and Numéraire Invariance |
| `FundamentalTheorem` | 33 | Fundamental Theorems of Asset Pricing on Finite Filtered Probability Spaces |
| `KellyPortfolio/ClosedForm` | 23 | Closed-Form Kelly Portfolios: Horse-Race KL Identity and Binary Kelly Formula |
| `KellyPortfolio/Optimality` | 38 | Log-Optimal Kelly Portfolios and the Bell–Cover–Kelly Kuhn–Tucker Criterion |
| `KellyPortfolio/Supermartingale` | 11 | Compounded Kelly Portfolio Wealth and Numéraire Supermartingale Property |
| `MarketMaker` | 68 | Constant-Function Market Makers, Reserve Grids, and Order-Statistics Dispersion |
| `Superhedging/AmericanOption` | 13 | Discounted American Contingent Claims and Merton's No-Early-Exercise Theorem |
| `Superhedging/Basic` | 34 | Superhedging and Subhedging Prices, Weak Duality, and Risk-Measure Coherence |
| `Superhedging/Duality` | 9 | Strong Superhedging Duality, Primal Attainment, and Replicability |

### Cox--Ross--Rubinstein Binomial Market Definitions and Bernoulli Measure

`PaperLib.Probability.Finance.BinomialModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/BinomialModel/Basic.lean) · 34 public theorems · 9 definitions · 476 lines

This module defines the basic objects of the multi-period Cox--Ross--Rubinstein (CRR) binomial asset pricing model on the binary path space `Fin N → Bool` (`true` = up step `u`, `false` = down step `d`, riskless gross return `R > 0` per period), building on `PaperLib.Probability.Finance.Defs` and `PaperLib.Probability.Finance.FundamentalTheorem`:

1. Coordinate prefix projection `ProbabilityTheory.crrPrefix` and coordinate prefix filtration `ProbabilityTheory.crrFiltration`, with exact measurability characterizations `ProbabilityTheory.measurableSet_crrFiltration_iff` and `ProbabilityTheory.stronglyMeasurable_crrFiltration_iff`.
2. Deterministic bond numéraire `ProbabilityTheory.crrBond`, step factor `ProbabilityTheory.crrStepFactor`, up-move count `ProbabilityTheory.crrUpCount`, and multiplicative CRR stock price process `ProbabilityTheory.crrStock`, with closed-form up-count powers (`ProbabilityTheory.crrStock_eq_pow_crrUpCount`) and adaptedness of both nominal and discounted prices.
3. Risk-neutral single-step up-probability `ProbabilityTheory.crrRiskNeutralProb`, product Bernoulli path weights `ProbabilityTheory.crrPathWeight`, and product Bernoulli measure `ProbabilityTheory.crrMeasure` with probability-measure normalization `ProbabilityTheory.isProbabilityMeasure_crrMeasure`.

**Main declarations**

- `ProbabilityTheory.crrPrefix`, `ProbabilityTheory.crrFiltration`, `ProbabilityTheory.measurableSet_crrFiltration_iff`, `ProbabilityTheory.stronglyMeasurable_crrFiltration_iff`, `ProbabilityTheory.crrFiltration_zero`, `ProbabilityTheory.stronglyMeasurable_crrFiltration_of_ge`: coordinate prefix filtration on `Fin N → Bool`.
- `ProbabilityTheory.crrBond`, `ProbabilityTheory.crrStepFactor`, `ProbabilityTheory.crrUpCount`, `ProbabilityTheory.crrStock`, `ProbabilityTheory.crrStock_eq_pow_crrUpCount`, `ProbabilityTheory.stronglyMeasurable_crrStock`, `ProbabilityTheory.stronglyMeasurable_discounted_crrStock`: bond numéraire, up-move count, and multiplicative CRR stock price process.
- `ProbabilityTheory.crrRiskNeutralProb`, `ProbabilityTheory.one_sub_crrRiskNeutralProb`, `ProbabilityTheory.crrRiskNeutralProb_mul_add`, `ProbabilityTheory.crrRiskNeutralProb_mem_Ioo_iff`: risk-neutral up-weight `(R - d) / (u - d)`.
- `ProbabilityTheory.crrPathWeight`, `ProbabilityTheory.crrPathWeight_eq_prod`, `ProbabilityTheory.sum_crrPathWeight`, `ProbabilityTheory.crrMeasure`, `ProbabilityTheory.isProbabilityMeasure_crrMeasure`: product Bernoulli weights and measure.

**Literature-linked results**

- *theorem, close match* — Strict positivity of risk-neutral weights in the no-arbitrage band `d < 1 + r < u`, probability measure normalization, and martingale property of discounted binomial stock prices. (34 declarations; Lamberton 1998; Harrison & Pliska 1981)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Lamberton 1998](https://doi.org/10.1214/aoap/1027961041), *Error estimates for the binomial approximation of American put options*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*


### CRR Backward Pricing Tree, Explicit Delta-Hedging, Completeness, and No-Arbitrage

`PaperLib.Probability.Finance.BinomialModel.Hedging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/BinomialModel/Hedging.lean) · 20 public theorems · 5 definitions · 680 lines

This module establishes completeness, explicit pathwise delta-hedging replication, unique equivalent martingale measure, the sharp two-sided no-arbitrage criterion `d < R < u`, and risk-neutral conditional expectation pricing for the multi-period Cox--Ross--Rubinstein (CRR) binomial model built in `PaperLib.Probability.Finance.BinomialModel.Basic`:

1. Path-branching operator `ProbabilityTheory.crrBranch`, backward pricing tree `ProbabilityTheory.crrValueProcess`, and explicit delta and bond holdings `ProbabilityTheory.crrDelta` and `ProbabilityTheory.crrBondHolding`, with adaptedness and predictability (`ProbabilityTheory.stronglyMeasurable_crrValueProcess`, `ProbabilityTheory.isPredictableStrategy_crrDelta`, `ProbabilityTheory.stronglyMeasurable_crrBondHolding`).
2. Self-financing property (`ProbabilityTheory.isSelfFinancingPortfolio_crrBondHolding_crrDelta`, `ProbabilityTheory.isSelfFinancing_crrBondHolding_crrDelta`), exact pathwise wealth replication (`ProbabilityTheory.portfolioWealth_crrBondHolding_crrDelta_eq`), and market completeness (`ProbabilityTheory.isCompleteMarket_crr`).
3. Equivalent martingale measure existence and uniqueness (`ProbabilityTheory.isEquivalentMartingaleMeasure_crrMeasure`, `ProbabilityTheory.isEquivalentMartingaleMeasure_crr_iff`), sharp no-arbitrage criterion (`ProbabilityTheory.isArbitrageFreeMarket_crr_iff`), and dynamic/initial risk-neutral valuation (`ProbabilityTheory.crrValueProcess_eq_condExp`, `ProbabilityTheory.crrValueProcess_zero_eq`).

**Main declarations**

- `ProbabilityTheory.crrBranch`, `ProbabilityTheory.crrValueProcess`, `ProbabilityTheory.crrDelta`, `ProbabilityTheory.crrBondHolding`: path-branching operator, backward pricing tree, and explicit delta-hedging portfolio.
- `ProbabilityTheory.isPredictableStrategy_crrDelta`, `ProbabilityTheory.stronglyMeasurable_crrBondHolding`, `ProbabilityTheory.isSelfFinancingPortfolio_crrBondHolding_crrDelta`, `ProbabilityTheory.isSelfFinancing_crrBondHolding_crrDelta`, `ProbabilityTheory.portfolioWealth_crrBondHolding_crrDelta_eq`: predictability, self-financing replication, and exact pathwise wealth identity.
- `ProbabilityTheory.isCompleteMarket_crr`, `ProbabilityTheory.isEquivalentMartingaleMeasure_crrMeasure`, `ProbabilityTheory.isEquivalentMartingaleMeasure_crr_iff`, `ProbabilityTheory.isArbitrageFreeMarket_crr_iff`: market completeness, unique EMM, and sharp no-arbitrage criterion `d < R < u`.
- `ProbabilityTheory.crrValueProcess_eq_condExp`, `ProbabilityTheory.crrValueProcess_zero_eq`: risk-neutral conditional expectation and date-`0` valuation representations.

**Literature-linked results**

- *theorem, close match* — Self-financing property and exact pathwise terminal replication of arbitrary contingent claims in the non-degenerate Cox-Ross-Rubinstein binomial tree. (20 declarations; Lamberton 1998; Jiang & Dai 2004)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Lamberton 1998](https://doi.org/10.1214/aoap/1027961041), *Error estimates for the binomial approximation of American put options*; [Jiang & Dai 2004](https://doi.org/10.1137/s0036142902414220), *Convergence of Binomial Tree Methods for European/American Path-Dependent Options*


### Closed-Form CRR Option Pricing Formulas, Put--Call Parity, and Stock-Numéraire Esscher Tilt

`PaperLib.Probability.Finance.BinomialModel.OptionPricing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/BinomialModel/OptionPricing.lean) · 15 public theorems · 3 definitions · 420 lines

This module derives the closed-form Cox--Ross--Rubinstein (CRR) option pricing formulas, put--call parity, the stock-numéraire Esscher tilt bridge to `TauCeti.Probability.binomial_tilted_mul`, and concrete two-period CRR witnesses on `Fin 2 → Bool`, building on `PaperLib.Probability.Finance.BinomialModel.Hedging` and `ProbabilityTheory.callPayoff`:

1. Binomial pushforward law `ProbabilityTheory.map_crrUpCount_crrMeasure` and closed-form terminal spot payoff expectation `ProbabilityTheory.integral_crrStock_payoff`.
2. European call and put option prices `ProbabilityTheory.crrCallPrice` and `ProbabilityTheory.crrPutPrice`, expected terminal stock price `ProbabilityTheory.integral_crrStock_terminal`, and put--call parity `ProbabilityTheory.crrCallPrice_sub_crrPutPrice`.
3. Stock-numéraire up-probability `ProbabilityTheory.crrStockNumeraireProb`, its exponential Esscher tilt identity `ProbabilityTheory.binomial_tilted_crrRiskNeutralProb`, the closed-form two-tail CRR call formula `ProbabilityTheory.crrCallPrice_eq_sub_binomial_tails`, and positive and negative two-period CRR witnesses on `Fin 2 → Bool`.

**Main declarations**

- `ProbabilityTheory.map_crrUpCount_crrMeasure`, `ProbabilityTheory.integral_crrStock_payoff`: pushforward of `crrMeasure N q` under `crrUpCount N` to `ProbabilityTheory.binomial N` and closed-form binomial sum for spot payoffs.
- `ProbabilityTheory.crrCallPrice`, `ProbabilityTheory.crrPutPrice`, `ProbabilityTheory.integral_crrStock_terminal`, `ProbabilityTheory.crrCallPrice_sub_crrPutPrice`: European call/put prices and put--call parity.
- `ProbabilityTheory.crrStockNumeraireProb`, `ProbabilityTheory.one_sub_crrStockNumeraireProb`, `ProbabilityTheory.crrStockNumeraireProb_mem_Ioo`, `ProbabilityTheory.binomial_tilted_crrRiskNeutralProb`, `ProbabilityTheory.crrCallPrice_eq_sub_binomial_tails`: stock-numéraire probability `(u / R) * q*`, Esscher binomial tilt identity, and closed-form CRR call tail formula.
- `ProbabilityTheory.exists_nontrivial_crr_two_period_call_and_delta`, `ProbabilityTheory.exists_nontrivial_crr_arbitrage_of_rate_ge_up`: concrete two-period CRR witnesses on `Fin 2 → Bool`.

**Literature-linked results**

- *theorem, close match* — Cox-Ross-Rubinstein binomial tail formula for European calls, put-call parity, monotonicity in strike and horizon, and no-arbitrage price bounds. (15 declarations; Lamberton 1998; Jiang & Dai 2004)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Lamberton 1998](https://doi.org/10.1214/aoap/1027961041), *Error estimates for the binomial approximation of American put options*; [Jiang & Dai 2004](https://doi.org/10.1137/s0036142902414220), *Convergence of Binomial Tree Methods for European/American Path-Dependent Options*


### Continuous-Time BV Admissible Trading Strategies, Cones, and BV-NFLVR Definitions

`PaperLib.Probability.Finance.ContinuousNFLVR.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/ContinuousNFLVR/Basic.lean) · 28 public theorems · 6 definitions · 320 lines

This module defines pathwise Stieltjes integrability, `a`-admissible bounded-variation trading strategies, attainable terminal payoff cones, `L^∞`-bounded dominated payoffs, BV no-arbitrage (`SatisfiesBVNoArbitrage`), and BV No Free Lunch with Vanishing Risk (`SatisfiesBVNFLVR`), together with closure under scaling and invariance under mutually absolutely continuous probability measures (`Q ≪ P` and `P ≪ Q`).

**Main declarations**

- `ProbabilityTheory.IsPathwiseStieltjesIntegrable`, `ProbabilityTheory.isPathwiseStieltjesIntegrable_def`, `ProbabilityTheory.isPathwiseStieltjesIntegrable_iff`, `ProbabilityTheory.IsPathwiseStieltjesIntegrable.mono_ac`, `ProbabilityTheory.isPathwiseStieltjesIntegrable_iff_of_ac`, `ProbabilityTheory.isPathwiseStieltjesIntegrable_zero_left`, `ProbabilityTheory.IsPathwiseStieltjesIntegrable.smul_left`, `ProbabilityTheory.IsPathwiseStieltjesIntegrable.add_left`.
- `ProbabilityTheory.IsAdmissibleBVStrategy`, `ProbabilityTheory.isAdmissibleBVStrategy_def`, `ProbabilityTheory.isAdmissibleBVStrategy_iff`, `ProbabilityTheory.IsAdmissibleBVStrategy.nonneg`, `ProbabilityTheory.IsAdmissibleBVStrategy.isStronglyPredictable`, `ProbabilityTheory.IsAdmissibleBVStrategy.isPathwiseStieltjesIntegrable`, `ProbabilityTheory.IsAdmissibleBVStrategy.ae_ge_neg`, `ProbabilityTheory.IsAdmissibleBVStrategy.mono_ac`, `ProbabilityTheory.isAdmissibleBVStrategy_iff_of_ac`, `ProbabilityTheory.IsAdmissibleBVStrategy.mono_bound`, `ProbabilityTheory.IsAdmissibleBVStrategy.smul_nonneg`, `ProbabilityTheory.isAdmissibleBVStrategy_zero`.
- `ProbabilityTheory.admissibleTerminalCone`, `ProbabilityTheory.mem_admissibleTerminalCone_iff`, `ProbabilityTheory.admissibleTerminalCone_eq_of_ac`, `ProbabilityTheory.smul_mem_admissibleTerminalCone`.
- `ProbabilityTheory.dominatedBoundedPayoffs`, `ProbabilityTheory.mem_dominatedBoundedPayoffs_iff`, `ProbabilityTheory.dominatedBoundedPayoffs_eq_of_ac`.
- `ProbabilityTheory.SatisfiesBVNoArbitrage`, `ProbabilityTheory.satisfiesBVNoArbitrage_iff`, `ProbabilityTheory.satisfiesBVNoArbitrage_iff_of_ac`.
- `ProbabilityTheory.SatisfiesBVNFLVR`, `ProbabilityTheory.satisfiesBVNFLVR_iff`, `ProbabilityTheory.satisfiesBVNFLVR_iff_of_ac`, `ProbabilityTheory.SatisfiesBVNFLVR.satisfiesBVNoArbitrage`.

**Literature-linked results**

- *theorem, close match* — Convex cone structure of attainable and dominated terminal payoffs, implication from NFLVR to no-arbitrage, and closure characterizations. (28 declarations; Delbaen & Schachermayer 1994; Harrison & Pliska 1981)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Delbaen & Schachermayer 1994](https://doi.org/10.1007/bf01450498), *A general version of the fundamental theorem of asset pricing*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*


### Jordan Decomposition and Predictable Measure Identity for BV Martingales

`PaperLib.Probability.Finance.ContinuousNFLVR.JordanMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/ContinuousNFLVR/JordanMeasure.lean) · 9 public theorems · 1 definitions · 1,278 lines

This module develops the finite-horizon Stieltjes–Jordan measure calculus for paths `V = S - A` where `S` is monotone right-continuous and `A` is monotone continuous (or right-continuous), the dyadic measurability of `eVariationOn` for right-continuous adapted processes, and the predictable measure identity `E_Q[∫_{(0, T]} K_r dν⁺_r] = E_Q[∫_{(0, T]} K_r dν⁻_r]` for nonnegative predictably measurable integrands `K` whenever `V = S - A` is a `Q`-martingale on `[0, T]`.

**Main declarations**

- `ProbabilityTheory.clampedStieltjes`, `ProbabilityTheory.clampedStieltjes_apply`, `ProbabilityTheory.isFiniteMeasure_clampedStieltjes`, `ProbabilityTheory.monotone_boundedVariationOn_Icc`, `ProbabilityTheory.vectorMeasureIcc_sub_eq_toSignedMeasure_sub`, `ProbabilityTheory.nullSingletonClass_clampedStieltjes_of_continuous`, `ProbabilityTheory.variation_vectorMeasureIcc_clamped_eq_eVariationOn`, `ProbabilityTheory.measurable_eVariationOn_Icc_of_rightContinuous`, `ProbabilityTheory.predictable_measure_eq_and_measurable`, `ProbabilityTheory.stieltjesProcessIntegral_eq_sub_of_jordan`.

**Literature-linked results**

- *theorem, close match* — Jordan decomposition and integration-by-parts estimates connecting Riemann-Stieltjes sums with signed Stieltjes measures. (9 declarations; Delbaen & Schachermayer 1994)

**Sources**: [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Delbaen & Schachermayer 1994](https://doi.org/10.1007/bf01450498), *A general version of the fundamental theorem of asset pricing*


### Continuous-Time BV-NFLVR Sufficiency Theorem and Witnesses

`PaperLib.Probability.Finance.ContinuousNFLVR.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/ContinuousNFLVR/Theorem.lean) · 5 public theorems · 0 definitions · 1,159 lines

This module proves the main continuous-time bounded-variation No Free Lunch with Vanishing Risk theorem (`ProbabilityTheory.satisfiesBVNFLVR_of_equivalent_martingale_sub_continuous`) and its martingale corollary (`ProbabilityTheory.satisfiesBVNFLVR_of_martingale_sub_continuous`): if `Q` is an equivalent probability measure (`Q ≪ P` and `P ≪ Q`) under which `V = S - A` is a martingale on `[0, T]` with `S` adapted monotone right-continuous, `A` adapted monotone continuous, and `S T, A T ∈ L¹(Q)`, then `SatisfiesBVNFLVR ℱ P V T` holds. It also supplies a nontrivial continuous-time exponential jump martingale witness and sharpness counterexamples on `Bool`.

**Main declarations**

- `ProbabilityTheory.satisfiesBVNFLVR_of_equivalent_martingale_sub_continuous`, `ProbabilityTheory.satisfiesBVNFLVR_of_martingale_sub_continuous`.
- `ProbabilityTheory.exists_nontrivial_satisfiesBVNFLVR_expOne`, `ProbabilityTheory.exists_not_satisfiesBVNoArbitrage_drift`, `ProbabilityTheory.exists_not_satisfiesBVNoArbitrage_not_ac`.

**Literature-linked results**

- *theorem, close match* — Sufficiency of an equivalent martingale measure for bounded-variation NFLVR on continuous price processes, together with drift and non-equivalent measure arbitrage witnesses. (5 declarations; Delbaen & Schachermayer 1994; Harrison & Pliska 1981)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Delbaen & Schachermayer 1994](https://doi.org/10.1007/bf01450498), *A general version of the fundamental theorem of asset pricing*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*


### Predictable Strategies, Equivalent Martingale Measures, and Multi-Asset Arbitrage Equivalences

`PaperLib.Probability.Finance.Defs.Arbitrage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/Defs/Arbitrage.lean) · 28 public theorems · 4 definitions · 661 lines

This module defines discrete-time predictable multi-asset risky strategies, equivalent martingale measures, and arbitrage characterizations building on `PaperLib.Probability.Finance.Defs.Portfolio` and `TauCeti.Finance.IsArbitrage`:

1. **Single-step and predictable strategies**: `ProbabilityTheory.singleStepStrategy` and `ProbabilityTheory.IsPredictableStrategy`, with closure under linear operations and indicator predictability.
2. **Equivalent martingale measures**: `ProbabilityTheory.IsEquivalentMartingaleMeasure` together with its probability-measure, mutual-absolute-continuity, adaptedness, integrability, martingale, and horizon-monotonicity projections.
3. **Multi-asset arbitrage equivalences**: reduction of self-financing portfolio arbitrage to zero-cost discounted gains (`ProbabilityTheory.isArbitrage_portfolioWealth_iff_multiAssetGains`), the explicit nonpositive-initial-cost arbitrage upgrade (`ProbabilityTheory.IsSelfFinancingPortfolio.exists_zero_cost_isArbitrage_of_nonpos`), and the three-way arbitrage `List.TFAE` (`ProbabilityTheory.tfae_arbitrage_multiAsset`).

**Main declarations**

- `ProbabilityTheory.singleStepStrategy`: single-asset, single-step trading strategy concentrated on `(i₀, k₀)`.
- `ProbabilityTheory.IsPredictableStrategy`: discrete-time predictability of risky holdings on horizon `N`.
- `ProbabilityTheory.IsEquivalentMartingaleMeasure`: equivalent martingale measure `Q` for `(S₀, S)` relative to `(ℱ, P)` on horizon `N`, with projections `isProbabilityMeasure`, `absolutelyContinuous_left`, `absolutelyContinuous_right`, `stronglyMeasurable_discountedAssetPrice`, `integrable_discountedAssetPrice`, `condExp_discountedAssetPrice`, and `mono`.
- `ProbabilityTheory.isArbitrage_portfolioWealth_iff_multiAssetGains`: equivalence between self-financing portfolio arbitrage and zero-cost discounted-gain arbitrage.
- `ProbabilityTheory.IsSelfFinancingPortfolio.exists_zero_cost_isArbitrage_of_nonpos`: upgrade of a nonpositive-initial-cost arbitrage to a zero-cost `TauCeti.Finance.IsArbitrage`.
- `ProbabilityTheory.tfae_arbitrage_multiAsset`: three-way `List.TFAE` equivalence between predictable zero-cost portfolio arbitrage, nonpositive-initial-cost portfolio arbitrage, and discounted-gain arbitrage.
- `ProbabilityTheory.exists_nontrivial_isPredictableStrategy`, `ProbabilityTheory.exists_nontrivial_not_isPredictableStrategy`, `ProbabilityTheory.exists_nontrivial_isEquivalentMartingaleMeasure`, `ProbabilityTheory.exists_nontrivial_not_isEquivalentMartingaleMeasure`: non-vacuity and non-tautology witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Vector-space closure of predictable strategies, characterization of martingales via single-step gains, and invariance of null sets under equivalent martingale measures. (28 declarations; Dalang, Morton & Willinger 1990; Harrison & Pliska 1981)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Dalang, Morton & Willinger 1990](https://doi.org/10.1080/17442509008833613), *Equivalent martingale measures and no-arbitrage in stochastic securities market models*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*


### Multi-Asset Martingale Gains, Easy FTAP I, and Fair-Coin Market Witnesses

`PaperLib.Probability.Finance.Defs.MartingaleGains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/Defs/MartingaleGains.lean) · 9 public theorems · 3 definitions · 384 lines

This module proves integrability, conditional-expectation, and mean-zero identities for multi-asset martingale trading gains, establishes the easy direction of the First Fundamental Theorem of Asset Pricing (existence of an equivalent martingale measure rules out arbitrage, under both zero and relaxed nonpositive initial cost), and provides nontrivial positive and negative fair-coin market witnesses on `Bool`.

**Main declarations**

- `ProbabilityTheory.integrable_multiAssetGains`: integrability of cumulative multi-asset gains.
- `ProbabilityTheory.condExp_multiAssetGains`: multi-asset martingale gains form a martingale.
- `ProbabilityTheory.integral_multiAssetGains`: multi-asset martingale gains have mean zero.
- `ProbabilityTheory.IsSelfFinancingPortfolio.condExp_discounted_wealth`: discounted wealth martingale representation for a self-financing portfolio.
- `ProbabilityTheory.IsEquivalentMartingaleMeasure.not_isArbitrage_multiAssetGains`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.not_isArbitrage_portfolio`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.not_arbitrage_of_initial_nonpos`: Easy FTAP I under zero and relaxed nonpositive initial cost.
- `ProbabilityTheory.exists_nontrivial_isEquivalentMartingaleMeasure_no_arbitrage`, `ProbabilityTheory.exists_nontrivial_not_isEquivalentMartingaleMeasure_arbitrage`: non-vacuity and non-tautology witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Zero-mean martingale property of discounted multi-asset gains under any equivalent martingale measure and consequent absence of arbitrage. (9 declarations; Dalang, Morton & Willinger 1990; Harrison & Pliska 1981)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Dalang, Morton & Willinger 1990](https://doi.org/10.1080/17442509008833613), *Equivalent martingale measures and no-arbitrage in stochastic securities market models*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*


### Multi-Asset Discrete-Time Markets, Self-Financing Portfolios, and Numéraire Invariance

`PaperLib.Probability.Finance.Defs.Portfolio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/Defs/Portfolio.lean) · 60 public theorems · 7 definitions · 715 lines

This module develops the foundational portfolio and trading-gains API for multi-asset discrete-time financial markets in the 0-indexed holding convention of `TauCeti.Finance.IsSelfFinancing`: given a numéraire price process `S₀ : ℕ → Ω → ℝ` and finitely many risky asset price processes `S : ι → ℕ → Ω → ℝ` (`[Fintype ι]`), a portfolio chooses at each date `k` a numéraire holding `b k : Ω → ℝ` and risky asset holdings `ϑ i k : Ω → ℝ` held over the period `(k, k + 1]`.

**Main declarations**

- `ProbabilityTheory.discountedAssetPrice`: numéraire-discounted risky asset price `S i n ω / S₀ n ω`.
- `ProbabilityTheory.portfolioCost`: date-`k` acquisition cost `b k ω * S₀ k ω + ∑ i, ϑ i k ω * S i k ω`.
- `ProbabilityTheory.portfolioPayoff`: date-`(k + 1)` liquidation value `b k ω * S₀ (k + 1) ω + ∑ i, ϑ i k ω * S i (k + 1) ω`.
- `ProbabilityTheory.portfolioWealth`: pre-rebalancing portfolio wealth process (`0 ↦ cost 0`, `k + 1 ↦ payoff k`).
- `ProbabilityTheory.IsSelfFinancingPortfolio`: pathwise self-financing condition on horizon `N`.
- `ProbabilityTheory.multiAssetGains`: cumulative multi-asset trading gains `∑ k ∈ Finset.range n, ∑ i, ϑ i k ω * (X i (k + 1) ω - X i k ω)`.
- `ProbabilityTheory.isSelfFinancingPortfolio_mul_iff`, `ProbabilityTheory.isSelfFinancingPortfolio_iff_discounted_wealth`, `ProbabilityTheory.IsSelfFinancingPortfolio.discounted_terminal_wealth_eq`: numéraire invariance and discounted wealth representation.
- `ProbabilityTheory.selfFinancingNumeraire`: unique numéraire holding completing `(v, ϑ)` to a self-financing portfolio (`portfolioCost_selfFinancingNumeraire_zero`, `isSelfFinancingPortfolio_selfFinancingNumeraire`, `IsSelfFinancingPortfolio.eq_selfFinancingNumeraire`, `portfolioWealth_selfFinancingNumeraire_div`, `portfolioWealth_selfFinancingNumeraire_eq`).
- `ProbabilityTheory.multiAssetGains_eq_sum_martingaleTransform`, `ProbabilityTheory.isSelfFinancingPortfolio_unique_iff`, `ProbabilityTheory.multiAssetGains_unique_eq_simpleGains`: bridges to `MeasureTheory.martingaleTransform`, `TauCeti.Finance.IsSelfFinancing`, and `TauCeti.Finance.simpleGains`.
- `ProbabilityTheory.exists_nontrivial_isSelfFinancingPortfolio`, `ProbabilityTheory.exists_nontrivial_not_isSelfFinancingPortfolio`: non-vacuity and non-tautology witnesses for `IsSelfFinancingPortfolio` on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Numéraire invariance of the self-financing condition and bijection between predictable risky holdings plus initial wealth and self-financing portfolios. (60 declarations; Harrison & Pliska 1981; Dalang, Morton & Willinger 1990)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Harrison & Pliska 1981](https://doi.org/10.1016/0304-4149(81)90026-0), *Martingales and stochastic integrals in the theory of continuous trading*; [Dalang, Morton & Willinger 1990](https://doi.org/10.1080/17442509008833613), *Equivalent martingale measures and no-arbitrage in stochastic securities market models*


### Fundamental Theorems of Asset Pricing on Finite Filtered Probability Spaces

`PaperLib.Probability.Finance.FundamentalTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/FundamentalTheorem.lean) · 33 public theorems · 8 definitions · 1,029 lines

This module establishes the First and Second Fundamental Theorems of Asset Pricing (FTAP I and FTAP II), the Law of One Price, and dynamic risk-neutral valuation on finite discrete-time markets, building strictly on the definitional API of `PaperLib.Probability.Finance.Defs` and Stiemke's theorem of the alternative (`Submodule.exists_pos_dotProduct_eq_zero_iff`) from `TauCeti.Geometry.Convex.Cone.Alternative`:

1. **Subspace of attainable discounted gains, replicable claims, completeness, and no-arbitrage**: `ProbabilityTheory.discountedGainSubmodule`, `ProbabilityTheory.IsAttainableClaim`, `ProbabilityTheory.IsCompleteMarket`, and `ProbabilityTheory.IsArbitrageFreeMarket`, together with self-financing replication, span-completeness, and orthant-intersection characterizations.
2. **Finite weight measures and orthogonality of martingale measures**: `ProbabilityTheory.finiteWeightMeasure`, its Dirac-sum evaluation, probability-measure and mutual-absolute-continuity characterizations, and the orthogonality criterion `ProbabilityTheory.isEquivalentMartingaleMeasure_finiteWeightMeasure_iff_ortho` identifying equivalent martingale measures with strictly positive probability vectors orthogonal to `discountedGainSubmodule`.
3. **First Fundamental Theorem of Asset Pricing and Law of One Price**: `ProbabilityTheory.isArbitrageFreeMarket_iff_exists_emm`, static replication uniqueness `ProbabilityTheory.eq_integral_of_attainable_under_emm` and `ProbabilityTheory.IsArbitrageFreeMarket.law_of_one_price`, and pointwise dynamic risk-neutral valuation `ProbabilityTheory.IsEquivalentMartingaleMeasure.discounted_wealth_eq_condExp`.
4. **Second Fundamental Theorem of Asset Pricing and Separating Market Witnesses**: `ProbabilityTheory.isCompleteMarket_iff_subsingleton_emm` and `ProbabilityTheory.isCompleteMarket_iff_existsUnique_emm`, paired with domain-authentic nontrivial witnesses exhibiting a complete single-period binomial market on `Bool` and an arbitrage-free incomplete single-period trinomial market on `Fin 3` admitting infinitely many distinct equivalent martingale measures.

**Main declarations**

- `ProbabilityTheory.discountedGainSubmodule`: linear subspace `K_N ≤ (Ω → ℝ)` of terminal discounted gains generated by predictable risky strategies.
- `ProbabilityTheory.IsAttainableClaim`: contingent claims replicable as `c + G_N(ϑ, X)` in discounted units (`isAttainableClaim_iff_exists_selfFinancingPortfolio`).
- `ProbabilityTheory.IsCompleteMarket`: market completeness (`isCompleteMarket_iff_sup_eq_top`).
- `ProbabilityTheory.IsArbitrageFreeMarket`: absence of predictable zero-cost discounted-gain arbitrage (`isArbitrageFreeMarket_iff_forall_portfolio`, `isArbitrageFreeMarket_iff_forall_nonneg_eq_zero`).
- `ProbabilityTheory.finiteWeightMeasure`: finite weighted Dirac sum `∑ ω, ENNReal.ofReal (q ω) • Measure.dirac ω`.
- `ProbabilityTheory.isEquivalentMartingaleMeasure_finiteWeightMeasure_iff_ortho`: orthogonality characterization `IsEquivalentMartingaleMeasure ℱ P (finiteWeightMeasure q) N S₀ S ↔ ∀ g ∈ discountedGainSubmodule ℱ N S₀ S, q ⬝ᵥ g = 0`.
- `ProbabilityTheory.isArbitrageFreeMarket_iff_exists_emm`: First Fundamental Theorem of Asset Pricing (Dalang--Morton--Willpirger / Harrison--Pliska on finite spaces).
- `ProbabilityTheory.eq_integral_of_attainable_under_emm`, `ProbabilityTheory.IsArbitrageFreeMarket.law_of_one_price`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.discounted_wealth_eq_condExp`: Law of One Price and dynamic risk-neutral valuation.
- `ProbabilityTheory.isCompleteMarket_iff_subsingleton_emm`, `ProbabilityTheory.isCompleteMarket_iff_existsUnique_emm`: Second Fundamental Theorem of Asset Pricing.
- `ProbabilityTheory.exists_nontrivial_complete_binomial_market`, `ProbabilityTheory.exists_nontrivial_incomplete_trinomial_market`: nontrivial complete (`Bool`) and incomplete (`Fin 3`) market witnesses.

**Literature-linked results**

- *theorem, exact match* — First and second fundamental theorems of asset pricing on finite probability spaces: equivalence of no-arbitrage with existence of an EMM and completeness with uniqueness of the EMM. (33 declarations; Dalang, Morton & Willinger 1990; Delbaen & Schachermayer 1994)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Dalang, Morton & Willinger 1990](https://doi.org/10.1080/17442509008833613), *Equivalent martingale measures and no-arbitrage in stochastic securities market models*; [Delbaen & Schachermayer 1994](https://doi.org/10.1007/bf01450498), *A general version of the fundamental theorem of asset pricing*


### Closed-Form Kelly Portfolios: Horse-Race KL Identity and Binary Kelly Formula

`PaperLib.Probability.Finance.KellyPortfolio.ClosedForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/KellyPortfolio/ClosedForm.lean) · 23 public theorems · 4 definitions · 528 lines

This module establishes the two canonical closed-form solutions for log-optimal (Kelly) portfolios along with nontrivial separation witnesses:

1. **Arrow–Debreu horse-race market and Kullback–Leibler suboptimality (`\label{thm:fin-kelly-numeraire-and-kl}`)**:
- `ProbabilityTheory.horseRaceReturn`: diagonal Arrow–Debreu / horse-race payoff matrix, admissible domain characterization (`ProbabilityTheory.isAdmissibleKellyPortfolio_horseRaceReturn_iff`), log-optimality (`ProbabilityTheory.isLogOptimalPortfolio_horseRaceReturn`, `ProbabilityTheory.expectedLogGrowth_horseRaceReturn_le`) and strict uniqueness (`ProbabilityTheory.expectedLogGrowth_horseRaceReturn_eq_iff`) of proportional betting, and the exact Kullback–Leibler suboptimality identity (`ProbabilityTheory.ofReal_expectedLogGrowth_horseRaceReturn_sub_eq_klDiv`) against `InformationTheory.klDiv`.
2. **Closed-form binary Kelly formula and `[Nontrivial]` separation witnesses (`\label{thm:fin-kelly-numeraire-and-kl}`)**:
- `ProbabilityTheory.binaryKellyFraction`, `ProbabilityTheory.binaryKellyPortfolio`, `ProbabilityTheory.binaryBetReturn`: closed-form binary Kelly fraction $f^* = (p b - (1 - p) a) / (a b)$ on `Bool`, log-admissible domain characterization, sharp optimality and uniqueness including full loss $a = 1$ (`ProbabilityTheory.admissible_expectedLogGrowth_binaryBetReturn_le_and_eq_iff`, `ProbabilityTheory.isLogOptimalPortfolio_binaryKellyPortfolio`), strict suboptimality of pure cash (`ProbabilityTheory.not_isLogOptimalPortfolio_cash_binaryBetReturn`), and `[Nontrivial]` positive and negative separation witnesses for `ProbabilityTheory.IsLogOptimalPortfolio`.

**Main declarations**

- `ProbabilityTheory.horseRaceReturn`, `ProbabilityTheory.isAdmissibleKellyPortfolio_horseRaceReturn_iff`, `ProbabilityTheory.ofReal_expectedLogGrowth_horseRaceReturn_sub_eq_klDiv`, `ProbabilityTheory.expectedLogGrowth_horseRaceReturn_le`, `ProbabilityTheory.expectedLogGrowth_horseRaceReturn_eq_iff`, `ProbabilityTheory.isLogOptimalPortfolio_horseRaceReturn`
- `ProbabilityTheory.binaryKellyFraction`, `ProbabilityTheory.binaryKellyPortfolio`, `ProbabilityTheory.binaryBetReturn`, `ProbabilityTheory.isAdmissibleKellyPortfolio_binaryBetReturn_iff`, `ProbabilityTheory.admissible_expectedLogGrowth_binaryBetReturn_le_and_eq_iff`, `ProbabilityTheory.isLogOptimalPortfolio_binaryKellyPortfolio`, `ProbabilityTheory.not_isLogOptimalPortfolio_cash_binaryBetReturn`, `ProbabilityTheory.exists_nontrivial_isLogOptimalPortfolio`, `ProbabilityTheory.exists_nontrivial_not_isLogOptimalPortfolio`

**Literature-linked results**

- *theorem, exact match* — Exact Kelly proportional betting optimality in horse-race markets with Kullback-Leibler divergence excess growth rate and closed-form binary Kelly fraction. (23 declarations; Kelly 1956; Algoet & Cover 1988)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Kelly 1956](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x), *A New Interpretation of Information Rate*; [Algoet & Cover 1988](https://doi.org/10.1214/aop/1176991793), *Asymptotic Optimality and Asymptotic Equipartition Properties of Log-Optimum Investment*


### Log-Optimal Kelly Portfolios and the Bell–Cover–Kelly Kuhn–Tucker Criterion

`PaperLib.Probability.Finance.KellyPortfolio.Optimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/KellyPortfolio/Optimality.lean) · 38 public theorems · 8 definitions · 770 lines

This module develops the single-period theory of log-optimal (Kelly) portfolio selection and the Bell–Cover–Kelly Kuhn–Tucker optimality characterization:

1. **Simplex portfolios, gross returns, and log-growth rates (`\label{def:fin-kelly-growth}`)**:
- `ProbabilityTheory.portfolioGrossReturn` and `ProbabilityTheory.portfolioLogGrowth`: single-period gross return $\sum_{i \in \iota} w_i R_i(\omega)$ and pointwise log-growth rate $\log(\sum_{i \in \iota} w_i R_i(\omega))$ of a portfolio weight vector $w : \iota \to \mathbb{R}$ against gross asset returns $R : \iota \to \Omega \to \mathbb{R}$, with point-mass evaluation, convex-combination linearity, and strict positivity on `ProbabilityTheory.IsProbDist`.
- `ProbabilityTheory.expectedLogGrowth`, `ProbabilityTheory.IntegrableLogGrowth`, `ProbabilityTheory.IsAdmissibleKellyPortfolio`, and `ProbabilityTheory.IsLogOptimalPortfolio`: expected logarithmic growth rate, Bochner integrability, the log-admissible domain $\Delta_+(\iota, R, P)$, and log-optimality over $\Delta_+(\iota, R, P)$ (coinciding with `ProbabilityTheory.IsProbDist` and `Convexity.StdSimplex ℝ ι` when asset returns are almost everywhere strictly positive and log-integrable).
2. **Concavity and the Bell–Cover–Kelly Kuhn–Tucker optimality theorem (`\label{thm:fin-kelly-kuhn-tucker}`)**:
- `ProbabilityTheory.convex_setOf_isAdmissibleKellyPortfolio`, `ProbabilityTheory.concaveOn_admissible_expectedLogGrowth`, `ProbabilityTheory.concaveOn_expectedLogGrowth`, and `ProbabilityTheory.concaveOn_stdSimplex_expectedLogGrowth`: convexity of the log-admissible simplex domain and concavity of `ProbabilityTheory.expectedLogGrowth`.
- `ProbabilityTheory.admissible_expectedLogGrowth_sub_le_integral_div_sub_one` and `ProbabilityTheory.expectedLogGrowth_sub_le_integral_div_sub_one`: fundamental log-return inequality bounding $g(w) - g(w^*)$ by $\sum_i w_i \mathbb{E}[R_i / G(w^*)] - 1$.
- `ProbabilityTheory.admissible_expectedLogGrowth_le_iff_integral_div_le_one` and `ProbabilityTheory.isLogOptimalPortfolio_iff_integral_div_le_one`: full two-way Bell–Cover–Kelly Kuhn–Tucker characterization $w^*$ is log-optimal if and only if $\int_\Omega (R_i / G(w^*))\,\mathrm{d}P \le 1$ for every asset $i$, proved via dominated convergence of directional difference quotients toward simplex vertices.
- `ProbabilityTheory.admissible_integral_div_eq_one_of_pos` and `ProbabilityTheory.IsLogOptimalPortfolio.integral_div_eq_one_of_pos`: active-asset Kuhn–Tucker equality $\int_\Omega (R_i / G(w^*))\,\mathrm{d}P = 1$ whenever $w^*_i > 0$.

**Main declarations**

- `ProbabilityTheory.portfolioGrossReturn`, `ProbabilityTheory.portfolioLogGrowth`, `ProbabilityTheory.IntegrableLogGrowth`, `ProbabilityTheory.IsAdmissibleKellyPortfolio`, `ProbabilityTheory.expectedLogGrowth`, `ProbabilityTheory.IsLogOptimalPortfolio`
- `ProbabilityTheory.convex_setOf_isProbDist`, `ProbabilityTheory.convex_setOf_isAdmissibleKellyPortfolio`, `ProbabilityTheory.concaveOn_admissible_expectedLogGrowth`, `ProbabilityTheory.concaveOn_expectedLogGrowth`, `ProbabilityTheory.concaveOn_stdSimplex_expectedLogGrowth`
- `ProbabilityTheory.admissible_expectedLogGrowth_sub_le_integral_div_sub_one`, `ProbabilityTheory.admissible_expectedLogGrowth_le_iff_integral_div_le_one`, `ProbabilityTheory.admissible_integral_div_eq_one_of_pos`, `ProbabilityTheory.expectedLogGrowth_sub_le_integral_div_sub_one`, `ProbabilityTheory.isLogOptimalPortfolio_iff_integral_div_le_one`, `ProbabilityTheory.IsLogOptimalPortfolio.integral_div_eq_one_of_pos`
- `ProbabilityTheory.exists_nontrivial_integrableLogGrowth`, `ProbabilityTheory.exists_nontrivial_not_integrableLogGrowth`, `ProbabilityTheory.exists_nontrivial_isAdmissibleKellyPortfolio`, `ProbabilityTheory.exists_nontrivial_not_isAdmissibleKellyPortfolio`

**Literature-linked results**

- *theorem, exact match* — Concavity of expected log-growth and Bell-Cover-Algoet necessary and sufficient Kuhn-Tucker condition `E[R_i / R_{w*}] <= 1` for Kelly optimality. (38 declarations; Algoet & Cover 1988; Kelly 1956; Bell & Cover 1980)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Algoet & Cover 1988](https://doi.org/10.1214/aop/1176991793), *Asymptotic Optimality and Asymptotic Equipartition Properties of Log-Optimum Investment*; [Kelly 1956](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x), *A New Interpretation of Information Rate*; [Bell & Cover 1980](https://doi.org/10.1287/moor.5.2.161), *Competitive Optimality of Logarithmic Investment*


### Compounded Kelly Portfolio Wealth and Numéraire Supermartingale Property

`PaperLib.Probability.Finance.KellyPortfolio.Supermartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/KellyPortfolio/Supermartingale.lean) · 11 public theorems · 1 definitions · 306 lines

This module develops multi-period self-financing compounded portfolio wealth and the numéraire supermartingale theorem for log-optimal (Kelly) portfolios:

1. **Compounded portfolio wealth**:
- `ProbabilityTheory.compoundedPortfolioWealth`: multi-period self-financing compounded wealth $W_n(w, R)(\omega) = \prod_{k < n} \sum_i w_k(\omega)_i R_{k + 1, i}(\omega)$ starting from unit initial wealth $W_0 = 1$, with explicit product expansion, nonnegativity, strict positivity, and adaptedness (`ProbabilityTheory.stronglyAdapted_compoundedPortfolioWealth`).
2. **Numéraire supermartingale and universal Markov tail bound**:
- `ProbabilityTheory.supermartingale_compoundedPortfolioWealth_div` and `ProbabilityTheory.supermartingale_compoundedPortfolioWealth_div_of_finite`: under the conditional Kuhn–Tucker bound $\mathbb{E}[R_{n + 1, i} / G(w^*_n) \mid \mathcal{F}_n] \le 1$, the wealth ratio $W_n(w, R) / W_n(w^*, R)$ is a nonnegative supermartingale with expectation at most $1$ (`ProbabilityTheory.integral_compoundedPortfolioWealth_div_le_one`) and universal Markov tail bound $P(W_n(w, R) / W_n(w^*, R) \ge c) \le 1 / c$ (`ProbabilityTheory.measureReal_compoundedPortfolioWealth_div_ge_le`).

**Main declarations**

- `ProbabilityTheory.compoundedPortfolioWealth`, `ProbabilityTheory.compoundedPortfolioWealth_eq_prod`, `ProbabilityTheory.compoundedPortfolioWealth_pos`, `ProbabilityTheory.stronglyAdapted_compoundedPortfolioWealth`
- `ProbabilityTheory.supermartingale_compoundedPortfolioWealth_div`, `ProbabilityTheory.supermartingale_compoundedPortfolioWealth_div_of_finite`, `ProbabilityTheory.integral_compoundedPortfolioWealth_div_le_one`, `ProbabilityTheory.measureReal_compoundedPortfolioWealth_div_ge_le`

**Literature-linked results**

- *theorem, exact match* — Supermartingale property of any admissible wealth process discounted by the Kelly numéraire portfolio and almost sure asymptotic growth rate dominance. (11 declarations; Algoet & Cover 1988; Bell & Cover 1980)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Algoet & Cover 1988](https://doi.org/10.1214/aop/1176991793), *Asymptotic Optimality and Asymptotic Equipartition Properties of Log-Optimum Investment*; [Bell & Cover 1980](https://doi.org/10.1287/moor.5.2.161), *Competitive Optimality of Logarithmic Investment*


### Constant-Function Market Makers, Reserve Grids, and Order-Statistics Dispersion

`PaperLib.Probability.Finance.MarketMaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/MarketMaker.lean) · 68 public theorems · 18 definitions · 1,046 lines

Flags: 4 formalization caveats

This module develops a foundational mathematical framework for two-asset constant-function market makers (CFMMs), finite reserve grids, discrete and marginal exchange rates, fee-adjusted slippage decompositions, constant-product market maker (CPMM) instantiations, and bivariate order-statistics dispersion under location-scale families.

**Main declarations**

- `ProbabilityTheory.ConstantFunctionMarketMaker`, `ProbabilityTheory.IsCFMM`, `ProbabilityTheory.ConstantFunctionMarketMaker.levelFun_strictAntiOn`: two-asset CFMM interface (`tradingFun`, `depth`, `levelFun`) and strict antitonicity of the level curve on `(0, ∞)`.
- `ProbabilityTheory.ReserveGrid`, `ProbabilityTheory.IsReserveGrid`, `ProbabilityTheory.ReserveGrid.pos`, `ProbabilityTheory.ConstantFunctionMarketMaker.reserveX_strictAnti`: strictly increasing positive risky-asset reserve grids and induced strictly decreasing numéraire reserves.
- `ProbabilityTheory.ReserveGrid.stepDelta`, `ProbabilityTheory.ReserveGrid.stepDelta_pos`, `ProbabilityTheory.ConstantFunctionMarketMaker.marginalRate`, `ProbabilityTheory.ConstantFunctionMarketMaker.buyRate`, `ProbabilityTheory.ConstantFunctionMarketMaker.sellRate`, `ProbabilityTheory.ConstantFunctionMarketMaker.buyRateAt`, `ProbabilityTheory.ConstantFunctionMarketMaker.sellRateAt`, `ProbabilityTheory.ReserveGrid.buyDeltaAt`, `ProbabilityTheory.ReserveGrid.sellDeltaAt`, `ProbabilityTheory.ConstantFunctionMarketMaker.buyRateAt_succ_eq_sellRateAt`, `ProbabilityTheory.ConstantFunctionMarketMaker.sellRate_lt_marginalRate_lt_buyRate`, `ProbabilityTheory.ConstantFunctionMarketMaker.tendsto_buySlope_zero`, `ProbabilityTheory.ConstantFunctionMarketMaker.tendsto_sellSlope_zero`: discrete grid quotes, adjacency identity, strict convexity bid--mid--ask ordering, and infinitesimal spread limits.
- `ProbabilityTheory.feeBuyRate`, `ProbabilityTheory.feeSellRate`, `ProbabilityTheory.buySlippage_eq_convexity_add_fee`, `ProbabilityTheory.sellSlippage_eq_convexity_add_fee`: fee-adjusted quotes and additive convexity-plus-fee slippage decompositions.
- `ProbabilityTheory.cpmmMarketMaker`, `ProbabilityTheory.isCFMM_cpmmMarketMaker`, `ProbabilityTheory.strictConvexOn_cpmmMarketMaker`, `ProbabilityTheory.marginalRate_cpmmMarketMaker`, `ProbabilityTheory.cpmmPriceGrid`, `ProbabilityTheory.isReserveGrid_cpmmPriceGrid`, `ProbabilityTheory.marginalRate_cpmmPriceGrid`, `ProbabilityTheory.buyRate_cpmmPriceGrid`: constant-product market maker (`x * y = p ^ 2`), constant-price-step reserve grid, and geometric-mean discrete execution rates.
- `ProbabilityTheory.integral_min_locationScale`, `ProbabilityTheory.integral_max_locationScale`, `ProbabilityTheory.strictAntiOn_integral_min_locationScale`, `ProbabilityTheory.strictMonoOn_integral_max_locationScale`, `ProbabilityTheory.exists_iid_twoPoint_variance_lt_and_integral_min_lt`: location-scale bivariate minimum and maximum expectation formulas, strict scale monotonicity, and a `Bool × Bool` product-PMF witness separating variance ordering from expected-minimum ordering across general i.i.d. zero-mean laws.

**Literature-linked results**

- *theorem, close match* — Convexity of the reserve level curve, bid-ask ordering around marginal spot price, absence of round-trip arbitrage, and constant-product Uniswap specialization. (68 declarations; Angeris, Kao, Chiang et al. 2020; Angeris, Evans, Chitra & Boyd 2022)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Angeris, Kao, Chiang et al. 2020](https://doi.org/10.21428/58320208.c9738e64), *An Analysis of Uniswap markets*; [Angeris, Evans, Chitra & Boyd 2022](https://doi.org/10.1145/3490486.3538336), *Optimal Routing for Constant Function Market Makers*


### Discounted American Contingent Claims and Merton's No-Early-Exercise Theorem

`PaperLib.Probability.Finance.Superhedging.AmericanOption` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/Superhedging/AmericanOption.lean) · 13 public theorems · 6 definitions · 485 lines

This module develops discrete-time valuation of American contingent claims via finite-horizon Snell envelopes (`ProbabilityTheory.discountedAmericanValue`), proves conditional and expected Bellman optimal stopping attainment, establishes Merton's theorem equating the discounted American call value almost everywhere with the European call martingale `Q[(S_N - K)⁺ / S₀_N | ℱ n]` for any nondecreasing positive numéraire and martingale `S / S₀`, and provides a nontrivial two-period CRR American put witness on `Fin 2 → Bool` where early exercise strictly beats holding (`12 < 20`).

**Main declarations**

- `ProbabilityTheory.discountedAmericanValue`, `ProbabilityTheory.discountedAmericanValue_def`, `ProbabilityTheory.discountedAmericanValue_self`, `ProbabilityTheory.discountedAmericanValue_of_ge`, `ProbabilityTheory.discountedAmericanValue_of_lt`, `ProbabilityTheory.le_discountedAmericanValue`.
- `ProbabilityTheory.condExp_stoppedValue_ae_le_discountedAmericanValue`, `ProbabilityTheory.condExp_stoppedValue_firstOptimalStoppingTime_eq_discountedAmericanValue`, `ProbabilityTheory.isGreatest_integral_discountedAmerican_stoppedValue`.
- `ProbabilityTheory.condExp_discounted_callPayoff_ae_ge`, `ProbabilityTheory.discountedAmericanValue_callPayoff_ae_eq`, `ProbabilityTheory.integral_americanCall_zero_eq`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.integral_americanCall_zero_eq`.
- `ProbabilityTheory.exists_nontrivial_americanPut_early_exercise_strict`.

**Literature-linked results**

- *theorem, exact match* — Smallest supermartingale majorant property of the discounted American value process, Doob decomposition, and optimal stopping time characterization. (13 declarations; Snell 1952; El Karoui & Quenez 1995)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Snell 1952](https://doi.org/10.1090/s0002-9947-1952-0050209-9), *Applications of Martingale System Theorems*; [El Karoui & Quenez 1995](https://doi.org/10.1137/s0363012992232579), *Dynamic Programming and Pricing of Contingent Claims in an Incomplete Market*


### Superhedging and Subhedging Prices, Weak Duality, and Risk-Measure Coherence

`PaperLib.Probability.Finance.Superhedging.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/Superhedging/Basic.lean) · 34 public theorems · 4 definitions · 411 lines

Flags: 2 formalization caveats

This module defines discrete-time superhedging and subhedging cost sets and prices for discounted contingent claims in a multi-asset market, establishes their basic order, scaling, translation, and negation-symmetry API, proves weak duality under any equivalent martingale measure on both general and finite measurable spaces, and proves that the superhedging price functional is a coherent (and hence convex) risk measure (`ProbabilityTheory.IsCoherentRiskMeasure`, `ProbabilityTheory.IsConvexRiskMeasure`) on any arbitrage-free finite market.

**Main declarations**

- `ProbabilityTheory.superhedgingCosts`, `ProbabilityTheory.subhedgingCosts`, `ProbabilityTheory.superhedgingPrice`, `ProbabilityTheory.subhedgingPrice`, `ProbabilityTheory.subhedgingPrice_eq_neg_superhedgingPrice_neg`.
- `ProbabilityTheory.IsEquivalentMartingaleMeasure.integral_le_of_superhedge`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.le_integral_of_subhedge`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.integral_le_of_mem_superhedgingCosts`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.le_integral_of_mem_subhedgingCosts`.
- `ProbabilityTheory.superhedgingCosts_nonempty`, `ProbabilityTheory.subhedgingCosts_nonempty`, `ProbabilityTheory.bddBelow_superhedgingCosts`, `ProbabilityTheory.bddAbove_subhedgingCosts`.
- `ProbabilityTheory.IsEquivalentMartingaleMeasure.integral_le_superhedgingPrice`, `ProbabilityTheory.IsEquivalentMartingaleMeasure.subhedgingPrice_le_integral`, `ProbabilityTheory.subhedgingPrice_le_superhedgingPrice`.
- `ProbabilityTheory.superhedgingPrice_zero`, `ProbabilityTheory.superhedgingPrice_mono`, `ProbabilityTheory.superhedgingPrice_add_const`, `ProbabilityTheory.superhedgingPrice_smul_of_nonneg`, `ProbabilityTheory.superhedgingPrice_add_le`, `ProbabilityTheory.isCoherentRiskMeasure_superhedgingPrice`, `ProbabilityTheory.isConvexRiskMeasure_superhedgingPrice`.

**Literature-linked results**

- *theorem, exact match* — Sublinearity, cash-translation invariance, monotonicity, ordering `subhedgingPrice <= E_Q[H] <= superhedgingPrice` for every EMM `Q`, and equality on attainable claims. (34 declarations; El Karoui & Quenez 1995; Bouchard & Nutz 2015)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [El Karoui & Quenez 1995](https://doi.org/10.1137/s0363012992232579), *Dynamic Programming and Pricing of Contingent Claims in an Incomplete Market*; [Bouchard & Nutz 2015](https://doi.org/10.1214/14-aap1011), *Arbitrage and duality in nondominated discrete-time models*


### Strong Superhedging Duality, Primal Attainment, and Replicability

`PaperLib.Probability.Finance.Superhedging.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Finance/Superhedging/Duality.lean) · 9 public theorems · 4 definitions · 555 lines

This module proves strong Farkas superhedging and subhedging duality on finite discrete-time markets with full-support physical measure `P`, primal attainment (`IsLeast` and `IsGreatest`) of the superhedging and subhedging prices, the three-way replicability `List.TFAE` equating predictable replication, equality of subhedging and superhedging prices, and constancy of risk-neutral expectation across all equivalent martingale measures, and a nontrivial incomplete- market separation witness on `Fin 3`.

**Main declarations**

- `ProbabilityTheory.superhedgingPrice_eq_sSup_emm`, `ProbabilityTheory.subhedgingPrice_eq_sInf_emm`.
- `ProbabilityTheory.superhedgingPrice_mem_superhedgingCosts`, `ProbabilityTheory.isLeast_superhedgingCosts`, `ProbabilityTheory.subhedgingPrice_mem_subhedgingCosts`, `ProbabilityTheory.isGreatest_subhedgingCosts`.
- `ProbabilityTheory.tfae_replicable_discounted_claim`, `ProbabilityTheory.exists_predictable_eq_iff_subhedgingPrice_eq_superhedgingPrice`.
- `ProbabilityTheory.exists_nontrivial_subhedgingPrice_lt_superhedgingPrice`.

**Literature-linked results**

- *theorem, exact match* — Superhedging duality `superhedgingPrice = sup_Q E_Q[H]` and subhedging duality `subhedgingPrice = inf_Q E_Q[H]` over equivalent martingale measures in finite discrete-time markets. (9 declarations; El Karoui & Quenez 1995; Bouchard & Nutz 2015)

**Sources**: [Capiński, Kopp & Traple 2012](https://doi.org/10.1017/cbo9781139017367), *Stochastic Calculus for Finance*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [El Karoui & Quenez 1995](https://doi.org/10.1137/s0363012992232579), *Dynamic Programming and Pricing of Contingent Claims in an Incomplete Market*; [Bouchard & Nutz 2015](https://doi.org/10.1214/14-aap1011), *Arbitrage and duality in nondominated discrete-time models*


