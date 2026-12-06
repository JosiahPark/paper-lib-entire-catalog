# Confidence

Area `PaperLib.Statistics.Confidence` of DeepMind's PaperLib: 10 modules, 656 public theorems, 112 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnytimeValid/SubgaussianConfidenceSequences` | 62 | Sub-Gaussian, Normal-Mixture, Stitched LIL, Empirical-Variance, and Betting CS |
| `AnytimeValid/VilleEProcesses` | 63 | Ville's Maximal Inequality, Composite-Null E-Variables, E-to-P Calibration, and e-BH |
| `FunctionalModel/Basic` | 99 | Functional Associations, Marginalization Consistency, and Confidence–Fiducial Duality |
| `FunctionalModel/NonInvertible` | 49 | Non-Invertible Functional Models and Dempster–Shafer Belief Functions |
| `FunctionalModel/Structural` | 67 | Structural and Group-Equivariant Functional Models, Fraser's Theorem, and Orbit Ancillaries |
| `GleserHwang` | 74 | Partitioned Confidence Sets, Size Diameter, and the Gleser–Hwang Nonexistence Theorem |
| `HowardTimeUniformLILSeq/SubPsiSupermartingale` | 83 | General Sub-`ψ` Supermartingales, Mixture E-Processes, and Epoch-Stitched LIL Confidence Sequences |
| `InferentialModel/Symmetry` | 66 | Group Equivariance, Balanced Predictive Random Sets, and Hunt–Stein Maximin Optimality |
| `NeymanGarthwaiteVille/NeymanInversionVille` | 21 | Neyman Inversion, UMA Confidence Sets, Clopper–Pearson, Sub-Gaussian Bands, and Ville CS |
| `WilsonScore` | 72 | Univariate Wilson Score Intervals, Newcombe Method 10, and Wald Variance Bias |

### Sub-Gaussian, Normal-Mixture, Stitched LIL, Empirical-Variance, and Betting CS

`PaperLib.Statistics.Confidence.AnytimeValid.SubgaussianConfidenceSequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/AnytimeValid/SubgaussianConfidenceSequences.lean) · 62 public theorems · 12 definitions · 1,353 lines

Flags: 3 formalization caveats

Anytime-valid confidence sequences on filtered probability spaces, building on `PaperLib.Statistics.Sequential` and `PaperLib.Statistics.CoinBetting.MixtureMartingale`:

1. **Coverage API**: simultaneous coverage on `ℕ` and `t ≥ 1`, bidirectional equivalence, and optional stopping (`measureReal_stoppedValue_mem_ge_of_isConfidenceSequence`).
2. **Conditionally sub-Gaussian supermartingales**: `subgaussianExpSupermartingale` and conditional MGF test supermartingale / e-process criteria for additive increments.
3. **Robbins normal-mixture CS**: `gaussianMixtureProcess`, exact Gaussian mixture integral identity `gaussianMixtureProcess_eq_integral`, `gaussianMixtureRadius`, `gaussianMixtureMeanCS`, and `gaussianMixture_confidenceSequence`.
4. **Epoch-geometric stitched LIL CS**: `stitchedLILConfidenceSeq`, `stitched_iteratedLog_confidenceSequence`, and `O(√((log log v + log(1/α)) / v))` bounds.
5. **Empirical-variance & bounded-betting CS**: `empiricalVarianceConfidenceSeq`, `empiricalVariance_confidenceSequence`, `boundedBettingConfidenceSeq`, and `boundedBetting_confidenceSequence`.
6. **Non-degenerate infinite-horizon witnesses**: shifted i.i.d. Rademacher and i.i.d. Bernoulli product-space witnesses for all four confidence sequences.

**Public declarations** (extracted from source; the module docstring lists none)

`measurableSet_exists_notMem_of_isConfidenceSequence`, `measurableSet_forall_mem_of_isConfidenceSequence`, `measureReal_forall_mem_ge_of_isConfidenceSequence`, `measureReal_forall_pos_mem_ge_of_isConfidenceSequence`, `isConfidenceSequence_iff_measureReal_forall_mem_ge`, `measureReal_stoppedValue_mem_ge_of_isConfidenceSequence`, `measureReal_stoppedValue_mem_ge_of_isConfidenceSequence_of_ae_ne_top`, `measureReal_randomTime_mem_ge_of_isConfidenceSequence`, `subgaussianExpSupermartingale`, `subgaussianExpSupermartingale_def`, `subgaussianExpSupermartingale_apply`, `subgaussianExpSupermartingale_zero`, `subgaussianExpSupermartingale_pos`, `subgaussianExpSupermartingale_nonneg`, `isTestSupermartingale_subgaussianExpSupermartingale`, `isEProcess_subgaussianExpSupermartingale`, `isTestSupermartingale_subgaussianExpSupermartingale_of_condMGF`, `isEProcess_subgaussianExpSupermartingale_of_condMGF`, `isTestSupermartingale_subgaussianExpSupermartingale_of_condMGF_const`, `gaussianMixtureProcess`, `gaussianMixtureProcess_def`, `gaussianMixtureProcess_apply`, `gaussianMixtureProcess_zero`, `gaussianMixtureProcess_pos`, `gaussianMixtureProcess_nonneg`, `gaussianMixtureProcess_eq_integral`, `gaussianMixtureProcess_eq_mixtureProcess`, `isTestSupermartingale_gaussianMixtureProcess`, `isEProcess_gaussianMixtureProcess`, `gaussianMixtureRadius`, `gaussianMixtureRadius_def`, `gaussianMixtureRadius_nonneg`, `gaussianMixtureRadius_pos`, `gaussianMixtureRadius_antitone_alpha`, `gaussianMixtureRadius_div_sq`, `gaussianMixtureMeanCS`, `gaussianMixtureMeanCS_def`, `gaussianMixtureMeanCS_apply`, `mem_gaussianMixtureMeanCS_iff`, `gaussianMixture_confidenceSequence` …

**Sources**: [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*; [Howard, Ramdas, McAuliffe & Sekhon 2020](https://doi.org/10.1214/18-ps321), *Time-uniform Chernoff bounds via nonnegative supermartingales*; [Robbins 1970](https://doi.org/10.1214/aoms/1177696786), *Statistical Methods Related to the Law of the Iterated Logarithm*; [Waudby-Smith & Ramdas 2023](https://doi.org/10.1093/jrsssb/qkad009), *Estimating means of bounded random variables by betting*; [Orabona & Jun 2023](https://doi.org/10.1109/tit.2023.3330187), *Tight Concentrations and Confidence Sequences From the Regret of Universal Portfolio*


### Ville's Maximal Inequality, Composite-Null E-Variables, E-to-P Calibration, and e-BH

`PaperLib.Statistics.Confidence.AnytimeValid.VilleEProcesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/AnytimeValid/VilleEProcesses.lean) · 63 public theorems · 6 definitions · 1,332 lines

Flags: 1 formalization caveat

This module unifies the foundational theorems of game-theoretic, anytime-valid hypothesis testing and false discovery rate control under standard Lean axioms:

1. **Ville's maximal inequality and Fatou optional stopping**: infinite-horizon, finite-horizon, strict-threshold, extended-real (`ℝ≥0∞`), and unbounded optional-stopping bounds for nonnegative discrete-time supermartingales.
2. **Composite-null e-variables, e-processes, and Kelly/GRO likelihood ratios**: composite-null predicates `IsEVariable E ℋ` and `IsEProcess E ℱ ℋ` over arbitrary families `ℋ` of measures, their Type-I error and anytime-valid maximal guarantees, and growth-rate optimality (Kelly log-optimality) together with almost-sure uniqueness of the likelihood ratio `q / p₀` for simple-versus-simple testing via Gibbs' inequality.
3. **Closure algebra of e-variables and e-processes**: preservation under convex combinations, independent multiplication, adaptive sequential multiplication via running products of conditional e-variables, and optional stopping at arbitrary stopping times.
4. **Canonical e-to-p calibrator and admissibility**: the canonical calibrator `canonicalEToP e = if e ≤ 1 then 1 else 1 / e`, the universe-polymorphic predicate `IsEToPCalibrator.{u}`, the full admissibility characterization showing that every valid e-to-p calibrator pointwise dominates `canonicalEToP` on `[0, ∞)`, and unique admissibility of `canonicalEToP`.
5. **Wang–Ramdas e-BH false discovery rate control**: finite-sample FDR control at level `(#(trueNulls H μ) * α) / #ι ≤ α` under completely arbitrary dependence among measurable e-values, together with an anytime-valid corollary for arbitrarily stopped composite-null e-processes.
6. **Non-vacuity and sharpness witnesses**: concrete nontrivial probability models on `Bool` and `Fin 2` demonstrating tightness of Ville's inequality, positive Kelly log-growth, strict domination and non-calibrator sharpness for `canonicalEToP`, and exact FDR attainment under perfect dependence in e-BH.

**Main declarations**

- `PaperLib.Statistics.Confidence.AnytimeValid.ville_maximal_supermartingale_le`: real-measure level-`α` Ville maximal inequality `P.real {ω | ∃ n, 1 / α ≤ M n ω} ≤ α * ∫ ω, M 0 ω ∂P`, paired with `ENNReal`, finite-horizon, strict-threshold, and optional-stopping forms.
- `PaperLib.Statistics.Confidence.AnytimeValid.IsEVariable`, `PaperLib.Statistics.Confidence.AnytimeValid.IsEProcess`: composite-null e-variable and e-process predicates with full definitional, monotonicity, singleton, and anytime-valid bound APIs.
- `PaperLib.Statistics.Confidence.AnytimeValid.isEVariable_likelihoodRatio`, `PaperLib.Statistics.Confidence.AnytimeValid.likelihoodRatio_isGROEVariable`, `PaperLib.Statistics.Confidence.AnytimeValid.likelihoodRatio_gro_ae_unique`: validity, Kelly/GRO log-optimality, and `Q`-almost-sure uniqueness of the likelihood ratio `q / p₀`.
- `PaperLib.Statistics.Confidence.AnytimeValid.eValue_convex_product_and_optionalStopping`: combined closure theorem under convex mixtures, independent and adaptive sequential products, and optional stopping.
- `PaperLib.Statistics.Confidence.AnytimeValid.canonicalEToP`, `PaperLib.Statistics.Confidence.AnytimeValid.IsEToPCalibrator`, `PaperLib.Statistics.Confidence.AnytimeValid.eToP_calibrator_admissibility`, `PaperLib.Statistics.Confidence.AnytimeValid.canonicalEToP_unique_admissible`: e-to-p calibration and admissibility characterization.
- `PaperLib.Statistics.Confidence.AnytimeValid.eBH_fdr_control_arbitraryDependence`, `PaperLib.Statistics.Confidence.AnytimeValid.eBH_fdr_control_of_compositeNull`, `PaperLib.Statistics.Confidence.AnytimeValid.eBH_fdr_control_stopped_eProcesses`: Wang–Ramdas e-BH FDR control under arbitrary dependence and arbitrary stopping.

**Sources**: [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*; [Wang & Ramdas 2022](https://doi.org/10.1111/rssb.12489), *False Discovery Rate Control with E-values*; [Ramdas, Ruf, Larsson & Koolen 2020](https://doi.org/10.48550/arxiv.2009.03167), *Admissible anytime-valid sequential inference must rely on nonnegative martingales*; [Howard, Ramdas, McAuliffe & Sekhon 2020](https://doi.org/10.1214/18-ps321), *Time-uniform Chernoff bounds via nonnegative supermartingales*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Functional Associations, Marginalization Consistency, and Confidence–Fiducial Duality

`PaperLib.Statistics.Confidence.FunctionalModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/FunctionalModel/Basic.lean) · 99 public theorems · 19 definitions · 1,143 lines

This module formalizes Dawid and Stone's theory of functional models (via `FunctionalAssoc`), structural reductions, monotonic fiducial inversion, Fisher's confidence–fiducial duality, and partitionability / functional ancillaries:

1. **Core functional associations (Dawid & Stone 1982)**: `PaperLib.ProbabilityTheory.FunctionalAssoc` bundling $\theta \circ e$ (`map`) and $P_0$ (`errorMeasure`), `samplingMeasure`, `compatibleSet` ($\mathcal{E}_x$), `paramFiber` ($\tau_{x,e}$) bridged to `assocFocalSet`, `IsInvertible`, `IsSimple`, `IsPivot`, `IsPivotal`, `invFun`, and `fiducialMeasure`.
2. **Reductions and marginalization consistency (Dawid 2020 §5; Dawid & Stone 1982)**: `IsReduction`, `IsReduction.samplingMeasure_map`, `IsReduction.invFun_eq`, `IsReduction.fiducialMeasure_map_eq`, and `IsReduction.fiducialMeasure_map_eq_of_eq`.
3. **Monotonic functional associations and Fisher's confidence–fiducial duality (Dawid 2020 §2 & §4.1.1)**: order-theoretic inversion equivalences, CDF identities for strictly antitone and strictly monotone associations, `isPivot_cdf_of_hasContinuousCDF`, `fisherConfidenceSet`, `fisherFiducialMeasure`, `cdf_fisherFiducialMeasure`, and confidence–fiducial coincidence.
4. **Partitionability and functional ancillaries (Dawid 2020 §7.3 & §8.3)**: `IsPartitionable`, `isPartitionable_iff_exists_ancillary`, `ancillary_map_eq`, `samplingMeasure_map_of_ancillary`, `ancillary_essential_uniqueness`, and `IsSimple.isPartitionable`.
5. **Concrete non-degenerate witnesses**: `locationFunctionalAssoc`, `posLocationFunctionalAssoc` (Dawid Example 7.5), `nonPivotalMonoAssoc`, and `uniformLocationFamily`.

**Main declarations**

- `PaperLib.ProbabilityTheory.FunctionalAssoc`, `PaperLib.ProbabilityTheory.FunctionalAssoc.samplingMeasure`, `PaperLib.ProbabilityTheory.FunctionalAssoc.compatibleSet`, `PaperLib.ProbabilityTheory.FunctionalAssoc.paramFiber`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsInvertible`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsSimple`, `PaperLib.ProbabilityTheory.IsPivot`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsPivotal`, `PaperLib.ProbabilityTheory.FunctionalAssoc.invFun`, `PaperLib.ProbabilityTheory.FunctionalAssoc.fiducialMeasure`
- `PaperLib.ProbabilityTheory.FunctionalAssoc.IsReduction`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsReduction.samplingMeasure_map`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsReduction.invFun_eq`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsReduction.fiducialMeasure_map_eq`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsReduction.fiducialMeasure_map_eq_of_eq`
- `PaperLib.ProbabilityTheory.FunctionalAssoc.invFun_le_iff_of_strictAnti`, `PaperLib.ProbabilityTheory.FunctionalAssoc.le_invFun_iff_of_strictAnti`, `PaperLib.ProbabilityTheory.FunctionalAssoc.invFun_le_iff_of_strictMono`, `PaperLib.ProbabilityTheory.FunctionalAssoc.lt_invFun_iff_of_strictMono`, and the `PaperLib.ProbabilityTheory.FunctionalAssoc` CDF identities `cdf_fiducialMeasure_eq_cdf_samplingMeasure_of_strictAnti`, `cdf_fiducialMeasure_eq_one_sub_measureReal_Iio_of_strictMono`, and `PaperLib.ProbabilityTheory.FunctionalAssoc.cdf_fiducialMeasure_eq_one_sub_cdf_of_strictMono`
- `PaperLib.ProbabilityTheory.isPivot_cdf_of_hasContinuousCDF`, `PaperLib.ProbabilityTheory.fisherConfidenceSet`, `PaperLib.ProbabilityTheory.measureReal_mem_fisherConfidenceSet`, `PaperLib.ProbabilityTheory.fisherFiducialInv`, `PaperLib.ProbabilityTheory.fisherFiducialMeasure`, `PaperLib.ProbabilityTheory.cdf_fisherFiducialMeasure`, `PaperLib.ProbabilityTheory.measureReal_fisherFiducialMeasure_inter_fisherConfidenceSet`, `PaperLib.ProbabilityTheory.surjOn_Ioo_zero_one_of_continuousOn`
- `PaperLib.ProbabilityTheory.FunctionalAssoc.IsPartitionable`, `PaperLib.ProbabilityTheory.FunctionalAssoc.isPartitionable_iff_exists_ancillary`, `PaperLib.ProbabilityTheory.FunctionalAssoc.ancillary_map_eq`, `PaperLib.ProbabilityTheory.FunctionalAssoc.samplingMeasure_map_of_ancillary`, `PaperLib.ProbabilityTheory.FunctionalAssoc.ancillary_essential_uniqueness`, `PaperLib.ProbabilityTheory.FunctionalAssoc.IsSimple.isPartitionable`
- `PaperLib.ProbabilityTheory.locationFunctionalAssoc`, `PaperLib.ProbabilityTheory.posLocationFunctionalAssoc`, `PaperLib.ProbabilityTheory.nonPivotalMonoAssoc`, `PaperLib.ProbabilityTheory.uniformLocationFamily`

**Literature-linked results**

- *theorem, exact match* — Invariance of fiducial measures under reductions, monotonic fiducial CDF inversion, Fisher confidence-fiducial coverage duality, and characterization/essential uniqueness of functional ancillaries. (10 declarations; Dawid & Stone 1982)

**Sources**: [Dawid & Stone 1982](https://doi.org/10.1214/aos/1176345970), *The Functional-Model Basis of Fiducial Inference*; [Hannig 2009](https://openalex.org/W2320340254), *On Generalized Fiducial Inference*


### Non-Invertible Functional Models and Dempster–Shafer Belief Functions

`PaperLib.Statistics.Confidence.FunctionalModel.NonInvertible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/FunctionalModel/NonInvertible.lean) · 49 public theorems · 5 definitions · 686 lines

This module develops the Dempster–Shafer random-set formulation of non-invertible functional models (following Dempster 2008 and Dawid 2020) on top of `PaperLib.Statistics.InferentialModel.Basic`:

1. **Dempster–Shafer random-set belief and plausibility**: `PaperLib.ProbabilityTheory.singletonPRS`, `PaperLib.ProbabilityTheory.dsBelief`, `PaperLib.ProbabilityTheory.dsPlausibility`, bridges to `ProbabilityTheory.belief` and `ProbabilityTheory.plausibility`, Choquet capacity laws, and collapse to additive pushforward probability under almost-sure invertibility.
2. **Comparison with Inferential Models and random-selection generalizations**: Martin–Liu upper-bound dominance (`PaperLib.ProbabilityTheory.belief_le_dsBelief_of_ae_mem`, `PaperLib.ProbabilityTheory.dsPlausibility_le_plausibility_of_ae_mem`) specialized to `ProbabilityTheory.sublevelPRS`, Hannig's deterministic pushforward and Markov-kernel selection sandwiches (`PaperLib.ProbabilityTheory.dsBelief_le_map_selection`, `PaperLib.ProbabilityTheory.map_selection_le_dsPlausibility`, `PaperLib.ProbabilityTheory.dsBelief_le_bind_kernel`, `PaperLib.ProbabilityTheory.bind_kernel_le_dsPlausibility`), and endpoint-attaining selections (`PaperLib.ProbabilityTheory.exists_selection_attaining_endpoints`).
3. **Concrete non-degenerate witness**: the Bernoulli threshold model `PaperLib.ProbabilityTheory.bernoulliThresholdFun` on `[0, 1]` under `TauCeti.Probability.uniformMeasure 0 1`, showing a strict belief–plausibility gap `1 / 2 < 1`, strict dominance by a symmetric `sublevelPRS`, and distinct selection probabilities `1 / 2 < 1`.

**Main declarations**

- `PaperLib.ProbabilityTheory.singletonPRS`, `PaperLib.ProbabilityTheory.dsBelief`, `PaperLib.ProbabilityTheory.dsPlausibility`: singleton PRS and Dempster–Shafer belief/plausibility.
- `PaperLib.ProbabilityTheory.dsBelief_eq_belief_singletonPRS`, `PaperLib.ProbabilityTheory.dsPlausibility_eq_one_sub_dsBelief_compl`, `PaperLib.ProbabilityTheory.dsPlausibility_eq_plausibility_singletonPRS`: IM bridges and duality.
- `PaperLib.ProbabilityTheory.dsBelief_superadditive_disjoint`, `PaperLib.ProbabilityTheory.dsPlausibility_subadditive_union`, `PaperLib.ProbabilityTheory.dsBelief_eq_dsPlausibility_of_ae_unique`, `PaperLib.ProbabilityTheory.dsBelief_eq_map_real_of_ae_inv`: capacity axioms and invertible collapse.
- `PaperLib.ProbabilityTheory.belief_le_dsBelief_of_ae_mem`, `PaperLib.ProbabilityTheory.dsPlausibility_le_plausibility_of_ae_mem`, `PaperLib.ProbabilityTheory.belief_sublevelPRS_le_dsBelief`, `PaperLib.ProbabilityTheory.dsPlausibility_le_plausibility_sublevelPRS`: IM comparison envelopes.
- `PaperLib.ProbabilityTheory.dsBelief_le_map_selection`, `PaperLib.ProbabilityTheory.map_selection_le_dsPlausibility`, `PaperLib.ProbabilityTheory.dsBelief_le_bind_kernel`, `PaperLib.ProbabilityTheory.bind_kernel_le_dsPlausibility`, `PaperLib.ProbabilityTheory.exists_selection_attaining_endpoints`: selection sandwiches and sensitivity.
- `PaperLib.ProbabilityTheory.bernoulliThresholdFun`, `PaperLib.ProbabilityTheory.bernoulliUpperHalf`, `PaperLib.ProbabilityTheory.dsBelief_bernoulliThresholdFun`, `PaperLib.ProbabilityTheory.dsPlausibility_bernoulliThresholdFun`, `PaperLib.ProbabilityTheory.belief_sublevelPRS_bernoulliThresholdFun_lt_dsBelief`, `PaperLib.ProbabilityTheory.exists_measurable_selections_bernoulliThresholdFun`: Bernoulli witness.

**Literature-linked results**

- *theorem, exact match* — Belief-plausibility complement duality, superadditivity of belief, subadditivity of plausibility, collapse to probability under a.e. uniqueness, and sandwiching of all measurable selections and Markov-kernel extensions. (10 declarations; Dempster 1967)

**Sources**: [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Dawid & Stone 1982](https://doi.org/10.1214/aos/1176345970), *The Functional-Model Basis of Fiducial Inference*


### Structural and Group-Equivariant Functional Models, Fraser's Theorem, and Orbit Ancillaries

`PaperLib.Statistics.Confidence.FunctionalModel.Structural` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/FunctionalModel/Structural.lean) · 67 public theorems · 11 definitions · 1,019 lines

This module develops the group-theoretic and measure-theoretic theory of structural and group-equivariant statistical models under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) following Fraser (1961, 1968), Dawid and Stone (1982), and Dawid (2020):

1. **Exact actions, equivariant families, and simple group models**: exactness via trivial stabilizers and unique orbit transports; group-equivariant sampling families; structural models $X = \theta \cdot E$; and simple group pivotality ($\Theta^{-1} X \sim P_1$) and fiducial measures (`PaperLib.ProbabilityTheory.simpleGroupFiducialMeasure`).
2. **Fraser's Right-Haar Bayes–Fiducial Coincidence Theorem**: for any locally compact second-countable Borel group $G$ (not necessarily unimodular), left Haar $\mu_L$, right Haar $\mu_R$, and probability density $f_0$ w.r.t. $\mu_L$, the right-Haar Bayesian posterior has positive finite normalizing constant and coincides with `PaperLib.ProbabilityTheory.simpleGroupFiducialMeasure`.
3. **Non-transitive group models, orbit ancillaries, and subgroup reductions**: ancillarity of `PaperLib.ProbabilityTheory.groupOrbitLabel`, equivariant coordinates `PaperLib.ProbabilityTheory.orbitGroupCoord` and bijection `PaperLib.ProbabilityTheory.orbitCoordEquiv`, orbit-conditioned pivotality, section invariance, and subgroup maximal-invariant reductions (`PaperLib.ProbabilityTheory.subgroupOrbitReductionMap`).
4. **Concrete non-degenerate witnesses**: exact transitive `Multiplicative ℝ` location action on `ℝ`, Fraser's theorem with `gaussianReal 0 1`, and non-transitive action on `Fin 2 → ℝ`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsExactAction`, `PaperLib.ProbabilityTheory.IsGroupEquivariantFamily`, `PaperLib.ProbabilityTheory.structuralSamplingMeasure`, `PaperLib.ProbabilityTheory.simpleGroupFiducialMeasure`, `PaperLib.ProbabilityTheory.eq_map_mul_one_of_isGroupEquivariantFamily`, `PaperLib.ProbabilityTheory.map_inv_mul_eq_one_of_isGroupEquivariantFamily`
- `PaperLib.ProbabilityTheory.groupBayesUnnormPosterior`, `PaperLib.ProbabilityTheory.groupBayesPosterior`, `PaperLib.ProbabilityTheory.map_mul_withDensity_leftHaar`, `PaperLib.ProbabilityTheory.groupBayesPosterior_eq_simpleGroupFiducialMeasure`, `PaperLib.ProbabilityTheory.groupBayesPosterior_inv_leftHaar_eq_simpleGroupFiducialMeasure`
- `PaperLib.ProbabilityTheory.groupOrbitLabel`, `PaperLib.ProbabilityTheory.map_groupOrbitLabel_eq_one`, `PaperLib.ProbabilityTheory.orbitGroupCoord`, `PaperLib.ProbabilityTheory.orbitCoordEquiv`, `PaperLib.ProbabilityTheory.map_inv_mul_orbitGroupCoord_eq_one`, `PaperLib.ProbabilityTheory.map_inv_mul_orbitGroupCoord_restrict_eq_one`, `PaperLib.ProbabilityTheory.map_inv_mul_orbitGroupCoord_cond_eq_one`, `PaperLib.ProbabilityTheory.orbitGroupCoord_change_rep`, `PaperLib.ProbabilityTheory.orbitGroupCoord_mul_inv_eq_of_same_orbit`, `PaperLib.ProbabilityTheory.map_orbitGroupCoord_mul_inv_eq_of_ae_orbit`, `PaperLib.ProbabilityTheory.smul_orbitRel_subgroup`, `PaperLib.ProbabilityTheory.subgroupOrbitReductionMap`
- `PaperLib.ProbabilityTheory.isExactAction_multiplicative_real`, `PaperLib.ProbabilityTheory.isPretransitive_multiplicative_real`, `PaperLib.ProbabilityTheory.isExactAction_multiplicative_real_finTwo`, `PaperLib.ProbabilityTheory.not_isPretransitive_multiplicative_real_finTwo`, `PaperLib.ProbabilityTheory.groupOrbitLabel_finTwo_zero_ne_one`

**Literature-linked results**

- *theorem, exact match* — Fraser theorem identifying the simple-group fiducial distribution with the Bayes posterior under right-invariant Haar prior, plus ancillarity of orbit labels and pivotality of group coordinates. (6 declarations; Fraser 1961)

**Sources**: [Fraser 1961](https://doi.org/10.1093/biomet/48.3-4.261), *The Fiducial Method and Invariance*; [Dawid & Stone 1982](https://doi.org/10.1214/aos/1176345970), *The Functional-Model Basis of Fiducial Inference*


### Partitioned Confidence Sets, Size Diameter, and the Gleser–Hwang Nonexistence Theorem

`PaperLib.Statistics.Confidence.GleserHwang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/GleserHwang.lean) · 74 public theorems · 11 definitions · 1,421 lines

Flags: 2 formalization caveats

Measure-theoretic theory of partitioned confidence sets, extended-real confidence set diameter, and the Gleser–Hwang nonexistence theorem for finite-diameter confidence procedures, together with its finite mixture-concentration extension, the Bahadur–Savage convex-mixture mean theorem, and an infinite-dimensional Gaussian location-mixture realization on `(ℝ, volume)`.

**Main declarations**

- `PaperLib.Statistics.fiberPartition`, `PaperLib.Statistics.fiberSize`, `PaperLib.Statistics.mem_fiberPartition_iff`, `PaperLib.Statistics.partOf_fiberPartition`, `PaperLib.Statistics.rel_fiberPartition_iff`, `PaperLib.Statistics.fiberSize_eq_of_mem`, `PaperLib.Statistics.fiberSize_partOf_fiberPartition`.
- `PaperLib.Statistics.confidenceErrorSup`, `PaperLib.Statistics.IsConfidenceSet`, `PaperLib.Statistics.HasConfidenceSize`, `PaperLib.Statistics.acceptedParts`, `PaperLib.Statistics.isConfidenceSet_iff_confidenceErrorSup_le`, `PaperLib.Statistics.hasConfidenceSize_iff_confidenceErrorSup_eq`, `PaperLib.Statistics.one_sub_le_measureReal_compl_of_isConfidenceSet`, `PaperLib.Statistics.measureReal_acceptedParts_eq_one_sub`.
- `PaperLib.Statistics.confidenceDiameter`, `PaperLib.Statistics.HasInfiniteDiameterPosProbAt`, `PaperLib.Statistics.HasInfiniteDiameterPosProb`, `PaperLib.Statistics.le_confidenceDiameter_of_notMem`, `PaperLib.Statistics.compl_subset_setOf_le_confidenceDiameter`, `PaperLib.Statistics.setOf_confidenceDiameter_eq_top_eq_iInter`.
- `PaperLib.Statistics.not_hasInfiniteDiameterPosProb_at_level_one`, `PaperLib.Statistics.isProbabilityMeasure_withDensity_of_integral_eq_one`, `PaperLib.Statistics.integrable_and_integral_eq_one_of_isProbabilityMeasure_withDensity`, `PaperLib.Statistics.measureReal_withDensity_eq_setIntegral`, `PaperLib.Statistics.absolutelyContinuous_withDensity_of_support_subset`, `PaperLib.Statistics.tendsto_setIntegral_ge_of_tendsto_l1`, `PaperLib.Statistics.tendsto_setIntegral_ge_of_ae_tendsto`.
- `PaperLib.Statistics.gleser_hwang_of_tendsto_l1`, `PaperLib.Statistics.gleser_hwang`, `PaperLib.Statistics.gleser_hwang_of_support`, `PaperLib.Statistics.gleser_hwang_mixture`, `PaperLib.Statistics.gleser_hwang_mixture_of_components`, `PaperLib.Statistics.gleser_hwang_mixture_of_support`, `PaperLib.Statistics.gleser_hwang_mixture_of_components_support`, `PaperLib.Statistics.gleser_hwang_mixture_fin`.
- `PaperLib.Statistics.bahadur_savage_mean`, `PaperLib.Statistics.bahadur_savage_mean_real`, `PaperLib.Statistics.gaussianUnitConvexDensities`, `PaperLib.Statistics.gaussianUnitConvexMeasures`, `PaperLib.Statistics.hasInfiniteDiameterPosProb_gaussianUnitConvexMeasures`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Gleser & Hwang 1987](https://doi.org/10.1214/aos/1176350597), *The Nonexistence of 100$(1 - \alpha)$% Confidence Sets of Finite Expected Diameter in Errors-in-Variables and Related Models*; [Bahadur & Savage 1956](https://doi.org/10.1214/aoms/1177728077), *The Nonexistence of Certain Statistical Procedures in Nonparametric Problems*


### General Sub-`ψ` Supermartingales, Mixture E-Processes, and Epoch-Stitched LIL Confidence Sequences

`PaperLib.Statistics.Confidence.HowardTimeUniformLILSeq.SubPsiSupermartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/HowardTimeUniformLILSeq/SubPsiSupermartingale.lean) · 83 public theorems · 15 definitions · 1,396 lines

Flags: 2 formalization caveats

Unified sub-`ψ` exponential supermartingale framework and time-uniform iterated-logarithm confidence sequences of Howard, Ramdas, McAuliffe, and Sekhon (2020, 2021):

1. **General `sub-ψ` processes**: `subPsiExpProcess`, canonical CGF boundaries (`psiSubGaussian`, `psiSubGamma`, `psiSubBernoulli`), `IsSubPsiProcess`, `ψ`-monotonicity, incremental/additive conditional-MGF criteria, and Hoeffding's bound `psiSubBernoulli_le_sq_div_eight`.
2. **Method of mixtures & Gaussian tilt**: Fubini/Tonelli preservation of `IsSubPsiProcess` mixtures and `subGaussianMixture_gaussianTilt_supermart`.
3. **Ville & anytime-valid confidence sequences**: maximal inequalities, `timeUniformConfidenceSeq_anytimeCoverage_ge`, and Gaussian-mixture / stitched sub-Gamma CS.
4. **Geometric epoch-stitching LIL boundary & rate**: `epochZeta`, `epochStitchingWeight`, `epochStitchingLog`, `epochStitchingBoundary`, `subPsiStitchedBound`, `epochStitchingOptimalTilt`, `measureReal_exists_ge_stitched_le`, and `stitchingBoundary_iteratedLogWidth_rate`.
5. **Non-degenerate infinite-horizon witnesses**: shifted i.i.d. Rademacher and Bernoulli witnesses with variance sharpness `c < 1`, plus Gaussian-mixture and stitched LIL CS witnesses. All proofs use standard Lean axioms only.

**Public declarations** (extracted from source; the module docstring lists none)

`subPsiExpProcess`, `subPsiExpProcess_def`, `subPsiExpProcess_apply`, `subPsiExpProcess_zero`, `subPsiExpProcess_pos`, `subPsiExpProcess_nonneg`, `subPsiExpProcess_succ`, `psiSubGaussian`, `psiSubGaussian_def`, `psiSubGaussian_apply`, `psiSubGaussian_zero`, `psiSubGaussian_nonneg`, `psiSubGaussian_neg`, `subPsiExpProcess_psiSubGaussian_eq`, `psiSubGamma`, `psiSubGamma_def`, `psiSubGamma_apply`, `psiSubGamma_zero_left`, `psiSubGamma_zero_right`, `psiSubGamma_nonneg`, `psiSubGaussian_le_psiSubGamma`, `psiSubBernoulli`, `psiSubBernoulli_def`, `psiSubBernoulli_apply`, `psiSubBernoulli_zero_right`, `psiSubBernoulli_zero_left`, `psiSubBernoulli_one_left`, `psiSubBernoulli_nonneg`, `psiSubBernoulli_le_sq_div_eight`, `psiSubBernoulli_le_psiSubGaussian_half`, `IsSubPsiProcess`, `isSubPsiProcess_def`, `isSubPsiProcess_iff`, `IsSubPsiProcess.isTestSupermartingale`, `IsSubPsiProcess.isEProcess`, `IsSubPsiProcess.mono_set`, `subPsiExpProcess_le_of_psi_le`, `IsSubPsiProcess.isEProcess_of_psi_le`, `IsSubPsiProcess.mono_psi`, `isTestSupermartingale_subPsiExpProcess_of_condMGF` …

**Sources**: [Howard, Ramdas, McAuliffe & Sekhon 2020](https://doi.org/10.1214/18-ps321), *Time-uniform Chernoff bounds via nonnegative supermartingales*; [Howard, Ramdas, McAuliffe & Sekhon 2021](https://doi.org/10.1214/20-aos1991), *Time-uniform, nonparametric, nonasymptotic confidence sequences*; [Robbins 1970](https://doi.org/10.1214/aoms/1177696786), *Statistical Methods Related to the Law of the Iterated Logarithm*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Group Equivariance, Balanced Predictive Random Sets, and Hunt–Stein Maximin Optimality

`PaperLib.Statistics.Confidence.InferentialModel.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/InferentialModel/Symmetry.lean) · 66 public theorems · 10 definitions · 1,498 lines

This module develops the group-symmetry and Hunt–Stein maximin optimality theory of Inferential Models (IMs) and invariant hypothesis testing following Martin and Liu and Lehmann and Romano under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Equivariant focal maps, $a$-events, and sampling families**: $G$-equivariance of focal maps (`IsEquivariantFocal`), commuting associations and pivotal maps, $\mathrm{Stab}_G(A)$-equivariance of $a$-events (`aEvent_smul_of_mem_stabilizer`), $H$-equivariant sampling families (`IsEquivariantSamplingFamily`), and the containment-probability transport identity (`measureReal_subset_aEvent_smul`).
2. **Balanced focal sets, balanced predictive random sets, and focal cores**: $H$-balanced auxiliary subsets (`IsBalancedFocalSet`, `isBalancedFocalSet_iff_le_stabilizer`) and predictive random sets (`IsBalancedPRS`), $\mathrm{Stab}_G(A)$-invariance of belief and plausibility, orbit constancy of containment probabilities, and interior-operator laws of $S^\circ = \bigcap_{g \in H} g \cdot S$ (`focalCore`).
3. **Invariant tests, orbit averaging, and the Hunt–Stein theorem**: $H$-invariant tests (`IsInvariantTest`), measure-theoretic (`orbitAverageTest`) and finite-subgroup (`finiteOrbitAverageTest`) orbit averages, level preservation on $A^c$, orbit power dominance, and orbit-wise/global Hunt–Stein maximin theorems (`sInf_testPower_orbit_le_of_hunt_stein`, `sInf_testPower_le_of_hunt_stein`, and finite-subgroup specializations).
4. **Maximin optimality of balanced IM focal families**: orbit-risk maximin optimality over an arbitrary index type $\iota$ (`IsMaximinOptimalFocalFamily`), bridged to translated focal-set containments (`isMaximinOptimalFocalFamily_iff_smul_aux`) and deduced from Hunt–Stein optimality (`isMaximinOptimalFocalFamily_of_hunt_stein`, `isMaximinOptimalFocalFamily_of_hunt_stein_finite`).

**Main definitions**

- `IsEquivariantFocal`, `IsEquivariantSamplingFamily`
- `IsBalancedFocalSet`, `IsBalancedPRS`, `focalCore`
- `IsInvariantTest`, `orbitAverageTest`, `finiteOrbitAverageTest`
- `IsMaximinOptimalFocalFamily`

**Main results**

- `assocFocalSet_smul_of_commutes`, `isEquivariantFocal_assocFocalSet_of_commutes`, `isEquivariantFocal_pivotalFocalSet_of_commutes`, `IsEquivariantFocal.combinedFocalSet_smul`, `aEvent_smul_of_mem_stabilizer`, `measureReal_subset_aEvent_smul`
- `isBalancedFocalSet_iff_le_stabilizer`, `belief_smul_eq_of_isBalancedPRS`, `plausibility_smul_eq_of_isBalancedPRS`, `measureReal_subset_aEvent_smul_eq_of_isBalancedFocalSet`, `isBalancedFocalSet_focalCore`, `IsBalancedFocalSet.subset_focalCore_iff`, `measureReal_subset_aEvent_le_focalCore`
- `sInf_testPower_orbit_le_of_hunt_stein`, `sInf_testPower_le_of_hunt_stein`, `sInf_testPower_orbit_le_of_hunt_stein_finite`, `sInf_testPower_le_of_hunt_stein_finite`, `isMaximinOptimalFocalFamily_iff_smul_aux`, `isMaximinOptimalFocalFamily_of_hunt_stein`, `isMaximinOptimalFocalFamily_of_hunt_stein_finite`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kallenberg 2017](https://doi.org/10.1007/978-3-319-41598-7), *Random Measures, Theory and Applications*; [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Neyman Inversion, UMA Confidence Sets, Clopper–Pearson, Sub-Gaussian Bands, and Ville CS

`PaperLib.Statistics.Confidence.NeymanGarthwaiteVille.NeymanInversionVille` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/NeymanGarthwaiteVille/NeymanInversionVille.lean) · 21 public theorems · 12 definitions · 1,057 lines

Flags: 1 formalization caveat

This module develops finite-sample and anytime-valid confidence constructions on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers, proved under standard Lean axioms:

1. **Neyman inversion equivalence, UMA confidence sets, and Karlin–Rubin optimality**: `PaperLib.ProbabilityTheory.neymanInversionEquiv`, `PaperLib.ProbabilityTheory.IsUMAConfidenceSet`, `PaperLib.ProbabilityTheory.isUMAConfidenceSet_of_ump`, and `PaperLib.ProbabilityTheory.isUMAConfidenceSet_of_mlr`.
2. **Clopper–Pearson confidence intervals and Neyman-inversion characterization**: `PaperLib.Statistics.clopperPearsonInterval`, monotonicity in $\alpha$, complementarity symmetry, and exact Neyman-inversion equality `PaperLib.Statistics.clopperPearson_eq_neymanInversion` via `TauCeti.inverseRegularizedIncompleteBeta` and `ProbabilityTheory.binomial`.
3. **Sub-Gaussian mean intervals and simultaneous finite-grid empirical CDF bands**: `PaperLib.ProbabilityTheory.subgaussianConfidenceRadius`, `PaperLib.ProbabilityTheory.subgaussian_mean_confidenceInterval_valid`, and `PaperLib.ProbabilityTheory.hoeffding_simultaneous_cdfBand_valid`.
4. **Anytime-valid confidence sequences from test supermartingales**: `PaperLib.ProbabilityTheory.villeSupermartingale_anytimeConfidenceSeq`, bundling time-uniform coverage, simultaneous positive-time coverage, and optional-stopping validity on `ProbabilityTheory.IsTestSupermartingale` and `ProbabilityTheory.eProcessConfidenceSeq`.
5. **Non-degenerate zero-axiom witnesses** for UMA vs. non-UMA confidence sets, Clopper–Pearson intervals at $n = 2$, sub-Gaussian mean intervals and simultaneous CDF bands, and Ville test-supermartingale confidence sequences.

**Public declarations** (extracted from source; the module docstring lists none)

`neymanInversionEquiv`, `mem_neymanInversionEquiv_apply`, `neymanInversionEquiv_symm_apply`, `IsUMAConfidenceSet`, `isUMAConfidenceSet_def`, `isUMAConfidenceSet_iff`, `isUMAConfidenceSet_of_ump`, `isUMAConfidenceSet_of_mlr`, `clopperPearsonInterval`, `clopperPearsonInterval_def`, `mem_clopperPearsonInterval_iff`, `clopperPearsonInterval_antitone_alpha`, `clopperPearsonInterval_symm`, `clopperPearson_eq_neymanInversion`, `subgaussianConfidenceRadius`, `subgaussianConfidenceRadius_def`, `subgaussianConfidenceRadius_zero_n`, `subgaussianConfidenceRadius_zero_sigma`, `subgaussianConfidenceRadius_nonneg`, `subgaussianConfidenceRadius_antitone_alpha`, `subgaussianConfidenceRadius_antitone_n`, `subgaussian_mean_confidenceInterval_valid`, `hoeffding_simultaneous_cdfBand_valid`, `villeSupermartingale_anytimeConfidenceSeq`, `exists_nontrivial_isUMAConfidenceSet_and_not`

**Sources**: [Neyman 1937](https://doi.org/10.1098/rsta.1937.0005), *Outline of a Theory of Statistical Estimation Based on the Classical Theory of Probability*; [Clopper & Pearson 1934](https://doi.org/10.1093/biomet/26.4.404), *The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Ramdas, Grünwald, Vovk & Shafer 2023](https://doi.org/10.1214/23-sts894), *Game-Theoretic Statistics and Safe Anytime-Valid Inference*; [Puza & O’Neill 2006](https://doi.org/10.1080/10629360500107527), *Generalised Clopper–Pearson confidence intervals for the binomial proportion*


### Univariate Wilson Score Intervals, Newcombe Method 10, and Wald Variance Bias

`PaperLib.Statistics.Confidence.WilsonScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Confidence/WilsonScore.lean) · 72 public theorems · 11 definitions · 841 lines

Flags: 2 formalization caveats

Foundational theory and finite-sample properties of:

1. **Univariate Wilson score quadratic and root-location theory** (`ν > 0`, `z`, `pHat : ℝ`, generalizing O'Neill 2021 to `pHat ≤ 1` and negative `pHat`): quadratic equivalence, `[0, 1]` root location, strict interiority, sample-size antitonicity, reflection symmetry, variational extrema, boundary evaluations, continuity, monotonicity in `z`, and limits as `z → 0⁺`, `+∞`.
2. **Two-sample plug-in variance, Wald intervals, and Newcombe Method 10**: point-estimate containment, `[-1, 1]` admissibility and reflection symmetries of Newcombe Method 10, contrasted with Wald overshoot and boundary collapse examples.
3. **Exact binomial variance and Wald plug-in bias**: expectations of plug-in variances under `HasLaw X Bin(ℝ, n, p) P` via `TauCeti.Probability.Distributions.Binomial.Basic`, exact variance of the difference of independent proportions, and Jensen's half-width inequality.

**Main declarations**

- Univariate Wilson: `PaperLib.Statistics.wilsonQuad`, `PaperLib.Statistics.wilsonRegion`, `PaperLib.Statistics.wilsonDisc`, `PaperLib.Statistics.wilsonLower`, `PaperLib.Statistics.wilsonUpper`, `PaperLib.Statistics.mem_wilsonRegion_iff`, `PaperLib.Statistics.wilsonQuad_nonpos_iff_mem_wilsonRegion`, `PaperLib.Statistics.wilsonDisc_pos_of_mem_Icc`, `PaperLib.Statistics.wilsonRegion_eq_Icc`, `PaperLib.Statistics.wilsonRegion_antitone_sampleSize`, `PaperLib.Statistics.wilsonLower_one_sub`, `PaperLib.Statistics.isLeast_wilsonRegion`, `PaperLib.Statistics.isGreatest_wilsonRegion`, `PaperLib.Statistics.antitoneOn_wilsonLower_z`, `PaperLib.Statistics.monotoneOn_wilsonUpper_z`, `PaperLib.Statistics.tendsto_wilsonLower_atTop`, `PaperLib.Statistics.tendsto_wilsonUpper_atTop`.
- Two-sample Wald & Newcombe Method 10: `PaperLib.Statistics.binomPlugInVar`, `PaperLib.Statistics.binomDiffVar`, `PaperLib.Statistics.waldLower`, `PaperLib.Statistics.waldUpper`, `PaperLib.Statistics.newcombeLower`, `PaperLib.Statistics.newcombeUpper`, `PaperLib.Statistics.newcombeLower_ge_neg_one`, `PaperLib.Statistics.newcombeUpper_le_one`, `PaperLib.Statistics.Icc_newcombe_subset_Icc`.
- Exact variance & plug-in bias: `PaperLib.Statistics.integral_binomPlugInVar_of_hasLaw_binomial`, `PaperLib.Statistics.integral_binomDiffVar_of_hasLaw_binomial`, `PaperLib.Statistics.variance_sampleDiff_of_indepFun`, `PaperLib.Statistics.integral_waldHalfWidth_le_of_hasLaw_binomial`, plus concrete sharpness examples.

**Literature-linked results**

- *theorem, exact match* — Quadratic root characterization, [0, 1] interiority, sample-size antitonicity, and z-monotonicity of Wilson intervals; [-1, 1] admissibility of Newcombe Method 10 vs Wald overshoot; and exact downward bias -(1/n)p(1-p) of the Wald variance estimator. (72 declarations; Wilson 1927; Newcombe 1998; Brown, Cai & DasGupta 2001; O'Neill 2021)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wilson 1927](https://doi.org/10.1080/01621459.1927.10502953), *Probable Inference, the Law of Succession, and Statistical Inference*; [Newcombe 1998](https://doi.org/10.1002/(sici)1097-0258(19980430)17:8<873::aid-sim779>3.0.co;2-i), *Interval estimation for the difference between independent proportions: comparison of eleven methods*; [Brown, Cai & DasGupta 2001](https://doi.org/10.1214/ss/1009213286), *Interval Estimation for a Binomial Proportion*; [O'Neill 2021](https://doi.org/10.48550/arxiv.2109.12464), *Mathematical properties and finite-population correction for the Wilson score interval*


