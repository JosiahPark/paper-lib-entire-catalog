# Average Shadowing

Area `PaperLib.Dynamics.AverageShadowing` of DeepMind's PaperLib: 9 modules, 269 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BesicovitchMetric` | 74 | Upper Asymptotic Density, Besicovitch Pseudometrics, and Bounded Hausdorff Distance |
| `ChainFactors` | 19 | Product Closure, Factor Inheritance, Conjugacy Invariance, and Witnesses |
| `ChainMixing` | 23 | Chains, Chain Mixing, Average Shadowing, and Almost Specification |
| `JoiningMetric` | 21 | The Joining Metric $\bar{\rho}$, Generic Points, and Ergodic Closedness |
| `PeriodicSpecification` | 23 | Periodic Specification Property and Sigmund's Density Theorem |
| `QuasiGeneric` | 70 | Quasi-Generic Points, Subsequence Besicovitch Pseudometrics, and $\bar{\rho}$-Realization |
| `SpecificationHierarchy` | 18 | Specification Hierarchy, Chain Mixing, and Besicovitch Completeness |
| `SpecificationToShadowing` | 11 | Specification Properties Imply Asymptotic Average Shadowing |
| `VagueSpecification` | 10 | Kamae's Vague Specification Property and the Can–Trilles Equivalence |

### Upper Asymptotic Density, Besicovitch Pseudometrics, and Bounded Hausdorff Distance

`PaperLib.Dynamics.AverageShadowing.BesicovitchMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/BesicovitchMetric.lean) · 74 public theorems · 7 definitions · 962 lines

Flags: 2 formalization caveats

Density and Besicovitch-type metric infrastructure for average shadowing and vague specification:

1. **Upper asymptotic density** `Dynamics.upperAsymptoticDensity` on `Set ℕ`, with shift invariance and finite-union subadditivity.
2. **Besicovitch pseudometrics**: `Dynamics.besicovitchDist`, `Dynamics.besicovitchDensityDist`, and orbit versions `Dynamics.orbitBesicovitchDist`, `Dynamics.orbitBesicovitchDensityDist`.
3. **Kwietniak–Łącka–Oprocha uniform equivalence** (`[KLO17, Lemma 2]`): quantitative equivalence between `Dynamics.besicovitchDist` and `Dynamics.besicovitchDensityDist` on bounded spaces.
4. **Generic bounded Hausdorff pseudometric**: `Dynamics.boundedDirectedDist` and `Dynamics.boundedHausdorffDist` for an explicit `d : α → α → ℝ`, with separation on closed nonempty sets, avoiding typeclass diamonds when multiple pseudometrics coexist on `ℤ → X` or spaces of probability measures.
5. **Nontrivial `[Nontrivial]` witnesses**: constant `0` vs `1` and power-of-`2` sequences on `[0, 1]`, plus an asymmetric nonzero `Dynamics.boundedHausdorffDist` witness on `Bool`.

**Public declarations** (extracted from source; the module docstring lists none)

`upperAsymptoticDensity`, `upperAsymptoticDensity_def`, `upperAsymptoticDensity_eq_limsup_filter`, `upperAsymptoticDensity_nonneg`, `upperAsymptoticDensity_le_one`, `upperAsymptoticDensity_empty`, `upperAsymptoticDensity_univ`, `upperAsymptoticDensity_mono`, `upperAsymptoticDensity_union_le`, `upperAsymptoticDensity_eq_zero_of_finite`, `upperAsymptoticDensity_preimage_add_right`, `upperAsymptoticDensity_image_add_right`, `upperAsymptoticDensity_biUnion_le`, `besicovitchDist`, `besicovitchDist_def`, `orbitBesicovitchDist`, `orbitBesicovitchDist_def`, `besicovitchDist_nonneg`, `besicovitchDist_self`, `besicovitchDist_comm`, `besicovitchDist_le_diam`, `besicovitchDist_triangle`, `besicovitchDist_eq_zero_of_tendsto_zero`, `orbitBesicovitchDist_nonneg`, `orbitBesicovitchDist_self`, `orbitBesicovitchDist_comm`, `orbitBesicovitchDist_le_diam`, `orbitBesicovitchDist_triangle`, `besicovitchDensityDist`, `besicovitchDensityDist_def`, `orbitBesicovitchDensityDist`, `orbitBesicovitchDensityDist_def`, `besicovitchDensityDist_nonneg`, `besicovitchDensityDist_le_one`, `besicovitchDensityDist_le_of_upperAsymptoticDensity_lt`, `exists_upperAsymptoticDensity_lt_of_lt`, `besicovitchDensityDist_self`, `besicovitchDensityDist_comm`, `besicovitchDensityDist_triangle`, `orbitBesicovitchDensityDist_nonneg` …

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kulczycki, Kwietniak & Oprocha 2014](https://doi.org/10.4064/fm224-3-4), *On almost specification and average shadowing properties*; [Kwietniak, Łącka & Oprocha 2016](https://doi.org/10.1090/conm/669/13428), *A panorama of specification-like properties and their consequences*; [Blank 1988](https://doi.org/10.1017/s014338570000451x), *Metric properties of ε-trajectories of dynamical systems with stochastic behaviour*


### Product Closure, Factor Inheritance, Conjugacy Invariance, and Witnesses

`PaperLib.Dynamics.AverageShadowing.ChainFactors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/ChainFactors.lean) · 19 public theorems · 0 definitions · 842 lines

Product closure, surjective factor inheritance, uniform-equivalence conjugacy invariance, and nontrivial negative witnesses for chain mixing, shadowing, average shadowing (ASP), asymptotic average shadowing (AASP), specification, and almost specification.

**Main declarations**

- `Dynamics.HasAsymptoticAvgShadowing.prod`, `Dynamics.HasAvgShadowing.prod`, `Dynamics.IsChainMixing.prod`: closure under Cartesian products with the `max` metric.
- `Dynamics.IsChainMixing.of_surjective_semiconj_uniformContinuous`, `Dynamics.IsChainMixing.of_surjective_semiconj_compact`, `Dynamics.HasSpecification.of_surjective_semiconj_compact`, `Dynamics.HasAlmostWeakSpecification.of_surjective_semiconj_compact`, `Dynamics.HasAlmostSpecification.of_surjective_semiconj_compact`, `Dynamics.HasAsymptoticAvgShadowing.of_surjective_semiconj_compact`: surjective factor inheritance.
- `Dynamics.isChainMixing_iff_of_uniformEquiv`, `Dynamics.hasAlmostSpecification_iff_of_uniformEquiv`, `Dynamics.hasAsymptoticAvgShadowing_iff_of_uniformEquiv`, `Dynamics.hasAvgShadowing_iff_of_uniformEquiv`: uniform-equivalence conjugacy invariance.
- `Dynamics.not_hasAlmostSpecification_id`, `Dynamics.not_hasAvgShadowing_id`, `Dynamics.not_hasAsymptoticAvgShadowing_id`, `Dynamics.not_isChainMixing_id_real`, `Dynamics.not_isChainMixing_id_bool`, `Dynamics.not_hasShadowing_id_real`: nontrivial negative witnesses for the identity map.

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Kulczycki, Kwietniak & Oprocha 2014](https://doi.org/10.4064/fm224-3-4), *On almost specification and average shadowing properties*; [Kwietniak, Łącka & Oprocha 2016](https://doi.org/10.1090/conm/669/13428), *A panorama of specification-like properties and their consequences*; [Gu 2007](https://doi.org/10.1016/j.na.2006.07.040), *The asymptotic average shadowing property and transitivity*


### Chains, Chain Mixing, Average Shadowing, and Almost Specification

`PaperLib.Dynamics.AverageShadowing.ChainMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/ChainMixing.lean) · 23 public theorems · 13 definitions · 867 lines

Discrete-time chains, chain mixing, pseudo-orbits, shadowing, average shadowing (ASP), asymptotic average shadowing (AASP), and almost specification on pseudometric spaces, together with Cesàro, Markov, uniform-continuity, and stagewise Cesàro approximation lemmas, proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Dynamics.IsDeltaChain`, `PaperLib.Dynamics.IsFiniteDeltaChain`, `PaperLib.Dynamics.IsFiniteDeltaChain.append`, `PaperLib.Dynamics.IsChainMixing`, `PaperLib.Dynamics.IsDeltaPseudoOrbit`, `PaperLib.Dynamics.HasShadowing`, `PaperLib.Dynamics.IsDeltaAvgPseudoOrbit`, `PaperLib.Dynamics.IsDeltaPseudoOrbit.isDeltaAvgPseudoOrbit`, `PaperLib.Dynamics.HasAvgShadowing`, `PaperLib.Dynamics.IsAsymptoticAvgPseudoOrbit`, `PaperLib.Dynamics.HasAsymptoticAvgShadowing`, `PaperLib.Dynamics.HasAlmostSpecification`.
- `PaperLib.Dynamics.avg_dist_nonneg`, `PaperLib.Dynamics.avg_dist_le_diam`, `PaperLib.Dynamics.avg_dist_isBoundedUnder`, `PaperLib.Dynamics.markov_filter_card_mul_le_sum`, `PaperLib.Dynamics.avg_dist_lt_of_bad_ratio`, `PaperLib.Dynamics.avg_dist_lt_of_uniformContinuous`, `PaperLib.Dynamics.tendsto_cesaro_of_uniformContinuous`, `PaperLib.Dynamics.exists_delta_iterate_lt_of_compact`, `PaperLib.Dynamics.exists_stage_cesaro_tendsto_zero`.

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Blank 1988](https://doi.org/10.1017/s014338570000451x), *Metric properties of ε-trajectories of dynamical systems with stochastic behaviour*; [Gu 2007](https://doi.org/10.1016/j.na.2006.07.040), *The asymptotic average shadowing property and transitivity*; [Kulczycki, Kwietniak & Oprocha 2014](https://doi.org/10.4064/fm224-3-4), *On almost specification and average shadowing properties*; [Pfister & Sullivan 2005](https://doi.org/10.1088/0951-7715/18/1/013), *Large deviations estimates for dynamical systems without the specification property. Application to the β-shifts*


### The Joining Metric $\bar{\rho}$, Generic Points, and Ergodic Closedness

`PaperLib.Dynamics.AverageShadowing.JoiningMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/JoiningMetric.lean) · 21 public theorems · 3 definitions · 1,048 lines

Flags: 1 formalization caveat

Develops the $\bar{\rho}$ joining distance `MeasureTheory.joiningDist` on compact metric dynamical systems $(X, T)$, its metric, extreme-point, and weak*-convergence properties, $\bar{\rho}$-closedness of ergodic invariant probability measures, and the BCKO generic-point Besicovitch upper bound `Dynamics.joiningDist_le_orbitBesicovitchDist_of_isGenericPoint` (and its one-sided form).

**Main declarations**

- `MeasureTheory.joiningDist`, `MeasureTheory.joiningDist_def`, `MeasureTheory.joiningDist_nonneg`, `MeasureTheory.joiningDist_self`, `MeasureTheory.joiningDist_symm`, `MeasureTheory.joiningDist_le_of_isJoining`, `MeasureTheory.joiningDist_le_diam`.
- `MeasureTheory.exists_extremePoint_joinings_integral_dist_eq`, `MeasureTheory.exists_isJoining_integral_dist_eq`, `MeasureTheory.ergodic_prodMap_of_mem_extremePoints_joinings`.
- `MeasureTheory.wassersteinEDist_one_le_ofReal_joiningDist`, `MeasureTheory.joiningDist_eq_zero_iff`, `MeasureTheory.tendsto_probabilityMeasure_of_tendsto_joiningDist_zero`, `MeasureTheory.joiningDist_triangle`, `MeasureTheory.ergodic_of_tendsto_joiningDist_zero`.
- `Dynamics.IsGenericPoint`, `Dynamics.isGenericPoint_def`, `Dynamics.isGenericPoint_iff`, `Dynamics.ae_isGenericPoint_of_ergodic`, `Dynamics.exists_invariant_joiningDist_le_orbitBesicovitchDist_of_isGenericPoint`, `Dynamics.joiningDist_le_orbitBesicovitchDist_of_isGenericPoint`.
- `Dynamics.joiningDist_bool_dirac_witness`, `Dynamics.isGenericPoint_bool_not_witness`.

**Sources**: [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*; [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Ornstein 1973](https://doi.org/10.1214/aop/1176997024), *An application of ergodic theory to probability theory*; [Gelfert & Kwietniak 2018](https://doi.org/10.1017/etds.2016.97), *On density of ergodic measures and generic points*


### Periodic Specification Property and Sigmund's Density Theorem

`PaperLib.Dynamics.AverageShadowing.PeriodicSpecification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/PeriodicSpecification.lean) · 23 public theorems · 4 definitions · 975 lines

This module formalizes the periodic specification property on pseudometric spaces, proves that for a surjective map it implies metric specification and topological mixing, develops periodic-orbit empirical measures (`Dynamics.periodicOrbitMeasure`, `Dynamics.periodicOrbitProbMeasure`) with invariance and ergodicity, and proves Sigmund's density theorem: for a continuous map on a compact nonempty Borel metric space with periodic specification, periodic-orbit probability measures (and hence ergodic invariant measures) are weakly dense in all invariant Borel probability measures.

**Main declarations**

- `Dynamics.HasPeriodicSpecification`, `hasPeriodicSpecification_def`, `hasPeriodicSpecification_iff`, `hasPeriodicSpecification_iff_two_le`, `HasPeriodicSpecification.hasSpecification`, `HasPeriodicSpecification.isTopologicallyMixing`, `HasPeriodicSpecification.surjective_of_compact`
- `Dynamics.periodicOrbitMeasure`, `Dynamics.periodicOrbitProbMeasure`, `isProbabilityMeasure_periodicOrbitMeasure`, `isInvariant_periodicOrbitMeasure`, `measurePreserving_periodicOrbitMeasure`, `ergodic_periodicOrbitMeasure`
- `Dynamics.HasPeriodicSpecification.dense_periodicOrbit_measures`, `Dynamics.HasPeriodicSpecification.invariant_subset_closure_periodicOrbit_measures`, `Dynamics.HasPeriodicSpecification.dense_ergodic_measures`, `Dynamics.HasPeriodicSpecification.invariant_subset_closure_ergodic_measures`
- `Dynamics.hasPeriodicSpecification_twoSidedShift_weighted`, `Dynamics.hasPeriodicSpecification_twoSidedShift_bool_weighted`, `Dynamics.not_hasPeriodicSpecification_id`

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0282372-0), *Periodic points and measures for Axiom A diffeomorphisms*; [Sigmund 1974](https://doi.org/10.1090/s0002-9947-1974-0352411-x), *On dynamical systems with the specification property*; [Sigmund 1970](https://doi.org/10.1007/bf01404606), *Generic properties of invariant measures for Axiom A-diffeomorphisms*


### Quasi-Generic Points, Subsequence Besicovitch Pseudometrics, and $\bar{\rho}$-Realization

`PaperLib.Dynamics.AverageShadowing.QuasiGeneric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/QuasiGeneric.lean) · 70 public theorems · 7 definitions · 1,425 lines

Topological and ergodic infrastructure for empirical orbit averages and Besicovitch pseudometrics along arbitrary horizon sequences `n : ℕ → ℕ`: subsequence upper density and Besicovitch pseudometrics with Kwietniak–Łącka–Oprocha equivalence, quasi-generic points and Portmanteau null-boundary frequency convergence, Bogachev's countable null-boundary topological basis lemma, the subsequence Besicovitch limit theorem, Babel–Can–Kwietniak–Oprocha realization, and concrete `Bool` witnesses.

**Main declarations**

- `Dynamics.upperDensityAlong`, `Dynamics.besicovitchDistAlong`, `Dynamics.orbitBesicovitchDistAlong`, `Dynamics.besicovitchDensityDistAlong`, `Dynamics.orbitBesicovitchDensityDistAlong`.
- `Dynamics.IsQuasiGenericPoint`, `Dynamics.genericPoints`, `Dynamics.isQuasiGenericPoint_iff_tendsto_occupationProbMeasure`, `Dynamics.IsQuasiGenericPoint.unique`, `Dynamics.IsQuasiGenericPoint.mem_invariantProbMeasures`, `Dynamics.IsQuasiGenericPoint.tendsto_card_div_of_measure_frontier_eq_zero`.
- `MeasureTheory.exists_countable_isTopologicalBasis_measure_frontier_eq_zero`.
- `Dynamics.joiningDist_le_orbitBesicovitchDistAlong_of_isQuasiGenericPoint`, `Dynamics.exists_isQuasiGenericPoint_of_tendsto_orbitBesicovitchDistAlong_zero`.
- `Dynamics.exists_isGenericPoint_orbitBesicovitchDist_eq_joiningDist`, `Dynamics.exists_seq_isGenericPoint_orbitBesicovitchDist_eq_joiningDist`, `Dynamics.exists_quasiGenericPoint_tendsto_orbitBesicovitchDistAlong_of_tendsto_joiningDist`, `Dynamics.exists_nontrivial_quasiGeneric_witnesses`.

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; Bogachev 2007, *Measure theory. Vol. I, II*; [Kwietniak, Łącka & Oprocha 2016](https://doi.org/10.1090/conm/669/13428), *A panorama of specification-like properties and their consequences*; [Gelfert & Kwietniak 2018](https://doi.org/10.1017/etds.2016.97), *On density of ergodic measures and generic points*; [Pfister & Sullivan 2005](https://doi.org/10.1088/0951-7715/18/1/013), *Large deviations estimates for dynamical systems without the specification property. Application to the β-shifts*


### Specification Hierarchy, Chain Mixing, and Besicovitch Completeness

`PaperLib.Dynamics.AverageShadowing.SpecificationHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/SpecificationHierarchy.lean) · 18 public theorems · 2 definitions · 1,478 lines

Relationships among specification properties, asymptotic average shadowing (AASP), average shadowing (ASP), chain mixing, and Besicovitch completeness:

1. **Kulczycki–Kwietniak–Oprocha equivalence (`[KKO14, Thm. 3.6]`)**:
- `Dynamics.HasAvgShadowing.pseudoOrbit_avgShadowing`,
- `Dynamics.exists_deltaPseudoOrbit_besicovitchDist_lt_of_isChainMixing`,
- `Dynamics.hasAvgShadowing_iff_pseudoOrbit_of_isChainMixing`.
2. **AASP, ASP, and chain mixing**:
- `Dynamics.HasAsymptoticAvgShadowing.hasAvgShadowing`,
- `Dynamics.HasAvgShadowing.isChainMixing`,
- `Dynamics.HasAsymptoticAvgShadowing.isChainMixing`.
3. **Besicovitch completeness (`[CT, Thm. 4.5]`)**:
- `Dynamics.IsBesicovitchComplete` with `_def` and `@[simp, grind =] _iff` lemmas,
- `Dynamics.HasAsymptoticAvgShadowing.isBesicovitchComplete`,
- `Dynamics.hasAsymptoticAvgShadowing_iff_isBesicovitchComplete_and_hasAvgShadowing`.
4. **Concrete positive and sharpness witnesses**:
- `Dynamics.isBesicovitchComplete_not_bool`, `Dynamics.not_isBesicovitchComplete_id_Ioo`,
- `Dynamics.hasShadowing_not_bool`, `Dynamics.not_isChainMixing_not_bool`,
- `Dynamics.not_hasAvgShadowing_not_bool`, `Dynamics.not_hasAsymptoticAvgShadowing_not_bool`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasAvgShadowing.pseudoOrbit_avgShadowing`, `exists_deltaPseudoOrbit_besicovitchDist_lt_of_isChainMixing`, `hasAvgShadowing_iff_pseudoOrbit_of_isChainMixing`, `HasAsymptoticAvgShadowing.hasAvgShadowing`, `HasAvgShadowing.isChainMixing`, `HasAsymptoticAvgShadowing.isChainMixing`, `IsBesicovitchComplete`, `HasAsymptoticAvgShadowing.isBesicovitchComplete`, `hasAsymptoticAvgShadowing_iff_isBesicovitchComplete_and_hasAvgShadowing`, `isBesicovitchComplete_not_bool`, `not_isBesicovitchComplete_id_Ioo`, `hasShadowing_not_bool`, `not_isChainMixing_not_bool`, `not_hasAvgShadowing_not_bool`, `not_hasAsymptoticAvgShadowing_not_bool`

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Kulczycki, Kwietniak & Oprocha 2014](https://doi.org/10.4064/fm224-3-4), *On almost specification and average shadowing properties*; [Kwietniak, Łącka & Oprocha 2016](https://doi.org/10.1090/conm/669/13428), *A panorama of specification-like properties and their consequences*; [Gu 2007](https://doi.org/10.1016/j.na.2006.07.040), *The asymptotic average shadowing property and transitivity*


### Specification Properties Imply Asymptotic Average Shadowing

`PaperLib.Dynamics.AverageShadowing.SpecificationToShadowing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/SpecificationToShadowing.lean) · 11 public theorems · 0 definitions · 580 lines

Implications from specification-type properties to the asymptotic average shadowing property (AASP) on compact pseudometric spaces, together with concrete positive shift and negative witnesses:

1. **Specification implications**:
- `Dynamics.HasAlmostWeakSpecification.hasAsymptoticAvgShadowing`,
- `Dynamics.HasSpecification.hasAsymptoticAvgShadowing`,
- `Dynamics.HasAlmostSpecification.hasAsymptoticAvgShadowing`.
2. **Concrete positive shift and negative witnesses**:
- `Dynamics.hasAlmostSpecification_twoSidedShift_weighted`,
- `Dynamics.hasAlmostSpecification_twoSidedShift_bool_weighted`,
- `Dynamics.hasAsymptoticAvgShadowing_twoSidedShift_bool_weighted`,
- `Dynamics.hasVagueSpecification_twoSidedShift_bool_weighted`,
- `Dynamics.hasAvgShadowing_twoSidedShift_bool_weighted`,
- `Dynamics.isChainMixing_twoSidedShift_bool_weighted`,
- `Dynamics.isBesicovitchComplete_twoSidedShift_bool_weighted`,
- `Dynamics.not_hasVagueSpecification_not_bool`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasAlmostWeakSpecification.hasAsymptoticAvgShadowing`, `HasSpecification.hasAsymptoticAvgShadowing`, `HasAlmostSpecification.hasAsymptoticAvgShadowing`, `hasAlmostSpecification_twoSidedShift_weighted`, `hasAlmostSpecification_twoSidedShift_bool_weighted`, `hasAsymptoticAvgShadowing_twoSidedShift_bool_weighted`, `hasVagueSpecification_twoSidedShift_bool_weighted`, `hasAvgShadowing_twoSidedShift_bool_weighted`, `isChainMixing_twoSidedShift_bool_weighted`, `isBesicovitchComplete_twoSidedShift_bool_weighted`, `not_hasVagueSpecification_not_bool`

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Kulczycki, Kwietniak & Oprocha 2014](https://doi.org/10.4064/fm224-3-4), *On almost specification and average shadowing properties*; [Kwietniak, Łącka & Oprocha 2016](https://doi.org/10.1090/conm/669/13428), *A panorama of specification-like properties and their consequences*; [Pfister & Sullivan 2005](https://doi.org/10.1088/0951-7715/18/1/013), *Large deviations estimates for dynamical systems without the specification property. Application to the β-shifts*


### Kamae's Vague Specification Property and the Can–Trilles Equivalence

`PaperLib.Dynamics.AverageShadowing.VagueSpecification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/AverageShadowing/VagueSpecification.lean) · 10 public theorems · 6 definitions · 1,031 lines

This module formalizes Kamae's vague specification property (`Dynamics.HasVagueSpecification`) on pseudometric spaces, establishes product closure, uniform-continuity and compact-factor inheritance, and uniform-equivalence conjugacy invariance, proves the Can–Trilles equivalence between vague specification and the asymptotic average shadowing property (`[CT, Thm. 3.1]`), and provides nontrivial negative witnesses (`id` on any nontrivial metric space).

**Main declarations**

- `Dynamics.HasVagueSpecification`, `Dynamics.hasVagueSpecification_def`, `Dynamics.hasVagueSpecification_iff`.
- `Dynamics.HasVagueSpecification.prod`, `Dynamics.HasVagueSpecification.of_surjective_semiconj_uniformContinuous`, `Dynamics.HasVagueSpecification.of_surjective_semiconj_compact`, `Dynamics.hasVagueSpecification_iff_of_uniformEquiv`.
- `Dynamics.HasAsymptoticAvgShadowing.hasVagueSpecification`, `Dynamics.HasVagueSpecification.hasAsymptoticAvgShadowing`, `Dynamics.hasVagueSpecification_iff_hasAsymptoticAvgShadowing`.
- `Dynamics.not_hasVagueSpecification_id`.

**Sources**: [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kwietniak, Łącka & Oprocha 2016](https://doi.org/10.1090/conm/669/13428), *A panorama of specification-like properties and their consequences*; [Kulczycki & Oprocha 2010](https://doi.org/10.1080/10236190802616643), *Exploring the asymptotic average shadowing property*; [Kulczycki, Kwietniak & Oprocha 2014](https://doi.org/10.4064/fm224-3-4), *On almost specification and average shadowing properties*


