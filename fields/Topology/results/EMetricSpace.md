# E Metric Space

Area `PaperLib.Topology.EMetricSpace` of DeepMind's PaperLib: 8 modules, 464 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Colimit` | 79 | Colimits, Coproducts, Quotients, and Wedges of Extended Pseudometric Spaces |
| `DiazMargolis` | 58 | Diaz–Margolis Fixed-Point Alternative |
| `ExtendedPseudometricCat` | 88 | Categories of Extended Pseudometric Spaces, Quotients, and Cocompleteness |
| `LipschitzDerivative` | 28 | Big and Local Lipschitz Derivatives on Extended Pseudometric Spaces |
| `RectifiableCurve` | 62 | Curve Variation, Discrete Chain Length, and Rectifiability |
| `ScaleUpperConstant` | 61 | Scale-Localized Upper Lipschitz Constants and Borel Complexity of Infinity Sets |
| `ScalingContraction` | 41 | Cădariu–Radu Scaling Contractions and Generalized Hyers–Ulam Stability |
| `WeightedFunctionSpace` | 47 | Weighted Extended Metric Function Spaces |

### Colimits, Coproducts, Quotients, and Wedges of Extended Pseudometric Spaces

`PaperLib.Topology.EMetricSpace.Colimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/Colimit.lean) · 79 public theorems · 43 definitions · 1,400 lines

Flags: 3 formalization caveats

This module develops categorical colimits and amalgamation constructions for extended pseudometric spaces (`PseudoEMetricSpace`) and non-expanding (`1`-Lipschitz) maps (`EMetric.NonExpansiveMap`), giving the bundled category `EMetric.PseudoEMetricCat`.

**Main declarations**

- `EMetric.NonExpansiveMap`: bundled `1`-Lipschitz maps between extended pseudometric spaces, with `FunLike`, `ContinuousMapClass`, identity, composition, and `ofEDistLe`.
- `EMetric.PseudoEMetricCat`: the category of extended pseudometric spaces and non-expanding maps, with a faithful forgetful functor to `Type u`.
- `EMetric.sigmaEDist`, `EMetric.sigmaPseudoEMetricSpace`, `EMetric.sigmaEMetricSpace`: disjoint union extended (pseudo)metric assigning `⊤` between distinct summands.
- `EMetric.IsQuotientChain`, `EMetric.quotientEDist`, `EMetric.quotientPseudoEMetricSpace`: path-sum quotient extended pseudometric and its universal property.
- `EMetric.PseudoEMetricCat.hasColimits`, `EMetric.PseudoEMetricCat.forget_preservesColimits`: cocompleteness of `EMetric.PseudoEMetricCat` and preservation of colimits by the forgetful functor.
- `EMetric.pathInfEDist`, `EMetric.wedgeEDist`, `EMetric.indexedWedgeEDist`: vertex-path infimum, binary wedge `(X, d) ∨ (X, d')`, and indexed wedge `⋁ i, (X, d i)` on a shared carrier.
- `EMetric.exists_nodup_pathCost_eq_pathInfEDist`, `EMetric.exists_nodup_wedge_eq`: cycle-free shortest-path attainment on finite carriers, plus a concrete `Fin 3` wedge witness.

**Literature-linked results**

- *theorem, close match* — Bundled 1-Lipschitz maps and the category PseudoEMetricCat of extended pseudometric spaces, infinite-distance disjoint-union coproducts, finite-chain quotient and wedge extended pseudometrics, discrete/indiscrete adjunctions, and small colimits. (79 declarations; Lawvere 1973)

**Sources**: [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Ambrosio & Tilli 2004](https://doi.org/10.1093/oso/9780198529385.001.0001), *Topics on Analysis in Metric Spaces*; [Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Diaz–Margolis Fixed-Point Alternative

`PaperLib.Topology.EMetricSpace.DiazMargolis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/DiazMargolis.lean) · 58 public theorems · 6 definitions · 598 lines

This module formalizes the Diaz–Margolis fixed-point alternative (1968) for contractions on complete extended metric spaces via `ContractingWith` and `TauCeti`'s metric and completeness instances on clopen components `Metric.eball x ∞`: one finite step propagates to all later steps, `edist x (J x) ≠ ⊤` makes `Metric.eball x ∞` forward-invariant, and in a complete space either all steps equal `⊤` or all steps from some `n₀ > 0` onward are finite and `J^[n] x` converges to the unique fixed point in `Metric.eball (J^[n₀] x) ∞`, with geometric tail and residual bounds, plus two-component witnesses `TwoSheetedReal`, `twoSheetedFlip`, and `twoSheetedDelayed`.

**Main declarations**

- `LipschitzWith.edist_iterate_succ_le_pow_sub`, `LipschitzWith.edist_iterate_succ_lt_top_of_lt_top`, `LipschitzWith.mapsTo_eball_top`, `ContractingWith.restrict_eball_top`, `ContractingWith.existsUnique_fixedPoint_eball_top`: step-finiteness propagation, forward invariance, and component contraction fixed point.
- `ContractingWith.diazMargolisIndex`, `ContractingWith.diazMargolisFixedPoint`, `ContractingWith.edist_iterate_diazMargolisFixedPoint_le`, `ContractingWith.diaz_margolis_alternative`, `ContractingWith.diaz_margolis_alternative_xor`: threshold index, component fixed point, tail geometric bound, and Diaz–Margolis dichotomy.
- `ContractingWith.toReal_edist_efixedPoint_le_div_of_edist_le`, `ContractingWith.dist_eball_top_le_div_of_edist_le`, `ContractingWith.exists_fixedPoint_of_edist_le`, `ContractingWith.existsUnique_fixedPoint_mem_eball_top`: initial-step (`n₀ = 0`) a priori bounds.
- `TwoSheetedReal`, `twoSheetedFlip`, `twoSheetedDelayed`, `twoSheetedHalve`: complete two-component extended metric space and contractions realizing the all-infinite branch, delayed finite-step convergence, and componentwise fixed-point multiplicity.

**Literature-linked results**

- *theorem, exact match* — The Diaz–Margolis fixed-point theorem of the alternative (1968) for contractions on complete extended metric spaces: dichotomy between identically infinite consecutive step distances and eventual finiteness with geometric convergence to a unique fixed point in the clopen finite-distance component. (58 declarations; Diaz & Margolis 1968; Banach 1922)

**Sources**: [Diaz & Margolis 1968](https://doi.org/10.1090/s0002-9904-1968-11933-0), *A fixed point theorem of the alternative, for contractions on a generalized complete metric space*; [Banach 1922](https://doi.org/10.4064/fm-3-1-133-181), *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*


### Categories of Extended Pseudometric Spaces, Quotients, and Cocompleteness

`PaperLib.Topology.EMetricSpace.ExtendedPseudometricCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/ExtendedPseudometricCat.lean) · 88 public theorems · 58 definitions · 1,349 lines

Flags: 1 formalization caveat

Develops non-expansive maps (`Metric.NonExpansiveMap`), the concrete categories of extended pseudometric spaces (`CategoryTheory.PseudoEMetricCat`), extended metric spaces (`CategoryTheory.EMetricCat`), ordinary metric spaces (`CategoryTheory.MetricCat`), and finite extended pseudometric spaces (`CategoryTheory.FinPseudoEMetricCat`), together with disjoint-union extended pseudometric coproducts (`Metric.SigmaPseudoEMetric`), $\sim$-path quotient extended pseudometrics (`Metric.IsSimPath`, `Metric.quotientEdist`, `Metric.QuotPseudoEMetric`), coequalizers, and small cocompleteness (`HasColimits PseudoEMetricCat.{u}` and `HasColimitsOfSize.{0, 0} PseudoEMetricCat.{u}`). We also prove that `MetricCat` lacks binary coproducts of nonempty spaces (`CategoryTheory.MetricCat.not_hasColimit_pair`), that `FinPseudoEMetricCat` is finitely cocomplete (`CategoryTheory.FinPseudoEMetricCat.instHasFiniteColimits`) yet lacks countable coproducts (`CategoryTheory.FinPseudoEMetricCat.not_hasColimit_countable_punit`), and exhibit a 4-point shortcut witness where naive infimum quotient distances violate the triangle inequality while `Metric.quotientEdist` satisfies it (`Metric.naiveQuotient_breaks_triangle`, `Metric.quotientEdist_shortcut_witness`).

**Main declarations**

- `Metric.NonExpansiveMap`: bundled $1$-Lipschitz maps between extended pseudometric spaces.
- `Metric.SigmaPseudoEMetric`, `Metric.sigmaPseudoEMetricSpace`: disjoint-union extended pseudometric assigning distance `⊤` across distinct summands.
- `Metric.IsSimPath`, `Metric.simPathLength`, `Metric.quotientEdist`, `Metric.QuotPseudoEMetric`: $\sim$-paths, path lengths, quotient extended pseudometric, universal property, ball enlargement, and induced maps into quotients.
- `CategoryTheory.PseudoEMetricCat`, `CategoryTheory.EMetricCat`, `CategoryTheory.MetricCat`, `CategoryTheory.finitePseudoEMetricProp`, `CategoryTheory.FinPseudoEMetricCat`: concrete categories, forgetful functors, full/faithful embeddings, and finite full subcategory.
- `CategoryTheory.MetricCat.not_hasColimit_pair`: binary coproducts of nonempty metric spaces fail to exist in `MetricCat`.
- `CategoryTheory.PseudoEMetricCat.instHasCoproducts`, `CategoryTheory.PseudoEMetricCat.instHasCoequalizers`, `CategoryTheory.PseudoEMetricCat.instHasColimits`, `CategoryTheory.PseudoEMetricCat.instHasColimitsOfSizeZero`: arbitrary coproducts, coequalizers, and small cocompleteness of `PseudoEMetricCat`.
- `CategoryTheory.FinPseudoEMetricCat.instHasFiniteColimits`, `CategoryTheory.FinPseudoEMetricCat.not_hasColimit_countable_punit`: finite cocompleteness and countable coproduct counterexample in `FinPseudoEMetricCat`.
- `Metric.naiveQuotient_breaks_triangle`, `Metric.quotientEdist_shortcut_witness`: non-vacuous shortcut equivalence-class witness on `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Concrete categories PseudoEMetricCat, EMetricCat, MetricCat, and FinPseudoEMetricCat with 1-Lipschitz morphisms, disjoint-union coproducts, ~-path quotient extended pseudometrics, coequalizers, small cocompleteness, and failure of coproducts in MetricCat. (88 declarations; Lawvere 1973)

**Sources**: [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Ambrosio & Tilli 2004](https://doi.org/10.1093/oso/9780198529385.001.0001), *Topics on Analysis in Metric Spaces*; [Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Big and Local Lipschitz Derivatives on Extended Pseudometric Spaces

`PaperLib.Topology.EMetricSpace.LipschitzDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/LipschitzDerivative.lean) · 28 public theorems · 1 definitions · 676 lines

Flags: 1 formalization caveat

This module extends `TauCeti.Topology.EMetricSpace.LocalLipschitzConstant` with ball-supremum and finiteness characterizations of the big Lipschitz derivative `TauCeti.localLipschitzConstant` ($\mathrm{Lip}\, f(x)$), the $G_\delta$ theorem for its infinite locus on continuous maps, and the theory of the local Lipschitz derivative `TauCeti.localLipschitzDeriv` ($\mathbb{L}\mathrm{ip}\, f(x)$) on extended pseudometric spaces.

**Main declarations**

- `TauCeti.localLipschitzConstant_eq_limsup_eball`, `TauCeti.localLipschitzConstant_eq_limsup_ball`: ball-supremum $\limsup_{r \to 0^+}$ formulas for `TauCeti.localLipschitzConstant`.
- `Continuous.isGδ_setOf_localLipschitzConstant_eq_top`: for a continuous map between extended pseudometric spaces, $\{x \mid \mathrm{Lip}\, f(x) = \infty\}$ is a $G_\delta$ set.
- `TauCeti.localLipschitzConstant_congr`, `TauCeti.localLipschitzConstant_le_of_eventually_dist_le`, `TauCeti.localLipschitzConstant_eq_top_iff`, `TauCeti.localLipschitzConstant_lt_top_iff_exists_eventually_dist_le`, `TauCeti.localLipschitzConstant_neg`: local congruence, real-distance bounds, finiteness and infinity characterizations, and negation invariance for `TauCeti.localLipschitzConstant`.
- `TauCeti.localLipschitzDeriv`, `TauCeti.localLipschitzDeriv_def`, `TauCeti.localLipschitzDeriv_eq_limsup_prod`, `TauCeti.localLipschitzDeriv_eq_iInf_ball`: the local Lipschitz derivative $\mathbb{L}\mathrm{ip}\, f(x)$, its punctured-product upper limit characterization, and its real-ball infimum formula.
- `TauCeti.localLipschitzConstant_le_localLipschitzDeriv`, `TauCeti.upperSemicontinuous_localLipschitzDeriv`, `TauCeti.isClosed_setOf_localLipschitzDeriv_eq_top`: comparison with the big Lipschitz derivative, upper semicontinuity, and closedness of $\{x \mid \mathbb{L}\mathrm{ip}\, f(x) = \infty\}$.
- `LipschitzOnWith.localLipschitzDeriv_le`, `LipschitzWith.localLipschitzDeriv_le`, `TauCeti.localLipschitzDeriv_const`, `TauCeti.localLipschitzDeriv_congr`, `TauCeti.localLipschitzDeriv_lt_top_iff_exists_lipschitzOnWith`, `TauCeti.locallyLipschitz_iff_forall_localLipschitzDeriv_lt_top`, `TauCeti.localLipschitzDeriv_add_le`, `TauCeti.localLipschitzDeriv_neg`, `TauCeti.localLipschitzDeriv_const_smul`: Lipschitz bounds, local congruence, equivalence with `LocallyLipschitz`, and seminormed-group calculus for `TauCeti.localLipschitzDeriv`.
- `TauCeti.localLipschitzConstant_id_real`, `TauCeti.localLipschitzDeriv_id_real`, `TauCeti.localLipschitzConstant_sqrt_abs_zero`, `TauCeti.localLipschitzDeriv_sqrt_abs_zero`, `TauCeti.localLipschitzDeriv_sqrt_abs_one_lt_top`: nontrivial real-line witnesses.

**Literature-linked results**

- *theorem, close match* — Asymptotic ball-supremum formulas and Gδ infinite-locus theorem for the big Lipschitz derivative Lip f(x), together with upper semicontinuity, sublinearity, and local Lipschitz characterization of the local Lipschitz derivative Lip f(x) on extended pseudometric spaces. (28 declarations; Cheeger 1999; Keith 2004)

**Sources**: [Cheeger 1999](https://doi.org/10.1007/s000390050094), *Differentiability of Lipschitz Functions on Metric Measure Spaces*; [Keith 2004](https://doi.org/10.1016/s0001-8708(03)00089-6), *A differentiable structure for metric measure spaces*; [Ambrosio, Gigli & Savaré 2005](https://doi.org/10.1007/978-3-7643-8722-8), *Gradient Flows: In Metric Spaces and in the Space of Probability Measures*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Curve Variation, Discrete Chain Length, and Rectifiability

`PaperLib.Topology.EMetricSpace.RectifiableCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/RectifiableCurve.lean) · 62 public theorems · 8 definitions · 682 lines

This module formalizes extended and real discrete chain lengths and endpoint diameters along finite parameter chains, total curve length (`curveLength`) as global variation `eVariationOn · Set.univ`, and rectifiable curves (`IsRectifiableCurve`) in extended pseudometric and pseudometric spaces.

**Main declarations**

- `ediscreteChainLength`, `ediscreteChainDiam`: extended discrete chain length and endpoint extended diameter of $\gamma : I \to X$ along $t : \mathrm{Fin}\,(m + 1) \to I$.
- `discreteChainLength`, `discreteChainDiam`: real-valued discrete chain length and endpoint diameter on pseudometric spaces, bridged via `ediscreteChainLength_eq_ofReal` and `ediscreteChainDiam_eq_ofReal`.
- `curveLength`, `IsRectifiableCurve`, `isRectifiableCurve_iff_boundedVariationOn`, `curveLength_domRestrict`, `isRectifiableCurve_domRestrict_iff_boundedVariationOn`: total curve variation on `Set.univ`, rectifiability predicate `curveLength γ < ⊤`, and subset restriction.
- `curveLength_eq_iSup_monotone`, `curveLength_eq_iSup_strictMono`: unconditional finite-chain supremum characterizations over monotone and strictly monotone chains.
- `LipschitzWith.curveLength_comp_le`, `LipschitzWith.isRectifiableCurve_comp`, `Isometry.curveLength_comp`, `Isometry.isRectifiableCurve_comp_iff`: Lipschitz and isometric functoriality.
- `curveLength_le_liminf_of_eventually_le`, `isRectifiableCurve_of_tendsto_of_eventually_curveLength_le`: filter lower semicontinuity of total curve length and rectifiability of pointwise limits.
- `curveLength_add_le`, `curveLength_neg`, `curveLength_sub_le`, `IsRectifiableCurve.add`, `IsRectifiableCurve.neg`, `IsRectifiableCurve.sub`: seminormed additive group calculus.
- `curveLength_Icc_eq_hausdorffMeasure`, `isRectifiableCurve_Icc_iff_hausdorffMeasure_range_lt_top`, `curveLength_restrict_Icc_eq_hausdorffMeasure`, `isRectifiableCurve_restrict_Icc_iff_hausdorffMeasure_lt_top`: coincidence of compact-interval curve length with one-dimensional Hausdorff trace measure $\mathcal{H}^1(\gamma([a, b]))$.
- `ediscreteChainDiam_le_ediscreteChainLength`, `ediscreteChainLength_le_curveLength`, `discreteChainDiam_le_discreteChainLength`, `ofReal_discreteChainLength_le_curveLength`, `curveLength_le_of_ediscreteChainLength_le`, `isRectifiableCurve_of_ediscreteChainLength_le`, `curveLength_le_of_discreteChainLength_le`, `isRectifiableCurve_of_discreteChainLength_le`, `not_isRectifiableCurve_of_forall_exists_monotone_discreteChainLength_gt`, `exists_strictMono_discreteChainLength_gt_of_not_isRectifiableCurve`: polygon triangle inequalities, discrete-to-continuous rectifiability bounds, and unrectifiability criteria.
- `curveLength_unitInterval_val`, `isRectifiableCurve_unitInterval_val`, `discreteChainLength_id_eq_discreteChainDiam`, `curveLength_id_real_eq_top`, `not_isRectifiableCurve_id_real`, `harmonicSpikeCurve`, `isBounded_range_harmonicSpikeCurve`, `not_isRectifiableCurve_harmonicSpikeCurve`, `exists_strictMono_discreteChainLength_harmonicSpikeCurve_gt`: explicit rectifiable, unbounded unrectifiable, and bounded-range unrectifiable witnesses and chord-arc independence.

**Literature-linked results**

- *theorem, broader than source* — Discrete polygonal chain lengths, total curve length via global extended variation, rectifiable curves in extended pseudometric spaces, Lipschitz/isometric functoriality, lower semicontinuity, and agreement with 1-dimensional Hausdorff measure on injective compact-interval curves. (62 declarations; Cheeger 1999)

**Sources**: [Cheeger 1999](https://doi.org/10.1007/s000390050094), *Differentiability of Lipschitz Functions on Metric Measure Spaces*; [Ambrosio & Tilli 2004](https://doi.org/10.1093/oso/9780198529385.001.0001), *Topics on Analysis in Metric Spaces*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Scale-Localized Upper Lipschitz Constants and Borel Complexity of Infinity Sets

`PaperLib.Topology.EMetricSpace.ScaleUpperConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/ScaleUpperConstant.lean) · 61 public theorems · 7 definitions · 878 lines

Flags: 2 formalization caveats

This module develops under standard Lean axioms the scale-localized upper Lipschitz constant $\mathrm{Lip}^r f(x)$, extended-real global and subset-restricted Lipschitz seminorms $\|f\|_{\mathrm{lip}}$ and $\|f|_s\|_{\mathrm{lip}}$, the little Lipschitz derivative $\mathrm{lip}\, f(x)$, and the topological and finite Borel hierarchy classifications of the pointwise Lipschitz infinity sets.

**Main declarations**

- `PaperLib.Metric.lipAtScale`, `PaperLib.Metric.lipAtScale_def`, `PaperLib.Metric.lipAtScale_of_nonpos`, `PaperLib.Metric.le_lipAtScale_of_mem_ball`, `PaperLib.Metric.lipAtScale_le_iff`, `PaperLib.Metric.lipAtScale_const`, `PaperLib.Metric.lipAtScale_subtype_eq`, `PaperLib.Metric.lipAtScale_congr`, `PaperLib.Metric.lipAtScale_le_of_lipschitzOnWith`, `PaperLib.Metric.lipAtScale_le_of_lipschitzWith`, `PaperLib.Metric.lipschitzWith_comp_lipAtScale_le`: scale-$r$ upper Lipschitz constant on pseudometric domains with extended pseudometric codomains, together with real-distance specializations (`PaperLib.Metric.lipAtScale_eq_biSup_ofReal`, `PaperLib.Metric.lipAtScale_real_eq`, `PaperLib.Metric.ofReal_div_le_lipAtScale_of_mem_ball`, `PaperLib.Metric.ofReal_le_lipAtScale_of_mem_ball`, `PaperLib.Metric.lipAtScale_le_iff_ofReal`) and seminormed group calculus (`PaperLib.Metric.lipAtScale_neg`, `PaperLib.Metric.lipAtScale_add_le`, `PaperLib.Metric.lipAtScale_const_smul`).
- `PaperLib.Metric.lipNorm`, `PaperLib.Metric.lipNorm_def`, `PaperLib.Metric.lipNormOn`, `PaperLib.Metric.lipNormOn_def`, `PaperLib.Metric.lipNormOn_eq_biSup`, `PaperLib.Metric.lipNormOn_mono`, `PaperLib.Metric.lipNorm_const`, `PaperLib.Metric.lipNormOn_const`, `PaperLib.Metric.lipNormOn_le_of_lipschitzOnWith`, `PaperLib.Metric.lipNorm_le_of_lipschitzWith`, `PaperLib.Metric.localLipschitzDeriv_eq_iInf_lipNormOn`, `PaperLib.Metric.localLipschitzDeriv_eq_iInf_lipNorm_domRestrict`: extended-real Lipschitz seminorms and ball-restriction infimum representations of `TauCeti.localLipschitzDeriv`.
- `PaperLib.Metric.littleLipDeriv`, `PaperLib.Metric.littleLipDeriv_def`, `PaperLib.Metric.limsup_lipAtScale_eq_localLipschitzConstant`, `PaperLib.Metric.littleLipDeriv_le_localLipschitzConstant`, `PaperLib.Metric.littleLipDeriv_le_localLipschitzDeriv`, `PaperLib.Metric.littleLipDeriv_le_of_lipschitzOnWith`, `PaperLib.Metric.littleLipDeriv_le_of_lipschitzWith`, `PaperLib.Metric.littleLipDeriv_const`, `PaperLib.Metric.littleLipDeriv_congr`, `PaperLib.Metric.littleLipDeriv_subtype_eq_of_isOpen`, `PaperLib.Metric.littleLipDeriv_eq_zero_of_notMem_derivedSet`, `PaperLib.Metric.localLipschitzConstant_eq_zero_of_notMem_derivedSet`, `PaperLib.Metric.localLipschitzDeriv_eq_zero_of_notMem_derivedSet`, `PaperLib.Metric.littleLipDeriv_eq_top_of_forall_Ioo`, `PaperLib.Metric.localLipschitzConstant_eq_top_of_tendsto`, `PaperLib.Metric.lipAtScale_id_real`, `PaperLib.Metric.littleLipDeriv_id_real`: little Lipschitz derivative, comparison with the big and local Lipschitz derivatives, isolated-point vanishing, divergence criteria, and real-line witnesses.
- `PaperLib.Metric.isClosed_setOf_forall_Ioo_le_lipAtScale`, `PaperLib.Metric.bigLipInfSet`, `PaperLib.Metric.littleLipInfSet`, `PaperLib.Metric.localLipInfSet`, `PaperLib.Metric.littleLipInfSet_subset_bigLipInfSet`, `PaperLib.Metric.bigLipInfSet_subset_localLipInfSet`, `PaperLib.Metric.littleLipInfSet_subset_localLipInfSet`, `PaperLib.Metric.localLipInfSet_subset_derivedSet`, `PaperLib.Metric.bigLipInfSet_subset_derivedSet`, `PaperLib.Metric.littleLipInfSet_subset_derivedSet`, `PaperLib.Metric.isClosed_localLipInfSet`, `PaperLib.Metric.isGδ_bigLipInfSet`, `PaperLib.Metric.isBoldfacePi0_three_littleLipInfSet`, `PaperLib.Metric.isClosed_localLipInfSet_and_isGδ_and_isFσδ`: closedness of small-scale lower-bound loci for continuous maps and the closed, $G_\delta$, and $\boldsymbol{\Pi}^0_3$ ($F_{\sigma\delta}$) classifications of the local, big, and little Lipschitz infinity sets.

**Literature-linked results**

- *theorem, close match* — Scale-r supremum slope lipAtScale, global and subset-restricted extended Lipschitz seminorms, little Lipschitz derivative limsup_{r→0⁺} lipAtScale, and big/little/local Lipschitz infinity loci. (7 declarations; Cheeger 1999; Heinonen 2001)
- *theorem, close match* — Inclusion hierarchy lip∞(f) ⊆ Lip∞(f) ⊆ Lip∞_loc(f) ⊆ X' and Borel complexity showing Lip∞_loc(f) is closed, Lip∞(f) is Gδ, and lip∞(f) is Fσδ (boldface Π⁰₃). (9 declarations; Cheeger 1999; Heinonen 2001; Kechris 1995)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Cheeger 1999](https://doi.org/10.1007/s000390050094), *Differentiability of Lipschitz Functions on Metric Measure Spaces*


### Cădariu–Radu Scaling Contractions and Generalized Hyers–Ulam Stability

`PaperLib.Topology.EMetricSpace.ScalingContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/ScalingContraction.lean) · 41 public theorems · 4 definitions · 745 lines

Flags: 1 formalization caveat

This module develops `(scalingMap σ μ g) x = μ⁻¹ • g (σ x)` on `WeightedFunctionSpace w X`, its Lipschitz/contraction properties under `w (σ x) ≤ L * ‖μ‖ * w x`, the Cădariu–Radu scaling fixed-point theorem (`L < 1`, including `L = 0` via component restriction) with real-gauge and additive Hyers–Ulam–Rassias stability consequences, and Diaz–Margolis branch witnesses on `ℝ`.

**Main declarations**

- `WeightedFunctionSpace.scalingMap`, `WeightedFunctionSpace.iterate_scalingMap_apply`, `WeightedFunctionSpace.isFixedPt_scalingMap_iff`: scaling operator, iterates, and fixed points.
- `WeightedFunctionSpace.lipschitzWith_scalingMap`, `WeightedFunctionSpace.contractingWith_scalingMap`, `WeightedFunctionSpace.contractingWith_restrict_scalingMap`, `WeightedFunctionSpace.not_lipschitzWith_zero_scalingMap_const_zero`: contractions and sharpness.
- `WeightedFunctionSpace.scalingFixedPoint`, `WeightedFunctionSpace.exists_scaling_fixedPoint_of_norm_sub_le`, `WeightedFunctionSpace.exists_scaling_fixedPoint_of_norm_sub_le_real`: Cădariu–Radu theorems.
- `WeightedFunctionSpace.additiveStabilityHom`, `WeightedFunctionSpace.exists_addMonoidHom_of_norm_add_sub_le`, `WeightedFunctionSpace.existsUnique_addMonoidHom_of_norm_add_sub_le`, `WeightedFunctionSpace.exists_addMonoidHom_hyers`, `WeightedFunctionSpace.exists_addMonoidHom_rassias`: additive Hyers–Ulam–Rassias stability and classical Hyers and Rassias specializations.
- `WeightedFunctionSpace.delayedScalingMap`, `WeightedFunctionSpace.tendsto_iterate_delayedScalingMap_sq`, `WeightedFunctionSpace.scalingFixedPoint_sq_add_id`: Diaz–Margolis branch witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Generalized Hyers–Ulam–Rassias–Găvruta stability of approximately additive mappings into Banach spaces derived via fixed points of the Cădariu–Radu scaling contraction. (9 declarations; Hyers 1941; Rassias 1978; Găvruta 1994; Cădariu & Radu 2003)
- *theorem, exact match* — Cădariu–Radu scaling operators (scalingMap σ μ g)(x) = μ⁻¹ • g(σ x) on weighted function spaces, contraction properties under gauge decay w(σ x) ≤ L ‖μ‖ w(x), and unique scaling fixed points via the Diaz–Margolis alternative. (32 declarations; Cădariu & Radu 2003; Diaz & Margolis 1968)

**Sources**: [Hyers 1941](https://doi.org/10.1073/pnas.27.4.222), *On the Stability of the Linear Functional Equation*; [Rassias 1978](https://doi.org/10.1090/s0002-9939-1978-0507327-1), *On the Stability of the Linear Mapping in Banach Spaces*; [Găvruta 1994](https://doi.org/10.1006/jmaa.1994.1211), *A Generalization of the Hyers-Ulam-Rassias Stability of Approximately Additive Mappings*; [Cădariu & Radu 2003](https://openalex.org/W2310294710), *Fixed points and the stability of Jensen's functional equation*; [Diaz & Margolis 1968](https://doi.org/10.1090/s0002-9904-1968-11933-0), *A fixed point theorem of the alternative, for contractions on a generalized complete metric space*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*


### Weighted Extended Metric Function Spaces

`PaperLib.Topology.EMetricSpace.WeightedFunctionSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/EMetricSpace/WeightedFunctionSpace.lean) · 47 public theorems · 4 definitions · 628 lines

Given a domain `V`, a nonnegative weight function `w : V → ℝ≥0`, and a target space `X`, this module defines the Cădariu–Radu weighted function space `WeightedFunctionSpace w X` of mappings `V → X` equipped with pointwise algebraic operations and the extended distance `edist g h = inf {C : ℝ≥0 | ∀ x, dist (g x) (h x) ≤ C * w x}` in `ℝ≥0∞`.

**Main declarations**

- `WeightedFunctionSpace`, `WeightedFunctionSpace.ofFun`, `WeightedFunctionSpace.map`: carrier of functions `V → X` associated with a weight `w : V → ℝ≥0`, constructor, pointwise algebraic instances (`Zero`, `Add`, `Neg`, `Sub`, `SMul`, `AddCommMonoid`, `AddCommGroup`, `Module`), and postcomposition functoriality.
- `WeightedFunctionSpace.instEDist`, `WeightedFunctionSpace.edist_le_coe_iff`, `WeightedFunctionSpace.edist_lt_top_iff`, `WeightedFunctionSpace.edist_eq_top_iff`: weighted extended distance and its upper-bound, finiteness, and infinite-distance characterizations.
- `WeightedFunctionSpace.edist_le_coe_iff_norm`, `WeightedFunctionSpace.edist_lt_top_iff_norm`, `WeightedFunctionSpace.edist_add_left`, `WeightedFunctionSpace.edist_add_right`, `WeightedFunctionSpace.edist_neg_neg`, `WeightedFunctionSpace.edist_sub_eq_edist_zero`, `WeightedFunctionSpace.edist_smul`: norm characterizations, translation invariance, negation invariance, and scalar homogeneity of `edist`.
- `WeightedFunctionSpace.instPseudoEMetricSpace`, `WeightedFunctionSpace.instEMetricSpace`, `WeightedFunctionSpace.instCompleteSpace`, `WeightedFunctionSpace.uniformContinuous_eval`, `WeightedFunctionSpace.continuous_eval`, `WeightedFunctionSpace.tendsto_apply`, `WeightedFunctionSpace.lipschitzWith_eval`, `WeightedFunctionSpace.dist_apply_eq_zero_of_edist_lt_top`, `WeightedFunctionSpace.apply_eq_of_edist_lt_top`, `WeightedFunctionSpace.lipschitzWith_map`, `WeightedFunctionSpace.isometry_map`, `WeightedFunctionSpace.isClopen_edist_lt_top`, `WeightedFunctionSpace.isClosed_edist_lt_top`, `WeightedFunctionSpace.isComplete_edist_lt_top`: extended (pseudo)metric structure, pointwise continuity and zero-weight pinning, Lipschitz/isometric postcomposition, and clopenness and completeness of finite-distance components.
- `WeightedFunctionSpace.absWeight`, `WeightedFunctionSpace.edist_two_mul_id`, `WeightedFunctionSpace.edist_sq_id_eq_top`, `WeightedFunctionSpace.edist_sq_zero_eq_top`: absolute-value weight `w(x) = |x|` on `ℝ` and explicit finite and infinite distance witnesses.

**Literature-linked results**

- *theorem, exact match* — Luxemburg–Cădariu–Radu weighted function spaces V → X equipped with the extended gauge distance edist g h = inf {C | ∀ x, dist (g x) (h x) ≤ C w(x)}, pointwise operations, clopen completeness of finite-distance components, and translation invariance. (47 declarations; Luxemburg 1958; Cădariu & Radu 2003)

**Sources**: [Luxemburg 1958](https://doi.org/10.4153/cmb-1958-003-5), *On the Convergence of Successive Approximations in the Theory of Ordinary Differential Equations*; [Cădariu & Radu 2003](https://openalex.org/W2310294710), *Fixed points and the stability of Jensen's functional equation*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54002), *Elements of Mathematics. General Topology. Part 2*


