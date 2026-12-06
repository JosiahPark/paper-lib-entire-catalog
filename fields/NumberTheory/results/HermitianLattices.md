# Hermitian Lattices

Area `PaperLib.NumberTheory.HermitianLattices` of DeepMind's PaperLib: 24 modules, 1,458 public theorems, 268 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnisotropicLattices` | 87 | Anisotropic Hermitian Spaces and Uniqueness of Maximal Lattices |
| `BraunRamifiedDensity` | 40 | Local Hermitian Representation Densities and Ramified Modification Factors |
| `CriticalBernoulliPairing` | 44 | Functional Equation Critical-Value Pairing and Quadratic Gauss Sums |
| `DyadicHermitianScale` | 40 | Inverse-Different Hyperbolic Lattices and Shimura–Jacobowitz Classification |
| `DyadicNormDefect` | 62 | Dyadic Norm–Scale Defects, Binary Planes, and Integral Hyperbolic Cancellation |
| `EichlerTransvections` | 76 | Unitary Eichler Transvections and Integral Hyperbolic Plane Cancellation |
| `EisensteinHermitianMass` | 69 | Eisenstein Integers, Positive-Definite Hermitian Lattices, and Unimodular Masses |
| `FiniteHermitianSphere` | 69 | Quadratic Frobenius Involutions, Norm Fibers, and Finite Hermitian Spheres |
| `FiniteUnitaryCount` | 57 | Unramified Inert-Place Point Counts of Finite Unitary Groups |
| `GaussianEisensteinGenus` | 26 | Gaussian Hermitian Genera, Multi-Class Mass Exhaustion, and Hyperbolic Sharpness |
| `HurwitzNegativeValues` | 88 | Dirichlet L-Values at Non-Positive Integers and Generalized Bernoulli Rationality |
| `HyperbolicPlanes` | 93 | Scaled Hermitian Hyperbolic Planes, Characteristic-Free Completion, and Cancellation Failure |
| `InverseDifferent` | 83 | Involutive Trace Duals and the Inverse Different in Arbitrary Characteristic |
| `InvolutiveDvr` | 88 | Involutive Discrete Valuation Rings, Scaled Trace Ideals, and Local Ramification |
| `JordanComponentInvariants` | 32 | Jordan Component Invariants and Unramified Local Hermitian Classification |
| `JordanModularSplitting` | 22 | Jordan Modular Splitting and Tamely Ramified Local Hermitian Classification |
| `LinearGroupCount` | 74 | Unramified Split-Place Point Counts of General and Special Linear Groups |
| `LocalBlockExtraction` | 30 | Modular Hermitian Bases and Characteristic-Free Local Block Reduction |
| `LocalNormClasses` | 55 | Local Unit Norm Subgroups, Residue Surjectivity, and Binary Norm Representation |
| `ScaleNormIdeals` | 97 | Scale and Norm Ideals of Hermitian Lattices, Polarization Sandwich, and Subnormality |
| `SymplecticHyperbolicPair` | 56 | Standard Symplectic Forms, Hyperbolic Pair Counting, and Darboux Bases |
| `SymplecticPointCount` | 25 | Symplectic Witt Extension, Group Order, and Gross Even-Degree Motive Point Counts |
| `UnimodularGram` | 85 | Sesquilinear Gram Matrices, Determinant Norm-Classes, Orthogonal Splitting, and Norm-Absorption |
| `UnramifiedHermitianLift` | 60 | Unramified Local Unitary Densities, Quadratic Quotients, and Sphere Fibrations |

### Anisotropic Hermitian Spaces and Uniqueness of Maximal Lattices

`PaperLib.NumberTheory.HermitianLattices.AnisotropicLattices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/AnisotropicLattices.lean) · 87 public theorems · 19 definitions · 1,437 lines

Full-rank ambient lattices, primitive vectors, norm-bounded and maximal lattices, involution- invariant discrete valuations, and maximal-lattice uniqueness on anisotropic Hermitian spaces over DVRs, with hyperbolic sharpness (Jacobowitz 1962, §10 — Shimura 2010, Ch. 5).

**Main declarations**

- `IsFullLattice`, `IsPrimitiveInLattice`, `IsFullLattice.free`, `IsFullLattice.exists_basis_eq_span`, `IsFullLattice.exists_primitive_smul`, `IsFullLattice.exists_primitive_isotropic`, `normBallSet`, `IsNormBounded`, `IsMaximalNormLattice`, `IsAnisotropicHermitian`, `unique_maximalNormLattice_of_normSubmodule`, `not_isFullLattice_of_coe_eq_normBallSet_of_isotropic`.
- `dvrOrd`, `dvrAddVal`, `dvrValBall`, `dvrFracIdeal`, `dvrAddVal_star`, `rankOneHermitianForm`, `binaryDiagForm`, `unique_maximalNormLattice_rankOne`, `existsUnique_maximalNormLattice_of_finrank_eq_one`, `HasValuationSchwarz`, `schwarzNormLattice`, `IsAnisotropicHermitian.exists_orthogonal_basis`, `unique_maximalNormLattice_of_hasValuationSchwarz`, `unique_maximalNormLattice_binary_of_odd_ord_add`, `unique_maximalNormLattice_binary_of_unit_norm_sum`.
- `hermitianHyperbolicForm`, `hyperbolicScaleEquiv`, `hyperbolicMaximalLattice`, `isMaximalNormLattice_hyperbolicMaximalLattice`, `hyperbolicMaximalLattice_injective`, `exists_laurent_complex_anisotropic_and_hyperbolic_witnesses`.

**Literature-linked results**

- *theorem, close match* — Uniqueness of maximal norm-bounded lattices on anisotropic Hermitian spaces over DVRs versus infinite maximal-lattice proliferation on hyperbolic planes. (87 declarations; Jacobowitz 1962; Shimura 1964; Shimura 2010)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 1964](https://doi.org/10.2307/1970551), *Arithmetic of Unitary Groups*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Local Hermitian Representation Densities and Ramified Modification Factors

`PaperLib.NumberTheory.HermitianLattices.BraunRamifiedDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/BraunRamifiedDensity.lean) · 40 public theorems · 9 definitions · 784 lines

Building on `PaperLib.NumberTheory.HermitianLattices.UnramifiedHermitianLift`, this module establishes exact Hensel-stabilized congruence unitary counts and Braun local representation densities at ramified primes, derives the Prasad–Braun ramified modification factors and discriminant-exponent parity identity for unimodular Hermitian lattices, proves uniform strict positivity and $< 2$ bounds for local unitary Euler densities together with $S$-arithmetic multiplicativity, and demonstrates sharpness at the non-tempered threshold $|\alpha_1| = p$.

**Main declarations**

- `NumberTheory.HermitianLattices.quadNorm_zmod_self_eq_sq`, `NumberTheory.HermitianLattices.braunLocalDensity_eisenstein_mod3_rank1`, `NumberTheory.HermitianLattices.braunLocalDensity_eisenstein_mod9_rank1`, `NumberTheory.HermitianLattices.braunLocalDensity_eisenstein_mod27_rank1`, `NumberTheory.HermitianLattices.braunLocalDensity_eisenstein_mod3_rank2`, `NumberTheory.HermitianLattices.braunLocalDensity_gaussian_mod4_rank1`, `NumberTheory.HermitianLattices.braunLocalDensity_gaussian_mod8_rank1`, `NumberTheory.HermitianLattices.braunLocalDensity_gaussian_mod4_rank2`: exact congruence unitary counts and Hensel-stabilized Braun densities for Eisenstein ($D = 3, p = 3$) and Gaussian ($D = 4, p = 2$) unimodular Hermitian lattices.
- `NumberTheory.HermitianLattices.discriminantExcessExponent`, `NumberTheory.HermitianLattices.normalizedTamagawaLocalDensity`, `NumberTheory.HermitianLattices.ramifiedMassFactor`, `NumberTheory.HermitianLattices.unimodularRamifiedFactor`, `NumberTheory.HermitianLattices.archimedean_sub_conductor_exponent_eq`, `NumberTheory.HermitianLattices.ramifiedMassFactor_eisenstein_rank1`, `NumberTheory.HermitianLattices.ramifiedMassFactor_eisenstein_rank2`, `NumberTheory.HermitianLattices.ramifiedMassFactor_gaussian_rank1`, `NumberTheory.HermitianLattices.ramifiedMassFactor_gaussian_rank2`: discriminant-exponent parity theorem, Prasad–Braun ramified modification factors, and unimodular mass calibration.
- `NumberTheory.HermitianLattices.primitiveLocalEulerDensity_pos`, `NumberTheory.HermitianLattices.primitiveLocalEulerDensity_le_three_halves`, `NumberTheory.HermitianLattices.primitiveLocalEulerDensity_lt_two`, `NumberTheory.HermitianLattices.finiteEulerDensity`, `NumberTheory.HermitianLattices.finiteArtinHeckeLProduct`, `NumberTheory.HermitianLattices.sArithmeticModification`: strict positivity, uniform $< 2$ Euler density bound, and finite $S$-arithmetic multiplicativity.
- `NumberTheory.HermitianLattices.generalizedLocalEulerDensity`, `NumberTheory.HermitianLattices.generalizedLocalEulerDensity_pos_of_lt_pow`, `NumberTheory.HermitianLattices.eulerFactor_one_eq_zero_of_eq_cast`, `NumberTheory.HermitianLattices.generalizedLocalEulerDensity_eq_zero_of_first_eq_prime`: positivity below the Ramanujan/spectral threshold and vanishing counterexample at $\alpha_1 = p$.

**Literature-linked results**

- *theorem, close match* — Hensel-stabilized Braun local densities at ramified primes for Eisenstein and Gaussian unimodular lattices, parity formulas, and uniform Euler density bounds. (40 declarations; Braun 1941; Prasad 1989; Gan & Yu 2000)

**Sources**: [Shimura 2004](https://doi.org/10.1090/surv/109), *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Braun 1941](https://doi.org/10.1007/bf02940742), *Zur Theorie der hermitischen Formen*; [Prasad 1989](https://doi.org/10.1007/bf02698841), *Volumes of S-arithmetic quotients of semi-simple groups*; [Gan & Yu 2000](https://doi.org/10.1215/s0012-7094-00-10535-2), *Group schemes and local densities*


### Functional Equation Critical-Value Pairing and Quadratic Gauss Sums

`PaperLib.NumberTheory.HermitianLattices.CriticalBernoulliPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/CriticalBernoulliPairing.lean) · 44 public theorems · 6 definitions · 1,345 lines

This module develops the unconditional special-value theory pairing positive-integer critical values of `riemannZeta` and primitive quadratic `DirichletCharacter.LFunction` with generalized Bernoulli numbers and primitive quadratic Gauss sums, following L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer (1997), Ch. 4, H. Davenport, *Multiplicative Number Theory*, 3rd ed., Springer (2000), Ch. 4 and Ch. 9, and B. H. Gross, *On the motive of a reductive group*, Invent. Math. 130 (1997), 287–313.

**Main declarations**

- All declarations reside in `NumberTheory.HermitianLattices`:
- **Gauss sums**: `inv_eq_self_of_isQuadratic`, `odd_ne_one_and_two_lt_level`, `sq_gaussSum_of_isPrimitive_isQuadratic_odd`, `sq_gaussSum_of_isPrimitive_isQuadratic_even`, `norm_gaussSum_stdAddChar_of_isPrimitive`, `exists_int_sign_gaussSum_of_isPrimitive_isQuadratic_odd`, `exists_int_sign_gaussSum_of_isPrimitive_isQuadratic_even`, `rootNumber_eq_one_or_neg_one_of_isPrimitive_isQuadratic`.
- **Gauss–Bernoulli & negative values**: `tsum_int_mul_zpow_neg_eq_two_mul_LFunction`, `tsum_int_inv_mul_zpow_neg_odd_eq_two_mul_LFunction`, `two_mul_gaussSum_mul_LFunction_inv_eq_generalizedBernoulli`, `LFunction_one_sub_nat_eq_generalizedBernoulli`.
- **Odd & unified critical pairing**: `LFunction_odd_nat_re_pos_and_im_eq_zero`, `generalizedBernoulli_odd_ne_zero`, `LFunction_one_re_of_isPrimitive_isQuadratic_odd`, `LFunction_odd_nat_re_eq`, `generalizedBernoulli_odd_sign_of_gaussSum_eq_I_mul_sqrt`, `bernoulli'_two_mul_ne_zero`, `riemannZeta_two_mul_nat_re_eq`, `primUnitaryPositiveLVal`, `primUnitaryBernoulliRatAbs`, `primUnitaryPositiveLVal_pos`, `primUnitaryBernoulliRatAbs_pos`, `primUnitaryPositiveLVal_eq_archimedean_mul_bernoulliRat`, `prod_Icc_primUnitaryPositiveLVal_eq`.
- **Witnesses & sharpness**: `quadCharModFour`, `quadCharModThree`, `LFunction_quadCharModFour_one`, `LFunction_quadCharModFour_three`, `LFunction_quadCharModThree_one`, `LFunction_quadCharModThree_three`, `riemannZeta_two_re`, `riemannZeta_four_re`, `even_quadratic_odd_bernoulli_and_neg_LFunction_eq_zero`, `quadCharModEight`, `imprimQuadCharModTwenty`, `imprimQuadCharModTwenty_sharpness`.

**Literature-linked results**

- *theorem, close match* — Quadratic Gauss-sum signs and norms, functional-equation pairing between positive critical L-values and generalized Bernoulli numbers, and strict positivity. (44 declarations; Washington 1997; Davenport 1980; Gross 1997)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Inverse-Different Hyperbolic Lattices and Shimura–Jacobowitz Classification

`PaperLib.NumberTheory.HermitianLattices.DyadicHermitianScale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/DyadicHermitianScale.lean) · 40 public theorems · 7 definitions · 1,384 lines

This headline module synthesizes all Layer-1 foundations (`InvolutiveDvr`, `UnimodularGram`, `ScaleNormIdeals`, `HyperbolicPlanes`, `EichlerTransvections`, `InverseDifferent`, `AnisotropicLattices`) with `DyadicNormDefect` into the characteristic-free theory of inverse-different hyperbolic lattices, isotropic plane splittings without division by `2`, Shimura--Jacobowitz Eichler orthogonal decompositions, and unitary orbit uniqueness of maximal integral Hermitian lattices (R. Jacobowitz, *Hermitian forms over local fields*, Amer. J. Math. **84** (1962), 441--465, §§2, 9--12, and G. Shimura, *Arithmetic of Quadratic Forms*, Springer Monographs in Mathematics, 2010, §14):

1. **Canonical inverse-different hyperbolic lattices**: `invDiffHyperbolicLattice R₀ R E` and `scaledInvDiffHyperbolicLattice`, with scale `𝔇_{E/F}⁻¹`, diagonal surjectivity onto `R₀`, and `R₀`-norm maximality across characteristic `2` and dyadic wild models.
2. **Characteristic-free maximal isotropic plane splitting (Shimura §14.7)**: automatic dual bound `h(y, L) ≤ 𝔇_{E/F}⁻¹`, primitive attainment `h(e, w) = δ(θ)⁻¹`, isotropic completion, and orthogonal plane splitting preserving maximal `R₀`-norm lattices.
3. **Shimura--Jacobowitz Eichler decomposition, unitary orbit uniqueness, and dyadic synthesis**: inductive Eichler decomposition with unique Witt index and anisotropic kernel isometry class, single-orbit unitary transitivity for Witt defect `≤ 1` versus infinite lattice proliferation on `H_E`, and synthesis with `DyadicNormDefect`.

**Main declarations**

- `invDiffHyperbolicLattice`, `scaledInvDiffHyperbolicLattice`, `ambientHyperbolicSum`, `ambientHyperbolicOrthSum`, `multiInvDiffLattice`, `ambientScaleSubmodule_invDiffHyperbolicLattice`, `one_mem_diag_invDiffHyperbolicLattice`, `isotropic_apply_mem_relInvDifferent`, `isMaximalNormLattice_invDiffHyperbolicLattice`, `charTwo_and_dyadicWild_invDiffHyperbolic_witnesses`.
- `exists_dual_inv_rootDiff_of_primitive_isotropic`, `exists_hyperbolic_pair_in_maximalNormLattice`, `maximalNormLattice_isotropic_plane_splitting`, `shimura_jacobowitz_maximal_lattice_decomposition`, `witt_index_and_anisotropic_kernel_isometric`, `unitary_orbit_uniqueness_of_anisotropic_unique`, `unitary_orbit_uniqueness_of_anisotropic_finrank_le_one`, `unitary_orbit_uniqueness_hyperbolic_maximal_lattices`, `unitary_orbit_uniqueness_hermitianHyperbolicForm`, `infinite_distinct_maximal_lattices_single_unitary_orbit`, `integral_restriction_admissible_and_window`, `integral_hyperbolic_cancellation_and_plane_realization`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free maximal isotropic plane splitting, Shimura-Jacobowitz Eichler orthogonal decomposition, and unitary orbit uniqueness for maximal Hermitian lattices. (40 declarations; Jacobowitz 1962; Shimura 2010; Shimura 1964)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*; [Shimura 1964](https://doi.org/10.2307/1970551), *Arithmetic of Unitary Groups*


### Dyadic Norm–Scale Defects, Binary Planes, and Integral Hyperbolic Cancellation

`PaperLib.NumberTheory.HermitianLattices.DyadicNormDefect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/DyadicNormDefect.lean) · 62 public theorems · 6 definitions · 928 lines

This module develops the ideal-theoretic theory of dyadic norm--scale defects, binary Hermitian planes realizing strict intermediate norm ideals, and integral hyperbolic plane cancellation over local star rings and involutive discrete valuation rings, following R. Jacobowitz (*Hermitian forms over local fields*, Amer. J. Math. **84** (1962), 441--465, §§2, 9--11) and G. Shimura (*Arithmetic of Quadratic Forms*, Springer Monographs in Mathematics, 2010, §14):

1. **Dyadic norm--scale sandwich and valuation window (Jacobowitz §§2, 9--10)**: we bridge `ScaleNormIdeals.{scaleIdeal, normIdeal}` with `InvolutiveDvr.scaledTraceIdeal`, introduce `IsAdmissibleNormScalePair`, establish the dyadic wild valuation window `𝔪 ^ (2 * k + e) ≤ normIdeal B L ≤ 𝔪 ^ (2 * k)` when `scaleIdeal B L = 𝔪 ^ (2 * k)`, realize every self-adjoint intermediate norm ideal via `dyadicBinaryPlane a c`, and separate the `𝔪`-modular planes `dyadicBinaryPlane 0 ϖ₂` (`normIdeal = 𝔪 ^ 4`) and `dyadicBinaryPlane 2 ϖ₂` (`normIdeal = 𝔪 ^ 2`) over `ℤ[√-2]_{(√-2)}`.
2. **Dyadic hyperbolic plane cancellation and rank-one sharpness (Jacobowitz Theorem 9.3, §11)**: we bridge `HyperbolicPlanes` and `EichlerTransvections`, prove principal single-trace generation of `scaledTraceIdeal R (Ideal.span {c})` over involutive discrete valuation rings, deduce Jacobowitz's Theorem 9.3 in pure ideal form together with `k`-fold iterated cancellation for `iteratedHyperbolicSum`, and establish rank-one cancellation failure and norm-ideal sharpness over `ℤ[i]_{(1+i)}`.

**Main declarations**

- `IsAdmissibleNormScalePair`, `scaledTraceIdeal_scaleIdeal_le_normIdeal`, `dyadic_normIdeal_window_of_scaleIdeal_even_pow`, `exists_unique_dyadic_trace_window`.
- `dyadicBinaryPlane`, `scaleIdeal_dyadicBinaryPlane_top`, `normIdeal_dyadicBinaryPlane_top`, `zsqrtdNegTwoUniformizer`, `zsqrtdNegTwo_strict_intermediate_planes`.
- `hermitianHyperbolicForm_eq_scaledHyperbolicForm`, `areIsometric_iff_hermitianIsometric`, `exists_generator_scaledTraceIdeal_span_singleton`, `dyadic_hyperbolic_cancellation_of_normIdeal_le`, `multiHyperbolicForm`, `iteratedHyperbolicSum`, `iterated_dyadic_hyperbolic_cancellation`, `gaussianDyadic_rankOne_cancellation_failure`, `gaussianDyadic_normIdeal_bound_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Dyadic wild norm-ideal valuation window, realization of intermediate norm ideals by binary planes, and Jacobowitz's integral hyperbolic plane cancellation theorem. (62 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Unitary Eichler Transvections and Integral Hyperbolic Plane Cancellation

`PaperLib.NumberTheory.HermitianLattices.EichlerTransvections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/EichlerTransvections.lean) · 76 public theorems · 8 definitions · 1,363 lines

This module develops characteristic-free unitary Eichler--Siegel transvections on orthogonal direct sums with scaled Hermitian hyperbolic planes `H(c)` over commutative star rings `(R, star)`, and proves Jacobowitz's integral hyperbolic plane cancellation theorem over involutive local integral domains (R. Jacobowitz, *Hermitian forms over local fields*, Amer. J. Math. **84** (1962), 441--465, Section 9, Theorem 9.3; G. Shimura, *Arithmetic of Quadratic Forms*, Springer, 2010, Chapter 5). Every algebraic identity avoids division by `2`, holding uniformly across nondyadic, dyadic ramified, dyadic unramified, and characteristic-`2` rings.

**Main declarations**

- `HermitianLattices.EichlerTransvections.scaledHyperbolicForm`, `HermitianLattices.EichlerTransvections.rankOneHermitianForm`, `HermitianLattices.EichlerTransvections.isSymm_scaledHyperbolicForm`, `HermitianLattices.EichlerTransvections.scaledHyperbolicForm_diag_eq_starTrace`, `HermitianLattices.EichlerTransvections.isNondegenerate_top_scaledHyperbolicForm`: `c`-scaled Hermitian hyperbolic planes `H(c)` on `R × R`, rank-one forms `⟨a⟩` on `R`, Hermitian symmetry for arbitrary `c : R`, trace representation of diagonal norms, and nondegeneracy over domains.
- `HermitianLattices.EichlerTransvections.hyperbolicScale`, `HermitianLattices.EichlerTransvections.orthHyperbolicScale`, `HermitianLattices.EichlerTransvections.hyperbolicSwap`, `HermitianLattices.EichlerTransvections.orthHyperbolicSwap`: hyperbolic unit scalings `(x₁, x₂) ↦ (u * x₁, star (u⁻¹) * x₂)` and `u_c`-twisted swaps `(x₁, x₂) ↦ (x₂, u_c * x₁)` in `unitaryIsometrySubgroup`.
- `HermitianLattices.EichlerTransvections.eichlerTransvection`, `HermitianLattices.EichlerTransvections.eichlerTransvectionFirst`, `HermitianLattices.EichlerTransvections.eichlerTransvection_mul`, `HermitianLattices.EichlerTransvections.eichlerTransvection_inv_eq`, `HermitianLattices.EichlerTransvections.eichlerTransvection_mem_unitaryIsometrySubgroup_iff`, `HermitianLattices.EichlerTransvections.eichlerTransvectionFirst_mem_unitaryIsometrySubgroup_iff`: characteristic-free `e`-fixing and `f`-fixing unitary Eichler--Siegel transvections, Heisenberg composition laws, explicit inverses, and exact iff criteria for unitarity.
- `HermitianLattices.EichlerTransvections.exists_unitary_sending_hyperbolic_pair`, `HermitianLattices.EichlerTransvections.exists_isometry_fixing_hyperbolic_basis`, `HermitianLattices.EichlerTransvections.hyperbolic_plane_cancellation`: transitivity on hyperbolic pairs and integral hyperbolic plane cancellation (Jacobowitz, Theorem 9.3).
- `HermitianLattices.EichlerTransvections.hyperbolic_plane_cancellation_of_starTrace_eq_one`, `HermitianLattices.EichlerTransvections.hyperbolic_plane_cancellation_of_isUnit_two`, `HermitianLattices.EichlerTransvections.witt_hyperbolic_cancellation_field`, `HermitianLattices.EichlerTransvections.exists_dyadic_local_cancellation_failure_rank_one`: unramified, nondyadic, and vector-space Witt cancellation corollaries and dyadic `ℤ_{(2)}` sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Isometry and group laws for unitary Eichler transvections without division by 2 and integral hyperbolic plane cancellation over involutive local domains. (76 declarations; Jacobowitz 1962; Shimura 2010; Shimura 1964)

**Sources**: [Eichler 1974](https://doi.org/10.1007/978-3-642-80764-0), *Quadratische Formen und orthogonale Gruppen*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*; [Shimura 1964](https://doi.org/10.2307/1970551), *Arithmetic of Unitary Groups*


### Eisenstein Integers, Positive-Definite Hermitian Lattices, and Unimodular Masses

`PaperLib.NumberTheory.HermitianLattices.EisensteinHermitianMass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/EisensteinHermitianMass.lean) · 69 public theorems · 20 definitions · 1,144 lines

This module develops the concrete arithmetic of the Eisenstein integers `EisensteinInt = ℤ[ω]` (`ω² + ω + 1 = 0`), discrete complex star-rings with finite bounded-norm fibers, positive-definite integral Hermitian Gram matrices, unconditional finiteness of integral unitary automorphism groups, strict positivity of Siegel–Minkowski–Braun rational genus masses, and the monomial wreath-product structure `C_6 ≀ S_n` of unimodular Eisenstein lattices `I_n` for all ranks `n ≥ 0`, following G. Shimura, *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*, Amer. Math. Soc. (2004), R. Schiemann, *J. Symbolic Comput.* **26** (1998), 487–508, and B. H. Gross, *Invent. Math.* **130** (1997), 287–313, §§5–6.

**Main declarations**

- `NumberTheory.HermitianLattices.EisensteinInt`, `NumberTheory.HermitianLattices.EisensteinInt.omega`, `NumberTheory.HermitianLattices.EisensteinInt.eisensteinNorm`, `NumberTheory.HermitianLattices.EisensteinInt.toComplex`, `NumberTheory.HermitianLattices.DiscreteComplexStarRing`: concrete ring `ℤ[ω]` with Galois involution `star ⟨a, b⟩ = ⟨a - b, -b⟩`, algebraic norm `a² - a b + b² ≥ 0`, star-preserving complex embedding, and the class of discrete star-subrings of `ℂ` with finite bounded-norm fibers.
- `NumberTheory.HermitianLattices.EisensteinInt.unitsEquivFin6`, `NumberTheory.HermitianLattices.card_eisensteinInt_units`, `NumberTheory.HermitianLattices.EisensteinInt.finite_norm_sq_le`: exact six-element unit classification `|ℤ[ω]ˣ| = 6` and bounded-norm fiber finiteness.
- `NumberTheory.HermitianLattices.IntegralHermitianLattice`, `NumberTheory.HermitianLattices.matrixUnitaryAut`, `NumberTheory.HermitianLattices.integralUnitaryAut`, `NumberTheory.HermitianLattices.IsIsometricHermitianLattice`, `NumberTheory.HermitianLattices.concreteGenusMass`: positive-definite integral Hermitian lattices, integral unitary automorphism subgroups of `GL_n(R)`, integral lattice isometry, and rational genus mass `∑_{L ∈ G} |Aut(L)|⁻¹ ∈ ℚ`.
- `NumberTheory.HermitianLattices.exists_pos_rayleigh_lower_bound`, `NumberTheory.HermitianLattices.finite_integralUnitaryAut`, `NumberTheory.HermitianLattices.card_integralUnitaryAut_pos`, `NumberTheory.HermitianLattices.concreteGenusMass_pos`: spectral Rayleigh lower bound for `Matrix.PosDef` over `ℂ`, unconditional finiteness of `integralUnitaryAut L`, strict positivity of `Nat.card (integralUnitaryAut L)`, and strict positivity of `concreteGenusMass G` for any nonempty finite genus set `G`.
- `NumberTheory.HermitianLattices.stdHermitianLattice`, `NumberTheory.HermitianLattices.stdEisensteinLattice`, `NumberTheory.HermitianLattices.monomialUnitaryMatrix`, `NumberTheory.HermitianLattices.monomialUnitaryAutEquiv`, `NumberTheory.HermitianLattices.stdEisensteinAutEquiv`, `NumberTheory.HermitianLattices.card_integralUnitaryAut_stdEisensteinLattice`, `NumberTheory.HermitianLattices.concreteGenusMass_stdEisensteinLattice`: general monomial wreath-product equivalence and exact Eisenstein order `6^n * n!` and rational masses `1/6, 1/72, 1/1296` in ranks `1, 2, 3`.

**Literature-linked results**

- *theorem, close match* — Six-unit classification of Z[omega], finiteness of integral unitary automorphism groups, positivity of genus masses, and C_6 wreath S_n structure of unimodular Eisenstein lattices. (69 declarations; Shimura 2004; Schiemann 1998; Gross 1997)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Shimura 2004](https://doi.org/10.1090/surv/109), *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*; [Schiemann 1998](https://doi.org/10.1006/jsco.1998.0225), *Classification of Hermitian Forms with the Neighbour Method*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Quadratic Frobenius Involutions, Norm Fibers, and Finite Hermitian Spheres

`PaperLib.NumberTheory.HermitianLattices.FiniteHermitianSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/FiniteHermitianSphere.lean) · 69 public theorems · 18 definitions · 1,167 lines

This module develops the finite-field algebra of quadratic Frobenius involutions `σ : E ≃+* E` (`σ x = x ^ q` on a finite field `E` of cardinality `q ^ 2`, `2 ≤ q`), explicit `0`-axiom witness fields in characteristic `2`, characteristic `3`, and general prime-power order, and the exact point counts of finite Hermitian level sets, isotropic cones, and unit Hermitian spheres.

**Main declarations**

- Frobenius involutions, fixed subfields, trace & norm fibers: `NumberTheory.HermitianLattices.IsFrobeniusInvolution`, `NumberTheory.HermitianLattices.fixedSet`, `NumberTheory.HermitianLattices.fixedSubfield`, `NumberTheory.HermitianLattices.hermNorm`, `NumberTheory.HermitianLattices.hermNormUnits`, `NumberTheory.HermitianLattices.hermTrace`, `NumberTheory.HermitianLattices.card_fixedSet`, `NumberTheory.HermitianLattices.hermTrace_surjective_fixedSet`, `NumberTheory.HermitianLattices.exists_hermNorm_eq_of_mem_fixedSet`, `NumberTheory.HermitianLattices.card_hermNorm_fiber_ne_zero`, `NumberTheory.HermitianLattices.card_hermNorm_fiber_zero`.
- Concrete quadratic Frobenius witnesses: `NumberTheory.HermitianLattices.QuadFieldF4`, `NumberTheory.HermitianLattices.sigmaF4`, `NumberTheory.HermitianLattices.QuadFieldF9`, `NumberTheory.HermitianLattices.sigmaF9`, `NumberTheory.HermitianLattices.galoisFrobeniusEquiv`.
- Standard Hermitian form & sphere/cone counts: `NumberTheory.HermitianLattices.stdHermitianForm`, `NumberTheory.HermitianLattices.conjTransposeMat`, `NumberTheory.HermitianLattices.hermitianLevelSet`, `NumberTheory.HermitianLattices.unitHermitianSphere`, `NumberTheory.HermitianLattices.isotropicCone`, `NumberTheory.HermitianLattices.card_hermitianLevelSet_succ`, `NumberTheory.HermitianLattices.card_isotropicCone`, `NumberTheory.HermitianLattices.card_unitHermitianSphere`, `NumberTheory.HermitianLattices.card_isotropicCone_add_mul_card_unitHermitianSphere`.

**Literature-linked results**

- *theorem, close match* — Characteristic-free surjectivity and fiber cardinalities of finite-field Hermitian trace and norm and closed-form point counts for finite Hermitian spheres and isotropic cones. (69 declarations; Grove 2001; Steinberg 1968; Gross 1997)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Unramified Inert-Place Point Counts of Finite Unitary Groups

`PaperLib.NumberTheory.HermitianLattices.FiniteUnitaryCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/FiniteUnitaryCount.lean) · 57 public theorems · 12 definitions · 1,002 lines

Building on `PaperLib.NumberTheory.HermitianLattices.FiniteHermitianSphere`, this module constructs the finite unitary matrix subgroup `finiteUnitarySubgroup σ n ≤ GL_n(E)`, develops the characteristic-free Witt orthogonal splitting and orthonormal basis existence theorem for finite-dimensional nondegenerate Hermitian spaces over `(E, σ)` (including characteristic `2`), proves transitivity of `finiteUnitarySubgroup σ (n + 1)` on `unitHermitianSphere σ (n + 1)` with block-diagonal stabilizer isomorphic to `finiteUnitarySubgroup σ n`, and derives the exact group order and Gross motive inert-place point-count density formulas for all `n : ℕ`.

**Main declarations**

- Finite unitary subgroup: `NumberTheory.HermitianLattices.finiteUnitarySubgroup`, `NumberTheory.HermitianLattices.mem_finiteUnitarySubgroup_iff`, `NumberTheory.HermitianLattices.mem_finiteUnitarySubgroup_iff_forall_stdHermitianForm`, `NumberTheory.HermitianLattices.mkUnitaryOfConjTransposeMulSelf`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_zero`.
- Hermitian spaces & Witt orthonormal bases: `NumberTheory.HermitianLattices.HermitianSpaceForm`, `NumberTheory.HermitianLattices.HermitianSpaceForm.IsNondegenerate`, `NumberTheory.HermitianLattices.HermitianSpaceForm.orthogonal`, `NumberTheory.HermitianLattices.HermitianSpaceForm.restrict`, `NumberTheory.HermitianLattices.HermitianSpaceForm.IsOrthonormal`, `NumberTheory.HermitianLattices.HermitianSpaceForm.isCompl_span_singleton_orthogonal`, `NumberTheory.HermitianLattices.HermitianSpaceForm.exists_apply_self_eq_one`, `NumberTheory.HermitianLattices.HermitianSpaceForm.exists_orthonormal_basis_of_finrank`, `NumberTheory.HermitianLattices.stdHermitianSpaceForm`, `NumberTheory.HermitianLattices.exists_unitary_mulVec_first_basis_eq`.
- Orbit-stabilizer isomorphism, exact order & Gross motive density: `NumberTheory.HermitianLattices.firstUnitVector`, `NumberTheory.HermitianLattices.isPretransitive_finiteUnitarySubgroup_unitHermitianSphere`, `NumberTheory.HermitianLattices.stabilizerFirstBasisMulEquiv`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_succ`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup`, `NumberTheory.HermitianLattices.gross_pointCount_density_finiteUnitarySubgroup`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_F4_one`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_F4_two`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_F4_three`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_F9_one`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_F9_two`, `NumberTheory.HermitianLattices.card_unitHermitianSphere_F4_two`, `NumberTheory.HermitianLattices.card_isotropicCone_F4_two`, `NumberTheory.HermitianLattices.card_unitHermitianSphere_F9_two`, `NumberTheory.HermitianLattices.card_isotropicCone_F9_two`, `NumberTheory.HermitianLattices.gross_density_finiteUnitarySubgroup_F4_two`, `NumberTheory.HermitianLattices.gross_density_finiteUnitarySubgroup_F9_two`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_refl_zmod3_one`, `NumberTheory.HermitianLattices.card_finiteUnitarySubgroup_refl_zmod3_one_ne_four`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free orthonormal basis existence, transitive action of U_{n+1} on the unit Hermitian sphere, recursive stabilizer isomorphism, and exact group order and Gross inert-place density formulas. (57 declarations; Grove 2001; Steinberg 1968; Gross 1997)

**Sources**: [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Gaussian Hermitian Genera, Multi-Class Mass Exhaustion, and Hyperbolic Sharpness

`PaperLib.NumberTheory.HermitianLattices.GaussianEisensteinGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/GaussianEisensteinGenus.lean) · 26 public theorems · 13 definitions · 961 lines

Building on `PaperLib.NumberTheory.HermitianLattices.EisensteinHermitianMass`, this module establishes the discrete complex star-ring structure and exact four-unit classification on `GaussianInt = ℤ[i]`, proves the monomial wreath-product structure `C_4 ≀ S_n` and exact order `|Aut(I_n)| = 4^n * n!` for unimodular Gaussian Hermitian lattices in all ranks `n ≥ 0` together with the rank-`3` Bernoulli–Hurwitz special-value factorization `(1/4)*(1/24)*(1/4) = 1/384`, constructs and classifies the complete two-class genus `{diag(1, 5), ((2, i), (-i, 3))}` of determinant `5` over `ℤ[i]` (`1/16 + 1/8 = 3/16 = (5 + 1) * (1/32)`), and proves that the indefinite hyperbolic Hermitian Gram matrix `((0, 1), (1, 0))` has an infinite unitary automorphism group over `ℤ[i]` (G. Shimura, *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*, Amer. Math. Soc., 2004, R. Schiemann, *J. Symbolic Comput.* **26** (1998), 487–508, and B. H. Gross, *Invent. Math.* **130** (1997), 287–313, §§5–6).

**Main declarations**

- `NumberTheory.HermitianLattices.isUnit_gaussianInt_iff_norm_eq_one`, `NumberTheory.HermitianLattices.gaussianUnitsEquivFin4`, `NumberTheory.HermitianLattices.card_gaussianInt_units`, `NumberTheory.HermitianLattices.finite_gaussianInt_norm_sq_le`, `NumberTheory.HermitianLattices.instDiscreteComplexStarRingGaussianInt`: unit norm characterization, exact four-unit order `|ℤ[i]ˣ| = 4`, and bounded-norm fiber finiteness for `GaussianInt`.
- `NumberTheory.HermitianLattices.stdGaussianLattice`, `NumberTheory.HermitianLattices.stdGaussianAutEquiv`, `NumberTheory.HermitianLattices.card_integralUnitaryAut_stdGaussianLattice`, `NumberTheory.HermitianLattices.concreteGenusMass_stdGaussianLattice`, `NumberTheory.HermitianLattices.concreteGenusMass_stdGaussianLattice_three_bernoulli_product`: monomial wreath-product bijection `C_4 ≀ S_n`, exact order `4^n * n!` for all `n : ℕ`, exact masses `1/4, 1/32, 1/384` in ranks `1, 2, 3`, and the rank-`3` Bernoulli–Hurwitz product.
- `NumberTheory.HermitianLattices.gaussianLatticeDiag15`, `NumberTheory.HermitianLattices.gaussianLatticeSkewDet5`, `NumberTheory.HermitianLattices.not_isIsometric_gaussianLatticeDiag15_skewDet5`, `NumberTheory.HermitianLattices.card_integralUnitaryAut_gaussianLatticeDiag15`, `NumberTheory.HermitianLattices.card_integralUnitaryAut_gaussianLatticeSkewDet5`, `NumberTheory.HermitianLattices.concreteGenusMass_det5GaussianPair`, `NumberTheory.HermitianLattices.concreteGenusMass_det5GaussianPair_eq_eulerFactor`: non-isometric rank-`2` determinant-`5` Gaussian Hermitian lattices with automorphism orders `16` and `8` and two-class genus mass `3/16 = (5 + 1) * (1/32)`.
- `NumberTheory.HermitianLattices.hyperbolicGaussianGram`, `NumberTheory.HermitianLattices.hyperbolicGaussianShear`, `NumberTheory.HermitianLattices.infinite_matrixUnitaryAut_hyperbolicGaussianGram`: indefinite hyperbolic Hermitian Gram matrix `((0, 1), (1, 0))` over `ℤ[i]` with infinite integral unitary automorphism group via unipotent imaginary shears.

**Literature-linked results**

- *theorem, close match* — Automorphism group order 4^n * n! for unimodular Gaussian lattices, complete two-class mass exhaustion at determinant 5 over Z[i], and infinite unitary automorphisms in the indefinite hyperbolic case. (26 declarations; Shimura 2004; Schiemann 1998; Gross 1997)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Shimura 2004](https://doi.org/10.1090/surv/109), *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*; [Schiemann 1998](https://doi.org/10.1006/jsco.1998.0225), *Classification of Hermitian Forms with the Neighbour Method*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Dirichlet L-Values at Non-Positive Integers and Generalized Bernoulli Rationality

`PaperLib.NumberTheory.HermitianLattices.HurwitzNegativeValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/HurwitzNegativeValues.lean) · 88 public theorems · 11 definitions · 1,317 lines

This module develops Washington's Theorem 4.2 evaluating complex Dirichlet `L`-functions and the Riemann zeta function at all non-positive integers in terms of generalized Bernoulli numbers, together with Gross's rationality and imaginary-quadratic nonvanishing theorems for the unitary reductive-motive special-value family and explicit Gaussian, Eisenstein, and real-quadratic special-value tables.

**Main declarations**

- Washington's Theorem 4.2 & level change: `generalizedBernoulli_one_changeLevel`, `LFunction_zero_eq_neg_generalizedBernoulli_one`, `LFunction_one_sub_nat_eq_neg_generalizedBernoulli_div`, `LFunction_neg_nat_eq_neg_generalizedBernoulli_div`, `riemannZeta_one_sub_nat_eq_neg_bernoulli_div`, `generalizedBernoulli_changeLevel`.
- Parity vanishing & primitive nonvanishing: `generalizedBernoulli_two_mul_eq_zero_of_odd`, `LFunction_one_sub_two_mul_eq_zero_of_odd`, `generalizedBernoulli_two_mul_add_one_eq_zero_of_even_of_ne_one`, `LFunction_one_sub_two_mul_add_one_eq_zero_of_even_of_ne_one`, `LFunction_one_sub_two_mul_add_one_ne_zero_of_isPrimitive_odd`, `generalizedBernoulli_two_mul_add_one_ne_zero_of_isPrimitive_odd`, `LFunction_one_sub_two_mul_ne_zero_of_isPrimitive_even`, `generalizedBernoulli_two_mul_ne_zero_of_isPrimitive_even`.
- Gross's unitary motive family & rationality: `primUnitaryLValueNeg`, `primUnitaryBernoulliRat`, `LFunction_ringHomComp_rat_one_sub_nat`, `primUnitaryLValueNeg_eq_algebraMap_primUnitaryBernoulliRat`, `prod_Icc_primUnitaryLValueNeg_eq_algebraMap`, `primUnitaryLValueNeg_ne_zero_of_isPrimitive_odd`, `prod_Icc_primUnitaryBernoulliRat_ne_zero_of_isPrimitive_odd`, `prod_Icc_primUnitaryLValueNeg_ne_zero_of_isPrimitive_odd`, `prod_Icc_primUnitaryLValueNeg_eq_zero_of_even_of_ne_one`.
- Quadratic characters & special-value tables: `chiNegThree`, `chiNegThreeComplex`, `chiNegFour`, `chiNegFourComplex`, `chiPosFive`, `chiPosFiveComplex`, `chiPosEight`, `chiPosEightComplex`, `imprimitiveChiNegFourModTwenty`, together with their `IsQuadratic`, `Odd`, `Even`, `IsPrimitive`, generalized Bernoulli, and `L`-value evaluations.

**Literature-linked results**

- *theorem, exact match* — Evaluation of Dirichlet L-functions and Riemann zeta at non-positive integers via generalized Bernoulli numbers, parity vanishing, imaginary-quadratic nonvanishing, and explicit special-value tables. (88 declarations; Washington 1997; Gross 1997)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Scaled Hermitian Hyperbolic Planes, Characteristic-Free Completion, and Cancellation Failure

`PaperLib.NumberTheory.HermitianLattices.HyperbolicPlanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/HyperbolicPlanes.lean) · 93 public theorems · 14 definitions · 1,284 lines

This module develops the algebraic and arithmetic theory of binary Hermitian planes `A(a, c, b)` and scaled Hermitian hyperbolic planes `H(c)` over arbitrary commutative involutive rings `[CommRing R] [StarRing R]` (following R. Jacobowitz 1962, *Amer. J. Math.* 84, 441--465, §§2, 4, 8, 9, and G. Shimura 2010, *Arithmetic of Quadratic Forms*, Ch. 5):

1. **Binary Hermitian planes and scaled hyperbolic planes**: `binaryHermitianForm a c b` and `hermitianHyperbolicForm c := binaryHermitianForm 0 c 0` on `R × R`, the symmetry criterion `(binaryHermitianForm a c b).IsSymm ↔ IsSelfAdjoint a ∧ IsSelfAdjoint b`, unconditional symmetry of `hermitianHyperbolicForm c` for *every* `c : R` (including non-self-adjoint uniformizers), Gram matrices `![![a, c], ![star c, b]]` and determinants `a * b - StarAlgebra.starNorm c` on `stdProdBasis R`, complementary isotropic coordinate axes, and nondegeneracy when `IsUnit c`.
2. **Scale and norm ideals, diagonal trace values, and unit rescaling**: `scaleIdeal B` and `normIdeal B` for sesquilinear forms `B : M →ₗ⋆[R] M →ₗ[R] R`, the identity `hermitianHyperbolicForm c x x = StarAlgebra.starTrace (star x.1 * c * x.2)`, exact norm ideal `Ideal.span (Set.range fun z : R ↦ StarAlgebra.starTrace (z * c))`, exact scale ideal `Ideal.span {c, star c}` (collapsing to `Ideal.span {c}` whenever `c ∣ star c` or `Associated (star c) c`), coordinate-swap isometry `H(star c) ≃ H(c)`, and unit rescaling isometry `H(u * c) ≃ H(c)` for every `u : Rˣ`.
3. **Characteristic-free isotropic completion and recognition**: without dividing by `2` (valid in characteristic `2` and wild dyadic extensions), any symmetric sesquilinear module `(M, B)` with an `R`-basis `(b 0, b 1)` satisfying `B (b 0) (b 0) = 0`, `B (b 0) (b 1) = c`, and `B (b 1) (b 1) = StarAlgebra.starTrace (β * c)` completes via `f = b 1 - star β • b 0` to a hyperbolic basis `(b 0, f)` giving `(M, B) ≃ (R × R, H(c))`, together with the full converse characterization.
4. **Universal metabolic identity and failure of rank-one cancellation**: for every self-adjoint unit `u : R`, `H(1) ⊥ ⟨u⟩ ≃ ⟨u, -u, u⟩` via the explicit basis `((u, 0), 1)`, `((u, -1), 1)`, `((0, 1), -1)` and hence `⟨u⟩ ⊥ H(1) ≃ ⟨u⟩ ⊥ (⟨u⟩ ⊥ ⟨-u⟩)`. Whenever `∀ z : R, ¬ IsUnit (StarAlgebra.starTrace z)` — in particular over `GaussianInt` (`ℤ[i]`), where `starTrace z = 2 * z.re` and `¬ ((2 : GaussianInt) ∣ 1)` — `⟨1⟩ ⊥ H(1)` is isometric to `⟨1⟩ ⊥ (⟨1⟩ ⊥ ⟨-1⟩)` whereas `H(1)` is *not* isometric to `⟨1⟩ ⊥ ⟨-1⟩`.

**Main declarations**

- `HermitianLattices.HyperbolicPlanes.finTwoProdEquiv`, `HermitianLattices.HyperbolicPlanes.stdProdBasis`, `HermitianLattices.HyperbolicPlanes.binaryHermitianForm`, `HermitianLattices.HyperbolicPlanes.hermitianHyperbolicForm`, `HermitianLattices.HyperbolicPlanes.rankOne`, `HermitianLattices.HyperbolicPlanes.diagThree`, `HermitianLattices.HyperbolicPlanes.AreIsometric`: binary/ternary forms and isometry relation.
- `HermitianLattices.HyperbolicPlanes.isSymm_binaryHermitianForm_iff`, `HermitianLattices.HyperbolicPlanes.isSymm_hermitianHyperbolicForm`, `HermitianLattices.HyperbolicPlanes.toMatrix_binaryHermitianForm`, `HermitianLattices.HyperbolicPlanes.det_toMatrix_binaryHermitianForm`, `HermitianLattices.HyperbolicPlanes.det_toMatrix_hermitianHyperbolicForm`: symmetry, Gram matrices, and determinants.
- `HermitianLattices.HyperbolicPlanes.scaleIdeal`, `HermitianLattices.HyperbolicPlanes.normIdeal`, `HermitianLattices.HyperbolicPlanes.hermitianHyperbolicForm_self`, `HermitianLattices.HyperbolicPlanes.normIdeal_hermitianHyperbolicForm`, `HermitianLattices.HyperbolicPlanes.scaleIdeal_hermitianHyperbolicForm`, `HermitianLattices.HyperbolicPlanes.unitMulEquiv`, `HermitianLattices.HyperbolicPlanes.areIsometric_hermitianHyperbolicForm_unit_mul`, `HermitianLattices.HyperbolicPlanes.exists_hermitianHyperbolicForm_unit_mul_equiv`: exact trace and scale ideals and unit rescaling.
- `HermitianLattices.HyperbolicPlanes.isotropicShearEquiv`, `HermitianLattices.HyperbolicPlanes.hyperbolicCompletionBasis`, `HermitianLattices.HyperbolicPlanes.exists_hyperbolic_equiv_of_isotropic`, `HermitianLattices.HyperbolicPlanes.isotropic_basis_and_norm_mem_of_hyperbolic_equiv`, `HermitianLattices.HyperbolicPlanes.areIsometric_hermitianHyperbolicForm_iff`: characteristic-free isotropic completion and converse recognition.
- `HermitianLattices.HyperbolicPlanes.metabolicEquiv`, `HermitianLattices.HyperbolicPlanes.exists_orthSum_hyperbolic_rankOne_equiv_diagThree`, `HermitianLattices.HyperbolicPlanes.areIsometric_orthSum_hyperbolic_rankOne`, `HermitianLattices.HyperbolicPlanes.rank_one_cancellation_counterexample_of_trace_nonunit`, `HermitianLattices.HyperbolicPlanes.gaussianInt_rank_one_cancellation_counterexample`: universal metabolic identity and Jacobowitz §9 rank-one cancellation counterexample.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free symmetry, Gram determinant, scale and norm ideal formulas, isotropic completion into scaled hyperbolic planes, and rank-one cancellation counterexamples. (93 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Involutive Trace Duals and the Inverse Different in Arbitrary Characteristic

`PaperLib.NumberTheory.HermitianLattices.InverseDifferent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/InverseDifferent.lean) · 83 public theorems · 18 definitions · 1,385 lines

Involutive trace-dual submodules and inverse-different fractional ideals $\mathfrak{D}_{E/F}^{-1}$ in arbitrary characteristic, including characteristic-$2$ Artin--Schreier and dyadic wild $2$-adic extensions (Jacobowitz 1962, *Amer. J. Math.* 84, §§2, 8, 10; Shimura 2010, Ch. 5).

**Main declarations**

- `starTraceDual`, `invDifferentSubmodule`, `starSubmodule`, `baseRingSubgroup`, `relTraceDual`, `relInvDifferent`: involutive trace duals, conjugate submodules, and inverse differents.
- `rootDiff`, `mul_rootDiff_eq_starTrace`, `starTrace_inv_rootDiff`, `starTrace_mul_inv_rootDiff`, `existsUnique_isSelfAdjoint_coords`: root difference $\delta(\theta)$, trace identities, and self-adjoint Cramer coordinates.
- `QuadraticStarOrder`, `QuadraticStarOrder.relInvDifferent_eq_inv_rootDiff_smul_one`, `QuadraticStarOrder.image_starTrace_relInvDifferent`, `QuadraticStarOrder.relTraceDual_relTraceDual_smul_one`: exact generator $\delta(\theta)^{-1}$, trace surjectivity onto $R_0$, and double-dual involution $(J^\sharp)^\sharp = J$.
- `quadraticOrderSubring`, `isUnit_rootDiff_quadraticAlgebra_omega_iff`, `inv_uniformizer_pow_smul_one_strictMono`, `artinSchreierF4Order`, `tameThreeSubring`, `unramifiedThreeGaussianOrder`, `tameThreeSqrtThreeOrder`, `dyadicSubring`, `dyadicGaussianOrder`, `dyadicSqrtTwoOrder`: discriminant unit criterion, uniformizer-power filtrations, and concrete characteristic-$2$, tame, and dyadic wild ($t = 2, 3$) models.

**Literature-linked results**

- *theorem, close match* — Characteristic-free generator and trace-surjectivity formulas for the inverse different of quadratic star orders, double-dual involution, and ramification filtration laws. (83 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Involutive Discrete Valuation Rings, Scaled Trace Ideals, and Local Ramification

`PaperLib.NumberTheory.HermitianLattices.InvolutiveDvr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/InvolutiveDvr.lean) · 88 public theorems · 11 definitions · 1,463 lines

This module develops the valuative and ideal-theoretic foundations of discrete valuation rings equipped with a ring involution (`[CommRing R] [IsDomain R] [IsDiscreteValuationRing R] [StarRing R]`), following R. Jacobowitz (*Amer. J. Math.* **84** (1962), 441--465, §§1--2) and G. Shimura (*Arithmetic of Quadratic Forms*, Springer, 2010, Chapters 2 and 5). It establishes `star`-invariance of ideals and discrete valuations, fixed subrings and principal scaled trace ideals, the local ramification predicates `HasUnitStarTrace`, `IsTamelyRamifiedDvr`, and `IsDyadicRamifiedDvr`, and unconditional concrete DVR models inhabiting all three regimes.

**Main declarations**

- `star_mem_maximalIdeal_iff`, `irreducible_star_iff`, `addVal_star`, `addVal_starNorm`, `star_mem_maximalIdeal_pow_iff`, `star_mem_ideal_iff`, `maximalIdeal_even_pow_eq_span_starNorm_pow`.
- `fixedSubring`, `scaledTraceIdeal`, `scaledTraceIdeal_le_of_star_image_subset`, `scaledTraceIdeal_span_singleton`, `scaledTraceIdeal_span_singleton_of_isSelfAdjoint`, `scaledTraceIdeal_span_singleton_of_mem_skewAdjoint`.
- `HasUnitStarTrace`, `hasUnitStarTrace_iff_exists_eq_one`, `hasUnitStarTrace_of_isUnit_two`, `scaledTraceIdeal_eq_of_selfAdjoint_gen`.
- `IsTamelyRamifiedDvr`, `even_addVal_of_isSelfAdjoint`, `scaledTraceIdeal_even_pow_of_tamelyRamified`, `scaledTraceIdeal_odd_pow_of_tamelyRamified`.
- `IsDyadicRamifiedDvr`, `scaledTraceIdeal_top_le_maximalIdeal_iff_sub_star_mem`, `IsDyadicRamifiedDvr.exists_unique_trace_exponent`.
- `StarAtPrime`, `PowerSeriesNegDvr`, `gaussianInertThreeIdeal`, `gaussianDyadicIdeal`, `zsqrtdRamifiedIdeal`.

**Literature-linked results**

- *theorem, close match* — Involution invariance of discrete valuations and ideals, principal generation of scaled trace ideals across unramified, tamely ramified, and dyadic DVRs, and concrete regime realizations. (88 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Jordan Component Invariants and Unramified Local Hermitian Classification

`PaperLib.NumberTheory.HermitianLattices.JordanComponentInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/JordanComponentInvariants.lean) · 32 public theorems · 4 definitions · 1,144 lines

This module establishes the existence and invariant uniqueness of Jordan modular block decompositions over involutive discrete valuation rings, together with the complete local diagonalization and unimodular determinant-coset classification over unramified local star extensions, following R. Jacobowitz (*Amer. J. Math.* **84** (1962), 441--465, §§4--7) and G. Shimura (*Arithmetic of Quadratic Forms*, Springer, 2010, §14).

**Main declarations**

- `HermitianLattices.JordanComponentInvariants.ModularBlockDecomposition`, `HermitianLattices.JordanComponentInvariants.dualFiltration`, `HermitianLattices.JordanComponentInvariants.dualFiltrationDual`, `HermitianLattices.JordanComponentInvariants.exists_modularBlockDecomposition`, `HermitianLattices.JordanComponentInvariants.ModularBlockDecomposition.unique_invariants`.
- `HermitianLattices.JordanComponentInvariants.scaledDiagHermitian`, `HermitianLattices.JordanComponentInvariants.isModularBasis_scaledDiagHermitian`, `HermitianLattices.JordanComponentInvariants.exists_unramified_unimodular_diagonalization`, `HermitianLattices.JordanComponentInvariants.exists_unramified_dvr_diagonalization`.
- `HermitianLattices.JordanComponentInvariants.hermitianIsometric_diagHermitian_iff_congruent`, `JordanComponentInvariants.hermitianIsometric_unimodular_iff_sameDetModStarNorm`, `HermitianLattices.JordanComponentInvariants.exists_unramified_unimodular_isometric_ones`, `HermitianLattices.JordanComponentInvariants.exists_henselian_quadraticAlgebra_unimodular_ones`.

**Literature-linked results**

- *theorem, exact match* — Existence and invariant uniqueness of Jordan modular block decompositions and complete diagonalization and determinant-coset classification over unramified local star extensions. (32 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Jordan Modular Splitting and Tamely Ramified Local Hermitian Classification

`PaperLib.NumberTheory.HermitianLattices.JordanModularSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/JordanModularSplitting.lean) · 22 public theorems · 1 definitions · 791 lines

This headline module completes the local classification of Hermitian lattices over tamely ramified discrete valuation rings and establishes concrete arithmetic realizations and hypothesis-sharpness models across local, finite, power-series, ramified quadratic, and Archimedean star rings, following R. Jacobowitz (*Amer. J. Math.* **84** (1962), 441--465, §§6--8) and G. Shimura (*Arithmetic of Quadratic Forms*, Springer, 2010, §14).

**Main declarations**

- `HermitianLattices.JordanModularSplitting.hyperbolicPlaneSum`, `HermitianLattices.JordanModularSplitting.isModularBasis_hyperbolicPlaneSum`, `HermitianLattices.JordanModularSplitting.isNormalLattice_tamelyRamified_even_modular`, `HermitianLattices.JordanModularSplitting.exists_tamelyRamified_even_normalForm`, `HermitianLattices.JordanModularSplitting.hermitianIsometric_tamelyRamified_even_iff`.
- `HermitianLattices.JordanModularSplitting.tamelyRamified_odd_normIdeal_and_even_rank`, `HermitianLattices.JordanModularSplitting.not_tamelyRamified_odd_modular_card_one`, `HermitianLattices.JordanModularSplitting.exists_tamelyRamified_odd_hyperbolicPlaneSum`, `HermitianLattices.JordanModularSplitting.hermitianIsometric_tamelyRamified_odd_iff`.
- `HermitianLattices.JordanModularSplitting.tamelyRamified_jordan_dichotomy`, `HermitianLattices.JordanModularSplitting.exists_tamelyRamified_jordan_classification`.
- `HermitianLattices.JordanModularSplitting.not_hermitianIsometric_diagHermitian_of_subnormal`, `HermitianLattices.JordanModularSplitting.exists_gaussianInertThree_diagonalization`, `HermitianLattices.JordanModularSplitting.exists_gaussianZModThree_unimodular_ones`, `HermitianLattices.JordanModularSplitting.powerSeriesNegDvr_rat_odd_hyperbolic_and_nondiag`, `HermitianLattices.JordanModularSplitting.zsqrtdNegThree_hyperbolic_subnormal_and_nondiag`, `HermitianLattices.JordanModularSplitting.complex_unramified_unimodular_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Complete local normal-form and isometry classification of modular Hermitian lattices over tamely ramified DVRs across even and odd valuation scales. (22 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Unramified Split-Place Point Counts of General and Special Linear Groups

`PaperLib.NumberTheory.HermitianLattices.LinearGroupCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/LinearGroupCount.lean) · 74 public theorems · 9 definitions · 1,172 lines

Flags: 1 formalization caveat

At any rational prime $p$ splitting in a quadratic extension $E / \mathbb{Q}$ ($\chi_E(p) = +1$), the unramified unitary group scheme $\mathrm{U}(n)$ over $\mathbb{Z}_p$ splits as $\mathrm{GL}_n$. Following Artin, Steinberg, and Gross, this module develops the exact finite-field cardinalities of `Matrix.GeneralLinearGroup (Fin n) F`, `Matrix.SpecialLinearGroup (Fin n) F`, the scalar center `Subgroup.center (Matrix.GeneralLinearGroup (Fin n) F)`, and the projective linear group `Matrix.ProjGenLinGroup (Fin n) F`, proves Gross's rational motivic point-count density identities in `ℚ`, evaluates low-rank finite-field witnesses over `ZMod 2` and `ZMod 3`, and establishes the sharpness of the field hypothesis via the congruence fiber of `GL_n(ZMod 4)` over `GL_n(ZMod 2)`.

**Main declarations**

- `NumberTheory.HermitianLattices.glUnipotentDim`, `NumberTheory.HermitianLattices.glSteinbergPoly`, `NumberTheory.HermitianLattices.slSteinbergPoly`, `NumberTheory.HermitianLattices.grossGLDensity`, `NumberTheory.HermitianLattices.grossSLDensity`, `NumberTheory.HermitianLattices.grossUnitaryLocalDensity`: Steinberg order polynomials and Gross split-place motivic densities.
- `NumberTheory.HermitianLattices.glUnipotentDim_succ`, `NumberTheory.HermitianLattices.glUnipotentDim_add_sum_Icc`, `NumberTheory.HermitianLattices.gross_motive_dim_sum_gl`, `NumberTheory.HermitianLattices.glUnipotentDim_add_sum_Icc_two`, `NumberTheory.HermitianLattices.gross_motive_dim_sum_sl`, `NumberTheory.HermitianLattices.prod_range_sub_pow_succ`, `NumberTheory.HermitianLattices.prod_range_sub_pow_eq_glSteinbergPoly`, `NumberTheory.HermitianLattices.prod_range_sub_pow_eq_pow_mul_prod_Icc`, `NumberTheory.HermitianLattices.glSteinbergPoly_eq_slSteinbergPoly_mul`: combinatorial refactoring of Steinberg polynomials and motivic odd-degree sums.
- `NumberTheory.HermitianLattices.card_linearIndependent_fin_space`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin`, `NumberTheory.HermitianLattices.fintypeCard_generalLinearGroup_fin`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_steinberg`, `NumberTheory.HermitianLattices.fintypeCard_generalLinearGroup_fin_steinberg`, `NumberTheory.HermitianLattices.card_generalLinearGroup_eq_glSteinbergPoly`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_succ`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_pos`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_zero`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_one`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_two`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_three`: exact finite-field orders of `GL_n(F)`.
- `NumberTheory.HermitianLattices.glFirstUnitDiag`, `NumberTheory.HermitianLattices.det_glFirstUnitDiag`, `NumberTheory.HermitianLattices.det_generalLinearGroup_fin_surjective`, `NumberTheory.HermitianLattices.card_specialLinearGroup_mul_sub_one`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_all`, `NumberTheory.HermitianLattices.fintypeCard_specialLinearGroup_fin`, `NumberTheory.HermitianLattices.card_specialLinearGroup_eq_slSteinbergPoly`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_one`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_two`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_three`: determinant exact sequence and exact finite-field orders of `SL_n(F)`.
- `NumberTheory.HermitianLattices.glScalar_fin_injective`, `NumberTheory.HermitianLattices.glCenterMulEquivUnits`, `NumberTheory.HermitianLattices.card_center_generalLinearGroup_fin`, `NumberTheory.HermitianLattices.card_projGenLinGroup_mul_sub_one`, `NumberTheory.HermitianLattices.card_projGenLinGroup_fin`, `NumberTheory.HermitianLattices.fintypeCard_projGenLinGroup_fin`, `NumberTheory.HermitianLattices.card_projGenLinGroup_eq_card_specialLinearGroup`: scalar center isomorphism and exact finite-field orders of `PGL_n(F)`.
- `NumberTheory.HermitianLattices.gross_pointCount_density_generalLinearGroup`, `NumberTheory.HermitianLattices.gross_pointCount_density_specialLinearGroup`, `NumberTheory.HermitianLattices.gross_pointCount_density_projGenLinGroup`, `NumberTheory.HermitianLattices.gross_pointCount_density_gl_eq_mul_sl`, `NumberTheory.HermitianLattices.gross_pointCount_density_gl_pos`, `NumberTheory.HermitianLattices.gross_pointCount_density_gl_le_one`, `NumberTheory.HermitianLattices.gross_pointCount_density_gl_eq_unitary_split`: Gross's unramified split-place motivic point-count density identities in `ℚ`.
- `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_two_zmod_two`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_two_zmod_two`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_two_zmod_three`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_two_zmod_three`, `NumberTheory.HermitianLattices.card_projGenLinGroup_fin_two_zmod_three`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_three_zmod_two`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_three_zmod_two`, `NumberTheory.HermitianLattices.gross_density_gl_two_zmod_two`, `NumberTheory.HermitianLattices.gross_density_gl_two_zmod_three`, `NumberTheory.HermitianLattices.gross_density_sl_two_zmod_three`, `NumberTheory.HermitianLattices.gross_density_gl_three_zmod_two`: explicit low-rank prime-field witnesses.
- `NumberTheory.HermitianLattices.glIsUnitLiftMatrixZModFour`, `NumberTheory.HermitianLattices.glZModFourEquiv`, `NumberTheory.HermitianLattices.card_generalLinearGroup_zmod_four`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_one_zmod_four`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_one_zmod_four_ne_steinberg`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_two_zmod_four`, `NumberTheory.HermitianLattices.card_generalLinearGroup_fin_two_zmod_four_ne_steinberg`, `NumberTheory.HermitianLattices.card_specialLinearGroup_fin_two_zmod_four`, `NumberTheory.HermitianLattices.card_generalLinearGroup_zmod_four_lt_steinberg`: congruence decomposition over `ZMod 4` and sharpness of the field hypothesis.

**Literature-linked results**

- *theorem, exact match* — Exact finite-field orders of GL_n, SL_n, centers, and PGL_n, Gross rational motivic density identities at split primes, and congruence-fiber sharpness over ZMod 4. (74 declarations; Artin 1988; Steinberg 1968; Gross 1997)

**Sources**: [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Modular Hermitian Bases and Characteristic-Free Local Block Reduction

`PaperLib.NumberTheory.HermitianLattices.LocalBlockExtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/LocalBlockExtraction.lean) · 30 public theorems · 3 definitions · 1,378 lines

This module develops `c`-modular Hermitian bases, finite orthogonal direct sums, characteristic-free local rank-`1` and rank-`2` orthogonal block extraction, inductive unimodular and `c`-modular plane reductions, and single-step minimal-scale modular block extraction over involutive discrete valuation rings, following R. Jacobowitz (*Amer. J. Math.* **84** (1962), 441--465, §§3--4) and G. Shimura (*Arithmetic of Quadratic Forms*, Springer, 2010, §14).

**Main declarations**

- `HermitianLattices.LocalBlockExtraction.IsModularBasis`, `HermitianLattices.LocalBlockExtraction.IsModularBasis.exists_eq_smul_unimodular`, `HermitianLattices.LocalBlockExtraction.piOrthSumSesq`.
- `HermitianLattices.LocalBlockExtraction.exists_rankOne_orthCompl_splitting_of_isUnit_diag`, `HermitianLattices.LocalBlockExtraction.exists_binaryPlane_orthCompl_splitting_of_isUnit_pair`, `HermitianLattices.LocalBlockExtraction.exists_unimodular_block_splitting`, `HermitianLattices.LocalBlockExtraction.exists_subnormal_unimodular_plane_splitting`, `HermitianLattices.LocalBlockExtraction.exists_modular_plane_splitting`.
- `HermitianLattices.LocalBlockExtraction.isNondegenerate_top_iff_det_gramMatrix_ne_zero`, `HermitianLattices.LocalBlockExtraction.exists_dvr_minScale_orthSplit`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free rank-1 and rank-2 orthogonal block extraction, subnormal unimodular plane reduction, and minimal-scale modular block splitting over involutive DVRs. (30 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Local Unit Norm Subgroups, Residue Surjectivity, and Binary Norm Representation

`PaperLib.NumberTheory.HermitianLattices.LocalNormClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/LocalNormClasses.lean) · 55 public theorems · 10 definitions · 1,443 lines

Local unit norm-class and binary norm-representation foundations for classifying unimodular and modular Hermitian lattices (R. Jacobowitz 1962, *Amer. J. Math.* 84, 441--465, §§3, 5--7; G. Shimura 2010, *Arithmetic of Quadratic Forms*, §10).

**Main declarations**

- `selfAdjointUnits`, `unitStarNormHom`, `unitStarNormSubgroup`: self-adjoint units and norm cosets.
- `frobenius_apply_of_ne_one`, `exists_add_conj_eq_algebraMap`, `exists_unit_mul_conj_eq_algebraMap`: finite-field quadratic trace and norm surjectivity.
- `exists_add_eq_of_card_lt_add_card`, `exists_henselian_unit_mul_sq_add_sq_eq`, `exists_henselian_unramified_quadratic_norm_eq`: sumsets and Henselian local lifting.
- `IsSurjectiveUnitStarNorm`, `HasBinaryUnitNormRep`, `congruent_diagonal_iff_prod_quotient_eq`: binary norm representation and `GLₙ(R)` diagonal Hermitian classification.
- `SplitStarRing`, `complexSelfAdjointUnitsEquiv`, `complexNormQuotientEquiv`, `not_hasBinaryUnitNormRep_complex`: split, finite, ramified, and archimedean witnesses.

**Literature-linked results**

- *theorem, exact match* — Finite-field quadratic trace and norm surjectivity, Henselian unramified norm lifting, binary norm absorption, and determinant norm-coset classification of diagonal unimodular forms. (55 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Scale and Norm Ideals of Hermitian Lattices, Polarization Sandwich, and Subnormality

`PaperLib.NumberTheory.HermitianLattices.ScaleNormIdeals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/ScaleNormIdeals.lean) · 97 public theorems · 10 definitions · 1,324 lines

Characteristic-free theory of the *scale ideal* `𝔰(L)` and *norm ideal* `𝔫(L)` of an `R`-submodule `L` equipped with a sesquilinear or Hermitian form over a commutative star ring `(R, *)` (Jacobowitz 1962, §2; Shimura 2010, §18). Without dividing by `2`, we establish functoriality, `star`-invariance, isometric invariance, form and submodule scaling laws, orthogonal direct-sum additivity, the polarization sandwich via `StarAlgebra.starTrace`, finite-span generator formulas, the dichotomy between *normal* (`𝔫(L) = 𝔰(L)`) and *subnormal* (`𝔫(L) < 𝔰(L)`) lattices, automatic normality over unramified discrete valuation rings (including dyadic residue characteristic `2`), ambient fractional scale and norm ideals in `FractionalIdeal R⁰ E`, and concrete `GaussianInt` (`ℤ[i]`) normal and subnormal witnesses at the ramified dyadic prime `2 = (-i) * (1 + i) ^ 2`.

**Main declarations**

- `HermitianLattices.ScaleNormIdeals.scaleIdeal`, `HermitianLattices.ScaleNormIdeals.normIdeal`: integral scale ideal `𝔰_B(L)` and norm ideal `𝔫_B(L)` in `Ideal R`.
- `HermitianLattices.ScaleNormIdeals.star_mem_scaleIdeal`, `HermitianLattices.ScaleNormIdeals.map_starRingEnd_scaleIdeal`, `HermitianLattices.ScaleNormIdeals.scaleIdeal_map_linearEquiv`, `HermitianLattices.ScaleNormIdeals.scaleIdeal_smul_form`, `HermitianLattices.ScaleNormIdeals.scaleIdeal_smul_submodule`, `HermitianLattices.ScaleNormIdeals.scaleIdeal_orthSumSesq`, `HermitianLattices.ScaleNormIdeals.normIdeal_orthSumSesq`: `star`-invariance, isometric invariance, form/submodule scaling, and orthogonal-sum additivity.
- `HermitianLattices.ScaleNormIdeals.normIdeal_le_scaleIdeal`, `HermitianLattices.ScaleNormIdeals.starTrace_star_mul_apply_eq`, `HermitianLattices.ScaleNormIdeals.starTrace_mul_mem_normIdeal`, `HermitianLattices.ScaleNormIdeals.trace_mul_scaleIdeal_le_normIdeal`: characteristic-free polarization identity and Jacobowitz's trace-ideal sandwich.
- `HermitianLattices.ScaleNormIdeals.apply_sum_self_eq_diag_add_upper`, `HermitianLattices.ScaleNormIdeals.scaleIdeal_eq_span_of_eq_span_range`, `HermitianLattices.ScaleNormIdeals.normIdeal_eq_span_of_eq_span_range`: upper-triangular sum expansion and spanning-family generator formulas (Jacobowitz Lemma 2.1).
- `HermitianLattices.ScaleNormIdeals.IsNormalLattice`, `HermitianLattices.ScaleNormIdeals.IsSubnormalLattice`, `HermitianLattices.ScaleNormIdeals.isNormalLattice_of_starTrace_eq_one_of_span_selfAdjoint`, `HermitianLattices.ScaleNormIdeals.isNormalLattice_of_isDiscreteValuationRing`: normal vs. subnormal lattices, normal absorption, and automatic normality over unramified DVRs.
- `HermitianLattices.ScaleNormIdeals.ambientScaleSubmodule`, `HermitianLattices.ScaleNormIdeals.ambientNormSubmodule`, `HermitianLattices.ScaleNormIdeals.ambientScaleFracIdeal`, `HermitianLattices.ScaleNormIdeals.ambientNormFracIdeal`: ambient `Submodule R E` and `FractionalIdeal R⁰ E` scale/norm ideals and integral-form compatibility.
- `HermitianLattices.ScaleNormIdeals.diagHermitianForm`, `HermitianLattices.ScaleNormIdeals.hyperbolicHermitianForm`, `HermitianLattices.ScaleNormIdeals.normIdeal_hyperbolicHermitianForm_gaussianInt`, `HermitianLattices.ScaleNormIdeals.isSubnormalLattice_gaussianInt_hyperbolic`: diagonal and hyperbolic Hermitian planes on `R × R` and the `ℤ[i]` ramified-dyadic subnormality witness.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free star-invariance, scaling laws, orthogonal-sum additivity, trace polarization sandwich, automatic normality over unramified DVRs, and dyadic Gaussian subnormal witnesses. (97 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Standard Symplectic Forms, Hyperbolic Pair Counting, and Darboux Bases

`PaperLib.NumberTheory.HermitianLattices.SymplecticHyperbolicPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/SymplecticHyperbolicPair.lean) · 56 public theorems · 20 definitions · 1,062 lines

Constructs the concrete symplectic matrix subgroup $\mathrm{Sp}_{2n}(F)$ inside $\mathrm{GL}(F^n \oplus F^n)$ and $\mathrm{GL}_{2n}(F)$, establishes alternating, nondegeneracy, determinant, and transvection properties over arbitrary commutative rings, counts the hyperbolic pair locus $\mathcal{H}_n(\mathbb{F}_q)$ over finite fields, and proves hyperbolic orthogonal decomposition and the symplectic Darboux basis theorem over arbitrary fields.

**Main declarations**

- `NumberTheory.HermitianLattices.stdSymplecticMatrix`, `NumberTheory.HermitianLattices.stdSymplecticForm`, `NumberTheory.HermitianLattices.finiteSymplecticSubgroup`, `NumberTheory.HermitianLattices.finiteSymplecticSubgroupFin2n`: standard alternating form and concrete symplectic subgroups on `Fin n ⊕ Fin n` and `Fin (2 * n)`.
- `NumberTheory.HermitianLattices.symplecticTransvectionLinearEquiv`, `NumberTheory.HermitianLattices.symplecticTransvection`, `NumberTheory.HermitianLattices.symplecticTransvection_mem`: symplectic transvections over any commutative ring.
- `NumberTheory.HermitianLattices.hyperbolicPairSet`, `NumberTheory.HermitianLattices.stdHyperbolicPair`, `NumberTheory.HermitianLattices.card_hyperbolicPairSet`: hyperbolic pairs and exact finite-field cardinality $q^{2n - 1}(q^{2n} - 1)$.
- `NumberTheory.HermitianLattices.hyperbolicPlaneIsometryEquiv`, `NumberTheory.HermitianLattices.stdSymplecticSuccIsometryEquiv`, `NumberTheory.HermitianLattices.darboux_isometryEquiv_of_basis`, `NumberTheory.HermitianLattices.orthogonal_hyperbolicPair_isometryEquiv`: hyperbolic orthogonal decomposition and symplectic Darboux basis theorem.

**Literature-linked results**

- *theorem, exact match* — Alternating nondegeneracy, determinant-one preservation, symplectic transvection membership, finite-field hyperbolic pair counts, and the symplectic Darboux basis theorem. (56 declarations; Grove 2001; Artin 1988)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Eichler 1974](https://doi.org/10.1007/978-3-642-80764-0), *Quadratische Formen und orthogonale Gruppen*; [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*


### Symplectic Witt Extension, Group Order, and Gross Even-Degree Motive Point Counts

`PaperLib.NumberTheory.HermitianLattices.SymplecticPointCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/SymplecticPointCount.lean) · 25 public theorems · 7 definitions · 759 lines

Builds on `SymplecticHyperbolicPair` to prove symplectic Witt extension (transitivity of $\mathrm{Sp}_{2n}(F)$ on hyperbolic pairs) and the stabilizer isomorphism $\mathrm{Stab}_{\mathrm{Sp}_{2n}(F)}(e, f) \cong \mathrm{Sp}_{2(n-1)}(F)$, derives the closed-form group order $|\mathrm{Sp}_{2n}(\mathbb{F}_q)| = q^{n^2}\prod_{j=1}^n (q^{2j} - 1)$ and Gross's even-degree motive rational density $\prod_{j=1}^n (1 - q^{-2j})$ in $\mathbb{Q}$, proves the universal low-rank isomorphism $\mathrm{Sp}_2(F) \cong \mathrm{SL}_2(F)$ over any commutative ring together with concrete finite-field evaluations, and establishes the odd-dimensional degeneracy obstruction for alternating forms in all characteristics.

**Main declarations**

- `NumberTheory.HermitianLattices.exists_smul_stdHyperbolicPair_eq`, `NumberTheory.HermitianLattices.isPretransitive_finiteSymplecticSubgroup_hyperbolicPairSet`, `NumberTheory.HermitianLattices.stabilizerStdHyperbolicPairMulEquiv`, `NumberTheory.HermitianLattices.stabilizerHyperbolicPairMulEquiv`: symplectic Witt extension, transitive action on hyperbolic pairs, and stabilizer isomorphism.
- `NumberTheory.HermitianLattices.card_finiteSymplecticSubgroup`, `NumberTheory.HermitianLattices.card_finiteSymplecticSubgroupFin2n`, `NumberTheory.HermitianLattices.grossSymplecticDegree`, `NumberTheory.HermitianLattices.sum_grossSymplecticTangentDim`, `NumberTheory.HermitianLattices.gross_pointCount_density_finiteSymplecticSubgroup`, `NumberTheory.HermitianLattices.gross_pointCount_density_finiteSymplecticSubgroupFin2n`: exact order of $\mathrm{Sp}_{2n}(\mathbb{F}_q)$ and Gross motive rational density.
- `NumberTheory.HermitianLattices.stdSymplecticForm_mulVec_fin_one`, `NumberTheory.HermitianLattices.finiteSymplecticSubgroupOneMulEquivSL2`, `NumberTheory.HermitianLattices.card_finiteSymplecticSubgroup_zmod_two_one`, `NumberTheory.HermitianLattices.card_finiteSymplecticSubgroup_zmod_three_one`, `NumberTheory.HermitianLattices.card_finiteSymplecticSubgroup_zmod_two_two`: $\mathrm{Sp}_2(F) \cong \mathrm{SL}_2(F)$ over any commutative ring and concrete finite-field witnesses.
- `NumberTheory.HermitianLattices.not_nondegenerate_of_isAlt_odd`, `NumberTheory.HermitianLattices.not_nondegenerate_of_skew_odd`, `NumberTheory.HermitianLattices.exists_skew_nondegenerate_zmod_two_fin_one`: odd-dimensional degeneracy and characteristic-two sharpness.

**Literature-linked results**

- *theorem, exact match* — Symplectic Witt transitivity on hyperbolic pairs, closed-form group order of Sp_{2n}(F_q), Gross even-degree rational density formula, and odd-dimensional alternating degeneracy. (25 declarations; Grove 2001; Artin 1988; Steinberg 1968; Gross 1997)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Artin 1988](https://doi.org/10.1002/9781118164518), *Geometric Algebra*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


### Sesquilinear Gram Matrices, Determinant Norm-Classes, Orthogonal Splitting, and Norm-Absorption

`PaperLib.NumberTheory.HermitianLattices.UnimodularGram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/UnimodularGram.lean) · 85 public theorems · 12 definitions · 1,316 lines

This module develops the foundational linear and arithmetic algebra of sesquilinear and Hermitian forms over arbitrary commutative star rings `(R, star)`, without any hypothesis on `2` being invertible or on the characteristic of `R`, following R. Jacobowitz (*Amer. J. Math.* **84** (1962), 441–465, §§1–4) and G. Shimura (*Arithmetic of Quadratic Forms*, 2010, Ch. I):

1. **Gram matrices, Hermitian congruence, and `HermitianIsometric`**: for a sesquilinear form `B : M →ₗ⋆[R] M →ₗ[R] R` (conjugate-linear in the first argument and `R`-linear in the second) and a finite `R`-basis `b : Module.Basis ι R M`, we define `gramMatrix b B : Matrix ι ι R`, prove `B.IsSymm ↔ (gramMatrix b B)ᴴ = gramMatrix b B` and self-adjointness of `(gramMatrix b B).det`, establish the change-of-basis congruence law `gramMatrix b' B = Pᴴ * gramMatrix b B * P` for `P = b.toMatrix b'` together with `(gramMatrix b' B).det = StarAlgebra.starNorm P.det * (gramMatrix b B).det`, and develop the isometry equivalence relation `HermitianIsometric` and its compatibility with `LinearMap.orthSumSesq`.
2. **Determinant norm-class equivalence and unimodular bases**: we define `SameDetModStarNorm R d₁ d₂` (`∃ u : Rˣ, d₂ = StarAlgebra.starNorm (u : R) * d₁`) and `IsUnimodularBasis b B` (`B.IsSymm ∧ IsUnit (gramMatrix b B).det`), proving equivalence-relation laws, invariance of the determinant norm-class under `HermitianIsometric` across arbitrary finite `R`-bases (using invariant basis number for nontrivial commutative rings), basis and isometry invariance of unimodularity, ambient nondegeneracy, and orthogonal-sum unimodularity.
3. **Characteristic-free unimodular orthogonal complement splitting (Jacobowitz §3)**: given a submodule `N : Submodule R M` with a finite `R`-basis `bN` whose restricted Gram matrix `gramMatrix bN (B.domRestrict₁₂ N N)` has unit determinant, we construct the explicit `R`-linear orthogonal retraction `unimodularOrthogonalProj bN B : M →ₗ[R] N`, identify its kernel with `N.orthogonalBilin B`, deduce `IsCompl N (N.orthogonalBilin B)` and `N.IsNondegenerate B` in all characteristics (including characteristic `2` and dyadic rings), and establish the induced orthogonal direct sum isometry `(N × N⊥, orthSumSesq (B|_N) (B|_{N⊥})) ≃ (M, B)` whenever `B` is reflexive or Hermitian.
4. **Rank-one / diagonal forms and binary & `n`-ary unit norm-absorption**: we define `rankOneHermitian`, `diagHermitian`, and the explicit `det = 1` transition matrix `binaryNormAbsorbMatrix`, prove `gramMatrix (Pi.basisFun R (Fin n)) (diagHermitian d) = Matrix.diagonal d`, prove characteristic-free binary unit norm-absorption `HermitianIsometric (diagHermitian ![u₁, u₂]) (diagHermitian ![1, u₁ * u₂])` whenever `StarAlgebra.starNorm x + (u₁ * u₂) * StarAlgebra.starNorm y = u₁`, and deduce by induction on rank that under binary unit norm-representation every `diagHermitian u` of self-adjoint units is isometric to `diagHermitian (Fin.snoc (fun _ ↦ 1) (∏ i, u i))`.
5. **Gaussian integer and `ℤ[√2]` realizations and sharpness of unimodularity**: we construct explicit unimodular diagonal and non-diagonal Hermitian forms over `GaussianInt` and `Zsqrtd 2`, separate `⟨1, 1⟩` from `⟨1, -1⟩` over `GaussianInt` via determinant norm-classes, and prove that on `(GaussianInt², diagHermitian ![1, 1])` the nondegenerate rank-one free submodule `gaussianDiagLine` spanned by `![1, 1]` has restricted Gram determinant `2` (a non-unit in `GaussianInt`), satisfies `![1, 0] ∉ N ⊔ N⊥`, and fails `N ⊔ N⊥ = ⊤`.

**Main declarations**

- `HermitianLattices.UnimodularGram.gramMatrix`, `HermitianLattices.UnimodularGram.HermitianIsometric`, `HermitianLattices.UnimodularGram.isSymm_iff_conjTranspose_gramMatrix_eq`, `HermitianLattices.UnimodularGram.isSelfAdjoint_det_gramMatrix`, `HermitianLattices.UnimodularGram.gramMatrix_toMatrix`, `HermitianLattices.UnimodularGram.det_gramMatrix_toMatrix`: Gram matrices, Hermitian symmetry, change-of-basis congruence, and sesquilinear isometry.
- `HermitianLattices.UnimodularGram.SameDetModStarNorm`, `HermitianLattices.UnimodularGram.IsUnimodularBasis`, `HermitianLattices.UnimodularGram.HermitianIsometric.sameDetModStarNorm_det`, `HermitianLattices.UnimodularGram.IsUnimodularBasis.of_basis`, `HermitianLattices.UnimodularGram.IsUnimodularBasis.of_hermitianIsometric`: determinant norm-classes modulo unit norms and basis-invariant unimodularity.
- `HermitianLattices.UnimodularGram.unimodularOrthogonalProj`, `HermitianLattices.UnimodularGram.isCompl_orthogonalBilin_of_isUnit_det`, `HermitianLattices.UnimodularGram.isCompl_orthogonalBilin_of_isUnimodular_restrict`, `HermitianLattices.UnimodularGram.hermitianIsometric_orthSum_orthogonalBilin`: characteristic-free unimodular orthogonal projection and `N ⊕ N⊥ = M` splitting.
- `HermitianLattices.UnimodularGram.rankOneHermitian`, `HermitianLattices.UnimodularGram.diagHermitian`, `HermitianLattices.UnimodularGram.binaryNormAbsorbMatrix`, `HermitianLattices.UnimodularGram.diag_two_isometric_one_mul`, `HermitianLattices.UnimodularGram.diagHermitian_isometric_ones_snoc_prod`: diagonal Hermitian forms and characteristic-free `2 × 2` and `n × n` unit norm-absorption.
- `HermitianLattices.UnimodularGram.gaussianOffDiagForm`, `HermitianLattices.UnimodularGram.gaussianDiagLine`, `HermitianLattices.UnimodularGram.gaussianDiagLineBasis`, `HermitianLattices.UnimodularGram.not_mem_sup_orthogonalBilin_gaussianDiagLine`, `HermitianLattices.UnimodularGram.not_isCompl_orthogonalBilin_gaussianDiagLine`: concrete `GaussianInt` and `Zsqrtd 2` witnesses and sharpness of unimodularity.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free Gram change-of-basis congruence, determinant norm-class invariance, unimodular orthogonal complement splitting, and diagonal norm absorption. (85 declarations; Jacobowitz 1962; Shimura 2010)

**Sources**: [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Unramified Local Unitary Densities, Quadratic Quotients, and Sphere Fibrations

`PaperLib.NumberTheory.HermitianLattices.UnramifiedHermitianLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HermitianLattices/UnramifiedHermitianLift.lean) · 60 public theorems · 20 definitions · 934 lines

This module establishes the foundational local Euler factor trichotomy and finite congruence unitary algebra for Hermitian lattices over imaginary quadratic rings of integers, following H. Braun (1941), G. Prasad (1989), and G. Shimura (2004).

**Main declarations**

- `NumberTheory.HermitianLattices.unramifiedUnitaryDensity`, `NumberTheory.HermitianLattices.localArtinHeckeLProduct`, `NumberTheory.HermitianLattices.primitiveUnitaryCharAt`, `NumberTheory.HermitianLattices.primitiveLocalEulerDensity`, `NumberTheory.HermitianLattices.primitiveLocalLProduct`: imprimitive and primitive local unitary Euler densities and reciprocal Artin–Hecke $L$-products, plus canonical quadratic characters `chiModThree` ($\chi_{-3}$) and `chiModFour` ($\chi_{-4}$).
- `NumberTheory.HermitianLattices.primitiveLocalEulerDensity_eq_unramified_of_coprime`, `NumberTheory.HermitianLattices.primitiveLocalEulerDensity_ramified_eq_half_prod`: prime trichotomy (split, inert, ramified), agreement at all unramified primes $\gcd(p, D) = 1$, and half-rank collapse $\prod_{m=1}^{\lfloor n/2 \rfloor} (1 - p^{-2m})$ at ramified primes.
- `NumberTheory.HermitianLattices.RamifiedQuadRing`, `NumberTheory.HermitianLattices.congruenceUnitaryCount`, `NumberTheory.HermitianLattices.braunLocalDensity`, `NumberTheory.HermitianLattices.congruenceUnitaryCount_fin_two_eq_mul`, `NumberTheory.HermitianLattices.braunLocalDensity_gaussian_inert_mod3_eq_euler`: concrete finite quadratic quotient ring $R[\sqrt{-d}]$ with involution and multiplicative norm, Braun local representation density, rank-$1$ and rank-$2$ unitary sphere fibration, and exact inert lift verification at $p = 3$ for $\mathbb{Z}[i]/(3) \cong \mathbb{F}_9$.

**Literature-linked results**

- *theorem, close match* — Split/inert/ramified prime trichotomy for local unitary Euler factors, half-rank collapse at ramified primes, and finite congruence sphere fibrations. (60 declarations; Braun 1941; Prasad 1989; Shimura 2004; Gross 1997)

**Sources**: [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Braun 1941](https://doi.org/10.1007/bf02940742), *Zur Theorie der hermitischen Formen*; [Prasad 1989](https://doi.org/10.1007/bf02698841), *Volumes of S-arithmetic quotients of semi-simple groups*; [Shimura 2004](https://doi.org/10.1090/surv/109), *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*; [Gross 1997](https://doi.org/10.1007/s002220050186), *On the motive of a reductive group*


