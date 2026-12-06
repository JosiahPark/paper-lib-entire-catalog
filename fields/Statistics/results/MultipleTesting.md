# Multiple Testing

Area `PaperLib.Statistics.MultipleTesting` of DeepMind's PaperLib: 21 modules, 1,010 public theorems, 177 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BenjaminiHochberg` | 17 | Benjamini--Hochberg FDR Control and Expected False-Discovery Bounds |
| `Bonferroni` | 30 | Bonferroni Procedure, Family-Wise Error Rate Control, and Step-Up Domination |
| `ChiSquaredMax` | 43 | Survival Functions for Maxima of Independent Chi-Squared Variables and Tail Orders |
| `ClosedTesting` | 82 | Subadditive Interpolation, Coherent Envelopes, and Closed Testing |
| `ConditionalSignFlip` | 22 | Conditional Null Sign-Flip Invariance for Knockoff Statistics |
| `Dagger` | 62 | Harmonic Reshaping, Benjamini--Yekutieli Step-Up, and DAGGER Multiple Testing |
| `EValue` | 112 | E-Value Multiple Testing: Familywise Error Rate, e-BH, and Closed e-BH |
| `Graphical` | 42 | Graphical Multiple Testing Procedures and Weighted Bonferroni Subgraphs |
| `HeterogeneousStepUp` | 44 | Inversion Envelopes, Nested Reference Families, Simes's Inequality, and Heterogeneous Step-Up FDR |
| `HigherCriticism/AntiConcentration` | 12 | Anti-Concentration and Null Upper Tail of the Higher Criticism Statistic |
| `HigherCriticism/Basic` | 77 | Donoho--Jin Higher Criticism Statistic and Asymptotic Powerlessness |
| `KnockoffControl` | 16 | Knockoff+ FDR Control Under Conditional Null Sign Flips |
| `KnockoffFilter` | 50 | Model-X Knockoffs, Antisymmetric Statistics, and Conditional Rademacher Exchangeability |
| `KnockoffThreshold` | 82 | Knockoff+ Thresholds and Mirror `p`-Value Procedures |
| `Knockoffs` | 14 | Knockoff+ Supermartingale and Finite-Sample False Discovery Rate Control |
| `PRDS` | 26 | Positive Regression Dependence on a Subset (PRDS) and Step-Up Inverse-Moment Bounds |
| `ReferenceFamily` | 84 | Simultaneous False-Discovery Envelopes, Reference Families, and Forest Duality |
| `RomanoWolf` | 23 | Generalized Familywise Error Rate (`k-FWER`) and Romano–Wolf Step-Down Procedure |
| `SimesHommel` | 57 | Simes's Inequality, Hommel's Factor, and All-Resolutions Inference Envelopes |
| `StepDownMax` | 49 | Westfall--Young Step-Down Max-T Multiple Testing and Asymptotic FWER Control |
| `StepUp` | 66 | Error Proportions, Linear Step-Up Procedures, and Benjamini--Hochberg Rejection Sets |

### Benjamini--Hochberg FDR Control and Expected False-Discovery Bounds

`PaperLib.Statistics.MultipleTesting.BenjaminiHochberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/BenjaminiHochberg.lean) · 17 public theorems · 4 definitions · 881 lines

Reusable Layer 3 multiple testing theory for the Benjamini--Hochberg linear step-up procedure, building on `PaperLib.Statistics.MultipleTesting.StepUp`:

1. **Benjamini--Hochberg FDR control and exact uniform identity**: the super-uniform FDR upper bound (`Statistics.integral_bh_fdp_le`, `Statistics.fdr_bhRejectionSet_le`) and the exact uniform `[0, 1]` FDR identity (`Statistics.integral_bh_fdp_eq`, `Statistics.fdr_bhRejectionSet_eq`), together with `iIndepFun` specializations.
2. **Expected false-discovery bound**: for `α ∈ [0, 1)` and mutually independent super-uniform null `p`-values on `I₀`, `Statistics.integral_card_bhRejectionSet_inter_le` proves `∫ x, #(bhRejectionSet α (P · x) ∩ I₀) ∂μ ≤ α / (1 - α) * #I₀ᶜ + α / (1 - α) ^ 2`.
3. **Non-vacuity witness**: an explicit `[Nontrivial]` two-hypothesis model on `Fin 2 → ℝ` with independent uniform `[0, 1]` `p`-values satisfying all hypotheses of the exact BH FDR identity.

**Main declarations**

- `Statistics.integral_bh_fdp_le`, `Statistics.fdr_bhRejectionSet_le`, `Statistics.integral_bh_fdp_le_of_iIndepFun`, `Statistics.fdr_bhRejectionSet_le_of_iIndepFun`.
- `Statistics.integral_bh_fdp_eq`, `Statistics.fdr_bhRejectionSet_eq`, `Statistics.integral_bh_fdp_eq_of_iIndepFun`, `Statistics.fdr_bhRejectionSet_eq_of_iIndepFun`.
- `Statistics.integral_card_bhRejectionSet_inter_le`, `Statistics.integral_falseDiscoveries_bhRejectionSet_le`, `Statistics.integral_card_bhRejectionSet_inter_le_of_iIndepFun`.
- `Statistics.uniformUnitIntervalMeasure`, `Statistics.bhUniformWitnessMeasure`, `Statistics.bhUniformWitness_fdr_eq`.

**Literature-linked results**

- *theorem, exact match* — Benjamini–Hochberg FDR upper bound FDR ≤ (m_0 / m) α for independent super-uniform null p-values and exact equality under Uniform(0,1) nulls. (9 declarations; Benjamini & Hochberg 1995; Benjamini & Yekutieli 2001; Lehmann & Romano 2005)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Shao 2003](https://doi.org/10.1007/b97553), *Mathematical Statistics*; [Benjamini & Hochberg 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x), *Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*; [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*


### Bonferroni Procedure, Family-Wise Error Rate Control, and Step-Up Domination

`PaperLib.Statistics.MultipleTesting.Bonferroni` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/Bonferroni.lean) · 30 public theorems · 2 definitions · 661 lines

Reusable multiple-testing theory for the single-step Bonferroni procedure, family-wise error rate (`Statistics.fwer`) Boole union-bound control, deterministic and probabilistic power domination of Bonferroni by the Benjamini--Hochberg linear step-up procedure, asymptotic full-discovery consistency of both procedures, and concrete `[Nontrivial]` separation witnesses on `Fin 2`.

**Main declarations**

- `Statistics.bonferroniThreshold`, `Statistics.bonferroniThreshold_eq_bhThreshold_one`, `Statistics.bonferroniThreshold_le_bhThreshold`.
- `Statistics.bonferroniRejectionSet`, `Statistics.mem_bonferroniRejectionSet_iff`, `Statistics.bonferroniRejectionSet_mono_level`, `Statistics.bonferroniRejectionSet_anti_pvalues`, `Statistics.measurable_bonferroniRejectionSet`.
- `Statistics.fwer_eq_measureReal_exists_trueNulls`, `Statistics.fwer_bonferroniRejectionSet_le_card_div`, `Statistics.fwer_bonferroniRejectionSet_le`.
- `Statistics.bonferroniRejectionSet_subset_bhRejectionSet`, `Statistics.trueDiscoveries_bonferroni_le_bh`, `Statistics.falseNonDiscoveries_bh_le_bonferroni`, `Statistics.prob_subset_bonferroniRejectionSet_le_bh`, `Statistics.prob_exists_notMem_bonferroniRejectionSet_le_sum`, `Statistics.prob_subset_bonferroniRejectionSet_ge_one_sub_sum`, `Statistics.prob_subset_bhRejectionSet_ge_one_sub_sum`, `Statistics.tendsto_prob_subset_bonferroniRejectionSet_one`, `Statistics.tendsto_prob_subset_bhRejectionSet_one`, `Statistics.tendsto_prob_subset_bonferroniRejectionSet_one_const`, `Statistics.tendsto_prob_subset_bhRejectionSet_one_const`.
- `Statistics.bonferroniWitness_strict_subset`, `Statistics.exists_fwer_bonferroni_le_and_lt_bh`.

**Literature-linked results**

- *theorem, exact match* — FWER control via Boole's union bound and inclusion/power domination of Bonferroni by the Benjamini–Hochberg step-up procedure. (6 declarations; Dunn 1961; Lehmann & Romano 2005; Benjamini & Hochberg 1995)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Shao 2003](https://doi.org/10.1007/b97553), *Mathematical Statistics*; [Dunn 1961](https://doi.org/10.1080/01621459.1961.10482090), *Multiple Comparisons Among Means*; [Benjamini & Hochberg 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x), *Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*


### Survival Functions for Maxima of Independent Chi-Squared Variables and Tail Orders

`PaperLib.Statistics.MultipleTesting.ChiSquaredMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/ChiSquaredMax.lean) · 43 public theorems · 5 definitions · 838 lines

Flags: 1 formalization caveat

Reusable multiple testing and extreme-value theory for the upper tail of the maximum of independent chi-squared random variables with two degrees of freedom, its Gumbel approximation, threshold-based false discovery rate cutoffs, and uniform tail-order bounds:

1. **Exact chi-squared maximum survival function and quantile**: `Statistics.chiSqTwoMaxSurvival` defines `G_d(t) = 1 - (1 - exp (-max 0 t / 2)) ^ d` together with positivity, monotonicity, continuity, tail decay, and its exact inverse `Statistics.chiSqTwoMaxQuantile`.
2. **Gumbel approximation and elementary reciprocal bounds**: `Statistics.gumbelMaxSurvival`, the elementary inequality `Statistics.one_add_pow_le_inv_one_sub_mul`, the reciprocal survival bound `Statistics.inv_chiSqTwoMaxSurvival_le`, and the two-sided logarithmic scaling bounds `Statistics.mul_chiSqTwoMaxSurvival_two_log_bounds`.
3. **Exact distribution theorem**: `Statistics.measureReal_max_ge_eq_chiSqTwoMaxSurvival` identifies the upper-tail probability of the maximum of `d` independent `χ²₂`-distributed random variables with `Statistics.chiSqTwoMaxSurvival d t`, proved via `TauCeti.Probability.chiSquaredMeasure_two` and `TauCeti.Probability.measureReal_setOf_max_le_iid`.
4. **Threshold FDR cutoff and FDP factorization**: `Statistics.thresholdFdrCutoff`, its basic interval and optimality properties, and its factorization link with `Statistics.fdp` and `Statistics.fdr`.
5. **Uniform tail-order calculus**: `ProbabilityTheory.IsTailOrder` and closure under monotonicity, negation, addition, multiplication, and deterministic shifts, together with non-vacuity witnesses.

**Main definitions**

- `Statistics.chiSqTwoMaxSurvival`: survival function of the maximum of `d` independent `χ²₂` random variables.
- `Statistics.chiSqTwoMaxQuantile`: upper `α`-quantile inverse to `Statistics.chiSqTwoMaxSurvival`.
- `Statistics.gumbelMaxSurvival`: Gumbel extreme-value survival approximation.
- `Statistics.thresholdFdrCutoff`: threshold-based multiple testing FDR cutoff.
- `ProbabilityTheory.IsTailOrder`: uniform tail-order predicate for sequences of random variables.

**Main results**

- `Statistics.chiSqTwoMaxSurvival_antitone`, `Statistics.strictAntiOn_chiSqTwoMaxSurvival`, `Statistics.continuous_chiSqTwoMaxSurvival`, `Statistics.tendsto_chiSqTwoMaxSurvival_atTop`, `Statistics.chiSqTwoMaxSurvival_quantile`, `Statistics.chiSqTwoMaxSurvival_le_iff_quantile_le`.
- `Statistics.gumbelMaxSurvival_eq`, `Statistics.gumbelMaxSurvival_le_chiSqTwoMaxSurvival`.
- `Statistics.one_add_pow_le_inv_one_sub_mul`, `Statistics.chiSqTwoMaxSurvival_le_mul_exp`, `Statistics.inv_chiSqTwoMaxSurvival_le`, `Statistics.mul_chiSqTwoMaxSurvival_two_log_bounds`, `Statistics.half_le_mul_chiSqTwoMaxSurvival_two_log`.
- `Statistics.measureReal_max_ge_eq_chiSqTwoMaxSurvival_of_fintype`, `Statistics.measureReal_max_ge_eq_chiSqTwoMaxSurvival`.
- `Statistics.thresholdFdrCutoff_nonneg`, `Statistics.thresholdFdrCutoff_le_upper`, `Statistics.thresholdFdrCutoff_le_of_mem`, `Statistics.fdp_eq_ratio_mul_est`, `Statistics.fdp_le_mul_of_est_div_le`, `Statistics.fdr_le_of_ae_fdp_le`.
- `ProbabilityTheory.IsTailOrder.mono`, `ProbabilityTheory.IsTailOrder.neg`, `ProbabilityTheory.IsTailOrder.add`, `ProbabilityTheory.IsTailOrder.mul`, `ProbabilityTheory.IsTailOrder.add_const`.

**Literature-linked results**

- *theorem, exact match* — Exact tail law of max of independent chi^2_2 statistics, Gumbel comparison, 2 log m scaling bounds, and threshold-cutoff FDP/FDR inequalities. (6 declarations; Leadbetter, Lindgren & Rootzén 1983; de Haan & Ferreira 2006; Storey, Taylor & Siegmund 2004)

**Sources**: [Leadbetter, Lindgren & Rootzén 1983](https://doi.org/10.1007/978-1-4612-5449-2), *Extremes and Related Properties of Random Sequences and Processes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Gumbel 1958](https://doi.org/10.7312/gumb92958), *Statistics of Extremes*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Storey 2002](https://doi.org/10.1111/1467-9868.00346), *A Direct Approach to False Discovery Rates*; [Storey, Taylor & Siegmund 2004](https://doi.org/10.1111/j.1467-9868.2004.00439.x), *Strong Control, Conservative Point Estimation and Simultaneous Conservative Consistency of False Discovery Rates: A Unified Approach*


### Subadditive Interpolation, Coherent Envelopes, and Closed Testing

`PaperLib.Statistics.MultipleTesting.ClosedTesting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/ClosedTesting.lean) · 82 public theorems · 7 definitions · 913 lines

Deterministic and frequentist theory of false-discovery confidence envelopes in multiple hypothesis testing on a finite hypothesis index type `ι` (`[Fintype ι] [DecidableEq ι]`):

1. **Goeman–Hemerik–Solari subadditive interpolation operator and coherence**: `Statistics.ghsOp` maps `V : Finset ι → ℕ` to `S ↦ min_{U : Finset ι} (V U + V (S \ U))`, and `Statistics.IsCoherentEnvelope V` asserts `ghsOp V = V`. Under `V ∅ = 0`, we prove the three-way Goeman–Hemerik–Solari `List.TFAE` equivalence between coherence, disjoint monotonicity and subadditivity, and full monotonicity and subadditivity, together with coherence of `jerBound` and `dbnrBound` and sharpness witnesses for `V ∅ = 0` and non-idempotence of `ghsOp`.
2. **Iterated subadditive stabilization (Xu–Solari–Goeman)**: `Statistics.xsgOp V` iterates `ghsOp` by `∑ S, V S` steps, stabilizing under `V ∅ = 0` to the greatest coherent minorant of `V`, agreeing with every fixed iterate, and preserving simultaneous `1 - α` confidence-envelope coverage (`IsConfidenceEnvelope.ghsOp`, `IsConfidenceEnvelope.xsgOp`).
3. **Closed testing envelopes and simultaneous coverage**: `Statistics.supersetFinset`, `Statistics.IsLocalTestFamily`, `Statistics.closedTestingBound`, and `Statistics.IsClosedTestingEnvelope` formalize the Marcus–Peritz–Gabriel and Goeman–Solari closed testing envelope `S ↦ max_{A ⊆ S} { #A | min_{U ⊇ A} φ U = 0 }`, its coherence, attainment, representation equivalences, simultaneous `1 - α` coverage (`Statistics.closedTestingBound_coverage`, `Statistics.isConfidenceEnvelope_closedTestingBound`), and nontrivial witnesses (including a coherent cardinality-bounded envelope on `Fin 3` admitting no closed testing representation).

**Main declarations**

- `Statistics.ghsOp`, `Statistics.ghsOp_def`, `Statistics.ghsOp_le_add`, `Statistics.exists_eq_ghsOp`, `Statistics.ghsOp_eq_inf'_powerset_of_monotone`, `Statistics.ghsOp_le_self_of_apply_empty_eq_zero`, `Statistics.ghsOp_empty_of_apply_empty_eq_zero`, `Statistics.ghsOp_mono`, `Statistics.ghsOp_le_card_of_le_card`, `Statistics.IsCoherentEnvelope`, `Statistics.isCoherentEnvelope_def`, `Statistics.isCoherentEnvelope_iff`, `Statistics.IsCoherentEnvelope.ghsOp_eq`, `Statistics.isCoherentEnvelope_tfae`, `Statistics.isCoherentEnvelope_iff_disjoint_le_and_union_le`, `Statistics.isCoherentEnvelope_iff_monotone_and_subadditive`, `Statistics.isCoherentEnvelope_jerBound`, `Statistics.isCoherentEnvelope_dbnrBound`, `Statistics.isCoherentEnvelope_falseDiscoveries`, `Statistics.exists_monotone_subadditive_not_isCoherentEnvelope`, `Statistics.exists_isCoherentEnvelope_not_monotone`, `Statistics.exists_ghsOp_not_idempotent`.
- `Statistics.xsgOp`, `Statistics.xsgOp_def`, `Statistics.iterate_ghsOp_apply_empty`, `Statistics.iterate_ghsOp_antitone`, `Statistics.isCoherentEnvelope_xsgOp`, `Statistics.iterate_ghsOp_eq_xsgOp_of_ge`, `Statistics.iterate_ghsOp_eq_xsgOp_of_fixed`, `Statistics.xsgOp_le_self`, `Statistics.xsgOp_le_ghsOp`, `Statistics.le_xsgOp_of_isCoherentEnvelope`, `Statistics.xsgOp_mono`, `Statistics.xsgOp_idem`, `Statistics.IsConfidenceEnvelope.ghsOp`, `Statistics.IsConfidenceEnvelope.xsgOp`.
- `Statistics.supersetFinset`, `Statistics.mem_supersetFinset_iff`, `Statistics.self_mem_supersetFinset`, `Statistics.supersetFinset_nonempty`, `Statistics.IsLocalTestFamily`, `Statistics.isLocalTestFamily_iff`, `Statistics.isLocalTestFamily_iff_eq_zero_or_one`, `Statistics.closedTestingBound`, `Statistics.closedTestingBound_def`, `Statistics.inf'_supersetFinset_eq_zero_iff`, `Statistics.IsLocalTestFamily.inf'_supersetFinset_eq_one_iff`, `Statistics.closedTestingBound_eq_sup_exists_superset`, `Statistics.closedTestingBound_empty`, `Statistics.closedTestingBound_le_card`, `Statistics.closedTestingBound_mono`, `Statistics.closedTestingBound_union_le`, `Statistics.isCoherentEnvelope_closedTestingBound`, `Statistics.exists_subset_eq_closedTestingBound_of_exists_eq_zero`, `Statistics.IsClosedTestingEnvelope`, `Statistics.isClosedTestingEnvelope_iff`, `Statistics.isClosedTestingEnvelope_iff_exists`, `Statistics.isClosedTestingEnvelope_iff_exists_normalized`, `Statistics.IsClosedTestingEnvelope.isCoherentEnvelope`, `Statistics.IsClosedTestingEnvelope.le_card`, `Statistics.closedTestingBound_coverage`, `Statistics.isConfidenceEnvelope_closedTestingBound`, `Statistics.exists_isCoherentEnvelope_le_card_not_isClosedTestingEnvelope`.

**Literature-linked results**

- *theorem, exact match* — Equivalences of envelope coherence, stabilization to a coherent envelope, simultaneous (1 - α) coverage of closed testing envelopes, and strictness witness. (7 declarations; Marcus, Peritz & Gabriel 1976; Goeman & Solari 2011; Goeman, Hemerik & Solari 2021)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Goeman, Hemerik & Solari 2021](https://doi.org/10.1214/20-aos1999), *Only closed testing procedures are admissible for controlling false discovery proportions*; [Marcus, Peritz & Gabriel 1976](https://doi.org/10.1093/biomet/63.3.655), *On Closed Testing Procedures with Special Reference to Ordered Analysis of Variance*; [Goeman & Solari 2011](https://doi.org/10.1214/11-sts356), *Multiple Testing for Exploratory Research*


### Conditional Null Sign-Flip Invariance for Knockoff Statistics

`PaperLib.Statistics.MultipleTesting.ConditionalSignFlip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/ConditionalSignFlip.lean) · 22 public theorems · 7 definitions · 431 lines

Foundational probability and measurability theory for the Barber--Candes (2015) conditional null sign-flip property (`Statistics.HasCondNullSignFlips`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Coordinate sign-flip operator and conditioning observable**: `Statistics.flipSigns`, `Statistics.knockoffCondObservable`, and `Statistics.knockoffCondMeasurableSpace` generating `\mathcal{G} = \sigma(|W|, W_{H₀ᶜ})`.
2. **Active and positive null coordinate sets**: `Statistics.nonzeroNulls` and `Statistics.posNulls`, together with sign-flip equivariance identities.
3. **Conditional null sign-flip invariance**: `Statistics.HasCondNullSignFlips` and its exact equivalence `Statistics.hasCondNullSignFlips_iff_map_flipSigns` with invariance of the joint law of `W` under flipping signs on arbitrary subsets `T ⊆ H₀`, plus the marginal half-coin lemma `Statistics.HasCondNullSignFlips.measure_pos_eq_half`.

**Main declarations**

- `Statistics.flipSigns`, `Statistics.knockoffCondObservable`, `Statistics.knockoffCondMeasurableSpace`.
- `Statistics.nonzeroNulls`, `Statistics.posNulls`.
- `Statistics.HasCondNullSignFlips`, `Statistics.hasCondNullSignFlips_iff_map_flipSigns`, `Statistics.HasCondNullSignFlips.map_flipSigns`, `Statistics.HasCondNullSignFlips.measure_pos_eq_half`.

**Literature-linked results**

- *theorem, exact match* — Distributional sign-flip invariance characterization and conditional probability 1/2 for positive nonzero null knockoff statistics. (3 declarations; Barber & Candès 2015)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Barber & Candès 2015](https://doi.org/10.1214/15-aos1337), *Controlling the false discovery rate via knockoffs*


### Harmonic Reshaping, Benjamini--Yekutieli Step-Up, and DAGGER Multiple Testing

`PaperLib.Statistics.MultipleTesting.Dagger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/Dagger.lean) · 62 public theorems · 15 definitions · 1,003 lines

Multiple hypothesis testing under arbitrary dependence via Blanchard--Roquain harmonic reshaping, the Benjamini--Yekutieli linear step-up procedure, and the top-down DAGGER procedure on finite layered directed acyclic graphs:

1. **Blanchard--Roquain harmonic reshaping**: positivity and bounds for `harmonic n` in `ℝ` (`Statistics.harmonic_nonneg`, `Statistics.harmonic_pos`, `Statistics.one_le_harmonic`), single-coordinate reshaped expectation control (`Statistics.integral_div_card_le_of_reshaped`), and weighted FDR bounds (`Statistics.reshapedFdr_le`, `Statistics.reshapedFdr_le_of_sum_le_one`).
2. **Benjamini--Yekutieli step-up procedure**: harmonic-rescaled critical thresholds, counts, and rejection sets (`Statistics.byThreshold`, `Statistics.byCount`, `Statistics.byRejectionSet`), inclusion in `Statistics.bhRejectionSet`, measurability, and arbitrary-dependence FDR control (`Statistics.fdr_byRejectionSet_le`, `Statistics.fdr_byRejectionSet_le_level`).
3. **DAGGER sequential testing on finite layered DAGs**: `Statistics.LayeredDAG`, leaf-flow and normalized weights (`Statistics.dagLeafWeight`, `Statistics.dagNormWeight`), layer-by-layer monotone pruning (`Statistics.daggerCandidates`, `Statistics.daggerPruneStep`, `Statistics.daggerLevelStep`, `Statistics.daggerPrefix`, `Statistics.daggerWeightedRejectionSet`, `Statistics.daggerRejectionSet`), fixed-point stabilization, ancestor heredity, measurability, and FDR control (`Statistics.fdr_daggerWeightedRejectionSet_le`, `Statistics.fdr_daggerRejectionSet_le`).
4. **Non-vacuity witness**: a 3-node 2-level DAG on `Fin 3` (`Statistics.daggerWitnessDAG`, `Statistics.daggerWitness_fdr_le`) demonstrating partial rejection, ancestor gating, and FDR control under comonotonic (perfectly dependent) superuniform null `p`-values.

**Main declarations**

- `Statistics.harmonic_nonneg`, `Statistics.harmonic_pos`, `Statistics.one_le_harmonic`, `Statistics.integral_div_card_le_of_reshaped`, `Statistics.reshapedFdr_le`, `Statistics.reshapedFdr_le_of_sum_le_one`.
- `Statistics.byThreshold`, `Statistics.byCount`, `Statistics.byRejectionSet`, `Statistics.card_byRejectionSet`, `Statistics.byRejectionSet_subset_bhRejectionSet`, `Statistics.fdr_byRejectionSet_le`, `Statistics.fdr_byRejectionSet_le_level`.
- `Statistics.LayeredDAG`, `Statistics.dagLeafWeight`, `Statistics.dagNormWeight`, `Statistics.daggerWeightedRejectionSet`, `Statistics.daggerRejectionSet`, `Statistics.mem_daggerRejectionSet_of_parent`, `Statistics.fdr_daggerWeightedRejectionSet_le`, `Statistics.fdr_daggerRejectionSet_le`.
- `Statistics.daggerWitnessDAG`, `Statistics.daggerWitness_fdr_le`.

**Literature-linked results**

- *theorem, exact match* — Blanchard–Roquain harmonic-reshaping FDR lemma and Benjamini–Yekutieli arbitrary-dependence FDR control. (4 declarations; Blanchard & Roquain 2008; Benjamini & Yekutieli 2001)
- *theorem, exact match* — Ancestral closure (logical consistency) and finite-sample FDR control of weighted and unweighted DAGGER under arbitrary dependence. (4 declarations; Ramdas, Chen, Wainwright & Jordan 2019)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*; [Ramdas, Chen, Wainwright & Jordan 2019](https://doi.org/10.1093/biomet/asy066), *A sequential algorithm for false discovery rate control on directed acyclic graphs*; [Blanchard & Roquain 2008](https://doi.org/10.1214/08-ejs180), *Two simple sufficient conditions for FDR control*


### E-Value Multiple Testing: Familywise Error Rate, e-BH, and Closed e-BH

`PaperLib.Statistics.MultipleTesting.EValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/EValue.lean) · 112 public theorems · 14 definitions · 1,456 lines

Flags: 1 formalization caveat

Reusable multiple testing theory for familywise error rate (`fwer`), decreasing order statistics (`descOrderStat`), the Wang--Ramdas (2022) e-BH step-up procedure on `ℝ` and `ℝ≥0∞`, the reciprocal calibration bridge to classical Benjamini--Hochberg, arbitrary-dependence e-BH `fdr` control, and closed e-BH / closed arithmetic-mean FWER procedures:

1. **Familywise error rate and global-null identity**: `Statistics.fwer`, bounds, `fwer_mono`, `fdr_le_fwer`, and `fdp_eq_ite_nonempty_of_trueNulls_eq_univ` / `fdr_eq_fwer_of_trueNulls_eq_univ`.
2. **Decreasing order statistics**: `Statistics.descOrderStat`, `descOrderStat_antitone_on`, `le_descOrderStat_iff_card_ge`, and `descOrderStat_mono`.
3. **Wang--Ramdas e-BH on `ℝ` and `ℝ≥0∞`**: `ebhThreshold`, `ebhCount`, `ebhRejectionSet`, `ebhThresholdENNReal`, `ebhCountENNReal`, `ebhRejectionSetENNReal`, self-consistency, order-statistic equivalence, monotonicity, measurability, `ENNReal.ofReal` bridge, and `Fin 2` characterizations.
4. **Reciprocal calibration bridge**: `ennrealToPValue`, `ebhRejectionSetENNReal_eq_bhRejectionSet`, `measureReal_ennrealToPValue_le`, and `fdr_ebhRejectionSetENNReal_le_of_iIndepFun`.
5. **Arbitrary-dependence e-BH FDR control**: `fdr_ebhRejectionSet_le_of_measurable`, `fdr_ebhRejectionSet_le`, and `fdr_ebhRejectionSetENNReal_le`.
6. **Closed e-BH and closed mean FWER**: `IsClosedEbhAdmissible`, `closedEbhRejectionSet`, `closedMeanFwerSet`, strict dominance over e-BH on `Fin 2`, `fdr` and `fwer` validity, and `Fin 2` dominance of `closedMeanFwerSet`.

**Main declarations**

- `Statistics.fwer`, `Statistics.fdr_le_fwer`, `Statistics.fdp_eq_ite_nonempty_of_trueNulls_eq_univ`, `Statistics.fdr_eq_fwer_of_trueNulls_eq_univ`.
- `Statistics.descOrderStat`, `Statistics.descOrderStat_antitone_on`, `Statistics.le_descOrderStat_iff_card_ge`, `Statistics.descOrderStat_mono`.
- `Statistics.ebhThreshold`, `Statistics.ebhCount`, `Statistics.ebhRejectionSet`, `Statistics.ebhThresholdENNReal`, `Statistics.ebhCountENNReal`, `Statistics.ebhRejectionSetENNReal`, `Statistics.card_ebhRejectionSet`, `Statistics.card_ebhRejectionSetENNReal`, `Statistics.ebhCountENNReal_ofReal`, `Statistics.ebhRejectionSetENNReal_ofReal`.
- `Statistics.ennrealToPValue`, `Statistics.ebhRejectionSetENNReal_eq_bhRejectionSet`, `Statistics.measureReal_ennrealToPValue_le`, `Statistics.fdr_ebhRejectionSetENNReal_le_of_iIndepFun`.
- `Statistics.fdr_ebhRejectionSet_le_of_measurable`, `Statistics.fdr_ebhRejectionSet_le`, `Statistics.fdr_ebhRejectionSetENNReal_le`.
- `Statistics.IsClosedEbhAdmissible`, `Statistics.closedEbhRejectionSet`, `Statistics.isClosedEbhAdmissible_closedEbhRejectionSet`, `Statistics.ebhRejectionSet_subset_closedEbhRejectionSet`, `Statistics.exists_ebhRejectionSet_ssubset_closedEbhRejectionSet`, `Statistics.fdr_le_of_ae_isClosedEbhAdmissible`, `Statistics.fdr_closedEbhRejectionSet_le`, `Statistics.closedMeanFwerSet`, `Statistics.fwer_closedMeanFwerSet_le`, `Statistics.closedMeanFwerSet_fin_two_nonempty_of_ebhRejectionSet_nonempty`, `Statistics.one_div_le_avg_fin_two_of_ebhRejectionSet_nonempty`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of e-BH with BH on reciprocal p-values and arbitrary-dependence FDR control of e-BH. (4 declarations; Wang & Ramdas 2022; Vovk & Wang 2021)
- *theorem, exact match* — Strict dominance of closed e-BH over e-BH while preserving arbitrary-dependence FDR control, and FWER control for the closed arithmetic-mean procedure. (5 declarations; Xu, Solari, Fischer et al. 2025)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Wang & Ramdas 2022](https://doi.org/10.1111/rssb.12489), *False Discovery Rate Control with E-values*; [Vovk & Wang 2021](https://doi.org/10.1214/20-aos2020), *E-values: Calibration, combination and applications*; [Xu, Solari, Fischer et al. 2025](https://doi.org/10.48550/arxiv.2509.02517), *Bringing Closure to False Discovery Rate Control: A General Principle for Multiple Testing*


### Graphical Multiple Testing Procedures and Weighted Bonferroni Subgraphs

`PaperLib.Statistics.MultipleTesting.Graphical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/Graphical.lean) · 42 public theorems · 10 definitions · 717 lines

This module develops the theory of directed graphical multiple testing procedures, the step-down graph updating rules of Bretz, Maurer, Brannath, and Posch (2009), regularity preservation under arbitrary node rejection, and inductive subgraph invariance for canonical weighted Bonferroni graphs on a hypothesis index type `ι`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Statistics.TestingGraph`: directed weighted graph with active hypothesis set `active : Finset ι`, local significance levels `locLevel : ι → ℝ`, and transition weights `trans : ι → ι → ℝ`.
- `Statistics.IsRegularTestingGraph`: regularity predicate requiring nonnegative local levels summing to at most `α`, transition weights in `[0, 1]` with zero diagonal, and active row sums at most `1`.
- `Statistics.graphicalUpdateLocLevel`, `Statistics.graphicalUpdateTrans`, `Statistics.graphicalStepUpdate`: Bretz–Maurer–Brannath–Posch one-step updating rules upon rejecting an active hypothesis `j`.
- `Statistics.weightedLocalLevel`, `Statistics.weightedTransition`, `Statistics.weightedGraphOn`, `Statistics.initialWeightedGraph`: canonical weighted Bonferroni testing graphs on an active subset `I` and on `Finset.univ`.
- `Statistics.testingGraphWitness`: concrete three-hypothesis non-symmetric gatekeeping graph at level `α = 1 / 20`.

**Main results**

- `Statistics.isRegularTestingGraph_iff`: structural characterization of `IsRegularTestingGraph`.
- `Statistics.sum_graphicalUpdateLocLevel_le`, `Statistics.sum_graphicalUpdateTrans_le_one`, `Statistics.isRegularTestingGraph_graphicalStepUpdate`: regularity preservation under arbitrary active-node rejection.
- `Statistics.sum_weightedLocalLevel_eq`, `Statistics.sum_weightedLocalLevel_le`, `Statistics.sum_weightedTransition_eq_one`, `Statistics.sum_weightedTransition_le_one`, `Statistics.isRegularTestingGraph_weightedGraphOn`, `Statistics.isRegularTestingGraph_initialWeightedGraph`: conservation laws and regularity for canonical weighted Bonferroni graphs.
- `Statistics.graphicalUpdateLocLevel_weightedGraphOn`, `Statistics.graphicalUpdateTrans_weightedGraphOn`, `Statistics.graphicalStepUpdate_weightedGraphOn`: inductive subgraph invariance of weighted Bonferroni graphs under step-down rejection.
- `Statistics.isRegularTestingGraph_testingGraphWitness`, `Statistics.isRegularTestingGraph_graphicalStepUpdate_witness`: non-vacuity and explicit step update calculation for the three-hypothesis gatekeeping graph.

**Literature-linked results**

- *theorem, exact match* — Preservation of graph regularity under node rejection and subgraph invariance of weighted Bonferroni graphs (recovering Holm's procedure at equal weights). (4 declarations; Bretz, Maurer, Brannath & Posch 2009)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Bretz, Maurer, Brannath & Posch 2009](https://doi.org/10.1002/sim.3495), *A graphical approach to sequentially rejective multiple test procedures*


### Inversion Envelopes, Nested Reference Families, Simes's Inequality, and Heterogeneous Step-Up FDR

`PaperLib.Statistics.MultipleTesting.HeterogeneousStepUp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/HeterogeneousStepUp.lean) · 44 public theorems · 7 definitions · 1,337 lines

Reusable multiple-testing theory building on `PaperLib.Statistics.MultipleTesting` and `PaperLib.Data.Fintype.OrderStatistic`:

1. **Inversion procedure and closed testing equivalence** (Genovese--Wasserman 2006): `Statistics.inversionBound` defines the inversion false-discovery upper bound `S ↦ max_{A : φ A = 0} #(A ∩ S)` and proves its exact equality with `Statistics.closedTestingBound`, yielding coherence and simultaneous `1 - α` confidence-envelope validity.
2. **Nested reference family interpolation** (Blanchard--Neuvial--Roquain 2020): `Statistics.IsNestedFamily` characterizes totally nested reference families `R : κ → Finset ι`, establishes `Statistics.isForestStructured_of_isNestedFamily`, and simplifies both `dbnrBound` and `jerBound` to `min (inf'_{k} (ζ k + #(S \ R k))) #S`.
3. **Simes's inequality and exact uniform identity** (Simes 1986): `Statistics.exists_orderStatistic_le_bhThreshold_iff_nonempty` identifies the Simes global-null rejection event with nonemptiness of `bhRejectionSet`, deriving `Statistics.simes_inequality`, its leave-one-out-independence variant, and exact uniform equality `Statistics.simes_equality`.
4. **Heterogeneous step-up FDR control** (Döhler--Durand--Roquain 2018): `Statistics.heteroStepUpRatio`, `Statistics.SatisfiesConditionC1`, `Statistics.stepUpCountOn`, and `Statistics.stepUpSetOn` formalize the Condition `(C1)` heterogeneous step-up criterion and prove finite-sample FDR control (`Statistics.fdr_stepUpSet_le_of_conditionC1`, its block- and full-independence corollaries, and the subset-restricted procedures `Statistics.fdr_stepUpSetOn_le_of_conditionC1`).
5. **Non-vacuity witnesses**: concrete witnesses on `Fin 3` (nested reference family), `Fin 2 → ℝ` (exact Simes attainment), and `Fin 2 × Fin 2` (heterogeneous discrete `p`-values strictly dominating Benjamini--Hochberg thresholds under Condition `(C1)`).

**Main declarations**

- `Statistics.inversionBound`, `Statistics.inversionBound_def`, `Statistics.inversionBound_eq_closedTestingBound`, `Statistics.card_inter_le_inversionBound_of_apply_eq_zero`, `Statistics.isConfidenceEnvelope_inversionBound`.
- `Statistics.IsNestedFamily`, `Statistics.isNestedFamily_def`, `Statistics.isNestedFamily_iff`, `Statistics.isForestStructured_of_isNestedFamily`, `Statistics.dbnrBound_eq_inf'_add_card_sdiff_of_isNestedFamily`, `Statistics.jerBound_eq_inf'_add_card_sdiff_of_isNestedFamily`.
- `Statistics.exists_orderStatistic_le_bhThreshold_iff_nonempty`, `Statistics.simes_inequality_of_leaveOneOutIndep`, `Statistics.simes_inequality`, `Statistics.simes_equality`.
- `Statistics.heteroStepUpRatio`, `Statistics.SatisfiesConditionC1`, `Statistics.stepUpCountOn`, `Statistics.stepUpSetOn`, `Statistics.integral_stepUp_fdp_le_of_conditionC1`, `Statistics.fdr_stepUpSet_le_of_conditionC1`, `Statistics.fdr_stepUpSet_le_of_conditionC1_of_indep_trueNulls`, `Statistics.fdr_stepUpSet_le_of_conditionC1_of_iIndepFun`, `Statistics.fdr_stepUpSetOn_le_of_conditionC1`, `Statistics.fdr_stepUpSetOn_le_of_conditionC1_of_indep_trueNulls`.
- `Statistics.nestedWitness_jerBound_eq`, `Statistics.simesUniformWitness_eq`, `Statistics.heteroStepUpWitness_fdr_le`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of the Genovese–Wasserman inversion bound with closed testing, Simes's global null inequality, and exact uniform Simes equality. (5 declarations; Genovese & Wasserman 2006; Simes 1986)
- *theorem, exact match* — Finite-sample FDR control for heterogeneous/discrete step-up procedures under Döhler–Durand–Roquain condition (C1). (4 declarations; Döhler, Durand & Roquain 2018)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Genovese & Wasserman 2006](https://doi.org/10.1198/016214506000000339), *Exceedance Control of the False Discovery Proportion*; [Blanchard, Neuvial & Roquain 2020](https://doi.org/10.1214/19-aos1847), *Post hoc confidence bounds on false positives using reference families*; [Döhler, Durand & Roquain 2018](https://doi.org/10.1214/18-ejs1441), *New FDR bounds for discrete and heterogeneous tests*; [Simes 1986](https://doi.org/10.1093/biomet/73.3.751), *An Improved Bonferroni Procedure for Multiple Tests of Significance*


### Anti-Concentration and Null Upper Tail of the Higher Criticism Statistic

`PaperLib.Statistics.MultipleTesting.HigherCriticism.AntiConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/HigherCriticism/AntiConcentration.lean) · 12 public theorems · 5 definitions · 1,039 lines

Under the global null $U_1, \dots, U_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Unif}(0, 1)$, this module proves finite-sample and asymptotic small-ball anti-concentration inequalities for the Donoho--Jin Higher Criticism (HC) statistic $\mathrm{HC}_n^*(\gamma_0)$, together with its logarithmic null upper tail bound.

**Main declarations**

- `PaperLib.Statistics.measureReal_Ioc_hcBlockMax_le`, `PaperLib.Statistics.measureReal_Ioc_hcBlockMax_le_of_two_mul_le`: single-block small-ball anti-concentration inequalities for `hcBlockMax` under i.i.d. `uniformMeasure 0 1`.
- `PaperLib.Statistics.measureReal_Ioc_hcStat_le`, `PaperLib.Statistics.measureReal_abs_hcStat_sub_le`, `PaperLib.Statistics.measureReal_Ioc_hcStat_le_of_iid_uniformMeasure`, `PaperLib.Statistics.measureReal_abs_hcStat_sub_le_of_iid_uniformMeasure`: multi-scale geometric-block finite-sample anti-concentration bounds for `hcStat` on half-open and symmetric closed bands.
- `PaperLib.Statistics.tendsto_iSup_measureReal_Ioc_hcStat_poly`, `PaperLib.Statistics.tendsto_measureReal_Ioc_hcStat_poly`, `PaperLib.Statistics.forall_eventually_measureReal_Ioc_hcStat_le`, `PaperLib.Statistics.tendsto_iSup_measureReal_abs_hcStat_sub_poly`: polynomial-scale uniform anti-concentration corollaries for `hcStat`.
- `PaperLib.Statistics.tendsto_measureReal_hcStat_gt_sqrt_log`, `PaperLib.Statistics.tendsto_measureReal_hcStat_gt_sqrt_log_of_iid_uniformMeasure`: null upper tail bound `P₀(hcStat γ₀ > A √(log n)) → 0` for `γ₀ ≤ 1 / 2` and `2 < A`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Donoho & Jin 2004](https://doi.org/10.1214/009053604000000265), *Higher criticism for detecting sparse heterogeneous mixtures*


### Donoho--Jin Higher Criticism Statistic and Asymptotic Powerlessness

`PaperLib.Statistics.MultipleTesting.HigherCriticism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/HigherCriticism/Basic.lean) · 77 public theorems · 11 definitions · 927 lines

Flags: 2 formalization caveats

Reusable foundational theory for the Donoho--Jin Higher Criticism (HC) test statistic, its standardized binomial weights and scores, exact monotonicity and log-scaling sensitivity bounds, block/window formulations, and general asymptotic powerlessness and full-power criteria for sequences of hypothesis tests.

**Main declarations**

- `PaperLib.Statistics.hcWeight` and API (`hcWeight_def`, `hcWeight_nonneg`, `hcWeight_pos`, `hcWeight_one_sub`, `hcWeight_half`, `two_le_hcWeight`, `strictAntiOn_hcWeight`, `strictMonoOn_hcWeight`, `hcWeight_le_of_le_half`, `hcWeight_ratio_le`, `hcWeight_le_mul_rpow`, `hasDerivAt_hcWeight`, `measurable_hcWeight`).
- `PaperLib.Statistics.hcScore` and API (`hcScore_def`, `hcScore_eq_sub`, `hcScore_mono_left`, `hcScore_strictMono_left`, `strictAntiOn_hcScore`, `antitoneOn_hcScore`, `measurable_hcScore`, `hasDerivAt_hcScore`, `hasDerivAt_hcScore_exp_mul`, `hcScore_exp_mul_sub_ge`).
- `PaperLib.Statistics.hcCutoff`, `PaperLib.Statistics.hcIndexScore`, `PaperLib.Statistics.hcBlockMax`, `PaperLib.Statistics.hcStat` and API (`hcIndexScore_le_hcBlockMax`, `hcBlockMax_le_iff`, `hcIndexScore_le_hcStat`, `hcStat_le_iff`, `hcBlockMax_eq_sup'_partition`, `hcBlockMax_comp_perm`, `hcStat_comp_perm`, `measurable_hcIndexScore`, `measurable_hcBlockMax`, `measurable_hcStat`, `hcBlockMax_antitoneOn`, `hcStat_antitoneOn`).
- `PaperLib.Statistics.sampleEmpCdf`, `PaperLib.Statistics.sampleEmpCdf_eq_empiricalCdfOfFintype`, `PaperLib.Statistics.hcWindowStat`, `PaperLib.Statistics.hcWindowSup`, `PaperLib.Statistics.hcWindowStat_eq_hcWindowSup_of_mem_left`.
- `PaperLib.Statistics.IsAsymptoticallyPowerless`, `PaperLib.Statistics.IsAsymptoticallyPowerful`, `PaperLib.Statistics.isAsymptoticallyPowerless_comm`, `PaperLib.Statistics.not_isAsymptoticallyPowerless_of_isAsymptoticallyPowerful`, `PaperLib.Statistics.isAsymptoticallyPowerful_of_tendsto_zero`, `PaperLib.Statistics.isAsymptoticallyPowerful_iff_exists_tendsto_zero`, `PaperLib.Statistics.abs_typeI_add_typeII_sub_one_le_of_coupling`, `PaperLib.Statistics.isAsymptoticallyPowerless_of_coupling_and_antiConcentration`, `PaperLib.Statistics.isAsymptoticallyPowerless_of_coupling_and_iSup_antiConcentration`, `PaperLib.Statistics.isAsymptoticallyPowerless_of_coupling_and_uniform_antiConcentration`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Donoho & Jin 2004](https://doi.org/10.1214/009053604000000265), *Higher criticism for detecting sparse heterogeneous mixtures*


### Knockoff+ FDR Control Under Conditional Null Sign Flips

`PaperLib.Statistics.MultipleTesting.KnockoffControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/KnockoffControl.lean) · 16 public theorems · 7 definitions · 859 lines

Main FDR control theorem of Barber and Candes (2015) for the Knockoff+ threshold and `p`-value mirror procedure under `Statistics.HasCondNullSignFlips`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with non-vacuity and sharpness witnesses:

1. **Barber--Candes Knockoff+ FDR control**: `Statistics.fdrSet_knockoffPlusSet_le_sharp`, `Statistics.fdrSet_knockoffPlusSet_le`, and `Statistics.fdr_knockoffPlusSet_le`.
2. **Mirror `p`-value FDR control**: `Statistics.fdrSet_mirrorSet_le_of_symm`, `Statistics.fdr_mirrorSet_le_of_symm`, `Statistics.fdrSet_mirrorSet_le`, and `Statistics.fdr_mirrorSet_le`.
3. **Witnesses and sharpness counterexample**: i.i.d. Rademacher witness `Statistics.knockoffWitness_indepRademacher`, exact equality witness `Statistics.knockoffWitness_sharpSignal`, and comonotonic fair-sign counterexample `Statistics.knockoffCounterexample_comonotonic`.

**Main declarations**

- `Statistics.fdrSet_knockoffPlusSet_le_sharp`, `Statistics.fdrSet_knockoffPlusSet_le`, `Statistics.fdr_knockoffPlusSet_le`.
- `Statistics.fdrSet_mirrorSet_le_of_symm`, `Statistics.fdr_mirrorSet_le_of_symm`, `Statistics.fdrSet_mirrorSet_le`, `Statistics.fdr_mirrorSet_le`.
- `Statistics.knockoffIndepRademacherMeasure`, `Statistics.knockoffWitness_indepRademacher`, `Statistics.knockoffSharpSignalMeasure`, `Statistics.knockoffWitness_sharpSignal`, `Statistics.knockoffComonotonicMeasure`, `Statistics.knockoffCounterexample_comonotonic`.

**Literature-linked results**

- *theorem, exact match* — Finite-sample Knockoff+ FDR control (Barber–Candès 2015) and mirror p-value FDR control (Arias-Castro–Chen 2017) under conditional null sign-flip invariance. (7 declarations; Barber & Candès 2015; Arias-Castro & Chen 2017)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Barber & Candès 2015](https://doi.org/10.1214/15-aos1337), *Controlling the false discovery rate via knockoffs*; [Arias-Castro & Chen 2017](https://doi.org/10.1214/17-ejs1277), *Distribution-free multiple testing*


### Model-X Knockoffs, Antisymmetric Statistics, and Conditional Rademacher Exchangeability

`PaperLib.Statistics.MultipleTesting.KnockoffFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/KnockoffFilter.lean) · 50 public theorems · 12 definitions · 1,132 lines

Reusable multiple testing infrastructure for Model-X knockoffs (Candès--Fan--Janson--Lv 2018) and the Knockoff+ threshold filter (Barber--Candès 2015):

1. **Coordinate-pair swaps and Model-X knockoffs**: `Statistics.swapCoordPair`, `Statistics.IsModelXKnockoff`, and `Statistics.map_swapCoordPair_prod_eq_of_isModelXKnockoff`.
2. **Antisymmetric knockoff statistics and Knockoff+ selection**: `Statistics.IsKnockoffStat`, `Statistics.knockoffPositiveMags`, `Statistics.knockoffRatio`, `Statistics.knockoffThreshold`, `Statistics.knockoffSelection`, `Statistics.mem_knockoffSelection_iff_exists`, `Statistics.measurable_knockoffRatio`, and `Statistics.measurable_knockoffSelection`.
3. **Null sign-flip invariance and conditional Rademacher exchangeability**: `Statistics.flipSignSubset`, `Statistics.IsNullSignFlipInvariant`, `Statistics.isNullSignFlipInvariant_of_isModelXKnockoff`, `Statistics.exists_rademacher_coupling_of_isNullSignFlipInvariant`, `Statistics.condDistrib_sign_eq_of_isNullSignFlipInvariant`, `Statistics.condDistrib_coord_sign_eq_of_isNullSignFlipInvariant`, and `Statistics.isNullSignFlipInvariant_of_rademacher_coupling`.

**Public declarations** (extracted from source; the module docstring lists none)

`swapCoordPair`, `swapCoordPair_def`, `swapCoordPair_fst_apply`, `swapCoordPair_snd_apply`, `swapCoordPair_empty`, `swapCoordPair_self`, `swapCoordPair_swap`, `swapCoordPair_congr_decidableEq`, `measurable_swapCoordPair`, `IsModelXKnockoff`, `isModelXKnockoff_def`, `IsModelXKnockoff.map_swapCoordPair`, `IsModelXKnockoff.condIndepFun`, `map_swapCoordPair_prod_eq_of_isModelXKnockoff`, `IsKnockoffStat`, `isKnockoffStat_def`, `IsKnockoffStat.apply`, `IsKnockoffStat.abs_apply`, `IsKnockoffStat.apply_self`, `isKnockoffStat_sub`, `knockoffPositiveMags`, `knockoffPositiveMags_def`, `mem_knockoffPositiveMags_iff`, `pos_of_mem_knockoffPositiveMags`, `knockoffRatio`, `knockoffRatio_def`, `knockoffRatio_nonneg`, `measurable_knockoffRatio`, `knockoffThreshold`, `knockoffThreshold_def`, `knockoffThreshold_pos`, `knockoffRatio_le_of_knockoffThreshold_eq_coe`, `knockoffThreshold_le_of_le`, `knockoffSelection`, `knockoffSelection_def`, `mem_knockoffSelection_iff`, `pos_of_mem_knockoffSelection`, `knockoffSelection_empty_of_eq_top`, `mem_knockoffSelection_iff_exists`, `measurable_knockoffSelection` …

**Literature-linked results**

- *theorem, exact match* — Flip-sign lemma: Model-X knockoffs with antisymmetric statistics imply conditional i.i.d. Rademacher null sign-flip invariance. (4 declarations; Candès, Fan, Janson & Lv 2018; Barber & Candès 2015)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Candès, Fan, Janson & Lv 2018](https://doi.org/10.1111/rssb.12265), *Panning for Gold: 'Model-X' Knockoffs for High Dimensional Controlled Variable Selection*; [Barber & Candès 2015](https://doi.org/10.1214/15-aos1337), *Controlling the false discovery rate via knockoffs*


### Knockoff+ Thresholds and Mirror `p`-Value Procedures

`PaperLib.Statistics.MultipleTesting.KnockoffThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/KnockoffThreshold.lean) · 82 public theorems · 15 definitions · 743 lines

Foundational definitions and structural properties for subset-indexed FDP/FDR bridges, the Knockoff+ threshold and selection rule of Barber and Candes (2015), and its `p`-value mirror formulation under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Subset FDP/FDR bridges and global-null identity**: `Statistics.nullFamilyOfSet`, `Statistics.fdpSet`, `Statistics.fdrSet`, bridges to `Statistics.fdp` and `Statistics.fdr`, and the global-null identity `Statistics.fdrSet_univ`.
2. **Knockoff+ counts, threshold, and selection set**: `Statistics.knockoffPosCount`, `Statistics.knockoffNegCount`, `Statistics.knockoffCandidateSet`, `Statistics.knockoffAdmissibleSet`, `Statistics.knockoffPlusThreshold`, and `Statistics.knockoffPlusSet`, with measurability and passing lemmas.
3. **Mirror `p`-value procedure and exact equivalence**: `Statistics.mirrorRightCount`, `Statistics.mirrorLeftCount`, `Statistics.mirrorCandidateSet`, `Statistics.mirrorAdmissibleSet`, `Statistics.mirrorThreshold`, and `Statistics.mirrorSet`, with measurability and exact equivalence `mirrorSet q p = knockoffPlusSet q w`.

**Main declarations**

- `Statistics.nullFamilyOfSet`, `Statistics.fdpSet`, `Statistics.fdrSet`, `Statistics.fdp_eq_fdpSet`, `Statistics.fdr_eq_fdrSet`, `Statistics.fdrSet_univ`.
- `Statistics.knockoffPosCount`, `Statistics.knockoffNegCount`, `Statistics.knockoffCandidateSet`, `Statistics.knockoffAdmissibleSet`, `Statistics.knockoffPlusThreshold`, `Statistics.knockoffPlusSet`, `Statistics.measurable_knockoffPlusSet`.
- `Statistics.mirrorRightCount`, `Statistics.mirrorLeftCount`, `Statistics.mirrorCandidateSet`, `Statistics.mirrorAdmissibleSet`, `Statistics.mirrorThreshold`, `Statistics.mirrorSet`, `Statistics.measurable_mirrorSet`, `Statistics.mirrorSet_eq_knockoffPlusSet_of_symm`, `Statistics.mirrorSet_eq_knockoffPlusSet`.

**Literature-linked results**

- *theorem, exact match* — Level monotonicity of Knockoff+ and mirror selection sets and exact equivalence between mirror p-value testing and Knockoff+. (5 declarations; Barber & Candès 2015; Arias-Castro & Chen 2017)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Barber & Candès 2015](https://doi.org/10.1214/15-aos1337), *Controlling the false discovery rate via knockoffs*; [Arias-Castro & Chen 2017](https://doi.org/10.1214/17-ejs1277), *Distribution-free multiple testing*


### Knockoff+ Supermartingale and Finite-Sample False Discovery Rate Control

`PaperLib.Statistics.MultipleTesting.Knockoffs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/Knockoffs.lean) · 14 public theorems · 5 definitions · 1,266 lines

Reusable finite-sample false discovery rate (FDR) control for the Barber--Candès (2015) and Candès--Fan--Janson--Lv (2018) Model-X Knockoff+ filter, built on top of `PaperLib.Statistics.MultipleTesting.KnockoffFilter`:

1. **Knockoff+ stopped null supermartingale ratio**: `Statistics.nullSupermartingaleRatio`, `Statistics.nullRatioAtThreshold`, measurability (`Statistics.measurable_nullRatioAtThreshold`), and the deterministic false discovery proportion bound `Statistics.card_knockoffSelection_inter_div_le` and `Statistics.fdp_knockoffSelection_le`.
2. **Sign-flip supermartingale sum inequality and FDR control**: `Statistics.sum_nullRatioAtThreshold_flipSignSubset_le`, `Statistics.integral_nullRatioAtThreshold_le_one`, `Statistics.fdr_knockoffSelection_le_of_isNullSignFlipInvariant`, and `Statistics.fdr_knockoffSelection_le_of_isModelXKnockoff`.
3. **Non-vacuity and sharpness witnesses**: `Statistics.knockoffModelXWitness_fdr_control`, `Statistics.knockoffModelXWitness_selection_nonempty`, and `Statistics.knockoffSharpness_fdr_gt`.

**Public declarations** (extracted from source; the module docstring lists none)

`nullSupermartingaleRatio`, `nullSupermartingaleRatio_def`, `nullSupermartingaleRatio_nonneg`, `nullRatioAtThreshold`, `nullRatioAtThreshold_def`, `nullRatioAtThreshold_nonneg`, `card_knockoffSelection_inter_div_le`, `fdp_knockoffSelection_le`, `measurable_nullRatioAtThreshold`, `sum_nullRatioAtThreshold_flipSignSubset_le`, `integral_nullRatioAtThreshold_le_one`, `fdr_knockoffSelection_le_of_isNullSignFlipInvariant`, `fdr_knockoffSelection_le_of_isModelXKnockoff`, `knockoffModelXWitness_fdr_control`, `knockoffModelXWitness_selection_nonempty`, `knockoffSharpness_fdr_gt`

**Literature-linked results**

- *theorem, exact match* — Supermartingale expectation bound E[V^+(T)/(1 + V^-(T))] ≤ 1 and finite-sample Model-X Knockoff+ FDR control. (4 declarations; Barber & Candès 2015; Candès, Fan, Janson & Lv 2018)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Barber & Candès 2015](https://doi.org/10.1214/15-aos1337), *Controlling the false discovery rate via knockoffs*; [Candès, Fan, Janson & Lv 2018](https://doi.org/10.1111/rssb.12265), *Panning for Gold: 'Model-X' Knockoffs for High Dimensional Controlled Variable Selection*


### Positive Regression Dependence on a Subset (PRDS) and Step-Up Inverse-Moment Bounds

`PaperLib.Statistics.MultipleTesting.PRDS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/PRDS.lean) · 26 public theorems · 4 definitions · 1,459 lines

Reusable multiple testing theory extending `PaperLib.Statistics.MultipleTesting.StepUp` and `PaperLib.Statistics.MultipleTesting.BenjaminiHochberg` with Blanchard--Roquain inverse-expectation bounds, exact binomial inverse moments, step-up majorization stability, and Benjamini--Yekutieli FDR control under Positive Regression Dependence on a Subset (`PRDS`):

1. **Blanchard--Roquain super-uniform inverse-expectation lemmas**: both the deterministic antitone-function bound (`Statistics.integrable_inv_of_superUniform_antitone`, `Statistics.integral_inv_le_of_superUniform_antitone`, `Statistics.integrable_inv_of_superUniform_antitoneOn`, `Statistics.integral_inv_le_of_superUniform_antitoneOn`, and sharpness counterexample `Statistics.exists_superUniform_monotone_integral_inv_gt`) and the conditional-monotonicity bound (`Statistics.integrable_inv_of_superUniform_cond_monotone`, `Statistics.integral_inv_le_of_superUniform_cond_monotone`, `Statistics.integrable_inv_of_superUniform_Icc_cond_monotone`, `Statistics.integral_inv_le_of_superUniform_Icc_cond_monotone`, `Statistics.integrable_inv_of_superUniform_Icc_cond_monotoneOn`, `Statistics.integral_inv_le_of_superUniform_Icc_cond_monotoneOn`, and sharpness counterexample `Statistics.exists_superUniform_not_le_one_cond_monotoneOn_Icc_integral_gt`).
2. **Benjamini--Krieger--Yekutieli exact binomial inverse-moment identity**: `Statistics.integral_binomial_inv_add_one`, `Statistics.integral_binomial_inv_add_one_le`, `ProbabilityTheory.HasLaw.integral_inv_add_one`, and `ProbabilityTheory.HasLaw.integral_inv_add_one_le`.
3. **Step-up and Benjamini--Hochberg majorization stability**: `Statistics.stepUpCount_eq_and_le_iff_of_majorized` and `Statistics.bhCount_eq_and_le_iff_of_majorized`.
4. **Positive Regression Dependence (`IsPRDSOn`) and Benjamini--Yekutieli FDR control**: `Statistics.IsPRDSOn`, `Statistics.isPRDSOn_def`, `Statistics.isPRDSOn_iff`, `Statistics.IsPRDSOn.mono`, `Statistics.IsPRDSOn.of_indepFun_monotone`, `Statistics.IsPRDSOn.monotoneOn_cond`, `Statistics.integral_bh_fdp_le_of_isPRDSOn`, and `Statistics.fdr_bhRejectionSet_le_of_isPRDSOn`.
5. **Correlated non-vacuity witness**: `Statistics.prdsComonotoneWitness_fdr_le`, exhibiting comonotonic uniform `[0, 1]` `p`-values on `Fin 2` that are dependent (`¬ IndepFun`) yet satisfy `IsPRDSOn` and Benjamini--Hochberg FDR control.

**Main declarations**

- `Statistics.integrable_inv_of_superUniform_antitone`, `Statistics.integral_inv_le_of_superUniform_antitone`, `Statistics.integrable_inv_of_superUniform_antitoneOn`, `Statistics.integral_inv_le_of_superUniform_antitoneOn`, `Statistics.exists_superUniform_monotone_integral_inv_gt`.
- `Statistics.integrable_inv_of_superUniform_cond_monotone`, `Statistics.integral_inv_le_of_superUniform_cond_monotone`, `Statistics.integrable_inv_of_superUniform_Icc_cond_monotone`, `Statistics.integral_inv_le_of_superUniform_Icc_cond_monotone`, `Statistics.integrable_inv_of_superUniform_Icc_cond_monotoneOn`, `Statistics.integral_inv_le_of_superUniform_Icc_cond_monotoneOn`, `Statistics.exists_superUniform_not_le_one_cond_monotoneOn_Icc_integral_gt`.
- `Statistics.integral_binomial_inv_add_one`, `Statistics.integral_binomial_inv_add_one_le`, `ProbabilityTheory.HasLaw.integral_inv_add_one`, `ProbabilityTheory.HasLaw.integral_inv_add_one_le`.
- `Statistics.stepUpCount_eq_and_le_iff_of_majorized`, `Statistics.bhCount_eq_and_le_iff_of_majorized`.
- `Statistics.IsPRDSOn`, `Statistics.isPRDSOn_def`, `Statistics.isPRDSOn_iff`, `Statistics.IsPRDSOn.mono`, `Statistics.IsPRDSOn.of_indepFun_monotone`, `Statistics.IsPRDSOn.monotoneOn_cond`.
- `Statistics.integral_bh_fdp_le_of_isPRDSOn`, `Statistics.fdr_bhRejectionSet_le_of_isPRDSOn`, `Statistics.prdsComonotoneWitness_fdr_le`.

**Literature-linked results**

- *theorem, exact match* — Blanchard–Roquain inverse-moment inequality and the Benjamini–Yekutieli theorem establishing FDR control of the BH procedure under PRDS. (5 declarations; Benjamini & Yekutieli 2001; Blanchard & Roquain 2008)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*; [Blanchard & Roquain 2008](https://doi.org/10.1214/08-ejs180), *Two simple sufficient conditions for FDR control*


### Simultaneous False-Discovery Envelopes, Reference Families, and Forest Duality

`PaperLib.Statistics.MultipleTesting.ReferenceFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/ReferenceFamily.lean) · 84 public theorems · 17 definitions · 1,480 lines

Flags: 1 formalization caveat

Foundational API for simultaneous false-discovery confidence envelopes, joint error rate (`JER`) reference families, the optimal admissible-null bound `jerBound` of Blanchard--Neuvial--Roquain (2020), the dynamic-programming partition bound `dbnrBound` of Durand--Blanchard--Neuvial--Roquain (2020), the simplified `dbnrBound` minimization formula, `JER`-based confidence envelope validity, forest/laminar duality (`jerBound = dbnrBound` for laminar reference families), complete forest partitions, and concrete `[Nontrivial]` separating witnesses on `Fin 2` and `Fin 4`. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Statistics.trueNulls`, `PaperLib.Statistics.falseNulls`, `PaperLib.Statistics.falseDiscoveries`, `PaperLib.Statistics.trueDiscoveries`: true/false null hypothesis sets and discovery counts.
- `PaperLib.Statistics.IsConfidenceEnvelope`, `PaperLib.Statistics.IsTrueDiscoveryLowerBound`, `PaperLib.Statistics.IsSimultaneousConfidenceBound`, `PaperLib.Statistics.IsCardBounded`, `PaperLib.Statistics.isConfidenceEnvelope_iff_isTrueDiscoveryLowerBound`: simultaneous false-discovery confidence envelopes, true-discovery lower bounds, cardinality-bounded envelopes, pushforward law transport, cardinality capping, and true-discovery duality.
- `PaperLib.Statistics.admissibleNulls`, `PaperLib.Statistics.jerBound`, `PaperLib.Statistics.mem_admissibleNulls_iff_forall_card_inter_le_jerBound`: admissible null configurations and the optimal `JER` interpolation envelope.
- `PaperLib.Statistics.dbnrBound`, `PaperLib.Statistics.dbnrBound_eq_inf'_sum_add_card_sdiff`, `PaperLib.Statistics.exists_strict_excess_eq_dbnrBound`: the `DBNR` interpolation envelope and its simplified minimization formula.
- `PaperLib.Statistics.jerBound_le_dbnrBound`, `PaperLib.Statistics.jointErrorRate`, `PaperLib.Statistics.HasControlledJER`, `PaperLib.Statistics.measurable_jerBound`, `PaperLib.Statistics.measurable_dbnrBound`, `PaperLib.Statistics.HasControlledJER.isConfidenceEnvelope_jerBound`, `PaperLib.Statistics.HasControlledJER.isConfidenceEnvelope_dbnrBound`, `PaperLib.Statistics.HasControlledJER.isConfidenceEnvelope_jerBound_of_measurable`, `PaperLib.Statistics.HasControlledJER.isConfidenceEnvelope_dbnrBound_of_measurable`: `JER ≤ DBNR` comparison, measurability, and `JER` control implies validity of both envelopes.
- `PaperLib.Statistics.IsForestStructured`, `PaperLib.Statistics.isForestStructured_iff_nestedOrDisjoint`, `PaperLib.Statistics.jerBound_eq_dbnrBound_of_isForestStructured`, `PaperLib.Statistics.IsCompleteForest`, `PaperLib.Statistics.IsCompleteForest.exists_partition_refining`: laminar forest characterization, exact `jerBound = dbnrBound` equality under forest structure, and complete forest partition refinement.

**Literature-linked results**

- *theorem, exact match* — True-discovery duality equivalence, measurability and simultaneous confidence-envelope validity under JER control, exact equality of the optimal and partition bounds on forest-structured families, and strict gap witness off forests. (12 declarations; Blanchard, Neuvial & Roquain 2020; Durand, Blanchard, Neuvial & Roquain 2020)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Blanchard, Neuvial & Roquain 2020](https://doi.org/10.1214/19-aos1847), *Post hoc confidence bounds on false positives using reference families*; [Durand, Blanchard, Neuvial & Roquain 2020](https://doi.org/10.1111/sjos.12453), *Post hoc false positive control for structured hypotheses*


### Generalized Familywise Error Rate (`k-FWER`) and Romano–Wolf Step-Down Procedure

`PaperLib.Statistics.MultipleTesting.RomanoWolf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/RomanoWolf.lean) · 23 public theorems · 5 definitions · 804 lines

Reusable multiple testing theory for the generalized familywise error rate (`k-FWER`), subset `k`-th largest order statistics via `Statistics.descOrderStat`, and the Romano–Wolf (2007) step-down multiple testing procedure. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Generalized familywise error rate (`k-FWER`)**: `Statistics.kFWER`, with nonnegativity, unit upper bound under a probability measure, vanishing when `#(trueNulls H μ) < k`, monotonicity in the rejection set and antitone dependence in `k`, and the identity `kFWER H μ 1 R = fwer H μ R` connecting to `Statistics.fwer`.
2. **Subset `k`-th largest order statistic API on `Statistics.descOrderStat`**: counting characterizations `descOrderStat_subtype_le_iff_card_lt` and `lt_descOrderStat_subtype_iff_card_ge`, subset monotonicity `descOrderStat_subtype_mono`, measurability `measurable_descOrderStat_subtype`, and pushforward quantile monotonicity `quantile_map_descOrderStat_subtype_mono` and `quantile_map_descOrderStat_subtype_id_mono`.
3. **Romano–Wolf (2007) Algorithm 2.1 step-down procedure**: `Statistics.romanoWolfStepThreshold`, `Statistics.romanoWolfLoop`, and `Statistics.romanoWolfRejectionSet`, measurability `measurable_romanoWolfRejectionSet`, the deterministic Theorem 2.1 key implication `romanoWolf_false_rejections_imp_lt_descOrderStat`, the finite-sample `k-FWER` upper bound `kFWER_romanoWolfRejectionSet_le`, and a quantile-calibrated `k-FWER ≤ α` corollary `kFWER_romanoWolfRejectionSet_le_of_cdf_le`.
4. **Non-vacuity concrete witness**: an explicit multi-round step-down witness on `Fin 3` with `k = 2` (`romanoWolfWitness_stepDown`).

**Main definitions**

- `Statistics.kFWER`: generalized familywise error rate (`k-FWER`).
- `Statistics.romanoWolfStepThreshold`, `Statistics.romanoWolfLoop`, `Statistics.romanoWolfRejectionSet`: step-down critical value threshold, loop, and final rejection set for Romano–Wolf (2007) Algorithm 2.1.

**Main results**

- `Statistics.kFWER_def`, `Statistics.kFWER_nonneg`, `Statistics.kFWER_le_one`, `Statistics.kFWER_zero`, `Statistics.kFWER_anti_left`, `Statistics.kFWER_mono_rejectionSet`, `Statistics.kFWER_eq_zero_of_card_trueNulls_lt`, `Statistics.kFWER_one_eq_fwer`.
- `Statistics.descOrderStat_subtype_le_iff_card_lt`, `Statistics.lt_descOrderStat_subtype_iff_card_ge`, `Statistics.descOrderStat_subtype_mono`, `Statistics.measurable_descOrderStat_subtype`, `Statistics.quantile_map_descOrderStat_subtype_mono`, `Statistics.quantile_map_descOrderStat_subtype_id_mono`.
- `Statistics.romanoWolfStepThreshold_def`, `Statistics.le_romanoWolfStepThreshold_of_mem`, `Statistics.romanoWolfRejectionSet_def`, `Statistics.measurable_romanoWolfRejectionSet`, `Statistics.romanoWolf_false_rejections_imp_lt_descOrderStat`, `Statistics.kFWER_romanoWolfRejectionSet_le`, `Statistics.kFWER_romanoWolfRejectionSet_le_of_cdf_le`, `Statistics.kFWER_romanoWolfRejectionSet_quantile_le`.
- `Statistics.romanoWolfWitness_stepDown`.

**Literature-linked results**

- *theorem, exact match* — Finite-sample k-FWER control of the Romano–Wolf step-down procedure under subset monotonicity of k-max quantiles. (5 declarations; Lehmann & Romano 2005; Romano & Wolf 2007)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Lehmann & Romano 2005](https://doi.org/10.1214/009053605000000084), *Generalizations of the familywise error rate*; [Romano & Wolf 2007](https://doi.org/10.1214/009053606000001622), *Control of generalized error rates in multiple testing*


### Simes's Inequality, Hommel's Factor, and All-Resolutions Inference Envelopes

`PaperLib.Statistics.MultipleTesting.SimesHommel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/SimesHommel.lean) · 57 public theorems · 5 definitions · 1,302 lines

Reusable multiple testing theory for the Simes linear-template reference family, Simes's global null inequality under Positive Regression Dependence on a Subset (`IsPRDSOn`), exact Simes equality under mutual independence (`iIndepFun`), Hommel's factor `h(α)`, Goeman's step-down Simes inequality (Lemma 2), and simultaneous post-hoc false discovery proportion (`FDP`) confidence envelopes via Simes's bound and All-Resolutions Inference (`ARI`):

1. **Linear-template reference family & Simes bound**: `Statistics.simesRefSet`, `Statistics.simesBound`, `Statistics.simesBound_eq_jerBound`, `Statistics.simesBound_eq_inf'`.
2. **Simes's inequality & equality**: `Statistics.simes_inequality_of_isPRDSOn` (`IsPRDSOn` + super-uniformity on `[0, 1]`) and `Statistics.simes_equality_of_iIndepFun` (`iIndepFun` + `[0, 1]`-uniformity).
3. **Hommel's factor & Goeman's Lemma 2**: `Statistics.hommelFactor`, `Statistics.exists_orderStatistic_le_of_hommelFactor_lt`, and `Statistics.stepDownSimes_inequality_of_isPRDSOn`.
4. **All-Resolutions Inference (`ARI`) & `FDP` envelopes**: `Statistics.ariRefSet`, `Statistics.ariBound`, `Statistics.ariBound_le_simesBound`, `Statistics.isConfidenceEnvelope_simesBound_of_isPRDSOn`, and `Statistics.isConfidenceEnvelope_ariBound_of_isPRDSOn`.
5. **Witnesses**: `Statistics.simesHommelUniformWitness` (`Fin 2`) and `Statistics.ariBound_strictly_lt_simesBound_witness` (`Fin 3`).

**Public declarations** (extracted from source; the module docstring lists none)

`simesRefSet`, `simesRefSet_def`, `mem_simesRefSet_iff`, `simesRefSet_eq_filter_bhThreshold`, `simesRefSet_mono_index`, `simesRefSet_mono_level`, `simesRefSet_anti_pvalues`, `isForestStructured_simesRefSet`, `measurable_simesRefSet`, `simesBound`, `simesBound_def`, `simesBound_eq_jerBound`, `simesBound_le_add`, `simesBound_eq_inf'`, `simesBound_empty`, `simesBound_le_card`, `isCardBounded_simesBound`, `simesBound_mono_set`, `simesBound_anti_level`, `simesBound_mono_pvalues`, `measurable_orderStatistic`, `exists_orderStatistic_le_iff_bhCount_pos`, `integral_bh_fdp_univ_eq_measureReal_simes`, `simes_inequality_of_isPRDSOn`, `simes_equality_of_iIndepFun`, `simes_equality_of_iIndepFun_univ`, `hommelFactor`, `hommelFactor_def`, `hommelFactor_le_card`, `le_hommelFactor_of_forall`, `forall_of_le_hommelFactor`, `hommelFactor_mono_pvalues`, `measurable_hommelFactor`, `orderStatistic_restrict_le`, `exists_orderStatistic_le_of_hommelFactor_lt`, `stepDownSimes_inequality_of_isPRDSOn`, `ariRefSet`, `ariRefSet_def`, `ariRefSet_of_hommelFactor_eq_zero`, `ariRefSet_of_hommelFactor_pos` …

**Literature-linked results**

- *theorem, exact match* — Simes's global null inequality under PRDS and exact equality α under mutually independent Uniform(0,1) p-values. (2 declarations; Simes 1986; Sarkar 1998; Sarkar 2008; Benjamini & Yekutieli 2001)
- *theorem, exact match* — Goeman–Meijer–Krebs–Solari step-down Simes inequality under PRDS and simultaneous confidence-envelope validity of Simes and ARI post-hoc bounds. (6 declarations; Hommel 1988; Goeman, Meijer, Krebs & Solari 2019; Blanchard, Neuvial & Roquain 2020)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Simes 1986](https://doi.org/10.1093/biomet/73.3.751), *An Improved Bonferroni Procedure for Multiple Tests of Significance*; [Hommel 1988](https://doi.org/10.1093/biomet/75.2.383), *A Stagewise Rejective Multiple Test Procedure Based on a Modified Bonferroni Test*; [Goeman, Meijer, Krebs & Solari 2019](https://doi.org/10.1093/biomet/asz041), *Simultaneous control of all false discovery proportions in large-scale multiple hypothesis testing*; [Blanchard, Neuvial & Roquain 2020](https://doi.org/10.1214/19-aos1847), *Post hoc confidence bounds on false positives using reference families*; [Sarkar 1998](https://doi.org/10.1214/aos/1028144846), *Some probability inequalities for ordered MTP2 random variables: a proof of the Simes conjecture*; [Sarkar 2008](https://arxiv.org/abs/0805.2322), *On the Simes inequality and its generalization*; [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*


### Westfall--Young Step-Down Max-T Multiple Testing and Asymptotic FWER Control

`PaperLib.Statistics.MultipleTesting.StepDownMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/StepDownMax.lean) · 49 public theorems · 7 definitions · 874 lines

Reusable multiple testing theory for single-step and Westfall--Young step-down max-T procedures on test-statistic matrices $M \in \mathbb{R}^{w \times \iota}$ (row $0$ observed, rows $1, \dots, w - 1$ reference replicates): row-wise subset maxima & cutoffs (`PaperLib.Statistics.rowAbsMax`, `PaperLib.Statistics.subsetMaxCutoff`), single-step & step-down rejection sets (`PaperLib.Statistics.maxTSingleStepSet`, `PaperLib.Statistics.maxTStepDownSet`) with stabilization and measurability, Westfall--Young closure and finite-sample exchangeable FWER bounds, and asymptotic `limsup` FWER bounds (general and Gaussian product limits). All proofs use standard Lean axioms.

**Main definitions**

- `PaperLib.Statistics.rowAbsMax`, `PaperLib.Statistics.subsetMaxCutoff`: row-wise subset maxima $\max_{l \in S} |M_{j, l}|$ and order-statistic cutoffs via `TauCeti.orderStatistic`.
- `PaperLib.Statistics.maxTSingleStepSet`: single-step max-T rejection set.
- `PaperLib.Statistics.maxTStepRemain`, `PaperLib.Statistics.maxTRemainAt`, `PaperLib.Statistics.maxTStepDownRemain`, `PaperLib.Statistics.maxTStepDownSet`: Westfall--Young step-down survival operator, iterative chain, stabilized survivors, and rejection set.

**Main results**

- `PaperLib.Statistics.maxTStepRemain_maxTStepDownRemain`, `PaperLib.Statistics.maxTSingleStepSet_subset_maxTStepDownSet`: step-down stabilization by step `Fintype.card ι` and domination over single-step max-T.
- `PaperLib.Statistics.measurable_maxTSingleStepSet`, `PaperLib.Statistics.measurable_maxTStepRemain`, `PaperLib.Statistics.measurable_maxTRemainAt`, `PaperLib.Statistics.measurable_maxTStepDownSet`: Borel measurability of max-T sets.
- `PaperLib.Statistics.subsetMaxCutoff_lt_rowAbsMax_of_maxTStepDownSet_inter_nonempty`: Westfall--Young closure inequality on any subset $N \subseteq \iota$.
- `PaperLib.Statistics.fwer_maxTStepDownSet_le_of_exchangeable`, `PaperLib.Statistics.fwer_maxTSingleStepSet_le_of_exchangeable`: finite-sample FWER bounds under row exchangeability on the true nulls.
- `PaperLib.Statistics.limsup_fwer_maxTStepDownSet_le`, `PaperLib.Statistics.limsup_fwer_maxTStepDownSet_le_gaussian_pi`: asymptotic `limsup` FWER control under tie-free exchangeable limits and centered Gaussian product limits.

**Literature-linked results**

- *theorem, exact match* — Power domination of step-down over single-step max-T, exact finite-sample FWER control under row exchangeability, and asymptotic FWER control. (5 declarations; Romano & Wolf 2005; Lehmann & Romano 2005)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Romano & Wolf 2005](https://doi.org/10.1198/016214504000000539), *Exact and Approximate Stepdown Methods for Multiple Hypothesis Testing*


### Error Proportions, Linear Step-Up Procedures, and Benjamini--Hochberg Rejection Sets

`PaperLib.Statistics.MultipleTesting.StepUp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/MultipleTesting/StepUp.lean) · 66 public theorems · 13 definitions · 814 lines

Reusable Layer 3 multiple testing theory for expectation-based error metrics (`fdp`, `fnp`, `fdr`, `fnr`, `combinedTestingRisk`), general linear step-up rejection procedures (`stepUpCount`, `stepUpSet`, `stepUpLeaveOneOutCount`), and the Benjamini--Hochberg step-up specialization (`bhThreshold`, `bhCount`, `bhRejectionSet`):

1. **False discovery and false negative error rates**: `Statistics.falseNonDiscoveries`, `Statistics.fdp`, `Statistics.fnp`, `Statistics.fdr`, `Statistics.fnr`, and `Statistics.combinedTestingRisk` with `[0, 1]` / `[0, 2]` bounds and measurability/integrability lemmas.
2. **Linear step-up procedures and leave-one-out equivalence**: self-consistency `Statistics.card_stepUpSet`, monotonicity in thresholds and antitone dependence in `p`-values, measurability, and the leave-one-out characterizations `Statistics.mem_stepUpSet_and_card_eq_iff` and `Statistics.mem_stepUpSet_iff_le_stepUpLeaveOneOutCount`.
3. **Benjamini--Hochberg critical thresholds and rejection sets**: `Statistics.bhThreshold`, `Statistics.bhCount`, `Statistics.bhRejectionSet`, cardinality self-consistency, monotonicity in level, antitone dependence in `p`-values, and measurability.
4. **Non-vacuity witness**: an explicit `[Nontrivial]` two-hypothesis witness on `Fin 2` (`Statistics.stepUpWitness_bhRejectionSet`) exhibiting both rejected and unrejected hypotheses.

**Main declarations**

- `Statistics.falseNonDiscoveries`, `Statistics.fdp`, `Statistics.fnp`, `Statistics.fdr`, `Statistics.fnr`, `Statistics.combinedTestingRisk`.
- `Statistics.stepUpCount`, `Statistics.stepUpSet`, `Statistics.stepUpLeaveOneOutCount`, `Statistics.card_stepUpSet`, `Statistics.mem_stepUpSet_and_card_eq_iff`, `Statistics.mem_stepUpSet_iff_le_stepUpLeaveOneOutCount`.
- `Statistics.bhThreshold`, `Statistics.bhCount`, `Statistics.bhRejectionSet`, `Statistics.card_bhRejectionSet`.
- `Statistics.stepUpWitness_bhRejectionSet`.

**Literature-linked results**

- *theorem, exact match* — Leave-one-out characterization and monotonicity properties of linear step-up and Benjamini–Hochberg rejection sets. (5 declarations; Benjamini & Hochberg 1995; Benjamini & Yekutieli 2001)

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Shao 2003](https://doi.org/10.1007/b97553), *Mathematical Statistics*; [Benjamini & Hochberg 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x), *Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*; [Genovese & Wasserman 2002](https://doi.org/10.1111/1467-9868.00347), *Operating Characteristics and Extensions of the False Discovery Rate Procedure*; [Storey 2002](https://doi.org/10.1111/1467-9868.00346), *A Direct Approach to False Discovery Rates*; [Benjamini & Yekutieli 2001](https://doi.org/10.1214/aos/1013699998), *The control of the false discovery rate in multiple testing under dependency*


