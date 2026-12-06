# Equidistribution

Area `PaperLib.NumberTheory.Equidistribution` of DeepMind's PaperLib: 46 modules, 1,446 public theorems, 230 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicRootEnergy` | 20 | Algebraic-Root Mahler/Discriminant Bounds, Jensen Integrals, and Smeared Orbit Energy |
| `Basic` | 55 | Equidistribution and Well-Distribution Modulo One |
| `Box/Basic` | 59 | Multivariate Box Equidistribution, Observables, and Moments |
| `Box/Polynomial` | 7 | Multivariate Weyl--Lawton Polynomial Equidistribution Theorem |
| `Box/VanDerCorput` | 4 | Box Exponential Sum Bounds, Van der Corput Differencing, and Obstructions |
| `BuckDensity` | 49 | Buck Measure Density and Buck Equidistribution Modulo One |
| `CantorSeries` | 47 | Cantor Series Representations on the Unit Interval |
| `CeilingDisplacement` | 27 | Ceiling Displacements and Cesàro Averages Modulo One |
| `CircleEquidistribution` | 26 | Equidistribution on the Additive Circle and Cubic-Block Angle Sequences |
| `Discrepancy` | 41 | Quantitative Discrepancy, Complex Observables, and Strict Separation Modulo One |
| `Discrepancy/DyadicDiscrepancy` | 15 | Dyadic Prefix Decompositions, Quantile Approximation, and Halving Transference |
| `Discrepancy/KroneckerMetric` | 3 | Schmidt's Metric Kronecker Discrepancy Theorem |
| `Discrepancy/KroneckerSmoothing` | 20 | Trapezoidal Fourier Box-Smoothing and Closed-Box Discrepancy |
| `Discrepancy/TusnadyDiscrepancy` | 2 | Nikolov's Combinatorial Tusnády Discrepancy Bound |
| `Dispersion/Basic` | 105 | Dispersion on the Cube and the Torus: Foundations |
| `Dispersion/BoxNet` | 7 | Quantitative Dyadic Box-Approximation Nets on the Cube and the Torus |
| `Dispersion/Piercing` | 15 | Probabilistic Union-Bound and Two-Phase Piercing Lemmas |
| `Dispersion/SimplexCover` | 12 | Coordinatewise Dominance Covering of the Standard Simplex |
| `FourierDecayNormality` | 10 | Polynomial Fourier Decay, Equidistribution of Geometric Sequences, and Normal Numbers |
| `InhomPairCorrelation/Basic` | 18 | Subsequence Transfer, Uniform Distribution Equivalence, and van der Corput Sequence |
| `InhomPairCorrelation/Defs` | 49 | Inhomogeneous Pair Correlations, Lower Limits, and Asymptotic Densities |
| `IntervalDensity` | 35 | Asymptotic Natural Density on Finite Unions of Intervals and Integer Polynomials |
| `JordanSet` | 11 | Jordan-Measurable Equidistribution and Zero-Frontier Helpers |
| `LogarithmicDensity` | 26 | Logarithmic Density on the Natural Numbers |
| `LogarithmicWeyl` | 17 | Logarithmic Weyl Criterion and Logarithmic Benford Sequences |
| `MetricPairCorrelation` | 14 | Smooth Test-Function Sufficiency and Metric Variance Criteria for Pair Correlation |
| `MetricSpectrum` | 19 | Asymptotic Perturbation, Metric Weyl Criteria, and the Mendès France Spectrum |
| `MultiDim` | 42 | Multidimensional Equidistribution Modulo One and Kronecker--Weyl Theorem |
| `Multivariate` | 18 | Multivariate Weyl Equidistribution and Polynomial Density on Tori |
| `MvPolynomialWeyl` | 43 | Multivariate Polynomial Zero-Locus Density, Linear Restrictions, and Simultaneous Weyl |
| `NormalNumber` | 59 | Normal Numbers, Universal Digit Expansions, and Borel's Normal Number Theorem |
| `PairCorrelation` | 51 | Pair Correlation Modulo One and the Metric Poissonian Property |
| `PairCorrelationObstruction` | 10 | Constant and Linear Diophantine Obstructions to Poissonian Pair Correlation |
| `Polynomial` | 23 | Van der Corput Differencing and the Weyl--Lawton Polynomial Theorem |
| `Prime/Basic` | 13 | Vinogradov's Prime Equidistribution Theorem |
| `Prime/ExponentialSum` | 6 | Major-Arc Ramanujan Sums and Cancellation of Irrational Prime Exponential Sums |
| `QuadraticWeyl` | 27 | Uniform Quadratic Weyl Exponential Sums |
| `RiemannIntegrable` | 51 | Riemann-Integrable Cesàro Convergence Modulo One |
| `SatoTate/Equidistribution` | 39 | Equidistribution in Compact Groups and the Weyl--Serre Criterion |
| `SatoTate/Groups` | 90 | Compact symplectic group `USp(2n)`, Sato–Tate subgroups of `USp(4)`, and index-2 Clifford theory |
| `SatoTate/Invertibility` | 66 | Analytic Invertibility, Monomial Brauer Induction, and Product $\mathrm{GL}_2$-Type Varieties |
| `SmoothPairCorrelation` | 27 | Periodized Smooth Pair-Correlation Statistics and Poisson Summation |
| `TorusBilu` | 16 | Bilu's Equidistribution Theorem for Small Points on Algebraic Tori |
| `TorusOrbit` | 101 | Galois Orbits on Algebraic Tori, Strict Sequences, and Logarithmic-Polar Regularity |
| `TorusQuantitative` | 19 | Quantitative One-Dimensional Equidistribution and Shifted Circle Logarithms |
| `WeylCriterion` | 32 | Weyl's Criterion and Petersen's Uniform Criterion for Distribution Modulo One |

### Algebraic-Root Mahler/Discriminant Bounds, Jensen Integrals, and Smeared Orbit Energy

`PaperLib.NumberTheory.Equidistribution.AlgebraicRootEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/AlgebraicRootEnergy.lean) · 20 public theorems · 4 definitions · 1,452 lines

Under standard Lean axioms, this module develops the logarithmic potential-theoretic machinery for quantitative one-dimensional Galois-orbit equidistribution on $\mathbb{C}^\times$: algebraic-root Mahler and discriminant bounds, unit-circle Jensen logarithmic potential integrals, smeared Galois-orbit measures, signed logarithmic energy estimates, and mean-zero trigonometric polynomial discrepancy bounds.

**Main definitions**

- `PaperLib.TorusEquidistribution.unitCirclePlanarHaar`: pushforward of Haar probability measure on `UnitAddCircle` to `EuclideanSpace ℝ (Fin 2)` along `θ ↦ Complex.orthonormalBasisOneI.repr (fourier 1 θ)`.
- `PaperLib.TorusEquidistribution.smearedOrbitMeasure`: normalized uniform average of circles of radius `ε` centered at the complex roots of `minpoly ℚ ξ` in `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PaperLib.TorusEquidistribution.sum_abs_log_norm_aroots_le`: Mahler height bound on `∑ β, |Real.log ‖β‖|`.
- `PaperLib.TorusEquidistribution.sum_neg_log_norm_sub_aroots_le`: discriminant height bound on `∑ β, ∑ γ ≠ β, (-Real.log ‖β - γ‖)`.
- `PaperLib.TorusEquidistribution.integral_log_norm_sub_mul_fourier`, `PaperLib.TorusEquidistribution.integral_log_norm_sub_fourier`: Jensen circle integral formulas.
- `PaperLib.TorusEquidistribution.logSignedEnergy_smearedOrbitMeasure_le`: upper bound `4 * h(ξ) + (-Real.log ε) / d + 2 * ε` for the signed logarithmic energy between the smeared Galois-orbit measure and planar unit-circle Haar measure.
- `PaperLib.TorusEquidistribution.abs_aroots_avg_trigPolyEval_sub_le`: quantitative trigonometric polynomial conjugate-average discrepancy bound for nonzero algebraic numbers of height `≤ 1`.

**Literature-linked results**

- *theorem, close match* — Unconditional proofs of algebraic-root Mahler/discriminant bounds, Jensen circle integrals, smeared Galois-orbit logarithmic energy bound, and quantitative trigonometric polynomial discrepancy bound. (20 declarations; D'Andrea, Narváez-Clauss & Sombra 2017; Favre & Rivera-Letelier 2006)

**Sources**: [D'Andrea, Narváez-Clauss & Sombra 2017](https://doi.org/10.2140/ant.2017.11.1627), *Quantitative equidistribution of Galois orbits of small points in the N-dimensional torus*; [Favre & Rivera-Letelier 2006](https://doi.org/10.1007/s00208-006-0751-x), *Équidistribution quantitative des points de petite hauteur sur la droite projective*


### Equidistribution and Well-Distribution Modulo One

`PaperLib.NumberTheory.Equidistribution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Basic.lean) · 55 public theorems · 2 definitions · 934 lines

This module develops the foundational definitions, permanence properties, and elementary characterizations of equidistribution and well-distribution modulo one for real sequences, together with nearest-integer infimum formulas for `Real.distInt` and Lipschitz bounds for the standard additive character `CircleMethod.stdExp`:

- Infimum characterization of the nearest-integer distance `Real.distInt` (`Real.distInt_le_abs`, `Real.distInt_fract`, `Real.isLeast_abs_sub_int_distInt`, `Real.bddBelow_range_abs_sub_int`, `Real.distInt_eq_ciInf`) and fractional-part / nearest-integer estimates for `CircleMethod.stdExp` (`CircleMethod.stdExp_fract`, `CircleMethod.stdExp_half`, `CircleMethod.norm_stdExp_sub_stdExp_eq_norm_sub_one`, `CircleMethod.norm_stdExp_sub_one_le`, `CircleMethod.norm_stdExp_sub_one_le_two_pi_mul_distInt`, `CircleMethod.norm_stdExp_sub_stdExp_le_two_pi_mul_distInt`).
- Equidistribution (`Real.IsEquidistributedModOne`) and well-distribution (`Real.IsWellDistributedModOne`) modulo one, accompanied by explicit boundedness and nonnegativity guards for the shift supremum (`Real.card_filter_fract_Icc_le`, `Real.div_card_filter_fract_Icc_nonneg`, `Real.div_card_filter_fract_Icc_le_one`, `Real.abs_div_card_filter_fract_Icc_sub_le`, `Real.bddAbove_range_abs_div_card_filter_fract_sub`, `Real.abs_div_card_filter_fract_sub_le_iSup`, `Real.iSup_abs_div_card_filter_fract_sub_nonneg`).
- Shift invariance (`Real.isEquidistributedModOne_shift_iff`, `Real.isWellDistributedModOne_shift_iff`), zero-indexed `Finset.range` and positive-shift characterizations (`Real.isEquidistributedModOne_iff_range`, `Real.isWellDistributedModOne_iff_range`, `Real.isWellDistributedModOne_iff_iSup_pos`), congruence modulo one, integer perturbations, zero-density invariance (`Real.IsEquidistributedModOne.congr_zero_density`, `Real.isEquidistributedModOne_congr_zero_density`), and negative witnesses from constant, finite-range, and periodic or eventually periodic fractional parts (`Real.not_isEquidistributedModOne_const`, `Real.not_isEquidistributedModOne_of_finite_range_fract`, `Real.not_isEquidistributedModOne_of_periodic_fract`, `Real.not_isEquidistributedModOne_of_eventually_periodic_fract`, `Real.not_isEquidistributedModOne_of_periodic_fract_of_one_le`).

**Main declarations**

- `Real.distInt_eq_ciInf`, `Real.isLeast_abs_sub_int_distInt`: infimum and minimum descriptions of `Real.distInt`.
- `CircleMethod.norm_stdExp_sub_one_le_two_pi_mul_distInt`, `CircleMethod.norm_stdExp_sub_stdExp_le_two_pi_mul_distInt`: nearest-integer Lipschitz bounds for `CircleMethod.stdExp`.
- `Real.IsEquidistributedModOne`, `Real.IsWellDistributedModOne`: equidistribution and well-distribution of sequences `ℕ → ℝ` modulo one.
- `Real.bddAbove_range_abs_div_card_filter_fract_sub`, `Real.abs_div_card_filter_fract_sub_le_iSup`, `Real.iSup_abs_div_card_filter_fract_sub_nonneg`: explicit `⨆` guards on shifted discrepancies.
- `Real.isEquidistributedModOne_shift_iff`, `Real.isWellDistributedModOne_shift_iff`, `Real.isEquidistributedModOne_iff_range`, `Real.isWellDistributedModOne_iff_range`, `Real.isWellDistributedModOne_iff_iSup_pos`: index-shift and indexing equivalences.
- `Real.IsEquidistributedModOne.congr_zero_density`, `Real.isEquidistributedModOne_congr_zero_density`: invariance of equidistribution modulo one under zero-density modifications.
- `Real.not_isEquidistributedModOne_of_finite_range_fract`, `Real.not_isEquidistributedModOne_of_periodic_fract`, `Real.not_isEquidistributedModOne_of_eventually_periodic_fract`, `Real.not_isWellDistributedModOne_of_eventually_periodic_fract`, `Real.not_isEquidistributedModOne_of_periodic_fract_of_one_le`, `Real.not_isWellDistributedModOne_of_periodic_fract_of_one_le`: obstructions to equidistribution and well-distribution modulo one.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*


### Multivariate Box Equidistribution, Observables, and Moments

`PaperLib.NumberTheory.Equidistribution.Box.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Box/Basic.lean) · 59 public theorems · 9 definitions · 1,032 lines

This module develops equidistribution, well-distribution, and joint equidistribution modulo one over symmetric lattice boxes $[-N, N]^j \subset \mathbb{Z}^j$, permanence properties, continuous observables via Fourier approximation on `UnitAddCircle`, and fractional-part moments on $[0, 1]$.

**Main declarations**

- `Real.symmBox`, `Real.mem_symmBox_iff`, `Real.card_symmBox`, `Real.boxAvg`, `Real.norm_boxAvg_le`: symmetric integer boxes $[-N, N]^j$ and normalized box averages.
- `Real.IsEquidistributedModOneBox`, `Real.IsWellDistributedModOneBox`, `Real.IsJointlyEquidributedModOneBox`, `Real.IsWellDistributedModOneBox.shift`, `Real.IsEquidistributedModOneBox.add_const`, `Real.IsJointlyEquidistributedModOneBox.marginal`: box equidistribution, uniform well-distribution, joint equidistribution, and permanence lemmas.
- `Real.tendsto_boxAvg_periodic_of_isEquidistributedModOneBox`, `Real.tendsto_boxAvg_continuous_of_isEquidistributedModOneBox`, `Real.tendsto_boxAvg_first_moment_eq_half`, `Real.tendsto_boxAvg_second_moment_eq_third`, `Real.tendsto_boxAvg_mul_periodic_of_isJointlyEquidistributedModOneBox`, `Real.tendsto_boxAvg_mul_continuous_of_isJointlyEquidistributedModOneBox`, `Real.tendsto_boxAvg_mixed_moment_eq_quarter`: continuous observables and fractional-part moments on $[0, 1]$.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*


### Multivariate Weyl--Lawton Polynomial Equidistribution Theorem

`PaperLib.NumberTheory.Equidistribution.Box.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Box/Polynomial.lean) · 7 public theorems · 2 definitions · 1,297 lines

This module proves the multivariate Weyl--Lawton theorem over symmetric boxes $[-N, N]^j$ for real polynomials $P \in \mathbb{R}[X_1, \dots, X_j]$ via finite-difference degree reduction, congruence dilation-shift splitting, and box van der Corput differencing, together with concrete irrational, rational, and jointly equidistributed linear-pair witnesses. All results are established unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Real.isWellDistributedModOneBox_mvPolynomial_eval_iff`, `PaperLib.Real.isEquidistributedModOneBox_mvPolynomial_eval_iff`, `PaperLib.Real.tfae_mvPolynomial_eval_modOneBox`: multivariate Weyl--Lawton polynomial theorem.
- `PaperLib.Real.isWellDistributedModOneBox_linear_of_irrational`, `PaperLib.Real.isWellDistributedModOneBox_sqrtTwo_mul_add_half_sq`, `PaperLib.Real.not_isEquidistributedModOneBox_rat_mvPolynomial`, `PaperLib.Real.isJointlyEquidistributedModOneBox_linear_pair`: linear, quadratic, rational, and joint-pair witnesses.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*


### Box Exponential Sum Bounds, Van der Corput Differencing, and Obstructions

`PaperLib.NumberTheory.Equidistribution.Box.VanDerCorput` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Box/VanDerCorput.lean) · 4 public theorems · 0 definitions · 411 lines

This module establishes the linear exponential-sum bound over symmetric boxes, the multivariate box van der Corput correlation inequality, and the finite-range fractional-part obstruction for box equidistribution and box well-distribution modulo one.

**Main declarations**

- `Real.norm_boxAvg_stdExp_linear_le`: product-box bound for linear exponential averages with an irrational slope.
- `Real.sq_norm_boxAvg_shift_le_vanDerCorput`: quantitative box van der Corput correlation inequality along any coordinate direction $i_0 : \mathrm{Fin}\, j$.
- `Real.not_isEquidistributedModOneBox_of_finite_range_fract`, `Real.not_isWellDistributedModOneBox_of_finite_range_fract`: obstructions for maps whose fractional parts lie in a finite subset of $\mathbb{R}$.

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*


### Buck Measure Density and Buck Equidistribution Modulo One

`PaperLib.NumberTheory.Equidistribution.BuckDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/BuckDensity.lean) · 49 public theorems · 6 definitions · 893 lines

Flags: 1 formalization caveat

This module develops R. C. Buck's arithmetic-progression measure density on `ℕ` and M. Paštéka's Buck equidistribution modulo one for real sequences. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Nat.arithProg`: the infinite arithmetic progression `{n ∈ ℕ | n ≡ r (mod d)}`.
- `PaperLib.Nat.IsBuckCover`: finite arithmetic-progression covers of `S ⊆ ℕ` of total reciprocal modulus weight `w`.
- `PaperLib.Nat.buckOuterDensity`: Buck's outer measure density `d*(S)` as the infimum of weights of finite progression covers.
- `PaperLib.Nat.IsBuckMeasurable`: Buck measurable subsets `S ⊆ ℕ` satisfying `d*(S) + d*(Sᶜ) = 1`.
- `PaperLib.Real.IsBuckEquidistributedModOne`: Buck equidistribution modulo one for real sequences `v : ℕ → ℝ`.

**Main results**

- `PaperLib.Nat.buckOuterDensity_mono`, `PaperLib.Nat.buckOuterDensity_biUnion_le`, `PaperLib.Nat.buckOuterDensity_arithProg`, `PaperLib.Nat.buckOuterDensity_of_finite`, `PaperLib.Nat.buckOuterDensity_preimage_add_right`: monotonicity, finite subadditivity, progression evaluation, vanishing on finite sets, and right-shift invariance of `d*`.
- `PaperLib.Nat.IsBuckMeasurable.compl`, `PaperLib.Nat.IsBuckMeasurable.union`, `PaperLib.Nat.IsBuckMeasurable.inter`, `PaperLib.Nat.IsBuckMeasurable.sdiff`, `PaperLib.Nat.buckOuterDensity_biUnion_disjoint`, `PaperLib.Nat.isBuckMeasurable_of_disjoint_biUnion_univ`, `PaperLib.Nat.IsBuckMeasurable.hasAsymptoticDensity`: Boolean-algebra closure, finite disjoint additivity, partition forcing, and asymptotic natural density `ProbabilityTheory.HasAsymptoticDensity` for Buck measurable sets.
- `PaperLib.Real.isBuckEquidistributedModOne_iff_preimage_of_mem_Icc`, `PaperLib.Real.isBuckEquidistributedModOne_iff_partition`, `PaperLib.Real.isBuckEquidistributedModOne_shift_iff`, `PaperLib.Real.IsBuckEquidistributedModOne.isEquidistributedModOne`, `PaperLib.Real.not_isBuckEquidistributedModOne_const`: preimage and partition characterizations, shift invariance, implication to `Real.IsEquidistributedModOne`, and failure on constant sequences.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Buck 1946](https://doi.org/10.2307/2371785), *The Measure Theoretic Approach to Density*; [Lo & Niederreiter 1975](https://doi.org/10.2140/pjm.1975.61.191), *Banach-Buck measure, density, and uniform distribution in rings of algebraic integers*


### Cantor Series Representations on the Unit Interval

`PaperLib.NumberTheory.Equidistribution.CantorSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/CantorSeries.lean) · 47 public theorems · 8 definitions · 768 lines

Given a variable sequence of integer radices $m : \mathbb{N} \to \mathbb{N}$ with $m_i \ge 2$, Georg Cantor introduced in 1869 the mixed-radix series representation $$\alpha = \sum_{j=0}^{\infty} \frac{d_j}{m_0 m_1 \cdots m_j}, \qquad 0 \le d_j &lt; m_j,$$ for real numbers $\alpha \in [0, 1]$. This module develops the base-product arithmetic, telescoping maximal-digit tails, summability, canonical greedy digit extraction `PaperLib.Real.cantorDigit`, existence and uniqueness of proper Cantor expansions on $[0, 1)$, half-open cylinder partitions `PaperLib.Real.cantorCylinder`, and the computable mixed-radix prefix bijection `PaperLib.Real.cantorPrefixEquiv`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Real.cantorBaseProd`: the partial base product $B_n(m) = \prod_{i=0}^{n-1} m_i$.
- `PaperLib.Real.cantorSeriesSum`: the real Cantor series evaluation $\sum_{j=0}^{\infty} d_j / B_{j+1}(m)$.
- `PaperLib.Real.cantorDigit`: the canonical greedy Cantor digit sequence $c_j(m, \alpha)$.
- `PaperLib.Real.cantorCylinder`: the $(n, j)$-th half-open Cantor cylinder interval $[j / B_n(m), (j + 1) / B_n(m))$.
- `PaperLib.Real.cantorPrefixEncode`, `PaperLib.Real.cantorPrefixEquiv`: mixed-radix prefix integer encoding and computable equivalence `((i : Fin n) → Fin (m i)) ≃ Fin (cantorBaseProd m n)`.

**Main results**

- `PaperLib.Real.cantorBaseProd_pos`, `PaperLib.Real.cantorBaseProd_dvd_of_le`, `PaperLib.Real.two_pow_le_cantorBaseProd`, `PaperLib.Real.tendsto_inv_cantorBaseProd_atTop`: positivity, divisibility monotonicity, exponential growth $2^n \le B_n(m)$, and convergence $B_n(m)^{-1} \to 0$.
- `PaperLib.Real.summable_cantorSeries`, `PaperLib.Real.tsum_cantor_tail_max`, `PaperLib.Real.tsum_cantor_tail_le`, `PaperLib.Real.tsum_cantor_tail_lt`, `PaperLib.Real.cantorSeriesSum_le_one`, `PaperLib.Real.cantorSeriesSum_lt_one`, `PaperLib.Real.cantorSeriesSum_max_digits`, `PaperLib.Real.cantorSeriesSum_eq_sum_add_tail`: summability, telescoping maximal-digit tails, prefix-plus-tail splitting, and upper bounds.
- `PaperLib.Real.sum_cantorDigit_div_eq_floor_div`, `PaperLib.Real.cantorSeriesSum_cantorDigit`, `PaperLib.Real.frequently_cantorDigit_lt_pred`, `PaperLib.Real.cantorDigit_eq_of_cantorSeriesSum_eq`: existence and uniqueness of proper Cantor expansions on $[0, 1)$.
- `PaperLib.Real.ordConnected_cantorCylinder`, `PaperLib.Real.measurableSet_cantorCylinder`, `PaperLib.Real.cantorCylinder_subset_Ico`, `PaperLib.Real.disjoint_cantorCylinder_of_ne`, `PaperLib.Real.biUnion_cantorCylinder_eq_Ico`, `PaperLib.Real.volume_real_cantorCylinder`, `PaperLib.Real.cantorPrefixEncode_succ`, `PaperLib.Real.sum_div_eq_cantorPrefixEncode_div`, `PaperLib.Real.mem_cantorCylinder_iff_floor_eq`, `PaperLib.Real.mem_cantorCylinder_iff_cantorDigit`: cylinder interval partitions of $[0, 1)$, Lebesgue measure, prefix recurrences, and symbolic digit cylinder characterization.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Lang 1995](https://doi.org/10.1007/978-1-4612-4220-8), *Introduction to Diophantine Approximations*; [Hancl & Tijdeman 2004](https://doi.org/10.1515/crll.2004.038), *On the irrationality of Cantor series*; [Mance 2014](https://doi.org/10.1007/s10474-014-0456-7), *Number theoretic applications of a class of Cantor series fractal functions. I*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*


### Ceiling Displacements and Cesàro Averages Modulo One

`PaperLib.NumberTheory.Equidistribution.CeilingDisplacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/CeilingDisplacement.lean) · 27 public theorems · 3 definitions · 723 lines

This module develops the ceiling displacement $\delta_N(p) = \lceil N p \rceil - N p$ for $N \in \mathbb{N}$ and $p \in \mathbb{R}$, general Cesàro convergence for continuous (not necessarily $1$-periodic) observables on $[0, 1]$ along sequences equidistributed modulo one, and the dichotomy between irrational equidistribution and rational periodic grid averages for `Real.ceilDisp` and Bernoulli polynomials `bernoulliFun`.

**Main declarations**

- `Real.ceilDisp`, `Real.ceilDisp_def`, `Real.ceilDisp_eq_fract_neg`, `Real.ceilDisp_one_sub`, `Real.fract_mul_fract_one_sub_eq_ceilDisp_mul_one_sub`: the ceiling displacement $\lceil N p \rceil - N p$, its unconditional identification with $\{-N p\}$, reflection under $p \mapsto 1 - p$, and the unconditional Frame fractional-part product identity.
- `Real.tendsto_cesaro_of_isEquidistributedModOne_of_continuousOn`: Cesàro convergence of $M^{-1} \sum_{n=1}^M f(\{s_n\})$ to $\int_0^1 f(u)\,du$ for every `ContinuousOn f (Set.Icc 0 1)` and every sequence $s$ equidistributed modulo one.
- `Real.isEquidistributedModOne_ceilDisp_iff`, `Real.isEquidistributedModOne_ceilDisp_of_irrational`, `Real.tendsto_cesaro_ceilDisp_of_irrational_of_continuousOn`, `Real.tendsto_cesaro_bernoulliFun_ceilDisp_of_irrational`: equidistribution and vanishing Bernoulli Cesàro averages for irrational $p$.
- `Real.ceilDisp_add_period`, `Real.sum_Icc_ceilDisp_rat_eq_sum_range`, `Real.avg_Icc_bernoulliFun_ceilDisp_rat`, `Real.tendsto_cesaro_of_periodic`, `Real.tendsto_cesaro_ceilDisp_rat`, `Real.tendsto_cesaro_bernoulliFun_ceilDisp_rat`: rational periodicity, uniform grid bijection for coprime $a/b$, Cesàro convergence of periodic sequences, and Raabe evaluation of Bernoulli Cesàro averages at rational slopes.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*


### Equidistribution on the Additive Circle and Cubic-Block Angle Sequences

`PaperLib.NumberTheory.Equidistribution.CircleEquidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/CircleEquidistribution.lean) · 26 public theorems · 8 definitions · 1,423 lines

Flags: 2 formalization caveats

This module defines uniform distribution (equidistribution) on the additive circle `AddCircle (2 * π)` with respect to normalized Haar measure `AddCircle.haarAddCircle`, establishes equivalence with asymptotic arc-frequency convergence on half-open and closed intervals, and constructs and analyzes the deterministic cubic-block angle sequence:

1. **Uniform distribution on `AddCircle (2 * π)`** (`PaperLib.AddCircle.IsUniformlyDistribOnCircle`): a sequence `θ : ℕ → AddCircle (2 * π)` is uniformly distributed if for every continuous `f : C(AddCircle (2 * π), ℝ)`, the Cesàro averages `(N : ℝ)⁻¹ * ∑ k ∈ Finset.range N, f (θ k)` converge to `∫ t, f t ∂AddCircle.haarAddCircle`.
2. **Cubic-block equidistant sequence** (`PaperLib.AddCircle.cubicBlockOffset`, `PaperLib.AddCircle.cubicBlockIndex`, `PaperLib.AddCircle.cubicBlockPos`, `PaperLib.AddCircle.cubicBlockAngleReal`, `PaperLib.AddCircle.cubicBlockAngle`): for `m : ℕ`, the `m`-th block has length `(m + 3) ^ 3` and steps through the equidistant angles `2 * π * j / (m + 3) ^ 3` (`0 ≤ j < (m + 3) ^ 3`). Starting at `3 ^ 3 = 27` avoids the degenerate `2 ^ 3 = 8` step `2 * (2 * π / 8) = π / 2` where `cos` vanishes.
3. **Equidistribution and positive cosine product**: `PaperLib.AddCircle.cubicBlockAngle` is uniformly distributed on `AddCircle (2 * π)` and its partial cosine products stay uniformly bounded away from zero.

**Main definitions**

- `PaperLib.AddCircle.IsUniformlyDistribOnCircle`: Weyl equidistribution on `AddCircle (2 * π)`.
- `PaperLib.AddCircle.cubicBlockOffset`, `PaperLib.AddCircle.cubicBlockIndex`, `PaperLib.AddCircle.cubicBlockPos`: indexing arithmetic for blocks of length `(m + 3) ^ 3`.
- `PaperLib.AddCircle.cubicBlockAngleReal`, `PaperLib.AddCircle.cubicBlockAngle`: real representatives in `[0, 2 * π)` and circle projections of the cubic-block angle sequence.

**Main results**

- `PaperLib.AddCircle.isUniformlyDistribOnCircle_iff_Ico`, `PaperLib.AddCircle.isUniformlyDistribOnCircle_iff_Icc`: equivalence between continuous-test equidistribution and asymptotic arc-frequency convergence on `[a, b)` and `[a, b]`.
- `PaperLib.AddCircle.IsUniformlyDistribOnCircle.tendsto_circleSphereHomeomorph`: pushforward of equidistribution to `Metric.sphere (0 : EuclideanSpace ℝ (Fin 2)) 1`.
- `PaperLib.AddCircle.isUniformlyDistribOnCircle_cubicBlockAngle`: equidistribution of the cubic-block angle sequence.
- `PaperLib.AddCircle.exists_pos_forall_le_prod_cos_two_mul_sub_cubicBlockAngle`: uniform strictly positive lower bound on partial products of `cos (2 * (α_{k+1} - α_k))`.
- `PaperLib.AddCircle.exists_nontrivial_isUniformlyDistribOnCircle`, `PaperLib.AddCircle.exists_nontrivial_not_isUniformlyDistribOnCircle`: positive and negative nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between continuous-test-function equidistribution and arc-frequency convergence on half-open and closed intervals of the circle, establishes Weyl equidistribution of the cubic-block angle sequence, and proves uniform positive lower bounds for products of squared cosines. (26 declarations; Weyl 1916; Van Schaftingen 2005; Volčič 2012)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Van Schaftingen 2005](https://doi.org/10.1090/s0002-9939-05-08325-5), *Universal approximation of symmetrizations by polarizations*; [Volčič 2012](https://doi.org/10.1007/s00526-012-0493-4), *Random Steiner symmetrizations of sets and functions*


### Quantitative Discrepancy, Complex Observables, and Strict Separation Modulo One

`PaperLib.NumberTheory.Equidistribution.Discrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Discrepancy.lean) · 41 public theorems · 8 definitions · 874 lines

This module completes the metric, discrepancy, harmonic, and separation theory of equidistribution and well-distribution modulo one for sequences $s : \mathbb{N} \to \mathbb{R}$:

- Closed-form floor and fractional-part formulas for `Real.distInt`, exact chord-length sine identities for `CircleMethod.stdExp`, and the integer kernel `CircleMethod.stdExp_eq_one_iff`.
- Sharp unit discrepancy bounds on $[0, 1]$, quantitative shift Lipschitz bounds, eventual modulo-one congruence invariance, vanishing of singleton frequencies, and half-open $[a, b)$ and open $(a, b)$ interval characterizations.
- Complex $1$-periodic observable characterizations and five-way `List.TFAE` bundles for Weyl's criterion and Petersen's uniform criterion.
- Unconditional separation of equidistribution from well-distribution modulo one via the sparse dyadic block sequence `Real.dyadicSeparationSeq`.

**Main declarations**

- `Real.distInt_eq_abs_sub_floor_add_half`, `Real.distInt_eq_min_fract`, `CircleMethod.norm_stdExp_sub_one_eq_two_mul_abs_sin`, `CircleMethod.norm_stdExp_sub_one_eq_two_mul_sin_distInt`, `CircleMethod.stdExp_eq_one_iff`.
- `Real.abs_discrepancy_fract_Icc_shift_sub_le`, `Real.IsEquidistributedModOne.tendsto_card_fract_eq_zero`, `Real.IsWellDistributedModOne.tendsto_iSup_card_fract_eq_zero`, `Real.isEquidistributedModOne_iff_Ico`, `Real.isEquidistributedModOne_iff_Ioo`, `Real.isWellDistributedModOne_iff_Ico`, `Real.isWellDistributedModOne_iff_Ioo`.
- `Real.isEquidistributedModOne_iff_forall_periodic_complex`, `Real.isWellDistributedModOne_iff_forall_periodic_complex`, `Real.tfae_isEquidistributedModOne`, `Real.tfae_isWellDistributedModOne`.
- `Real.dyadicBlock`, `Real.dyadicBlockSet`, `Real.dyadicSeparationSeq`, `Real.exists_isEquidistributedModOne_and_not_isWellDistributedModOne`.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*


### Dyadic Prefix Decompositions, Quantile Approximation, and Halving Transference

`PaperLib.NumberTheory.Equidistribution.Discrepancy.DyadicDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Discrepancy/DyadicDiscrepancy.lean) · 15 public theorems · 8 definitions · 1,363 lines

Unconditional combinatorial and measure-theoretic tools connecting finite-set discrepancy with measure-theoretic star discrepancy on $[0, 1]^d$, developed under standard Lean axioms:

- **Canonical dyadic intervals and binary prefix decomposition**: the finite type `DyadicInterval L` of canonical dyadic intervals at scale $L$ covering $\{0, \dots, 2^L - 1\}$, the exact depth count $L + 1$ at every point $x < 2^L$, and the recursive decomposition `dyadicPrefixDecomp L R` of $[0, R)$ ($R \le 2^L$) into at most $L + 1$ pairwise disjoint canonical dyadic intervals.
- **Tie-safe rank-space reduction**: coordinate ranks `coordRank` and thresholds `rankThreshold` for finite point sets in $\mathbb{R}^d$, preserving coordinatewise comparisons even in the presence of ties.
- **Deterministic quantile-grid approximation**: approximating any Borel probability measure $\mu$ supported on $[0, 1]^d$ (including measures with arbitrary atoms) within $\varepsilon > 0$ in star discrepancy by an $(N \cdot 2^R)$-point empirical measure.
- **Balanced halving and iterated halving transference**: balancing a low-discrepancy $\pm 1$ coloring of a $2k$-point set to halve its cardinality with star discrepancy at most $B / k$, and iterating along a geometric series to transfer combinatorial Tusnády bounds $K (\log m)^{d - 1/2}$ into measure star discrepancy bounds $C (\log N)^{d - 1/2} / N$ for every Borel probability measure supported on $[0, 1]^d$.

**Main definitions**

- `PaperLib.NumberTheory.Discrepancy.DyadicInterval`, `PaperLib.NumberTheory.Discrepancy.memDyadicInterval`, `PaperLib.NumberTheory.Discrepancy.dyadicPrefixDecomp`: canonical dyadic intervals and binary prefix decompositions.
- `PaperLib.NumberTheory.Discrepancy.coordRank`, `PaperLib.NumberTheory.Discrepancy.rankThreshold`: tie-safe coordinate ranks and rank thresholds.

**Main results**

- `PaperLib.NumberTheory.Discrepancy.card_filter_memDyadicInterval`, `PaperLib.NumberTheory.Discrepancy.card_dyadicPrefixDecomp_lt_le`, `PaperLib.NumberTheory.Discrepancy.card_dyadicPrefixDecomp_le`, `PaperLib.NumberTheory.Discrepancy.pairwiseDisjoint_dyadicPrefixDecomp`, `PaperLib.NumberTheory.Discrepancy.mem_dyadicPrefixDecomp_iff`: exact dyadic depth and prefix decomposition properties.
- `PaperLib.NumberTheory.Discrepancy.coordRank_lt`, `PaperLib.NumberTheory.Discrepancy.rankThreshold_le`, `PaperLib.NumberTheory.Discrepancy.le_iff_coordRank_lt_rankThreshold`: order-preserving rank reduction.
- `PaperLib.NumberTheory.Discrepancy.exists_empiricalPointMeasure_dyadic_approx`: deterministic quantile-grid finite-sample approximation with dyadic sample size $N \cdot 2^R$.
- `PaperLib.NumberTheory.Discrepancy.exists_balanced_signVector_of_box_bound`, `PaperLib.NumberTheory.Discrepancy.exists_iterated_halving_measureStarDiscrepancy_le`, `PaperLib.NumberTheory.Discrepancy.exists_measureStarDiscrepancy_le_of_tusnady_bound`: balanced halving and the Aistleitner–Bilyk–Nikolov transference principle.

**Sources**: [Aistleitner, Bilyk & Nikolov 2018](https://doi.org/10.1007/978-3-319-91436-7_8), *Tusnády's Problem, the Transference Principle, and Non-uniform QMC Sampling*


### Schmidt's Metric Kronecker Discrepancy Theorem

`PaperLib.NumberTheory.Equidistribution.Discrepancy.KroneckerMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Discrepancy/KroneckerMetric.lean) · 3 public theorems · 1 definitions · 582 lines

Proof under standard Lean axioms of W. M. Schmidt's almost-everywhere metric discrepancy bound $D_N(\{n\alpha\}) \le C(\alpha) N^{-1} (\log N)^{b + 2}$ for multi-frequency Kronecker sequences on `UnitAddTorus (Fin b)`, along with its star-discrepancy and uniform-distribution consequences.

**Main declarations**

- `PaperLib.NumberTheory.Discrepancy.ae_exists_seqExtremeDiscrepancy_kroneckerSeq_le`: Schmidt's almost-everywhere $O(N^{-1} (\log N)^{b + 2})$ bound on `seqExtremeDiscrepancy (kroneckerSeq α) N`.
- `PaperLib.NumberTheory.Discrepancy.ae_exists_seqStarDiscrepancy_kroneckerSeq_le`: star-discrepancy counterpart $D_N^*(\omega^{(\alpha)}) \le C(\alpha) N^{-1} (\log N)^{b + 2}$.
- `PaperLib.NumberTheory.Discrepancy.ae_isUniformlyDistributedCube_kroneckerSeq`: almost-everywhere uniform distribution of `kroneckerSeq α` in $[0, 1]^b$.

**Literature-linked results**

- *theorem, close match* — Establishes Schmidt's metrical theorem that for Lebesgue-almost every frequency vector alpha in R^d the Kronecker sequence {n alpha} has discrepancy O((log N)^(d + 1 + eps) / N) and is uniformly distributed. (3 declarations; Schmidt 1964; Niederreiter 1992)

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*; [Schmidt 1964](https://doi.org/10.1090/s0002-9947-1964-0159802-4), *Metrical theorems on fractional parts of sequences*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*


### Trapezoidal Fourier Box-Smoothing and Closed-Box Discrepancy

`PaperLib.NumberTheory.Equidistribution.Discrepancy.KroneckerSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Discrepancy/KroneckerSmoothing.lean) · 20 public theorems · 6 definitions · 1,126 lines

Flags: 1 formalization caveat

Closed-box discrepancy domination and trapezoidal Fourier box-smoothing under standard Lean axioms for Kronecker sequences on `UnitAddTorus (Fin b)`, building on `PaperLib.Dynamics.Ergodic.Torus.Diophantine` and `PaperLib.NumberTheory.Discrepancy.Sequence`.

**Main declarations**

- `PaperLib.NumberTheory.Discrepancy.kroneckerSeq`, `PaperLib.NumberTheory.Discrepancy.kroneckerSeq_torusMk`, `PaperLib.NumberTheory.Discrepancy.kroneckerSeq_mem_unitCube`, `PaperLib.NumberTheory.Discrepancy.kroneckerSeq_mem_Icc`, `PaperLib.NumberTheory.Discrepancy.measurePreserving_toUnitCube_unitCube`, `PaperLib.NumberTheory.Discrepancy.measurePreserving_torusMk_unitCube`, `PaperLib.NumberTheory.Discrepancy.volume_preimage_toUnitCube_eq_inter_unitCube`: $b$-dimensional Kronecker sequence $n \mapsto \mathrm{toUnitCube}(n \cdot \alpha) \in [0, 1)^b$ and unit-cube measure-preserving bridges.
- `PaperLib.NumberTheory.Discrepancy.abs_localDiscrepancy_Icc_le_linfExtremeDiscrepancy`, `PaperLib.NumberTheory.Discrepancy.abs_div_card_filter_Icc_sub_volume_le_seqExtremeDiscrepancy`: closed-box empirical frequency error bounded by extreme discrepancy.
- `PaperLib.NumberTheory.Discrepancy.trapezoidWeight1D`, `PaperLib.NumberTheory.Discrepancy.trapezoidWeight`, `PaperLib.NumberTheory.Discrepancy.summable_trapezoidWeight1D`, `PaperLib.NumberTheory.Discrepancy.summable_and_tsum_trapezoidWeight`, `PaperLib.NumberTheory.Discrepancy.tsum_trapezoidWeight1D_le`, `PaperLib.NumberTheory.Discrepancy.linfExtremeDiscrepancy_kroneckerSeq_le_trapezoid_tsum`: trapezoidal Fourier box-smoothing weights, $L^1$ summability, logarithmic weight sum bound, and upper bound for Kronecker extreme discrepancy.

**Literature-linked results**

- *theorem, close match* — Proves measure-preserving properties of torus-to-cube maps, summability of multidimensional trapezoidal Fourier weights, and smoothed exponential-sum upper bounds for Kronecker extreme discrepancy. (20 declarations; Vaaler 1985; Cochrane 1987; Beck 2014)

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Vaaler 1985](https://doi.org/10.1090/s0273-0979-1985-15349-2), *Some extremal functions in Fourier analysis*; [Cochrane 1987](https://doi.org/10.1016/0022-314x(87)90045-x), *On a trigonometric inequality of Vinogradov*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*


### Nikolov's Combinatorial Tusnády Discrepancy Bound

`PaperLib.NumberTheory.Equidistribution.Discrepancy.TusnadyDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Discrepancy/TusnadyDiscrepancy.lean) · 2 public theorems · 6 definitions · 763 lines

Unconditional proof of Nikolov's (2017) $O_d((\log m)^{d - 1/2})$ combinatorial discrepancy bound for axis-aligned lower-left boxes in $\mathbb{R}^d$ ($d \ge 1$), under standard Lean axioms.

**Main results**

- `PaperLib.NumberTheory.Discrepancy.exists_signVector_box_discrepancy_dim_one_le_one`: sharp $O(1)$ axis-aligned box discrepancy bound $1$ in dimension $1$.
- `PaperLib.NumberTheory.Discrepancy.exists_signVector_tusnady_box_discrepancy_le`: Nikolov's $O_d((\log m)^{d - 1/2})$ Tusnády combinatorial discrepancy bound for all $d \ge 1$ and $m \ge 2$.

**Sources**: [Nikolov 2017](https://doi.org/10.1112/s0025579317000250), *TIGHTER BOUNDS FOR THE DISCREPANCY OF BOXES AND POLYTOPES*


### Dispersion on the Cube and the Torus: Foundations

`PaperLib.NumberTheory.Equidistribution.Dispersion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Dispersion/Basic.lean) · 105 public theorems · 13 definitions · 1,453 lines

Flags: 4 formalization caveats

Foundational theory of empty-box dispersion $\mathrm{disp}(P)$ and $\widetilde{\mathrm{disp}}(P)$, minimal dispersion $\mathrm{disp}^*(n, d)$ and $\widetilde{\mathrm{disp}}^*(n, d)$, inverse minimal dispersion $N(\varepsilon, d)$ and $\widetilde{N}(\varepsilon, d)$, finite $\delta$-approximation nets, and benchmark / dimension-barrier theorems on the $d$-dimensional unit cube $[0, 1]^d$.

**Main definitions**

- `torusInterval`, `torusBox`, `torusBoxes`: periodic 1D torus intervals $I(u, v)$, $d$-dimensional torus boxes $\widetilde{B}(a, b)$, and the torus box family $\widetilde{\mathcal{R}}_d$.
- `largeBoxes`, `torusLargeBoxes`: large-volume subfamilies $\mathcal{B}_d(\varepsilon)$ and $\widetilde{\mathcal{B}}_d(\varepsilon)$.
- `dispersion`, `torusDispersion`: cube and torus dispersion functionals of a point set.
- `minDispersion`, `torusMinDispersion`: minimal cube and torus dispersion over $n$-element subsets of $[0, 1]^d$.
- `invMinDispersion`, `torusInvMinDispersion`: inverse minimal cube and torus dispersion.
- `IsDeltaApprox`, `IsTorusDeltaApprox`: finite $\delta$-approximation nets for $\mathcal{B}_d(\varepsilon)$ and $\widetilde{\mathcal{B}}_d(\varepsilon)$.

**Main results**

- `exists_subset_mem_unanchoredBoxes_volume_eq`, `exists_subset_mem_torusBoxes_volume_eq`: continuous downward volume shrinking inside $\mathcal{R}_d$ and $\widetilde{\mathcal{R}}_d$.
- `dispersion_le_iff_nonempty_inter`, `torusDispersion_le_iff_nonempty_inter`: piercing characterizations of cube and torus dispersion.
- `exists_minDispersion_le_of_pos`, `exists_torusMinDispersion_le_of_pos`, `invMinDispersion_le_iff`, `torusInvMinDispersion_le_iff`: uniform-grid finiteness for all $\varepsilon > 0$ and Galois-type duality between minimal dispersion and inverse minimal dispersion.
- `dispersion_le_of_isDeltaApprox`, `torusDispersion_le_of_isTorusDeltaApprox`: piercing reduction via finite $\delta$-approximations.
- `dispersion_singleton_half`, `minDispersion_one`, `invMinDispersion_eq_one_of_half_le`, `two_le_invMinDispersion_of_lt_half`: exact single-point cube benchmark $\mathrm{disp}^*(1, d) = 1/2$.
- `torusMinDispersion_eq_one_of_lt`, `le_torusInvMinDispersion_of_lt_one`: torus dimension barrier $\widetilde{\mathrm{disp}}^*(n, d) = 1$ for $n < d$ and $\widetilde{N}(\varepsilon, d) \ge d$ for $\varepsilon \in (0, 1)$.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Rote & Tichy 1996](https://doi.org/10.1016/0895-7177(96)00036-2), *Quasi-Monte-Carlo methods and the dispersion of point sequences*; [Aistleitner, Hinrichs & Rudolf 2017](https://doi.org/10.1016/j.dam.2017.06.008), *On the size of the largest empty box amidst a point set*; [Ullrich & Vybíral 2018](https://doi.org/10.1016/j.jco.2017.11.003), *An upper bound on the minimal dispersion*; [Sosnovec 2018](https://doi.org/10.1016/j.ejc.2017.11.006), *A note on minimal dispersion of point sets in the unit cube*


### Quantitative Dyadic Box-Approximation Nets on the Cube and the Torus

`PaperLib.NumberTheory.Equidistribution.Dispersion.BoxNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Dispersion/BoxNet.lean) · 7 public theorems · 0 definitions · 767 lines

One-dimensional interval nets at prescribed exponential coordinate scales $w = e^{-u}$, the dimension-free shrinkage lower bound $(1 - 1 / d)^d \ge 1 / 4$ ($d \ge 2$), the AM--GM cube product bound, and the Litvak--Livshyts quantitative $\delta$-approximation theorem for both large axis-parallel cube boxes $\mathcal{B}_d(\varepsilon)$ and large periodic torus boxes $\widetilde{\mathcal{B}}_d(\varepsilon)$ at target volume $\delta = \varepsilon^{1+\gamma} / 4$.

**Main results**

- `quarter_le_one_sub_inv_pow`: the dimension-free shrinkage bound $(1 - 1 / d)^d \ge 1 / 4$ for every integer $d \ge 2$.
- `exists_finset_cubeInterval_net`, `exists_finset_torusInterval_net`: finite one-dimensional interval nets of exact shrunken measure $(1 - 1 / d) e^{-u}$ covering all cube intervals $[a, b) \subseteq [0, 1]$ (respectively periodic torus intervals $I(a, b)$) of measure at least $e^{-u}$, with cardinalities bounded by $(1 + d u) e^u$ on the cube and $2 d e^u$ on the torus.
- `prod_one_add_mul_exp_le`, `one_add_eq_log_exp_mul_exp`: the $d$-fold product inequality $\prod_{i=1}^d ((1 + d u_i) e^{u_i}) \le (1 + \sum_i u_i)^d e^{\sum_i u_i}$ and logarithmic rewriting $1 + U = \ln(e \cdot e^U)$.
- `exists_isDeltaApprox_card_le`, `exists_isTorusDeltaApprox_card_le`: quantitative $(\varepsilon^{1+\gamma} / 4)$-approximations for $\mathcal{B}_d(\varepsilon)$ of size at most $7 d \ln d \, (1 + 1 / \gamma)^d (\ln(e / \varepsilon^{1+\gamma}))^d / \varepsilon^{1+\gamma}$ and for $\widetilde{\mathcal{B}}_d(\varepsilon)$ of size at most $7 d \ln d \, (1 + 1 / \gamma)^d (2 d)^d / \varepsilon^{1+\gamma}$.

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Rudolf 2018](https://doi.org/10.1007/978-3-319-72456-0_50), *An Upper Bound of the Minimal Dispersion via Delta Covers*; [Litvak & Livshyts 2022](https://doi.org/10.1016/j.jco.2022.101648), *New bounds on the minimal dispersion*; [Aistleitner, Hinrichs & Rudolf 2017](https://doi.org/10.1016/j.dam.2017.06.008), *On the size of the largest empty box amidst a point set*


### Probabilistic Union-Bound and Two-Phase Piercing Lemmas

`PaperLib.NumberTheory.Equidistribution.Dispersion.Piercing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Dispersion/Piercing.lean) · 15 public theorems · 0 definitions · 605 lines

Probabilistic piercing mechanisms on the $d$-dimensional unit cube $[0, 1]^d$ equipped with the independent product uniform measure `BracketingCover.sampleCubeMeasure M d`, yielding inverse minimal dispersion upper bounds on both the cube (`invMinDispersion`) and the periodic torus (`torusInvMinDispersion`) from finite $\delta$-approximations (`IsDeltaApprox` and `IsTorusDeltaApprox`).

**Main results**

- `sampleCubeMeasure_real_disjoint_range_eq`, `sampleCubeMeasure_real_disjoint_range_le_one_sub_pow`, `sampleCubeMeasure_real_disjoint_range_le_exp`: exact formula $(1 - \lambda^d(A))^M$ and monotone / exponential upper bounds $(1 - \delta)^M \le e^{-\delta M}$ for the single-set miss probability of $M$ independent uniform points in $[0, 1]^d$.
- `one_le_floor_three_mul_log_div`, `one_sub_inv_card_le_sampleCubeMeasure_pierce`, `one_sub_inv_card_le_sampleCubeMeasure_forall_pierce`: positivity of the sample size $M = \lfloor (3 \ln |\mathcal{N}|) / \delta \rfloor$ and high-probability ($1 - 1 / |\mathcal{N}|$) simultaneous piercing of measurable subsets of $[0, 1]^d$ of volume at least $\delta$.
- `one_sub_inv_card_le_sampleCubeMeasure_dispersion_le`, `invMinDispersion_le_three_mul_log_div`, `one_sub_inv_card_le_sampleCubeMeasure_torusDispersion_le`, `torusInvMinDispersion_le_three_mul_log_div`: pure union-bound high-probability dispersion estimates and inverse minimal dispersion bounds $3 \ln |\mathcal{N}| / \delta$ on the cube and the torus.
- `exists_finset_piercing_closedUnitCube_card_le`: two-phase random-plus-deterministic piercing set $P \subseteq [0, 1]^d$ of cardinality at most $M + \lfloor |\mathcal{F}| (1 - \delta)^M \rfloor \le M + |\mathcal{F}| e^{-\delta M}$.
- `invMinDispersion_le_log_four_mul_of_le`, `invMinDispersion_le_log_four_mul_card`, `torusInvMinDispersion_le_log_four_mul_of_le`, `torusInvMinDispersion_le_log_four_mul_card`: two-phase inverse minimal dispersion bounds $\ln(4 \delta B) / \delta$ and $\ln(4 \delta |\mathcal{N}|) / \delta$ on the cube and the torus.

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Rudolf 2018](https://doi.org/10.1007/978-3-319-72456-0_50), *An Upper Bound of the Minimal Dispersion via Delta Covers*; [Ullrich & Vybíral 2018](https://doi.org/10.1016/j.jco.2017.11.003), *An upper bound on the minimal dispersion*; [Litvak & Livshyts 2022](https://doi.org/10.1016/j.jco.2022.101648), *New bounds on the minimal dispersion*


### Coordinatewise Dominance Covering of the Standard Simplex

`PaperLib.NumberTheory.Equidistribution.Dispersion.SimplexCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Dispersion/SimplexCover.lean) · 12 public theorems · 7 definitions · 806 lines

Scaled probability simplices $\Delta^{d-1}_r = \{x \in [0, \infty)^d \mid \sum_i x_i = r\}$, their canonical bridge to `Convexity.StdSimplex ℝ (Fin d)`, and the Litvak--Livshyts coordinatewise dominance covering theorem showing that for every $d \ge 2$ and $\gamma > 0$ the standard probability simplex can be covered coordinatewise from above by at most $7 d \ln d \, (1 + 1 / \gamma)^d$ points in $(1 + \gamma) \Delta^{d-1}$.

**Main definitions**

- `scaledSimplex`: the $r$-scaled probability simplex $\{x \in [0, \infty)^d \mid \sum_i x_i = r\}$ in $\mathbb{R}^d$.

**Main results**

- `scaledSimplex_def`, `mem_scaledSimplex_iff`, `scaledSimplex_one_eq_range_stdSimplex`, `smul_scaledSimplex`, `scaledSimplex_eq_empty_of_neg`, `isClosed_scaledSimplex`, `isCompact_scaledSimplex`: bridge to the weight-vector range of `Convexity.StdSimplex ℝ (Fin d)`, positive scalar dilation, emptiness at negative scales, and topological closedness / compactness.
- `single_mem_scaledSimplex`, `barycenter_mem_scaledSimplex`, `coord_le_of_mem_scaledSimplex`: basis-vertex and barycenter witnesses together with the coordinatewise upper bound $x_i \le r$.
- `exists_finset_scaledSimplex_dominating`, `exists_finset_stdSimplex_dominating`: finite coordinatewise dominance covering of $\Delta^{d-1}$ inside $(1 + \gamma)\Delta^{d-1}$ of cardinality at most $7 d \ln d \, (1 + 1 / \gamma)^d$, stated both on `scaledSimplex` and directly on `Convexity.StdSimplex ℝ (Fin d)`.

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Litvak & Livshyts 2022](https://doi.org/10.1016/j.jco.2022.101648), *New bounds on the minimal dispersion*; [Sosnovec 2018](https://doi.org/10.1016/j.ejc.2017.11.006), *A note on minimal dispersion of point sets in the unit cube*; [Ullrich & Vybíral 2018](https://doi.org/10.1016/j.jco.2017.11.003), *An upper bound on the minimal dispersion*


### Polynomial Fourier Decay, Equidistribution of Geometric Sequences, and Normal Numbers

`PaperLib.NumberTheory.Equidistribution.FourierDecayNormality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/FourierDecayNormality.lean) · 10 public theorems · 0 definitions · 508 lines

This module connects polynomial Fourier decay of Borel probability measures on `ℝ` to almost-everywhere equidistribution modulo one along geometric progressions `n ↦ r ^ n * z` and almost-everywhere base-`r` and absolute normality (the Davenport–Erdős–LeVeque normality criterion for Rajchman measures), proved unconditionally under standard Lean axioms.

**Main results**

- `Real.ae_tendsto_weylAvg_zero_of_l2_bound`: almost-everywhere convergence of normalized Weyl sums from an `O(N⁻¹)` second-moment bound on a finite measure space, derived from `Real.tendsto_stdExp_avg_zero_ae_of_summable`.
- `Real.integral_norm_sq_geom_weylAvg_le`: `O(N⁻¹)` second-moment estimate for normalized geometric Weyl sums `N⁻¹ * ∑ n ∈ Finset.Icc 1 N, e(c * r ^ n * x)` (`r ≥ 2`, `c ≥ 1`) under polynomial decay of `MeasureTheory.realMeasureFourier μ`.
- `Real.ae_isEquidistributedModOne_pow_of_fourierDecay` and `Real.ae_isEquidistributedModOne_pow_of_hasPolynomialFourierDecay`: almost-everywhere equidistribution modulo one of `n ↦ r ^ n * z` (`r ≥ 2`) for Borel probability measures with polynomial Fourier decay.
- `Real.isSimplyNormal_of_isEquidistributedModOne_pow`: equidistribution modulo one of `i ↦ r ^ i * α` (`r > 1`) implies `Real.IsSimplyNormal r α`.
- `Real.ae_isNormalInBase_of_fourierDecay`, `Real.ae_isNormalInBase_of_hasPolynomialFourierDecay`, `Real.ae_isSimplyNormal_of_fourierDecay`, `Real.ae_isSimplyNormal_of_hasPolynomialFourierDecay`, and `Real.ae_isAbsolutelyNormal_of_hasPolynomialFourierDecay`: almost-everywhere base-`r` normality, simple normality, and absolute normality for Borel probability measures with polynomial Fourier decay.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Bernik & Dodson 1999](https://doi.org/10.1017/cbo9780511565991), *Metric Diophantine Approximation on Manifolds*; [Davenport, Erdős & LeVeque 1963](https://doi.org/10.1307/mmj/1028998917), *On Weyl's criterion for uniform distribution*; [Schmidt 1960](https://doi.org/10.2140/pjm.1960.10.661), *On normal numbers*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*


### Subsequence Transfer, Uniform Distribution Equivalence, and van der Corput Sequence

`PaperLib.NumberTheory.Equidistribution.InhomPairCorrelation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/InhomPairCorrelation/Basic.lean) · 18 public theorems · 2 definitions · 933 lines

This module develops transfer criteria and concrete sequence constructions for inhomogeneous and homogeneous pair correlations and equidistribution modulo $1$:

- **Rational-to-real subsequence transfer (`Real.tendsto_inhomPairCorrelationCount_of_subseq`, `Real.hasInhomPoissonianPairCorrelations_of_subseq`, `Real.hasPoissonianPairCorrelation_of_subseq`)**: if $f : \mathbb{N} \to \mathbb{N}$ is strictly increasing with $f(k) > 0$ and $f(k + 1) / f(k) \to 1$, and if $R_2(x, \gamma, q, f(k)) \to 2 q L$ for every rational $q > 0$, then $R_2(x, \gamma, s, N) \to 2 s L$ for every real $s > 0$.
- **Asymptotic distribution vs. equidistribution modulo $1$ (`Real.hasAsymptoticDistribution_id_iff_isEquidistributedModOne`, `Real.not_isEquidistributedModOne_of_hasAsymptoticDistribution_ne`)**: for any sequence $x : \mathbb{N} \to \mathbb{R}$ taking values in $[0, 1]$ for $n \ge 1$, $x$ has asymptotic distribution function $t \mapsto t$ on $[0, 1]$ if and only if $x$ is equidistributed modulo $1$; consequently, any sequence in $[0, 1]$ with an asymptotic distribution function $G \neq \mathrm{id}$ on $[0, 1]$ fails to be equidistributed modulo $1$.
- **$1$-indexed binary van der Corput sequence (`Real.vanDerCorputSeq`)**: definition $c_n = \phi_2(n - 1) \in [0, 1)$ via the base-$2$ radical inverse, dyadic grid bijection on $\{1, \dots, 2^K\}$ (`Real.vanDerCorputSeq_eq_div_two_pow`, `Real.exists_vanDerCorputSeq_eq_div_two_pow`, `Real.injOn_vanDerCorputSeq_Icc`), dyadic shell shift identity (`Real.vanDerCorputSeq_shell_shift`), uniform elementary-interval discrepancy bounds on $\{1, \dots, 2^K\}$ and $\{2^K + 1, \dots, 2^{K+1}\}$ (`Real.abs_card_filter_vanDerCorputSeq_Icc_sub_le`, `Real.abs_card_filter_vanDerCorputSeq_Ioc_sub_le`), equidistribution modulo $1$ (`Real.isEquidistributedModOne_vanDerCorputSeq`), and uniform asymptotic distribution on $[0, 1]$ (`Real.hasAsymptoticDistribution_vanDerCorputSeq_id`).

**Main declarations**

- `Real.tendsto_inhomPairCorrelationCount_of_subseq`, `Real.hasInhomPoissonianPairCorrelations_of_subseq`, `Real.hasPoissonianPairCorrelation_of_subseq`: rational-to-real subsequence transfer for pair correlation limits.
- `Real.hasAsymptoticDistribution_id_iff_isEquidistributedModOne`, `Real.not_isEquidistributedModOne_of_hasAsymptoticDistribution_ne`: equivalence between uniform asymptotic distribution on $[0, 1]$ and equidistribution modulo $1$.
- `Real.vanDerCorputSeq`, `Real.vanDerCorputSeq_def`, `Real.vanDerCorputSeq_one`, `Real.vanDerCorputSeq_mem_Ico`, `Real.vanDerCorputSeq_nonneg`, `Real.vanDerCorputSeq_lt_one`, `Real.vanDerCorputSeq_eq_div_two_pow`, `Real.vanDerCorputSeq_shell_shift`, `Real.exists_vanDerCorputSeq_eq_div_two_pow`, `Real.injOn_vanDerCorputSeq_Icc`, `Real.abs_card_filter_vanDerCorputSeq_Icc_sub_le`, `Real.abs_card_filter_vanDerCorputSeq_Ioc_sub_le`, `Real.isEquidistributedModOne_vanDerCorputSeq`, `Real.hasAsymptoticDistribution_vanDerCorputSeq_id`: $1$-indexed binary van der Corput sequence, dyadic shell structure, discrepancy bounds, and equidistribution.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudnick & Zaharescu 1999](https://doi.org/10.4064/aa-89-3-283-293), *A metric result on the pair correlation of fractional parts of sequences*; [Aistleitner, Larcher & Lewko 2017](https://doi.org/10.1007/s11856-017-1597-5), *Additive energy and the Hausdorff dimension of the exceptional set in metric pair correlation problems*; [Larcher & Stockinger 2019](https://doi.org/10.1016/j.disc.2019.111656), *Some negative results related to Poissonian pair correlation problems*


### Inhomogeneous Pair Correlations, Lower Limits, and Asymptotic Densities

`PaperLib.NumberTheory.Equidistribution.InhomPairCorrelation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/InhomPairCorrelation/Defs.lean) · 49 public theorems · 6 definitions · 679 lines

Flags: 1 formalization caveat

This module establishes the foundational definitions and elementary properties for inhomogeneous pair correlations of real sequences modulo $1$, their $\gamma = 0$ equivalence with the canonical homogeneous predicate `Real.HasPoissonianPairCorrelation`, lower pair-correlation limits, asymptotic distributions and densities on $[0, 1]$, and $1$-periodic fractional-part extensions:

- **Inhomogeneous pair-correlation counting function (`Real.inhomPairCorrelationCount`)**: normalized count of distinct index pairs $(m, n) \in \{1, \dots, N\}^2$ with $\|x_m - x_n - \gamma\| \le s / N$, together with boundary evaluations (`Real.inhomPairCorrelationCount_zero`, `Real.inhomPairCorrelationCount_one`, `Real.inhomPairCorrelationCount_eq_zero_of_neg`), bounds (`Real.inhomPairCorrelationCount_nonneg`, `Real.inhomPairCorrelationCount_le_sub_one`), scale monotonicity (`Real.inhomPairCorrelationCount_mono_scale`), $\mathbb{Z}$-translation and reflection symmetries (`Real.inhomPairCorrelationCount_add_intCast`, `Real.inhomPairCorrelationCount_sub_intCast`, `Real.inhomPairCorrelationCount_add_one`, `Real.inhomPairCorrelationCount_sub_one`, `Real.inhomPairCorrelationCount_neg`, `Real.inhomPairCorrelationCount_one_sub`, `Real.inhomPairCorrelationCount_seq_add_intCast`), and the $\gamma = 0$ identification with `Real.pairCorrelationCount` (`Real.inhomPairCorrelationCount_zero_eq_pairCorrelationCount`).
- **Inhomogeneous Poissonian pair correlations (`Real.HasInhomPoissonianPairCorrelations`)**: convergence of `Real.inhomPairCorrelationCount x γ s N` to $2s$ for all $s > 0$, invariance under integer shifts, reflections $\gamma \mapsto -\gamma$ and $\gamma \mapsto 1 - \gamma$, sequence congruence modulo $1$ (`Real.hasInhomPoissonianPairCorrelations_congr_seq`), and the $\gamma = 0$ equivalence with `Real.HasPoissonianPairCorrelation` (`Real.hasInhomPoissonianPairCorrelations_zero_iff`).
- **Lower pair correlation (`Real.lowerPairCorrelation`)**: extended nonnegative lower limit $\liminf_{N \to \infty} \mathrm{ENNReal.ofReal}(R_2(x, \gamma, s, N))$, monotonicity, symmetries, and vanishing criteria (`Real.lowerPairCorrelation_eq_zero_of_tendsto_zero`, `Real.lowerPairCorrelation_eq_zero_of_eventually_zero`).
- **Asymptotic distribution and density (`Real.HasAsymptoticDistribution`, `Real.HasAsymptoticDensity`)**: empirical cumulative distribution convergence on $[0, 1]$ and representation as an indefinite Lebesgue integral of an integrable nonnegative density.
- **$1$-periodic extensions (`Real.periodicModOne`)**: $1$-periodic extension $x \mapsto g(\{x\})$, invariance under integer shifts, agreement with $g$ on $[0, 1)$ and almost everywhere on $[0, 1]$ (`Real.periodicModOne_ae_eq_on_Icc`), and global a.e.-strong measurability (`Real.aestronglyMeasurable_periodicModOne_of_integrableOn`).
- **Benchmark sanity checks**: explicit evaluation and non-$\gamma$-PPC / vanishing lower-correlation witnesses for constant sequences (`Real.inhomPairCorrelationCount_const`, `Real.not_hasInhomPoissonianPairCorrelations_const`, `Real.lowerPairCorrelation_const_zero`).

**Main declarations**

- `Real.inhomPairCorrelationCount`, `Real.inhomPairCorrelationCount_def`, `Real.inhomPairCorrelationCount_zero`, `Real.inhomPairCorrelationCount_one`, `Real.inhomPairCorrelationCount_eq_zero_of_neg`, `Real.inhomPairCorrelationCount_nonneg`, `Real.inhomPairCorrelationCount_le_sub_one`, `Real.inhomPairCorrelationCount_mono_scale`, `Real.inhomPairCorrelationCount_add_intCast`, `Real.inhomPairCorrelationCount_sub_intCast`, `Real.inhomPairCorrelationCount_add_one`, `Real.inhomPairCorrelationCount_sub_one`, `Real.inhomPairCorrelationCount_neg`, `Real.inhomPairCorrelationCount_one_sub`, `Real.inhomPairCorrelationCount_seq_add_intCast`, `Real.inhomPairCorrelationCount_zero_eq_pairCorrelationCount`: inhomogeneous pair-correlation counting function and its basic bounds, symmetries, and $\gamma = 0$ bridge.
- `Real.HasInhomPoissonianPairCorrelations`, `Real.hasInhomPoissonianPairCorrelations_def`, `Real.hasInhomPoissonianPairCorrelations_iff`, `Real.hasInhomPoissonianPairCorrelations_add_intCast_iff`, `Real.hasInhomPoissonianPairCorrelations_neg_iff`, `Real.hasInhomPoissonianPairCorrelations_one_sub_iff`, `Real.hasInhomPoissonianPairCorrelations_congr_seq`, `Real.hasInhomPoissonianPairCorrelations_zero_iff`: inhomogeneous Poissonian pair correlations and $\gamma = 0$ equivalence with `Real.HasPoissonianPairCorrelation`.
- `Real.lowerPairCorrelation`, `Real.lowerPairCorrelation_def`, `Real.lowerPairCorrelation_mono_scale`, `Real.lowerPairCorrelation_add_intCast`, `Real.lowerPairCorrelation_neg`, `Real.lowerPairCorrelation_one_sub`, `Real.lowerPairCorrelation_eq_zero_of_tendsto_zero`, `Real.lowerPairCorrelation_eq_zero_of_eventually_zero`: lower pair-correlation limits.
- `Real.HasAsymptoticDistribution`, `Real.hasAsymptoticDistribution_def`, `Real.hasAsymptoticDistribution_iff`, `Real.HasAsymptoticDistribution.congr_on_Icc`, `Real.HasAsymptoticDensity`, `Real.hasAsymptoticDensity_def`, `Real.hasAsymptoticDensity_iff`, `Real.HasAsymptoticDensity.hasAsymptoticDistribution`, `Real.HasAsymptoticDensity.integrableOn`, `Real.HasAsymptoticDensity.ae_nonneg`: asymptotic distribution and density on $[0, 1]$.
- `Real.periodicModOne`, `Real.periodicModOne_def`, `Real.periodicModOne_add_intCast`, `Real.periodicModOne_sub_intCast`, `Real.periodicModOne_add_one`, `Real.periodicModOne_sub_one`, `Real.periodicModOne_fract`, `Real.periodicModOne_eq_of_mem_Ico`, `Real.periodicModOne_ae_eq_on_Icc`, `Real.aestronglyMeasurable_periodicModOne_of_integrableOn`: $1$-periodic fractional-part extensions.
- `Real.inhomPairCorrelationCount_const`, `Real.not_hasInhomPoissonianPairCorrelations_const`, `Real.lowerPairCorrelation_const_zero`: constant-sequence benchmark checks.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Rudnick & Zaharescu 1999](https://doi.org/10.4064/aa-89-3-283-293), *A metric result on the pair correlation of fractional parts of sequences*; [Aistleitner, Larcher & Lewko 2017](https://doi.org/10.1007/s11856-017-1597-5), *Additive energy and the Hausdorff dimension of the exceptional set in metric pair correlation problems*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*


### Asymptotic Natural Density on Finite Unions of Intervals and Integer Polynomials

`PaperLib.NumberTheory.Equidistribution.IntervalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/IntervalDensity.lean) · 35 public theorems · 0 definitions · 640 lines

This module bridges equidistribution modulo one (`Real.IsEquidistributedModOne`) with zero-based asymptotic natural density (`ProbabilityTheory.HasAsymptoticDensity` and `ProbabilityTheory.setAsymptoticDensity`) and one-dimensional Lebesgue measure (`MeasureTheory.volume`) on single intervals and finite unions of order-connected subsets of $[0, 1]$ and $(0, 1)$, and specializes the resulting measure-density formulas to irrational scalar multiples of nonconstant integer polynomials:

- Single-interval and singleton asymptotic natural density for any sequence $s : \mathbb{N} \to \mathbb{R}$ equidistributed modulo one across closed, open, and half-open intervals as well as general `Set.OrdConnected` subsets $I \subseteq [0, 1]$.
- Finite-union asymptotic natural density $\lambda\bigl(\bigcup_{I \in S} I\bigr)$ via strong induction on $|S|$ and modular additivity of empirical densities and Lebesgue measure, with $(0, 1)$, indexed `Finset` / `Finite`, positive-index ($0 < n$), `ENNReal.toReal`, and `ProbabilityTheory.setAsymptoticDensity` specializations.
- Weyl--Lawton well-distribution and equidistribution modulo one for $n \mapsto \rho f(n)$ ($f \in \mathbb{Z}[X]$, $\deg f \ge 1$, $\rho \in \mathbb{R}$), finite-interval-union asymptotic natural density corollaries, and a degree-sharpness counterexample at $f = 1$, $\rho = \sqrt{2}$, and $J = (0, 1 / 2)$.

**Main declarations**

- `Real.IsEquidistributedModOne.hasAsymptoticDensity_singleton`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_Icc`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_Ioo`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_Ico`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_Ioc`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_of_ordConnected`: singleton, endpoint-interval, and general order-connected interval asymptotic densities.
- `Real.IsEquidistributedModOne.hasAsymptoticDensity_biUnion_ordConnected`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_biUnion_ordConnected_Ioo`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_finset_biUnion_ordConnected`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_iUnion_ordConnected`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_iUnion_ordConnected_Ioo`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_pos_biUnion_ordConnected`, `Real.IsEquidistributedModOne.hasAsymptoticDensity_pos_iUnion_ordConnected`, `Real.IsEquidistributedModOne.setAsymptoticDensity_biUnion_ordConnected`, `Real.IsEquidistributedModOne.setAsymptoticDensity_iUnion_ordConnected`: finite-union Lebesgue density formulas.
- `Real.isWellDistributedModOne_mul_intPolynomial_eval`, `Real.isEquidistributedModOne_mul_intPolynomial_eval`, `Real.isWellDistributedModOne_mul_intPolynomial_eval_iff`, `Real.isEquidistributedModOne_mul_intPolynomial_eval_iff`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_biUnion`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_biUnion_Ioo`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_finset_biUnion`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_iUnion`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_iUnion_Ioo`, `Real.hasAsymptoticDensity_pos_fract_mul_intPolynomial_eval_biUnion`, `Real.hasAsymptoticDensity_pos_fract_mul_intPolynomial_eval_biUnion_Ioo`, `Real.hasAsymptoticDensity_pos_fract_mul_intPolynomial_eval_iUnion`, `Real.hasAsymptoticDensity_pos_fract_mul_intPolynomial_eval_iUnion_Ioo`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_biUnion_toReal`, `Real.hasAsymptoticDensity_fract_mul_intPolynomial_eval_iUnion_toReal`, `Real.hasAsymptoticDensity_pos_fract_mul_intPolynomial_eval_biUnion_toReal`, `Real.hasAsymptoticDensity_pos_fract_mul_intPolynomial_eval_iUnion_toReal`, `Real.setAsymptoticDensity_fract_mul_intPolynomial_eval_biUnion`, `Real.setAsymptoticDensity_fract_mul_intPolynomial_eval_iUnion`, `Real.not_hasAsymptoticDensity_fract_mul_const_intPolynomial`: integer-polynomial Weyl--Lawton theorems, interval-union density specializations, and degree sharpness.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Buck 1946](https://doi.org/10.2307/2371785), *The Measure Theoretic Approach to Density*


### Jordan-Measurable Equidistribution and Zero-Frontier Helpers

`PaperLib.NumberTheory.Equidistribution.JordanSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/JordanSet.lean) · 11 public theorems · 0 definitions · 343 lines

This module extends multidimensional equidistribution modulo one (`Real.IsEquidistributedModOneMulti`) from axis-aligned boxes to arbitrary Jordan-measurable subsets $S \subseteq [0, 1)^k$ whose topological frontier satisfies $\lambda(\partial S) = 0$, and provides a hyperplane / half-space zero-frontier toolkit together with planar Fubini area integral formulas in dimension $k = 2$. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `Real.tendsto_cesaro_mem_of_isEquidistributedModOneMulti_of_volume_frontier_eq_zero`: if $s : \mathbb{N} \to \mathbb{R}^k$ is equidistributed modulo $1$ and $S \subseteq [0, 1)^k$ has $\lambda(\partial S) = 0$, then the empirical frequency of $\{s_n\} \in S$ converges to $\lambda(S)$.
- `Real.volume_hyperplane_eq_zero`, `Real.volume_frontier_unitCube_eq_zero`, `Real.volume_frontier_halfSpace_lt_eq_zero`, `Real.volume_frontier_halfSpace_gt_eq_zero`, `Real.volume_frontier_halfSpace_le_eq_zero`, `Real.volume_frontier_halfSpace_ge_eq_zero`, `Real.volume_frontier_inter_eq_zero`, `Real.volume_frontier_union_eq_zero`: zero-frontier building blocks for affine half-spaces, $[0, 1)^k$, finite intersections, and finite unions.
- `Real.volume_real_fin_two_eq_integral`, `Real.volume_real_fin_two_eq_integral_swap`: planar Fubini area integral formulas for measurable subsets $S \subseteq [0, 1)^2$.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


### Logarithmic Density on the Natural Numbers

`PaperLib.NumberTheory.Equidistribution.LogarithmicDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/LogarithmicDensity.lean) · 26 public theorems · 2 definitions · 399 lines

Flags: 1 formalization caveat

This module develops harmonic logarithmic partial density `Nat.logPartialDensity` and logarithmic density `Nat.HasLogarithmicDensity` for subsets $A \subseteq \mathbb{N}$ under standard Lean axioms:

- Definitions and basic algebraic/order API for `Nat.logPartialDensity`: nonnegativity, monotonicity, empty set, finite additivity on disjoint sets, set difference, complement, and the symmetric-difference bound `Nat.abs_logPartialDensity_sub_le_symmDiff`.
- Properties of `Nat.HasLogarithmicDensity`: uniqueness, bounds $0 \le d \le 1$, monotonicity, vanishing on $\emptyset$, finite sets (`Set.Finite.hasLogarithmicDensity_zero`), and subsets of zero-density sets, full density $1$ on $\mathbb{N}$, complementation, finite additivity, set difference, and invariance under symmetric differences of logarithmic density $0$.
- Discrete-to-continuous equivalence `Nat.hasLogarithmicDensity_iff_nat` and vanishing of the logarithmic density of the prime numbers `Nat.hasLogarithmicDensity_primes_zero` via the Meissel--Mertens estimate.

**Main declarations**

- `Nat.logPartialDensity`, `Nat.HasLogarithmicDensity`: harmonic partial density and logarithmic density of subsets of $\mathbb{N}$.
- `Nat.abs_logPartialDensity_sub_le_symmDiff`, `Nat.HasLogarithmicDensity.congr_of_symmDiff_zero`: symmetric-difference stability of logarithmic partial density and logarithmic density.
- `Set.Finite.hasLogarithmicDensity_zero`: every finite subset of $\mathbb{N}$ has logarithmic density $0$.
- `Nat.hasLogarithmicDensity_iff_nat`: discrete integer-parameter characterization of logarithmic density.
- `Nat.hasLogarithmicDensity_primes_zero`: the set of prime numbers has logarithmic density $0$.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Buck 1946](https://doi.org/10.2307/2371785), *The Measure Theoretic Approach to Density*; [Diaconis 1977](https://doi.org/10.1214/aop/1176995891), *The Distribution of Leading Digits and Uniform Distribution Mod 1*


### Logarithmic Weyl Criterion and Logarithmic Benford Sequences

`PaperLib.NumberTheory.Equidistribution.LogarithmicWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/LogarithmicWeyl.lean) · 17 public theorems · 9 definitions · 1,197 lines

This module develops logarithmic equidistribution modulo one with its harmonic and functional Weyl criteria, the logarithmic Benford law together with Diaconis's equivalence, and the base-$g$ leading-digits bridge, all proved under standard Lean axioms:

- Logarithmic equidistribution modulo one `Real.IsLogEquidistributedModOne`, equivalence of half-open, closed, and open interval formulations, invariance under modifications on sets of logarithmic density zero, and Weyl's criterion in positive-integer, nonzero-integer, continuous-observable on `UnitAddCircle`, and continuous $1$-periodic forms.
- Logarithmic Benford sequences `Real.IsLogBenfordSeq`, Diaconis's equivalence `Real.isLogBenfordSeq_iff_isLogEquidistributedModOne_logb`, and the base-$g$ leading-digit characterization `Nat.leadingDigits_eq_iff_mantissa_mem`.

**Main declarations**

- `Real.IsLogEquidistributedModOne`, `Real.isLogEquidistributedModOne_iff_Icc`, `Real.isLogEquidistributedModOne_iff_Ioo`, `Real.isLogEquidistributedModOne_iff_Ioc`: logarithmic equidistribution modulo one and interval-endpoint equivalences.
- `Real.isLogEquidistributedModOne_congr_zero_logDensity`: invariance of logarithmic equidistribution modulo one under modifications on sets of logarithmic density zero.
- `Real.isLogEquidistributedModOne_iff_tendsto_stdExp`, `Real.isLogEquidistributedModOne_iff_tendsto_stdExp_int`, `Real.isLogEquidistributedModOne_iff_forall_continuousMap`, `Real.isLogEquidistributedModOne_iff_forall_periodic`: Weyl's criterion for logarithmic equidistribution modulo one.
- `Real.IsLogBenfordSeq`, `Real.isLogBenfordSeq_iff_isLogEquidistributedModOne_logb`: logarithmic Benford sequences and Diaconis's equivalence with logarithmic equidistribution of $\log_g a_n$ modulo one.
- `Nat.leadingDigits_eq_iff_mantissa_mem`: equivalence between matching leading base-$g$ digits and base-$g$ mantissa membership.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Diaconis 1977](https://doi.org/10.1214/aop/1176995891), *The Distribution of Leading Digits and Uniform Distribution Mod 1*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*


### Smooth Test-Function Sufficiency and Metric Variance Criteria for Pair Correlation

`PaperLib.NumberTheory.Equidistribution.MetricPairCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/MetricPairCorrelation.lean) · 14 public theorems · 3 definitions · 1,283 lines

This module establishes the smooth approximation, subsequence interpolation, and metric `L²` variance criteria for Poissonian pair correlation:

- Smooth majorant and minorant sandwiching (`Real.pairCorrelationCount_le_smoothPairCorrelation`, `Real.smoothPairCorrelation_le_pairCorrelationCount`, `Real.smoothPairCorrelation_indicator_Icc_eq`) and existence of smooth even compactly supported majorant and minorant cutoffs (`Real.exists_smooth_even_majorant`, `Real.exists_smooth_even_minorant`).
- Marklof's continuous compactly supported test-function characterization (`Real.tendsto_smoothPairCorrelation_of_hasPoissonianPairCorrelation`, `Real.hasPoissonianPairCorrelation_iff_tendsto_smooth_all`), subsequence interpolation along monotone unbounded window sequences satisfying `u (j + 1) / u j → 1` (`Real.hasPoissonianPairCorrelation_tfae`, `Real.hasPoissonianPairCorrelation_of_cutoff_family_subseq`, `Real.hasPoissonianPairCorrelation_of_tendsto_rat_subseq`, `Real.hasPoissonianPairCorrelation_of_tendsto_smooth_subseq`, `Real.hasPoissonianPairCorrelation_of_tendsto_smooth`).
- Localized and global metric `L²`-variance criteria on compact positive intervals `[a₀, b₀] ⊂ (0, ∞)` under power-logarithmic bounds `C * N ^ (-δ) * (log (2 * N)) ^ p` (`Real.ae_hasPoissonianPairCorrelation_Icc_of_mean_square_rpow`, `Real.isMetricPoissonian_of_mean_square_rpow`).

**Main declarations**

- `Real.pairCorrelationCount_le_smoothPairCorrelation`, `Real.smoothPairCorrelation_le_pairCorrelationCount`, `Real.smoothPairCorrelation_indicator_Icc_eq`, `Real.exists_smooth_even_majorant`, `Real.exists_smooth_even_minorant`: smooth sandwich bounds, indicator equality, and even cutoff existence.
- `Real.tendsto_smoothPairCorrelation_of_hasPoissonianPairCorrelation`, `Real.hasPoissonianPairCorrelation_iff_tendsto_smooth_all`, `Real.hasPoissonianPairCorrelation_tfae`, `Real.hasPoissonianPairCorrelation_of_cutoff_family_subseq`, `Real.hasPoissonianPairCorrelation_of_tendsto_rat_subseq`, `Real.hasPoissonianPairCorrelation_of_tendsto_smooth_subseq`, `Real.hasPoissonianPairCorrelation_of_tendsto_smooth`: Marklof's test-function equivalence and subsequence interpolation for Poissonian pair correlation.
- `Real.ae_hasPoissonianPairCorrelation_Icc_of_mean_square_rpow`, `Real.isMetricPoissonian_of_mean_square_rpow`: localized and global metric `L²`-variance criteria.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudnick & Zaharescu 1999](https://doi.org/10.4064/aa-89-3-283-293), *A metric result on the pair correlation of fractional parts of sequences*; [Aistleitner, Larcher & Lewko 2017](https://doi.org/10.1007/s11856-017-1597-5), *Additive energy and the Hausdorff dimension of the exceptional set in metric pair correlation problems*


### Asymptotic Perturbation, Metric Weyl Criteria, and the Mendès France Spectrum

`PaperLib.NumberTheory.Equidistribution.MetricSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/MetricSpectrum.lean) · 19 public theorems · 4 definitions · 926 lines

This module develops asymptotic modulo-$\mathbb{Z}$ perturbation stability of equidistribution modulo one, the Davenport–Erdős–LeVeque second-moment metric criterion, Koksma's almost-everywhere equidistribution theorem for exponential sequences $\zeta \alpha^n$ ($\alpha > 1$), and the invariance, Lebesgue nullity, and generic emptiness on exponential sequences of the Mendès France spectrum:

- Asymptotic nearest-integer perturbation stability (`Real.IsEquidistributedModOne.of_tendsto_distInt_sub_zero`, `Real.isEquidistributedModOne_congr_tendsto_distInt_zero`, `Real.IsEquidistributedModOne.of_tendsto_sub_zero`).
- The Davenport–Erdős–LeVeque metric exponential-sum criterion (`Real.tendsto_stdExp_avg_zero_ae_of_summable`, `Real.isEquidistributedModOne_ae_of_summable`) and Koksma's exponential equidistribution theorem (`Real.ae_isEquidistributedModOne_mul_pow`).
- The Mendès France spectrum `Real.mendesFranceSpectrum`, its structural invariances and constant/integer/linear benchmarks, universal Lebesgue nullity (`Real.volume_mendesFranceSpectrum_eq_zero`), and almost-everywhere emptiness along $\xi \alpha^n$ for $\alpha > 1$ (`Real.ae_mendesFranceSpectrum_mul_pow_eq_empty`).

**Main declarations**

- `Real.IsEquidistributedModOne.of_tendsto_distInt_sub_zero`, `Real.isEquidistributedModOne_congr_tendsto_distInt_zero`, `Real.IsEquidistributedModOne.of_tendsto_sub_zero`: stability of equidistribution modulo one under perturbations with $\|t_n - s_n\| \to 0$ or $t_n - s_n \to 0$.
- `Real.tendsto_stdExp_avg_zero_ae_of_summable`, `Real.isEquidistributedModOne_ae_of_summable`: Davenport–Erdős–LeVeque almost-everywhere Weyl criterion on finite measure spaces.
- `Real.ae_isEquidistributedModOne_mul_pow`: Koksma's theorem that $n \mapsto \zeta \alpha^n$ is equidistributed modulo one for Lebesgue-almost every $\zeta \in \mathbb{R}$ when $\alpha > 1$.
- `Real.mendesFranceSpectrum`: the Mendès France spectrum $\mathrm{sp}(s)$ of irrational frequencies $\theta \in (0, 1)$ for which $n \mapsto s_n - n\theta$ fails to be equidistributed modulo $1$.
- `Real.mendesFranceSpectrum_const_eq_empty`, `Real.mendesFranceSpectrum_intCast_eq_empty`, `Real.mem_mendesFranceSpectrum_nat_mul`, `Real.mendesFranceSpectrum_add_const`, `Real.mendesFranceSpectrum_add_int`, `Real.mendesFranceSpectrum_shift`, `Real.mendesFranceSpectrum_congr_tendsto_distInt_zero`: benchmarks and structural invariances of the Mendès France spectrum.
- `Real.volume_mendesFranceSpectrum_eq_zero`, `Real.ae_mendesFranceSpectrum_mul_pow_eq_empty`: Lebesgue nullity of $\mathrm{sp}(s)$ for every sequence $s$ and almost-everywhere emptiness of $\mathrm{sp}((\xi \alpha^n)_{n \ge 1})$ for $\alpha > 1$.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Bernik & Dodson 1999](https://doi.org/10.1017/cbo9780511565991), *Metric Diophantine Approximation on Manifolds*; [Corvaja & Zannier 2004](https://doi.org/10.1007/bf02392563), *On the rational approximations to the powers of an algebraic number: Solution of two problems of Mahler and Mendès France*; [Davenport, Erdős & LeVeque 1963](https://doi.org/10.1307/mmj/1028998917), *On Weyl's criterion for uniform distribution*


### Multidimensional Equidistribution Modulo One and Kronecker--Weyl Theorem

`PaperLib.NumberTheory.Equidistribution.MultiDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/MultiDim.lean) · 42 public theorems · 4 definitions · 1,405 lines

This module develops multidimensional equidistribution modulo one for sequences $s : \mathbb{N} \to \mathbb{R}^k$ ($k \in \mathbb{N}$), connecting half-open box discrepancies, uniform distribution in $[0, 1]^k$, subcube grid approximations, multidimensional Weyl criteria on `UnitAddTorus (Fin k)`, and the multidimensional Kronecker--Weyl theorem under $\mathbb{Q}$-linear independence of $(1, \theta_0, \dots, \theta_{k-1})$.

**Main declarations**

- `Real.IsEquidistributedModOneMulti`: `1`-indexed sequential equidistribution modulo `1` on `ℕ → Fin k → ℝ`, with permanence, `0`-indexed `Finset.range` equivalence, coordinate projection, singleton-hyperplane zero-density, `IsUniformlyDistributedCube`, open/anchored box, and `Fin 1` equivalences (`Real.isEquidistributedModOneMulti_finOne_iff`).
- `Real.gridBox`: half-open subcubes partitioning $[0, 1)^k$, with public API (`Real.gridBox_def`, `Real.mem_gridBox_iff`, `Real.measurableSet_gridBox`, `Real.gridBox_subset_unitCube`, `Real.pairwiseDisjoint_gridBox`, `Real.exists_mem_gridBox_of_mem_unitCube`, `Real.dist_le_inv_of_mem_gridBox`, `Real.isPreconnected_gridBox`, `Real.tendsto_cesaro_gridBox`).
- `Real.measurePreserving_torusMk_unitCube`, `Real.integral_unitCube_torusMk`, `Real.tendsto_cesaro_continuousMap_of_isEquidistributedModOneMulti`, `Real.tendsto_cesaro_continuousMap_complex_of_isEquidistributedModOneMulti`, `Real.isEquidistributedModOneMulti_of_forall_continuousMap`, `Real.isEquidistributedModOneMulti_iff_forall_continuousMap`, `Real.isEquidistributedModOneMulti_iff_forall_continuousMap_complex`, `Real.isEquidistributedModOneMulti_iff_forall_mFourier`: multidimensional Weyl criteria on `UnitAddTorus (Fin k)`.
- `Real.isEquidistributedModOneMulti_nat_mul_add_iff`, `Real.isEquidistributedModOneMulti_nat_mul_iff`, `Real.isEquidistributedModOneMulti_nat_mul_add_of_linearIndependent`, `Real.tendsto_card_filter_fract_nat_mul_add_Ico`, `Real.tendsto_card_filter_fract_nat_mul_add_Ico_zero`, `Real.tendsto_card_filter_fract_nat_mul_add_Ioo`, `Real.linearIndependent_cons_one_sqrt_two_sqrt_three`, `Real.isEquidistributedModOneMulti_nat_mul_sqrt_two_sqrt_three`, `Real.not_isEquidistributedModOneMulti_nat_mul_sqrt_two_two_sqrt_two`: multidimensional Kronecker--Weyl theorem and $k = 2$ witnesses.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


### Multivariate Weyl Equidistribution and Polynomial Density on Tori

`PaperLib.NumberTheory.Equidistribution.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Multivariate.lean) · 18 public theorems · 0 definitions · 577 lines

This module develops the multivariate Weyl criterion for sequences on `UnitAddTorus d = (ℝ / ℤ)^d` over a finite index type `d`, its Cramér--Wold equivalence with one-dimensional equidistribution modulo one of all nontrivial integer linear combinations, the multivariate Weyl polynomial equidistribution and density theorems, one-dimensional density corollaries on `UnitAddCircle`, and positive and negative sharpness witnesses on `UnitAddTorus (Fin 2)`.

**Main declarations**

- `UnitAddTorus.mFourier_torusMk_eq_stdExp`: character bridge to `CircleMethod.stdExp`.
- `UnitAddTorus.tendsto_cesaro_continuousMap_of_tendsto_mFourier`, `UnitAddTorus.tendsto_cesaro_continuousMap_iff_tendsto_mFourier`, `UnitAddTorus.denseRange_of_tendsto_mFourier`: multivariate Weyl criterion and density on `UnitAddTorus d`.
- `UnitAddTorus.tendsto_cesaro_mFourier_of_forall_isEquidistributedModOne`, `UnitAddTorus.tendsto_cesaro_continuousMap_of_forall_isEquidistributedModOne`, `UnitAddTorus.forall_isEquidistributedModOne_iff_tendsto_continuousMap`, `UnitAddTorus.denseRange_torusMk_of_forall_isEquidistributedModOne`, `UnitAddTorus.denseRange_torusMk_shift_of_forall_isEquidistributedModOne`: Cramér--Wold reduction from toral equidistribution and shifted-tail density to scalar equidistribution modulo one.
- `UnitAddTorus.tendsto_cesaro_continuousMap_polynomial_eval`, `UnitAddTorus.denseRange_torusMk_polynomial_eval`, `UnitAddTorus.denseRange_torusMk_polynomial_eval_iff`, `UnitAddTorus.denseRange_torusMk_polynomial_eval_shift`: multivariate Weyl polynomial equidistribution and density on `UnitAddTorus d`.
- `Real.denseRange_polynomial_eval_unitAddCircle`, `Real.denseRange_polynomial_eval_unitAddCircle_iff`, `Real.dense_image_pnat_polynomial_eval_unitAddCircle`: 1D Weyl polynomial density on `UnitAddCircle`.
- `UnitAddTorus.denseRange_torusMk_sqrt_two_linear_sq`, `UnitAddTorus.not_denseRange_torusMk_sqrt_two_diag`: positive and negative sharpness witnesses on `UnitAddTorus (Fin 2)`.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


### Multivariate Polynomial Zero-Locus Density, Linear Restrictions, and Simultaneous Weyl

`PaperLib.NumberTheory.Equidistribution.MvPolynomialWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/MvPolynomialWeyl.lean) · 43 public theorems · 4 definitions · 1,449 lines

This module develops multivariate polynomial equidistribution and lattice-density tools modulo one over $\mathbb{Z}^d$ and the compact torus $(\mathbb{R}/\mathbb{Z})^\iota$:

- Quantitative Schwartz--Zippel bounds on integer boxes and symmetric cubes, proving that the zero locus of any nonzero multivariate polynomial has upper Banach density $0$ and its complement has uniform density $1$ (`Dynamics.upperBanachDensityZN_mvPolynomial_eq_zero`, `Dynamics.hasUniformDensity_mvPolynomial_ne_zero`).
- Degree preservation along generic integer lines $x \mapsto (a_1 x, \dots, a_d x)$ on a subset of uniform density $1$ (`Dynamics.hasUniformDensity_natDegree_linearRestriction`, `Dynamics.exists_hasUniformDensity_one_natDegree_linearRestriction`).
- Base-$B$ Kronecker polynomial substitution `MvPolynomial.kroneckerAlgHom`, preserving $\mathbb{Q}$-linear independence (`MvPolynomial.linearIndependent_kroneckerAlgHom`).
- Multidimensional Weyl's criterion on `UnitAddTorus`, simultaneous $1$-dimensional polynomial Weyl equidistribution, and simultaneous multivariate polynomial Diophantine approximation (`Real.isEquidistributedModOneTuple_iff_tendsto_stdExp`, `Real.exists_mvPolynomial_distInt_lt`).

**Main declarations**

- `Dynamics.card_filter_boxWindow_mvPolynomial_eq_zero_le`, `Dynamics.cubeDensity_mvPolynomial_eq_zero_le`: quantitative Schwartz--Zippel bounds.
- `Dynamics.upperBanachDensityZN_mvPolynomial_eval_cast_eq_zero`, `Dynamics.upperBanachDensityZN_mvPolynomial_eq_zero`, `Dynamics.hasUniformDensity_mvPolynomial_eq_zero`, `Dynamics.hasUniformDensity_mvPolynomial_ne_zero`: zero-locus Banach and uniform densities.
- `Dynamics.hasUniformDensity_natDegree_linearRestriction`, `Dynamics.exists_hasUniformDensity_one_natDegree_linearRestriction`, `Dynamics.exists_intVec_natDegree_linearRestriction_of_pos`, `Dynamics.hasUniformDensity_natDegree_linearRestriction_forall`, `Dynamics.exists_intVec_natDegree_linearRestriction_forall`: generic degree preservation under linear restrictions $x \mapsto a x$.
- `MvPolynomial.kroneckerAlgHom`, `MvPolynomial.kroneckerAlgHom_eq_zero_of_totalDegree_lt`, `MvPolynomial.linearIndependent_kroneckerAlgHom`: Kronecker substitution and independence.
- `Real.IsEquidistributedModOneTuple`, `Real.isEquidistributedModOneTuple_iff_tendsto_stdExp`, `Real.isEquidistributedModOneTuple_polynomial_eval_iff`, `Real.exists_nat_distInt_lt_of_isEquidistributedModOneTuple`: multidimensional Weyl theory.
- `Real.exists_ratBasis_one_add`, `Real.isEquidistributedModOneTuple_mvPolynomial_kronecker`, `Real.exists_mvPolynomial_distInt_lt`, `Real.exists_mvPolynomial_distInt_lt_of_linearIndependent_with_rat`, `Real.exists_mvPolynomial_distInt_lt_of_ratSpan_dvd`: multivariate simultaneous Diophantine approximation under standard Lean axioms.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mignotte 1988](https://doi.org/10.1016/0022-314x(88)90014-5), *An inequality about irreducible factors of integer polynomials*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*


### Normal Numbers, Universal Digit Expansions, and Borel's Normal Number Theorem

`PaperLib.NumberTheory.Equidistribution.NormalNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/NormalNumber.lean) · 59 public theorems · 8 definitions · 1,193 lines

This module develops universal (disjunctive) and normal base-$m$ digit expansions of real numbers, equidistribution modulo $1$ and integer-dilation density for `Real.IsNormalInBase`, Borel's normal number theorem via Birkhoff's pointwise ergodic theorem on uniform infinite-product spaces, and simultaneous almost-everywhere normality of $t \in (0, 1)$ and $\{t^{-1}\}$.

**Main declarations**

- `Real.IsUniversalDigits`, `Real.HasUniversalDigits`: universal base-$m$ digit sequences and reals, with `Real.IsUniversalDigits.frequently_word`, `Real.isUniversalDigits_shift_iff`, `Real.HasUniversalDigits.isProperDigits`, `Real.HasUniversalDigits.digits_eq`, `Real.HasUniversalDigits.mem_Ioo`, `Real.HasUniversalDigits.irrational`, `Real.HasUniversalDigits.exists_fract_pow_mul_mem_Ioo`, `Real.HasUniversalDigits.denseRange_fract_pow_mul`, and `Real.HasUniversalDigits.not_subset_of_isNowhereDense`.
- `Real.radixVal`, `Real.ofDigits_of_mem_wordCylinder`, `Real.digits_mem_wordCylinder_iff_of_mem_Ico`: big-endian base-$m$ word values and cylinders.
- `Real.IsNormalDigits`, `Real.IsNormalInBase.isNormalDigits_digits`, `Real.IsNormalInBase.hasUniversalDigits_of_mem_Ico`, `Real.IsNormalInBase.isEquidistributedModOne`, `Real.IsNormalInBase.int_mul_isEquidistributedModOne`, `Real.IsNormalInBase.exists_fract_int_mul_pow_mem_Ioo`, `Real.IsNormalInBase.denseRange_int_mul_pow`, `Real.IsNormalInBase.not_subset_int_mul_pow_of_isNowhereDense`: normal digit sequences and equidistribution modulo $1$ for `Real.IsNormalInBase`.
- `Real.radixUniformPMF`, `Real.radixUniformMeasure`, `Real.measurable_digits`, `Real.map_digits_volume_restrict_Ico`, `Real.map_ofDigits_radixUniformMeasure`, `Real.ae_radixUniformMeasure_isNormalDigits`, `Real.ae_restrict_Ico_isNormalInBase`, `Real.ae_restrict_Ioo_isNormalInBase`, `Real.ae_restrict_Ioo_hasUniversalDigits`: uniform product measure on $\mathbb{N} \to \mathrm{Fin}\, m$ and Borel's normal number theorem.
- `Real.volume_preimage_inv_Ioo_eq_zero`, `Real.volume_preimage_fract_inv_Ioo_eq_zero`, `Real.ae_restrict_Ioo_isNormalInBase_and_inv`, `Real.ae_restrict_Ioo_hasUniversalDigits_and_inv`, `Real.exists_mem_Ioo_isNormalInBase_and_inv`: Lebesgue-null preimage invariance under $t \mapsto \{t^{-1}\}$ and joint normality of $t$ and $\{t^{-1}\}$ on $(0, 1)$.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Schmidt 1960](https://doi.org/10.2140/pjm.1960.10.661), *On normal numbers*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*; [Schmeling 1997](https://doi.org/10.1017/s0143385797079182), *Symbolic dynamics for β-shifts and self-normal numbers*; [Becher & Figueira 2002](https://doi.org/10.1016/s0304-3975(01)00170-0), *An example of a computable absolutely normal number*


### Pair Correlation Modulo One and the Metric Poissonian Property

`PaperLib.NumberTheory.Equidistribution.PairCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/PairCorrelation.lean) · 51 public theorems · 4 definitions · 494 lines

Flags: 1 formalization caveat

This module develops the foundational combinatorial and measure-theoretic API for pair correlation modulo one and the metric Poissonian property of real sequences `a : ℕ → ℝ`:

- Ordered off-diagonal pair-correlation index sets `Real.pairCorrelationPairs` on `{1, …, N} × {1, …, N}` with nearest-integer spacing threshold `Real.distInt (a n - a m) ≤ s / N`, together with membership characterizations, swap invariance, degenerate cases, negation, translation, integer-perturbation, and fractional-part invariance, and window-threshold subset and cardinality monotonicity (`Real.card_pairCorrelationPairs_mono`).
- Normalized pair-correlation statistics `Real.pairCorrelationCount` (`N⁻¹ · card`), nonnegativity, scale monotonicity (`Real.pairCorrelationCount_mono`), unnormalized window-threshold monotonicity (`Real.mul_pairCorrelationCount_mono`), and invariance under negation, translation, integer shifts, and dilation reflection (`Real.pairCorrelationCount_dilate_neg`).
- Poissonian pair correlation (`Real.HasPoissonianPairCorrelation`), invariance equivalences, and the countable positive rational scale reduction (`Real.hasPoissonianPairCorrelation_iff_rat_pos`).
- The metric Poissonian property (`Real.IsMetricPoissonian`) with respect to Lebesgue measure on `ℝ`, negation invariance, and reduction to Lebesgue a.e. convergence on all compact positive intervals `[a₀, b₀] ⊂ (0, ∞)` (`Real.isMetricPoissonian_of_ae_Icc`).

**Main declarations**

- `Real.pairCorrelationPairs`, `Real.card_pairCorrelationPairs_mono`: ordered pair-correlation index set and threshold cardinality monotonicity.
- `Real.pairCorrelationCount`, `Real.pairCorrelationCount_mono`, `Real.mul_pairCorrelationCount_mono`, `Real.pairCorrelationCount_dilate_neg`: normalized pair-correlation statistic, monotonicity, and dilation symmetry.
- `Real.HasPoissonianPairCorrelation`, `Real.hasPoissonianPairCorrelation_iff_rat_pos`: Poissonian pair correlation and equivalence with convergence at positive rational scales `q ∈ ℚ_{> 0}`.
- `Real.IsMetricPoissonian`, `Real.isMetricPoissonian_of_ae_Icc`: metric Poissonian property on `ℝ` and compact positive-interval exhaustion criterion.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudnick & Zaharescu 1999](https://doi.org/10.4064/aa-89-3-283-293), *A metric result on the pair correlation of fractional parts of sequences*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Aistleitner, Larcher & Lewko 2017](https://doi.org/10.1007/s11856-017-1597-5), *Additive energy and the Hausdorff dimension of the exceptional set in metric pair correlation problems*; [Steinerberger 2019](https://doi.org/10.1016/j.jnt.2019.07.011), *Poissonian pair correlation in higher dimensions*


### Constant and Linear Diophantine Obstructions to Poissonian Pair Correlation

`PaperLib.NumberTheory.Equidistribution.PairCorrelationObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/PairCorrelationObstruction.lean) · 10 public theorems · 0 definitions · 364 lines

This module establishes unconditional negative benchmarks (under standard Lean axioms) for pair correlation modulo one and the metric Poissonian property:

- General obstruction criteria: frequent excess of `Real.pairCorrelationCount` above `2 * s` at a single nonnegative scale refutes `Real.HasPoissonianPairCorrelation`, and Lebesgue-a.e. failure of dilated sequences refutes `Real.IsMetricPoissonian`.
- Constant sequences `n ↦ c` have maximal pair count `N * (N - 1)` for all `s ≥ 0` and therefore fail both `Real.HasPoissonianPairCorrelation` and `Real.IsMetricPoissonian`.
- Every linear Kronecker sequence `n ↦ α * n` (`α ∈ ℝ`) fails `Real.HasPoissonianPairCorrelation` across the exhaustive trichotomy of resonant/rational, badly approximable, and well-approximable non-resonant slopes.
- Consequently, the identity sequence `n ↦ (n : ℝ)` fails `Real.IsMetricPoissonian`.

**Main results**

- `PaperLib.Real.not_hasPoissonianPairCorrelation_of_frequently_le`: frequent excess above `2 * s` at a nonnegative scale refutes `Real.HasPoissonianPairCorrelation`.
- `PaperLib.Real.not_isMetricPoissonian_of_ae_not`: almost-everywhere failure of dilated sequences refutes `Real.IsMetricPoissonian`.
- `PaperLib.Real.pairCorrelationPairs_const`, `PaperLib.Real.card_pairCorrelationPairs_const`, `PaperLib.Real.pairCorrelationCount_const`, `PaperLib.Real.not_hasPoissonianPairCorrelation_const`, `PaperLib.Real.not_isMetricPoissonian_const`: constant sequence pair counts and obstructions.
- `PaperLib.Real.not_hasPoissonianPairCorrelation_mul_natCast`, `PaperLib.Real.not_hasPoissonianPairCorrelation_natCast_mul`, `PaperLib.Real.not_isMetricPoissonian_natCast`: linear Kronecker obstructions to Poissonian pair correlation and the metric Poissonian property.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Larcher & Stockinger 2019](https://doi.org/10.1016/j.disc.2019.111656), *Some negative results related to Poissonian pair correlation problems*; [Hinrichs, Kaltenböck, Larcher et al. 2019](https://doi.org/10.1007/s00605-019-01267-9), *On a multi-dimensional Poissonian pair correlation concept and uniform distribution*


### Van der Corput Differencing and the Weyl--Lawton Polynomial Theorem

`PaperLib.NumberTheory.Equidistribution.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Polynomial.lean) · 23 public theorems · 2 definitions · 883 lines

This module establishes the Kronecker--Weyl--Lawton criterion for affine sequences, van der Corput's shifted correlation inequalities and difference theorem, and the Weyl--Lawton polynomial equidistribution and well-distribution theorem modulo one (`n ↦ P(n)` and `n ↦ ∑ l ∈ range (d + 1), α l * n ^ l`).

**Main declarations**

- `Real.iSup_norm_stdExp_avg_nat_mul_add_le`: shift-uniform geometric-sum bound for affine exponential averages with irrational slope.
- `Real.tfae_nat_mul_add_modOne`, `Real.isWellDistributedModOne_nat_mul_add_iff`, `Real.isEquidistributedModOne_nat_mul_add_iff`: Kronecker--Weyl--Lawton affine criteria.
- `Real.exists_isWellDistributedModOne`, `Real.exists_isEquidistributedModOne`: positive non-vacuity witnesses via $n \mapsto n\sqrt{2}$.
- `Real.sq_norm_avg_shift_le_re_sum`, `Real.sq_norm_avg_shift_le_vanDerCorput`: van der Corput's shifted quantitative correlation inequalities.
- `Real.isEquidistributedModOne_of_sub_shift`, `Real.isWellDistributedModOne_of_sub_shift`: van der Corput's difference theorem for equidistribution and well-distribution modulo one.
- `Real.tfae_polynomial_eval_modOne`, `Real.isWellDistributedModOne_polynomial_eval_iff`, `Real.isEquidistributedModOne_polynomial_eval_iff`, `Real.exists_pos_irrational_coeff_iff_mem_Icc_natDegree`: Weyl--Lawton polynomial theorem.
- `Real.isWellDistributedModOne_sum_pow_iff`, `Real.isEquidistributedModOne_sum_pow_iff`, `Real.tfae_sum_pow_modOne`: explicit coefficient-sum formulations.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*


### Vinogradov's Prime Equidistribution Theorem

`PaperLib.NumberTheory.Equidistribution.Prime.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Prime/Basic.lean) · 13 public theorems · 0 definitions · 526 lines

This module completes the proof of I. M. Vinogradov's prime equidistribution theorem: for a real number $\alpha \in \mathbb{R}$, the linear prime-multiple sequence $n \mapsto \alpha p_n$ (both $1$-indexed via `Nat.nthPrimeOne` and $0$-indexed via `Nat.nth Nat.Prime`) is equidistributed modulo $1$ if and only if $\alpha$ is irrational.

**Main declarations**

- `PaperLib.CircleMethod.tendsto_sum_primesLE_log_stdExp_div`, `PaperLib.CircleMethod.tendsto_log_div_mul_sum_primesLE_stdExp`, `PaperLib.CircleMethod.tendsto_avg_nthPrimeOne_stdExp`: prime-power stripping, logarithmic de-weighting, and Prime Number Theorem transfer to $k^{-1} \sum_{i = 1}^{k} e(\theta p_i) \to 0$.
- `PaperLib.Real.isEquidistributedModOne_mul_nthPrimeOne_iff`, `PaperLib.Real.isEquidistributedModOne_nthPrimeOne_mul_iff`, `PaperLib.Real.isEquidistributedModOne_mul_nth_prime_iff`, `PaperLib.Real.isEquidistributedModOne_nth_prime_mul_iff`, `PaperLib.Real.tfae_isEquidistributedModOne_mul_nthPrimeOne`: Vinogradov's characterization of equidistribution modulo $1$ of $(\alpha p_n)$ and $(\alpha q_n)$.
- `PaperLib.Real.isEquidistributedModOne_sqrt_two_mul_nthPrimeOne`, `PaperLib.Real.not_isEquidistributedModOne_ratCast_mul_nthPrimeOne`, `PaperLib.Real.not_isEquidistributedModOne_ratCast_mul_nth_prime`, `PaperLib.Real.not_isWellDistributedModOne_ratCast_mul_nthPrimeOne`, `PaperLib.Real.not_isWellDistributedModOne_ratCast_mul_nth_prime`: concrete quadratic witness and rational obstructions.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Equidistribution.Prime.Basic (Vinogradov's Prime Equidistribution Theorem). (13 declarations; Harman 1981; Kumchev 2006; Montgomery & Vaughan 2006)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Harman 1981](https://doi.org/10.1112/s0025579300010305), *Trigonometric sums over primes I*; [Kumchev 2006](https://doi.org/10.1307/mmj/1156345592), *On Weyl sums over primes and almost primes*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Major-Arc Ramanujan Sums and Cancellation of Irrational Prime Exponential Sums

`PaperLib.NumberTheory.Equidistribution.Prime.ExponentialSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/Prime/ExponentialSum.lean) · 6 public theorems · 0 definitions · 991 lines

This module proves the arithmetic and circle-method exponential-sum estimates underlying I. M. Vinogradov's prime equidistribution theorem:

- Elementary quadratic lower bound $q \le 2\,\varphi(q)^2$ on Euler's totient function and the divergence $\varphi(q) \to \infty$ as $q \to \infty$.
- Closed-form Möbius evaluation $\sum_{0 \le r < q,\, \gcd(r, q) = 1} e(r a / q) = \mu(q)$ for coprime Ramanujan sums ($\gcd(a, q) = 1$) and the resulting unit-modulus bound.
- Siegel–Walfisz major-arc bound for the linear prime exponential sum $S(N; a / q + \delta) = \sum_{n \le N} \Lambda(n)\,e(n(a / q + \delta))$ via discrete Abel summation over coprime residue progressions.
- Unconditional cancellation $N^{-1} S(N; \theta) \to 0$ as $N \to \infty$ for every irrational $\theta \in \mathbb{R}$, combining the Siegel–Walfisz major-arc bound with R. C. Vaughan's minor-arc estimate `CircleMethod.norm_primeExpSum_le_of_mem_minorArcs`.

**Main declarations**

- `PaperLib.Nat.le_two_mul_totient_sq`, `PaperLib.Nat.tendsto_totient_atTop`: quadratic lower bound $q \le 2\,\varphi(q)^2$ and divergence $\varphi(q) \to \infty$.
- `PaperLib.CircleMethod.sum_coprime_stdExp_eq_moebius`, `PaperLib.CircleMethod.norm_sum_coprime_stdExp_le_one`: Ramanujan's sum identity $\sum_{\gcd(r, q) = 1} e(r a / q) = \mu(q)$ and norm bound $\le 1$.
- `PaperLib.CircleMethod.exists_primeExpSum_majorArc_bound`: Siegel–Walfisz major-arc bound for `CircleMethod.primeExpSum` near reduced fractions $a / q$ with $q \le (\log N)^A$.
- `PaperLib.CircleMethod.tendsto_primeExpSum_div_of_irrational`: cancellation $N^{-1} \sum_{n \le N} \Lambda(n)\,e(n\theta) \to 0$ for irrational $\theta \in \mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Equidistribution.Prime.ExponentialSum (Major-Arc Ramanujan Sums and Cancellation of Irrational Prime Exponential Sums). (6 declarations; Apostol 1972; Harman 1981; Apostol 1976)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1972](https://doi.org/10.2140/pjm.1972.41.281), *Arithmetical properties of generalized Ramanujan sums*; [Harman 1981](https://doi.org/10.1112/s0025579300010305), *Trigonometric sums over primes I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Uniform Quadratic Weyl Exponential Sums

`PaperLib.NumberTheory.Equidistribution.QuadraticWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/QuadraticWeyl.lean) · 27 public theorems · 0 definitions · 646 lines

This module establishes quantitative van der Corput bounds and exact irrationality criteria for quadratic Weyl exponential sums $$S_m(a, b, c) = \sum_{j=1}^{m} e(a j^2 + b j + c)$$ uniformly across all real linear and constant coefficients $(b, c) \in \mathbb{R}^2$:

- Pointwise bounds and `BddAbove` supremum guards over $(b, c) \in \mathbb{R}^2$ for unnormalized and normalized quadratic Weyl sums.
- Quantitative coefficient-uniform van der Corput correlation bounds for irrational leading coefficient $a \in \mathbb{R} \setminus \mathbb{Q}$, together with uniform $o(m)$ decay and explicit $\varepsilon m$ polynomial-evaluation bounds.
- Discrete character-orthogonality Parseval identity at rational leading coefficients $a = u / v$, proving the full converse (`Irrational a` if and only if uniform $o(m)$ decay holds), alongside positive ($a = \sqrt{2}$) and linear-shift sharpness ($a = 1 / 2$) witnesses.

**Main results**

- `Real.norm_sum_stdExp_quadratic_le`, `Real.bddAbove_range_norm_sum_stdExp_quadratic`, `Real.bddAbove_range_norm_avg_stdExp_quadratic`, `Real.iSup_norm_sum_stdExp_quadratic_eq_mul_iSup_avg`: trivial norm bounds, `BddAbove` guards, and scaling identity over $(b, c) \in \mathbb{R}^2$.
- `Real.sq_norm_avg_stdExp_quadratic_le`, `Real.sq_iSup_norm_avg_stdExp_quadratic_le`: quantitative $(b, c)$-uniform van der Corput bounds for irrational $a$.
- `Real.tendsto_iSup_norm_avg_stdExp_quadratic`, `Real.isLittleO_iSup_norm_sum_stdExp_quadratic`, `Real.exists_forall_norm_sum_stdExp_quadratic_le`, `Real.exists_forall_norm_sum_stdExp_quadratic_eval_le`: uniform $o(m)$ decay and explicit $\varepsilon m$ bounds.
- `Real.sum_range_sq_norm_sum_stdExp_rat_quadratic`, `Real.exists_mem_range_sqrt_le_norm_sum_stdExp_rat_quadratic`, `Real.tendsto_iSup_norm_avg_stdExp_quadratic_iff`, `Real.isLittleO_iSup_norm_sum_stdExp_quadratic_iff`: rational Parseval obstruction and exact irrationality characterizations.
- `Real.isLittleO_iSup_norm_sum_stdExp_quadratic_sqrt_two`, `Real.norm_sum_stdExp_half_mul_sq_le_one`, `Real.isLittleO_norm_sum_stdExp_half_mul_sq`, `Real.sum_stdExp_half_mul_sq_add_half_mul_eq`, `Real.norm_sum_stdExp_half_mul_sq_add_half_mul_eq`: concrete positive and sharpness witnesses.

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


### Riemann-Integrable Cesàro Convergence Modulo One

`PaperLib.NumberTheory.Equidistribution.RiemannIntegrable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/RiemannIntegrable.lean) · 51 public theorems · 4 definitions · 1,066 lines

This module extends equidistribution modulo one from continuous and $1$-periodic observables to general real and complex Riemann-integrable observables on $[0, 1]$, proved unconditionally under standard Lean axioms:

1. **Algebraic, point-spike, and complex Riemann integrability (`MeasureTheory`)**: product closure `MeasureTheory.IsRiemannIntegrableOn.mul` via Lipschitz clamped squaring, point-spike Riemann integrability (`MeasureTheory.isRiemannIntegrableOn_single`) with vanishing interval integral (`MeasureTheory.intervalIntegral_single_eq_zero`), and complex Riemann integrability `MeasureTheory.IsRiemannIntegrableOnComplex` with algebraic, continuous, and Lebesgue-integral compatibility.
2. **Darboux box-step sandwich and Riemann-integrable Cesàro convergence (`Real`)**: half-open $(a, b]$ equidistribution (`Real.IsEquidistributedModOne.tendsto_card_fract_Ioc`), explicit Darboux partition step-function bracketing on `TauCeti.BoxIntegral.intervalBox 0 1 zero_lt_one`, Cesàro convergence for real and complex Riemann-integrable observables along equidistributed sequences (and $1$-periodic variants), irrational rotation specializations $n\alpha$, and if-and-only-if characterizations of equidistribution modulo one.
3. **Positive witness and sharpness counterexample**: explicit Cesàro limit $1/2$ for `Set.indicator (Set.Ico 0 (1 / 2)) 1` along $n\sqrt{2}$, and a bounded, Lebesgue-integrable almost-everywhere-zero counterexample (`Real.sqrtTwoFractOrbitIndicator`) whose Cesàro means along $n\sqrt{2}$ equal $1 \neq 0$, establishing non-Riemann-integrability and sharpness.

**Main definitions**

- `MeasureTheory.IsRiemannIntegrableOnComplex`: complex Riemann integrability on `[a, b]` via real and imaginary parts.
- `Real.sqrtTwoFractOrbit`, `Real.sqrtTwoFractOrbitIndicator`: fractional-part orbit of $n\sqrt{2}$ ($n \ge 1$) and its indicator function.

**Main results**

- `MeasureTheory.IsRiemannIntegrableOn.mul`, `MeasureTheory.IsRiemannIntegrableOn.pow`: product and power closure of one-dimensional Riemann integrability on finite intervals.
- `MeasureTheory.isRiemannIntegrableOn_single`, `MeasureTheory.intervalIntegral_single_eq_zero`: Riemann integrability and vanishing integral of single-point spikes.
- `MeasureTheory.IsRiemannIntegrableOnComplex.add`, `MeasureTheory.IsRiemannIntegrableOnComplex.sub`, `MeasureTheory.IsRiemannIntegrableOnComplex.smul`, `MeasureTheory.IsRiemannIntegrableOnComplex.mul`, `MeasureTheory.isRiemannIntegrableOnComplex_ofReal`, `MeasureTheory.isRiemannIntegrableOnComplex_of_continuousOn`, `MeasureTheory.IsRiemannIntegrableOnComplex.intervalIntegrable`, `MeasureTheory.IsRiemannIntegrableOnComplex.integral_re`, `MeasureTheory.IsRiemannIntegrableOnComplex.integral_im`: complex Riemann integrability API.
- `Real.IsEquidistributedModOne.tendsto_card_fract_Ioc`: equidistribution frequency on $(a, b]$.
- `Real.tendsto_cesaro_of_isEquidistributedModOne_of_isRiemannIntegrableOn`, `Real.tendsto_cesaro_of_isEquidistributedModOne_of_isRiemannIntegrableOn_of_periodic`, `Real.tendsto_cesaro_of_isEquidistributedModOne_of_isRiemannIntegrableOn_complex`, `Real.tendsto_cesaro_of_isEquidistributedModOne_of_isRiemannIntegrableOn_complex_of_periodic`: Cesàro convergence for real and complex Riemann-integrable observables.
- `Real.tendsto_cesaro_irrational_mul_of_isRiemannIntegrableOn`, `Real.tendsto_cesaro_irrational_mul_of_isRiemannIntegrableOn_of_periodic`, `Real.tendsto_cesaro_irrational_mul_of_isRiemannIntegrableOn_complex`, `Real.tendsto_cesaro_irrational_mul_of_isRiemannIntegrableOn_complex_of_periodic`: irrational rotation specializations.
- `Real.isEquidistributedModOne_iff_forall_isRiemannIntegrableOn`, `Real.isEquidistributedModOne_iff_forall_isRiemannIntegrableOnComplex`: Riemann-integrable characterizations of equidistribution modulo one.
- `Real.tendsto_cesaro_sqrt_two_indicator_Ico_half`, `Real.not_tendsto_cesaro_sqrtTwoFractOrbitIndicator_integral`, `Real.not_isRiemannIntegrableOn_sqrtTwoFractOrbitIndicator`, `Real.exists_bounded_intervalIntegrable_not_tendsto_cesaro_and_not_isRiemannIntegrableOn`: positive step-function witness and sharpness separation from bounded Lebesgue integrability.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Buck 1946](https://doi.org/10.2307/2371785), *The Measure Theoretic Approach to Density*


### Equidistribution in Compact Groups and the Weyl--Serre Criterion

`PaperLib.NumberTheory.Equidistribution.SatoTate.Equidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/SatoTate/Equidistribution.lean) · 39 public theorems · 8 definitions · 1,308 lines

Haar equidistribution of prime-indexed families of elements and conjugacy classes in a compact topological group `G` over a number field `K`: Weyl's character criterion via Peter--Weyl uniform character approximation, Serre's Tauberian equidistribution criterion via Wiener--Ikehara and Abel summation, Chebotarev equidistribution for finite Galois extensions, and `[Nontrivial]` witnesses.

**Main definitions**

- `PaperLib.IsClassFunction.conjLift`: descent of a class function `G → E` to `ConjClasses G → E`.
- `PaperLib.SatoTate.primeAvg`: normalized average of a function over primes outside a bad set `S`.
- `PaperLib.SatoTate.IsPrimeEquidistributed`, `PaperLib.SatoTate.IsConjEquidistributed`: Haar equidistribution for prime-indexed families in `G` and in `ConjClasses G`.
- `PaperLib.SatoTate.primeLogCoeff`, `PaperLib.SatoTate.primePowerTail`: prime-logarithmic Dirichlet coefficients and higher prime-power tail series.
- `PaperLib.SatoTate.artinClass`: Artin conjugacy class `Frob_𝔭 ∈ ConjClasses Gal(L/K)`.

**Main results**

- `PaperLib.SatoTate.isConjEquidistributed_mk_iff`, `PaperLib.SatoTate.isPrimeEquidistributed_congr_of_isConj`, `PaperLib.SatoTate.isPrimeEquidistributed_iff_of_finite_symmDiff`: basic invariance properties of Haar equidistribution.
- `PaperLib.SatoTate.integral_character_eq_zero_iff_isEmpty_equiv_trivial`, `PaperLib.SatoTate.integral_character_eq_zero_iff_not_forall_eq_one`, `PaperLib.SatoTate.isPrimeEquidistributed_iff_forall_irrep`, `PaperLib.SatoTate.isPrimeEquidistributed_iff_forall_irrepModel`: Weyl's equidistribution criterion.
- `PaperLib.SatoTate.tendsto_primeAvg_zero_of_continuousOn_primeLogLSeries`, `PaperLib.SatoTate.continuousOn_primePowerTail`, `PaperLib.SatoTate.isPrimeEquidistributed_of_forall_irrep_primeLogLSeries_continuousOn`, `PaperLib.SatoTate.isPrimeEquidistributed_of_forall_irrep_logDeriv_continuousOn`: Tauberian bridge and Serre's equidistribution criterion.
- `PaperLib.SatoTate.isConjEquidistributed_artinClass`, `PaperLib.SatoTate.exists_isPrimeEquidistributed_nontrivial`, `PaperLib.SatoTate.not_isPrimeEquidistributed_const_zmodTwo`: Chebotarev equidistribution and domain-authentic nontrivial witnesses.

**Sources**: [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*; [Katz & Sarnak 1999](https://doi.org/10.1090/coll/045), *Random Matrices, Frobenius Eigenvalues, and Monodromy*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Fité, Kedlaya, Rotger & Sutherland 2012](https://doi.org/10.1112/s0010437x12000279), *Sato–Tate distributions and Galois endomorphism modules in genus 2*; [Taylor 2008](https://doi.org/10.1007/s10240-008-0015-2), *Automorphy for some l-adic lifts of automorphic mod l Galois representations II*


### Compact symplectic group `USp(2n)`, Sato–Tate subgroups of `USp(4)`, and index-2 Clifford theory

`PaperLib.NumberTheory.Equidistribution.SatoTate.Groups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/SatoTate/Groups.lean) · 90 public theorems · 37 definitions · 1,476 lines

This module defines the compact symplectic group `USp(2n)` inside `GL (l ⊕ l) ℂ`, constructs the concrete closed subgroups of `USp(4)` arising in potentially `GL₂`-type Sato–Tate groups of abelian surfaces (Types **B**, **C**, and **E**), proves their exact group-theoretic structure, and establishes (under standard Lean axioms) the index-2 Clifford character formulas used to classify their irreducible representations.

**Main definitions**

- `PaperLib.SatoTate.USp`, `PaperLib.SatoTate.ofMatrixUSp`: the compact symplectic group `USp(2n) = Sp(2n, ℂ) ∩ U(2n)`.
- `PaperLib.SatoTate.embedSU2Prod`, `PaperLib.SatoTate.subgroupSU2Prod`, `PaperLib.SatoTate.swapJ`, `PaperLib.SatoTate.subgroupNSU2Prod`: Type **B** subgroups `SU(2) × SU(2)` and `N(SU(2) × SU(2))`.
- `PaperLib.SatoTate.u1Subgroup`, `PaperLib.SatoTate.nu1Subgroup`, `PaperLib.SatoTate.subgroupU1SU2`, `PaperLib.SatoTate.subgroupNU1SU2`, `PaperLib.SatoTate.phiChar`: Type **C** subgroups `U(1) × SU(2)` and `N(U(1)) × SU(2)` and characters of `U(1)`.
- `PaperLib.SatoTate.embedSU2Conj`, `PaperLib.SatoTate.deltaCircleHom`, `PaperLib.SatoTate.deltaMat`, `PaperLib.SatoTate.typeEJ`, `PaperLib.SatoTate.subgroupSU2`, `PaperLib.SatoTate.subgroupEn`, `PaperLib.SatoTate.subgroupSU2C2`, `PaperLib.SatoTate.subgroupJEn`: Type **E** subgroups `SU(2)`, `E_n`, `⟨SU(2), J⟩`, and `J(E_n)`.
- `PaperLib.SatoTate.subgroupSU2C2MulEquiv`, `PaperLib.SatoTate.enQuotientHom`, `PaperLib.SatoTate.jenQuotientHom`: quotient and isomorphism homomorphisms for Type **E** groups.
- `PaperLib.Representation.conjByIndexTwo`, `PaperLib.SatoTate.indexTwoQuadChar`, `PaperLib.SatoTate.indexTwoIndChar`, `PaperLib.SatoTate.swapConjSU2Prod`, `PaperLib.SatoTate.symPowerProd`: index-2 Clifford constructions and swap-conjugation on `Sym^m ⊠ Sym^n`.

**Main results**

- `PaperLib.SatoTate.isClosed_USp`, `PaperLib.SatoTate.isCompact_USp`, `PaperLib.SatoTate.instCompactSpaceUSp`, `PaperLib.SatoTate.neg_one_mem_USp`: closedness and compactness of `USp(2n)`.
- `PaperLib.SatoTate.index_subgroupSU2Prod_subgroupNSU2Prod`, `PaperLib.SatoTate.index_subgroupU1SU2_subgroupNU1SU2`, `PaperLib.SatoTate.ker_enQuotientHom`, `PaperLib.SatoTate.ker_jenQuotientHom`: exact structure of Type **B**, **C**, and **E** groups.
- `PaperLib.Representation.character_conjByIndexTwo`, `PaperLib.SatoTate.isEmpty_equiv_charTwist_indexTwoQuadChar`, `PaperLib.SatoTate.indexTwoIndChar_conj`, `PaperLib.SatoTate.character_add_charTwist_indexTwoQuadChar`, `PaperLib.SatoTate.character_symPowerProd_comp_swapConjSU2Prod`: index-2 Clifford character formulas and swap-conjugation on `Sym^m ⊠ Sym^n`.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Katz & Sarnak 1999](https://doi.org/10.1090/coll/045), *Random Matrices, Frobenius Eigenvalues, and Monodromy*; [Fité, Kedlaya, Rotger & Sutherland 2012](https://doi.org/10.1112/s0010437x12000279), *Sato–Tate distributions and Galois endomorphism modules in genus 2*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Analytic Invertibility, Monomial Brauer Induction, and Product $\mathrm{GL}_2$-Type Varieties

`PaperLib.NumberTheory.Equidistribution.SatoTate.Invertibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/SatoTate/Invertibility.lean) · 66 public theorems · 14 definitions · 884 lines

Under standard Lean axioms, infrastructure for Sato–Tate equidistribution and potential automorphy:

1. **Analytic invertibility** (`PaperLib.SatoTate.IsAnalyticallyInvertibleOn`, `IsAnalyticallyInvertible`): holomorphy on an open neighborhood of `{s | σ ≤ s.re}` with nonvanishing on `{s | σ ≤ s.re}`, algebraic/Brauer closure, horizontal shifts, `logDeriv` holomorphy, meromorphic normal-form cancellation, and bridges to abelian Artin/Hecke `L`-functions.
2. **Monomial Brauer induction** (`exists_monomial_brauer_decomposition`, `exists_monomial_brauer_decomposition_representation`): finite `ℤ`-linear combinations of characters induced from 1-dimensional characters of nilpotent (hence solvable) subgroups.
3. **Local Euler factors & Weyl shifts** (`eulerFactor`, `linearEulerFactor`): `det(1 - q⁻ˢ M)` via `Matrix.charpolyRev` and `LinearMap.projectiveCharpolyRev`, conjugation invariance, block-triangular multiplicativity, and `s ↦ s + ω / 2` Weyl shifts.
4. **Product-of-simple $\mathrm{GL}_2$-type abelian varieties** (`PaperLib.AlgebraicGeometry.AbelianVariety.IsProductGL2Type`, `IsPotentiallyProductGL2Type`): nonempty right-associated finite products of simple $\mathrm{GL}_2$-type factors up to isogeny, isogeny invariance, binary-product closure, elliptic-curve inclusion, and scheme witnesses.

**Main definitions**

- `PaperLib.SatoTate.IsAnalyticallyInvertibleOn`, `PaperLib.SatoTate.IsAnalyticallyInvertible`: analyticity and nonvanishing on a closed right half-plane `{s : ℂ | σ ≤ s.re}` (resp. `σ = 1`).
- `PaperLib.SatoTate.eulerFactor`, `PaperLib.SatoTate.linearEulerFactor`: local Euler polynomial factors `det(1 - q⁻ˢ M)` and `det(1 - q⁻ˢ f)`.
- `PaperLib.AlgebraicGeometry.AbelianVariety.IsProductGL2Type`, `PaperLib.AlgebraicGeometry.AbelianVariety.IsPotentiallyProductGL2Type`: abelian varieties isogenous (resp. potentially isogenous) to nonempty finite products of simple $\mathrm{GL}_2$-type factors.

**Main results**

- `PaperLib.SatoTate`: `IsAnalyticallyInvertibleOn.mul`/`.inv`/`.div`/`.pow`/`.zpow`/ `.comp_add_right`, `isAnalyticallyInvertibleOn_finsetProd`, `isAnalyticallyInvertibleOn_finsetProd_zpow`, `IsAnalyticallyInvertibleOn.exists_isOpen_analyticOnNhd_logDeriv`, `IsAnalyticallyInvertibleOn.and_of_mul_of_meromorphicNFOn`, `isAnalyticallyInvertible_continuedLFunctionOfWeight_galoisCharacterUnitaryWeight`, `isAnalyticallyInvertible_continuedLFunctionOfWeight_rayClassCharacter`, `exists_monomial_brauer_decomposition`, `eulerFactor_smul_rpow_neg_half`, `linearEulerFactor_smul_rpow_neg_half`.
- `PaperLib.AlgebraicGeometry.AbelianVariety`: `IsGL2Type.isProductGL2Type_of_isSimple`, `AreIsogenous.baseChange`, `AreIsogenous.isProductGL2Type`, `IsProductGL2Type.prod`, `isProductGL2Type_toAbelianVariety`, `exists_elliptic_isProductGL2Type_rat`.

**Sources**: [Serre 1968](https://openalex.org/W653148045), *Abelian l-Adic Representations and Elliptic Curves*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Taylor 2008](https://doi.org/10.1007/s10240-008-0015-2), *Automorphy for some l-adic lifts of automorphic mod l Galois representations II*; [Fité, Kedlaya, Rotger & Sutherland 2012](https://doi.org/10.1112/s0010437x12000279), *Sato–Tate distributions and Galois endomorphism modules in genus 2*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*


### Periodized Smooth Pair-Correlation Statistics and Poisson Summation

`PaperLib.NumberTheory.Equidistribution.SmoothPairCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/SmoothPairCorrelation.lean) · 27 public theorems · 1 definitions · 940 lines

Flags: 1 formalization caveat

This module develops periodized smooth pair-correlation statistics `Real.smoothPairCorrelation` for compactly supported test functions `g : ℝ → ℝ`:

- Finite-support summability of periodized dilates (`Real.summable_periodized_dilate`), continuity of `α ↦ smoothPairCorrelation (fun n ↦ α * a n) g N` (`Real.continuous_smoothPairCorrelation_dilate`), `L²`-integrability on compact intervals (`Real.integrableOn_sq_smoothPairCorrelation_dilate_sub`), `ℝ`-linearity (`Real.smoothPairCorrelation_add`, `Real.smoothPairCorrelation_smul`), pointwise monotonicity (`Real.smoothPairCorrelation_mono`), and odd-function vanishing (`Real.smoothPairCorrelation_eq_zero_of_odd`).
- Upper-triangular folding onto `m < n` (`Real.smoothPairCorrelation_eq_two_div_sum_lt_of_even`) and positive lags `p.1 + p.2 ≤ N` (`Real.smoothPairCorrelation_eq_two_div_sum_upper_of_even`) for even test functions.
- Poisson summation in `ℓ ∈ ℤ` (`Real.smoothPairCorrelation_eq_tsum_fourier`, `Real.smoothPairCorrelation_eq_two_div_tsum_fourier_of_even`, `Real.smoothPairCorrelation_eq_sub_add_re_tsum_of_even`) and the explicit uniform `2 * (∫ |iteratedDeriv 4 g|) / (3 * (2 * π)^4) / N^2` frequency truncation bound at `1 ≤ j ≤ N^2` for real-valued even smooth compactly supported test functions (`Real.abs_smoothPairCorrelation_sub_re_trunc_le`, `Real.exists_abs_smoothPairCorrelation_sub_re_trunc_le`).

**Main declarations**

- `Real.smoothPairCorrelation`, `Real.summable_periodized_dilate`, `Real.continuous_smoothPairCorrelation_dilate`, `Real.integrableOn_sq_smoothPairCorrelation_dilate_sub`: periodized smooth pair-correlation statistic, finite-support summability, dilation continuity, and compact-interval integrability.
- `Real.smoothPairCorrelation_add`, `Real.smoothPairCorrelation_sub`, `Real.smoothPairCorrelation_neg`, `Real.smoothPairCorrelation_smul`, `Real.smoothPairCorrelation_mono`, `Real.smoothPairCorrelation_finset_sum`: `ℝ`-linearity and pointwise order-preservation on compactly supported test functions.
- `Real.smoothPairCorrelation_eq_zero_of_odd`, `Real.smoothPairCorrelation_eq_two_div_sum_lt_of_even`, `Real.smoothPairCorrelation_eq_two_div_sum_upper_of_even`: odd vanishing and even upper-triangular folding.
- `Real.summable_norm_smoothPairCorrelation_fourier`, `Real.smoothPairCorrelation_eq_tsum_fourier`, `Real.smoothPairCorrelation_eq_two_div_tsum_fourier_of_even`, `Real.smoothPairCorrelation_eq_sub_add_re_tsum_of_even`, `Real.abs_smoothPairCorrelation_sub_re_trunc_le`, `Real.exists_abs_smoothPairCorrelation_sub_re_trunc_le`: Poisson summation and explicit uniform `O_g(N⁻²)` frequency truncation at `1 ≤ j ≤ N²` for all `N ≥ 1`.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudnick & Zaharescu 1999](https://doi.org/10.4064/aa-89-3-283-293), *A metric result on the pair correlation of fractional parts of sequences*; [Aistleitner, Larcher & Lewko 2017](https://doi.org/10.1007/s11856-017-1597-5), *Additive energy and the Hausdorff dimension of the exceptional set in metric pair correlation problems*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*


### Bilu's Equidistribution Theorem for Small Points on Algebraic Tori

`PaperLib.NumberTheory.Equidistribution.TorusBilu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/TorusBilu.lean) · 16 public theorems · 2 definitions · 1,497 lines

This module proves Bilu's qualitative equidistribution theorem for strict sequences of small algebraic points on multiplicative tori $(\mathbb{C}^\times)^\iota$ (Y. Bilu, *Duke Math. J.* **89** (1997), no. 3, 465–476, Theorem 2.1) under standard Lean axioms, together with unconditional special cases, sharpness counterexamples, and measure-theoretic, polyannulus, and low-dimensional corollaries:

- **One-dimensional Haar & torsion-height bridges**: `torusLogHeight_eq_zero_of_pow_eq_one`, `torusAverage_fin_one`, and `torusAverage_fin_one_eq_intervalIntegral`.
- **Direct low-dimensional base cases**:
1. `bilu_equidistribution_of_isEmpty`: equidistribution on zero-dimensional tori (`[IsEmpty ι]`);
2. `isStrictTorusSeq_prime_rootsOfUnity`, `torusLogHeight_prime_rootsOfUnity`, and `bilu_equidistribution_prime_rootsOfUnity`: equidistribution of primitive prime roots of unity $\exp(2\pi i / p_n)$ ($p_n \to \infty$) proved directly via cyclotomic irreducibility over $\mathbb{Q}$ and uniform-continuity Riemann-sum convergence on $[0, 1]$.
- **Hypothesis-sharpness counterexamples**:
1. `exists_strict_nonSmallHeight_not_equidistributed`: a strict sequence in $\mathbb{C}^\times$ failing `torusLogHeight → 0` whose Galois orbit averages fail to converge to `torusAverage` on a compactly supported continuous observable;
2. `exists_smallHeight_nonStrict_not_equidistributed`: a sequence in $(\mathbb{C}^\times)^2$ of height $0$ and orbit cardinality tending to $\infty$ failing `IsStrictTorusSeq` whose Galois orbit averages fail to converge to `torusAverage` on a compactly supported continuous observable.
- **Bilu's equidistribution theorem and corollaries (all under standard Lean axioms)**: `bilu_equidistribution` (proved via Laurent-monomial height bounds, Northcott–Kronecker degree divergence, Galois-orbit pushforward, radial concentration, Stone–Weierstrass on the compact unit torus, and the quantitative one-dimensional trigonometric-polynomial discrepancy bound), the probability-measure integral form `bilu_equidistribution_measure`, the Tietze–cutoff polyannulus extension `bilu_equidistribution_of_eventually_annulus` for observables continuous on a closed polyannulus $\{z \mid \forall i,\, r \le \|z_i\| \le R\}$, one-dimensional equidistribution `bilu_equidistribution_one_dim` (and its annulus variant `bilu_equidistribution_one_dim_of_eventually_annulus`), and two-dimensional power-pair equidistribution `bilu_equidistribution_pair_pow` (and its annulus variant `bilu_equidistribution_pair_pow_of_eventually_annulus`).

**Main declarations**

- `TorusEquidistribution.bilu_equidistribution_of_isEmpty`, `TorusEquidistribution.bilu_equidistribution_prime_rootsOfUnity`: direct zero-dimensional and prime-root-of-unity base cases.
- `TorusEquidistribution.exists_strict_nonSmallHeight_not_equidistributed`, `TorusEquidistribution.exists_smallHeight_nonStrict_not_equidistributed`: hypothesis-sharpness counterexamples.
- `TorusEquidistribution.bilu_equidistribution`: Bilu's qualitative equidistribution theorem on $(\mathbb{C}^\times)^\iota$, proved unconditionally under standard Lean axioms.
- `TorusEquidistribution.bilu_equidistribution_measure`, `TorusEquidistribution.bilu_equidistribution_of_eventually_annulus`, `TorusEquidistribution.bilu_equidistribution_one_dim`, `TorusEquidistribution.bilu_equidistribution_pair_pow`: measure, polyannulus, one-dimensional, and two-dimensional power-pair corollaries.

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Bilu 1997](https://doi.org/10.1215/s0012-7094-97-08921-3), *Limit distribution of small points on algebraic tori*; [Corvaja & Zannier 2004](https://doi.org/10.1007/bf02392563), *On the rational approximations to the powers of an algebraic number: Solution of two problems of Mahler and Mendès France*


### Galois Orbits on Algebraic Tori, Strict Sequences, and Logarithmic-Polar Regularity

`PaperLib.NumberTheory.Equidistribution.TorusOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/TorusOrbit.lean) · 101 public theorems · 15 definitions · 1,436 lines

Flags: 3 formalization caveats

This module develops the foundational carrier and regularity infrastructure for qualitative and quantitative equidistribution of Galois orbits of algebraic points in $(\mathbb{C}^\times)^\iota$ toward the Haar probability measure on the compact unit torus $(S^1)^\iota$, proved under standard Lean axioms:

- **Galois orbits and averages for algebraic tuples**: predicates `IsAlgebraicTuple` and `IsAlgebraicTorusPoint`, the finite Galois orbit `galoisOrbit ξ` in $\mathbb{C}^\iota$ formed by all complex embeddings of $\mathbb{Q}(\xi)$, injectivity of coordinate evaluation on embeddings, the degree identity `card_galoisOrbit_eq_finrank`, embedding-sum formulas, one-dimensional bridges to `((minpoly ℚ α).aroots ℂ).toFinset`, two-dimensional power-pair bridges for `(α, α^m)`, the orbit average `galoisOrbitAverage`, the torus embedding `torusEmbed` and Haar average `torusAverage`, probability measures `galoisOrbitMeasure` and `torusHaarMeasure` with integral bridge theorems, and the universe-polymorphic affine logarithmic Weil height `torusLogHeight`.
- **Strict torus sequences**: the multiplicative independence condition `IsStrictTorusSeq` ruling out infinite intersection with proper torsion cosets, subsequence permanence under strictly monotone reindexing, automatic strictness in dimension one when the degree tends to infinity, and two-dimensional strictness for non-torsion power pairs `(α_n, α_n^{d_n})` as $d_n \to \infty$.
- **Logarithmic-polar metric and angular Fourier $\ell^1$ regularity**: the metric `logPolarDist` in $(\log |z|, \arg z / (2\pi) \bmod 1)$ coordinates, its exponential polar formula and chordal comparison on $S^1$, the Lipschitz predicate `IsLogPolarLipschitzWith`, the unit-circle angular profile `circleAngularProfile` and periodic angular derivative lift `angularDerivOnCircle`, and absolute summability `summable_norm_fourierCoeff_angularDerivOnCircle` of the Fourier coefficients of `angularDerivOnCircle F` when `circleAngularProfile F` is $C^2$.

**Main declarations**

- `TorusEquidistribution.IsAlgebraicTuple`, `TorusEquidistribution.IsAlgebraicTorusPoint`: coordinatewise algebraicity and nonzero algebraic torus predicates on $\iota \to \mathbb{C}$.
- `TorusEquidistribution.galoisOrbit`, `TorusEquidistribution.galoisOrbitAverage`: Galois orbit finite set and normalized orbit average of a finite complex tuple.
- `TorusEquidistribution.card_galoisOrbit_eq_finrank`, `TorusEquidistribution.galoisOrbit_fin_one`, `TorusEquidistribution.galoisOrbit_pair_pow`: cardinality and explicit root-set descriptions in dimensions $1$ and $2$.
- `TorusEquidistribution.torusEmbed`, `TorusEquidistribution.torusAverage`, `TorusEquidistribution.galoisOrbitMeasure`, `TorusEquidistribution.torusHaarMeasure`: unit-torus parametrization, Haar average, and probability measures on $\iota \to \mathbb{C}$.
- `TorusEquidistribution.torusLogHeight`, `TorusEquidistribution.torusLogHeight_fin_eq_absoluteLogHeightAff`, `TorusEquidistribution.torusLogHeight_fin_one`: affine logarithmic Weil height on $\iota \to \mathbb{C}$ and compatibility with `TauCeti.absoluteLogHeightAff` and `NumberField.absLogHeight₁`.
- `TorusEquidistribution.IsStrictTorusSeq`, `TorusEquidistribution.isStrictTorusSeq_fin_one_of_tendsto_natDegree`, `TorusEquidistribution.isStrictTorusSeq_pair_pow`: strict algebraic torus sequences and one- and two-dimensional criteria.
- `TorusEquidistribution.logPolarDist`, `TorusEquidistribution.norm_div_norm_sub_le_two_pi_mul_logPolarDist`, `TorusEquidistribution.IsLogPolarLipschitzWith`: logarithmic-polar distance, unit-circle chordal estimate, and logarithmic-polar Lipschitz regularity.
- `TorusEquidistribution.circleAngularProfile`, `TorusEquidistribution.angularDerivOnCircle`, `TorusEquidistribution.angularDerivFourierL1`, `TorusEquidistribution.summable_norm_fourierCoeff_angularDerivOnCircle`: angular profile, circle derivative lift, and Fourier $\ell^1$ regularity under $C^2$ smoothness.

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Bilu 1997](https://doi.org/10.1215/s0012-7094-97-08921-3), *Limit distribution of small points on algebraic tori*; [Corvaja & Zannier 2004](https://doi.org/10.1007/bf02392563), *On the rational approximations to the powers of an algebraic number: Solution of two problems of Mahler and Mendès France*


### Quantitative One-Dimensional Equidistribution and Shifted Circle Logarithms

`PaperLib.NumberTheory.Equidistribution.TorusQuantitative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/TorusQuantitative.lean) · 19 public theorems · 2 definitions · 1,100 lines

Flags: 1 formalization caveat

This module develops quantitative Galois-orbit equidistribution on $\mathbb{C}^\times$ (following C. D'Andrea, M. Narváez-Clauss, and M. Sombra, *Algebra & Number Theory* **11** (2017), no. 7, 1627–1654) together with the harmonic-analytic regularity and Jensen integral identities of the ray-invariant shifted circle logarithm kernel, unconditional special cases, and a large-height sharpness counterexample, all proved under standard Lean axioms:

- **Ray-invariant shifted circle logarithm kernel (`shiftedCircleLog`)**: for $c \in \mathbb{C}$ with $1 < \|c\|$, we establish logarithmic-polar Lipschitz regularity with constant $2\pi / (\|c\| - 1)$, $C^2$ smoothness of `circleAngularProfile (shiftedCircleLog c)`, Jensen's circle-integral evaluation $\int_{\mathbb{R}/\mathbb{Z}} \log \|c + e^{2\pi i \theta}\| \, d\theta = \log \|c\|$, the exact angular-derivative Fourier $\ell^1$ evaluation `angularDerivFourierL1 (shiftedCircleLog c) = 2 * π / (|c| - 1)` for real shifts $|c| > 1$, and the annular radial perturbation bound `abs_log_norm_add_sub_shiftedCircleLog_le` for $|c| \ge 2$ and $2/3 < \|z\| < 3/2$.
- **Unconditional base cases and sharpness witness**: exact evaluations `circleAngularProfile_log_norm` and `angularDerivFourierL1_log_norm` for the radial observable $z \mapsto \log \|z\|$, unconditional verification of the quantitative bound on nonzero rationals of height at most $1$ (`quantitative_bound_rat_log_norm`, instantiated at $2$ in `quantitative_bound_two_log_norm`), together with `exists_large_height_violating_quantitative_bound` showing that dropping `absLogHeight₁ ξ ≤ 1` invalidates the bound at $\xi = 2^{100}$.
- **Quantitative equidistribution theorem and corollaries**: unconditional proof of `dandrea_narvaez_sombra_one_dim`, its integer-polynomial Mahler-measure formulation `dandrea_narvaez_sombra_int_poly`, and its explicit specializations `dandrea_narvaez_sombra_shiftedCircleLog_one_dim` and `dandrea_narvaez_sombra_shiftedCircleLog_int_poly` with prefactor $36\pi / (|c| - 1)$.

**Main declarations**

- `TorusEquidistribution.shiftedCircleLog`, `TorusEquidistribution.isLogPolarLipschitzWith_shiftedCircleLog`, `TorusEquidistribution.contDiff_circleAngularProfile_shiftedCircleLog`, `TorusEquidistribution.integral_shiftedCircleLog_eq_log_norm`, `TorusEquidistribution.angularDerivFourierL1_shiftedCircleLog_ofReal`, `TorusEquidistribution.abs_log_norm_add_sub_shiftedCircleLog_le`: regularity, Jensen average, exact Fourier $\ell^1$ norm, and radial perturbation estimate for `shiftedCircleLog`.
- `TorusEquidistribution.quantitative_bound_rat_log_norm`, `TorusEquidistribution.quantitative_bound_two_log_norm`, `TorusEquidistribution.exists_large_height_violating_quantitative_bound`: unconditional base cases and sharpness counterexample under standard Lean axioms.
- `TorusEquidistribution.dandrea_narvaez_sombra_one_dim`: quantitative 1D Galois-orbit equidistribution theorem.
- `TorusEquidistribution.dandrea_narvaez_sombra_int_poly`, `TorusEquidistribution.dandrea_narvaez_sombra_shiftedCircleLog_one_dim`, `TorusEquidistribution.dandrea_narvaez_sombra_shiftedCircleLog_int_poly`: Mahler-measure and shifted-circle-logarithm corollaries.

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Lang 1995](https://doi.org/10.1007/978-1-4612-4220-8), *Introduction to Diophantine Approximations*; [D'Andrea, Narváez-Clauss & Sombra 2017](https://doi.org/10.2140/ant.2017.11.1627), *Quantitative equidistribution of Galois orbits of small points in the N-dimensional torus*; [Bilu 1997](https://doi.org/10.1215/s0012-7094-97-08921-3), *Limit distribution of small points on algebraic tori*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*


### Weyl's Criterion and Petersen's Uniform Criterion for Distribution Modulo One

`PaperLib.NumberTheory.Equidistribution.WeylCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Equidistribution/WeylCriterion.lean) · 32 public theorems · 8 definitions · 914 lines

This module establishes harmonic and functional characterizations of equidistribution and well-distribution modulo one for sequences $s : \mathbb{N} \to \mathbb{R}$, together with symmetry permanence and residue-class synthesis modulo $M \ge 1$:

- Shifted exponential-sum bounds and `BddAbove` supremum guards for normalized Weyl sums.
- Petersen's uniform criterion and continuous/periodic observable characterizations of well-distribution modulo one.
- Classical Weyl's criterion and continuous/periodic observable characterizations of equidistribution modulo one, derived from a unified shift-family engine.
- Symmetry permanence under translation, negation, and nonzero integer scaling, together with residue-class synthesis across arithmetic progressions $k \mapsto s(Mk + r)$.

**Main declarations**

- `Real.bddAbove_range_norm_stdExp_avg`, `Real.norm_stdExp_avg_le_iSup`, `Real.iSup_norm_stdExp_avg_le_one`: boundedness and supremum guards for shifted exponential sums.
- `Real.isWellDistributedModOne_iff_tendsto_iSup_stdExp`, `Real.isWellDistributedModOne_iff_forall_continuousMap`, `Real.isWellDistributedModOne_iff_forall_periodic`: Petersen's uniform criteria.
- `Real.isEquidistributedModOne_iff_tendsto_stdExp`, `Real.isEquidistributedModOne_iff_forall_continuousMap`, `Real.isEquidistributedModOne_iff_forall_periodic`: Weyl's equidistribution criteria.
- `Real.isWellDistributedModOne_of_arithProg`, `Real.isEquidistributedModOne_of_arithProg`: synthesis across arithmetic progressions $k \mapsto s(Mk + r)$.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Kamae & Mendès France 1978](https://doi.org/10.1007/bf02761498), *Van der Corput's difference theorem*


