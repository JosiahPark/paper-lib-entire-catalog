# Capacity

Area `PaperLib.MeasureTheory.Capacity` of DeepMind's PaperLib: 22 modules, 1,019 public theorems, 168 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasicProbAssignment` | 24 | Shafer Basic Probability Assignments and Möbius Inversion on Power Sets |
| `BeliefFunction` | 46 | Finitely Additive Probabilities and Dempster–Shafer Belief Functions |
| `Choquet` | 66 | Choquet Capacities and Choquet's Capacitability Theorem |
| `ChoquetAlternatingIntegral/TwoAlternatingCore` | 26 | Two-Alternating Capacities, Asymmetric Choquet Integral, Schmeidler Characterization, and Core |
| `ChoquetCapacitability` | 27 | Choquet's Capacitability Theorem, Projection Capacities, and Borel Outer Extensions |
| `ChoquetComonotone` | 7 | Comonotonicity and Comonotonic Additivity for the Choquet Integral |
| `ChoquetIntegrability` | 31 | Unbounded Choquet Integrability, Elementary Calculus, and Probability Agreement |
| `ChoquetIntegral` | 47 | Choquet Integration for Monotone and Submodular Capacities |
| `ChoquetLp` | 14 | Choquet $L^p$ Spaces, Choquet–Markov Inequalities, and Convergence in Capacity |
| `ChoquetSubadditivity` | 16 | Dyadic Step Approximation and Choquet Subadditivity |
| `ChoquetSubmodular/ChoquetCoreSchmeidler` | 74 | Choquet Capacities, Comonotonic Additivity, Schmeidler–Lovász Equivalence, and Core Representation |
| `DecompositionIntegral` | 16 | Decomposition-Type Nonlinear Integrals on Monotone Measure Spaces |
| `MonotoneMeasure` | 20 | Monotone and Sub-Additive Set Functions on Measurable Spaces |
| `Nonadditive/Basic` | 83 | Nonadditive Monotone Set Measures and Survival Functions |
| `Nonadditive/Integrals` | 84 | Discrete Order Statistics and Nonlinear Integrals for Monotone Set Measures |
| `Normalized` | 32 | Normalized Capacities, Continuity Predicates, and Submodular Examples |
| `PanIntegralComparison` | 17 | Boolean Atom Refinement and Decomposition Integral Comparisons |
| `PanIntegralLinearity` | 4 | Additivity and Nonnegative Homogeneity of the Pan Integral |
| `SetCapacity` | 217 | Set Capacities on Set Families and Measurable Spaces |
| `SetFunction` | 103 | Non-Additive Set Functions, Variation, Semivariation, and Atoms |
| `SimpleDecompRepr` | 46 | Simple-Function Representations and Decomposition Families |
| `UncertaintyMeasure` | 19 | Liu Uncertainty Measures and Choquet Expectation Inequalities |

### Shafer Basic Probability Assignments and Möbius Inversion on Power Sets

`PaperLib.MeasureTheory.Capacity.BasicProbAssignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/BasicProbAssignment.lean) · 24 public theorems · 3 definitions · 752 lines

This module establishes Shafer's basic probability assignment and Boolean Möbius inversion correspondence for Dempster–Shafer belief functions on finite power sets and characterizes minimal positive-belief sets, certainty cores, and additive belief functions via singleton masses under standard Lean axioms.

**Main declarations**

- `MeasureTheory.beliefOfMass`, `MeasureTheory.IsBasicProbAssignment`, `MeasureTheory.mobiusMass`, `IsBasicProbAssignment.isBeliefFunction_beliefOfMass`, `MeasureTheory.beliefOfMass_mobiusMass`, `MeasureTheory.mobiusMass_beliefOfMass`, `IsBeliefFunction.mobiusMass_nonneg`, `IsBeliefFunction.isBasicProbAssignment_mobiusMass`, `MeasureTheory.isBeliefFunction_iff_exists_isBasicProbAssignment`: Shafer basic probability assignments and Boolean Möbius inversion on finite power sets.
- `MeasureTheory.mobiusMass_eq_of_forall_ssubset_eq_zero`, `IsBeliefFunction.tsum_indicator_le_one_of_forall_ssubset_eq_zero`, `IsBeliefFunction.sum_le_one_of_forall_ssubset_eq_zero`, `IsBeliefFunction.sInter_eq_one`, `IsBeliefFunction.sInter_eq_one_eq_sUnion_mobiusMass_pos`, `IsBeliefFunction.isFinitelyAdditive_iff_tsum_singleton_eq_one`: minimal positive-belief elements, core of a belief function, and singleton characterization of additive belief functions.

**Literature-linked results**

- *theorem, exact match* — Shafer's Möbius inversion characterization: a set function on a finite power set is a Dempster–Shafer belief function iff it arises from a unique basic probability assignment. (1 declaration; Shafer 2020; Chateauneuf & Jaffray 1989)

**Sources**: [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Chateauneuf & Jaffray 1989](https://doi.org/10.1016/0165-4896(89)90056-5), *Some characterizations of lower probabilities and other monotone capacities through the use of Möbius inversion*


### Finitely Additive Probabilities and Dempster–Shafer Belief Functions

`PaperLib.MeasureTheory.Capacity.BeliefFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/BeliefFunction.lean) · 46 public theorems · 4 definitions · 619 lines

This module develops finitely additive real-valued valuations and probability measures on general Boolean algebras, proves the exact Boolean inclusion–exclusion identity, and defines Dempster–Shafer belief functions (totally monotone normalized capacities) on Boolean algebras together with their supermodularity, superadditivity, monotonicity, filter-of-certainty, and additivity characterizations, and the vacuous belief sharpness witness under standard Lean axioms.

**Main declarations**

- `MeasureTheory.IsFinitelyAdditive`, `IsFinitelyAdditive.sup_eq_sum_of_pairwiseDisjoint`, `IsFinitelyAdditive.sup_add_inf`, `IsFinitelyAdditive.sup_eq_inclusionExclusion`: finitely additive valuations, modularity, and the Boolean inclusion–exclusion identity.
- `MeasureTheory.IsBooleanProbMeasure`, `MeasureTheory.isBooleanProbMeasure_iff_fin_pairwiseDisjoint`: finitely additive probability measures on Boolean algebras and equivalence with finite pairwise-disjoint additivity.
- `MeasureTheory.IsBeliefFunction`, `IsBeliefFunction.inclusionExclusion_le`, `IsBeliefFunction.sup_add_inf_ge`, `IsBeliefFunction.add_le_sup_of_disjoint`, `IsBeliefFunction.sum_le_sup_of_pairwiseDisjoint`, `IsBeliefFunction.mono`, `IsBeliefFunction.finsetInf_eq_one`: Dempster–Shafer belief functions and fundamental capacity properties.
- `MeasureTheory.isBooleanProbMeasure_iff_isBeliefFunction_and_isFinitelyAdditive`, `IsBeliefFunction.isFinitelyAdditive_iff_forall_add_compl_eq_one`: characterizations of finitely additive belief functions on Boolean algebras.
- `MeasureTheory.vacuousBelief`, `MeasureTheory.isBeliefFunction_vacuousBelief`, `MeasureTheory.not_isFinitelyAdditive_vacuousBelief`: non-vacuity and sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Boolean inclusion–exclusion identity for finitely additive valuations. (1 declaration; Shafer 2020; Halmos 1950)

**Sources**: [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Chateauneuf & Jaffray 1989](https://doi.org/10.1016/0165-4896(89)90056-5), *Some characterizations of lower probabilities and other monotone capacities through the use of Möbius inversion*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*


### Choquet Capacities and Choquet's Capacitability Theorem

`PaperLib.MeasureTheory.Capacity.Choquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/Choquet.lean) · 66 public theorems · 8 definitions · 1,092 lines

This module develops Choquet's difference inequality for monotone submodular functions, alternating capacities of order two on compact subsets (`TopologicalSpace.Compacts X`), extended-real and real-valued inner and outer capacities, and Choquet's capacitability theorem, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.MeasureTheory.IsRightContinuousOnCompacts`, `PaperLib.MeasureTheory.IsAlternatingCapacityOfOrderTwo`: right-continuity on compact sets and Choquet's alternating capacities of order two on `TopologicalSpace.Compacts X`.
- `PaperLib.MeasureTheory.innerCapacityE`, `PaperLib.MeasureTheory.outerCapacityE`, `PaperLib.MeasureTheory.innerCapacity`, `PaperLib.MeasureTheory.outerCapacity`: extended-real and real-valued inner and outer capacities.
- `PaperLib.MeasureTheory.diracCapacity`, `PaperLib.MeasureTheory.hitsIooCapacity`: concrete alternating and non-right-continuous monotone submodular capacities on `ℝ`.

**Main results**

- In `PaperLib.IsSubmodular`:
- `finsetSup'_sub_le_sum_sub`, `finsetSup_sub_le_sum_sub`, `biUnion_sub_le_sum_sub`: Choquet's difference inequality on lattices and set families.
- In `PaperLib.MeasureTheory`:
- `submodular_biUnion_sub_le_sum_sub`: Choquet's difference inequality on lattice families of sets.
- `exists_compacts_sup_eq_of_subset_union`: compact splitting for open binary covers in normal Hausdorff spaces.
- `tendsto_of_antitone_compacts`, `iInf_of_antitone_compacts`: downward continuity along decreasing sequences of compact sets.
- In `PaperLib.MeasureTheory.IsAlternatingCapacityOfOrderTwo`:
- `innerCapacityE_union_add_inter_le_of_isOpen`, `isSubmodular_outerCapacityE`, `isSubmodular_outerCapacity`, `outerCapacityE_iUnion_of_monotone`, `outerCapacity_iUnion_of_monotone`: submodularity and monotone upward continuity of outer capacities.
- `innerCapacityE_eq_outerCapacityE_of_analyticSet`, `innerCapacity_eq_outerCapacity_of_analyticSet`, `innerCapacity_eq_outerCapacity_of_measurableSet`, `isSubmodular_outerCapacity_of_compactSpace`, `innerCapacity_eq_outerCapacity_of_analyticSet_of_compactSpace`, `innerCapacity_eq_outerCapacity_of_measurableSet_of_compactSpace`: Choquet's capacitability theorem for analytic sets and Borel sets in Polish and compact spaces.

**Literature-linked results**

- *theorem, exact match* — Choquet's capacitability theorem: every analytic set is capacitable (inner capacity equals outer capacity) for any alternating capacity of order two. (1 declaration; Choquet 1954; Kechris 1995)

**Sources**: [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*


### Two-Alternating Capacities, Asymmetric Choquet Integral, Schmeidler Characterization, and Core

`PaperLib.MeasureTheory.Capacity.ChoquetAlternatingIntegral.TwoAlternatingCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetAlternatingIntegral/TwoAlternatingCore.lean) · 26 public theorems · 9 definitions · 1,070 lines

This module develops finite real-valued capacities on measurable spaces (`v : Set Ω → ℝ` with `v ∅ = 0` and monotonicity on measurable sets), conjugate duality between submodular (2-alternating) and supermodular (2-monotone) capacities, Schmeidler's representation theorem for monotone comonotonically additive functionals, the Choquet–Schmeidler subadditivity and superadditivity equivalences, additive core attainment and supremum/infimum representations over bounded charges, and Dempster–Shafer belief/plausibility duality under standard Lean axioms.

**Main declarations**

- All public declarations below live in `PaperLib.MeasureTheory.SetCapacity`:
- `isMonotoneCapacity_of_boundedCharge`, `isMonotoneCapacity_conjugate`, `isSubmodularCapacity_conjugate_iff`, `isSupermodular_conjugate_iff`: capacity monotonicity for nonnegative bounded charges and conjugate duality between submodularity and supermodularity.
- `choquetIntegral_indicator_add_indicator`: exact Choquet integral of `A.indicator 1 + B.indicator 1` as `v (A ∪ B) + v (A ∩ B)`.
- `schmeidler_comonotonicAdditive_representation`: Schmeidler's characterization of monotone comonotonically additive functionals on bounded measurable functions.
- `choquetIntegral_subadditive_iff_isSubmodularCapacity`, `choquetIntegral_superadditive_iff_isSupermodular`: Choquet–Schmeidler subadditivity and superadditivity equivalences.
- `additiveCore`, `mem_additiveCore_iff`, `lowerAdditiveCore`, `mem_lowerAdditiveCore_iff`, `mem_lowerAdditiveCore_iff_mem_additiveCore_conjugate`, `integral_le_choquetIntegral_of_mem_additiveCore`, `choquetIntegral_le_integral_of_mem_lowerAdditiveCore`, `exists_mem_additiveCore_integral_eq_choquetIntegral`, `choquetIntegral_eq_sSup_additiveCore`, `exists_mem_lowerAdditiveCore_integral_eq_choquetIntegral`, `choquetIntegral_eq_sInf_lowerAdditiveCore`: unnormalized upper and lower additive cores, core duality, attainment, and envelope representations.
- `isSupermodular_of_isBeliefFunction`, `isSubmodularCapacity_conjugate_of_isBeliefFunction`, `choquetIntegral_conjugate_eq_sSup_additiveCore`, `choquetIntegral_belief_eq_sInf_lowerAdditiveCore`, `fin3ExampleMass`, `fin3ExampleMass_apply`, `isBasicProbAssignment_fin3ExampleMass`, `isBeliefFunction_fin3ExampleBelief`, `fin3ExampleBelief_nonadditive_separation`, `exists_isSupermodularCapacity_not_isBeliefFunction_fin3`: Dempster–Shafer belief/plausibility duality, concrete finite separation witness on `Fin 3`, and strict inclusion sharpness on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Schmeidler representation theorem: any monotone comonotonically additive functional on bounded measurable functions is the Choquet integral against a monotone capacity. (1 declaration; Schmeidler 1986; Schmeidler 1989; Denneberg 1994)
- *theorem, exact match* — Core representation for 2-monotone capacities: the Choquet integral equals the infimum of integrals over the lower additive core. (1 declaration; Schmeidler 1986; Shapley 1971; Denneberg 1994)
- *theorem, exact match* — Upper-expectation core representation of the Choquet integral with respect to the plausibility function dual to a belief function. (1 declaration; Shafer 2020; Chateauneuf & Jaffray 1989; Schmeidler 1989)

**Sources**: [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*; [Schmeidler 1989](https://doi.org/10.2307/1911053), *Subjective Probability and Expected Utility without Additivity*; [Shapley 1971](https://doi.org/10.1007/bf01753431), *Cores of convex games*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Chateauneuf & Jaffray 1989](https://doi.org/10.1016/0165-4896(89)90056-5), *Some characterizations of lower probabilities and other monotone capacities through the use of Möbius inversion*


### Choquet's Capacitability Theorem, Projection Capacities, and Borel Outer Extensions

`PaperLib.MeasureTheory.Capacity.ChoquetCapacitability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetCapacitability.lean) · 27 public theorems · 3 definitions · 599 lines

Develops Choquet's capacitability theorem for general `ℝ≥0∞`-valued Choquet capacities (`MeasureTheory.IsChoquetCapacity`) under standard Lean axioms, together with projection Choquet capacities and Borel outer extensions of set functions:

1. **Choquet's Capacitability Theorem for `IsChoquetCapacity`**: on any first-countable Hausdorff space `X`, every analytic set `E` contained in a compact set `S` satisfies `innerCompactCapacity C E = C E` for every Choquet capacity `C` (`IsChoquetCapacity.innerCompactCapacity_eq_of_analyticSet_subset_isCompact`). On `σ`-compact first-countable Hausdorff spaces (including compact first-countable Hausdorff spaces and `σ`-compact Polish Borel spaces), every analytic set and every Borel measurable set is inner-approximable in capacity by compact subsets.
2. **Projection Choquet Capacity** (Choquet 1954, Example 37.2; Dellacherie–Meyer 1978, III.44): for Hausdorff spaces `U, V` and an opens-measurable measure `μ` on `U` finite on compact sets, `MeasureTheory.projectionChoquetCapacity μ E = μ (Prod.fst '' E)` is a strongly subadditive Choquet capacity.
3. **Borel Outer Extension of a Set Function**: `MeasureTheory.borelOuterExtension V₀ A = ⨅ (B) (_ : MeasurableSet B) (_ : A ⊆ B), V₀ B` agrees with `V₀` on measurable sets, inherits upward continuity on arbitrary subsets from upward continuity of `V₀` on measurable sets, and defines a Choquet capacity on Hausdorff spaces with measurable opens.
4. **Concrete Positive and Sharpness Witnesses**: inner-compact capacity evaluation on the open diagonal of `[0, 1] × [0, 1]`, and a Cantor diagonal construction on Baire space `ℕ → ℕ` showing `innerCompactCapacity C Set.univ = 0 < 1 = C Set.univ` when `σ`-compactness / compact containment is omitted.

**Main definitions**

- `MeasureTheory.projectionChoquetCapacity`: first-coordinate projection capacity `E ↦ μ (Prod.fst '' E)` on `U × V`.
- `MeasureTheory.borelOuterExtension`: measurable outer envelope of `V₀ : Set X → ℝ≥0∞`.

**Main results**

- All declarations live in `namespace MeasureTheory`:
- `AnalyticSet.inter_isClosed`
- `IsChoquetCapacity.innerCompactCapacity_eq_of_analyticSet_subset_isCompact`
- `IsChoquetCapacity.innerCompactCapacity_eq_of_analyticSet_of_sigmaCompact`
- `IsChoquetCapacity.innerCompactCapacity_eq_of_analyticSet_of_compactSpace`
- `IsChoquetCapacity.innerCompactCapacity_eq_of_measurableSet_of_sigmaCompact`
- `IsChoquetCapacity.innerCompactCapacity_eq_of_measurableSet_of_compactSpace`
- `projectionChoquetCapacity_def`, `projectionChoquetCapacity_apply`
- `isStronglySubadditiveCapacity_projectionChoquetCapacity`, `isSubadditiveCapacity_projectionChoquetCapacity`
- `isChoquetCapacity_projectionChoquetCapacity`, `isChoquetCapacity_projection`
- `innerCompactCapacity_projectionChoquetCapacity_eq_of_subset_isCompact`, `innerCompactCapacity_projectionChoquetCapacity_eq_of_sigmaCompact`
- `borelOuterExtension_def`, `borelOuterExtension_apply`, `borelOuterExtension_eq_of_measurableSet`, `borelOuterExtension_iUnion_of_monotone`, `isChoquetCapacity_borelOuterExtension`
- `innerCompactCapacity_projectionChoquetCapacity_openDiagonal_unitSquare`, `exists_choquetCapacity_nat_nat_innerCompactCapacity_lt`

**Literature-linked results**

- *theorem, exact match* — Choquet's capacitability theorem for general Choquet capacities: every analytic subset of a compact set equals the supremum of capacities of its compact subsets. (1 declaration; Choquet 1954; Kechris 1995)
- *theorem, close match* — Outer extension of a monotone continuous Borel set function yields a Choquet capacity. (1 declaration; Choquet 1954; Kechris 1995)

**Sources**: [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Comonotonicity and Comonotonic Additivity for the Choquet Integral

`PaperLib.MeasureTheory.Capacity.ChoquetComonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetComonotone.lean) · 7 public theorems · 1 definitions · 824 lines

This module defines comonotonicity `MeasureTheory.IsComonotoneOn` on preordered codomains, establishes its real-valued product characterization `(f ω - f ω') * (g ω - g ω') ≥ 0`, and proves comonotonic additivity of both the extended-nonnegative (`ℝ≥0∞`) and real-valued (`ℝ`) Choquet integrals for arbitrary normalized capacities, proved under standard Lean axioms.

**Main definitions**

- `MeasureTheory.IsComonotoneOn`: comonotonicity of two functions on a domain set `A`.

**Main results**

- `MeasureTheory.isComonotoneOn_def`, `MeasureTheory.isComonotoneOn_iff`: definitional and logical characterizations of comonotonicity on `A`.
- `MeasureTheory.IsComonotoneOn.symm`, `MeasureTheory.IsComonotoneOn.comp_monotone`: symmetry and preservation under monotone post-composition.
- `MeasureTheory.isComonotoneOn_iff_mul_nonneg`: real-valued product criterion.
- `MeasureTheory.choquetIntegralE_add_of_isComonotoneOn`: comonotonic additivity for extended-nonnegative measurable functions under any normalized capacity.
- `MeasureTheory.choquetSetIntegral_add_of_isComonotoneOn`: comonotonic additivity and Choquet-integrability closure for real-valued Choquet-integrable functions under any normalized capacity.

**Literature-linked results**

- *theorem, exact match* — Comonotonic additivity of the Choquet integral with respect to any normalized capacity. (1 declaration; Schmeidler 1986; Denneberg 1994)

**Sources**: [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Murofushi & Sugeno 1989](https://doi.org/10.1016/0165-0114(89)90194-2), *An interpretation of fuzzy measures and the Choquet integral as an integral with respect to a fuzzy measure*


### Unbounded Choquet Integrability, Elementary Calculus, and Probability Agreement

`PaperLib.MeasureTheory.Capacity.ChoquetIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetIntegrability.lean) · 31 public theorems · 2 definitions · 1,050 lines

This module bridges normalized capacities (`ProbabilityTheory.IsCapacity`, `ProbabilityTheory.IsSubmodularCapacity`) with `MeasureTheory.IsMonotoneCapacity` and `MeasureTheory.IsSubmodularCapacity`, proves the strict-superlevel tail representation of `MeasureTheory.choquetSetIntegral` for arbitrary measurable functions, develops improper Choquet integrability (`MeasureTheory.ChoquetIntegrable`) and the extended-nonnegative Choquet integral (`MeasureTheory.choquetIntegralE`) together with their unbounded calculus (monotonicity, calibration, positive homogeneity, translation invariance, union subadditivity, and null-set excision), and proves exact agreement with Lebesgue and Bochner integration for probability measures, all under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsCapacity.isMonotoneCapacity`, `ProbabilityTheory.IsSubmodularCapacity.isSubmodularCapacity`: bridges to unnormalized capacities.
- `MeasureTheory.choquetIntegralE`, `MeasureTheory.ChoquetIntegrable`, `MeasureTheory.choquetSetIntegral_eq_strict_tail`: extended Choquet integral, improper Choquet integrability, and strict-tail formula for `MeasureTheory.choquetSetIntegral`.
- `MeasureTheory.choquetIntegralE_ofReal_lt_top_iff`, `MeasureTheory.choquetIntegralE_ofReal`, `MeasureTheory.choquetSetIntegral_eq_toReal_choquetIntegralE`: bridge between real nonnegative and extended Choquet integrals.
- `MeasureTheory.choquetIntegralE_mono`, `MeasureTheory.choquetSetIntegral_mono_of_integrable`, `MeasureTheory.choquetSetIntegral_const_of_isCapacity`, `MeasureTheory.choquetIntegralE_const_mul`, `MeasureTheory.choquetSetIntegral_const_mul`, `MeasureTheory.choquetSetIntegral_add_const_of_integrable`, `MeasureTheory.choquetSetIntegral_union_le_of_nonneg`, `MeasureTheory.choquetSetIntegral_sdiff_of_measure_zero`: unbounded Choquet calculus.
- `MeasureTheory.choquetIntegralE_eq_setLIntegral_of_isProbabilityMeasure`, `MeasureTheory.choquetIntegrable_measureReal_iff`, `MeasureTheory.choquetSetIntegral_eq_setIntegral_of_isProbabilityMeasure`, `MeasureTheory.choquetSetIntegral_eq_integral_of_isProbabilityMeasure`: agreement with Lebesgue and Bochner integration for probability measures.

**Literature-linked results**

- *theorem, exact match* — Coincidence of the Choquet integral with the standard Lebesgue/Bochner integral when the capacity is an additive probability measure. (1 declaration; Denneberg 1994; Murofushi & Sugeno 1989)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Murofushi & Sugeno 1989](https://doi.org/10.1016/0165-0114(89)90194-2), *An interpretation of fuzzy measures and the Choquet integral as an integral with respect to a fuzzy measure*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Choquet Integration for Monotone and Submodular Capacities

`PaperLib.MeasureTheory.Capacity.ChoquetIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetIntegral.lean) · 47 public theorems · 6 definitions · 1,421 lines

This module develops real-valued set capacities on measurable spaces and the Choquet integral of bounded measurable real-valued functions, including Choquet's subadditivity theorem for submodular capacities, comonotonic additivity, agreement with the Bochner integral for finite measures, sup-norm Lipschitz continuity, and explicit evaluations for the square-root Lebesgue capacity on compact real intervals.

**Main declarations**

- `MeasureTheory.IsMonotoneCapacity`, `MeasureTheory.IsSubmodularCapacity`: monotone and submodular set capacities on measurable sets, with `_def`/`_iff` characterizations, restriction stability (`IsMonotoneCapacity.restrict`, `IsSubmodularCapacity.restrict`), and concave distortions of finite measures (`isSubmodularCapacity_comp_measureReal`).
- `MeasureTheory.sqrtMeasureCapacity`, `isSubmodularCapacity_sqrtMeasureCapacity`, `isSubmodularCapacity_sqrtMeasureCapacity_restrict`: the concave distortion `A ↦ √(μ.real A)`.
- `MeasureTheory.choquetIntegral`, `MeasureTheory.choquetSetIntegral`: the Choquet integral and set-restricted Choquet integral.
- `MeasureTheory.choquetIntegral_eq_add_intervalIntegral`, `choquetIntegral_const`, `choquetIntegral_zero`, `choquetIntegral_mono`, `choquetIntegral_add_const`, `choquetIntegral_smul_of_nonneg`, `choquetIntegral_nonneg`, `choquetIntegral_eq_integral_of_nonneg`, `abs_choquetIntegral_sub_le`, `choquetIntegral_eq_integral_of_measure`: fundamental identities and inequalities for monotone capacities.
- `MeasureTheory.choquetIntegral_add_le`: Choquet's subadditivity theorem for submodular capacities.
- `MeasureTheory.choquetIntegral_add_of_comonotone`: comonotonic additivity for monotone capacities.
- `MeasureTheory.choquetSetIntegral_const`, `choquetSetIntegral_zero`, `choquetSetIntegral_mono`, `choquetSetIntegral_add_const`, `choquetSetIntegral_smul_of_nonneg`, `choquetSetIntegral_add_le`, `choquetSetIntegral_add_of_comonotone`, `choquetSetIntegral_congr`, `choquetSetIntegral_le_of_le`, `le_choquetSetIntegral_of_le`, `abs_choquetSetIntegral_sub_le`, `choquetSetIntegral_eq_setIntegral_of_measure`, `continuousAt_choquetSetIntegral_of_uniform`: set-restricted Choquet integral API and uniform continuity transfer.
- `MeasureTheory.choquetSetIntegral_sqrtVolume_id`, `choquetSetIntegral_sqrtVolume_neg_id`, `choquetSetIntegral_sqrtVolume_sq_bounds`: explicit formulas and bounds for the square-root Lebesgue capacity on `[a, b]`.

**Literature-linked results**

- *theorem, exact match* — Choquet's subadditivity theorem: the Choquet integral with respect to a submodular (2-alternating) capacity is subadditive. (1 declaration; Choquet 1954; Denneberg 1994)

**Sources**: [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*; [Murofushi & Sugeno 1989](https://doi.org/10.1016/0165-0114(89)90194-2), *An interpretation of fuzzy measures and the Choquet integral as an integral with respect to a fuzzy measure*


### Choquet $L^p$ Spaces, Choquet–Markov Inequalities, and Convergence in Capacity

`PaperLib.MeasureTheory.Capacity.ChoquetLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetLp.lean) · 14 public theorems · 2 definitions · 661 lines

This module develops Choquet $L^p$ norms, Choquet's Minkowski inequality for submodular normalized capacities, Choquet–Markov tail inequalities (including general nondecreasing composition bounds), and convergence theorems in capacity (implying convergence in distribution at continuity points of the limiting distribution function and convergence of bounded uniformly continuous Choquet expectations). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MeasureTheory.choquetLpNormE`: extended Choquet $L^p$ norm `((C)∫_A (f ω)^p dμ)^{1/p}` for `f : Ω → ℝ≥0∞`.
- `MeasureTheory.choquetLpNorm`: real Choquet $L^p$ norm `((C)∫_A |f ω|^p dμ)^{1/p}` for `f : Ω → ℝ`.

**Main results**

- `MeasureTheory.choquetLpNorm_nonneg`, `MeasureTheory.choquetLpNormE_const_mul`, `MeasureTheory.choquetLpNorm_const_mul`: nonnegativity and positive homogeneity for Choquet $L^p$ norms.
- `MeasureTheory.choquetLpNormE_add_le`, `MeasureTheory.choquetLpNorm_add_le`: Choquet–Minkowski triangle inequalities for `1 ≤ p` under a submodular normalized capacity.
- `MeasureTheory.mul_measure_le_choquetIntegralE`, `MeasureTheory.mul_measure_le_choquetSetIntegral`, `MeasureTheory.mul_measure_ge_le_choquetSetIntegral`, `MeasureTheory.measure_le_choquetSetIntegral_comp_div`, `MeasureTheory.rpow_mul_measure_le_choquetSetIntegral`: Choquet–Markov tail inequalities in extended, strict-tail, closed-tail, general monotone-composition, and $L^p$ forms.
- `MeasureTheory.tendsto_measure_le_of_tendsto_in_capacity`: convergence in capacity implies convergence in distribution at continuity points of the limiting distribution function.
- `MeasureTheory.tendsto_choquetSetIntegral_of_tendsto_in_capacity`: convergence in capacity implies convergence of Choquet integrals for bounded uniformly continuous observables.

**Literature-linked results**

- *theorem, exact match* — Minkowski triangle inequality for Choquet L^p norms under submodular normalized capacities. (1 declaration; Denneberg 1994)
- *theorem, exact match* — Choquet–Markov tail inequality t · μ({f ≥ t}) ≤ (C)∫ f dμ. (1 declaration; Denneberg 1994; Wang & Klir 2008)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Dyadic Step Approximation and Choquet Subadditivity

`PaperLib.MeasureTheory.Capacity.ChoquetSubadditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetSubadditivity.lean) · 16 public theorems · 1 definitions · 974 lines

This module develops dyadic step representations and upper/lower dyadic approximations for the extended Choquet integral, together with Choquet's subadditivity theorem for submodular normalized capacities in extended-nonnegative (`ℝ≥0∞`) and real-valued (`ℝ`) forms and the uniform modulus difference bound `|(C)∫_A f dμ - (C)∫_A g dμ| ≤ (C)∫_A |f - g| dμ`, all proved in Lean with standard Lean axioms.

**Main declarations**

- `MeasureTheory.choquetIntegralE_dyadicStep_eq_sum`: exact finite tail-sum formula for `choquetIntegralE` on bounded `ℕ`-valued measurable step functions.
- `MeasureTheory.choquetIntegralE_add_const_le`: nonnegative constant-shift upper bound for `choquetIntegralE`.
- `MeasureTheory.choquetIntegralE_add_le`: Choquet subadditivity for extended nonnegative measurable functions under a submodular normalized capacity.
- `MeasureTheory.choquetSetIntegral_add_le_of_nonneg`, `MeasureTheory.choquetSetIntegral_add_le_of_bddBelow`, `MeasureTheory.choquetSetIntegral_add_le_of_integrable`, `MeasureTheory.choquetSetIntegral_add_le_of_abs`: Choquet subadditivity for nonnegative, bounded-below, integrable-sum, and absolute-integrable real-valued functions.
- `MeasureTheory.choquetIntegrable_of_abs`: Choquet integrability of `f` from `|f|` under a subadditive capacity.
- `MeasureTheory.abs_choquetSetIntegral_sub_le_of_integrable`: uniform Choquet integral difference bound.

**Literature-linked results**

- *theorem, exact match* — Choquet subadditivity for unbounded Choquet-integrable functions with respect to a submodular normalized capacity. (1 declaration; Denneberg 1994; Choquet 1954)
- *theorem, exact match* — Modulus bound |(C)∫ f dμ - (C)∫ g dμ| ≤ (C)∫ |f - g| dμ for submodular capacities. (1 declaration; Denneberg 1994)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*


### Choquet Capacities, Comonotonic Additivity, Schmeidler–Lovász Equivalence, and Core Representation

`PaperLib.MeasureTheory.Capacity.ChoquetSubmodular.ChoquetCoreSchmeidler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/ChoquetSubmodular/ChoquetCoreSchmeidler.lean) · 74 public theorems · 13 definitions · 1,420 lines

This module develops normalized real-valued Choquet capacities on measurable spaces together with the asymmetric Choquet integral, comonotonic additivity, the Schmeidler–Lovász characterization of submodularity (2-alternation) and supermodularity (2-monotonicity), and Schmeidler's additive core representation theorem over bounded finitely additive charges under standard Lean axioms.

**Main declarations**

- `PaperLib.MeasureTheory.CapacitySelection.ChoquetCapacity`: normalized monotone set capacities `ν : Set Ω → ℝ` with `ν ∅ = 0`, `ν Set.univ = 1`, probability-measure and bounded-charge constructors, Dirac capacities, and conjugate dual `ν.dual A = 1 - ν Aᶜ`.
- `PaperLib.MeasureTheory.CapacitySelection.IsSubmodularCapacity`, `PaperLib.MeasureTheory.CapacitySelection.IsSupermodularCapacity`: 2-alternating and 2-monotone capacities, duality equivalences (`isSubmodularCapacity_dual_iff`, `isSupermodularCapacity_dual_iff`), and bridge `.toMeasureTheory`.
- `PaperLib.MeasureTheory.CapacitySelection.AreComonotonic`: comonotonicity of real-valued functions.
- `PaperLib.MeasureTheory.CapacitySelection.choquetIntegral`: asymmetric Choquet layer-cake integral, equivalence with `MeasureTheory.choquetIntegral` via `Antitone.countable_not_continuousAt`, duality `choquetIntegral ν (-f) = -choquetIntegral ν.dual f`, and comonotonic additivity.
- `PaperLib.MeasureTheory.CapacitySelection.lovasz_schmeidler_subadditive_iff_submodular`, `PaperLib.MeasureTheory.CapacitySelection.lovasz_schmeidler_superadditive_iff_supermodular`: Schmeidler–Lovász characterizations of submodularity and supermodularity.
- `PaperLib.MeasureTheory.CapacitySelection.additiveCore`, `PaperLib.MeasureTheory.CapacitySelection.lowerAdditiveCore`, `PaperLib.MeasureTheory.CapacitySelection.integral_le_choquetIntegral_of_mem_additiveCore`, `PaperLib.MeasureTheory.CapacitySelection.exists_mem_additiveCore_integral_eq_choquetIntegral`, `PaperLib.MeasureTheory.CapacitySelection.choquetIntegral_eq_sup_core_additive`, `PaperLib.MeasureTheory.CapacitySelection.choquetIntegral_eq_inf_lowerCore_additive`: Schmeidler's core representation and dual attainment for submodular and supermodular capacities.
- Concrete non-vacuity and sharpness witnesses on `Bool` and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Schmeidler's core representation theorem: for a submodular (2-alternating) normalized capacity, the Choquet integral equals the supremum over its additive core. (1 declaration; Schmeidler 1986; Schmeidler 1989; Denneberg 1994)
- *theorem, exact match* — Dual core representation theorem: for a supermodular (2-monotone) normalized capacity, the Choquet integral equals the infimum over its lower additive core. (1 declaration; Schmeidler 1986; Shapley 1971; Denneberg 1994)

**Sources**: [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*; [Schmeidler 1989](https://doi.org/10.2307/1911053), *Subjective Probability and Expected Utility without Additivity*; [Shapley 1971](https://doi.org/10.1007/bf01753431), *Cores of convex games*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Gilboa & Schmeidler 1994](https://doi.org/10.1007/bf02032160), *Additive representations of non-additive measures and the choquet integral*


### Decomposition-Type Nonlinear Integrals on Monotone Measure Spaces

`PaperLib.MeasureTheory.Capacity.DecompositionIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/DecompositionIntegral.lean) · 16 public theorems · 6 definitions · 307 lines

This module defines lower and upper decomposition integrals (including the Pan, superdecomposition, concave, and convex integrals) over the eight simple-function families in `PaperLib.MeasureTheory.Capacity.SimpleDecompRepr`, together with order bounds, vanishing at zero, monotonicity, and positive homogeneity.

**Main declarations**

- `MeasureTheory.lowerDecompIntegral`, `MeasureTheory.upperDecompIntegral`, `MeasureTheory.panIntegral`, `MeasureTheory.sdIntegral`, `MeasureTheory.concaveIntegral`, `MeasureTheory.convexIntegral`: lower and upper decomposition integrals.
- `MeasureTheory.le_lowerDecompIntegral`, `MeasureTheory.upperDecompIntegral_le`, `MeasureTheory.lowerDecompIntegral_nonneg`, `MeasureTheory.upperDecompIntegral_nonneg`, `MeasureTheory.lowerDecompIntegral_zero_of_isNonneg`, `MeasureTheory.upperDecompIntegral_zero_of_isNonneg`: order bounds and vanishing properties.
- `MeasureTheory.lowerDecompIntegral_mono`, `MeasureTheory.upperDecompIntegral_mono`, `MeasureTheory.lowerDecompIntegral_smul_pos`, `MeasureTheory.upperDecompIntegral_smul_pos`: monotonicity and positive homogeneity across all simple-function families.

**Sources**: [Even & Lehrer 2013](https://doi.org/10.1007/s00199-013-0780-0), *Decomposition-integral: unifying Choquet and the concave integrals*; [Ouyang, Li & Mesiar 2017](https://doi.org/10.3390/sym9060090), *Coincidences of the Concave Integral and the Pan-Integral*; [Ouyang, Li & Mesiar 2018](https://doi.org/10.1016/j.fss.2018.03.016), *A sufficient condition of equivalence of the Choquet and the pan-integral*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Monotone and Sub-Additive Set Functions on Measurable Spaces

`PaperLib.MeasureTheory.Capacity.MonotoneMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/MonotoneMeasure.lean) · 20 public theorems · 5 definitions · 217 lines

This module defines extended-nonnegative-real monotone measures and sub-additive monotone measures on measurable spaces, together with continuity from below, continuity at `∅`, continuity from above, finite disjoint sub-additivity, and bridges from `MeasureTheory.Measure`.

**Main declarations**

- `MeasureTheory.IsMonotoneMeasure`: predicate for set functions `μ : Set X → ℝ≥0∞` vanishing on `∅` and order-preserving on measurable sets, with `_def`, `_iff`, `.map_empty`, `.mono`, and `isMonotoneMeasure_toMeasure`.
- `MeasureTheory.IsSubadditiveMeasure`: predicate for monotone measures satisfying `μ (A ∪ B) ≤ μ A + μ B` on disjoint measurable sets, with `.biUnion_le_sum` and `isSubadditiveMeasure_toMeasure`.
- `MeasureTheory.IsContinuousFromBelow`, `MeasureTheory.IsContinuousAtEmpty`, `MeasureTheory.IsContinuousFromAbove`: sequential continuity conditions on measurable sets, with `IsContinuousFromAbove.isContinuousAtEmpty` and bridges from `MeasureTheory.Measure`.

**Sources**: [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*


### Nonadditive Monotone Set Measures and Survival Functions

`PaperLib.MeasureTheory.Capacity.Nonadditive.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/Nonadditive/Basic.lean) · 83 public theorems · 12 definitions · 747 lines

This module develops reusable foundations for `ℝ≥0`-valued monotone set measures (finite nonadditive capacities) on arbitrary types and finite conditional suprema and survival functions under standard Lean axioms.

**Main definitions**

- `PaperLib.MeasureTheory.MonotoneMeasure`: bundled `ℝ≥0`-valued monotone set function vanishing on `∅`, equipped with `FunLike`, `PartialOrder`, `OrderBot`, `AddCommMonoid`, and `Module ℝ≥0` instances, plus set restriction `PaperLib.MeasureTheory.MonotoneMeasure.restrict`.
- `PaperLib.MeasureTheory.MonotoneMeasure.IsPositive`, `PaperLib.MeasureTheory.MonotoneMeasure.IsNormalized`, `PaperLib.MeasureTheory.MonotoneMeasure.IsStrictlyMonotoneOn`, `PaperLib.MeasureTheory.MonotoneMeasure.nullSets`: positivity, normalization, strict monotonicity (injectivity on a set family), and strong null sets `{N | ∀ E, μ (E ∪ N) = μ E}`.
- `PaperLib.MeasureTheory.MonotoneMeasure.weakest`, `PaperLib.MeasureTheory.MonotoneMeasure.counting`, `PaperLib.MeasureTheory.MonotoneMeasure.binary`, `PaperLib.MeasureTheory.MonotoneMeasure.normalizedBinary`: canonical monotone set measures, including the dyadic binary capacity and its normalization on `Fin n`.
- `PaperLib.MeasureTheory.setMax`: conditional supremum `sSup (x '' E)` of `x : α → ℝ≥0` over `E : Set α` on a finite type `α`.
- `PaperLib.MeasureTheory.MonotoneMeasure.survivalFun`: standard decumulative survival function `t ↦ μ {i | t < x i}`.

**Main results**

- `PaperLib.MeasureTheory.MonotoneMeasure.isStrictlyMonotoneOn_univ_binary`, `PaperLib.MeasureTheory.MonotoneMeasure.isNormalized_normalizedBinary`, `PaperLib.MeasureTheory.MonotoneMeasure.isStrictlyMonotoneOn_univ_normalizedBinary`: strict monotonicity and normalization of the dyadic binary capacities on `Set.univ`.
- `PaperLib.MeasureTheory.MonotoneMeasure.survivalFun_antitone`, `PaperLib.MeasureTheory.MonotoneMeasure.survivalFun_restrict_eq_survivalFun_indicator`, `PaperLib.MeasureTheory.MonotoneMeasure.survivalFun_eq_sInf_compl`: order properties, restriction-indicator identity, and dual complement-infimum representation of the survival function over sublevel sets `{F | setMax F x ≤ t}`.

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*


### Discrete Order Statistics and Nonlinear Integrals for Monotone Set Measures

`PaperLib.MeasureTheory.Capacity.Nonadditive.Integrals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/Nonadditive/Integrals.lean) · 84 public theorems · 9 definitions · 1,002 lines

This module develops sorting-permutation upper tail sets, discrete order statistics, the step-function survival representation, strong-null-set essential suprema, and the discrete Choquet, Shilkret, and Sugeno integrals with respect to `PaperLib.MeasureTheory.MonotoneMeasure` under standard Lean axioms.

**Main definitions**

- `PaperLib.MeasureTheory.permUpperSet`, `PaperLib.MeasureTheory.upperTailSet`: upper tail sets `{i : Fin n | m ≤ (σ.symm i).val + 1}` associated with a permutation `σ` or the canonical stable sort `Tuple.sort x`.
- `PaperLib.MeasureTheory.ordStat`, `PaperLib.MeasureTheory.extOrdStat`: discrete `1`-indexed order statistics on `Fin n` with `ordStat x 0 = 0` and extended boundary `extOrdStat x (n + 1) = ⊤`.
- `PaperLib.MeasureTheory.ordInterval`: half-open order-statistic intervals partitioning `ℝ≥0`.
- `PaperLib.MeasureTheory.MonotoneMeasure.essSup`, `PaperLib.MeasureTheory.MonotoneMeasure.choquetIntegral`, `PaperLib.MeasureTheory.MonotoneMeasure.shilkretIntegral`, `PaperLib.MeasureTheory.MonotoneMeasure.sugenoIntegral`: strong-null-set essential supremum and discrete Choquet, Shilkret, and Sugeno nonlinear integrals.

**Main results**

- `PaperLib.MeasureTheory.comp_perm_eq_comp_sort`: uniqueness of monotone rearrangements `x ∘ σ` on `Fin n`.
- `PaperLib.MeasureTheory.setMax_compl_permUpperSet_eq_ordStat`, `PaperLib.MeasureTheory.setMax_compl_upperTailSet_eq_ordStat`, `PaperLib.MeasureTheory.permUpperSet_succ_eq_setOf_lt`, `PaperLib.MeasureTheory.permUpperSet_succ_eq_upperTailSet`: conditional-maximum bridge and permutation-independence of upper tail sets at strict order-statistic jump indices.
- `PaperLib.MeasureTheory.MonotoneMeasure.survivalFun_eq_sum_range`, `PaperLib.MeasureTheory.MonotoneMeasure.survivalFun_eq_sum_range_succ`: step-function expansion of `MonotoneMeasure.survivalFun` along order-statistic intervals.
- `PaperLib.MeasureTheory.MonotoneMeasure.mem_nullSets_essSup`, `PaperLib.MeasureTheory.MonotoneMeasure.choquetIntegral_indicator_eq_sum`, `PaperLib.MeasureTheory.MonotoneMeasure.choquetIntegral_eq_sum_of_monotone`, `PaperLib.MeasureTheory.MonotoneMeasure.choquetIntegral_mono_fun`, `PaperLib.MeasureTheory.MonotoneMeasure.shilkretIntegral_indicator_eq_sup`, `PaperLib.MeasureTheory.MonotoneMeasure.shilkretIntegral_eq_sup_of_monotone`, `PaperLib.MeasureTheory.MonotoneMeasure.sugenoIntegral_indicator_eq_sup`, `PaperLib.MeasureTheory.MonotoneMeasure.sugenoIntegral_eq_sup_of_monotone`: attainment of `essSup`, indicator-restriction and sorting-permutation invariance formulas, and monotonicity in both integrand and domain set.

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Klement, Mesiar & Pap 2010](https://doi.org/10.1109/tfuzz.2009.2039367), *A Universal Integral as Common Frame for Choquet and Sugeno Integral*; [Choquet 1954](https://doi.org/10.5802/aif.53), *Theory of capacities*; [Schmeidler 1986](https://doi.org/10.1090/s0002-9939-1986-0835875-8), *Integral Representation Without Additivity*; [Marichal 2000](https://doi.org/10.1016/s0165-0114(98)00116-x), *On Sugeno integral as an aggregation function*


### Normalized Capacities, Continuity Predicates, and Submodular Examples

`PaperLib.MeasureTheory.Capacity.Normalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/Normalized.lean) · 32 public theorems · 6 definitions · 405 lines

This module develops normalized capacities on measurable spaces, continuity from below and above, subadditivity and submodularity (two-alternating) typeclasses, completely maxitive possibility measures, and canonical instances from probability measures, concave distortions, and point possibility distributions, all proved in Lean with standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsCapacity`, `ProbabilityTheory.IsSubadditiveCapacity`, `ProbabilityTheory.IsSubmodularCapacity`: typeclasses for normalized capacities, subadditive capacities, and submodular (two-alternating) capacities.
- `ProbabilityTheory.IsLowerContinuousCapacity`, `ProbabilityTheory.IsUpperContinuousCapacity`: continuity from below and from above along monotone sequences of measurable sets.
- `ProbabilityTheory.isSubmodularCapacity_measureReal`, `ProbabilityTheory.isLowerContinuousCapacity_measureReal`, `ProbabilityTheory.isUpperContinuousCapacity_measureReal`: probability measure instances.
- `ProbabilityTheory.isCapacity_comp_measureReal`, `ProbabilityTheory.isSubmodularCapacity_comp_measureReal`: monotone and concave-monotone distortions of probability measures.
- `ProbabilityTheory.IsMaxitivePossibilityMeasure`, `ProbabilityTheory.isMaxitivePossibilityMeasure_possSetReal`: completely maxitive possibility measures, their submodular capacity instance, and point-profile generation.

**Literature-linked results**

- *theorem, exact match* — Every maxitive possibility measure is a submodular (2-alternating) normalized capacity. (1 declaration; Wang & Klir 2008; Denneberg 1994)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*; [Schmeidler 1989](https://doi.org/10.2307/1911053), *Subjective Probability and Expected Utility without Additivity*


### Boolean Atom Refinement and Decomposition Integral Comparisons

`PaperLib.MeasureTheory.Capacity.PanIntegralComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/PanIntegralComparison.lean) · 17 public theorems · 2 definitions · 456 lines

This module establishes the Boolean atom partition refinement of finite simple-function representations and uses it to compare the Pan integral, the superdecomposition (SD) integral, and countable nonnegative lower decomposition integrals on monotone measure spaces.

**Main declarations**

- `MeasureTheory.boolAtom`, `MeasureTheory.boolAtomRepr`: Boolean atom partition refinement of a finite family of measurable sets and its induced simple-function representation.
- `MeasureTheory.le_basicSum_boolAtomRepr`: on any sub-additive monotone measure space, refining a finite nonnegative measurable covering representation onto its Boolean atoms does not decrease its basic sum.
- `MeasureTheory.panIntegral_le_sdIntegral`, `MeasureTheory.panIntegral_eq_sdIntegral_of_isSubadditiveMeasure`: comparison and equality of the Pan and superdecomposition integrals for sub-additive monotone measures.
- `MeasureTheory.lowerDecompIntegral_countPartNonneg_eq_panIntegral`, `MeasureTheory.lowerDecompIntegral_countCoverNonneg_eq_sdIntegral`: equivalence of finite and countable nonnegative lower decomposition integrals when `μ(univ) < ∞`.

**Literature-linked results**

- *theorem, exact match* — Coincidence of the Pan integral and superdecomposition integral on subadditive monotone measure spaces. (1 declaration; Ouyang, Li & Mesiar 2017)

**Sources**: [Ouyang, Li & Mesiar 2017](https://doi.org/10.3390/sym9060090), *Coincidences of the Concave Integral and the Pan-Integral*; [Ouyang, Li & Mesiar 2018](https://doi.org/10.1016/j.fss.2018.03.016), *A sufficient condition of equivalence of the Choquet and the pan-integral*; [Even & Lehrer 2013](https://doi.org/10.1007/s00199-013-0780-0), *Decomposition-integral: unifying Choquet and the concave integrals*


### Additivity and Nonnegative Homogeneity of the Pan Integral

`PaperLib.MeasureTheory.Capacity.PanIntegralLinearity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/PanIntegralLinearity.lean) · 4 public theorems · 3 definitions · 651 lines

This module proves that on a sub-additive monotone measure space `(X, ℬ, μ)`, the Pan integral is positively homogeneous and additive on nonnegative measurable functions, following Ouyang–Li–Mesiar (2017). All results are proved unconditionally under standard Lean axioms.

**Main results**

- `MeasureTheory.panIntegral_smul_nonneg`: nonnegative homogeneity `∫^{pan} (c * f) dμ = c * ∫^{pan} f dμ` for `c ≥ 0`.
- `MeasureTheory.panIntegral_add_ge_of_isSubadditiveMeasure`: superadditivity of the Pan integral on sub-additive monotone measure spaces.
- `MeasureTheory.panIntegral_add_le_of_isSubadditiveMeasure`: subadditivity of the Pan integral for nonnegative measurable functions on sub-additive monotone measure spaces.
- `MeasureTheory.panIntegral_add`: full additivity `∫^{pan} (f + g) dμ = ∫^{pan} f dμ + ∫^{pan} g dμ` for nonnegative measurable functions.

**Literature-linked results**

- *theorem, exact match* — Nonnegative homogeneity, superadditivity, subadditivity, and full additivity of the Pan integral on nonnegative measurable functions for subadditive monotone measure spaces (Ouyang–Li–Mesiar 2017). (4 declarations; Ouyang, Li & Mesiar 2017)

**Sources**: [Ouyang, Li & Mesiar 2017](https://doi.org/10.3390/sym9060090), *Coincidences of the Concave Integral and the Pan-Integral*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Set Capacities on Set Families and Measurable Spaces

`PaperLib.MeasureTheory.Capacity.SetCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/SetCapacity.lean) · 217 public theorems · 30 definitions · 1,387 lines

This module develops general real-valued set capacities on arbitrary families `𝒮 : Set (Set Ω)` of subsets and their specializations to measurable spaces `[MeasurableSpace Ω]`.

**Main declarations**

- `MeasureTheory.SetCapacity.IsCapacityOn`, `MeasureTheory.SetCapacity.IsMonotoneOn`, `MeasureTheory.SetCapacity.IsSubadditiveOn`, `MeasureTheory.SetCapacity.IsSubmodularOn`, `MeasureTheory.SetCapacity.IsSuperadditiveOn`, `MeasureTheory.SetCapacity.IsSupermodularOn`, `MeasureTheory.SetCapacity.IsAdditiveOn`, `MeasureTheory.SetCapacity.IsContinuousFromBelowOn`, `MeasureTheory.SetCapacity.IsContinuousFromAboveOn`, `MeasureTheory.SetCapacity.IsContinuousOn`, `MeasureTheory.SetCapacity.IsNullOn`, `MeasureTheory.SetCapacity.IsNullAdditiveOn`: capacity predicates on an arbitrary set family `𝒮 : Set (Set Ω)`.
- `MeasureTheory.SetCapacity.measurableSets`, `MeasureTheory.SetCapacity.IsCapacity`, `MeasureTheory.SetCapacity.IsMonotone`, `MeasureTheory.SetCapacity.IsSubadditive`, `MeasureTheory.SetCapacity.IsSubmodular`, `MeasureTheory.SetCapacity.IsSuperadditive`, `MeasureTheory.SetCapacity.IsSupermodular`, `MeasureTheory.SetCapacity.IsAdditive`, `MeasureTheory.SetCapacity.IsContinuousFromBelow`, `MeasureTheory.SetCapacity.IsContinuousFromAbove`, `MeasureTheory.SetCapacity.IsContinuous`, `MeasureTheory.SetCapacity.IsNull`, `MeasureTheory.SetCapacity.IsNullAdditive`, `MeasureTheory.SetCapacity.isNull_iff_apply_eq_zero`: measurable-space capacity predicates.
- `MeasureTheory.SetCapacity.IsMonotone.union_le_of_isSubadditive`, `MeasureTheory.SetCapacity.IsMonotone.abs_sub_le_symmDiff`, `MeasureTheory.SetCapacity.IsMonotone.isNullAdditive_of_isSubadditive`, `IsMonotone.isContinuousFromBelow_of_isSubadditive_of_isContinuousFromAbove`, `IsMonotone.isContinuous_of_isSubadditive_of_isContinuousFromAbove`: structural consequences of monotonicity and subadditivity.
- `MeasureTheory.SetCapacity.conjugate`, `MeasureTheory.SetCapacity.conjugate_conjugate`, `MeasureTheory.SetCapacity.IsMonotone.conjugate`, `MeasureTheory.SetCapacity.IsSubmodular.conjugate`, `MeasureTheory.SetCapacity.IsSupermodular.conjugate`, `MeasureTheory.SetCapacity.IsContinuousFromAbove.conjugate_below`, `MeasureTheory.SetCapacity.IsContinuousFromBelow.conjugate_above`: conjugate capacity duality.
- `MeasureTheory.SetCapacity.outerExtension`, `MeasureTheory.SetCapacity.outerExtension_eq_of_measurableSet`, `MeasureTheory.SetCapacity.monotone_outerExtension`, `MeasureTheory.SetCapacity.isMonotoneOn_univ_outerExtension`, `MeasureTheory.SetCapacity.isSubadditiveOn_univ_outerExtension`, `MeasureTheory.SetCapacity.tendsto_outerExtension_inter_of_antitone_empty`: outer capacity extension to all subsets of `Ω`.
- `MeasureTheory.SetCapacity.isMonotone_measureReal`, `MeasureTheory.SetCapacity.isSubmodular_measureReal`, `MeasureTheory.SetCapacity.isSupermodular_measureReal`, `MeasureTheory.SetCapacity.isContinuous_measureReal`, `MeasureTheory.SetCapacity.isNullAdditive_measureReal`: finite measures as capacities.
- `MeasureTheory.SetCapacity.supWeightCapacity`, `MeasureTheory.SetCapacity.unanimityBoolCapacity`, `MeasureTheory.SetCapacity.cofiniteIndicatorCapacity`: concrete non-additive and discontinuous capacity witnesses on `ℕ` and `Bool`.

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Non-Additive Set Functions, Variation, Semivariation, and Atoms

`PaperLib.MeasureTheory.Capacity.SetFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/SetFunction.lean) · 103 public theorems · 25 definitions · 1,351 lines

This module develops the theory of real-valued and normed-space-valued non-additive set functions on measurable spaces, Drewnowski submeasures, total variation and semivariation, Li–Yasuda's condition (E) and Egoroff theorem, variation-setwise convergence, and Li–Mesiar–Pap's unique point localization on Borel atoms.

**Main declarations**

- `MeasureTheory.IsMonotoneSetFun`, `MeasureTheory.IsSubadditiveSetFun`, `MeasureTheory.IsSubmeasure`, `MeasureTheory.IsSigmaSubadditiveReal`, `MeasureTheory.IsFinitelyAdditiveSetFun`, `MeasureTheory.IsSigmaAdditiveSetFun`: monotonicity, subadditivity, Drewnowski submeasures, and finite/countable additivity.
- `MeasureTheory.IsOrderContinuousSetFun`, `MeasureTheory.IsOrderContinuousENNReal`, `MeasureTheory.IsExhaustiveSetFun`, `MeasureTheory.IsExhaustiveENNReal`, `MeasureTheory.IsNullAdditiveSetFun`, `MeasureTheory.HasPropertySigma`, `MeasureTheory.HasConditionE`, `MeasureTheory.HasConditionEReal`, `MeasureTheory.AeSetFun`, `MeasureTheory.AeENNReal`, `MeasureTheory.IsSetFunAtom`, `MeasureTheory.IsRegularBorelSetFun`: continuity, exhaustivity, null-additivity, property (σ), condition (E), almost-everywhere predicates, atoms, and Borel regularity.
- `MeasureTheory.setVariation`, `MeasureTheory.HasFiniteSetVariation`, `MeasureTheory.setSemivariation`, `MeasureTheory.variationMeasure`: total variation, finite variation, measurable-cover outer variation, and induced variation measure.
- `MeasureTheory.tendstoUniformlyOn_of_hasConditionE`, `MeasureTheory.tendsto_measure_ge_of_hasConditionE`: Li–Yasuda Egoroff theorem and convergence in measure under condition (E).
- `MeasureTheory.TendstoSetVariation`, `MeasureTheory.existsUnique_mem_atom_of_isRegularBorelSetFun`: variation-setwise convergence and Li–Mesiar–Pap's unique atom point theorem.

**Literature-linked results**

- *theorem, exact match* — Li–Yasuda Egoroff theorem for monotone non-additive set functions satisfying condition (E). (1 declaration; Li & Yasuda 2005)
- *theorem, exact match* — Li–Mesiar–Pap unique point localization theorem for atoms of regular Borel non-additive set functions. (1 declaration; Li, Mesiar & Pap 2013)

**Sources**: [Drewnowski 1978](https://doi.org/10.4064/cm-38-2-243-253), *On the continuity of certain non-additive set functions*; [Li & Yasuda 2005](https://doi.org/10.1016/j.fss.2005.01.010), *On Egoroff's theorems on finite monotone non-additive measure space*; [Li, Mesiar & Pap 2013](https://doi.org/10.1016/j.ins.2013.09.013), *Atoms of weakly null-additive monotone measures and integrals*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Simple-Function Representations and Decomposition Families

`PaperLib.MeasureTheory.Capacity.SimpleDecompRepr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/SimpleDecompRepr.lean) · 46 public theorems · 17 definitions · 748 lines

This module defines finite and countable partition and covering simple-function representations `{(a_k, A_k)}` on measurable spaces, their pointwise evaluation, extended-real and extended-nonnegative-real basic sums, scaling and countable padding operations, and the eight canonical decomposition simple-function families.

**Main declarations**

- `MeasureTheory.SimpleDecompRepr`: inductive type of finite (`Fin n`) and countable (`ℕ`) simple-function representations, with `.IsMeasurable`, `.IsNonnegCoeff`, `.IsCovering`, `.IsPartition`, `.IsSummableWith`, `.eval`, `.evalEReal`, `.basicSumENNReal`, `.basicSum`, `.scale`, and `.padCountable`.
- `MeasureTheory.DecompSimpleFamily`: inductive type indexing the eight simple-function families (`finPartNonneg`, `finPartSigned`, `countPartNonneg`, `countPartSigned`, `finCoverNonneg`, `finCoverSigned`, `countCoverNonneg`, `countCoverSigned`), with `.IsNonneg`, `.IsPartitionFamily`, `.IsCoveringFamily`, `.Mem`, and `.zero_mem`.

**Sources**: [Even & Lehrer 2013](https://doi.org/10.1007/s00199-013-0780-0), *Decomposition-integral: unifying Choquet and the concave integrals*; [Ouyang, Li & Mesiar 2017](https://doi.org/10.3390/sym9060090), *Coincidences of the Concave Integral and the Pan-Integral*; [Wang & Klir 2008](https://doi.org/10.1007/978-0-387-76852-6), *Generalized Measure Theory*


### Liu Uncertainty Measures and Choquet Expectation Inequalities

`PaperLib.MeasureTheory.Capacity.UncertaintyMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Capacity/UncertaintyMeasure.lean) · 19 public theorems · 1 definitions · 307 lines

This module develops Liu's axiomatic uncertainty measures on measurable spaces: normalized, self-dual, monotone, countably subadditive real-valued set functions on a measurable space, together with their connection to monotone capacities (`MeasureTheory.IsMonotoneCapacity`), probability measures (`MeasureTheory.ProbabilityMeasure`), the Borel–Cantelli lemma for countably subadditive set functions, and Markov's inequality for the Choquet integral (`MeasureTheory.choquetIntegral`).

**Main declarations**

- `MeasureTheory.IsUncertaintyMeasure`: predicate characterizing Liu's four axioms (normality, duality, monotonicity, and countable subadditivity) on measurable sets.
- `MeasureTheory.isUncertaintyMeasure_def`, `MeasureTheory.isUncertaintyMeasure_iff`: definitional and logical characterizations.
- `MeasureTheory.IsUncertaintyMeasure.measure_univ`, `measure_empty`, `isMonotoneCapacity`, `nonneg`, `le_one`, `measure_compl`, `measure_eq_one_iff_compl_eq_zero`, `measure_union_le`, `measure_biUnion_finset_le`, `measure_iUnion_le_of_le`: fundamental set-function API.
- `MeasureTheory.IsUncertaintyMeasure.borel_cantelli`: Borel–Cantelli lemma for countably subadditive uncertainty measures.
- `MeasureTheory.IsUncertaintyMeasure.mul_measure_le_choquetIntegral`: generalized Markov inequality for the Choquet expectation of nonnegative measurable functions.
- `MeasureTheory.isUncertaintyMeasure_measureReal`, `MeasureTheory.isUncertaintyMeasure_dirac`: canonical probability-measure and Dirac instances.

**Literature-linked results**

- *theorem, exact match* — Borel–Cantelli lemma for Liu uncertainty measures. (1 declaration; Liu 2010)

**Sources**: [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*


