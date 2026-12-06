# Filtration Enlargement

Area `PaperLib.Probability.FiltrationEnlargement` of DeepMind's PaperLib: 6 modules, 314 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 72 | Filtration Enlargement: Joins, Completeness, Independence, and Immersion |
| `Decoupling` | 63 | Decoupling Probability Measures, Iterated Jump Brackets, and Filtration Multiplicity |
| `DefaultTime` | 71 | Default Times, Progressive Enlargement, and Conditional Default Densities |
| `HazardMartingale` | 61 | Compensated Hazard Martingales and Independent Jump-Diffusion Joins |
| `ProductBrownian` | 21 | Initial Product Filtration Enlargement and Brownian Stochastic Calculus Transfer |
| `SingleJump` | 26 | Single-Jump Default Filtrations, Volterra Survival Uniqueness, and Jacod Law Uniqueness |

### Filtration Enlargement: Joins, Completeness, Independence, and Immersion

`PaperLib.Probability.FiltrationEnlargement.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiltrationEnlargement/Basic.lean) · 72 public theorems · 12 definitions · 1,047 lines

Foundational theory for filtration joins, ambient null-completeness, zero-mean indicator criteria for independence, martingale preservation, permanence of standard hypotheses, and immersion.

**Main declarations**

- `MeasureTheory.Filtration.join₂`, `join₂_def`, `join₂_apply`, `join₂_comm`, `joinᵢ`, `joinᵢ_def`, `joinᵢ_apply`, `rightContJoin₂`, `rightContJoin₂_def`, `rightContJoinᵢ`, `rightContJoinᵢ_def`, `measurableRectangles₂`, `isPiSystem_measurableRectangles₂`, `join₂_eq_generateFrom_measurableRectangles₂`, `measurableRectanglesᵢ`, `isPiSystem_measurableRectanglesᵢ`, `joinᵢ_eq_generateFrom_measurableRectanglesᵢ`
- `MeasureTheory.Filtration.IsAmbientComplete`, `SatisfiesStandardHypotheses`, `isAmbientComplete_iff_ambientNullAugmentation_eq_self`, `isAmbientComplete_ambientNullAugmentation`, `isAmbientComplete_rightCont`, `isAmbientComplete_join₂`, `isAmbientComplete_joinᵢ`
- `ProbabilityTheory.prod_add_sub_prod_eq_sum_nonempty_powerset`, `indep_of_zero_mean_indicator_decomp₂`, `indep_of_ae_const_add_zero_mean_decomp₂`, `iIndep_of_zero_mean_indicator_decomp`, `measure_eq_of_zero_mean_indicator_decompᵢ`
- `MeasureTheory.condExp_sup_eq_of_indep`, `condExp_join_indep_eq`, `Martingale.join₂_left_of_indep`, `Martingale.join₂_right_of_indep`, `Martingale.joinᵢ_of_iIndep`
- `MeasureTheory.Filtration.isRightContinuous_joinᵢ_of_iIndep`, `satisfiesStandardHypotheses_joinᵢ_of_iIndep`, `isRightContinuous_join₂_of_indep`, `satisfiesStandardHypotheses_join₂_of_indep`
- `MeasureTheory.IsImmersed`, `isImmersed_iff`, `isImmersed_iff_le_and_condExp_ae_eq`, `isImmersed_join₂_left_of_indep`, `isImmersed_join₂_right_of_indep`, `isImmersed_joinᵢ_of_iIndep`
- `MeasureTheory.fairCoinPairMeasure`, `coinCoordFiltration`, `coinPeekFiltration`, `exists_join₂_satisfiesStandardHypotheses_and_isImmersed`, `exists_not_isImmersed_enlargement`

**Literature-linked results**

- *theorem, exact match* — Galois properties of filtration joins, preservation of martingales under immersion, right-continuity idempotence, and explicit non-immersion witness under anticipative coin peeking. (72 declarations; Jacod 1985; Amendinger 2000)

**Sources**: [Aksamit & Jeanblanc 2017](https://doi.org/10.1007/978-3-319-41255-9), *Enlargement of Filtration with Finance in View*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Jacod 1985](https://doi.org/10.1007/bfb0075768), *Grossissement initial, hypothese (H') et theoreme de Girsanov*; [Amendinger 2000](https://doi.org/10.1016/s0304-4149(00)00015-6), *Martingale representation theorems for initially enlarged filtrations*


### Decoupling Probability Measures, Iterated Jump Brackets, and Filtration Multiplicity

`PaperLib.Probability.FiltrationEnlargement.Decoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiltrationEnlargement/Decoupling.lean) · 63 public theorems · 14 definitions · 1,380 lines

This module develops three components of filtration enlargement and jump-martingale theory:

1. **Decoupling probability measures**: `MeasureTheory.productDecouplingMeasure`, `MeasureTheory.amendingerDecouplingMeasure`, two-way absolute continuity, independence preservation, marginal agreement on $\sigma$-algebras/filtrations, and martingale transfer (`MeasureTheory.Martingale.of_measure_eq_on_filtration`).
2. **Pure-jump and iterated jump brackets**: `MeasureTheory.pureJumpBracket`, `MeasureTheory.iteratedJumpBracket`, `MeasureTheory.pureJumpTripleBracket`, `MeasureTheory.jointIteratedJumpBracket`, `ProbabilityTheory.IsCovariationJumpDecomp`, conditional/strong orthogonality of distinct iterated jump brackets, martingale permanence under `Filtration.joinᵢ`, and continuous-plus-pure-jump covariation reduction.
3. **Davis–Varaiya multiplicity and Duffie spanning number**: `ProbabilityTheory.davisVaraiyaMultiplicity`, `ProbabilityTheory.duffieSpanningNumber`, subset-cardinality and binomial-sum formulas, and `[Nontrivial]` witnesses on `Fin 2 → Bool` and `Fin 3 → Bool`.

**Public declarations** (extracted from source; the module docstring lists none)

`productDecouplingMeasure`, `productDecouplingMeasure_def`, `productDecouplingMeasure_apply`, `productDecouplingMeasure_absolutelyContinuous`, `absolutelyContinuous_productDecouplingMeasure`, `isProbabilityMeasure_productDecouplingMeasure`, `isProbabilityMeasure_productDecouplingMeasure_of_indep`, `setIntegral_productDecouplingMeasure_inter`, `indep_productDecouplingMeasure_of_indep`, `productDecouplingMeasure_eq_withDensity_left`, `productDecouplingMeasure_eq_withDensity_right`, `eq_withDensity_left_on_filtration`, `eq_withDensity_right_on_filtration`, `amendingerDecouplingMeasure`, `amendingerDecouplingMeasure_def`, `amendingerDecouplingMeasure_apply`, `amendingerDecouplingMeasure_absolutelyContinuous`, `absolutelyContinuous_amendingerDecouplingMeasure`, `isProbabilityMeasure_amendingerDecouplingMeasure`, `indep_and_eq_of_measure_inter_eq_mul`, `indep_and_eq_amendingerDecouplingMeasure`, `Martingale.of_measure_eq_on_filtration`, `pureJumpBracket`, `pureJumpBracket_def`, `pureJumpBracket_apply`, `pureJumpBracket_comm`, `pureJumpBracket_zero_left`, `pureJumpBracket_zero_right`, `pureJumpBracket_zero_time`, `iteratedJumpBracket`, `iteratedJumpBracket_def`, `iteratedJumpBracket_apply`, `iteratedJumpBracket_singleton`, `iteratedJumpBracket_pair`, `iteratedJumpBracket_zero_time`, `pureJumpTripleBracket`, `pureJumpTripleBracket_def`, `pureJumpTripleBracket_apply`, `iteratedJumpBracket_triple`, `jointIteratedJumpBracket` …

**Literature-linked results**

- *theorem, exact match* — Equivalence and independence under Amendinger's decoupling measure, preservation of martingale structure, and multiplicity bounds under initial enlargement. (63 declarations; Amendinger 2000; Jacod 1985)

**Sources**: [Aksamit & Jeanblanc 2017](https://doi.org/10.1007/978-3-319-41255-9), *Enlargement of Filtration with Finance in View*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Amendinger 2000](https://doi.org/10.1016/s0304-4149(00)00015-6), *Martingale representation theorems for initially enlarged filtrations*; [Jacod 1985](https://doi.org/10.1007/bfb0075768), *Grossissement initial, hypothese (H') et theoreme de Girsanov*


### Default Times, Progressive Enlargement, and Conditional Default Densities

`PaperLib.Probability.FiltrationEnlargement.DefaultTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiltrationEnlargement/DefaultTime.lean) · 71 public theorems · 11 definitions · 1,496 lines

This module develops the filtration-enlargement calculus for a nonnegative random time `τ : Ω → ℝ≥0` (such as a credit default time) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Default indicator process, default filtration, and progressive enlargement**: `PaperLib.Probability.defaultIndicator`, `PaperLib.Probability.defaultFiltration`, `PaperLib.Probability.progressiveEnlargement`, pathwise monotonicity, càdlàg regularity, bounded variation, single unit jump at `τ ω`, stopping-time measurability of `τ`, and immersion and strong-orthogonality corollaries under independence.
2. **Compensated default process, conditional survival, and conditional default densities**: `PaperLib.Probability.compensatedDefaultProcess`, `PaperLib.Probability.conditionalTailSurvival`, `PaperLib.Probability.conditionalSurvival`, `PaperLib.Probability.hazardIntensity`, `PaperLib.Probability.HasConditionalDefaultDensity` (requiring `ℱ t`-strong measurability, nonnegativity, integrability on `(t, T]`, right-continuity on `[t, T)`, and the exact subinterval tail decomposition for all `s ∈ [t, T]`), Borel conditional density identity, non-atomicity on `(t, T]`, a.e. uniqueness of the density and hazard intensity on `[0, T)`, unconditional density-hazard bridge, and `Exp(1)` tail-term sharpness (`PaperLib.Probability.exists_exponential_tail_ne_zero`).
3. **Jacod density ratio and martingale transfer**: `PaperLib.Probability.jacodDensityRatio`, positivity/scaling API, and density-weighted martingale transfer under progressive enlargement.
4. **Non-vacuity and sharpness witnesses** on `Fin 2 → Bool`, `Unit`, and `Exp(1)`.

**Main declarations**

- `PaperLib.Probability.defaultIndicator`, `defaultIndicator_def`, `defaultIndicator_of_le`, `defaultIndicator_of_lt`, `defaultIndicator_nonneg`, `defaultIndicator_le_one`, `defaultIndicator_eq_indicator`, `monotone_defaultIndicator`, `boundedVariationOn_defaultIndicator`, `isCadlag_defaultIndicator`, `leftLimProcess_defaultIndicator_of_pos_of_le`, `leftLimProcess_defaultIndicator_of_lt`, `jumpProcess_defaultIndicator_eq_one`, `jumpProcess_defaultIndicator_of_ne`, `jumpProcess_defaultIndicator_eq_ite`.
- `PaperLib.Probability.defaultFiltration`, `defaultFiltration_def`, `defaultFiltration_apply`, `stronglyMeasurable_defaultIndicator`, `stronglyAdapted_defaultIndicator`, `measurableSet_defaultFiltration_le`, `isStoppingTime_defaultTime`, `defaultFiltration_le_of_isStoppingTime`, `PaperLib.Probability.progressiveEnlargement`, `progressiveEnlargement_def`, `progressiveEnlargement_apply`, `le_progressiveEnlargement_left`, `defaultFiltration_le_progressiveEnlargement`, `isStoppingTime_progressiveEnlargement`, `progressiveEnlargement_le_of_isStoppingTime`, `isImmersed_progressiveEnlargement_left_of_indep`, `isImmersed_progressiveEnlargement_right_of_indep`, `isStronglyOrthogonalMartingales_join₂_of_indep`, `isStronglyOrthogonalMartingales_progressiveEnlargement_of_indep`.
- `PaperLib.Probability.compensatedDefaultProcess`, `compensatedDefaultProcess_def`, `compensatedDefaultProcess_of_lt`, `compensatedDefaultProcess_of_le`, `compensatedDefaultProcess_zero`, `PaperLib.Probability.conditionalTailSurvival`, `conditionalTailSurvival_def`, `conditionalSurvival`, `conditionalSurvival_def`, `conditionalSurvival_eq_tail`, `conditionalTailSurvival_ae_nonneg`, `conditionalTailSurvival_ae_le_one`, `conditionalSurvival_ae_nonneg`, `conditionalSurvival_ae_le_one`.
- `PaperLib.Probability.hazardIntensity`, `hazardIntensity_def`, `hazardIntensity_nonneg`, `hazardIntensity_mul_survival`, `PaperLib.Probability.HasConditionalDefaultDensity`, `hasConditionalDefaultDensity_iff`, `HasConditionalDefaultDensity.integral_Ioc_ae_eq_sub`, `HasConditionalDefaultDensity.integral_Ioc_ae_le_survival`, `HasConditionalDefaultDensity.integral_Ioc_ae_eq_condExp`, `HasConditionalDefaultDensity.integral_borel_ae_eq_condExp`, `HasConditionalDefaultDensity.measure_eq_singleton_zero`, `HasConditionalDefaultDensity.tendsto_integral_div_eq`, `HasConditionalDefaultDensity.ae_eq_of_eq`, `HasConditionalDefaultDensity.hazardIntensity_ae_eq`, `one_sub_cdf_eq_integral_Ioc_add_of_eq_withDensity`, `one_sub_cdf_eq_exp_neg_integral_hazard_and_tail_of_eq_withDensity`, `exists_exponential_tail_ne_zero`, `hasConditionalDefaultDensity_expOne_bot`.
- `PaperLib.Probability.jacodDensityRatio`, `jacodDensityRatio_def`, `jacodDensityRatio_zero`, `jacodDensityRatio_nonneg`, `jacodDensityRatio_mul_base`, `martingale_progressiveEnlargement_withDensity_iff`, `martingale_progressiveEnlargement_withDensity_iff_jacodDensityRatio`.
- `PaperLib.Probability.exists_progressiveEnlargement_immersed_and_stronglyOrthogonal`, `PaperLib.Probability.exists_defaultTime_not_isImmersed_enlargement`.

**Literature-linked results**

- *theorem, exact match* — Doob-Meyer compensator of the single-jump default indicator, conditional default density calculus (Borel conditional expectation identity, non-atomicity, right-derivative recovery, and a.e. uniqueness of density and hazard intensity), and martingale decomposition in progressively enlarged filtrations. (71 declarations; Jeanblanc & Le Cam 2009; Pham 2010)

**Sources**: [Aksamit & Jeanblanc 2017](https://doi.org/10.1007/978-3-319-41255-9), *Enlargement of Filtration with Finance in View*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Jeanblanc & Le Cam 2009](https://doi.org/10.1016/j.spa.2008.12.009), *Progressive enlargement of filtrations with initial times*; [Pham 2010](https://doi.org/10.1016/j.spa.2010.05.003), *Stochastic control under progressive enlargement of filtrations and applications to multiple defaults risk management*


### Compensated Hazard Martingales and Independent Jump-Diffusion Joins

`PaperLib.Probability.FiltrationEnlargement.HazardMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiltrationEnlargement/HazardMartingale.lean) · 61 public theorems · 8 definitions · 1,492 lines

This module develops compensated single-jump martingales for deterministic hazard rates, lifting to progressive enlargements and indexed independent joins, Girsanov-jump decoupling under independent Brownian tilting, and a canonical jump-diffusion product witness:

1. **Compensated single-jump and jump-weighted processes**: `MeasureTheory.hazardCompensator`, `MeasureTheory.compensatedJumpMartingale`, `MeasureTheory.jumpWeightedMartingale`, with definitional API, constant-rate reduction, strong adaptedness to `defaultFiltration hτ`, pathwise bounds, and $L^2$/$L^1$ integrability.
2. **Pre-default atom dichotomy and compensated martingale theorems**: the generator dichotomy on `defaultFiltration hτ` (`MeasureTheory.defaultFiltration_preDefault_dichotomy`), weighted and unweighted compensated jump martingale theorems (`martingale_jumpWeightedMartingale`, `martingale_compensatedJumpMartingale`), $L^2$-martingale upgrades, and `expMeasure` cases.
3. **Independent joins, progressive enlargement, and Girsanov-jump decoupling**: martingale lifting to `progressiveEnlargement ℱ hτ` and `Filtration.joinᵢ 𝒢`, independence and marginal stability under Brownian Girsanov tilting, and `MeasureTheory.tilted_independent_join_martingale`.
4. **Canonical nontrivial jump-diffusion product witness**: product measure `MeasureTheory.jumpDiffusionMeasure` and unconditional witness `MeasureTheory.exists_jumpDiffusion_product_witness` with continuous-path Brownian motion and exponential default times of rates `0.00133` and `0.0103`.

**Main declarations**

- `MeasureTheory.hazardCompensator`, `hazardCompensator_def`, `hazardCompensator_apply`, `hazardCompensator_zero`, `hazardCompensator_of_le`, `hazardCompensator_of_lt`, `hazardCompensator_const`, `hazardCompensator_nonneg`, `abs_hazardCompensator_le`, `MeasureTheory.compensatedJumpMartingale`, `compensatedJumpMartingale_def`, `compensatedJumpMartingale_apply`, `compensatedJumpMartingale_eq_compensatedDefaultProcess`, `compensatedJumpMartingale_of_lt`, `compensatedJumpMartingale_of_le`, `compensatedJumpMartingale_zero`, `MeasureTheory.jumpWeightedMartingale`, `jumpWeightedMartingale_def`, `jumpWeightedMartingale_apply`, `jumpWeightedMartingale_one`, `jumpWeightedMartingale_eq_sub_hazardCompensator`, `jumpWeightedMartingale_of_lt`, `jumpWeightedMartingale_of_le`, `jumpWeightedMartingale_zero`.
- `MeasureTheory.measurable_min_defaultFiltration`, `stronglyAdapted_hazardCompensator`, `stronglyAdapted_compensatedJumpMartingale`, `stronglyAdapted_jumpWeightedMartingale`, `integrable_hazardCompensator`, `integrable_compensatedJumpMartingale`, `memLp_two_compensatedJumpMartingale`, `memLp_two_jumpWeightedMartingale`, `integrable_jumpWeightedMartingale`.
- `MeasureTheory.defaultFiltration_preDefault_dichotomy`, `martingale_jumpWeightedMartingale`, `isL2Martingale_jumpWeightedMartingale`, `martingale_compensatedJumpMartingale`, `isL2Martingale_compensatedJumpMartingale`, `martingale_compensatedJumpMartingale_of_hasLaw_expMeasure`, `martingale_jumpWeightedMartingale_of_hasLaw_expMeasure`.
- `MeasureTheory.martingale_progressiveEnlargement_compensatedJumpMartingale`, `martingale_progressiveEnlargement_jumpWeightedMartingale`, `martingale_joinᵢ_compensatedJumpMartingale`, `martingale_joinᵢ_jumpWeightedMartingale`, `tilted_indep_of_indep`, `tilted_iIndep_of_iIndep`, `tilted_eq_on_indep_filtration`, `isFilteredPreBrownianReal_join₂_tilted`, `martingale_join₂_tilted_of_indep`, `tilted_independent_join_martingale`, `martingale_progressiveEnlargement_tilted_compensatedJump`, `martingale_progressiveEnlargement_tilted_jumpWeighted`.
- `MeasureTheory.jumpDiffusionMeasure`, `jumpDiffusionMeasure_def`, `jumpDiffusionMeasure_prod`, `isProbabilityMeasure_jumpDiffusionMeasure`, `jumpDiffusionBrownian`, `jumpDiffusionBrownian_def`, `jumpDiffusionBrownian_apply`, `jumpDiffusionTimeB`, `jumpDiffusionTimeB_def`, `jumpDiffusionTimeB_apply`, `jumpDiffusionTimeC`, `jumpDiffusionTimeC_def`, `jumpDiffusionTimeC_apply`, `jumpDiffusionFiltration`, `jumpDiffusionFiltration_def`, `jumpDiffusionFiltration_apply`, `MeasureTheory.exists_jumpDiffusion_product_witness`.

**Literature-linked results**

- *theorem, close match* — Martingale and isometric L2 properties of compensated single-jump integrals and immersion of Brownian motion within canonical hazard-rate jump-diffusion models. (61 declarations; Jeanblanc & Le Cam 2009; Kharroubi & Lim 2012)

**Sources**: [Aksamit & Jeanblanc 2017](https://doi.org/10.1007/978-3-319-41255-9), *Enlargement of Filtration with Finance in View*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Jeanblanc & Le Cam 2009](https://doi.org/10.1016/j.spa.2008.12.009), *Progressive enlargement of filtrations with initial times*; [Kharroubi & Lim 2012](https://doi.org/10.1007/s10959-012-0428-1), *Progressive Enlargement of Filtrations and Backward Stochastic Differential Equations with Jumps*


### Initial Product Filtration Enlargement and Brownian Stochastic Calculus Transfer

`PaperLib.Probability.FiltrationEnlargement.ProductBrownian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiltrationEnlargement/ProductBrownian.lean) · 21 public theorems · 1 definitions · 652 lines

Given a probability space `(Ω₀, mΩ₀, μ₀)` representing independent time-zero information (such as an independent initial random state) and a filtered probability space `(Ω, mΩ, ℱ, P)` carrying Brownian motions and Itô integrals, we lift `ℱ` to the initial-product filtration `MeasureTheory.Filtration.productInit mΩ₀ ℱ` on `Ω₀ × Ω` equipped with `μ₀.prod P`, with `ℱ.productInit mΩ₀ t = mΩ₀.prod (ℱ t)`.

**Main declarations**

- `MeasureTheory.Filtration.productInit`, `MeasureTheory.Filtration.productInit_def`, `MeasureTheory.Filtration.productInit_apply`, `MeasureTheory.stronglyMeasurable_productInit_fst`, `MeasureTheory.StronglyMeasurable.productInit_snd`, `MeasureTheory.IsStronglyPredictable.productInit_snd`
- `MeasureTheory.Filtration.indep_comap_fst_comap_snd_prod`, `MeasureTheory.Filtration.indep_comap_snd_productInit`, `ProbabilityTheory.indepFun_fst_snd_prod`
- `TauCeti.Probability.IsFilteredPreBrownianReal.prod_left`, `ProbabilityTheory.IsFilteredIndepPreBrownian.prod_left`, `TauCeti.BrownianIntegrable.prod_left`, `TauCeti.LocallyBrownianIntegrable.prod_left`, `TauCeti.Probability.IsFilteredPreBrownianReal.itoIntegral_prod_left_indist`, `TauCeti.Probability.IsFilteredPreBrownianReal.localItoIntegral_prod_left_indist`, `TauCeti.Probability.IsFilteredPreBrownianReal.stochasticExp_prod_left_indist`
- `ProbabilityTheory.isFilteredIndepPreBrownian_multiWienerSpace`, `ProbabilityTheory.exists_productInit_independent_initial_itoIntegral`, `ProbabilityTheory.exists_not_isFilteredPreBrownianReal_terminal_enlargement`

**Literature-linked results**

- *theorem, close match* — Immersion and preservation of Brownian martingale and quadratic-variation properties under independent initial filtration enlargement. (21 declarations; Jacod 1985; Amendinger 2000)

**Sources**: [Aksamit & Jeanblanc 2017](https://doi.org/10.1007/978-3-319-41255-9), *Enlargement of Filtration with Finance in View*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Jacod 1985](https://doi.org/10.1007/bfb0075768), *Grossissement initial, hypothese (H') et theoreme de Girsanov*; [Amendinger 2000](https://doi.org/10.1016/s0304-4149(00)00015-6), *Martingale representation theorems for initially enlarged filtrations*


### Single-Jump Default Filtrations, Volterra Survival Uniqueness, and Jacod Law Uniqueness

`PaperLib.Probability.FiltrationEnlargement.SingleJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FiltrationEnlargement/SingleJump.lean) · 26 public theorems · 5 definitions · 961 lines

Predictable structure and martingale-problem uniqueness for `defaultFiltration hτ`: pre-default constancy and Dellacherie IV-107, strict-simplex factorial bound and Stieltjes–Volterra survival uniqueness, Jacod law uniqueness, compensator/EMM uniqueness, and Cantor vs. constant witnesses.

**Main declarations**

- `measurableSet_defaultFiltration_inter_gt`, `isInitialSigmaTrivial_defaultFiltration_zero`, `defaultFiltration_eq_generateFrom_le`, `exists_deterministic_set_eq_on_Ioc_le_of_predictable_defaultFiltration`, `exists_deterministic_fun_eq_on_Ioc_le_of_isPredictable_defaultFiltration`, `exists_const_of_isPredictableStoppingTime_defaultFiltration`, `exists_ae_eq_const_of_isPredictableStoppingTime_defaultTime`.
- `pi_strictMono_Ioc_mul_factorial_le`, `eq_of_stieltjes_volterra_survival`, `truncatedStieltjes`, `isFiniteMeasure_truncatedStieltjes`, `measure_eq_on_defaultFiltration_of_compensator_eq`.
- `ae_eq_compensator_of_martingale_compensatedDefault`, `measure_eq_on_defaultFiltration_of_mem_equivMartingaleMeasures`.
- `cantorCoinMeasure`, `cantorMap`, `cantorMap_le_one`, `injective_cantorMap`, `measurable_cantorMap`, `noAtoms_map_cantorMap`, `mutuallySingular_map_cantorMap_volume`, `not_absolutelyContinuous_map_cantorMap_volume`, `not_isPredictableStoppingTime_cantorMap`, `isPredictableStoppingTime_const_one_defaultFiltration`, `compensatedDefaultProcess_const_one_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Compensator formulas for general single-jump times and failure of absolutely continuous hazard intensity for the singular Cantor stopping time. (26 declarations; Jeanblanc & Le Cam 2009; Kharroubi & Lim 2012)

**Sources**: [Aksamit & Jeanblanc 2017](https://doi.org/10.1007/978-3-319-41255-9), *Enlargement of Filtration with Finance in View*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Jeanblanc & Le Cam 2009](https://doi.org/10.1016/j.spa.2008.12.009), *Progressive enlargement of filtrations with initial times*; [Kharroubi & Lim 2012](https://doi.org/10.1007/s10959-012-0428-1), *Progressive Enlargement of Filtrations and Backward Stochastic Differential Equations with Jumps*


