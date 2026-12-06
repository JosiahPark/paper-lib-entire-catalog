# Inferential Model

Area `PaperLib.Statistics.InferentialModel` of DeepMind's PaperLib: 14 modules, 598 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 98 | Inferential Model Focal Maps, $a$-Events, and Predictive Random Sets |
| `Calibration` | 25 | Frequentist Calibration, Topological Validity, and Post-Selection Coverage |
| `Choquet` | 16 | Possibilistic Choquet Integrals, Layer-Cake Representations, and Zadeh Change of Variables |
| `ChoquetDuality` | 4 | Credal Upper-Expectation Envelope Duality for Possibilistic Choquet Integrals |
| `Consonance` | 41 | Consonant Plausibility Functions, Possibility Credal Sets, and Strong Validity |
| `Credal` | 36 | Credal Sets, Capacity Duality, Choquet Integrals, and Credal Score Calibration |
| `CredalSet` | 44 | Possibilistic Credal Sets, No-Sure-Loss Coherence, and Probability-to-Possibility Transforms |
| `Efficiency` | 57 | Stochastic-Dominance Efficiency, Simple Assertions, and Intersection-Hull Reduction |
| `Extension` | 53 | Sub-Additive Capacities, Credal Contour Specificity, and Extension-Principle Marginalization |
| `FalseConfidence` | 66 | False Confidence, Strict Stochastic Dominance, and Consonant Contour Immunity |
| `Possibility` | 76 | Possibility Contours, Possibility Measures, Score Calibration, and Bayes-Factor E-Variables |
| `PossibilityContour` | 47 | Sub-Possibility and Normal Possibility Contours, Capacities, and Walley Coherence |
| `PossibilityCredal` | 18 | Dominated Possibilistic Credal Sets and Dimension-Free Envelope Duality |
| `PossibilityTransform` | 17 | Zadeh Extension Principle and Probability-to-Possibility Transform |

### Inferential Model Focal Maps, $a$-Events, and Predictive Random Sets

`PaperLib.Statistics.InferentialModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Basic.lean) · 98 public theorems · 14 definitions · 984 lines

This module develops the foundational set-theoretic and measure-theoretic components of Inferential Models (IMs) following Martin and Liu: association and pivotal parameter focal maps, combined focal sets, $a$-events and their Boolean set algebra, nested (consonant) families bridged to `IsChain (· ⊆ ·)`, predictive random sets and their admissibility capacity law, belief and plausibility capacities (including disjoint superadditivity of belief and union subadditivity of plausibility), and canonical real sublevel predictive random sets together with their unconditional admissibility and closed-form atom-free belief evaluations.

**Main declarations**

- `ProbabilityTheory.assocFocalSet`, `ProbabilityTheory.pivotalFocalSet`, `ProbabilityTheory.combinedFocalSet`, `ProbabilityTheory.aEvent`, `ProbabilityTheory.IsSubsingletonFocal`, `ProbabilityTheory.IsNonemptyFocal`: focal maps, combined focal sets, $a$-events, and subsingleton/nonempty focal predicates.
- `ProbabilityTheory.PredictiveRandomSet`, `ProbabilityTheory.IsNestedFamily`, `ProbabilityTheory.isNestedFamily_iff_isChain`: predictive random sets and nested support families bridged to subset chains.
- `ProbabilityTheory.belief`, `ProbabilityTheory.plausibility`, `ProbabilityTheory.IsAdmissiblePRS`, `ProbabilityTheory.bddAbove_measureReal_image_subset`, `ProbabilityTheory.IsAdmissiblePRS.belief_le_measureReal_aEvent`: belief and plausibility functions, admissible predictive random sets, and the universal belief upper bound.
- `ProbabilityTheory.belief_superadditive_disjoint`, `ProbabilityTheory.plausibility_subadditive_union`: superadditivity of belief on disjoint assertions and subadditivity of plausibility on binary unions.
- `ProbabilityTheory.sublevelSet`, `ProbabilityTheory.sublevelSupport`, `ProbabilityTheory.sublevelPRS`, `ProbabilityTheory.isAdmissiblePRS_sublevelPRS`, `ProbabilityTheory.belief_sublevelPRS_eq_measureReal_lt`, `ProbabilityTheory.belief_sublevelPRS_eq_measureReal_le`: canonical sublevel predictive random sets, unconditional admissibility, and closed-form belief evaluations.

**Sources**: [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Martin & Liu 2013](https://doi.org/10.1080/01621459.2012.747960), *Inferential Models: A Framework for Prior-Free Posterior Probabilistic Inference*; [Martin 2016](https://doi.org/10.1016/j.jspi.2016.11.006), *On an inferential model construction using generalized associations*


### Frequentist Calibration, Topological Validity, and Post-Selection Coverage

`PaperLib.Statistics.InferentialModel.Calibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Calibration.lean) · 25 public theorems · 3 definitions · 579 lines

This module develops the frequentist validity and coverage theory of Inferential Models (IMs) on top of `PaperLib.Statistics.InferentialModel.Basic`:

1. **Frequentist calibration, singleton plausibility regions, and confidence regions**: `ProbabilityTheory.IsCalibratedIM` formalizes Martin and Liu's validity criterion $(P_X(\theta))^{\mathrm{r}}(\{x \mid 1 - \alpha \le \mathrm{bel}_x(A; \mathcal{S})\}) \le \alpha$ for all assertions $A$, levels $\alpha \in (0, 1)$, and false parameters $\theta \notin A$, paired with the singleton plausibility region `ProbabilityTheory.plausibilityRegion` and general $(1 - \alpha)$-confidence regions `ProbabilityTheory.IsConfidenceRegion`.
2. **Dimension-free sublevel validity and second-countable closed-support validity**: unconditional auxiliary-space and pushforward-sample validity of `ProbabilityTheory.sublevelPRS` for any measurable real score $h$ without topological assumptions on the auxiliary space, and general Lindelöf closed-intersection validity for arbitrary admissible predictive random sets with closed focal elements on second-countable auxiliary spaces.
3. **Plausibility calibration, confidence-region duality, and simultaneous post-selection coverage**: dual plausibility tail bounds on true assertions, $(1 - \alpha)$-coverage of the singleton plausibility region, and valid finite-sample coverage under arbitrary data-dependent model selection and parameter projection without multiplicity adjustment.

**Main declarations**

- `ProbabilityTheory.IsCalibratedIM`, `ProbabilityTheory.isCalibratedIM_iff`: frequentist calibration of an Inferential Model with respect to a parametric sampling family.
- `ProbabilityTheory.plausibilityRegion`, `ProbabilityTheory.plausibilityRegion_anti`: singleton plausibility region $\Pi_x(\alpha)$ and its antitonicity in $\alpha$.
- `ProbabilityTheory.IsConfidenceRegion`, `ProbabilityTheory.exists_isConfidenceRegion`, `ProbabilityTheory.exists_not_isConfidenceRegion`: $(1 - \alpha)$-confidence regions and nontrivial witnesses on `Fin 2`.
- `ProbabilityTheory.measureReal_aux_belief_sublevelPRS_ge_le`, `ProbabilityTheory.measureReal_belief_sublevelPRS_ge_le`, `ProbabilityTheory.isCalibratedIM_sublevelPRS`: unconditional frequentist validity of canonical sublevel predictive random sets.
- `ProbabilityTheory.measureReal_aux_belief_ge_le_of_isClosed`, `ProbabilityTheory.measureReal_belief_ge_le_of_isClosed`, `ProbabilityTheory.isCalibratedIM_of_isClosed`: Lindelöf validity of admissible predictive random sets with closed focal elements on second-countable auxiliary spaces.
- `ProbabilityTheory.exists_isCalibratedIM`, `ProbabilityTheory.exists_not_isCalibratedIM`: nontrivial positive and negative calibration witnesses on `Fin 2`.
- `ProbabilityTheory.IsCalibratedIM.measureReal_plausibility_le`, `ProbabilityTheory.IsCalibratedIM.measureReal_mem_plausibilityRegion_ge`, `ProbabilityTheory.IsCalibratedIM.isConfidenceRegion_plausibilityRegion`, `ProbabilityTheory.mem_plausibilityRegion_subset_proj_image`, `ProbabilityTheory.IsCalibratedIM.measureReal_proj_mem_image_plausibilityRegion_ge`: dual plausibility calibration, confidence-region duality, and simultaneous post-selection projection coverage.

**Sources**: [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Martin & Liu 2013](https://doi.org/10.1080/01621459.2012.747960), *Inferential Models: A Framework for Prior-Free Posterior Probabilistic Inference*; [Martin & Liu 2014](https://doi.org/10.1080/01621459.2014.985827), *Marginal Inferential Models: Prior-Free Probabilistic Inference on Interest Parameters*


### Possibilistic Choquet Integrals, Layer-Cake Representations, and Zadeh Change of Variables

`PaperLib.Statistics.InferentialModel.Choquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Choquet.lean) · 16 public theorems · 2 definitions · 378 lines

Flags: 1 formalization caveat

This module defines the extended-real and real possibilistic Choquet integrals (`possChoquetLIntegral` and `possChoquetIntegral`) on top of `PaperLib.Statistics.InferentialModel.PossibilityTransform`:

1. **Extended-real Choquet integral and layer-cake formulas**: `possChoquetLIntegral`, strict vs. non-strict $\alpha$-cut identity `possChoquetLIntegral_eq_lintegral_le`, Tonelli–Cavalieri horizontal representations `possChoquetLIntegral_eq_lintegral_possUpperProb_lt` and `possChoquetLIntegral_eq_lintegral_possUpperProb_le`, indicator evaluation, monotonicity, positive homogeneity, pointwise Markov lower bound `ofReal_mul_le_possChoquetLIntegral`, and Zadeh extension change of variables `possChoquetLIntegral_extContour`.
2. **Real-valued Choquet integral**: `possChoquetIntegral` and its strict/non-strict Lebesgue and `0..1` interval integral formulas (`possChoquetIntegral_eq_integral_sSup`, `possChoquetIntegral_eq_integral_sSup_le`, `possChoquetIntegral_eq_intervalIntegral_sSup_le`).

**Main declarations**

- `ProbabilityTheory.possChoquetLIntegral`, `ProbabilityTheory.possChoquetLIntegral_eq_lintegral_le`, `ProbabilityTheory.possChoquetLIntegral_eq_lintegral_possUpperProb_lt`, `ProbabilityTheory.possChoquetLIntegral_eq_lintegral_possUpperProb_le`, `ProbabilityTheory.possChoquetLIntegral_indicator_one`, `ProbabilityTheory.ofReal_mul_le_possChoquetLIntegral`, `ProbabilityTheory.possChoquetLIntegral_extContour`.
- `ProbabilityTheory.possChoquetIntegral`, `ProbabilityTheory.possChoquetIntegral_eq_integral_sSup`, `ProbabilityTheory.possChoquetIntegral_eq_integral_sSup_le`, `ProbabilityTheory.possChoquetIntegral_eq_intervalIntegral_sSup_le`, `ProbabilityTheory.exists_nontrivial_possChoquetLIntegral_bool`.

**Sources**: [Troffaes & de Cooman 2014](https://doi.org/10.1002/9781118762622), *Lower Previsions*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*


### Credal Upper-Expectation Envelope Duality for Possibilistic Choquet Integrals

`PaperLib.Statistics.InferentialModel.ChoquetDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/ChoquetDuality.lean) · 4 public theorems · 0 definitions · 598 lines

This module proves exact credal upper-expectation duality between `possCredalSet q` and the possibilistic Choquet integrals `possChoquetLIntegral` (`ℝ≥0∞`) and `possChoquetIntegral` (`ℝ`) on arbitrary measurable spaces without topological assumptions:

1. **Upper bound and Riemann–dyadic attainment (`ℝ≥0∞`)**: `lintegral_le_possChoquetLIntegral_of_mem_possCredalSet` and `iSup_lintegral_possCredalSet_eq_possChoquetLIntegral`.
2. **Real upper-expectation envelope identity and strict credal gap witness**: `upperExpectation_possCredalSet_eq_possChoquetIntegral` and `exists_nontrivial_possChoquetIntegral_bool`.

**Main declarations**

- `ProbabilityTheory.lintegral_le_possChoquetLIntegral_of_mem_possCredalSet`, `ProbabilityTheory.iSup_lintegral_possCredalSet_eq_possChoquetLIntegral`, `ProbabilityTheory.upperExpectation_possCredalSet_eq_possChoquetIntegral`, `ProbabilityTheory.exists_nontrivial_possChoquetIntegral_bool`.

**Sources**: [Troffaes & de Cooman 2014](https://doi.org/10.1002/9781118762622), *Lower Previsions*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*


### Consonant Plausibility Functions, Possibility Credal Sets, and Strong Validity

`PaperLib.Statistics.InferentialModel.Consonance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Consonance.lean) · 41 public theorems · 5 definitions · 1,043 lines

This module develops the theory of consonant plausibility functions (possibility measures) induced by plausibility contours on top of `PaperLib.Statistics.InferentialModel.Basic`, `PaperLib.Statistics.InferentialModel.Calibration`, and `PaperLib.Probability.SublinearExpectation.Capacity`:

1. **Consonant plausibility and belief calculus (`ProbabilityTheory.consonantPlausibility`, `ProbabilityTheory.consonantBelief`, `ProbabilityTheory.plausibilityLevelSet`)**: supremum representation `consonantPlausibility π A = sSup (π '' A)`, dual necessity / belief `consonantBelief π A = 1 - consonantPlausibility π Aᶜ`, union maxitivity and intersection minitivity for nonnegative bounded contours, and level-set monotonicity.
2. **Destercke--Dubois possibility credal representation (`ProbabilityTheory.possibilityCredal`)**: characterization of the credal set `{P | IsProbabilityMeasure P ∧ ∀ α ∈ Ico 0 1, 1 - α ≤ P.real {x | α < π x}}` and proof that its `upperProb` and `lowerProb` coincide with `consonantPlausibility π` and `consonantBelief π` when `0 ≤ π ≤ 1` and `sSup (range π) = 1`, establishing Walley coherence and witness-attained convex-combination extremal measures.
3. **Nested random set consonance identities**: exact identification of `ProbabilityTheory.plausibility` with `consonantPlausibility` of singleton plausibilities whenever the predictive random set has a nested countable support or arises from `ProbabilityTheory.sublevelPRS`.
4. **Contour calibration and strong validity**: general passive and assertive strong-validity implications from contour super-uniformity `P.real {p | π p.1 p.2 ≤ k α} ≤ β`, together with nontrivial positive and negative witnesses on `ℝ` and `Fin 2`.

**Main declarations**

- `ProbabilityTheory.consonantPlausibility`, `ProbabilityTheory.consonantBelief`, `ProbabilityTheory.plausibilityLevelSet`: consonant plausibility, dual belief, and level sets.
- `ProbabilityTheory.consonantPlausibility_union_of_nonneg`, `ProbabilityTheory.consonantBelief_inter_of_nonneg`: possibility maxitivity and necessity minitivity.
- `ProbabilityTheory.possibilityCredal`, `ProbabilityTheory.exists_mem_possibilityCredal_point_mass_ge`, `ProbabilityTheory.upperProb_possibilityCredal_eq`, `ProbabilityTheory.lowerProb_possibilityCredal_eq`: Destercke--Dubois credal upper/lower envelope theorem for consonant plausibility measures.
- `ProbabilityTheory.plausibility_eq_consonantPlausibility_of_countable_range`, `ProbabilityTheory.plausibility_sublevelPRS_eq_consonantPlausibility`: consonance of nested countable and real sublevel predictive random sets.
- `ProbabilityTheory.measureReal_consonantPlausibility_le_and_mem`, `ProbabilityTheory.measureReal_consonantPlausibility_assertive_le`, `ProbabilityTheory.measureReal_consonantBelief_compl_ge_and_notMem`: passive, assertive, and dual-belief strong validity from contour super-uniformity.
- `ProbabilityTheory.consonantPlausibility_possibilityCredal_fin_two`, `ProbabilityTheory.exists_consonantPlausibility_possibilityCredal_witness`, `ProbabilityTheory.uniform_prod_additive_measure_not_strongly_valid`, `ProbabilityTheory.exists_additive_measure_not_strongly_valid`: nontrivial credal attainment and additive predictor failure witnesses.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*


### Credal Sets, Capacity Duality, Choquet Integrals, and Credal Score Calibration

`PaperLib.Statistics.InferentialModel.Credal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Credal.lean) · 36 public theorems · 9 definitions · 845 lines

Imprecise-probabilistic theory of credal sets, conjugate capacities, possibility Choquet integrals, and joint credal score calibration under standard Lean axioms, building on `upperProb`, `lowerProb`, and `upperExpectation` from `PaperLib.Probability.SublinearExpectation.Capacity` and `possibilityMeasure`, `IsPossibilityContour`, and `measureReal_sublevel_score_le` from `PaperLib.Statistics.InferentialModel.Possibility`, following P. Walley, *Statistical Reasoning with Imprecise Probabilities*, Chapman & Hall, 1991; M. C. M. Troffaes and G. de Cooman, *Lower Previsions*, Wiley, 2014; and D. Dubois and H. Prade, *Possibility Theory*, Plenum, 1988.

**Main declarations (`ProbabilityTheory.*`)**

- `dualCapacity`, `IsTwoMonotoneCapacity`, `IsTwoMonotoneCapacity.superadditive_of_disjoint`, `IsTwoMonotoneCapacity.le_dualCapacity`, `dualCapacity_possibilityMeasure_inter`, `isTwoMonotoneCapacity_dualCapacity_possibilityMeasure`: conjugate capacities, $2$-monotonicity, and necessity-measure minitivity.
- `vacuousUpperProb`, `measureCredalSet`, `measureCredalSet_vacuousUpperProb`, `upperProb_measureCredalSet_vacuousUpperProb`: vacuous prior and dominated credal sets.
- `measureCredalSet_possibilityMeasure_nonempty`, `upperProb_measureCredalSet_possibilityMeasure`, `upperExpectation_possibilityMeasure`: possibility credal nonemptiness, `upperProb` recovery, and horizontal Choquet integration for `upperExpectation`.
- `upperJointProb`, `upperJointProb_eq_upperExpectation`, `upperJointProb_prod`, `credalScoreContour`, `upperJointProb_credalScoreContour_le`, `credalConfidenceSet`, `upperJointProb_notMem_credalConfidenceSet_le`, `credalScoreContour_possibilityMeasure`: upper joint probabilities and finite-sample credal score calibration.
- `exists_not_isTwoMonotoneCapacity_lowerProb`, `exists_upperExpectation_ne_choquet_singleton`: sharpness counterexamples.

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Troffaes & de Cooman 2014](https://doi.org/10.1002/9781118762622), *Lower Previsions*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*


### Possibilistic Credal Sets, No-Sure-Loss Coherence, and Probability-to-Possibility Transforms

`PaperLib.Statistics.InferentialModel.CredalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/CredalSet.lean) · 44 public theorems · 5 definitions · 773 lines

This module develops the imprecise-probabilistic and decision-theoretic calculus of possibility contours and induced capacities on general measurable spaces:

1. **Conjugate necessity measures**: `ProbabilityTheory.conjugateNecessity` ($\mathrm{Nec}_\pi(A) = 1 - \Pi(A^c)$), monotonicity, binary intersection minitivity, dominance $\mathrm{Nec}_\pi(A) \le \Pi(A)$ under a possibility contour, and lower bounds (with exact attainment criteria) on strong and weak upper $\alpha$-cuts.
2. **Possibilistic credal sets and universal non-emptiness**: `ProbabilityTheory.possibilisticCredalSet`, conjugate lower-probability duality, convexity under measure mixtures, Dirac membership at contour maximizers, and `(possibilisticCredalSet π).Nonempty ↔ IsPossibilityContour π` proved without measurability or attainment assumptions via a telescoping countable Dirac mixture.
3. **Alpha-cut credal characterizations and Walley no-sure-loss coherence**: equivalence of credal membership with strong-cut and weak-cut confidence bounds for measurable contours, and existence of nonnegative and strictly positive outcomes for finite indicator portfolios (`ProbabilityTheory.portfolioNetPayoff`).
4. **Probability-to-possibility transform and Gaussian possibility contours**: `ProbabilityTheory.probToPossTransform`, self-membership, contour normality, comonotone credal minimality, a univariate Gaussian counterexample without comonotonicity, and `ProbabilityTheory.gaussianPossibilityContour` with its central chi-squared survival formula.

**Main declarations**

- `ProbabilityTheory.conjugateNecessity`, `ProbabilityTheory.conjugateNecessity_inter`, `ProbabilityTheory.conjugateNecessity_le_possibilityMeasure`, `ProbabilityTheory.one_sub_le_conjugateNecessity_strongCut`, `ProbabilityTheory.one_sub_le_conjugateNecessity_weakCut`.
- `ProbabilityTheory.possibilisticCredalSet`, `ProbabilityTheory.convex_possibilisticCredalSet`, `ProbabilityTheory.dirac_mem_possibilisticCredalSet`, `ProbabilityTheory.nonempty_possibilisticCredalSet_iff_isPossibilityContour`, `ProbabilityTheory.mem_possibilisticCredalSet_iff_strongCut`, `ProbabilityTheory.mem_possibilisticCredalSet_iff_weakCut`.
- `ProbabilityTheory.portfolioNetPayoff`, `ProbabilityTheory.exists_nonneg_netPayoff_of_isPossibilityContour`, `ProbabilityTheory.exists_pos_netPayoff_of_isPossibilityContour`.
- `ProbabilityTheory.probToPossTransform`, `ProbabilityTheory.gaussianPossibilityContour`, `ProbabilityTheory.self_mem_possibilisticCredalSet_probToPossTransform`, `ProbabilityTheory.possibilisticCredalSet_probToPossTransform_subset`, `ProbabilityTheory.not_forall_possibilisticCredalSet_probToPossTransform_subset_gaussian`, `ProbabilityTheory.gaussianPossibilityContour_eq_one_sub_cdf_chiSquared`.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*


### Stochastic-Dominance Efficiency, Simple Assertions, and Intersection-Hull Reduction

`PaperLib.Statistics.InferentialModel.Efficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Efficiency.lean) · 57 public theorems · 8 definitions · 891 lines

This module develops efficiency, optimality, and focal-set reduction theory for Inferential Models (IMs) following Martin, Xu, Zhang, and Liu:

1. **First-order stochastic dominance (`ProbabilityTheory.StochasticallyLe`)**: upper-tail measure comparison $\mu([z, \infty)) \le \nu([z, \infty))$ on $\mathbb{R}$, bridged on probability laws to reversed cumulative distribution function inequalities (`ProbabilityTheory.cdf`) and ordered almost-sure couplings (`TauCeti.IsCoupling`) from `TauCeti.Probability.StochasticOrder`.
2. **Stochastic-dominance efficiency, optimal predictive random sets, and simple assertions**: upper-tail sample-measure efficiency comparison (`ProbabilityTheory.IsAtLeastAsEfficient`) of random beliefs under true parameter laws (bridged on measurable belief maps to pushforward `ProbabilityTheory.StochasticallyLe`), optimal admissible predictive random sets (`ProbabilityTheory.IsOptimalPRS`), simple assertions (`ProbabilityTheory.IsSimpleAssertion`), pointwise belief dominance, and universal $a$-event probability attainment when the support contains all assertion events.
3. **Assertion-event hulls and simultaneous intersection-hull reduction**: the assertion-event hull closure operator (`ProbabilityTheory.aEventHull`, `ProbabilityTheory.aEventHullClosure`), simultaneous two-component intersection hulls (`ProbabilityTheory.interHull`), generated assertions (`ProbabilityTheory.IsGeneratedAssertion`), single-assertion and simultaneous non-straddling containment equivalences, preconnected topological reduction on disjoint open component events, and natural capacity supremum dominance.

**Main declarations**

- `ProbabilityTheory.StochasticallyLe`, `ProbabilityTheory.stochasticallyLe_iff_cdf_le`, `ProbabilityTheory.exists_isCoupling_ae_fst_le_snd_iff_stochasticallyLe`: first-order stochastic dominance on real measures bridged to reversed `cdf` comparison and `TauCeti.IsCoupling`.
- `ProbabilityTheory.IsSimpleAssertion`, `ProbabilityTheory.IsAtLeastAsEfficient`, `ProbabilityTheory.isAtLeastAsEfficient_iff_stochasticallyLe_map`, `ProbabilityTheory.IsAtLeastAsEfficient.cdf_belief_le`, `ProbabilityTheory.IsAtLeastAsEfficient.measureReal_Iic_belief_le`, `ProbabilityTheory.IsOptimalPRS`: simple assertions, upper-tail efficiency of predictive random sets, pushforward stochastic-dominance equivalence, and optimal admissible predictive random sets.
- `ProbabilityTheory.isAtLeastAsEfficient_of_forall_belief_le`, `ProbabilityTheory.belief_eq_measureReal_of_range_aEvent_subset`, `ProbabilityTheory.isOptimalPRS_of_range_aEvent_subset`: unconditional pointwise belief dominance and optimal predictive random sets attaining the universal $a$-event probability upper bound.
- `ProbabilityTheory.aEventHull`, `ProbabilityTheory.aEventHullClosure`, `ProbabilityTheory.interHull`, `ProbabilityTheory.IsGeneratedAssertion`: assertion-event hull closure operators, simultaneous intersection hulls, and generated assertions.
- `ProbabilityTheory.aEventHull_inter_subset_aEvent_union_iff`, `ProbabilityTheory.interHull_subset_aEvent_iff_of_no_straddle`, `ProbabilityTheory.interHull_subset_aEvent_iff_of_isPreconnected`, `ProbabilityTheory.sSup_measureReal_le_sSup_image_interHull`: non-straddling and preconnected topological intersection-hull reductions and capacity supremum dominance.

**Sources**: [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Martin & Liu 2013](https://doi.org/10.1080/01621459.2012.747960), *Inferential Models: A Framework for Prior-Free Posterior Probabilistic Inference*; [Martin & Liu 2014](https://doi.org/10.1111/rssb.12070), *Conditional Inferential Models: Combining Information for Prior-Free Probabilistic Inference*


### Sub-Additive Capacities, Credal Contour Specificity, and Extension-Principle Marginalization

`PaperLib.Statistics.InferentialModel.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Extension.lean) · 53 public theorems · 5 definitions · 581 lines

This module develops Choquet capacity conjugacy, credal probability--possibility compatibility, Dubois--Prade specificity of the unit linear contour, and Zadeh's extension-principle marginalization for possibilistic inferential models, building on `PaperLib.Statistics.InferentialModel.Possibility`:

1. **Normalized sub-additive capacities and conjugate lower capacities**: `ProbabilityTheory.IsNormalizedSubadditiveCapacity` and its dual lower conjugate `ProbabilityTheory.conjugateCapacity`, proving unit-interval bounds, conjugate ordering $\underline{\gamma}(B) \le \gamma(B)$, the additivity characterization of equality, preimage pullback preservation, outer probability-measure capacities, normalized sub-additivity of possibility measures induced by `ProbabilityTheory.IsPossibilityContour`, threshold equivalence `ProbabilityTheory.possibilityMeasure_le_iff`, and the simultaneous post-data uniform validity event identity `ProbabilityTheory.setOf_exists_mem_and_possibilityMeasure_le`.
2. **Credal probability--possibility compatibility and optimality of the unit linear contour**: `ProbabilityTheory.IsCompatibleContour`, the clamped unit linear contour `ProbabilityTheory.unitLinearContour` on $\mathbb{R}$, its closed-form possibility evaluation $1 - \inf K$ on nonempty subsets of $[0, 1]$, compatibility with Lebesgue measure restricted to $[0, 1]$, pointwise antitone specificity, expected area $\int_{[0, 1]} \pi_{\mathrm{lin}} = 1/2$, the Fubini expected-area lower bound $1/2$ over all nonnegative integrable Borel contours compatible on $[0, 1]$, and non-compatibility of the squared unit linear contour.
3. **Extension-principle marginalization**: Zadeh's extension-principle marginal contour `ProbabilityTheory.marginalContour` along an arbitrary feature map $\varphi : \Theta \to \Phi$, exact preimage commutation for both `ProbabilityTheory.possibilityMeasure` and its conjugate lower capacity, preservation of `ProbabilityTheory.IsPossibilityContour` without attainment assumptions, identity recovery, and functorial composition.

**Main declarations**

- `ProbabilityTheory.IsNormalizedSubadditiveCapacity`, `ProbabilityTheory.conjugateCapacity`, `ProbabilityTheory.IsPossibilityContour.isNormalizedSubadditiveCapacity_possibilityMeasure`, `ProbabilityTheory.possibilityMeasure_le_iff`, `ProbabilityTheory.setOf_exists_mem_and_possibilityMeasure_le`.
- `ProbabilityTheory.IsCompatibleContour`, `ProbabilityTheory.unitLinearContour`, `ProbabilityTheory.possibilityMeasure_unitLinearContour_eq_one_sub_sInf`, `ProbabilityTheory.isCompatibleContour_unitLinearContour`, `ProbabilityTheory.one_sub_le_of_antitoneOn_of_compatible`, `ProbabilityTheory.setIntegral_unitLinearContour_Icc`, `ProbabilityTheory.one_half_le_setIntegral_of_compatible`, `ProbabilityTheory.IsPossibilityContour.one_half_le_setIntegral_Icc`, `ProbabilityTheory.not_isCompatibleContour_sq_unitLinearContour`.
- `ProbabilityTheory.marginalContour`, `ProbabilityTheory.possibilityMeasure_marginalContour`, `ProbabilityTheory.conjugateCapacity_possibilityMeasure_marginalContour`, `ProbabilityTheory.IsPossibilityContour.marginalContour`, `ProbabilityTheory.marginalContour_comp`.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*


### False Confidence, Strict Stochastic Dominance, and Consonant Contour Immunity

`PaperLib.Statistics.InferentialModel.FalseConfidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/FalseConfidence.lean) · 66 public theorems · 7 definitions · 1,022 lines

Flags: 1 formalization caveat

This module develops the frequentist validity and false-confidence theory of general lower-probability inferential models, precise additive probability inferential models, and maxitive possibility (consonant contour) inferential models following Balch, Martin, and Ferson:

1. **False confidence and calibrated lower-probability inferential models**: `ProbabilityTheory.HasFalseConfidenceAt` and `ProbabilityTheory.HasFalseConfidence` formalize the existence of false assertions $H \not\ni \theta$ receiving high post-data lower probability $\underline{\Pi}_X(H) \ge 1 - \alpha$ with sampling probability strictly exceeding $\alpha$, paired with frequentist calibration `ProbabilityTheory.IsCalibratedLowerProbIM`, its supremum characterization over $H^c$, its equivalence with `ProbabilityTheory.IsCalibratedIM` on random-set belief functions, and immunity of calibrated models to false confidence.
2. **Strict first-order stochastic dominance and uniform-dominance false confidence**: `ProbabilityTheory.StrictStochasticallyLt` strengthens `ProbabilityTheory.StochasticallyLe` by a strict upper-tail inequality $\mu([z, \infty)) < \nu([z, \infty))$, characterized on real probability laws by both `StochasticallyLe μ ν ∧ μ ≠ ν` and reversed cumulative distribution function separation `StochasticallyLe μ ν ∧ ∃ z, cdf ν z < cdf μ z`, and implies false confidence whenever the sampling distribution of $\underline{\Pi}_X(H)$ at $\theta \notin H$ strictly dominates `TauCeti.Probability.uniformMeasure 0 1`.
3. **False Confidence Theorem for precise probability inferential models**: for any family of probability measures $x \mapsto Q_x$ assigning zero mass to $\{\theta\}$ $P_X(\theta)$-almost everywhere, the singleton complement $\{\theta\}^c$ has sampling exceedance probability $1$ at every level $\alpha \in (0, 1)$, and on any metric space (or pseudometric space with null zero-radius ball) there exists $r > 0$ such that the closed-ball complement $(\overline{B}_r(\theta))^c$ suffers from false confidence at $\theta$, specialized in particular to Markov kernels (`ProbabilityTheory.Kernel.exists_pos_hasFalseConfidenceAt_compl_closedBall`).
4. **Maxitive possibility and consonant contour inferential models**: `ProbabilityTheory.contourPlausibility` and `ProbabilityTheory.contourBelief` construct union-maxitive possibility and intersection-minitive necessity capacities from a plausibility contour $\pi$, and `ProbabilityTheory.isCalibratedLowerProbIM_contourBelief` proves frequentist calibration and universal immunity to false confidence whenever $P_X(\theta)(\{x \mid \pi_x(\theta) \le \alpha\}) \le \alpha$.

**Main declarations**

- `ProbabilityTheory.HasFalseConfidenceAt`, `ProbabilityTheory.HasFalseConfidence`, `ProbabilityTheory.IsCalibratedLowerProbIM`, `ProbabilityTheory.isCalibratedLowerProbIM_iff_sSup`, `ProbabilityTheory.isCalibratedLowerProbIM_belief_iff_isCalibratedIM`: false confidence at a false parameter, unqualified false confidence, calibrated lower-probability inferential models, supremum characterization, and belief calibration equivalence.
- `ProbabilityTheory.IsCalibratedLowerProbIM.not_hasFalseConfidenceAt`, `ProbabilityTheory.IsCalibratedLowerProbIM.not_hasFalseConfidence`, `ProbabilityTheory.IsCalibratedIM.not_hasFalseConfidenceAt_belief`, `ProbabilityTheory.IsCalibratedIM.not_hasFalseConfidence_belief`: immunity of calibrated lower-probability and random-set inferential models to false confidence.
- `ProbabilityTheory.StrictStochasticallyLt`, `ProbabilityTheory.strictStochasticallyLt_iff_stochasticallyLe_and_ne`, `ProbabilityTheory.strictStochasticallyLt_iff_stochasticallyLe_and_exists_cdf_lt`, `ProbabilityTheory.alpha_lt_measureReal_ge_of_cdf_lt`, `ProbabilityTheory.hasFalseConfidenceAt_of_strictStochasticallyLt_uniform`: strict first-order stochastic dominance and false confidence from strict dominance over $\mathrm{Unif}(0, 1)$.
- `ProbabilityTheory.measureReal_compl_singleton_ge_eq_one_of_ae_singleton_eq_zero`, `ProbabilityTheory.hasFalseConfidenceAt_compl_singleton_of_ae_singleton_eq_zero`, `ProbabilityTheory.hasFalseConfidenceAt_compl_singleton_of_nullSingletonClass`, `ProbabilityTheory.exists_pos_hasFalseConfidenceAt_compl_closedBall`, `ProbabilityTheory.Kernel.exists_pos_hasFalseConfidenceAt_compl_closedBall`: singleton-complement and positive-radius closed-ball-complement False Confidence Theorems for precise probability inferential models and Markov kernels.
- `ProbabilityTheory.contourPlausibility`, `ProbabilityTheory.contourPlausibility_union`, `ProbabilityTheory.contourBelief`, `ProbabilityTheory.contourBelief_inter`, `ProbabilityTheory.isCalibratedLowerProbIM_contourBelief`, `ProbabilityTheory.not_hasFalseConfidence_contourBelief`: maxitive contour plausibility, minitive consonant belief, frequentist validity, and false-confidence immunity.

**Sources**: [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Balch, Martin & Ferson 2019](https://doi.org/10.1098/rspa.2018.0565), *Satellite conjunction analysis and the false confidence theorem*


### Possibility Contours, Possibility Measures, Score Calibration, and Bayes-Factor E-Variables

`PaperLib.Statistics.InferentialModel.Possibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/Possibility.lean) · 76 public theorems · 8 definitions · 1,202 lines

Flags: 2 formalization caveats

This module extends `PaperLib.Statistics.InferentialModel` with possibility-theoretic inference, general CDF score calibration, supremum contours across model equivalence classes, and prior-mixture Bayes factors bridged to e-variables:

1. **Possibility contours and possibility measures**: `ProbabilityTheory.IsPossibilityContour` ($\pi : \Theta \to [0, 1]$ with $\sup_\theta \pi(\theta) = 1$), induced maxitive outer-measure-like capacities `ProbabilityTheory.possibilityMeasure` ($\Pi(A) = \sup_{\theta \in A} \pi(\theta)$), finite/countable maxitivity, subadditivity, the complement non-additivity bound $1 \le \Pi(A) + \Pi(A^c)$, and relative likelihood normalization `ProbabilityTheory.relativeContour`.
2. **Arbitrary-measure CDF and score calibration**: `MeasureTheory.Measure.measureReal_cdf_le_le` proves $\mu^{\mathrm{r}}(\{t \mid F_\mu(t) \le \alpha\}) \le \alpha$ for **every** probability measure $\mu$ on $\mathbb{R}$ (allowing arbitrary atoms) and every $\alpha \ge 0$, yielding the pushforward score sublevel inequality `ProbabilityTheory.measureReal_sublevel_score_le`.
3. **Score-calibrated possibility contours and model-class suprema**: `ProbabilityTheory.scoreContour` ($\pi_x(\theta) = (P_\theta)^{\mathrm{r}}(\{x' \mid S(x', \theta) \le S(x, \theta)\})$) and `ProbabilityTheory.supScoreContour` ($\pi_x(\theta \mid \mathcal{M}) = \sup_{m \in \mathcal{M}} \pi_x^{(m)}(\theta)$), proving contour normality under MLE attainment, uniform hypothesis-test and simultaneous assertion-family calibration, confidence-region coverage (`ProbabilityTheory.IsConfidenceRegion`), and invariance under finite convex mixtures of sampling measures.
4. **Prior-mixture Bayes factors and e-variable calibration**: `ProbabilityTheory.bayesFactorENNReal`, `ProbabilityTheory.invBayesFactor`, and `ProbabilityTheory.truncBayesFactor` for general parametric densities $p_\theta$ against a $\sigma$-finite dominating measure $\mu$ and prior probability measure $Q$, proving proportionality invariance, exact integral evaluation $\int \eta_Q(X, \theta)^{-1}\,\mathrm{d}P_\theta = P_Q(\{x \mid 0 < p_\theta(x)\}) \le 1$, e-variable membership (`ProbabilityTheory.IsEVariable`), Markov tail calibration for all $\alpha \ge 0$, truncated contour normality under finite positive marginal density, and the variational infimum identity $\inf_Q \eta_Q(x, \theta) = p_\theta(x) / \sup_\vartheta p_\vartheta(x)$.

**Main declarations**

- `ProbabilityTheory.IsPossibilityContour`, `ProbabilityTheory.possibilityMeasure`, `ProbabilityTheory.relativeContour`, `ProbabilityTheory.possibilityMeasure_iUnion_nat`, `ProbabilityTheory.one_le_possibilityMeasure_add_compl`.
- `MeasureTheory.Measure.measureReal_cdf_le_le`, `ProbabilityTheory.measureReal_sublevel_score_le`.
- `ProbabilityTheory.scoreContour`, `ProbabilityTheory.isPossibilityContour_scoreContour`, `ProbabilityTheory.measureReal_scoreContour_le`, `ProbabilityTheory.measureReal_possibilityMeasure_scoreContour_le`, `ProbabilityTheory.isConfidenceRegion_scoreContour`.
- `ProbabilityTheory.supScoreContour`, `ProbabilityTheory.isPossibilityContour_supScoreContour`, `ProbabilityTheory.supScoreContour_measureReal_le`, `ProbabilityTheory.supScoreContour_possibilityMeasure_le`, `ProbabilityTheory.isConfidenceRegion_supScoreContour`, `ProbabilityTheory.measureReal_finset_mixture_le_supScoreContour`.
- `ProbabilityTheory.bayesFactorENNReal`, `ProbabilityTheory.invBayesFactor`, `ProbabilityTheory.truncBayesFactor`, `ProbabilityTheory.integral_invBayesFactor_withDensity`, `ProbabilityTheory.isEVariable_invBayesFactor`, `ProbabilityTheory.measureReal_bayesFactorENNReal_le`, `ProbabilityTheory.isPossibilityContour_truncBayesFactor`, `ProbabilityTheory.iInf_bayesFactorENNReal_eq`.
- Positive, negative, and sharpness witnesses: `ProbabilityTheory.exists_isPossibilityContour`, `ProbabilityTheory.exists_not_isPossibilityContour`, `ProbabilityTheory.exists_measureReal_cdf_le_lt`, `ProbabilityTheory.exists_not_isPossibilityContour_scoreContour`.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Martin & Liu 2015](https://openalex.org/W2260544555), *Inferential Models: Reasoning with Uncertainty*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*


### Sub-Possibility and Normal Possibility Contours, Capacities, and Walley Coherence

`PaperLib.Statistics.InferentialModel.PossibilityContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/PossibilityContour.lean) · 47 public theorems · 5 definitions · 413 lines

Flags: 1 formalization caveat

This module develops sub-possibility contours, normal possibility contours, maxitive upper possibility and dual necessity capacities, and Walley's finite-sum coherence inequality within `ProbabilityTheory`:

1. **Sub-possibility and normal possibility contours**: `IsSubPossibilityContour` and `IsNormalPossibilityContour`, boundedness and supremum characterizations, sufficient point attainment `isNormalPossibilityContour_of_eq_one`, and the sub-normal supremum dichotomy `not_isNormalPossibilityContour_iff_sSup_lt_one`.
2. **Upper and lower possibility capacities**: `possUpperProb` and `possLowerProb`, empty/singleton/ universal evaluations, arbitrary indexed union maxitivity `possUpperProb_iUnion`, dual intersection minitivity `possLowerProb_iInter`, and Walley's finite-sum avoiding-sure-loss inequality `zero_le_iSup_sum_possUpperProb_sub_indicator`.

**Main declarations**

- `ProbabilityTheory.IsSubPossibilityContour`, `ProbabilityTheory.IsNormalPossibilityContour`, `ProbabilityTheory.isNormalPossibilityContour_of_eq_one`, `ProbabilityTheory.not_isNormalPossibilityContour_iff_sSup_lt_one`.
- `ProbabilityTheory.possUpperProb`, `ProbabilityTheory.possLowerProb`, `ProbabilityTheory.possUpperProb_union`, `ProbabilityTheory.possUpperProb_iUnion`, `ProbabilityTheory.possLowerProb_inter`, `ProbabilityTheory.possLowerProb_iInter`, `ProbabilityTheory.max_possUpperProb_compl_eq_one`, `ProbabilityTheory.possLowerProb_le_possUpperProb`, `ProbabilityTheory.exists_sum_possUpperProb_add_sub_indicator_nonneg`, `ProbabilityTheory.zero_le_iSup_sum_possUpperProb_sub_indicator`, `ProbabilityTheory.exists_isSubPossibilityContour_not_isNormalPossibilityContour`.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*


### Dominated Possibilistic Credal Sets and Dimension-Free Envelope Duality

`PaperLib.Statistics.InferentialModel.PossibilityCredal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/PossibilityCredal.lean) · 18 public theorems · 5 definitions · 464 lines

This module develops dominated credal sets `possCredalSet q` on arbitrary measurable spaces (without topological or Polish-space assumptions) on top of `PaperLib.Statistics.InferentialModel.PossibilityContour`:

1. **Dominated credal set and sublevel p-value characterization**: `possCredalSet`, convexity `convex_possCredalSet`, and the Couso–Montes–Moral / Dubois–Prade sublevel characterization `mem_possCredalSet_iff_sublevel`.
2. **Dimension-free nonemptiness and exact envelope duality**: rescaled tail contours `rescaledContour`, dyadic tail probability mixtures, the nonemptiness dichotomy `nonempty_possCredalSet_iff`, pointwise Dirac–tail attainment `exists_mem_possCredalSet_dirac_part`, and exact recovery of upper and lower probabilities `upperProb_possCredalSet` and `lowerProb_possCredalSet`.

**Main declarations**

- `ProbabilityTheory.possCredalSet`, `ProbabilityTheory.convex_possCredalSet`, `ProbabilityTheory.mem_possCredalSet_iff_sublevel`.
- `ProbabilityTheory.rescaledContour`, `ProbabilityTheory.isNormalPossibilityContour_rescaledContour`, `ProbabilityTheory.exists_mem_possCredalSet_dirac_part`, `ProbabilityTheory.exists_mem_possCredalSet_le_measureReal`, `ProbabilityTheory.nonempty_possCredalSet_iff`, `ProbabilityTheory.nonempty_possCredalSet_of_isNormalPossibilityContour`, `ProbabilityTheory.upperProb_possCredalSet`, `ProbabilityTheory.lowerProb_possCredalSet`, `ProbabilityTheory.exists_credal_ne_possCredalSet_finThree`.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*


### Zadeh Extension Principle and Probability-to-Possibility Transform

`PaperLib.Statistics.InferentialModel.PossibilityTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/InferentialModel/PossibilityTransform.lean) · 17 public theorems · 2 definitions · 288 lines

This module develops Zadeh's extension principle `extContour` and the probability-to-possibility transform `probToPossContour` on top of `PaperLib.Statistics.InferentialModel.PossibilityCredal`:

1. **Zadeh extension principle**: `extContour h q`, fiber dominance `le_extContour_apply`, preimage identities `possUpperProb_extContour` and `possLowerProb_extContour`, normalization preservation `isNormalPossibilityContour_extContour`, and credal pushforward invariance `map_mem_possCredalSet_extContour`.
2. **Probability-to-possibility transform**: `probToPossContour P f`, unconditional normalization without atomlessness or boundedness (`isNormalPossibilityContour_probToPossContour`), credal membership `mem_possCredalSet_probToPossContour`, and comonotonic minimality `probToPossContour_le_of_mem_possCredalSet` and `possCredalSet_probToPossContour_subset`.

**Main declarations**

- `ProbabilityTheory.extContour`, `ProbabilityTheory.isSubPossibilityContour_extContour`, `ProbabilityTheory.isNormalPossibilityContour_extContour`, `ProbabilityTheory.le_extContour_apply`, `ProbabilityTheory.possUpperProb_extContour`, `ProbabilityTheory.possLowerProb_extContour`, `ProbabilityTheory.map_mem_possCredalSet_extContour`.
- `ProbabilityTheory.probToPossContour`, `ProbabilityTheory.isNormalPossibilityContour_probToPossContour`, `ProbabilityTheory.mem_possCredalSet_probToPossContour`, `ProbabilityTheory.probToPossContour_le_of_mem_possCredalSet`, `ProbabilityTheory.possCredalSet_probToPossContour_subset`, `ProbabilityTheory.exists_nontrivial_probToPossContour_bool`.

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*


