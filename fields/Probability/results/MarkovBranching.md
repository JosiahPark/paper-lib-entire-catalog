# Markov Branching

Area `PaperLib.Probability.MarkovBranching` of DeepMind's PaperLib: 11 modules, 180 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BranchingMoments` | 5 | Non-Explosion and First Moment of Continuous-Time Markov Branching Trees |
| `ConvolutionAsymptotics` | 11 | Karamata Uniform Convolution Asymptotics for Regularly Varying Functions |
| `GeneratingFunction` | 14 | Generating Function, Renewal Equation, and Kolmogorov Backward ODE |
| `LimitDistributions` | 40 | Limiting Probability Distributions for Markov Branching with Immigration |
| `ParameterizedConvolutions` | 3 | Parameterized Laplace and Stable-Regime Convolution Limits |
| `PoissonImmigration` | 28 | Markov Branching Processes with Non-Homogeneous Poisson Immigration |
| `RegularVariationConvolution` | 14 | Composition, Primitive, and Convolution Asymptotics for Regularly Varying Functions |
| `ScaleFunctions` | 31 | Invariant Measure Generating Function and Critical Scale Functions |
| `StationaryImmigration` | 7 | Stationary Discrete Immigration Distribution and Continuous-Time Convergence Bridges |
| `TailConvolutions` | 2 | Tail-Equivalent Fixed-Parameter Convolution Asymptotics |
| `Tree` | 25 | Continuous-Time Ulam–Harris Markov Branching Trees |

### Non-Explosion and First Moment of Continuous-Time Markov Branching Trees

`PaperLib.Probability.MarkovBranching.BranchingMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/BranchingMoments.lean) · 5 public theorems · 0 definitions · 508 lines

Proves almost-sure finiteness (`ProbabilityTheory.ae_lt_top_continuousBranchingCountENN`), integrability (`ProbabilityTheory.integrable_continuousBranchingCount`), and the exact exponential first-moment formula $\mathbb{E}_{\mu, \nu}[Z(t)] = \mathrm{e}^{(m(\nu) - 1)\mu t}$ (`ProbabilityTheory.integral_continuousBranchingCount`) for continuous-time Ulam–Harris Markov branching processes under finite offspring mean.

**Main declarations**

- `ProbabilityTheory.ae_lt_top_continuousBranchingCountENN`
- `ProbabilityTheory.integrable_continuousBranchingCount`
- `ProbabilityTheory.hasDerivAt_intervalIntegral_Icc`, `ProbabilityTheory.hasDerivWithinAt_intervalIntegral_Icc_right`
- `ProbabilityTheory.integral_continuousBranchingCount`

**Sources**: [Haccou, Jagers & Vatutin 2005](https://doi.org/10.1017/cbo9780511629136), *Branching Processes: Variation, Growth, and Extinction of Populations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*


### Karamata Uniform Convolution Asymptotics for Regularly Varying Functions

`PaperLib.Probability.MarkovBranching.ConvolutionAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/ConvolutionAsymptotics.lean) · 11 public theorems · 0 definitions · 1,398 lines

This module establishes Karamata-type asymptotic equivalents for convolutions $\int_0^t r(t - u) q(u)\,\mathrm{d}u$, where $r$ is a Borel measurable regularly varying intensity (without monotonicity assumptions) and $q$ is a non-increasing kernel. Parameterized Laplace-type and tail-equivalent convolution asymptotics are developed in `PaperLib.Probability.MarkovBranching.ParameterizedConvolutions`.

**Main declarations**

- **Beta reflection identity**: `Asymptotics.beta_one_sub_eq_pi_div_sin`.
- **Convolution integrability and unparameterized asymptotics**: `Asymptotics.convolution_intervalIntegrable`, `Asymptotics.convolution_isEquivalent_of_ge_one_ge_one`, `Asymptotics.convolution_isEquivalent_of_ge_one_lt_one`, `Asymptotics.convolution_isEquivalent_of_lt_one_ge_one`, `Asymptotics.convolution_isEquivalent_of_lt_one_lt_one`, `Asymptotics.convolution_isEquivalent_of_add_eq_one` (and `_of_antitone` companions).

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Seneta 1976](https://doi.org/10.1007/bfb0079658), *Regularly Varying Functions*


### Generating Function, Renewal Equation, and Kolmogorov Backward ODE

`PaperLib.Probability.MarkovBranching.GeneratingFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/GeneratingFunction.lean) · 14 public theorems · 1 definitions · 652 lines

Establishes the single-ancestor probability generating function $F(t; s) = \mathbb{E}_{\mu, \nu}[s^{Z(t)}]$ (`ProbabilityTheory.continuousBranchingPGF`), its renewal integral equation (`ProbabilityTheory.continuousBranchingPGF_renewal_eq`), continuity in both time and argument, the Kolmogorov backward ordinary differential equation (`ProbabilityTheory.hasDerivWithinAt_continuousBranchingPGF`, `ProbabilityTheory.hasDerivAt_continuousBranchingPGF`), Grönwall uniqueness (`ProbabilityTheory.eq_continuousBranchingPGF_of_hasDerivWithinAt`), and the branching semigroup identity (`ProbabilityTheory.continuousBranchingPGF_add`).

**Main declarations**

- `ProbabilityTheory.continuousBranchingPGF`, `ProbabilityTheory.continuousBranchingPGF_nonneg`, `ProbabilityTheory.continuousBranchingPGF_le_one`, `ProbabilityTheory.continuousBranchingPGF_zero_time`, `ProbabilityTheory.continuousBranchingPGF_one_arg`, `ProbabilityTheory.continuousBranchingPGF_one_time_lt_one`.
- `ProbabilityTheory.continuousBranchingPGF_renewal_eq`, `ProbabilityTheory.continuousOn_continuousBranchingPGF`, `ProbabilityTheory.continuousOn_continuousBranchingPGF_arg`, `ProbabilityTheory.hasDerivWithinAt_continuousBranchingPGF`, `ProbabilityTheory.hasDerivAt_continuousBranchingPGF`, `ProbabilityTheory.eq_continuousBranchingPGF_of_hasDerivWithinAt`, `ProbabilityTheory.continuousBranchingPGF_add`, `ProbabilityTheory.continuousOn_pmf_pgf_Icc`.

**Sources**: [Haccou, Jagers & Vatutin 2005](https://doi.org/10.1017/cbo9780511629136), *Branching Processes: Variation, Growth, and Extinction of Populations*; [Çinlar 2011](https://doi.org/10.1007/978-0-387-87859-1), *Probability and Stochastics*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*


### Limiting Probability Distributions for Markov Branching with Immigration

`PaperLib.Probability.MarkovBranching.LimitDistributions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/LimitDistributions.lean) · 40 public theorems · 7 definitions · 1,257 lines

Constructive continuous and mixed limiting probability laws arising in critical and infinite-variance continuous-time Markov branching processes with non-homogeneous Poisson immigration, together with their Laplace transforms, atomlessness, and `cdf` regularity under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.isContinuousCompletelyMonotoneOnIoi_branchingPowerLaplace`: complete monotonicity on $(0, \infty)$ and continuity on $[0, \infty)$ of $\lambda \mapsto 1 - \lambda^\alpha (1 + \lambda^\gamma)^{-\alpha / \gamma}$.
- `ProbabilityTheory.branchingPowerLimitMeasure`: power-Mittag--Leffler law $D(\alpha, \gamma)$ on $[0, \infty)$.
- `ProbabilityTheory.branchingZeroMixturePowerLimitMeasure`: zero-inflated mixture $w \delta_0 + (1 - w) D(\alpha, \gamma)$.
- `ProbabilityTheory.branchingMittagLefflerMixtureMeasure`: zero-inflated Mittag--Leffler mixture $\frac{d}{1 + d} \delta_0 + \frac{1}{1 + d} \mathrm{ML}(\gamma, 1)$.
- `ProbabilityTheory.betaUnitMeasure`, `ProbabilityTheory.branchingBetaPowerLimitMeasure`: Beta-power scale mixture $D_1(\theta, \alpha, \gamma)$ of $U^{1 / \gamma} X$.
- `ProbabilityTheory.branchingCompoundLimitMeasure`: zero-truncated compound-Poisson limit law $D_2(\theta, \alpha, \gamma)$.
- `ProbabilityTheory.branchingStableLimitMeasure`: one-sided $\alpha$-stable law $D_3(\alpha)$ with Laplace transform $e^{-\lambda^\alpha}$, identified with `stableSubMeasure (2 * α) 1` on $(0, 1)$ and `Measure.dirac 1` at $1$.

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Mitov & Yanev 2013](https://doi.org/10.1134/s0081543813060151), *Sevastyanov branching processes with non-homogeneous Poisson immigration*; [Lamperti 1967](https://doi.org/10.1090/s0002-9904-1967-11762-2), *Continuous state branching processes*; [Hyrien, Mitov & Yanev 2017](https://doi.org/10.1017/jpr.2017.18), *Subcritical Sevastyanov branching processes with nonhomogeneous Poisson immigration*


### Parameterized Laplace and Stable-Regime Convolution Limits

`PaperLib.Probability.MarkovBranching.ParameterizedConvolutions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/ParameterizedConvolutions.lean) · 3 public theorems · 0 definitions · 1,302 lines

This module establishes parameterized Laplace-type and stable-regime convolution limits $\int_0^t r(t - u) h(t, u)\,\mathrm{d}u$ for Borel measurable regularly varying intensities $r$ and non-increasing kernels $h(t, \cdot)$.

**Main declarations**

- `Asymptotics.tendsto_convolution_div_of_ge_one`
- `Asymptotics.tendsto_convolution_div_of_lt_one`
- `Asymptotics.tendsto_convolution_stable_regime`

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Haccou, Jagers & Vatutin 2005](https://doi.org/10.1017/cbo9780511629136), *Branching Processes: Variation, Growth, and Extinction of Populations*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Seneta 1976](https://doi.org/10.1007/bfb0079658), *Regularly Varying Functions*


### Markov Branching Processes with Non-Homogeneous Poisson Immigration

`PaperLib.Probability.MarkovBranching.PoissonImmigration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/PoissonImmigration.lean) · 28 public theorems · 13 definitions · 1,074 lines

Flags: 1 formalization caveat

Constructs the marked Poisson random measure representation of a continuous-time Markov branching process with non-homogeneous Poisson immigration (MBPNPI), proves almost-sure non-explosion even when the batch-size distribution has infinite mean, and establishes the Sevastyanov--Yanev probability generating function identity $\Phi(t; s) = \exp(-I(t; s))$ together with conditional generating functions and Laplace transforms.

**Main declarations**

- `ProbabilityTheory.ImmigrationMark`, `ProbabilityTheory.immigrationTreeSeqMeasure`, `ProbabilityTheory.immigrationBatchLaw`, `ProbabilityTheory.immigrationTimeIntensity`, `ProbabilityTheory.sigmaFinite_immigrationTimeIntensity`, `ProbabilityTheory.immigrationIntensity`, `ProbabilityTheory.sigmaFinite_immigrationIntensity`.
- `ProbabilityTheory.immigrationResponseENN`, `ProbabilityTheory.measurable_immigrationResponseENN`, `ProbabilityTheory.immigrationBranchingCountENN`, `ProbabilityTheory.measurable_immigrationBranchingCountENN`, `ProbabilityTheory.immigrationBranchingCount`, `ProbabilityTheory.measurable_immigrationBranchingCount`.
- `ProbabilityTheory.ae_lt_top_immigrationBranchingCountENN`, `ProbabilityTheory.ae_natCast_immigrationBranchingCount`.
- `ProbabilityTheory.branchingImmigrationQ`, `ProbabilityTheory.branchingImmigrationI`, `ProbabilityTheory.immigrationPGF`.
- `ProbabilityTheory.pgf_immigrationBranchingCount_eq`, `ProbabilityTheory.prob_pos_immigrationBranchingCount_eq`, `ProbabilityTheory.condPGF_immigrationBranchingCount_eq`, `ProbabilityTheory.laplace_immigrationBranchingCount_eq`, `ProbabilityTheory.condLaplace_immigrationBranchingCount_eq`.

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Mitov & Yanev 2013](https://doi.org/10.1134/s0081543813060151), *Sevastyanov branching processes with non-homogeneous Poisson immigration*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Hyrien, Mitov & Yanev 2016](https://doi.org/10.1007/978-3-319-31641-3_9), *Supercritical Sevastyanov Branching Processes with Non-homogeneous Poisson Immigration*


### Composition, Primitive, and Convolution Asymptotics for Regularly Varying Functions

`PaperLib.Probability.MarkovBranching.RegularVariationConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/RegularVariationConvolution.lean) · 14 public theorems · 0 definitions · 996 lines

This module extends Karamata's regular variation theory in `PaperLib.Analysis.Asymptotics.RegularVariation`, `PaperLib.Analysis.Asymptotics.Karamata`, and `PaperLib.Analysis.Asymptotics.KaramataInverse` to composition, primitive integration across all index regimes, and Karamata uniform convolution asymptotics for non-monotone measurable kernels.

**Main declarations**

- **Composition and tail limits**: `Asymptotics.IsRegularlyVarying.tendsto_atTop_of_pos`, `Asymptotics.IsRegularlyVarying.tendsto_nhds_zero_of_neg`, `Asymptotics.IsRegularlyVarying.comp`, `Asymptotics.IsSlowlyVarying.comp_isRegularlyVarying`, `Asymptotics.IsRegularlyVarying.tendsto_comp_div_atTop_zero`.
- **Primitive asymptotics for $R(t) = \int_0^t r(u)\,\mathrm{d}u$**: `Asymptotics.integral_pos_of_pos`, `Asymptotics.eventually_pos_integral_of_rpow_mul`, `Asymptotics.integrableOn_Ioi_of_gt_one`, `Asymptotics.tendsto_integral_atTop_of_gt_one`, `Asymptotics.isSlowlyVarying_integral_of_ge_one`, `Asymptotics.tendsto_mul_div_integral_atTop_of_ge_one`, `Asymptotics.isEquivalent_integral_of_lt_one`, `Asymptotics.isRegularlyVarying_integral_of_lt_one`, `Asymptotics.tendsto_integral_atTop_of_lt_one`.
- **Convolution asymptotics for $\int_0^t r(t - u) q(u)\,\mathrm{d}u$**: `Asymptotics.convolution_isEquivalent_of_ge_one_ge_one`, `Asymptotics.convolution_isEquivalent_of_ge_one_lt_one`, `Asymptotics.convolution_isEquivalent_of_lt_one_ge_one`, `Asymptotics.convolution_isEquivalent_of_lt_one_lt_one`, `Asymptotics.beta_one_sub_eq_pi_div_sin` (and `_of_antitone` companions).
- **Parameterized convolution asymptotics for $\int_0^t r(t - u) h(t, u)\,\mathrm{d}u$**: `Asymptotics.convolution_tail_isEquivalent_of_integrable`, `Asymptotics.convolution_tail_isEquivalent_of_divergent`, `Asymptotics.tendsto_convolution_div_of_ge_one`, `Asymptotics.tendsto_convolution_div_of_lt_one`, `Asymptotics.tendsto_convolution_stable_regime`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Seneta 1976](https://doi.org/10.1007/bfb0079658), *Regularly Varying Functions*


### Invariant Measure Generating Function and Critical Scale Functions

`PaperLib.Probability.MarkovBranching.ScaleFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/ScaleFunctions.lean) · 31 public theorems · 4 definitions · 740 lines

Flags: 2 formalization caveats

Develops the invariant measure generating function $U(s) = \int_0^s (f(u) - u)^{-1}\,\mathrm{d}u$ (`ProbabilityTheory.branchingInvariantPGF`) and transformed scale functions $V(x) = U(1 - x^{-1})$ (`ProbabilityTheory.branchingScaleV`) and $W = V^{-1}$ (`ProbabilityTheory.branchingScaleW`) for critical continuous-time Markov branching processes, proving the linearization $U(F(t; s)) = U(s) + \mu t$, the scale inversion $(1 - F(t; s))^{-1} = W(\mu t + V((1 - s)^{-1}))$, and Karamata regular variation of $V$ and $W$ when $f(s) = s + (1 - s)^{\gamma + 1} L((1 - s)^{-1})$.

**Main declarations**

- `ProbabilityTheory.sub_lt_pgf_of_isCritical`, `ProbabilityTheory.branchingInvariantPGF`, `ProbabilityTheory.hasDerivWithinAt_branchingInvariantPGF`, `ProbabilityTheory.continuousOn_branchingInvariantPGF`, `ProbabilityTheory.strictMonoOn_branchingInvariantPGF`, `ProbabilityTheory.branchingInvariantPGF_pgf_eq`, `ProbabilityTheory.tendsto_branchingInvariantPGF_nhdsLT_one`.
- `ProbabilityTheory.branchingScaleV`, `ProbabilityTheory.branchingScaleW`, `ProbabilityTheory.inv_one_sub_continuousBranchingPGF`, `ProbabilityTheory.inv_one_sub_continuousBranchingPGF_zero`.
- `ProbabilityTheory.offspringMean_eq_one_of_pgf_rpow`, `ProbabilityTheory.lt_one_apply_one_of_pgf_rpow`, `ProbabilityTheory.pos_of_pgf_rpow`, `ProbabilityTheory.branchingScaleV_eq_integral`, `ProbabilityTheory.isRegularlyVarying_branchingScaleV`, `ProbabilityTheory.tendsto_branchingScaleW_atTop`, `ProbabilityTheory.isRegularlyVarying_branchingScaleW`.
- `ProbabilityTheory.criticalBinaryPMF`, `ProbabilityTheory.pgf_criticalBinaryPMF`.

**Sources**: [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Haccou, Jagers & Vatutin 2005](https://doi.org/10.1017/cbo9780511629136), *Branching Processes: Variation, Growth, and Extinction of Populations*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Seneta 1976](https://doi.org/10.1007/bfb0079658), *Regularly Varying Functions*


### Stationary Discrete Immigration Distribution and Continuous-Time Convergence Bridges

`PaperLib.Probability.MarkovBranching.StationaryImmigration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/StationaryImmigration.lean) · 7 public theorems · 5 definitions · 959 lines

Constructive stationary discrete distribution $\pi$ on $\mathbb{N}$ attached to a critical non-degenerate offspring law $\nu$, nontrivial immigration law $\eta$, and branching rate $\mu > 0$, together with continuous-time (`atTop : Filter ℝ`) weak, `cdf`, and conditional PMF convergence bridges under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.stationaryImmigrationPMF`: stationary discrete distribution $\pi$ on $\mathbb{N}$ with $\pi(\{0\}) = 0$ and generating function $1 - \Delta(s) / Q$ on $[0, 1]$.
- `ProbabilityTheory.tendsto_probabilityMeasure_of_tendsto_laplace_atTop`: continuous-time weak convergence in `ProbabilityMeasure ℝ` from Laplace-transform convergence on $[0, \infty)$.
- `ProbabilityTheory.tendsto_cdf_of_tendsto_laplace_atTop`: continuous-time pointwise `cdf` convergence at continuity points of the limit `cdf`.
- `ProbabilityTheory.tendsto_condNormalizedLaw_and_cdf`, `ProbabilityTheory.tendsto_condNormalizedLaw_cdf_eventually`: continuous-time conditional normalized law and `cdf` convergence bridges from PGF ratios.
- `ProbabilityTheory.tendsto_condPMF_of_pgf`: continuous-time conditional singleton probability convergence from PGF ratios on $[0, 1)$.

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kawazu & Watanabe 1971](https://doi.org/10.1137/1116003), *Branching Processes with Immigration and Related Limit Theorems*; [Mitov & Yanev 2013](https://doi.org/10.1134/s0081543813060151), *Sevastyanov branching processes with non-homogeneous Poisson immigration*; [Hyrien, Mitov & Yanev 2017](https://doi.org/10.1017/jpr.2017.18), *Subcritical Sevastyanov branching processes with nonhomogeneous Poisson immigration*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Tail-Equivalent Fixed-Parameter Convolution Asymptotics

`PaperLib.Probability.MarkovBranching.TailConvolutions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/TailConvolutions.lean) · 2 public theorems · 0 definitions · 260 lines

This module establishes Karamata asymptotic equivalents for convolutions $\int_0^t r(t - u) f(u)\,\mathrm{d}u$ when $f \sim q$ at $+\infty$ for a regularly varying kernel $q$, covering both the integrable tail case ($q \in L^1(0, \infty)$) and the divergent primitive case ($\int_0^t q(u)\,\mathrm{d}u \to +\infty$).

**Main declarations**

- `Asymptotics.convolution_tail_isEquivalent_of_integrable`
- `Asymptotics.convolution_tail_isEquivalent_of_divergent`

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Haccou, Jagers & Vatutin 2005](https://doi.org/10.1017/cbo9780511629136), *Branching Processes: Variation, Growth, and Extinction of Populations*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Seneta 1976](https://doi.org/10.1007/bfb0079658), *Regularly Varying Functions*


### Continuous-Time Ulam–Harris Markov Branching Trees

`PaperLib.Probability.MarkovBranching.Tree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarkovBranching/Tree.lean) · 25 public theorems · 8 definitions · 500 lines

Constructs the canonical continuous-time Ulam–Harris Markov branching tree sample space and product probability measure (`ProbabilityTheory.ContinuousBranchingSample`, `ProbabilityTheory.continuousBranchingMeasure`), subtree shifts (`ProbabilityTheory.branchSubtree`), root decomposition (`ProbabilityTheory.branchSplitRoot`), depth-truncated population counts (`ProbabilityTheory.branchAliveCountLe`), and total population size (`ProbabilityTheory.continuousBranchingCountENN`, `ProbabilityTheory.continuousBranchingCount`).

**Main declarations**

- `ProbabilityTheory.ContinuousBranchingSample`, `ProbabilityTheory.continuousBranchingMeasure`, `ProbabilityTheory.isProbabilityMeasure_continuousBranchingMeasure`.
- `ProbabilityTheory.branchSubtree`, `ProbabilityTheory.branchSplitRoot`, `ProbabilityTheory.map_branchSplitRoot_continuousBranchingMeasure`, `ProbabilityTheory.map_eval_fst_continuousBranchingMeasure`.
- `ProbabilityTheory.branchAliveCountLe`, `ProbabilityTheory.continuousBranchingCountENN`, `ProbabilityTheory.continuousBranchingCount` (with monotonicity and measurability APIs).

**Sources**: [Haccou, Jagers & Vatutin 2005](https://doi.org/10.1017/cbo9780511629136), *Branching Processes: Variation, Growth, and Extinction of Populations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*


