# Epstein Zeta

Area `PaperLib.NumberTheory.EpsteinZeta` of DeepMind's PaperLib: 23 modules, 721 public theorems, 138 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Unit-Covolume Lattices, Benchmark Models, and Planar Classification |
| `BeterminMellin` | 8 | Folded Mellin Representation and Bétermin's Planar Lennard–Jones Theorem |
| `BravaisPoisson` | 8 | Shifted Gaussian Fourier Transform and Bravais Lattice Poisson Summation |
| `Conjectures` | 54 | Periodic Configurations, Gaussian Theta Poisson Summation, and Open Conjectures |
| `CrandallBessel` | 64 | Complex Euclidean Cones, Crandall Functions, and Incomplete Bessel Functions |
| `CubicLennardJones` | 5 | Three-Dimensional Lennard–Jones Ground-State Conjecture |
| `CubicSymmetry` | 62 | Orthogonal Lattice Symmetries and Volume-Preserving Stationarity |
| `Derivatives` | 21 | Multivariate Weierstrass Differentiation and Upper Crandall Partial Derivatives |
| `EpsteinZeta` | 50 | Epstein Zeta Functions, Theta–Mellin Representation, and Planar Moment Bounds |
| `GaussianDeriv` | 35 | Crandall--Hermite Derivative Polynomials and Gaussian Partial Derivatives |
| `MontgomeryTheta` | 2 | Vertical Monotonicity and Montgomery's Minimal Theta Theorem |
| `OriginLimits` | 14 | Lower Crandall and Incomplete Bessel Partial Derivatives and Origin Limits |
| `PlanarChowlaSelberg` | 6 | Chowla–Selberg Fourier–Bessel Expansion for the 2D Epstein Zeta Function |
| `PlanarExtremals` | 35 | Planar Extremal Lattices: Montgomery and Bétermin Theorems |
| `PlanarShiftedTheta` | 57 | Planar Shifted and Charged Theta Functions, Symplectic Self-Duality, and Circumcenters |
| `PlanarThetaDuality` | 10 | Planar Theta Self-Duality and Shifted Poisson Summation |
| `PlanarThetaHorizontal` | 1 | Horizontal Monotonicity of Planar Lattice Theta Functions |
| `RadialEnergy` | 38 | Radial Decay Profiles and Lattice Energies |
| `Rectangular` | 59 | Rectangular Epstein Zeta Functions |
| `ShiftedTheta` | 43 | Shifted and Modulated Lattice Theta Functions, Poisson Summation, and Torus Heat Kernels |
| `SquareLatticeZeta` | 6 | Lorenz--Hardy Square-Lattice Epstein Zeta Factorization |
| `UniversalOptimality` | 61 | Universal Optimality of `E₈` and the Leech Lattice |
| `UpperHalfPlane` | 30 | Real-Analytic 2D Epstein Zeta Function and Modular Symmetry |

### Unit-Covolume Lattices, Benchmark Models, and Planar Classification

`PaperLib.NumberTheory.EpsteinZeta.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/Basic.lean) · 52 public theorems · 12 definitions · 1,093 lines

This module establishes the unit-covolume Euclidean lattice foundations for Epstein zeta functions and universal optimality:

1. **Unit-covolume lattices** (`ZLattice.IsUnitCovolume`): discrete full-rank `ℤ`-submodules of finite-dimensional real inner product spaces with `covolume L = 1`. We show invariance under duality, isometric equivalence, unit-modulus scaling (`|c| = 1` in positive dimension), and the canonical unit-covolume normalization `covolume L ^ (-(finrank ℝ E : ℝ)⁻¹) • L`.
2. **Benchmark unit-covolume lattices and pairwise non-isometry**: the standard cubic lattice `ZLattice.stdUnitLattice d` (`ℤ^d`), the planar domain `ZLattice.halfFundamentalDomain` and parameterized family `ZLattice.planarParamLattice x y`, the hexagonal/triangular lattice `ZLattice.unitTriangularLattice`, and the `3`-dimensional face-centered and body-centered cubic lattices `ZLattice.fccUnitLattice` and `ZLattice.bccUnitLattice`. We prove dualities `dual fccUnitLattice = bccUnitLattice` and `dual bccUnitLattice = fccUnitLattice`, shortest nonzero vector bounds, and pairwise non-isometry across dimensions `2` and `3`.
3. **Planar unit-covolume classification** (`ZLattice.exists_mem_halfFundamentalDomain_isIsometric`): every unit-covolume lattice in `EuclideanSpace ℝ (Fin 2)` is isometric to `planarParamLattice x y` for some `(x, y) ∈ halfFundamentalDomain`, via `SL(2, ℤ)` reduction to `ModularGroup.fd` and `O(2)`.

**Main declarations**

- `ZLattice.IsUnitCovolume`: unit-covolume full lattice predicate.
- `ZLattice.stdUnitLattice`: standard unimodular lattice `ℤ^d ⊆ ℝ^d`.
- `ZLattice.halfFundamentalDomain`, `ZLattice.planarParamLattice`, `ZLattice.unitTriangularLattice`: planar unit-covolume parameterization and triangular lattice.
- `ZLattice.fccUnitLattice`, `ZLattice.bccUnitLattice`: unit-covolume `3`-dimensional FCC and BCC lattices, dual to each other.
- `ZLattice.exists_mem_halfFundamentalDomain_isIsometric`: planar classification modulo `O(2)`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*


### Folded Mellin Representation and Bétermin's Planar Lennard–Jones Theorem

`PaperLib.NumberTheory.EpsteinZeta.BeterminMellin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/BeterminMellin.lean) · 8 public theorems · 2 definitions · 1,474 lines

This module develops the log-convexity and exponent ladder for Bétermin's spectral function `ZLattice.beterminH`, horizontal and vertical monotonicity of `epsteinZeta` on `planarParamLattice`, the folded Mellin difference identity on `(1, ∞)` for unit-covolume planar lattices, and a complete proof under standard Lean axioms of Bétermin's planar Lennard–Jones extremal theorem (Bétermin 2016, *SIAM J. Math. Anal.* 48(5), 3236–3269, Theorem 1.2.B):

1. **Log-convexity and exponent bounds for `beterminH`**: `ZLattice.convexOn_log_beterminH` and `ZLattice.betermin_exponents_bounds` (`β < 6`, `α < 10`, `6 < α → β < 5`, `7 < α → β < 4`, `8 < α → β < 3`).
2. **Directional monotonicity of planar `epsteinZeta`**: `ZLattice.strictAntiOn_epsteinZeta_planarParamLattice_fst` and `ZLattice.strictMonoOn_epsteinZeta_planarParamLattice_snd`.
3. **Folded Mellin difference formula, vertical row compression, and global optimality**: `ZLattice.epsteinZeta_sub_eq_folded_mellin`, `ZLattice.epsteinLJRatio_unitTriangularLattice_le_of_beterminH_mul_le`, `ZLattice.epsteinLJRatio_unitTriangularLattice_le_of_snd_le_one`, and the global theorem `ZLattice.epsteinLJRatio_unitTriangularLattice_le`.

**Main declarations**

- `ZLattice.convexOn_log_beterminH`: convexity of `s ↦ Real.log (beterminH s)` on `(0, ∞)`.
- `ZLattice.betermin_exponents_bounds`: quantitative exponent bounds deduced from `2 < β < α` and `beterminH α < beterminH β`.
- `ZLattice.strictAntiOn_epsteinZeta_planarParamLattice_fst`: horizontal strict decrease of `epsteinZeta (planarParamLattice x y) s` on `[0, 1 / 2]` for `√3 / 2 ≤ y` and `2 < s`.
- `ZLattice.strictMonoOn_epsteinZeta_planarParamLattice_snd`: vertical strict increase of `epsteinZeta (planarParamLattice (1 / 2) y) s` on `[√3 / 2, ∞)` for `2 < s`.
- `ZLattice.epsteinZeta_sub_eq_folded_mellin`: folded Mellin difference representation on `(1, ∞)` for unit-covolume planar lattices.
- `ZLattice.epsteinLJRatio_unitTriangularLattice_le_of_beterminH_mul_le`: Bétermin's ratio inequality and isometric rigidity under `beterminH α * epsteinZeta L α ≤ beterminH β * epsteinZeta L β`.
- `ZLattice.epsteinLJRatio_unitTriangularLattice_le_of_snd_le_one`: Bétermin's ratio inequality and isometric rigidity on the `y ≤ 1` portion of `halfFundamentalDomain`.
- `ZLattice.epsteinLJRatio_unitTriangularLattice_le`: Bétermin's planar Lennard–Jones extremal theorem for all unit-covolume planar lattices under `2 < β < α` and `beterminH α < beterminH β`.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [E & Li 2008](https://doi.org/10.1007/s00220-008-0586-2), *On the Crystallization of 2D Hexagonal Lattices*; [Rankin 1953](https://doi.org/10.1017/s2040618500035668), *A Minimum Problem for the Epstein Zeta-Function*


### Shifted Gaussian Fourier Transform and Bravais Lattice Poisson Summation

`PaperLib.NumberTheory.EpsteinZeta.BravaisPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/BravaisPoisson.lean) · 8 public theorems · 12 definitions · 1,465 lines

Multi-dimensional shifted Gaussian Fourier transforms, integer-lattice Jacobi--Poisson summation, and Poisson summation over general non-degenerate real Bravais lattices `A ℤ^n` and dual lattices `A⁻¹ᵀ ℤ^n`.

**Main declarations**

- `MeasureTheory.integral_cexp_neg_pi_norm_sub_sq_mul_cexp_neg_two_pi_I_inner`: Fourier transform of a shifted isotropic Gaussian on `EuclideanSpace ℝ (Fin n)`.
- `MeasureTheory.integral_cexp_neg_pi_sum_sub_sq_mul_cexp_neg_two_pi_I_sum`: coordinate-space form of the shifted isotropic Gaussian Fourier transform on `Fin n → ℝ`.
- `Complex.tsum_exp_neg_pi_norm_sub_sq_int`: complex multi-dimensional shifted Gaussian Jacobi--Poisson summation on `Fin n → ℤ`.
- `Real.tsum_exp_neg_pi_norm_sub_sq_int`: real cosine form of multi-dimensional shifted Gaussian Jacobi--Poisson summation on `Fin n → ℤ`.
- `Matrix.summable_bravais_gaussian_primal`: absolute summability of the shifted Gaussian series over a non-degenerate primal Bravais lattice `A ℤ^n`.
- `Matrix.summable_bravais_gaussian_dual`: absolute summability of the oscillatory dual-lattice Gaussian series over `A⁻¹ᵀ ℤ^n`.
- `Matrix.bravais_gaussian_poisson_summation`: Poisson summation identity relating a shifted isotropic Gaussian sum over `A ℤ^n` to its dual sum over `A⁻¹ᵀ ℤ^n`.
- `Matrix.bravais_gaussian_poisson_summation_euclidean`: `EuclideanSpace ℝ (Fin n)` form of Bravais lattice Gaussian Poisson summation.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*; [Elizalde 1998](https://doi.org/10.1007/s002200050472), *Multidimensional Extension of the Generalized Chowla-Selberg Formula*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*


### Periodic Configurations, Gaussian Theta Poisson Summation, and Open Conjectures

`PaperLib.NumberTheory.EpsteinZeta.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/Conjectures.lean) · 54 public theorems · 15 definitions · 984 lines

Flags: states conjecture(s)

This module develops periodic point configurations in finite-dimensional real inner product spaces, Gaussian theta functions and their Poisson summation law, and the canonical open extremal conjectures in dimensions `2` and `3`:

1. **Periodic configurations** (`ZLattice.PeriodicConfig`, `ZLattice.IsUnitDensityPeriodic`, `ZLattice.periodicEnergy`, `ZLattice.periodicEpsteinZeta`, `ZLattice.PeriodicCongruent`): finite unions of lattice translates `a + L`, unit density (`offsets.card = covolume lattice` with distinct cosets), average radial energy, scaling under `PeriodicConfig.smul`, summability under radial decay, single-coset specialization `PeriodicConfig.ofLattice`, and affine isometric congruence `PeriodicCongruent` (reducing to `IsIsometric` on lattices via Mazur–Ulam).
2. **Gaussian theta and Poisson summation** (`ZLattice.gaussianTheta`, `ZLattice.gaussianTheta_poisson`, `ZLattice.latticeTheta_poisson`): the real-parameter sum `θ_L(δ) = ∑_{q ∈ L} exp (-δ ‖q‖²)`, identification `θ_L(δ) = Θ_L(i δ / π)`, general Poisson summation via `SchwartzMap.tsum_eq_tsum_dual_fourier` on `SchwartzMap.gaussian` and `TauCeti.fourier_cexp_pi_mul_I_mul_norm_sq_mul`, and `θ_{D₃}(π) = θ_{D₃*}(π)`.
3. **Canonical open conjectures** (`ZLattice.CohnKumarPlanarUniversalOptimality`, `ZLattice.SarnakStrombergssonThetaHighConj`, `ZLattice.SarnakStrombergssonThetaLowConj`, `ZLattice.SarnakStrombergssonThetaThresholdConj`, `ZLattice.BeterminThreeDimEpsteinConj`): `Prop` formulations under standard Lean axioms, `ZLattice.sarnakStrombergssonThetaHighConj_iff_low`, conditional corollaries, and `2`-coset unit-density witnesses.

**Main declarations**

- `ZLattice.PeriodicConfig`, `ZLattice.IsUnitDensityPeriodic`, `ZLattice.PeriodicConfig.ofLattice`, `ZLattice.PeriodicConfig.points`, `ZLattice.PeriodicConfig.smul`.
- `ZLattice.periodicEnergy`, `ZLattice.periodicEpsteinZeta`, `ZLattice.PeriodicCongruent`, `ZLattice.periodicCongruent_ofLattice_iff`, `ZLattice.PeriodicCongruent.periodicEnergy_eq`.
- `ZLattice.gaussianTheta`, `ZLattice.gaussianTheta_poisson`, `ZLattice.latticeTheta_poisson`.
- `ZLattice.CohnKumarPlanarUniversalOptimality`, `ZLattice.SarnakStrombergssonThetaHighConj`, `ZLattice.SarnakStrombergssonThetaLowConj`, `ZLattice.SarnakStrombergssonThetaThresholdConj`, `ZLattice.BeterminThreeDimEpsteinConj`, `ZLattice.sarnakStrombergssonThetaHighConj_iff_low`.

**Literature-linked results**

- *conjecture, exact match* — Open Cohn–Kumar planar universal optimality conjecture asserting that the hexagonal triangular lattice minimizes periodic energy among unit-density planar configurations for every completely monotone radial potential. (1 declaration; Cohn & Kumar 2006; Cohn, Kumar, Miller et al. 2022; Montgomery 1988)
- *conjecture, exact match* — Open Sarnak–Strömbergsson 3D theta conjecture asserting that the face-centered cubic lattice is the unique unit-covolume minimizer of the 3-dimensional Gaussian lattice theta function for δ > π. (1 declaration; Sarnak & Strömbergsson 2006; Montgomery 1988)
- *conjecture, exact match* — Open Sarnak–Strömbergsson 3D theta conjecture asserting that the body-centered cubic lattice is the unique unit-covolume minimizer of the 3-dimensional Gaussian lattice theta function for 0 &lt; δ &lt; π. (1 declaration; Sarnak & Strömbergsson 2006; Montgomery 1988)
- *conjecture, exact match* — Open Sarnak–Strömbergsson threshold conjecture asserting that at δ = π both the FCC and BCC lattices are the unique unit-covolume minimizers of the 3-dimensional Gaussian theta function. (1 declaration; Sarnak & Strömbergsson 2006; Montgomery 1988)
- *conjecture, exact match* — Open three-dimensional Epstein zeta conjecture asserting that the face-centered cubic lattice uniquely minimizes unit-covolume 3-dimensional Epstein zeta functions for exponents s > 3. (1 declaration; Sarnak & Strömbergsson 2006; Cassels 1959; Ennola 1964)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*; [Cohn, Kumar, Miller et al. 2022](https://doi.org/10.4007/annals.2022.196.3.3), *Universal optimality of the E₈ and Leech lattices and interpolation formulas*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [Cassels 1959](https://doi.org/10.1017/s2040618500033906), *On a problem of Rankin about the Epstein zeta-function*; [Ennola 1964](https://doi.org/10.1017/s0305004100038330), *On a problem about the Epstein zeta-function*


### Complex Euclidean Cones, Crandall Functions, and Incomplete Bessel Functions

`PaperLib.NumberTheory.EpsteinZeta.CrandallBessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/CrandallBessel.lean) · 64 public theorems · 11 definitions · 1,403 lines

Real and complex analytic theory of the Euclidean quadratic cone, upper and lower Crandall functions, Riemann–Crandall incomplete Gamma splitting, and incomplete Bessel functions.

**Main declarations**

- `Complex.euclidSq`, `Complex.inComplexCone`, `Complex.inComplexCone_iff_re_euclidSq_pos`, `Complex.isOpen_inComplexCone`, `Complex.inComplexCone_ofReal`, `Complex.inComplexCone_div_ofReal`: complex quadratic form and open complex Euclidean cone.
- `Complex.upperCrandall`, `Real.upperCrandall`, `Real.ofReal_upperCrandall`, `Real.upperCrandall_zero`, `Real.two_mul_integral_Ioo_rpow_neg_sub_one`, `Complex.two_mul_integral_Ioo_cpow_neg_sub_one`, `Real.upperCrandall_eq_upperIncompleteGamma`, `Complex.differentiableOn_upperCrandall`, `Complex.norm_upperCrandall_le_upperIncompleteGamma`, `Complex.norm_upperCrandall_le_gamma_mul_exp`: upper Crandall functions, Gamma link, holomorphy, and superexponential decay.
- `Complex.lowerCrandall`, `Real.lowerCrandall`, `Real.ofReal_lowerCrandall`, `Complex.lowerCrandall_zero`, `Real.lowerCrandall_zero`, `Complex.differentiable_lowerCrandall`, `Complex.lowerCrandall_eq_integral`, `Real.lowerCrandall_eq_integral`, `Real.lowerCrandall_eq_lowerIncompleteGamma`: lower Crandall functions, entireness, integral representations, and lower incomplete Gamma link.
- `Real.upperCrandall_add_lowerCrandall`, `Complex.upperCrandall_add_lowerCrandall`: real and complex Riemann–Crandall Gamma splitting identities.
- `Complex.incompleteBessel`, `Real.incompleteBessel`, `Real.ofReal_incompleteBessel`, `Complex.incompleteBessel_eq_integral`, `Real.incompleteBessel_eq_integral`, `Complex.differentiable_incompleteBessel`, `Complex.norm_incompleteBessel_le_exp_mul_upperCrandall`, `Complex.norm_incompleteBessel_le_gamma_mul_exp`, `Real.incompleteBessel_zero_zero`, `Real.incompleteBessel_zero_right`, `Real.incompleteBessel_zero_left`, `Real.not_integrableOn_incompleteBessel_two_of_ne_zero`, `Real.incompleteBessel_reflection`, `Real.incompleteBessel_le_exp_bound`, `Real.hasSum_incompleteBessel_series`, `Real.incompleteBessel_eq_tsum`: incomplete Bessel functions, boundary values, reflection, Gaussian–Macdonald upper bound, and Harris series.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Rademacher 1973](https://doi.org/10.1007/978-3-642-80615-5), *Topics in Analytic Number Theory*; [Kirsten 1994](https://doi.org/10.1063/1.530793), *Generalized multidimensional Epstein zeta functions*; [Elizalde 1998](https://doi.org/10.1007/s002200050472), *Multidimensional Extension of the Generalized Chowla-Selberg Formula*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*


### Three-Dimensional Lennard–Jones Ground-State Conjecture

`PaperLib.NumberTheory.EpsteinZeta.CubicLennardJones` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/CubicLennardJones.lean) · 5 public theorems · 1 definitions · 199 lines

Flags: states conjecture(s)

This module formulates Bétermin's three-dimensional Lennard–Jones ground-state conjecture (2019) for the face-centered cubic lattice `ZLattice.fccUnitLattice` (`D₃`) as a `Prop` predicate under standard Lean axioms, proves its equivalence to unit-covolume minimization of `ZLattice.epsteinLJRatio`, and derives strict separation against `ZLattice.stdUnitLattice 3` (`ℤ³`) and `ZLattice.bccUnitLattice` (`D₃*`).

**Main declarations**

- `ZLattice.BeterminThreeDimLennardJonesConjecture`, `ZLattice.beterminThreeDimLennardJonesConjecture_def`.
- `ZLattice.beterminThreeDimLennardJonesConjecture_iff_epsteinLJRatio`, `ZLattice.BeterminThreeDimLennardJonesConjecture.epsteinLJRatio_ge`.
- `ZLattice.BeterminThreeDimLennardJonesConjecture.lt_stdUnitLattice`, `ZLattice.BeterminThreeDimLennardJonesConjecture.lt_bccUnitLattice`.

**Literature-linked results**

- *conjecture, exact match* — Open three-dimensional Lennard–Jones lattice ground-state conjecture predicting optimality of the suitably scaled FCC lattice among 3-dimensional Euclidean lattices for 3 &lt; β &lt; α. (1 declaration; Sarnak & Strömbergsson 2006; E & Li 2008; Mainini, Piovano & Stefanelli 2014)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [E & Li 2008](https://doi.org/10.1007/s00220-008-0586-2), *On the Crystallization of 2D Hexagonal Lattices*; [Mainini, Piovano & Stefanelli 2014](https://doi.org/10.1088/0951-7715/27/4/717), *Finite crystallization in the square lattice*


### Orthogonal Lattice Symmetries and Volume-Preserving Stationarity

`PaperLib.NumberTheory.EpsteinZeta.CubicSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/CubicSymmetry.lean) · 62 public theorems · 11 definitions · 1,452 lines

1. **Scalar commutant and trace-free averaging** (`ZLattice.HasScalarCommutant`, `ZLattice.sum_conj_eq_zero_of_hasScalarCommutant`): finite `G ≤ O(d)` (`d ≥ 1`) with scalar commutant `ℝ I_d` annihilates `G`-averages of trace-free matrices.

**Main declarations**

- `ZLattice.HasScalarCommutant`, `ZLattice.sum_conj_eq_zero_of_hasScalarCommutant`
- `ZLattice.signedPermMatrix`, `ZLattice.hyperoctahedralGroup`, `ZLattice.card_hyperoctahedralGroup`
- `ZLattice.hexagonalDihedralGroup`, `ZLattice.hexagonalDihedralGroupMulEquiv`, `ZLattice.card_hexagonalDihedralGroup`
- `ZLattice.covolume_map_exp_smul`, `ZLattice.hasDerivAt_latticeEnergy_map_exp`, `ZLattice.hasDerivAt_latticeEnergy_map_exp_of_hasScalarCommutant`, `ZLattice.hasDerivAt_comp_latticeEnergy_map_exp_of_hasScalarCommutant`, `ZLattice.hasDerivAt_eam_latticeEnergy_map_exp_of_hasScalarCommutant`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Martinet 2003](https://doi.org/10.1007/978-3-662-05167-2), *Perfect Lattices in Euclidean Spaces*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [Mainini, Piovano & Stefanelli 2014](https://doi.org/10.1088/0951-7715/27/4/717), *Finite crystallization in the square lattice*


### Multivariate Weierstrass Differentiation and Upper Crandall Partial Derivatives

`PaperLib.NumberTheory.EpsteinZeta.Derivatives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/Derivatives.lean) · 21 public theorems · 1 definitions · 1,224 lines

This module establishes coordinatewise multi-index parity and factorial product factorizations for the Crandall--Hermite derivative polynomials $P_{\alpha,\beta}$, multivariate Weierstrass holomorphy and term-by-term multi-index differentiation on $\mathbb{C}^d$, parametric differentiation of weighted Gaussian transforms, and closed-form multi-index partial derivative identities for the real and complex upper Crandall functions $G_\nu$.

**Main declarations**

- `MultiIndex.evenParityIndicator`, `MultiIndex.evenParityIndicator_def`, `MultiIndex.evenParityIndicator_zero`, `MultiIndex.evenParityIndicator_two_smul`, `MultiIndex.evenParityIndicator_eq_one_iff`, `MultiIndex.evenParityIndicator_eq_zero_iff`, `MultiIndex.eq_two_smul_div_two_iff`, `MultiIndex.two_smul_degree_div_two`, `MultiIndex.degree_le_half_of_two_smul_le`: coordinatewise even-parity indicator $\chi(\alpha)$ and half-index arithmetic.
- `MultiIndex.choose_eq_prod`, `MultiIndex.factorial_sub_eq_prod_mul_factorial_sub_two_smul`, `MultiIndex.factorial_sub_div_factorial_sub_two_smul`, `MultiIndex.cast_factorial_sub_div_factorial_sub_two_smul`, `Real.crandallPoly_eq_prod_of_two_smul_le`, `Complex.crandallPoly_eq_prod_of_two_smul_le`, `Complex.continuous_crandallPoly`, `Complex.norm_crandallPoly_le_pow`: factorial product factorization, continuity, and polynomial growth bound of $P_{\alpha,\beta}$.
- `Complex.differentiableOn_tsum_of_summable_norm_pi`, `Complex.hasSum_partialDerivVec_tsum`: multivariate Weierstrass holomorphy and term-by-term multi-index partial differentiation on open subsets of `Fin d → ℂ`.
- `Complex.partialDerivVec_two_mul_integral_exp_mul_sq`: multi-index partial differentiation of weighted Gaussian transforms $2 \int_0^1 K(t) \exp(-\pi q(u) t^2)\,\mathrm{d}t$.
- `Complex.partialDerivVec_upperCrandall`, `Real.partialDerivVec_upperCrandall`: multi-index partial derivatives $\partial^\alpha G_\nu$ on the open complex cone and on $\mathbb{R}^d \setminus \{0\}$.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Kirsten 1994](https://doi.org/10.1063/1.530793), *Generalized multidimensional Epstein zeta functions*; [Elizalde 1998](https://doi.org/10.1007/s002200050472), *Multidimensional Extension of the Generalized Chowla-Selberg Formula*


### Epstein Zeta Functions, Theta–Mellin Representation, and Planar Moment Bounds

`PaperLib.NumberTheory.EpsteinZeta.EpsteinZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/EpsteinZeta.lean) · 50 public theorems · 12 definitions · 1,097 lines

Flags: 1 formalization caveat

This module develops the Epstein zeta function `ZLattice.epsteinZeta`, the lattice theta function `ZLattice.latticeTheta`, their Mellin transform pairing, universal and planar moment-ratio inequalities, the scale-invariant Epstein Lennard–Jones ratio, and Bétermin's spectral function:

1. **Lattice theta function** (`ZLattice.latticeTheta`): the Gaussian lattice sum `∑' q : L, Real.exp (-Real.pi * ‖(q : E)‖ ^ 2 * t)` on the positive imaginary ray `t > 0`, together with splitting off the origin (`latticeTheta_eq_one_add_latticeEnergy`), agreement with the real part of `TauCeti`'s `ZLattice.thetaSeries` at `i * t` (`latticeTheta_eq_re_thetaSeries`), isometric invariance (`IsIsometric.latticeTheta_eq`), strict positivity beyond `1` (`latticeTheta_gt_one`), and continuity on `(0, ∞)` (`continuousOn_latticeTheta`).
2. **Epstein zeta function** (`ZLattice.epsteinZeta`): the inverse-power lattice energy `latticeEnergy (fun r ↦ r ^ (-s)) L`, together with scaling laws (`epsteinZeta_smul`, `epsteinZeta_smul_of_pos`), isometric invariance (`IsIsometric.epsteinZeta_eq`), summability for `finrank ℝ E < s` (`summable_epsteinZeta`), positivity in positive dimension (`epsteinZeta_pos`), and strict scaling monotonicity (`strictAntiOn_epsteinZeta_smul`).
3. **Theta–Mellin representation** (`ZLattice.epsteinZeta_eq_mellin_theta`): for `finrank ℝ E < s`, `π ^ (-s / 2) * Γ(s / 2) * epsteinZeta L s` equals `∫ t in Set.Ioi 0, t ^ (s / 2 - 1) * (latticeTheta L t - 1)`.
4. **Universal and planar moment-ratio bounds**: universal `ℓᵖ` moment inequality `epsteinZeta L β ≤ epsteinZeta L s ^ (β / s)` for `finrank ℝ E < s ≤ β` (`ZLattice.epsteinZeta_rpow_le`), cusp lower bound on `planarParamLattice` (`ZLattice.two_mul_rpow_le_epsteinZeta_planarParamLattice`, `ZLattice.tendsto_epsteinZeta_planarParamLattice_atTop`), and uniform two-sided moment-ratio sandwich across all planar unit-covolume lattices (`ZLattice.exists_epsteinZeta_ratio_bounds`, `ZLattice.exists_epsteinZeta_ratio_bounds_of_finrank_eq_two`).
5. **Epstein Lennard–Jones ratio and Bétermin's spectral function** (`ZLattice.epsteinLJRatio`, `ZLattice.beterminH`): scale- and isometry-invariant Lennard–Jones ratio, Gamma recurrence form `beterminH_eq_gamma_add_one`, exact evaluations at `{3, 4, 5, 6, 7}`, and the six strict comparisons `H(α) < H(β)`.

**Main declarations**

- `ZLattice.latticeTheta`: lattice theta function `∑' q : L, exp (-π ‖q‖² t)`.
- `ZLattice.epsteinZeta`: Epstein zeta function `∑' q ∈ L \ {0}, ‖q‖ ^ (-s)`.
- `ZLattice.epsteinZeta_eq_mellin_theta`: Theta–Mellin integral representation.
- `ZLattice.epsteinZeta_rpow_le`, `ZLattice.two_mul_rpow_le_epsteinZeta_planarParamLattice`, `ZLattice.exists_epsteinZeta_ratio_bounds`: universal and uniform planar moment-ratio bounds.
- `ZLattice.epsteinLJRatio`, `ZLattice.beterminH`: Epstein Lennard–Jones ratio and Bétermin's spectral function.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Chowla & Selberg 1967](https://doi.org/10.1515/crll.1967.227.86), *On Epstein's Zeta-function*; [Bateman & Grosswald 1964](https://doi.org/10.4064/aa-9-4-365-373), *On Epstein's zeta function*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*


### Crandall--Hermite Derivative Polynomials and Gaussian Partial Derivatives

`PaperLib.NumberTheory.EpsteinZeta.GaussianDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/GaussianDeriv.lean) · 35 public theorems · 6 definitions · 1,013 lines

This module defines the one-dimensional and multivariate Crandall--Hermite derivative polynomials $P_{n,l}(x)$ and $P_{\alpha,\beta}(r)$ over $\mathbb{R}$ and $\mathbb{C}$, establishes their differential recurrence, tensor product factorization, origin evaluation, and scaling bridge to physicists' Hermite polynomials $H_n$, and derives closed-form expressions for arbitrary-order iterated derivatives of scaled Gaussians $\exp(-\pi c x^2)$ and multi-index partial derivatives $\partial^\alpha \exp(-\pi c \|r\|_2^2)$ on $\mathbb{R}^d$ and $\mathbb{C}^d$.

**Main declarations**

- `Real.crandallPoly1D`, `Complex.crandallPoly1D`, `Real.ofReal_crandallPoly1D`, `Real.crandallPoly1D_of_lt`, `Complex.crandallPoly1D_of_lt`, `Real.crandallPoly1D_zero_zero`, `Complex.crandallPoly1D_zero_zero`, `Real.crandallPoly1D_zero_right`, `Complex.crandallPoly1D_zero_right`, `Real.crandallPoly1D_zero_left`, `Complex.crandallPoly1D_zero_left`: one-dimensional Crandall--Hermite derivative polynomials and boundary evaluations.
- `Real.crandallPoly1D_succ_zero`, `Complex.crandallPoly1D_succ_zero`, `Real.hasDerivAt_crandallPoly1D`, `Complex.hasDerivAt_crandallPoly1D`, `Real.differentiable_crandallPoly1D`, `Complex.differentiable_crandallPoly1D`: differential recurrence and smoothness of $P_{n,l}$.
- `Real.physicistsHermite_eq_sum_crandallPoly1D`: Hermite polynomial expansion in terms of $P_{n,l}$.
- `Real.iteratedDeriv_exp_neg_pi_mul_sq`, `Complex.iteratedDeriv_exp_neg_pi_mul_sq`: one-dimensional $n$-th derivative of $\exp(-\pi c x^2)$.
- `Real.crandallPoly`, `Complex.crandallPoly`, `Real.ofReal_crandallPoly`, `Real.crandallPoly_eq_prod`, `Complex.crandallPoly_eq_prod`, `Real.crandallPoly_eq_zero_of_not_two_smul_le`, `Complex.crandallPoly_eq_zero_of_not_two_smul_le`, `Real.crandallPoly_zero`, `Complex.crandallPoly_zero`: multivariate Crandall--Hermite derivative polynomials, tensor factorization, and origin evaluation.
- `Real.partialDerivVec_exp_neg_pi_mul_sum_sq`, `Real.partialDerivVec_exp_neg_pi_sum_sq_div_sq`, `Real.partialDerivVec_exp_neg_pi_sum_sq_mul_sq`, `Complex.partialDerivVec_exp_neg_pi_mul_euclidSq`, `Complex.partialDerivVec_exp_neg_pi_euclidSq_div_sq`, `Complex.partialDerivVec_exp_neg_pi_euclidSq_mul_sq`: multi-index partial derivatives of scaled real and complex Gaussians.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Kirsten 1994](https://doi.org/10.1063/1.530793), *Generalized multidimensional Epstein zeta functions*; [Elizalde 1998](https://doi.org/10.1007/s002200050472), *Multidimensional Extension of the Generalized Chowla-Selberg Formula*


### Vertical Monotonicity and Montgomery's Minimal Theta Theorem

`PaperLib.NumberTheory.EpsteinZeta.MontgomeryTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/MontgomeryTheta.lean) · 2 public theorems · 5 definitions · 1,465 lines

This module proves vertical strict monotonicity along the rhombic boundary `x = 1 / 2` of the modular half fundamental domain and completes H. L. Montgomery's minimal theta theorem (1988) for unit-covolume planar Euclidean lattices under standard Lean axioms:

1. **Vertical strict monotonicity on `[Real.sqrt 3 / 2, 1]`**: grouping the `ℤ × ℤ` lattice theta series at `x = 1 / 2` into `C₃`-orbits of `(m, n) ↦ (-m - n, m)` and certifying positivity of each finite 3-term orbit derivative via a bivariate Bernstein polynomial decomposition shows that `y ↦ latticeTheta (planarParamLattice (1 / 2) y) t` is strictly increasing on `[Real.sqrt 3 / 2, 1]` for all `1 ≤ t`.
2. **Vertical strict monotonicity on `[1, ∞)`**: combining direct coordinate-series differentiation for `(2 / 3) * y ≤ t` with partial Poisson differentiation in the first coordinate for `(3 / 2) * t ≤ y` shows strict increase on `[1, ∞)` for `1 ≤ t`, and planar theta inversion `latticeTheta_planar_inv` extends vertical strict monotonicity to all `0 < t`.
3. **Global minimality and isometric rigidity**: combining Gauss reduction to `halfFundamentalDomain`, horizontal strict decrease `strictAntiOn_latticeTheta_planarParamLattice_fst`, and vertical strict increase `strictMonoOn_latticeTheta_planarParamLattice_snd` proves `latticeTheta unitTriangularLattice t ≤ latticeTheta L t` for every unit-covolume planar lattice `L` and `0 < t`, with equality only when `IsIsometric L unitTriangularLattice`.

**Main declarations**

- `ZLattice.strictMonoOn_latticeTheta_planarParamLattice_snd`: for `0 < t`, `y ↦ latticeTheta (planarParamLattice (1 / 2) y) t` is strictly monotone on `Set.Ici (Real.sqrt 3 / 2)`.
- `ZLattice.latticeTheta_unitTriangularLattice_le`: Montgomery's minimal theta inequality and isometric rigidity on `EuclideanSpace ℝ (Fin 2)` under standard Lean axioms.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [Rankin 1953](https://doi.org/10.1017/s2040618500035668), *A Minimum Problem for the Epstein Zeta-Function*


### Lower Crandall and Incomplete Bessel Partial Derivatives and Origin Limits

`PaperLib.NumberTheory.EpsteinZeta.OriginLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/OriginLimits.lean) · 14 public theorems · 0 definitions · 1,262 lines

This module establishes closed-form multi-index partial derivative identities for the real and complex lower Crandall functions $g_\nu$ and incomplete Bessel functions $G_\nu(k, \cdot)$ in terms of the multivariate Crandall--Hermite derivative polynomials $P_{\alpha,\beta}$, together with continuous origin limits of $\partial^\alpha G_\nu$, $\partial^\alpha g_\nu$, and $\partial_u^\alpha G_\nu(k, u)$ at $r = 0$ and $(k, r) = (0, 0)$.

**Main declarations**

- `Complex.partialDerivVec_lowerCrandall`, `Real.partialDerivVec_lowerCrandall`, `Complex.partialDerivVec_lowerCrandall_zero`, `Real.partialDerivVec_lowerCrandall_zero`: multi-index partial derivatives $\partial^\alpha g_\nu$ and exact origin evaluations.
- `Complex.partialDerivVec_incompleteBessel`, `Real.partialDerivVec_incompleteBessel`: multi-index partial derivatives $\partial_r^\alpha G_\nu(k, r)$ with respect to the second argument.
- `Complex.tendsto_partialDerivVec_upperCrandall_zero`, `Real.tendsto_partialDerivVec_upperCrandall_zero`, `Complex.tendsto_partialDerivVec_lowerCrandall_zero`, `Real.tendsto_partialDerivVec_lowerCrandall_zero`, `Complex.tendsto_partialDerivVec_incompleteBessel_zero_of_ne_zero`, `Complex.tendsto_partialDerivVec_incompleteBessel_zero`, `Real.tendsto_partialDerivVec_incompleteBessel_zero_of_ne_zero`, `Real.tendsto_partialDerivVec_incompleteBessel_zero`: continuous origin limits at $r = 0$ and $(k, r) = (0, 0)$.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Rademacher 1973](https://doi.org/10.1007/978-3-642-80615-5), *Topics in Analytic Number Theory*; [Kirsten 1994](https://doi.org/10.1063/1.530793), *Generalized multidimensional Epstein zeta functions*; [Elizalde 1998](https://doi.org/10.1007/s002200050472), *Multidimensional Extension of the Generalized Chowla-Selberg Formula*; [Kirsten 1991](https://doi.org/10.1063/1.529045), *Inhomogeneous multidimensional Epstein zeta functions*


### Chowla–Selberg Fourier–Bessel Expansion for the 2D Epstein Zeta Function

`PaperLib.NumberTheory.EpsteinZeta.PlanarChowlaSelberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/PlanarChowlaSelberg.lean) · 6 public theorems · 0 definitions · 1,007 lines

This module establishes an exponential comparison bound for `Real.besselK`, proves the Chowla–Selberg Fourier–Bessel expansion of `UpperHalfPlane.epsteinZeta` for real exponents `1 < s`, and computes the termwise horizontal partial derivative $\partial_x \zeta(s, x + iy)$ by uniform convergence on `ℝ`.

**Main declarations**

- `Real.besselK_le_exp_mul`: exponential comparison bound for `Real.besselK` on `[c, ∞)`.
- `UpperHalfPlane.summable_epsteinZeta_chowlaSelberg`: absolute summability of the Chowla–Selberg Fourier–Bessel series for `1 < s` and `z : ℍ`.
- `UpperHalfPlane.epsteinZeta_chowlaSelberg`: the Chowla–Selberg Fourier–Bessel expansion for `1 < s` and `z : ℍ`.
- `UpperHalfPlane.summable_deriv_re_epsteinZeta_chowlaSelberg`: absolute summability of the differentiated Chowla–Selberg series in `Re z`.
- `UpperHalfPlane.hasDerivAt_epsteinZeta_re_chowlaSelberg`, `UpperHalfPlane.deriv_re_epsteinZeta_chowlaSelberg`: horizontal derivative formula for `x ↦ ζ(s, x + iy)` via the Chowla–Selberg expansion.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Rademacher 1973](https://doi.org/10.1007/978-3-642-80615-5), *Topics in Analytic Number Theory*; [Chowla & Selberg 1967](https://doi.org/10.1515/crll.1967.227.86), *On Epstein's Zeta-function*; [Gross 1978](https://doi.org/10.1007/bf01390273), *On the periods of abelian integrals and a formula of Chowla and Selberg*; [Bateman & Grosswald 1964](https://doi.org/10.4064/aa-9-4-365-373), *On Epstein's zeta function*


### Planar Extremal Lattices: Montgomery and Bétermin Theorems

`PaperLib.NumberTheory.EpsteinZeta.PlanarExtremals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/PlanarExtremals.lean) · 35 public theorems · 4 definitions · 1,393 lines

Flags: 1 formalization caveat

This module formalizes Montgomery's minimal theta theorem (1988), Bétermin's planar Lennard–Jones extremal theorem (2016), their unconditional consequences for the planar Epstein zeta function and generalized Lennard–Jones potentials, and unconditional base-case separation and hypothesis-sharpness results under standard Lean axioms:

1. **Base-case separation and sharpness under standard Lean axioms**: `latticeTheta unitTriangularLattice 10 < latticeTheta (stdUnitLattice 2) 10`; necessity of unit covolume via `2 • unitTriangularLattice` (`covolume = 4`); necessity of `2 < β` via ray divergence at `β = 1`, dyadic-block divergence for `β ≤ 2`, and Mellin divergence via `latticeTheta_poisson`.
2. **Optimal scaling under standard Lean axioms** (`ZLattice.planarLJOptScale`): exact unique minimum of `l ↦ latticeEnergy (fun r ↦ a * r ^ (-α) - b * r ^ (-β)) (l • L)` at `planarLJOptScale a b α β L` with explicit closed-form minimum via weighted AM–GM.
3. **Montgomery's minimal theta theorem and Epstein zeta minimality under standard Lean axioms**: `ZLattice.montgomery_minimal_theta`, uniqueness equivalences, general `2`-dimensional transport, and minimal `epsteinZeta` (unit-covolume and general `covolume`-normalized).
4. **Bétermin's planar Lennard–Jones extremal theorem and consequences under standard Lean axioms**: `ZLattice.betermin_planar_lennardJonesRatio_ge`, full-lattice similarity rigidity for `epsteinLJRatio`, global minimality of `(planarLJOptScale a b α β unitTriangularLattice) • unitTriangularLattice`, minimality of `planarLJOptScale`, and the six explicit pairs `(4, 3), (5, 3), (6, 3), (5, 4), (6, 4), (7, 3)`.

**Main declarations**

- `ZLattice.latticeTheta_smul`, `ZLattice.latticeTheta_unitTriangularLattice_ten_lt_stdUnitLattice`
- `ZLattice.covolume_two_smul_unitTriangularLattice`, `ZLattice.not_isUnitCovolume_two_smul_unitTriangularLattice`, `ZLattice.latticeTheta_two_smul_unitTriangularLattice_lt`, `ZLattice.epsteinZeta_two_smul_unitTriangularLattice_lt`, `ZLattice.epsteinLJRatio_two_smul_unitTriangularLattice_eq`, `ZLattice.not_isIsometric_two_smul_unitTriangularLattice`
- `ZLattice.not_summable_ray_epsteinZeta_one`, `ZLattice.not_summable_epsteinZeta_one_of_nontrivial`, `ZLattice.not_summable_epsteinZeta_of_le_two`, `ZLattice.not_integrableOn_mellin_latticeTheta_of_le_two`
- `ZLattice.planarLJOptScale`, `ZLattice.planarLJOptScale_def`, `ZLattice.planarLJOptScale_pos`, `ZLattice.IsIsometric.planarLJOptScale_eq`, `ZLattice.planarLJOptScale_smul`, `ZLattice.latticeEnergy_lennardJones_smul_ge`
- `ZLattice.montgomery_minimal_theta`, `ZLattice.betermin_planar_lennardJonesRatio_ge`
- `ZLattice.montgomery_minimal_theta_iff`, `ZLattice.montgomery_minimal_theta_of_finrank_eq_two`, `ZLattice.montgomery_epsteinZeta_ge`, `ZLattice.montgomery_epsteinZeta_ge_of_finrank_eq_two`, `ZLattice.montgomery_epsteinZeta_covolume_ge`, `ZLattice.betermin_planar_lennardJonesRatio_ge_iff`, `ZLattice.betermin_planar_lennardJonesRatio_ge_of_finrank_eq_two`, `ZLattice.betermin_planar_lennardJonesRatio_ge_full`, `ZLattice.betermin_planar_optScale_ge`, `ZLattice.betermin_planar_optScale_ge_of_finrank_eq_two`, `ZLattice.betermin_planar_lennardJones_ge`, `ZLattice.betermin_planar_lennardJones_ge_of_finrank_eq_two`, `ZLattice.betermin_planar_lennardJones_opt_scaling`, `ZLattice.betermin_planar_lennardJones_opt_scaling_of_finrank_eq_two`, `ZLattice.betermin_planar_explicit_exponents`, `ZLattice.betermin_planar_explicit_exponents_of_finrank_eq_two`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [E & Li 2008](https://doi.org/10.1007/s00220-008-0586-2), *On the Crystallization of 2D Hexagonal Lattices*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Rankin 1953](https://doi.org/10.1017/s2040618500035668), *A Minimum Problem for the Epstein Zeta-Function*; [Cassels 1959](https://doi.org/10.1017/s2040618500033906), *On a problem of Rankin about the Epstein zeta-function*


### Planar Shifted and Charged Theta Functions, Symplectic Self-Duality, and Circumcenters

`PaperLib.NumberTheory.EpsteinZeta.PlanarShiftedTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/PlanarShiftedTheta.lean) · 57 public theorems · 11 definitions · 850 lines

This module develops the one-dimensional shifted classical Jacobi theta function, symplectic self-duality for two-dimensional unit-covolume parametrized lattices, parametrized planar shifted and cosine-charged theta functions with their Poisson summation duality and iterated one-dimensional factorization, and fundamental-triangle circumcenter coordinates:

1. **1D shifted classical Jacobi theta (`Real.shiftedJacobiTheta`)**: the shifted Gaussian sum `∑_{k ∈ ℤ} exp (-π t (k + β)²)` with nonnegativity, `β = 0` reduction to `Real.jacobiTheta₃`, evenness, integer periodicity, summability and strict positivity for `t > 0`, Poisson summation duality with `Real.jacobiTheta₂Cos`, and differentiability with respect to the shift `β`.
2. **Planar symplectic form and 90-degree rotation (`ZLattice.planarSymplecticForm`, `ZLattice.planarRot90`)**: the alternating bilinear form `u 0 * v 1 - u 1 * v 0` on `ℝ²`, its realization via the linear isometry `planarRot90`, evaluation in `planarParamBasis`, and the exact self-symplectic duality `dual (planarParamLattice x y) = planarRot90 '' planarParamLattice x y`.
3. **Planar quadratic form, shifted theta, and charged theta (`ZLattice.planarQuadForm`, `ZLattice.planarParamShiftVec`, `ZLattice.planarShiftedTheta`, `ZLattice.planarChargedTheta`)**: explicit coordinate formulas matching `shiftedLatticeTheta` and `modulatedLatticeTheta` on `planarParamLattice x y`, complex exponential representation, Poisson summation duality between `planarShiftedTheta` and `planarChargedTheta`, and iterated factorization into `Real.shiftedJacobiTheta`.
4. **Fundamental-triangle circumcenters (`ZLattice.planarTriangleCircumcenterCoords`, `ZLattice.hexagonalCircumcenter`)**: explicit lattice coordinates of the circumcenter of the fundamental triangle `(0, v₁, v₂)`, specialization to the square and hexagonal lattices, equal squared distances to `0`, `v₁`, and `v₂`, and identification of the hexagonal circumcenter theta sum with `shiftedLatticeTheta unitTriangularLattice hexagonalCircumcenter`.

**Main declarations**

- `Real.shiftedJacobiTheta`: one-dimensional shifted classical Jacobi theta function.
- `Real.shiftedJacobiTheta_eq_rpow_mul_jacobiTheta₂Cos`: 1D Poisson summation duality with `Real.jacobiTheta₂Cos`.
- `ZLattice.planarSymplecticForm`, `ZLattice.planarRot90`: planar symplectic form and 90-degree rotation linear isometry.
- `ZLattice.dual_planarParamLattice`: dual of `planarParamLattice x y` equals its 90-degree rotation.
- `ZLattice.planarQuadForm`, `ZLattice.planarParamShiftVec`, `ZLattice.planarShiftedTheta`, `ZLattice.planarChargedTheta`: coordinate planar shifted and charged theta functions.
- `ZLattice.planarShiftedTheta_eq_inv_mul_planarChargedTheta`, `ZLattice.planarShiftedTheta_eq_tsum_shiftedJacobiTheta`: planar Poisson summation and iterated 1D theta factorization.
- `ZLattice.planarTriangleCircumcenterCoords`, `ZLattice.hexagonalCircumcenter`: circumcenter coordinates of fundamental triangles and the hexagonal circumcenter.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Rademacher 1973](https://doi.org/10.1007/978-3-642-80615-5), *Topics in Analytic Number Theory*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Kirsten 1991](https://doi.org/10.1063/1.529045), *Inhomogeneous multidimensional Epstein zeta functions*


### Planar Theta Self-Duality and Shifted Poisson Summation

`PaperLib.NumberTheory.EpsteinZeta.PlanarThetaDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/PlanarThetaDuality.lean) · 10 public theorems · 6 definitions · 427 lines

This module develops the self-duality and coordinate theta series expansions for unit-covolume planar Euclidean lattices:

1. **Planar unit-covolume self-duality and theta inversion**: every `planarParamLattice x y` (`0 < y`), and hence every unit-covolume lattice `L` in `EuclideanSpace ℝ (Fin 2)`, is isometric to its dual `ZLattice.dual L` via a quarter-turn rotation, yielding the self-dual functional equation `latticeTheta L t = t⁻¹ * latticeTheta L t⁻¹` for all `0 < t`.
2. **Coordinate series and shifted 1D Poisson summation**: explicit `ℤ × ℤ` Gaussian series for `latticeTheta (planarParamLattice x y) t`, row decomposition via `shiftedPlanarTheta`, and the one-dimensional Fourier cosine expansion of `shiftedPlanarTheta α u`.

**Main declarations**

- `ZLattice.isIsometric_dual_planarParamLattice`: `planarParamLattice x y` is isometric to its dual for `0 < y`.
- `ZLattice.isIsometric_dual_of_isUnitCovolume_planar`: every unit-covolume lattice in `EuclideanSpace ℝ (Fin 2)` is isometric to its dual.
- `ZLattice.latticeTheta_planar_inv`: self-dual theta functional equation `latticeTheta L t = t⁻¹ * latticeTheta L t⁻¹` for unit-covolume planar lattices.
- `ZLattice.latticeTheta_planarParamLattice_eq_tsum`: coordinate `ℤ × ℤ` series formula for `latticeTheta (planarParamLattice x y) t`.
- `ZLattice.summable_planarTheta_prod`: unconditional summability of the coordinate `ℤ × ℤ` planar Gaussian series for `0 < y` and `0 < t`.
- `ZLattice.shiftedPlanarTheta`: one-dimensional shifted Gaussian theta series `∑' m : ℤ, Real.exp (-Real.pi * α * (m + u) ^ 2)`.
- `ZLattice.planarTheta_eq_shiftedPlanarTheta_sum`: row decomposition of `latticeTheta (planarParamLattice x y) t` into `shiftedPlanarTheta (t / y)` values.
- `ZLattice.shiftedPlanarTheta_eq_fourier`: one-dimensional Poisson cosine expansion of `shiftedPlanarTheta α u` for `0 < α`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Kirsten 1991](https://doi.org/10.1063/1.529045), *Inhomogeneous multidimensional Epstein zeta functions*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*


### Horizontal Monotonicity of Planar Lattice Theta Functions

`PaperLib.NumberTheory.EpsteinZeta.PlanarThetaHorizontal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/PlanarThetaHorizontal.lean) · 1 public theorems · 3 definitions · 1,185 lines

This module proves the horizontal strict monotonicity step of H. L. Montgomery's minimal theta theorem (1988): for every `Real.sqrt 3 / 2 ≤ y` and `0 < t`, the parameterized planar lattice theta function `x ↦ latticeTheta (planarParamLattice x y) t` is strictly antitone across `[0, 1 / 2]`.

**Main declarations**

- `ZLattice.strictAntiOn_latticeTheta_planarParamLattice_fst`: for `Real.sqrt 3 / 2 ≤ y` and `0 < t`, `x ↦ latticeTheta (planarParamLattice x y) t` is strictly antitone on `Set.Icc 0 (1 / 2)`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*


### Radial Decay Profiles and Lattice Energies

`PaperLib.NumberTheory.EpsteinZeta.RadialEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/RadialEnergy.lean) · 38 public theorems · 3 definitions · 598 lines

This module establishes the radial-sum foundations for Epstein zeta functions and lattice energies:

1. **Radial decay predicates** (`ZLattice.HasRadialDecay`, `ZLattice.HasNonnegRadialDecay`): asymptotic bounds `ρ r = O(r ^ (-d - η))` (`η > 0`) as `r → ∞` and nonnegativity on `(0, ∞)`, satisfied by inverse powers `r ↦ r ^ (-s)` (`s > d`) and Gaussians `r ↦ exp (-c * r ^ 2)` (`c > 0`), and closed under addition, subtraction, negation, scalar multiplication, positive argument rescaling, and dimension monotonicity.
2. **Lattice energies** (`ZLattice.latticeEnergy`): the sum `∑' q : {q : L // q ≠ 0}, ρ ‖(q : E)‖` for a discrete finite-rank `ℤ`-submodule `L` with `Module.finrank ℤ L ≤ d`, together with summability (`HasRadialDecay.summable_latticeEnergy`), linearity, positivity, monotonicity, isometry invariance (`IsIsometric.latticeEnergy_eq`), and lattice-scaling formula (`latticeEnergy_smul_lattice`).
3. **Scaling continuity, monotonicity, and limits**: for `l ∈ (0, ∞)`, the scaled energy `l ↦ latticeEnergy ρ (l • L)` is continuous, strictly antitone on `(0, ∞)` (when `L` is nontrivial and `ρ` is strictly decreasing), tends to `0` as `l → ∞`, and tends to `+∞` as `l → 0⁺` (for both singular and bounded strictly decreasing nonnegative potentials).

**Main declarations**

- `ZLattice.HasRadialDecay`, `ZLattice.HasNonnegRadialDecay`: radial decay conditions.
- `ZLattice.latticeEnergy`: lattice sum `∑' q : {q : L // q ≠ 0}, ρ ‖(q : E)‖`.
- `ZLattice.HasRadialDecay.summable_latticeEnergy`: summability for discrete finite-rank lattices.
- `ZLattice.IsIsometric.latticeEnergy_eq`, `ZLattice.latticeEnergy_smul_lattice`: invariance and scaling laws.
- `ZLattice.strictAntiOn_latticeEnergy_smul`, `ZLattice.continuousOn_latticeEnergy_smul`, `ZLattice.tendsto_latticeEnergy_smul_atTop`, `ZLattice.tendsto_latticeEnergy_smul_nhdsGT_zero`: regularity, monotonicity, and asymptotic limits in the lattice scale parameter.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*; [Cohn, Kumar, Miller et al. 2022](https://doi.org/10.4007/annals.2022.196.3.3), *Universal optimality of the E₈ and Leech lattices and interpolation formulas*


### Rectangular Epstein Zeta Functions

`PaperLib.NumberTheory.EpsteinZeta.Rectangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/Rectangular.lean) · 59 public theorems · 6 definitions · 1,181 lines

Flags: 2 formalization caveats

This module develops the analytic theory of the Epstein zeta function associated to the unimodular rectangular binary quadratic form $$Q_a(\xi_1, \xi_2) = a^2 \xi_1^2 + a^{-2} \xi_2^2 \quad (a > 0, (\xi_1, \xi_2) \in \mathbb{Z}^2),$$ following (`\label{sec:epstein-zeta}`):

1. **Quadratic form and rectangular theta kernel**: `rectQuadForm` and its positivity, symmetry, and uniform Euclidean lower bound; the rectangular theta kernel $\Theta_a(t) = \theta(i a^2 t)\,\theta(i a^{-2} t)$ (`rectTheta`), its Poisson inversion law $\Theta_a(1/t) = t\,\Theta_a(t)$, continuity on $(0, \infty)$, rapid decay of $\Theta_a(t) - 1$ at $+\infty$, lattice exponential series, and packaging as a self-dual `WeakFEPair ℂ` (`rectFEPair`).
2. **Meromorphic continuation, Dirichlet series, and functional equation**: the completed Epstein zeta function `completedRectEpstein` (defined via `WeakFEPair.Λ`), the branch-free uncompleted function `rectEpsteinZeta` (defined via `WeakFEPair.Λ₀` and `Complex.Gamma⁻¹` so that it is directly holomorphic on $\mathbb{C} \setminus \{1\}$, including at $s = 0$ where $Z_a(0) = -1$), the functional-equation factor `epsteinFuncEqFactor`, absolute convergence of the lattice Dirichlet series for $\mathrm{Re}(s) > 1$, Mellin and Dirichlet series identities, meromorphicity, simple pole of residue $\pi$ at $s = 1$, trivial zeros at negative integers, and the pointwise functional equation with explicit totalization guards.
3. **Real-axis behavior and negative-axis witnesses**: real-valuedness, strict positivity, and termwise differentiation of $Z_a(\sigma)$ on $(1, \infty)$, together with the concrete values $\chi(5/2) = \frac{16}{9}\pi^4 > 1$, $Z_a(-3/2) > 0$, $Z_a(0) = -1$, and non-differentiability at $s = 1$.

**Main declarations**

- `EpsteinZeta.rectQuadForm`, `EpsteinZeta.rectQuadForm_pos`, `EpsteinZeta.rectQuadForm_inv_swap`, `EpsteinZeta.min_sq_inv_sq_mul_le_rectQuadForm`: unimodular rectangular binary quadratic form.
- `EpsteinZeta.rectTheta`, `EpsteinZeta.rectTheta_inv`, `EpsteinZeta.rectTheta_continuousOn_Ioi`, `EpsteinZeta.rectTheta_sub_one_isBigO_atTop`, `EpsteinZeta.hasSum_rectTheta_sub_one`, `EpsteinZeta.rectFEPair`: rectangular theta kernel and self-dual `WeakFEPair`.
- `EpsteinZeta.completedRectEpstein`, `EpsteinZeta.rectEpsteinZeta`, `EpsteinZeta.epsteinFuncEqFactor`, `EpsteinZeta.rectEpsteinZeta_inv`: completed and uncompleted rectangular Epstein zeta functions and functional-equation factor.
- `EpsteinZeta.summable_rectEpsteinZeta_real`, `EpsteinZeta.summable_rectEpsteinZeta_term`, `EpsteinZeta.completedRectEpstein_eq_mellin`, `EpsteinZeta.rectEpsteinZeta_eq_tsum`: convergence, Mellin transform, and Dirichlet series representation for $\mathrm{Re}(s) > 1$.
- `EpsteinZeta.completedRectEpstein_one_sub`, `EpsteinZeta.rectEpsteinZeta_functional_equation`, `EpsteinZeta.epsteinFuncEqFactor_mul_one_sub`: functional equations and reflection involution.
- `EpsteinZeta.meromorphic_rectEpsteinZeta`, `EpsteinZeta.differentiableAt_rectEpsteinZeta`, `EpsteinZeta.rectEpsteinZeta_zero`, `EpsteinZeta.rectEpsteinZeta_neg_nat_succ`, `EpsteinZeta.tendsto_sub_one_mul_rectEpsteinZeta`, `EpsteinZeta.not_differentiableAt_rectEpsteinZeta_one`: analytic structure, pole, and zeros.
- `EpsteinZeta.rectEpsteinZeta_ofReal_eq_tsum`, `EpsteinZeta.rectEpsteinZeta_ofReal_im_zero`, `EpsteinZeta.rectEpsteinZeta_re_pos`, `EpsteinZeta.summable_log_mul_rectQuadForm_rpow`, `EpsteinZeta.hasDerivAt_rectEpsteinZeta_ofReal`: real-axis positivity and derivative.
- `EpsteinZeta.epsteinFuncEqFactor_five_halves`, `EpsteinZeta.one_lt_re_epsteinFuncEqFactor_five_halves`, `EpsteinZeta.rectEpsteinZeta_neg_three_halves_pos`, `EpsteinZeta.rectEpsteinZeta_neg_three_halves_im_zero`: concrete special-value witnesses.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Rademacher 1973](https://doi.org/10.1007/978-3-642-80615-5), *Topics in Analytic Number Theory*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*; [Chowla & Selberg 1967](https://doi.org/10.1515/crll.1967.227.86), *On Epstein's Zeta-function*; [Ennola 1964](https://doi.org/10.1017/s0305004100038330), *On a problem about the Epstein zeta-function*


### Shifted and Modulated Lattice Theta Functions, Poisson Summation, and Torus Heat Kernels

`PaperLib.NumberTheory.EpsteinZeta.ShiftedTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/ShiftedTheta.lean) · 43 public theorems · 6 definitions · 815 lines

Flags: 2 formalization caveats

This module develops shifted and modulated Gaussian lattice theta functions on Euclidean lattices `L : Submodule ℤ E`, their Poisson summation duality, global extrema over the quotient torus, the flat-torus heat kernel, and general shifted lattice potential sums:

1. **Shifted lattice theta function** (`ZLattice.shiftedLatticeTheta`): the translated Gaussian sum `θ_L(z; α) = ∑_{q ∈ L} exp (-π α ‖q + z‖²)`, with lattice periodicity (`shiftedLatticeTheta_add_mem`, `shiftedLatticeTheta_mem_add`), evenness (`shiftedLatticeTheta_neg`), summability (`summable_shiftedLatticeTheta`), strict positivity (`shiftedLatticeTheta_pos`), linear-isometry equivariance (`IsIsometric.shiftedLatticeTheta_eq`), and scaling (`shiftedLatticeTheta_smul`).
2. **Modulated lattice theta function** (`ZLattice.modulatedLatticeTheta`): the cosine-modulated Fourier dual sum `∑_{q ∈ L} exp (-π α ‖q‖²) cos (2 π ⟪q, z⟫)`, together with complex exponential identification (`ofReal_modulatedLatticeTheta`), domination by `latticeTheta` (`modulatedLatticeTheta_le_latticeTheta`), and continuity in `z` (`continuous_modulatedLatticeTheta`).
3. **Shifted Poisson summation** (`ZLattice.shiftedLatticeTheta_poisson`): for every full discrete lattice `L` in a `d`-dimensional real inner product space, `z : E`, and `α > 0`, `shiftedLatticeTheta L z α` equals `(covolume L)⁻¹ * α ^ (-d / 2) * modulatedLatticeTheta (dual L) z α⁻¹`. As immediate consequences, `z ↦ shiftedLatticeTheta L z α` is continuous and attains its global maximum at `0`.
4. **Global extremal values** (`ZLattice.shiftedLatticeThetaMin`, `ZLattice.shiftedLatticeThetaMax`): global infimum and supremum over `E`, showing that the maximum equals `latticeTheta L α`, the minimum is attained and strictly positive via compactness of a fundamental parallelepiped, and both extrema are invariant under `ZLattice.IsIsometric` and transform homogeneously under nonzero lattice scaling.
5. **Flat-torus heat kernel** (`ZLattice.flatTorusHeatKernel`): the spectral expansion `K_{E/L}(z, t) = modulatedLatticeTheta (dual L) z (4 π t)`, its Poisson summation equivalence with `shiftedLatticeTheta L z (1 / (4 π t))`, and strict positivity for `t > 0`.
6. **Shifted potential sums** (`ZLattice.shiftedPotentialSum`): general shifted lattice sums `∑_{q ∈ L} p (‖q + z‖²)` with periodicity, Gaussian specialization, and linear-isometry equivariance.

**Main declarations**

- `ZLattice.shiftedLatticeTheta`: shifted Gaussian lattice theta function.
- `ZLattice.modulatedLatticeTheta`: cosine-modulated dual lattice theta function.
- `ZLattice.shiftedLatticeTheta_poisson`: shifted Poisson summation formula.
- `ZLattice.shiftedLatticeThetaMin`, `ZLattice.shiftedLatticeThetaMax`: global extrema over `E`, with attainment (`ZLattice.exists_isMinOn_shiftedLatticeTheta`) and isometric invariance.
- `ZLattice.flatTorusHeatKernel`: heat kernel on the flat torus `E / L`.
- `ZLattice.shiftedPotentialSum`: general shifted potential sum over a lattice.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Kirsten 1991](https://doi.org/10.1063/1.529045), *Inhomogeneous multidimensional Epstein zeta functions*; [Montgomery 1988](https://doi.org/10.1017/s0017089500007047), *Minimal theta functions*; [Terras 1973](https://doi.org/10.1090/s0002-9947-1973-0323735-6), *Bessel series expansions of the Epstein zeta function and the functional equation*


### Lorenz--Hardy Square-Lattice Epstein Zeta Factorization

`PaperLib.NumberTheory.EpsteinZeta.SquareLatticeZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/SquareLatticeZeta.lean) · 6 public theorems · 2 definitions · 280 lines

Arithmetic-analytic factorization of the two-dimensional square-lattice Epstein zeta series at the origin into four times the product of the Riemann zeta function $\zeta(s)$ and the Dirichlet beta function $\beta(s) = L(s, \chi_4)$, combining `PaperLib.GaussianInt.twoSquaresCount_eq_four_mul_sum_divisors` with Dirichlet $L$-series convolution.

**Main declarations**

- `SquareLattice.summable_epsteinZeta_origin`: absolute convergence of $\sum_{(m, n) \neq (0, 0)} (m^2 + n^2)^{-s}$ on the half-plane $\mathrm{Re}(s) > 1$.
- `SquareLattice.epsteinZeta_origin_eq_four_mul_riemannZeta_mul_dirichletBeta`: **Lorenz--Hardy Factorization** $\sum_{(m, n) \neq (0, 0)} (m^2 + n^2)^{-s} = 4\,\zeta(s)\,\beta(s)$ for $\mathrm{Re}(s) > 1$.
- `SquareLattice.summable_real_epsteinZeta_origin`: summability of the real square-lattice Epstein zeta series $\sum_{(m, n) \neq (0, 0)} (m^2 + n^2)^{-\sigma}$ for real $\sigma > 1$.
- `SquareLattice.real_epsteinZeta_origin_eq`: real-valued Lorenz--Hardy factorization $\sum_{(m, n) \neq (0, 0)} (m^2 + n^2)^{-\sigma} = 4\,\mathrm{Re}\,\zeta(\sigma)\, \mathrm{Re}\,\beta(\sigma)$ for real $\sigma > 1$.
- `SquareLattice.epsteinZeta_origin_three_eq`, `SquareLattice.real_epsteinZeta_origin_three_eq`: complex and real specializations at $s = 3 / 2$ ($\nu = 3$).

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Bateman & Grosswald 1964](https://doi.org/10.4064/aa-9-4-365-373), *On Epstein's zeta function*; [Zucker 1975](https://doi.org/10.1088/0305-4470/8/11/008), *Madelung constants and lattice sums for invariant cubic lattice complexes and certain tetragonal structures*


### Universal Optimality of `E₈` and the Leech Lattice

`PaperLib.NumberTheory.EpsteinZeta.UniversalOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/UniversalOptimality.lean) · 61 public theorems · 7 definitions · 1,409 lines

Flags: **1 megatheorem** (stated, not proved) · 26 results depend on megatheorems

This module constructs canonical unit-covolume Euclidean models of the `E₈` root lattice in `EuclideanSpace ℝ (Fin 8)` and the Leech lattice `Λ₂₄` in `EuclideanSpace ℝ (Fin 24)`, proves unconditional structural, Poisson-self-duality, Bernstein-lifting, and hypothesis-sharpness results under standard Lean axioms, records the general super-extremal even unimodular Gaussian universal optimality theorem as a single canonical `PaperLib` megatheorem, and derives universal optimality of `E₈` and `Λ₂₄` together with their consequences for periodic Gaussian energies, lattice theta functions, and periodic and lattice Epstein zeta functions:

1. **Canonical Euclidean models and sharpness under standard Lean axioms**: `ZLattice.e8UnitLattice` and `ZLattice.leechUnitLattice` transported by linear isometry from the `TauCeti` real models of `typeE₈RootLattice` and `leechLattice`; evenness, unimodularity, unit covolume, self-dual Poisson summation, minimum nonzero squared norms `2` and `4` (hence non-isometry with `ℤ⁸` and `ℤ²⁴`), nonnegative radial decay of `r ↦ (r ^ 2) ^ (-s / 2)` for `d < s`, unit-covolume sharpness on `2 • e8UnitLattice` and `2 • leechUnitLattice`, and evenness/minimum-norm sharpness on `stdUnitLattice 8` and `PaperLib.EpsteinZeta.e8CubedUnitLattice`.
2. **Bernstein lifting under standard Lean axioms**: `PaperLib.EpsteinZeta.universally_optimal_of_gaussian_universally_optimal` (Cohn–Kumar 2007, Proposition 9.3), lifting Gaussian universal optimality with rigidity for all `t > 0` to all completely monotone potentials on `(0, ∞)` with `d`-dimensional radial decay via the open-half-line Hausdorff–Bernstein–Widder theorem and Tonelli's theorem.
3. **Single canonical megatheorem**: `PaperLib.EpsteinZeta.even_unimodular_superextremal_gaussian_universally_optimal`, asserting Gaussian universal optimality with rigidity for every positive-dimensional even unimodular lattice `L₀` whose minimum nonzero squared norm satisfies `(finrank ℝ E + 8) / 8 ≤ ‖q‖ ^ 2`.
4. **`@[megatheorem_corollary]` consequences**: `ZLattice.ckmrv_e8_universally_optimal` and `ZLattice.ckmrv_leech_universally_optimal`, full equality-rigidity equivalences, transport to arbitrary `8`- and `24`-dimensional real inner product spaces, single-coset unit-covolume lattice specializations, minimal periodic Gaussian energies and lattice theta functions, and minimal periodic and lattice Epstein zeta functions for all `s > 8` and `s > 24`.

**Megatheorems (literature results taken as axioms)**

- `even_unimodular_superextremal_gaussian_universally_optimal` — Gaussian Universal Optimality of Super-Extremal Even Unimodular Lattices [Cohn, Kumar, Miller et al. 2022; Conway & Sloane 1999; Serre 1973]

**Main declarations**

- `ZLattice.e8UnitLattice`, `ZLattice.isIsometric_e8UnitLattice_realModel`, `ZLattice.isEven_e8UnitLattice`, `ZLattice.isUnimodular_e8UnitLattice`, `ZLattice.dual_e8UnitLattice`, `ZLattice.isUnitCovolume_e8UnitLattice`, `ZLattice.two_le_norm_sq_of_mem_e8UnitLattice`, `ZLattice.not_isIsometric_e8UnitLattice_stdUnitLattice`
- `ZLattice.leechUnitLattice`, `ZLattice.isIsometric_leechUnitLattice_realModel`, `ZLattice.isEven_leechUnitLattice`, `ZLattice.isUnimodular_leechUnitLattice`, `ZLattice.dual_leechUnitLattice`, `ZLattice.isUnitCovolume_leechUnitLattice`, `ZLattice.four_le_norm_sq_of_mem_leechUnitLattice`, `ZLattice.not_isIsometric_leechUnitLattice_stdUnitLattice`
- `ZLattice.latticeTheta_e8UnitLattice_poisson`, `ZLattice.latticeTheta_leechUnitLattice_poisson`, `ZLattice.gaussianTheta_e8UnitLattice_poisson`, `ZLattice.gaussianTheta_leechUnitLattice_poisson`
- `ZLattice.hasNonnegRadialDecay_rpow_neg_half_sq`, `ZLattice.covolume_two_smul_e8UnitLattice`, `ZLattice.covolume_two_smul_leechUnitLattice`, `ZLattice.latticeTheta_two_smul_e8UnitLattice_lt`, `ZLattice.epsteinZeta_two_smul_e8UnitLattice_lt`, `ZLattice.latticeTheta_two_smul_leechUnitLattice_lt`, `ZLattice.epsteinZeta_two_smul_leechUnitLattice_lt`
- `PaperLib.EpsteinZeta.universally_optimal_of_gaussian_universally_optimal`, `PaperLib.EpsteinZeta.even_unimodular_superextremal_gaussian_universally_optimal`, `PaperLib.EpsteinZeta.e8CubedUnitLattice`, `PaperLib.EpsteinZeta.isEven_e8CubedUnitLattice`, `PaperLib.EpsteinZeta.isUnimodular_e8CubedUnitLattice`, `PaperLib.EpsteinZeta.exists_norm_sq_eq_two_e8CubedUnitLattice`, `PaperLib.EpsteinZeta.exists_latticeTheta_leechUnitLattice_lt_e8CubedUnitLattice`, `PaperLib.EpsteinZeta.exists_latticeTheta_e8UnitLattice_lt_stdUnitLattice`
- `ZLattice.ckmrv_e8_universally_optimal`, `ZLattice.ckmrv_leech_universally_optimal`
- `ZLattice.ckmrv_e8_universally_optimal_iff`, `ZLattice.ckmrv_leech_universally_optimal_iff`, `ZLattice.ckmrv_e8_universally_optimal_of_finrank_eq_eight`, `ZLattice.ckmrv_leech_universally_optimal_of_finrank_eq_twentyFour`, `ZLattice.ckmrv_e8_lattice_le`, `ZLattice.ckmrv_leech_lattice_le`, `ZLattice.ckmrv_e8_periodic_gaussian_ge`, `ZLattice.ckmrv_e8_latticeTheta_ge`, `ZLattice.ckmrv_e8_latticeTheta_ge_of_finrank_eq_eight`, `ZLattice.ckmrv_leech_periodic_gaussian_ge`, `ZLattice.ckmrv_leech_latticeTheta_ge`, `ZLattice.ckmrv_leech_latticeTheta_ge_of_finrank_eq_twentyFour`, `ZLattice.ckmrv_e8_periodicEpsteinZeta_ge`, `ZLattice.ckmrv_e8_epsteinZeta_ge`, `ZLattice.ckmrv_e8_epsteinZeta_ge_of_finrank_eq_eight`, `ZLattice.ckmrv_leech_periodicEpsteinZeta_ge`, `ZLattice.ckmrv_leech_epsteinZeta_ge`, `ZLattice.ckmrv_leech_epsteinZeta_ge_of_finrank_eq_twentyFour`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Cohn & Kumar 2006](https://doi.org/10.1090/s0894-0347-06-00546-7), *Universally optimal distribution of points on spheres*; [Widder 1941](https://mathlib.bib/widder1941), *The Laplace Transform*; [Cohn, Kumar, Miller et al. 2022](https://doi.org/10.4007/annals.2022.196.3.3), *Universal optimality of the E₈ and Leech lattices and interpolation formulas*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Viazovska 2017](https://doi.org/10.4007/annals.2017.185.3.7), *The sphere packing problem in dimension 8*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Real-Analytic 2D Epstein Zeta Function and Modular Symmetry

`PaperLib.NumberTheory.EpsteinZeta.UpperHalfPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EpsteinZeta/UpperHalfPlane.lean) · 30 public theorems · 2 definitions · 1,010 lines

This module develops the real-analytic two-dimensional Epstein zeta function on the upper half plane `ℍ`: $$\zeta(s, z) = \sum_{(m, n) \in \mathbb{Z}^2 \setminus \{(0, 0)\}} \frac{(\mathrm{Im} z)^s}{|m z + n|^{2s}}$$ for real exponents `1 < s`. We establish absolute convergence, positivity, continuity, invariance under `SL(2, ℤ)` and the reflection `UpperHalfPlane.J` ($z \mapsto -\overline{z}$), reduction to the reflection fundamental domain `UpperHalfPlane.halfFundDom`, and differentiability on the upper half plane with vanishing boundary partial derivatives at `i` and `(1 + i√3)/2`.

**Main declarations**

- `UpperHalfPlane.epsteinZeta`, `UpperHalfPlane.epsteinZeta_def`, `UpperHalfPlane.summable_epsteinZeta`, `UpperHalfPlane.epsteinZeta_pos`, `UpperHalfPlane.epsteinZeta_nonneg`, `UpperHalfPlane.epsteinZeta_eq_tsum_prod`, `UpperHalfPlane.epsteinZeta_eq_tsum_inv_norm_rpow`, `UpperHalfPlane.continuous_epsteinZeta`: definition, summability, positivity, and continuity of $\zeta(s, z)$ for `1 < s`.
- `UpperHalfPlane.epsteinZeta_sl2z_smul`, `UpperHalfPlane.epsteinZeta_S_smul`, `UpperHalfPlane.epsteinZeta_T_smul`, `UpperHalfPlane.epsteinZeta_T_zpow_smul`, `UpperHalfPlane.epsteinZeta_J_smul`, `UpperHalfPlane.epsteinZeta_I_mul_inv`, `UpperHalfPlane.epsteinZeta_half_add_I_inv`, `UpperHalfPlane.epsteinZeta_on_unit_circle`: invariance under `SL(2, ℤ)` and `J`, together with axis and unit-circle boundary identities.
- `UpperHalfPlane.halfFundDom`, `UpperHalfPlane.halfFundDom_def`, `UpperHalfPlane.mem_halfFundDom_iff`, `UpperHalfPlane.halfFundDom_subset_fd`, `UpperHalfPlane.isClosed_halfFundDom`, `UpperHalfPlane.isCompact_halfFundDom_inter_im_le`, `UpperHalfPlane.three_div_four_le_im_sq_of_mem_halfFundDom`, `UpperHalfPlane.sqrt_three_div_two_le_im_of_mem_halfFundDom`, `UpperHalfPlane.exists_smul_or_J_mem_halfFundDom`, `UpperHalfPlane.exists_mem_halfFundDom_eq_of_sl2z_J_invariant`: closed fundamental domain of `⟨SL(2, ℤ), J⟩` and domain reduction.
- `UpperHalfPlane.differentiableAt_epsteinZeta_ofComplex`, `UpperHalfPlane.deriv_re_epsteinZeta_zero`, `UpperHalfPlane.deriv_re_epsteinZeta_half`, `UpperHalfPlane.deriv_im_epsteinZeta_I`, `UpperHalfPlane.deriv_im_epsteinZeta_half_half`, `UpperHalfPlane.deriv_im_epsteinZeta_rhoPrime`: total differentiability on `ℍ` and boundary critical-point identities.

**Sources**: [Borwein, Glasser, McPhedran et al. 2013](https://doi.org/10.1017/cbo9781139626804), *Lattice Sums Then and Now*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Sarnak & Strömbergsson 2006](https://doi.org/10.1007/s00222-005-0488-2), *Minima of Epstein’s Zeta function and heights of flat tori*; [Chowla & Selberg 1967](https://doi.org/10.1515/crll.1967.227.86), *On Epstein's Zeta-function*; [Bateman & Grosswald 1964](https://doi.org/10.4064/aa-9-4-365-373), *On Epstein's zeta function*


