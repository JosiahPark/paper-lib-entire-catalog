# Unitary Shimura — WeilConvergenceRange – ZeroLocusLattice

Area `PaperLib.NumberTheory.UnitaryShimura` of DeepMind's PaperLib: 81 modules, 5,082 public theorems, 1,159 definitions. This file is part 2 of 2 (7 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WeilConvergenceRange/AnisotropicQuotient` | 70 | Anisotropic Hermitian Spaces, Compact Unitary Quotients, and All-Degree Theta Convergence |
| `WeilConvergenceRange/BoundaryDivergence` | 32 | Sharpness of Weil's Convergence Range and Cusp Divergence at the Boundary |
| `WeilConvergenceRange/LatticeThetaBound` | 63 | Lattice Gaussian-Theta Sums, Tail Decay, and Isotropic Witt-Torus Growth |
| `WeilConvergenceRange/SchwartzMajorant` | 61 | Factorizable Schwartz–Bruhat Majorants, Compact-Orbit Envelopes, and Weil Dilation Covariance |
| `WeilConvergenceRange/SiegelConeMeasure` | 51 | Root Multiplicities, Iwasawa Modular Characters, and Lebesgue Integrability on Siegel Weyl Cones |
| `WhittakerValue` | 19 | Archimedean Whittaker Special Values and Asymptotics |
| `ZeroLocusLattice` | 9 | Split-Prime Zero-Type Lattice Correspondence and Concrete Witnesses over $\mathbb{Q}(\sqrt{-3})$ |

### Anisotropic Hermitian Spaces, Compact Unitary Quotients, and All-Degree Theta Convergence

`PaperLib.NumberTheory.UnitaryShimura.WeilConvergenceRange.AnisotropicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/WeilConvergenceRange/AnisotropicQuotient.lean) · 70 public theorems · 20 definitions · 1,422 lines

Algebraic characterization of anisotropic $(K, \sigma)$-Hermitian spaces (Witt index $r = 0$), positive-definite archimedean norm coercivity and compactness of the unitary group $U(m)$, rapid all-degree convergence of shifted Jacobi--Hermitian lattice theta series, Bochner integrability and Fubini--Tonelli lattice-integral interchange over finite-measure unitary quotients, concrete definite theta-lift witnesses strictly beyond Weil's split range ($m = 1, n = 3$ and $m = 2, n = 4$), and the split hyperbolic sharpness counterexample ($r = 1$).

**Main declarations**

- `IsAnisotropicHermitian`, `isAnisotropicHermitian_iff_quadForm_anisotropic`, `isAnisotropicHermitian_scale_iff`, `IsAnisotropicHermitian.restrict`, `IsAnisotropicHermitian.homHermitianSpace`: anisotropic Hermitian spaces and invariance laws.
- `rankOneHermitianSpace`, `orthoSumHermitianSpace`, `isAnisotropicHermitian_rankOne`, `not_isSquare_neg_nat_rat`, `diagImagQuadHermitianSpace`, `isAnisotropicHermitian_diagImagQuad`: rank-one twisted norm spaces, orthogonal sums, and definite imaginary quadratic models.
- `unitaryMatrixSet`, `isCompact_unitaryMatrixSet`, `compactSpace_unitaryGroup`, `weightedGaussianSchwartz`, `gaussianHermitianSchwartz`, `jacobiHermitianTheta`, `summable_jacobiHermitianTheta`, `continuousOn_jacobiHermitianTheta`: compactness of $U(m)$, unitary invariance of the Gaussian Schwartz function, and all-degree lattice theta convergence.
- `anisotropicThetaLift`, `integrable_theta_of_uniform_bound`, `integrable_lattice_mode_of_bound`, `anisotropicThetaLift_tsum_eq`, `unitaryHaarProb`, `isProbabilityMeasure_unitaryHaarProb`, `compactUnitaryThetaLift`, `compactUnitaryThetaLift_tsum_eq`, `u1_deg3_thetaLift_converges`, `u2_deg4_thetaLift_converges`: finite-measure Bochner theta lift, Fubini--Tonelli interchange, and $(1, 3), (2, 4)$ witnesses.
- `definiteComplexHermitian`, `splitHyperbolicHermitian`, `offDiagHyperbolicHermitian`, `isCompact_definiteComplexLevelSet`, `not_isAnisotropicHermitian_splitHyperbolic`, `not_isCompact_splitHyperbolicNullCone`, `not_summable_splitHyperbolicGaussian`: compactness of definite level sets versus the split hyperbolic counterexample.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Weil 1965](https://doi.org/10.1007/bf02391774), *Sur la formule de Siegel dans la théorie des groupes classiques*; [Shimura 1964](https://doi.org/10.2307/1970551), *Arithmetic of Unitary Groups*; [Kudla & Rallis 1988](https://doi.org/10.1515/crll.1988.391.65), *On the Weil-Siegel formula II*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*


### Sharpness of Weil's Convergence Range and Cusp Divergence at the Boundary

`PaperLib.NumberTheory.UnitaryShimura.WeilConvergenceRange.BoundaryDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/WeilConvergenceRange/BoundaryDivergence.lean) · 32 public theorems · 6 definitions · 893 lines

Flags: 1 formalization caveat

This module develops the sharpness of Weil's convergence range `m - r > n` for an isotropic unitary group of ambient Hermitian dimension `m`, Witt index `r ≥ 1`, and dual Siegel degree `n` (Weil, *Acta Math.* **113** (1965), §34, Kudla–Rallis, *Ann. of Math.* **140** (1994), §1, and Yamana, *J. Reine Angew. Math.* **689** (2014), §2):

1. **Isotropic Wall Cusp Exponents**: Defines `wallExponent m r n = 2 * r * (n - m + r) - 1` and establishes exact order equivalences characterizing the convergent Weil regime (`n < m - r`), critical boundary (`m - r = n`), supercritical (`m - r < n`), and complement (`m - r ≤ n`).
2. **Truncated Radial Cusp Integrals and Asymptotic Trichotomy**: Defines `truncatedWallIntegral m r n t₀ T = ∫ t in t₀..T, t ^ wallExponent m r n` and proves explicit closed-form evaluations, `Filter.atTop` convergence/divergence limits, and exact improper `IntegrableOn ... (Set.Ici t₀)` equivalences across all three regimes.
3. **Genuine Gaussian Lattice-Sum Divergence on Split `U(1,1)`**: Defines the infinite `2n`-variable Gaussian theta series `splitHyperbolicTheta n t` over `Fin (2 * n) → ℤ`, proves unconditional summability, establishes the explicit hypercube lower bound `exp(-2 * n * π) * t ^ (2 * n - 3) ≤ splitHyperbolicTheta n t * t ^ (-3)` via `latticeCube`, deduces `¬ IntegrableOn (fun t => splitHyperbolicTheta n t * t ^ (-3)) (Set.Ici 1) volume` for all `n ≥ 1`, and proves the exact Poisson modular inversion `Θ(t) = t ^ (2 * n) * Θ(t⁻¹)`.
4. **Concrete Tower Witnesses**: Instantiates all definitions on `U(2,1)` (`n = 1`), `U(2,2)` (`n = 1`), and split `U(1,1)` (`n = 1` logarithmic boundary and `n = 2` quadratic divergence).

**Main declarations**

- `wallExponent`, `wallExponent_zero_rank`, `wallExponent_at_boundary`, `wallExponent_lt_neg_one_iff`, `wallExponent_eq_neg_one_iff`, `wallExponent_gt_neg_one_iff`, `wallExponent_ge_neg_one_iff`, `wallExponent_split_u11`.
- `truncatedWallIntegral`, `truncatedWallIntegral_same`, `weilConvergentLimit`, `truncatedWallIntegral_eq_of_ne_neg_one`, `tendsto_truncatedWallIntegral_of_weilRange`, `integrableOn_wallPower_of_weilRange`, `truncatedWallIntegral_eq_log_of_boundary`, `tendsto_truncatedWallIntegral_atTop_of_boundary`, `truncatedWallIntegral_eq_rpow_of_supercritical`, `tendsto_truncatedWallIntegral_atTop_of_supercritical`, `integrableOn_wallPower_iff_weilRange`, `divergence_outside_weilRange`.
- `splitHyperbolicTheta`, `splitHyperbolicTheta_zero`, `latticeCube`, `card_latticeCube`, `zero_mem_latticeCube`, `thetaLowerConstant`, `thetaLowerConstant_zero`, `summable_splitHyperbolicTheta_term`, `splitHyperbolicTheta_lower_bound`, `splitHyperbolicTheta_haar_lower_bound`, `not_integrableOn_splitHyperbolicTheta_haar`, `splitHyperbolicTheta_poisson_inversion`, `pow_le_splitHyperbolicTheta`.
- `u21_deg1_convergent_witness`, `u22_deg1_convergent_witness`, `u11_deg1_boundary_witness`, `u11_deg2_supercritical_witness`, `splitHyperbolicTheta_cube_witnesses`.

**Sources**: [Mumford 1983](https://doi.org/10.1007/978-1-4899-2843-6), *Tata Lectures on Theta I*; [Howe & Tan 1992](https://doi.org/10.1007/978-1-4613-9200-2), *Non-Abelian Harmonic Analysis*; [Weil 1965](https://doi.org/10.1007/bf02391774), *Sur la formule de Siegel dans la théorie des groupes classiques*; [Kudla & Rallis 1994](https://doi.org/10.2307/2118540), *A Regularized Siegel-Weil Formula: The First Term Identity*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Lattice Gaussian-Theta Sums, Tail Decay, and Isotropic Witt-Torus Growth

`PaperLib.NumberTheory.UnitaryShimura.WeilConvergenceRange.LatticeThetaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/WeilConvergenceRange/LatticeThetaBound.lean) · 63 public theorems · 8 definitions · 991 lines

Classical archimedean analysis of infinite Euclidean lattice Gaussian-theta series, zero-nonzero tail stratification, exponential decay above a Siegel cutoff, and polynomial growth along the split Levi torus of a Witt-decomposed Hermitian lattice (Weil, *Acta Math.* **113** (1965), §§10–18, and Ichino, *Amer. J. Math.* **126** (2004), §1):

1. One-dimensional and rank-`d` lattice Gaussian sums (`oneDimGaussianTheta`, `nonzeroGaussianTail`, `rankGaussianTheta`), reflection symmetries, summability for `t ≠ 0`, origin lower bounds, antitonicity, and tensor factorization `Θ_d(t) = θ₁(t)^d`.
2. Sharp Gaussian-integral cusp bounds `θ₁(t) ≤ 1 + 1 / t` and `1 / (2 * t) ≤ θ₁(t)`, discrete lattice-box lower bound, geometric majorant, and `O(exp(-π t^2))` tail decay for `t ≥ t₀ > 0`.
3. Witt-split Levi torus majorant `wittTorusThetaMajorant` and full lattice theta series `wittLatticeThetaSeries` across `r` hyperbolic planes (`[E : F] = 2`), core rank `m₀`, and Siegel degree `n`, Fubini factorization, and two-sided growth `≍ ∏ i, (t i) ^ (2 * n)`.
4. Concrete numerical witnesses across unitary signatures and cusp divergence sharpness.

**Main declarations**

- `oneDimGaussianTheta`, `nonzeroGaussianTail`, `rankGaussianTheta`, `summable_oneDimGaussian`, `oneDimGaussianTheta_eq_one_add_tail`, `rankGaussianTheta_eq_pow`.
- `nonzeroGaussianTail_le_inv`, `oneDimGaussianTheta_le_one_add_inv`, `one_div_two_mul_le_oneDimGaussianTheta`, `latticeBox_mul_exp_neg_pi_le_oneDimGaussianTheta`, `nonzeroGaussianTail_le_exp_cutoff`, `rankGaussianTheta_sub_one_le_exp_cutoff`.
- `wittTorusThetaMajorant`, `wittLatticeThetaSeries`, `wittLatticeThetaSeries_eq_majorant`, `wittTorusThetaMajorant_le_cutoff_prod`, `cutoff_prod_le_wittTorusThetaMajorant`, `exists_wittTorusThetaMajorant_growth_bounds`.
- `not_exists_upper_bound_oneDimGaussianTheta`, `not_exists_uniform_bound_wittTorusThetaMajorant`.

**Sources**: [Mumford 1983](https://doi.org/10.1007/978-1-4899-2843-6), *Tata Lectures on Theta I*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Weil 1965](https://doi.org/10.1007/bf02391774), *Sur la formule de Siegel dans la théorie des groupes classiques*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*; [Kudla & Rallis 1988](https://doi.org/10.1515/crll.1988.387.1), *On the Weil-Siegel formula*


### Factorizable Schwartz–Bruhat Majorants, Compact-Orbit Envelopes, and Weil Dilation Covariance

`PaperLib.NumberTheory.UnitaryShimura.WeilConvergenceRange.SchwartzMajorant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/WeilConvergenceRange/SchwartzMajorant.lean) · 61 public theorems · 24 definitions · 1,117 lines

Analytic foundations for absolute convergence and moderate growth of adelic unitary theta series (Weil, *Acta Math.* **113** (1965), §§1–9; Ichino, *Amer. J. Math.* **126** (2004), §1; Yamana, *Compos. Math.* **150** (2014), §2):

1. **Archimedean rapid-decay profiles, lattice-coset indicators, and factorizable envelopes**: Euclidean Gaussian profiles `archGaussian`, Schwartz polynomial-decay constants `schwartzPolyBound`, fractional lattices `fractionalLattice`, coset indicators `latticeCosetIndicator`, and `FactorizableBruhatEnvelope` with Lebesgue integrability, summability over `Fin d → ℤ` and `Fin d → ℚ`, and closure under sums, nonnegative scalars, and tensor products across `d₁ + d₂`.
2. **Uniform majorization over compact isometric orbits**: continuity, `K`-invariance, pointwise majorization, radial upper-bound preservation, and Schwartz rapid-decay promotion of `compactOrbitSup`.
3. **Schrödinger-model Weil action under Siegel Levi dilations and unitary isometries**: scalar, rank-`n` diagonal, and joint Levi–unitary actions `weilLeviAction`, `weilMultiLeviAction`, and `weilLeviUnitaryAction`, functoriality, Jacobian `L²` scaling, exact `L²`-unitarity when `d = 2 * m`, and radial majorant covariance (`integral_weilLevi_radial_majorant`).
4. **Hermitian-space unitary invariance, concrete non-vacuity witnesses, and sharpness**: invariance of `hermitianGaussianProfile` under `K`-linear Hermitian isometries, concrete unit- mass Gaussian witnesses in dimensions `2` and `4` plus damped Hermite–Gaussian envelopes, and the sharpness counterexample over `{a : ℝ // 0 < a}` whose Gaussian orbit supremum equals `1` everywhere and fails to be Lebesgue integrable on `ℝ`.

**Main declarations**

- `UnitaryShimura.SchwartzMajorant.archGaussian`, `UnitaryShimura.SchwartzMajorant.schwartzPolyBound`, `UnitaryShimura.SchwartzMajorant.integrable_archGaussian`, `UnitaryShimura.SchwartzMajorant.integral_archGaussian`, `UnitaryShimura.SchwartzMajorant.norm_mul_one_add_norm_sq_pow_le`.
- `UnitaryShimura.SchwartzMajorant.fractionalLattice`, `UnitaryShimura.SchwartzMajorant.latticeCosetIndicator`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope.integrable_arch`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope.summable_evalIntLattice`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope.summable_evalGlobal`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope.add`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope.nonnegSmul`, `UnitaryShimura.SchwartzMajorant.FactorizableBruhatEnvelope.tensor`.
- `UnitaryShimura.SchwartzMajorant.compactOrbitSup`, `UnitaryShimura.SchwartzMajorant.continuous_compactOrbitSup`, `UnitaryShimura.SchwartzMajorant.compactOrbitSup_smul`, `UnitaryShimura.SchwartzMajorant.compactOrbitSup_le_of_radial`, `UnitaryShimura.SchwartzMajorant.schwartzOrbitBruhatEnvelope`.
- `UnitaryShimura.SchwartzMajorant.weilLeviAction`, `UnitaryShimura.SchwartzMajorant.weilMultiLeviAction`, `UnitaryShimura.SchwartzMajorant.weilLeviUnitaryAction`, `UnitaryShimura.SchwartzMajorant.integral_norm_sq_weilLeviAction`, `UnitaryShimura.SchwartzMajorant.integral_norm_sq_weilLeviUnitaryAction`, `UnitaryShimura.SchwartzMajorant.integral_weilLevi_radial_majorant`.
- `UnitaryShimura.SchwartzMajorant.hermitianGaussianProfile`, `UnitaryShimura.SchwartzMajorant.stdGaussianEnvelopeDim2`, `UnitaryShimura.SchwartzMajorant.stdGaussianEnvelopeDim4`, `UnitaryShimura.SchwartzMajorant.dampedGaussianBruhatEnvelope`, `UnitaryShimura.SchwartzMajorant.sSup_posDilation_gaussian_eq_one`, `UnitaryShimura.SchwartzMajorant.not_integrable_sSup_posDilation_gaussian`.

**Sources**: [Howe & Tan 1992](https://doi.org/10.1007/978-1-4613-9200-2), *Non-Abelian Harmonic Analysis*; [Gelbart 1975](https://doi.org/10.1515/9781400881611), *Automorphic Forms on Adele Groups. (AM-83)*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Weil 1965](https://doi.org/10.1007/bf02391774), *Sur la formule de Siegel dans la théorie des groupes classiques*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Root Multiplicities, Iwasawa Modular Characters, and Lebesgue Integrability on Siegel Weyl Cones

`PaperLib.NumberTheory.UnitaryShimura.WeilConvergenceRange.SiegelConeMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/WeilConvergenceRange/SiegelConeMeasure.lean) · 51 public theorems · 20 definitions · 1,242 lines

Graduate-textbook formalization of minimal-parabolic root multiplicities, positive Iwasawa modular characters, ordered unitary Siegel Weyl chambers, multivariable Tonelli-Fubini cone integrability, and Weil's convergence range $m - r > n$ (with boundary divergence at $m - r = n$) for reductive dual pairs $(U(n, n), U(V))$ over a quadratic extension $[E : F] = 2$ (Weil, *Acta Math.* **113** (1965), §§22–34; Kudla–Rallis, *J. reine angew. Math.* **387** (1988), §1; Ichino, *Amer. J. Math.* **126** (2004), §1; Yamana, *Compos. Math.* **150** (2014), §2):

1. Unitary Witt signatures `UnitaryWittSignature`, parabolic root dimensions (`shortRootDim`, `longRootDim`, `offDiagRootDim`, `offDiagPairCount`), off-diagonal root cancellation, closed-form modular exponents `modularExponent U i = 2 * U.m - 2 - 4 * i.val`, Lie-algebraic root trace `parabolicRootTrace`, and positive Iwasawa modular character `modularDelta`.
2. Ordered unitary Siegel Weyl chamber `siegelChamber r t₀`, closedness, Borel measurability, positivity of Lebesgue volume, and uniform top-coordinate cone slicing via `chamberHeadBound`.
3. General multivariable power kernels `conePowerKernel`, prefix-exponent sums `conePrefixSum`, collapsed tail exponents `collapseHeadExponent`, necessary and sufficient Tonelli-Fubini Lebesgue integrability `integrableOn_conePowerKernel_iff`, and exact closed-form evaluation `integral_conePowerKernel_eq`.
4. Theta-Iwasawa coordinate exponents `weilCoordExponent`, Weil Siegel-cone kernel `weilSiegelKernel`, arithmetic telescoping sum `sum_range_step_exponent_int`, Weil range equivalence `step_exponents_neg_iff_weil_range`, unconditional convergence and closed-form integral `integrableOn_weilSiegelKernel` / `integral_weilSiegelKernel_eq`, boundary divergence `not_integrableOn_siegelChamber_splitU11` / `not_integrableOn_weilSiegelKernel_of_le`, and concrete signatures $U(2, 1)$, $U(3, 2)$, $U(3, 0)$, and $U(1, 1)$.

**Main declarations**

- `UnitaryShimura.SiegelConeMeasure.UnitaryWittSignature`, `UnitaryShimura.SiegelConeMeasure.modularExponent`, `UnitaryShimura.SiegelConeMeasure.parabolicRootTrace`, `UnitaryShimura.SiegelConeMeasure.modularDelta`.
- `UnitaryShimura.SiegelConeMeasure.siegelChamber`, `UnitaryShimura.SiegelConeMeasure.chamberHeadBound`, `UnitaryShimura.SiegelConeMeasure.cons_mem_siegelChamber_iff`, `UnitaryShimura.SiegelConeMeasure.volume_siegelChamber_pos`.
- `UnitaryShimura.SiegelConeMeasure.conePowerKernel`, `UnitaryShimura.SiegelConeMeasure.conePrefixSum`, `UnitaryShimura.SiegelConeMeasure.collapseHeadExponent`, `UnitaryShimura.SiegelConeMeasure.integrableOn_conePowerKernel_iff`, `UnitaryShimura.SiegelConeMeasure.integral_conePowerKernel_eq`.
- `UnitaryShimura.SiegelConeMeasure.weilCoordExponent`, `UnitaryShimura.SiegelConeMeasure.weilSiegelKernel`, `UnitaryShimura.SiegelConeMeasure.sum_range_step_exponent_int`, `UnitaryShimura.SiegelConeMeasure.step_exponents_neg_iff_weil_range`, `UnitaryShimura.SiegelConeMeasure.integrableOn_weilSiegelKernel`, `UnitaryShimura.SiegelConeMeasure.integrableOn_weilSiegelKernel_iff`, `UnitaryShimura.SiegelConeMeasure.integral_weilSiegelKernel_eq`, `UnitaryShimura.SiegelConeMeasure.not_integrableOn_siegelChamber_splitU11`.

**Sources**: [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Knapp 1986](https://doi.org/10.1515/9781400883974), *Representation Theory of Semisimple Groups*; [Weil 1965](https://doi.org/10.1007/bf02391774), *Sur la formule de Siegel dans la théorie des groupes classiques*; [Kudla & Rallis 1988](https://doi.org/10.1515/crll.1988.387.1), *On the Weil-Siegel formula*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*


### Archimedean Whittaker Special Values and Asymptotics

`PaperLib.NumberTheory.UnitaryShimura.WhittakerValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/WhittakerValue.lean) · 19 public theorems · 4 definitions · 958 lines

Positive-index and negative-index archimedean Whittaker functions $\mathcal{W}_m(s, v)$, upper incomplete Gamma special values, differentiability at the central point $s_0 = (n - 1) / 2$, and large-$v$ asymptotic bounds arising in the archimedean Fourier expansion of incoherent Eisenstein series on unitary groups of signature $(n - 1, 1)$.

**Main declarations**

- `UnitaryShimura.whittakerW`, `UnitaryShimura.whittakerW_at_s0`, `UnitaryShimura.differentiableAt_whittakerW_at_s0`, `UnitaryShimura.deriv_whittakerW_at_s0`, `UnitaryShimura.isBigO_deriv_whittakerW_at_s0`, `UnitaryShimura.tendsto_deriv_whittakerW_at_s0`: the positive-index archimedean Whittaker function ($m > 0$), its value $1$ and derivative expansion at $s_0 = (n - 1) / 2$, and its $O(v^{-1})$ decay as $v \to \infty$.
- `UnitaryShimura.upperIncompleteGamma`, `UnitaryShimura.abs_upperIncompleteGamma_le`, `UnitaryShimura.tendsto_upperIncompleteGamma_atTop`: the upper incomplete Gamma integral $\Gamma(a, x) = \int_x^\infty u^{a - 1} e^{-u} \, du$ and its exponential decay for $a \le 1$.
- `UnitaryShimura.whittakerWNeg`, `UnitaryShimura.whittakerWNeg_at_s0`, `UnitaryShimura.differentiableAt_whittakerWNeg_at_s0`, `UnitaryShimura.isBigO_whittakerWNeg_at_s0`, `UnitaryShimura.tendsto_whittakerWNeg_at_s0`: the negative-index archimedean Whittaker function ($m < 0$), its evaluation at $s_0 = (n - 1) / 2$ in terms of $\Gamma(1 - n, 4\pi |m| v)$, holomorphy at $s_0$, and $O(e^{-4\pi |m| v})$ decay as $v \to \infty$.
- `UnitaryShimura.archWhittaker`, `UnitaryShimura.archWhittaker_of_nonneg`, `UnitaryShimura.archWhittaker_of_neg`, `UnitaryShimura.whittakerW_two_one_half_one`, `UnitaryShimura.whittakerWNeg_one_neg_one_zero_one`: the unified archimedean Whittaker function for nonzero index $m$ and concrete evaluations.

**Literature-linked results**

- *theorem, exact match* — Archimedean confluent Whittaker functions, upper incomplete gamma evaluations, and asymptotics (19 declarations; Shimura 1982; Shimura 1997)

**Sources**: [Shimura 1982](https://doi.org/10.1007/bf01461465), *Confluent hypergeometric functions on tube domains*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*


### Split-Prime Zero-Type Lattice Correspondence and Concrete Witnesses over $\mathbb{Q}(\sqrt{-3})$

`PaperLib.NumberTheory.UnitaryShimura.ZeroLocusLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitaryShimura/ZeroLocusLattice.lean) · 9 public theorems · 6 definitions · 1,473 lines

Completes the local-global linear algebra of self-dual $\mathcal{O}_K$-lattices at a split prime $(p) = \mathfrak{p}\bar{\mathfrak{p}}$ in the $0$-type branch $\tilde{\mathfrak{a}}_0 = x(\mathfrak{a}_0)$, constructing the modified lower-rank self-dual lattice $\mathfrak{a}' = \mathfrak{p} \cdot b^\vee + b$ inside $W' = x(W_0)^\perp$ together with the index formulas $[\tilde{\mathfrak{a}}_0 \oplus \mathfrak{a}' : \tilde{\mathfrak{a}}_0 \oplus b] = p$ and $[\mathfrak{a} : \tilde{\mathfrak{a}}_0 \oplus b] = p^2$ and the canonical $\mathcal{O}_K$-linear injection $(p^{-1}\tilde{\mathfrak{a}}_0 / \tilde{\mathfrak{a}}_0)[\mathfrak{p}] \hookrightarrow (p^{-1}\mathfrak{a}' / \mathfrak{a}')[\mathfrak{p}]$. Instantiates the theory on concrete signature-$(1, 1)$ and signature-$(2, 1)$ Hermitian spaces over $\mathbb{Q}(\sqrt{-3})$.

**Main declarations**

- `UnitaryShimura.lattice_zero_decomposition`: in the $0$-type split-prime branch $\tilde{\mathfrak{a}}_0 = x(\mathfrak{a}_0)$, proves self-duality of $\mathfrak{a}' = \mathfrak{p} \cdot b^\vee + b$, the quotient index identities $p$ and $p^2$, and the $\mathfrak{p}$-torsion isomorphisms and canonical injection.
- `UnitaryShimura.QuadNeg3`, `UnitaryShimura.conjNeg3`, `UnitaryShimura.diagHermitianSpace`, `UnitaryShimura.stdLattice`, `UnitaryShimura.isRelevant_diagHermitianSpace`: concrete quadratic field $\mathbb{Q}(\sqrt{-3})$ and relevant unit-sign diagonal Hermitian spaces.
- `UnitaryShimura.sig11Space`, `UnitaryShimura.sig11Space_witness`, `UnitaryShimura.sig21Space`, `UnitaryShimura.sig21Space_witness`: concrete signature-$(1, 1)$ and signature-$(2, 1)$ relevant Hermitian spaces over $\mathbb{Q}(\sqrt{-3})$ verifying local invariants and norm-$7$ split-prime vectors.

**Literature-linked results**

- *theorem, close match* — Split-prime Hermitian lattice witnesses over Q(sqrt(-3)) and unitary special cycle types (9 declarations; Kudla & Rapoport 2010; Kudla & Rapoport 2014; Bruinier, Howard, Kudla et al. 2020)

**Sources**: [Kudla & Rapoport 2010](https://doi.org/10.1007/s00222-010-0298-z), *Special cycles on unitary Shimura varieties I. Unramified local theory*; [Kudla & Rapoport 2014](https://doi.org/10.1515/crelle-2012-0121), *Special cycles on unitary Shimura varieties II: Global theory*; [Bruinier, Howard, Kudla et al. 2020](https://doi.org/10.24033/ast.1126), *Modularity of generating series of divisors on unitary Shimura varieties*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*


