# Possibility

Area `PaperLib.Probability.Possibility` of DeepMind's PaperLib: 14 modules, 549 public theorems, 71 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Elementary Possibility Measures, Conjugate Necessity, and Finitely Additive Contrast |
| `CompleteMeasure` | 64 | Complete Possibility Measures, Necessity Duality, Credibility, and $m_\lambda$ |
| `CostDuality` | 45 | Maslov Infimal Cost Calculus and Possibility–Cost Intertwining |
| `CredalAmbiguity` | 43 | Unit Possibility Distributions, Credal Ambiguity Envelopes, and Level-Cut Duality |
| `Distribution` | 67 | Point Possibility Distributions, Complete Maxitivity, and Finite-vs-Infinite Representation |
| `GaussianMarginal` | 16 | Multivariate Gaussian Possibility Profiles and Quadratic Bellman Marginals |
| `Independence` | 15 | Possibilistic Independence and Non-Interactive Product Spaces |
| `ParametricExpectation` | 19 | Parametric Expectation $E_\lambda$, Credibility Expectation, Duality, and Scaling |
| `Pushforward` | 61 | Possibilistic Profile Pushforward Calculus and Marginal Reduction |
| `QuantileLinearity` | 10 | Upper-Level Quantiles and Possibilistic Linearity of $E_\lambda$ |
| `SupIntegral` | 20 | Shilkret–Maslov Supremum Integration |
| `Trapezoidal` | 30 | Trapezoidal Fuzzy Variables, Cumulative $m_\lambda$-Distributions, and Expectations |
| `TrapezoidalReciprocal` | 21 | Reciprocal Expectations and Positive Product Realizations of Trapezoidal Variables |
| `TropicalSemifield` | 61 | Maslov Logarithmic Transforms and Tropical Semifield Isomorphisms |

### Elementary Possibility Measures, Conjugate Necessity, and Finitely Additive Contrast

`PaperLib.Probability.Possibility.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/Basic.lean) · 77 public theorems · 8 definitions · 597 lines

This module develops the axiomatic calculus of elementary possibility measures, conjugate necessity measures, and finitely additive probability charges on arbitrary sample spaces:

1. **Elementary possibility measures and conjugate necessity**: real-valued (`ProbabilityTheory.IsPossibilityMeasure`) and extended-nonnegative-real-valued (`ProbabilityTheory.IsENNRealPossibilityMeasure`) possibility set functions defined from empty-set vanishing, full-space normalization, and binary union maxitivity; automatic monotonicity, unit-interval bounds, carrier nonemptiness, finite-union maxitivity, preimage pushforwards, exhaustive complement dichotomy, and conjugate necessity calculus (`ProbabilityTheory.necessity`) including involutive duality, finite-intersection minitivity, complement-minimum vanishing, and preimage commutation.
2. **Contrast with finitely additive probability**: `ProbabilityTheory.IsFinitelyAdditiveProb` with binary inclusion-exclusion `P (A ∪ B) + P (A ∩ B) = P A + P B`, contrasted with the global impossibility of unrestricted binary additivity (`ProbabilityTheory.not_exists_unrestricted_additive_setFun`).
3. **Bundled possibility measures**: `ProbabilityTheory.PossibilityMeasure` equipped with `FunLike`, extensionality, Dirac point-mass possibility measures (`ProbabilityTheory.PossibilityMeasure.dirac`), and functorial preimage pushforwards (`ProbabilityTheory.PossibilityMeasure.map`).

**Main declarations**

- `ProbabilityTheory.IsPossibilityMeasure`, `ProbabilityTheory.IsENNRealPossibilityMeasure`: elementary real and `ℝ≥0∞` possibility measure typeclasses.
- `ProbabilityTheory.necessity`, `ProbabilityTheory.one_sub_necessity_compl`, `ProbabilityTheory.necessity_biInter_finset`, `ProbabilityTheory.necessity_min_compl_eq_zero`: conjugate necessity duality, finite-intersection minitivity, and complement dichotomy.
- `ProbabilityTheory.IsFinitelyAdditiveProb`, `ProbabilityTheory.IsFinitelyAdditiveProb.union_add_inter`, `ProbabilityTheory.not_exists_unrestricted_additive_setFun`: finitely additive inclusion-exclusion and impossibility of unrestricted union additivity.
- `ProbabilityTheory.PossibilityMeasure`, `ProbabilityTheory.PossibilityMeasure.map`, `ProbabilityTheory.PossibilityMeasure.dirac`: bundled possibility measures and pushforwards.

**Literature-linked results**

- *theorem, exact match* — Establishes monotonicity, union maxitivity, necessity-duality inequalities, and non-additivity separation witnesses for elementary possibility measures. (77 declarations; Zadeh 1978; Dubois 2006)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*; [Dubois 2006](https://doi.org/10.1016/j.csda.2006.04.015), *Possibility theory and statistical reasoning*


### Complete Possibility Measures, Necessity Duality, Credibility, and $m_\lambda$

`PaperLib.Probability.Possibility.CompleteMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/CompleteMeasure.lean) · 64 public theorems · 11 definitions · 751 lines

This module formalizes arbitrary-supremum possibility measures (`CompletePossibilityMeasure`), arbitrary-infimum dual necessity measures (`CompleteNecessityMeasure`), their complement duality equivalence (`completePossibilityEquivNecessity`), Yang–Iwamura's convex parametric measure `CompletePossibilityMeasure.parametricMeasure` ($m_\lambda$), Liu's credibility measure (`CompletePossibilityMeasure.credibility`), and complete possibility measures induced by normalized unit-interval possibility distributions (`CompletePossibilityMeasure.ofDistribution`, `IsRealPossibilityDist.toCompletePossibilityMeasure`).

**Main declarations**

- `ProbabilityTheory.CompletePossibilityMeasure`, `ProbabilityTheory.CompleteNecessityMeasure`: bundled completely maxitive and completely minitive measures on `Set Ω`, together with the forgetful coercion `CompletePossibilityMeasure.toPossibilityMeasure` into finitely maxitive `ProbabilityTheory.PossibilityMeasure`.
- `ProbabilityTheory.CompletePossibilityMeasure.necessity`, `ProbabilityTheory.CompleteNecessityMeasure.possibility`, `ProbabilityTheory.completePossibilityEquivNecessity`: exact complement duality between complete possibility and complete necessity measures.
- `ProbabilityTheory.CompletePossibilityMeasure.parametricMeasure`, `ProbabilityTheory.CompletePossibilityMeasure.credibility`: convex combinations `lam * Pos A + (1 - lam) * Pos.necessity A` and the self-dual credibility case `lam = 1 / 2`, including monotonicity in events and parameters, complement inversion, and credibility subadditivity.
- `ProbabilityTheory.CompletePossibilityMeasure.ofDistribution`, `ProbabilityTheory.IsRealPossibilityDist.toCompletePossibilityMeasure`, `ProbabilityTheory.IsPossibilityDistribution`: complete possibility measures `A ↦ sSup (μ '' A)` induced by normalized unit-interval possibility distributions and membership distributions of fuzzy variables, with complement-dual necessity and $m_\lambda$ formulas.

**Literature-linked results**

- *theorem, exact match* — Proves complete maxitivity, complete minitivity of dual necessity, self-duality of credibility, and monotonicity and bounds for m_lambda. (64 declarations; Zadeh 1978; Liu & Liu 2002; Dubois 2006)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*; [Dubois 2006](https://doi.org/10.1016/j.csda.2006.04.015), *Possibility theory and statistical reasoning*


### Maslov Infimal Cost Calculus and Possibility–Cost Intertwining

`PaperLib.Probability.Possibility.CostDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/CostDuality.lean) · 45 public theorems · 4 definitions · 474 lines

This module develops the set-level and pushforward Maslov cost calculus in both `WithTop ℝ` (`(-∞, +∞]`) and `EReal` (`[-∞, +∞]`), and proves exact logarithmic intertwining with `possSet`, `possSetReal`, `possPushforward`, `possPushforwardReal`, and `supIntegralReal`:

1. **Bounded-below `WithTop ℝ` Maslov cost calculus and intertwining** (`ProbabilityTheory.maslovSetCost`, `ProbabilityTheory.infCostPushforward`): complete minitivity, preimage commutation, functoriality, Bellman additive change of variables, ground-state nonnegativity, and exact intertwining with bounded nonnegative real possibility profiles.
2. **Two-sided complete-lattice `EReal` cost calculus and intertwining** (`ProbabilityTheory.erealSetCost`, `ProbabilityTheory.erealCostPushforward`): unconditional complete minitivity, ground-state nonnegativity, preimage commutation, functoriality, and exact intertwining with `possSet` and `possPushforward` via `ProbabilityTheory.ennrealMaslovCost`.

**Main declarations**

- `ProbabilityTheory.maslovSetCost`, `ProbabilityTheory.infCostPushforward`, `ProbabilityTheory.sInf_range_add_infCostPushforward`, `ProbabilityTheory.maslovCostVal_possSetReal`, `ProbabilityTheory.maslovCostVal_possPushforwardReal`, `ProbabilityTheory.maslovCostVal_supIntegralReal`, `ProbabilityTheory.isRealPossibilityDist_iff_maslovCostVal`: `WithTop ℝ` infimal cost calculus and real possibility–cost intertwining.
- `ProbabilityTheory.erealSetCost`, `ProbabilityTheory.erealCostPushforward`, `ProbabilityTheory.ennrealMaslovCost_possSet`, `ProbabilityTheory.ennrealMaslovCost_possPushforward`: complete-lattice `EReal` cost calculus and `ℝ≥0∞` possibility–cost intertwining.

**Literature-linked results**

- *theorem, close match* — Proves complete inf-homomorphism laws, pushforward intertwining, and logarithmic-exponential duality between Maslov costs and possibility profiles. (45 declarations; Litvinov, Maslov & Shpiz 2001; Cohen, Gaubert & Quadrat 2003)

**Sources**: [Puhalskii 2001](https://doi.org/10.1201/9781420035803), *Large Deviations and Idempotent Probability*; [Maslov & Samborskiĭ 1992](https://doi.org/10.1090/advsov/013), *Idempotent Analysis*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Litvinov, Maslov & Shpiz 2001](https://doi.org/10.1023/a:1010266012029), *Idempotent Functional Analysis: An Algebraic Approach*; [Cohen, Gaubert & Quadrat 2003](https://doi.org/10.1016/j.laa.2003.08.010), *Duality and separation theorems in idempotent semimodules*


### Unit Possibility Distributions, Credal Ambiguity Envelopes, and Level-Cut Duality

`PaperLib.Probability.Possibility.CredalAmbiguity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/CredalAmbiguity.lean) · 43 public theorems · 3 definitions · 721 lines

This module develops the credal ambiguity theory of unit-valued and attained-mode normal possibility distributions over general types and measurable spaces, building directly on `PaperLib.ProbabilityTheory.possibilityMeasure`, `PaperLib.ProbabilityTheory.necessityMeasure`, `PaperLib.ProbabilityTheory.closedPlausibilityCut`, and `PaperLib.ProbabilityTheory.possibilityCredalSet` from `PaperLib.Probability.Decision.PossibilityMeasure` together with `PaperLib.Probability.ProbabilityMassFunction.Basic`:

1. **Unit and normal unit possibility distributions**: `ProbabilityTheory.IsUnitPossibilityDist`, `ProbabilityTheory.IsNormalUnitPossibilityDist`, dot-notation possibility/necessity calculus lemmas, and the closed-cut necessity lower bound `ProbabilityTheory.le_necessityMeasure_closedPlausibilityCut`.
2. **Credal ambiguity duality, exact envelopes, and closed-cut characterization**: necessity characterization `ProbabilityTheory.mem_possibilityCredalSet_iff_necessityMeasure_le`, two-sided bracketing `ProbabilityTheory.necessityMeasure_le_measureReal_le_possibilityMeasure`, Singleton-free Dirac nonemptiness `ProbabilityTheory.dirac_mem_possibilityCredalSet_of_isUnit`, convex mixture closure `ProbabilityTheory.convex_mix_mem_possibilityCredalSet`, exact upper and lower probability envelopes `ProbabilityTheory.sSup_measureReal_possibilityCredalSet` and `ProbabilityTheory.sInf_measureReal_possibilityCredalSet`, and closed-cut characterizations `ProbabilityTheory.mem_possibilityCredalSet_iff_forall_closedPlausibilityCut` and `ProbabilityTheory.mem_possibilityCredalSet_iff_support_and_Ioc_closedPlausibilityCut`.
3. **Finite-space discrete simplex bridge and witnesses**: `ProbabilityTheory.discreteConsistentProb`, equivalence with `possibilityCredalSet` via `IsProbDist.toPMF.toMeasure`, and concrete positive/negative witnesses on `Bool` and `Fin 3`.

**Main declarations**

- `ProbabilityTheory.IsUnitPossibilityDist`, `ProbabilityTheory.IsNormalUnitPossibilityDist`, `ProbabilityTheory.le_necessityMeasure_closedPlausibilityCut`.
- `ProbabilityTheory.mem_possibilityCredalSet_iff_necessityMeasure_le`, `ProbabilityTheory.necessityMeasure_le_measureReal_le_possibilityMeasure`, `ProbabilityTheory.dirac_mem_possibilityCredalSet_of_isUnit`, `ProbabilityTheory.possibilityCredalSet_nonempty`, `ProbabilityTheory.convex_mix_mem_possibilityCredalSet`, `ProbabilityTheory.sSup_measureReal_possibilityCredalSet`, `ProbabilityTheory.sInf_measureReal_possibilityCredalSet`, `ProbabilityTheory.mem_possibilityCredalSet_iff_forall_closedPlausibilityCut`, `ProbabilityTheory.mem_possibilityCredalSet_iff_forall_closedPlausibilityCut_of_measurable`, `ProbabilityTheory.mem_possibilityCredalSet_iff_support_and_Ioc_closedPlausibilityCut`.
- `ProbabilityTheory.discreteConsistentProb`, `ProbabilityTheory.toMeasure_toPMF_mem_possibilityCredalSet_iff`.
- `ProbabilityTheory.exists_isNormalUnitPossibilityDist_bool`, `ProbabilityTheory.exists_not_isNormalUnitPossibilityDist_bool`, `ProbabilityTheory.exists_mem_and_not_mem_discreteConsistentProb_fin3`.

**Literature-linked results**

- *theorem, exact match* — Proves convex closure of credal sets, exact upper and lower probability envelope formulas, and closed-cut dominance characterizations. (43 declarations; Dempster 1967; Dubois 2006; Destercke, Dubois & Chojnacki 2008)

**Sources**: [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Shafer 2020](https://doi.org/10.2307/j.ctv10vm1qb), *A Mathematical Theory of Evidence*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Dempster 1967](https://doi.org/10.1214/aoms/1177698950), *Upper and Lower Probabilities Induced by a Multivalued Mapping*; [Dubois 2006](https://doi.org/10.1016/j.csda.2006.04.015), *Possibility theory and statistical reasoning*; [Destercke, Dubois & Chojnacki 2008](https://doi.org/10.1016/j.ijar.2008.07.003), *Unifying practical uncertainty representations – I: Generalized p-boxes*


### Point Possibility Distributions, Complete Maxitivity, and Finite-vs-Infinite Representation

`PaperLib.Probability.Possibility.Distribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/Distribution.lean) · 67 public theorems · 7 definitions · 588 lines

This module develops point possibility profiles, generated supremum set functions, complete maxitivity, finite-space singleton representation, and the infinite-space separation on `ℕ`:

1. **Extended and real supremum set functions**: `ProbabilityTheory.possSet` (`Ω → ℝ≥0∞`) and `ProbabilityTheory.possSetReal` (`Ω → ℝ`), complete maxitivity over arbitrary indexed unions (`ProbabilityTheory.possSet_iUnion`, `ProbabilityTheory.possSetReal_iUnion`, `ProbabilityTheory.possSetReal_sUnion`), `ENNReal.ofReal` bridge (`ProbabilityTheory.ennreal_ofReal_possSetReal`), and normalized point possibility distributions (`ProbabilityTheory.IsPossibilityDist`, `ProbabilityTheory.IsRealPossibilityDist`).
2. **Complete-maxitivity characterization on arbitrary carriers**: an elementary possibility measure `P : Set Ω → ℝ` arises as `possSetReal L` for a normalized real point possibility distribution `L` (uniquely given by `L ω = P {ω}`) if and only if `P` is completely maxitive over nonempty families of events (`ProbabilityTheory.IsPossibilityMeasure.exists_isRealPossibilityDist_eq_iff_iUnion`, `ProbabilityTheory.IsPossibilityMeasure.exists_isRealPossibilityDist_eq_iff_sUnion`).
3. **Finite-space singleton bijection and infinite-space separation**: canonical equivalence `ProbabilityTheory.PossibilityMeasure.equivRealPossibilityDist` on `[Finite Ω]`, contrasted on `ℕ` with `ProbabilityTheory.infiniteSetPossibility`, which vanishes on all singletons, has cofinite conjugate necessity, fails countable maxitivity on `ℕ = ⋃ n : ℕ, {n}`, and admits no generating real or `ℝ≥0∞` point profile.

**Main declarations**

- `ProbabilityTheory.possSet`, `ProbabilityTheory.IsPossibilityDist`, `ProbabilityTheory.possSetReal`, `ProbabilityTheory.IsRealPossibilityDist`: extended and real supremum set functions and normalized point possibility distributions.
- `ProbabilityTheory.possSet_iUnion`, `ProbabilityTheory.possSetReal_iUnion`, `ProbabilityTheory.IsPossibilityMeasure.exists_isRealPossibilityDist_eq_iff_iUnion`: complete maxitivity and characterization of distribution-generated possibility measures.
- `ProbabilityTheory.PossibilityMeasure.equivRealPossibilityDist`: canonical bijection between bundled possibility measures and normalized real point distributions on finite spaces.
- `ProbabilityTheory.infiniteSetPossibility`, `ProbabilityTheory.infiniteSetPossibility_iUnion_singleton_ne_iSup`, `ProbabilityTheory.not_exists_possSetReal_eq_infiniteSetPossibility`, `ProbabilityTheory.not_exists_possSet_eq_infiniteSetPossibility`: infinite-subset possibility measure on `ℕ` separating binary from countable and complete maxitivity.

**Literature-linked results**

- *theorem, close match* — Establishes complete maxitivity of point-generated possibilities and separates complete maxitivity from finite representation on infinite spaces. (67 declarations; Zadeh 1978; Shilkret 1971)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*; [Shilkret 1971](https://doi.org/10.1016/s1385-7258(71)80017-3), *Maxitive measure and integration*


### Multivariate Gaussian Possibility Profiles and Quadratic Bellman Marginals

`PaperLib.Probability.Possibility.GaussianMarginal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/GaussianMarginal.lean) · 16 public theorems · 3 definitions · 272 lines

This module formalizes determinant-free multivariate positive-definite Gaussian possibility profiles and their exact closed-form quadratic Bellman marginals under surjective linear maps:

1. **Gaussian possibility profile and quadratic Maslov cost** (`ProbabilityTheory.gaussianQuadraticCost`, `ProbabilityTheory.gaussianPossibilityProfile`): unit mode normalization `sup_x L(x) = L(μ) = 1` without `(2π)^{-d/2} (det S)^{-1/2}` prefactors (`ProbabilityTheory.isRealPossibilityDist_gaussianPossibilityProfile`) and quadratic Maslov cost `maslovCostVal (L x) = ↑(((x - μ) ⬝ᵥ (S⁻¹ *ᵥ (x - μ))) / 2)`.
2. **Constrained quadratic Bellman projection** (`ProbabilityTheory.gaussianLinearMaximizer`, `ProbabilityTheory.infCostPushforward_gaussianQuadraticCost`, `ProbabilityTheory.possPushforwardReal_gaussianPossibilityProfile`): positive definiteness of `A * S * Aᵀ` for surjective `A.mulVec`, exact fiber minimizer / profile maximizer `μ + S Aᵀ (A S Aᵀ)⁻¹ (t - A μ)`, and closed-form marginal covariance `A * S * Aᵀ`.

**Main declarations**

- `ProbabilityTheory.gaussianQuadraticCost`, `ProbabilityTheory.gaussianPossibilityProfile`, `ProbabilityTheory.isRealPossibilityDist_gaussianPossibilityProfile`, `ProbabilityTheory.maslovCostVal_gaussianPossibilityProfile`: multivariate Gaussian possibility profiles and quadratic Maslov cost.
- `ProbabilityTheory.posDef_mul_mul_transpose_of_surjective`, `ProbabilityTheory.gaussianLinearMaximizer`, `ProbabilityTheory.isMinOn_gaussianQuadraticCost_gaussianLinearMaximizer`, `ProbabilityTheory.isMaxOn_gaussianPossibilityProfile_gaussianLinearMaximizer`, `ProbabilityTheory.infCostPushforward_gaussianQuadraticCost`, `ProbabilityTheory.possPushforwardReal_gaussianPossibilityProfile`: closed-form quadratic Bellman projection and Gaussian marginal covariance under surjective linear maps.

**Literature-linked results**

- *theorem, close match* — Proves linear-map Bellman marginalization identities and Maslov cost pushforward formulas for multivariate Gaussian possibility profiles. (16 declarations; Cohen, Gaubert & Quadrat 2003; Litvinov, Maslov & Shpiz 2001)

**Sources**: [Puhalskii 2001](https://doi.org/10.1201/9781420035803), *Large Deviations and Idempotent Probability*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Maslov & Samborskiĭ 1992](https://doi.org/10.1090/advsov/013), *Idempotent Analysis*; [Cohen, Gaubert & Quadrat 2003](https://doi.org/10.1016/j.laa.2003.08.010), *Duality and separation theorems in idempotent semimodules*; [Litvinov, Maslov & Shpiz 2001](https://doi.org/10.1023/a:1010266012029), *Idempotent Functional Analysis: An Algebraic Approach*


### Possibilistic Independence and Non-Interactive Product Spaces

`PaperLib.Probability.Possibility.Independence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/Independence.lean) · 15 public theorems · 3 definitions · 413 lines

This module formalizes pairwise and mutual possibilistic independence (`IsPossibilisticIndep` and `IsPossibilisticIndepFamily`) of fuzzy variables on a complete possibility space `(Ω, Pos)`, invariance under coordinatewise transformations and finite sums (`IsPossibilisticIndepFamily.indep_sum`), and canonical non-interactive product possibility spaces (`nonInteractiveProductMembership`) induced by normalized unit-interval marginal distributions.

**Main declarations**

- `ProbabilityTheory.IsPossibilisticIndep`, `ProbabilityTheory.IsPossibilisticIndepFamily`: pairwise and finite-family min-product independence under `Pos`.
- `ProbabilityTheory.isPossibilisticIndep_const_right`, `ProbabilityTheory.isPossibilisticIndep_comp`, `ProbabilityTheory.isPossibilisticIndep_neg`, `ProbabilityTheory.isPossibilisticIndepFamily_comp`, `ProbabilityTheory.IsPossibilisticIndepFamily.indep_sum`: invariance of independence under constants, deterministic transforms, negation, and disjoint finite sums.
- `ProbabilityTheory.nonInteractiveProductMembership`, `ProbabilityTheory.isUnitIntervalValued_of_isNonInteractiveMembership`, `ProbabilityTheory.isNormalizedMembership_of_isNonInteractiveMembership`, `ProbabilityTheory.isPossibilityDistribution_of_isNonInteractiveMembership`, `ProbabilityTheory.isPossibilisticIndepFamily_of_isNonInteractiveMembership`: product-space constructions linking `FuzzySet.IsNonInteractiveMembership` to marginal possibility distributions and mutual possibilistic independence.

**Literature-linked results**

- *theorem, close match* — Proves symmetry, constant independence, measurable composition invariance, and sum identities for non-interactive possibilistic variables. (15 declarations; Zadeh 1978; Dubois 2006; Liu & Liu 2002)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Walley 1991](https://doi.org/10.1007/978-1-4899-3472-7), *Statistical Reasoning with Imprecise Probabilities*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*; [Dubois 2006](https://doi.org/10.1016/j.csda.2006.04.015), *Possibility theory and statistical reasoning*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*


### Parametric Expectation $E_\lambda$, Credibility Expectation, Duality, and Scaling

`PaperLib.Probability.Possibility.ParametricExpectation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/ParametricExpectation.lean) · 19 public theorems · 3 definitions · 633 lines

This module formalizes the Yang–Iwamura / Dzouche–Tassak–Salafo–Fono parametric expected value operator `parametricExpectation` ($E_\lambda$) on a complete possibility space `(Ω, Pos)` (`[0, 1]` weight `lam`), Liu's credibilistic expected value `credibilityExpectation` ($E_C$), monotonicity in both `lam` and the fuzzy variable, bounded-support interval-integral reduction, strict positivity, reflection duality $E_\lambda(-\xi) = -E_{1 - \lambda}(\xi)$, and positive/negative homogeneity.

**Main declarations**

- `ProbabilityTheory.parametricExpectation`, `ProbabilityTheory.credibilityExpectation`, `ProbabilityTheory.IsParametricIntegrable`: the Choquet-style $m_\lambda$-expectation, credibilistic expectation, and two-sided integrability predicate.
- `ProbabilityTheory.credibilityExpectation_eq_parametricExpectation`: unconditional identity $E_C(\xi) = E_{1/2}(\xi)$ via countable discontinuity of monotone level functions.
- `ProbabilityTheory.parametricExpectation_mono_param`, `ProbabilityTheory.parametricExpectation_mono`, `ProbabilityTheory.parametricExpectation_eq_add_integral`, `ProbabilityTheory.parametricExpectation_pos_of_pos`, `ProbabilityTheory.parametricExpectation_pos_of_lt_one`: monotonicity, compact-support reduction, and strict positivity on `0 < lam ≤ 1` or positive lower tail bounds.
- `ProbabilityTheory.parametricExpectation_neg`, `ProbabilityTheory.parametricExpectation_smul_nonneg`, `ProbabilityTheory.parametricExpectation_smul_nonpos`: complement-reflection duality and scaling.

**Literature-linked results**

- *theorem, exact match* — Proves parameter monotonicity, self-duality at lambda = 1/2, affine scaling laws, and upper-lower envelope bounds for E_lambda. (19 declarations; Dzuche, Tassak, Kamdem & Fono 2020; Liu & Liu 2002)

**Sources**: [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Dzuche, Tassak, Kamdem & Fono 2020](https://doi.org/10.1142/s1793005720500167), *The First Moments and Semi-Moments of Fuzzy Variables Based on an Optimism-Pessimism Measure with Application for Portfolio Selection*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*


### Possibilistic Profile Pushforward Calculus and Marginal Reduction

`PaperLib.Probability.Possibility.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/Pushforward.lean) · 61 public theorems · 6 definitions · 526 lines

This module develops the possibilistic profile-pushforward calculus and Cartesian-product marginals for extended-nonnegative-real (`ℝ≥0∞`) and bounded nonnegative real (`ℝ`) possibility profiles:

1. **Possibilistic pushforward and product marginals** (`ProbabilityTheory.possPushforward`, `ProbabilityTheory.possPushforwardReal`, `ProbabilityTheory.marginalPossibilityFst`, `ProbabilityTheory.marginalPossibilitySnd`, `ProbabilityTheory.marginalPossibilityFstReal`, `ProbabilityTheory.marginalPossibilitySndReal`): fiber-supremum profile pushforwards, Kronecker singleton-indicator and additive-group difference-indicator integral representations, commutation with `possSet` / `possSetReal` and `PossibilityMeasure.map`, normalization equivalence, and cylinder-set marginals.
2. **Functoriality, mode equivariance, flat profiles, and sublevel reduction**: change of variables under `supIntegral` / `supIntegralReal`, identity and composition functoriality, global-mode equivariance (`ProbabilityTheory.IsMaxOn.possPushforward`, `ProbabilityTheory.IsMaxOn.possPushforwardReal`), flat-profile invariance on `Set.range T` and under surjections, and preordered sublevel active-boundary reduction.

**Main declarations**

- `ProbabilityTheory.possPushforward`, `ProbabilityTheory.possPushforwardReal`, `ProbabilityTheory.marginalPossibilityFst`, `ProbabilityTheory.marginalPossibilitySnd`, `ProbabilityTheory.marginalPossibilityFstReal`, `ProbabilityTheory.marginalPossibilitySndReal`: possibilistic profile pushforwards and Cartesian-product marginals.
- `ProbabilityTheory.possSet_possPushforward`, `ProbabilityTheory.possSetReal_possPushforwardReal`, `ProbabilityTheory.isRealPossibilityDist_possPushforwardReal_iff`, `ProbabilityTheory.supIntegral_possPushforward`, `ProbabilityTheory.supIntegralReal_possPushforwardReal`, `ProbabilityTheory.possPushforward_comp`, `ProbabilityTheory.possPushforwardReal_comp`: set commutation, normalization equivalence, change of variables, and functoriality.
- `ProbabilityTheory.IsMaxOn.possPushforward`, `ProbabilityTheory.IsMaxOn.possPushforwardReal`, `ProbabilityTheory.possPushforwardReal_const_of_surjective`, `ProbabilityTheory.possSet_preimage_Iic_eq_possPushforward_of_isMaxOn`, `ProbabilityTheory.possSetReal_preimage_Iic_eq_possPushforwardReal_of_isMaxOn`: global-mode equivariance, flat-profile invariance, and active-boundary sublevel reduction.

**Literature-linked results**

- *theorem, exact match* — Proves functorial composition, monotonicity, and Fubini-like iterated marginalization identities for possibility profile pushforwards. (61 declarations; Zadeh 1978; Shilkret 1971)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Puhalskii 2001](https://doi.org/10.1201/9781420035803), *Large Deviations and Idempotent Probability*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Zadeh 1978](https://doi.org/10.1016/0165-0114(78)90029-5), *Fuzzy sets as a basis for a theory of possibility*; [Shilkret 1971](https://doi.org/10.1016/s1385-7258(71)80017-3), *Maxitive measure and integration*


### Upper-Level Quantiles and Possibilistic Linearity of $E_\lambda$

`PaperLib.Probability.Possibility.QuantileLinearity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/QuantileLinearity.lean) · 10 public theorems · 1 definitions · 781 lines

This module develops the upper-level quantile function `upperLevelQuantile` on a complete possibility space `(Ω, Pos)`, proves the Tonelli layer-cake representation of $E_1(\xi)$ over $(0, 1)$, establishes quantile additivity under `IsPossibilisticIndep`, and deduces convex-combination decomposition, two-variable additivity, constant-shift equivariance, and finite-sum linearity of `parametricExpectation` ($E_\lambda$) across all $\lambda \in [0, 1]$.

**Main declarations**

- `ProbabilityTheory.upperLevelQuantile`: upper-level quantile `sSup {r : ℝ | α ≤ Pos {ω | r ≤ ξ ω}}`.
- `ProbabilityTheory.parametricExpectation_one_eq_integral`: Tonelli representation `E_1(ξ) = ∫ α in Ioo 0 1, upperLevelQuantile Pos ξ α`.
- `ProbabilityTheory.upperLevelQuantile_add`: quantile additivity under `IsPossibilisticIndep`.
- `ProbabilityTheory.isParametricIntegrable_iff_one_zero`, `ProbabilityTheory.parametricExpectation_eq_convex_comb`: endpoint characterization and convex decomposition `E_λ(ξ) = λ E_1(ξ) + (1 - λ) E_0(ξ)`.
- `ProbabilityTheory.isParametricIntegrable_add`, `ProbabilityTheory.parametricExpectation_add`, `ProbabilityTheory.parametricExpectation_add_const`, `ProbabilityTheory.parametricExpectation_sub_const`, `ProbabilityTheory.parametricExpectation_sum`: additivity, shift equivariance, and finite-sum linearity over `IsPossibilisticIndepFamily`.

**Literature-linked results**

- *theorem, exact match* — Establishes Tonelli layer-cake integral formulas and additive linearity of parametric expectations for non-interactive fuzzy variables. (10 declarations; Liu & Liu 2002; Dzuche, Tassak, Kamdem & Fono 2020)

**Sources**: [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*; [Dzuche, Tassak, Kamdem & Fono 2020](https://doi.org/10.1142/s1793005720500167), *The First Moments and Semi-Moments of Fuzzy Variables Based on an Optimism-Pessimism Measure with Application for Portfolio Selection*


### Shilkret–Maslov Supremum Integration

`PaperLib.Probability.Possibility.SupIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/SupIntegral.lean) · 20 public theorems · 2 definitions · 283 lines

This module develops maxitive supremum integration for extended-nonnegative-real (`ℝ≥0∞`) and bounded nonnegative real (`ℝ`) possibility profiles:

1. **Extended supremum integral** (`ProbabilityTheory.supIntegral`): zero/unit evaluation, monotonicity, scalar homogeneity, binary `max`-linearity, complete `iSup`-linearity, and indicator evaluation recovering `ProbabilityTheory.possSet`.
2. **Real supremum integral** (`ProbabilityTheory.supIntegralReal`): nonnegativity, `ENNReal.ofReal` bridge (`ProbabilityTheory.ennreal_ofReal_supIntegralReal`), monotonicity, nonnegative scalar homogeneity, binary `max`-linearity, complete `iSup`-linearity over uniformly bounded-above families, and indicator evaluation recovering `ProbabilityTheory.possSetReal`.

**Main declarations**

- `ProbabilityTheory.supIntegral`, `ProbabilityTheory.supIntegral_const_mul`, `ProbabilityTheory.supIntegral_max`, `ProbabilityTheory.supIntegral_iSup`, `ProbabilityTheory.supIntegral_indicator_one`: extended-nonnegative-real Shilkret–Maslov supremum integral and complete max-linearity.
- `ProbabilityTheory.supIntegralReal`, `ProbabilityTheory.ennreal_ofReal_supIntegralReal`, `ProbabilityTheory.supIntegralReal_mono`, `ProbabilityTheory.supIntegralReal_const_mul`, `ProbabilityTheory.supIntegralReal_max`, `ProbabilityTheory.supIntegralReal_iSup`, `ProbabilityTheory.supIntegralReal_indicator_one`: real-valued Shilkret–Maslov supremum integral and complete max-linearity.

**Literature-linked results**

- *theorem, exact match* — Proves positive homogeneity, finite and arbitrary supremum additivity, indicator evaluation, and monotonicity of the Shilkret integral. (20 declarations; Shilkret 1971; Litvinov, Maslov & Shpiz 2001)

**Sources**: [Denneberg 1994](https://doi.org/10.1007/978-94-017-2434-0), *Non-Additive Measure and Integral*; [Grabisch 2016](https://doi.org/10.1007/978-3-319-30690-2), *Set Functions, Games and Capacities in Decision Making*; [Puhalskii 2001](https://doi.org/10.1201/9781420035803), *Large Deviations and Idempotent Probability*; [Shilkret 1971](https://doi.org/10.1016/s1385-7258(71)80017-3), *Maxitive measure and integration*; [Litvinov, Maslov & Shpiz 2001](https://doi.org/10.1023/a:1010266012029), *Idempotent Functional Analysis: An Algebraic Approach*


### Trapezoidal Fuzzy Variables, Cumulative $m_\lambda$-Distributions, and Expectations

`PaperLib.Probability.Possibility.Trapezoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/Trapezoidal.lean) · 30 public theorems · 2 definitions · 719 lines

Flags: 1 formalization caveat

This module develops general trapezoidal fuzzy membership distributions (`FuzzySet.generalTrapezoidalMembership`, covering non-degenerate slopes $r_1 < r_2 \le r_3 < r_4$ and degenerate interval/triangular/crisp limits $r_1 \le r_2 \le r_3 \le r_4$ without division by zero), connects them to `FuzzySet.IsAdmissibleFuzzySet` and `FuzzySet.triangularMembership`, and derives closed-form formulas for:

1. The $m_\lambda$ cumulative distribution function $m_\lambda(\xi \le x)$ (`trapezoidalCDF`, `parametricMeasure_Iic_trapezoidal`).
2. The $m_\lambda$-expected value $E_\lambda(\xi) = (1-\lambda)\frac{r_1 + r_2}{2} + \lambda\frac{r_3 + r_4}{2}$ (`parametricExpectation_trapezoidal`), its credibilistic specialization (`credibilityExpectation_trapezoidal`), and its triangular specialization (`parametricExpectation_triangular`).

**Main declarations**

- `FuzzySet.generalTrapezoidalMembership`, `FuzzySet.generalTrapezoidalMembership_ge_iff`, `FuzzySet.isAdmissibleFuzzySet_generalTrapezoidalMembership`, `FuzzySet.generalTrapezoidalMembership_eq_triangularMembership`.
- `ProbabilityTheory.trapezoidalCDF`, `ProbabilityTheory.parametricMeasure_Iic_trapezoidal`.
- `ProbabilityTheory.parametricExpectation_trapezoidal`, `ProbabilityTheory.credibilityExpectation_trapezoidal`, `ProbabilityTheory.parametricExpectation_triangular`.

**Literature-linked results**

- *theorem, exact match* — Derives closed-form cumulative distributions, integrability criteria, and linear parametric expectation formulas for trapezoidal fuzzy variables. (30 declarations; Liu & Liu 2002; Dzuche, Tassak, Kamdem & Fono 2020)

**Sources**: [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Liu 2015](https://doi.org/10.1007/978-3-662-44354-5), *Uncertainty Theory*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*; [Dzuche, Tassak, Kamdem & Fono 2020](https://doi.org/10.1142/s1793005720500167), *The First Moments and Semi-Moments of Fuzzy Variables Based on an Optimism-Pessimism Measure with Application for Portfolio Selection*


### Reciprocal Expectations and Positive Product Realizations of Trapezoidal Variables

`PaperLib.Probability.Possibility.TrapezoidalReciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/TrapezoidalReciprocal.lean) · 21 public theorems · 3 definitions · 614 lines

Flags: 1 formalization caveat

This module derives closed-form formulas, harmonic bounds, strict positivity, and parameter monotonicity for the reciprocal $m_\lambda$-expected value $E_\lambda(1 / D)$ of positive trapezoidal fuzzy variables $D = (r_1, r_2, r_3, r_4)$ ($0 < r_1 \le r_2 \le r_3 \le r_4$), including degenerate triangular, interval, and crisp cases via the reciprocal logarithmic mean `invLogMean`. It also constructs canonical positive product realizations (`trapezoidalProductMeasure`, `clampedTrapezoidalFamily`) providing pointwise strictly positive, mutually possibilistically independent trapezoidal fuzzy variables on `(ι → ℝ)`.

**Main declarations**

- `ProbabilityTheory.invLogMean`, `ProbabilityTheory.invLogMean_bounds`, `ProbabilityTheory.invLogMean_strict_bounds`: reciprocal logarithmic mean and sharp harmonic sandwich inequalities.
- `ProbabilityTheory.isParametricIntegrable_inv_trapezoidal`, `ProbabilityTheory.parametricExpectation_inv_trapezoidal_general`, `ProbabilityTheory.parametricExpectation_inv_trapezoidal`, `ProbabilityTheory.credibilityExpectation_inv_trapezoidal`, `ProbabilityTheory.parametricExpectation_inv_triangular`: reciprocal integrability and closed-form $m_\lambda$-expectation formulas.
- `ProbabilityTheory.inv_le_parametricExpectation_inv_trapezoidal`, `ProbabilityTheory.parametricExpectation_inv_trapezoidal_pos`, `ProbabilityTheory.parametricExpectation_inv_trapezoidal_mono_param`, `ProbabilityTheory.parametricExpectation_inv_trapezoidal_strictMono_param`: sharp lower bound, strict positivity for all $\lambda \in [0, 1]$, and monotonicity / strict monotonicity in $\lambda$.
- `ProbabilityTheory.isPossibilityDistribution_max_of_pos_trapezoidal`, `ProbabilityTheory.trapezoidalProductMeasure`, `ProbabilityTheory.clampedTrapezoidalFamily`, `ProbabilityTheory.isPossibilityDistribution_clampedTrapezoidalFamily`, `ProbabilityTheory.isPossibilisticIndepFamily_clampedTrapezoidalFamily`: positive product realization of independent trapezoidal fuzzy variables.

**Literature-linked results**

- *theorem, exact match* — Proves harmonic bounds, parameter monotonicity, and exact closed-form expectations for reciprocals and positive products of trapezoidal variables. (20 declarations; Dzuche, Tassak, Kamdem & Fono 2020; Liu & Liu 2002)

**Sources**: [Liu 2015](https://doi.org/10.1007/978-3-662-44354-5), *Uncertainty Theory*; [Liu 2010](https://doi.org/10.1007/978-3-642-13959-8), *Uncertainty Theory*; [Dubois & Prade 1988](https://doi.org/10.1007/978-1-4684-5287-7), *Possibility Theory*; [Dzuche, Tassak, Kamdem & Fono 2020](https://doi.org/10.1142/s1793005720500167), *The First Moments and Semi-Moments of Fuzzy Variables Based on an Optimism-Pessimism Measure with Application for Portfolio Selection*; [Liu & Liu 2002](https://doi.org/10.1109/tfuzz.2002.800692), *Expected value of fuzzy variable and fuzzy expected value models*


### Maslov Logarithmic Transforms and Tropical Semifield Isomorphisms

`PaperLib.Probability.Possibility.TropicalSemifield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Possibility/TropicalSemifield.lean) · 61 public theorems · 15 definitions · 508 lines

Flags: 5 formalization caveats

This module formalizes the scalar logarithmic and exponential transforms connecting nonnegative possibilities with Maslov action/rate costs and the max-tropical and min-tropical semifields:

1. **One-sided Maslov negative-logarithm and positive-logarithm transforms** (`ProbabilityTheory.maslovCostVal`, `ProbabilityTheory.maslovExpVal`, `ProbabilityTheory.maslovLogVal`, `ProbabilityTheory.maslovLogExpVal`): mutually inverse maps between `[0, ∞)` and `WithTop ℝ` (`(-∞, +∞]`) or `WithBot ℝ` (`[-∞, +∞)`), converting multiplication into addition and `max` into `min` or `max`, packaged as order isomorphisms `ProbabilityTheory.nnrealMaslovOrderIso` and `ProbabilityTheory.nnrealLogOrderIso`.
2. **Two-sided complete-lattice Maslov duality** (`ProbabilityTheory.ennrealMaslovCost`, `ProbabilityTheory.erealMaslovExp`, `ProbabilityTheory.ennrealMaslovOrderIso`): complete-lattice anti-isomorphism `ℝ≥0∞ ≃o ERealᵒᵈ` (`[0, +∞] ↔ [-∞, +∞]`) mapping arbitrary suprema to arbitrary infima (`ProbabilityTheory.ennrealMaslovCost_sSup`).
3. **Max-times, min-tropical, and max-tropical semifield equivalences** (`ProbabilityTheory.nnrealMulEquivMinTropical`, `ProbabilityTheory.nnrealMulEquivMaxTropical`, `ProbabilityTheory.negRingEquivMinTropical_nnrealToMaxTropical`): multiplicative/semifield isomorphisms intertwining `(ℝ≥0, max, *, ⁻¹)` with `MinTropical (WithTop ℝ)` and `MaxTropical (WithBot ℝ)` compatibly with `MaxTropical.negRingEquivMinTropical`.

**Main declarations**

- `ProbabilityTheory.maslovCostVal`, `ProbabilityTheory.maslovExpVal`, `ProbabilityTheory.nnrealMaslovOrderIso`: Maslov negative-logarithm transform and order anti-isomorphism `ℝ≥0 ≃o (WithTop ℝ)ᵒᵈ`.
- `ProbabilityTheory.maslovLogVal`, `ProbabilityTheory.maslovLogExpVal`, `ProbabilityTheory.nnrealLogOrderIso`: extended positive-logarithm transform and order isomorphism `ℝ≥0 ≃o WithBot ℝ`.
- `ProbabilityTheory.ennrealMaslovCost`, `ProbabilityTheory.erealMaslovExp`, `ProbabilityTheory.ennrealMaslovOrderIso`, `ProbabilityTheory.ennrealMaslovCost_sSup`: two-sided complete-lattice anti-isomorphism `ℝ≥0∞ ≃o ERealᵒᵈ`.
- `ProbabilityTheory.nnrealMulEquivMinTropical`, `ProbabilityTheory.nnrealMulEquivMaxTropical`, `ProbabilityTheory.negRingEquivMinTropical_nnrealToMaxTropical`: tropical semifield equivalences.

**Literature-linked results**

- *theorem, exact match* — Proves order-reversing bijection and semiring-homomorphism identities sending products and suprema to Maslov sums and infima. (61 declarations; Litvinov, Maslov & Shpiz 2001; Cohen, Gaubert & Quadrat 2003)

**Sources**: [Maslov & Samborskiĭ 1992](https://doi.org/10.1090/advsov/013), *Idempotent Analysis*; [Puhalskii 2001](https://doi.org/10.1201/9781420035803), *Large Deviations and Idempotent Probability*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Litvinov, Maslov & Shpiz 2001](https://doi.org/10.1023/a:1010266012029), *Idempotent Functional Analysis: An Algebraic Approach*; [Cohen, Gaubert & Quadrat 2003](https://doi.org/10.1016/j.laa.2003.08.010), *Duality and separation theorems in idempotent semimodules*


