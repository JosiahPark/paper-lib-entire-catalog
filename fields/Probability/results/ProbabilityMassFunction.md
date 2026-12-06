# Probability Mass Function

Area `PaperLib.Probability.ProbabilityMassFunction` of DeepMind's PaperLib: 16 modules, 691 public theorems, 138 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptivePolicyFrom/Basic` | 42 | Lattice Submodularity, Adaptive Selection Policies, and Finite-Product FKG Inequalities |
| `Basic` | 42 | Finite Probability Distributions, Standard Simplex Weights, and PMF Equivalence |
| `EmpiricalTotalVariation` | 40 | Total Variation Distance and Empirical Distributions on Finite `PMF`s |
| `FinitelySupported` | 91 | Finitely Supported Probability Measures, Markov Extensions, and Symmetric Differences |
| `GeneratingFunction/LipschitzStability` | 10 | Lipschitz Regularity and Total Variation Stability of Multivariate PGFs |
| `GeneratingFunction/OffspringFixedPoint` | 27 | Multitype Offspring Generating Operators and Extinction Fixed Points |
| `HiddenMarkovChain/Basic` | 50 | Finite-State Hidden Markov Chains, Filtrations, and Nonlinear Filtering |
| `IntLogConcave` | 43 | Discrete Log-Concave Probability Mass Functions on the Integers |
| `NontransitiveDice/Defs` | 72 | Pairwise Winning Probabilities, Discrete Uniform Dice, and Nontransitive Tuples |
| `NontransitiveDice/KomisarskiBound` | 16 | The Bogdanov–Komisarski Upper Bound and Niven Rationality Classification |
| `ProductChain` | 37 | Finite Product Distributions, Chernoff Bounds, and Truncated Geometric Chains |
| `ProductDistribution` | 29 | Product Type Profiles, Independent Product Distributions, and Coordinate Marginals |
| `ReservoirSampling` | 15 | Waterman's Algorithm R and Uniform Reservoir Sampling |
| `SimplexRounding` | 69 | Simplex Grid Rounding, Pooled Mediant Interpolation, and Total Variation Discretization |
| `Subdistribution` | 72 | Subdistributions, Couplings, and Geometric Retry Laws |
| `TotalVariation` | 36 | Total Variation Distance and $\ell^q$ Norms for Finite Probability Mass Functions |

### Lattice Submodularity, Adaptive Selection Policies, and Finite-Product FKG Inequalities

`PaperLib.Probability.ProbabilityMassFunction.AdaptivePolicyFrom.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/AdaptivePolicyFrom/Basic.lean) · 42 public theorems · 16 definitions · 815 lines

This module develops foundational machinery for discrete join-based diminishing-returns lattice submodularity, finite-horizon deterministic and randomized adaptive selection policies under state-dependent costs, and the finite-product FKG inequality on product probability mass functions:

1. **Extended state vectors and lattice submodularity**: coordinate vectors over `[0; B]` represented via `Fin (B + 1)`, scaled unit coordinate vectors `ProbabilityTheory.unitExtVec`, join-based coordinatewise diminishing returns `ProbabilityTheory.IsDRSubmodular` (note: join-based rather than textbook additive DR-submodularity with coordinatewise concavity), equivalence `ProbabilityTheory.isSubmodular_iff_isDRSubmodular` with `TauCeti.IsSubmodular` for monotone functions on finite products `[0; B]^I`, and subadditivity `ProbabilityTheory.subadditive_of_isSubmodular` for nonnegative lattice-submodular functions.
2. **Realizations, state-dependent costs, adaptive policies, and optimal value attainment**: subset-restricted realization profiles `ProbabilityTheory.restrictRealization`, zero-padded monotone item costs `ProbabilityTheory.extCost`, inductive adaptive decision trees `ProbabilityTheory.AdaptivePolicyFrom` and `ProbabilityTheory.AdaptivePolicy`, construction from history-dependent rules `ProbabilityTheory.adaptivePolicyOfStepRule`, deterministic and randomized expected utility (`ProbabilityTheory.expectedUtility`, `ProbabilityTheory.randExpectedUtility`), fixed-subset expected utility `ProbabilityTheory.subsetExpectedUtility`, inner-budget and outer-constraint feasibility `ProbabilityTheory.IsFeasiblePolicy`, optimal feasible value `ProbabilityTheory.optPolicyValue`, and existence of an optimal feasible deterministic policy `ProbabilityTheory.exists_optimal_policy`.
3. **Finite-product FKG inequality**: one-dimensional Chebyshev/FKG inequality `ProbabilityTheory.isProbDist_sum_mul_ge_of_antitone` and finite-product FKG inequalities `ProbabilityTheory.prodTypeDist_sum_mul_ge_of_antitone` and `ProbabilityTheory.prodPMF_sum_mul_ge_of_antitone` for antitone real-valued functions on finite products of linearly ordered types.

**Main declarations**

- `ProbabilityTheory.unitExtVec`, `ProbabilityTheory.IsDRSubmodular`, `ProbabilityTheory.isSubmodular_iff_isDRSubmodular`, `ProbabilityTheory.subadditive_of_isSubmodular`.
- `ProbabilityTheory.restrictRealization`, `ProbabilityTheory.extCost`, `ProbabilityTheory.AdaptivePolicyFrom`, `ProbabilityTheory.AdaptivePolicy`, `ProbabilityTheory.AdaptivePolicyFrom.selectedSet`, `ProbabilityTheory.StepPolicyRule`, `ProbabilityTheory.adaptivePolicyOfStepRule`, `ProbabilityTheory.expectedUtility`, `ProbabilityTheory.randExpectedUtility`, `ProbabilityTheory.subsetExpectedUtility`, `ProbabilityTheory.IsFeasiblePolicy`, `ProbabilityTheory.optPolicyValue`, `ProbabilityTheory.exists_optimal_policy`.
- `ProbabilityTheory.isProbDist_sum_mul_ge_of_antitone`, `ProbabilityTheory.prodTypeDist_sum_mul_ge_of_antitone`, `ProbabilityTheory.prodPMF_sum_mul_ge_of_antitone`.

**Literature-linked results**

- *theorem, exact match* — Proves diminishing-returns equivalence with submodularity, finite-product FKG inequalities, and adaptive greedy monotonicity estimates. (42 declarations; Golovin & Krause 2010; Fortuin, Kasteleyn & Ginibre 1971)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Golovin & Krause 2010](https://arxiv.org/abs/1003.3967), *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*; [Fortuin, Kasteleyn & Ginibre 1971](https://doi.org/10.1007/bf01651330), *Correlation inequalities on some partially ordered sets*


### Finite Probability Distributions, Standard Simplex Weights, and PMF Equivalence

`PaperLib.Probability.ProbabilityMassFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/Basic.lean) · 42 public theorems · 5 definitions · 346 lines

This module formalizes real-valued probability distributions (`ProbabilityTheory.IsProbDist`) on finite types, establishes their characterization as weight vectors of the standard simplex (`Convexity.StdSimplex`) and their canonical equivalence (`ProbabilityTheory.probDistEquivPMF`) with probability mass functions (`PMF`) reusing `PMF.sum_toReal_eq_one` from `TauCeti.Probability.ProbabilityMassFunction.Finite`, and records Dirac point masses, binary priors (`ProbabilityTheory.binaryPrior`), and nontrivial positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.IsProbDist`: real-valued probability distribution predicate on a finite type requiring nonnegative coordinates summing to $1$.
- `ProbabilityTheory.isProbDist_iff_mem_stdSimplex`, `ProbabilityTheory.isProbDist_weights`: bridge between `ProbabilityTheory.IsProbDist` and `Convexity.StdSimplex` weight functions.
- `ProbabilityTheory.IsProbDist.toPMF`, `PMF.toProbDist`, `ProbabilityTheory.probDistEquivPMF`: mutually inverse conversions and canonical equivalence between `{p : X → ℝ // IsProbDist p}` and `PMF X` on finite types.
- `ProbabilityTheory.isProbDist_pi_single`, `ProbabilityTheory.isProbDist_ite_eq`, `ProbabilityTheory.isProbDist_const_one`, `ProbabilityTheory.binaryPrior`, `ProbabilityTheory.isProbDist_binaryPrior`: Dirac point-mass distributions, singleton constant distribution, and binary priors on $\mathrm{Fin}\,2$.
- `ProbabilityTheory.not_isProbDist_zero`, `ProbabilityTheory.not_isProbDist_add_one_fin_two`, `ProbabilityTheory.exists_isProbDist_fin_two`, `ProbabilityTheory.exists_not_isProbDist_fin_two`, `ProbabilityTheory.exists_nontrivial_isProbDist`, `ProbabilityTheory.exists_nontrivial_not_isProbDist`: canonical positive and negative witnesses on finite and nontrivial carriers.

**Literature-linked results**

- *theorem, close match* — Proves positivity, unit-interval bounds, support, and canonical equivalences between finite simplex weights and PMFs. (42 declarations; Hoeffding 1963; McDiarmid 1989)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Durrett 2019](https://doi.org/10.1017/9781108591034), *Probability*; [Grimmett & Stirzaker 2001](https://doi.org/10.1093/oso/9780198572237.001.0001), *Probability and Random Processes*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*


### Total Variation Distance and Empirical Distributions on Finite `PMF`s

`PaperLib.Probability.ProbabilityMassFunction.EmpiricalTotalVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/EmpiricalTotalVariation.lean) · 40 public theorems · 3 definitions · 665 lines

This module develops finite event probabilities, the probabilistic total variation distance `PMF.tvDist` (normalized to `[0, 1]`, half of Mathlib's `MeasureTheory.tvDist`), Scheffé's identity, variational characterizations over all events and over half-size subsets, Pinsker's inequality against Kullback–Leibler divergence, and bounded-differences estimates for empirical distributions `PMF.empirical`.

**Main declarations**

- `PMF.eventProb`, `PMF.eventProb_def`, `PMF.eventProb_empty`, `PMF.eventProb_univ`, `PMF.eventProb_singleton`, `PMF.eventProb_nonneg`, `PMF.eventProb_le_one`, `PMF.eventProb_compl`, `PMF.eventProb_union_disjoint`, `PMF.eventProb_mono`, `PMF.eventProb_eq_measureReal`, `PMF.toReal_uniformFintype_apply`, `PMF.eventProb_uniformFintype`
- `PMF.tvDist`, `PMF.tvDist_def`, `PMF.tvDist_eq_half_measure_tvDist`, `PMF.tvDist_nonneg`, `PMF.tvDist_le_one`, `PMF.tvDist_self`, `PMF.tvDist_comm`, `PMF.tvDist_eq_zero_iff`, `PMF.tvDist_triangle`
- `PMF.tvDist_eq_sum_pos`, `PMF.abs_eventProb_sub_le_tvDist`, `PMF.abs_eventProb_compl_sub`, `PMF.exists_finset_card_le_half_abs_eventProb_sub_eq_tvDist`, `PMF.tvDist_eq_sup'_abs_eventProb_sub`, `PMF.tvDist_eq_sup'_half_card`, `PMF.ofReal_two_mul_tvDist_sq_le_klDiv`, `PMF.two_mul_tvDist_sq_le_toReal_klDiv`
- `PMF.empirical`, `PMF.empirical_def`, `PMF.empirical_apply`, `PMF.toReal_empirical_apply`, `PMF.eventProb_empirical`, `PMF.abs_eventProb_empirical_update_sub_le`, `PMF.abs_tvDist_empirical_update_sub_le`, `PMF.hasBoundedDifferences_eventProb_empirical`, `PMF.hasBoundedDifferences_tvDist_empirical`, `PMF.hasBoundedDifferences_tvDist_empirical_twoSample`, `PMF.hasBoundedDifferences_tvDist_empirical_sum`, `PMF.hasBoundedDifferences_eventProb_empirical_sum`
- `PMF.exists_nontrivial_tvDist_and_empirical_witness`

**Literature-linked results**

- *theorem, exact match* — Proves variational, l^1, and coupling characterizations of total variation and finite-sample expectation bounds for empirical PMFs. (40 declarations; Gibbs & Su 2002; Hoeffding 1963)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Devroye & Lugosi 2001](https://doi.org/10.1007/978-1-4613-0125-7), *Combinatorial Methods in Density Estimation*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Gibbs & Su 2002](https://doi.org/10.1111/j.1751-5823.2002.tb00178.x), *On Choosing and Bounding Probability Metrics*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Finitely Supported Probability Measures, Markov Extensions, and Symmetric Differences

`PaperLib.Probability.ProbabilityMassFunction.FinitelySupported` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/FinitelySupported.lean) · 91 public theorems · 11 definitions · 747 lines

This module develops finitely supported signed mass, the $\ell^1$-norm, and finitely supported probability measures on $X \to_0 \mathbb{R}$, establishes canonical equivalences with Mathlib's standard simplex `Convexity.StdSimplex ℝ X` and finitely supported discrete probability mass functions `{p : PMF X // p.support.Finite}`, identifies the $\ell^1$-distance with countable total variation distance `MeasureTheory.tvDist` (`TauCeti`), proves $\ell^1$-contractivity of Markov linear extensions via `Finsupp.linearCombination`, and establishes the pointwise symmetric difference and lattice-meet $\ell^1$-identities.

**Main declarations**

- `Finsupp.mass`, `Finsupp.massLinear`, `Finsupp.l1Norm`, `Finsupp.IsProbMeasure`: total signed mass, its $\mathbb{R}$-linear bundling, the $\ell^1$-norm, and finitely supported probability measures on $X \to_0 \mathbb{R}$.
- `Finsupp.IsProbMeasure.toStdSimplex`, `Convexity.StdSimplex.isProbMeasure_weights`, `Finsupp.probMeasureEquivStdSimplex`: canonical equivalence between `{η : X →₀ ℝ // η.IsProbMeasure}` and `Convexity.StdSimplex ℝ X`.
- `Finsupp.IsProbMeasure.toPMF`, `PMF.toFinsupp`, `Finsupp.probMeasureEquivPMFFiniteSupport`, `Convexity.StdSimplex.equivPMFFiniteSupport`: canonical equivalences with finitely supported discrete probability mass functions `{p : PMF X // p.support.Finite}`.
- `Finsupp.IsProbMeasure.tvDist_toMeasure_toPMF`: on a countable measurable space with measurable singletons, `MeasureTheory.tvDist` between associated measures equals `(η₁ - η₂).l1Norm`.
- `Finsupp.IsProbMeasure.linearCombination`, `Finsupp.l1Norm_linearCombination_le`, `Finsupp.l1Norm_linearCombination_sub_le`: preservation of finitely supported probability measures and $\ell^1$-contraction for Markov linear extensions.
- `Finsupp.symmDiff`, `Finsupp.IsProbMeasure.l1Norm_sub_eq_two_sub_two_mul_inf`, `Finsupp.IsProbMeasure.tfae_l1Norm_symmDiff_eq_two`: pointwise symmetric difference and characterizations of $\|\eta_1 \Delta \eta_2\|_1 = 2$ via disjoint supports.

**Literature-linked results**

- *theorem, close match* — Proves triangle inequalities, symmetric difference bounds, contraction of Markov extensions, and signed-measure total variation identities. (91 declarations; Gibbs & Su 2002; McDiarmid 1989)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Gibbs & Su 2002](https://doi.org/10.1111/j.1751-5823.2002.tb00178.x), *On Choosing and Bounding Probability Metrics*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*


### Lipschitz Regularity and Total Variation Stability of Multivariate PGFs

`PaperLib.Probability.ProbabilityMassFunction.GeneratingFunction.LipschitzStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/GeneratingFunction/LipschitzStability.lean) · 10 public theorems · 0 definitions · 408 lines

This module establishes monomial Lipschitz inequalities on hypercubes $[-\alpha, \alpha]^s$, uniform Lipschitz bounds on interior cubes $[-\alpha, \alpha]^\iota$ ($\alpha \in [0, 1)$) and first-moment Lipschitz bounds on $[-1, 1]^\iota$ for `ProbabilityTheory.multivariatePGF`, Jordan total variation stability via `MeasureTheory.tvDist` (`MeasureTheory.tvDist_eq_tsum_abs_singleton`), and combined subset-marginal perturbation bounds on `Set.piecewise x 1`, proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.abs_prod_pow_sub_prod_pow_le_sum_mul_pow`, `PaperLib.ProbabilityTheory.abs_prod_pow_sub_prod_pow_le_sum`: monomial Lipschitz bounds on $[-\alpha, \alpha]^s$ and $[-1, 1]^s$.
- `PaperLib.ProbabilityTheory.abs_multivariatePGF_sub_le_of_mem_Icc_lt_one`: uniform interior-cube Lipschitz bound $|G_p(x) - G_p(y)| \le (1 - \alpha)^{-2} \|x - y\|_\infty$ for $\alpha \in [0, 1)$.
- `PaperLib.ProbabilityTheory.abs_multivariatePGF_sub_le_sum_moment_mul_abs`, `PaperLib.ProbabilityTheory.abs_multivariatePGF_sub_le_sup_mul_sum_moment`: coordinatewise and supremum-norm first-moment Lipschitz bounds on $[-1, 1]^\iota$.
- `PaperLib.ProbabilityTheory.tsum_abs_pmf_sub_eq_tvDist`, `PaperLib.ProbabilityTheory.abs_multivariatePGF_sub_multivariatePGF_le_tsum_abs`, `PaperLib.ProbabilityTheory.abs_multivariatePGF_sub_multivariatePGF_le_tvDist`: $\ell^1$ point-mass identification with `MeasureTheory.tvDist` and total variation stability of `ProbabilityTheory.multivariatePGF` on $[-1, 1]^\iota$.
- `PaperLib.ProbabilityTheory.abs_multivariatePGF_piecewise_one_sub_le_tvDist_add_lt_one`, `PaperLib.ProbabilityTheory.abs_multivariatePGF_piecewise_one_sub_le_tvDist_add_moment`: subset-marginal joint perturbation bounds combining Jordan total variation distance with interior-cube or first-moment Lipschitz bounds.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Multitype Offspring Generating Operators and Extinction Fixed Points

`PaperLib.Probability.ProbabilityMassFunction.GeneratingFunction.OffspringFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/GeneratingFunction/OffspringFixedPoint.lean) · 27 public theorems · 2 definitions · 349 lines

This module specializes the coordinatewise unit-cube Kleene fixed-point theory (`PaperLib.Probability.GeneratingFunction.KleeneFixedPoint`) to multitype Galton--Watson offspring probability generating operators built from `PaperLib.Probability.GeneratingFunction.Multivariate`:

1. For a finite type set `ι` and an indexed family `p : ι → PMF (ι → ℕ)` of discrete offspring distributions, the multitype offspring generating operator `PaperLib.ProbabilityTheory.offspringPGFMap p : (ι → ℝ) → (ι → ℝ)` is defined coordinatewise by `offspringPGFMap p x i = multivariatePGF (p i) x`, and the multitype extinction probability vector `PaperLib.ProbabilityTheory.extinctionFixedPt p : ι → ℝ` is defined as the forward Kleene fixed-point candidate `kleeneMinFixedPt (offspringPGFMap p)`.
2. We establish self-mapping of `[-1, 1]^ι` and `[0, 1]^ι`, exact evaluations at `1` and `0`, coordinatewise monotonicity on `[0, 1]^ι`, and product-topology continuity on `[-1, 1]^ι` and `[0, 1]^ι` for `offspringPGFMap p`.
3. Applying the Kleene fixed-point theorem on `[0, 1]^ι`, we prove that `extinctionFixedPt p` is the least fixed point of `offspringPGFMap p` in `[0, 1]^ι` (`IsLeast`), that forward iterates `(offspringPGFMap p)^[n] 0` converge monotonically to `extinctionFixedPt p`, that the backward Kleene fixed point `kleeneMaxFixedPt (offspringPGFMap p)` equals `1` and is the greatest fixed point in `[0, 1]^ι` (`IsGreatest`), and that `extinctionFixedPt` is monotone with respect to pointwise dominance of offspring generating functions on `[0, 1]^ι`.
4. We evaluate pure-death (`PMF.pure 0`) and pure-persistence (`PMF.pure (Pi.single i 1)`) benchmarks, yielding `extinctionFixedPt = 1` and `extinctionFixedPt = 0`, together with nontrivial separation on nonempty finite types.

**Main definitions**

- `PaperLib.ProbabilityTheory.offspringPGFMap`: multitype offspring generating operator `x ↦ fun i ↦ multivariatePGF (p i) x` for `p : ι → PMF (ι → ℕ)`.
- `PaperLib.ProbabilityTheory.extinctionFixedPt`: multitype extinction probability vector `kleeneMinFixedPt (offspringPGFMap p)`.

**Main results**

- `PaperLib.ProbabilityTheory.mapsTo_offspringPGFMap_Icc_neg_one_one`, `PaperLib.ProbabilityTheory.mapsTo_offspringPGFMap_unitCube`, `PaperLib.ProbabilityTheory.monotoneOn_offspringPGFMap_unitCube`, `PaperLib.ProbabilityTheory.continuousOn_offspringPGFMap_Icc_neg_one_one`, `PaperLib.ProbabilityTheory.continuousOn_offspringPGFMap_unitCube`: self-mapping, monotonicity, and continuity of `offspringPGFMap p`.
- `PaperLib.ProbabilityTheory.isLeast_fixedPoints_unitCube_extinctionFixedPt`, `PaperLib.ProbabilityTheory.kleeneMaxFixedPt_offspringPGFMap`, `PaperLib.ProbabilityTheory.isGreatest_fixedPoints_unitCube_offspringPGFMap_one`: least and greatest fixed-point characterizations of `extinctionFixedPt p` and `1` on `[0, 1]^ι`.
- `PaperLib.ProbabilityTheory.extinctionFixedPt_mono`: monotonicity of `extinctionFixedPt` under pointwise dominance of offspring generating functions on `[0, 1]^ι`.
- `PaperLib.ProbabilityTheory.offspringPGFMap_pure_zero`, `PaperLib.ProbabilityTheory.extinctionFixedPt_pure_zero`, `PaperLib.ProbabilityTheory.offspringPGFMap_pure_single`, `PaperLib.ProbabilityTheory.extinctionFixedPt_pure_single`: pure-death and pure-persistence benchmarks.

**Literature-linked results**

- *theorem, close match* — Proves continuity, unit-cube invariance, monotonicity, and least fixed-point extinction characterizations for multitype offspring generators. (27 declarations; Janson 2004)

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Janson 2004](https://doi.org/10.1016/j.spa.2003.12.002), *Functional limit theorems for multitype branching processes and generalized Pólya urns*


### Finite-State Hidden Markov Chains, Filtrations, and Nonlinear Filtering

`PaperLib.Probability.ProbabilityMassFunction.HiddenMarkovChain.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/HiddenMarkovChain/Basic.lean) · 50 public theorems · 30 definitions · 688 lines

Flags: 2 formalization caveats

This module provides general, paper-independent definitions and foundational lemmas for discrete-time finite-state, finite-alphabet hidden Markov models (`PaperLib.ProbabilityTheory.HiddenMarkovChain`) on canonical `Mathlib` and `PaperLib` carriers, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.measureApply`, `PaperLib.ProbabilityTheory.measureVar`, `PaperLib.ProbabilityTheory.colAt`: finite state-space expectation pairing, variance, and matrix column extraction.
- `PaperLib.ProbabilityTheory.latticeCoord`, `PaperLib.ProbabilityTheory.latticeAvg`, `PaperLib.ProbabilityTheory.latticeCoeff`: simplex/lattice basis coordinates, mean component, and slope coordinates.
- `PaperLib.ProbabilityTheory.HiddenMarkovChain`: finite-state, finite-alphabet hidden Markov model pairing a prior (`ProbabilityTheory.IsProbDist`), a row-stochastic transition matrix (`Matrix.rowStochastic`), and row-stochastic emissions on `Fin (m + 1)`.
- `PaperLib.ProbabilityTheory.HiddenMarkovChain.obsPush`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.emitDrift`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.stateVarOp`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.obsNoiseCov`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.binaryPosEmit`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.binaryNegEmit`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.binaryObsVar`: observation pushforward, emission drift, state-increment variance operator, observation-noise covariance, and binary specializations.
- `PaperLib.ProbabilityTheory.obsHistory`, `PaperLib.ProbabilityTheory.obsFiltration`, `PaperLib.ProbabilityTheory.hmmFiltration`, `PaperLib.ProbabilityTheory.stepMidSigma`, `PaperLib.ProbabilityTheory.IsHMMRealization`: observation histories, observation and joint filtrations, and filtered HMM realizations.
- `PaperLib.ProbabilityTheory.posteriorMeasure`, `PaperLib.ProbabilityTheory.posteriorApply`, `PaperLib.ProbabilityTheory.nextTokenPred`, `PaperLib.ProbabilityTheory.stateMartingaleInc`, `PaperLib.ProbabilityTheory.obsMartingaleInc`: conditional nonlinear filter posterior, next-token predictor, and state/observation martingale increments.
- `PaperLib.ProbabilityTheory.unnormForward`, `PaperLib.ProbabilityTheory.prefixPathProb`, `PaperLib.ProbabilityTheory.pathProb`, `PaperLib.ProbabilityTheory.pathPosteriorAt`, `PaperLib.ProbabilityTheory.pathPosterior`: sample-path forward filtering recursions and conditional path posteriors.

**Main results**

- `PaperLib.ProbabilityTheory.measureApply_add_right`, `PaperLib.ProbabilityTheory.measureApply_smul_right`, `PaperLib.ProbabilityTheory.measureApply_nonneg`, `PaperLib.ProbabilityTheory.measureVar_nonneg`: linearity, monotonicity, and variance nonnegativity for finite distribution pairings.
- `PaperLib.ProbabilityTheory.HiddenMarkovChain.nonempty_state`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.prior_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.sum_prior`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.trans_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.sum_trans`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.emit_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.sum_emit`: basic nonnegativity and normalization properties of `HiddenMarkovChain`.
- `PaperLib.ProbabilityTheory.HiddenMarkovChain.obsPush_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.sum_obsPush`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.isProbDist_obsPush`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.stateVarOp_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.binaryPosEmit_add_binaryNegEmit`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.binaryObsVar_nonneg`: semantic pushforward, state-variance nonnegativity, and binary emission/variance properties.
- `PaperLib.ProbabilityTheory.swapBoolHiddenMarkovChain`, `PaperLib.ProbabilityTheory.exists_hiddenMarkovChain_fin_two`, `PaperLib.ProbabilityTheory.not_hiddenMarkovChain_zero_prior`: explicit positive $2$-state, $2$-symbol witness and zero-prior refutation.
- `PaperLib.ProbabilityTheory.measurable_obsHistory`, `PaperLib.ProbabilityTheory.obsFiltration_zero`, `PaperLib.ProbabilityTheory.obsFiltration_le_hmmFiltration`, `PaperLib.ProbabilityTheory.stepMidSigma_le`: observation history measurability and filtration boundary and inclusion properties.
- `PaperLib.ProbabilityTheory.HiddenMarkovChain.unnormForward_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.prefixPathProb_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.pathProb_nonneg`, `PaperLib.ProbabilityTheory.HiddenMarkovChain.pathPosteriorAt_nonneg`: nonnegativity of sample-path forward filtering weights, path probabilities, and path posteriors.

**Literature-linked results**

- *theorem, exact match* — Proves nonnegativity of finite-distribution variance, basic stochasticity and non-vacuity properties of hidden Markov chains, filtration boundary and inclusion properties, and nonnegativity of sample-path forward filtering weights. (50 declarations; Ephraim & Merhav 2002; Norris 1997)

**Sources**: [Douc, Moulines, Priouret & Soulier 2018](https://doi.org/10.1007/978-3-319-97704-1), *Markov Chains*; [Zucchini, MacDonald & Langrock 2017](https://doi.org/10.1201/b20790), *Hidden Markov Models for Time Series*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Ephraim & Merhav 2002](https://doi.org/10.1109/tit.2002.1003838), *Hidden Markov processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Discrete Log-Concave Probability Mass Functions on the Integers

`PaperLib.Probability.ProbabilityMassFunction.IntLogConcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/IntLogConcave.lean) · 43 public theorems · 5 definitions · 1,437 lines

This module formalizes integer log-concave probability mass functions (`PMF.IsIntLogConcave`) on `ℤ`, establishing their ratio monotonicity, invariance under negation and integer translation, Hoggar's convolution closure (`PMF.IsIntLogConcave.addConv` and `PMF.IsIntLogConcave.subConv`), mode and maximum-probability theory (`PMF.maxProb`, `PMF.rightMode`, `PMF.leftMode`), unimodality and geometric tail decay, finiteness of all algebraic moments and discrete Shannon entropy, and the Bobkov–Marsiglietti–Melbourne concentration–variance inequalities relating `p.maxProb` and `√Var[id; p.toMeasure.map Int.cast]`.

**Main declarations**

- `PMF.IsIntLogConcave`: predicate requiring `p.support.OrdConnected` and `p (k - 1) * p (k + 1) ≤ p k ^ 2` for all `k : ℤ`.
- `PMF.IsIntLogConcave.mul_succ_le_mul`, `PMF.IsIntLogConcave.addConv`, `PMF.IsIntLogConcave.subConv`: cross-ratio monotonicity and Hoggar's convolution closure.
- `PMF.maxProb`, `PMF.rightMode`, `PMF.leftMode`: maximum atom probability and extremal modes for any `p : PMF ℤ`, together with unimodality and geometric tail decay for log-concave laws.
- `PMF.IsIntLogConcave.summable_rpow_abs_mul`, `PMF.IsIntLogConcave.memLp_two_id_map_intCast`, `PMF.IsIntLogConcave.pmfShannonEntropy_ne_top`: integrability of arbitrary power moments, `L²` membership, and finiteness of discrete Shannon entropy.
- `PMF.IsIntLogConcave.one_div_four_mul_stdDev_le_maxProb`, `PMF.IsIntLogConcave.maxProb_le_one_div_stdDev`: Bobkov–Marsiglietti–Melbourne two-sided maximum-probability vs. standard-deviation bounds.
- `PMF.isIntLogConcave_uniformFinset_Icc`, `PMF.exists_isIntLogConcave_variance_ge_one`, `PMF.exists_isIntLogConcave_zero_one`, `PMF.not_isIntLogConcave_uniformFinset_zero_two`: canonical uniform interval examples and non-log-concave counterexamples.

**Literature-linked results**

- *theorem, exact match* — Proves support interval connectedness, cross-ratio monotonicity, sign-reversal invariance, and Hoggar's convolution closure for integer log-concave PMFs. (43 declarations; Hoggar 1974; Keilson & Gerber 1971; Johnson 2006; Saumard & Wellner 2014)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoggar 1974](https://doi.org/10.1016/0095-8956(74)90071-9), *Chromatic polynomials and logarithmic concavity*; [Keilson & Gerber 1971](https://doi.org/10.1080/01621459.1971.10482273), *Some Results for Discrete Unimodality*; [Johnson 2006](https://doi.org/10.1016/j.spa.2006.10.006), *Log-concavity and the maximum entropy property of the Poisson distribution*; [Saumard & Wellner 2014](https://doi.org/10.1214/14-ss107), *Log-concavity and strong log-concavity: A review*


### Pairwise Winning Probabilities, Discrete Uniform Dice, and Nontransitive Tuples

`PaperLib.Probability.ProbabilityMassFunction.NontransitiveDice.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/NontransitiveDice/Defs.lean) · 72 public theorems · 27 definitions · 1,240 lines

Flags: 1 formalization caveat

This module develops the foundational probability-mass-function and discrete-measure infrastructure for pairwise dominance games ("dice") over an arbitrary linearly ordered type `α`:

1. **Pairwise Winning Probability on `PMF α`**: `PaperLib.ProbabilityTheory.pmfWinProb p q` evaluates the exact probability `ℙ(X < Y)` for independent draws `X ~ p` and `Y ~ q` on any `[LinearOrder α]` without finite-support or measurability assumptions, accompanied by `[0, 1]` bounds, the anti-symmetry sum bound `pmfWinProb p q + pmfWinProb q p ≤ 1`, left and right finite-support summation formulas, pure-point evaluations, strict-monotone order invariance, finite-support filter truncation estimates, and a bridge to `(p.toMeasure.prod q.toMeasure).real` whenever `[MeasurableSpace α] [MeasurableSingletonClass α]`.
2. **Uniform and Multiset Dice (`UniformDie α`, `MultisetDie α`)**: genuine finite-support uniform dice `UniformDie α` (with positive-integer equivalence `UniformDie.pnatEquivPosSupported : UniformDie ℕ+ ≃ {d : UniformDie ℕ // ∀ x ∈ d.faces, 0 < x}`) and repeated-face multiset dice `MultisetDie α` (via `PaperLib.Multiset.toUniformPMF`), bridged to `MeasureTheory.Measure.uniformOfFinset` and `MeasureTheory.Measure.ofMultiset` and equipped with exact combinatorial face-pair counting formulas for `winProb`.
3. **Cyclic Indexing and Balanced Nontransitive Tuples**: `NeZero`-free cyclic shift operations `PaperLib.ProbabilityTheory.diceCyclicNext` and `PaperLib.ProbabilityTheory.diceCyclicPrev` on `Fin n`, balanced and nontransitive predicates on `Fin n → PMF α` and `Fin n → UniformDie α`, impossibility of nontransitive `n`-tuples for `1 ≤ n ≤ 2`, and the classical magic-square balanced nontransitive triple of `3`-sided positive-integer dice `{3, 5, 7}`, `{1, 6, 8}`, `{2, 4, 9}` attaining `diceWinProb = 5 / 9`.

**Main declarations**

- `PaperLib.ProbabilityTheory.pmfWinProb`, `PaperLib.ProbabilityTheory.pmfWinProb_eq_sum_of_support_subset`, `PaperLib.ProbabilityTheory.pmfWinProb_eq_sum_right_of_support_subset`, `PaperLib.ProbabilityTheory.pmfWinProb_eq_measureReal_prod`, `PaperLib.ProbabilityTheory.pmfWinProb_map_of_strictMono`, `PaperLib.ProbabilityTheory.pmfWinProb_map_of_orderIso`, `PaperLib.ProbabilityTheory.pmfWinProb_le_pmfWinProb_filter_add`: pairwise winning probability on `PMF α`, finite-support summation formulas, product-measure identification, order invariance, and finite-filter approximation.
- `PaperLib.ProbabilityTheory.UniformDie`, `PaperLib.ProbabilityTheory.UniformDie.sides`, `PaperLib.ProbabilityTheory.UniformDie.toPMF`, `PaperLib.ProbabilityTheory.UniformDie.toMeasure`, `PaperLib.ProbabilityTheory.UniformDie.winProb`, `PaperLib.ProbabilityTheory.UniformDie.winProb_eq_card_div`, `PaperLib.ProbabilityTheory.UniformDie.IsPosSupported`, `PaperLib.ProbabilityTheory.UniformDie.pnatEquivPosSupported`: discrete uniform dice with distinct face labels.
- `PaperLib.Multiset.toUniformPMF`, `PaperLib.ProbabilityTheory.MultisetDie`, `PaperLib.ProbabilityTheory.MultisetDie.toPMF`, `PaperLib.ProbabilityTheory.MultisetDie.toMeasure`, `PaperLib.ProbabilityTheory.MultisetDie.winProb`, `PaperLib.ProbabilityTheory.MultisetDie.winProb_eq_card_div`: discrete dice with repeated face labels.
- `PaperLib.ProbabilityTheory.diceCyclicNext`, `PaperLib.ProbabilityTheory.diceCyclicPrev`, `PaperLib.ProbabilityTheory.IsBalancedPMFTuple`, `PaperLib.ProbabilityTheory.IsNontransitivePMFTuple`, `PaperLib.ProbabilityTheory.IsBalancedNontransitivePMFTuple`, `PaperLib.ProbabilityTheory.tupleWinProb`, `PaperLib.ProbabilityTheory.IsBalancedDice`, `PaperLib.ProbabilityTheory.IsNontransitiveDice`, `PaperLib.ProbabilityTheory.IsBalancedNontransitiveDice`, `PaperLib.ProbabilityTheory.diceWinProb`, `PaperLib.ProbabilityTheory.not_isNontransitivePMFTuple_of_le_two`, `PaperLib.ProbabilityTheory.magicSquareDice`: cyclic indexing, balanced/nontransitive tuples, `n ≤ 2` impossibility, and concrete `5 / 9` nontransitive triple witness.

**Literature-linked results**

- *theorem, close match* — Order-invariance and product-measure identities for pairwise winning probabilities, impossibility of nontransitive pairs, and balanced nontransitivity of the magic-square dice triple. (72 declarations; Trybuła 1961; Usiskin 1964; Conrey, Gabbard, Grant et al. 2016)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Johnson & Kotz 1977](https://openalex.org/W17078302), *Urn Models and Their Application*; [Trybuła 1961](https://doi.org/10.4064/am-5-4-321-332), *On the Paradox of Three Random Variables*; [Usiskin 1964](https://doi.org/10.1214/aoms/1177703585), *Max-Min Probabilities in the Voting Paradox*; [Conrey, Gabbard, Grant et al. 2016](https://doi.org/10.4169/math.mag.89.2.133), *Intransitive Dice*


### The Bogdanov–Komisarski Upper Bound and Niven Rationality Classification

`PaperLib.Probability.ProbabilityMassFunction.NontransitiveDice.KomisarskiBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/NontransitiveDice/KomisarskiBound.lean) · 16 public theorems · 5 definitions · 1,335 lines

This module formalizes the exact trigonometric upper bound `komisarskiBound n = 1 - 1 / (4 * Real.cos (Real.pi / (n + 2)) ^ 2)` on the minimum cyclic pairwise winning probability of an `n`-tuple of independent discrete random variables (`3 ≤ n`), together with its special values, strict monotonicity, Niven rationality characterization, and complete proof under standard Lean axioms over arbitrary linearly ordered types:

1. **Special Values, Monotonicity, and Niven Rationality**: closed-form evaluations at `n = 1, 2, 3, 4` (`0`, `1 / 2`, `(-1 + √5) / 2`, `2 / 3`), strict monotonicity for `1 ≤ m < n`, the range `(1 / 2, 3 / 4)` for `3 ≤ n`, and the rationality classification `komisarskiBound_mem_range_ratCast_iff`: among all `3 ≤ n`, `komisarskiBound n` is rational if and only if `n = 4`.
2. **Trigonometric Chain Inequalities**: the algebraic chain inequality `exists_chain_le_komisarskiBound` showing that for any `u : Fin (r + 1) → ℝ` with values in `[0, 1]`, at least one of `1 - u 0`, `1 - (1 - u j.castSucc) * u j.succ`, and `u (Fin.last r)` is at most `komisarskiBound (r + 2)`, alongside its cyclic variant for a doubly-constrained edge.
3. **Monotone-Antitone Two-Point Pareto Reduction and the Bogdanov–Komisarski Theorem**: simultaneous two-point convex-combination domination `exists_twoPoint_pareto_le` for any monotone function `f` and antitone function `g` on a finite set, reduction of finite-support `PMF α` tuples to two-point distributions, minimal disjoint-interval / cycle-arc analysis, and extension to arbitrary `A : Fin n → PMF α` (`exists_pmfWinProb_le_komisarskiBound`, `IsBalancedPMFTuple.tupleWinProb_le_komisarskiBound`, `IsBalancedDice.diceWinProb_le_komisarskiBound`).

**Main declarations**

- `PaperLib.ProbabilityTheory.komisarskiBound`, `PaperLib.ProbabilityTheory.komisarskiBound_one`, `PaperLib.ProbabilityTheory.komisarskiBound_two`, `PaperLib.ProbabilityTheory.komisarskiBound_three`, `PaperLib.ProbabilityTheory.komisarskiBound_four`, `PaperLib.ProbabilityTheory.komisarskiBound_lt_komisarskiBound`, `PaperLib.ProbabilityTheory.komisarskiBound_le_komisarskiBound`, `PaperLib.ProbabilityTheory.half_lt_komisarskiBound`, `PaperLib.ProbabilityTheory.komisarskiBound_lt_three_quarters`, `PaperLib.ProbabilityTheory.komisarskiBound_mem_range_ratCast_iff`: closed forms, strict monotonicity, bounds, and Niven rationality classification of `komisarskiBound`.
- `PaperLib.ProbabilityTheory.exists_chain_le_komisarskiBound`, `PaperLib.ProbabilityTheory.exists_twoPoint_pareto_le`: chain algebraic inequality and monotone-antitone two-point Pareto reduction.
- `PaperLib.ProbabilityTheory.exists_pmfWinProb_le_komisarskiBound`, `PaperLib.ProbabilityTheory.IsBalancedPMFTuple.tupleWinProb_le_komisarskiBound`, `PaperLib.ProbabilityTheory.IsBalancedDice.diceWinProb_le_komisarskiBound`: the Bogdanov–Komisarski upper bound theorem for `PMF α` tuples and `UniformDie α` tuples over any `[LinearOrder α]`.

**Literature-linked results**

- *theorem, close match* — Special values, strict monotonicity, Niven rationality characterization at n = 4, two-point Pareto reduction, and the sharp trigonometric upper bound on balanced cyclic winning probabilities. (16 declarations; Trybuła 1961; Usiskin 1964; Conrey, Gabbard, Grant et al. 2016)

**Sources**: [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Trybuła 1961](https://doi.org/10.4064/am-5-4-321-332), *On the Paradox of Three Random Variables*; [Usiskin 1964](https://doi.org/10.1214/aoms/1177703585), *Max-Min Probabilities in the Voting Paradox*; [Conrey, Gabbard, Grant et al. 2016](https://doi.org/10.4169/math.mag.89.2.133), *Intransitive Dice*


### Finite Product Distributions, Chernoff Bounds, and Truncated Geometric Chains

`PaperLib.Probability.ProbabilityMassFunction.ProductChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/ProductChain.lean) · 37 public theorems · 5 definitions · 1,407 lines

This module develops finite product probability distributions on `ι → S` over `_root_.ProbabilityTheory.IsProbDist`, coordinatewise conditioning, independent disjunction and multiplicative Chernoff tail bounds (both exact Kullback–Leibler rate forms and quadratic forms) for coordinate indicator sums, and exact marginal and conditional probabilities for truncated geometric stopping-level distributions on `Fin (T + 2)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite product distributions and coordinatewise conditioning (`PaperLib.ProbabilityTheory.piWeight`, `PaperLib.ProbabilityTheory.distProb`, `PaperLib.ProbabilityTheory.distExpect`, `PaperLib.ProbabilityTheory.condCoordWeight`)**: product weights `∏ i, w i (ω i)` on `ι → S`, event probabilities, expectations, Markov's inequality, product-expectation factorization, single-coordinate independence from update-invariant events, and coordinatewise conditioning.
2. **Independent disjunction and multiplicative Chernoff bounds**: lower bound `p * #J / 2` on the union of independent events when `p * #J ≤ 1`, lower-tail rate and quadratic bounds at `(1 - δ) * μ` (including `δ = 1` and `δ = 1 / 2`), and upper-tail rate and quadratic bounds at `(1 + δ) * μ` (including `δ ∈ [0, 1]` and `τ ≥ 2 * μ`).
3. **Truncated geometric distributions and nested subset chains (`PaperLib.ProbabilityTheory.nestedChainWeight`)**: stopping-level weights on `Fin (T + 2)` with initial retention `q` and step retention `p` encoding a nested subset sequence `A₀ ⊇ A₁ ⊇ ⋯ ⊇ A_T` (`m < r.1`), together with exact tail, interval, and conditional distributions.

**Main declarations**

- `PaperLib.ProbabilityTheory.piWeight`, `PaperLib.ProbabilityTheory.piWeight_def`, `PaperLib.ProbabilityTheory.isProbDist_piWeight`
- `PaperLib.ProbabilityTheory.distProb`, `PaperLib.ProbabilityTheory.distProb_def`, `PaperLib.ProbabilityTheory.distExpect`, `PaperLib.ProbabilityTheory.distExpect_def`
- `PaperLib.ProbabilityTheory.IsProbDist.distProb_nonneg`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_le_one`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_mono`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_not`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_or_le`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_and_ge`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_ge_le_div`
- `PaperLib.ProbabilityTheory.distExpect_prod_piWeight`, `PaperLib.ProbabilityTheory.distProb_coord_piWeight`, `PaperLib.ProbabilityTheory.distProb_coord_and_inv_piWeight`
- `PaperLib.ProbabilityTheory.condCoordWeight`, `PaperLib.ProbabilityTheory.condCoordWeight_def`, `PaperLib.ProbabilityTheory.isProbDist_condCoordWeight`, `PaperLib.ProbabilityTheory.distExpect_condCoordWeight_mul`, `PaperLib.ProbabilityTheory.distProb_condCoordWeight_mul`
- `PaperLib.ProbabilityTheory.IsProbDist.le_distProb_exists_mem_of_piWeight`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_sum_le_one_sub_mul_of_piWeight_rate`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_sum_le_one_sub_mul_of_piWeight`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_sum_le_half_of_piWeight`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_one_add_mul_le_sum_of_piWeight_rate`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_one_add_mul_le_sum_of_piWeight`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_one_add_mul_le_sum_of_piWeight_div_three`, `PaperLib.ProbabilityTheory.IsProbDist.distProb_le_sum_of_piWeight`
- `PaperLib.ProbabilityTheory.nestedChainWeight`, `PaperLib.ProbabilityTheory.nestedChainWeight_def`, `PaperLib.ProbabilityTheory.nestedChainWeight_zero`, `PaperLib.ProbabilityTheory.isProbDist_nestedChainWeight`, `PaperLib.ProbabilityTheory.distProb_nestedChainWeight_gt`, `PaperLib.ProbabilityTheory.distProb_nestedChainWeight_not_gt`, `PaperLib.ProbabilityTheory.distProb_nestedChainWeight_decide`, `PaperLib.ProbabilityTheory.distProb_nestedChainWeight_gt_and_not_gt`, `PaperLib.ProbabilityTheory.distProb_nestedChainWeight_pair`, `PaperLib.ProbabilityTheory.condProb_nestedChainWeight_gt_given_decide`, `PaperLib.ProbabilityTheory.condProb_nestedChainWeight_pred_gt_given_pair`, `PaperLib.ProbabilityTheory.condProb_nestedChainWeight_not_succ_given_pair`

**Literature-linked results**

- *theorem, close match* — Proves finite product factorization, independent disjunction bounds, multiplicative Chernoff rate and quadratic tail inequalities, and exact conditional distributions on truncated geometric chains. (37 declarations; Hoeffding 1963; McDiarmid 1989)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*


### Product Type Profiles, Independent Product Distributions, and Coordinate Marginals

`PaperLib.Probability.ProbabilityMassFunction.ProductDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/ProductDistribution.lean) · 29 public theorems · 6 definitions · 327 lines

This module formalizes dependent product type profiles $\theta \in \prod_{j \in I} \Theta_j$, complementary other-coordinate profiles (`ProbabilityTheory.OtherTypes`), coordinate extension and restriction maps (`ProbabilityTheory.extendProfile`, `ProbabilityTheory.restrictOther`) realizing `Equiv.piSplitAt`, real-valued independent product distributions (`ProbabilityTheory.prodTypeDist`) and complementary marginal products (`ProbabilityTheory.otherTypeDist`), coordinate factorization and Fubini summation, product probability mass functions (`ProbabilityTheory.prodPMF`), and coordinate marginal recovery via `PMF.map` (`ProbabilityTheory.map_eval_prodPMF`).

**Main declarations**

- `ProbabilityTheory.OtherTypes`: complementary product $\prod_{j \ne i} \Theta_j$ of coordinates other than $i$.
- `ProbabilityTheory.extendProfile`, `ProbabilityTheory.restrictOther`: coordinate-splitting extension and restriction maps between $\Theta_i \times \prod_{j \ne i} \Theta_j$ and $\prod_{j \in I} \Theta_j$.
- `ProbabilityTheory.prodTypeDist`, `ProbabilityTheory.otherTypeDist`: independent product distributions on $\prod_{j \in I} \Theta_j$ and $\prod_{j \ne i} \Theta_j$.
- `ProbabilityTheory.prodTypeDist_extendProfile`, `ProbabilityTheory.prodTypeDist_eq_mul_otherTypeDist`, `ProbabilityTheory.sum_typeProfile_eq_sum_otherTypes`: coordinate factorization and Fubini summation across coordinate $i$ and complementary coordinates $j \ne i$.
- `ProbabilityTheory.isProbDist_prodTypeDist`, `ProbabilityTheory.isProbDist_otherTypeDist`: preservation of `ProbabilityTheory.IsProbDist` under finite products.
- `ProbabilityTheory.prodPMF`, `ProbabilityTheory.map_eval_prodPMF`: independent product probability mass function on $\prod_{j \in I} \Theta_j$ and recovery of its $i$-th coordinate marginal $P_i$ under projection $\theta \mapsto \theta_i$.

**Literature-linked results**

- *theorem, close match* — Proves algebraic extension-restriction identities, product factorization formulas, and expectation tower properties over finite product spaces. (29 declarations; McDiarmid 1989; Hoeffding 1963)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*


### Waterman's Algorithm R and Uniform Reservoir Sampling

`PaperLib.Probability.ProbabilityMassFunction.ReservoirSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/ReservoirSampling.lean) · 15 public theorems · 4 definitions · 722 lines

This module formalizes Waterman's one-pass reservoir sampling algorithm (Algorithm R) as an exact probability mass function on injective reservoir arrays `Fin k ↪ Fin m` and `k`-subsets of `Fin m` under standard Lean axioms. We prove exact uniformity over all `Nat.choose m k` subsets of size `k`, exact marginal inclusion probability `k / m` for every stream index, and distributional equality with the `k`-element prefix of a uniformly random permutation in `Equiv.Perm (Fin m)`.

**Main definitions**

- `PaperLib.ProbabilityTheory.reservoirUpdate`: deterministic single-step replacement rule of Algorithm R on `r : Fin k ↪ Fin t` given draw `j : Fin (t + 1)`.
- `PaperLib.ProbabilityTheory.reservoirStep`: single-step Markov transition kernel pushing `Cslib.Probability.PMF.uniformOfFintype (Fin (t + 1))` forward along `reservoirUpdate r`.
- `PaperLib.ProbabilityTheory.reservoirEmbPMF`, `PaperLib.ProbabilityTheory.reservoirSetPMF`: iterated ordered-reservoir distribution on `Fin k ↪ Fin m` and induced subset distribution on `Finset (Fin m)` for `k ≤ m`.

**Main results**

- `PaperLib.ProbabilityTheory.reservoirSetPMF_apply`: `reservoirSetPMF k m hkm` assigns mass `(Nat.choose m k : ℝ≥0∞)⁻¹` to every `k`-subset of `Fin m` and `0` to all other subsets.
- `PaperLib.ProbabilityTheory.reservoirSetPMF_toOuterMeasure_mem`, `PaperLib.ProbabilityTheory.reservoir_mem_prob`: every index `i : Fin m` belongs to the sampled reservoir with exact probability `k / m`.
- `PaperLib.ProbabilityTheory.reservoir_eq_uniform_perm_prefix`: the `k`-prefix image of `Cslib.Probability.PMF.uniformOfFintype (Equiv.Perm (Fin m))` has distribution `reservoirSetPMF k m hkm`.

**Sources**: [Vitter 1985](https://doi.org/10.1145/3147.3165), *Random sampling with a reservoir*; Knuth 1997, *The Art of Computer Programming, Vol. 1: Fundamental Algorithms*


### Simplex Grid Rounding, Pooled Mediant Interpolation, and Total Variation Discretization

`PaperLib.Probability.ProbabilityMassFunction.SimplexRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/SimplexRounding.lean) · 69 public theorems · 8 definitions · 752 lines

Flags: 1 formalization caveat

This module formalizes lower and upper mediant inequalities over linearly ordered fields, $\delta$-grid probability distributions (`ProbabilityTheory.IsGridProbDist`) on finite types, simplex grid rounding of probability distributions (`ProbabilityTheory.roundProbDist`) and probability mass functions (`ProbabilityTheory.roundPMF`) to multiples of $1 / N$ within uniform coordinate error $1 / N$, pooled $(N_1 + N_2)$-grid mediant interpolation (`ProbabilityTheory.pooledRoundProbDist`), normalized discrete total variation distance (`ProbabilityTheory.finTvDist`) bridged to `MeasureTheory.tvDist` via `TauCeti.MeasureTheory.Measure.TotalVariation.Countable`, and discretized $(1 / K)$-grid bucketing error bounds (`ProbabilityTheory.priorGridBucket`).

**Main declarations**

- `div_le_mediant`, `mediant_le_div`: lower and upper mediant inequalities over linearly ordered fields.
- `ProbabilityTheory.IsGridProbDist`, `ProbabilityTheory.roundRemainderSet`, `ProbabilityTheory.roundCounts`, `ProbabilityTheory.roundProbDist`, `ProbabilityTheory.roundPMF`, `ProbabilityTheory.pooledRoundProbDist`: $\delta$-grid probability distributions, simplex grid rounding, `PMF` rounding, and pooled $(N_1 + N_2)$-grid distributions.
- `ProbabilityTheory.sum_roundCounts`, `ProbabilityTheory.abs_roundCounts_sub_mul_le_one`, `ProbabilityTheory.isProbDist_roundProbDist`, `ProbabilityTheory.isGridProbDist_roundProbDist`, `ProbabilityTheory.abs_roundProbDist_sub_le`, `ProbabilityTheory.isGridProbDist_pooledRoundProbDist`, `ProbabilityTheory.roundProbDist_le_pooledRoundProbDist`, `ProbabilityTheory.pooledRoundProbDist_le_roundProbDist`: validity, uniform entrywise accuracy, and pooled mediant interpolation bounds.
- `ProbabilityTheory.finTvDist`, `PMF.tvDist_toMeasure_eq_two_mul_finTvDist`, `ProbabilityTheory.finTvDist_toProbDist_eq_half_tvDist`: normalized discrete total variation distance on finite spaces and its exact factor-of-$2$ bridge to `MeasureTheory.tvDist`.
- `ProbabilityTheory.priorGridBucket`, `ProbabilityTheory.finTvDist_roundProbDist_le`, `ProbabilityTheory.tvDist_toMeasure_roundPMF_le`, `ProbabilityTheory.finTvDist_le_of_priorGridBucket_eq`: discretized $(1 / K)$-grid count buckets and total variation discretization bounds.

**Literature-linked results**

- *theorem, close match* — Proves mediant inequalities and explicit O(1/N) total variation error bounds for deterministic simplex grid rounding. (69 declarations; Gibbs & Su 2002; McDiarmid 1989)

**Sources**: [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Devroye & Lugosi 2001](https://doi.org/10.1007/978-1-4613-0125-7), *Combinatorial Methods in Density Estimation*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Gibbs & Su 2002](https://doi.org/10.1111/j.1751-5823.2002.tb00178.x), *On Choosing and Bounding Probability Metrics*; [McDiarmid 1989](https://doi.org/10.1017/cbo9781107359949.008), *On the method of bounded differences*


### Subdistributions, Couplings, and Geometric Retry Laws

`PaperLib.Probability.ProbabilityMassFunction.Subdistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/Subdistribution.lean) · 72 public theorems · 7 definitions · 937 lines

This module develops conditional expectation bounds for `PMF.filter`, real-valued subdistributions (`PMF.IsSubdistribution`) of a target probability mass function on `Option α`, explicit coupling characterizations (`PMF.subdistributionCoupling`, `PMF.isSubdistribution_iff_exists_coupling`), recursive i.i.d. product distributions (`PMF.iidPMF`) on arbitrary types, geometric retry laws via the first non-`none` outcome (`PMF.firstSomeVal`, `PMF.firstSome`), and nontrivial positive and negative witnesses on `Fin 2`.

**Main declarations**

- `PMF.tsum_indicator_ne_top`, `PMF.tsum_indicator_toReal_pos`, `PMF.tsum_indicator_toReal_le_one`, `PMF.toReal_filter_apply`, `PMF.sum_filter_toReal_mul_eq`, `PMF.sum_filter_toReal_mul_le_ite`, `PMF.sum_filter_toReal_mul_le`: mass bounds, pointwise evaluation, and filtered expectation inequalities for `PMF.filter`.
- `PMF.IsSubdistribution`, `PMF.isSubdistribution_def`, `PMF.isSubdistribution_iff`, `PMF.isSubdistribution_iff_ennreal`, `PMF.IsSubdistribution.map`, `PMF.sum_some_toReal_mul_le_of_isSubdistribution`, `PMF.tsum_sub_some_eq_none`: `Option α` subdistribution predicate with failure mass at most $\gamma$, functorial pushforward preservation along arbitrary maps, expectation domination, and complement mass identities.
- `PMF.subdistributionCoupling`, `PMF.exists_coupling_of_isSubdistribution`, `PMF.isSubdistribution_iff_exists_coupling`: explicit coupling construction on `Option α × α` and equivalence between subdistributions and couplings supported on diagonal `some` pairs and `none` failures.
- `PMF.iidPMF`, `PMF.iidPMF_apply`, `PMF.map_eval_iidPMF`, `PMF.firstSomeVal`, `PMF.firstSome`, `PMF.firstSome_none`, `PMF.firstSome_some`, `PMF.toReal_firstSome_none_le`, `PMF.toReal_firstSome_some_le`, `PMF.toReal_firstSome_some_le_of_isSubdistribution`: recursive i.i.d. product `PMF` on `Fin n → α`, first-`some` retry reduction over $r$ independent trials, exact geometric failure and success mass formulas, and real-valued bounds.
- `PMF.exists_nontrivial_isSubdistribution`, `PMF.exists_nontrivial_not_isSubdistribution`, `PMF.exists_isSubdistribution_half_not_quarter`, `PMF.exists_firstSome_two_witness`: nontrivial positive and negative separation witnesses on `Fin 2` and `Option (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves exact existence of dominating couplings from subdistributions, conditional expectation bounds for PMF.filter, and geometric retry identities. (72 declarations; Gibbs & Su 2002; Norris 1997)

**Sources**: [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Gibbs & Su 2002](https://doi.org/10.1111/j.1751-5823.2002.tb00178.x), *On Choosing and Bounding Probability Metrics*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Total Variation Distance and $\ell^q$ Norms for Finite Probability Mass Functions

`PaperLib.Probability.ProbabilityMassFunction.TotalVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ProbabilityMassFunction/TotalVariation.lean) · 36 public theorems · 4 definitions · 546 lines

This module develops total variation distance (`ProbabilityTheory.pmfTvDist`) and discrete $\ell^q$, $\ell^2$, and $\ell^\infty$ norms (`ProbabilityTheory.pmfLqNorm`, `ProbabilityTheory.pmfL2Norm`, `ProbabilityTheory.pmfLInfNorm`) for probability mass functions (`PMF`) on discrete and finite types.

**Main declarations**

- `ProbabilityTheory.pmfTvDist`: total variation distance `MeasureTheory.tvDist` on the discrete measurable space `⊤` for `PMF`s, with bridges to `MeasureTheory.tvDist` and `ProbabilityTheory.probTvDist`.
- `ProbabilityTheory.pmfTvDist_eq_sum`, `ProbabilityTheory.pmfTvDist_ge_abs_sub`, `ProbabilityTheory.pmfTvDist_triangle`, `ProbabilityTheory.pmfTvDist_le_two`: finite-sum representation, single-point lower bound, triangle inequality, and `[0, 2]` range.
- `ProbabilityTheory.pmfTvDist_map_le`, `ProbabilityTheory.pmfTvDist_map_eq_of_equiv`, `ProbabilityTheory.pmfTvDist_bind_kernel_le`, `ProbabilityTheory.pmfTvDist_bind_map_le`: data-processing contraction for deterministic pushforwards, Markov kernels, and independent couplings.
- `ProbabilityTheory.pmfLqNorm`, `ProbabilityTheory.pmfL2Norm`, `ProbabilityTheory.pmfLInfNorm`: discrete $\ell^q$ ($1 \le q$), $\ell^2$, and $\ell^\infty$ norms of finite `PMF`s, with sharp upper bounds `≤ 1`, Dirac characterization for `1 < q` and `∞`, `q = 1` counterexample witness on `Fin 2`, `‖μ‖_∞ ≤ ‖μ‖_2`, and Cauchy–Schwarz lower bound `1 / #α ≤ ‖μ‖_2 ^ 2`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence with MeasureTheory.tvDist, metric axioms, Holder comparisons, and Scheffe l^1 summation formulas. (36 declarations; Gibbs & Su 2002; Boucheron, Lugosi & Massart 2013)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Tsybakov 2008](https://doi.org/10.1007/b13794), *Introduction to Nonparametric Estimation*; [Devroye & Lugosi 2001](https://doi.org/10.1007/978-1-4613-0125-7), *Combinatorial Methods in Density Estimation*; [Gibbs & Su 2002](https://doi.org/10.1111/j.1751-5823.2002.tb00178.x), *On Choosing and Bounding Probability Metrics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


