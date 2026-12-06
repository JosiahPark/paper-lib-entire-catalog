# Affine Term Structure

Area `PaperLib.Probability.AffineTermStructure` of DeepMind's PaperLib: 21 modules, 260 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 33 | Nonnegative Càdlàg Markov Families, Discounted Bonds, and Conservative CBI Realizations |
| `Characterization` | 11 | Characterization and Realization Theorems for Conservative CBI Processes |
| `Conservativeness` | 7 | Kawazu–Watanabe Conservativeness Criterion for CBI Parameters |
| `Mechanisms` | 71 | Conservative CBI Generators, Characteristic Mechanisms, and Parameter Identifiability |
| `Riccati` | 8 | Global Riccati Well-Posedness and Marginal Uniqueness for Conservative CBI Processes |
| `RiccatiLevy/BernsteinFlow` | 23 | Bernstein Regularity of the Conservative CBI Riccati Semiflow |
| `RiccatiLevy/BondGenerator` | 6 | Right-Differentiability and Continuity of Bond Infinitesimal Mechanisms |
| `RiccatiLevy/BondMartingale` | 1 | Duhamel Undiscounting and Exponential-Test Martingale Problem |
| `RiccatiLevy/BondSemigroup` | 19 | Analytic Discounted Semiflow of One-Factor Affine Bond Markets |
| `RiccatiLevy/BondTimeCont` | 9 | Spatial Derivatives and Time Continuity of Discounted Bond Cumulants |
| `RiccatiLevy/CadlagModification` | 7 | Measurable Skorokhod Modification for Conservative CBI Raw Laws |
| `RiccatiLevy/CoreApprox` | 2 | Exponential-Hull Core Extension for CBI Martingale Problems |
| `RiccatiLevy/DiffMonotone` | 6 | Bernstein Immigration Recovery and Complete Monotonicity of Second Differences |
| `RiccatiLevy/DiscountShift` | 2 | Conditional Discount-Laplace Shift and Canonical Bond Martingales |
| `RiccatiLevy/FeynmanKac` | 2 | Feynman–Kac Riccati Pricing for CBI Martingale Problems |
| `RiccatiLevy/GeneratorRecovery` | 2 | Lévy–Khintchine Parameter Recovery and Filipović's Bond Market Characterization |
| `RiccatiLevy/MarkovExtension` | 17 | Kolmogorov Markov Extension and Exponential Martingales for Conservative CBI Semigroups |
| `RiccatiLevy/PathRealization` | 2 | Universe-Polymorphic Skorokhod Realization of Conservative CBI Families |
| `RiccatiLevy/PicardBernstein` | 7 | Integral Closure and Picard Iteration for Bernstein Riccati Flows |
| `RiccatiLevy/TransitionSemigroup` | 18 | Conservative CBI Markov Transition Semigroup |
| `Stationary` | 7 | Generalized Riccati Equations and Stationary Limit Laws for Conservative CBI Processes |

### Nonnegative Càdlàg Markov Families, Discounted Bonds, and Conservative CBI Realizations

`PaperLib.Probability.AffineTermStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/Basic.lean) · 33 public theorems · 9 definitions · 900 lines

Flags: 1 formalization caveat

Building on `PaperLib.Probability.AffineTermStructure.Mechanisms`, this module formalizes the probabilistic and Markov-family foundations:

1. **Nonnegative càdlàg Markov families, discounted bonds, and conservative CBI families**: `IsNonnegCadlagMarkovFamily`, `discountedBondProcess` (bridged at maturity to `TauCeti.Finance.bondPrice`), `GeneratesAffineBondMarket`, `IsConservativeCBIFamily`, adaptedness of discounted bond processes (`stronglyAdapted_discountedBondProcess`), and exponential bond martingality from Riccati exponents (`IsConservativeCBIFamily.martingale_discountedBondProcess_of_condExp`).
2. **Deterministic affine realizations and hypothesis-sharpness counterexamples**: `expIntFactor`, `detAffineTraj`, `detAffineRate`, positive base-case realizations (`isConservativeCBIFamily_deterministic`, `generatesAffineBondMarket_deterministic`), sharpness of immigration drift nonnegativity (`detAffineTraj_zero_neg_of_neg`), and sharpness of drift affinity via the smooth nonnegative Markov family solving $R' = -R^2$ (`quadDetRate`, `isNonnegCadlagMarkovFamily_quadDetRate`, `not_generatesAffineBondMarket_quadDetRate`).

**Main declarations**

- `ProbabilityTheory.IsNonnegCadlagMarkovFamily`, `ProbabilityTheory.discountedBondProcess`, `ProbabilityTheory.discountedBondProcess_at_maturity_eq_inv_bondPrice`, `ProbabilityTheory.GeneratesAffineBondMarket`, `ProbabilityTheory.IsConservativeCBIFamily`, `ProbabilityTheory.stronglyAdapted_discountedBondProcess`, `ProbabilityTheory.IsConservativeCBIFamily.martingale_discountedBondProcess_of_condExp`.
- `ProbabilityTheory.expIntFactor`, `ProbabilityTheory.detAffineTraj`, `ProbabilityTheory.detAffineRate`, `ProbabilityTheory.isConservativeCBIFamily_deterministic`, `ProbabilityTheory.generatesAffineBondMarket_deterministic`, `ProbabilityTheory.detAffineTraj_zero_neg_of_neg`, `ProbabilityTheory.quadDetRate`, `ProbabilityTheory.isNonnegCadlagMarkovFamily_quadDetRate`, `ProbabilityTheory.not_generatesAffineBondMarket_quadDetRate`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*


### Characterization and Realization Theorems for Conservative CBI Processes

`PaperLib.Probability.AffineTermStructure.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/Characterization.lean) · 11 public theorems · 2 definitions · 256 lines

This module formalizes, proving the characterization and realization theorems of Kawazu–Watanabe (1971), Filipović (2001), Dawson–Li (2006, 2012), and Fu–Li (2010) on the canonical carriers of `PaperLib.Probability.AffineTermStructure.Mechanisms`, `PaperLib.Probability.AffineTermStructure.Basic`, and `PaperLib.Probability.AffineTermStructure.Riccati`:

1. **Stochastic continuity and Feller regularity predicates**: `IsStochasticallyContinuousNonnegMarkov` and `IsFellerNonnegMarkov`, together with deterministic affine positive base-case witnesses (`isStochasticallyContinuousNonnegMarkov_detAffineRate`, `isFellerNonnegMarkov_detAffineRate`) and a Feller decay sharpness counterexample (`not_isFellerNonnegMarkov_const_zero`).
2. **Characterization and realization theorems**:
- `filipovic_affine_bond_market_iff_cbi`: equivalence between affine bond markets (with true martingale discounted bonds) and conservative CBI families for stochastically continuous, Feller nonnegative càdlàg Markov families, with unique parameter recovery.
- `dawson_li_conservative_cbi_realization`: existence of a stochastically continuous, Feller conservative CBI family generating an affine bond market for every conservative admissible `CBIParams`.
3. **Corollaries**:
- `exists_conservativeCBIFamily_of_cbiParams` and `exists_martingale_discountedBondProcess_of_cbiParams`.

**Main declarations**

- `ProbabilityTheory.IsStochasticallyContinuousNonnegMarkov`, `ProbabilityTheory.IsFellerNonnegMarkov`, `ProbabilityTheory.isStochasticallyContinuousNonnegMarkov_detAffineRate`, `ProbabilityTheory.isFellerNonnegMarkov_detAffineRate`, `ProbabilityTheory.not_isFellerNonnegMarkov_const_zero`.
- `ProbabilityTheory.filipovic_affine_bond_market_iff_cbi`, `ProbabilityTheory.dawson_li_conservative_cbi_realization`, `ProbabilityTheory.exists_conservativeCBIFamily_of_cbiParams`, `ProbabilityTheory.exists_martingale_discountedBondProcess_of_cbiParams`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*


### Kawazu–Watanabe Conservativeness Criterion for CBI Parameters

`PaperLib.Probability.AffineTermStructure.Conservativeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/Conservativeness.lean) · 7 public theorems · 1 definitions · 319 lines

This module defines the Kawazu–Watanabe / Grey conservativeness (non-explosion) criterion `CBIParams.IsConservative` ($\int_{(0, \varepsilon)} (\max(0, \mathcal{R}_P(y)))^{-1} \,\mathrm{d}y = \infty$ for every $\varepsilon > 0$), proves that finite large-jump first moment ($\int_{(1, \infty)} y\,\mu(\mathrm{d}y) < \infty$) implies conservativeness, establishes conservativeness for `CBIParams.zero`, `CBIParams.deterministic`, and `CBIParams.cir`, and constructs an explicit non-conservative heavy-tailed parameter tuple `exists_not_isConservative_cbiParams` ($\mu(\mathrm{d}z) = z^{-3/2}\mathbf{1}_{(1, \infty)}(z) \,\mathrm{d}z$).

**Main declarations**

- `ProbabilityTheory.CBIParams.IsConservative`, `ProbabilityTheory.CBIParams.isConservative_of_integrableOn_Ioi_one`, `ProbabilityTheory.CBIParams.isConservative_zero`, `ProbabilityTheory.CBIParams.isConservative_deterministic`, `ProbabilityTheory.CBIParams.isConservative_cir`, `ProbabilityTheory.exists_not_isConservative_cbiParams`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Conservative CBI Generators, Characteristic Mechanisms, and Parameter Identifiability

`PaperLib.Probability.AffineTermStructure.Mechanisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/Mechanisms.lean) · 71 public theorems · 11 definitions · 1,413 lines

This module formalizes the analytical generator and characteristic-mechanism theory of conservative continuous-state branching processes with immigration (CBI processes) on $[0, \infty)$:

1. **Spectrally positive and subordinator Lévy-measure bridges**: exact equivalences identifying `IsSpectrallyPositiveLevyMeasure` and `IsSubordinatorLevyMeasure` with concentration on $(0, \infty)$ and integrability of $y \mapsto \min(1, y^2)$ and $y \mapsto \min(1, y)$.
2. **Admissible CBI parameters, Filipović core, generator, and mechanisms**: `CBIParams`, special cases `CBIParams.zero`, `CBIParams.deterministic`, and `CBIParams.cir`, exponential test functions `expNegTest`, the core `atsTestDomain`, the conservative CBI generator `cbiGenerator`, and the characteristic mechanisms `CBIParams.branchingMechanism` and `CBIParams.immigrationMechanism`.
3. **Integrability, eigenstructure, continuity, and linear compensation**: kernel bounds and Bochner integrability, exact action on exponential test functions (`cbiGenerator_expNegTest`), continuity and monotonicity on $[0, \infty)$, linear upper bound on the branching mechanism, and linear-compensation reparametrizations under finite large-jump first moments (`CBIParams.branchingMechanism_eq_linearComp`, `cbiGenerator_eq_linearComp`).
4. **Uniqueness of admissible CBI parameters**: weighted Laplace determinacy on $(0, \infty)$ (`measure_eq_of_Iic_zero_of_weighted_laplace_eq`) and full identifiability of $(c, \beta, \tilde{b}, m, \mu)$ from the mechanisms (`CBIParams.ext_of_mechanisms_eq`) and from `cbiGenerator` on `atsTestDomain` (`CBIParams.ext_of_cbiGenerator_eq`) via forward differences.

**Main declarations**

- `ProbabilityTheory.isSpectrallyPositiveLevyMeasure_iff_Ioi`, `ProbabilityTheory.isSubordinatorLevyMeasure_iff_Ioi`.
- `ProbabilityTheory.CBIParams`, `ProbabilityTheory.CBIParams.zero`, `ProbabilityTheory.CBIParams.deterministic`, `ProbabilityTheory.CBIParams.cir`.
- `ProbabilityTheory.expNegTest`, `ProbabilityTheory.atsExpHull`, `ProbabilityTheory.atsCompactC2`, `ProbabilityTheory.atsTestDomain`, `ProbabilityTheory.cbiGenerator`, `ProbabilityTheory.CBIParams.branchingMechanism`, `ProbabilityTheory.CBIParams.immigrationMechanism`.
- `ProbabilityTheory.cbiGenerator_expNegTest`, `ProbabilityTheory.CBIParams.continuousOn_immigrationMechanism`, `ProbabilityTheory.CBIParams.continuousOn_branchingMechanism`, `ProbabilityTheory.CBIParams.concaveOn_immigrationMechanism`, `ProbabilityTheory.CBIParams.concaveOn_branchingMechanism`, `ProbabilityTheory.CBIParams.immigrationMechanism_pos_of_exists_pos`, `ProbabilityTheory.CBIParams.lipschitzOn_branchingMechanism_Icc`, `ProbabilityTheory.CBIParams.branchingMechanism_ge_neg_linear_on_Icc`, `ProbabilityTheory.CBIParams.branchingMechanism_le_linear`, `ProbabilityTheory.CBIParams.branchingMechanism_eq_linearComp`, `ProbabilityTheory.cbiGenerator_eq_linearComp`.
- `ProbabilityTheory.measure_eq_of_Iic_zero_of_weighted_laplace_eq`, `ProbabilityTheory.CBIParams.ext_of_mechanisms_eq`, `ProbabilityTheory.CBIParams.ext_of_cbiGenerator_eq`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*


### Global Riccati Well-Posedness and Marginal Uniqueness for Conservative CBI Processes

`PaperLib.Probability.AffineTermStructure.Riccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/Riccati.lean) · 8 public theorems · 0 definitions · 1,345 lines

Building on `PaperLib.Probability.AffineTermStructure.Conservativeness` and `PaperLib.Probability.AffineTermStructure.Basic`, this module proves **100% in Lean with standard axioms** the analytical core of generalized Riccati equations and conservative CBI semigroups:

1. **Global generalized Riccati well-posedness (`kawazu_watanabe_riccati_global_wellposed`)**: global existence, $C^1([0, \infty))$ regularity, nonnegativity, and uniqueness among nonnegative forward solutions of $\sigma' = \kappa + \mathcal{R}_P(\sigma)$, $\sigma(0) = \lambda$, whenever $\kappa > 0$, $\lambda > 0$, or `P.IsConservative`, together with `exists_unique_riccati_psi_pos`, `exists_unique_riccati_psi`, and unconditional bond exponents `exists_affineBondExponents_of_cbiParams`.
2. **Consequences for `IsConservativeCBIFamily`**: necessity of `params.IsConservative` (`IsConservativeCBIFamily.isConservative`), parameter identifiability (`IsConservativeCBIFamily.params_unique`), canonical bond-exponent uniqueness (`IsConservativeCBIFamily.eqOn_of_martingale_discountedBondProcess`), and unconditional marginal transition-law uniqueness (`IsConservativeCBIFamily.map_eq`).

**Main declarations**

- `ProbabilityTheory.kawazu_watanabe_riccati_global_wellposed`, `ProbabilityTheory.exists_unique_riccati_psi_pos`, `ProbabilityTheory.exists_unique_riccati_psi`, `ProbabilityTheory.exists_affineBondExponents_of_cbiParams`.
- `ProbabilityTheory.IsConservativeCBIFamily.isConservative`, `ProbabilityTheory.IsConservativeCBIFamily.params_unique`, `ProbabilityTheory.IsConservativeCBIFamily.eqOn_of_martingale_discountedBondProcess`, `ProbabilityTheory.IsConservativeCBIFamily.map_eq`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*


### Bernstein Regularity of the Conservative CBI Riccati Semiflow

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.BernsteinFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/BernsteinFlow.lean) · 23 public theorems · 3 definitions · 1,026 lines

Flags: 1 formalization caveat

This module formalizes, constructing the canonical homogeneous Riccati semiflow `(cbiPsi, cbiPhi)` for conservative `P : CBIParams` and proving its semiflow identities, boundary differentiability, and Bernstein regularity on `[0, ∞)`.

**Main declarations**

- `ProbabilityTheory.cbiPsiTrajectory`, `ProbabilityTheory.cbiPsi`, `ProbabilityTheory.cbiPhi`.
- `ProbabilityTheory.cbiPsi_add`, `ProbabilityTheory.cbiPhi_add`, `ProbabilityTheory.isBernsteinFunction_immigrationMechanism`, `ProbabilityTheory.isBernsteinFunction_cbiPsi`, `ProbabilityTheory.isBernsteinFunction_cbiPhi`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*


### Right-Differentiability and Continuity of Bond Infinitesimal Mechanisms

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.BondGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/BondGenerator.lean) · 6 public theorems · 2 definitions · 820 lines

This module formalizes, defining the infinitesimal discounted cumulant mechanisms `bondGenF R P` and `bondGenR R P`, proving right-differentiability at `t = 0^+` of `t ↦ bondPhi R P t.toNNReal lam` and `t ↦ bondPsi R P t.toNNReal lam` via resolvent integration of semiflow difference quotients, identifying `(bondGenF (B u), bondGenR (B u)) = (A' u, B' u)`, and proving continuity of both mechanisms on `[0, ∞)`.

**Main declarations**

- `ProbabilityTheory.bondGenF`, `ProbabilityTheory.bondGenR`.
- `ProbabilityTheory.bondGenF_eq_derivWithin_A_on_B`, `ProbabilityTheory.bondGenR_eq_derivWithin_B_on_B`.
- `ProbabilityTheory.hasDerivWithinAt_bondPhi_zero`, `ProbabilityTheory.hasDerivWithinAt_bondPsi_zero`.
- `ProbabilityTheory.continuousOn_bondGenF`, `ProbabilityTheory.continuousOn_bondGenR`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Duhamel Undiscounting and Exponential-Test Martingale Problem

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.BondMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/BondMartingale.lean) · 1 public theorems · 0 definitions · 1,429 lines

This module formalizes, proving via a pathwise Duhamel formula and Fubini–Tonelli theorem the undiscounted exponential-test martingale problem `martingale_expNegTest_bondGen` for `(bondGenF R P, bondGenR R P - 1)`.

**Main declarations**

- `ProbabilityTheory.martingale_expNegTest_bondGen`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*


### Analytic Discounted Semiflow of One-Factor Affine Bond Markets

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.BondSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/BondSemigroup.lean) · 19 public theorems · 4 definitions · 1,389 lines

This module formalizes, constructing for any nonnegative càdlàg Markov family `(ℱ, P, R)` generating true-martingale affine discounted bonds `(A, B)` the discounted path measures `bondDiscMeasure R P t x` and analytic cumulant exponents `bondPhi R P t` and `bondPsi R P t`. Using analyticity of cumulant- and moment-generating functions on `(-∞, 0)` together with the identity principle on `(0, ∞)`, we extend the exponential-affine discounted Laplace formula, conditional Markov discounted shift, and semiflow functional equations from the local image of `B` near `0` to all spectral parameters `lam ≥ 0`.

**Main declarations**

- `ProbabilityTheory.bondDiscMeasure`, `ProbabilityTheory.bondPhi`, `ProbabilityTheory.bondPsi`, `ProbabilityTheory.isFiniteMeasure_bondDiscMeasure`, `ProbabilityTheory.integral_bondDiscMeasure`.
- `ProbabilityTheory.bond_nonneg_and_local_cover`.
- `ProbabilityTheory.analyticOnNhd_bondPhi`, `ProbabilityTheory.analyticOnNhd_bondPsi`, `ProbabilityTheory.continuousOn_bondPhi`, `ProbabilityTheory.continuousOn_bondPsi`.
- `ProbabilityTheory.integral_exp_disc_eq_bond`, `ProbabilityTheory.bondPhi_zero`, `ProbabilityTheory.bondPsi_zero`, `ProbabilityTheory.bondPhi_nonneg`, `ProbabilityTheory.bondPsi_nonneg`, `ProbabilityTheory.bondPhi_eq_on_B`, `ProbabilityTheory.bondPsi_eq_on_B`, `ProbabilityTheory.bondPsi_pos`.
- `ProbabilityTheory.condExp_exp_disc_eq_bond`, `ProbabilityTheory.bondPhi_add`, `ProbabilityTheory.bondPsi_add`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Spatial Derivatives and Time Continuity of Discounted Bond Cumulants

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.BondTimeCont` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/BondTimeCont.lean) · 9 public theorems · 0 definitions · 927 lines

This module formalizes, establishing spatial derivative identities, short-time limits at `t = 0^+` under stochastic continuity, monotonicity in the spectral parameter, and full time continuity on `ℝ≥0` of `bondPhi R P t lam` and `bondPsi R P t lam`.

**Main declarations**

- `ProbabilityTheory.deriv_bondPhi_bondPsi_eq`.
- `ProbabilityTheory.tendsto_bondPhi_bondPsi_zero`, `ProbabilityTheory.tendsto_deriv_bondPhi_bondPsi_zero`.
- `ProbabilityTheory.monotoneOn_bondPhi_and_add`.
- `ProbabilityTheory.continuous_bondPhi_time`, `ProbabilityTheory.continuous_bondPsi_time`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Measurable Skorokhod Modification for Conservative CBI Raw Laws

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.CadlagModification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/CadlagModification.lean) · 7 public theorems · 11 definitions · 1,240 lines

Flags: 1 formalization caveat

This module formalizes, applying Doob's maximal and upcrossing inequalities to the discrete-grid exponential Riccati martingales on `ℝ≥0 → ℝ≥0` under `cbiRawLaw P hcons x` to construct a Borel-measurable nonnegative Skorokhod modification `cbiCadlagMod : (ℝ≥0 → ℝ≥0) → SkorokhodSpace ℝ`.

**Main declarations**

- `ProbabilityTheory.cbiHasRatUpcrossing`, `ProbabilityTheory.cbiGoodSet`, `ProbabilityTheory.measurableSet_cbiGoodSet`, `ProbabilityTheory.ae_mem_cbiGoodSet_cbiRawLaw`.
- `ProbabilityTheory.cbiCadlagRaw`, `ProbabilityTheory.isCadlag_cbiCadlagRaw`, `ProbabilityTheory.cbiCadlagMod`, `ProbabilityTheory.cbiCadlagMod_nonneg`, `ProbabilityTheory.measurable_cbiCadlagMod`, `ProbabilityTheory.tendsto_cbiCadlagMod_dyadic_of_good`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Exponential-Hull Core Extension for CBI Martingale Problems

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.CoreApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/CoreApprox.lean) · 2 public theorems · 2 definitions · 1,091 lines

This module formalizes, proving `isMartingaleProblemSolution_atsTestDomain_of_expNegTest`: for any nonnegative càdlàg Markov family, solving the Stroock–Varadhan martingale problem for `cbiGenerator params` on decaying exponentials `{expNegTest lam : lam > 0}` extends to the full Filipović test domain `atsTestDomain = atsExpHull ∪ atsCompactC2`.

**Main declarations**

- `ProbabilityTheory.isMartingaleProblemSolution_atsTestDomain_of_expNegTest`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*


### Bernstein Immigration Recovery and Complete Monotonicity of Second Differences

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.DiffMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/DiffMonotone.lean) · 6 public theorems · 1 definitions · 642 lines

This module formalizes: from the right-differentiability and right-continuity of the discounted bond cumulant mechanisms `(bondGenF R P, bondGenR R P)`, we establish the Bernstein property and Lévy–Khintchine representation of `bondGenF R P` up to its value at `0` (`exists_imm_levyKhintchine_of_bondGenF`), and prove via Hausdorff–Bernstein–Widder measure support separation and state translation that the negative second forward differences `bondNegDiff2 (bondGenR R P) η` are continuous on `[0, ∞)` and completely monotone on `(0, ∞)` for every step `η > 0` (`isContinuousCompletelyMonotoneOnIoi_bondNegDiff2_bondGenR`).

**Main declarations**

- `ProbabilityTheory.bondNegDiff2`, `ProbabilityTheory.continuousOn_bondNegDiff2`, `ProbabilityTheory.bondNegDiff2_two_mul`.
- `ProbabilityTheory.exists_imm_levyKhintchine_of_bondGenF`.
- `ProbabilityTheory.isContinuousCompletelyMonotoneOnIoi_bondNegDiff2_bondGenR`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Conditional Discount-Laplace Shift and Canonical Bond Martingales

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.DiscountShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/DiscountShift.lean) · 2 public theorems · 0 definitions · 553 lines

This module formalizes, proving the conditional discount-Laplace Markov shift (`IsConservativeCBIFamily.condExp_discount_shift`) and canonical discounted bond martingale generation (`IsConservativeCBIFamily.exists_martingale_discountedBondProcess`) for conservative CBI families.

**Main declarations**

- `ProbabilityTheory.IsConservativeCBIFamily.condExp_discount_shift`, `ProbabilityTheory.IsConservativeCBIFamily.exists_martingale_discountedBondProcess`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*


### Feynman–Kac Riccati Pricing for CBI Martingale Problems

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.FeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/FeynmanKac.lean) · 2 public theorems · 0 definitions · 1,354 lines

This module formalizes, proving `laplacePricing_of_martingaleProblem` and `isConservativeCBIFamily_of_expNegTest_martingale`: any nonnegative càdlàg Markov family solving the Stroock–Varadhan martingale problem for `cbiGenerator params` satisfies the exponential-affine Laplace-pricing semigroup identity along all nonnegative global forward Riccati ODE solutions, and hence forms a conservative CBI family.

**Public declarations** (extracted from source; the module docstring lists none)

`laplacePricing_of_martingaleProblem`, `isConservativeCBIFamily_of_expNegTest_martingale`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Freidlin & Wentzell 2012](https://doi.org/10.1007/978-3-642-25847-3), *Random Perturbations of Dynamical Systems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*


### Lévy–Khintchine Parameter Recovery and Filipović's Bond Market Characterization

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.GeneratorRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/GeneratorRecovery.lean) · 2 public theorems · 0 definitions · 962 lines

This module formalizes: from the Bernstein immigration representation and complete monotonicity of negative second forward differences in `DiffMonotone` together with the undiscounted exponential-test martingale problem of `BondMartingale`, we recover a unique admissible tuple `params : CBIParams` via Hausdorff–Bernstein–Widder measure extraction and dyadic step-halving uniqueness, establish the endpoint normalizations `bondGenF R P 0 = 0` and `bondGenR R P 0 = 1` via Fatou's lemma, and prove Filipović's affine bond market characterization equivalence.

**Main declarations**

- `ProbabilityTheory.exists_cbiParams_of_bondGen`, `ProbabilityTheory.filipovic_affine_bond_market_iff_cbi_aux`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Filipović 2001](https://doi.org/10.1007/pl00013540), *A general characterization of one factor affine term structure models*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Kolmogorov Markov Extension and Exponential Martingales for Conservative CBI Semigroups

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.MarkovExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/MarkovExtension.lean) · 17 public theorems · 4 definitions · 1,115 lines

This module formalizes, constructing the finite-dimensional Markov chain laws `cbiChainLaw`, projective family `cbiProjectiveFamily`, and Kolmogorov path-space measure `cbiRawLaw` on `ℝ≥0 → ℝ≥0` associated with `cbiKernel P hcons`, and proving cylinder Markov conditioning and discrete Riccati exponential martingality along arbitrary monotone finite time grids.

**Main declarations**

- `ProbabilityTheory.cbiChainLaw`, `ProbabilityTheory.isProbabilityMeasure_cbiChainLaw`, `ProbabilityTheory.measurable_cbiChainLaw`.
- `ProbabilityTheory.cbiProjectiveFamily`, `ProbabilityTheory.isProbabilityMeasure_cbiProjectiveFamily`, `ProbabilityTheory.isProjectiveMeasureFamily_cbiProjectiveFamily`.
- `ProbabilityTheory.cbiRawLaw`, `ProbabilityTheory.isProbabilityMeasure_cbiRawLaw`, `ProbabilityTheory.map_restrict_cbiRawLaw`, `ProbabilityTheory.measurable_cbiRawLaw`, `ProbabilityTheory.cbiRawLaw_map_eval`, `ProbabilityTheory.cbiRawLaw_ae_eval_zero`.
- `ProbabilityTheory.setIntegral_cylinder_cbiRawLaw_eval_add`, `ProbabilityTheory.integral_cbiRawLaw_eval_add`, `ProbabilityTheory.cbiGridFiltration`, `ProbabilityTheory.martingale_cbiRawExp_grid`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Universe-Polymorphic Skorokhod Realization of Conservative CBI Families

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.PathRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/PathRealization.lean) · 2 public theorems · 6 definitions · 1,056 lines

This module formalizes, proving single-time almost-everywhere agreement `ae_eq_cbiCadlagMod` between `cbiCadlagMod P hcons` and coordinate evaluations under `cbiRawLaw P hcons x`, lifting the resulting Skorokhod laws to `ULift.{u} (SkorokhodSpace ℝ)`, and establishing the constructive Dawson–Li conservative CBI realization theorem `dawson_li_conservative_cbi_realization_aux`.

**Main declarations**

- `ProbabilityTheory.ae_eq_cbiCadlagMod`.
- `ProbabilityTheory.dawson_li_conservative_cbi_realization_aux`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Integral Closure and Picard Iteration for Bernstein Riccati Flows

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.PicardBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/PicardBernstein.lean) · 7 public theorems · 1 definitions · 610 lines

This module formalizes, proving parameter-integral closure of Bernstein functions, elementary exponential Taylor bounds, smooth Grönwall stability, and variation-of-constants Picard iteration for Lipschitz Bernstein ODEs.

**Main declarations**

- `ProbabilityTheory.isBernsteinFunction_integral_of_continuous`, `ProbabilityTheory.smooth_gronwall_sq`, `ProbabilityTheory.picardIter`, `ProbabilityTheory.picardIter_props`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*


### Conservative CBI Markov Transition Semigroup

`PaperLib.Probability.AffineTermStructure.RiccatiLevy.TransitionSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/RiccatiLevy/TransitionSemigroup.lean) · 18 public theorems · 2 definitions · 1,063 lines

This module formalizes, constructing the Markov transition kernel semigroup `cbiKernel P hcons t : Kernel ℝ≥0 ℝ≥0` of a conservative `P : CBIParams` and proving its Laplace-transform characterization, Chapman–Kolmogorov identity, stochastic continuity, Feller regularity, and Dynkin semigroup equation on exponential test functions.

**Main declarations**

- `ProbabilityTheory.cbiLaplaceFn`, `ProbabilityTheory.cbiKernel`, `ProbabilityTheory.isMarkovKernel_cbiKernel`.
- `ProbabilityTheory.laplaceTransform_cbiKernel`, `ProbabilityTheory.integral_exp_neg_mul_cbiKernel`, `ProbabilityTheory.cbiKernel_zero`, `ProbabilityTheory.cbiKernel_add`.
- `ProbabilityTheory.tendsto_integral_sq_exp_neg_sub_cbiKernel`, `ProbabilityTheory.tendsto_measure_abs_sub_gt_cbiKernel`, `ProbabilityTheory.continuous_integral_bounded_cbiKernel`, `ProbabilityTheory.tendsto_integral_exp_neg_cbiKernel_atTop`, `ProbabilityTheory.integral_cbiGenerator_expNegTest_cbiKernel`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


### Generalized Riccati Equations and Stationary Limit Laws for Conservative CBI Processes

`PaperLib.Probability.AffineTermStructure.Stationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AffineTermStructure/Stationary.lean) · 7 public theorems · 2 definitions · 1,170 lines

This module formalizes, proving **unconditionally under standard Lean axioms** both Lemma `\ref{lem:ats-stationary-riccati-decay}` and the complete Keller-Ressel & Mijatović (2012) stationary limit theorem (`\label{thm:ats-stationary-keller-ressel-mijatovic}`) for conservative CBI processes:

1. **Subcritical Riccati decay and change of variables**: for any admissible `P : CBIParams` with $\mathcal{R}_P < 0$ on $(0, \infty)$ and any nonnegative global forward ODE solution $\psi$ of $\psi' = \mathcal{R}_P(\psi)$, $\psi(0) = u \ge 0$:
- if $u = 0$, $\psi \equiv 0$ on $[0, \infty)$;
- if $u > 0$, $\psi(t) > 0$ and $\psi'(t) < 0$ for all $t \ge 0$, $\psi$ is strictly decreasing on $[0, \infty)$, and $\lim_{t \to \infty} \psi(t) = 0$;
- finite-horizon substitution $\int_0^T \mathcal{F}_P(\psi(s))\,\mathrm{d}s = \int_{\psi(T)}^u \frac{\mathcal{F}_P(\lambda)}{-\mathcal{R}_P(\lambda)}\,\mathrm{d}\lambda$ and monotone improper-integral identity in $\mathbb{R}_{\ge 0}^\infty$ on $(0, \infty) / (0, u]$.
2. **Keller-Ressel & Mijatović Stationary Limit Theorem** (`keller_ressel_mijatovic_stationary_iff` and `keller_ressel_mijatovic_laplace_eq`): since `exists_unique_riccati_psi_pos` and `exists_unique_riccati_psi` hold unconditionally under standard Lean axioms for any `IsConservativeCBIFamily` (whose parameter tuple satisfies `params.IsConservative`), under non-trivial immigration ($\exists \lambda_0 > 0,\,\mathcal{F}_P(\lambda_0) > 0$), weak convergence of all transition laws $(P_x) \circ R_t^{-1}$ ($x \ge 0$) as $t \to \infty$ to a Borel probability measure $\nu_\infty$ on $[0, \infty)$ is equivalent to $\mathcal{R}_P(\lambda) < 0$ for all $\lambda > 0$ together with $\int_0^1 \frac{\mathcal{F}_P(\lambda)}{|\mathcal{R}_P(\lambda)|}\,\mathrm{d}\lambda < \infty$, and the limit law $\nu_\infty$ has Laplace transform $\int e^{-u y}\,\nu_\infty(\mathrm{d}y) = \exp(\int_0^u \frac{\mathcal{F}_P(\lambda)}{\mathcal{R}_P(\lambda)}\,\mathrm{d}\lambda)$ for all $u \ge 0$.

**Main declarations**

- `ProbabilityTheory.riccati_eq_zero_of_init_zero`, `ProbabilityTheory.riccati_pos_strictAnti_tendsto_zero`, `ProbabilityTheory.riccati_integral_immigration_eq_sub`, `ProbabilityTheory.riccati_lintegral_immigration_eq`.
- `ProbabilityTheory.marginalProbMeasure`, `ProbabilityTheory.keller_ressel_mijatovic_stationary_iff`, `ProbabilityTheory.keller_ressel_mijatovic_laplace_eq`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Duffie, Filipović & Schachermayer 2003](https://doi.org/10.1214/aoap/1060202833), *Affine processes and applications in finance*


