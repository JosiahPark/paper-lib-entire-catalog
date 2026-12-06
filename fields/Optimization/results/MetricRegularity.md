# Metric Regularity

Area `PaperLib.Optimization.MetricRegularity` of DeepMind's PaperLib: 8 modules, 407 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeExcess` | 70 | Set-Valued Inclusion Cores, Closed Enlargements, Excess, and $C$-Concavity |
| `ContingentVariation` | 30 | Frankowska's Contingent Variation of Set-Valued Maps |
| `HolderSubregularity` | 16 | Hölder Strong Metric Subregularity of Set-Valued Maps |
| `InclusionErrorBound` | 31 | Inclusion Error Bounds, Continuous Selections, and Linear Fan Regularity |
| `LinearOpenness` | 152 | Set-Valued Operations, Linear Openness, Metric Regularity, and Ioffe's Equivalence Theorem |
| `MetricCIncrease` | 31 | Metric $C$-Increase, Exact Surjection Bounds, and Lipschitz Perturbation Stability |
| `ScaledProduct` | 41 | Scaled Product Metric and Phelps--Ekeland Variational Principle on Complete Graphs |
| `Subtransversality` | 36 | Set Subtransversality, Polyhedral Hoffman Regularity, and Hausdorff Excess Calculus |

### Set-Valued Inclusion Cores, Closed Enlargements, Excess, and $C$-Concavity

`PaperLib.Optimization.MetricRegularity.ConeExcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/ConeExcess.lean) · 70 public theorems · 8 definitions · 831 lines

Flags: 1 formalization caveat

This module develops foundational operators, semicontinuity predicates, and cone-concavity tools for set-valued inclusion mappings $G(x) \subseteq C$:

1. **Upper preimage (core) of set-valued maps**: `SetValuedMap.core` ($G^{+1}(C)$), together with lattice and duality identities.
2. **Closed enlargements and one-sided Hausdorff excess**: `VariationalAnalysis.closedEnlargement`, cone subadditivity/homogeneity/absorption for `VariationalAnalysis.eExcess` (`eExcess_add_le_cone`, `eExcess_smul_cone`, `eExcess_add_cone_eq`), Minkowski excess subadditivity (`eExcess_add_le_add`), $C$-boundedness (`VariationalAnalysis.IsCBounded`), and Hausdorff $C$-upper semicontinuity (`VariationalAnalysis.IsHausdorffCUSCAt`, `VariationalAnalysis.IsHausdorffCUSC`).
3. **$C$-concavity and convexity of cores and excess**: `VariationalAnalysis.IsCConcaveOn`, `VariationalAnalysis.IsCConcave`, `VariationalAnalysis.IsCConcaveMap`, and convexity of solution-core slices, intersections, graphs, and excess epigraphs (`eExcess_convex_of_isCConcave`).
4. **Non-vacuity witnesses on $\mathbb{R}$**: concrete evaluations and positive/negative witnesses.

**Main declarations**

- `SetValuedMap.core`, `SetValuedMap.core_def`, `SetValuedMap.mem_core_iff`, `SetValuedMap.core_univ`, `SetValuedMap.core_empty`, `SetValuedMap.core_mono`, `SetValuedMap.core_anti`, `SetValuedMap.core_inter`, `SetValuedMap.core_compl`.
- `VariationalAnalysis.closedEnlargement`, `VariationalAnalysis.closedEnlargement_triangle`, `VariationalAnalysis.closedEnlargement_add_closedBall`.
- `VariationalAnalysis.eExcess_triangle`, `VariationalAnalysis.eExcess_add_le_cone`, `VariationalAnalysis.eExcess_smul_cone`, `VariationalAnalysis.eExcess_add_cone_eq`, `VariationalAnalysis.eExcess_add_le_add`.
- `VariationalAnalysis.IsCBounded`, `VariationalAnalysis.eExcess_lt_top_of_isCBounded`, `VariationalAnalysis.IsHausdorffCUSCAt`, `VariationalAnalysis.IsHausdorffCUSC`.
- `VariationalAnalysis.IsCConcaveOn`, `VariationalAnalysis.IsCConcave`, `VariationalAnalysis.IsCConcaveMap`, `VariationalAnalysis.IsCConcaveMap.isCConcave_add_cone`, `VariationalAnalysis.IsCConcave.image_family`, `VariationalAnalysis.IsCConcave.convex_core_slice`, `VariationalAnalysis.IsCConcaveOn.convex_core_inter`, `VariationalAnalysis.IsCConcave.convex_graph_core`, `VariationalAnalysis.eExcess_convex_of_isCConcave`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*


### Frankowska's Contingent Variation of Set-Valued Maps

`PaperLib.Optimization.MetricRegularity.ContingentVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/ContingentVariation.lean) · 30 public theorems · 2 definitions · 480 lines

This module develops Frankowska's contingent variation $F^{(1)}(x, y) := \limsup_{t \to 0^+} t^{-1}(F(\overline{B}(x, t)) - y)$ for set-valued maps $F : X \rightrightarrows Y$ from a pseudometric space $X$ to a real seminormed (or normed) vector space $Y$, defined via the Kuratowski limit superior of difference-quotient sets.

**Main declarations**

- `VariationalAnalysis.diffQuotientSet`, `VariationalAnalysis.diffQuotientSet_def`, `VariationalAnalysis.mem_diffQuotientSet_iff`, `VariationalAnalysis.diffQuotientSet_eq_smul_image`, `VariationalAnalysis.diffQuotientSet_mono`, `VariationalAnalysis.diffQuotientSet_restrictCodomain_subset`, `VariationalAnalysis.diffQuotientSet_empty_of_neg`, `VariationalAnalysis.zero_mem_diffQuotientSet_of_mem`: difference-quotient sets $t^{-1}(F(\overline{B}(x, t)) - y)$ and their basic properties.
- `VariationalAnalysis.contingentVariation`, `VariationalAnalysis.contingentVariation_def`, `VariationalAnalysis.mem_contingentVariation_iff`, `VariationalAnalysis.isClosed_contingentVariation`, `VariationalAnalysis.contingentVariation_mono`, `VariationalAnalysis.contingentVariation_restrictCodomain_subset`, `VariationalAnalysis.zero_mem_contingentVariation_of_mem_graph`, `VariationalAnalysis.contingentVariation_empty`, `VariationalAnalysis.contingentVariation_eq_of_eqOn_closedBall`, `VariationalAnalysis.contingentVariation_singleton_subset_closedBall_of_lipschitzWith`, `VariationalAnalysis.contingentVariation_idSingleton`, `VariationalAnalysis.contingentVariation_const_singleton`, `VariationalAnalysis.contingentVariation_const_singleton_of_ne`: Frankowska's contingent variation, closedness, monotonicity, domain locality, and evaluations.
- `VariationalAnalysis.mem_contingentVariation_iff_forall_pos`, `VariationalAnalysis.mem_contingentVariation_iff_seq_pos`, `VariationalAnalysis.mem_contingentVariation_iff_seq`, `VariationalAnalysis.mem_contingentVariation_iff_seq_tendsto`, `VariationalAnalysis.mem_contingentVariation_iff_seq_residual`: $(\varepsilon, \delta)$-neighborhood, positive-step sequential, strictly decreasing sequential ($t_n \downarrow 0$), vector-limit, and residual ($y + t_n v = w_n + t_n z_n$) characterizations.
- `VariationalAnalysis.contingentVariation_restrictCodomain_eq_of_isOpen`: invariance of `contingentVariation` under codomain restriction $F^V(x) = F(x) \cap V$ when $V$ is open and $y \in V$.
- `VariationalAnalysis.contingentVariation_idSingleton_real`, `VariationalAnalysis.one_mem_contingentVariation_idSingleton_real`, `VariationalAnalysis.two_notMem_contingentVariation_idSingleton_real`, `VariationalAnalysis.exists_mem_contingentVariation_real`, `VariationalAnalysis.exists_not_mem_contingentVariation_real`: concrete evaluation and positive/negative non-vacuity witnesses on `ℝ`.

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Frankowska 1990](https://doi.org/10.1016/s0294-1449(16)30300-6), *Some inverse mapping theorems*; [Cominetti 1990](https://doi.org/10.1007/bf01445166), *Metric regularity, tangent sets, and second-order optimality conditions*


### Hölder Strong Metric Subregularity of Set-Valued Maps

`PaperLib.Optimization.MetricRegularity.HolderSubregularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/HolderSubregularity.lean) · 16 public theorems · 3 definitions · 278 lines

This module defines Hölder strong metric subregularity (HSMs-R) and strong metric subregularity (SMs-R) of a set-valued map $\Phi : Y \rightrightarrows Z$ between pseudometric spaces at a reference graph point $(\hat{y}, \hat{z})$ with positive exponent $\theta > 0$ (Dontchev 1995; Dontchev--Rockafellar 2004; Cibulka--Dontchev--Kruger 2018): \[ \hat{z} \in \Phi(\hat{y}) \quad\text{and}\quad \exists\, a, b, \kappa > 0,\;\; \forall y \in Y,\; \forall z \in Z,\;\; z \in \Phi(y) \land d_Y(y, \hat{y}) \le a \land d_Z(z, \hat{z}) \le b \implies d_Y(y, \hat{y}) \le \kappa\, d_Z(z, \hat{z})^\theta. \]

**Main declarations**

- `VariationalAnalysis.IsHolderStronglyMetricallySubregularAtWith`: parameterized HSMs-R with explicit positive parameters `a`, `b`, `κ` and exponent `θ > 0`.
- `VariationalAnalysis.IsHolderStronglyMetricallySubregularAt`: existence of positive parameters `(a, b, κ)` for exponent `θ > 0`.
- `VariationalAnalysis.IsStronglyMetricallySubregularAtMetric`: the Lipschitz specialization `θ = 1` on arbitrary pseudometric spaces.
- `VariationalAnalysis.isHolderStronglyMetricallySubregularAt_mono_exponent`: monotonicity in the Hölder exponent (`0 < θ₁ ≤ θ₂` implies HSMs-R at `θ₂` gives HSMs-R at `θ₁`).
- `VariationalAnalysis.IsHolderStronglyMetricallySubregularAt.isolated_zero`: on a metric space `Y`, HSMs-R at `(yHat, zHat)` implies `yHat` is an isolated point of the fiber `{y | zHat ∈ Φ y}`.
- `VariationalAnalysis.IsHolderStronglyMetricallySubregularAt.of_sub_map`, `VariationalAnalysis.IsHolderStronglyMetricallySubregularAt.of_isometry_dom`, `VariationalAnalysis.IsHolderStronglyMetricallySubregularAt.of_isometry_cod`: permanence under graph shrinking and domain/codomain isometries.
- `VariationalAnalysis.isHolderStronglyMetricallySubregularAt_pow_real` and `VariationalAnalysis.not_isStronglyMetricallySubregularAtMetric_sq_real`: positive and sharpness witnesses on `ℝ` (`x ↦ {x ^ k}` is HSMs-R with exponent `1 / k` at `(0, 0)`, while `x ↦ {x ^ 2}` is not Lipschitz strongly metrically subregular at `(0, 0)`).

**Sources**: [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Mordukhovich 1993](https://doi.org/10.1090/s0002-9947-1993-1156300-4), *Complete Characterization of Openness, Metric Regularity, and Lipschitzian Properties of Multifunctions*


### Inclusion Error Bounds, Continuous Selections, and Linear Fan Regularity

`PaperLib.Optimization.MetricRegularity.InclusionErrorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/InclusionErrorBound.lean) · 31 public theorems · 2 definitions · 1,000 lines

This module establishes semicontinuity of the one-sided excess functional, global error bounds and Michael continuous selections for parametric convex set-valued inclusion problems $F(p, x) \subseteq C$, metric $C$-increase bounds for linear and parametric fans, and non-vacuity benchmarks on $\mathbb{R}$:

1. **Excess semicontinuity and core closedness**: `VariationalAnalysis.lowerSemicontinuousAt_eExcess`, `VariationalAnalysis.lowerSemicontinuous_eExcess`, `VariationalAnalysis.isClosed_core_of_lowerHemicontinuous`, and `VariationalAnalysis.IsHausdorffCUSCAt.upperSemicontinuousAt_eExcess`.
2. **Global error bounds and continuous selection**: `VariationalAnalysis.infEDist_core_le_eExcess_div`, `VariationalAnalysis.infDist_core_le_eExcess_div`, `VariationalAnalysis.nonempty_core_of_isCBounded`, `VariationalAnalysis.lowerHemicontinuous_core_of_parametric`, and `VariationalAnalysis.parametric_global_error_bound_and_continuous_selection`.
3. **Linear and parametric fans**: `VariationalAnalysis.fanMap`, `VariationalAnalysis.paramFanMap`, `VariationalAnalysis.hausdorffEDist_fanMap_le`, `VariationalAnalysis.exists_unit_closedBall_subset_biInter_preimage_of_nonempty_interior`, `VariationalAnalysis.exactCIncreaseBound_fanMap_ge`, and `VariationalAnalysis.problemCIncreaseInf_paramFanMap_ge`.

**Main declarations**

- `VariationalAnalysis.lowerSemicontinuousAt_eExcess`, `VariationalAnalysis.lowerSemicontinuous_eExcess`, `VariationalAnalysis.isClosed_core_of_lowerHemicontinuous`, `VariationalAnalysis.IsHausdorffCUSCAt.upperSemicontinuousAt_eExcess`.
- `VariationalAnalysis.infEDist_core_le_eExcess_div`, `VariationalAnalysis.infDist_core_le_eExcess_div`, `VariationalAnalysis.nonempty_core_of_isCBounded`, `VariationalAnalysis.lowerHemicontinuous_core_of_parametric`, `VariationalAnalysis.parametric_global_error_bound_and_continuous_selection`.
- `VariationalAnalysis.fanMap`, `VariationalAnalysis.paramFanMap`, `VariationalAnalysis.isCConcave_fanMap`, `VariationalAnalysis.convex_fanMap`, `VariationalAnalysis.isCompact_fanMap`, `VariationalAnalysis.hausdorffEDist_fanMap_le`, `VariationalAnalysis.isCBounded_fanMap`, `VariationalAnalysis.isCConcave_paramFanMap`, `VariationalAnalysis.isCConcave_paramFanMap_snd`, `VariationalAnalysis.lowerHemicontinuous_paramFanMap_snd`, `VariationalAnalysis.isCBounded_paramFanMap`, `VariationalAnalysis.isHausdorffCUSC_paramFanMap_fst`, `VariationalAnalysis.exists_unit_closedBall_subset_biInter_preimage_of_nonempty_interior`, `VariationalAnalysis.exactCIncreaseBound_fanMap_ge`, `VariationalAnalysis.problemCIncreaseInf_paramFanMap_ge`.

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Robinson 1976](https://doi.org/10.1287/moor.1.2.130), *Regularity and Stability for Convex Multivalued Functions*; [Klatte & Li 1999](https://doi.org/10.1007/s10107980002a), *Asymptotic constraint qualifications and global error bounds for convex inequalities*


### Set-Valued Operations, Linear Openness, Metric Regularity, and Ioffe's Equivalence Theorem

`PaperLib.Optimization.MetricRegularity.LinearOpenness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/LinearOpenness.lean) · 152 public theorems · 28 definitions · 1,123 lines

Flags: 1 formalization caveat

This module develops set-valued image, pointwise inverse, and codomain restriction operations extending `SetValuedMap` (`PaperLib.MeasureTheory.Constructions.MeasurableSelection`), Ioffe's $\gamma$-linear openness and $\gamma$-metric regularity with extended-real moduli $\mathrm{sur}_\gamma$ and $\mathrm{reg}_\gamma$, Ioffe's equivalence theorem ($\mathrm{sur}_\gamma \cdot \mathrm{reg}_\gamma = 1$ under $0 \cdot \infty = 1$), Milyutin regularity via $m_U(x) = \mathrm{infEDist}(x, U^c)$, and restricted regularity on $F^V(x) = F(x) \cap V$.

**Main declarations**

- `SetValuedMap.image`, `SetValuedMap.inv`, `SetValuedMap.restrictCodomain`, `SetValuedMap.isComplete_graph_restrictCodomain_of_isClosed`: multivalued operations and graph completeness under closed codomain restriction.
- `VariationalAnalysis.IsGammaLinearlyOpenAtRate`, `VariationalAnalysis.IsGammaLinearlyOpen`, `VariationalAnalysis.surModulus`, `VariationalAnalysis.IsGammaMetricallyRegularWithConstant`, `VariationalAnalysis.IsGammaMetricallyRegular`, `VariationalAnalysis.regModulus`: $\gamma$-linear openness and $\gamma$-metric regularity (`Metric.infEDist`).
- `VariationalAnalysis.mulWithZeroTopOne`, `VariationalAnalysis.IsGammaRegular`, `VariationalAnalysis.isGammaLinearlyOpen_iff_isGammaMetricallyRegular`, `VariationalAnalysis.regModulus_eq_inv_surModulus`, `VariationalAnalysis.mulWithZeroTopOne_surModulus_regModulus`: Ioffe's equivalence theorem.
- `VariationalAnalysis.milyutinRadius`, `VariationalAnalysis.IsMilyutinRegular`, `VariationalAnalysis.milyutinSurModulus`, `VariationalAnalysis.milyutinRegModulus`: Milyutin regularity and closed-ball characterization.
- `VariationalAnalysis.IsRestrictedGammaLinearlyOpenAtRate`, `VariationalAnalysis.IsRestrictedGammaRegular`, `VariationalAnalysis.restrictedSurModulus`, `VariationalAnalysis.restrictedRegModulus`, `VariationalAnalysis.IsRestrictedMilyutinRegular`, `VariationalAnalysis.restrictedMilyutinSurModulus`: restricted regularity on $F^V$.

**Sources**: [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Mordukhovich 1993](https://doi.org/10.1090/s0002-9947-1993-1156300-4), *Complete Characterization of Openness, Metric Regularity, and Lipschitzian Properties of Multifunctions*


### Metric $C$-Increase, Exact Surjection Bounds, and Lipschitz Perturbation Stability

`PaperLib.Optimization.MetricRegularity.MetricCIncrease` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/MetricCIncrease.lean) · 31 public theorems · 6 definitions · 762 lines

This module defines metric $C$-increase and its quantitative moduli for set-valued maps in metric and normed vector spaces, together with exact linear open-covering bounds and additive Lipschitz perturbation stability:

1. **Metric $C$-increase and exact moduli**: `VariationalAnalysis.IsMetricallyCIncreasingAtWith`, `VariationalAnalysis.IsMetricallyCIncreasingAt`, `VariationalAnalysis.exactCIncreaseBound`, `VariationalAnalysis.mapCIncreaseInf`, and `VariationalAnalysis.problemCIncreaseInf`.
2. **Additive Lipschitz perturbation stability**: `VariationalAnalysis.exactCIncreaseBound_add_ge_of_hausdorffLip`.
3. **Exact linear surjection bound**: `VariationalAnalysis.exactSurjectionBound`, equivalence with Banach-space surjectivity (`exactSurjectionBound_pos_iff_surjective`), and the Banach adjoint infimum formula (`exactSurjectionBound_eq_iInf_sphere_adjoint`).
4. **Non-vacuity witnesses on $\mathbb{R}$**: exact moduli and positive/negative witnesses.

**Main declarations**

- `VariationalAnalysis.IsMetricallyCIncreasingAtWith`, `VariationalAnalysis.IsMetricallyCIncreasingAt`, `VariationalAnalysis.exactCIncreaseBound`, `VariationalAnalysis.mapCIncreaseInf`, `VariationalAnalysis.problemCIncreaseInf`.
- `VariationalAnalysis.exactCIncreaseBound_add_ge_of_hausdorffLip`.
- `VariationalAnalysis.exactSurjectionBound`, `VariationalAnalysis.exactSurjectionBound_pos_iff_surjective`, `VariationalAnalysis.exactSurjectionBound_eq_iInf_sphere_adjoint`.

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Robinson 1976](https://doi.org/10.1287/moor.1.2.130), *Regularity and Stability for Convex Multivalued Functions*


### Scaled Product Metric and Phelps--Ekeland Variational Principle on Complete Graphs

`PaperLib.Optimization.MetricRegularity.ScaledProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/ScaledProduct.lean) · 41 public theorems · 5 definitions · 697 lines

This module develops the $\xi$-scaled product distance on $X \times Y$, `max (dist p.1 q.1) (ξ * dist p.2 q.2)`, the canonical metric space type synonym `Optimization.ScaledProd ξ X Y` with uniform equivalence to `X × Y` for $\xi > 0$, completeness permanence for subsets and graphs of set-valued maps, and Phelps's formulation of Ekeland's variational principle together with its specialization to complete set-valued map graphs.

**Main declarations**

- `Optimization.scaledProdDist`, `Optimization.scaledProdDist_def`, `Optimization.scaledProdDist_self`, `Optimization.scaledProdDist_comm`, `Optimization.dist_fst_le_scaledProdDist`, `Optimization.mul_dist_snd_le_scaledProdDist`, `Optimization.scaledProdDist_nonneg`, `Optimization.scaledProdDist_triangle`, `Optimization.scaledProdDist_eq_mul_dist_snd_of_le`, `Optimization.scaledProdDist_eq_dist_fst_of_le`, `Optimization.scaledProdDist_le_max_mul_dist`, `Optimization.dist_snd_le_inv_mul_scaledProdDist`, `Optimization.dist_le_max_inv_mul_scaledProdDist`, `Optimization.scaledProdDist_eq_zero_iff`, `Optimization.scaledProdDist_pos_iff`: the $\xi$-scaled product distance and its metric and bilipschitz comparison properties.
- `Optimization.ScaledProd`, `Optimization.ScaledProd.equivProd`, `Optimization.instDistScaledProd`, `Optimization.ScaledProd.dist_def`, `Optimization.ScaledProd.dist_eq`, `Optimization.instPseudoMetricSpaceScaledProd`, `Optimization.instMetricSpaceScaledProd`, `Optimization.ScaledProd.uniformEquivProd`, `Optimization.ScaledProd.homeomorphProd`, `Optimization.ScaledProd.continuous_fst`, `Optimization.ScaledProd.continuous_snd`, `Optimization.ScaledProd.instCompleteSpace`, `Optimization.isComplete_scaledProd_iff`, `Optimization.completeSpace_scaledProd_subtype_of_isComplete`: the scaled product metric carrier, uniform and topological equivalence with `X × Y`, and completeness transfer for subsets.
- `VariationalAnalysis.exists_ekeland_phelps_strict`, `VariationalAnalysis.exists_ekeland_phelps`, `VariationalAnalysis.exists_ekeland_on_complete_graph_scaledProdDist`: Phelps's Ekeland variational principle on complete metric spaces and its specialization to set-valued maps with complete graph under `Optimization.scaledProdDist`.
- `Optimization.scaledProdDist_half_zero_one_four`, `Optimization.scaledProd_half_dist_pos`, `Optimization.scaledProdDist_zero_not_eq_zero_witness`, `VariationalAnalysis.exists_ekeland_phelps_sq_nontrivial`, `VariationalAnalysis.ekeland_phelps_sq_half_minimizer`, `VariationalAnalysis.not_forall_sq_le_add_half_dist_one`, `VariationalAnalysis.exists_ekeland_on_complete_graph_id_witness`: concrete evaluation, non-vacuity, and sharpness witnesses on `ℝ`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*


### Set Subtransversality, Polyhedral Hoffman Regularity, and Hausdorff Excess Calculus

`PaperLib.Optimization.MetricRegularity.Subtransversality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/MetricRegularity/Subtransversality.lean) · 36 public theorems · 3 definitions · 991 lines

Local and global linear subtransversality for pairs of sets; extended directed Hausdorff excess `VariationalAnalysis.eExcess`; convex-cone invariance and positive-excess ball-thickening additivity; minimax support-function representation of `Metric.directedHausdorffDist`; and concrete witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `VariationalAnalysis.AreSubtransversalAt`, `areSubtransversalAt_def`, `areSubtransversalAt_iff`, `areSubtransversalAt_symm`, `AreGloballySubtransversal`, `areGloballySubtransversal_def`, `areGloballySubtransversal_iff`, `areGloballySubtransversal_symm`, `AreGloballySubtransversal.nonempty_inter`, `AreGloballySubtransversal.areSubtransversalAt`, `areSubtransversalAt_iff_enlargement_infDist`, `areSubtransversalAt_iff_enlargement`, `areSubtransversalAt_of_mem_interior`, `areSubtransversalAt_of_convex_zero_mem_interior_sub`, `areGloballySubtransversal_of_isConvexPolyhedron`: subtransversality API and criteria.
- `VariationalAnalysis.eExcess`, `eExcess_def`, `eExcess_empty_left`, `eExcess_of_nonempty_empty_right`, `infEDist_le_eExcess`, `eExcess_le_iff`, `eExcess_mono_left`, `eExcess_antitone_right`, `eExcess_closure_right`, `eExcess_eq_zero_iff_subset`, `eExcess_ne_top_of_isBounded`, `toReal_eExcess_eq_directedHausdorffDist_of_ne_top`, `toReal_eExcess_eq_directedHausdorffDist`, `isClosed_add_of_isCompact`, `closedThickening_eq_add_smul_closedBall_of_nonneg`, `closedThickening_eq_add_smul_closedBall`, `eExcess_add_right_of_cone`, `directedHausdorffDist_add_right_of_cone`, `eExcess_add_smul_closedBall_of_pos`, `eExcess_closedThickening_of_pos`, `directedHausdorffDist_add_smul_closedBall_of_pos`, `directedHausdorffDist_eq_iSup_supportFun_sub`: excess calculus, thickening identities, and minimax support-function representation.
- `VariationalAnalysis.areGloballySubtransversal_nonpos_coord_finTwo_witness`, `not_areSubtransversalAt_tangent_closedBall_finTwo`: `EuclideanSpace ℝ (Fin 2)` witnesses.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dontchev & Rockafellar 2014](https://doi.org/10.1007/978-1-4939-1037-3), *Implicit Functions and Solution Mappings*; [Ioffe 2000](https://doi.org/10.1070/rm2000v055n03abeh000292), *Metric regularity and subdifferential calculus*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Klatte & Li 1999](https://doi.org/10.1007/s10107980002a), *Asymptotic constraint qualifications and global error bounds for convex inequalities*


