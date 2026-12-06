# Exchangeability

Area `PaperLib.Probability.Exchangeability` of DeepMind's PaperLib: 24 modules, 1,027 public theorems, 217 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticDensity` | 101 | Asymptotic Natural Density, Sub-Probability Weight Spaces, and Decreasing Rearrangements |
| `AtomOccupancy` | 27 | I.I.D. Distinct-Value Occupancy and Pitman's Bounds on the Kingman Simplex |
| `BaireWeakTopology` | 18 | Weak Baire Topology, Compactness, Giry Identification, and Baire Weak Mixtures |
| `BinaryPolya` | 67 | Binary de Finetti Theory, Hausdorff Moment Correspondence, and Pólya Urn Predictive Calculus |
| `BobkovEmpirical` | 19 | Bobkov's Empirical CDF Product Approximation for Exchangeable Vectors |
| `ChineseRestaurant` | 16 | Pitman--Yor Two-Parameter EPPF and Chinese Restaurant Process |
| `DirichletPartition` | 12 | Symmetric Dirichlet Partition Representation and Uniform Limit |
| `FiltrationInterop/PaintboxStoppingBridge` | 18 | Cross-Stack Exchangeability, Paintbox Kernel Mixtures, Covariance Bounds, and Stopping Bridges |
| `FiniteEPPF` | 63 | Finite Exchangeable Set Partitions, Multiplicity Counts, and EPPF Consistency |
| `FiniteExtendability` | 60 | Finite Exchangeable Correlation Bounds, Extendability, and Urn Laws |
| `HewittSavage` | 2 | Hewitt–Savage Representation Theorem on Compact Hausdorff Baire Spaces |
| `KingmanSimplex` | 44 | Kingman Simplex, Extreme Points, Discrete Khintchine Representation, and Atomic Weights |
| `LabeledPartition` | 111 | Labeled Set Partitions of $\mathbb{N}$, Singleton Subspaces, and Permutation Actions |
| `OrthogonalInvariance/Basic` | 51 | Orthogonal Invariance, Gaussian Scale Mixtures, and Maxwell's Product Theorem |
| `OrthogonalInvariance/SchoenbergFreedman` | 26 | Schoenberg--Freedman Scale-Mixture Representation and Finite-Dimensional Sphere Sharpness |
| `Paintbox` | 54 | Kingman's Paint-Box Partitions and Strong Law for Asymptotic Block Frequencies |
| `Partition` | 67 | Ordered Blocks, Cylinder $\sigma$-Algebra, and Exchangeable Partitions of $\mathbb{N}$ |
| `ProductKernel` | 29 | Infinite Product Markov Kernels, Regular Conditional Distributions, and Finitary Exchangeability |
| `Randomization` | 37 | Exchangeable Coordinate Vectors, Permutation Randomization, and Lebesgue Hyperplane Nullity |
| `Symmetrization` | 50 | Common-Shock Closure, Leave-One-Out Marginals, and Convex Permutation Symmetrization |
| `TensorConditionalLaw` | 63 | Corner-Tail Disintegration for Higher-Arity Exchangeable Tensors |
| `TupleArrayContext` | 75 | Standardized Indexing, Contexts, and Conditional Independence for Finite Tuple Arrays |
| `TupleArrayHoover` | 6 | Hoover's Functional Representation Theorem for Finite Injective Tuple Arrays |
| `WeightedExchangeability` | 11 | Weighted Exchangeability and Finite-Sample Covariate-Shift Coverage |

### Asymptotic Natural Density, Sub-Probability Weight Spaces, and Decreasing Rearrangements

`PaperLib.Probability.Exchangeability.AsymptoticDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/AsymptoticDensity.lean) · 101 public theorems · 14 definitions · 990 lines

Flags: 4 formalization caveats

This module develops `natInitialCount` and `natInitialDensity` for subsets of `ℕ`, the asymptotic natural density relation `HasAsymptoticDensity` and totalized density `setAsymptoticDensity`, the sub-probability weight sequence predicates `IsSubProbWeightSeq`, `IsProbWeightSeq`, `IsPosSubProbWeightSeq`, and `IsDecreasingWeightSeq` with `deficitWeight`, and the positive-support rank bijection, series conservation, idempotence, and permutation characterization for `TauCeti.decreasingRearrangement`.

**Main declarations**

- `ProbabilityTheory.natInitialCount`, `ProbabilityTheory.natInitialDensity`, `ProbabilityTheory.HasAsymptoticDensity`, `ProbabilityTheory.setAsymptoticDensity`, `ProbabilityTheory.hasAsymptoticDensity_mod`, `ProbabilityTheory.exists_not_exists_hasAsymptoticDensity`: initial counts, empirical and asymptotic natural densities, arithmetic-progression density, and lacunary dyadic non-existence.
- `ProbabilityTheory.IsSubProbWeightSeq`, `ProbabilityTheory.deficitWeight`, `ProbabilityTheory.IsProbWeightSeq`, `ProbabilityTheory.IsPosSubProbWeightSeq`, `ProbabilityTheory.IsDecreasingWeightSeq`: sub-probability weight spaces and deficit weight.
- `ProbabilityTheory.strictPredSet`, `ProbabilityTheory.posRank`, `ProbabilityTheory.posSupportEquiv`, `ProbabilityTheory.IsSubProbWeightSeq.isDecreasingWeightSeq_decreasingRearrangement`, `ProbabilityTheory.IsDecreasingWeightSeq.decreasingRearrangement_eq_self`, `ProbabilityTheory.decreasingRearrangement_eq_iff`: rank bijection, conservation laws, idempotence, and positive-support permutation characterization for `TauCeti.decreasingRearrangement`.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kingman 1978](https://doi.org/10.1112/jlms/s2-18.2.374), *The Representation of Partition Structures*; [Kingman 1982](https://doi.org/10.1016/0304-4149(82)90011-4), *The coalescent*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*


### I.I.D. Distinct-Value Occupancy and Pitman's Bounds on the Kingman Simplex

`PaperLib.Probability.Exchangeability.AtomOccupancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/AtomOccupancy.lean) · 27 public theorems · 3 definitions · 1,009 lines

Flags: 2 formalization caveats

This module defines `PaperLib.ProbabilityTheory.distinctValueCount` without `[DecidableEq α]`, proves exact i.i.d. occupancy formulas under `Measure.pi` and `Measure.infinitePi` via `PaperLib.MeasureTheory.atomWeightSeq` and `PaperLib.ProbabilityTheory.qNTwoSeq`, proves finite-truncation convergence `PaperLib.ProbabilityTheory.tendsto_qNTwoFinite`, Pitman's `3 / 4` bound at $n = 3$, and the discrete uniform Stirling-falling-factorial occupancy law.

**Main definitions**

- `PaperLib.ProbabilityTheory.distinctValueCount`: number of distinct values attained by a finite sample `Fin n → α`, defined without `[DecidableEq α]`.
- `PaperLib.ProbabilityTheory.qNTwoSeq`: exact infinite-series functional for the two-cluster occupancy probability $\mathbb{P}(K_n = 2)$ on the Kingman simplex.
- `PaperLib.ProbabilityTheory.qNTwoFinite`: finite-support truncation of the two-cluster occupancy probability functional.

**Main results**

- `PaperLib.ProbabilityTheory.distinctValueCount_eq_distinctCount`, `PaperLib.ProbabilityTheory.distinctValueCount_le`, `PaperLib.ProbabilityTheory.one_le_distinctValueCount`, `PaperLib.ProbabilityTheory.distinctValueCount_eq_one_iff`, `PaperLib.ProbabilityTheory.distinctValueCount_eq_self_iff`, `PaperLib.ProbabilityTheory.measurable_distinctValueCount`: basic properties and measurability of the distinct-value occupancy count.
- `PaperLib.ProbabilityTheory.tendsto_qNTwoFinite`, `PaperLib.ProbabilityTheory.qNTwoSeq_three`, `PaperLib.ProbabilityTheory.qNTwoSeq_three_le_three_fourths`: finite-truncation convergence and Pitman's sharp `3 / 4` bound at $n = 3$.
- `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_pi_eq_one`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_pi_eq_two`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_pi_eq_three_one`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_pi_eq_three_two`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_pi_eq_three_three`, `PaperLib.ProbabilityTheory.map_restrict_fin_infinitePi`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_infinitePi_eq`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_infinitePi_eq_two`, `PaperLib.ProbabilityTheory.measureReal_distinctValueCount_pi_uniformOn`: exact i.i.d. occupancy laws under finite and infinite product measures and discrete uniform sampling.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Gnedin, Hansen & Pitman 2007](https://doi.org/10.1214/07-ps092), *Notes on the occupancy problem with infinitely many boxes: general asymptotics and power laws*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*


### Weak Baire Topology, Compactness, Giry Identification, and Baire Weak Mixtures

`PaperLib.Probability.Exchangeability.BaireWeakTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/BaireWeakTopology.lean) · 18 public theorems · 7 definitions · 890 lines

This module develops the weak Baire topology `PaperLib.ProbabilityTheory.baireWeakTopology` and its Baire $\sigma$-algebra `PaperLib.ProbabilityTheory.baireWeakMeasurableSpace` on `@ProbabilityMeasure S (TauCeti.baire S)` for an arbitrary topological space $S$, establishes Hausdorff separation (`PaperLib.ProbabilityTheory.t2Space_baireWeakTopology`), Banach–Alaoglu compactness (`PaperLib.ProbabilityTheory.compactSpace_baireWeakTopology`), Riesz–Markov–Kakutani representation for Baire probability measures (`PaperLib.ProbabilityTheory.exists_baireProbabilityMeasure_of_positiveLinearFunctional`), uniqueness from continuous integrals (`PaperLib.ProbabilityTheory.eq_of_forall_integral_baire_eq`), product Baire coincidences (`PaperLib.ProbabilityTheory.baire_pi_eq_pi_baire_of_type`, `PaperLib.ProbabilityTheory.baire_pi_eq_pi_baire`), Giry measurability coincidence (`PaperLib.ProbabilityTheory.baire_baireWeakTopology_eq_giry`), continuity of i.i.d. product expectations (`PaperLib.ProbabilityTheory.continuous_integral_infinitePi_baire`), and finite-prefix Baire weak mixtures (`PaperLib.ProbabilityTheory.baireWeakMixture`) under standard Lean axioms.

**Main declarations**

- `PaperLib.ProbabilityTheory.baireWeakTopology`, `PaperLib.ProbabilityTheory.baireWeakTopology_def`, `PaperLib.ProbabilityTheory.continuous_integral_baireWeakTopology`, `PaperLib.ProbabilityTheory.continuous_iff_forall_integral_baireWeakTopology`: weak Baire topology and its universal property.
- `PaperLib.ProbabilityTheory.baireWeakMeasurableSpace`, `PaperLib.ProbabilityTheory.baireWeakMeasurableSpace_def`, `PaperLib.ProbabilityTheory.continuous_measurable_baire_real`: Baire $\sigma$-algebra of the weak Baire topology and Baire measurability of real continuous maps.
- `PaperLib.ProbabilityTheory.t2Space_baireWeakTopology`, `PaperLib.ProbabilityTheory.eq_of_forall_integral_baire_eq`, `PaperLib.ProbabilityTheory.exists_baireProbabilityMeasure_of_positiveLinearFunctional`, `PaperLib.ProbabilityTheory.compactSpace_baireWeakTopology`: separation, Riesz–Baire representation, and Banach–Alaoglu compactness.
- `PaperLib.ProbabilityTheory.baire_pi_eq_pi_baire_of_type`, `PaperLib.ProbabilityTheory.baire_pi_eq_pi_baire`, `PaperLib.ProbabilityTheory.baire_baireWeakTopology_eq_giry`, `PaperLib.ProbabilityTheory.continuous_integral_infinitePi_baire`: product Baire and Giry coincidences together with continuity of i.i.d. product expectations.
- `PaperLib.ProbabilityTheory.baireWeakMixture`, `PaperLib.ProbabilityTheory.baireWeakMixture_def`, `PaperLib.ProbabilityTheory.baireWeakMixture_apply`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_baireWeakMixture`, `PaperLib.ProbabilityTheory.baireWeakMixture_dirac`, `PaperLib.ProbabilityTheory.integral_baireWeakMixture`: finite-prefix i.i.d. Baire weak mixtures.

**Literature-linked results**

- *theorem, exact match* — Proves Hausdorff separation, positive-functional Riesz-Baire representation, Banach-Alaoglu compactness on compact spaces, identification of the weak-Baire σ-algebra with the Giry σ-algebra, product Baire σ-algebra commutation, and Fubini mixture integration. (18 declarations; Hewitt & Savage 1955; Knowles 1967)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Hewitt & Savage 1955](https://doi.org/10.1090/s0002-9947-1955-0076206-8), *Symmetric Measures on Cartesian Products*; [Knowles 1967](https://doi.org/10.1112/plms/s3-17.1.139), *Measures on Topological Spaces*


### Binary de Finetti Theory, Hausdorff Moment Correspondence, and Pólya Urn Predictive Calculus

`PaperLib.Probability.Exchangeability.BinaryPolya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/BinaryPolya.lean) · 67 public theorems · 8 definitions · 1,067 lines

Flags: 1 formalization caveat

Bruno de Finetti's 1931 binary representation theorem, its Hausdorff moment correspondence on `[0, 1]` (`unitInterval`), and Pólya's Beta--Bernoulli contagion urn path law:

1. Binary word statistics (`PaperLib.ProbabilityTheory.trueCount`, `PaperLib.ProbabilityTheory.canonicalSplitWord`), success-run moments `PaperLib.ProbabilityTheory.binarySuccessMoment`, the Giry readout `PaperLib.ProbabilityTheory.evalTrueUnit`, and Pólya's urn law `PaperLib.ProbabilityTheory.polyaUrnMeasure`.
2. Word-count invariance and binomial level-set masses under `TauCeti.Probability.ExchangeableAt`, iterated forward-difference identities, complete monotonicity of `binarySuccessMoment`, and the non-exchangeable deterministic witness `PaperLib.ProbabilityTheory.impulseBoolPath`.
3. The Giry Bernoulli isomorphism `PaperLib.ProbabilityTheory.coinKernelMeasurableEquiv`, the equivalence between binary exchangeability and `[0, 1]` integral representation, uniqueness of the regular representing measure (`TauCeti.hausdorffMeasure`), and agreement with `TauCeti.Probability.deFinettiMeasure`.
4. Pólya urn Euler Beta and rising-factorial cylinder formulas, pushforward identification with `TauCeti.Probability.betaBinomialMeasure`, Pólya's predictive rule and Laplace's rule of succession, positive coordinate covariance, non-independence, and almost-sure Beta limit law.

**Main declarations**

- `PaperLib.ProbabilityTheory.trueCount`, `PaperLib.ProbabilityTheory.canonicalSplitWord`, `PaperLib.ProbabilityTheory.binarySuccessMoment`, `PaperLib.ProbabilityTheory.evalTrueUnit`, `PaperLib.ProbabilityTheory.polyaUrnMeasure`
- `PaperLib.ProbabilityTheory.ExchangeableAt.prefixLaw_singleton_eq_of_trueCount_eq`, `PaperLib.ProbabilityTheory.ExchangeableAt.prefixLaw_real_setOf_trueCount_eq`, `PaperLib.ProbabilityTheory.neg_one_pow_mul_fwdDiff_iter_binarySuccessMoment`, `PaperLib.ProbabilityTheory.isCompletelyMonotoneSeq_binarySuccessMoment`, `PaperLib.ProbabilityTheory.impulseBoolPath`
- `PaperLib.ProbabilityTheory.coinKernelMeasurableEquiv`, `PaperLib.ProbabilityTheory.exchangeable_bool_iff_exists_finiteMeasure_unitInterval`, `PaperLib.ProbabilityTheory.existsUnique_regular_unitInterval_of_exchangeable`, `PaperLib.ProbabilityTheory.map_evalTrueUnit_deFinettiMeasure_eq_hausdorffMeasure`
- `PaperLib.ProbabilityTheory.polyaUrnMeasure_real_cylinder_eq_beta_div`, `PaperLib.ProbabilityTheory.polyaUrnMeasure_real_cylinder_eq_prod_div`, `PaperLib.ProbabilityTheory.map_trueCount_polyaUrnMeasure`, `PaperLib.ProbabilityTheory.polyaUrnMeasure_predictive_true`, `PaperLib.ProbabilityTheory.laplace_rule_of_succession`, `PaperLib.ProbabilityTheory.boolIndicator`, `PaperLib.ProbabilityTheory.covariance_boolIndicator_polyaUrnMeasure`, `PaperLib.ProbabilityTheory.not_iIndepFun_polyaUrnMeasure`, `PaperLib.ProbabilityTheory.exists_hasLaw_betaMeasure_tendsto_polyaUrnMeasure`

**Literature-linked results**

- *theorem, exact match* — Proves complete monotonicity of binary exchangeable success moments, unique Hausdorff mixing-measure representation on [0, 1] identified with the pushed-forward de Finetti measure, Beta-Binomial cylinder laws, Laplace rule of succession, and positive Pólya covariance. (67 declarations; Diaconis & Freedman 1980; Hewitt & Savage 1955; Schoenberg 1938)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Hewitt & Savage 1955](https://doi.org/10.1090/s0002-9947-1955-0076206-8), *Symmetric Measures on Cartesian Products*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*


### Bobkov's Empirical CDF Product Approximation for Exchangeable Vectors

`PaperLib.Probability.Exchangeability.BobkovEmpirical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/BobkovEmpirical.lean) · 19 public theorems · 1 definitions · 863 lines

Flags: 1 formalization caveat

This module develops Bobkov's finite-sample empirical CDF product approximation for finite exchangeable coordinate vectors $\xi : \Omega \to \mathrm{Fin}\,n \to \alpha$, including the underlying deterministic product-vs-falling-ratio bound, subset-constrained permutation and injection counts, empirical proportion calculus, and concrete `[Nontrivial]` separation and counterexample witnesses. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.empiricalCountProp`: empirical proportion `((Finset.univ.filter fun m : Fin n ↦ x m ∈ A).card : ℝ) / n` of coordinates of `x : Fin n → α` lying in `A : Set α` (totalized to `0` at `n = 0`).

**Main results**

- `ProbabilityTheory.abs_prod_div_sub_prod_sub_div_le`: deterministic `2 * k / n` bound between the empirical product `∏ j, (a j : ℝ) / n` and the falling-ratio product `∏ j, ((a j - j.1 : ℕ) : ℝ) / (n - j.1)` for a monotone family `a : Fin k → ℕ` bounded by `n`.
- `ProbabilityTheory.card_filter_injective_forall_mem`, `ProbabilityTheory.card_filter_perm_forall_mem`: exact descending-product counts for injective maps `Fin k → Fin n` and permutations `Equiv.Perm (Fin n)` landing in a monotone family of subsets `S : Fin k → Finset (Fin n)`.
- `ProbabilityTheory.empiricalCountProp_eq_sum_indicator`, `ProbabilityTheory.empiricalCountProp_univ_of_pos`, `ProbabilityTheory.empiricalCountProp_comp_perm`, `ProbabilityTheory.empiricalCountProp_nonneg`, `ProbabilityTheory.empiricalCountProp_le_one`, `ProbabilityTheory.empiricalCountProp_mono`, `ProbabilityTheory.measurable_empiricalCountProp`: indicator-sum formula, boundary evaluations, permutation invariance, `[0, 1]` bounds, set monotonicity, and measurability of `ProbabilityTheory.empiricalCountProp`.
- `ProbabilityTheory.IsExchangeable.abs_measureReal_forall_mem_sub_integral_prod_le`, `ProbabilityTheory.IsExchangeable.abs_measureReal_forall_le_sub_integral_prod_le`: Bobkov's `2 * k / n` empirical CDF product approximation for finite exchangeable vectors on monotone measurable set families and arbitrary cutoffs in a linearly ordered measurable space.
- `ProbabilityTheory.bobkovEmpirical_unitCube_finTwo_witness`, `ProbabilityTheory.exists_bobkovEmpirical_finTwo_strict_gap`, `ProbabilityTheory.exists_not_isExchangeable_bobkovEmpirical_violated`: concrete `[Nontrivial]` unit-cube non-vacuity witness, strict-gap witness, and non-exchangeable counterexample.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Davezies, D'Haultfœuille & Guyonvarch 2021](https://doi.org/10.1214/20-aos1981), *Empirical process results for exchangeable arrays*


### Pitman--Yor Two-Parameter EPPF and Chinese Restaurant Process

`PaperLib.Probability.Exchangeability.ChineseRestaurant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/ChineseRestaurant.lean) · 16 public theorems · 16 definitions · 1,126 lines

Flags: 4 formalization caveats

This module formalizes the two-parameter Pitman--Yor exchangeable partition probability function (EPPF) and its sequential Chinese restaurant process (CRP) construction, including parameter admissibility, one-step projective consistency, the Ionescu--Tulcea path measure, exchangeability of the induced random partition of $\mathbb{N}$, exact finite-dimensional restrictions, and normalization.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsPitmanYorParams`: admissible Pitman--Yor parameter domain ($0 \le \alpha < 1$, $\theta > -\alpha$, or $\alpha < 0$, $\theta = -m\alpha$ with $m \ge 1$).
- `PaperLib.ProbabilityTheory.pitmanYorEPPF`: reduced two-parameter Pitman--Yor EPPF on cluster-size multisets.
- `PaperLib.ProbabilityTheory.crpOccupiedTables`, `PaperLib.ProbabilityTheory.crpTableCount`, `PaperLib.ProbabilityTheory.crpNextTable`, `PaperLib.ProbabilityTheory.crpTableWeights`, `PaperLib.ProbabilityTheory.crpTablePMF`, `PaperLib.ProbabilityTheory.crpTableKernel`: sequential Chinese restaurant predictive transition weights and Markov kernel.
- `PaperLib.ProbabilityTheory.crpPathMeasure`, `PaperLib.ProbabilityTheory.chineseRestaurantMeasure`: Ionescu--Tulcea path measure and induced random partition measure on `Setoid ℕ`.

**Main results**

- `PaperLib.ProbabilityTheory.pitmanYorEPPF_nonneg`, `PaperLib.ProbabilityTheory.pitmanYorEPPF_eq_zero_of_lt`, `PaperLib.ProbabilityTheory.pitmanYorEPPF_consistency`: nonnegativity, vanishing above $m$ blocks in the negative-discount regime, and one-step projective EPPF consistency.
- `PaperLib.ProbabilityTheory.map_chineseRestaurantMeasure_eq_finPartitionMeasureOfEPPF`, `PaperLib.ProbabilityTheory.sum_setPartitionCount_mul_pitmanYorEPPF_eq_one`: exact identification of all finite restrictions with `PaperLib.ProbabilityTheory.finPartitionMeasureOfEPPF` and EPPF normalization.
- `PaperLib.ProbabilityTheory.isExchangeablePartition_chineseRestaurantMeasure`, `PaperLib.ProbabilityTheory.chineseRestaurantMeasure_card_parts_three`: exchangeability of the CRP partition law and exact $n = 3$ cluster-count probabilities.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*; [Pitman & Yor 1997](https://doi.org/10.1214/aop/1024404422), *The two-parameter Poisson-Dirichlet distribution derived from a stable subordinator*


### Symmetric Dirichlet Partition Representation and Uniform Limit

`PaperLib.Probability.Exchangeability.DirichletPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/DirichletPartition.lean) · 12 public theorems · 5 definitions · 870 lines

Flags: 1 formalization caveat

This module formalizes the symmetric Dirichlet--multinomial representation of the Pitman--Yor exchangeable partition probability function in the negative-discount regime ($\alpha < 0$, $\theta = -m\alpha$) and proves convergence to the discrete uniform partition law as $\alpha \to -\infty$.

**Main definitions**

- `PaperLib.ProbabilityTheory.categoricalMeasure`: discrete categorical probability measure on `Fin m` for a simplex weight vector.
- `PaperLib.ProbabilityTheory.symmDirichletPartitionLaw`: exchangeable partition law on `Fin n` induced by i.i.d. sampling from a symmetric $\mathrm{Dirichlet}(a, \dots, a)$ law on `Fin m`.
- `PaperLib.ProbabilityTheory.uniformPartitionLaw`: discrete uniform partition law on `Fin n` induced by $n$ i.i.d. uniform draws from `Fin m`.

**Main results**

- `PaperLib.ProbabilityTheory.isProbabilityMeasure_symmDirichletPartitionLaw`, `PaperLib.ProbabilityTheory.symmDirichletPartitionLaw_eq_finPartitionMeasureOfEPPF`: probability normalization and exact identification of the symmetric Dirichlet partition law with the negative-discount Pitman--Yor EPPF.
- `PaperLib.ProbabilityTheory.uniformPartitionLaw_singleton`, `PaperLib.ProbabilityTheory.isExchangeableFinPartition_uniformPartitionLaw`, `PaperLib.ProbabilityTheory.finPartitionEPPF_uniformPartitionLaw`: singleton mass, exchangeability, and exact EPPF of the discrete uniform partition law.
- `PaperLib.ProbabilityTheory.tendsto_pitmanYorEPPF_atBot`, `PaperLib.ProbabilityTheory.tendsto_symmDirichletPartitionLaw_real_singleton`, `PaperLib.ProbabilityTheory.tendsto_symmDirichletPartitionLaw_singleton`: convergence of the negative-discount Pitman--Yor EPPF and symmetric Dirichlet partition law to the discrete uniform partition law as $\alpha \to -\infty$.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Pitman & Yor 1997](https://doi.org/10.1214/aop/1024404422), *The two-parameter Poisson-Dirichlet distribution derived from a stable subordinator*; [Antoniak 1974](https://doi.org/10.1214/aos/1176342871), *Mixtures of Dirichlet Processes with Applications to Bayesian Nonparametric Problems*; [Ewens 1972](https://doi.org/10.1016/0040-5809(72)90035-4), *The sampling theory of selectively neutral alleles*


### Cross-Stack Exchangeability, Paintbox Kernel Mixtures, Covariance Bounds, and Stopping Bridges

`PaperLib.Probability.Exchangeability.FiltrationInterop.PaintboxStoppingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/FiltrationInterop/PaintboxStoppingBridge.lean) · 18 public theorems · 1 definitions · 1,150 lines

This module provides an interoperability layer connecting four themes across probability theory under standard Lean axioms:

1. **Conditionally i.i.d. product-kernel mixtures and cross-stack exchangeability**: bridging regular conditional distributions of infinite product Markov kernels (`ProbabilityTheory.IsRegularCondDist` with `ProbabilityTheory.Kernel.infinitePi`) and kernel-mixture path laws (`MeasureTheory.Measure.bind`) across `ProbabilityTheory.IsExchangeable`, `TauCeti.Probability.Exchangeable`, `TauCeti.Probability.FullyExchangeable`, and `TauCeti.Probability.Contractable`, together with a five-way `List.TFAE` equivalence (`isExchangeable_tfae_crossStack`).
2. **Latent block and Kingman paintbox projections of product-kernel mixtures**: proving that any coordinatewise measurable sequence admitting an infinite product regular conditional distribution induces an exchangeable random partition (`IsExchangeablePartition`) invariant under all permutations of $\mathbb{N}$ via `ProbabilityTheory.latentBlockSetoid` and `ProbabilityTheory.paintboxPartition`, and transferring almost-sure decreasing-rearrangement block frequencies (`TauCeti.decreasingRearrangement`) from conditional factor laws.
3. **Exchangeable subsampling covariance identity and correlation bounds**: working directly with Mathlib's `ProbabilityTheory.variance` (`Var[X; μ]`) and `ProbabilityTheory.covariance` (`cov[X, Y; μ]`), establishing the exact variance-of-sum identity and finite-$N$ lower bound $-\mathrm{Var}(X_0)/(N - 1) \le \mathrm{Cov}(X_0, X_1)$ for $N \ge 2$ (`exchangeable_subsampling_covariance_identity` and its observable-composition form `exchangeable_subsampling_covariance_comp_identity`), and deducing nonnegativity of covariances for infinitely extendable exchangeable sequences (`infinite_exchangeable_covariance_nonneg` and `infinite_exchangeable_covariance_comp_nonneg`).
4. **Natural and right-continuous filtration stopping-time bridges**: establishing monotonicity of stopped $\sigma$-algebras (`MeasureTheory.IsStoppingTime.measurableSpace`) along filtrations and their right-continuations (`MeasureTheory.Filtration.rightCont`), discrete-time $\mathbb{N}$ idempotence of right-continuous natural filtrations, and deterministic drift invariance (`naturalFiltration_add_deterministic_stopping_bridge`).
5. **Non-vacuity and sharpness witnesses**: a Gaussian location-mixture witness demonstrating jointly positive conditional exchangeability, paintbox partition exchangeability, and strictly positive pairwise covariance; a two-point uniform `Bool` anti-correlated witness attaining the sharp finite-$N$ bound $-1$; and a negative witness distinguishing non-exchangeable sequences by distinct marginal expectations.

**Main declarations (in `ProbabilityTheory.ExchangeabilityInterop`)**

- `IsExchangeable.contractable`, `conditionallyIID_productKernel_isExchangeable`, `isExchangeable_of_bind_infinitePi`, `isExchangeable_tfae_crossStack`
- `latentBlockSetoid_of_regularCondDist_infinitePi`, `paintbox_induces_exchangeablePartition_bridge`, `ae_decreasingRearrangement_paintboxPartition_of_regularCondDist_uniform_Ico`
- `exchangeable_subsampling_covariance_identity`, `exchangeable_subsampling_covariance_comp_identity`, `infinite_exchangeable_covariance_nonneg`, `infinite_exchangeable_covariance_comp_nonneg`
- `isStoppingTime_measurableSpace_mono_filtration`, `rightContFiltration_hitting_stopping_bridge`, `naturalFiltration_nat_rightCont`, `naturalFiltration_add_deterministic_stopping_bridge`
- `exists_conditionallyIID_productKernel_exchangeable_witness`, `exists_finite_exchangeable_strictly_neg_covariance`, `exists_not_isExchangeable_of_distinct_means`

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kingman 1978](https://doi.org/10.1112/jlms/s2-18.2.374), *The Representation of Partition Structures*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*


### Finite Exchangeable Set Partitions, Multiplicity Counts, and EPPF Consistency

`PaperLib.Probability.Exchangeability.FiniteEPPF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/FiniteEPPF.lean) · 63 public theorems · 20 definitions · 1,486 lines

Flags: 3 formalization caveats

This module develops the finite combinatorial and measure-theoretic theory of exchangeable random set partitions on `Fin n`, including projective prefix restriction, the exact partition-type multiplicity count $C(\lambda)$, the canonical exchangeable partition probability function (EPPF), one-step projective EPPF consistency, and converse measure reconstruction.

**Main definitions**

- `PaperLib.ProbabilityTheory.finpartitionUnivEquivSetoid`: bijection between set partitions of `Fin n` and `Setoid (Fin n)`.
- `PaperLib.Finpartition.restrictFinLE`, `PaperLib.Finpartition.perm`, `PaperLib.Finpartition.permEquiv`, `PaperLib.Finpartition.toNatPartition`: projective prefix restriction, permutation action, and block-size integer partition type.
- `PaperLib.Nat.Partition.insertOne`, `PaperLib.Nat.Partition.succPart`, `PaperLib.Nat.Partition.partMultiplicity`, `PaperLib.Nat.Partition.setPartitionCount`: one-step integer-partition operations and exact partition-type multiplicity $C(\lambda)$.
- `PaperLib.ProbabilityTheory.IsExchangeableFinPartition`, `PaperLib.ProbabilityTheory.finPartitionEPPF`, `PaperLib.ProbabilityTheory.finPartitionMeasureOfEPPF`: finite exchangeability, canonical EPPF, and converse measure reconstruction.

**Main results**

- `PaperLib.Nat.Partition.partMultiplicity_dvd_factorial`, `PaperLib.Nat.Partition.setPartitionCount_pos`, `PaperLib.Nat.Partition.sum_setPartitionCount`, `PaperLib.Finpartition.card_filter_toNatPartition_eq`: divisibility, positivity, Bell summation, and exact fiber counting for $C(\lambda)$.
- `PaperLib.ProbabilityTheory.measureReal_singleton_eq_finPartitionEPPF`, `PaperLib.ProbabilityTheory.sum_setPartitionCount_mul_finPartitionEPPF`, `PaperLib.ProbabilityTheory.measureReal_card_parts_eq_sum_finPartitionEPPF`: singleton, normalization, and cluster-count mass formulas.
- `PaperLib.ProbabilityTheory.eppf_consistency`: one-step projective EPPF consistency relation.
- `PaperLib.ProbabilityTheory.finPartitionEPPF_finPartitionMeasureOfEPPF`, `PaperLib.ProbabilityTheory.finPartitionMeasureOfEPPF_finPartitionEPPF`: bijection between finite exchangeable partition laws and normalized EPPFs.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*; [Kingman 1978](https://doi.org/10.1112/jlms/s2-18.2.374), *The Representation of Partition Structures*


### Finite Exchangeable Correlation Bounds, Extendability, and Urn Laws

`PaperLib.Probability.Exchangeability.FiniteExtendability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/FiniteExtendability.lean) · 60 public theorems · 7 definitions · 1,073 lines

Flags: 1 formalization caveat

This module develops finite permutation symmetry and finite-horizon $N$-extendability for tuple laws, establishes the sharp negative-correlation inequality and zero-variance sum rigidity for finite $n$-exchangeable real-valued processes, derives the correlation obstruction to $N$-extendability together with covariance nonnegativity for infinitely extendable and contractable processes and the conditional-mean variance formula for conditionally independent and identically distributed processes, and proves strict separation of the finite extendability and exchangeability hierarchies at every horizon $N \ge 2$ via single-ball urn laws:

1. **Symmetric tuple laws, $N$-extendability, and single-ball urn models**: `PaperLib.ProbabilityTheory.IsSymmetricTupleLaw`, `PaperLib.ProbabilityTheory.IsExtendableTupleLaw`, `PaperLib.ProbabilityTheory.singleBallUrnVec`, `PaperLib.ProbabilityTheory.singleBallUrnLaw`, `PaperLib.ProbabilityTheory.singleBallUrnMarginal`, `PaperLib.ProbabilityTheory.singleBallUrnProcess`, with closure properties, injective coordinate restriction, downward monotonicity, and prefix-law bridges to `TauCeti.Probability.ExchangeableAt` and `TauCeti.Probability.Exchangeable`.
2. **Finite exchangeable covariance identity, sharp bounds, and zero-sum rigidity**: finite-horizon moment uniformity, exact prefix-sum variance `n * Var[X 0; μ] + n * (n - 1) * cov[X 0, X 1; μ]`, sharp two-sided correlation bounds `-(Var[X 0; μ] / (n - 1)) ≤ cov[X 0, X 1; μ] ≤ Var[X 0; μ]`, and the three-way `List.TFAE` characterizing saturation of the lower bound by zero sum variance and almost-sure constancy.
3. **Extendability correlation obstruction, infinite covariance positivity, and total covariance**: the $N$-extendability lower bound `-(Var[X 0; μ] / (N - 1)) ≤ cov[X 0, X 1; μ]`, asymptotic and contractable/exchangeable covariance nonnegativity, and the conditional-mean identity `cov[X i, X j; μ] = Var[condDirectingMean ν; μ]` for conditionally i.i.d. sequences.
4. **Strict separation of the finite extendability and exchangeability hierarchies**: exact moments of `PaperLib.ProbabilityTheory.singleBallUrnLaw`, non-$(N + 1)$-extendability of every $m$-marginal ($2 \le m \le N$), and process-level separation of $N$-exchangeability from $(N + 1)$-exchangeability, contractability, and infinite exchangeability.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsSymmetricTupleLaw`, `PaperLib.ProbabilityTheory.IsExtendableTupleLaw`
- `PaperLib.ProbabilityTheory.singleBallUrnVec`, `PaperLib.ProbabilityTheory.singleBallUrnLaw`, `PaperLib.ProbabilityTheory.singleBallUrnMarginal`, `PaperLib.ProbabilityTheory.singleBallUrnProcess`
- `PaperLib.ProbabilityTheory.ExchangeableAt.variance_sum_range`, `PaperLib.ProbabilityTheory.ExchangeableAt.neg_variance_div_sub_one_le_covariance`, `PaperLib.ProbabilityTheory.ExchangeableAt.covariance_le_variance`, `PaperLib.ProbabilityTheory.ExchangeableAt.zero_variance_sum_tfae`
- `PaperLib.ProbabilityTheory.neg_variance_div_sub_one_le_covariance_of_isExtendableTupleLaw`, `PaperLib.ProbabilityTheory.covariance_nonneg_of_frequently_isExtendableTupleLaw`
- `PaperLib.ProbabilityTheory.Contractable.covariance_nonneg_of_ne`, `PaperLib.ProbabilityTheory.Exchangeable.covariance_nonneg_of_ne`
- `PaperLib.ProbabilityTheory.condDirectingMean`, `PaperLib.ProbabilityTheory.ConditionallyIIDWith.memLp_condDirectingMean`, `PaperLib.ProbabilityTheory.ConditionallyIIDWith.integral_condDirectingMean`, `PaperLib.ProbabilityTheory.ConditionallyIIDWith.covariance_eq_variance_condDirectingMean`
- `PaperLib.ProbabilityTheory.variance_coord_singleBallUrnLaw`, `PaperLib.ProbabilityTheory.covariance_coord_singleBallUrnLaw_of_ne`, `PaperLib.ProbabilityTheory.not_isExtendableTupleLaw_singleBallUrnMarginal_succ`, `PaperLib.ProbabilityTheory.not_exchangeableAt_singleBallUrnProcess_succ`

**Literature-linked results**

- *theorem, exact match* — Proves the sharp -Var/(n - 1) negative-correlation bound and zero-sum-variance rigidity for n-exchangeable tuples, covariance nonnegativity for infinitely extendable and contractable processes, and strict separation of N-extendability at every finite horizon via single-ball urns. (60 declarations; Diaconis & Freedman 1980)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*


### Hewitt–Savage Representation Theorem on Compact Hausdorff Baire Spaces

`PaperLib.Probability.Exchangeability.HewittSavage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/HewittSavage.lean) · 2 public theorems · 11 definitions · 947 lines

This module proves the Hewitt–Savage (1955) representation theorem for exchangeable sequences valued in arbitrary compact Hausdorff spaces under standard Lean axioms, building on the weak Baire topology (`PaperLib.ProbabilityTheory.baireWeakTopology`), its Baire $\sigma$-algebra (`PaperLib.ProbabilityTheory.baireWeakMeasurableSpace`), and finite-prefix Baire weak mixtures (`PaperLib.ProbabilityTheory.baireWeakMixture`) from `PaperLib.Probability.Exchangeability.BaireWeakTopology`.

**Main declarations**

- `PaperLib.ProbabilityTheory.existsUnique_baireWeak_mixingMeasure_of_exchangeable`: existence and uniqueness of the mixing probability measure on `(@ProbabilityMeasure S (TauCeti.baire S), baireWeakMeasurableSpace S)` for any exchangeable Baire-measurable sequence in a compact Hausdorff space $S$.
- `PaperLib.ProbabilityTheory.baireWeak_mixingMeasure_infinitePi`: the i.i.d. coordinate process on $Q^{\otimes \mathbb{N}}$ is exchangeable with unique Baire weak mixing measure $\delta_Q$.

**Literature-linked results**

- *theorem, exact match* — Proves the Hewitt-Savage representation theorem establishing existence and uniqueness of a Baire-weak mixing probability measure representing any exchangeable sequence on a compact Hausdorff Baire space, with Dirac recovery for i.i.d. product laws. (2 declarations; Hewitt & Savage 1955)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Hewitt & Savage 1955](https://doi.org/10.1090/s0002-9947-1955-0076206-8), *Symmetric Measures on Cartesian Products*


### Kingman Simplex, Extreme Points, Discrete Khintchine Representation, and Atomic Weights

`PaperLib.Probability.Exchangeability.KingmanSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/KingmanSimplex.lean) · 44 public theorems · 4 definitions · 841 lines

Flags: 1 formalization caveat

This module develops the infinite-dimensional Kingman simplex `PaperLib.ProbabilityTheory.kingmanSimplex` and discrete uniform weight sequences `PaperLib.ProbabilityTheory.uniformWeightSeq`, proves the Dharmadhikari--Joag-Dev extreme-point characterization and discrete Khintchine unimodal representation with uniqueness of mixing coefficients, and constructs the countable atomic support `PaperLib.MeasureTheory.measureAtoms` and ranked atomic weight sequence `PaperLib.MeasureTheory.atomWeightSeq` for a finite measure.

**Main definitions**

- `PaperLib.ProbabilityTheory.uniformWeightSeq`: discrete uniform weight sequence on `m` points (`0` at `m = 0`).
- `PaperLib.ProbabilityTheory.kingmanSimplex`: the Kingman simplex of ranked sub-probability weight sequences.
- `PaperLib.MeasureTheory.measureAtoms`: countable atomic support `{x | 0 < ν {x}}` of a measure.
- `PaperLib.MeasureTheory.atomWeightSeq`: ranked atomic weight sequence of a measure, obtained as the decreasing rearrangement of its positive singleton masses.

**Main results**

- `PaperLib.ProbabilityTheory.convex_kingmanSimplex`, `PaperLib.ProbabilityTheory.summable_pow_of_mem_kingmanSimplex`: convexity and $p$-th power summability on the Kingman simplex.
- `PaperLib.ProbabilityTheory.extremePoints_kingmanSimplex`, `PaperLib.ProbabilityTheory.extremePoints_kingmanSimplex_eq_range`: extreme-point characterization of the Kingman simplex.
- `PaperLib.ProbabilityTheory.hasSum_khintchine_kingmanSimplex`, `PaperLib.ProbabilityTheory.khintchine_apply`, `PaperLib.ProbabilityTheory.deficitWeight_add_tsum_khintchineCoeff`, `PaperLib.ProbabilityTheory.eq_khintchineCoeff_of_hasSum`, `PaperLib.ProbabilityTheory.eq_deficitWeight_of_hasSum`: discrete Khintchine representation and uniqueness of mixing weights.
- `PaperLib.MeasureTheory.countable_measureAtoms`, `PaperLib.MeasureTheory.hasSum_measureAtoms_measureReal`, `PaperLib.MeasureTheory.exists_equiv_measureAtoms_atomWeightSeq`, `PaperLib.MeasureTheory.hasSum_atomWeightSeq`, `PaperLib.MeasureTheory.atomWeightSeq_mem_kingmanSimplex`, `PaperLib.MeasureTheory.deficitWeight_atomWeightSeq`, `PaperLib.MeasureTheory.atomWeightSeq_uniformOn_fin`: atomic support, ranked atomic weights, and conservation laws.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kingman 1978](https://doi.org/10.1112/jlms/s2-18.2.374), *The Representation of Partition Structures*; [Keilson & Gerber 1971](https://doi.org/10.1080/01621459.1971.10482273), *Some Results for Discrete Unimodality*


### Labeled Set Partitions of $\mathbb{N}$, Singleton Subspaces, and Permutation Actions

`PaperLib.Probability.Exchangeability.LabeledPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/LabeledPartition.lean) · 111 public theorems · 30 definitions · 1,258 lines

Flags: 1 formalization caveat

This module develops labeled set partitions of $\mathbb{N}$ (`LabeledPartition E`) and finite prefixes `Fin n` (`FinLabeledPartition n E`) with block-constant labels in `E`, projective restrictions, finite refinement, canonical least-element enumerations of $k$-labeled blocks, infinite and finite singleton subspaces (`SingletonInfLabeledPartition E`, `FinSingletonLabeledPartition n E`), the cylinder $\sigma$-algebra and `StandardBorelSpace` structures, and measurable left permutation actions of `Equiv.Perm ℕ` and `Equiv.Perm (Fin n)`.

**Main declarations**

- `ProbabilityTheory.LabeledPartition`, `ProbabilityTheory.FinLabeledPartition`: labeled set partitions of $\mathbb{N}$ and `Fin n`, `Fintype`, `Countable`, and discrete measurable structure.
- `ProbabilityTheory.LabeledPartition.restrict`, `ProbabilityTheory.FinLabeledPartition.restrictLe`, `ProbabilityTheory.LabeledPartition.ext_of_forall_restrict`: projective restrictions and extensionality.
- `ProbabilityTheory.FinLabeledPartition.Refines`, `ProbabilityTheory.LabeledPartition.labelSet`, `ProbabilityTheory.LabeledPartition.IsLabelBlockLeader`, `ProbabilityTheory.LabeledPartition.labelLeaderRank`, `ProbabilityTheory.LabeledPartition.labelBlock`, `ProbabilityTheory.FinLabeledPartition.IsBlockLeader`, `ProbabilityTheory.FinLabeledPartition.labelLeaders`, `ProbabilityTheory.FinLabeledPartition.labelBlockCount`, `ProbabilityTheory.FinLabeledPartition.labelBlock`: refinement and $k$-block enumerations.
- `ProbabilityTheory.LabeledPartition.IsSingletonInf`, `ProbabilityTheory.SingletonInfLabeledPartition`, `ProbabilityTheory.FinLabeledPartition.IsSingleton`, `ProbabilityTheory.FinSingletonLabeledPartition`, `ProbabilityTheory.finSingletonEquivFun`, `ProbabilityTheory.SingletonInfLabeledPartition.labelCount`, `ProbabilityTheory.SingletonInfLabeledPartition.nthLabelPos`: singleton subspaces, prefix label counts, and label-position enumerations.
- `ProbabilityTheory.instMeasurableSpaceLabeledPartition`, `ProbabilityTheory.labeledPartitionCylinders`, `ProbabilityTheory.singletonInfCylinders`, `ProbabilityTheory.instStandardBorelSpaceLabeledPartition`, `ProbabilityTheory.instStandardBorelSpaceSingletonInfLabeledPartition`: cylinder $\sigma$-algebras, generating $\pi$-systems, and standard Borel structures.
- `ProbabilityTheory.LabeledPartition.perm`, `ProbabilityTheory.FinLabeledPartition.perm`, `ProbabilityTheory.SingletonInfLabeledPartition.perm`, `Equiv.Perm.restrictFin`, `ProbabilityTheory.LabeledPartition.restrict_smul_of_support_subset`, `ProbabilityTheory.measurable_smul_labeledPartition`, `ProbabilityTheory.measurable_smul_singletonInf`, `ProbabilityTheory.exists_finitary_perm_restrict_eq`: measurable left permutation actions and finitary prefix transitivity.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*; [Kingman 1982](https://doi.org/10.1016/0304-4149(82)90011-4), *The coalescent*


### Orthogonal Invariance, Gaussian Scale Mixtures, and Maxwell's Product Theorem

`PaperLib.Probability.Exchangeability.OrthogonalInvariance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/OrthogonalInvariance/Basic.lean) · 51 public theorems · 9 definitions · 743 lines

Flags: 1 formalization caveat

Euclidean orthogonal actions on coordinate tuples, orthogonal invariance for finite tuple laws, path laws, and discrete-time processes, the centered Gaussian kernel and scale-mixture constructions, and Maxwell's two-dimensional rotational characterization of centered real Gaussian laws.

**Main declarations**

- `PaperLib.ProbabilityTheory.euclideanTupleAct`, `PaperLib.ProbabilityTheory.IsOrthogonallyInvariantTupleLaw`, `PaperLib.ProbabilityTheory.IsOrthogonallyInvariantLaw`, `PaperLib.ProbabilityTheory.IsOrthogonallyInvariantProcess`, `PaperLib.ProbabilityTheory.not_isOrthogonallyInvariantTupleLaw_dirac_const`, `PaperLib.ProbabilityTheory.not_isOrthogonallyInvariantLaw_dirac_const`, `PaperLib.ProbabilityTheory.isOrthogonallyInvariantProcess_const_zero`, `PaperLib.ProbabilityTheory.not_isOrthogonallyInvariantProcess_const`: Euclidean orthogonal tuple action, orthogonal invariance for finite tuple laws, path laws, and discrete-time processes, and separation witnesses.
- `PaperLib.ProbabilityTheory.centeredGaussianKernel`, `PaperLib.ProbabilityTheory.gaussianScaleReadout`, `PaperLib.ProbabilityTheory.gaussianScaleMixture`, `PaperLib.ProbabilityTheory.finiteGaussianScaleMixture`: centered Gaussian kernel `v ↦ N(0, v)`, Giry-measurable variance readout, and infinite / finite centered Gaussian scale mixtures.
- `PaperLib.ProbabilityTheory.eq_gaussianReal_of_forall_map_rotation_prod_eq`, `PaperLib.ProbabilityTheory.maxwell_rotation_prod_tfae`, `PaperLib.ProbabilityTheory.forall_map_rotation_prod_eq_iff_exists_gaussianReal`, `PaperLib.ProbabilityTheory.forall_map_rotation_prod_eq_iff_existsUnique_gaussianReal`: Maxwell's rotational characterization of centered real Gaussian probability measures.

**Literature-linked results**

- *theorem, exact match* — Establishes exchangeability and sign-symmetry of orthogonally invariant laws, injectivity of the centered Gaussian kernel via characteristic-function readout, Gaussian scale-mixture disintegration, and Maxwell two-dimensional rotational characterization of centered Gaussian laws. (51 declarations; Schoenberg 1938; Freedman 1962; Freedman 1963)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Freedman 1962](https://doi.org/10.1214/aoms/1177704460), *Invariants Under Mixing which Generalize de Finetti's Theorem*; [Freedman 1963](https://doi.org/10.1214/aoms/1177703856), *Invariants Under Mixing Which Generalize de Finetti's Theorem: Continuous Time Parameter*


### Schoenberg--Freedman Scale-Mixture Representation and Finite-Dimensional Sphere Sharpness

`PaperLib.Probability.Exchangeability.OrthogonalInvariance.SchoenbergFreedman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/OrthogonalInvariance/SchoenbergFreedman.lean) · 26 public theorems · 4 definitions · 719 lines

Building on the Euclidean orthogonal actions, centered Gaussian scale mixtures, and Maxwell's rotational characterization in `PaperLib.Probability.Exchangeability.OrthogonalInvariance.Basic`, this module proves the Schoenberg--Freedman representation and bijection on $\mathbb{R}^{\mathbb{N}}$, the leptokurtic fourth-moment inequality and Rademacher separation witness, and finite-dimensional sharpness via uniform surface measures on Euclidean unit spheres.

**Main declarations**

- `PaperLib.ProbabilityTheory.isOrthogonallyInvariantTupleLaw_pi_gaussianReal`, `PaperLib.ProbabilityTheory.isOrthogonallyInvariantTupleLaw_finiteGaussianScaleMixture`, `PaperLib.ProbabilityTheory.isOrthogonallyInvariantLaw_gaussianScaleMixture`, `PaperLib.ProbabilityTheory.gaussianScaleMixture_injective`: orthogonal invariance and injectivity of centered Gaussian scale mixtures.
- `PaperLib.ProbabilityTheory.isOrthogonallyInvariantLaw_iff_existsUnique_gaussianScaleMixture`, `PaperLib.ProbabilityTheory.isOrthogonallyInvariantLaw_iff_exists_gaussianScaleMixture`, `PaperLib.ProbabilityTheory.gaussianScaleMixtureEquiv`, `PaperLib.ProbabilityTheory.isOrthogonallyInvariantProcess_iff_existsUnique_gaussianScaleMixture`: Schoenberg--Freedman representation and bundled bijection with `ProbabilityMeasure ℝ≥0`.
- `PaperLib.ProbabilityTheory.IsOrthogonallyInvariantLaw` and `PaperLib.ProbabilityTheory.IsOrthogonallyInvariantProcess` fourth-moment bounds (`three_mul_sq_integral_sq_le_integral_pow_four`), `PaperLib.ProbabilityTheory.rademacherProductLaw`, `PaperLib.ProbabilityTheory.not_isOrthogonallyInvariantLaw_rademacherProductLaw`: leptokurtic fourth-moment bound `3 * (𝔼[X_0^2])^2 ≤ 𝔼[X_0^4]` and symmetric Rademacher product separation witness.
- `PaperLib.ProbabilityTheory.uniformSphereTupleLaw`, `PaperLib.ProbabilityTheory.isOrthogonallyInvariantTupleLaw_uniformSphereTupleLaw`, `PaperLib.ProbabilityTheory.uniformSphereTupleLaw_unitSphere`, `PaperLib.ProbabilityTheory.finiteGaussianScaleMixture_unitSphere`, `PaperLib.ProbabilityTheory.uniformSphereTupleLaw_ne_finiteGaussianScaleMixture`, `PaperLib.ProbabilityTheory.not_exists_isOrthogonallyInvariantLaw_map_prefix_eq`: finite-dimensional sharpness on Euclidean unit spheres `S^{d-1}` (`d ≥ 1`).

**Literature-linked results**

- *theorem, exact match* — Proves Schoenberg-Freedman existence and uniqueness of centered Gaussian scale-mixture representations for orthogonally invariant laws on ℝ^ℕ, the leptokurtic fourth-moment inequality separating Rademacher products, and non-extendability of finite-dimensional uniform sphere laws. (26 declarations; Schoenberg 1938; Freedman 1962)

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Freedman 1962](https://doi.org/10.1214/aoms/1177704460), *Invariants Under Mixing which Generalize de Finetti's Theorem*


### Kingman's Paint-Box Partitions and Strong Law for Asymptotic Block Frequencies

`PaperLib.Probability.Exchangeability.Paintbox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/Paintbox.lean) · 54 public theorems · 7 definitions · 756 lines

Flags: 2 formalization caveats

This module develops Kingman's paint-box intervals and random partitions constructed from sub-probability weight sequences $p \in \mathcal{A}$, establishes Etemadi's strong law of large numbers for latent vertex sets, dust complements, and tail unions, and proves the deterministic and almost-sure decreasing rearrangement theorems identifying the ordered block asymptotic densities of latent block and paint-box partitions with `TauCeti.decreasingRearrangement` $p$.

**Main declarations**

- `ProbabilityTheory.paintboxCumSum`, `ProbabilityTheory.paintboxInterval`, `ProbabilityTheory.paintboxSetoid`, `ProbabilityTheory.paintboxPartition`: cumulative endpoints $s_n(p) = \sum_{k=0}^{n-1} p_k$, half-open intervals $I_i(p) = [s_i(p), s_{i+1}(p))$, and Kingman's paint-box partitions $\Pi_p(u)$ and $\Pi_{p, U}(\omega)$.
- `ProbabilityTheory.isExchangeablePartition_paintboxPartition`, `ProbabilityTheory.IsExchangeable.isExchangeablePartition_paintboxPartition`, `ProbabilityTheory.isExchangeablePartition_paintboxPartition_infinitePi`: exchangeability of Kingman's paint-box partitions driven by finitarily invariant, exchangeable, and i.i.d. infinite product sequences.
- `ProbabilityTheory.latentVertexSet`, `ProbabilityTheory.ae_hasAsymptoticDensity_latentVertexSet`, `ProbabilityTheory.ae_forall_hasAsymptoticDensity_latentVertexSet`, `ProbabilityTheory.ae_hasAsymptoticDensity_latentVertexSet_compl_iUnion`, `ProbabilityTheory.ae_forall_hasAsymptoticDensity_biUnion_latentVertexSet_gt_tsum`: strong law of large numbers for latent vertex sets $V_S(X, \omega)$, dust complements, and tail unions.
- `ProbabilityTheory.blockAsymptoticDensity`, `ProbabilityTheory.latentBlockLeaderIndex`, `ProbabilityTheory.isSubProbWeightSeq_blockAsymptoticDensity`, `ProbabilityTheory.hasAsymptoticDensity_orderedBlock_latentBlockSetoid`, `ProbabilityTheory.decreasingRearrangement_blockAsymptoticDensity_latentBlockSetoid`: sub-probability weight property and decreasing rearrangement identity for ordered block asymptotic densities.
- `ProbabilityTheory.ae_decreasingRearrangement_blockAsymptoticDensity_latentBlockSetoid`, `ProbabilityTheory.ae_decreasingRearrangement_blockAsymptoticDensity_paintboxPartition`, `ProbabilityTheory.ae_decreasingRearrangement_paintboxPartition_eq_self`, `ProbabilityTheory.ae_decreasingRearrangement_paintboxPartition_of_uniform_Ico`: almost-sure identification of rearranged ordered block asymptotic densities with $p^\downarrow$ and (for $p \in \mathcal{A}^\downarrow$) with $p$.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kingman 1978](https://doi.org/10.1112/jlms/s2-18.2.374), *The Representation of Partition Structures*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*; [Etemadi 1981](https://doi.org/10.1007/bf01013465), *An elementary proof of the strong law of large numbers*


### Ordered Blocks, Cylinder $\sigma$-Algebra, and Exchangeable Partitions of $\mathbb{N}$

`PaperLib.Probability.Exchangeability.Partition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/Partition.lean) · 67 public theorems · 10 definitions · 803 lines

Flags: 1 formalization caveat

This module develops the canonical enumeration of blocks of a partition of $\mathbb{N}$ (`Setoid ℕ`) in increasing order of their least elements, equips `Setoid ℕ` with its cylinder $\sigma$-algebra generated by coincidence events, formalizes finitely supported and full permutation invariance of random partitions on `Setoid ℕ`, and constructs latent block partitions induced by countable subset families and exchangeable or i.i.d. sample sequences.

**Main declarations**

- `ProbabilityTheory.partBlock`, `ProbabilityTheory.blockMin`, `ProbabilityTheory.IsBlockLeader`, `ProbabilityTheory.leaderRank`, `ProbabilityTheory.IsBlockIndex`, `ProbabilityTheory.orderedBlock`: blocks $[n]_\pi$, least elements $\ell_\pi(n)$, block leaders, leader ranks $r_\pi(n)$, active block indices, and ordered blocks $B_k(\pi)$ of a partition $\pi : \mathrm{Setoid}\,\mathbb{N}$.
- `ProbabilityTheory.instMeasurableSpaceSetoidNat`, `ProbabilityTheory.permSetoid`, `ProbabilityTheory.IsExchangeablePartition`: cylinder $\sigma$-algebra on `Setoid ℕ`, pullback action of `Equiv.Perm ℕ`, and exchangeability of random partitions under `Equiv.Perm.finitary ℕ`.
- `ProbabilityTheory.isExchangeablePartition_iff_forall_perm`: equivalence between finitary permutation invariance (`Equiv.Perm.finitary ℕ`) and full permutation invariance (`Equiv.Perm ℕ`) for measurable random partitions on a finite measure space.
- `ProbabilityTheory.LatentBlockRel`, `ProbabilityTheory.latentBlockSetoid`: equivalence relation and partition of $\mathbb{N}$ induced by a subset family $S : \mathbb{N} \to \mathrm{Set}\,\mathcal{S}$ and a sample sequence $x : \mathbb{N} \to \mathcal{S}$.
- `ProbabilityTheory.isExchangeablePartition_latentBlockSetoid`, `ProbabilityTheory.isExchangeablePartition_latentBlockSetoid_of_fullyExchangeable`, `ProbabilityTheory.isExchangeablePartition_latentBlockSetoid_of_exchangeable`, `ProbabilityTheory.isExchangeablePartition_latentBlockSetoid_infinitePi`: exchangeability of latent block partitions driven by finitarily invariant, fully exchangeable, finitely exchangeable, and infinite product processes.

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kingman 1982](https://doi.org/10.1016/0304-4149(82)90011-4), *The coalescent*; [Pitman 1995](https://doi.org/10.1007/bf01213386), *Exchangeable and partially exchangeable random partitions*


### Infinite Product Markov Kernels, Regular Conditional Distributions, and Finitary Exchangeability

`PaperLib.Probability.Exchangeability.ProductKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/ProductKernel.lean) · 29 public theorems · 4 definitions · 586 lines

This module develops almost everywhere Markov kernels, the infinite product Markov kernel `ProbabilityTheory.Kernel.infinitePi`, and regular conditional distributions given a sub-$\sigma$-algebra (`ProbabilityTheory.IsRegularCondDist`), establishes finitary permutation and square-cylinder characterizations of sequence exchangeability bundled as a four-way `List.TFAE` equivalence, and proves two-way bridges between `ProbabilityTheory.Kernel.infinitePi`, `ProbabilityTheory.IsRegularCondDist`, and `TauCeti.Probability.MixedIID`.

**Main declarations**

- `ProbabilityTheory.IsAEMarkovKernel`, `ProbabilityTheory.IsMarkovKernel.isAEMarkovKernel`: families of probability measures whose set evaluations are almost everywhere measurable.
- `ProbabilityTheory.measurable_infinitePi_of_measurable_coe`, `ProbabilityTheory.Kernel.infinitePi`, `ProbabilityTheory.Kernel.isMarkovKernel_infinitePi`: measurability of infinite product measures in the factor law and the induced infinite product Markov kernel $\kappa^{\otimes \iota}$.
- `ProbabilityTheory.IsRegularCondDist`, `ProbabilityTheory.IsRegularCondDist.isAEMarkovKernel`, `ProbabilityTheory.isRegularCondDist_condDistrib`: regular conditional distributions of a random variable given a sub-$\sigma$-algebra and their existence on nonempty standard Borel spaces.
- `ProbabilityTheory.exists_mem_finitary_extending_injection`, `ProbabilityTheory.isExchangeable_iff_forall_mem_finitary`, `ProbabilityTheory.isExchangeable_iff_squareCylinders_eq`, `ProbabilityTheory.isExchangeable_iff_forall_perm_fin`, `ProbabilityTheory.isExchangeable_tfae`: finitary extension of finite injections into $\mathbb{N}$ and four equivalent characterizations of `ProbabilityTheory.IsExchangeable` for coordinatewise measurable sequences.
- `ProbabilityTheory.mixedIID_of_map_eq_bind_infinitePi`, `ProbabilityTheory.mixedIID_iff_exists_isMarkovKernel_bind_infinitePi`, `ProbabilityTheory.mixedIID_iff_exists_isMarkovKernel_lintegral_infinitePi`, `ProbabilityTheory.isExchangeable_of_mixedIID`, `ProbabilityTheory.IsRegularCondDist.mixedIID_of_infinitePi`, `ProbabilityTheory.IsRegularCondDist.isExchangeable_of_infinitePi`: characterizations of `TauCeti.Probability.MixedIID` via infinite-product Markov-kernel compositions and regular conditional distributions, together with Gaussian shift positive and negative witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*


### Exchangeable Coordinate Vectors, Permutation Randomization, and Lebesgue Hyperplane Nullity

`PaperLib.Probability.Exchangeability.Randomization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/Randomization.lean) · 37 public theorems · 2 definitions · 694 lines

This module develops distributional symmetry of bundled random coordinate families $\xi : \Omega \to \iota \to \alpha$ under coordinate permutations $\mathrm{Perm}(\iota)$, bridges coordinate-vector exchangeability with sequence and finite-block family exchangeability in `TauCeti.Probability`, establishes Fubini-type permutation randomization identities and supremum bounds, and proves Lebesgue hyperplane nullity and almost-sure non-degeneracy of absolutely continuous random vectors on $\mathbb{R}^\iota$ together with the uniform unit-cube law.

**Main declarations**

- `ProbabilityTheory.IsExchangeable`: invariance of the pushforward law of a random coordinate family $\xi : \Omega \to \iota \to \alpha$ under all permutations $\sigma \in \mathrm{Perm}(\iota)$.
- `ProbabilityTheory.isExchangeable_iff_fullyExchangeable`, `ProbabilityTheory.isExchangeable_iff_exchangeable`, `ProbabilityTheory.IsExchangeable.exchangeableFamily`, `ProbabilityTheory.isExchangeable_iff_exchangeableFamily`: two-way bridges between bundled coordinate-vector exchangeability and `TauCeti.Probability.FullyExchangeable`, `TauCeti.Probability.Exchangeable`, and `TauCeti.Probability.ExchangeableFamily`.
- `ProbabilityTheory.IsExchangeable.comp_embedding`, `ProbabilityTheory.IsExchangeable.of_iIndepFun_of_identDistrib`: closure of exchangeability under injective coordinate embeddings and countable mutually independent identically distributed coordinate families.
- `ProbabilityTheory.IsExchangeable.measureReal_eq_integral_measureReal_perm`, `ProbabilityTheory.IsExchangeable.measureReal_le_sSup_measureReal_perm`, `ProbabilityTheory.IsExchangeable.measureReal_le_iSup_measureReal_perm`: Fubini-type permutation randomization identity and deterministic supremum bounds.
- `MeasureTheory.volume_hyperplane_eq_zero`, `ProbabilityTheory.ae_sum_mul_ne_zero_of_map_absolutelyContinuous`, `ProbabilityTheory.ae_injective_of_map_absolutelyContinuous`: Lebesgue nullity of proper linear hyperplanes in $\mathbb{R}^\iota$ and almost-sure linear non-vanishing and coordinate injectivity under Lebesgue absolute continuity.
- `ProbabilityTheory.unitCubeMeasure`, `ProbabilityTheory.exists_isExchangeable`, `ProbabilityTheory.exists_not_isExchangeable`: uniform unit-cube probability measure on $[0, 1]^\iota$ and nontrivial positive and negative witnesses for `ProbabilityTheory.IsExchangeable`.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Kallenberg 1992](https://doi.org/10.1007/bf01058727), *Symmetries on random arrays and set-indexed processes*


### Common-Shock Closure, Leave-One-Out Marginals, and Convex Permutation Symmetrization

`PaperLib.Probability.Exchangeability.Symmetrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/Symmetrization.lean) · 50 public theorems · 1 definitions · 996 lines

Flags: 1 formalization caveat

This module develops joint distributional symmetries, common-shock closure, and deterministic and expected convex permutation-symmetrization inequalities for exchangeable random coordinate families $\xi : \Omega \to \iota \to \alpha$.

**Main declarations**

- `ProbabilityTheory.IsExchangeable.identDistrib_comp_perm`, `ProbabilityTheory.IsExchangeable.map_comp_perm_prod_eq`, `ProbabilityTheory.IsExchangeable.identDistrib_comp_perm_prod`, `ProbabilityTheory.IsExchangeable.integral_comp_perm_prod_eq`: permutation invariance of laws and Bochner integrals alone and jointly with an independent factor.
- `ProbabilityTheory.IsExchangeable.identDistrib_coord`, `ProbabilityTheory.IsExchangeable.identDistrib_leaveOneOut_sum`, `ProbabilityTheory.IsExchangeable.identDistrib_leaveOneOut_sum_prod`: identical single-coordinate and finite leave-one-out sum marginals.
- `ProbabilityTheory.IsExchangeable.commonShock`, `ProbabilityTheory.IsExchangeable.add_commonShock`, `ProbabilityTheory.IsExchangeable.affine_commonShock`, `ProbabilityTheory.indepFun_of_iIndepFun_option_elim`, `ProbabilityTheory.indepFun_of_iIndepFun_option_elim₀`, `ProbabilityTheory.isExchangeable_of_iIndepFun_commonShock`: common-shock closure of exchangeability for measurable couplings and countable i.i.d. coordinate families.
- `ProbabilityTheory.permAvgWeight`, `ProbabilityTheory.permAvg_sum_smul_eq`, `ConvexOn.le_permAvg_map_sum_smul`, `ConcaveOn.permAvg_map_sum_smul_le`, `StrictConvexOn.lt_permAvg_map_sum_smul_iff`: arithmetic mean weight, deterministic permutation averaging, and finite convex, concave, and strict Jensen inequalities.
- `ProbabilityTheory.IsExchangeable.integral_convexOn_permAvgWeight_smul_sum_le`, `ProbabilityTheory.IsExchangeable.integral_concaveOn_le_permAvgWeight_smul_sum`, `ProbabilityTheory.IsExchangeable.integral_param_convexOn_permAvgWeight_smul_sum_le`, `ProbabilityTheory.IsExchangeable.integral_param_concaveOn_le_permAvgWeight_smul_sum`, `ProbabilityTheory.IsExchangeable.integral_strictConvexOn_permAvgWeight_smul_sum_lt_iff`: expected convex, concave, and strict permutation-symmetrization inequalities.
- `ProbabilityTheory.shortfallMidpointExcess_nonneg`, `ProbabilityTheory.shortfallMidpointExcess_eq_half_min_abs`, `ProbabilityTheory.shortfallMidpointExcess_pos`, `ProbabilityTheory.exists_isExchangeable_commonShock`, `ProbabilityTheory.exists_strict_symmetrization_shortfall`: residual shortfall midpoint excess bounds and nontrivial positive witnesses.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Diaconis & Freedman 1980](https://doi.org/10.1214/aop/1176994663), *Finite Exchangeable Sequences*; [Barber, Candès, Ramdas & Tibshirani 2023](https://doi.org/10.1214/23-aos2276), *Conformal prediction beyond exchangeability*


### Corner-Tail Disintegration for Higher-Arity Exchangeable Tensors

`PaperLib.Probability.Exchangeability.TensorConditionalLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/TensorConditionalLaw.lean) · 63 public theorems · 11 definitions · 855 lines

Generalization of 2D corner-tail conditioning (`TauCeti`) to infinite `d`-ary tensors `(Fin d → ℕ) → α` (`StandardBorelSpace α`): conditioning a jointly exchangeable law `ρ` on `tensorTail` yields regular conditional distributions (`condExpKernel`) that are almost surely jointly exchangeable and jointly dissociated, inherit conull structural loci (`IsSymmetricTensor`, `IsVanishingDiagTensor`), and induce finite-window Markov disintegrations on `(Fin d → Fin N) → α`.

**Main declarations**

- `ProbabilityTheory.tensorReindex`, `ProbabilityTheory.tensorFinRestrict`, `ProbabilityTheory.tensorAxisPerm`, `ProbabilityTheory.IsSymmetricTensor`, `ProbabilityTheory.IsVanishingDiagTensor`, `ProbabilityTheory.measurableSet_setOf_isSymmetricTensor`, `ProbabilityTheory.measurableSet_setOf_isVanishingDiagTensor`.
- `ProbabilityTheory.JointlyExchangeableTensor`, `ProbabilityTheory.jointlyExchangeableTensor_iff_map_tensorReindex_finitary`, `ProbabilityTheory.jointlyExchangeableTensor_iff_forall_finitaryPerm`, `ProbabilityTheory.JointlyDissociatedTensor`, `ProbabilityTheory.jointlyDissociatedTensor_iff_indepFun_restrict`.
- `ProbabilityTheory.tensorTailFamily`, `ProbabilityTheory.tensorTail`, `ProbabilityTheory.preimage_tensorReindex_eq_self_of_measurableSet_tensorTail`.
- `JointlyExchangeableTensor.ae_jointlyExchangeableTensor_condExpKernel_tensorTail`, `JointlyExchangeableTensor.ae_jointlyDissociatedTensor_condExpKernel_tensorTail`, `ProbabilityTheory.ae_condExpKernel_tensorTail_compl_eq_zero`, `ProbabilityTheory.comp_map_tensorFinRestrict_condExpKernel_tensorTail`, `JointlyExchangeableTensor.ae_map_tensorFinRestrict_condExpKernel_tensorTail`, `JointlyExchangeableTensor.ae_map_tensorFinRestrict_condExpKernel_tensorTail_zero`.
- `ProbabilityTheory.offDiagConstTensor`, `ProbabilityTheory.exists_jointlyExchangeableTensor_and_jointlyDissociatedTensor`, `ProbabilityTheory.exists_jointlyExchangeableTensor_and_not_jointlyDissociatedTensor`.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*; [Kallenberg 1992](https://doi.org/10.1007/bf01058727), *Symmetries on random arrays and set-indexed processes*


### Standardized Indexing, Contexts, and Conditional Independence for Finite Tuple Arrays

`PaperLib.Probability.Exchangeability.TupleArrayContext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/TupleArrayContext.lean) · 75 public theorems · 36 definitions · 1,481 lines

This module builds the foundational indexing, symmetry, context-extraction, base-level coding, and local conditional-independence machinery for exchangeable finite injective tuple arrays indexed by $\mathbb{N}^*_{\neq} = \Sigma_{k \in \mathbb{N}} (\mathrm{Fin}\,k \hookrightarrow \mathbb{N})$ (Kallenberg 2005, Chapter 7, Theorem 7.21):

1. **Tuple-array indices and exchangeability**: `ProbabilityTheory.TupleArrayIdx`, permutation and injection actions (`TupleArrayIdx.compPerm`, `TupleArrayIdx.compEmb`), and `ProbabilityTheory.IsExchangeableTupleArray` together with its equivalences across finitary permutations, arbitrary permutations, and self-embeddings of $\mathbb{N}$.
2. **Three-way vertex partition**: disjoint injective enumerations `hooverHiddenEmb`, `hooverReservoirEmb`, and `hooverVisibleEmb` separating hidden, reservoir, and visible vertices.
3. **Standardized Hoover layers and contexts**: countable index type `StdHooverIdx`, layer space `StdHooverZ`, context space `StdHooverCtx`, and their permutation actions (`StdHooverIdx.perm`, `StdHooverZ.pull`, `StdHooverCtx.pull`, `hooverSubPerm`).
4. **Base-level codings and level-$k$ conditional independence**: level-0 coding of the hidden data and reservoir, level-1 coding of single-vertex data via de Finetti's theorem, and conditional independence of $k$-vertex layers given lower-order layers via finite reindexings.

**Main declarations**

- `ProbabilityTheory.TupleArrayIdx`, `ProbabilityTheory.TupleArrayIdx.compPerm`, `ProbabilityTheory.TupleArrayIdx.compEmb`: finite injective tuple-array index space and actions.
- `ProbabilityTheory.IsExchangeableTupleArray`, `ProbabilityTheory.isExchangeableTupleArray_iff_forall_perm`, `ProbabilityTheory.isExchangeableTupleArray_iff_forall_embedding`: exchangeability of tuple arrays and equivalence with arbitrary permutation and embedding invariance.
- `ProbabilityTheory.StdHooverIdx`, `ProbabilityTheory.StdHooverZ`, `ProbabilityTheory.StdHooverCtx`, `ProbabilityTheory.hooverSubPerm`: standardized layer indices, layer spaces, context spaces, and finite-subset permutation transport.
- `ProbabilityTheory.tupleArrayLayer`, `ProbabilityTheory.tupleArrayReservoir`, `ProbabilityTheory.tupleArrayCtx`, `ProbabilityTheory.tupleArrayObsLe`: layer, reservoir, and context read-offs from a tuple array, and invariance of joint laws under set replacement and finite permutations.
- `ProbabilityTheory.exists_levelZero_hoover_coding`, `ProbabilityTheory.exists_levelOne_hoover_coding`, `ProbabilityTheory.condIndepFun_tupleArrayLayer_obsLe`, `ProbabilityTheory.iCondIndepFun_tupleArrayLayer_of_finset`: level-0/level-1 functional codings and level-$k$ conditional independence.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*; [Kallenberg 1992](https://doi.org/10.1007/bf01058727), *Symmetries on random arrays and set-indexed processes*


### Hoover's Functional Representation Theorem for Finite Injective Tuple Arrays

`PaperLib.Probability.Exchangeability.TupleArrayHoover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/TupleArrayHoover.lean) · 6 public theorems · 4 definitions · 1,444 lines

This module proves Hoover's functional representation theorem for exchangeable finite injective tuple arrays indexed by $\mathbb{N}^*_{\neq} = \Sigma_{k \in \mathbb{N}} (\mathrm{Fin}\,k \hookrightarrow \mathbb{N})$ with values in a standard Borel space $\alpha$ (Kallenberg 2005, Theorem 7.21), under standard Lean axioms:

1. **Measurability and equivariance of `Tuple.sort`**: finite-dimensional level-set measurability of `Tuple.sort` on `Fin k → unitInterval` and permutation equivariance on injective tuples.
2. **Symmetric conditional coding at levels $k \ge 2$**: disintegrating the level-$k$ layer given its level-$k$ context and transferring finite-permutation symmetry to almost-everywhere fibrewise invariance under `Equiv.Perm (Fin k)`.
3. **Inductive subset-cube coding**: assembling a Borel-measurable family `f : ∀ k : ℕ, (Finset (Fin k) → unitInterval) → α` fed by i.i.d. uniform noises `(u S)_{S \in \mathcal{P}_{\mathrm{fin}}(\mathbb{N})}` so that subset-order sorting matches singleton-noise sorting in joint distribution at every cardinality $k$.
4. **Main theorem and witnesses**: forward exchangeability of every Hoover coding, existence and iff characterization of Hoover representations for probability laws on tuple arrays, and nontrivial Boolean witnesses.

**Main declarations**

- `ProbabilityTheory.measurable_hooverCoding`, `ProbabilityTheory.isExchangeableTupleArray_hooverCoding`: joint measurability and exchangeability of any family generated by measurable functions of subset-indexed i.i.d. uniform variables.
- `ProbabilityTheory.exists_hoover_tupleArray_coding`: Hoover's functional representation theorem for any exchangeable, almost-everywhere measurable tuple array on a probability space with standard Borel values.
- `ProbabilityTheory.isExchangeableTupleArray_iff_exists_hoover_coding`: necessary and sufficient Hoover coding characterization of exchangeability for tuple arrays.
- `ProbabilityTheory.exists_nontrivial_exchangeableTupleArray_bool`, `ProbabilityTheory.exists_not_isExchangeableTupleArray_bool`: nontrivial order-sensitive exchangeable witness and non-exchangeable counterexample on `TupleArrayIdx → Bool`.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Aldous 1981](https://doi.org/10.1016/0047-259x(81)90099-3), *Representations for partially exchangeable arrays of random variables*; [Kallenberg 1992](https://doi.org/10.1007/bf01058727), *Symmetries on random arrays and set-indexed processes*


### Weighted Exchangeability and Finite-Sample Covariate-Shift Coverage

`PaperLib.Probability.Exchangeability.WeightedExchangeability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Exchangeability/WeightedExchangeability.lean) · 11 public theorems · 2 definitions · 681 lines

Flags: 1 formalization caveat

This module formalizes weighted exchangeability of finite random families under covariate shift and establishes the finite-sample marginal coverage theorem for weighted empirical quantiles (R. J. Tibshirani, R. Foygel Barber, E. J. Candès, and A. Ramdas, *Conformal prediction under covariate shift*, 2019).

**Main declarations**

- `ProbabilityTheory.IsWeightedExchangeable`: a family `Z : Ω → Fin (n + 1) → α` is weighted exchangeable with weight function `w : α → ℝ≥0` under `P` when its joint law is given by density `z ↦ w (z (Fin.last n))` with respect to an exchangeable finite measure `μ₀` on `Fin (n + 1) → α`.
- `ProbabilityTheory.isWeightedExchangeable_of_indepFun_weighted`: independent observations `Z₀, ..., Z_{n-1} ~ P₀` paired with an independent test observation `Z_n ~ P₀.weighted w` satisfy `IsWeightedExchangeable Z w P`.
- `ProbabilityTheory.lintegral_comp_swap_last_eq`, `ProbabilityTheory.mul_measure_rel_permInvariant`: transposition invariance of weighted integrals and permutation-invariant relation averaging under `IsWeightedExchangeable`.
- `ProbabilityTheory.weightedEmpiricalQuantile`: extended-real `q`-quantile of the weighted empirical score distribution.
- `ProbabilityTheory.weightedConformal_coverage`: finite-sample marginal coverage guarantee `P {ω | (V (Z ω (Fin.last n)) : EReal) ≤ weightedEmpiricalQuantile ...} ≥ 1 - α₀` under weighted exchangeability.
- `ProbabilityTheory.exists_isWeightedExchangeable_twoPoint`: concrete non-degenerate witness of covariate-shifted weighted exchangeability on `Bool`.

**Sources**: [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Barber, Candès, Ramdas & Tibshirani 2023](https://doi.org/10.1214/23-aos2276), *Conformal prediction beyond exchangeability*


