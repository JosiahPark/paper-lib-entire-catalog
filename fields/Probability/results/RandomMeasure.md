# Random Measure

Area `PaperLib.Probability.RandomMeasure` of DeepMind's PaperLib: 19 modules, 672 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BetaProcess` | 49 | Hjort's Beta Process and the Negative Binomial Process |
| `CompletelyRandom` | 44 | Completely Random Measures and Lévy–Itô Jump-Integral Representations |
| `CountingMeasure` | 87 | Space of Locally Finite Counting Measures and Vague Convergence |
| `CoxProcess` | 48 | Directed Cox Processes, Mixed-Poisson Overdispersion, and Poisson–Gamma Marginals |
| `CoxRandomTest` | 22 | Parameter-Directed Poisson Processes, Disintegration, and Random-Set Void Probabilities |
| `DirichletProcess` | 57 | Ferguson's Dirichlet Process, Moment Calculus, and Beta Atom-Mixture Conjugacy |
| `EwensPitman` | 13 | Ewens--Pitman Sampling Formula and EPPF Identities |
| `FactorialPoissonConvergence` | 16 | Poisson Random Measure Convergence via Joint Falling-Factorial Moments |
| `GammaProcess` | 44 | Heterogeneous Gamma Processes and Small-Ball Estimates |
| `GammaRandomMeasure/Basic` | 58 | Gamma Random Measures, Gamma–Dirichlet Factorization, and Existence Constructions |
| `GammaRandomMeasure/Moments` | 22 | Moments, Covariance Calculus, and Real-Line Witnesses for Gamma Random Measures |
| `KallenbergSimple/Basic` | 36 | Box Partitions, Box Integrality, and Dyadic Grid-Laplace Bounds on `Fin d → ℝ` |
| `KallenbergSimple/PoissonLimit` | 3 | Kallenberg's Simple Point-Process Vague Convergence Theorem |
| `PitmanYor` | 40 | The Pitman--Yor Process: Stick-Breaking Definition, Invariance, and Integrability |
| `PoissonExponentialFunctional` | 5 | Complex Characteristic Functional and Exponential Moments of Poisson Random Measures |
| `ProbitStickBreaking` | 52 | Probit Stick-Breaking Processes and Shared-Atom Coincidence Probabilities |
| `StickBreaking` | 33 | Sethuraman's Stick-Breaking Representation and Universal Existence of Dirichlet Processes |
| `VagueConvergence` | 33 | Vague Topology on Locally Finite Measures and Kallenberg's Laplace Convergence Theorem |
| `VagueJoint` | 10 | Joint Vague–Real Weak Convergence and Parameter Continuity of Random Measures |

### Hjort's Beta Process and the Negative Binomial Process

`PaperLib.Probability.RandomMeasure.BetaProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/BetaProcess.lean) · 49 public theorems · 11 definitions · 980 lines

Flags: 2 formalization caveats

Hjort's (1990) **beta process** $\mathrm{BP}(c, B_0)$ and the **negative binomial process** $\mathrm{NBP}(r, B_0)$ on arbitrary measurable spaces `(X, 𝒜)`: univariate Beta--NB Laplace transforms and conjugacy, fixed-atom laws, Hjort's beta Lévy intensity, Laplace functionals, law uniqueness, complete randomness, constructive existence, expected measures, and `[Nontrivial]` witnesses on `ℝ`.

**Main declarations**

- Univariate Beta--NB: `negativeBinomialWeightReal_one_sub_eq_ascPochhammer`, `lintegral_expNeg_negativeBinomialMeasure_one_sub`, `lintegral_expNeg_betaNegativeBinomialMeasure`, `lintegral_mul_prod_negativeBinomialWeight_betaMeasure`, `lintegral_prod_negativeBinomialWeight_betaMeasure`.
- Fixed atoms & Lévy intensity: `fixedAtomMeasure`, `fixedAtomLaw`, `laplaceFunctional_fixedAtomLaw`, `isCompletelyRandomMeasure_fixedAtomLaw`, `join_fixedAtomLaw`, `unitIntervalNNReal`, `betaLevyDensity`, `betaLevyIntensity`, `sigmaFinite_betaLevyIntensity`, `lintegral_betaLevyIntensity`.
- Beta & NB processes: `betaProcessLaplace`, `IsBetaProcess`, `betaProcessLaw`, `isBetaProcess_betaProcessLaw`, `join_betaProcessLaw`, `negBinProcessLaplace`, `IsNegativeBinomialProcess`, `negBinProcessLaw`, `isNegativeBinomialProcess_negBinProcessLaw`, and `[Nontrivial]` `ℝ` witnesses `exists_isBetaProcess_real`, `exists_isNegativeBinomialProcess_real`, `not_isBetaProcess_const_real`, `not_isNegativeBinomialProcess_const_real`.

**Literature-linked results**

- *theorem, exact match* — Proves univariate Beta-negative-binomial Laplace conjugacy, Lévy-Khintchine Laplace functionals, uniqueness in law, complete randomness, and constructive Poisson-plus-fixed-atom existence for beta and negative binomial processes. (49 declarations; Hjort 1990; Zhou & Carin 2013; Kingman 1967)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Hjort 1990](https://doi.org/10.1214/aos/1176347749), *Nonparametric Bayes Estimators Based on Beta Processes in Models for Life History Data*; [Zhou & Carin 2013](https://doi.org/10.1109/tpami.2013.211), *Negative Binomial Process Count and Mixture Modeling*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*


### Completely Random Measures and Lévy–Itô Jump-Integral Representations

`PaperLib.Probability.RandomMeasure.CompletelyRandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/CompletelyRandom.lean) · 44 public theorems · 3 definitions · 903 lines

Kingman's completely random measures on arbitrary measurable spaces, restriction-independence and Laplace-functional factorization equivalences, permanence calculus, diffuse separation witness, and the Lévy–Itô jump-integral construction with its Lévy–Khintchine Laplace functional and `L²` moment formulas.

**Main declarations**

- `ProbabilityTheory.IsCompletelyRandomMeasure`, `MeasureTheory.Measure.levyItoJumpMeasure`: completely random measures and Lévy–Itô jump-integral measures.
- `ProbabilityTheory.isCompletelyRandomMeasure_tfae`, `ProbabilityTheory.IsCompletelyRandomMeasure.iIndepFun_restrict`: restriction-independence and Laplace-factorization characterizations.
- `ProbabilityTheory.IsCompletelyRandomMeasure.map`, `ProbabilityTheory.IsCompletelyRandomMeasure.withDensity`, `ProbabilityTheory.iIndepFun.isCompletelyRandomMeasure_sum`: permanence calculus.
- `ProbabilityTheory.not_isCompletelyRandomMeasure_uniformScaledInterval`, `ProbabilityTheory.exists_isCompletelyRandomMeasure_real`: separation and positive witnesses.
- `TauCeti.Probability.IsPoissonRandomMeasure.laplaceFunctional_levyItoJumpMeasure`, `TauCeti.Probability.IsPoissonRandomMeasure.covariance_integral_levyItoJumpMeasure`: Lévy–Khintchine Laplace functional and `L²` moments of Lévy–Itô jump-integral random measures.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between disjoint-set independence, restriction independence, and additive Laplace-functional factorization, closure operations, and Lévy-Itô Poisson jump-integral Laplace and covariance formulas. (44 declarations; Kingman 1967; Ferguson & Klass 1972)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Ferguson & Klass 1972](https://doi.org/10.1214/aoms/1177692395), *A Representation of Independent Increment Processes without Gaussian Components*


### Space of Locally Finite Counting Measures and Vague Convergence

`PaperLib.Probability.RandomMeasure.CountingMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/CountingMeasure.lean) · 87 public theorems · 15 definitions · 1,382 lines

Flags: 1 formalization caveat

This module establishes the vague closedness and Giry measurability of the subset of integer-valued measures in `MeasureTheory.LocallyFiniteMeasure X` on locally compact second-countable Hausdorff (LCSC) Borel spaces, and constructs the canonical Polish Borel carrier `MeasureTheory.CountingMeasure X` of locally finite integer-valued measures (counting measures allowing multiplicities) under standard Lean axioms.

**Main declarations**

- `MeasureTheory.LocallyFiniteMeasure.isClosed_setOf_isIntegerValued`, `MeasureTheory.LocallyFiniteMeasure.measurableSet_isIntegerValued`, `MeasureTheory.measurableSet_isLocallyFiniteMeasure_and_isIntegerValued`: vague closedness of integer-valued locally finite measures and Giry measurability of locally finite integer-valued measures.
- `MeasureTheory.CountingMeasure`, `MeasureTheory.CountingMeasure.toLocallyFiniteMeasure`, `MeasureTheory.CountingMeasure.toMeasure`, `MeasureTheory.CountingMeasure.mkOfMeasure`, `MeasureTheory.CountingMeasure.ofMeasure`, `MeasureTheory.CountingMeasure.dirac`, `MeasureTheory.CountingMeasure.restrict`, `MeasureTheory.CountingMeasure.countNat`, `MeasureTheory.CountingMeasure.mapHomeomorph`, `MeasureTheory.CountingMeasure.shift`: bundled locally finite integer-valued measures with monoid structure, restriction, integer set counts, homeomorphic pushforwards, and group shifts.
- `MeasureTheory.CountingMeasure.instTopologicalSpace`, `MeasureTheory.CountingMeasure.isClosedEmbedding_toLocallyFiniteMeasure`, `MeasureTheory.CountingMeasure.instPolishSpace`, `MeasureTheory.CountingMeasure.instMeasurableSpace`, `MeasureTheory.CountingMeasure.borel_eq_comap_toMeasure`, `MeasureTheory.CountingMeasure.measurable_ofMeasure`, `MeasureTheory.CountingMeasure.measurable_restrict`, `MeasureTheory.CountingMeasure.measurable_countNat`: vague Polish topology and Borel–Giry measurable structure on `CountingMeasure X`.
- `MeasureTheory.CountingMeasure.isCompact_closure_setOf_forall_measure_le`, `ProbabilityTheory.isTightMeasureSet_of_forall_lintegral_compact_le`, `ProbabilityTheory.isCompact_closure_of_forall_lintegral_compact_le`, `ProbabilityTheory.probabilityMeasure_eq_iff_forall_laplace_compactlySupported`, `ProbabilityTheory.tendsto_probabilityMeasure_iff_forall_laplace_compactlySupported`: vague relative compactness, Prokhorov tightness from bounded expected compact masses, and Kallenberg's Laplace uniqueness and convergence criteria on `CountingMeasure X`.
- `MeasureTheory.CountingMeasure.tendsto_dirac_neg_inv_add_dirac_inv_two_nsmul_dirac_zero`, `MeasureTheory.LocallyFiniteMeasure.not_isIntegerValued_one_half_smul_dirac_zero`: concrete vague multiplicity-coalescence and fractional-atom separation witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves vague closedness and Borel measurability of integer-valued measures, closed-embedding and Giry-measurability properties of CountingMeasure X, relative compactness criteria, and Laplace characterizations of weak convergence. (87 declarations; Kallenberg 1973; Basrak & Planinić 2019)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*


### Directed Cox Processes, Mixed-Poisson Overdispersion, and Poisson–Gamma Marginals

`PaperLib.Probability.RandomMeasure.CoxProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/CoxProcess.lean) · 48 public theorems · 2 definitions · 948 lines

This module formalizes directed Cox processes (doubly stochastic Poisson random measures) on arbitrary measurable spaces: Markov-kernel realization, transform and Campbell calculus, mixed-Poisson marginals, overdispersion rigidity, spatial covariance, and Poisson–Gamma laws.

**Main declarations**

- `MeasureTheory.Measure.measurable_finitePoissonLawOf`, `ProbabilityTheory.Kernel.finitePoisson`, `ProbabilityTheory.Kernel.instIsMarkovKernelFinitePoisson`: Giry measurability of normalized finite-intensity Poisson sampling and the Markov kernel `Kernel.finitePoisson X`.
- `ProbabilityTheory.IsCoxProcess`, `ProbabilityTheory.isCoxProcess_compProd_finitePoisson`, `ProbabilityTheory.isCoxProcess_const_iff`, `ProbabilityTheory.IsCoxProcess.laplaceFunctional_eq`, `ProbabilityTheory.IsCoxProcess.map_eq_of_map_eq`: directed Cox predicate, canonical kernel realization, deterministic Poisson bridge, Laplace functional, and law uniqueness.
- `ProbabilityTheory.IsCoxProcess.bind_eq`, `ProbabilityTheory.IsCoxProcess.integral_integral_eq`, `ProbabilityTheory.IndepFun.isCoxProcess_add`: Campbell formulas and permanence properties.
- `ProbabilityTheory.IsCoxProcess.voidProb_eq`, `ProbabilityTheory.IsCoxProcess.hasLaw_natFloor`, `ProbabilityTheory.IsCoxProcess.variance_toReal_apply_eq_integral_iff`, `ProbabilityTheory.IsCoxProcess.covariance_toReal_apply`: void clustering, mixed-Poisson count marginals, overdispersion rigidity, and spatial covariance decomposition.
- `ProbabilityTheory.IsCoxProcess.laplaceFunctional_eq_of_gammaMeasure`, `ProbabilityTheory.IsCoxProcess.hasLaw_natFloor_of_gammaMeasure`, `ProbabilityTheory.exists_isCoxProcess_not_poisson_not_indepFun_real`, `ProbabilityTheory.exists_isCoxProcess_not_poisson_not_completelyRandom_real`, `ProbabilityTheory.exists_not_isCoxProcess_real`: Poisson–Gamma negative-binomial specializations and domain-authentic positive and negative witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Markov-kernel existence, iterated Laplace-functional and Campbell formulas, mixed-Poisson marginal laws, variance overdispersion with Poisson equality rigidity, spatial covariance identities, and Gamma-directed negative-binomial laws. (48 declarations; Cox 1955; Kingman 1964; Brix 1999)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Grandell 1976](https://doi.org/10.1007/bfb0077758), *Doubly Stochastic Poisson Processes*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Cox 1955](https://doi.org/10.1111/j.2517-6161.1955.tb00188.x), *Some Statistical Methods Connected with Series of Events*; [Kingman 1964](https://doi.org/10.1017/s030500410003838x), *On doubly stochastic Poisson processes*; [Brix 1999](https://doi.org/10.1017/s0001867800009538), *Generalized Gamma measures and shot-noise Cox processes*


### Parameter-Directed Poisson Processes, Disintegration, and Random-Set Void Probabilities

`PaperLib.Probability.RandomMeasure.CoxRandomTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/CoxRandomTest.lean) · 22 public theorems · 1 definitions · 796 lines

This module extends `PaperLib.Probability.RandomMeasure.CoxProcess` with:

1. **Parameter-Directed Poisson Processes (`ProbabilityTheory.IsDirectedPoisson`)**: A triple `(N, ξ, Λ)` where `N : Ω → Measure X` is conditionally a Poisson random measure with intensity `Λ (ξ ω)` given an auxiliary directing random element `ξ : Ω → Ω₀`. This strictly refines `ProbabilityTheory.IsCoxProcess P N (Λ ∘ ξ)` when `Λ` is not injective.
2. **Joint Law Determination on Finite-Intensity Regions**: Whenever `(N, ξ, Λ)` is directed Poisson and `Λ (ξ ω) B < ∞` almost surely on a measurable set `B ⊆ X`, the joint law of `(ξ, (N ·).restrict B)` equals `(P.map ξ).compProd κ`, where `κ` samples from `Kernel.finitePoisson X` along `ω₀ ↦ (Λ ω₀).restrict B`.
3. **Random-Test Laplace and Random-Set Void Identities**: Extension of the Cox Laplace functional to jointly measurable tests `F : Ω₀ × X → ℝ≥0∞` on `Set.univ ×ˢ B`, yielding the exact conditional void-probability formula `P {ω | N ω {x | (ξ ω, x) ∈ E} = 0} = ∫⁻ ω, ENNReal.expNeg (Λ (ξ ω) {x | (ξ ω, x) ∈ E}) ∂P` (and its real-valued Bochner integral counterpart) for jointly measurable random sets `E`.

**Main declarations**

- `ProbabilityTheory.IsDirectedPoisson`, `ProbabilityTheory.isDirectedPoisson_def`, `ProbabilityTheory.isDirectedPoisson_iff`, `ProbabilityTheory.IsDirectedPoisson.isCoxProcess`, `ProbabilityTheory.isDirectedPoisson_kernel_id_iff`, `ProbabilityTheory.IsDirectedPoisson.restrict`, `ProbabilityTheory.IsDirectedPoisson.map`, `ProbabilityTheory.isDirectedPoisson_compProd_finitePoisson`, `ProbabilityTheory.isDirectedPoisson_compProd_partition`.
- `ProbabilityTheory.IsDirectedPoisson.map_prod_restrict_eq_compProd_finitePoisson`, `ProbabilityTheory.IsDirectedPoisson.lintegral_mul_expNeg_prod`, `ProbabilityTheory.IsDirectedPoisson.voidProb_randomSet_eq`, `ProbabilityTheory.IsDirectedPoisson.measureReal_void_randomSet_eq`.
- `ProbabilityTheory.IsCoxProcess.lintegral_mul_expNeg_prod`, `ProbabilityTheory.IsCoxProcess.voidProb_randomSet_eq`, `ProbabilityTheory.IsCoxProcess.measureReal_void_randomSet_eq`.
- `ProbabilityTheory.exists_isDirectedPoisson_real`, `ProbabilityTheory.not_isDirectedPoisson_dirac_real`.

**Literature-linked results**

- *theorem, close match* — Proves reduction to IsCoxProcess, Markov-kernel realization and finite-partition conditional product laws, joint parameter-measure Laplace identities, and void-probability formulas for independent random sets. (22 declarations; Cox 1955; Kingman 1964; Kallenberg 1973)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Grandell 1976](https://doi.org/10.1007/bfb0077758), *Doubly Stochastic Poisson Processes*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Cox 1955](https://doi.org/10.1111/j.2517-6161.1955.tb00188.x), *Some Statistical Methods Connected with Series of Events*; [Kingman 1964](https://doi.org/10.1017/s030500410003838x), *On doubly stochastic Poisson processes*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*


### Ferguson's Dirichlet Process, Moment Calculus, and Beta Atom-Mixture Conjugacy

`PaperLib.Probability.RandomMeasure.DirichletProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/DirichletProcess.lean) · 57 public theorems · 4 definitions · 962 lines

This module develops Ferguson's Dirichlet process on arbitrary measurable spaces: Beta marginals, normalized intensity and Lebesgue/Bochner Campbell formulas, second-order moment calculus and non-independence of complementary evaluations, distributional/congruence/pushforward invariance, the finite-dimensional Gamma--Beta--Dirichlet stick-addition law, Ferguson--Sethuraman Beta atom-mixture conjugacy, and explicit positive and negative witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.IsDirichletProcess`, `ProbabilityTheory.isDirichletProcess_iff`, `ProbabilityTheory.isDirichletProcess_iff_fintype`
- `ProbabilityTheory.IsDirichletProcess.hasLaw_partition_fin`, `ProbabilityTheory.IsDirichletProcess.hasLaw_partition`, `ProbabilityTheory.IsDirichletProcess.hasLaw_real_apply_betaMeasure`
- `ProbabilityTheory.IsDirichletProcess.bind_eq`, `ProbabilityTheory.IsDirichletProcess.lintegral_lintegral_eq`, `ProbabilityTheory.IsDirichletProcess.integral_integral_eq`
- `ProbabilityTheory.IsDirichletProcess.integral_real_apply`, `ProbabilityTheory.IsDirichletProcess.variance_real_apply`, `ProbabilityTheory.IsDirichletProcess.covariance_real_apply`, `ProbabilityTheory.IsDirichletProcess.integral_mul_real_apply`, `ProbabilityTheory.IsDirichletProcess.not_indepFun_apply_compl`, `ProbabilityTheory.IsDirichletProcess.not_isCompletelyRandomMeasure`
- `ProbabilityTheory.IsDirichletProcess.of_identDistrib`, `ProbabilityTheory.IsDirichletProcess.congr`, `ProbabilityTheory.IsDirichletProcess.map`
- `TauCeti.Probability.dirichletStickAdd`, `TauCeti.Probability.map_dirichletStickAdd_prod_betaMeasure_dirichletMeasure`, `ProbabilityTheory.IndepFun.hasLaw_dirichletStickAdd`, `ProbabilityTheory.IsDirichletProcess.atomMixture_projIcc`
- `ProbabilityTheory.isDirichletProcess_twoAtomDirichletMap`, `ProbabilityTheory.not_isDirichletProcess_const_restrict_Icc_volume`

**Literature-linked results**

- *theorem, exact match* — Proves Beta marginal laws, Campbell expectation and covariance formulas, negative complementary covariance and non-CRM behavior, distributional invariance, and single-step Beta-Dirichlet stick-addition conjugacy. (57 declarations; Ferguson 1973; Blackwell & MacQueen 1973; Antoniak 1974)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Ferguson 1973](https://doi.org/10.1214/aos/1176342360), *A Bayesian Analysis of Some Nonparametric Problems*; [Blackwell & MacQueen 1973](https://doi.org/10.1214/aos/1176342372), *Ferguson Distributions Via Polya Urn Schemes*; [Antoniak 1974](https://doi.org/10.1214/aos/1176342871), *Mixtures of Dirichlet Processes with Applications to Bayesian Nonparametric Problems*


### Ewens--Pitman Sampling Formula and EPPF Identities

`PaperLib.Probability.RandomMeasure.EwensPitman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/EwensPitman.lean) · 13 public theorems · 1 definitions · 640 lines

Flags: 1 formalization caveat

This module develops explicit product, Pochhammer, Ewens (`α = 0`), boundary, permutation, and strict-positivity identities for the canonical Pitman--Yor exchangeable partition probability function `PaperLib.ProbabilityTheory.pitmanYorEPPF` (`PaperLib.Probability.Exchangeability.ChineseRestaurant`), together with the block-frequency Ewens--Pitman sampling formula `ProbabilityTheory.ewensPitmanSamplingFormula`, its exact bridge to `PaperLib.Nat.Partition.setPartitionCount` and `PaperLib.ProbabilityTheory.pitmanYorEPPF`, and total-probability normalization across the full nonnegative Pitman--Yor parameter domain `0 ≤ α < 1`, `θ > -α`.

**Main Definitions**

- `ProbabilityTheory.ewensPitmanSamplingFormula`: the two-parameter Ewens--Pitman sampling formula on block-size multiplicity counts `x : Fin n → ℕ`.

**Main Theorems**

- `ProbabilityTheory.pitmanYorEPPF_ofFn_eq_prod`, `ProbabilityTheory.pitmanYorEPPF_one_block`, `ProbabilityTheory.pitmanYorEPPF_replicate_one`, `ProbabilityTheory.pitmanYorEPPF_ofFn_perm`, `ProbabilityTheory.pitmanYorEPPF_alpha_zero`, `ProbabilityTheory.pitmanYorEPPF_eq_pochhammer`, `ProbabilityTheory.pitmanYorEPPF_pos_of_nonneg`.
- `ProbabilityTheory.ewensPitmanSamplingFormula_eq_pochhammer`, `ProbabilityTheory.ewensPitmanSamplingFormula_pos`, `ProbabilityTheory.ewensPitmanSamplingFormula_eq_setPartitionCount_mul_pitmanYorEPPF`, `ProbabilityTheory.sum_ewensPitmanSamplingFormula_eq_one_of_nonneg`.

**Literature-linked results**

- *theorem, exact match* — Proves rising-factorial Pochhammer and block-product formulas, Ewens α = 0 specialization, permutation invariance, set-partition multiplicity summation, and normalization of the Ewens-Pitman sampling distribution. (13 declarations; Ewens 1972; Pitman 1995; Pitman & Yor 1997)

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Ewens 1972](https://doi.org/10.1016/0040-5809(72)90035-4), *The sampling theory of selectively neutral alleles*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*; [Pitman & Yor 1997](https://doi.org/10.1214/aop/1024404422), *The two-parameter Poisson-Dirichlet distribution derived from a stable subordinator*


### Poisson Random Measure Convergence via Joint Falling-Factorial Moments

`PaperLib.Probability.RandomMeasure.FactorialPoissonConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/FactorialPoissonConvergence.lean) · 16 public theorems · 2 definitions · 969 lines

Flags: 1 formalization caveat

This module bridges multivariate falling-factorial moment Poisson convergence (`PaperLib.Probability.Distributions.PoissonFactorialLimit`), Kallenberg's Laplace vague convergence theorem (`PaperLib.Probability.RandomMeasure.VagueConvergence`), and `TauCeti`'s Poisson random measure law (`MeasureTheory.Measure.poissonLaw`).

**Main declarations**

- `MeasureTheory.Measure.toLocallyFiniteMeasure` (`_def`, `_of_isLocallyFiniteMeasure`, `toMeasure_toLocallyFiniteMeasure`, `_eq_zero`, `measurable_toLocallyFiniteMeasure`).
- `MeasureTheory.Measure.poissonLocallyFiniteLaw`, `ae_isLocallyFiniteMeasure_poissonLaw`, `map_toMeasure_poissonLocallyFiniteLaw`, `isPoissonRandomMeasure_poissonLocallyFiniteLaw`, `laplaceFunctional_poissonLocallyFiniteLaw`, `integral_exp_neg_poissonLocallyFiniteLaw`.
- `ProbabilityTheory.tendsto_integral_exp_neg_sum_of_tendsto_joint_factorialMoment`, `ProbabilityTheory.tendsto_laplace_poisson_of_tendsto_joint_factorialMoment`, and `tendsto_poissonLocallyFiniteLaw_of_tendsto_joint_factorialMoment` (in `ProbabilityTheory`).
- `MeasureTheory.exists_disjoint_rect_partition_of_compact`.
- `ProbabilityTheory.tendsto_binomial_dirac_poissonLocallyFiniteLaw`.

**Literature-linked results**

- *theorem, close match* — Proves Laplace functional formulas for poissonLocallyFiniteLaw and vague weak convergence of integer-valued random measures from joint falling-factorial moment convergence on half-open boxes, with binomial-Dirac limit witnesses. (16 declarations; Kallenberg 1973; Kingman 1967)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*


### Heterogeneous Gamma Processes and Small-Ball Estimates

`PaperLib.Probability.RandomMeasure.GammaProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/GammaProcess.lean) · 44 public theorems · 7 definitions · 1,297 lines

Flags: 2 formalization caveats

Spatial **gamma processes** $\Gamma(\alpha, \beta; \mu)$ on arbitrary measurable spaces `(X, 𝒜)` with measurable shape density `α : X → ℝ`, heterogeneous rate function `β : X → ℝ`, and base measure `μ : Measure X`: Frullani/Gamma Lévy–Khintchine integral, Gamma Lévy intensity, Laplace functional, law uniqueness, complete randomness, constructive existence via Poisson Lévy–Itô jump integrals, expected measure, disjoint-partition independence, constant-rate `gammaMeasure` marginals, residual intensity splitting, 1D Gamma interval lower bounds, heterogeneous small-ball lower bounds, and `[Nontrivial]` witnesses on `ℝ`.

**Main declarations**

- Frullani / Gamma Lévy integrals: `lintegral_one_sub_exp_mul_inv_exp_neg_Ioi`, `integral_one_sub_exp_mul_inv_exp_neg_Ioi`, `lintegral_one_sub_expNeg_mul_gammaKernel`.
- Gamma Lévy intensity: `gammaProcessLevyDensity`, `gammaLevyIntensity`, `sigmaFinite_gammaLevyIntensity`, `lintegral_gammaLevyIntensity`.
- Heterogeneous Gamma processes: `gammaProcessLaplace`, `IsGammaProcess`, `IsGammaProcess.isProbabilityMeasure`, `IsGammaProcess.measurable`, `IsGammaProcess.laplaceFunctional_eq`, `IsGammaProcess.map_eq`, `IsGammaProcess.of_identDistrib`, `IsGammaProcess.isCompletelyRandomMeasure`, `gammaProcessLaw`, `isProbabilityMeasure_gammaProcessLaw`, `isGammaProcess_gammaProcessLaw`, `join_gammaProcessLaw`.
- Marginals and small-ball estimates: `IsGammaProcess.iIndepFun_toReal_apply`, `IsGammaProcess.ae_lt_top`, `IsGammaProcess.hasLaw_toReal_apply`, `IsGammaProcess.hasLaw_pi_toReal_apply`, `gammaResidualIntensity`, `gammaLevyIntensity_eq_add_residual`, `gammaResidualIntensity_univ_le`, `isFiniteMeasure_gammaResidualIntensity`, `IsGammaProcess.map_eq_add_residual`, `gammaMeasure_Icc_ge`, `gammaMeasure_Icc_pos`, `IsGammaProcess.smallBall_lower_bound`, `IsGammaProcess.smallBall_pos`.
- Witnesses on `ℝ`: `exists_isGammaProcess_real`, `not_isGammaProcess_const_real`.

**Literature-linked results**

- *theorem, close match* — Proves Frullani Lévy-Khintchine Laplace identities, uniqueness in law, independent Gamma set evaluations, constructive Poisson jump-integral existence, Lévy-measure residual splittings, and quantitative small-ball lower bounds. (44 declarations; Kingman 1967; Wolpert & Ickstadt 1998; Brix 1999)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Sato 2013](https://openalex.org/W1562739506), *Lévy processes and infinitely divisible distributions*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Wolpert & Ickstadt 1998](https://doi.org/10.1093/biomet/85.2.251), *Poisson/gamma random field models for spatial statistics*; [Brix 1999](https://doi.org/10.1017/s0001867800009538), *Generalized Gamma measures and shot-noise Cox processes*


### Gamma Random Measures, Gamma–Dirichlet Factorization, and Existence Constructions

`PaperLib.Probability.RandomMeasure.GammaRandomMeasure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/GammaRandomMeasure/Basic.lean) · 58 public theorems · 6 definitions · 1,485 lines

Flags: 2 formalization caveats

Kingman's gamma random measures on arbitrary measurable spaces `(X, 𝒳)` with finite nonzero base measure `α`: marginal and disjoint-partition Gamma laws, exact Laplace functional, uniqueness in law and permanence calculus, normalized total-mass/Dirichlet-process factorization, and universal existence via both Tsilevich–Vershik–Yor Gamma–Dirichlet products and Kondratiev–da Silva–Streit–Us Poisson Lévy–Itô jump integrals.

**Main declarations**

- `ProbabilityTheory.IsGammaRandomMeasure`, `ProbabilityTheory.isGammaRandomMeasure_def`, `ProbabilityTheory.isGammaRandomMeasure_iff`, `ProbabilityTheory.IsGammaRandomMeasure.hasLaw_partition_fin`, `ProbabilityTheory.IsGammaRandomMeasure.hasLaw_partition`
- `ProbabilityTheory.IsGammaRandomMeasure.laplaceFunctional_eq_expNeg`, `ProbabilityTheory.IsGammaRandomMeasure.integral_exp_neg_integral_eq`, `ProbabilityTheory.IsGammaRandomMeasure.integral_exp_neg_integral_bcf_eq`
- `ProbabilityTheory.IsGammaRandomMeasure.map_eq`, `ProbabilityTheory.IsGammaRandomMeasure.of_identDistrib`, `ProbabilityTheory.IdentDistrib.isGammaRandomMeasure_iff`, `ProbabilityTheory.IsGammaRandomMeasure.congr`, `ProbabilityTheory.IsGammaRandomMeasure.map`
- `ProbabilityTheory.normalizeMeasure`, `ProbabilityTheory.measurable_normalizeMeasure`, `ProbabilityTheory.IsGammaRandomMeasure.isDirichletProcess_normalizeMeasure`, `ProbabilityTheory.IsGammaRandomMeasure.indepFun_real_univ_normalizeMeasure`
- `ProbabilityTheory.IndepFun.isGammaRandomMeasure_smul`, `ProbabilityTheory.gammaDirichletLaw`, `ProbabilityTheory.isGammaRandomMeasure_id_gammaDirichletLaw`, `ProbabilityTheory.exists_isGammaRandomMeasure`
- `ProbabilityTheory.standardGammaLevyDensity`, `ProbabilityTheory.standardGammaLevyMeasure`, `ProbabilityTheory.gammaPointIntensity`, `ProbabilityTheory.laplaceFunctional_levyItoJumpMeasure_gammaPointIntensity`, `ProbabilityTheory.isGammaRandomMeasure_levyItoJumpMeasure`, `ProbabilityTheory.map_levyItoJumpMeasure_eq_gammaDirichletLaw`

**Literature-linked results**

- *theorem, exact match* — Proves marginal and partition Gamma laws, exact Laplace functionals, uniqueness in law, independence of total mass and normalized Dirichlet process, and constructive existence via both Gamma-Dirichlet products and Lévy-Itô Poisson jump integrals. (58 declarations; Ferguson 1973; Kingman 1967; Ferguson & Klass 1972; Regazzini, Lijoi & Prünster 2003)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Ferguson 1973](https://doi.org/10.1214/aos/1176342360), *A Bayesian Analysis of Some Nonparametric Problems*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Ferguson & Klass 1972](https://doi.org/10.1214/aoms/1177692395), *A Representation of Independent Increment Processes without Gaussian Components*; [Regazzini, Lijoi & Prünster 2003](https://doi.org/10.1214/aos/1051027881), *Distributional results for means of normalized random measures with independent increments*


### Moments, Covariance Calculus, and Real-Line Witnesses for Gamma Random Measures

`PaperLib.Probability.RandomMeasure.GammaRandomMeasure.Moments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/GammaRandomMeasure/Moments.lean) · 22 public theorems · 0 definitions · 502 lines

Campbell intensity and first-moment formulas, finite-order `L^p` integrability and exact polynomial, variance, covariance, and disjoint product moments of set evaluations, linear-functional `L^p` integrability, variance, and covariance calculus via uniqueness in law to the Poisson Lévy–Itô jump-integral representation, and domain-authentic positive and negative witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.IsGammaRandomMeasure.bind_eq`, `ProbabilityTheory.IsGammaRandomMeasure.lintegral_lintegral_eq`, `ProbabilityTheory.IsGammaRandomMeasure.ae_integrable`, `ProbabilityTheory.IsGammaRandomMeasure.integrable_integral`, `ProbabilityTheory.IsGammaRandomMeasure.integral_integral_eq`
- `ProbabilityTheory.IsGammaRandomMeasure.memLp_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.integrable_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.integral_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.integral_pow_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.integral_sq_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.variance_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.covariance_real_apply_of_disjoint`, `ProbabilityTheory.IsGammaRandomMeasure.covariance_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.integral_mul_real_apply`, `ProbabilityTheory.IsGammaRandomMeasure.integral_prod_pow_real_apply`
- `ProbabilityTheory.IsGammaRandomMeasure.memLp_integral`, `ProbabilityTheory.IsGammaRandomMeasure.covariance_integral`, `ProbabilityTheory.IsGammaRandomMeasure.variance_integral`
- `ProbabilityTheory.isGammaRandomMeasure_gammaDirichletLaw_restrict_Icc_volume`, `ProbabilityTheory.isGammaRandomMeasure_levyItoJumpMeasure_restrict_Icc_volume`, `ProbabilityTheory.not_isGammaRandomMeasure_const_restrict_Icc_volume`, `ProbabilityTheory.IsDirichletProcess.not_isGammaRandomMeasure`

**Literature-linked results**

- *theorem, close match* — Proves L^p integrability, rising-factorial polynomial moments, variance and covariance formulas for set evaluations and linear integrals of gamma random measures, together with real-line existence and Dirichlet separation witnesses. (22 declarations; Kingman 1967; Ferguson 1973; James, Lijoi & Prünster 2008)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Ferguson 1973](https://doi.org/10.1214/aos/1176342360), *A Bayesian Analysis of Some Nonparametric Problems*; [James, Lijoi & Prünster 2008](https://doi.org/10.1111/j.1467-9469.2008.00609.x), *Posterior Analysis for Normalized Random Measures with Independent Increments*


### Box Partitions, Box Integrality, and Dyadic Grid-Laplace Bounds on `Fin d → ℝ`

`PaperLib.Probability.RandomMeasure.KallenbergSimple.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/KallenbergSimple/Basic.lean) · 36 public theorems · 8 definitions · 884 lines

This module provides the geometric, integrality, and dyadic grid-Laplace approximation infrastructure underlying Kallenberg's simple point-process vague convergence criterion on `Fin d → ℝ`.

**Main declarations**

- `ProbabilityTheory.halfOpenIocBox` (`_def`, `mem_halfOpenIocBox`, `measurableSet_halfOpenIocBox`, `isBounded_halfOpenIocBox`, `isCompact_closure_halfOpenIocBox`, `halfOpenIocBox_nonempty_iff`, `isBounded_subset_halfOpenIocBox`, `exists_grid_halfOpenIocBox_partition`): half-open boxes in `Fin d → ℝ` and regular grid partitions.
- `ProbabilityTheory.dyadicGridLower`, `ProbabilityTheory.dyadicGridUpper`, `ProbabilityTheory.dyadicBox`, `ProbabilityTheory.dyadicInnerIndex`, `ProbabilityTheory.tendsto_measureReal_diff_dyadicInnerUnion`: dyadic grid boxes and inner exhaustions of bounded Borel sets with null frontier.
- `ProbabilityTheory.IsIntValuedOnBoxes` (`_def`, `isIntValuedOnBoxes_zero`, `isIntValuedOnBoxes_dirac`, `isIntValuedOnBoxes_add`, `isIntValuedOnBoxes_finset_sum`, `isIntValuedOnBoxes_finset_sum_dirac`, `isIntValuedOnBoxes_sum_dirac`, `isIntValuedOnBoxes_of_isIntegerValued`): box-count integrality for locally finite measures and finite Dirac superpositions.
- `ProbabilityTheory.exists_pos_measureReal_lt_of_isCompact`, `ProbabilityTheory.exists_pos_measureReal_halfOpenIocBox_lt_of_isCompact`: uniform small-diameter mass bounds on compact sets for diffuse locally finite measures.
- `ProbabilityTheory.tendsto_integral_measureReal_of_tendsto_lintegral`, `ProbabilityTheory.abs_exp_neg_setIntegral_sub_sum_le`, `ProbabilityTheory.simpleVoidProd_eq_sum`, `ProbabilityTheory.abs_exp_neg_sum_sub_simpleVoidProd_le`, `ProbabilityTheory.abs_integral_exp_neg_sub_simpleVoidProd_le`: integral and Laplace-functional approximation bounds over dyadic box partitions.

**Literature-linked results**

- *theorem, close match* — Proves disjoint box-grid partitioning, dyadic inner-union measure approximation, closure properties of box-integer-valued measures, and quantitative error bounds between box Laplace transforms and simple void-probability products. (36 declarations; Kallenberg 1973)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*


### Kallenberg's Simple Point-Process Vague Convergence Theorem

`PaperLib.Probability.RandomMeasure.KallenbergSimple.PoissonLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/KallenbergSimple/PoissonLimit.lean) · 3 public theorems · 0 definitions · 884 lines

This module establishes Kallenberg's simple point-process vague convergence criterion on `Fin d → ℝ` for random locally finite measures that are almost surely integer-valued on half-open boxes and converge in mean mass on boxes and in void probability on finite unions of boxes to a diffuse Poisson random measure `Λ.poissonLocallyFiniteLaw`. Both the full-space formulation and a bounded-domain formulation with null boundary are proved via a shared dyadic grid-Laplace approximation, together with an active Bernoulli-grid convergence witness.

**Main declarations**

- `ProbabilityTheory.tendsto_poissonLocallyFiniteLaw_of_tendsto_box_mean_and_void`: full-space simple point-process vague convergence to `Λ.poissonLocallyFiniteLaw`.
- `ProbabilityTheory.tendsto_poissonLocallyFiniteLaw_of_tendsto_box_mean_and_void_on`: restricted-domain simple point-process vague convergence on bounded Borel sets with `Λ`-null frontier.
- `ProbabilityTheory.tendsto_bernoulliGrid_poissonLocallyFiniteLaw`: active non-vacuity witness on `Fin 1 → ℝ` for independent Bernoulli point occurrences on uniform grids converging to a diffuse Poisson random measure on `(0, 1]`.

**Literature-linked results**

- *theorem, exact match* — Proves Kallenberg's simple point-process vague convergence theorem to a diffuse Poisson random measure on ℝ^d from box mean-mass and finite-box-union void-probability convergence, illustrated on Bernoulli point grids. (3 declarations; Kallenberg 1973)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*


### The Pitman--Yor Process: Stick-Breaking Definition, Invariance, and Integrability

`PaperLib.Probability.RandomMeasure.PitmanYor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/PitmanYor.lean) · 40 public theorems · 3 definitions · 1,433 lines

This module develops the two-parameter Pitman--Yor process `PY(α, θ, G)` (`0 ≤ α < 1`, `θ > -α`, probability base measure `G`) on an arbitrary measurable space `(X, 𝒳)`: inhomogeneous Beta stick-breaking laws, canonical Sethuraman realization and universal existence, almost-sure stick decay and probability-measure realizations, pushforward/distributional/congruence invariance, exact reduction to Ferguson's Dirichlet process at `α = 0`, Campbell first-moment formulas, almost-sure `L^α` integrability (`α ∈ (0, 1)`), and explicit positive and negative witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.pitmanYorBetaLaw`, `ProbabilityTheory.pitmanYorSampleLaw`, `ProbabilityTheory.IsPitmanYorProcess`, `ProbabilityTheory.isPitmanYorProcess_def`, `ProbabilityTheory.isPitmanYorProcess_iff`
- `ProbabilityTheory.ae_tendsto_prod_one_sub_zero_pitmanYor`, `ProbabilityTheory.ae_hasSum_sethuramanWeight_eq_one_pitmanYor`, `ProbabilityTheory.ae_tsum_sethuramanWeight_eq_one_pitmanYor`, `ProbabilityTheory.isPitmanYorProcess_sethuramanMeasure`, `ProbabilityTheory.isPitmanYorProcess_canonical_sethuramanMeasure`, `ProbabilityTheory.exists_isPitmanYorProcess`
- `ProbabilityTheory.IsPitmanYorProcess.ae_isProbabilityMeasure`, `ProbabilityTheory.IsPitmanYorProcess.ae_apply_eq_zero`, `ProbabilityTheory.IsPitmanYorProcess.map`, `ProbabilityTheory.IsPitmanYorProcess.of_identDistrib`, `ProbabilityTheory.IsPitmanYorProcess.congr`
- `ProbabilityTheory.isPitmanYorProcess_zero_iff_isDirichletProcess`, `ProbabilityTheory.IsPitmanYorProcess.isDirichletProcess_of_zero`, `ProbabilityTheory.IsDirichletProcess.isPitmanYorProcess_of_zero`
- `ProbabilityTheory.IsPitmanYorProcess.lintegral_lintegral_eq`, `ProbabilityTheory.IsPitmanYorProcess.bind_eq`, `ProbabilityTheory.IsPitmanYorProcess.ae_integrable`, `ProbabilityTheory.IsPitmanYorProcess.integrable_integral`, `ProbabilityTheory.IsPitmanYorProcess.integral_integral_eq`, `ProbabilityTheory.ae_summable_sethuramanWeight_mul_abs_pitmanYor`, `ProbabilityTheory.IsPitmanYorProcess.ae_integrable_of_rpow_integrable`
- `ProbabilityTheory.isPitmanYorProcess_twoAtomDirichletMap`, `ProbabilityTheory.not_isPitmanYorProcess_const_restrict_Icc_volume`

**Literature-linked results**

- *theorem, exact match* — Proves almost-sure unit weight summation, universal existence and uniqueness in law, reduction at α = 0 to Ferguson's Dirichlet process, Campbell expectation identities, and polynomial-tail pathwise integrability. (40 declarations; Pitman & Yor 1997; Ishwaran & James 2001; Pitman 1995)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Pitman & Yor 1997](https://doi.org/10.1214/aop/1024404422), *The two-parameter Poisson-Dirichlet distribution derived from a stable subordinator*; [Ishwaran & James 2001](https://doi.org/10.1198/016214501750332758), *Gibbs Sampling Methods for Stick-Breaking Priors*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*


### Complex Characteristic Functional and Exponential Moments of Poisson Random Measures

`PaperLib.Probability.RandomMeasure.PoissonExponentialFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/PoissonExponentialFunctional.lean) · 5 public theorems · 0 definitions · 592 lines

This module establishes the complex characteristic functional and positive-exponent exponential moment identities for a `TauCeti.Probability.IsPoissonRandomMeasure` over a sigma-finite intensity measure `Λ`.

**Main results**

- `TauCeti.Probability.IsPoissonRandomMeasure.ae_lintegral_lt_top`: almost-sure finiteness of the random-measure integral `∫⁻ x, f x ∂M ω'` whenever `∫⁻ x, f x ∂Λ < ∞`.
- `TauCeti.Probability.IsPoissonRandomMeasure.integral_cexp_neg_I_mul_lintegral`: complex characteristic functional `∫ ω', exp (-I * ω * (∫⁻ x, f x ∂M ω').toReal) ∂P =` `exp (-∫ x, (1 - exp (-I * ω * (f x).toReal)) ∂Λ)`.
- `TauCeti.Probability.IsPoissonRandomMeasure.lintegral_erealExp_lintegral`: unconditional extended-real exponential moment identity `∫⁻ ω', EReal.exp (∫⁻ x, f x ∂M ω').toEReal ∂P =` `EReal.exp (∫⁻ x, (EReal.exp (f x).toEReal - 1) ∂Λ).toEReal`.
- `TauCeti.Probability.IsPoissonRandomMeasure.integrable_exp_lintegral` and `TauCeti.Probability.IsPoissonRandomMeasure.integral_exp_lintegral`: integrability and real-valued positive-exponent exponential moment identity when `f < ∞` almost everywhere and `x ↦ exp (f x).toReal - 1` is `Λ`-integrable.

**Literature-linked results**

- *theorem, exact match* — Proves the exact complex characteristic functional and positive-exponent Campbell exponential moment identity for Poisson random measures over sigma-finite intensity spaces. (6 declarations; Kingman 1967; Kingman 1964)

**Sources**: [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Last & Penrose 2017](https://doi.org/10.1017/9781316104477), *Lectures on the Poisson Process*; [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Kingman 1964](https://doi.org/10.1017/s030500410003838x), *On doubly stochastic Poisson processes*


### Probit Stick-Breaking Processes and Shared-Atom Coincidence Probabilities

`PaperLib.Probability.RandomMeasure.ProbitStickBreaking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/ProbitStickBreaking.lean) · 52 public theorems · 4 definitions · 857 lines

Flags: 1 formalization caveat

This module develops the probit stick-breaking construction of Rodríguez and Dunson (2011) and the exact second-moment formulas for shared-atom coincidence probabilities in stick-breaking random measures:

1. **Probit stick-breaking proportions and weights**: transformation of a real-valued latent sequence $(\alpha_k)_{k \in \mathbb{N}}$ through the standard normal cumulative distribution function $\Phi(x) = \mathrm{cdf}(\mathcal{N}(0, 1))(x)$ into stick-breaking proportions $V_k = \Phi(\alpha_k) \in (0, 1)$, infinite Sethuraman weights $w_l(\alpha)$, and finite-$L$ truncated stick-breaking weights obtained by setting the terminal proportion $V_{L-1} = 1$.
2. **Expected squared stick-breaking weights and shared-atom coincidence probabilities**: for any sequence $(V_k)_{k \in \mathbb{N}}$ of mutually independent random variables with finite first and second moments, the product-of-expectations formula $\mathbb{E}[w_l^2] = \mathbb{E}[V_l^2] \prod_{r < l} (1 + \mathbb{E}[V_r^2] - 2\mathbb{E}[V_r])$, its identically distributed geometric specialization with ratio $q = 1 + \rho_2 - 2\rho_1 \in (0, 1)$, the finite-$L$ coincidence probability $\sum_{l < L} \mathbb{E}[w_l^2] \in (0, 1)$, the infinite series limit $\sum_{l=0}^\infty \mathbb{E}[w_l^2] = \rho_2 / (2\rho_1 - \rho_2)$, and the boundary-truncated finite-$L$ formula incorporating the terminal remainder mass $\prod_{r < L - 1} (1 - V_r)^2$.
3. **Standard-Gaussian probit stick-breaking**: symmetry $\Phi(-x) = 1 - \Phi(x)$ yields $\rho_1 = \mathbb{E}[\Phi(Z)] = 1/2$ and $\rho_2 = \mathbb{E}[\Phi(Z)^2] \in (0, 1/2)$ for $Z \sim \mathcal{N}(0, 1)$, giving explicit positive shared-atom coincidence probabilities for every truncation level $L \ge 1$ and in the infinite-component limit.

**Main declarations**

- `ProbabilityTheory.probitStickProp`, `ProbabilityTheory.probitStickProp_zero`, `ProbabilityTheory.probitStickProp_neg`, `ProbabilityTheory.strictMono_probitStickProp`, `ProbabilityTheory.measurable_probitStickProp`
- `ProbabilityTheory.probitStickWeight`, `ProbabilityTheory.probitStickWeight_pos`, `ProbabilityTheory.probitStickWeight_lt_one`, `ProbabilityTheory.measurable_probitStickWeight`
- `ProbabilityTheory.truncatedStickWeight`, `ProbabilityTheory.truncatedStickWeight_nonneg`, `ProbabilityTheory.truncatedStickWeight_pos`, `ProbabilityTheory.sum_truncatedStickWeight_eq_one`, `ProbabilityTheory.probitTruncatedStickWeight`
- `ProbabilityTheory.integral_sethuramanWeight_sq`, `ProbabilityTheory.integral_sethuramanWeight_sq_of_ident`, `ProbabilityTheory.sum_integral_sethuramanWeight_sq_of_ident`, `ProbabilityTheory.hasSum_integral_sethuramanWeight_sq_of_ident`, `ProbabilityTheory.sum_integral_truncatedStickWeight_sq_of_ident`
- `ProbabilityTheory.integral_probitStickProp_gaussianReal_zero_one`, `ProbabilityTheory.integral_probitStickProp_sq_gaussianReal_pos`, `ProbabilityTheory.integral_probitStickProp_sq_gaussianReal_lt_half`, `ProbabilityTheory.sum_integral_probitStickWeight_sq`, `ProbabilityTheory.sum_integral_probitStickWeight_sq_pos`, `ProbabilityTheory.sum_integral_probitTruncatedStickWeight_sq_pos`

**Literature-linked results**

- *theorem, exact match* — Proves measurability and unit-sum identities for finite-L truncated stick weights, exact second-moment series formulas for general and probit stick-breaking coincidence probabilities, and strict (0, 1) bounds. (52 declarations; Rodríguez & Dunson 2011; Ishwaran & James 2001)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Rodríguez & Dunson 2011](https://doi.org/10.1214/11-ba605), *Nonparametric Bayesian models through probit stick-breaking processes*; [Ishwaran & James 2001](https://doi.org/10.1198/016214501750332758), *Gibbs Sampling Methods for Stick-Breaking Priors*


### Sethuraman's Stick-Breaking Representation and Universal Existence of Dirichlet Processes

`PaperLib.Probability.RandomMeasure.StickBreaking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/StickBreaking.lean) · 33 public theorems · 4 definitions · 971 lines

This module develops Sethuraman's stick-breaking construction of the Dirichlet process on an arbitrary measurable space `(X, 𝒳)`: telescoping weight sums and shift recursion, pathwise measure shift decomposition and Giry measurability, almost-sure remainder decay and unit total mass under independent `Beta(1, c)` stick proportions, categorical--Beta--Dirichlet simplex mixture invariance, Sethuraman's stick-breaking theorem via random affine contraction coupling, universal existence of Dirichlet processes without topological assumptions, Ferguson's pure-atomicity dichotomy under atomless base measures, and explicit positive and negative witnesses on `ℝ`.

**Main declarations**

- `ProbabilityTheory.sethuramanWeight`, `ProbabilityTheory.sethuramanMeasure`, `ProbabilityTheory.measurable_sethuramanMeasure`
- `ProbabilityTheory.sum_sethuramanWeight_range`, `ProbabilityTheory.sethuramanMeasure_eq_add_shift`
- `ProbabilityTheory.ae_tendsto_prod_one_sub_zero`, `ProbabilityTheory.ae_hasSum_sethuramanWeight_eq_one`, `ProbabilityTheory.ae_isProbabilityMeasure_sethuramanMeasure`
- `TauCeti.Probability.sum_smul_dirichletMeasure_add_single`, `TauCeti.Probability.map_categorical_dirichletStickAdd`
- `ProbabilityTheory.isDirichletProcess_sethuramanMeasure`, `ProbabilityTheory.sethuramanSampleLaw`, `ProbabilityTheory.isDirichletProcess_canonical_sethuramanMeasure`, `ProbabilityTheory.exists_isDirichletProcess`
- `ProbabilityTheory.ae_sethuramanMeasure_singleton_eq_zero`, `ProbabilityTheory.ae_isProbabilityMeasure_and_pos_singleton_sethuramanMeasure`, `ProbabilityTheory.isDirichletProcess_canonical_restrict_Icc_volume`, `ProbabilityTheory.not_isProbabilityMeasure_sethuramanMeasure_zero`

**Literature-linked results**

- *theorem, exact match* — Proves telescoping stick-weight recursions, almost-sure unit total mass, Giry measurability, universal stick-breaking realization of IsDirichletProcess on arbitrary measurable spaces, and Ferguson's atomicity dichotomy. (33 declarations; Ishwaran & James 2001; Pitman 1996; Ferguson 1973; Kingman 1975)

**Sources**: [Ghosal & van der Vaart 2017](https://doi.org/10.1017/9781139029834), *Fundamentals of Nonparametric Bayesian Inference*; [Hjort, Holmes, Müller & Walker 2010](https://doi.org/10.1017/cbo9780511802478), *Bayesian Nonparametrics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Ishwaran & James 2001](https://doi.org/10.1198/016214501750332758), *Gibbs Sampling Methods for Stick-Breaking Priors*; [Pitman 1996](https://doi.org/10.1214/lnms/1215453576), *Some developments of the Blackwell-MacQueen urn scheme*; [Ferguson 1973](https://doi.org/10.1214/aos/1176342360), *A Bayesian Analysis of Some Nonparametric Problems*; [Kingman 1975](https://doi.org/10.1111/j.2517-6161.1975.tb01024.x), *Random Discrete Distributions*


### Vague Topology on Locally Finite Measures and Kallenberg's Laplace Convergence Theorem

`PaperLib.Probability.RandomMeasure.VagueConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/VagueConvergence.lean) · 33 public theorems · 5 definitions · 1,450 lines

This module constructs the canonical topological and measurable space of locally finite measures `MeasureTheory.LocallyFiniteMeasure X` equipped with the vague topology (induced by integration against compactly supported continuous real test functions `C_c(X, ℝ)`), establishes its metrizability, second countability, Borel–Giry σ-algebra identity, and vague compactness on locally compact second-countable Hausdorff (LCSC) Borel spaces, and proves Kallenberg's Laplace functional convergence theorem together with a dense-test approximation criterion.

**Main declarations**

- `MeasureTheory.LocallyFiniteMeasure`, `MeasureTheory.LocallyFiniteMeasure.toMeasure`, `MeasureTheory.LocallyFiniteMeasure.dirac`: bundled locally finite measures with algebraic operations (`0`, `+`, `ℝ≥0`-scaling, finite sums) and Dirac point masses.
- `MeasureTheory.LocallyFiniteMeasure.instTopologicalSpace`, `MeasureTheory.LocallyFiniteMeasure.tendsto_iff_forall_integral_tendsto`, `MeasureTheory.LocallyFiniteMeasure.continuous_integral`, `MeasureTheory.LocallyFiniteMeasure.continuous_exp_neg_integral`, `MeasureTheory.LocallyFiniteMeasure.tendsto_measure_of_null_frontier`, `MeasureTheory.LocallyFiniteMeasure.tendsto_measureReal_of_null_frontier`: vague topology, continuity of linear and Laplace test functionals, and continuity-set Portmanteau evaluation.
- `MeasureTheory.LocallyFiniteMeasure.tendsto_dirac_zero_of_tendsto_cocompact`, `MeasureTheory.LocallyFiniteMeasure.tendsto_dirac_inv_Ioi_zero`, `MeasureTheory.LocallyFiniteMeasure.tendsto_dirac_neg_nat_zero`, `MeasureTheory.LocallyFiniteMeasure.not_exists_tendsto_probabilityMeasure_dirac_neg_nat`: cocompact escape-to-zero and positive/negative separation witnesses contrasting vague and weak convergence.
- `MeasureTheory.LocallyFiniteMeasure.exists_isEmbedding_pi_nat_prod`, `MeasureTheory.LocallyFiniteMeasure.instT2Space`, `MeasureTheory.LocallyFiniteMeasure.instSecondCountableTopology`, `MeasureTheory.LocallyFiniteMeasure.instMetrizableSpace`, `MeasureTheory.LocallyFiniteMeasure.instMeasurableSpace`, `MeasureTheory.LocallyFiniteMeasure.instBorelSpace`, `MeasureTheory.LocallyFiniteMeasure.borel_eq_comap_toMeasure`, `MeasureTheory.LocallyFiniteMeasure.measurable_toMeasure`, `MeasureTheory.LocallyFiniteMeasure.measurable_iff_toMeasure`: embedding of `LocallyFiniteMeasure X` into `(ℕ × ℕ) → ℝ` on LCSC Hausdorff Borel spaces and identification of the vague Borel σ-algebra with the Giry subspace σ-algebra.
- `MeasureTheory.LocallyFiniteMeasure.isCompact_closure_setOf_forall_measure_le`, `MeasureTheory.LocallyFiniteMeasure.isCompact_setOf_forall_integral_le`, `MeasureTheory.LocallyFiniteMeasure.isCompact_setOf_forall_measure_interior_le`: vague compactness of exhaustion-bounded closures, continuous-test-bounded sets, and open-exhaustion-bounded sets.
- `ProbabilityTheory.probabilityMeasure_map_eq_iff_forall_laplace_compactlySupported`, `ProbabilityTheory.tendsto_probabilityMeasure_map_iff_forall_laplace_compactlySupported`, `ProbabilityTheory.tendsto_laplace_of_dense_of_bdd_expected_compact`, `ProbabilityTheory.tendsto_probabilityMeasure_map_of_dense_laplace_of_bdd_expected_compact`: Laplace uniqueness on nonnegative `C_c(X, ℝ)`, Kallenberg's vague convergence theorem via Laplace functionals, and the dense-test approximation criterion.

**Literature-linked results**

- *theorem, exact match* — Proves Polish Borel structure, Portmanteau frontier continuity, relative compactness under bounded compact-set masses, escape-to-infinity separation from narrow convergence, and Kallenberg's Laplace functional convergence theorem. (33 declarations; Kallenberg 1973; Basrak & Planinić 2019)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Daley & Vere-Jones 2007](https://doi.org/10.1007/978-0-387-49835-5), *An Introduction to the Theory of Point Processes*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*


### Joint Vague–Real Weak Convergence and Parameter Continuity of Random Measures

`PaperLib.Probability.RandomMeasure.VagueJoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/RandomMeasure/VagueJoint.lean) · 10 public theorems · 2 definitions · 1,317 lines

This module extends `PaperLib.Probability.RandomMeasure.VagueConvergence` from sequential vague convergence of random locally finite measures on a locally compact second-countable Hausdorff (LCSC) Borel space `X` to:

1. **Countably-generated filter convergence and parameter continuity**: lifting Kallenberg's Laplace functional convergence theorem from `atTop` on `ℕ` to arbitrary countably generated filters (in particular neighborhoods `𝓝 θ₀` in parameter spaces) via metrizability of `ProbabilityMeasure (LocallyFiniteMeasure X)`.
2. **Joint determination on `LocallyFiniteMeasure X × ℝ`**: uniqueness of Borel probability laws on `LocallyFiniteMeasure X × ℝ` from Laplace-tail expectations `∫ ω, Real.exp (- ∫ z, f z ∂(ξ ω : Measure X)) * Set.indicator (Set.Ici x) 1 (Y ω) ∂P` for nonnegative `f : C_c(X, ℝ)` and `x : ℝ` (or `x ≥ 0` when `Y ≥ 0` a.s.).
3. **Joint weak convergence on `LocallyFiniteMeasure X × ℝ`**: weak convergence of joint laws along any countably generated filter from marginal Laplace convergence and Laplace-tail convergence at continuity points of `Y'`, together with the `Y ≥ 0` a.s. and independent `expMeasure θ` limit specializations.
4. **Examples on `ℝ`**: a non-constant approximating sequence `(δ_{1/(n+1)}, Y_n)` with `Y_n ~ expMeasure (1 + 1/(n+1))` converging jointly to `(δ_0, expMeasure 1)`, and a deterministic counterexample `(δ_0, 0)` vs `(δ_0, 1)` where marginal convergence holds while joint convergence fails.

**Main declarations**

- `MeasureTheory.LocallyFiniteMeasure.isTightMeasureSet_range_of_tendsto`: tightness of every weakly convergent sequence in `ProbabilityMeasure (LocallyFiniteMeasure X)`.
- `ProbabilityTheory.tendsto_probabilityMeasure_map_iff_forall_laplace_compactlySupported_filter`, `ProbabilityTheory.continuous_probabilityMeasure_map_iff_forall_laplace_compactlySupported`: Kallenberg's Laplace convergence theorem along arbitrary countably generated filters and parameter continuity characterization.
- `ProbabilityTheory.probabilityMeasure_map_prod_eq_iff_forall_laplace_Ici`, `ProbabilityTheory.probabilityMeasure_map_prod_eq_of_nonneg_of_forall_laplace_Ici`: joint uniqueness on `LocallyFiniteMeasure X × ℝ` via Laplace-tail functionals.
- `ProbabilityTheory.tendsto_probabilityMeasure_map_prod_of_forall_laplace_Ici`, `ProbabilityTheory.tendsto_probabilityMeasure_map_prod_of_nonneg_of_forall_laplace_Ici`, `ProbabilityTheory.tendsto_probabilityMeasure_map_prod_exp_of_forall_laplace_Ici`: joint weak convergence on `LocallyFiniteMeasure X × ℝ` from Laplace-tail convergence and independent exponential limit theorem.
- `ProbabilityTheory.tendsto_probabilityMeasure_map_prod_dirac_inv_expMeasure`, `ProbabilityTheory.not_tendsto_probabilityMeasure_map_prod_dirac_zero_one`: example and counterexample for joint weak convergence on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves sequential range tightness, countably-generated filter and parameter continuity of vague laws via compactly supported Laplace functionals, and joint vague-real weak convergence from joint Laplace convergence. (10 declarations; Kallenberg 1973; Basrak & Planinić 2019)

**Sources**: [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 1973](https://doi.org/10.1007/bf00736004), *Characterization and convergence of random measures and point processes*; [Basrak & Planinić 2019](https://doi.org/10.1016/j.spl.2019.06.004), *A note on vague convergence of measures*


