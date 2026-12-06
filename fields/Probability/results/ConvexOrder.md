# Convex Order

Area `PaperLib.Probability.ConvexOrder` of DeepMind's PaperLib: 33 modules, 1,275 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Convex Stochastic Orders, Barycenters, and Peacocks |
| `CallOption` | 78 | One-Dimensional Call-Option Order, Potential Transforms, and Secant Approximations |
| `CartierFellMeyer` | 16 | Cartier–Fell–Meyer Dilation Kernel Disintegration Theorem |
| `ComonotoneMax` | 69 | Fréchet Maxima, Co-monotone Sums, and Meilijson–Nádas Convex Majorization |
| `CompleteMixability` | 56 | Complete Mixability, Antithetic Variance Minimization, and Tail-Splitting Couplings |
| `ConvexCore` | 31 | Convex Cores of Probability Measures and Bounded-Density Barycentric Realizations |
| `CopulaCoupling` | 17 | Copula-Induced Quantile Couplings and Extremal Supermodular Bounds |
| `Coupling` | 61 | Conditional Jensen Contraction and One-Step Martingale Couplings |
| `Decreasing` | 73 | Decreasing Convex Stochastic Order, Put Payoffs, and Half-Line Extensions |
| `Dilation` | 76 | Markov Dilation Kernels, Multi-Step Transitions, and Semi-Discrete Density Couplings |
| `DiscreteTwoCrossing` | 13 | Discrete Two-Crossing and Log-Convex Ratio Criteria for Convex Order on `ℕ` |
| `EdmundsonMadansky` | 51 | Edmundson–Madansky Inequality, $L^1$ Chebyshev Covariance, and Poisson Lower Bounds |
| `GammaOrders` | 71 | Concave, Increasing Concave, Log-Concave, and Gamma Stochastic Orders |
| `GeneralizedGammaOrder` | 43 | Generalized-Gamma Convex Order, Normalized Projection Power Laws, and Endpoint Limits |
| `HigherOrder` | 64 | Higher-Degree Convex Orders and Separation Conjectures |
| `HigherOrderUtility` | 10 | Expected-Utility Characterizations and Risk Aversion for Higher-Degree Convex Orders |
| `Increasing` | 68 | Increasing Convex Stochastic Order, Survival Quantiles, and Tail Conditioning |
| `IncreasingSeparation` | 5 | Constructive Separation Theorems for Increasing Convex Stochastic Order |
| `IntegratedSurvival` | 42 | Higher-Order Integrated Survival Functions and Stop-Loss Transforms |
| `Irreducible` | 54 | Irreducible Convex Order and Potential-Theoretic Component Decomposition on `ℝ` |
| `IrreducibleCompactness` | 11 | Irreducible Component Normalization, Local Compactness, and Witnesses on `ℝ` |
| `Lorenz` | 49 | Lorenz Curve, Lorenz Stochastic Order, Gini Index, and Pietra Index |
| `Majorization` | 29 | Decreasing Rearrangements on `[0, 1]`, Yanagihara's Inequality, Majorization, and Rigidity |
| `MartingaleStrassen` | 6 | One-Dimensional Strassen Martingale Coupling Theorem |
| `MemorylessScaling` | 62 | Distributions Memoryless Up to Scaling, Gnedenko Families, and Extreme-Order Sums |
| `MonotoneMixability` | 9 | Complete Mixability of Monotone Densities on Bounded Intervals |
| `MultidimStrassen` | 21 | Measure Standard Deviation and the Multidimensional Strassen Theorem |
| `PowerOrder` | 22 | Two-Crossing Convex Order and Symmetric Power Replacement |
| `QuantileTransport` | 10 | `L¹` CDF and Survival Representations for Wasserstein Transportation Functionals |
| `Supermodular` | 42 | Bivariate Supermodular Order, Quadratic Cost Rigidity, and Conditional Convex Order |
| `SupermodularComparison` | 14 | General-`ℝ²` Supermodular Expectation Comparison and Monotone Pushforwards |
| `UniformMixability` | 11 | Archimedes' Hat-Box Projection, Uniform Joint Mixability, and Two-Step Uniform Mixtures |
| `UpperWasserstein` | 23 | Upper Wasserstein Transportation Functional and `L^r` (`1 ≤ r`) Rearrangement Bounds |

### Convex Stochastic Orders, Barycenters, and Peacocks

`PaperLib.Probability.ConvexOrder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Basic.lean) · 68 public theorems · 8 definitions · 795 lines

This module develops the foundational theory of convex stochastic orders and peacocks (*Processus Croissant pour l'Ordre Convexe*) on real normed spaces and on `ℝ`:

1. Integrability of Lipschitz functions under finite Borel measures with integrable identity, and convexity, Lipschitz continuity, and integrability of finite suprema of continuous affine functionals.
2. The unrestricted convex stochastic order `ProbabilityTheory.IsConvexOrderLe` on a real normed space `E`, preservation of expectations of continuous linear functionals, Bochner barycenters, finite-dimensional transitivity, and the Lipschitz test-function characterization on `ℝ`.
3. Two-point barycentric balayage weights and atomic measures on `ℝ`, together with exact barycenter identity and Jensen dominance over a Dirac mass.
4. Probability measures with finite first moment (`ProbabilityTheory.HasFiniteFirstMoment`), the continuous-convex order (`ProbabilityTheory.ConvexOrder`), equivalence with `ProbabilityTheory.IsConvexOrderLe` in finite dimensions, Lipschitz reduction and preorder transitivity on second-countable Borel spaces, Jensen barycenter lower bounds, peacocks (`ProbabilityTheory.IsPeacock`), and non-vacuity / non-tautology witnesses.

**Main declarations**

- `ProbabilityTheory.integrable_of_lipschitzWith_of_integrable_id`: every `K`-Lipschitz real-valued map on a normed group is integrable under a finite measure with integrable identity.
- `ProbabilityTheory.convexOn_finset_sup'_affine`, `ProbabilityTheory.lipschitzWith_finset_sup'_affine`, `ProbabilityTheory.integrable_finset_sup'_affine`: convexity, Lipschitz regularity, and integrability of finite suprema of continuous affine functionals.
- `ProbabilityTheory.IsConvexOrderLe`: unrestricted convex order between measures with integrable identities.
- `ProbabilityTheory.isConvexOrderLe_iff_forall_lipschitz`: characterization of `ProbabilityTheory.IsConvexOrderLe` for probability measures on `ℝ` via Lipschitz convex test functions.
- `ProbabilityTheory.baryWeightLeft`, `ProbabilityTheory.baryWeightRight`, `ProbabilityTheory.twoPointBalayage`, `ProbabilityTheory.barycentricBalayageMeasure`: two-point barycentric balayage weights, functional, and measure on `ℝ`.
- `ProbabilityTheory.HasFiniteFirstMoment`: probability measures with integrable identity.
- `ProbabilityTheory.ConvexOrder`: convex stochastic order tested against continuous convex integrable functions.
- `ProbabilityTheory.convexOrder_iff_forall_lipschitz`, `ProbabilityTheory.ConvexOrder.trans`: Lipschitz reduction and transitivity of `ProbabilityTheory.ConvexOrder` on second-countable Borel normed spaces.
- `ProbabilityTheory.IsPeacock`: families of probability measures with finite first moment increasing in `ProbabilityTheory.ConvexOrder`.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Hirsch, Profeta, Roynette & Yor 2011](https://doi.org/10.1007/978-88-470-1908-9), *Peacocks and Associated Martingales, with Explicit Constructions*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Müller 1997](https://doi.org/10.1017/s0001867800028068), *Stochastic Orders Generated by Integrals: a Unified Study*; [Rothschild & Stiglitz 1970](https://doi.org/10.1016/0022-0531(70)90038-4), *Increasing risk: I. A definition*


### One-Dimensional Call-Option Order, Potential Transforms, and Secant Approximations

`PaperLib.Probability.ConvexOrder.CallOption` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/CallOption.lean) · 78 public theorems · 9 definitions · 907 lines

This module develops European stop-loss call payoffs, call-option price transforms, potential functions, and uniform-mesh secant call-hinge approximations on `ℝ`, proving the classical four-way equivalence on Borel probability measures between `ProbabilityTheory.ConvexOrder`, `ProbabilityTheory.IsConvexOrderLe`, `ProbabilityTheory.IsCallConvexOrder`, and equal-mean potential dominance:

1. Pointwise identities, `1`-Lipschitz continuity, and convexity in both variables for `ProbabilityTheory.callPayoff` (`(y - x)⁺`) and `|y - x|`, together with integrability, shape properties, Jensen lower bounds, and `u_μ(x) = x - ∫ y ∂μ + 2 C_μ(x)`.
2. The call-option convex order `ProbabilityTheory.IsCallConvexOrder`, finite-measure reduction, reflexivity, transitivity, and forward implications from `ProbabilityTheory.IsConvexOrderLe` and `ProbabilityTheory.ConvexOrder`.
3. Uniform-mesh secant nodes, slopes, lines, envelopes (`ProbabilityTheory.secantMax`), and call-hinge expansions (`ProbabilityTheory.callHingeApprox`), proving `h_N = M_N`, cellwise linearity, `K`-Lipschitz stability, uniform `2 K δ` error on `[x₀, x_{N+1}]`, pointwise convergence, and integral monotonicity.
4. Converse lifting from `ProbabilityTheory.IsCallConvexOrder` to `ProbabilityTheory.IsConvexOrderLe` and `ProbabilityTheory.ConvexOrder`, the four-way `List.TFAE` equivalence (`ProbabilityTheory.tfae_convexOrder_real`), two-point barycentric balayage dominance, and strict positive / negative witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.callPayoff`, `ProbabilityTheory.callPriceMeasure`, `ProbabilityTheory.measurePotential`: stop-loss call payoff, call-option price transform, and one-dimensional potential function on `ℝ`.
- `ProbabilityTheory.measurePotential_eq_add_two_mul_callPriceMeasure`: affine identity `u_μ(x) = x - ∫ y, y ∂μ + 2 * C_μ(x)` on probability measures with integrable identity.
- `ProbabilityTheory.IsCallConvexOrder`: call-option convex order `μ ≼_call ν` on `Measure ℝ`.
- `ProbabilityTheory.secantNode`, `ProbabilityTheory.secantSlope`, `ProbabilityTheory.secantLine`, `ProbabilityTheory.secantMax`, `ProbabilityTheory.callHingeApprox`: uniform-mesh secant-envelope and call-hinge approximation operators on `ℝ`.
- `ProbabilityTheory.callHingeApprox_eq_secantMax`, `ProbabilityTheory.abs_callHingeApprox_sub_le`, `ProbabilityTheory.tendsto_callHingeApprox`: exact secant-envelope identity, uniform `2 K δ` approximation bound, and pointwise convergence of call-hinge expansions.
- `ProbabilityTheory.IsCallConvexOrder.isConvexOrderLe`, `ProbabilityTheory.isConvexOrderLe_iff_isCallConvexOrder`, `ProbabilityTheory.convexOrder_iff_isCallConvexOrder`, `ProbabilityTheory.tfae_convexOrder_real`: four-way equivalence of one-dimensional convex orders, call-option order, and potential dominance.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Müller & Stoyan 2002](https://openalex.org/W1508957056), *Comparison Methods for Stochastic Models and Risks*; [Müller 1997](https://doi.org/10.1016/s0167-6687(97)00032-2), *Stop-loss order for portfolios of dependent risks*; [Rothschild & Stiglitz 1970](https://doi.org/10.1016/0022-0531(70)90038-4), *Increasing risk: I. A definition*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*


### Cartier–Fell–Meyer Dilation Kernel Disintegration Theorem

`PaperLib.Probability.ConvexOrder.CartierFellMeyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/CartierFellMeyer.lean) · 16 public theorems · 6 definitions · 1,463 lines

This module develops Choquet barycentric inequalities and the Cartier–Fell–Meyer / Davidson–Kennedy dilation kernel disintegration theorem on compact convex subsets of Hausdorff locally convex real topological vector spaces:

1. **Uniform epigraph Hahn–Banach approximation & complex weak-dual representation**:
- `ProbabilityTheory.exists_finset_strongDual_sup_sub_lt` and `ProbabilityTheory.exists_finset_strongDual_sup_sub_lt_of_convexOn`: every continuous convex function `F` on a compact convex subset `K` of a Hausdorff locally convex real topological vector space is uniformly approximated from strictly below within any `ε > 0` by a finite supremum of restrictions of continuous affine functionals `l_i x + c_i` (`l_i : StrongDual ℝ E`).
- `WeakDual.exists_forall_apply_eq_re_apply`: every real-linear weak-star continuous functional `Λ : StrongDual ℝ (WeakDual ℂ F)` on the weak dual of a complex topological vector space is the real part of evaluation at a point `a : F`.
2. **Barycenters and Jensen's inequality on compact convex subsets**:
- `ProbabilityTheory.exists_mem_convex_integral_strongDual_eq`: every Borel probability measure `μ` on a compact convex subset `K` of a locally convex real topological vector space admits a barycenter `b : K` satisfying `∫ y : K, l y.1 ∂μ = l b.1` for all `l : StrongDual ℝ E`.
- `ProbabilityTheory.integral_le_of_continuous_convexOn` and `ProbabilityTheory.integral_le_of_continuousOn_convexOn`: Jensen's inequality `F b ≤ ∫ y : K, F y ∂μ` for continuous convex functions on `K`.
- `ProbabilityTheory.integral_eq_of_continuous_affine` and `ProbabilityTheory.integral_eq_of_continuous_convex_concave`: barycentric equality `∫ y : K, f y ∂μ = f b` for continuous affine (or simultaneously convex and concave) functions on `K`.
3. **Cartier–Fell–Meyer / Davidson–Kennedy dilation kernel disintegration theorem**:
- `ProbabilityTheory.exists_markovKernel_barycenter_of_convexOrder`, `ProbabilityTheory.exists_markovKernel_affine_barycenter_of_convexOrder`, and `ProbabilityTheory.exists_markovKernel_barycenter_of_convexOn`: given Borel probability measures `μ, ν` on a compact convex second-countable subset `K` dominating in the continuous convex order (`∫ F ∂μ ≤ ∫ F ∂ν`), there exists a Markov kernel `κ : Kernel K K` with `κ ∘ₘ μ = ν` and pointwise barycenter `∫ y : K, l y.1 ∂(κ x) = l x.1` for all `x : K` and `l : StrongDual ℝ E` (and hence `∫ y : K, f y ∂(κ x) = f x` for all continuous affine `f : K → ℝ`).
- `ProbabilityTheory.convexOrder_of_markovKernel_barycenter` and `ProbabilityTheory.convexOrder_iff_exists_markovKernel_barycenter`: converse Jensen dominance and equivalence with the existence of a barycentric Markov dilation kernel.
4. **Non-vacuity and sharpness witnesses**:
- `ProbabilityTheory.exists_ne_markovKernel_barycenter_unitInterval`: active witness on `Set.Icc (0 : ℝ) 1` coupling `Measure.dirac (1 / 2)` to `(1 / 2) • Measure.dirac 0 + (1 / 2) • Measure.dirac 1` via a non-identity dilation kernel.
- `ProbabilityTheory.not_exists_markovKernel_barycenter_dirac_zero_one`: sharpness witness showing `Measure.dirac 0` and `Measure.dirac 1` on `Set.Icc (0 : ℝ) 1` fail convex order and admit no barycentric Markov dilation kernel.

**Main declarations**

- `ProbabilityTheory.exists_finset_strongDual_sup_sub_lt`, `ProbabilityTheory.exists_finset_strongDual_sup_sub_lt_of_convexOn`, `WeakDual.exists_forall_apply_eq_re_apply`.
- `ProbabilityTheory.exists_mem_convex_integral_strongDual_eq`, `ProbabilityTheory.integral_le_of_continuous_convexOn`, `ProbabilityTheory.integral_le_of_continuousOn_convexOn`, `ProbabilityTheory.integral_eq_of_continuous_affine`, `ProbabilityTheory.integral_eq_of_continuous_convex_concave`.
- `ProbabilityTheory.exists_markovKernel_barycenter_of_convexOrder`, `ProbabilityTheory.exists_markovKernel_affine_barycenter_of_convexOrder`, `ProbabilityTheory.exists_markovKernel_barycenter_of_convexOn`, `ProbabilityTheory.integral_comp_continuous_of_markovKernel`, `ProbabilityTheory.convexOrder_of_markovKernel_barycenter`, `ProbabilityTheory.convexOrder_iff_exists_markovKernel_barycenter`.
- `ProbabilityTheory.exists_ne_markovKernel_barycenter_unitInterval`, `ProbabilityTheory.not_exists_markovKernel_barycenter_dirac_zero_one`.

**Sources**: [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Davidson & Kennedy 2025](https://doi.org/10.1090/memo/1608), *Noncommutative Choquet Theory*


### Fréchet Maxima, Co-monotone Sums, and Meilijson–Nádas Convex Majorization

`PaperLib.Probability.ConvexOrder.ComonotoneMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/ComonotoneMax.lean) · 69 public theorems · 12 definitions · 1,417 lines

Dependence-free extremal bounds in stochastic and increasing convex orders on `ℝ`:

1. Fréchet upper bound (`frechetMaxSurvival`), extremal law (`frechetMaxMeasure`), and explicit maximally dependent couplings (`frechetMaxCouplingLaw`, `frechetMaxCouplingRV`).
2. Co-monotone sum law (`comonotoneSumMeasure`), convex majorization of sums (`convexOrder_map_sum_comonotoneSumMeasure`, `convexOrder_map_sum_smul`), marginal monotonicity, and the series-parallel master theorem (`isIncreasingConvexOrder_map_sum_sup'_comonotoneFrechet`).
3. Meilijson–Nádas partial-sum maximum bound (`partialSumMax`, `meilijsonNadasPointwise_le`), dual envelope (`meilijsonNadasEnvelope`), constrained envelope, slope `-1` modification (`slopeNegOneMod`), and unconditional series-parallel tightness.

**Main declarations**

- In `namespace ProbabilityTheory`: `frechetMaxSurvival`, `frechetMaxMeasure`, `survivalFun_map_sup'_le_frechetMaxSurvival`, `survivalFun_frechetMaxMeasure_eq`, `isStochasticallyDominated_map_sup'_frechetMaxMeasure`, `isIncreasingConvexOrder_map_sup'_frechetMaxMeasure`, `frechetMaxMeasure_eq_condRightMeasure`, `frechetMaxCouplingLaw`, `frechetMaxCouplingRV`, `map_frechetMaxCouplingRV_eq`, `map_sup'_frechetMaxCouplingRV_const_eq`, `survivalFun_map_sup'_frechetMaxCouplingRV_eq`, `exists_sum_survivalFun_eq_one`, `comonotoneSum`, `comonotoneSumMeasure`, `setIntegral_survivalQuantile_map_antitoneOn`, `convexOrder_map_sum_comonotoneSumMeasure`, `convexOrder_map_sum_smul`, `isIncreasingConvexOrder_map_sum_sup'_comonotoneFrechet`, `partialSumMax`, `meilijsonNadasPointwise_le`, `meilijsonNadasEnvelope`, `meilijsonNadasConstrainedEnvelope`, `callPriceMeasure_partialSumMax_le_meilijsonNadasEnvelope`, `convexOn_meilijsonNadasEnvelope`, `slopeNegOneMod`, `callPriceMeasure_comonotoneSumMeasure_frechetMaxMeasure_eq_meilijsonNadasEnvelope`.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Denuit, Dhaene, Goovaerts & Kaas 2005](https://doi.org/10.1002/0470016450), *Actuarial Theory for Dependent Risks*; [Meilijson & Nádas 1979](https://doi.org/10.1017/s002190020010782x), *Convex majorization with an application to the length of critical paths*; [Dhaene, Denuit, Goovaerts et al. 2002](https://doi.org/10.1016/s0167-6687(02)00134-8), *The concept of comonotonicity in actuarial science and finance: theory*


### Complete Mixability, Antithetic Variance Minimization, and Tail-Splitting Couplings

`PaperLib.Probability.ConvexOrder.CompleteMixability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/CompleteMixability.lean) · 56 public theorems · 9 definitions · 1,031 lines

Flags: 1 formalization caveat

Complete mixability of real laws, bivariate antithetic variance minimization, sharp Wang–Wang thresholds for decreasing densities and `Beta(1, β)`, and tail-splitting variance asymptotics.

**Main declarations**

- `IsConstantSumCoupling`, `IsCompletelyMixable`, `isCompletelyMixable_uniformMeasure`.
- `exchangeableGaussianWeight`, `isCompletelyMixable_gaussianReal`, `_even_paired`, `_odd_block`.
- `covariance_antitheticCoupling_le`, `variance_add_antitheticCoupling_le`, `variance_add_antitheticCoupling_expMeasure_one` (`4 - π ^ 2 / 3 ∈ (0.7101, 0.7102)`).
- `not_isCompletelyMixable_of_pos_tail`, `scaledBetaMeasure`, `not_isCompletelyMixable_scaledBetaMeasure_of_lt`, `decreasingDensity_ae_eq_const_of_half_le_mean`, `isCompletelyMixable_decreasingStepDensity`.
- `variance_twoRegime_eq`, `variance_selfSimilar_tailSplit`, `tailSplitVar`, `expSmallLPPVar`, `paretoSmallLPPVar`.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Denuit, Dhaene, Goovaerts & Kaas 2005](https://doi.org/10.1002/0470016450), *Actuarial Theory for Dependent Risks*; [Wang & Wang 2011](https://doi.org/10.1016/j.jmva.2011.05.002), *The complete mixability and convex minimization problems with monotone marginal densities*; [Puccetti & Wang 2015](https://doi.org/10.1214/15-sts525), *Extremal Dependence Concepts*; [Wang & Wang 2016](https://doi.org/10.1287/moor.2015.0755), *Joint Mixability*


### Convex Cores of Probability Measures and Bounded-Density Barycentric Realizations

`PaperLib.Probability.ConvexOrder.ConvexCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/ConvexCore.lean) · 31 public theorems · 1 definitions · 1,086 lines

Csiszár–Matúš theory of the convex core `ProbabilityTheory.convexCore` of a measure $\mu$ on a real vector, normed, or inner-product space $E$ (Csiszár & Matúš, *Studia Sci. Math. Hungar.* **38** (2001), 177–190): convexity, Dirac and translation laws, topological sandwich $\mathrm{ri}(K) \subseteq \mathrm{cc}(\mu) \subseteq K$ and closure/interior identities for $K = \overline{\mathrm{conv}}(\mathrm{supp}(\mu))$ (with compact-support specializations), Theorem 3 on bounded-density barycentric realizations, uniform compact-interior Radon–Nikodym and concave-potential lower bounds, and real uniform benchmark witnesses.

**Main declarations**

- `convexCore`, `convexCore_def`, `mem_convexCore_iff`, `convexCore_subset`, `convex_convexCore`, `convexCore_dirac`, `convexCore_map_add_const`, `convexCore_map_sub_const`, `mem_convexCore_map_sub_const_iff`.
- `convexCore_subset_closure_convexHull_support`, `closure_convexHull_support_eq_of_isCompact`, `intrinsicInterior_closure_convexHull_support_subset_convexCore`, `closure_convexCore_eq`, `interior_closure_convexHull_support_subset_convexCore`, `interior_convexCore_eq`, `convexCore_subset_convexHull_support_of_isCompact`, `closure_convexCore_eq_convexHull_support_of_isCompact`, `interior_convexHull_support_subset_convexCore_of_isCompact`, `interior_convexCore_eq_interior_convexHull_support_of_isCompact`.
- `exists_bounded_density_integral_id_eq_of_mem_convexCore`, `exists_absolutelyContinuous_integral_id_eq_of_mem_convexCore`.
- `exists_uniform_absolutelyContinuous_integral_id_eq_of_isCompact_subset_interior`, `le_apply_of_concaveOn_of_rnDeriv_le`, `exists_uniform_lower_bound_of_isCompact_subset_interior`, `exists_uniform_lower_bound_of_isCompact_support_subset_interior`.
- `convexCore_uniformMeasure`, `zero_mem_convexCore_uniformMeasure_neg_one_one`, `exists_absolutelyContinuous_integral_id_eq_zero_uniformMeasure`, `one_notMem_convexCore_uniformMeasure_neg_one_one`, `not_exists_absolutelyContinuous_integral_id_eq_one_uniformMeasure`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Phelps 2001](https://doi.org/10.1007/b76887), *Lectures on Choquet’s Theorem*; [Csiszár & Matúš 2001](https://doi.org/10.1556/sscmath.38.2001.1-4.12), *Convex cores of measures on ℝᵈ*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*


### Copula-Induced Quantile Couplings and Extremal Supermodular Bounds

`PaperLib.Probability.ConvexOrder.CopulaCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/CopulaCoupling.lean) · 17 public theorems · 1 definitions · 299 lines

This module defines the copula-induced quantile coupling `copulaCoupling C μ ν` for arbitrary (possibly atomic) real probability measures `μ` and `ν`, verifies its marginal and Sklar-quantile CDF formulas, identifies the Fréchet–Hoeffding and independence specializations, and establishes concordance monotonicity together with antithetic/comonotone extremal expectation bounds.

**Main declarations**

- `ProbabilityTheory.copulaCoupling`, `ProbabilityTheory.copulaCoupling_def`, `ProbabilityTheory.instIsProbabilityMeasureCopulaCoupling`, `ProbabilityTheory.isCoupling_copulaCoupling`: copula-induced quantile coupling and marginal verification.
- `ProbabilityTheory.jointCdf_copulaCoupling`, `ProbabilityTheory.copulaCoupling_frechetUpper`, `ProbabilityTheory.copulaCoupling_frechetLower`, `ProbabilityTheory.copulaCoupling_indep`, `ProbabilityTheory.integral_copulaCoupling`, `ProbabilityTheory.lintegral_copulaCoupling`: Sklar-quantile CDF identity, Fréchet/independence identifications, and integral change of variables.
- `ProbabilityTheory.integral_copulaCoupling_mono_of_bounded`, `ProbabilityTheory.integral_copulaCoupling_mono`, `ProbabilityTheory.integral_antitheticCoupling_le_of_bounded`, `ProbabilityTheory.integral_antitheticCoupling_le`, `ProbabilityTheory.integral_le_quantileCoupling_of_bounded`, `ProbabilityTheory.integral_le_quantileCoupling`, `ProbabilityTheory.integral_le_antitheticCoupling`, `ProbabilityTheory.integral_quantileCoupling_le`: concordance monotonicity and Fréchet–Hoeffding extremal expectation inequalities for supermodular and submodular integrands.
- `ProbabilityTheory.strict_copulaCoupling_separation_twoPointMeasure`: non-vacuity and strict separation witness on `twoPointMeasure 0 1`.

**Sources**: [Nelsen 2006](https://doi.org/10.1007/0-387-28678-0), *An Introduction to Copulas*; [Rachev & Rüschendorf 1998](https://doi.org/10.1007/b98893), *Mass Transportation Problems*; [Cambanis, Simons & Stout 1976](https://doi.org/10.1007/bf00532695), *Inequalities for E k(X, Y) when the marginals are fixed*; [Tchen 1980](https://doi.org/10.1214/aop/1176994668), *Inequalities for Distributions with Given Marginals*


### Conditional Jensen Contraction and One-Step Martingale Couplings

`PaperLib.Probability.ConvexOrder.Coupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Coupling.lean) · 61 public theorems · 2 definitions · 771 lines

This module develops random-variable and measure-level (transport-plan) one-step martingale couplings on real normed and Banach Borel spaces, connecting Mathlib's conditional Jensen inequality and `TauCeti`'s transport-plan coupling (`TauCeti.IsCoupling`) and kernel disintegration infrastructure to the convex stochastic orders `ProbabilityTheory.ConvexOrder`, `ProbabilityTheory.IsConvexOrderLe`, and `ProbabilityTheory.IsCallConvexOrder`, as well as Markov dilation kernels (`ProbabilityTheory.IsDilationKernel`). We establish cylinder set-integral characterizations, conditional Jensen contraction on Banach, finite-dimensional, and one-dimensional spaces, Strassen coupling necessity and pushforward plans, semi-direct product and regular conditional kernel characterizations, call-option and potential bridges for dilation kernels, and non-vacuity / non-tautology witnesses.

**Main declarations**

- `ProbabilityTheory.IsMartingaleCoupling`: random-variable one-step martingale coupling `(X, Y)` under a finite measure `P` via `P[Y | MeasurableSpace.comap X _] =ᵐ[P] X`.
- `ProbabilityTheory.IsMartingaleCouplingMeasure`: transport-plan one-step martingale coupling `π` between `μ` and `ν`, combining `TauCeti.IsCoupling π μ ν` with `IsMartingaleCoupling Prod.fst Prod.snd π`.
- `ProbabilityTheory.convexOrder_map_of_condExp_eq`, `ProbabilityTheory.convexOrder_map_condExp`: conditional Jensen contraction for `ProbabilityTheory.ConvexOrder` on real Banach Borel spaces.
- `ProbabilityTheory.isConvexOrderLe_map_of_condExp_eq`, `ProbabilityTheory.isConvexOrderLe_map_condExp`, `ProbabilityTheory.callPriceMeasure_map_condExp_le`, `ProbabilityTheory.measurePotential_map_condExp_le`, `ProbabilityTheory.isCallConvexOrder_map_condExp`: conditional Jensen contraction for `ProbabilityTheory.IsConvexOrderLe`, call-option prices, potential transforms, and `ProbabilityTheory.IsCallConvexOrder` over finite measure spaces.
- `ProbabilityTheory.IsMartingaleCoupling.isMartingaleCouplingMeasure_map`, `ProbabilityTheory.IsMartingaleCoupling.isCallConvexOrder`: joint pushforward plan and call-option order necessity for random-variable martingale couplings.
- `ProbabilityTheory.IsMartingaleCouplingMeasure.convexOrder`, `ProbabilityTheory.IsMartingaleCouplingMeasure.isConvexOrderLe`, `ProbabilityTheory.IsMartingaleCouplingMeasure.isCallConvexOrder`: necessity of convex and call-option orders for transport-plan martingale couplings.
- `ProbabilityTheory.isMartingaleCouplingMeasure_compProd_of_ae`, `ProbabilityTheory.isMartingaleCouplingMeasure_compProd`, `ProbabilityTheory.IsDilationKernel.isMartingaleCouplingMeasure_compProd`, `ProbabilityTheory.isMartingaleCouplingMeasure_iff_condKernel`: semi-direct product and regular conditional kernel disintegration characterizations of transport-plan martingale couplings.
- `ProbabilityTheory.IsDilationKernel.callPayoff_le_callPriceMeasure`, `ProbabilityTheory.IsDilationKernel.abs_sub_le_measurePotential`, `ProbabilityTheory.IsDilationKernel.isCallConvexOrder_comp`: call-option price, potential, and `ProbabilityTheory.IsCallConvexOrder` pushforward dominance for `ProbabilityTheory.IsDilationKernel`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Kellerer 1972](https://doi.org/10.1007/bf01432281), *Markov-Komposition und eine Anwendung auf Martingale*


### Decreasing Convex Stochastic Order, Put Payoffs, and Half-Line Extensions

`PaperLib.Probability.ConvexOrder.Decreasing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Decreasing.lean) · 73 public theorems · 4 definitions · 1,112 lines

This module develops the one-dimensional decreasing convex stochastic order `ProbabilityTheory.IsDecreasingConvexOrder` on `Measure ℝ`, its dual relationship with `ProbabilityTheory.IsIncreasingConvexOrder` under reflection `x ↦ -x`, European stop-loss put payoffs and put-price transforms, Hardy–Littlewood–Pólya lower-tail quantile duality, uniqueness from put-option prices, one-step supermartingale couplings, a half-line extension theorem to antitone convex observables on `[0, ∞)`, and negative-part / fractional moment and variance inequalities:

1. **Put payoffs, put prices, integrated CDFs, and lower-tail quantile duality**: `ProbabilityTheory.putPayoff`, `ProbabilityTheory.putPriceMeasure`, put–call parity and reflection identities, Tonelli's identity `putPriceMeasure μ x = ∫ t in Iic x, cdf μ t`, quantile representation `putPriceMeasure μ x = ∫ u in Ioo 0 1, putPayoff x (μ.quantile u)`, Hardy–Littlewood–Pólya lower-tail duality `p * x - putPriceMeasure μ x ≤ ∫ u in Ioo 0 p, μ.quantile u` with attainment at `x = μ.quantile p`, right-hand derivative recovery of `cdf μ`, and uniqueness of probability laws from `putPriceMeasure`.
2. **Decreasing convex order, reflection duality, and five-way equivalence**: `ProbabilityTheory.IsDecreasingConvexOrder`, preorder reflexivity and transitivity, exact reflection equivalence `IsDecreasingConvexOrder μ ν ↔ IsIncreasingConvexOrder (μ.map Neg.neg) (ν.map Neg.neg)`, the five-way `List.TFAE` equivalence (`tfae_isDecreasingConvexOrder_real`), bridges with reversed first-order stochastic dominance and `ProbabilityTheory.ConvexOrder`, and one-step supermartingale couplings (`ProbabilityTheory.IsSupermartingaleCoupling`).
3. **Half-line extension, moment/variance bounds, and witnesses**: `ProbabilityTheory.IsDecreasingConvexOrder.integral_le_of_nonneg` extending dominance from globally antitone convex functions to antitone convex functions on `[0, ∞)` via affine secant extensions and dominated convergence, negative-part `rpow` bounds (`1 ≤ p`), fractional-power bounds (`0 ≤ p ≤ 1`) on `[0, ∞)`, equal-mean variance bounds, and strict non-vacuity / sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.putPayoff`, `ProbabilityTheory.putPriceMeasure`: European stop-loss put payoff `(x - y)⁺` and put-price transform `∫ y, putPayoff x y ∂μ`.
- `ProbabilityTheory.putPriceMeasure_eq_setIntegral_cdf`, `ProbabilityTheory.putPriceMeasure_eq_setIntegral_quantile`, `ProbabilityTheory.le_setIntegral_quantile_Ioo`, `ProbabilityTheory.setIntegral_quantile_Ioo_eq`, `MeasureTheory.Measure.eq_of_putPriceMeasure_eq`: integrated-CDF and quantile representations of put prices, lower-tail quantile duality, and put-price uniqueness.
- `ProbabilityTheory.IsDecreasingConvexOrder`, `ProbabilityTheory.isDecreasingConvexOrder_iff_isIncreasingConvexOrder_map_neg`, `ProbabilityTheory.tfae_isDecreasingConvexOrder_real`: decreasing convex stochastic order, reflection duality, and five-way real characterization.
- `ProbabilityTheory.IsStochasticallyDominated.isDecreasingConvexOrder`, `ProbabilityTheory.isDecreasingConvexOrder_and_integral_eq_iff_convexOrder`, `ProbabilityTheory.IsSupermartingaleCoupling`, `ProbabilityTheory.IsSupermartingaleCoupling.isDecreasingConvexOrder_map`: order bridges and one-step supermartingale coupling dominance.
- `ProbabilityTheory.IsDecreasingConvexOrder.integral_le_of_nonneg`, `ProbabilityTheory.IsDecreasingConvexOrder.integral_neg_rpow_le`, `ProbabilityTheory.IsDecreasingConvexOrder.integral_rpow_ge_of_nonneg`, `ProbabilityTheory.IsDecreasingConvexOrder.variance_le_of_integral_eq`: half-line extension, moment inequalities, and equal-mean variance bound.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Belzunce, Martínez-Riquelme & Mulero 2016](https://doi.org/10.1016/c2014-0-04775-2), *An Introduction to Stochastic Orders*; [Müller 1997](https://doi.org/10.1016/s0167-6687(97)00032-2), *Stop-loss order for portfolios of dependent risks*; [Rothschild & Stiglitz 1970](https://doi.org/10.1016/0022-0531(70)90038-4), *Increasing risk: I. A definition*; [Machina & Pratt 1997](https://doi.org/10.1023/a:1007719626543), *Increasing Risk: Some Direct Constructions*


### Markov Dilation Kernels, Multi-Step Transitions, and Semi-Discrete Density Couplings

`PaperLib.Probability.ConvexOrder.Dilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Dilation.lean) · 76 public theorems · 10 definitions · 896 lines

This module develops Markov dilation kernels, multi-step transitions, additive increment kernels, martingale transition families, and semi-discrete martingale density couplings on real normed and Banach spaces, establishing kernel Jensen inequalities, Strassen–Jensen pushforward dominance, Chapman–Kolmogorov composition closure, and positive-weight conditional/joint density bijections.

**Main declarations**

- `ProbabilityTheory.multiStepTransitionKernel`, `ProbabilityTheory.multiStepTransitionKernel_comp`: multi-step transition kernels on `ℕ` and their Chapman–Kolmogorov composition law.
- `ProbabilityTheory.incrementKernel`, `ProbabilityTheory.comp_incrementKernel_eq`, `ProbabilityTheory.hasFiniteFirstMoment_comp_incrementKernel`: additive increment kernels and convolution pushforwards.
- `ProbabilityTheory.IsDilationKernel`, `ProbabilityTheory.IsDilationKernel.convexOrder_comp`, `ProbabilityTheory.IsDilationKernel.apply_le_integral_convexOn`: dilation kernels, kernel Jensen inequality, and Strassen–Jensen dominance.
- `ProbabilityTheory.IsMartingaleTransitionFamily`: two-parameter martingale transition families.
- `ProbabilityTheory.finiteAtomicMeasure`, `ProbabilityTheory.IsMartingaleCondDensity`, `ProbabilityTheory.IsMartingaleJointDensity`, `ProbabilityTheory.martingaleCondDensityEquivJoint`, `ProbabilityTheory.convexOrder_finiteAtomicMeasure_of_isMartingaleCondDensity`: finite atomic measures and semi-discrete martingale density couplings.

**Sources**: [Hirsch, Profeta, Roynette & Yor 2011](https://doi.org/10.1007/978-88-470-1908-9), *Peacocks and Associated Martingales, with Explicit Constructions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Kellerer 1972](https://doi.org/10.1007/bf01432281), *Markov-Komposition und eine Anwendung auf Martingale*


### Discrete Two-Crossing and Log-Convex Ratio Criteria for Convex Order on `ℕ`

`PaperLib.Probability.ConvexOrder.DiscreteTwoCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/DiscreteTwoCrossing.lean) · 13 public theorems · 5 definitions · 714 lines

This module develops discrete two-crossing and log-convex likelihood-ratio criteria for convex stochastic orders on Borel probability measures supported on `ℕ` (pushed forward along `(Nat.cast : ℕ → ℝ)`):

1. **Log-convex sequences on `ℕ`**: consecutive ratio monotonicity (`ProbabilityTheory.IsLogConvexSeq.div_le_div`), order-convexity of sublevel sets `{m : ℕ | r m < 1}` (`ProbabilityTheory.orderConvex_lt_one_of_isLogConvexSeq`), and existence of a `(+, -, +)` two-crossing pair `a ≤ b` for equal-mass, equal-mean positive sequences with log-convex ratio (`ProbabilityTheory.exists_two_crossing_of_isLogConvexSeq`).
2. **Discrete two-crossing convex-order criteria**: for probability measures `μ, ν : Measure ℕ` with finite equal means and `(+, -, +)` mass-difference sign pattern across `a, b : ℕ`, the pushforwards `μ.map (Nat.cast : ℕ → ℝ)` and `ν.map (Nat.cast : ℕ → ℝ)` satisfy `IsCallConvexOrder`, `ConvexOrder`, and `IsConvexOrderLe`.
3. **Log-convex likelihood-ratio convex-order criteria**: for strictly positive probability measures `μ, ν : Measure ℕ` with equal finite means and log-convex ratio `m ↦ ν.real {m} / μ.real {m}`, `μ.map (Nat.cast : ℕ → ℝ)` precedes `ν.map (Nat.cast : ℕ → ℝ)` in `IsCallConvexOrder`, `ConvexOrder`, and `IsConvexOrderLe`.
4. **Concrete discrete witnesses**: finite-support (`δ₁` vs `½ δ₀ + ½ δ₂`) and infinite-support strictly positive (`NB(2, 2/3)` vs `Geom(1/2)`) witnesses establishing strictness, non-vacuity, and non-reversibility.

**Main declarations**

- `ProbabilityTheory.IsLogConvexSeq.div_le_div`: monotonicity of consecutive ratios for positive log-convex sequences on `ℕ`.
- `ProbabilityTheory.orderConvex_lt_one_of_isLogConvexSeq`: order-convexity of the sublevel set `{m : ℕ | r m < 1}` for a strictly positive log-convex sequence `r : ℕ → ℝ`.
- `ProbabilityTheory.exists_two_crossing_of_isLogConvexSeq`: existence of a two-crossing index pair `a ≤ b` for equal-mass, equal-mean positive sequences with log-convex ratio.
- `ProbabilityTheory.isCallConvexOrder_map_natCast_of_two_crossing`, `ProbabilityTheory.convexOrder_map_natCast_of_two_crossing`, `ProbabilityTheory.isConvexOrderLe_map_natCast_of_two_crossing`: discrete two-crossing criteria for convex orders on `ℕ`.
- `ProbabilityTheory.isCallConvexOrder_map_natCast_of_logConvex_ratio`, `ProbabilityTheory.convexOrder_map_natCast_of_logConvex_ratio`, `ProbabilityTheory.isConvexOrderLe_map_natCast_of_logConvex_ratio`: log-convex likelihood-ratio criteria for convex orders on `ℕ`.
- `ProbabilityTheory.convexOrder_map_natCast_dirac_one_two_point`, `ProbabilityTheory.not_convexOrder_map_natCast_two_point_dirac_one`, `ProbabilityTheory.exists_ne_convexOrder_map_natCast_logConvex_ratio`, `ProbabilityTheory.exists_not_convexOrder_map_natCast_rev`: concrete positive and negative discrete convex-order witnesses.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Karlin & Novikoff 1963](https://doi.org/10.2140/pjm.1963.13.1251), *Generalized convex inequalities*; [Whitt 1980](https://doi.org/10.1017/s0021900200046854), *Uniform conditional stochastic order*


### Edmundson–Madansky Inequality, $L^1$ Chebyshev Covariance, and Poisson Lower Bounds

`PaperLib.Probability.ConvexOrder.EdmundsonMadansky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/EdmundsonMadansky.lean) · 51 public theorems · 1 definitions · 1,184 lines

This module develops three related expectation inequalities around convex stochastic order, monotone covariance, and Poisson distributions:

1. **The Edmundson–Madansky inequality**: for any random variable `X` supported almost surely in `[a, b]` (`a < b`), the expectation `∫ ω, f (X ω) ∂P` of a concave function `f` on `[a, b]` is bounded below by `f a + (∫ ω, X ω ∂P - a) * ((f b - f a) / (b - a))`, while the expectation of a convex function `f` on `[a, b]` is bounded above by the same two-point balayage integral. Both random-variable and probability-measure formulations are provided, together with the resulting convex-order dominance `μ ≼_cx^all β_{a, m, b}` and `μ ≼_cx β_{a, m, b}`.
2. **Chebyshev's $L^1$ covariance inequality and stochastic-order extension**: independent-copy symmetrization over `P.prod P` proves `∫ ω, f (X ω) * g (X ω) ∂P ≤ (∫ ω, f (X ω) ∂P) * (∫ ω, g (X ω) ∂P)` whenever `f` is monotone and `g` is antitone on a set `J` supporting `X` almost surely, requiring only `L^1` integrability of `f ∘ X`, `g ∘ X`, and `(f ∘ X) * (g ∘ X)`. An extended-real monotone extension lifts this inequality across first-order stochastic dominance `IsStochasticallyDominated (P.map X) (Q.map Y)` whenever `0 ≤ ∫ ω, g (X ω) ∂P`.
3. **Poisson Edmundson–Madansky lower bounds**: for any concave, monotone function `f : ℝ → ℝ` on `[0, ∞)` with `f 0 = 0`, we establish automatic Poisson integrability `f ∘ Nat.cast ∈ L¹(Po(γ))`, an explicit API for `ProbabilityTheory.truncatedPoissonMeasure`, the binomial Bernoulli-clipping lower bound `(1 - exp (-1)) * f (γ - 1) ≤ ∫ k, f k ∂Po(γ)` for `1 ≤ m ≤ γ ≤ m + 1`, and the truncated-Poisson lower bound `(∫ k, k ∂(truncatedPoissonMeasure γ m) / (γ + 1)) * f γ ≤ ∫ k, f k ∂Po(γ)` for `γ > 0` and `m ≤ γ ≤ m + 1`, accompanied by sharpness and counterexample witnesses.

**Main declarations**

- `ProbabilityTheory.edmundson_madansky_concaveOn`, `ProbabilityTheory.edmundson_madansky_concaveOn_sub`, `ProbabilityTheory.edmundson_madansky_concaveOn_barycentricBalayageMeasure`: concave Edmundson–Madansky lower bounds for random variables supported on `[a, b]`.
- `ProbabilityTheory.edmundson_madansky_convexOn`, `ProbabilityTheory.edmundson_madansky_convexOn_sub`, `ProbabilityTheory.edmundson_madansky_convexOn_barycentricBalayageMeasure`: convex Edmundson–Madansky upper bounds for random variables supported on `[a, b]`.
- `ProbabilityTheory.edmundson_madansky_measure_concaveOn`, `ProbabilityTheory.edmundson_madansky_measure_convexOn`, `ProbabilityTheory.isConvexOrderLe_barycentricBalayageMeasure_of_ae_mem_Icc`, `ProbabilityTheory.convexOrder_barycentricBalayageMeasure_of_ae_mem_Icc`: law formulations and convex-order dominance against two-point barycentric balayage.
- `ProbabilityTheory.integral_le_of_monotoneOn_of_isStochasticallyDominated`, `ProbabilityTheory.integral_mul_le_mul_integral_of_monotoneOn_antitoneOn`, `ProbabilityTheory.mul_integral_le_integral_mul_of_monotoneOn`, `ProbabilityTheory.integral_mul_le_mul_integral_of_isStochasticallyDominated`: $L^1$ Chebyshev covariance inequalities and stochastic-order extensions.
- `ProbabilityTheory.integrable_natCast_poissonMeasure_of_concaveOn`: automatic Poisson integrability for concave monotone functions on `[0, ∞)` vanishing at `0`.
- `ProbabilityTheory.truncatedPoissonMeasure`: zero-reset truncated Poisson measure on `ℕ`, with PMF, stochastic dominance, and expectation API.
- `ProbabilityTheory.poisson_edmundson_madansky_binomial`, `ProbabilityTheory.poisson_edmundson_madansky_truncated`: binomial-coupling and truncated-Poisson Edmundson–Madansky lower bounds.
- `ProbabilityTheory.exists_strict_edmundson_madansky_concaveOn`, `ProbabilityTheory.exists_isStochasticallyDominated_integral_mul_gt_of_neg`, `ProbabilityTheory.exists_poisson_edmundson_madansky_truncated_fails_of_gt`: sharpness and counterexample witnesses.

**Sources**: [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Madansky 1959](https://doi.org/10.1214/aoms/1177706203), *Bounds on the Expectation of a Convex Function of a Multivariate Random Variable*; [Ben-Tal & Hochman 1972](https://doi.org/10.1017/s0021900200036160), *More bounds on the expectation of a convex function of a random variable*; [Huang, Ziemba & Ben-Tal 1977](https://doi.org/10.1287/opre.25.2.315), *Bounds on the Expectation of a Convex Function of a Random Variable: With Applications to Stochastic Programming*


### Concave, Increasing Concave, Log-Concave, and Gamma Stochastic Orders

`PaperLib.Probability.ConvexOrder.GammaOrders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/GammaOrders.lean) · 71 public theorems · 3 definitions · 1,211 lines

This module develops the concave (`IsConcaveOrder`), increasing concave (`IsIncreasingConcaveOrder`), and log-concave density (`IsLogConcaveOrder`) stochastic orders on `ℝ`, establishes their negation/reversal dualities, closure under additive convolution and real scaling, half-line monotone-convex/antitone-concave test-function extensions, and integrated CDF characterization on `[0, ∞)`, and proves the complete parametric hierarchy of stochastic orders (likelihood-ratio, first-order, log-concave, convex, concave, increasing convex, and increasing concave) for the Gamma family `gammaMeasure a b` (Müller & Stoyan, *Comparison Methods for Stochastic Models and Risks*, 2002, Chapter 1 and Table 1.1, p. 62).

**Main declarations**

- `ProbabilityTheory.IsConcaveOrder`, `ProbabilityTheory.isConcaveOrder_iff_convexOrder_symm`: concave stochastic order on `Measure ℝ` and exact order-reversal duality with `ConvexOrder`.
- `ProbabilityTheory.IsIncreasingConcaveOrder`, `ProbabilityTheory.isIncreasingConcaveOrder_iff_isIncreasingConvexOrder_map_neg`, `ProbabilityTheory.isIncreasingConcaveOrder_and_integral_eq_iff_isConcaveOrder`: increasing concave stochastic order, reflection duality with `IsIncreasingConvexOrder`, and equal-mean reduction to `IsConcaveOrder`.
- `ProbabilityTheory.HasFiniteFirstMoment.conv`, `ProbabilityTheory.IsIncreasingConvexOrder.conv`, `ProbabilityTheory.IsIncreasingConcaveOrder.conv`, `ProbabilityTheory.ConvexOrder.conv`, `ProbabilityTheory.IsConcaveOrder.conv`: closure under additive measure convolution and scaling.
- `ProbabilityTheory.IsIncreasingConvexOrder.integral_le_of_monotoneOn_convexOn_Ici`, `ProbabilityTheory.IsIncreasingConvexOrder.integral_ge_of_antitoneOn_concaveOn_Ici`, `ProbabilityTheory.isIncreasingConcaveOrder_iff_intervalIntegral_cdf_ge`: half-line test-function extension and integrated CDF characterization on `[0, ∞)`.
- `ProbabilityTheory.IsLogConcaveOrder`: Karlin's log-concave density ratio preorder on convex sets.
- `ProbabilityTheory.isLikelihoodRatioDominated_indicator_Ioi_gammaPDFReal`, `ProbabilityTheory.isStochasticallyDominated_gammaMeasure`, `ProbabilityTheory.isLogConcaveOrder_gammaPDFReal`, `ProbabilityTheory.convexOrder_gammaMeasure`, `ProbabilityTheory.isConcaveOrder_gammaMeasure`, `ProbabilityTheory.isIncreasingConvexOrder_gammaMeasure`, `ProbabilityTheory.isIncreasingConcaveOrder_gammaMeasure`: stochastic orders for Gamma laws and sharpness witnesses.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Müller & Stoyan 2002](https://openalex.org/W1508957056), *Comparison Methods for Stochastic Models and Risks*; [Bagnoli & Bergstrom 2005](https://doi.org/10.1007/s00199-004-0514-4), *Log-concave probability and its applications*; [Whitt 1980](https://doi.org/10.1017/s0021900200046854), *Uniform conditional stochastic order*; [Whitt 1982](https://doi.org/10.1017/s0021900200037219), *Multivariate monotone likelihood ratio and uniform conditional stochastic order*


### Generalized-Gamma Convex Order, Normalized Projection Power Laws, and Endpoint Limits

`PaperLib.Probability.ConvexOrder.GeneralizedGammaOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/GeneralizedGammaOrder.lean) · 43 public theorems · 4 definitions · 1,438 lines

Building on `PaperLib.Probability.ConvexOrder.PowerOrder` and the canonical symmetric generalized-Gamma law `ProbabilityTheory.symGenGammaLaw` from `PaperLib.Probability.Distributions.GaussianMixture.Basic`, this module establishes:

1. **Measure symmetrization and generalized-gamma convex order**: real symmetrization (`ProbabilityTheory.symmetrizeMeasure`), positive real-power pushforwards of generalized gamma laws (`ProbabilityTheory.generalizedGammaMeasure_map_rpow_pos`), and the two-crossing convex order theorem (`ProbabilityTheory.isCallConvexOrder_generalizedGammaMeasure`, `ProbabilityTheory.convexOrder_generalizedGammaMeasure`) for equal-mean laws `GG(a₁, β₁, s₁) ≼_cx GG(a₂, β₂, s₂)` under `a₂ * β₂ ≤ a₁ * β₁` and `β₂ < β₁`.
2. **Normalized projection power laws and `L^p` monotonicity**: for `q > 1`, the radial law `GG(q⁻¹, q / (q - 1), 1)` and its symmetrization `symGenGammaLaw q` yield normalized power laws `T_q = |X_q|^p / E|X_q|^p` increasing in `ConvexOrder` on `(1, ∞)` for every `p > 0`, making `E|∑ a_i Y_{q,i}|^p` nondecreasing in `q` for `1 ≤ p ≤ 2` and nonincreasing for `p ≥ 2`.
3. **Endpoint limits (`q → 1⁺` and `q → ∞`)**: for `p > 0` and finite `a : ι → ℝ`, `E|∑ a_i Y_{q,i}|^p` tends to the i.i.d. Rademacher `p`-th moment as `q → 1⁺` and to `∑ |a_i|^p` as `q → ∞`.
4. **Non-vacuity and sharpness witnesses**: equal-mean `GG(2, 1, 1/2)` and `GG(1, 1/2, 1/2)` exhibit strict, non-reversible `ConvexOrder`.

**Main declarations**

- `ProbabilityTheory.symmetrizeMeasure`: symmetrization `(1/2) μ + (1/2) (μ.map Neg.neg)` on `ℝ`.
- `ProbabilityTheory.generalizedGammaMeasure_map_rpow_pos`, `ProbabilityTheory.isCallConvexOrder_generalizedGammaMeasure`, `ProbabilityTheory.convexOrder_generalizedGammaMeasure`: generalized-gamma power pushforward and equal-mean convex order when `a₂ * β₂ ≤ a₁ * β₁` and `β₂ < β₁`.
- `ProbabilityTheory.projectionRadialLaw`, `ProbabilityTheory.symGenGammaLaw_eq_symmetrize`, `ProbabilityTheory.symGenGammaLaw_map_abs`: radial projection law and its symmetrization identity with `ProbabilityTheory.symGenGammaLaw`.
- `ProbabilityTheory.normalizedPowerLaw`, `ProbabilityTheory.normalizedProjectionSymmLaw`, `ProbabilityTheory.convexOrder_normalizedPowerLaw`: normalized `p`-th power laws and Barthe–Naor convex ordering across `1 < q₁ < q₂`.
- `ProbabilityTheory.integral_abs_sum_rpow_normalizedProjectionSymmLaw_mono`, `ProbabilityTheory.integral_abs_sum_rpow_normalizedProjectionSymmLaw_anti`: monotonicity in `q ∈ (1, ∞)` of `L^p` linear-combination moments for `1 ≤ p ≤ 2` and `p ≥ 2`.
- `ProbabilityTheory.tendsto_integral_abs_sum_rpow_nhdsGT_one`, `ProbabilityTheory.tendsto_integral_abs_sum_rpow_atTop`: Rademacher (`q → 1⁺`) and `ℓ^p` (`q → ∞`) endpoint limits.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Eskenazis, Nayar & Tkocz 2018](https://doi.org/10.1214/17-aop1242), *Gaussian mixtures: Entropy and geometric inequalities*; [Karlin & Novikoff 1963](https://doi.org/10.2140/pjm.1963.13.1251), *Generalized convex inequalities*


### Higher-Degree Convex Orders and Separation Conjectures

`PaperLib.Probability.ConvexOrder.HigherOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/HigherOrder.lean) · 64 public theorems · 9 definitions · 809 lines

Flags: states conjecture(s)

Higher-degree convex orders (`IsWeakNConvexOrder`, `IsNConvexOrder`, and `(n, m)-CX` order `IsNMConvexOrder`) on `Measure ℝ`, call-power and specialization equivalences (`n = 2`), positive and negative `[Nontrivial]` witnesses, and the open separation conjectures for general weak `n`-convex and `(n, m)-CX` orders.

**Main declarations**

- `ProbabilityTheory.IsWeakNConvexOrder`: weak `n`-convex order (`2 ≤ n`, probability measures with finite `(n - 1)`-th absolute moment, matching raw moments `1 ≤ k ≤ n - 2`, and pointwise integrated survival dominance `integratedSurvival μ n ≤ integratedSurvival ν n`).
- `ProbabilityTheory.isWeakNConvexOrder_iff_callPayoff`, `ProbabilityTheory.isWeakNConvexOrder_two_iff_isIncreasingConvexOrder`: call-power expectation equivalence and reduction at `n = 2` to `IsIncreasingConvexOrder`.
- `ProbabilityTheory.IsNConvexOrder`: `n`-convex order (`IsWeakNConvexOrder n μ ν` together with matching `(n - 1)`-th raw moment), and `isNConvexOrder_two_iff_convexOrder`.
- `ProbabilityTheory.IsNMConvexOrder`: `(n, m)`-convex order (`m < n`, matching raw moments `1 ≤ k ≤ m`, and `integratedSurvival μ n ≤ integratedSurvival ν n`).
- `ProbabilityTheory.WeakNConvexSeparationConjectureAt`, `ProbabilityTheory.WeakNConvexSeparationConjecture`, `ProbabilityTheory.NMConvexChainSeparationConjectureAt`, `ProbabilityTheory.NMConvexChainSeparationConjecture`, `ProbabilityTheory.NMConvexBinarySeparationConjectureAt`, `ProbabilityTheory.NMConvexBinarySeparationConjecture`: canonical open separation conjectures, unconditional reverse implications, and (under standard Lean axioms) conditional implications.

**Literature-linked results**

- *conjecture, exact match* — Open weak n-convex stochastic-order separation conjecture at fixed degree n >= 3. (1 declaration; Denuit, Lefevre & Shaked 1998; Karlin & Novikoff 1963)
- *conjecture, exact match* — Open universal weak n-convex stochastic-order separation conjecture across all degrees n >= 3. (1 declaration; Denuit, Lefevre & Shaked 1998; Karlin & Novikoff 1963)
- *conjecture, exact match* — Open (n, m)-CX chain separation conjecture at fixed parameters 1 &lt;= m &lt; n. (1 declaration; Denuit, Lefevre & Shaked 1998; Karlin & Novikoff 1963)
- *conjecture, exact match* — Open universal (n, m)-CX chain separation conjecture across all 1 &lt;= m &lt; n. (1 declaration; Denuit, Lefevre & Shaked 1998; Karlin & Novikoff 1963)
- *conjecture, exact match* — Open (n, m)-CX binary separation conjecture at fixed parameters 1 &lt;= m &lt; k &lt; n. (1 declaration; Denuit, Lefevre & Shaked 1998; Karlin & Novikoff 1963)
- *conjecture, exact match* — Open universal (n, m)-CX binary separation conjecture across all 1 &lt;= m &lt; k &lt; n. (1 declaration; Denuit, Lefevre & Shaked 1998; Karlin & Novikoff 1963)

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Müller & Stoyan 2002](https://openalex.org/W1508957056), *Comparison Methods for Stochastic Models and Risks*; [Denuit, Lefevre & Shaked 1998](https://doi.org/10.7153/mia-01-56), *The s-convex orders among real random variables, with applications*; [Karlin & Novikoff 1963](https://doi.org/10.2140/pjm.1963.13.1251), *Generalized convex inequalities*; [Ekern 1980](https://doi.org/10.1016/0165-1765(80)90005-1), *Increasing Nth degree risk*


### Expected-Utility Characterizations and Risk Aversion for Higher-Degree Convex Orders

`PaperLib.Probability.ConvexOrder.HigherOrderUtility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/HigherOrderUtility.lean) · 10 public theorems · 2 definitions · 1,021 lines

Expected-utility characterizations of `IsWeakNConvexOrder` and `IsNConvexOrder` on `Measure ℝ` via `(n - 2)`-times continuously differentiable functions whose `(n - 2)`-th derivative is convex (and monotone for `IsWeakNConvexOrder`), smooth derivative sign criteria, and `n`-th degree risk aversion (`HasNthDegreeRiskAversion`).

**Main declarations**

- `ProbabilityTheory.isWeakNConvexOrder_iff_integral_le_of_contDiff`: `IsWeakNConvexOrder n μ ν` holds iff `∫ u ∂μ ≤ ∫ u ∂ν` for every `u ∈ C^{n-2}(ℝ)` with `iteratedDeriv (n - 2) u` monotone and convex on `ℝ` (and `μ`-, `ν`-integrable).
- `ProbabilityTheory.isNConvexOrder_iff_integral_le_of_contDiff`: `IsNConvexOrder n μ ν` holds iff `∫ u ∂μ ≤ ∫ u ∂ν` for every `u ∈ C^{n-2}(ℝ)` with `iteratedDeriv (n - 2) u` convex on `ℝ` (and `μ`-, `ν`-integrable).
- `ProbabilityTheory.HasNthDegreeRiskAversion`, `ProbabilityTheory.IsWeakNConvexOrder.integral_le_of_iteratedDeriv_nonneg`, `ProbabilityTheory.IsNConvexOrder.integral_le_of_iteratedDeriv_nonneg`, `ProbabilityTheory.IsWeakNConvexOrder.integral_le_of_riskAversion`, `ProbabilityTheory.IsNConvexOrder.integral_le_of_riskAversion`: `n`-th degree risk aversion `(-1) ^ (n + 1) * iteratedDeriv n u x ≥ 0` and smooth expected-utility sufficiency theorems, plus nontrivial witnesses `exists_hasNthDegreeRiskAversion` and `exists_not_hasNthDegreeRiskAversion`.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Denuit, Dhaene, Goovaerts & Kaas 2005](https://doi.org/10.1002/0470016450), *Actuarial Theory for Dependent Risks*; [Ekern 1980](https://doi.org/10.1016/0165-1765(80)90005-1), *Increasing Nth degree risk*; [Denuit, Lefevre & Shaked 1998](https://doi.org/10.7153/mia-01-56), *The s-convex orders among real random variables, with applications*


### Increasing Convex Stochastic Order, Survival Quantiles, and Tail Conditioning

`PaperLib.Probability.ConvexOrder.Increasing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Increasing.lean) · 68 public theorems · 5 definitions · 962 lines

One-dimensional increasing convex (stop-loss) stochastic order `IsIncreasingConvexOrder` on `Measure ℝ`, upper survival quantiles, Hardy–Littlewood–Pólya tail-integral duality, call-price uniqueness, conditional left/right tail measures, and one-step submartingale couplings.

**Main declarations**

- `survivalQuantile`, `survivalQuantile_eq_genInvSurvival`, `map_survivalQuantile_volume_Ioo`, `callPriceMeasure_eq_setIntegral_survivalFun`, `callPriceMeasure_eq_setIntegral_survivalQuantile`: upper survival quantile, inverse-transform sampling, and stop-loss integral representations.
- `setIntegral_survivalQuantile_Ioo_le`, `setIntegral_survivalQuantile_Ioo_eq`, `MeasureTheory.Measure.eq_of_callPriceMeasure_eq`: Hardy–Littlewood–Pólya quantile tail duality and uniqueness of probability laws from call-option prices.
- `condLeftMeasure`, `condRightMeasure`, `survivalFun_condRightMeasure`, `survivalFun_condRightMeasure_survivalQuantile_inv`, `survivalQuantile_condRightMeasure_inv`, `survivalQuantile_condLeftMeasure_inv`: conditional tail measures and exact tail rescaling.
- `IsIncreasingConvexOrder`, `tfae_isIncreasingConvexOrder_real`, `isIncreasingConvexOrder_and_integral_eq_iff_convexOrder`: increasing convex stochastic order, five-way real characterization, and equal-mean reduction to `ConvexOrder`.
- `IsSubmartingaleCoupling`, `IsSubmartingaleCoupling.isIncreasingConvexOrder_map`, `IsIncreasingConvexOrder.integral_rpow_le`, `IsIncreasingConvexOrder.variance_le_of_integral_eq`: submartingale coupling dominance and moment/variance inequalities.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Belzunce, Martínez-Riquelme & Mulero 2016](https://doi.org/10.1016/c2014-0-04775-2), *An Introduction to Stochastic Orders*; [Müller 1997](https://doi.org/10.1016/s0167-6687(97)00032-2), *Stop-loss order for portfolios of dependent risks*; [Dhaene, Denuit, Goovaerts et al. 2002](https://doi.org/10.1016/s0167-6687(02)00134-8), *The concept of comonotonicity in actuarial science and finance: theory*; [Rothschild & Stiglitz 1970](https://doi.org/10.1016/0022-0531(70)90038-4), *Increasing risk: I. A definition*


### Constructive Separation Theorems for Increasing Convex Stochastic Order

`PaperLib.Probability.ConvexOrder.IncreasingSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/IncreasingSeparation.lean) · 5 public theorems · 0 definitions · 980 lines

Constructive measure-level separation theorems characterizing the one-dimensional increasing convex stochastic order `IsIncreasingConvexOrder` via intermediate probability laws combining first-order stochastic dominance `IsStochasticallyDominated` and the convex order `ConvexOrder` in both orders: `μ ≼_st η ≼_cx ν` and `μ ≼_cx η ≼_st ν`. Both necessity directions are proved constructively by building an explicit stop-loss transform `Ψ` and applying `IsStopLossTransform.measure` from `PaperLib.Probability.ConvexOrder.IntegratedSurvival`.

**Main declarations**

- `ProbabilityTheory.exists_isStochasticallyDominated_convexOrder_iff_isIncreasingConvexOrder`: characterization of `IsIncreasingConvexOrder μ ν` via an intermediate probability measure `η` satisfying `IsStochasticallyDominated μ η ∧ ConvexOrder η ν`.
- `ProbabilityTheory.exists_convexOrder_isStochasticallyDominated_iff_isIncreasingConvexOrder`: characterization of `IsIncreasingConvexOrder μ ν` via an intermediate probability measure `η` satisfying `ConvexOrder μ η ∧ IsStochasticallyDominated η ν`, constructed via finite essential infimum tangent interpolation (including the boundary case `callPriceMeasure μ x₀ = 0`) and infinite essential infimum positive-part integral smoothing.
- `ProbabilityTheory.tfae_isIncreasingConvexOrder_separation`: three-way equivalence combining `IsIncreasingConvexOrder` with both `st`/`cx` and `cx`/`st` separations.
- `ProbabilityTheory.exists_strict_isIncreasingConvexOrder_separation`, `ProbabilityTheory.exists_not_isIncreasingConvexOrder_separation`: non-vacuity witness where neither `IsStochasticallyDominated` nor `ConvexOrder` holds directly (forcing `η ≠ μ` and `η ≠ ν`), together with a non-tautology witness.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Müller & Stoyan 2002](https://openalex.org/W1508957056), *Comparison Methods for Stochastic Models and Risks*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Machina & Pratt 1997](https://doi.org/10.1023/a:1007719626543), *Increasing Risk: Some Direct Constructions*


### Higher-Order Integrated Survival Functions and Stop-Loss Transforms

`PaperLib.Probability.ConvexOrder.IntegratedSurvival` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/IntegratedSurvival.lean) · 42 public theorems · 3 definitions · 961 lines

Higher-order integrated survival functions `integratedSurvival`, call-power moment identities, regularity and left-asymptote remainder integrals, moment-difference improper integrals, the characterization of stop-loss transforms `IsStopLossTransform`, and stop-loss bridges to first-order stochastic dominance and `ConvexOrder` on `ℝ`.

**Main declarations**

- `ProbabilityTheory.integratedSurvival`, `ProbabilityTheory.integratedSurvival_nonneg`, `ProbabilityTheory.integratedSurvival_eq_integral_callPayoff_pow`
- `ProbabilityTheory.integratedSurvival_sub_asymptote_eq`, `ProbabilityTheory.integral_integratedSurvival_sub_eq`
- `ProbabilityTheory.IsStopLossTransform`, `ProbabilityTheory.IsStopLossTransform.measure`, `ProbabilityTheory.exists_measure_callPriceMeasure_eq`
- `ProbabilityTheory.isStochasticallyDominated_iff_antitone_callPriceMeasure_sub`, `ProbabilityTheory.convexOrder_iff_callPriceMeasure_le_and_tendsto_sub_atBot`

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Denuit, Dhaene, Goovaerts & Kaas 2005](https://doi.org/10.1002/0470016450), *Actuarial Theory for Dependent Risks*; [Denuit, Lefevre & Shaked 1998](https://doi.org/10.7153/mia-01-56), *The s-convex orders among real random variables, with applications*; [Müller 1997](https://doi.org/10.1016/s0167-6687(97)00032-2), *Stop-loss order for portfolios of dependent risks*; [Karlin & Novikoff 1963](https://doi.org/10.2140/pjm.1963.13.1251), *Generalized convex inequalities*


### Irreducible Convex Order and Potential-Theoretic Component Decomposition on `ℝ`

`PaperLib.Probability.ConvexOrder.Irreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Irreducible.lean) · 54 public theorems · 9 definitions · 1,341 lines

Flags: 2 formalization caveats

One-dimensional potential-theoretic decomposition of convex stochastic order and transport-plan martingale couplings on `ℝ`:

1. `ProbabilityTheory.potentialStrictSet`, `ProbabilityTheory.potentialZeroSet`, and `ProbabilityTheory.IsIrreducibleConvexOrder`.
2. Nonnegativity, `2`-Lipschitz continuity, openness of `potentialStrictSet μ ν`, and vanishing at `±∞` of `x ↦ measurePotential ν x - measurePotential μ x` under `ConvexOrder`.
3. Endpoint trapping and no-crossing at potential-coincidence points (`u_μ(c) = u_ν(c)`) for `ProbabilityTheory.IsMartingaleCouplingMeasure`.
4. Countable open-interval decomposition (`ProbabilityTheory.openIntervalComponent`, `ProbabilityTheory.potentialComponent`), diagonal coupling restriction on `I_0`, and countable reconstruction `π = Measure.sum π_n`.

**Main declarations**

- `ProbabilityTheory.potentialStrictSet`, `ProbabilityTheory.potentialZeroSet`, `ProbabilityTheory.IsIrreducibleConvexOrder`: strict/coincidence loci and irreducible convex order.
- `ProbabilityTheory.lipschitzWith_two_measurePotential_sub`, `ProbabilityTheory.ConvexOrder.tendsto_measurePotential_sub_atTop`, `ProbabilityTheory.ConvexOrder.tendsto_measurePotential_sub_atBot`: regularity and `±∞` limits.
- `ProbabilityTheory.IsMartingaleCouplingMeasure.ae_no_crossing_of_measurePotential_eq`, `ProbabilityTheory.IsMartingaleCouplingMeasure.ae_mul_sub_nonneg_of_measurePotential_eq`: endpoint trapping and no-atom-splitting.
- `ProbabilityTheory.openIntervalComponent`, `ProbabilityTheory.potentialComponent`, `ProbabilityTheory.IsMartingaleCouplingMeasure.restrict_potentialZeroSet_eq_diagonalCoupling`, `ProbabilityTheory.IsMartingaleCouplingMeasure.sum_restrict_potentialComponent_eq`: open-interval partition and Beiglböck–Nutz–Touzi component disintegration.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians*; [Beiglböck & Juillet 2016](https://doi.org/10.1214/14-aop966), *On a problem of optimal transport under marginal martingale constraints*; [Beiglböck, Nutz & Touzi 2015](https://arxiv.org/abs/1507.00671), *Complete Duality for Martingale Optimal Transport on the Line*


### Irreducible Component Normalization, Local Compactness, and Witnesses on `ℝ`

`PaperLib.Probability.ConvexOrder.IrreducibleCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/IrreducibleCompactness.lean) · 11 public theorems · 1 definitions · 922 lines

Irreducibility of normalized Beiglböck–Nutz–Touzi open-interval components, local uniform boundedness of sequences of convex functions under `ProbabilityTheory.IsIrreducibleConvexOrder`, and explicit positive, degenerate, and reducible-but-not-irreducible witnesses on `ℝ`:

1. **Irreducibility of normalized active components** (`ProbabilityTheory.IsMartingaleCouplingMeasure.isIrreducibleConvexOrder_normalized_component`): for each active open-interval component `I_k := openIntervalComponent (potentialStrictSet μ ν) k` with `μ I_k ≠ 0`, normalizing `μ.restrict I_k` and `(π.restrict (I_k ×ˢ Set.univ)).snd` by `(μ I_k)⁻¹` yields a pair in `ProbabilityTheory.IsIrreducibleConvexOrder`.
2. **Local uniform boundedness on compact subintervals** (`ProbabilityTheory.exists_bound_on_compact_of_isIrreducibleConvexOrder`, `ProbabilityTheory.exists_bound_on_compact_of_isIrreducibleConvexOrder_univ`): if `IsIrreducibleConvexOrder μ ν` and `χ : ℕ → ℝ → ℝ` is a sequence of nonnegative convex functions with uniformly bounded `μ`-expectations and uniformly bounded integral gaps `∫ y, χ n y ∂ν - ∫ x, χ n x ∂μ ≤ C`, then `χ` is uniformly bounded on compact subintervals covering `potentialStrictSet μ ν`.
3. **Non-trivial witnesses and sharpness**:
- `ProbabilityTheory.isIrreducibleConvexOrder_barycentricBalayage_uniformMeasure` and `ProbabilityTheory.exists_isIrreducibleConvexOrder`: explicit symmetric two-point balayage vs. uniform law witness of `ProbabilityTheory.IsIrreducibleConvexOrder`.
- `ProbabilityTheory.not_isIrreducibleConvexOrder_self`, `ProbabilityTheory.not_isIrreducibleConvexOrder_dirac_zero`, and `ProbabilityTheory.exists_convexOrder_not_isIrreducibleConvexOrder`: failure of reflexivity and reducible-but-not-irreducible counterexamples.

**Main declarations**

- `ProbabilityTheory.IsMartingaleCouplingMeasure.isIrreducibleConvexOrder_normalized_component`: irreducibility of normalized active open-interval components.
- `ProbabilityTheory.IsIrreducibleConvexOrder.measure_closure_compl_eq_zero`, `ProbabilityTheory.IsIrreducibleConvexOrder.measure_Iio_pos_of_mem`, `ProbabilityTheory.IsIrreducibleConvexOrder.measure_Ioi_pos_of_mem`, `ProbabilityTheory.exists_bound_on_compact_of_isIrreducibleConvexOrder`, `ProbabilityTheory.exists_bound_on_compact_of_isIrreducibleConvexOrder_univ`: boundary support and local uniform boundedness of convex sequences.
- `ProbabilityTheory.isIrreducibleConvexOrder_barycentricBalayage_uniformMeasure`, `ProbabilityTheory.exists_isIrreducibleConvexOrder`, `ProbabilityTheory.not_isIrreducibleConvexOrder_self`, `ProbabilityTheory.not_isIrreducibleConvexOrder_dirac_zero`, `ProbabilityTheory.exists_convexOrder_not_isIrreducibleConvexOrder`: positive and negative witnesses.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Beiglböck & Juillet 2016](https://doi.org/10.1214/14-aop966), *On a problem of optimal transport under marginal martingale constraints*; [Beiglböck, Nutz & Touzi 2015](https://arxiv.org/abs/1507.00671), *Complete Duality for Martingale Optimal Transport on the Line*


### Lorenz Curve, Lorenz Stochastic Order, Gini Index, and Pietra Index

`PaperLib.Probability.ConvexOrder.Lorenz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Lorenz.lean) · 49 public theorems · 4 definitions · 1,167 lines

This module develops the one-dimensional Lorenz curve `ProbabilityTheory.lorenzCurve`, the Lorenz stochastic order `ProbabilityTheory.LorenzOrder`, the scale-normalized equivalence with `ProbabilityTheory.ConvexOrder`, zero-atom monotonicity, and the Gini and Pietra (Hoover / Robin Hood) inequality indices on `Measure ℝ`:

1. **Lorenz curve (`ProbabilityTheory.lorenzCurve`)**: endpoint values at `0` and `1`, monotonicity and `[0, 1]`-range for nonnegative laws with positive mean, continuity on `[0, 1]`, the majorant bound `lorenzCurve ν u ≤ u`, and exact evaluation on Dirac masses.
2. **Lorenz stochastic order (`ProbabilityTheory.LorenzOrder`)**: preorder reflexivity and transitivity on nonnegative finite-first-moment laws with strictly positive mean.
3. **Lorenz–Convex order equivalence**: scale invariance of `ProbabilityTheory.ConvexOrder` under positive division (`ProbabilityTheory.convexOrder_map_div_iff`), exact equivalence between `LorenzOrder μ ν` and `ConvexOrder` of mean-normalized pushforwards (`ProbabilityTheory.lorenzOrder_iff_convexOrder_map_div`), equal-mean equivalence (`ProbabilityTheory.lorenzOrder_iff_convexOrder_of_integral_eq`), and implication `ProbabilityTheory.ConvexOrder.lorenzOrder`.
4. **Zero-atom monotonicity (`ProbabilityTheory.LorenzOrder.measureReal_singleton_zero_le`)**: `LorenzOrder μ ν → μ.real {0} ≤ ν.real {0}`.
5. **Gini and Pietra indices (`ProbabilityTheory.giniIndex`, `ProbabilityTheory.pietraIndex`)**: complement-area representation `giniIndex_eq_one_sub`, `[0, 1]` bounds, Dirac vanishing, Gini mean-difference formula `giniIndex_eq_integral_abs_sub_prod`, Pietra stop-loss and mean-absolute-deviation formulas (`pietraIndex_eq_callPriceMeasure_div`, `pietraIndex_eq_integral_abs_sub`), the universal bound `giniIndex_le_two_mul_pietraIndex`, and order monotonicity under `LorenzOrder`.
6. **Non-vacuity and sharpness witnesses**: concrete positive and negative witnesses comparing `Measure.dirac 1` against `(1 / 2 : ℝ≥0∞) • Measure.dirac 0 + (1 / 2 : ℝ≥0∞) • Measure.dirac 2`.

**Main declarations**

- `ProbabilityTheory.lorenzCurve`, `ProbabilityTheory.lorenzCurve_def`, `ProbabilityTheory.lorenzCurve_apply`, `ProbabilityTheory.lorenzCurve_zero`, `ProbabilityTheory.lorenzCurve_one`, `ProbabilityTheory.monotoneOn_lorenzCurve`, `ProbabilityTheory.continuousOn_lorenzCurve`, `ProbabilityTheory.lorenzCurve_mem_Icc`, `ProbabilityTheory.lorenzCurve_le_id`, `ProbabilityTheory.lorenzCurve_dirac`: Lorenz curve definition and analytic/order properties on `[0, 1]`.
- `ProbabilityTheory.LorenzOrder`, `ProbabilityTheory.lorenzOrder_def`, `ProbabilityTheory.lorenzOrder_iff`, `ProbabilityTheory.LorenzOrder.refl`, `ProbabilityTheory.LorenzOrder.trans`: Lorenz stochastic order and preorder laws.
- `ProbabilityTheory.convexOrder_map_div_iff`, `ProbabilityTheory.lorenzOrder_iff_convexOrder_map_div`, `ProbabilityTheory.lorenzOrder_iff_convexOrder_of_integral_eq`, `ProbabilityTheory.ConvexOrder.lorenzOrder`: Lorenz–Convex stochastic order bridge.
- `ProbabilityTheory.LorenzOrder.measureReal_singleton_zero_le`: monotonicity of point mass at `0`.
- `ProbabilityTheory.giniIndex_eq_integral_abs_sub_prod`, `ProbabilityTheory.giniIndex_eq_lorenzCurve`, `ProbabilityTheory.giniIndex_eq_one_sub`, `ProbabilityTheory.giniIndex_nonneg`, `ProbabilityTheory.giniIndex_le_one`, `ProbabilityTheory.giniIndex_dirac`, `ProbabilityTheory.LorenzOrder.giniIndex_le`: Gini index and mean-difference representation reusing `ProbabilityTheory.giniIndex` from `PaperLib.Statistics.Survival.GiniMeanDiff`.
- `ProbabilityTheory.pietraIndex`, `ProbabilityTheory.pietraIndex_def`, `ProbabilityTheory.pietraIndex_nonneg`, `ProbabilityTheory.pietraIndex_le_one`, `ProbabilityTheory.pietraIndex_dirac`, `ProbabilityTheory.pietraIndex_eq_callPriceMeasure_div`, `ProbabilityTheory.pietraIndex_eq_integral_abs_sub`, `ProbabilityTheory.pietraIndex_le_giniIndex`, `ProbabilityTheory.giniIndex_le_two_mul_pietraIndex`, `ProbabilityTheory.LorenzOrder.pietraIndex_le`: Pietra index, stop-loss/MAD identities, and Gini–Pietra inequalities.
- `ProbabilityTheory.lorenzOrder_dirac_one_twoPoint`, `ProbabilityTheory.giniIndex_twoPoint_zero_two`, `ProbabilityTheory.pietraIndex_twoPoint_zero_two`, `ProbabilityTheory.giniIndex_dirac_one_lt_twoPoint`, `ProbabilityTheory.pietraIndex_dirac_one_lt_twoPoint`, `ProbabilityTheory.not_lorenzOrder_twoPoint_dirac_one`, `ProbabilityTheory.exists_ne_lorenzOrder`, `ProbabilityTheory.exists_not_lorenzOrder`: non-vacuity and sharpness witnesses.

**Sources**: [Arnold 1987](https://doi.org/10.1007/978-1-4615-7379-1), *Majorization and the Lorenz Order: A Brief Introduction*; [Arnold & Sarabia 2018](https://doi.org/10.1007/978-3-319-93773-1), *Majorization and the Lorenz Order with Applications in Applied Mathematics and Economics*; [Gastwirth 1971](https://doi.org/10.2307/1909675), *A General Definition of the Lorenz Curve*; [Atkinson 1970](https://doi.org/10.1016/0022-0531(70)90039-6), *On the measurement of inequality*


### Decreasing Rearrangements on `[0, 1]`, Yanagihara's Inequality, Majorization, and Rigidity

`PaperLib.Probability.ConvexOrder.Majorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Majorization.lean) · 29 public theorems · 2 definitions · 1,074 lines

This module develops the real-valued decreasing rearrangement on `[0, 1]` built on `TauCeti`'s `MeasureTheory.Measure.decreasingRearrangement` against `ProbabilityTheory.unitUniformMeasure`, together with four results connecting rearrangements, Lipschitz regularity, and `ProbabilityTheory.ConvexOrder`:

1. **Real-valued decreasing rearrangement (`ProbabilityTheory.unitDecreasingRearrangement`)**: decreasing rearrangement of `max h 0` via `ENNReal.ofReal` (mapping `∞` to `0`), with monotonicity, measurability, range preservation, generalized-inverse superlevel equivalences, left-limit behavior at `1`, identification on antitone functions, equimeasurability (`unitUniformMeasure.map (unitDecreasingRearrangement h) = unitUniformMeasure.map h`), and integral preservation for nonnegative a.e.-bounded functions.
2. **Yanagihara's theorem**: decreasing rearrangement preserves the `K`-Lipschitz property on `[0, 1]` (`ProbabilityTheory.lipschitzOnWith_unitDecreasingRearrangement`), in particular `1`-Lipschitz and continuous regularity on `[0, 1]`.
3. **Continuous Hardy–Littlewood–Pólya majorization and single-crossing criterion**: characterization of `ConvexOrder (unitUniformMeasure.map f) (unitUniformMeasure.map g)` via equal means and prefix-integral domination of `unitDecreasingRearrangement`, plus the single-crossing criterion for antitone functions on `[0, 1]`.
4. **Uniform-law rigidity for `1`-Lipschitz maps**: any `1`-Lipschitz map `h : [0, 1] → [0, 1]` preserving `unitUniformMeasure` satisfies `h u = u` on `[0, 1]` or `h u = 1 - u` on `[0, 1]`, accompanied by explicit evaluations, non-vacuity, and `2`-Lipschitz tent-map sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.unitDecreasingRearrangement`: real-valued decreasing rearrangement on `[0, 1]`.
- `ProbabilityTheory.antitone_unitDecreasingRearrangement`, `ProbabilityTheory.measurable_unitDecreasingRearrangement`, `ProbabilityTheory.lt_unitDecreasingRearrangement_iff`, `ProbabilityTheory.unitDecreasingRearrangement_le_iff`, `ProbabilityTheory.ae_eq_unitDecreasingRearrangement_of_antitoneOn`, `ProbabilityTheory.map_unitDecreasingRearrangement_eq`, `ProbabilityTheory.integral_unitDecreasingRearrangement`: order, superlevel, equimeasurability, and integral properties of `unitDecreasingRearrangement`.
- `ProbabilityTheory.lipschitzOnWith_unitDecreasingRearrangement`, `ProbabilityTheory.lipschitzOnWith_one_unitDecreasingRearrangement`, `ProbabilityTheory.continuousOn_unitDecreasingRearrangement`: Yanagihara's Lipschitz preservation.
- `ProbabilityTheory.convexOrder_iff_forall_integral_unitDecreasingRearrangement_le`, `ProbabilityTheory.convexOrder_of_forall_integral_unitDecreasingRearrangement_le`, `ProbabilityTheory.integral_le_of_single_crossing`, `ProbabilityTheory.convexOrder_of_single_crossing`: Hardy–Littlewood–Pólya majorization and single-crossing criterion for `ProbabilityTheory.ConvexOrder`.
- `ProbabilityTheory.eq_id_or_one_sub_of_lipschitzOnWith_one_map_unitUniformMeasure`: uniform-law rigidity for `1`-Lipschitz self-maps of `[0, 1]`.

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Lorentz 1953](https://doi.org/10.2307/2307574), *An Inequality for Rearrangements*; [Chong 1974](https://doi.org/10.4153/cjm-1974-126-1), *Some Extensions of a Theorem of Hardy, Littlewood and Pólya and Their Applications*; [Almgren & Lieb 1989](https://doi.org/10.1090/s0894-0347-1989-1002633-4), *Symmetric Decreasing Rearrangement Is Sometimes Continuous*


### One-Dimensional Strassen Martingale Coupling Theorem

`PaperLib.Probability.ConvexOrder.MartingaleStrassen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/MartingaleStrassen.lean) · 6 public theorems · 7 definitions · 981 lines

This module proves Strassen's martingale coupling theorem on `ℝ`: two Borel probability measures `μ` and `ν` on `ℝ` stand in convex stochastic order (`ProbabilityTheory.ConvexOrder μ ν`) if and only if there exists a transport-plan one-step martingale coupling (`ProbabilityTheory.IsMartingaleCouplingMeasure π μ ν`), and extends the four-way equivalence `ProbabilityTheory.tfae_convexOrder_real` to a five-way `List.TFAE` characterization.

**Main declarations**

- `ProbabilityTheory.exists_isMartingaleCouplingMeasure_of_convexOrder_real`: Strassen's existence theorem on `ℝ`, constructing a transport-plan martingale coupling `π` from `ConvexOrder μ ν`.
- `ProbabilityTheory.exists_isMartingaleCouplingMeasure_iff_convexOrder_real`: Strassen's characterization on `ℝ`, proving `(∃ π : Measure (ℝ × ℝ), IsMartingaleCouplingMeasure π μ ν) ↔ ConvexOrder μ ν` for Borel probability measures `μ` and `ν`.
- `ProbabilityTheory.tfae_convexOrder_martingaleCoupling_real`: five-way `List.TFAE` equivalence on `ℝ` extending `ProbabilityTheory.tfae_convexOrder_real` with existence of a transport-plan martingale coupling.
- `ProbabilityTheory.exists_isMartingaleCouplingMeasure_of_isCallConvexOrder`: corollary producing a martingale coupling directly from call-option order `IsCallConvexOrder μ ν`.
- `ProbabilityTheory.exists_ne_isMartingaleCouplingMeasure_of_convexOrder`, `ProbabilityTheory.not_exists_isMartingaleCouplingMeasure_dirac_of_ne`: positive and negative non-vacuity / sharpness witnesses on `ℝ`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Hirsch, Profeta, Roynette & Yor 2011](https://doi.org/10.1007/978-88-470-1908-9), *Peacocks and Associated Martingales, with Explicit Constructions*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Beiglböck & Juillet 2016](https://doi.org/10.1214/14-aop966), *On a problem of optimal transport under marginal martingale constraints*


### Distributions Memoryless Up to Scaling, Gnedenko Families, and Extreme-Order Sums

`PaperLib.Probability.ConvexOrder.MemorylessScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/MemorylessScaling.lean) · 62 public theorems · 4 definitions · 923 lines

Functional characterization of distributions that are *memoryless up to scaling*, bridging the three Gnedenko extreme-value families (`expMeasure`, `uniformMeasure` / `betaMeasure 1 β`, `generalizedParetoMeasure`, and `paretoMeasure`) to `TauCeti`'s distribution and quantile APIs, together with closed-form and asymptotic sum identities for harmonic numbers, logarithmic factorials, independent exponential-maximum variances, and Pareto power sums.

**Main declarations**

- `ProbabilityTheory.IsMemorylessUpToScaling`, `ProbabilityTheory.IsMemorylessUpToScalingMeasure`: functional and measure-level memorylessness up to a scaling function `g`.
- `ProbabilityTheory.IsMemorylessUpToScaling.symm_eq`, `ProbabilityTheory.IsMemorylessUpToScaling.scale_eq_one_add_mul`, `ProbabilityTheory.IsMemorylessUpToScaling.scale_zero_eq_one`: symmetry and affine rigidity `g x = 1 + c * x` of the scaling function on the positive-survival half-line.
- `ProbabilityTheory.IsMemorylessUpToScaling.upperQuantile_mul`, `ProbabilityTheory.IsMemorylessUpToScaling.upperQuantile_div_nat`, `ProbabilityTheory.IsMemorylessUpToScalingMeasure.quantile_one_sub_mul`, `ProbabilityTheory.IsMemorylessUpToScalingMeasure.quantile_one_sub_div_nat`: exact affine scaling identities for upper quantiles at `u * v` and `u / j`.
- `ProbabilityTheory.isMemorylessUpToScalingMeasure_expMeasure`, `ProbabilityTheory.isMemorylessUpToScalingMeasure_uniformMeasure`, `ProbabilityTheory.isMemorylessUpToScalingMeasure_betaMeasure_one_left`, `ProbabilityTheory.isMemorylessUpToScalingMeasure_generalizedParetoMeasure`, `ProbabilityTheory.quantile_one_sub_div_expMeasure_one`, `ProbabilityTheory.quantile_one_sub_paretoMeasure_one`, `ProbabilityTheory.quantile_one_sub_div_paretoMeasure`: Gnedenko family bridges to `TauCeti`.
- `ProbabilityTheory.not_isMemorylessUpToScalingMeasure_uniformMeasure_one_two`, `ProbabilityTheory.exists_isMemorylessUpToScaling`, `ProbabilityTheory.exists_not_isMemorylessUpToScaling`: positive and negative witnesses.
- `ProbabilityTheory.sum_log_Icc_eq_log_factorial`, `ProbabilityTheory.sum_harmonic_Icc_eq`, `ProbabilityTheory.sum_div_add_one_Icc_eq`, `ProbabilityTheory.iidExpMaxVar`, `ProbabilityTheory.iidExpMaxVar_le`, `ProbabilityTheory.tendsto_iidExpMaxVar_div_sq`, `ProbabilityTheory.paretoPowerSum`, `ProbabilityTheory.tendsto_paretoPowerSum_div_rpow`, `ProbabilityTheory.tendsto_centralParetoRatio`: exact and asymptotic extreme-order sum identities.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Balkema & de Haan 1974](https://doi.org/10.1214/aop/1176996548), *Residual Life Time at Great Age*; [III 1975](https://doi.org/10.1214/aos/1176343003), *Statistical Inference Using Extreme Order Statistics*; [Gnedenko 1943](https://doi.org/10.2307/1968974), *Sur La Distribution Limite Du Terme Maximum D'Une Serie Aleatoire*


### Complete Mixability of Monotone Densities on Bounded Intervals

`PaperLib.Probability.ConvexOrder.MonotoneMixability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/MonotoneMixability.lean) · 9 public theorems · 0 definitions · 1,315 lines

Prokhorov weak-limit closure of complete mixability on compact intervals, complete mixability of finite decreasing step densities, Wang–Wang's complete-mixability criterion for monotone densities on bounded intervals $[a, b]$, and sharp corollaries for scaled `Beta(1, β)`, truncated `Exp(1)`, and truncated `Pareto(1, α)` distributions.

**Main declarations**

- In `namespace ProbabilityTheory`:
- `isCompletelyMixable_of_decreasingStep`, `isCompletelyMixable_of_tendsto_Icc`.
- `isCompletelyMixable_of_antitoneOn_density`, `isCompletelyMixable_iff_mem_Icc_of_antitoneOn_density`, `isCompletelyMixable_of_monotoneOn_density`.
- `isCompletelyMixable_scaledBetaMeasure_iff`, `isCompletelyMixable_scaledBetaMeasure`, `isCompletelyMixable_cond_Iic_expMeasure_one`, `isCompletelyMixable_cond_Iic_paretoMeasure_one`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Denuit, Dhaene, Goovaerts & Kaas 2005](https://doi.org/10.1002/0470016450), *Actuarial Theory for Dependent Risks*; [Wang & Wang 2011](https://doi.org/10.1016/j.jmva.2011.05.002), *The complete mixability and convex minimization problems with monotone marginal densities*; [Puccetti & Rüschendorf 2011](https://doi.org/10.1016/j.cam.2011.10.015), *Computation of sharp bounds on the distribution of a function of dependent risks*


### Measure Standard Deviation and the Multidimensional Strassen Theorem

`PaperLib.Probability.ConvexOrder.MultidimStrassen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/MultidimStrassen.lean) · 21 public theorems · 4 definitions · 969 lines

This module develops the scalar standard deviation of measures on real normed and inner product spaces, its affine equivariance, degeneracy characterization, and monotonicity under convex stochastic order, and proves Strassen's theorem in finite-dimensional real inner product spaces: two Borel probability measures stand in `ProbabilityTheory.ConvexOrder` if and only if they admit a transport-plan one-step martingale coupling (`ProbabilityTheory.IsMartingaleCouplingMeasure`).

**Main declarations**

- `ProbabilityTheory.measureStdDev`, `ProbabilityTheory.measureStdDev_def`, `ProbabilityTheory.measureStdDev_zero`, `ProbabilityTheory.measureStdDev_nonneg`, `ProbabilityTheory.measureStdDev_sq`, `ProbabilityTheory.measureStdDev_dirac`: scalar standard deviation `√(measureVariance η)` and basic algebraic identities.
- `ProbabilityTheory.measureMean_map_smul`, `ProbabilityTheory.measureVariance_map_smul`, `ProbabilityTheory.measureStdDev_map_smul`, `ProbabilityTheory.measureMean_map_add_const`, `ProbabilityTheory.measureVariance_map_add_const`, `ProbabilityTheory.measureStdDev_map_add_const`: dilation equivariance and translation invariance of mean, variance, and standard deviation.
- `ProbabilityTheory.convexOrder_dirac_measureMean`, `ProbabilityTheory.measureVariance_eq_zero_iff`, `ProbabilityTheory.measureStdDev_eq_zero_iff`, `ProbabilityTheory.measureVariance_le_of_convexOrder`, `ProbabilityTheory.measureStdDev_le_of_convexOrder`: Jensen barycenter lower bound, Dirac characterization of zero variance/standard deviation, and convex-order monotonicity of variance and standard deviation.
- `ProbabilityTheory.exists_isMartingaleCouplingMeasure_of_convexOrder`, `ProbabilityTheory.exists_isMartingaleCouplingMeasure_iff_convexOrder`: multidimensional Strassen martingale coupling existence and characterization in finite-dimensional real inner product Borel spaces.
- `ProbabilityTheory.exists_ne_isMartingaleCouplingMeasure_euclideanSpace_two`, `ProbabilityTheory.not_exists_isMartingaleCouplingMeasure_of_measureMean_ne`, `ProbabilityTheory.exists_not_isMartingaleCouplingMeasure_euclideanSpace_two`: positive and negative non-vacuity and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)` and Banach spaces.

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Strassen 1965](https://doi.org/10.1214/aoms/1177700153), *The Existence of Probability Measures with Given Marginals*; [Ryff 1963](https://doi.org/10.2140/pjm.1963.13.1379), *On the representation of doubly stochastic operators*; [Hobby & Pyke 1965](https://doi.org/10.2140/pjm.1965.15.153), *Doubly stochastic operators obtained from positive operators*


### Two-Crossing Convex Order and Symmetric Power Replacement

`PaperLib.Probability.ConvexOrder.PowerOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/PowerOrder.lean) · 22 public theorems · 2 definitions · 1,104 lines

This module develops reusable Layer 3 probability theory connecting two-crossing density criteria, half-line convex order, the Eskenazis–Nayar–Tkocz symmetrized power profile, and symmetric `L^p` replacement inequalities:

1. **Two-crossing density criterion and half-line convex order**: if two probability densities `f, g` on `ℝ` have equal means and `g - f` changes sign at most twice with pattern `(+, -, +)` across `a, b : ℝ`, then `f · λ ≼_cx g · λ` (`IsCallConvexOrder`, `IsConvexOrderLe`, and `ConvexOrder`). For nonnegative probability measures in `ConvexOrder`, integral dominance extends from globally convex functions to continuous convex and concave functions on `[0, ∞)`.
2. **Symmetrized power profile and symmetric replacement**: for any `x : ℝ`, the Eskenazis–Nayar– Tkocz profile `t ↦ |x + t ^ p⁻¹| ^ p + |x - t ^ p⁻¹| ^ p` is convex on `[0, ∞)` for `1 ≤ p ≤ 2` and concave on `[0, ∞)` for `p ≥ 2`. Consequently, coordinatewise convex ordering of `|X_i|^p` for independent symmetric real random variables implies `L^p` comparison of arbitrary linear combinations (preserving direction for `1 ≤ p ≤ 2` and reversing for `p ≥ 2`).

**Main declarations**

- `ProbabilityTheory.isCallConvexOrder_of_two_crossing_density`, `ProbabilityTheory.convexOrder_of_two_crossing_density`, `ProbabilityTheory.isConvexOrderLe_of_two_crossing_density`: two-crossing density criteria for one-dimensional convex orders.
- `ProbabilityTheory.ConvexOrder.integral_le_of_convexOn_Ici`, `ProbabilityTheory.ConvexOrder.integral_ge_of_concaveOn_Ici`: extension of `ConvexOrder` on `[0, ∞)`-supported measures to continuous convex and concave functions on `[0, ∞)`.
- `ProbabilityTheory.symmPowerProfile`, `ProbabilityTheory.convexOn_symmPowerProfile`, `ProbabilityTheory.concaveOn_symmPowerProfile`: Eskenazis–Nayar–Tkocz convexity/concavity of `t ↦ |x + t ^ p⁻¹| ^ p + |x - t ^ p⁻¹| ^ p` on `[0, ∞)`.
- `ProbabilityTheory.integral_add_mul_rpow_le_of_convexOrder`, `ProbabilityTheory.integral_add_mul_rpow_ge_of_convexOrder`, `ProbabilityTheory.integral_abs_sum_rpow_le_of_convexOrder`, `ProbabilityTheory.integral_abs_sum_rpow_ge_of_convexOrder`: symmetric replacement theorems for `L^p` moments of linear combinations of independent symmetric random variables.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Eskenazis, Nayar & Tkocz 2018](https://doi.org/10.1214/17-aop1242), *Gaussian mixtures: Entropy and geometric inequalities*; [Karlin & Novikoff 1963](https://doi.org/10.2140/pjm.1963.13.1251), *Generalized convex inequalities*


### `L¹` CDF and Survival Representations for Wasserstein Transportation Functionals

`PaperLib.Probability.ConvexOrder.QuantileTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/QuantileTransport.lean) · 10 public theorems · 0 definitions · 322 lines

This module establishes closed-form `L¹` cumulative distribution and survival function integral identities for both the lower and upper `1`-Wasserstein transportation functionals via the symmetric difference layer-cake formula on `(0, 1)`, together with sharpness witnesses showing failure of the `L¹` CDF integral representation for every exponent `r > 1`.

**Main declarations**

- `ProbabilityTheory.lintegral_enorm_quantile_sub_one_sub_eq_lintegral_one_sub_cdf_add`, `ProbabilityTheory.upperWassersteinEDist_one_eq_lintegral_one_sub_cdf_add`: unconditional extended `ℝ≥0∞` `L¹` CDF representation of `upperWassersteinEDist 1`.
- `ProbabilityTheory.intervalIntegral_abs_quantile_sub_eq_integral_abs_cdf_sub`, `ProbabilityTheory.intervalIntegral_abs_quantile_sub_eq_integral_abs_one_sub_cdf`, `ProbabilityTheory.intervalIntegral_abs_quantile_sub_one_sub_eq_integral_one_sub_abs_cdf_add`, `intervalIntegral_abs_quantile_sub_one_sub_eq_integral_one_sub_abs_one_sub_cdf_add`, `ProbabilityTheory.upperWassersteinDist_one_eq_integral_one_sub_abs_cdf_add`, `ProbabilityTheory.upperWassersteinDist_one_eq_integral_one_sub_abs_one_sub_cdf_add`: finite first-moment Bochner `L¹` CDF and survival identities.
- `ProbabilityTheory.upperWassersteinDist_one_twoPointMeasure_zero_one`, `ProbabilityTheory.exists_upperWassersteinDist_ne_integral_cdf_of_one_lt`: exact `r = 1` evaluation on `twoPointMeasure 0 1` and sharpness witness demonstrating failure for all `r > 1`.

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Rachev & Rüschendorf 1998](https://doi.org/10.1007/b98893), *Mass Transportation Problems*; [Vallender 1974](https://doi.org/10.1137/1118101), *Calculation of the Wasserstein Distance Between Probability Distributions on the Line*; [Cuesta & Matran 1989](https://doi.org/10.1214/aop/1176991269), *Notes on the Wasserstein Metric in Hilbert Spaces*


### Bivariate Supermodular Order, Quadratic Cost Rigidity, and Conditional Convex Order

`PaperLib.Probability.ConvexOrder.Supermodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/Supermodular.lean) · 42 public theorems · 8 definitions · 1,266 lines

This module develops bivariate supermodular functions, the bivariate supermodular stochastic order, its Müller–Scarsini concordance characterization via bivariate CDFs on `[0, 1]²`, quadratic cost comparison and equality rigidity via Hoeffding's covariance identity, stop-loss minimum characterizations and law uniqueness for one-dimensional convex order, and the conditional convex order together with its supermodular/concordance characterization.

**Main declarations**

- `ProbabilityTheory.IsSupermodular2D`: bivariate supermodularity `f x₁ y₂ + f x₂ y₁ ≤ f x₁ y₁ + f x₂ y₂` for `x₁ ≤ x₂`, `y₁ ≤ y₂`, with closure rules.
- `ProbabilityTheory.SupermodularOrder`: bivariate supermodular stochastic order tested against continuous supermodular integrable functions, with `SupermodularOrder.refl`, `SupermodularOrder.trans`, `SupermodularOrder.jointCdf_le`, and the Müller–Scarsini equivalence `ProbabilityTheory.supermodularOrder_iff_jointCdf_le` on `[0, 1]²`.
- `ProbabilityTheory.integral_sub_sq_le_of_jointCdf_le`, `ProbabilityTheory.integral_sub_sq_eq_iff_eq_of_jointCdf_le`, `ProbabilityTheory.integral_sub_sq_le_of_supermodularOrder`, `ProbabilityTheory.integral_sub_sq_eq_iff_eq_of_supermodularOrder`: quadratic cost comparison and equality rigidity under equal marginals and bivariate CDF / supermodular ordering.
- `ProbabilityTheory.convexOrder_iff_forall_integral_min_ge`, `ProbabilityTheory.callPriceMeasure_sub_eq_intervalIntegral`, `ProbabilityTheory.eq_of_forall_callPriceMeasure_eq`, `ProbabilityTheory.eq_of_forall_integral_min_eq`: stop-loss minimum characterization of `ProbabilityTheory.ConvexOrder`, interval-integral survival representation of call prices, and law uniqueness from call-price or stop-loss minimum transforms.
- `ProbabilityTheory.CondConvexOrder`, `ProbabilityTheory.condConvexOrder_iff_forall_integral_min_ge`, `ProbabilityTheory.condConvexOrder_iff_jointCdf_le`, `ProbabilityTheory.condConvexOrder_iff_supermodularOrder`, `ProbabilityTheory.map_condKernel_eq_of_jointCdf_eq`: conditional convex order and its characterization via stop-loss minima, bivariate CDFs, and supermodular order, plus law uniqueness for conditional kernels.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Müller & Stoyan 2002](https://openalex.org/W1508957056), *Comparison Methods for Stochastic Models and Risks*; [Müller & Scarsini 2000](https://doi.org/10.1006/jmva.1999.1867), *Some Remarks on the Supermodular Order*; [Tchen 1980](https://doi.org/10.1214/aop/1176994668), *Inequalities for Distributions with Given Marginals*; [Cambanis, Simons & Stout 1976](https://doi.org/10.1007/bf00532695), *Inequalities for E k(X, Y) when the marginals are fixed*


### General-`ℝ²` Supermodular Expectation Comparison and Monotone Pushforwards

`PaperLib.Probability.ConvexOrder.SupermodularComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/SupermodularComparison.lean) · 14 public theorems · 3 definitions · 598 lines

This module extends the Müller–Scarsini bivariate supermodular expectation comparison from compactly supported measures on `[0, 1]²` to general probability measures on `ℝ²` via monotone quantile clamping and dominated convergence.

**Main declarations**

- `ProbabilityTheory.IsSupermodular2D.comp_monotone`, `ProbabilityTheory.isSupermodular2D_neg_comp_sub_of_convexOn`, `ProbabilityTheory.isSupermodular2D_neg_abs_sub_rpow`, `ProbabilityTheory.isSupermodular2D_copula_cdf`, `ProbabilityTheory.IsSupermodular2D.sub_slices`: closure and canonical examples of bivariate supermodularity.
- `ProbabilityTheory.fst_map_prodMap_eq`, `ProbabilityTheory.snd_map_prodMap_eq`, `ProbabilityTheory.jointCdf_map_prodMap_le`: marginal identities and preservation of pointwise joint CDF dominance under monotone product pushforwards.
- `ProbabilityTheory.integral_le_of_jointCdf_le_of_bounded`, `ProbabilityTheory.integral_le_of_jointCdf_le`: general-`ℝ²` expectation comparison for continuous supermodular integrands (bounded and slice-integrable unbounded cases).
- `ProbabilityTheory.integral_mul_le_of_monotone_of_jointCdf_le`, `ProbabilityTheory.integral_mul_le_of_antitone_of_jointCdf_le`, `ProbabilityTheory.integral_copula_cdfUnit_le_of_jointCdf_le`: comparison results for possibly discontinuous monotone/antitone `L²` products and copula evaluations at atomic marginals.
- `ProbabilityTheory.strict_supermodular_comparison_twoPointMeasure`: strict supermodular comparison across the antithetic, independent, and comonotone couplings on `twoPointMeasure 0 1`.

**Sources**: [Müller & Stoyan 2002](https://openalex.org/W1508957056), *Comparison Methods for Stochastic Models and Risks*; [Rachev & Rüschendorf 1998](https://doi.org/10.1007/b98893), *Mass Transportation Problems*; [Müller & Scarsini 2000](https://doi.org/10.1006/jmva.1999.1867), *Some Remarks on the Supermodular Order*; [Tchen 1980](https://doi.org/10.1214/aop/1176994668), *Inequalities for Distributions with Given Marginals*


### Archimedes' Hat-Box Projection, Uniform Joint Mixability, and Two-Step Uniform Mixtures

`PaperLib.Probability.ConvexOrder.UniformMixability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/UniformMixability.lean) · 11 public theorems · 2 definitions · 1,414 lines

Geometric joint mixability of uniform intervals via Archimedes' hat-box projection of the unit sphere $S^2$ and planar polygon closure, finite convex closure of complete mixability, and an exact two-region decomposition proving complete mixability for two-step decreasing uniform mixtures on $[0, 1]$.

**Main declarations**

- In `namespace ProbabilityTheory`:
- `exists_polygon_vectors`, `map_hatBoxProj_eq_uniformMeasure`, `uniformOrDirac`, `uniformOrDirac_def`, `uniformOrDirac_of_lt`, `uniformOrDirac_of_le`, `uniformOrDirac_self`, `isProbabilityMeasure_uniformOrDirac`, `isCompletelyMixable_avg_uniformInterval`, `isCompletelyMixable_convex`, `isCompletelyMixable_finset_convex`.
- `twoStepUniform`, `twoStepUniform_def`, `isCompletelyMixable_twoStepUniform`.

**Sources**: [Shaked & Shanthikumar 2007](https://doi.org/10.1007/978-0-387-34675-5), *Stochastic Orders*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Wang & Wang 2016](https://doi.org/10.1287/moor.2015.0755), *Joint Mixability*; [Gaffke & Rüschendorf 1981](https://doi.org/10.1080/02331938108842712), *On a Class of Extremal Problems in Statistics*; [Embrechts & Puccetti 2009](https://doi.org/10.1016/j.jmva.2009.07.004), *Bounds for the sum of dependent risks having overlapping marginals*


### Upper Wasserstein Transportation Functional and `L^r` (`1 ≤ r`) Rearrangement Bounds

`PaperLib.Probability.ConvexOrder.UpperWasserstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ConvexOrder/UpperWasserstein.lean) · 23 public theorems · 3 definitions · 522 lines

This module defines the upper transportation functional `upperWassersteinEDist` and its real counterpart `upperWassersteinDist` (maximizing `‖x - y‖_{L^p(π)}` over all couplings `π` of `μ` and `ν`), proves its basic symmetry, exponent-monotonicity, and Dirac identities, establishes unconditional `L^r` (`1 ≤ r`) extremality of the antithetic quantile coupling, and derives Bochner and interval-integral quantile representations alongside two-point strict separation witnesses.

**Main declarations**

- `ProbabilityTheory.upperWassersteinEDist`, `ProbabilityTheory.upperWassersteinEDist_def`, `ProbabilityTheory.le_upperWassersteinEDist`, `ProbabilityTheory.upperWassersteinEDist_le`, `ProbabilityTheory.upperWassersteinEDist_comm`, `ProbabilityTheory.wassersteinEDist_le_upperWassersteinEDist`, `ProbabilityTheory.upperWassersteinEDist_mono_exponent`, `ProbabilityTheory.upperWassersteinEDist_dirac_left`, `ProbabilityTheory.upperWassersteinEDist_dirac_right`: extended upper `p`-Wasserstein transportation functional and basic API.
- `ProbabilityTheory.upperWassersteinDist`, `ProbabilityTheory.upperWassersteinDist_def`, `ProbabilityTheory.upperWassersteinDist_nonneg`, `ProbabilityTheory.upperWassersteinDist_comm`: real-valued upper `r`-Wasserstein transportation functional.
- `ProbabilityTheory.lintegral_edist_rpow_le_antitheticCoupling`, `ProbabilityTheory.eLpNorm_edist_antitheticCoupling`, `ProbabilityTheory.upperWassersteinEDist_eq_eLpNorm_quantile_sub_one_sub`, `ProbabilityTheory.upperWassersteinEDist_rpow_eq_lintegral_rpow_enorm_quantile_one_sub`: unconditional `L^r` (`1 ≤ r`) antithetic extremality and quantile formulas.
- `ProbabilityTheory.integral_rpow_abs_sub_quantileCoupling_le`, `ProbabilityTheory.integral_rpow_abs_sub_le_antitheticCoupling`, `ProbabilityTheory.integral_rpow_abs_sub_quantileCoupling`, `ProbabilityTheory.integral_rpow_abs_sub_antitheticCoupling`, `ProbabilityTheory.wassersteinDist_rpow_eq_intervalIntegral_quantile_sub`, `ProbabilityTheory.upperWassersteinDist_rpow_eq_intervalIntegral_quantile_sub_one_sub`: finite moment `L^r` (`1 ≤ r`) Bochner extremality and interval-integral quantile identities.
- `ProbabilityTheory.upperWassersteinEDist_twoPointMeasure_zero_one`, `ProbabilityTheory.strict_separation_wasserstein_upperWasserstein_twoPointMeasure`: separation `W₂(μ₀, μ₀) = 0 < 1 = W̄₂(μ₀, μ₀)` on `twoPointMeasure 0 1`.

**Sources**: [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians*; [Vallender 1974](https://doi.org/10.1137/1118101), *Calculation of the Wasserstein Distance Between Probability Distributions on the Line*; [Borell 1973](https://doi.org/10.2140/pjm.1973.47.39), *A note on an inequality for rearrangements*; [Lorentz 1953](https://doi.org/10.2307/2307574), *An Inequality for Rearrangements*


