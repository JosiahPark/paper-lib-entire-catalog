# Cohn Elkies

Area `PaperLib.Geometry.CohnElkies` of DeepMind's PaperLib: 12 modules, 307 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussianContour` | 25 | Oscillating 24D Gaussian Schwartz Integrals and Upper-Half-Plane Contours |
| `GolayUniqueness` | 1 | Uniqueness of the Extended Binary Golay Code Up to Coordinate Permutation |
| `GolayWeightDistribution` | 20 | Weight Distribution and Dodecad Projection for `[24, 12, 8]` Type II Binary Codes |
| `LeechUniqueness` | 4 | Conway's Uniqueness Theorem for the Leech Lattice under Standard Lean Axioms |
| `LinearProgrammingBound` | 19 | The Cohn–Elkies Linear Programming Bound and Periodic Optimality Reduction |
| `NormEightFrame` | 6 | Theta-Series Shell Counts and Mod-`2L` Norm-`8` Orthogonal Frames in Rank `24` |
| `PackingDensity` | 42 | Sphere Packing Density, Periodic Packings, and the Euclidean Leech Lattice |
| `PoissonBound` | 32 | Real-Part Lattice Poisson Summation and the Cohn–Elkies Linear Programming Bound |
| `RadialFourier` | 23 | Viazovska Radial Eigenfunctions of the 24-Dimensional Fourier Transform |
| `RadialLaguerre` | 20 | Radial Laguerre–Gaussian Schwartz Functions and Fourier Eigenfunctions |
| `Thetanullwerte` | 75 | Classical Jacobi Thetanullwerte, Fourth-Power Slash Laws, and Fourier Bounds |
| `WelchBound` | 40 | Projective Welch Coherence Bounds and Relative Orthogonal Projection Bounds |

### Oscillating 24D Gaussian Schwartz Integrals and Upper-Half-Plane Contours

`PaperLib.Geometry.CohnElkies.GaussianContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/GaussianContour.lean) · 25 public theorems · 5 definitions · 1,341 lines

This module develops the 24-dimensional oscillating Gaussian Schwartz family on `ℍ`, parametric Schwartz integration along oblique and imaginary-axis contours, and upper-half-plane contour deformation and Möbius transformation identities.

**Main declarations**

- `EuclideanGeometry.upperHalfGaussian24`, `EuclideanGeometry.fourier_upperHalfGaussian24`, `EuclideanGeometry.fourier_upperHalfGaussian24_eq_modular_S`, `EuclideanGeometry.exists_temperate_seminorm_upperHalfGaussian24`.
- `EuclideanGeometry.schwartzGaussianIntegral`, `EuclideanGeometry.fourier_schwartzGaussianIntegral`, `EuclideanGeometry.schwartzObliqueIntegral`, `EuclideanGeometry.schwartzImagRayIntegral`, `EuclideanGeometry.fourier_schwartzObliqueIntegral_zero`, `EuclideanGeometry.fourier_schwartzImagRayIntegral`, `EuclideanGeometry.fourier_schwartzObliqueIntegral_moebius`.
- `EuclideanGeometry.isExactOn_im_pos`, `EuclideanGeometry.integral_Ioi_one_eq_integral_Ioo_inv`, `EuclideanGeometry.integral_vertical_ray_eq_oblique_add_imag_ray`, `EuclideanGeometry.integral_moebius_oblique_eq_oblique`.

**Literature-linked results**

- *theorem, exact match* — 24-dimensional complex Gaussian exp(pi i z ||x||^2) and Schwartz-valued contour integrals along vertical, oblique, and imaginary rays. (4 declarations; Viazovska 2017; Cohn & Elkies 2003)
- *theorem, exact match* — Fourier-transform laws under z -> -1/z and Cauchy contour deformation identities for 24D Gaussian Schwartz integrals. (4 declarations; Viazovska 2017; Stein & Weiss 1972)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Viazovska 2017](https://doi.org/10.4007/annals.2017.185.3.7), *The sphere packing problem in dimension 8*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Uniqueness of the Extended Binary Golay Code Up to Coordinate Permutation

`PaperLib.Geometry.CohnElkies.GolayUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/GolayUniqueness.lean) · 1 public theorems · 20 definitions · 1,033 lines

This module completes Pless's uniqueness theorem for `[24, 12, 8]` Type II binary linear codes in standard Lean axioms: building on `PaperLib.Geometry.CohnElkies.GolayWeightDistribution`, we normalize any such code `C` by coordinate permutations onto an explicit `12 × 24` dodecad generator matrix, deducing `TauCeti.IsPermutationEquivalent C code`.

**Main declarations**

- `TauCeti.BinaryGolay.isPermutationEquivalent_code_of_isTypeII`.
- `TauCeti.BinaryGolay.instNontrivialTypeIIMinEightCode`.

**Literature-linked results**

- *theorem, exact match* — Pless's theorem that every binary [24, 12, 8] doubly-even self-dual (Type II) code is permutation-equivalent to the extended binary Golay code. (1 declaration; Pless 1968; MacWilliams & Sloane 1977; Conway & Sloane 1999)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Pless 1968](https://doi.org/10.1016/s0021-9800(68)80067-5), *On the uniqueness of the Golay codes*


### Weight Distribution and Dodecad Projection for `[24, 12, 8]` Type II Binary Codes

`PaperLib.Geometry.CohnElkies.GolayWeightDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/GolayWeightDistribution.lean) · 20 public theorems · 2 definitions · 812 lines

This module establishes the Pless power-moment weight enumerator formulas and the dodecad coordinate-projection structure for arbitrary `[24, 12, 8]` Type II binary linear codes:

1. **Exact weight distribution and dodecad existence**: Using linear surjectivity of single-coordinate and two-coordinate evaluations on `C = C^⊥`, we compute `∑_{c ∈ C} w(c) = 49152` and `∑_{c ∈ C} w(c)(w(c) - 1) = 565248`, deducing `A_8 = 759`, `A_12 = 2576`, `A_16 = 759`, and the existence of a dodecad (`hammingNorm d = 12`).
2. **Dodecad projection structure**: Aligning a dodecad with `{0..11}` places both `leftDodecad = (1^12 | 0^12)` and `rightDodecad = (0^12 | 1^12)` in `C`, identifies the left projection of `C` with the 11-dimensional even-weight code on `Fin 12`, and attaches to every even-weight vector `x` on `Fin 12` a unique `y` on `Fin 12` with `y 11 = 0` and `Fin.append x y ∈ C`.

**Main declarations**

- `TauCeti.BinaryGolay.finrank_eq_twelve_of_isTypeII`, `TauCeti.BinaryGolay.card_eq_4096_of_isTypeII`, `TauCeti.BinaryGolay.hammingNorm_mem_of_isTypeII`.
- `TauCeti.BinaryGolay.card_weight_eight_of_isTypeII`, `TauCeti.BinaryGolay.card_weight_twelve_of_isTypeII`, `TauCeti.BinaryGolay.exists_dodecad_of_isTypeII`.
- `TauCeti.BinaryGolay.leftDodecad`, `TauCeti.BinaryGolay.rightDodecad`, `TauCeti.BinaryGolay.exists_unique_right_of_even_left`, `TauCeti.BinaryGolay.hammingNorm_right_eq_six_of_left_two`.

**Literature-linked results**

- *theorem, exact match* — Complementary 12-coordinate dodecad projections of a length-24 binary vector. (2 declarations; Pless 1968; MacWilliams & Sloane 1977; Conway & Sloane 1999)
- *theorem, exact match* — Dimension 12, cardinality 4096, allowed weights {0, 8, 12, 16, 24}, octad count 759, and dodecad splitting for [24, 12, 8] Type II codes. (5 declarations; Pless 1968; MacWilliams & Sloane 1977)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Pless 1968](https://doi.org/10.1016/s0021-9800(68)80067-5), *On the uniqueness of the Golay codes*


### Conway's Uniqueness Theorem for the Leech Lattice under Standard Lean Axioms

`PaperLib.Geometry.CohnElkies.LeechUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/LeechUniqueness.lean) · 4 public theorems · 14 definitions · 1,305 lines

This module proves Conway's 1969 uniqueness theorem for rootless even unimodular lattices of rank `24` under standard Lean axioms (`0` megatheorems): every even unimodular `ℤ`-lattice `L` in a `24`-dimensional real inner product space `E` whose nonzero vectors satisfy `4 ≤ ‖x‖ ^ 2` is isometric (`E ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 24)`) to `EuclideanGeometry.leechEuclideanLattice`, and every positive definite rootless even unimodular `TauCeti.IntegralLattice` of rank `24` is isometric to `TauCeti.leechLattice`.

**Main declarations**

- `EuclideanGeometry.exists_linearIsometryEquiv_map_eq_leechEuclideanLattice`.
- `EuclideanGeometry.exists_linearIsometryEquiv_leechEuclideanLattice`.
- `TauCeti.IntegralLattice.nonempty_isometry_leechLattice_of_four_le_norm`.
- `TauCeti.IntegralLattice.nonempty_isometry_leechLattice_of_vectorsOfNorm_two_eq_empty`.

**Literature-linked results**

- *theorem, exact match* — Conway's characterization: every even unimodular lattice of rank 24 with no norm-2 roots is isometric to the Leech lattice. (4 declarations; Conway 1969; Conway & Sloane 1999; Ebeling 2012)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Conway 1969](https://doi.org/10.1007/bf01389796), *A characterisation of Leech's lattice*


### The Cohn–Elkies Linear Programming Bound and Periodic Optimality Reduction

`PaperLib.Geometry.CohnElkies.LinearProgrammingBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/LinearProgrammingBound.lean) · 19 public theorems · 3 definitions · 1,310 lines

This module proves the general Cohn–Elkies linear programming upper bound for Euclidean sphere packings in arbitrary dimension (for general non-periodic packings as well as periodic packings) together with the Cohn–Elkies complementary-slackness reduction from optimal periodic unit-sphere packings to rootless even unimodular Euclidean lattices:

1. **Real-valued Schwartz lifting and Cohn–Elkies test functions**: `EuclideanGeometry.schwartzToComplex`, `EuclideanGeometry.schwartzRe`, `EuclideanGeometry.IsCohnElkiesFunction`, and the Poisson double-sum identity `EuclideanGeometry.poisson_double_sum_periodic` over any full `ℤ`-lattice `Λ`.
2. **Periodic and general Cohn–Elkies linear programming bounds**: `EuclideanGeometry.card_le_covolume_of_schwartz`, `EuclideanGeometry.upperPackingDensity_periodicPointSet_le_of_schwartz`, `EuclideanGeometry.upperPackingDensity_le_volume_ball_of_schwartz`, `EuclideanGeometry.optimalSpherePackingDensity_le_volume_ball`, `EuclideanGeometry.optimalSpherePackingDensity_le_of_isCohnElkiesFunction`, and `EuclideanGeometry.euclideanSpherePackingConstant_le`.
3. **Complementary slackness and periodic optimality reduction**: `EuclideanGeometry.forall_mem_rootless_even_unimodular_of_periodic_optimal` and `EuclideanGeometry.exists_rootless_even_unimodular_of_periodic_optimal`, proving that if a Cohn–Elkies function for `r = 2` is strictly negative at every norm `‖x‖ ≥ 2` with `‖x‖ ^ 2 ∉ {2k : k ≥ 2}`, then for every `v₀ ∈ T` the shifted point set `(Λ + T) - v₀` of an optimal unit-radius periodic packing is a rootless even unimodular full `ℤ`-lattice.

**Main declarations**

- `EuclideanGeometry.schwartzToComplex`, `EuclideanGeometry.schwartzRe`, `EuclideanGeometry.IsCohnElkiesFunction`.
- `EuclideanGeometry.poisson_double_sum_periodic`, `EuclideanGeometry.card_le_covolume_of_schwartz`, `EuclideanGeometry.upperPackingDensity_periodicPointSet_le_of_schwartz`.
- `EuclideanGeometry.upperPackingDensity_le_volume_ball_of_schwartz`, `EuclideanGeometry.optimalSpherePackingDensity_le_volume_ball`, `EuclideanGeometry.optimalSpherePackingDensity_le_of_isCohnElkiesFunction`, `EuclideanGeometry.euclideanSpherePackingConstant_le`.
- `EuclideanGeometry.forall_mem_rootless_even_unimodular_of_periodic_optimal`, `EuclideanGeometry.exists_rootless_even_unimodular_of_periodic_optimal`.

**Literature-linked results**

- *theorem, exact match* — Admissible Cohn-Elkies auxiliary Schwartz functions (f(0) = f_hat(0) > 0, f(x) &lt;= 0 for ||x|| >= r, f_hat >= 0). (3 declarations; Cohn & Elkies 2003; Viazovska 2017)
- *theorem, exact match* — Cohn-Elkies linear programming upper bound on sphere packing density in R^d and forced rootless even unimodular lattice structure at sharp equality. (4 declarations; Cohn & Elkies 2003; Conway 1969)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*; [Viazovska 2017](https://doi.org/10.4007/annals.2017.185.3.7), *The sphere packing problem in dimension 8*; [Conway 1969](https://doi.org/10.1007/bf01389796), *A characterisation of Leech's lattice*


### Theta-Series Shell Counts and Mod-`2L` Norm-`8` Orthogonal Frames in Rank `24`

`PaperLib.Geometry.CohnElkies.NormEightFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/NormEightFrame.lean) · 6 public theorems · 2 definitions · 427 lines

This module establishes the first half of Conway's uniqueness proof (under standard Lean axioms) for rootless even unimodular `ℤ`-lattices `L` of rank `24`:

1. **Exact low-weight representation numbers**: Using `ZLattice.IsEven.representationNumber_four_of_rootless` and `ZLattice.IsEven.representationNumber_two_mul_of_finrank_eq_twenty_four` together with `τ(2) = -24`, `τ(3) = 252`, and `τ(4) = -1472`, we prove `r_L(2) = 0`, `r_L(4) = 196560`, `r_L(6) = 16773120`, and `r_L(8) = 398034000`.
2. **Mod-`2L` coset geometry and orthogonal norm-`8` frame extraction**: In `L ⧸ 2L` (`|L ⧸ 2L| = 2^24 = 16777216`), distinct non-antipodal lattice vectors `u, v` in the same `2L`-coset satisfy `16 ≤ ‖u‖^2 + ‖v‖^2`, with equality `‖u‖^2 = ‖v‖^2 = 8` forcing `⟪u, v⟫ = 0`. Counting the disjoint images of `{0}`, the norm-`4` shell (`98280` cosets), and the norm-`6` shell (`8386560` cosets) leaves at most `8292375` cosets for the `398034000 = 48 * 8292375` norm-`8` vectors, producing a single `2L`-coset containing `24` pairwise orthogonal norm-`8` vectors `f : Fin 24 → L`.

**Main declarations**

- `EuclideanGeometry.representationNumber_two_of_four_le_norm_sq`, `EuclideanGeometry.representationNumber_four_of_four_le_norm_sq`, `EuclideanGeometry.representationNumber_six_of_four_le_norm_sq`, `EuclideanGeometry.representationNumber_eight_of_four_le_norm_sq`.
- `EuclideanGeometry.IsNormEightFrame`, `EuclideanGeometry.exists_isNormEightFrame_of_four_le_norm_sq`.

**Literature-linked results**

- *theorem, exact match* — Orthogonal frame of 24 norm-8 vectors (Conway's coordinate cross) in a rank-24 even unimodular lattice. (1 declaration; Conway 1969; Conway & Sloane 1999; Ebeling 2012)
- *theorem, exact match* — Shell counts r_2 = 0, r_4 = 196560, r_6, r_8 via modular forms and existence of a mod-2L norm-8 orthogonal frame. (5 declarations; Conway 1969; Conway & Sloane 1999)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Conway 1969](https://doi.org/10.1007/bf01389796), *A characterisation of Leech's lattice*


### Sphere Packing Density, Periodic Packings, and the Euclidean Leech Lattice

`PaperLib.Geometry.CohnElkies.PackingDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/PackingDensity.lean) · 42 public theorems · 12 definitions · 1,124 lines

This module develops the measure-theoretic density theory of congruent sphere packings in finite-dimensional real inner product spaces, exact asymptotic density formulas for periodic packings over full `ℤ`-lattices, and the canonical isometric realization of the Leech lattice in `EuclideanSpace ℝ (Fin 24)`:

1. **Upper and centered sphere packing densities**: `EuclideanGeometry.ballCoveredVolume`, `EuclideanGeometry.localPackingDensity`, `EuclideanGeometry.centeredUpperPackingDensity`, `EuclideanGeometry.upperPackingDensity`, `EuclideanGeometry.optimalSpherePackingDensity`, and `EuclideanGeometry.euclideanSpherePackingConstant`, with invariance under translations, linear isometry equivalences, and positive homotheties.
2. **Periodic sphere packings**: `EuclideanGeometry.periodicPointSet`, `EuclideanGeometry.IsPeriodicCosetRep`, coset deduplication, and the exact uniform asymptotic density theorem proving that both `centeredUpperPackingDensity` and `upperPackingDensity` of a periodic radius-`r` sphere packing equal `|T| * volume.real (ball 0 r) / ZLattice.covolume Λ`.
3. **Euclidean Leech lattice (`EuclideanGeometry.leechEuclideanLattice`)**: canonical isometric embedding of `TauCeti.leechLattice` into `EuclideanSpace ℝ (Fin 24)` (`x_i = q_i / √2`), proving evenness, unimodularity (`covolume = 1`), minimum nonzero squared norm `4` (radius-`1` sphere packing), and exact packing density `π ^ 12 / 12!`.

**Main declarations**

- `EuclideanGeometry.ballCoveredVolume`, `EuclideanGeometry.localPackingDensity`, `EuclideanGeometry.centeredUpperPackingDensity`, `EuclideanGeometry.upperPackingDensity`, `EuclideanGeometry.optimalSpherePackingDensity`, `EuclideanGeometry.euclideanSpherePackingConstant`.
- `EuclideanGeometry.periodicPointSet`, `EuclideanGeometry.IsPeriodicCosetRep`, `EuclideanGeometry.exists_isPeriodicCosetRep_eq`, `EuclideanGeometry.tendsto_localPackingDensity_periodicPointSet_uniform`, `EuclideanGeometry.upperPackingDensity_periodicPointSet`, `EuclideanGeometry.centeredUpperPackingDensity_periodicPointSet`.
- `EuclideanGeometry.leechRealSpaceEquiv`, `EuclideanGeometry.leechEuclideanLattice`, `EuclideanGeometry.mem_leechEuclideanLattice_iff`, `EuclideanGeometry.isEven_leechEuclideanLattice`, `EuclideanGeometry.isUnimodular_leechEuclideanLattice`, `EuclideanGeometry.four_le_norm_sq_leechEuclideanLattice`, `EuclideanGeometry.isSpherePacking_leechEuclideanLattice`, `EuclideanGeometry.upperPackingDensity_leechEuclideanLattice`.

**Literature-linked results**

- *theorem, exact match* — Upper and centered packing densities, optimal sphere packing density, periodic packings, and the Euclidean Leech lattice. (8 declarations; Conway & Sloane 1999; Cohn & Elkies 2003)
- *theorem, exact match* — Unimodularity, minimal squared norm 4, and exact packing density pi^12 / 12! of the Leech lattice in R^{24}. (5 declarations; Conway & Sloane 1999; Cohn & Elkies 2003)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Real-Part Lattice Poisson Summation and the Cohn–Elkies Linear Programming Bound

`PaperLib.Geometry.CohnElkies.PoissonBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/PoissonBound.lean) · 32 public theorems · 5 definitions · 668 lines

Real-valued Schwartz functions embedded into complex Schwartz space, real-part Poisson summation over full Euclidean lattices, the Cohn–Elkies linear programming upper bound on inverse lattice covolume, the minimal-norm `1` lattice predicate `ZLattice.IsUnitMinNorm`, and the exact density bridge to `EuclideanGeometry.latticePackingDensity` with an explicit Gaussian difference witness in every positive dimension.

**Main declarations**

- **Real-to-complex Schwartz embedding and real Gaussians (`SchwartzMap`)**: `SchwartzMap.ofRealSchwartz`, `SchwartzMap.ofRealSchwartz_def`, `SchwartzMap.ofRealSchwartz_apply`, `SchwartzMap.fourier_ofRealSchwartz_zero`, `SchwartzMap.fourier_ofRealSchwartz_zero_re`, `SchwartzMap.fourier_ofRealSchwartz_zero_im`, `SchwartzMap.realGaussian`, `SchwartzMap.realGaussian_def`, `SchwartzMap.realGaussian_apply`, `SchwartzMap.ofRealSchwartz_realGaussian`, `SchwartzMap.fourier_ofRealSchwartz_realGaussian`, `SchwartzMap.fourier_ofRealSchwartz_realGaussian_re`.
- **Real-part lattice Poisson summation & Cohn–Elkies covolume bound (`ZLattice`)**: `ZLattice.summable_real_schwartz`, `ZLattice.summable_abs_real_schwartz`, `ZLattice.summable_dual_re_fourier`, `ZLattice.tsum_real_schwartz_eq_covolume_inv_mul_tsum_dual`, `ZLattice.covolume_inv_mul_fourier_zero_le_tsum`, `ZLattice.covolume_inv_mul_fourier_zero_le_tsum_of_complexOrder`, `ZLattice.tsum_real_schwartz_eq_add_tsum_ne_zero`, `ZLattice.covolume_inv_le_of_cohnElkies`.
- **Unit minimal-norm lattices (`ZLattice`)**: `ZLattice.IsUnitMinNorm`, `ZLattice.isUnitMinNorm_def`, `ZLattice.isUnitMinNorm_iff`, `ZLattice.IsUnitMinNorm.exists_norm_eq_one`, `ZLattice.IsUnitMinNorm.norm_ge_one`, `ZLattice.IsUnitMinNorm.isLeast_norm`, `ZLattice.isUnitMinNorm_span_orthonormalBasis`.
- **Unit-ball volume, packing density bridge, and Cohn–Elkies witness (`EuclideanGeometry`)**: `EuclideanGeometry.unitBallVolume`, `EuclideanGeometry.unitBallVolume_def`, `EuclideanGeometry.unitBallVolume_pos`, `EuclideanGeometry.volume_real_unitBall_eq_unitBallVolume`, `EuclideanGeometry.latticePackingDensity_eq_unitBallVolume_div_two_pow_mul_sSup`, `EuclideanGeometry.latticePackingDensity_le_of_cohnElkies`, `EuclideanGeometry.cohnElkiesGaussianWitness`, `EuclideanGeometry.cohnElkiesGaussianWitness_def`, `EuclideanGeometry.cohnElkiesGaussianWitness_apply`, `EuclideanGeometry.exists_cohnElkies_schwartz_witness`.

**Literature-linked results**

- *theorem, exact match* — Real Gaussian Schwartz functions, unit minimal-norm lattices, unit-ball volume formula, and explicit Gaussian Cohn-Elkies witness. (5 declarations; Cohn & Elkies 2003; Stein & Weiss 1972)
- *theorem, exact match* — Cohn-Elkies upper bound for lattice sphere packing density via Poisson summation and explicit Schwartz witness. (3 declarations; Cohn & Elkies 2003)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Viazovska Radial Eigenfunctions of the 24-Dimensional Fourier Transform

`PaperLib.Geometry.CohnElkies.RadialFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/RadialFourier.lean) · 23 public theorems · 9 definitions · 1,338 lines

This module constructs radial Schwartz `+1` and `-1` eigenfunctions for the 24-dimensional Euclidean Fourier transform on `EuclideanSpace ℝ (Fin 24)` from upper-half-plane quasimodular and modular kernels via four-piece contour integral transforms.

**Main declarations**

- `EuclideanGeometry.isOpen_lt_re_sq`, `EuclideanGeometry.ofReal_mem_lt_re_sq`, `EuclideanGeometry.isConnected_lt_re_sq`, `EuclideanGeometry.differentiable_integral_exp_sq_Ioo`, `EuclideanGeometry.differentiableOn_integral_imag_exp_sq_Ioi`.
- `EuclideanGeometry.viazovskaPlusProfile`, `EuclideanGeometry.differentiableOn_viazovskaPlusProfile`, `EuclideanGeometry.viazovskaPlusProfile_of_two_lt`, `EuclideanGeometry.viazovskaPlusSchwartz`, `EuclideanGeometry.fourier_viazovskaPlusSchwartz`.
- `EuclideanGeometry.viazovskaMinusProfile`, `EuclideanGeometry.differentiableOn_viazovskaMinusProfile`, `EuclideanGeometry.viazovskaMinusProfile_of_two_lt`, `EuclideanGeometry.viazovskaMinusSchwartz`, `EuclideanGeometry.fourier_viazovskaMinusSchwartz`, `EuclideanGeometry.fourier_upperHalfGaussian24_I`, `EuclideanGeometry.exists_radial_plus_eigenfunction24_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Viazovska-style (+1) and (-1) radial Fourier eigenfunction profiles and Schwartz functions in dimension 24. (4 declarations; Viazovska 2017; Cohn & Elkies 2003)
- *theorem, exact match* — Analyticity, contour representation for ||x|| > sqrt(2), and Fourier (-1)-eigenfunction identity in R^{24}. (4 declarations; Viazovska 2017)

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Viazovska 2017](https://doi.org/10.4007/annals.2017.185.3.7), *The sphere packing problem in dimension 8*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Radial Laguerre–Gaussian Schwartz Functions and Fourier Eigenfunctions

`PaperLib.Geometry.CohnElkies.RadialLaguerre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/RadialLaguerre.lean) · 20 public theorems · 3 definitions · 710 lines

Constructs radial polynomial–Gaussian Schwartz functions `SchwartzMap.radialPolyGaussian` on real inner product spaces, proves the Cohn–Elkies Fourier eigenfunction theorem showing that for every dimension `n ≥ 1` and degree `k : ℕ` the radial generalized Laguerre–Gaussian function `x ↦ L_k^{(n / 2 - 1)}(2π ‖x‖²) exp (-π ‖x‖²)` on `EuclideanSpace ℝ (Fin n)` has Fourier transform eigenvalue `(-1) ^ k`, and develops dual Laguerre polynomial combinations (`Polynomial.laguerreCombo` and `Polynomial.laguerreDualCombo`) with their scale-`τ₀` Fourier pair.

**Main declarations**

- **Dual generalized Laguerre combinations** (`namespace Polynomial`): `Polynomial.laguerreCombo`, `Polynomial.laguerreCombo_def`, `Polynomial.laguerreDualCombo`, `Polynomial.laguerreDualCombo_def`, `Polynomial.map_laguerreCombo`, `Polynomial.map_laguerreDualCombo`, `Polynomial.eval_laguerreCombo`, `Polynomial.eval_laguerreDualCombo`, `Polynomial.laguerreDualCombo_signed`.
- **Radial polynomial–Gaussian Schwartz functions** (`namespace SchwartzMap`): `SchwartzMap.radialPolyGaussian`, `SchwartzMap.radialPolyGaussian_def`, `SchwartzMap.radialPolyGaussian_apply`, `SchwartzMap.coe_radialPolyGaussian`, `SchwartzMap.radialPolyGaussian_zero`, `SchwartzMap.radialPolyGaussian_add`, `SchwartzMap.radialPolyGaussian_C_mul`, `SchwartzMap.radialPolyGaussian_sum`.
- **Laguerre–Gaussian Fourier eigenfunctions and scale-`τ₀` rescaling** (`namespace SchwartzMap`): `SchwartzMap.fourier_radialPolyGaussian_genLaguerre`, `SchwartzMap.fourier_radialPolyGaussian_laguerreCombo`, `SchwartzMap.fourier_radialPolyGaussian_laguerreCombo_rescaled`, `SchwartzMap.fourier_radialPolyGaussian_laguerreCombo_rescaled_zero`, `SchwartzMap.fourier_radialPolyGaussian_zero_deg`, `SchwartzMap.fourier_radialPolyGaussian_one_deg`.

**Literature-linked results**

- *theorem, exact match* — Generalized Laguerre polynomial expansions, alternating-sign dual expansions, and radial polynomial-Gaussian Schwartz functions. (3 declarations; Szegő 1939; Cohn & Elkies 2003; Stein & Weiss 1972)
- *theorem, exact match* — Exact (-1)^k Fourier eigenvalue identity for generalized Laguerre-Gaussian radial Schwartz functions in R^d. (3 declarations; Szegő 1939; Cohn & Elkies 2003)

**Sources**: [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Cohn & Elkies 2003](https://doi.org/10.4007/annals.2003.157.689), *New upper bounds on sphere packings I*


### Classical Jacobi Thetanullwerte, Fourth-Power Slash Laws, and Fourier Bounds

`PaperLib.Geometry.CohnElkies.Thetanullwerte` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/Thetanullwerte.lean) · 75 public theorems · 18 definitions · 1,347 lines

Classical Jacobi Thetanullwerte $\Theta_{00}, \Theta_{01}, \Theta_{10}$ on $\mathbb{H}$, slash laws, $\Theta_{01}^4 + \Theta_{10}^4 = \Theta_{00}^4$, $(\Theta_{00}^4 \Theta_{01}^4 \Theta_{10}^4)^2 = 256\,\Delta$, and Fourier polynomial growth bounds.

**Main declarations**

- `thetaNull00`, `thetaNull01`, `thetaNull10`, `thetaNull01_pow_four_add_thetaNull10_pow_four`, `thetaNull_pow_four_prod_sq_eq_discriminant`, `abs_coeff_mul_le_of_poly_bound`.

**Literature-linked results**

- *theorem, exact match* — Classical Jacobi theta constants theta_{00}, theta_{01}, theta_{10}, Eisenstein q-expansion coefficients, and fourth-power theta coefficients. (7 declarations; Zagier 2008; Apostol 1990; Viazovska 2017)
- *theorem, exact match* — Series representations, holomorphicity on the upper half-plane, and polynomial Fourier-coefficient growth bounds for Jacobi thetanullwerte. (5 declarations; Zagier 2008; Apostol 1990)

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0_1), *Elliptic Modular Forms and Their Applications*; [Viazovska 2017](https://doi.org/10.4007/annals.2017.185.3.7), *The sphere packing problem in dimension 8*


### Projective Welch Coherence Bounds and Relative Orthogonal Projection Bounds

`PaperLib.Geometry.CohnElkies.WelchBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CohnElkies/WelchBound.lean) · 40 public theorems · 6 definitions · 720 lines

In a finite-dimensional real inner product space `E` of dimension `d = Module.finrank ℝ E`, any finite family `u : ι → E` of unit vectors satisfies the coordinate-free Gram trace–Frobenius inequality `(|ι| : ℝ) ^ 2 ≤ d * ∑ i, ∑ j, ⟪u i, u j⟫_ℝ ^ 2`. When off-diagonal inner products satisfy `|⟪u i, u j⟫_ℝ| ≤ c` with `0 ≤ c` and `d * c ^ 2 < 1`, this yields the projective Welch (or Rankin coherence) cardinality bound `(|ι| : ℝ) ≤ d * (1 - c ^ 2) / (1 - d * c ^ 2)`.

**Main declarations**

- `InnerProductGeometry.card_sq_le_finrank_mul_sum_inner_sq`, `InnerProductGeometry.card_mul_one_sub_finrank_mul_sq_le`, `InnerProductGeometry.card_le_of_abs_inner_le`, `InnerProductGeometry.card_le_floor_of_abs_inner_le`: Gram fourth-moment / Frobenius lower bound and division-free, real, and integer-floor projective Welch bounds.
- `InnerProductGeometry.orthUnitProjVec`, `InnerProductGeometry.orthUnitProj`, `InnerProductGeometry.inner_orthUnitProjVec_anchor`, `InnerProductGeometry.orthUnitProjVec_mem_orthogonal`, `InnerProductGeometry.norm_orthUnitProj`, `InnerProductGeometry.inner_orthUnitProj`, `InnerProductGeometry.abs_inner_orthUnitProj_le`: normalized projection onto `(ℝ ∙ u)ᗮ` and exact norm, inner-product, and coherence-transfer formulas.
- `InnerProductGeometry.card_le_of_abs_inner_le_of_unit_anchor`, `InnerProductGeometry.card_le_floor_of_abs_inner_le_of_unit_anchor`: relative Welch coherence bounds relative to a unit anchor vector.
- `InnerProductGeometry.welchBound_eq_stdOrthonormalBasis`, `InnerProductGeometry.planarEquilateralFrame`, `InnerProductGeometry.welchBound_eq_planarEquilateralFrame`, `InnerProductGeometry.planarThresholdFrame`, `InnerProductGeometry.not_card_le_welchBound_planarThresholdFrame`, `InnerProductGeometry.tetrahedralAnchor`, `InnerProductGeometry.tetrahedralCapFrame`, `InnerProductGeometry.relativeWelchBound_eq_tetrahedralCapFrame`: sharpness and threshold benchmark witnesses.

**Literature-linked results**

- *theorem, exact match* — Orthogonal complement unit projections, planar equilateral tight frame, threshold frame, and tetrahedral spherical cap frame. (5 declarations; Welch 1974; Delsarte, Goethals & Seidel 1977)
- *theorem, exact match* — Welch's coherence inequality for unit vectors in an inner product space, cardinality bound, threshold sharpness, and relative bound achieved by a tetrahedral frame. (5 declarations; Welch 1974; Delsarte, Goethals & Seidel 1977)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*


