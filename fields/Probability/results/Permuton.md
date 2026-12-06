# Permuton

Area `PaperLib.Probability.Permuton` of DeepMind's PaperLib: 16 modules, 488 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 66 | Permutons, Bivariate Copulas, and Weak Compactness |
| `BrownianSeparable` | 67 | Biased Brownian Separable Permutons and Maazoun's Self-Similar Rescaling Operator |
| `BrownianSeparableCographon` | 20 | Sampled Cographon Functionals and Limits of the Brownian Separable Cographon |
| `BrownianSeparableSamples` | 9 | Sampled Permutations and Corner Corridors of the Brownian Separable Permuton |
| `Convergence` | 22 | Weak Convergence, Convergence in Probability, and Second-Moment Criteria for Permutons |
| `CutDistance` | 25 | Permuton Cut Distance, Pattern-Density Determinacy, and Equivalence of Topologies |
| `Determinacy` | 7 | Sampled Pattern Continuity, Pattern-Density Convergence, and Pattern Determinacy of Permutons |
| `Empirical` | 41 | Empirical Permutons, Random Pattern Sampling, and Pattern Densities |
| `GraphPushforward` | 13 | Graph Permuton Pushforward Convergence and Empirical Step Approximation |
| `Maazoun` | 38 | Maazoun's Bijection and Distributional Self-Similarity Theorems |
| `OrderFunction` | 35 | Graph Permutons and Continuum Order Level Functions |
| `PatternDensity` | 23 | Permuton Pattern-Density Continuity and Empirical Comparison |
| `RectMetric` | 34 | The Rectangular Norm and Metric on Permutons |
| `SamplingConvergence` | 28 | Sampling Convergence, Consistent Permutations, and Descent Concentration |
| `VervaatBrownianSeparable` | 22 | The Biased Brownian Separable Permuton and Cographon |
| `Wasserstein` | 38 | Wasserstein-1 Geometry of Permutons and Block-Gluing Contraction |

### Permutons, Bivariate Copulas, and Weak Compactness

`PaperLib.Probability.Permuton.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/Basic.lean) · 66 public theorems · 13 definitions · 690 lines

This module develops **permutons** as Borel probability measures on `ℝ × ℝ` whose coordinate marginals both equal `ProbabilityTheory.unitUniformMeasure` (`TauCeti.IsCoupling μ unitUniformMeasure unitUniformMeasure`), together with their strip/marginal characterization on `[0, 1] × [0, 1]`, the canonical Sklar equivalence `Permuton.ofCopula : Copula ≃ Permuton`, canonical permutons (`id`, `antiId`, `indep`), involutive symmetries (`swap`, `reflectFst`, `reflectSnd`) and convex mixtures (`mix`), and weak closedness and compactness of `Permuton` inherited from `MeasureTheory.ProbabilityMeasure (ℝ × ℝ)`.

**Main declarations**

- `ProbabilityTheory.IsPermuton`, `ProbabilityTheory.isPermuton_iff_strip`: permuton predicate, support and marginal properties, and characterization by `[a, b] × [0, 1]` and `[0, 1] × [a, b]` strip measures.
- `ProbabilityTheory.Permuton`, `ProbabilityTheory.Permuton.toProbMeasure`, `ProbabilityTheory.Permuton.instTopologicalSpace`, `ProbabilityTheory.Permuton.instCompactSpace`: bundled permuton type, weak topology, Hausdorffness, and Prokhorov weak compactness.
- `ProbabilityTheory.Permuton.ofCopula`: explicit bijection `Copula ≃ Permuton` via `Copula.measure` and `sklarCopula`.
- `ProbabilityTheory.Permuton.id`, `ProbabilityTheory.Permuton.antiId`, `ProbabilityTheory.Permuton.indep`, `ProbabilityTheory.Permuton.swap`, `ProbabilityTheory.Permuton.reflectFst`, `ProbabilityTheory.Permuton.reflectSnd`, `ProbabilityTheory.Permuton.mix`: canonical permutons, geometric symmetries, and convex mixtures.
- `ProbabilityTheory.Permuton.instNontrivial`, `ProbabilityTheory.exists_isPermuton`, `ProbabilityTheory.exists_not_isPermuton`: non-vacuity and negative witnesses.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*


### Biased Brownian Separable Permutons and Maazoun's Self-Similar Rescaling Operator

`PaperLib.Probability.Permuton.BrownianSeparable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/BrownianSeparable.lean) · 67 public theorems · 20 definitions · 1,356 lines

Flags: 3 formalization caveats

This module constructs the one-parameter family of **biased Brownian separable permuton laws** `ProbabilityTheory.biasedBrownianSeparablePermutonLaw p` (`p : unitInterval`) and Maazoun's three-piece piecewise-affine rescaling operator `ProbabilityTheory.maazounTransformLaw p`, proved under standard Lean axioms:

1. **Giry measurable structure and universal sampling kernel on `Permuton`**: `Permuton.instMeasurableSpace`, `Permuton.sampleKernel`, and uniform coordinate marginals.
2. **Deterministic excursion-order construction**: `excursionLeftArgmin` (deterministic trichotomy and joint Borel measurability), `excursionSign`, `excursionSignedRel` (continuum total order), `biasedBrownianSeparableSample`, and `biasedBrownianSeparablePermutonLaw p` (`p = 0`, `p = 1`, and vertical reflection equivariance).
3. **Almost-everywhere measure-preserving bijections and Maazoun's rescaling operator**: `IsAEMeasurePreservingBijection`, `maazounTheta0`, `maazounTheta1`, `maazounTheta2`, `maazounRescaleMeasure`, `maazoun_1d_marginal`, `isPermuton_maazounRescaleMeasure`, `maazounRescalePermuton`, `maazounSourceMeasure`, and `maazounTransformLaw`.

**Main declarations**

- `ProbabilityTheory.Permuton.instMeasurableSpace`, `ProbabilityTheory.Permuton.sampleKernel`, `ProbabilityTheory.Permuton.map_compProd_sampleKernel_fst`, `ProbabilityTheory.Permuton.map_compProd_sampleKernel_snd`.
- `ProbabilityTheory.excursionLeftArgmin`, `ProbabilityTheory.excursionLeftArgmin_trichotomy`, `ProbabilityTheory.measurable_excursionLeftArgmin`, `ProbabilityTheory.RatUnitSubinterval`, `ProbabilityTheory.excursionSign`, `ProbabilityTheory.excursionSignedRel`, `ProbabilityTheory.isAEContinuumTotalOrder_excursionSignedRel`, `ProbabilityTheory.biasedBrownianSeparableSample`, `ProbabilityTheory.bernoulliSignMeasure`, `ProbabilityTheory.bernoulliSeqMeasure`, `ProbabilityTheory.biasedBrownianSeparablePermutonLaw`, `ProbabilityTheory.biasedBrownianSeparablePermutonLaw_zero`, `ProbabilityTheory.biasedBrownianSeparablePermutonLaw_one`, `ProbabilityTheory.map_reflectSnd_biasedBrownianSeparablePermutonLaw`.
- `ProbabilityTheory.IsAEMeasurePreservingBijection`, `ProbabilityTheory.maazounTheta0`, `ProbabilityTheory.maazounTheta1`, `ProbabilityTheory.maazounTheta2`, `ProbabilityTheory.maazounRescaleMeasure`, `ProbabilityTheory.maazoun_1d_marginal`, `ProbabilityTheory.isPermuton_maazounRescaleMeasure`, `ProbabilityTheory.maazounRescalePermuton`, `ProbabilityTheory.maazounSourceMeasure`, `ProbabilityTheory.maazounTransformLaw`.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Maazoun 2019](https://doi.org/10.1017/s0963548319000300), *On the Brownian separable permuton*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*


### Sampled Cographon Functionals and Limits of the Brownian Separable Cographon

`PaperLib.Probability.Permuton.BrownianSeparableCographon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/BrownianSeparableCographon.lean) · 20 public theorems · 4 definitions · 658 lines

Flags: 2 formalization caveats

Homogeneous-cut functionals on finite graphs and the unit-interval graphon space, together with almost-sure cographon functional limits of the biased Brownian separable cographon `brownianSeparableGraphonClass e S` indexed by `p : unitInterval`:

1. `SimpleGraph.maxHomogeneousCutSide`, `ProbabilityTheory.cographDescentDensity`, and `ProbabilityTheory.cographSplitDensity` on `TauCeti.DenseGraphLimits.GraphonSpaceI`.
2. Almost-sure identity relating `cographDescentDensity n (brownianSeparableGraphonClass e S)` to the expected descent count of `brownianSeparablePermuton e S`.
3. Almost-sure convergence `cographDescentDensity (n + 2) (brownianSeparableGraphonClass e S) → 1 - p` and `cographSplitDensity (n + 1) (brownianSeparableGraphonClass e S) → 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`maxHomogeneousCutSide`, `maxHomogeneousCutSide_eq_sup`, `maxHomogeneousCutSide_def`, `le_maxHomogeneousCutSide_of_isHomogeneousCut`, `exists_eq_maxHomogeneousCutSide`, `maxHomogeneousCutSide_le`, `cographDescentDensity`, `cographDescentDensity_def`, `cographDescentDensity_of_le_one`, `cographDescentDensity_of_one_lt`, `cographDescentDensity_nonneg`, `cographDescentDensity_le_one`, `continuous_cographDescentDensity`, `cographSplitDensity`, `cographSplitDensity_def`, `cographSplitDensity_zero`, `cographSplitDensity_of_ne_zero`, `cographSplitDensity_nonneg`, `cographSplitDensity_le_one`, `continuous_cographSplitDensity`, `ae_cographDescentDensity_brownianSeparableGraphonClass`, `ae_tendsto_cographDescentDensity_brownianSeparable`, `ae_tendsto_cographSplitDensity_brownianSeparable`

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Maazoun 2019](https://doi.org/10.1017/s0963548319000300), *On the Brownian separable permuton*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*


### Sampled Permutations and Corner Corridors of the Brownian Separable Permuton

`PaperLib.Probability.Permuton.BrownianSeparableSamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/BrownianSeparableSamples.lean) · 9 public theorems · 5 definitions · 1,267 lines

Finite-sample combinatorial structure, exact descent distribution, and corner-corridor geometry of the biased Brownian separable permuton indexed by `p : unitInterval`:

1. Quenched and annealed separability of sampled permutations, Cartesian excursion-sample bridge (`sampledPermLaw_brownianSeparablePermuton_eq_map`, `ae_cartesian_inducedPatternPerm_brownianSeparable`), exact `Binomial(n - 1, 1 - p)` descent law, and fourth centered moment bound `3 * (n - 1) ^ 2`.
2. Almost-sure open corner corridors `(t₀, m₀) ⊆ (0, δ)` for `0 < p < 1`, yielding positive mass in bottom-left and top-left `ε`-corners for every `ε > 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`sampledPermLaw_brownianSeparablePermuton_eq_map`, `ae_cartesian_inducedPatternPerm_brownianSeparable`, `ae_sampledPermLaw_isSeparablePerm_brownianSeparablePermuton`, `ae_bind_sampledPermLaw_isSeparablePerm_brownianSeparablePermuton`, `integrable_integral_sampledPermLaw_brownianSeparablePermuton`, `measureReal_bind_sampledPermLaw_des_brownianSeparablePermuton`, `integral_sampledPermLaw_des_fourthMoment_le_brownianSeparablePermuton`, `ae_exists_corner_corridor_brownianSeparable`, `ae_pos_BL_and_TL_brownianSeparablePermuton`

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Maazoun 2019](https://doi.org/10.1017/s0963548319000300), *On the Brownian separable permuton*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*


### Weak Convergence, Convergence in Probability, and Second-Moment Criteria for Permutons

`PaperLib.Probability.Permuton.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/Convergence.lean) · 22 public theorems · 4 definitions · 702 lines

This module shows that the Giry measurable structure `Permuton.instMeasurableSpace` (from `PaperLib.Probability.Permuton.BrownianSeparable`) coincides with the Borel measurable structure of the weak topology and equips `Permuton` with second countability, defines convergence in probability of random permutons (`Permuton.TendstoInProb`), proves the bounded-continuous test-integral characterization of convergence in probability via separability of `C(unitSquare, ℝ)` and compactness of `Permuton`, establishes uniform cell-point approximation for empirical permuton integrals, derives the second-moment and two-point expectation criteria for convergence in probability of random empirical permutons, and verifies weak and in-probability convergence of the identity empirical permutons to `Permuton.id`.

**Main declarations**

- `ProbabilityTheory.Permuton.instSecondCountableTopology`, `ProbabilityTheory.Permuton.instBorelSpace`, `ProbabilityTheory.measurable_empiricalPermuton`, `ProbabilityTheory.continuous_integral_boundedContinuousFunction_permuton`: second countability, Borel space identification, measurability of `empiricalPermuton`, and weak continuity of bounded continuous test integrals.
- `ProbabilityTheory.unitSquare`, `ProbabilityTheory.projUnitSquare`, `ProbabilityTheory.Permuton.TendstoInProb`, `ProbabilityTheory.Permuton.tendstoInProb_of_forall_integral_tendstoInMeasure`: unit-square retraction, convergence in probability on `Permuton`, and its test-integral characterization.
- `ProbabilityTheory.Permuton.abs_integral_empiricalPermuton_sub_avg_le`, `ProbabilityTheory.Permuton.abs_integral_empiricalPermuton_sub_avg_left_le`, `ProbabilityTheory.Permuton.tendsto_sup_abs_integral_empiricalPermuton_sub_avg`, `ProbabilityTheory.Permuton.tendsto_sup_abs_integral_empiricalPermuton_sub_avg_left`: uniform cell-point approximation of empirical permuton integrals.
- `ProbabilityTheory.Permuton.tendstoInProb_empiricalPermuton_of_integral_sq`, `ProbabilityTheory.Permuton.tendstoInProb_empiricalPermuton_of_twoPoint_tendsto`: second-moment and two-point expectation criteria for convergence in probability of random empirical permutons.
- `ProbabilityTheory.Permuton.tendsto_empiricalPermuton_one`, `ProbabilityTheory.Permuton.tendstoInProb_empiricalPermuton_one`: convergence witnesses for the identity permutations.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


### Permuton Cut Distance, Pattern-Density Determinacy, and Equivalence of Topologies

`PaperLib.Probability.Permuton.CutDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/CutDistance.lean) · 25 public theorems · 6 definitions · 1,404 lines

Develops the **rectangle cut distance** `Permuton.cutDist` on `Permuton` and the equivalence of weak convergence, cut-distance convergence, and convergence of all finite pattern densities `Permuton.patternDensity` (from `PaperLib.Probability.Permuton.PatternDensity`) on `Permuton` under standard Lean axioms (Hoppen, Kohayakawa, Moreira, Ráth, and Sampaio, 2013, Lemma 5.3), plus quantitative Lipschitz stability of `Permuton.ofMeasurePreserving` under uniform perturbations.

**Main declarations**

- `ProbabilityTheory.Permuton.cutDist`, `ProbabilityTheory.Permuton.cutDist_eq_zero_iff`, `ProbabilityTheory.Permuton.abs_sklarCopula_sub_le_cutDist`, `ProbabilityTheory.Permuton.cutDist_le_four_mul_sSup_sklarCopula`: copula uniform bounds.
- `ProbabilityTheory.Permuton.continuous_cutDist`, `ProbabilityTheory.Permuton.tendsto_iff_cutDist_tendsto`, `ProbabilityTheory.Permuton.abs_patternDensity_sub_le_grid`, `ProbabilityTheory.Permuton.eq_of_forall_patternDensity_eq`, `ProbabilityTheory.Permuton.tendsto_iff_forall_patternDensity_tendsto`: topology equivalence.
- `ProbabilityTheory.Permuton.cutDist_ofMeasurePreserving_le`, `ProbabilityTheory.Permuton.tendsto_ofMeasurePreserving_of_tendstoUniformlyOn`: graph stability.

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### Sampled Pattern Continuity, Pattern-Density Convergence, and Pattern Determinacy of Permutons

`PaperLib.Probability.Permuton.Determinacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/Determinacy.lean) · 7 public theorems · 5 definitions · 1,091 lines

This module proves weak continuity of the `k`-fold product measure map and sampled `k`-point permutation probabilities `μ ↦ (μ.sampledPermLaw k hk).real {π}` (`[BBF+20, Thm 2.5]`), establishes the quantitative `k² / n` comparison bound between sampled permutation probabilities under `empiricalPermuton σ` and normalized pattern densities `patternDensity π (ofPerm _ σ)`, deduces convergence in probability of all pattern densities from convergence in probability of random empirical permutons, proves pattern-density determinacy of permutons (`[HKM+13, Lem 4.2]`) via Chebyshev's weak law of large numbers for empirical rank coordinates, and evaluates the size-`2` sampled permutation law of `Permuton.indep` to separate `Permuton.id ≠ Permuton.indep`.

**Main declarations**

- `ProbabilityTheory.Permuton.continuous_toProbMeasure_pi`, `ProbabilityTheory.Permuton.continuous_sampledPermLaw_singleton`: weak continuity of `k`-fold product measures and sampled `k`-point pattern probabilities on `Permuton`.
- `PatternPerm.abs_sampledPermLaw_empiricalPermuton_sub_patternDensity_le`: uniform `k² / n` comparison bound between `((empiricalPermuton σ).sampledPermLaw k hk).real {π}` and `patternDensity π (ofPerm _ σ)`.
- `ProbabilityTheory.Permuton.tendstoInProb_patternDensity_of_tendstoInProb`: convergence in probability of random empirical permutons implies convergence in probability of all normalized pattern densities.
- `ProbabilityTheory.Permuton.ext_of_forall_sampledPermLaw_eq`: pattern-density determinacy of permutons (`∀ k > 0, μ₁.sampledPermLaw k hk = μ₂.sampledPermLaw k hk → μ₁ = μ₂`).
- `ProbabilityTheory.Permuton.sampledPermLaw_indep_two`, `ProbabilityTheory.Permuton.id_ne_indep_of_sampledPermLaw`: evaluation of `sampledPermLaw 2` on `Permuton.indep` and separation witness `Permuton.id ≠ Permuton.indep`.

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### Empirical Permutons, Random Pattern Sampling, and Pattern Densities

`PaperLib.Probability.Permuton.Empirical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/Empirical.lean) · 41 public theorems · 7 definitions · 968 lines

Flags: 2 formalization caveats

This module embeds finite permutations `σ : Equiv.Perm (Fin n)` (`n ≥ 1`) into `Permuton` via the piecewise constant **empirical permuton** `empiricalPermuton σ`, identifies it with the canonical measure of the permutation checkerboard copula `Copula.checkerboardPerm σ`, establishes the almost-sure **sampled `k`-point permutation law** `Permuton.sampledPermLaw μ k hk` on `PatternPerm`, and develops normalized pattern densities `PatternPerm.patternDensity`.

**Main declarations**

- `ProbabilityTheory.empiricalCell`, `ProbabilityTheory.empiricalPermutonMeasure`, `ProbabilityTheory.empiricalPermuton`: `n × n` grid cells and the empirical permuton of `σ : Equiv.Perm (Fin n)` (`n ≥ 1`).
- `ProbabilityTheory.empiricalPermutonMeasure_eq_measure_checkerboardPerm`, `ProbabilityTheory.empiricalPermuton_eq_ofCopula_checkerboardPerm`, `ProbabilityTheory.empiricalPermuton_cell_mass`, `ProbabilityTheory.empiricalPermuton_injective`, `ProbabilityTheory.swap_empiricalPermuton`, `ProbabilityTheory.reflectFst_empiricalPermuton`, `ProbabilityTheory.reflectSnd_empiricalPermuton`: checkerboard identification, cell masses, injectivity, and dihedral equivariance.
- `ProbabilityTheory.IsDistinctCoords`, `ProbabilityTheory.inducedPatternPerm`, `ProbabilityTheory.ae_isDistinctCoords`, `ProbabilityTheory.Permuton.sampledPermLaw`, `ProbabilityTheory.Permuton.sampledPermLaw_id`, `ProbabilityTheory.Permuton.sampledPermLaw_antiId`: sampled `k`-point permutation laws of any permuton and evaluations on `Permuton.id` and `Permuton.antiId`.
- `PatternPerm.patternDensity`, `PatternPerm.sum_patternDensity_permsOfSize`: normalized pattern density `E(π, σ) / C(|σ|, |π|)` with `[0, 1]` bounds, dihedral invariance, and partition of unity over `permsOfSize k`.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### Graph Permuton Pushforward Convergence and Empirical Step Approximation

`PaperLib.Probability.Permuton.GraphPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/GraphPushforward.lean) · 13 public theorems · 1 definitions · 672 lines

Flags: 1 formalization caveat

This module establishes the equivalence between `L^p(unitUniformMeasure)` convergence (`1 ≤ p < ∞`) and weak convergence of graph measures `graphMeasure φ = unitUniformMeasure.map (fun x ↦ (x, φ x))` for measurable `[0, 1]`-valued functions, defines the piecewise constant empirical step function `empiricalStepFun σ` for `σ : Equiv.Perm (Fin n)` (`n ≥ 1`), and proves the explicit `1 / n` `1`-Wasserstein bound between `graphMeasure (empiricalStepFun σ)` and `(empiricalPermuton σ).toMeasure`.

**Main declarations**

- `ProbabilityTheory.hasFiniteMoment_graphMeasure`, `ProbabilityTheory.wassersteinEDist_graphMeasure_le_eLpNorm`: finite moments of `[0, 1]`-valued graph measures and `W_p` bound by `L^p(unitUniformMeasure)`.
- `ProbabilityTheory.tfae_tendsto_graphMeasure_eLpNorm`, `ProbabilityTheory.tendsto_graphMeasure_iff_eLpNorm`: three-way equivalence between `L^p` convergence for some `1 ≤ p < ∞`, `L^p` convergence for all `1 ≤ p < ∞`, and weak convergence of graph measures in `ProbabilityMeasure (ℝ × ℝ)`.
- `ProbabilityTheory.empiricalStepFun`, `ProbabilityTheory.empiricalStepFun_eq_on_Ioc`, `ProbabilityTheory.empiricalStepFun_mem_Icc`, `ProbabilityTheory.measurable_empiricalStepFun`, `ProbabilityTheory.wassersteinEDist_graphMeasure_empiricalStepFun_le`, `ProbabilityTheory.tendsto_empiricalPermuton_of_tendsto_eLpNorm_empiricalStepFun`: empirical step function, its `[0, 1]` bounds and measurability, `1 / n` Wasserstein-1 approximation of empirical permutons, and induced weak convergence corollary.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*


### Maazoun's Bijection and Distributional Self-Similarity Theorems

`PaperLib.Probability.Permuton.Maazoun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/Maazoun.lean) · 38 public theorems · 6 definitions · 959 lines

This module proves Maazoun's two foundational theorems on the one-parameter family of biased Brownian separable permuton laws `ProbabilityTheory.biasedBrownianSeparablePermutonLaw p` (`p : unitInterval`) under standard Lean axioms, develops deterministic subsquare mass, strip-restriction, topological-support localization, and innovation-marginal lemmas, and provides corollaries for recursive subsquare decompositions:

1. **Deterministic subsquare mass, strip-restriction, support-localization, and innovation-marginal lemmas**:
- `maazounSubsquare1`, `maazounSubsquare2`, `measure_maazounSubsquare1`, `measure_maazounSubsquare2`, `measure_strip_compl_maazounIntervalY1`, `measure_strip_compl_maazounIntervalY2`: exact interior subsquare masses `Δ 1` and `Δ 2` and vanishing vertical-strip complement masses.
- `restrict_strip1_maazounRescalePermuton`, `restrict_strip2_maazounRescalePermuton`: exact identification of `(maazounRescalePermuton Δ z₀ β μ₀ μ₁ μ₂).toMeasure` restricted to the interior vertical strips with the rescaled pushforwards of `μ₁` and `μ₂`.
- `mem_maazounIntervalY1_of_mem_support`, `mem_maazounIntervalY2_of_mem_support`, `ae_graphMeasure_mem_maazounIntervalY1`, `ae_graphMeasure_mem_maazounIntervalY2`: topological support and graph-function vertical localization over the interior subintervals.
- `map_delta_fstSample_maazounSourceMeasure`: under `maazounSourceMeasure p P`, the pair `(Δ, X₀)` has product law `Dirichlet(1/2, 1/2, 1/2) ⊗ unitUniformMeasure`.
2. **Maazoun's graph-bijection and self-similarity theorems**:
- `ae_exists_isAEMeasurePreservingBijection_biasedBrownianSeparable`: almost surely under `biasedBrownianSeparablePermutonLaw p`, the random permuton is induced via `Permuton.ofMeasurePreserving` by an almost-everywhere measure-preserving bijection on `[0, 1]`.
- `maazoun_self_similar_biasedBrownianSeparable`: exact distributional invariance `maazounTransformLaw p (biasedBrownianSeparablePermutonLaw p) = biasedBrownianSeparablePermutonLaw p`.
3. **Recursive subsquare decomposition corollaries**:
- `ae_graphMeasure_biasedBrownianSeparable`, `ae_measurePreserving_graphMeasure_biasedBrownianSeparable`, `hasLaw_maazounRescale_biasedBrownianSeparable`, `ae_maazounSource_of_ae_biasedBrownianSeparable`, `ae_maazounSource_bijection_and_subsquares`.

**Main definitions**

- `ProbabilityTheory.maazounIntervalX1`, `ProbabilityTheory.maazounIntervalY1`, `ProbabilityTheory.maazounSubsquare1`, `ProbabilityTheory.maazounIntervalX2`, `ProbabilityTheory.maazounIntervalY2`, `ProbabilityTheory.maazounSubsquare2`.

**Main results**

- `ProbabilityTheory.measure_maazounSubsquare1`, `ProbabilityTheory.measure_maazounSubsquare2`, `ProbabilityTheory.measure_strip_compl_maazounIntervalY1`, `ProbabilityTheory.measure_strip_compl_maazounIntervalY2`, `ProbabilityTheory.restrict_strip1_maazounRescalePermuton`, `ProbabilityTheory.restrict_strip2_maazounRescalePermuton`, `ProbabilityTheory.mem_maazounIntervalY1_of_mem_support`, `ProbabilityTheory.mem_maazounIntervalY2_of_mem_support`, `ProbabilityTheory.ae_graphMeasure_mem_maazounIntervalY1`, `ProbabilityTheory.ae_graphMeasure_mem_maazounIntervalY2`, `ProbabilityTheory.map_delta_fstSample_maazounSourceMeasure`.
- `ProbabilityTheory.ae_exists_isAEMeasurePreservingBijection_biasedBrownianSeparable`, `ProbabilityTheory.maazoun_self_similar_biasedBrownianSeparable`.
- `ProbabilityTheory.ae_graphMeasure_biasedBrownianSeparable`, `ProbabilityTheory.ae_measurePreserving_graphMeasure_biasedBrownianSeparable`, `ProbabilityTheory.hasLaw_maazounRescale_biasedBrownianSeparable`, `ProbabilityTheory.ae_maazounSource_of_ae_biasedBrownianSeparable`, `ProbabilityTheory.ae_maazounSource_bijection_and_subsquares`.
- `ProbabilityTheory.maazounRescalePermuton_id`, `ProbabilityTheory.maazounRescalePermuton_antiId`, `ProbabilityTheory.maazounTransformLaw_zero_id`, `ProbabilityTheory.maazounTransformLaw_one_antiId`, `ProbabilityTheory.biasedBrownianSeparable_extremal_base_cases`, `ProbabilityTheory.maazounTransformLaw_dirac_indep_ne`.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Maazoun 2019](https://doi.org/10.1017/s0963548319000300), *On the Brownian separable permuton*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### Graph Permutons and Continuum Order Level Functions

`PaperLib.Probability.Permuton.OrderFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/OrderFunction.lean) · 35 public theorems · 6 definitions · 773 lines

This module develops **graph permutons** `graphMeasure φ = unitUniformMeasure.map (fun x ↦ (x, φ x))` and **continuum order level functions** `orderLevelFun R t = unitUniformMeasure.real {x | R x t}` for measurable binary relations `R : ℝ → ℝ → Prop`.

**Main declarations**

- `ProbabilityTheory.graphMeasure`, `ProbabilityTheory.isPermuton_graphMeasure_iff`, `ProbabilityTheory.Permuton.ofMeasurePreserving`: graph measures of real functions and permutons induced by `unitUniformMeasure`-preserving maps.
- `ProbabilityTheory.orderLevelFun`, `ProbabilityTheory.measurable_orderLevelFun`, `ProbabilityTheory.IsAEContinuumTotalOrder`: order level functions and the almost-everywhere continuum total-order predicate.
- `ProbabilityTheory.map_orderLevelFun_eq_unitUniformMeasure`, `ProbabilityTheory.isPermuton_graphMeasure_orderLevelFun`, `ProbabilityTheory.Permuton.ofOrderRel`, `ProbabilityTheory.ae_rel_iff_orderLevelFun_lt`, `ProbabilityTheory.ae_eq_orderLevelFun_of_ae_iff`, `ProbabilityTheory.graphMeasure_orderLevelFun_congr`: Continuum Total-Order Uniformity and Order-Isomorphism Theorem.
- `ProbabilityTheory.isAEContinuumTotalOrder_lt`, `ProbabilityTheory.graphMeasure_orderLevelFun_lt_eq_id`, `ProbabilityTheory.rpsRel`, `ProbabilityTheory.not_isPermuton_graphMeasure_orderLevelFun_rpsRel`: standard strict order witness and rock-paper-scissors circular tournament counterexample.

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### Permuton Pattern-Density Continuity and Empirical Comparison

`PaperLib.Probability.Permuton.PatternDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/PatternDensity.lean) · 23 public theorems · 5 definitions · 728 lines

This module develops finite pattern densities on `ProbabilityTheory.Permuton`, annealed sampled permutation laws, weak/Wasserstein continuity, and quantitative comparison with empirical permutons under standard Lean axioms:

1. **Permuton pattern densities (`Permuton.patternDensity`) and annealed sample laws (`Permuton.annealedSampledPermLaw`)**: `[0, 1]` bounds, partition of unity, evaluations on `Permuton.id` and `Permuton.antiId`, vertical reflection duality, weak/Wasserstein continuity (`continuous_patternDensity`), and Giry measurability (`measurable_sampledPermLaw`).
2. **Empirical comparison (`abs_patternDensity_empiricalPermuton_sub_le`)**: explicit `C(|π|, 2) / |σ|` bound and limit transfer (`tendsto_patternDensity_of_tendsto_empiricalPermuton`).

**Main declarations**

- `PatternPerm.{instNeZeroSize, instDiscreteMeasurableSpace, measurable_empiricalPermuton}`
- `ProbabilityTheory.Permuton.{patternDensity, continuous_patternDensity, measurable_sampledPermLaw, annealedSampledPermLaw}`
- `ProbabilityTheory.{abs_patternDensity_empiricalPermuton_sub_le, tendsto_patternDensity_of_tendsto_empiricalPermuton}`

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### The Rectangular Norm and Metric on Permutons

`PaperLib.Probability.Permuton.RectMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/RectMetric.lean) · 34 public theorems · 4 definitions · 942 lines

The **rectangular norm** (or **rectangle norm**) of a finite signed Borel measure $\mu$ on $\mathbb{R} \times \mathbb{R}$ is \[ \lVert \mu \rVert_{\square} := \sup_{a, b, c, d \in \mathbb{R}} \bigl|\mu\bigl([a, b] \times [c, d]\bigr)\bigr|, \] inducing the **rectangular distance** $d_{\square}(\mu, \nu) := \lVert \mu - \nu \rVert_{\square}$ on `MeasureTheory.SignedMeasure (ℝ × ℝ)` and on the canonical permuton space `ProbabilityTheory.Permuton`.

**Main declarations**

- `ProbabilityTheory.rectNorm`, `ProbabilityTheory.rectDist`, `ProbabilityTheory.rectNorm_def`, `ProbabilityTheory.rectDist_def`: rectangular norm and distance on `SignedMeasure (ℝ × ℝ)`, with nonnegativity, symmetry, homogeneity, triangle inequality, definiteness `ProbabilityTheory.rectNorm_eq_zero_iff` via Jordan decomposition and $\pi$-$\lambda$ uniqueness, and convex-combination bounds `ProbabilityTheory.rectDist_sum_le` and `ProbabilityTheory.rectDist_sum_lt`.
- `ProbabilityTheory.Permuton.toSignedMeasure`, `ProbabilityTheory.Permuton.toSignedMeasure_def`, `ProbabilityTheory.Permuton.toSignedMeasure_injective`, `ProbabilityTheory.Permuton.toSignedMeasure_apply`, `ProbabilityTheory.Permuton.toSignedMeasure_mix`: embedding of `ProbabilityTheory.Permuton` into `SignedMeasure (ℝ × ℝ)` and linearity under convex mixtures.
- `ProbabilityTheory.Permuton.measure_vertical_line`, `ProbabilityTheory.Permuton.measure_horizontal_line`, `ProbabilityTheory.Permuton.measure_frontier_Icc_prod_Icc`, `ProbabilityTheory.Permuton.abs_measureReal_Icc_sub_le`: nullity of axis-parallel lines and rectangle frontiers, and $1$-Lipschitz continuity in rectangle endpoints.
- `ProbabilityTheory.Permuton.instMetricSpace`, `ProbabilityTheory.Permuton.dist_def`, `ProbabilityTheory.Permuton.abs_measureReal_sub_le_dist`, `ProbabilityTheory.Permuton.dist_le_of_forall_Icc`, `ProbabilityTheory.Permuton.exists_Icc_eq_dist`: `MetricSpace Permuton` instance whose underlying topology equals `Permuton.instTopologicalSpace`, rectangle bounds, and attainment of `dist μ ν` on `[0, 1] × [0, 1]`.
- `ProbabilityTheory.Permuton.dist_mix_le`, `ProbabilityTheory.Permuton.dist_mix_lt`, `ProbabilityTheory.Permuton.dist_le_half`, `ProbabilityTheory.Permuton.dist_id_antiId`, `ProbabilityTheory.Permuton.diam_univ`: convex mixture distance bounds, the sharp $1 / 2$ pairwise bound, exact distance $1 / 2$ between `Permuton.id` and `Permuton.antiId`, and diameter $1 / 2$ of `Permuton`.

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


### Sampling Convergence, Consistent Permutations, and Descent Concentration

`PaperLib.Probability.Permuton.SamplingConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/SamplingConvergence.lean) · 28 public theorems · 3 definitions · 877 lines

Flags: 1 formalization caveat

This module builds on `PaperLib.Probability.Permuton.PatternDensity` to formalize consistent permutation families and sampled descent concentration under standard Lean axioms:

1. **Consistent permutation sequences (`IsConsistentPermSeq`)**: uniform position deletion (`uniformDeleteKernel`), double-counting (`patternDensity_eq_avg_deletePos`), consistency of `sampledPermLaw`, invariance of expected finite pattern densities, and limit transfer.
2. **Sampled descent densities (`Permuton.descentDensity`), fourth-moment concentration, and parameter singularity**: continuity, `[0, 1]` bounds, binomial second/fourth central moment bounds, almost-sure convergence, and mutual singularity across distinct parameters.

**Main declarations**

- `PatternPerm.patternDensity_eq_avg_deletePos`
- `ProbabilityTheory.Permuton.{isConsistentPermSeq_sampledPermLaw, descentDensity, ae_tendsto_descentDensity_of_fourth_moment_le, ae_tendsto_descentDensity_of_map_des_eq_binomial, mutuallySingular_of_ae_tendsto_descentDensity}`
- `ProbabilityTheory.{uniformDeleteKernel, IsConsistentPermSeq, integral_patternDensity_of_isConsistentPermSeq, integral_patternDensity_of_isConsistentPermSeq_of_tendsto_law, integral_patternDensity_of_isConsistentPermSeq_of_ae_tendsto, integral_sub_mul_sq_binomial, integral_sub_mul_pow_four_binomial_le}`

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*


### The Biased Brownian Separable Permuton and Cographon

`PaperLib.Probability.Permuton.VervaatBrownianSeparable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/VervaatBrownianSeparable.lean) · 22 public theorems · 5 definitions · 951 lines

Flags: 1 formalization caveat

This module constructs the one-parameter family of **biased Brownian separable permutons** and **biased Brownian cographons** indexed by `p : unitInterval` on the product probability space `C(unitInterval, ℝ) × (ℕ → Bool)` equipped with `brownianSeparableProductMeasure p` (`vervaatExcursionMeasure ⊗ Bernoulli(p)^ℕ`), and establishes their order-theoretic well-posedness and Borel measurability:

1. **Product space, excursion-indexed continuum order, permuton, and cographon**: `brownianSeparableProductMeasure`, `brownianSeparableRel`, `brownianSeparablePermuton` (built via `Permuton.ofOrderRel` on the continuum total-order locus and `Permuton.id` outside), `brownianSeparableGraphon` on `(I, volume)`, and its cut-metric quotient class `brownianSeparableGraphonClass` in `GraphonSpaceI`.
2. **Strict-order laws and almost-sure continuum total order**: `brownianSeparableRel e S` is irreflexive and asymmetric for all `(e, S)`, transitive on `ℝ` whenever `IsGoodExcursionPath e`, and satisfies `IsAEContinuumTotalOrder` for `vervaatExcursionMeasure`-almost every `e` and all `S : ℕ → Bool`.
3. **Borel measurability**: the `{0, 1}`-valued indicator of `brownianSeparableRel`, `orderLevelFun`, the random permuton `brownianSeparablePermuton`, its finite-sample permutation laws `sampledPermLaw`, and the random cographon class `brownianSeparableGraphonClass` are all Borel measurable.

**Main declarations**

- `ProbabilityTheory.brownianSeparableProductMeasure`, `ProbabilityTheory.brownianSeparableRel`, `ProbabilityTheory.brownianSeparablePermuton`, `ProbabilityTheory.brownianSeparableGraphon`, `ProbabilityTheory.brownianSeparableGraphonClass`: product measure, excursion-indexed continuum order, biased Brownian separable permuton, and biased Brownian cographon.
- `ProbabilityTheory.irrefl_brownianSeparableRel`, `ProbabilityTheory.asymm_brownianSeparableRel`, `ProbabilityTheory.trans_brownianSeparableRel_of_isGoodExcursionPath`, `ProbabilityTheory.ae_isAEContinuumTotalOrder_brownianSeparableRel`: irreflexivity, asymmetry, transitivity on good excursion paths, and almost-sure continuum total order.
- `ProbabilityTheory.measurableSet_brownianSeparableRel`, `ProbabilityTheory.measurable_indicator_brownianSeparableRel`, `ProbabilityTheory.measurable_orderLevelFun_brownianSeparableRel_joint`, `ProbabilityTheory.measurable_orderLevelFun_brownianSeparableRel`, `ProbabilityTheory.measurable_brownianSeparablePermuton`, `ProbabilityTheory.measurable_sampledPermLaw_brownianSeparablePermuton`, `ProbabilityTheory.measurable_brownianSeparableGraphonClass`: joint and slice Borel measurability of the continuum order, level function, random permuton, sampled permutation kernel, and random cographon class.

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Maazoun 2019](https://doi.org/10.1017/s0963548319000300), *On the Brownian separable permuton*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*


### Wasserstein-1 Geometry of Permutons and Block-Gluing Contraction

`PaperLib.Probability.Permuton.Wasserstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Permuton/Wasserstein.lean) · 38 public theorems · 11 definitions · 1,187 lines

This module equips the space of permutons `ProbabilityTheory.Permuton` with the `1`-Wasserstein metric `Permuton.wassersteinDist` via `TauCeti.WassersteinSpace 1 (ℝ × ℝ)`, identifies it with the closed compact Polish subspace `Permuton.w1Subspace` of `TauCeti.WassersteinSpace 1 (ℝ × ℝ)` via `Permuton.homeomorphW1Subspace`, and constructs the block-gluing operator `Permuton.blockGlue` ($\mu \otimes_{(u, s)} \nu$) together with its randomized distributional operator `Permuton.blockGlueLaw p`, proving that `blockGlueLaw p` is a `(2 / 3)`-contraction in `W₁` with a unique fixed point.

**Main declarations**

- `ProbabilityTheory.Permuton.hasFiniteMoment`, `ProbabilityTheory.Permuton.toWassersteinSpace`, `ProbabilityTheory.Permuton.w1Subspace`, `ProbabilityTheory.Permuton.wassersteinDist`, `ProbabilityTheory.Permuton.homeomorphW1Subspace`, `ProbabilityTheory.Permuton.tendsto_iff_tendsto_wassersteinDist`, `ProbabilityTheory.Permuton.instPolishSpace`, `ProbabilityTheory.Permuton.instBorelSpace`: Wasserstein-1 metrization of `Permuton`, equivalence with weak convergence, Polishness, and Borel σ-algebra.
- `ProbabilityTheory.smul_map_unitUniformMeasure_affine`: scaled affine pushforward identity for `unitUniformMeasure`.
- `ProbabilityTheory.Permuton.blockGlue`, `ProbabilityTheory.Permuton.wassersteinDist_blockGlue_le`, `ProbabilityTheory.Permuton.wassersteinDist_blockGlue_left_le`, `ProbabilityTheory.Permuton.continuous_blockGlue`, `ProbabilityTheory.Permuton.blockGlueLaw`, `ProbabilityTheory.Permuton.contractingWith_blockGlueLaw`, `ProbabilityTheory.Permuton.existsUnique_fixedPoint_blockGlueLaw`: block gluing of permutons, joint continuity, coupling bound, and `(2 / 3)`-contraction of the recursive separable permuton distributional operator.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hoppen, Kohayakawa, Moreira et al. 2013](https://doi.org/10.1016/j.jctb.2012.09.003), *Limits of permutation sequences*; [Bassino, Bouvel, Féray et al. 2020](https://doi.org/10.4171/jems/993), *Universal limits of substitution-closed permutation classes*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


