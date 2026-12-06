# Multivariate Extreme Value

Area `PaperLib.Probability.MultivariateExtremeValue` of DeepMind's PaperLib: 7 modules, 230 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AngularMeasure` | 53 | Angular Measures, Exponent Measures, and Multivariate Extreme-Value Laws |
| `BernsteinAngular` | 52 | Bernstein–Dirichlet Mixture Angular Measures on the Standard Simplex |
| `ExponentDensity` | 38 | Mixed Coordinate Partial Derivatives, Multivariate Exponential Faà di Bruno, and MEV Densities |
| `PickandsDependence` | 44 | Pickands Dependence Functions, Extreme-Value Copulas, and Guillem's Theorem |
| `PseudoAngular` | 30 | Pseudo-Angular Decomposition, Normalized Block Maxima, and Exponent Pushforward |
| `RegularVariation` | 2 | Multivariate Regular Variation Implies Radial–Angular Spectral Convergence |
| `SpectralConvergence` | 11 | de Haan–Resnick (1977) Spectral Convergence Equivalence |

### Angular Measures, Exponent Measures, and Multivariate Extreme-Value Laws

`PaperLib.Probability.MultivariateExtremeValue.AngularMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/AngularMeasure.lean) · 53 public theorems · 11 definitions · 941 lines

Flags: 3 formalization caveats

This module develops the canonical spectral and angular-measure foundation for multivariate extreme-value (MEV) distributions with unit Fréchet margins on `Fin d → ℝ`:

1. **Standard simplex carrier**: `simplexSet d` as the image of `Convexity.StdSimplex ℝ (Fin d)` in `Fin d → ℝ`, with closedness, compactness, measurability, nonemptiness for `[NeZero d]`, and coordinate `[0, 1]` bounds.
2. **Angular measure class and bundled carrier**: `IsAngularMeasure d H` characterizing Borel probability measures supported on `simplexSet d` with equal first moments `∫ w, w i ∂H = d⁻¹`, the bundled structure `AngularMeasure d`, canonical independence (`indepAngularMeasure`), complete dependence (`perfectDepAngularMeasure`), bivariate density construction (`ofBivariateDensityAngularMeasure`) with exact integral formula, and nontriviality witnesses.
3. **Exponent measure and MEV joint CDF**: `exponentMeasure H z` and `mevJointCdf H z`, integrability of the spectral supremum, positive homogeneity `exponentMeasure_smul`, max-stability `mevJointCdf_pow_nat`, evaluations on independence and perfect dependence, and unit Fréchet marginal limits `tendsto_mevJointCdf_marginal`.
4. **Poisson spectral representation (`mevMeasure`)**: realization of the genuine `d`-dimensional MEV probability measure on `Fin d → ℝ` via the measurable spectral maximum `spectralMax` of a Poisson random measure with intensity `(volume.restrict (Ioi 0)).prod H.measure`, establishing almost-sure positivity, exact joint CDF `(mevMeasure H).real {z | ∀ i, z i ≤ x i} = mevJointCdf H x` on all of `Fin d → ℝ`, and exact unit Fréchet one-dimensional margins.

**Main declarations**

- `ProbabilityTheory.simplexSet`, `ProbabilityTheory.mem_simplexSet_iff`, `ProbabilityTheory.isClosed_simplexSet`, `ProbabilityTheory.isCompact_simplexSet`, `ProbabilityTheory.measurableSet_simplexSet`, `ProbabilityTheory.simplexSet_nonempty`, `ProbabilityTheory.mem_Icc_of_mem_simplexSet`: standard `(d - 1)`-simplex carrier in `Fin d → ℝ`.
- `ProbabilityTheory.IsAngularMeasure`, `ProbabilityTheory.isAngularMeasure_iff`, `ProbabilityTheory.AngularMeasure`, `ProbabilityTheory.indepAngularMeasure`, `ProbabilityTheory.perfectDepAngularMeasure`, `ProbabilityTheory.ofBivariateDensityAngularMeasure`, `ProbabilityTheory.integral_ofBivariateDensityAngularMeasure`, `ProbabilityTheory.exists_isAngularMeasure`, `ProbabilityTheory.exists_not_isAngularMeasure`: angular measure predicate, bundled carrier, canonical examples, and sharpness witnesses.
- `ProbabilityTheory.exponentMeasure`, `ProbabilityTheory.mevJointCdf`, `ProbabilityTheory.exponentMeasure_smul`, `ProbabilityTheory.mevJointCdf_pow_nat`, `ProbabilityTheory.exponentMeasure_indep`, `ProbabilityTheory.exponentMeasure_perfectDep`, `ProbabilityTheory.tendsto_mevJointCdf_marginal`: exponent measure, MEV joint CDF, max-stability, and unit Fréchet marginal limit.
- `ProbabilityTheory.spectralIntensity`, `ProbabilityTheory.spectralMax`, `ProbabilityTheory.mevMeasure`, `ProbabilityTheory.isProbabilityMeasure_mevMeasure`, `ProbabilityTheory.ae_pos_mevMeasure`, `ProbabilityTheory.measureReal_mevMeasure_sublevel`, `ProbabilityTheory.map_eval_mevMeasure_eq_frechetMeasure`: Poisson spectral representation and exact joint-CDF and marginal identification.

**Literature-linked results**

- *theorem, exact match* — Homogeneity and max-stability of the exponent measure and MEV joint CDF, independence and comonotonicity evaluations, and exact sublevel CDF of the Poisson spectral MEV measure. (53 declarations; de Haan & Resnick 1977; de Haan 1984; Beirlant, Goegebeur, Segers & Teugels 2004)

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [de Haan & Resnick 1977](https://doi.org/10.1007/bf00533086), *Limit Theory for Multivariate Sample Extremes*; [de Haan 1984](https://doi.org/10.1214/aop/1176993148), *A Spectral Representation for Max-Stable Processes*; [Beirlant, Goegebeur, Segers & Teugels 2004](https://doi.org/10.1002/0470012382), *Statistics of Extremes: Theory and Applications*


### Bernstein–Dirichlet Mixture Angular Measures on the Standard Simplex

`PaperLib.Probability.MultivariateExtremeValue.BernsteinAngular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/BernsteinAngular.lean) · 52 public theorems · 13 definitions · 916 lines

This module develops the finite-dimensional Bernstein–Dirichlet mixture model for angular probability measures on the unit simplex in `Fin d → ℝ`, following the multivariate extreme-value construction of Hanson, de Carvalho, and Chen (2017).

**Main declarations**

- `ProbabilityTheory.PosMultiIndex`, `ProbabilityTheory.posMultiIndexFinset`, `ProbabilityTheory.instFintypePosMultiIndex`, `ProbabilityTheory.posMultiIndex_mem_Icc`, `ProbabilityTheory.nonempty_posMultiIndex`, `ProbabilityTheory.posMultiIndexFinTwoEquiv`: positive multi-indices `α : Fin d → ℕ` of total degree `J` with finite enumeration and bounds.
- `ProbabilityTheory.dirichletSimplexMeasure`, `ProbabilityTheory.isProbabilityMeasure_dirichletSimplexMeasure`, `ProbabilityTheory.ae_mem_stdSimplex_dirichletSimplexMeasure`, `ProbabilityTheory.integral_eval_dirichletSimplexMeasure`, `ProbabilityTheory.dirichletSimplexPDFReal`, `ProbabilityTheory.dirichletSimplexPDFReal_finTwo_of_sum_eq_one`, `ProbabilityTheory.dirichletSimplexPDFReal_finTwo_cons`: simplex Dirichlet measures and densities on `Fin d → ℝ`, and the two-dimensional Beta bridge.
- `ProbabilityTheory.bernsteinAngularMeasure`, `ProbabilityTheory.bernsteinAngularPDF`, `ProbabilityTheory.IsBernsteinAngularWeights`, `ProbabilityTheory.IsBernsteinAngularWeights.dim_le_deg`, `ProbabilityTheory.bernsteinAngular`, `ProbabilityTheory.measure_bernsteinAngular`, `ProbabilityTheory.isBernsteinAngularWeights_iff_bernsteinAngularMeasure`, `ProbabilityTheory.bernsteinAngular_finTwo_eq_ofBivariateDensityAngularMeasure`, `ProbabilityTheory.intervalIntegral_bernsteinAngularPDF_finTwo`, `ProbabilityTheory.intervalIntegral_mul_bernsteinAngularPDF_finTwo`: Bernstein–Dirichlet mixture angular measures, densities, bundled `AngularMeasure` realization, the Hanson–de Carvalho–Chen angular moment characterization, and the two-dimensional Beta-mixture bridge.
- `ProbabilityTheory.bernsteinWeightsFinTwoFour`, `ProbabilityTheory.isBernsteinAngularWeights_bernsteinWeightsFinTwoFour`, `ProbabilityTheory.bernsteinWeightsFinThreeFour`, `ProbabilityTheory.isBernsteinAngularWeights_bernsteinWeightsFinThreeFour`, `ProbabilityTheory.badBernsteinWeightsFinTwoThree`, `ProbabilityTheory.not_isBernsteinAngularWeights_badBernsteinWeightsFinTwoThree`: non-uniform and higher-dimensional positive witnesses alongside a moment-constraint counterexample.

**Literature-linked results**

- *theorem, close match* — Dirichlet coordinate-moment identities, characterization of valid Bernstein-Dirichlet angular weight vectors via marginal first-moment constraints, and bivariate Beta reductions. (52 declarations; Tawn 1990; de Haan & Resnick 1977; de Haan & Ferreira 2006)

**Sources**: [Beirlant, Goegebeur, Segers & Teugels 2004](https://doi.org/10.1002/0470012382), *Statistics of Extremes: Theory and Applications*; [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Tawn 1990](https://doi.org/10.1093/biomet/77.2.245), *Modelling Multivariate Extreme Value Distributions*; [de Haan & Resnick 1977](https://doi.org/10.1007/bf00533086), *Limit Theory for Multivariate Sample Extremes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*


### Mixed Coordinate Partial Derivatives, Multivariate Exponential Faà di Bruno, and MEV Densities

`PaperLib.Probability.MultivariateExtremeValue.ExponentDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/ExponentDensity.lean) · 38 public theorems · 5 definitions · 843 lines

Flags: 1 formalization caveat

This module develops mixed partial differentiation over finite coordinate subsets of `Fin d → ℝ`, proves the multivariate Faà di Bruno expansion for `exp (-V x)` over `Finpartition S`, and defines the Stephenson–Tawn joint and conditional multivariate extreme-value (MEV) densities associated with an exponent function `V`.

**Main declarations**

- `ProbabilityTheory.coordSliceDeriv`, `ProbabilityTheory.listPartialDeriv`, `ProbabilityTheory.setPartialDeriv`: canonical coordinatewise, list-ordered, and finite-set mixed partial derivative operators on `(Fin d → ℝ) → ℝ`, together with regularity (`contDiffOn_coordSliceDeriv`, `contDiffOn_listPartialDeriv`, `contDiffOn_setPartialDeriv`), Schwarz commutativity (`coordSliceDeriv_comm`, `listPartialDeriv_perm`), and block insertion (`setPartialDeriv_insert`).
- `ProbabilityTheory.setPartialDeriv_exp_neg`, `ProbabilityTheory.setPartialDeriv_exp_neg_grouped`, `ProbabilityTheory.setPartialDeriv_exp_neg_fin_two`: multivariate Faà di Bruno formula for `y ↦ Real.exp (-V y)` over `Finpartition S`, its partition-size grouped form over `Finset.Icc 1 S.card`, and its explicit `d = 2` specialization.
- `ProbabilityTheory.mevDensityOfExp`, `ProbabilityTheory.condMevDensityOfExp`: Stephenson–Tawn joint and conditional MEV densities with `mevDensityOfExp_eq_setPartialDeriv`, `mevDensityOfExp_nonneg`, `mevDensityOfExp_fin_two`, `condMevDensityOfExp_eq_partition_sum`, `condMevDensityOfExp_eq_setPartialDeriv_div`, `condMevDensityOfExp_nonneg`, `integral_condMevDensityOfExp_eq_one`, conditional CDF properties (`setIntegral_Ioc_condMevDensityOfExp_nonneg`, `setIntegral_Ioc_condMevDensityOfExp_le_one`, `setIntegral_Ioc_condMevDensityOfExp_mem_Icc`, `monotone_setIntegral_Ioc_condMevDensityOfExp`, `tendsto_setIntegral_Ioc_condMevDensityOfExp`), and the bivariate independent benchmark (`mevDensityOfExp_inv_add_inv`, `condMevDensityOfExp_inv_add_inv`).

**Literature-linked results**

- *theorem, exact match* — Multivariate Faa di Bruno formula for exp(-V) over set partitions and equivalence, nonnegativity, and normalization of joint and conditional MEV densities. (38 declarations; Stephenson & Tawn 2005; Tawn 1990; Rota 1964)

**Sources**: [Beirlant, Goegebeur, Segers & Teugels 2004](https://doi.org/10.1002/0470012382), *Statistics of Extremes: Theory and Applications*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Stephenson & Tawn 2005](https://doi.org/10.1093/biomet/92.1.213), *Exploiting Occurrence Times in Likelihood Inference for Componentwise Maxima*; [Tawn 1990](https://doi.org/10.1093/biomet/77.2.245), *Modelling Multivariate Extreme Value Distributions*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the Foundations of Combinatorial Theory I. Theory of Möbius Functions*


### Pickands Dependence Functions, Extreme-Value Copulas, and Guillem's Theorem

`PaperLib.Probability.MultivariateExtremeValue.PickandsDependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/PickandsDependence.lean) · 44 public theorems · 12 definitions · 1,481 lines

Flags: 1 formalization caveat

Bivariate (`d = 2`) theory of Pickands dependence functions, extreme-value copulas, regular conditional CDF kernels, Guillem's conditional monotonicity theorem, and the Sklar copula bridge.

**Main declarations**

- `pickandsDepFun`, `convexOn_pickandsDepFun`, `max_le_pickandsDepFun`, `pickandsDepFun_le_one`, `exponentMeasure_finTwo_eq_pickandsDepFun`, `angularMeasureOfPickands`, `pickandsDepFun_angularMeasureOfPickands`, `pickandsDepFun_angularMeasureOfPickands_quad`, `evCopulaFun`, `evCopulaKernel`, `hasDerivWithinAt_evCopulaFun_Iio`, `hasDerivWithinAt_evCopulaFun_Ioi`, `not_hasDerivWithinAt_evCopulaFun_Ioi_perfectDep`, `integral_evCopulaKernel_eq`, `extremeValueCopula`, `extremeValueCopula_rpow`, `extremeValueCopula_indep`, `extremeValueCopula_perfectDep`, `isCopulaKernel_evCopulaKernel`, `evCondCdf`, `evCondCdf_of_pos`, `evCondCdf_of_density`, `antitoneOn_evCondCdf_right`, `evCondQuantile`, `monotoneOn_evCondQuantile`, `evCondCdf_evCondQuantile_eq`, `bivariateMevMeasure`, `jointCdf_bivariateMevMeasure`, `fst_bivariateMevMeasure`, `snd_bivariateMevMeasure`, `sklarCopula_bivariateMevMeasure` (all in `ProbabilityTheory`).

**Literature-linked results**

- *theorem, close match* — Convexity and envelope bounds of Pickands dependence functions, max-stability of extreme-value copulas, conditional CDF monotonicity, and Sklar copula representation of bivariate MEV laws. (44 declarations; Gudendorf & Segers 2010; Capéraà, Fougères & Genest 1997; Genest & Segers 2009)

**Sources**: [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [Beirlant, Goegebeur, Segers & Teugels 2004](https://doi.org/10.1002/0470012382), *Statistics of Extremes: Theory and Applications*; [Gudendorf & Segers 2010](https://doi.org/10.1007/978-3-642-12465-5_6), *Extreme-Value Copulas*; [Capéraà, Fougères & Genest 1997](https://doi.org/10.1093/biomet/84.3.567), *A Nonparametric Estimation Procedure for Bivariate Extreme Value Copulas*; [Tawn 1990](https://doi.org/10.1093/biomet/77.2.245), *Modelling Multivariate Extreme Value Distributions*; [Genest & Segers 2009](https://doi.org/10.1214/08-aos672), *Rank-Based Inference for Bivariate Extreme-Value Copulas*


### Pseudo-Angular Decomposition, Normalized Block Maxima, and Exponent Pushforward

`PaperLib.Probability.MultivariateExtremeValue.PseudoAngular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/PseudoAngular.lean) · 30 public theorems · 7 definitions · 890 lines

Flags: 2 formalization caveats

This module develops the pseudo-angular decomposition, componentwise normalized block maxima, and homogeneous spectral exponent pushforward measure on `Fin d → ℝ`, together with the inclusion–exclusion characterization of weak convergence to `mevMeasure H` and the elementary equivalence between pointwise sublevel convergence and multivariate regular variation:

1. **Pseudo-radius and pseudo-angle**: `pseudoRadius z = ∑ i, z i`, `pseudoAngle z = (pseudoRadius z)⁻¹ • z`, and the conditional angular probability law `condPseudoAngleLaw μ u` on `Fin d → ℝ` given `u < pseudoRadius z`.
2. **Normalized block maxima**: the componentwise normalized block-maximum law `normBlockMax μ n` and bundled `blockMaxLaw μ n : ProbabilityMeasure (Fin d → ℝ)`, with exact sublevel product identity `measureReal_normBlockMax_sublevel`.
3. **Exponent pushforward measure**: `expMeasurePush H` realizing the homogeneous spectral measure on `Fin d → ℝ` as the pushforward of `spectralIntensity H` along `(t, w) ↦ ((d : ℝ) / t) • w`, computing `expMeasurePush H {z | ∃ i, x i < z i} = ENNReal.ofReal (exponentMeasure H x)` and radial–angular product integrals over `{z | r < pseudoRadius z}`.
4. **Unit Fréchet marginal positivity & block-maxima equivalences**: `ae_pos_of_map_eq_frechetMeasure`, `pos_measure_pseudoRadius_gt_of_map_eq_frechetMeasure`, `tendsto_mevMeasure_iff_forall_sublevel`, and `tendsto_blockMaxLaw_sublevel_iff_regVar`.

**Main declarations**

- `ProbabilityTheory.AngularMeasure.toProbabilityMeasure`, `ProbabilityTheory.pseudoRadius`, `ProbabilityTheory.pseudoAngle`, `ProbabilityTheory.condPseudoAngleLaw`, `ProbabilityTheory.normBlockMax`, `ProbabilityTheory.blockMaxLaw`, `ProbabilityTheory.expMeasurePush`.
- `ProbabilityTheory.measureReal_normBlockMax_sublevel`, `ProbabilityTheory.expMeasurePush_union_gt`, `ProbabilityTheory.measureReal_expMeasurePush_union_gt`, `ProbabilityTheory.ae_nonneg_expMeasurePush`, `ProbabilityTheory.measureReal_expMeasurePush_pseudoRadius_gt`, `ProbabilityTheory.setIntegral_expMeasurePush_pseudoRadius_gt`.
- `ProbabilityTheory.ae_pos_of_map_eq_frechetMeasure`, `ProbabilityTheory.pos_measure_pseudoRadius_gt_of_map_eq_frechetMeasure`.
- `ProbabilityTheory.tendsto_mevMeasure_iff_forall_sublevel`, `ProbabilityTheory.tendsto_blockMaxLaw_sublevel_iff_regVar`.

**Literature-linked results**

- *theorem, exact match* — Homogeneous radial-angular disintegration of the exponent pushforward measure and equivalence between normalized block-maximum sublevel convergence and multivariate regular variation. (30 declarations; de Haan & Resnick 1977; Marshall & Olkin 1983; de Haan & Ferreira 2006)

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Resnick 2007](https://doi.org/10.1007/978-0-387-45024-7), *Heavy-Tail Phenomena: Probabilistic and Statistical Modeling*; [de Haan & Resnick 1977](https://doi.org/10.1007/bf00533086), *Limit Theory for Multivariate Sample Extremes*; [Marshall & Olkin 1983](https://doi.org/10.1214/aop/1176993666), *Domains of Attraction of Multivariate Extreme Value Distributions*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*


### Multivariate Regular Variation Implies Radial–Angular Spectral Convergence

`PaperLib.Probability.MultivariateExtremeValue.RegularVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/RegularVariation.lean) · 2 public theorems · 4 definitions · 1,229 lines

This module proves the forward de Haan–Resnick implication from multivariate regular variation of a coordinatewise nonnegative probability measure `μ` on `Fin d → ℝ` (`[NeZero d]`) against `exponentMeasure H` on `(0, ∞)^d` to radial tail regularity and weak convergence of the conditional pseudo-angle laws `condPseudoAngleLaw μ u` to `H`:

1. **Grid-box inclusion–exclusion**: decomposing half-open orthant grid cells `gridCell η K m` into alternating sums over `unionGt` events (`indicator_gridBox_eq_sum`, `tendsto_measureReal_gridBox`).
2. **Radial tail convergence (`tendsto_pseudoRadius_of_regVar`)**: approximating `{1 < pseudoRadius z}` from inside and outside by `gridCell` unions to prove `u * μ.real {z | u < pseudoRadius z} → d`.
3. **Conditional pseudo-angular convergence (`tendsto_condPseudoAngleLaw_of_regVar`)**: approximating bounded Lipschitz angular observables on `gridCell`s and applying the Lipschitz Portmanteau theorem to prove `condPseudoAngleLaw μ u → H`.

**Main declarations**

- `ProbabilityTheory.tendsto_pseudoRadius_of_regVar`: multivariate regular variation implies `u * μ.real {z | u < pseudoRadius z} → d`.
- `ProbabilityTheory.tendsto_condPseudoAngleLaw_of_regVar`: multivariate regular variation implies `condPseudoAngleLaw μ u → H`.

**Literature-linked results**

- *theorem, exact match* — Forward de Haan-Resnick implication from multivariate regular variation to Pareto radial tail scaling and weak convergence of conditional pseudo-angular laws. (2 declarations; de Haan & Resnick 1977; Resnick 2007)

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [Bingham, Goldie & Teugels 1987](https://doi.org/10.1017/cbo9780511721434), *Regular Variation*; [de Haan & Resnick 1977](https://doi.org/10.1007/bf00533086), *Limit Theory for Multivariate Sample Extremes*; [Resnick 2007](https://doi.org/10.1007/978-0-387-45024-7), *Heavy-Tail Phenomena: Probabilistic and Statistical Modeling*


### de Haan–Resnick (1977) Spectral Convergence Equivalence

`PaperLib.Probability.MultivariateExtremeValue.SpectralConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MultivariateExtremeValue/SpectralConvergence.lean) · 11 public theorems · 0 definitions · 876 lines

This module proves the four-way de Haan–Resnick (1977) spectral convergence equivalence on `Fin d → ℝ` (`[NeZero d]`) for nonnegative probability laws `∀ᵐ z ∂μ, ∀ i, 0 ≤ z i`, together with domain-authentic self-max-stable and sharpness witnesses:

1. **Pseudo-angular convergence to regular variation (`tendsto_regVar_of_spectral`)**: partitioning the simplex by continuity levels of the continuous angular radius `φ(w) = (sup_i w_i / x_i)⁻¹` proves regular variation of `μ` against `exponentMeasure H` on `(0, ∞)^d`.
2. **Four-way TFAE**: `tfae_blockMaxLaw_sublevel_regVar`, `tfae_deHaanResnick_spectralConvergence`, `tendsto_blockMaxLaw_iff_spectral`, and `tendsto_condPseudoAngleLaw_of_tendsto_blockMaxLaw`.
3. **Domain-authentic and sharpness witnesses**: exact block-maximum stability `normBlockMax_mevMeasure_eq`, satisfaction of all four equivalence conditions on `mevMeasure H` (`deHaanResnick_mevMeasure`), separation between `perfectDepAngularMeasure 2` and `indepAngularMeasure 2`, radial tail-scale sharpness, and a non-nonnegative coordinate counterexample demonstrating why `∀ᵐ z ∂μ, ∀ i, 0 ≤ z i` cannot be dropped.

**Main declarations**

- `ProbabilityTheory.tendsto_regVar_of_spectral`, `ProbabilityTheory.tfae_blockMaxLaw_sublevel_regVar`, `ProbabilityTheory.tfae_deHaanResnick_spectralConvergence`, `ProbabilityTheory.tendsto_blockMaxLaw_iff_spectral`, `ProbabilityTheory.tendsto_condPseudoAngleLaw_of_tendsto_blockMaxLaw`.
- `ProbabilityTheory.normBlockMax_mevMeasure_eq`, `ProbabilityTheory.blockMaxLaw_mevMeasure_eq`, `ProbabilityTheory.deHaanResnick_mevMeasure`, `ProbabilityTheory.not_tendsto_condPseudoAngleLaw_perfectDep_to_indep`, `ProbabilityTheory.exists_tendsto_condPseudoAngleLaw_not_tendsto_blockMaxLaw`, `ProbabilityTheory.exists_neg_coord_spectral_counterexample`.

**Literature-linked results**

- *theorem, exact match* — Four-way de Haan-Resnick equivalence between componentwise block-maximum weak convergence, sublevel convergence, multivariate regular variation, and radial-angular spectral convergence. (11 declarations; de Haan & Resnick 1977; Marshall & Olkin 1983; de Haan 1984)

**Sources**: [Resnick 1987](https://doi.org/10.1007/978-0-387-75953-1), *Extreme Values, Regular Variation and Point Processes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [de Haan & Resnick 1977](https://doi.org/10.1007/bf00533086), *Limit Theory for Multivariate Sample Extremes*; [Marshall & Olkin 1983](https://doi.org/10.1214/aop/1176993666), *Domains of Attraction of Multivariate Extreme Value Distributions*; [de Haan 1984](https://doi.org/10.1214/aop/1176993148), *A Spectral Representation for Max-Stable Processes*


