# Banach Regular Variation

Area `PaperLib.Probability.BanachRegularVariation` of DeepMind's PaperLib: 7 modules, 224 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HomogeneousMeasure` | 43 | Homogeneous Measures, Scaled Tail Measures, and $M_0$-Perturbation on Normed Spaces |
| `M0Convergence` | 55 | $M_0$-Convergence of Measures on Normed Spaces |
| `ParetoExponentMeasure` | 35 | Pareto Exponent Measures and Upper-Ray Vague Convergence on `(0, ∞]` |
| `PolarDisintegration` | 22 | Angular Measure and Polar Disintegration of Homogeneous Measures |
| `PolarRepresentation` | 17 | Polar Representation of Regularly Varying Random Elements |
| `RegularVariation` | 35 | Regular Variation of Random Elements on Normed and Banach Spaces |
| `VaguePositiveRay` | 17 | Convergence in Probability and Second-Moment Continuity on `(0, ∞]` |

### Homogeneous Measures, Scaled Tail Measures, and $M_0$-Perturbation on Normed Spaces

`PaperLib.Probability.BanachRegularVariation.HomogeneousMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/HomogeneousMeasure.lean) · 43 public theorems · 3 definitions · 928 lines

Flags: 1 formalization caveat

This module develops homogeneous tail measures, scaled tail measures, and Slutsky-type $M_0$-perturbation and uniqueness theorems on arbitrary real normed (and Banach) spaces, building on `PaperLib.Probability.BanachRegularVariation.M0Convergence`:

1. **Measures homogeneous away from zero (`MeasureTheory.IsHomogeneousAwayFromZero`)**: scaling $\mu(t A) = t^{-\alpha} \mu(A)$ for $t > 0$ and measurable $A$ with $0 \notin A$, algebraic and punctured marginal stability on $E_1 \times E_2$, sphere/frontier nullity, and radial power-law scaling $\mu(\{x : r < \|x\|\}) = r^{-\alpha} \mu(\{x : 1 < \|x\|\})$.
2. **Scaled tail measures (`MeasureTheory.scaledTailMeasure`)**: $c \cdot (P \circ (b^{-1} X)^{-1})|_{\{0\}^c}$, measurability-guarded evaluation, finiteness away from zero, scaling equivariance, and punctured product marginals.
3. **Closed-set upper semicontinuity, uniqueness, and Slutsky $M_0$-perturbation**: closed-set upper semicontinuity (`TendstoM0.limsup_measure_le_of_isClosed_of_away`), Borel uniqueness (`TendstoM0.unique`), closed-set + radial Portmanteau sufficiency, and stability under convergent dilations and weights (`TendstoM0.smul_map_smul_of_tendsto`).
4. **Canonical Pareto tail measure and sharpness witnesses**: `ProbabilityTheory.paretoTailMeasure` on $\mathbb{R}$ vs. nonzero Dirac masses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHomogeneousAwayFromZero`, `isHomogeneousAwayFromZero_def`, `isHomogeneousAwayFromZero_iff`, `IsHomogeneousAwayFromZero.measure_smul_set`, `IsHomogeneousAwayFromZero.measure_smul_set_of_isFiniteAwayFromZero`, `IsHomogeneousAwayFromZero.zero`, `IsHomogeneousAwayFromZero.add`, `IsHomogeneousAwayFromZero.smul`, `IsHomogeneousAwayFromZero.fst`, `IsHomogeneousAwayFromZero.snd`, `IsHomogeneousAwayFromZero.sphere_measure_eq_zero`, `IsHomogeneousAwayFromZero.measure_frontier_ge_eq_zero`, `IsHomogeneousAwayFromZero.measure_frontier_gt_eq_zero`, `IsHomogeneousAwayFromZero.measure_ge_eq_measure_gt`, `IsHomogeneousAwayFromZero.measure_gt_eq_rpow_mul`, `IsHomogeneousAwayFromZero.measure_gt_one_pos`, `IsFiniteAwayFromZero.measure_gt_lt_top`, `IsFiniteAwayFromZero.measure_gt_one_lt_top`, `scaledTailMeasure`, `scaledTailMeasure_def`, `scaledTailMeasure_apply_singleton_zero`, `scaledTailMeasure_apply`, `scaledTailMeasure_apply_of_notMem`, `isFiniteAwayFromZero_scaledTailMeasure`, `scaledTailMeasure_eq_map_smul`, `scaledTailMeasure_prod_map_fst_restrict`, `scaledTailMeasure_prod_map_snd_restrict`, `TendstoM0.limsup_measure_le_of_isClosed_of_away`, `eq_of_isFiniteAwayFromZero_of_forall_integral_eq`, `TendstoM0.unique`, `TendstoM0.congr`, `tendstoM0_of_limsup_isClosed_of_tendsto_norm_gt`, `IsFiniteAwayFromZero.map_smul`, `TendstoM0.map_smul`, `TendstoM0.smul_of_tendsto`, `TendstoM0.map_smul_of_tendsto`, `TendstoM0.smul_map_smul_of_tendsto`, `not_isHomogeneousAwayFromZero_dirac_of_ne_zero`, `paretoTailMeasure`, `paretoTailMeasure_def` …

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*


### $M_0$-Convergence of Measures on Normed Spaces

`PaperLib.Probability.BanachRegularVariation.M0Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/M0Convergence.lean) · 55 public theorems · 8 definitions · 949 lines

This module develops the $M_0$-topology and Portmanteau theory for Borel measures that vanish at the origin and are finite away from the origin on arbitrary normed (and Banach) spaces:

1. **Measures finite away from zero (`MeasureTheory.IsFiniteAwayFromZero`)**: measures $\mu$ on a normed group $E$ satisfying $\mu(\{0\}) = 0$ and $\mu(\{x : r \le \|x\|\}) < \infty$ for all $r > 0$, with algebraic closure, finiteness and restricted `IsFiniteMeasure` on sets bounded away from $0$, $\sigma$-finiteness, countability of charged origin-centered spheres, and punctured marginal pushforwards on products $E_1 \times E_2$.
2. **Test functions vanishing near zero (`MeasureTheory.VanishesNearZero`)**: real-valued functions vanishing on an open ball around $0$, closed under linear combinations, products, and coordinate projections on $E_1 \times E_2$, and integrable against measures in `IsFiniteAwayFromZero` when bounded and continuous.
3. **$M_0$-convergence (`MeasureTheory.TendstoM0`)**: convergence of integrals against bounded continuous functions in `VanishesNearZero` along a filter `l`, with filter functoriality, constant-family convergence, and convergence for continuous bounded maps vanishing near zero.
4. **Portmanteau equivalence, continuous mapping, and marginals**: equivalence along any countably generated filter between `TendstoM0` and convergence on measurable continuity sets bounded away from $0$ (`MeasureTheory.tendstoM0_iff_forall_continuitySet`), almost-sure continuous mapping (`TendstoM0.tendsto_integral_of_ae_continuousAt_away`), and punctured marginal pushforwards (`TendstoM0.fst_marginal`, `TendstoM0.snd_marginal`).
5. **Non-vacuity and sharpness witnesses**: positive and negative witnesses on $\mathbb{R}$ (including an infinite-mass discrete measure in `IsFiniteAwayFromZero`) and on `lp (fun _ : ℕ ↦ ℝ) 2`, showing that orthonormal basis Dirac masses have no $M_0$-limit.

**Main declarations**

- `MeasureTheory.IsFiniteAwayFromZero`, `MeasureTheory.isFiniteAwayFromZero_def`, `MeasureTheory.isFiniteAwayFromZero_iff`, `MeasureTheory.IsFiniteAwayFromZero.zero`, `MeasureTheory.IsFiniteAwayFromZero.of_isFiniteMeasure_of_singleton_zero`, `MeasureTheory.IsFiniteAwayFromZero.add`, `MeasureTheory.IsFiniteAwayFromZero.smul`, `MeasureTheory.IsFiniteAwayFromZero.restrict`, `MeasureTheory.IsFiniteAwayFromZero.measure_lt_top_of_away`, `MeasureTheory.IsFiniteAwayFromZero.measure_ne_top_of_away`, `MeasureTheory.IsFiniteAwayFromZero.isFiniteMeasure_restrict_away`, `MeasureTheory.IsFiniteAwayFromZero.sigmaFinite`, `MeasureTheory.IsFiniteAwayFromZero.countable_sphere_measure_ne_zero`, `MeasureTheory.IsFiniteAwayFromZero.exists_sphere_measure_eq_zero`, `MeasureTheory.IsFiniteAwayFromZero.fst`, `MeasureTheory.IsFiniteAwayFromZero.snd`.
- `MeasureTheory.VanishesNearZero`, `MeasureTheory.vanishesNearZero_def`, `MeasureTheory.vanishesNearZero_iff`, `MeasureTheory.VanishesNearZero.apply_zero`, `MeasureTheory.VanishesNearZero.zero`, `MeasureTheory.VanishesNearZero.const_mul`, `MeasureTheory.VanishesNearZero.neg`, `MeasureTheory.VanishesNearZero.add`, `MeasureTheory.VanishesNearZero.sub`, `MeasureTheory.VanishesNearZero.mul_left`, `MeasureTheory.VanishesNearZero.mul_right`, `MeasureTheory.VanishesNearZero.comp_fst_of_prod`, `MeasureTheory.VanishesNearZero.comp_snd_of_prod`, `MeasureTheory.VanishesNearZero.integrable_of_isFiniteAwayFromZero`.
- `MeasureTheory.TendstoM0`, `MeasureTheory.tendstoM0_def`, `MeasureTheory.tendstoM0_iff`, `MeasureTheory.TendstoM0.isFiniteAwayFromZero_limit`, `MeasureTheory.TendstoM0.eventually_isFiniteAwayFromZero`, `MeasureTheory.TendstoM0.mono_left`, `MeasureTheory.TendstoM0.comp_tendsto`, `MeasureTheory.tendstoM0_const`, `MeasureTheory.TendstoM0.tendsto_integral_of_vanishesNearZero`, `MeasureTheory.TendstoM0.tendsto_measure_of_null_frontier_of_away`, `MeasureTheory.TendstoM0.tendsto_measureReal_of_null_frontier_of_away`, `MeasureTheory.tendstoM0_of_forall_continuitySet`, `MeasureTheory.tendstoM0_iff_forall_continuitySet`, `MeasureTheory.TendstoM0.tendsto_integral_of_ae_continuousAt_away`, `MeasureTheory.TendstoM0.fst_marginal`, `MeasureTheory.TendstoM0.snd_marginal`.
- `MeasureTheory.isFiniteAwayFromZero_dirac_of_ne_zero`, `MeasureTheory.not_isFiniteAwayFromZero_dirac_zero`, `MeasureTheory.exists_isFiniteAwayFromZero_infinite_real`, `MeasureTheory.tendstoM0_dirac_inv_add_one_real`, `MeasureTheory.not_tendstoM0_dirac_two_one_real`, `MeasureTheory.not_tendstoM0_dirac_zero_real`, `MeasureTheory.tendstoM0_dirac_of_tendsto`, `MeasureTheory.not_tendstoM0_dirac_of_separated`, `MeasureTheory.exists_tendstoM0_lp_two_witness`, `MeasureTheory.exists_not_tendstoM0_sphere_lp_two_witness`.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*


### Pareto Exponent Measures and Upper-Ray Vague Convergence on `(0, ∞]`

`PaperLib.Probability.BanachRegularVariation.ParetoExponentMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/ParetoExponentMeasure.lean) · 35 public theorems · 6 definitions · 899 lines

Flags: 1 formalization caveat

This module characterizes compact subsets and local finiteness on `Set.Ioi (0 : ℝ≥0∞)`, constructs compactly supported trapezoid cutoffs and squared-radius weightings, introduces the Pareto exponent measure `paretoRayMeasure α` (`paretoRayLFMeasure α hα`) with exact tail and second-moment formulas, and proves an upper-ray criterion for vague convergence along arbitrary filters.

**Main declarations**

- `MeasureTheory.isCompact_Ici_Ioi_ennreal`, `MeasureTheory.isCompact_Icc_real_to_Ioi_ennreal`, `MeasureTheory.isLocallyFiniteMeasure_Ioi_ennreal_iff`: compact intervals and local finiteness.
- `MeasureTheory.realToIoiENNReal`, `MeasureTheory.rayTrapezoid`, `MeasureTheory.raySqMul`: positive-real embedding, trapezoid cutoffs, and squared-radius weightings on `(0, ∞]`.
- `MeasureTheory.paretoRayMeasure`, `MeasureTheory.paretoRayLFMeasure`, `MeasureTheory.paretoRayMeasure_singleton`, `MeasureTheory.paretoRayMeasure_Ici`, `MeasureTheory.paretoRayMeasure_Ioi`, `MeasureTheory.isLocallyFiniteMeasure_paretoRayMeasure`, `MeasureTheory.setIntegral_sq_paretoRayMeasure_Icc`, `MeasureTheory.setLIntegral_sq_paretoRayMeasure_Icc`, `MeasureTheory.setIntegral_sq_paretoRayMeasure_Ici`, `MeasureTheory.setLIntegral_sq_paretoRayMeasure_Ici`: Pareto exponent measures and moments.
- `MeasureTheory.LocallyFiniteMeasure.exists_Ioo_realToIoiENNReal_measure_eq_zero`, `MeasureTheory.LocallyFiniteMeasure.tendsto_Ioi_ennreal_of_forall_Ici`, `MeasureTheory.LocallyFiniteMeasure.tendsto_Ioi_ennreal_of_forall_measure_Ici`: upper-ray vague convergence criterion on `(0, ∞]`.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*


### Angular Measure and Polar Disintegration of Homogeneous Measures

`PaperLib.Probability.BanachRegularVariation.PolarDisintegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/PolarDisintegration.lean) · 22 public theorems · 5 definitions · 796 lines

Flags: 1 formalization caveat

This module defines normalized angular measures and polar tail measures on the unit sphere of an arbitrary real normed space and proves the polar disintegration and change-of-variables moment formulas for measures homogeneous away from zero, building on `PaperLib.Probability.BanachRegularVariation.RegularVariation` and `TauCeti.Analysis.Normed.Module.Ball.Radial.Equiv`:

1. **Normalized angular measure and polar tail measures (`ProbabilityTheory.angularMeasure`, `ProbabilityTheory.polarTailMeasure`, `ProbabilityTheory.polarTailFiniteMeasure`)**: radial projection of `{x : E | 1 < ‖x‖}` onto `Metric.sphere (0 : E) 1`, finiteness and probability-measure criteria, and invariance under positive scalar rescaling.
2. **Polar disintegration and change-of-variables integrals (`MeasureTheory.IsHomogeneousAwayFromZero.polarDisintegration`, `MeasureTheory.IsHomogeneousAwayFromZero.setLIntegral_norm_gt`, `MeasureTheory.IsHomogeneousAwayFromZero.setIntegral_norm_gt`)**: product decomposition on `{x : E | 0 < ‖x‖} ≃ᵐ sphere 0 1 × Ioi 0` against `ProbabilityTheory.paretoTailMeasure α`, and exact radial-angular moment formulas for positively homogeneous functions of degree `p < α` (in particular `p = 2` for `2 < α`).

**Public declarations** (extracted from source; the module docstring lists none)

`angularMeasure`, `angularMeasure_def`, `angularMeasure_apply`, `isFiniteMeasure_angularMeasure`, `isProbabilityMeasure_angularMeasure`, `angularMeasure_smul`, `angularMeasure_map_smul`, `polarTailMeasure`, `polarTailMeasure_def`, `isFiniteMeasure_polarTailMeasure`, `polarTailMeasure_apply`, `polarTailFiniteMeasure`, `polarTailFiniteMeasure_def`, `toMeasure_polarTailFiniteMeasure`, `IsFiniteAwayFromZero.sigmaFinite_comap_posNorm`, `IsHomogeneousAwayFromZero.isProbabilityMeasure_angularMeasure`, `IsHomogeneousAwayFromZero.measure_norm_gt_and_dir_mem`, `IsHomogeneousAwayFromZero.polarDisintegration`, `IsHomogeneousAwayFromZero.setLIntegral_norm_gt`, `IsHomogeneousAwayFromZero.setIntegral_norm_gt`, `IsHomogeneousAwayFromZero.setIntegral_norm_gt_real`, `IsHomogeneousAwayFromZero.integrableOn_norm_gt_one_of_homogeneous`, `IsHomogeneousAwayFromZero.setIntegral_norm_gt_one_of_homogeneous`, `IsHomogeneousAwayFromZero.integrableOn_norm_gt_one_of_sq_homogeneous`, `IsHomogeneousAwayFromZero.setIntegral_norm_gt_one_of_sq_homogeneous`

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*; [Basrak, Davis & Mikosch 2002](https://doi.org/10.1214/aoap/1031863174), *A characterization of multivariate regular variation*


### Polar Representation of Regularly Varying Random Elements

`PaperLib.Probability.BanachRegularVariation.PolarRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/PolarRepresentation.lean) · 17 public theorems · 4 definitions · 1,058 lines

This module develops the polar limit measure, the forward and converse weak-convergence characterization of regular variation on separable Borel normed spaces via normalized angular measures, and explicit Pareto witnesses, building on `PaperLib.Probability.BanachRegularVariation.PolarDisintegration`:

1. **Polar limit measure (`ProbabilityTheory.polarLimitMeasure`)**: canonical homogeneous product reconstruction from tail index `α`, radial scale constant `c`, and angular probability measure `Γ` on `Metric.sphere (0 : E) 1`.
2. **Polar characterization of regular variation (`ProbabilityTheory.IsRegularlyVarying.polar_iff`, `ProbabilityTheory.IsRegularlyVarying.polar_iff_normalized`)**: forward weak convergence of `polarTailFiniteMeasure` in `FiniteMeasure (Metric.sphere (0 : E) 1)` on general Borel normed spaces, and the full equivalence with `IsRegularlyVarying` on separable Borel normed spaces.
3. **Non-vacuity and sharpness witnesses**: exact Dirac angular measure and second-moment evaluation for `paretoTailMeasure α` on `ℝ`, together with failure of square-integrability for `0 < α ≤ 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`polarLimitMeasure`, `polarLimitMeasure_def`, `polarLimitMeasure_apply_singleton_zero`, `polarLimitMeasure_norm_gt_and_dir_mem`, `polarLimitMeasure_norm_gt_one`, `isFiniteAwayFromZero_polarLimitMeasure`, `polarLimitMeasure_ne_zero`, `angularMeasure_polarLimitMeasure`, `isHomogeneousAwayFromZero_polarLimitMeasure`, `IsRegularlyVaryingAlong.angularProbabilityMeasure`, `IsRegularlyVaryingAlong.angularProbabilityMeasure_def`, `IsRegularlyVaryingAlong.toMeasure_angularProbabilityMeasure`, `IsRegularlyVaryingAlong.tendsto_polarTailFiniteMeasure`, `isRegularlyVaryingAlong_polarLimitMeasure_of_tendsto_polarTailFiniteMeasure`, `IsRegularlyVarying.polar_iff`, `IsRegularlyVarying.polar_iff_normalized`, `angularMeasure_paretoTailMeasure`, `setIntegral_sq_paretoTailMeasure_Ioi_one`, `not_integrableOn_sq_paretoTailMeasure_of_le_two`

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*; [Basrak, Davis & Mikosch 2002](https://doi.org/10.1214/aoap/1031863174), *A characterization of multivariate regular variation*


### Regular Variation of Random Elements on Normed and Banach Spaces

`PaperLib.Probability.BanachRegularVariation.RegularVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/RegularVariation.lean) · 35 public theorems · 3 definitions · 927 lines

This module develops regular variation of random elements in arbitrary real normed and Banach spaces via $M_0$-convergence of scaled tail measures, building on `PaperLib.Probability.BanachRegularVariation.HomogeneousMeasure`:

1. **Regularly varying random elements (`IsRegularlyVaryingAlong`, `IsRegularlyVarying`)**: automatic eventual a.e. measurability, radial power-law limits, and unit-ball normalization.
2. **Karamata norm-tail regular variation and uniqueness**: Karamata regular variation of the survival function of $\|X\|$, index uniqueness, and asymptotic scale equivalence and Borel limit uniqueness under unit-ball normalization.
3. **Light-tail and $L^p$-perturbation stability, marginals, and witnesses**: polynomial scale decay $n b_n^{-q} \to 0$ ($q > \alpha$), additive light-tail and $L^p$ perturbation stability ($p > \alpha$), product marginals, and Pareto and constant witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegularlyVaryingAlong`, `isRegularlyVaryingAlong_def`, `isRegularlyVaryingAlong_iff`, `IsRegularlyVarying`, `isRegularlyVarying_def`, `isRegularlyVarying_iff`, `IsRegularlyVaryingAlong.isRegularlyVarying`, `IsRegularlyVaryingAlong.alpha_pos`, `IsRegularlyVaryingAlong.limit_ne_zero`, `IsRegularlyVaryingAlong.isFiniteAwayFromZero_limit`, `IsRegularlyVaryingAlong.isHomogeneousAwayFromZero_limit`, `IsRegularlyVaryingAlong.tendsto_scale`, `IsRegularlyVaryingAlong.tendstoM0`, `IsRegularlyVarying.alpha_pos`, `IsRegularlyVaryingAlong.aemeasurable_inv_smul`, `IsRegularlyVaryingAlong.tendsto_mul_measureReal_norm_gt`, `IsRegularlyVaryingAlong.normalize`, `IsRegularlyVarying.exists_normalized`, `IsRegularlyVarying.norm_survivalFun_pos`, `IsRegularlyVarying.norm_isRegularlyVarying`, `IsRegularlyVarying.index_unique`, `IsRegularlyVaryingAlong.eq_of_measure_gt_one_eq_one`, `IsRegularlyVaryingAlong.tendsto_mul_rpow_neg_of_gt`, `IsRegularlyVaryingAlong.add_of_light_tail`, `IsRegularlyVaryingAlong.add_of_memLp`, `IsRegularlyVarying.prod_max_norm_isRegularlyVarying`, `IsRegularlyVaryingAlong.fst_tendstoM0`, `IsRegularlyVaryingAlong.snd_tendstoM0`, `IsRegularlyVaryingAlong.fst`, `IsRegularlyVaryingAlong.snd`, `IsRegularlyVaryingAlong.fst_isRegularlyVarying`, `IsRegularlyVaryingAlong.snd_isRegularlyVarying`, `isRegularlyVaryingAlong_paretoMeasure`, `isRegularlyVarying_paretoMeasure`, `isRegularlyVarying_paretoMeasure_one`, `not_isRegularlyVarying_const`, `not_isRegularlyVarying_zero`

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*


### Convergence in Probability and Second-Moment Continuity on `(0, ∞]`

`PaperLib.Probability.BanachRegularVariation.VaguePositiveRay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BanachRegularVariation/VaguePositiveRay.lean) · 17 public theorems · 1 definitions · 864 lines

This module defines convergence in probability `LocallyFiniteMeasure.TendstoInProbTo` for families of random locally finite measures toward a deterministic vague limit, proves its equivalence with metrizable convergence in measure and with test-integral convergence in measure on locally compact second-countable Hausdorff Borel spaces, and establishes both bounded-interval second-moment continuity under vague convergence on `Set.Ioi (0 : ℝ≥0∞)` and sharp escaping-tail counterexamples on the unbounded interval `[1, ∞]`.

**Main declarations**

- `MeasureTheory.LocallyFiniteMeasure.TendstoInProbTo`, `MeasureTheory.LocallyFiniteMeasure.tendstoInProbTo_def`, `MeasureTheory.LocallyFiniteMeasure.tendstoInProbTo_iff`, `MeasureTheory.LocallyFiniteMeasure.TendstoInProbTo.comp_tendsto`, `MeasureTheory.LocallyFiniteMeasure.TendstoInProbTo.mono_left`, `MeasureTheory.LocallyFiniteMeasure.TendstoInProbTo.continuousAt_comp`, `MeasureTheory.LocallyFiniteMeasure.tendstoInProbTo_iff_tendstoInMeasure`, `MeasureTheory.LocallyFiniteMeasure.tendstoInProbTo_iff_forall_tendstoInMeasure`, `MeasureTheory.LocallyFiniteMeasure.tendstoInProbTo_Ioi_ennreal_iff_forall_tendstoInMeasure`: convergence in probability of random locally finite measures via vague open neighborhoods, continuous mapping into pseudometric spaces, metrizable convergence in measure, and compactly supported test integrals.
- `MeasureTheory.LocallyFiniteMeasure.tendsto_setIntegral_sq_Icc_of_vague`, `MeasureTheory.LocallyFiniteMeasure.tendsto_setLIntegral_sq_Icc_of_vague`, `MeasureTheory.LocallyFiniteMeasure.tendsto_setIntegral_sq_Icc_paretoRay_of_vague`, `MeasureTheory.LocallyFiniteMeasure.tendsto_setLIntegral_sq_Icc_paretoRay_of_vague`, `MeasureTheory.LocallyFiniteMeasure.continuousAt_setIntegral_sq_Icc_of_null_endpoints`, `MeasureTheory.LocallyFiniteMeasure.continuousAt_setIntegral_sq_Icc_paretoRay`: vague continuity of second moments over compact positive-real intervals `[a, b]` with null endpoints, specialized in particular to `paretoRayLFMeasure α hα`.
- `LocallyFiniteMeasure.exists_tendsto_vague_paretoRay_not_tendsto_setLint_sq_Ici_one`, `LocallyFiniteMeasure.exists_tendsto_vague_paretoRay_not_tendsto_setIntegral_sq_Ici_one`, `LocallyFiniteMeasure.exists_tendsto_vague_paretoRay_tendsto_atTop_setIntegral_sq_Ici_one`: escaping-point-mass counterexamples showing that vague convergence to `paretoRayLFMeasure 3` fails to preserve either `lintegral` or Bochner second moments over `[1, ∞]`.

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hult & Lindskog 2006](https://doi.org/10.2298/pim0694121h), *Regular variation for measures on metric spaces*; [Lindskog, Resnick & Roy 2014](https://doi.org/10.1214/14-ps231), *Regularly varying measures on metric spaces: Hidden regular variation and subadditivity*


