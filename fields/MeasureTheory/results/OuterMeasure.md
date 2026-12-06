# Outer Measure

Area `PaperLib.MeasureTheory.OuterMeasure` of DeepMind's PaperLib: 5 modules, 308 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedOpenSet` | 97 | Bounded Open Sets, Compact Containment, and Inner Regular Envelopes |
| `DeGiorgiLetta` | 30 | The De Giorgi–Letta Measure Regularity Criterion |
| `DyadicFrostmanHausdorff` | 39 | Rogers–Munroe Method I & II Outer Measures, Dyadic Net Measure, and Frostman's Lemma |
| `Regularity` | 42 | Carathéodory and Borel Regular Outer Measures |
| `RogersMethodPacking` | 100 | Rogers–Munroe Method II Outer Measures, Packing Measure, and Modified Box Dimensions |

### Bounded Open Sets, Compact Containment, and Inner Regular Envelopes

`PaperLib.MeasureTheory.OuterMeasure.BoundedOpenSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/OuterMeasure/BoundedOpenSet.lean) · 97 public theorems · 14 definitions · 915 lines

This module develops the distributive lattice $\mathcal{A}_0(G)$ of bounded open subsets of a topological space $G$ equipped with a bornology, the compact containment relation $B \Subset A$, metric $\delta$-shrinkages and canonical inner exhaustions on pseudometric spaces, structural predicates on set functions $\alpha : \mathcal{A}_0(G) \to [0, \infty]$ (increasing, inner regular, subadditive, superadditive, and measure representations), and the inner regular envelope $\alpha_-(A) := \sup_{B \Subset A} \alpha(B)$.

**Main declarations**

- `PaperLib.MeasureTheory.BoundedOpenSet`: the distributive lattice $\mathcal{A}_0(G)$ of bounded open subsets of $G$, ordered by set inclusion via `SetLike`.
- `PaperLib.MeasureTheory.BoundedOpenSet.toOpens`, `PaperLib.MeasureTheory.BoundedOpenSet.sdiffClosed`: coercion to `TopologicalSpace.Opens G` and relative complement $A \setminus F$ by a closed set $F$.
- `PaperLib.MeasureTheory.BoundedOpenSet.IsCompactlyContained`: compact containment $B \Subset A$, meaning that $\overline{B}$ is compact and $\overline{B} \subseteq A$.
- `PaperLib.MeasureTheory.BoundedOpenSet.shrinkage`, `PaperLib.MeasureTheory.BoundedOpenSet.exhaustion`: metric $\delta$-shrinkage $\{x \in A : \delta < \mathrm{dist}(x, A^c)\}$ and canonical inner exhaustion $A_k := A_{((k+1)^{-1})}$.
- `PaperLib.MeasureTheory.BoundedOpenSet.exists_isCompactlyContained_between`, `PaperLib.MeasureTheory.BoundedOpenSet.exists_isCompactlyContained_of_sup`: compact interpolation and compact union splitting on proper pseudometric spaces.
- `PaperLib.MeasureTheory.IsIncreasing`, `PaperLib.MeasureTheory.IsInnerRegular`, `PaperLib.MeasureTheory.IsSubadditive`, `PaperLib.MeasureTheory.IsSuperadditive`, `PaperLib.MeasureTheory.IsMeasure`: structural predicates on set functions $\alpha : \mathcal{A}_0(G) \to [0, \infty]$.
- `PaperLib.MeasureTheory.setInnerRegularEnvelope`: the inner regular envelope $\alpha_-$ of $\alpha$, with preservation of superadditivity, subadditivity, inner regularity, and idempotence.

**Literature-linked results**

- *theorem, exact match* — Bounded open set lattice, compact containment B &lt;&lt; A, inner regular envelope, and De Giorgi-Letta structural predicates on set functions. (10 declarations; De Giorgi & Letta 1977; Ambrosio, Fusco & Pallara 2000)
- *theorem, exact match* — Stability of monotonicity, subadditivity, superadditivity, and idempotence under the inner regular envelope, plus necessity of the De Giorgi-Letta axioms for restrictions of Borel measures. (10 declarations; De Giorgi & Letta 1977; Ambrosio, Fusco & Pallara 2000)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [De Giorgi & Letta 1977](https://openalex.org/W207479366), *Une notion générale de convergence faible pour des fonctions croissantes d'ensemble*


### The De Giorgi–Letta Measure Regularity Criterion

`PaperLib.MeasureTheory.OuterMeasure.DeGiorgiLetta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/OuterMeasure/DeGiorgiLetta.lean) · 30 public theorems · 4 definitions · 488 lines

This module formalizes the De Giorgi–Letta measure regularity criterion for set functions $\alpha : \mathcal{A}_0(G) \to [0, \infty]$ defined on the distributive lattice $\mathcal{A}_0(G)$ of bounded open subsets of an ambient space $G$.

**Main declarations**

- `PaperLib.MeasureTheory.extendSetFunction`: extension of $\alpha : \mathcal{A}_0(G) \to [0, \infty]$ by $\infty$ outside $\mathcal{A}_0(G)$.
- `PaperLib.MeasureTheory.deGiorgiLettaOuterMeasure`: the Carathéodory outer measure generated by `PaperLib.MeasureTheory.extendSetFunction`.
- `PaperLib.MeasureTheory.deGiorgiLettaMeasure`: the Borel measure induced by `PaperLib.MeasureTheory.deGiorgiLettaOuterMeasure` when $\alpha(\emptyset) = 0$ and $\alpha$ is subadditive, superadditive, and inner regular.
- `PaperLib.MeasureTheory.IsMeasure.of_deGiorgiLetta`, `PaperLib.MeasureTheory.isMeasure_iff_of_apply_bot_eq_zero`, `PaperLib.MeasureTheory.isMeasure_iff`: sufficiency on Borel spaces and full equivalence on proper pseudometric Borel spaces.
- `PaperLib.MeasureTheory.isCaratheodoryRegular_deGiorgiLettaOuterMeasure`, `PaperLib.MeasureTheory.deGiorgiLettaOuterMeasure_iUnion_of_monotone`: Carathéodory regularity and monotone continuity of the De Giorgi–Letta outer measure.
- `PaperLib.MeasureTheory.isMeasure_setInnerRegularEnvelope`: Borel measure representation of the inner regular envelope $\alpha_-$ on proper pseudometric Borel spaces.
- `PaperLib.MeasureTheory.constTopSetFunction`, `PaperLib.MeasureTheory.not_isMeasure_constTopSetFunction`, `PaperLib.MeasureTheory.exists_not_isMeasure_of_regularity`: counterexample showing necessity of $\alpha(\emptyset) = 0$.

**Literature-linked results**

- *theorem, exact match* — Extension by infinity outside bounded open sets, associated Caratheodory outer measure, and induced Borel measure. (3 declarations; De Giorgi & Letta 1977; Ambrosio, Fusco & Pallara 2000)
- *theorem, exact match* — De Giorgi-Letta criterion: an increasing, subadditive, superadditive, inner-regular set function vanishing on the empty set restricts a Borel measure, with Caratheodory regularity and monotone continuity. (10 declarations; De Giorgi & Letta 1977; Ambrosio, Fusco & Pallara 2000)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [De Giorgi & Letta 1977](https://openalex.org/W207479366), *Une notion générale de convergence faible pour des fonctions croissantes d'ensemble*


### Rogers–Munroe Method I & II Outer Measures, Dyadic Net Measure, and Frostman's Lemma

`PaperLib.MeasureTheory.OuterMeasure.DyadicFrostmanHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/OuterMeasure/DyadicFrostmanHausdorff.lean) · 39 public theorems · 11 definitions · 1,392 lines

This module develops the metric outer measure theory underlying Hausdorff measures and Frostman's lemma in Euclidean space, under standard Lean axioms:

1. **Rogers–Munroe Method I and Method II Outer Measures**: constructs `methodIOuterMeasure` from an arbitrary covering family `ℱ : Set (Set X)` and gauge `τ : Set X → ℝ≥0∞` via `OuterMeasure.ofFunction`, restricts to `δ`-mesh covers `methodIPreOuterMeasure`, and takes the supremum `munroeMethodIIOuterMeasure` as `δ → 0⁺`. Proves Carathéodory's metric criterion (`munroeMethodII_meshDelta_isMetricOuterMeasure`), Borel measurability and Borel regularity (`munroeMethodII_borel_le_caratheodory`, `munroeMethodII_isBorelRegular`), exact identification with Hausdorff measure when `ℱ = Set.univ` and `τ S = ediam S ^ s`, and a counterexample showing Method I need not be metric (`exists_not_isMetric_methodIOuterMeasure`).
2. **Dyadic Net Outer Measure**: specializes Method II to dyadic cubes on `ι → ℝ` (`dyadicNetOuterMeasure`, `dyadicNetMeasure`) and establishes bi-Lipschitz comparability with Hausdorff measure with sharp covering constant `5 ^ Fintype.card ι` on `ι → ℝ` and transfer to `EuclideanSpace ℝ (Fin d)`.
3. **Frostman's Lemma on Compact Subsets**: proves that for compact `K` and `s ≥ 0`, `0 < μH[s] K` holds if and only if `K` supports a finite nonzero Borel measure satisfying the normalized Frostman ball-growth bound `μ (closedBall x r) ≤ ENNReal.ofReal (r ^ s)`, for `EuclideanSpace ℝ (Fin d)`, `ι → ℝ`, and `ℝ`.
4. **Middle-Third Cantor Set**: constructs the canonical uniform Cantor measure `cantorUniformMeasure`, proves `dimH cantorSet = ENNReal.ofReal (Real.log 2 / Real.log 3)` with `0 < μH[log 2 / log 3] cantorSet ≤ 1`, and gives an explicit Frostman witness and supercritical nullity witness.

**Main declarations**

- `PaperLib.MeasureTheory.OuterMeasure.methodIOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.methodIPreOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.munroeMethodIIOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.munroeMethodII_meshDelta_isMetricOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.exists_not_isMetric_methodIOuterMeasure`
- `PaperLib.MeasureTheory.OuterMeasure.dyadicNetOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.dyadicNetMeasure`, `PaperLib.MeasureTheory.OuterMeasure.dyadicNetMeasure_biLipschitz_hausdorffOuter`, `PaperLib.MeasureTheory.OuterMeasure.dyadicNetMeasure_biLipschitz_hausdorffOuter_euclidean`
- `PaperLib.MeasureTheory.OuterMeasure.frostmanLemma_compactPosHausdorff_ballGrowth`, `PaperLib.MeasureTheory.OuterMeasure.frostmanLemma_compactPosHausdorff_ballGrowth_pi`, `PaperLib.MeasureTheory.OuterMeasure.frostmanLemma_compactPosHausdorff_ballGrowth_real`, `PaperLib.MeasureTheory.OuterMeasure.frostmanLemma_compact_isFrostmanMeasure`
- `PaperLib.MeasureTheory.OuterMeasure.cantorUniformMeasure`, `PaperLib.MeasureTheory.OuterMeasure.middleThirdCantor_log2DivLog3_frostman_wit`, `PaperLib.MeasureTheory.OuterMeasure.not_hausdorffMeasure_pos_cantorSet_gt`

**Literature-linked results**

- *theorem, exact match* — Method I/II outer measures, dyadic net outer measure and Borel measure, and the uniform Cantor measure witness. (6 declarations; Mattila 1995; Falconer 2003; Federer 1996)
- *theorem, exact match* — Metric outer measure property and Borel regularity of Method II, coincidence with Hausdorff measure, and bi-Lipschitz equivalence of dyadic net measure with Hausdorff measure. (7 declarations; Mattila 1995; Federer 1996)
- *theorem, exact match* — Frostman's lemma: every compact subset of positive s-dimensional Hausdorff measure supports a nontrivial Borel measure satisfying s-dimensional ball-growth bounds, with the middle-thirds Cantor witness. (6 declarations; Frostman 1935; Mattila 1995; Falconer 2003)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Frostman 1935](https://openalex.org/W620650252), *Potentiel d'équilibre et capacité des ensembles : Avec quelques applications à la théorie des fonctions*


### Carathéodory and Borel Regular Outer Measures

`PaperLib.MeasureTheory.OuterMeasure.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/OuterMeasure/Regularity.lean) · 42 public theorems · 6 definitions · 827 lines

An outer measure `m : MeasureTheory.OuterMeasure X` on a type `X` is *Carathéodory regular* (`PaperLib.MeasureTheory.OuterMeasure.IsCaratheodoryRegular`) when every subset `E ⊆ X` admits a Carathéodory-measurable hull `H ⊇ E` satisfying `m H = m E`. When `X` is equipped with a topology, `m` is *Borel regular* (`PaperLib.MeasureTheory.OuterMeasure.IsBorelRegular`) when every Borel subset of `X` is Carathéodory measurable (`borel X ≤ m.caratheodory`) and every subset `E ⊆ X` admits a Borel hull `B ⊇ E` satisfying `m B = m E`. Every Borel regular outer measure is Carathéodory regular (`PaperLib.MeasureTheory.OuterMeasure.IsBorelRegular.isCaratheodoryRegular`), whereas Carathéodory regularity requires no topology and is strictly weaker even on `ℝ` (`PaperLib.MeasureTheory.OuterMeasure.exists_isCaratheodoryRegular_not_isBorelRegular_real`).

**Main declarations**

- `PaperLib.MeasureTheory.OuterMeasure.IsCaratheodoryRegular`, `PaperLib.MeasureTheory.OuterMeasure.caratheodoryHull`: Carathéodory regularity mixin on `MeasureTheory.OuterMeasure X` and chosen Carathéodory-measurable hull.
- `PaperLib.MeasureTheory.OuterMeasure.IsBorelRegular`, `PaperLib.MeasureTheory.OuterMeasure.borelHull`, `PaperLib.MeasureTheory.OuterMeasure.IsBorelRegular.isCaratheodoryRegular`: Borel regularity mixin on a topological space `X`, chosen Borel hull, and implication to Carathéodory regularity.
- `PaperLib.MeasureTheory.OuterMeasure.isCaratheodoryRegular_iff_eq_iInf`, `PaperLib.MeasureTheory.OuterMeasure.isCaratheodoryRegular_iff_trim_eq`, `PaperLib.MeasureTheory.OuterMeasure.isCaratheodoryRegular_iff_exists_measure`, `PaperLib.MeasureTheory.OuterMeasure.isBorelRegular_iff_trim_eq`, `PaperLib.MeasureTheory.OuterMeasure.isBorelRegular_iff_exists_measure`: characterizations via measurable-hull infima, trim invariance, and measure-induced outer measures.
- `PaperLib.MeasureTheory.OuterMeasure.threeValOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.not_isCaratheodoryRegular_threeValOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.exists_isCaratheodoryRegular_real`, `PaperLib.MeasureTheory.OuterMeasure.exists_not_isCaratheodoryRegular_real`, `PaperLib.MeasureTheory.OuterMeasure.exists_isBorelRegular_real`, `PaperLib.MeasureTheory.OuterMeasure.exists_not_isBorelRegular_real`, `PaperLib.MeasureTheory.OuterMeasure.exists_isCaratheodoryRegular_not_isBorelRegular_real`: regular, non-regular, and separating outer measure witnesses.
- `PaperLib.MeasureTheory.OuterMeasure.isCaratheodoryRegular_ofFunction`, `PaperLib.MeasureTheory.OuterMeasure.isCaratheodoryRegular_inducedOuterMeasure`, `PaperLib.MeasureTheory.OuterMeasure.IsMetric.isBorelRegular_ofFunction`, `PaperLib.MeasureTheory.OuterMeasure.IsMetric.isCaratheodoryRegular_ofFunction`: sufficient covering criteria for Carathéodory and Borel regularity.
- `PaperLib.MeasureTheory.OuterMeasure.iUnion_of_monotone`, `PaperLib.MeasureTheory.OuterMeasure.iUnion_eq_iSup_accumulate`, `PaperLib.MeasureTheory.OuterMeasure.liminf_le`: monotone continuity from below and Fatou's lemma on arbitrary sequences of sets.
- `PaperLib.MeasureTheory.OuterMeasure.IsCaratheodoryRegular.smul`, `PaperLib.MeasureTheory.OuterMeasure.IsCaratheodoryRegular.restrict`, `PaperLib.MeasureTheory.OuterMeasure.IsBorelRegular.smul`: permanence under scalar multiplication and Carathéodory-measurable restriction.

**Literature-linked results**

- *theorem, exact match* — Caratheodory regularity and Borel regularity predicates on outer measures and their chosen measurable hulls. (4 declarations; Evans & Gariepy 2015; Federer 1996)
- *theorem, exact match* — Trim and measure-extension characterizations of Caratheodory and Borel regularity, regularity of metric Method I constructions, monotone continuity, and Fatou-type liminf inequality. (10 declarations; Evans & Gariepy 2015; Federer 1996; Mattila 1995)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Rogers–Munroe Method II Outer Measures, Packing Measure, and Modified Box Dimensions

`PaperLib.MeasureTheory.OuterMeasure.RogersMethodPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/OuterMeasure/RogersMethodPacking.lean) · 100 public theorems · 9 definitions · 1,351 lines

This file develops Rogers–Munroe Method I and II outer measures, the Tricot–Taylor–Sullivan packing measure and packing dimension, and modified box-counting dimensions:

1. Rogers–Munroe Method I and II outer measures (`rogersMethodOne`, `rogersMethodTwoApprox`, `rogersMethodTwo`, `rogersMethodTwoMeasure`), Carathéodory metric additivity, and Borel regularity for Borel covering classes.
2. Tricot–Taylor–Sullivan packing measure and dimension (`tricardPackingOuter`, `tricardPackingMeasure`, `tricardPackingDim`) from `packingPreMeasure`, with the Zorn-net comparison `μH[s] E ≤ (2 : ℝ≥0∞) ^ s * tricardPackingMeasure s E` and equality at `s = 0`.
3. Modified lower box dimension (`modifiedLowerBoxDim`) paired with `Metric.modifiedUpperBoxDim`, Tricot's identity, Baire category homogeneity for upper box dimension, and the dimension inequality chains.
4. Examples on `[0, 1]`, `ℚ ∩ [0, 1]`, and `ℝ` (including strict inequality `rogersMethodOne < rogersMethodTwo`).

**Public declarations** (extracted from source; the module docstring lists none)

`rogersMethodOne`, `rogersMethodOne_def`, `rogersMethodOne_apply`, `rogersMethodOne_le`, `rogersMethodOne_anti_cover`, `rogersMethodOne_mono_gauge`, `rogersMethodOne_exists_borel_superset`, `rogersMethodOne_trim_borel_eq`, `rogersMethodTwoApprox`, `rogersMethodTwoApprox_def`, `rogersMethodTwoApprox_apply`, `rogersMethodTwoApprox_le`, `rogersMethodTwoApprox_anti_radius`, `rogersMethodTwoApprox_mono_nat`, `rogersMethodTwoApprox_anti_cover`, `rogersMethodTwoApprox_mono_gauge`, `rogersMethodOne_le_rogersMethodTwoApprox`, `rogersMethodTwo`, `rogersMethodTwo_def`, `rogersMethodTwo_apply`, `rogersMethodTwo_anti_cover`, `rogersMethodTwo_mono_gauge`, `rogersMethodOne_le_rogersMethodTwo`, `tendsto_rogersMethodTwoApprox`, `tendsto_rogersMethodTwoApprox_nat`, `rogersMethodTwo_eq_iSup_nat`, `rogersMethodTwoApprox_univ_eq_mkMetric'_pre`, `rogersMethodTwo_univ_eq_mkMetric'`, `rogersMethodTwo_isCaratheodoryMetricOuter`, `borel_le_caratheodory_rogersMethodTwo`, `rogersMethodTwo_exists_borel_superset`, `rogersMethodTwo_isBorelRegular`, `trim_rogersMethodTwo_borel`, `trim_rogersMethodTwo`, `rogersMethodTwoMeasure`, `rogersMethodTwoMeasure_def`, `rogersMethodTwoMeasure_apply_of_measurableSet`, `rogersMethodTwoMeasure_toOuterMeasure`, `rogersMethodTwoMeasure_apply`, `tricardPackingOuter` …

**Literature-linked results**

- *theorem, exact match* — Method I and Method II outer measure constructions from a covering family and gauge function. (4 declarations; Mattila 1995; Federer 1996; Taylor 1973)
- *theorem, exact match* — Packing outer measure, packing measure, packing dimension, and modified lower box-counting dimension. (4 declarations; Taylor & Tricot 1985; Tricot 1982; Mattila 1995; Falconer 2003)
- *theorem, exact match* — Method II yields a Caratheodory metric and Borel regular outer measure, strictly dominating Method I on explicit real witnesses. (5 declarations; Mattila 1995; Federer 1996; Taylor 1973)
- *theorem, exact match* — Tricot's identity equating packing dimension with modified upper box dimension, Baire-category homogeneity equalities, and the Hausdorff &lt;= lower box &lt;= packing &lt;= upper box dimension chain. (10 declarations; Tricot 1982; Taylor & Tricot 1985; Cutler 1995; Joyce & Preiss 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Taylor 1973](https://doi.org/10.1017/cbo9780511662478), *Introduction to Measure and Integration*; [Taylor & Tricot 1985](https://doi.org/10.1090/s0002-9947-1985-0776398-8), *Packing Measure, and its Evaluation for a Brownian Path*; [Tricot 1982](https://doi.org/10.1017/s0305004100059119), *Two definitions of fractional dimension*; [Cutler 1995](https://doi.org/10.1215/ijm/1255986272), *The density theorem and Hausdorff inequality for packing measure in general metric spaces*; [Joyce & Preiss 1995](https://doi.org/10.1112/s002557930001130x), *On the existence of subsets of finite positive packing measure*


