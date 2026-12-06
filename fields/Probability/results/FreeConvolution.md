# Free Convolution

Area `PaperLib.Probability.FreeConvolution` of DeepMind's PaperLib: 17 modules, 470 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticContinuation` | 13 | Analytic Continuation of Cauchy and Nevanlinna Transforms, Dichotomy, and Infinity Criterion |
| `Basic` | 22 | Algebraic, Scaling, Convolution Power, and Continuity API for Free Additive Convolution |
| `BoundaryInversion` | 26 | Real Boundary Points, Angular Derivatives, and Boundary Analyticity of Global Inversion |
| `CompactCumulants` | 19 | Free Cumulants of Measures, Laurent Expansions, and Cumulant Additivity |
| `CompactInfDiv` | 10 | Characterization of Compactly Supported Free Infinite Divisibility |
| `FreeSemigroup` | 26 | Free Additive Convolution Semigroups, Second Moments, and Scaling |
| `GlobalInversion` | 26 | Global Inversion of the Nevanlinna Difference Function |
| `Greenstein` | 8 | Greenstein's Analytic Continuation Theorem for Cauchy Transforms |
| `JuliaCaratheodory` | 23 | Upper Half-Plane Stolz Cones, Angular Derivatives, and Julia–Carathéodory Theory |
| `LevyKhintchine` | 39 | Bercovici–Voiculescu Free Lévy–Khintchine Representation |
| `MeasureRegularity` | 31 | Local Real-Analyticity, Analyticity at Infinity, and Meromorphicity of Measures on `ℝ` |
| `Multiplicative` | 75 | Free Multiplicative Convolution and Voiculescu's Analytic S-Transform |
| `NevanlinnaBoundary` | 12 | Non-Tangential Atom Limits and Angular Derivatives of Cauchy and Nevanlinna Transforms |
| `NevanlinnaDomain` | 36 | Inversion Domain and Boundary Profile of the Nevanlinna Difference Function |
| `NevanlinnaMeasure` | 27 | Nevanlinna Uniqueness, Three-Way Lebesgue Decomposition, and Vertical Boundary Recovery |
| `Subordination` | 24 | Belinschi–Bercovici Global Subordination and Free Additive Convolution |
| `VoiculescuTransform` | 53 | Truncated Stolz Cones, the Voiculescu Transform, and the $R$-Transform |

### Analytic Continuation of Cauchy and Nevanlinna Transforms, Dichotomy, and Infinity Criterion

`PaperLib.Probability.FreeConvolution.AnalyticContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/AnalyticContinuation.lean) · 13 public theorems · 0 definitions · 1,367 lines

This module completes Greenstein's analytic continuation theory across real intervals and at infinity:

- Explicit lower-half-plane continuation and Schwarz reflection for Cauchy and Nevanlinna transforms (`cauchyTransform_extension_eq_conj_sub`, `greenstein_nevanlinna_iff`, `nevanlinna_extension_eq_conj_add`, `nevanlinna_schwarzReflection_iff`, `cauchyTransform_analyticAt_iff_isAnalyticAt`, `nevanlinna_analyticAt_iff_isAnalyticAt`).
- Isolated-pole meromorphic dichotomy (`isMeromorphicAt_iff_cauchyTransform_dichotomy`).
- Projective-chart analyticity at infinity and sharpness counterexample (`nevanlinna_inv_analyticAt_zero_iff_isAnalyticAtInfty`, `exists_isWeaklyAnalyticAtInfty_not_isAnalyticAtInfty`).

**Main declarations**

- `ProbabilityTheory.cauchyTransform_extension_eq_conj_sub`, `ProbabilityTheory.cauchyTransform_schwarzReflection_iff`, `ProbabilityTheory.cauchyTransform_analyticAt_iff_isAnalyticAt`
- `ProbabilityTheory.greenstein_nevanlinna_iff`, `ProbabilityTheory.nevanlinna_extension_eq_conj_add`, `ProbabilityTheory.nevanlinna_schwarzReflection_iff`, `ProbabilityTheory.nevanlinna_analyticAt_iff_isAnalyticAt`
- `ProbabilityTheory.cauchyTransform_simplePole_atom`, `ProbabilityTheory.cauchyTransform_dichotomy_not_both`, `ProbabilityTheory.isMeromorphicAt_iff_cauchyTransform_dichotomy`, `ProbabilityTheory.exists_analyticOnNhd_rnDeriv_iff_cauchyTransform_dichotomy`
- `ProbabilityTheory.nevanlinna_inv_analyticAt_zero_iff_isAnalyticAtInfty`, `ProbabilityTheory.exists_isWeaklyAnalyticAtInfty_not_isAnalyticAtInfty`

**Literature-linked results**

- *theorem, exact match* — Schwarz reflection formulas and equivalence between real-analytic continuation of the Cauchy/Nevanlinna transform across an open interval and real-analyticity of the representing measure. (13 declarations; Greenstein 1960; Maassen 1992)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Greenstein 1960](https://doi.org/10.1016/0022-247x(60)90009-3), *On the analytic continuation of functions which map the upper half plane into itself*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*


### Algebraic, Scaling, Convolution Power, and Continuity API for Free Additive Convolution

`PaperLib.Probability.FreeConvolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/Basic.lean) · 22 public theorems · 1 definitions · 368 lines

This module develops the algebraic, affine/dilation, convolution-power, and weak-continuity properties of the analytic free additive convolution `freeAddConv` (`μ ⊞ ν`) on Borel probability measures on `ℝ`.

**Main declarations**

- `ProbabilityTheory.freeAddConv_comm`, `ProbabilityTheory.freeAddConv_assoc`
- `ProbabilityTheory.freeAddConv_dirac`, `ProbabilityTheory.dirac_freeAddConv`, `ProbabilityTheory.freeAddConv_map_mul`, `ProbabilityTheory.freeAddConv_map_add`, `ProbabilityTheory.freeAddConv_map_add_const`, `ProbabilityTheory.freeAddConv_map_add_const_right`
- `ProbabilityTheory.freeAddConvPow`, `ProbabilityTheory.freeAddConvPow_def`, `ProbabilityTheory.freeAddConvPow_zero`, `ProbabilityTheory.freeAddConvPow_succ`, `ProbabilityTheory.isProbabilityMeasure_freeAddConvPow`, `ProbabilityTheory.freeAddConvPow_one`, `ProbabilityTheory.freeAddConvPow_dirac`, `ProbabilityTheory.freeAddConvPow_dirac_zero`, `ProbabilityTheory.freeAddConvPow_zero_meas`, `ProbabilityTheory.freeAddConvPow_add`, `ProbabilityTheory.freeAddConvPow_mul`, `ProbabilityTheory.voiculescuTransform_freeAddConvPow`, `ProbabilityTheory.freeAddConvPow_map_mul`, `ProbabilityTheory.freeAddConvPow_map_add_const`
- `ProbabilityTheory.tendsto_cauchyTransform_freeAddConv`, `ProbabilityTheory.tendsto_freeAddConv_of_tendsto`

**Literature-linked results**

- *theorem, exact match* — Commutativity, associativity, Dirac translation equivariance, dilation scaling, and additivity of Voiculescu transforms under `⊞`. (22 declarations; Voiculescu 1986; Maassen 1992)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*


### Real Boundary Points, Angular Derivatives, and Boundary Analyticity of Global Inversion

`PaperLib.Probability.FreeConvolution.BoundaryInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/BoundaryInversion.lean) · 26 public theorems · 0 definitions · 1,469 lines

Real-boundary characterization, reciprocal angular derivatives, boundary tangency, conformality, and real-analytic equivalence for `ω = nevanlinnaGlobalInverse a b ρ` and `H = nevanlinnaDifference a b ρ` (`a ∈ ℝ`, `b > 0`, nonzero finite Borel measure `ρ` on `ℝ`).

**Main declarations**

- `ProbabilityTheory.real_boundary_tfae` and pairwise equivalences for `α ∈ ∂Ω ∩ ℝ`.
- `ProbabilityTheory.integrable_nevanlinnaBoundaryKernel_of_singularNevanlinnaIntegral_lt_top`, `ProbabilityTheory.inversionBoundaryMap_eq_integral_of_singularNevanlinnaIntegral_le`, `ProbabilityTheory.nevanlinnaDifference_ofReal_eq_integral_of_singularNevanlinnaIntegral_le`, `ProbabilityTheory.nevanlinnaDifference_hasUHPAngularDerivAt`, `ProbabilityTheory.singularNevanlinnaIntegral_le_iff_hasUHPAngularDerivAt_inversionBoundaryMap`.
- `ProbabilityTheory.hasUHPAngularDerivAt_nevanlinnaGlobalInverse`, `ProbabilityTheory.hasUHPAngularDerivAt_nevanlinnaGlobalInverse_iff`, `ProbabilityTheory.uhpLowerDilation_nevanlinnaGlobalInverse_eq`, `ProbabilityTheory.uhpLowerDilation_nevanlinnaGlobalInverse_eq_top_iff`.
- `ProbabilityTheory.tendsto_inversionHeight_div_sub_of_singularNevanlinnaIntegral_lt`, `ProbabilityTheory.nontangential_transfer_nevanlinnaDifference_iff`.
- `ProbabilityTheory.re_deriv_nevanlinnaDifference_boundary_pos`, `ProbabilityTheory.analyticAt_nevanlinnaDifference_boundary_of_mem_inversionPosSet`, `ProbabilityTheory.exists_analyticExtension_nevanlinnaGlobalInverse_of_mem_inversionPosSet`, `ProbabilityTheory.measure_eq_zero_of_subset_compl_closure_inversionPosSet`, `ProbabilityTheory.analyticOnNhd_nevanlinnaDifference_of_subset_compl_closure_inversionPosSet`, `ProbabilityTheory.exists_analyticExtension_nevanlinnaGlobalInverse_of_compl_closure_posSet`, `ProbabilityTheory.exists_analyticExtension_nevanlinnaGlobalInverse_iff_analyticAt_boundary`, `ProbabilityTheory.exists_analyticExtension_nevanlinnaDifference_iff_nevanlinnaGlobalInverse`.

**Literature-linked results**

- *theorem, exact match* — Characterization of real frontier points of the Nevanlinna inversion domain via vanishing inversion height, bounded singular Nevanlinna integral, and Julia-Carathéodory angular derivatives. (26 declarations; Belinschi & Bercovici 2007; Biane 1998)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Belinschi & Bercovici 2007](https://doi.org/10.1007/s11854-007-0013-1), *A new approach to subordination results in free probability*; [Biane 1998](https://doi.org/10.1007/pl00004363), *Processes with free increments*


### Free Cumulants of Measures, Laurent Expansions, and Cumulant Additivity

`PaperLib.Probability.FreeConvolution.CompactCumulants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/CompactCumulants.lean) · 19 public theorems · 1 definitions · 846 lines

Flags: 1 formalization caveat

This module develops real free cumulants `κ_n(μ)` for Borel measures on `ℝ`, connects them to Speicher's algebraic free cumulants on unital $C^*$-probability spaces via `PositiveLinearMap.law`, proves convergent Laurent expansions at infinity for the Cauchy and Voiculescu transforms of compactly supported probability measures, and derives the free-cumulant additivity characterization of free additive convolution `freeAddConv`.

**Main declarations**

- `ProbabilityTheory.measureFreeCumulant`, `ProbabilityTheory.measureFreeCumulant_zero`, `ProbabilityTheory.measureFreeCumulant_one`, `ProbabilityTheory.measureFreeCumulant_two`, `ProbabilityTheory.measureFreeCumulant_two_eq_variance`, `PositiveLinearMap.ofReal_measureFreeCumulant_law`, `ProbabilityTheory.abs_measureFreeCumulant_le_mul_pow`, `ProbabilityTheory.exists_pos_abs_measureFreeCumulant_le_pow`: real free cumulants of Borel measures on `ℝ`, low-order formulas, $C^*$-law compatibility, and exponential bounds under compact support.
- `ProbabilityTheory.hasSum_cauchyTransform_of_support_subset_Icc`, `ProbabilityTheory.cauchyTransform_eq_tsum_of_support_subset_Icc`, `ProbabilityTheory.voiculescuTransform_eq_tsum_measureFreeCumulant`: convergent Laurent expansions of `cauchyTransform` and `voiculescuTransform` at infinity.
- `ProbabilityTheory.eq_freeAddConv_iff_forall_measureFreeCumulant_add`, `PositiveLinearMap.law_eq_freeAddConv_iff_freeCumulant_add`, `PositiveLinearMap.law_add_eq_freeAddConv_of_isFreelyIndependent`: free-cumulant additivity criteria for `freeAddConv`.

**Literature-linked results**

- *theorem, exact match* — Moment-cumulant recursion over non-crossing partitions, additivity of free cumulants under compactly supported `⊞`, and agreement with analytic R-transform Taylor coefficients. (19 declarations; Speicher 1994; Voiculescu 1986)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*


### Characterization of Compactly Supported Free Infinite Divisibility

`PaperLib.Probability.FreeConvolution.CompactInfDiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/CompactInfDiv.lean) · 10 public theorems · 0 definitions · 1,462 lines

This module establishes the four-way equivalence characterizing compactly supported `⊞`-infinitely divisible Borel probability measures on `ℝ` via Hankel positive semidefiniteness of the shifted free cumulant sequence `m ↦ κ_{m+2}(μ)`, compactly supported representing measures `τ` for `κ_{m+2}(μ)`, and limits of second-moment-reweighted compactly supported measures (compound free Poisson moment limits), together with the $C^*$-algebra law specialization and explicit Dirac, semicircle, and symmetric Bernoulli benchmarks.

**Main declarations**

- `ProbabilityTheory.isFreeInfDiv_tfae_of_support_subset_Icc`: four-way equivalence (`List.TFAE`) between `IsFreeInfDiv μ`, `IsHankelPosSemidef (fun m ↦ measureFreeCumulant μ (m + 2))`, compactly supported moment representation `measureFreeCumulant μ (m + 2) = ∫ t ^ m ∂τ`, and compactly supported moment-limit approximation of `measureFreeCumulant μ n` for `n ≥ 2`.
- `ProbabilityTheory.isFreeInfDiv_iff_isHankelPosSemidef_of_support_subset_Icc`: equivalence of `IsFreeInfDiv μ` and Hankel positive semidefiniteness of the shifted free cumulants.
- `ProbabilityTheory.exists_compact_measure_measureFreeCumulant_eq_of_isFreeInfDiv`: existence of a compactly supported representing measure for `m ↦ measureFreeCumulant μ (m + 2)`.
- `ProbabilityTheory.exists_compoundFreePoisson_approx_of_isFreeInfDiv`: approximation of higher free cumulants by moments of compactly supported measures away from `0`.
- `ProbabilityTheory.isFreeInfDiv_of_measureFreeCumulant_eq_integral_pow`: sufficiency of a compactly supported representing measure for `IsFreeInfDiv μ`.
- `PositiveLinearMap.isFreeInfDiv_law_iff_isHankelPosSemidef`: $C^*$-algebra state law specialization of the Hankel positive semidefiniteness criterion.
- `ProbabilityTheory.measureFreeCumulant_dirac`: free cumulants of `Measure.dirac a`.
- `ProbabilityTheory.measureFreeCumulant_semicircleReal`, `ProbabilityTheory.isFreeInfDiv_semicircleReal`: free cumulants and `⊞`-infinite divisibility of the semicircle law `semicircleReal a v`.
- `ProbabilityTheory.not_isHankelPosSemidef_measureFreeCumulant_bernoulli`: failure of Hankel positive semidefiniteness for the shifted cumulants of the symmetric Bernoulli law.

**Literature-linked results**

- *theorem, exact match* — Equivalence of free infinite divisibility for compactly supported measures on `ℝ` with compound free Poisson approximation and positive semidefiniteness of the shifted cumulant Hankel matrix. (10 declarations; Speicher 1994; Bercovici & Voiculescu 1992)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Bercovici & Voiculescu 1992](https://doi.org/10.2140/pjm.1992.153.217), *Lévy-Hinčin type theorems for multiplicative and additive free convolution*


### Free Additive Convolution Semigroups, Second Moments, and Scaling

`PaperLib.Probability.FreeConvolution.FreeSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/FreeSemigroup.lean) · 26 public theorems · 1 definitions · 1,238 lines

This module develops the unique embedding of `⊞`-infinitely divisible probability measures on `ℝ` into weakly continuous free additive convolution semigroups `(μ_t)_{t ≥ 0}`, the second-moment equivalence `m_2(μ) < ∞ ↔ m_2(σ_μ) < ∞ ↔ m_2(ρ_μ) < ∞`, mean and variance formulas, and convolution and positive-dilation formulas for `(γ_μ, σ_μ)`.

**Main declarations**

- `ProbabilityTheory.freeConvSemigroup`, `ProbabilityTheory.isProbabilityMeasure_freeConvSemigroup`, `ProbabilityTheory.freeConvSemigroup_of_nonpos`, `ProbabilityTheory.freeConvSemigroup_zero`, `ProbabilityTheory.voiculescuTransform_freeConvSemigroup`, `ProbabilityTheory.isFreeInfDiv_freeConvSemigroup`, `ProbabilityTheory.freeDrift_freeConvSemigroup`, `ProbabilityTheory.freeLevyMeasure_freeConvSemigroup`, `ProbabilityTheory.freeConvSemigroup_one`, `ProbabilityTheory.freeConvSemigroup_add`, `ProbabilityTheory.tendsto_freeConvSemigroup_nhdsGT_zero`, `ProbabilityTheory.isFreeConvSemigroup_freeConvSemigroup`, `ProbabilityTheory.isFreeInfDiv_of_isFreeConvSemigroup`, `ProbabilityTheory.eq_freeConvSemigroup_of_isFreeConvSemigroup`: unique semigroup embedding.
- `ProbabilityTheory.integrable_sq_iff_integrable_sq_recipNevanlinnaMeasure`, `ProbabilityTheory.variance_eq_recipNevanlinnaMeasure`, `ProbabilityTheory.integrable_sq_tfae_of_isFreeInfDiv`, `ProbabilityTheory.integral_id_of_isFreeInfDiv`, `ProbabilityTheory.variance_of_isFreeInfDiv`: second-moment equivalence, mean, and variance.
- `ProbabilityTheory.isFreeInfDiv_freeAddConv`, `ProbabilityTheory.freeDrift_freeAddConv`, `ProbabilityTheory.freeLevyMeasure_freeAddConv`, `ProbabilityTheory.isFreeInfDiv_freeAddConvPow`, `ProbabilityTheory.freeDrift_freeAddConvPow`, `ProbabilityTheory.freeLevyMeasure_freeAddConvPow`, `ProbabilityTheory.isFreeInfDiv_map_mul`, `ProbabilityTheory.freeLevyMeasure_map_mul`, `ProbabilityTheory.freeDrift_map_mul`: convolution, power, and positive-dilation formulas.

**Literature-linked results**

- *theorem, exact match* — Semigroup homomorphism `μ_{s+t} = μ_s ⊞ μ_t`, weak continuity as `t -> 0+`, and linear scaling `φ_{μ_t}(z) = t φ_μ(z)` of the Voiculescu transform. (26 declarations; Belinschi & Bercovici 2004; Biane 1998)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Belinschi & Bercovici 2004](https://doi.org/10.1007/s00209-004-0671-y), *Atoms and regularity for measures in a partially defined free convolution semigroup*; [Biane 1998](https://doi.org/10.1007/pl00004363), *Processes with free increments*


### Global Inversion of the Nevanlinna Difference Function

`PaperLib.Probability.FreeConvolution.GlobalInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/GlobalInversion.lean) · 26 public theorems · 3 definitions · 1,160 lines

Flags: 1 formalization caveat

This module develops the global inversion theory of the Nevanlinna difference function `H(z) = a + b z - ∫ TauCeti.nevanlinnaKernel z s ∂ρ = a + b z + ∫ (1 + s z) / (z - s) ∂ρ` on the inversion domain `Ω` and its closure `closure Ω` for `a ∈ ℝ`, `b > 0`, and a nonzero finite Borel measure `ρ` on `ℝ`, following Belinschi–Bercovici (2005) and Huang–Wang (2022). It builds on the domain and boundary-height API in `PaperLib.Probability.FreeConvolution.NevanlinnaDomain` to establish the `2 b`-Lipschitz bound and biholomorphic bijection `H : Ω → ℂ⁺`, the continuous global inverse `ω : {z | 0 ≤ z.im} → closure Ω`, the strictly increasing boundary homeomorphism `h(x) = H(x + i f(x))`, and divergence of `‖ω(z)‖` at infinity.

**Main declarations**

- `ProbabilityTheory.norm_nevanlinnaDifference_sub_le`, `ProbabilityTheory.continuousOn_nevanlinnaDifference`, `ProbabilityTheory.re_nevanlinnaDifference_sub_div_pos`, `ProbabilityTheory.injOn_nevanlinnaDifference_closure`: global `2 b`-Lipschitz estimate, continuity, positive real difference quotient, and injectivity of `H` on `closure Ω`.
- `ProbabilityTheory.bijOn_nevanlinnaDifference_inversionDomain`, `ProbabilityTheory.bijOn_nevanlinnaDifference_closure`: bijectivity of `H` from `Ω` onto `ℂ⁺` and from `closure Ω` onto `{z : ℂ | 0 ≤ z.im}`.
- `ProbabilityTheory.inversionBoundaryMap`, `ProbabilityTheory.im_nevanlinnaDifference_boundary`, `ProbabilityTheory.nevanlinnaDifference_boundary_eq`, `ProbabilityTheory.continuous_inversionBoundaryMap`, `ProbabilityTheory.strictMono_inversionBoundaryMap`, `ProbabilityTheory.surjective_inversionBoundaryMap`, `ProbabilityTheory.inversionBoundaryHomeomorph`, `ProbabilityTheory.strictMono_inversionBoundaryHomeomorph_symm`: the boundary map `h(x) = H(x + i f(x))` as a strictly increasing homeomorphism `ℝ ≃ₜ ℝ`.
- `ProbabilityTheory.nevanlinnaGlobalInverse`, `ProbabilityTheory.nevanlinnaDifference_nevanlinnaGlobalInverse`, `ProbabilityTheory.nevanlinnaGlobalInverse_nevanlinnaDifference`, `ProbabilityTheory.bijOn_nevanlinnaGlobalInverse_closure`, `ProbabilityTheory.bijOn_nevanlinnaGlobalInverse_uhp`, `ProbabilityTheory.image_nevanlinnaGlobalInverse_ofReal`, `ProbabilityTheory.differentiableOn_nevanlinnaGlobalInverse`, `ProbabilityTheory.continuousOn_nevanlinnaGlobalInverse`, `ProbabilityTheory.div_le_norm_nevanlinnaGlobalInverse_sub`, `ProbabilityTheory.nevanlinnaGlobalInverse_inversionBoundaryMap`, `ProbabilityTheory.tendsto_norm_nevanlinnaGlobalInverse_atTop`: the continuous global inverse `ω`, its holomorphic and boundary bijection properties, lower Lipschitz bound, and growth at infinity.

**Literature-linked results**

- *theorem, exact match* — Bijectivity and holomorphic inverse properties on `ℂ⁺`, continuous extension to the closed upper half-plane, and topological homeomorphism of the boundary curve. (26 declarations; Belinschi & Bercovici 2007; Biane 1998)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Belinschi & Bercovici 2007](https://doi.org/10.1007/s11854-007-0013-1), *A new approach to subordination results in free probability*; [Biane 1998](https://doi.org/10.1007/pl00004363), *Processes with free increments*


### Greenstein's Analytic Continuation Theorem for Cauchy Transforms

`PaperLib.Probability.FreeConvolution.Greenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/Greenstein.lean) · 8 public theorems · 0 definitions · 1,213 lines

This module proves Greenstein's analytic continuation criterion for the Cauchy transform `cauchyTransform ν` across a real open interval `(a, b)` in terms of a nonnegative real-analytic Lebesgue density `p` (`AnalyticOnNhd ℝ p (Ioo a b)`).

**Main declarations**

- `ProbabilityTheory.integrable_inv_sub_of_im_ne_zero`: integrability of `t ↦ (z - t)⁻¹` against a finite Borel measure on `ℝ` whenever `z.im ≠ 0`.
- `ProbabilityTheory.cauchyTransform_add_measure`: additivity of `cauchyTransform` in the measure off the real axis.
- `ProbabilityTheory.eqOn_of_preconnected_of_real_Ioo`: identity principle for complex-analytic functions on a preconnected domain agreeing on a real open subinterval.
- `ProbabilityTheory.analyticOnNhd_upperHalfPlane_union`: analytic gluing across `ℂ⁺ ∪ V`.
- `ProbabilityTheory.exists_analyticOnNhd_complex_extension`: conjugation-equivariant complex analytic extension of a real-analytic function on an open real interval.
- `ProbabilityTheory.analyticOnNhd_cauchyTransform_compl_Ioo`: analyticity of `cauchyTransform (ν.restrict (Ioo c d)ᶜ)` on the open disk with real diameter `(c, d)`.
- `ProbabilityTheory.local_cauchyTransform_extension`: local analytic continuation of `cauchyTransform ν` across a real-analytic density interval with the explicit lower-half-plane jump formula.
- `ProbabilityTheory.greenstein_cauchyTransform_iff`: `cauchyTransform ν` extends analytically across `(a, b)` into `ℂ⁻` iff `ν.restrict (Ioo a b)` has a real-analytic Lebesgue density on `(a, b)`.

**Literature-linked results**

- *theorem, exact match* — Greenstein's theorem characterizing analytic continuation of upper-half-plane self-maps and Cauchy transforms across real intervals `(a, b)`. (8 declarations; Greenstein 1960)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Greenstein 1960](https://doi.org/10.1016/0022-247x(60)90009-3), *On the analytic continuation of functions which map the upper half plane into itself*


### Upper Half-Plane Stolz Cones, Angular Derivatives, and Julia–Carathéodory Theory

`PaperLib.Probability.FreeConvolution.JuliaCaratheodory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/JuliaCaratheodory.lean) · 23 public theorems · 7 definitions · 1,048 lines

Boundary regularity and non-tangential curve transfer for holomorphic self-maps of the open upper half-plane `ℂ⁺ = UpperHalfPlane.upperHalfPlaneSet`:

**Main declarations**

- `Complex.uhpCone`: the upper half-plane Stolz cone `{z : ℂ | 0 < z.im ∧ |z.re - α| < δ * z.im}` at boundary point `α : ℝ` with aperture `δ : ℝ`.
- `Complex.uhpNontangentialFilter`: the non-tangential approach filter `⨆ δ > 0, 𝓝[uhpCone α δ] (α : ℂ)` at `α : ℝ` (with closed-aperture cone equivalence `Complex.uhpNontangentialFilter_eq_iSup_le` and vertical specialization `Filter.Tendsto.uhpVertical`).
- `Complex.HasUHPAngularDerivAt`: upper half-plane angular derivative predicate asserting `(f z - L) / (z - α) → c` along `uhpNontangentialFilter α` for `α, L : ℝ` and `c : ℂ` (with uniqueness lemmas and witnesses `Complex.hasUHPAngularDerivAt_id` and `Complex.not_hasUHPAngularDerivAt_add_I`).
- `Complex.uhpLowerDilation`: the unrestricted lower dilation limit `liminf_{z → α, z ∈ ℂ⁺} ENNReal.ofReal ((f z).im / z.im)` valued in `ℝ≥0∞`.
- `Complex.tendsto_uhpCone_of_quotient_pos`: non-tangential curve transfer showing that if `γ(t) → α` (`t → 1⁻`) within a Stolz cone, `Im f(γ(t)) > 0`, and `(f(γ(t)) - L) / (γ(t) - α) → c > 0`, then `f(γ(t))` eventually stays in a Stolz cone at `L` and converges to `L`.
- `Complex.uhp_julia_caratheodory_iff`: the upper half-plane Julia–Carathéodory theorem characterizing `uhpLowerDilation f α < ⊤` by the existence of `L : ℝ` and `c > 0` with `HasUHPAngularDerivAt f α L c`.
- `Complex.HasUHPAngularDerivAt.eq_uhpLowerDilation`: quantitative identification of the angular derivative with `uhpLowerDilation f α` and the non-tangential limit of `deriv f`.
- `Complex.uhpLowerDilation_eq_top_iff_of_vertical`, `Complex.uhpLowerDilation_eq_top_iff`: infinite angular derivative dichotomy `uhpLowerDilation f α = ⊤ ↔ ‖(f z - L) / (z - α)‖ → +∞` along `uhpNontangentialFilter α`.

**Literature-linked results**

- *theorem, exact match* — Upper-half-plane Julia-Carathéodory theorem equating finiteness of `uhpLowerDilation` at a real boundary point with existence of a positive real nontangential angular derivative. (23 declarations; Belinschi & Bercovici 2007; Maassen 1992)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Belinschi & Bercovici 2007](https://doi.org/10.1007/s11854-007-0013-1), *A new approach to subordination results in free probability*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*


### Bercovici–Voiculescu Free Lévy–Khintchine Representation

`PaperLib.Probability.FreeConvolution.LevyKhintchine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/LevyKhintchine.lean) · 39 public theorems · 6 definitions · 1,417 lines

Flags: 1 formalization caveat

This module develops the Bercovici–Voiculescu characterization of `⊞`-infinitely divisible Borel probability measures on `ℝ`, the free Lévy–Khintchine representation `(γ_μ, σ_μ)` and extended Voiculescu transform `φ_μ` on `ℂ⁺`, and global extension and regularity (`μ.scPart = 0`, at most one atom) for `⊞`-infinitely divisible laws, together with the definition and basic API of weakly continuous free additive convolution semigroups.

**Main declarations**

- `ProbabilityTheory.IsFreeInfDiv`, `ProbabilityTheory.isFreeInfDiv_def`, `ProbabilityTheory.isFreeInfDiv_iff`, `ProbabilityTheory.not_isFreeInfDiv_zero`, `ProbabilityTheory.isFreeInfDiv_dirac`, `ProbabilityTheory.not_isFreeInfDiv_bernoulli`: `⊞`-infinite divisibility and positive/negative witnesses.
- `ProbabilityTheory.IsFreeConvSemigroup`, `ProbabilityTheory.isFreeConvSemigroup_def`, `ProbabilityTheory.isFreeConvSemigroup_iff`, `ProbabilityTheory.isFreeConvSemigroup_dirac_mul`, `ProbabilityTheory.not_isFreeConvSemigroup_const`: weakly continuous `⊞`-convolution semigroups and witnesses.
- `ProbabilityTheory.isFreeInfDiv_tfae`, `ProbabilityTheory.isFreeInfDiv_iff_exists_analytic_voiculescuTransform`, `ProbabilityTheory.isFreeInfDiv_iff_exists_freeLevyKhintchine`: Bercovici–Voiculescu characterizations of `IsFreeInfDiv`.
- `ProbabilityTheory.freeDrift`, `ProbabilityTheory.freeLevyMeasure`, `ProbabilityTheory.freePhi`, `ProbabilityTheory.isFiniteMeasure_freeLevyMeasure`, `ProbabilityTheory.freeDrift_of_not_isFreeInfDiv`, `ProbabilityTheory.freeLevyMeasure_of_not_isFreeInfDiv`, `ProbabilityTheory.freePhi_of_not_isFreeInfDiv`, `ProbabilityTheory.freeDrift_dirac`, `ProbabilityTheory.freeLevyMeasure_dirac`, `ProbabilityTheory.freePhi_dirac`, `ProbabilityTheory.freeLevyMeasure_eq_zero_iff`, `ProbabilityTheory.exists_isFreeInfDiv_with_freeLevyKhintchine`, `ProbabilityTheory.eq_freeDrift_and_freeLevyMeasure_of_voiculescuTransform_eq`, `ProbabilityTheory.differentiableOn_freePhi`, `ProbabilityTheory.im_freePhi_nonpos`, `ProbabilityTheory.voiculescuTransform_eq_freePhi`, `ProbabilityTheory.voiculescuTransform_eq_freeLevyKhintchine`: free Lévy–Khintchine parameters, uniqueness, realization, and `φ_μ` on `ℂ⁺`.
- `ProbabilityTheory.recipCauchyTransform_eq_nevanlinnaGlobalInverse_of_isFreeInfDiv`, `ProbabilityTheory.nevanlinnaGlobalInverse_extension_of_isFreeInfDiv`, `ProbabilityTheory.injOn_recipCauchyTransform_of_isFreeInfDiv`, `ProbabilityTheory.recipCauchyTransform_add_freePhi_of_isFreeInfDiv`, `ProbabilityTheory.scPart_eq_zero_of_isFreeInfDiv`, `ProbabilityTheory.subsingleton_atoms_of_isFreeInfDiv`: global extension of `F_μ` and regularity.

**Literature-linked results**

- *theorem, exact match* — Bercovici-Voiculescu free Lévy-Khintchine theorem establishing the bijection between freely infinitely divisible probability measures on `ℝ` and Nevanlinna pairs `(γ, σ)`. (39 declarations; Bercovici & Voiculescu 1992; Maassen 1992)

**Sources**: [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Bercovici & Voiculescu 1992](https://doi.org/10.2140/pjm.1992.153.217), *Lévy-Hinčin type theorems for multiplicative and additive free convolution*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*


### Local Real-Analyticity, Analyticity at Infinity, and Meromorphicity of Measures on `ℝ`

`PaperLib.Probability.FreeConvolution.MeasureRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/MeasureRegularity.lean) · 31 public theorems · 4 definitions · 689 lines

This module defines local real-analyticity, exterior and projective-chart analyticity at infinity, and local meromorphicity for Borel measures on `ℝ`, together with their open-neighborhood, inversion-pushforward, punctured-restriction, and Lebesgue-decomposition characterizations:

1. **Analyticity at finite points**:
- `MeasureTheory.Measure.IsAnalyticAt`: local Lebesgue absolute continuity on an open interval around `s` with a nonnegative real-analytic density, characterized on arbitrary open neighborhoods via `MeasureTheory.Measure.isAnalyticAt_iff` and closed under finite scaling and addition (`MeasureTheory.Measure.IsAnalyticAt.smul`, `MeasureTheory.Measure.IsAnalyticAt.add`), with open analyticity locus `MeasureTheory.Measure.isOpen_isAnalyticAt`.
2. **Weak exterior vs. projective-chart analyticity at infinity**:
- `MeasureTheory.Measure.IsWeaklyAnalyticAtInfty`: Lebesgue absolute continuity on `{s : ℝ | R < |s|}` (`R > 0`) with a nonnegative real-analytic density.
- `MeasureTheory.Measure.IsAnalyticAtInfty`: analyticity at `0` of the inverted punctured measure `(ρ.restrict {0}ᶜ).map Inv.inv`, equivalent to an exterior density of the form `s ↦ q s⁻¹ / s ^ 2` for `q` nonnegative and real-analytic near `0` (`MeasureTheory.Measure.isAnalyticAtInfty_iff_exists_density`), implying `MeasureTheory.Measure.IsWeaklyAnalyticAtInfty` (`MeasureTheory.Measure.IsAnalyticAtInfty.isWeaklyAnalyticAtInfty`) and satisfied by every bounded-support measure (`MeasureTheory.Measure.isAnalyticAtInfty_of_isBounded_support`).
3. **Meromorphicity at finite points**:
- `MeasureTheory.Measure.IsMeromorphicAt`: local decomposition on `(a, b) ∋ s` into `ρ {s} • Measure.dirac s` plus a nonnegative real-analytic Lebesgue density, equivalent to `(ρ.restrict {s}ᶜ).IsAnalyticAt s` (`MeasureTheory.Measure.isMeromorphicAt_iff_restrict_compl_singleton`) and, for finite measures, to the singular-part and Radon–Nikodym condition (`MeasureTheory.Measure.isMeromorphicAt_iff_lebesgue_decomposition`).

**Main declarations**

- `MeasureTheory.Measure.IsAnalyticAt`, `MeasureTheory.Measure.isAnalyticAt_def`, `MeasureTheory.Measure.isAnalyticAt_iff`
- `MeasureTheory.Measure.isAnalyticAt_of_notMem_support`, `MeasureTheory.Measure.isAnalyticAt_zero`, `MeasureTheory.Measure.isAnalyticAt_volume`, `MeasureTheory.Measure.IsAnalyticAt.measure_singleton_eq_zero`, `MeasureTheory.Measure.not_isAnalyticAt_dirac`, `MeasureTheory.Measure.IsAnalyticAt.smul`, `MeasureTheory.Measure.IsAnalyticAt.add`, `MeasureTheory.Measure.isOpen_isAnalyticAt`
- `MeasureTheory.Measure.IsWeaklyAnalyticAtInfty`, `MeasureTheory.Measure.isWeaklyAnalyticAtInfty_def`, `MeasureTheory.Measure.isWeaklyAnalyticAtInfty_iff`, `MeasureTheory.Measure.isWeaklyAnalyticAtInfty_zero`, `MeasureTheory.Measure.isWeaklyAnalyticAtInfty_volume`, `MeasureTheory.Measure.not_isWeaklyAnalyticAtInfty_sum_dirac`
- `MeasureTheory.Measure.IsAnalyticAtInfty`, `MeasureTheory.Measure.isAnalyticAtInfty_def`, `MeasureTheory.Measure.isAnalyticAtInfty_iff_exists_density`, `MeasureTheory.Measure.IsAnalyticAtInfty.isWeaklyAnalyticAtInfty`, `MeasureTheory.Measure.isAnalyticAtInfty_of_isBounded_support`, `MeasureTheory.Measure.isAnalyticAtInfty_zero`, `MeasureTheory.Measure.isAnalyticAtInfty_dirac`, `MeasureTheory.Measure.not_isAnalyticAtInfty_volume`
- `MeasureTheory.Measure.IsMeromorphicAt`, `MeasureTheory.Measure.isMeromorphicAt_def`, `MeasureTheory.Measure.IsAnalyticAt.isMeromorphicAt`, `MeasureTheory.Measure.isMeromorphicAt_zero`, `MeasureTheory.Measure.isMeromorphicAt_volume`, `MeasureTheory.Measure.isMeromorphicAt_dirac`, `MeasureTheory.Measure.IsMeromorphicAt.exists_Ioo_measure_singleton_eq_zero`, `MeasureTheory.Measure.isMeromorphicAt_iff_restrict_compl_singleton`, `MeasureTheory.Measure.isMeromorphicAt_iff_lebesgue_decomposition`, `MeasureTheory.Measure.not_isMeromorphicAt_sum_dirac`

**Literature-linked results**

- *theorem, close match* — Local Lebesgue-density representations, absence of atoms on real-analytic intervals, and meromorphic continuation properties. (31 declarations; Belinschi & Bercovici 2004; Greenstein 1960)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Belinschi & Bercovici 2004](https://doi.org/10.1007/s00209-004-0671-y), *Atoms and regularity for measures in a partially defined free convolution semigroup*; [Greenstein 1960](https://doi.org/10.1016/0022-247x(60)90009-3), *On the analytic continuation of functions which map the upper half plane into itself*


### Free Multiplicative Convolution and Voiculescu's Analytic S-Transform

`PaperLib.Probability.FreeConvolution.Multiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/Multiplicative.lean) · 75 public theorems · 9 definitions · 1,474 lines

Flags: 3 formalization caveats

For compactly supported Borel probability measures `μ` and `ν` on `[0, ∞)` (`ProbabilityTheory.IsCompactNonnegProbMeasure`), this module constructs their free multiplicative convolution `ProbabilityTheory.freeMultConv μ ν` (`μ ⊠ ν`), iterated powers `ProbabilityTheory.freeMultConvPow μ n`, analytic transform `ProbabilityTheory.psiTransform` and local inverse `ProbabilityTheory.psiInvTransform`, and Voiculescu's `S`-transform `ProbabilityTheory.sTransform`. Existence on `[0, 1]` uses the tracial algebraic free product state (`TauCeti.freeProductPositiveFunctional`) on `C(unitInterval, ℂ)` and Hausdorff's moment theorem (`TauCeti.hausdorffMeasure`). Every declaration is proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.measureMomentSeries`: formal power series `∑_{n ≥ 0} (∫ x^n dμ) X^n`.
- `ProbabilityTheory.freeMultConv`, `ProbabilityTheory.freeMultConvPow`: free multiplicative convolution `μ ⊠ ν` and `n`-fold power, with support bounds, moment characterization, commutativity, associativity, and Dirac/scaling laws.
- `ProbabilityTheory.psiTransform`, `ProbabilityTheory.psiInvTransform`, `ProbabilityTheory.sTransform`: analytic `ψ`, `ψ⁻¹`, and `S`-transforms, formal `sSeries` bridge, multiplicativity, local characterization, measure uniqueness, and Bernoulli evaluation.

**Literature-linked results**

- *theorem, exact match* — Commutativity, associativity, and multiplicativity `S_{μ ⊠ ν}(w) = S_μ(w) S_ν(w)` of Voiculescu's `S`-transform for compactly supported nonnegative measures with positive mean. (75 declarations; Nica & Speicher 1996; Bercovici & Voiculescu 1992)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Nica & Speicher 1996](https://doi.org/10.1353/ajm.1996.0034), *On the multiplication of free N-tuples of noncommutative random variables*; [Bercovici & Voiculescu 1992](https://doi.org/10.2140/pjm.1992.153.217), *Lévy-Hinčin type theorems for multiplicative and additive free convolution*


### Non-Tangential Atom Limits and Angular Derivatives of Cauchy and Nevanlinna Transforms

`PaperLib.Probability.FreeConvolution.NevanlinnaBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/NevanlinnaBoundary.lean) · 12 public theorems · 0 definitions · 754 lines

This module develops the non-tangential atom limit formula and Proposition 2.1 / Corollary 2.3 angular-derivative criteria for Cauchy transforms `cauchyTransform ν` and Nevanlinna forms.

**Main declarations**

- `ProbabilityTheory.tendsto_sub_mul_cauchyTransform_nontangential`: `(z - s) G_μ(z) → μ({s})`.
- `ProbabilityTheory.liminf_lintegral_inv_norm_sq_eq`, `ProbabilityTheory.tendsto_lintegral_inv_norm_sq_nontangential`.
- `ProbabilityTheory.cauchyTransform_angularDeriv_iff`, `ProbabilityTheory.nevanlinna_angularDeriv_iff`, `ProbabilityTheory.singleton_pos_iff_recipCauchyTransform`, `ProbabilityTheory.recipNevanlinnaMeasure_singleton_pos_iff`.

**Literature-linked results**

- *theorem, exact match* — Nontangential limit `(x - z) G_μ(z) -> μ({x})` recovering point masses and Fatou-Nevanlinna nontangential limits of `∫ |s - z|^{-2} dμ(s)`. (12 declarations; Maassen 1992; Belinschi & Bercovici 2007)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*; [Belinschi & Bercovici 2007](https://doi.org/10.1007/s11854-007-0013-1), *A new approach to subordination results in free probability*


### Inversion Domain and Boundary Profile of the Nevanlinna Difference Function

`PaperLib.Probability.FreeConvolution.NevanlinnaDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/NevanlinnaDomain.lean) · 36 public theorems · 7 definitions · 753 lines

Flags: 1 formalization caveat

This module defines the Nevanlinna difference function `H(z) = a + b z - ∫ TauCeti.nevanlinnaKernel z s ∂ρ = a + b z + ∫ (1 + s z) / (z - s) ∂ρ` on `ℂ⁺` for `a ∈ ℝ`, `b > 0`, and a nonzero finite Borel measure `ρ` on `ℝ`, together with its associated Poisson–Nevanlinna integral `ℐ_x(y)`, singular Nevanlinna integral `g(x)`, boundary height profile `f(x)`, positivity set `V`, and inversion domain `Ω`, following Belinschi–Bercovici (2005) and Huang–Wang (2022). It establishes the monotonicity, boundary limits, and vanishing criterion for `ℐ_x(y)` and `g(x)`, the continuity of `f` and lower semicontinuity of `g`, and the epigraph, boundary, homeomorphism, and connectedness structure of `Ω`.

**Main declarations**

- `ProbabilityTheory.nevanlinnaDifference`, `ProbabilityTheory.poissonNevanlinnaIntegral`, `ProbabilityTheory.singularNevanlinnaIntegral`: the Nevanlinna difference `H(z)`, the Poisson–Nevanlinna integral `ℐ_x(y)`, and the singular Nevanlinna integral `g(x)`.
- `ProbabilityTheory.inversionHeight`, `ProbabilityTheory.inversionPosSet`, `ProbabilityTheory.inversionDomain`: the boundary height profile `f(x)`, its positivity set `V`, and the inversion domain `Ω`.
- `ProbabilityTheory.im_nevanlinnaDifference`, `ProbabilityTheory.differentiableOn_nevanlinnaDifference`: imaginary-part identity and holomorphy of `H` on `ℂ⁺`.
- `ProbabilityTheory.continuousOn_poissonNevanlinnaIntegral`, `ProbabilityTheory.strictAntiOn_poissonNevanlinnaIntegral`, `ProbabilityTheory.tendsto_poissonNevanlinnaIntegral_atTop`, `ProbabilityTheory.tendsto_poissonNevanlinnaIntegral_nhdsGT_zero`, `ProbabilityTheory.singularNevanlinnaIntegral_eq_iSup`, `ProbabilityTheory.singularNevanlinnaIntegral_pos`, `ProbabilityTheory.measure_Ioo_eq_zero_of_iSup_singularNevanlinnaIntegral_lt_top`: continuity, monotonicity, boundary limits, positivity, and vanishing criterion for `ℐ_x(y)` and `g(x)`.
- `ProbabilityTheory.poissonNevanlinnaIntegral_inversionHeight`, `ProbabilityTheory.inversionPosSet_eq`, `ProbabilityTheory.lowerSemicontinuous_singularNevanlinnaIntegral`, `ProbabilityTheory.continuous_inversionHeight`: regularity and level-set properties of `f` and `g`.
- `ProbabilityTheory.inversionDomain_eq`, `ProbabilityTheory.isOpen_inversionDomain`, `ProbabilityTheory.closure_inversionDomain_eq`, `ProbabilityTheory.frontier_inversionDomain_eq`, `ProbabilityTheory.inversionDomainHomeomorphUHP`, `ProbabilityTheory.isConnected_inversionDomain`: epigraph characterization, topology, homeomorphism to `ℂ⁺`, and connectedness of `Ω`.

**Literature-linked results**

- *theorem, exact match* — Strict monotonicity of the Poisson-Nevanlinna integral in `y > 0`, continuity of the height function `f`, and conformal bijection of `nevanlinnaDifference` from `inversionDomain` onto `ℂ⁺`. (36 declarations; Biane 1998; Belinschi & Bercovici 2007)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Biane 1998](https://doi.org/10.1007/pl00004363), *Processes with free increments*; [Belinschi & Bercovici 2007](https://doi.org/10.1007/s11854-007-0013-1), *A new approach to subordination results in free probability*


### Nevanlinna Uniqueness, Three-Way Lebesgue Decomposition, and Vertical Boundary Recovery

`PaperLib.Probability.FreeConvolution.NevanlinnaMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/NevanlinnaMeasure.lean) · 27 public theorems · 5 definitions · 963 lines

This module develops three foundational measure-theoretic and complex-analytic ingredients for analytic free probability on the upper half-plane `ℂ⁺`:

1. **Uniqueness of Nevanlinna representations and the $F$-representing measure**: canonical extraction and uniqueness of `(a, b, ρ)` for Pick functions on `ℂ⁺`, together with the $F$-representing measure `ρ_ν` of a Borel probability measure `ν` on `ℝ` and its Dirac rigidity criteria.
2. **Three-way Lebesgue decomposition on `ℝ`**: decomposition `μ = μ.acPart + μ.scPart + μ.ppPart` of a finite Borel measure on `ℝ` into pairwise mutually singular absolutely continuous, singular continuous, and pure point parts.
3. **Vertical boundary recovery of Cauchy transforms**: Besicovitch differentiation of the Poisson integral `-Im G_μ(x + i η) / π` recovering `(dμ / dλ)(x)` almost everywhere and concentrating `μ.singularPart volume` on the vertical blowup locus `{-Im G_μ(x + i η) → +∞}`.

**Main declarations**

- `ProbabilityTheory.nevanlinna_eq_sub_cauchyTransform`: algebraic rewrite of a Nevanlinna representation in terms of `cauchyTransform`.
- `ProbabilityTheory.nevanlinna_shift_eq_re`, `ProbabilityTheory.nevanlinna_slope_tendsto`, `ProbabilityTheory.nevanlinna_unique_of_eq`: parameter recovery (`a = Re F(i)`, `F(i y) / (i y) → b`) and uniqueness of `(a, b, ρ)` on `ℂ⁺`.
- `ProbabilityTheory.exists_nevanlinna_of_pick`, `ProbabilityTheory.existsUnique_nevanlinna_of_pick`: existence and uniqueness of the Nevanlinna representation of a holomorphic Pick function on `ℂ⁺`.
- `ProbabilityTheory.recipShift`, `ProbabilityTheory.recipNevanlinnaMeasure`, `ProbabilityTheory.recipCauchyTransform_eq_nevanlinna`, `ProbabilityTheory.recipCauchyTransform_eq_sub_cauchyTransform`, `ProbabilityTheory.eq_recipNevanlinnaMeasure_of_nevanlinna`: the real shift `Re F_ν(i)` and unique finite $F$-representing measure `ρ_ν` of `recipCauchyTransform ν`.
- `ProbabilityTheory.recipNevanlinnaMeasure_eq_zero_iff`, `ProbabilityTheory.exists_im_recipCauchyTransform_eq_im_iff`: characterizations of Dirac point masses via `ρ_ν = 0` and equality `Im F_ν(z) = Im z` at a point of `ℂ⁺`.
- `MeasureTheory.Measure.acPart`, `MeasureTheory.Measure.scPart`, `MeasureTheory.Measure.ppPart`, `MeasureTheory.Measure.acPart_add_scPart_add_ppPart`: the three-way Lebesgue decomposition of a finite Borel measure on `ℝ`, together with atomlessness, mutual singularity, and finite singular support lemmas.
- `ProbabilityTheory.ae_tendsto_neg_im_cauchyTransform_div_pi`: vertical boundary limit `-Im G_μ(x + i η) / π → (μ.rnDeriv volume x).toReal` as `η → 0⁺` for `volume`-a.e. `x : ℝ`.
- `ProbabilityTheory.singularPart_compl_infinite_im_cauchyTransform_eq_zero`: concentration of `μ.singularPart volume` on `{x : ℝ | -Im G_μ(x + i η) → +∞}`.

**Literature-linked results**

- *theorem, exact match* — Maassen's reciprocal Cauchy representation `F_μ(z) = z - a + ∫ (s - z)^{-1} dρ_μ(s)` for finite-variance probability measures and canonical three-part Lebesgue decomposition. (27 declarations; Maassen 1992; Bercovici & Voiculescu 1992)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*; [Bercovici & Voiculescu 1992](https://doi.org/10.2140/pjm.1992.153.217), *Lévy-Hinčin type theorems for multiplicative and additive free convolution*


### Belinschi–Bercovici Global Subordination and Free Additive Convolution

`PaperLib.Probability.FreeConvolution.Subordination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/Subordination.lean) · 24 public theorems · 7 definitions · 1,447 lines

This module constructs the Belinschi–Bercovici global subordination functions `freeSubordLeft`, `freeSubordRight` and the analytic free additive convolution `freeAddConv` on Borel probability measures on `ℝ`, proving the subordination equations and Voiculescu transform linearization `φ_{μ ⊞ ν} = φ_μ + φ_ν`.

**Main declarations**

- `ProbabilityTheory.freeSubordLeft`, `ProbabilityTheory.freeSubordRight`, `ProbabilityTheory.freeAddConv`, `ProbabilityTheory.isProbabilityMeasure_freeAddConv`: global subordination maps and `μ ⊞ ν`.
- `ProbabilityTheory.differentiableOn_freeSubordLeft`, `ProbabilityTheory.differentiableOn_freeSubordRight`, `ProbabilityTheory.im_freeSubordLeft_ge`, `ProbabilityTheory.im_freeSubordRight_ge`, `ProbabilityTheory.tendsto_freeSubordLeft_div_mul_I`, `ProbabilityTheory.tendsto_freeSubordRight_div_mul_I`, `ProbabilityTheory.eq_freeSubord_of_props`.
- `ProbabilityTheory.recipCauchyTransform_freeAddConv_eq_add_sub`, `ProbabilityTheory.recipCauchyTransform_freeAddConv_eq_left`, `ProbabilityTheory.recipCauchyTransform_freeAddConv_eq_right`.
- `ProbabilityTheory.voiculescuTransform_freeAddConv`, `ProbabilityTheory.eq_freeAddConv_of_voiculescuTransform_eq`, `ProbabilityTheory.freeAddConv_dirac_zero_left`, `ProbabilityTheory.freeAddConv_dirac_zero_right`.

**Literature-linked results**

- *theorem, exact match* — Analytic subordination identities `F_{μ ⊞ ν}(z) = F_μ(ω_1(z)) = F_ν(ω_2(z))` and `ω_1(z) + ω_2(z) = z + F_{μ ⊞ ν}(z)` on `ℂ⁺`. (24 declarations; Biane 1998; Belinschi & Bercovici 2007)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Biane 1998](https://doi.org/10.1007/pl00004363), *Processes with free increments*; [Belinschi & Bercovici 2007](https://doi.org/10.1007/s11854-007-0013-1), *A new approach to subordination results in free probability*


### Truncated Stolz Cones, the Voiculescu Transform, and the $R$-Transform

`PaperLib.Probability.FreeConvolution.VoiculescuTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeConvolution/VoiculescuTransform.lean) · 53 public theorems · 4 definitions · 1,163 lines

Flags: 2 formalization caveats

This module develops truncated Stolz cones at infinity in the complex upper half-plane, non-tangential cone asymptotics and univalence of the reciprocal Cauchy transform `F_ν`, Voiculescu's analytic right inverse `F_ν⁻¹`, the Voiculescu transform `φ_ν(z) = F_ν⁻¹(z) - z`, and the free $R$-transform `R_ν(z) = φ_ν(1 / z)` for Borel probability measures on `ℝ`.

**Main declarations**

- `ProbabilityTheory.uhpTruncCone`: truncated Stolz cones `Γ_{α, β} = {z : ℂ | β < Im z ∧ |Re z| < α * Im z}`, with openness, convexity, monotonicity, reflection symmetry (`ProbabilityTheory.neg_conj_mem_uhpTruncCone_iff`), nonemptiness (`ProbabilityTheory.uhpTruncCone_nonempty`), and emptiness guard (`ProbabilityTheory.uhpTruncCone_eq_empty_of_nonpos`).
- `ProbabilityTheory.tendsto_mul_cauchyTransform_uhpTruncCone`, `ProbabilityTheory.tendsto_recipCauchyTransform_div_uhpTruncCone`, `ProbabilityTheory.tendsto_selfEnergy_div_uhpTruncCone`, `ProbabilityTheory.tendsto_deriv_selfEnergy_uhpTruncCone`, `ProbabilityTheory.injOn_recipCauchyTransform_uhpTruncCone`: cone asymptotics of `G_ν`, `F_ν`, `K_ν`, and `K_ν'`, and univalence of `F_ν` on sufficiently high truncated Stolz cones.
- `ProbabilityTheory.recipCauchyInv`, `ProbabilityTheory.voiculescuTransform`, `ProbabilityTheory.rTransform`: canonical right inverse `F_ν⁻¹`, Voiculescu transform `φ_ν(z) = F_ν⁻¹(z) - z`, and free $R$-transform `R_ν(z) = φ_ν(1 / z)`.
- `ProbabilityTheory.existsUnique_recipCauchyTransform_eq_uhpTruncCone`, `ProbabilityTheory.recipCauchyTransform_recipCauchyInv`, `ProbabilityTheory.recipCauchyInv_recipCauchyTransform`, `ProbabilityTheory.differentiableOn_recipCauchyInv`, `ProbabilityTheory.differentiableOn_voiculescuTransform`: existence, uniqueness, right- and left-inverse identities, and holomorphicity on truncated Stolz cones.
- `ProbabilityTheory.im_voiculescuTransform_nonpos`, `ProbabilityTheory.tendsto_recipCauchyInv_div_uhpTruncCone`, `ProbabilityTheory.voiculescuTransform_div_tendsto_zero`: half-plane inequality `Im φ_ν(z) ≤ 0` and cone asymptotics `F_ν⁻¹(z) / z → 1` and `φ_ν(z) / z → 0`.
- `ProbabilityTheory.voiculescuTransform_eq_of_recipCauchyTransform_comp_eq`, `ProbabilityTheory.Measure.ext_of_voiculescuTransform_imag`: characterization of `φ_ν` via holomorphic right inverses and uniqueness of probability measures from `φ_ν` along the positive imaginary axis.
- `ProbabilityTheory.exists_cone_recipCauchyInv_of_isTightMeasureSet`, `ProbabilityTheory.tendsto_voiculescuTransform_of_tendsto`: uniform cone control across tight families of probability measures and continuity of `φ_ν` under weak convergence.
- `ProbabilityTheory.cauchyTransform_conj`, `ProbabilityTheory.recipCauchyTransform_conj`, `ProbabilityTheory.recipCauchyInv_dirac`, `ProbabilityTheory.voiculescuTransform_dirac`, `ProbabilityTheory.voiculescuTransform_map_add_const`, `ProbabilityTheory.voiculescuTransform_map_mul_pos`, `ProbabilityTheory.voiculescuTransform_map_mul_neg`: Schwarz reflection, Dirac evaluation, translation covariance, and positive/negative dilation covariance.

**Literature-linked results**

- *theorem, exact match* — Existence and holomorphicity of `F_ν⁻¹` on truncated Stolz cones for arbitrary probability measures on `ℝ`, asymptotic `o(|z|)` growth, and additivity characterizing free convolution. (53 declarations; Voiculescu 1986; Maassen 1992; Bercovici & Voiculescu 1992)

**Sources**: [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*; [Bercovici & Voiculescu 1992](https://doi.org/10.2140/pjm.1992.153.217), *Lévy-Hinčin type theorems for multiplicative and additive free convolution*


