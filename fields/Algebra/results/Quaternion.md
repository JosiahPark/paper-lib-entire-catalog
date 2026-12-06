# Quaternion

Area `PaperLib.Algebra.Quaternion` of DeepMind's PaperLib: 24 modules, 1,980 public theorems, 255 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AttitudeRotation` | 105 | Three-Dimensional Attitude Rotations, Axis–Angle Quaternions, and Kinematics |
| `AxisAngle` | 98 | Pure Roots of Minus One and Axis-Angle Decomposition for Quaternions |
| `Basic` | 76 | Reduced trace, Cayley–Hamilton identity, and multiplication determinants on quaternions |
| `BinaryPolyhedral` | 68 | Finite Binary Polyhedral Subgroups of Unit Quaternions |
| `Biquaternion` | 110 | Complexified Quaternions (Biquaternions), Complex Semi-Norm, and Roots of `-1` |
| `CartanNumber` | 164 | Cartan Numbers over a Commutative Ring |
| `DarbouxMotion` | 10 | Vertical Darboux Motion Polynomials, Planar Trajectories, and Three-Factor Impossibility |
| `DualQuaternion` | 86 | Dual Quaternion Algebras, Klein-Four Involutions, and Study's Quadric |
| `Frobenius` | 66 | Frobenius trace pairings, Azumaya criterion, and separability idempotents on quaternions |
| `HuangSoSystem` | 47 | Negative-Parameter Division Quaternions and the Huang–So Coupled System |
| `HybridNumber` | 85 | Hybrid Numbers over a Commutative Ring |
| `HybridNumberAnalysis` | 95 | Hybrid Numbers: Quadratic Norm Form, Functoriality, Split Quaternions, and Product Topology |
| `KinematicsSymplectic` | 82 | Quaternion Attitude Kinematics Matrix and Canonical Darboux Symplectic Structure |
| `KleinClassification` | 2 | Klein's Classification of Finite Subgroups of `unitary ℍ[ℝ]` and `SU(2)` |
| `MotionPolynomial` | 136 | Dual Quaternion Motion Polynomials and Projective Study Kinematics |
| `PureLie` | 82 | Pure Quaternions, Characteristic-Free Cross Product, and Inner Derivations |
| `QuadraticEquation` | 50 | Complete Classification of Quadratic Equations in Real Division Quaternions |
| `QuaternionOrder` | 18 | Split Quaternion Orders in `M₂(ℝ)` and Commensurators |
| `QuaternionOrderRigidity` | 3 | Axis-Automorphism Rigidity and Isoaxial Commensurability for Quaternion Orders |
| `RigidScrew` | 30 | Rigid-Body Screw Actions and Semidirect-Product Structure of Unit Dual Quaternions |
| `RotationCover` | 92 | The Quaternionic Double Cover of $\mathrm{SO}(4)$, $\mathrm{U}(2)$, and Hopf Equivariance |
| `SpatialRotation` | 66 | Unit Quaternions and Three-Dimensional Spatial Rotations |
| `SplitQuaternion` | 205 | Split Quaternions (Coquaternions): Involutions, Matrix Representations, Exponential, and Rotors |
| `ThreeParamQuaternion` | 204 | Three-Parameter Generalized Quaternion Algebras |

### Three-Dimensional Attitude Rotations, Axis–Angle Quaternions, and Kinematics

`PaperLib.Algebra.Quaternion.AttitudeRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/AttitudeRotation.lean) · 105 public theorems · 7 definitions · 902 lines

Real Hamilton quaternion representation of three-dimensional proper rotations $\mathrm{SO}(3)$, continuous-time rigid-body attitude kinematics, and the geodesic attitude angle on $\mathrm{SO}(3)$:

1. **Pure quaternion vector embedding** (`Quaternion.pureOfVec`, `Quaternion.vecOfQuat`): coordinate identification between $\mathbb{R}^3$ and pure Hamilton quaternions, norm-square isometry, and the pure Hamilton product formula in terms of dot and cross products.
2. **Axis–angle quaternions** (`Quaternion.axisAngle`): Hamilton half-angle parametrization $\cos(\theta/2) + \sin(\theta/2)\,u$, unit norm for unit axes, conjugation/periodicity laws, and composition along a common unit axis.
3. **Hamilton rotation matrix and double cover** (`Quaternion.rotMatrix`, `Quaternion.toSO3Hom`): homogeneous degree-$2$ rotation matrix on $\mathbb{H}[\mathbb{R}]$, unconditional conjugation identity $\mathrm{pure}(R(q)v) = q\,\mathrm{pure}(v)\,\overline{q}$, multiplicativity, orthogonality, determinant $\mathrm{nrd}(q)^3$, trace $4q_{\mathrm{re}}^2 - \mathrm{nrd}(q)$, double cover homomorphism $\mathrm{U}(\mathbb{H}[\mathbb{R}]) \to \mathrm{SO}(3)$ with kernel $\{\pm 1\}$, dot- and cross-product preservation, and Rodrigues' rotation formula.
4. **Attitude kinematic matrix and continuous-time derivatives** (`Quaternion.kinematicMatrix`): the $4 \times 3$ kinematic operator $W(q)$ satisfying $W(q)\omega \leftrightarrow q\,\mathrm{pure}(\omega)$, exact orthogonality and Gram identities, tangential projection norm, Cauchy–Schwarz directional bound, norm preservation, unconditional matrix kinematics $\dot{R} = R\widehat{\omega}$, and signed-dot-product attitude-error rate.
5. **Geodesic attitude angle** (`Quaternion.attitudeAngle`): the $\mathrm{SO}(3)$ geodesic angle $2\arccos|q_1 \cdot q_2| \in [0, \pi]$, double-cover invariance, zero-angle characterization, axis–angle evaluation, and trace identity $1 + 2\cos\Theta(q_1, q_2) = \mathrm{tr}(R(q_1)^\top R(q_2))$.
6. **Nontrivial witnesses**: quarter-turn about $e_3$, antipodal double-cover collision, and non-unit matrix failure to lie in $\mathrm{SO}(3)$.

**Main declarations**

- `Quaternion.pureOfVec`, `Quaternion.vecOfQuat`, `Quaternion.pureOfVec_mul_pureOfVec`: embedding of `Fin 3 → ℝ` into pure quaternions and its Hamilton product.
- `Quaternion.axisAngle`, `Quaternion.normSq_axisAngle`, `Quaternion.axisAngle_mul_axisAngle`: Hamilton axis–angle quaternion and same-axis composition.
- `Quaternion.rotMatrix`, `Quaternion.pureOfVec_rotMatrix_mulVec`, `Quaternion.toSO3Hom`, `Quaternion.toSO3Hom_eq_one_iff`, `Quaternion.rotMatrix_axisAngle_mulVec`: 3×3 Hamilton rotation matrix, double cover `unitary ℍ[ℝ] →* SO(3)`, and Rodrigues' formula.
- `Quaternion.kinematicMatrix`, `Quaternion.finFourLinearEquiv_kinematicMatrix_mulVec`, `Quaternion.kinematicMatrix_transpose_mul_self`, `Quaternion.dotProduct_kinematicMatrix_transpose_mulVec`, `Quaternion.hasDerivAt_dotProduct_self_of_kinematics`, `Quaternion.hasDerivAt_rotMatrix_of_kinematics`, `Quaternion.hasDerivAt_one_sub_abs_dotProduct_of_kinematics`: kinematic matrix `W(q)`, Gram/projection identities, and continuous-time attitude kinematics.
- `Quaternion.attitudeAngle`, `Quaternion.attitudeAngle_eq_zero_iff`, `Quaternion.one_add_two_mul_cos_attitudeAngle`: geodesic attitude angle and trace formula.

**Literature-linked results**

- *theorem, exact match* — Pure-quaternion embedding of ℝ³, axis–angle unit quaternions, rotation matrices in SO(3), continuous-time attitude kinematics matrices, and geodesic attitude angle. (105 declarations; Kuipers 1999; Horn 1987; Conway & Smith 2003)

**Sources**: [Kuipers 1999](https://doi.org/10.1515/9780691211701), *Quaternions and Rotation Sequences*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Horn 1987](https://doi.org/10.1364/josaa.4.000629), *Closed-form solution of absolute orientation using unit quaternions*


### Pure Roots of Minus One and Axis-Angle Decomposition for Quaternions

`PaperLib.Algebra.Quaternion.AxisAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/AxisAngle.lean) · 98 public theorems · 6 definitions · 695 lines

This module develops the algebraic theory of pure quaternions, unit pure quaternions, general and pure square roots of `-1`, the domain root-of-`-1` dichotomy, field zero-divisor criteria, and the forward and converse axis-angle (polar/slice) decomposition for Hamilton quaternion algebras `ℍ[R]` over commutative rings and algebraically closed fields (such as complex biquaternions `ℍ[ℂ]`):

1. **Pure quaternions, unit pure quaternions, and square roots of `-1`** (`Quaternion.IsPure`, `Quaternion.IsUnitPure`, `Quaternion.IsRootNegOne`, `Quaternion.IsPureRootNegOne`): characteristic-free equivalence `ξ.IsPureRootNegOne ↔ ξ.IsUnitPure`, closure under linear, conjugation, and functorial `mapRingHom`/`mapRingEquiv` operations, standard basis witnesses, and `[Nontrivial R]` positive and negative witnesses.
2. **Cayley–Hamilton identity, domain root dichotomy, and field zero-divisor criteria**: specialization of the universal quadratic Cayley–Hamilton identity to `ℍ[R]`, classification of square roots of `-1` over rings with no zero divisors and `2 ≠ 0` into central scalar roots and pure unit roots, and two-sided unit and zero-divisor characterizations via `Quaternion.normSq` over arbitrary fields.
3. **Forward and converse axis-angle decomposition** (`Quaternion.imModulus`, `Quaternion.axis`): slice arithmetic on `(A : ℍ[R]) + B • ξ` over arbitrary commutative rings, canonical axis-angle decomposition `q = q.re + q.imModulus • q.axis` over algebraically closed fields whenever `q.im.normSq ≠ 0`, and exact isotropic breakdown when `q.im.normSq = 0` and `q.im ≠ 0`.

**Main declarations**

- `Quaternion.IsPure`, `Quaternion.IsUnitPure`, `Quaternion.IsRootNegOne`, `Quaternion.IsPureRootNegOne`: predicates on `ℍ[R]` for pure quaternions, unit pure quaternions, square roots of `-1`, and pure square roots of `-1`.
- `Quaternion.isPureRootNegOne_iff_isUnitPure`: over any commutative ring `R`, a quaternion is a pure square root of `-1` if and only if it is a pure quaternion of reduced norm `1`.
- `Quaternion.sq_sub_two_re_smul_add_normSq`, `Quaternion.sq_eq_two_re_smul_sub_normSq`: characteristic-free quadratic Cayley–Hamilton identities on `ℍ[R]`.
- `Quaternion.isRootNegOne_iff_exists_coe_or_isPureRootNegOne`, `Quaternion.isRootNegOne_iff_eq_coe_or_neg_coe_or_isPureRootNegOne`: dichotomy splitting square roots of `-1` in `ℍ[R]` into scalar roots of `-1` in `R` and pure square roots of `-1`.
- `Quaternion.isUnit_iff_normSq_ne_zero`, `Quaternion.normSq_eq_zero_iff_exists_mul_eq_zero`, `Quaternion.normSq_eq_zero_iff_exists_mul_left_eq_zero`: unit and zero-divisor criteria on `ℍ[K]` over an arbitrary field `K`.
- `Quaternion.imModulus`, `Quaternion.axis`, `Quaternion.eq_re_add_imModulus_smul_axis`, `Quaternion.exists_isPureRootNegOne_im_eq_smul`, `Quaternion.not_exists_isRootNegOne_im_eq_smul_of_normSq_im_eq_zero`: axis-angle decomposition over an algebraically closed field `K` on the non-isotropic locus `q.im.normSq ≠ 0` and its obstruction on the non-zero isotropic cone `q.im.normSq = 0 ∧ q.im ≠ 0`.

**Literature-linked results**

- *theorem, exact match* — Pure and unit-pure quaternions, general and pure roots of −1, domain root dichotomy, zero-divisor criteria, and axis–angle decomposition over rings and algebraically closed fields. (98 declarations; Voight 2021; Conway & Smith 2003; Kuipers 1999)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Kuipers 1999](https://doi.org/10.1515/9780691211701), *Quaternions and Rotation Sequences*


### Reduced trace, Cayley–Hamilton identity, and multiplication determinants on quaternions

`PaperLib.Algebra.Quaternion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/Basic.lean) · 76 public theorems · 6 definitions · 819 lines

This module develops the characteristic-free reduced trace, quadratic Cayley–Hamilton identity, reduced characteristic polynomial, matrix splitting invariance, minimal polynomial dichotomy, multiplication determinants, explicit norm-unit inversion, and non-zero-divisor characterization for general quaternion algebras `ℍ[R,c₁,c₂,c₃]` over a commutative ring `R`, building directly on `Mathlib.Algebra.Quaternion` and `TauCeti.Algebra.Quaternion`.

**Main declarations**

- `QuaternionAlgebra.reducedTrace`: bundled `R`-linear reduced trace `ℍ[R,c₁,c₂,c₃] →ₗ[R] R` sending `x` to `2 * x.re + c₂ * x.imI`.
- `QuaternionAlgebra.starLinearEquiv`: quaternion conjugation as a self-inverse `R`-linear equivalence `ℍ[R,c₁,c₂,c₃] ≃ₗ[R] ℍ[R,c₁,c₂,c₃]` intertwining `LinearMap.mulRight` and `LinearMap.mulLeft`, together with `QuaternionAlgebra.star_eq_neg_of_re_eq_zero` on `ℍ[R,a,b]`.
- `QuaternionAlgebra.reducedTrace_mul_comm`, `QuaternionAlgebra.re_mul_comm`, `QuaternionAlgebra.reducedTrace_commutator`, `QuaternionAlgebra.reducedTrace_mul_cycle`: symmetry on products (including scalar-part symmetry on `ℍ[R,a,b]`), vanishing on commutators, and cyclic invariance of `reducedTrace`.
- `QuaternionAlgebra.polar_normForm_eq_reducedTrace_mul_star`, `QuaternionAlgebra.polar_normForm_eq_reducedTrace_star_mul`: identification of the polar bilinear form of `QuaternionAlgebra.normForm` with `reducedTrace` of `x * star y` and `star x * y`.
- `QuaternionAlgebra.trace_mulLeft_eq_two_mul_reducedTrace`, `QuaternionAlgebra.trace_mul`, `QuaternionAlgebra.trace_lmul`, `QuaternionAlgebra.trace_mulRight`: left and right multiplication endomorphisms have module trace `2 * reducedTrace c₁ c₂ c₃ x`.
- `QuaternionAlgebra.reducedCharpoly`: monic degree-`2` reduced characteristic polynomial `X ^ 2 - C (reducedTrace c₁ c₂ c₃ x) * X + C (normForm c₁ c₂ c₃ x)`.
- `QuaternionAlgebra.sq_sub_reducedTrace_smul_add_normForm`, `QuaternionAlgebra.aeval_self_reducedCharpoly`, `QuaternionAlgebra.isIntegral_quaternionAlgebra`, `QuaternionAlgebra.instAlgebraIsIntegral`: characteristic-free quadratic Cayley–Hamilton identity and `Algebra.IsIntegral` structure of `ℍ[R,c₁,c₂,c₃]` over `R`.
- `QuaternionAlgebra.trace_algEquiv_matrix`, `QuaternionAlgebra.det_algEquiv_matrix`, `QuaternionAlgebra.charpoly_algEquiv_matrix`: characteristic-free invariance of matrix trace, determinant, and characteristic polynomial under any splitting `ℍ[R,c₁,c₂,c₃] ≃ₐ[R] M₂(R)`.
- `QuaternionAlgebra.minpoly_coe`, `QuaternionAlgebra.minpoly_eq_reducedCharpoly_iff`, `QuaternionAlgebra.minpoly_natDegree_eq_two_iff`: minimal polynomial dichotomy over fields.
- `QuaternionAlgebra.det_mulLeft`, `QuaternionAlgebra.det_mulRight`, `Algebra.norm_quaternionAlgebra_apply`: determinants of left and right multiplication and the `R`-algebra norm equal `normForm c₁ c₂ c₃ x ^ 2`.
- `QuaternionAlgebra.unitOfNormUnit`, `QuaternionAlgebra.mem_nonZeroDivisors_iff`: explicit unit construction from a norm unit and characterization of non-zero-divisors via `normForm`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free reduced trace, quadratic Cayley–Hamilton identity, reduced characteristic and minimal polynomials, multiplication determinants, norm-unit inversion, and non-zero-divisor characterization. (76 declarations; Voight 2021; Lam 2004; Jacobson 1996; Amitsur & Rowen 1994)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Jacobson 1996](https://doi.org/10.1007/978-3-642-02429-0), *Finite-Dimensional Division Algebras over Fields*; [Amitsur & Rowen 1994](https://doi.org/10.1007/bf02772992), *Elements of reduced trace 0*; [Fields 1971](https://doi.org/10.1090/s0002-9939-1971-0271100-6), *Zero divisors and nilpotent elements in power series rings*


### Finite Binary Polyhedral Subgroups of Unit Quaternions

`PaperLib.Algebra.Quaternion.BinaryPolyhedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/BinaryPolyhedral.lean) · 68 public theorems · 32 definitions · 1,263 lines

Constructs the four classical families of non-cyclic finite subgroups of `unitary ℍ[ℝ]` (identified with `SU(2)` via `Quaternion.unitaryEquivSpecialUnitaryGroup`): binary dihedral `D*_{4n}` (`binaryDihedralUnitarySubgroup n`, order `4n`), binary tetrahedral `T*` (`binaryTetrahedralSubgroup`, 24 Hurwitz units `hurwitzUnitsFinset`), binary octahedral `O*` (`binaryOctahedralSubgroup`, order `48`, index-2 extension of `T*`), and binary icosahedral `I*` (`binaryIcosahedralSubgroup`, order `120`, coset product `T* · ⟨g⟩`), with central `-1` membership, canonical quotient characters, `cos (2π/5) = (√5 - 1)/4`, and exact real-part summation formulas.

**Main declarations**

- `Quaternion.unitI`, `Quaternion.unitJ`, `Quaternion.unitK`, `Quaternion.cos_two_pi_div_five`.
- `Quaternion.binaryDihedralUnitarySubgroup`, `Quaternion.binaryDihedralUnitaryRotation`, `Quaternion.binaryDihedralUnitaryEquiv`, `Quaternion.natCard_binaryDihedralUnitarySubgroup`, `Quaternion.neg_one_mem_binaryDihedralUnitarySubgroup`, `Quaternion.binaryDihedralIndexTwoHom`, `Quaternion.sum_binaryDihedralUnitarySubgroup_indexTwo_re`, `Quaternion.sum_binaryDihedralUnitarySubgroup_re`, `Quaternion.sum_binaryDihedralUnitarySubgroup_re_split`.
- `Quaternion.hurwitzUnitsFinset`, `Quaternion.card_hurwitzUnitsFinset`, `Quaternion.binaryTetrahedralSubgroup`, `Quaternion.natCard_binaryTetrahedralSubgroup`, `Quaternion.neg_one_mem_binaryTetrahedralSubgroup`, `Quaternion.binaryDihedralUnitarySubgroup_two_le_binaryTetrahedralSubgroup`, `Quaternion.binaryTetrahedralCubicHom`, `Quaternion.binaryTetrahedralCubicHom_surjective`, `Quaternion.ker_binaryTetrahedralCubicHom`, `Quaternion.map_ker_binaryTetrahedralCubicHom`, `Quaternion.sum_binaryTetrahedralSubgroup_cubic_re`, `Quaternion.sum_binaryTetrahedralSubgroup_re`, `Quaternion.sum_hurwitzUnitsFinset_re`, `Quaternion.sum_binaryTetrahedralSubgroup_re_cos`.
- `Quaternion.octahedralGen`, `Quaternion.binaryOctahedralSubgroup`, `Quaternion.binaryTetrahedralSubgroup_le_binaryOctahedralSubgroup`, `Quaternion.binaryOctahedralEquiv`, `Quaternion.natCard_binaryOctahedralSubgroup`, `Quaternion.neg_one_mem_binaryOctahedralSubgroup`, `Quaternion.binaryOctahedralSignHom`, `Quaternion.binaryOctahedralSignHom_surjective`, `Quaternion.ker_binaryOctahedralSignHom`, `Quaternion.map_ker_binaryOctahedralSignHom`, `Quaternion.sum_binaryOctahedralSubgroup_sign_re`, `Quaternion.sum_binaryOctahedralSubgroup_re`, `Quaternion.sum_binaryOctahedralSubgroup_re_cos`.
- `Quaternion.icosahedralGen`, `Quaternion.icosahedralGen_pow_five`, `Quaternion.binaryIcosahedralSubgroup`, `Quaternion.binaryTetrahedralSubgroup_le_binaryIcosahedralSubgroup`, `Quaternion.binaryIcosahedralEquiv`, `Quaternion.natCard_binaryIcosahedralSubgroup`, `Quaternion.neg_one_mem_binaryIcosahedralSubgroup`, `Quaternion.sum_binaryIcosahedralSubgroup_re`, `Quaternion.sum_binaryIcosahedralSubgroup_re_cos`.

**Literature-linked results**

- *theorem, exact match* — Explicit construction and cardinality of the binary dihedral D*_{4n}, binary tetrahedral T* (24 Hurwitz units), binary octahedral O*, and binary icosahedral I* subgroups of unitary ℍ[ℝ]. (68 declarations; Conway & Smith 2003; Klein 2007; Voight 2021)

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Klein 2007](https://openalex.org/W1558168314), *Lectures on the Icosahedron and the Solution of Equations of the Fifth Degree*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Complexified Quaternions (Biquaternions), Complex Semi-Norm, and Roots of `-1`

`PaperLib.Algebra.Quaternion.Biquaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/Biquaternion.lean) · 110 public theorems · 6 definitions · 772 lines

This module develops Hamilton's complexified quaternion algebra (biquaternions) `ℍ[ℂ]` over `ℝ` and `ℂ`, connecting Porteous's Euclidean inner product and pure anticommutator calculus on `ℍ[ℝ]` with the `ℝ`-linear real/imaginary decomposition `ℍ[ℂ] ≃ₗ[ℝ] ℍ[ℝ] × ℍ[ℝ]`, the scalar-extension isomorphism `ℂ ⊗[ℝ] ℍ[ℝ] ≃ₐ[ℂ] ℍ[ℂ]` from `TauCeti`, componentwise complex conjugation `complexConj`, the `ℂ`-valued quadratic semi-norm `Quaternion.normSq` (including null biquaternions), and Sangwine's classification of biquaternion square roots of `-1`.

**Main declarations**

- `Quaternion.inner_eq_re_mul_add`, `Quaternion.mul_star_add_mul_star`, `Quaternion.mul_add_mul_eq_neg_two_inner_of_re_eq_zero`, `Quaternion.inner_eq_zero_iff_mul_add_mul_eq_zero_of_re_eq_zero`, `Quaternion.inner_eq_zero_iff_mul_eq_neg_mul_of_re_eq_zero`, `Quaternion.IsPure.mul_add_mul_eq_neg_two_inner`, `Quaternion.IsPure.inner_eq_zero_iff_mul_add_mul_eq_zero`, `Quaternion.IsPure.inner_eq_zero_iff_mul_eq_neg_mul`: coordinate formula for the Euclidean inner product on `ℍ[ℝ]`, polarization of `p * star q + q * star p`, and pure quaternion anticommutator orthogonality criteria.
- `Quaternion.toComplex`, `Quaternion.realPart`, `Quaternion.imagPart`, `Quaternion.complexEquivProdReal`, `Quaternion.isPure_complex_iff`: canonical `ℝ`-algebra embedding `ℍ[ℝ] →ₐ[ℝ] ℍ[ℂ]`, `ℝ`-linear real and imaginary component projections `ℍ[ℂ] →ₗ[ℝ] ℍ[ℝ]`, and the `ℝ`-linear decomposition `ℍ[ℂ] ≃ₗ[ℝ] ℍ[ℝ] × ℍ[ℝ]` (`q = toComplex q.realPart + I • toComplex q.imagPart`).
- `Quaternion.baseChangeRealComplex`, `Quaternion.baseChangeRealComplex_symm_apply`: `ℂ`-algebra isomorphism `ℂ ⊗[ℝ] ℍ[ℝ] ≃ₐ[ℂ] ℍ[ℂ]` specializing `TauCeti.QuaternionAlgebra.baseChangeTwoParams` with explicit inverse `q ↦ 1 ⊗ₜ q.realPart + I ⊗ₜ q.imagPart`.
- `Quaternion.complexConj`: involutive `ℝ`-algebra automorphism `ℍ[ℂ] ≃ₐ[ℝ] ℍ[ℂ]` applying complex conjugation coordinatewise, commuting with quaternion `star` and carving out `Set.range toComplex` as its fixed-point locus.
- `Quaternion.realPart_mul`, `Quaternion.imagPart_mul`, `Quaternion.re_normSq_complex`, `Quaternion.im_normSq_complex`, `Quaternion.normSq_complex_eq_sub_add_two_inner_mul_I`, `Quaternion.normSq_complex_eq_zero_iff`, `Quaternion.normSq_complex_eq_one_iff`: real/imaginary product laws and decomposition of the `ℂ`-valued reduced norm `q.normSq` on `ℍ[ℂ]`.
- `Quaternion.pure_sq_eq_neg_one_complex_iff`, `Quaternion.isPureRootNegOne_complex_iff`, `Quaternion.sq_eq_neg_one_complex_iff`, `Quaternion.isRootNegOne_complex_iff`, `Quaternion.exists_ne_zero_normSq_complex_eq_zero`, `Quaternion.exists_nonreal_pure_sq_eq_neg_one_complex`: Sangwine's classification of pure and general square roots of `-1` in `ℍ[ℂ]`, together with explicit null and nonreal pure witnesses.

**Literature-linked results**

- *theorem, exact match* — Real/imaginary decomposition and scalar-extension isomorphism for biquaternions ℍ[ℂ], Porteous pure anticommutator/inner-product calculus, complex conjugation, and roots of −1. (110 declarations; Porteous 1995; Conway & Smith 2003; Voight 2021)

**Sources**: [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Cartan Numbers over a Commutative Ring

`PaperLib.Algebra.Quaternion.CartanNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/CartanNumber.lean) · 164 public theorems · 13 definitions · 893 lines

This module develops the four-dimensional non-commutative associative algebra of **Cartan numbers** `QuaternionAlgebra.CartanNumber R` over an arbitrary commutative ring `R`, generated over `R` by the three imaginary units `cartanI`, `cartanJ`, and `cartanK` subject to the multiplication rules $$i^2 = 1, \quad j^2 = k^2 = 0, \quad i j = j, \quad j i = -j, \quad i k = -k, \quad k i = k, \quad j k = 1 + i, \quad k j = 1 - i.$$

**Main declarations**

- `QuaternionAlgebra.CartanNumber`: four-component structure `q = re + imI · i + imJ · j + imK · k` over `R` with `AddCommGroup`, `Ring`, `Algebra`, `StarRing`, `StarModule`, `Module.Free`, and `Module.Finite` instances, imaginary units `CartanNumber.cartanI`, `CartanNumber.cartanJ`, `CartanNumber.cartanK`, and coordinate equivalence `CartanNumber.cartanEquivTuple : CartanNumber R ≃ₗ[R] (Fin 4 → R)`.
- `QuaternionAlgebra.CartanNumber.cartanNumberMap`, `QuaternionAlgebra.CartanNumber.cartanOfReal`: functorial ring homomorphism along `R →+* S` and canonical `ℝ`-algebra embedding `CartanNumber ℝ →ₐ[ℝ] CartanNumber ℂ`.
- `QuaternionAlgebra.CartanNumber.cartanCharacter`: multiplicative quadratic character `C(q) = q.re ^ 2 - q.imI ^ 2 - 2 * q.imJ * q.imK` satisfying `q * star q = star q * q = C(q)`.
- `QuaternionAlgebra.CartanNumber.cartanToMatrixAlgEquiv`, `QuaternionAlgebra.CartanNumber.toMatrixField`: `2 × 2` matrix algebra isomorphisms over `[CommRing R] [Invertible (2 : R)]` and `[Field K] [NeZero (2 : K)]`, intertwining `cartanCharacter` with `Matrix.det` and `star` with `Matrix.adjugate`.

**Literature-linked results**

- *theorem, exact match* — Four-dimensional noncommutative algebra of Cartan numbers over a commutative ring (i² = 1, j² = k² = 0, ij = j = −ji, ik = −k = −ki, jk = 1 + i, kj = 1 − i), involution, and character norm form. (164 declarations; Porteous 1995; Lam 2004; Scharlau 1985; Özdemir 2018)

**Sources**: [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Özdemir 2018](https://doi.org/10.1007/s00006-018-0833-3), *Introduction to Hybrid Numbers*


### Vertical Darboux Motion Polynomials, Planar Trajectories, and Three-Factor Impossibility

`PaperLib.Algebra.Quaternion.DarbouxMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/DarbouxMotion.lean) · 10 public theorems · 1 definitions · 1,176 lines

This module develops the vertical Darboux motion polynomial `PaperLib.Quaternion.verticalDarbouxPoly b c` over `Polynomial ℍ[R[ε]]`, its norm polynomial, its affine Euclidean action on `EuclideanSpace ℝ (Fin 3)`, Darboux's planar-trajectory theorem for every point in `ℝ³`, and the exact characterization showing that `verticalDarbouxPoly b c` factors into three linear motion polynomials if and only if `b = 0 ∧ c = 0`, proved unconditionally under standard Lean axioms:

1. **Definition and Study norm**: explicit formula `((X^2 + 1) + ε(-b k X + c k))(X - k)` over any commutative ring `R`, norm polynomial `(X^2 + 1)^3 ∈ R[X]`, and Study orthogonality at every parameter `t : ℝ`.
2. **Affine Euclidean kinematics and planar trajectories**: closed-form rational trajectory of `studyActAffine (evalPoly (verticalDarbouxPoly b c) t) x` on `EuclideanSpace ℝ (Fin 3)` and proof that every point `x : EuclideanSpace ℝ (Fin 3)` traces a trajectory contained in a plane with nonzero normal vector.
3. **Three-factor classification**: complete classification of cubic factorizations `(X - a₁)(X - a₂)(X - a₃) = (X^2 + 1)(X - k)` in `ℍ[ℝ]`, reduction of arbitrary degree-1 motion polynomial factorizations to monic linear motion factors, proof that `verticalDarbouxPoly b c` admits a three-factor linear motion polynomial decomposition if and only if `b = 0 ∧ c = 0`, and a counterexample showing that non-motion linear dual quaternion factors exist when `(b, c) ≠ (0, 0)`.

**Main definitions**

- `PaperLib.Quaternion.verticalDarbouxPoly`: the cubic vertical Darboux motion polynomial `((X^2 + 1) + ε(-b k X + c k))(X - k)`.

**Main results**

- `PaperLib.Quaternion.normPoly_verticalDarbouxPoly`, `PaperLib.Quaternion.isMotionPolynomial_verticalDarbouxPoly`: norm polynomial `(X^2 + 1)^3` and motion-polynomial membership.
- `PaperLib.Quaternion.studyActAffine_verticalDarbouxPoly`: explicit affine Euclidean action of `verticalDarbouxPoly b c` at parameter `t : ℝ`.
- `PaperLib.Quaternion.verticalDarbouxPoly_planar_trajectory`: every point `x : EuclideanSpace ℝ (Fin 3)` moves in a plane with nonzero normal vector under `verticalDarbouxPoly b c`.
- `PaperLib.Quaternion.verticalDarbouxPoly_eq_mul_three_motion_iff`, `PaperLib.Quaternion.verticalDarbouxPoly_not_mul_three_motion`: `verticalDarbouxPoly b c` factors into three linear motion polynomials if and only if `b = 0 ∧ c = 0`.
- `PaperLib.Quaternion.exists_nonmotion_linear_factorization_verticalDarbouxPoly`: sharp separation witness showing that dropping the `IsMotionPolynomial` condition on the factors allows a three-factor linear factorization even when `b = 1`.

**Literature-linked results**

- *theorem, exact match* — Vertical Darboux motion polynomial over dual quaternions, affine Euclidean action with planar trajectories in ℝ³, and impossibility of factorization into three linear motion polynomials. (10 declarations; Hegedüs, Schicho & Schröcker 2012; Selig 2005)

**Sources**: [Selig 2005](https://doi.org/10.1007/b138859), *Geometric Fundamentals of Robotics*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Hegedüs, Schicho & Schröcker 2012](https://doi.org/10.1007/978-94-007-4620-6_27), *Construction of Overconstrained Linkages by Factorization of Rational Motions*


### Dual Quaternion Algebras, Klein-Four Involutions, and Study's Quadric

`PaperLib.Algebra.Quaternion.DualQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/DualQuaternion.lean) · 86 public theorems · 9 definitions · 851 lines

This module develops three-parameter and two-parameter dual quaternion algebras over a commutative ring `R`, building on `Mathlib.Algebra.DualQuaternion`, `PaperLib.Algebra.Quaternion.Basic`, and `PaperLib.Algebra.DualNumber.Basic`:

1. **Dual quaternion equivalences**: `QuaternionAlgebra.dualNumberEquiv` (`ℍ[R[ε],inl c₁,inl c₂,inl c₃] ≃ₐ[R] ℍ[R,c₁,c₂,c₃][ε]`), `QuaternionAlgebra.dualNumberEquivTwoParams` on `ℍ[R[ε],inl a,0,inl b]`, and agreement with `Quaternion.dualNumberEquiv` at `(-1, 0, -1)`.
2. **Klein four-group of involutions**: `QuaternionAlgebra.dualConj`, `QuaternionAlgebra.screwConj`, `QuaternionAlgebra.screwStar`, `QuaternionAlgebra.screwStarLinearEquiv`, `QuaternionAlgebra.screwStarTwoParams`, and the Klein-four homomorphism `QuaternionAlgebra.kleinFourHom` (injective when `(2 : R) ≠ 0`).
3. **Dual reduced trace and norm, invertibility, and Study's quadric**: dual-number expansions of `reducedTrace` and `normForm`, invertibility criteria and explicit unit inverse `p⁻¹ - ε p⁻¹ d p⁻¹` (`QuaternionAlgebra.fst_dualNumberEquiv_val_inv`, `QuaternionAlgebra.snd_dualNumberEquiv_val_inv`), and Study's quadric on `ℍ[R[ε],inl c₁,inl c₂,inl c₃]`, `ℍ[R[ε],inl a,0,inl b]`, and `ℍ[R[ε]]`.

**Main declarations**

- `QuaternionAlgebra.dualNumberEquiv`, `QuaternionAlgebra.dualNumberEquivTwoParams`, `QuaternionAlgebra.dualNumberEquiv_neg_one_zero_neg_one`.
- `QuaternionAlgebra.dualConj`, `QuaternionAlgebra.screwConj`, `QuaternionAlgebra.screwStar`, `QuaternionAlgebra.screwStarLinearEquiv`, `QuaternionAlgebra.screwStarTwoParams`, `QuaternionAlgebra.kleinFourHom`, `QuaternionAlgebra.kleinFourHom_injective`.
- `QuaternionAlgebra.fst_reducedTrace_dualNumber`, `QuaternionAlgebra.snd_reducedTrace_dualNumber`, `QuaternionAlgebra.fst_normForm_dualNumber`, `QuaternionAlgebra.snd_normForm_dualNumber`, `QuaternionAlgebra.isUnit_dualQuaternion_iff_isUnit_fst`, `QuaternionAlgebra.isUnit_dualQuaternion_iff`, `QuaternionAlgebra.fstUnit`, `QuaternionAlgebra.fst_dualNumberEquiv_val_inv`, `QuaternionAlgebra.snd_dualNumberEquiv_val_inv`, `QuaternionAlgebra.mem_unitary_dualQuaternion_iff`, `QuaternionAlgebra.mem_unitary_dualQuaternionTwoParams_iff`, `Quaternion.mem_unitary_dualNumber_iff`, `Quaternion.mem_unitary_dualNumber_iff_of_isRegular_two`.
- `Quaternion.unitary_dualNumber_rat_witness`, `Quaternion.not_unitary_dualNumber_int_witness`.

**Literature-linked results**

- *theorem, exact match* — Three- and two-parameter dual quaternion algebra equivalences, primal/dual projections, dual/quaternion/combined involutions (Klein-four group), and Study's quadric condition. (86 declarations; Selig 2005; Porteous 1995; Voight 2021)

**Sources**: [Selig 2005](https://doi.org/10.1007/b138859), *Geometric Fundamentals of Robotics*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Frobenius trace pairings, Azumaya criterion, and separability idempotents on quaternions

`PaperLib.Algebra.Quaternion.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/Frobenius.lean) · 66 public theorems · 11 definitions · 1,002 lines

Characteristic-free Frobenius bilinear trace pairings, Gram matrices, discriminant nondegeneracy and unimodularity criteria, explicit Frobenius self-duality, Casimir and separability tensors, Reynolds averaging identities, bimodule sandwich traces, and the three-way Azumaya equivalence for general quaternion algebras `ℍ[R,c₁,c₂,c₃]` and two-parameter specializations `ℍ[R,a,b]` over a commutative ring `R`.

**Main declarations**

- `QuaternionAlgebra.reducedTracePairing`, `QuaternionAlgebra.toMatrix_reducedTracePairing`, `QuaternionAlgebra.det_toMatrix_reducedTracePairing`: symmetric associative `R`-bilinear pairing `(x, y) ↦ reducedTrace c₁ c₂ c₃ (x * y)` and its block-diagonal Gram matrix.
- `QuaternionAlgebra.isFrobeniusFunctional_reducedTrace_iff`, `QuaternionAlgebra.isSymmetricFrobeniusFunctional_reducedTrace_iff`, `QuaternionAlgebra.nondegenerate_reducedTracePairing_iff`: Frobenius nondegeneracy iff `IsRegular (c₃ * QuadraticAlgebra.discr c₁ c₂)`.
- `QuaternionAlgebra.reTracePairing`, `QuaternionAlgebra.isPerfPair_reTracePairing_iff`, `QuaternionAlgebra.reTraceDualEquiv`, `QuaternionAlgebra.reDualBasis`: scalar-part pairing on `ℍ[R,a,b]`, diagonal Gram matrix, nondegeneracy/unimodularity, self-duality, and dual basis.
- `QuaternionAlgebra.reCasimir`, `QuaternionAlgebra.separabilityIdempotent`, `QuaternionAlgebra.reynolds_sum`, `QuaternionAlgebra.reynolds_units_sum`, `QuaternionAlgebra.trace_mulLeft_comp_mulRight`: Frobenius Casimir tensor, separability idempotent, Reynolds averaging identities, and bimodule sandwich trace.
- `QuaternionAlgebra.isAzumaya_tfae`, `QuaternionAlgebra.isAzumaya_iff_isUnit_discr`, `QuaternionAlgebra.threeParamToMatrix`, `QuaternionAlgebra.threeParamEquivMatrix`, `QuaternionAlgebra.hamilton_int_frobenius_not_azumaya`, `QuaternionAlgebra.unramified_int_azumaya_split`: three-way Azumaya equivalence, explicit matrix splitting `ℍ[R,c₁,c₂,1] ≃ₐ[R] Matrix (Fin 2) (Fin 2) R`, and arithmetic `ℤ` witnesses.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free reduced-trace bilinear pairing, Gram matrix and discriminant criteria, Frobenius self-duality, Casimir/separability tensors, Reynolds averaging, and Azumaya equivalence. (66 declarations; Voight 2021; DeMeyer & Ingraham 1971; Knus 1991)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*


### Negative-Parameter Division Quaternions and the Huang–So Coupled System

`PaperLib.Algebra.Quaternion.HuangSoSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/HuangSoSystem.lean) · 47 public theorems · 5 definitions · 663 lines

Flags: 1 formalization caveat

This module develops negative-parameter ordered-field and real division quaternion algebras `ℍ[K,α,β] = QuaternionAlgebra K α 0 β` (`α < 0`, `β < 0`) together with the Huang–So auxiliary cubic and coupled real polynomial system over `ℝ`:

1. **Negative-parameter division quaternion algebras**: positive-definiteness of `normForm α 0 β` for `α < 0`, `β < 0`, totalized norm-inversion `QuaternionAlgebra.normInv`, unit criteria, explicit `ℝ`-algebra isomorphism `QuaternionAlgebra.realDivEquiv : ℍ[ℝ,α,β] ≃ₐ[ℝ] ℍ[ℝ]` (and agreement with `TauCeti`'s generator-rescaling equivalences), split zero-norm witnesses for `0 < α` or `0 < β`, and non-commutativity when `(2 : R) ≠ 0`.
2. **Huang–So auxiliary cubic and coupled real system**: `QuaternionAlgebra.huangSoCubic`, existence and uniqueness of its positive root `QuaternionAlgebra.huangSoCubicPosRoot` with interval certification bounds, full three-branch characterization `QuaternionAlgebra.isHuangSoSystemSol_and_nonneg_iff` of non-negative-`Y` solutions to `QuaternionAlgebra.IsHuangSoSystemSol`, finiteness, and cardinality bound `≤ 2`.

**Main declarations**

- `QuaternionAlgebra.normForm_nonneg_of_neg`, `QuaternionAlgebra.normForm_eq_zero_iff_of_neg`, `QuaternionAlgebra.normForm_pos_of_ne_zero_of_neg`, `QuaternionAlgebra.isUnit_of_ne_zero_of_neg`, `QuaternionAlgebra.isUnit_iff_ne_zero_of_neg`, `QuaternionAlgebra.normInv`, `QuaternionAlgebra.mul_normInv_of_ne_zero`, `QuaternionAlgebra.normInv_mul_of_ne_zero`, `QuaternionAlgebra.realDivEquiv`, `QuaternionAlgebra.realDivEquiv_eq_rescale`, `QuaternionAlgebra.exists_ne_zero_normForm_eq_zero_of_pos_left`, `QuaternionAlgebra.exists_ne_zero_normForm_eq_zero_of_pos_right`, `QuaternionAlgebra.exists_mul_ne_comm`
- `QuaternionAlgebra.huangSoCubic`, `QuaternionAlgebra.existsUnique_pos_root_huangSoCubic`, `QuaternionAlgebra.huangSoCubicPosRoot`, `QuaternionAlgebra.huangSoCubicPosRoot_pos`, `QuaternionAlgebra.huangSoCubicPosRoot_eval`, `QuaternionAlgebra.huangSoCubicPosRoot_eq_of_pos_root`, `QuaternionAlgebra.huangSoCubicPosRoot_lt_of_eval_pos`, `QuaternionAlgebra.lt_huangSoCubicPosRoot_of_eval_neg`, `QuaternionAlgebra.IsHuangSoSystemSol`, `QuaternionAlgebra.isHuangSoSystemSol_and_nonneg_iff`, `QuaternionAlgebra.ncard_isHuangSoSystemSol_le_two`, `QuaternionAlgebra.finite_isHuangSoSystemSol`

**Literature-linked results**

- *theorem, exact match* — Negative-parameter real division quaternion algebras ℍ[ℝ, α, β] (α, β &lt; 0), positive-definite norm inversion, and the Huang–So auxiliary cubic and coupled real polynomial system. (47 declarations; Huang & So 2002; Voight 2021; Lam 2004)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Huang & So 2002](https://doi.org/10.1016/s0893-9659(02)80003-9), *Quadratic formulas for quaternions*


### Hybrid Numbers over a Commutative Ring

`PaperLib.Algebra.Quaternion.HybridNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/HybridNumber.lean) · 85 public theorems · 12 definitions · 516 lines

This module develops Özdemir's four-dimensional non-commutative associative algebra of **hybrid numbers** `QuaternionAlgebra.HybridNumber R` over an arbitrary commutative ring `R`, generated over `R` by the three hypercomplex units `I`, `eps`, and `H` subject to the multiplication rules $$i^2 = -1, \qquad \varepsilon^2 = 0, \qquad h^2 = 1, \qquad i h = -h i = i + \varepsilon.$$

**Main declarations**

- `QuaternionAlgebra.HybridNumber`: structure with coordinates `re`, `imI`, `imEps`, `imH` over `R`.
- `QuaternionAlgebra.HybridNumber.instRing`, `QuaternionAlgebra.HybridNumber.instAlgebra`, `QuaternionAlgebra.HybridNumber.instStarRing`: associative `R`-algebra and `StarRing` structures over any commutative ring `R`.
- `QuaternionAlgebra.HybridNumber.I`, `QuaternionAlgebra.HybridNumber.eps`, `QuaternionAlgebra.HybridNumber.H`: canonical hypercomplex basis units and their multiplication laws (`I_mul_I`, `eps_mul_eps`, `H_mul_H`, `I_mul_H`, `H_mul_I`, `I_mul_eps`, `eps_mul_I`, `eps_mul_H`, `H_mul_eps`).
- `QuaternionAlgebra.HybridNumber.normSq`, `QuaternionAlgebra.HybridNumber.self_mul_star`, `QuaternionAlgebra.HybridNumber.star_mul_self`, `QuaternionAlgebra.HybridNumber.normSq_mul`: indefinite quadratic norm $a^2 + b^2 - 2bc - d^2$ and multiplicativity.
- `QuaternionAlgebra.HybridNumber.scalarProd`, `QuaternionAlgebra.HybridNumber.vecProd`: polar symmetric scalar product and skew-symmetric vector product.
- `QuaternionAlgebra.HybridNumber.ofComplex`, `QuaternionAlgebra.HybridNumber.ofDual`, `QuaternionAlgebra.HybridNumber.ofSplitComplex`: canonical `R`-algebra embeddings of complex, dual, and split-complex numbers.
- `QuaternionAlgebra.HybridNumber.toMatrix`, `QuaternionAlgebra.HybridNumber.toMatrixAlgEquiv`, `QuaternionAlgebra.HybridNumber.det_toMatrix`, `QuaternionAlgebra.HybridNumber.trace_toMatrix`: canonical $2 \times 2$ matrix representation and splitting isomorphism when `2` is invertible.

**Literature-linked results**

- *theorem, exact match* — Özdemir's hybrid number algebra over a commutative ring (i² = −1, ε² = 0, h² = 1, ih = −hi = i + ε), conjugation, scalar/vector products, subalgebra embeddings, and 2×2 matrix representation. (85 declarations; Özdemir 2018; Porteous 1995; Lam 2004)

**Sources**: [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Özdemir 2018](https://doi.org/10.1007/s00006-018-0833-3), *Introduction to Hybrid Numbers*


### Hybrid Numbers: Quadratic Norm Form, Functoriality, Split Quaternions, and Product Topology

`PaperLib.Algebra.Quaternion.HybridNumberAnalysis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/HybridNumberAnalysis.lean) · 95 public theorems · 11 definitions · 709 lines

This module extends `PaperLib.Algebra.Quaternion.HybridNumber` with algebraic, functorial, normed, and topological infrastructure for Özdemir's hybrid number algebra `QuaternionAlgebra.HybridNumber R`:

1. **Scalar algebra, quadratic norm form, and unit criterion**: coordinate character form `normSq_eq_char`, basis-unit norms, scalar compatibility (`algebraMap_mul_eq_smul`, `mul_algebraMap_eq_smul`, `algebraMap_injective`), bundled `normSqForm : QuadraticForm R _`, and the sharp unit criterion `isUnit_iff_normSq_isUnit`.
2. **Ring-homomorphism functoriality and field inversion**: `HybridNumber.map` sending `f : R →+* S` to `HybridNumber R →+* HybridNumber S`, together with explicit field inversion `HybridNumber.inv` over arbitrary fields `K`.
3. **Real hybrid norm and split-quaternion isomorphism**: the multiplicative indefinite real hybrid norm `hybridNorm` on `HybridNumber ℝ`, and the characteristic-free `R`-algebra isomorphism `toSplitQuaternion : HybridNumber R ≃ₐ[R] SplitQuaternion R` intertwining conjugation and the split-signature quadratic form over every commutative ring `R`.
4. **Coordinate homeomorphisms, topological ring structure, and infinite sums**: `equivProd`, `equivTuple`, `addEquivProd`, product topology `instTopologicalSpace`, `equivProdHomeomorph`, `equivTupleHomeomorph`, `T2Space`, `IsTopologicalAddGroup`, `ContinuousSMul`, `IsTopologicalRing`, `ContinuousStar`, and coordinatewise `hasSum_iff` / `summable_iff` / `tsum_*`.
5. **Non-vacuity and algebraic witnesses**: noncommutativity (`I_mul_H_ne_H_mul_I`), real isotropic zero-divisor (`one_add_H_isotropic_real`), and unit/nilpotent separation over `ℤ`.

**Main declarations**

- `QuaternionAlgebra.HybridNumber.normSq_eq_char`, `QuaternionAlgebra.HybridNumber.normSqForm`, `QuaternionAlgebra.HybridNumber.isUnit_iff_normSq_isUnit`.
- `QuaternionAlgebra.HybridNumber.map`, `QuaternionAlgebra.HybridNumber.inv`, `QuaternionAlgebra.HybridNumber.mul_inv_self`, `QuaternionAlgebra.HybridNumber.inv_mul_self`.
- `QuaternionAlgebra.HybridNumber.hybridNorm`, `QuaternionAlgebra.HybridNumber.hybridNorm_mul`, `QuaternionAlgebra.HybridNumber.toSplitQuaternion`, `QuaternionAlgebra.HybridNumber.normForm_toSplitQuaternion`.
- `QuaternionAlgebra.HybridNumber.equivProd`, `QuaternionAlgebra.HybridNumber.equivTuple`, `QuaternionAlgebra.HybridNumber.equivProdHomeomorph`, `QuaternionAlgebra.HybridNumber.equivTupleHomeomorph`, `QuaternionAlgebra.HybridNumber.hasSum_iff`, `QuaternionAlgebra.HybridNumber.summable_iff`.

**Literature-linked results**

- *theorem, exact match* — Hybrid-number quadratic norm form, unit criterion and inversion, functorial ring maps, isomorphism with split quaternions, and product-topology homeomorphisms. (95 declarations; Özdemir 2018; Porteous 1995; Voight 2021)

**Sources**: [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Özdemir 2018](https://doi.org/10.1007/s00006-018-0833-3), *Introduction to Hybrid Numbers*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*


### Quaternion Attitude Kinematics Matrix and Canonical Darboux Symplectic Structure

`PaperLib.Algebra.Quaternion.KinematicsSymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/KinematicsSymplectic.lean) · 82 public theorems · 7 definitions · 715 lines

This module develops the skew-symmetric $4 \times 4$ quaternion attitude kinematics matrix $\mathbf{\Omega}(\boldsymbol{\omega})$ on $\mathbb{R}^4 \cong \mathbb{H}[\mathbb{R}]$, its identification with right multiplication by pure imaginary quaternions via `Quaternion.finFourLinearEquiv` and `Quaternion.pureOfVec`, and its canonical Darboux symplectic embedding into $\mathfrak{sp}_4(\mathbb{R})$ and $\mathrm{Sp}_4(\mathbb{R})$:

1. **Angular velocity matrix $\mathbf{\Omega}(\boldsymbol{\omega})$** (`Quaternion.omegaMat`, `Quaternion.omegaNormSq`, `Quaternion.omegaNorm`, `Quaternion.unitOmegaMat`): skew-symmetry $\mathbf{\Omega}(\boldsymbol{\omega})^T = -\mathbf{\Omega}(\boldsymbol{\omega})$, quadratic identity $\mathbf{\Omega}(\boldsymbol{\omega})^2 = -\|\boldsymbol{\omega}\|^2 I_4$, unconditional invertibility of $I_4 - s \mathbf{\Omega}(\boldsymbol{\omega})$, and identification of $\frac{1}{2}\mathbf{\Omega}(\boldsymbol{\omega})\mathfrak{q}$ with $\mathfrak{q} \cdot (\frac{1}{2}\mathrm{pure}(\boldsymbol{\omega}))$ and with `Quaternion.kinematicMatrix`.
2. **Darboux phase-space reindexing and linear Hamiltonian structure** (`Quaternion.darbouxEquiv`, `Quaternion.toDarbouxMatrix`): the coordinate permutation $(p_1, p_2, q_1, q_2) \leftrightarrow (e_0, e_2, e_1, e_3)$ under which $\mathbf{J}_2 \tilde{\mathbf{\Omega}}(\boldsymbol{\omega}) = \tilde{\mathbf{\Omega}}(\boldsymbol{\omega}) \mathbf{J}_2$, $\mathbf{F} = \frac{1}{2}\tilde{\mathbf{\Omega}}(\boldsymbol{\omega})$ is infinitesimally symplectic ($\mathbf{J}_2 \mathbf{F} + \mathbf{F}^T \mathbf{J}_2 = 0$) with symmetric Hamiltonian form $\mathbf{F} = \mathbf{J}_2^{-1}\mathbf{C}$ ($\mathbf{C}^T = \mathbf{C}$), and every Cayley-affine combination $a I_4 + b \mathbf{\Omega}(\boldsymbol{\omega})$ with $a^2 + b^2 \|\boldsymbol{\omega}\|^2 = 1$ lies in $\mathrm{O}(4)$ and Darboux-embeds into `Matrix.symplecticGroup (Fin 2) ℝ`.
3. **Canonical Darboux symplectic bilinear form** (`Quaternion.darbouxSympForm`): pullback of `canonicalSymplecticForm 2` to $\mathbb{R}^4$, skew-symmetry, nondegeneracy, invariance under matrices whose Darboux representation belongs to `Matrix.symplecticGroup (Fin 2) ℝ`, and Euclidean norm preservation (`Quaternion.orthogonal_mulVec_norm_eq`).
4. **Non-degenerate positive and negative witnesses**: concrete verification on $\boldsymbol{\omega} = (1, 2, -2)$ and sharpness counterexample showing failure of symplecticity and orthogonality when $a^2 + b^2 \|\boldsymbol{\omega}\|^2 \neq 1$.

**Main declarations**

- `Quaternion.omegaMat`, `Quaternion.omegaNormSq`, `Quaternion.omegaNorm`, `Quaternion.unitOmegaMat`: the $4 \times 4$ skew-symmetric angular velocity matrix, Euclidean squared norm and norm on $\mathbb{R}^3$, and unit normalized angular velocity matrix.
- `Quaternion.omegaMat_transpose`, `Quaternion.omegaMat_sq`, `Quaternion.isUnit_det_one_sub_smul_omegaMat`: skew-symmetry, quadratic scalar identity, and unconditional invertibility of $I_4 - s \mathbf{\Omega}(\boldsymbol{\omega})$.
- `Quaternion.finFourLinearEquiv_omegaMat_mulVec`, `Quaternion.finFourLinearEquiv_half_omegaMat_mulVec`, `Quaternion.omegaMat_mulVec_eq_kinematicMatrix_mulVec`: equivalence between $\mathbf{\Omega}(\boldsymbol{\omega})\mathfrak{q}$, quaternion multiplication $\mathfrak{q}\,\mathrm{pure}(\boldsymbol{\omega})$, and `Quaternion.kinematicMatrix`.
- `Quaternion.darbouxEquiv`, `Quaternion.toDarbouxMatrix`, `Quaternion.toDarbouxMatrix_omegaMat_infinitesimal_symplectic`, `Quaternion.toDarbouxMatrix_omegaMat_hamiltonian_symm`, `Quaternion.toDarbouxMatrix_affine_omega_mem_symplecticGroup`: canonical Darboux reindexing, infinitesimal symplecticity, symmetric linear Hamiltonian factorization, and symplectic group membership on the Cayley circle $a^2 + b^2 \|\boldsymbol{\omega}\|^2 = 1$.
- `Quaternion.darbouxSympForm`, `Quaternion.darbouxSympForm_skew`, `Quaternion.darbouxSympForm_mulVec`, `Quaternion.darbouxSympForm_nondegenerate`, `Quaternion.orthogonal_mulVec_norm_eq`: induced canonical symplectic form, invariance, nondegeneracy, and orthogonal norm conservation.
- `Quaternion.witness_darboux_symplectic_omega`, `Quaternion.witness_nonunit_affine_omega_not_mem_symplecticGroup`: non-degenerate positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Skew-symmetric 4×4 quaternion attitude-kinematics matrix Ω(ω), identification with right multiplication by pure quaternions, and canonical Darboux symplectic structure on ℝ⁴. (82 declarations; Kuipers 1999; Horn 1987; Porteous 1995)

**Sources**: [Kuipers 1999](https://doi.org/10.1515/9780691211701), *Quaternions and Rotation Sequences*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Horn 1987](https://doi.org/10.1364/josaa.4.000629), *Closed-form solution of absolute orientation using unit quaternions*


### Klein's Classification of Finite Subgroups of `unitary ℍ[ℝ]` and `SU(2)`

`PaperLib.Algebra.Quaternion.KleinClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/KleinClassification.lean) · 2 public theorems · 3 definitions · 1,491 lines

Pulling `Matrix.specialOrthogonalGroup.klein_finite_subgroup_classification` back along the spin double cover `Quaternion.toSO3Hom : unitary ℍ[ℝ] →* SO(3)` and aligning embedded Klein four-groups via orthonormal quaternion frames, this module classifies all finite subgroups of `unitary ℍ[ℝ]` and `Matrix.specialUnitaryGroup (Fin 2) ℂ` up to isomorphism under standard Lean axioms.

**Main declarations**

- `Quaternion.klein_finite_subgroup_unitary_classification`, `Matrix.specialUnitaryGroup.klein_finite_subgroup_classification`.

**Literature-linked results**

- *theorem, exact match* — Klein's complete ADE classification of finite subgroups of unitary ℍ[ℝ] and SU(2) into cyclic, binary dihedral, binary tetrahedral, binary octahedral, and binary icosahedral groups. (2 declarations; Klein 2007; Conway & Smith 2003)

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Klein 2007](https://openalex.org/W1558168314), *Lectures on the Icosahedron and the Solution of Equations of the Fifth Degree*


### Dual Quaternion Motion Polynomials and Projective Study Kinematics

`PaperLib.Algebra.Quaternion.MotionPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/MotionPolynomial.lean) · 136 public theorems · 14 definitions · 1,146 lines

This module develops dual quaternion polynomials `Polynomial ℍ[R[ε]]`, motion polynomials on Study's quadric, the projective Study displacement action, and the rotation-versus-translation classification of linear monic motion polynomials:

1. **Conjugate polynomials, primal/dual projections, and scalar evaluation (`Quaternion.conjPoly`, `Quaternion.primalPoly`, `Quaternion.dualPoly`, `Quaternion.evalPoly`)**: coefficient-wise quaternion conjugation `P ↦ P^*` as an anti-multiplicative involution on `Polynomial ℍ[R[ε]]`, decomposition into primal and dual quaternion polynomials and their four scalar coordinate polynomials, and evaluation at central scalars `t : R`.
2. **Motion polynomials (`Quaternion.IsMotionPolynomial`, `Quaternion.normPoly`)**: characterization of polynomials `P` whose norm polynomial `P * conjPoly P` lies in `R[t]`, coordinate orthogonality criteria, closure under multiplication and real-polynomial scaling, and pointwise Study condition on `evalPoly P t`.
3. **Projective Study embedding and displacement action (`Quaternion.projPointEmbed`, `Quaternion.studyAct`, `Quaternion.studyActAffine`)**: embedding `[x₀, x₁, x₂, x₃] ↦ x₀ + ε(x₁ i + x₂ j + x₃ k)`, the multiplicative and projectively invariant Study action `(p - ε d)(x₀ + ε x)(p^* + ε d^*)`, and its affine Euclidean specialization on `EuclideanSpace ℝ (Fin 3)`.
4. **Linear monic motion polynomials (`Quaternion.isMotionPolynomial_X_sub_C_iff`)**: characterization of `t - (p + ε d)` as a motion polynomial (`d₀ = 0` and `p₁ d₁ + p₂ d₂ + p₃ d₃ = 0`), classification into rotations (non-real roots of `‖t - h‖`, fixing the Plücker axis `[p₁, p₂, p₃, -d₁, -d₂, -d₃]`) and translations (real roots of `‖t - h‖`, translating along `[d₁, d₂, d₃]`).

**Main declarations**

- `Quaternion.conjPoly`, `Quaternion.normPoly`, `Quaternion.evalPoly`: conjugate polynomial, norm polynomial `P * conjPoly P`, and central scalar evaluation on `Polynomial ℍ[R[ε]]`.
- `Quaternion.primalPoly`, `Quaternion.dualPoly`, `Quaternion.rePoly`, `Quaternion.imIPoly`, `Quaternion.imJPoly`, `Quaternion.imKPoly`: primal/dual and scalar-coordinate projections.
- `Quaternion.IsMotionPolynomial`, `Quaternion.isMotionPolynomial_iff_dualPoly_re_eq_zero`: motion polynomial predicate and coordinate criterion.
- `Quaternion.projPointEmbed`, `Quaternion.dualConj`, `Quaternion.studyAct`, `Quaternion.studyActAffine`: projective point embedding and Study rigid displacement action.
- `Quaternion.isMotionPolynomial_X_sub_C_iff`, `Quaternion.linearMotionPoly_rotation_fixes_plucker_axis`, `Quaternion.linearMotionPoly_translation_eq`: rotation/translation dichotomy and Plücker axes for linear monic motion polynomials.

**Literature-linked results**

- *theorem, exact match* — Dual quaternion polynomials, conjugate/primal/dual projections, motion polynomials on Study's quadric, projective Study displacement action, and rotation-vs-translation classification of linear monic motion polynomials. (136 declarations; Hegedüs, Schicho & Schröcker 2012; Selig 2005)

**Sources**: [Selig 2005](https://doi.org/10.1007/b138859), *Geometric Fundamentals of Robotics*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Hegedüs, Schicho & Schröcker 2012](https://doi.org/10.1007/978-94-007-4620-6_27), *Construction of Overconstrained Linkages by Factorization of Rational Motions*


### Pure Quaternions, Characteristic-Free Cross Product, and Inner Derivations

`PaperLib.Algebra.Quaternion.PureLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/PureLie.lean) · 82 public theorems · 8 definitions · 940 lines

This module develops the linear, quadratic, Lie-algebraic, and derivation theory of pure quaternions across general three-parameter quaternion algebras `ℍ[R,c₁,c₂,c₃]` and diagonal two-parameter quaternion algebras `ℍ[R,a,b] = ℍ[R,a,0,b]` over an arbitrary commutative ring `R`:

1. **Imaginary projection and scalar-pure direct sum (`imₗ`, `pureBasis`)**: idempotent `R`-linear endomorphism `imₗ c₁ c₂ c₃`, rank-`3` ordered basis `(i, j, k)` of `ker (reₗ c₁ c₂ c₃)`, and characteristic-free complement `IsCompl (range (Algebra.linearMap R _)) (ker (reₗ c₁ c₂ c₃))`.
2. **Pure squares, conjugation, and anticommutators**: `star u = -u`, `u ^ 2 = -normForm a 0 b u = ↑(a * u.imI ^ 2 + b * u.imJ ^ 2 - a * b * u.imK ^ 2)`, domain scalar-square dichotomy, and `u * v + v * u = ↑(2 * (u * v).re) = -↑(polar (normForm a 0 b) u v)`.
3. **Pure commutator Lie algebra and cross product**: canonical `LieRing`/`LieAlgebra R` instances on `ker (reₗ a 0 b)`, characteristic-free bilinear `crossProd a b x y = (x.im * y.im).im`, and characteristic-free Lie algebra structures `pureCrossLieRing` / `pureCrossLieAlgebra`.
4. **Cross-product identities and inner derivations**: double cross-product, Jacobi, and Lagrange norm identities, plus `innerDerivation` into `TauCeti.derivationLieAlgebra` with conjugation equivariance and `polar (normForm c₁ c₂ c₃)` skew-symmetry.

**Main declarations**

- `QuaternionAlgebra.imₗ`, `QuaternionAlgebra.pureLinearEquiv`, `QuaternionAlgebra.pureBasis`, `QuaternionAlgebra.finrank_ker_reₗ`: bundled `R`-linear imaginary-part projection on `ℍ[R,c₁,c₂,c₃]` and the rank-`3` coordinate equivalence and ordered basis `(i, j, k)` of `LinearMap.ker (reₗ c₁ c₂ c₃)`.
- `QuaternionAlgebra.ker_imₗ_eq_range_algebraMap`, `QuaternionAlgebra.range_imₗ_eq_ker_reₗ`, `QuaternionAlgebra.isCompl_range_algebraMap_ker_reₗ`: kernel, range, and characteristic-free scalar-pure direct-sum complement.
- `QuaternionAlgebra.im_sq`, `QuaternionAlgebra.sq_of_re_eq_zero`, `QuaternionAlgebra.sq_mem_range_algebraMap_iff`, `QuaternionAlgebra.mul_add_mul_of_re_eq_zero`, `QuaternionAlgebra.anticommute_iff_polar_eq_zero`: pure squares, scalar-square dichotomy, and polar anticommutator characterization on `ℍ[R,a,b]`.
- `QuaternionAlgebra.instBracketKerReₗ`, `QuaternionAlgebra.instLieRingKerReₗ`, `QuaternionAlgebra.instLieAlgebraKerReₗ`: canonical commutator Lie algebra structure on `LinearMap.ker (reₗ a (0 : R) b)`.
- `QuaternionAlgebra.crossProd`, `QuaternionAlgebra.pureCrossProd`, `QuaternionAlgebra.pureCrossLieRing`, `QuaternionAlgebra.pureCrossLieAlgebra`: characteristic-free quaternion cross product `(x.im * y.im).im` on `ℍ[R,a,b]` and its characteristic-free Lie algebra structure on `LinearMap.ker (reₗ a (0 : R) b)`.
- `QuaternionAlgebra.commutator_eq_two_smul_crossProd`, `QuaternionAlgebra.mul_eq_re_add_crossProd_of_re_eq_zero`, `QuaternionAlgebra.crossProd_crossProd`, `QuaternionAlgebra.crossProd_jacobi`, `QuaternionAlgebra.normForm_crossProd_add_sq_re_mul`, `Quaternion.normSq_crossProd_add_sq_re_mul`: commutator factor-of-two bridge, double cross product, Jacobi identity, and Lagrange norm identity.
- `QuaternionAlgebra.innerDerivation`, `QuaternionAlgebra.innerDerivation_mem_ker_reₗ`, `QuaternionAlgebra.star_innerDerivation`, `QuaternionAlgebra.polar_normForm_innerDerivation_add`: bundled inner derivations of `ℍ[R,c₁,c₂,c₃]`, conjugation equivariance, and skew-symmetry with respect to `QuadraticMap.polar (normForm c₁ c₂ c₃)`.
- `QuaternionAlgebra.pure_bracket_ij_int_ne_zero`, `QuaternionAlgebra.commutator_eq_zero_and_crossProd_ne_zero_zmod_two`: concrete nontriviality and characteristic-`2` separation witnesses over `ℤ` and `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Scalar-pure direct-sum decomposition, characteristic-free cross product on pure quaternions, commutator Lie structure, and inner derivations of general quaternion algebras. (82 declarations; Voight 2021; Jacobson 1996; Humphreys 1972)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1996](https://doi.org/10.1007/978-3-642-02429-0), *Finite-Dimensional Division Algebras over Fields*


### Complete Classification of Quadratic Equations in Real Division Quaternions

`PaperLib.Algebra.Quaternion.QuadraticEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/QuadraticEquation.lean) · 50 public theorems · 6 definitions · 1,007 lines

This module develops the closed-form four-case classification of monic quadratic equations `x ^ 2 + b * x + c = 0` in negative-parameter real division quaternion algebras `ℍ[ℝ,α,β] = QuaternionAlgebra ℝ α 0 β` (`α < 0`, `β < 0`) and Hamilton's real quaternions `ℍ[ℝ]`, building on `PaperLib.Algebra.Quaternion.HuangSoSystem`:

1. **Shift reduction and Huang–So invariants**: depressed-quadratic shifts `QuaternionAlgebra.quadShiftB` and `QuaternionAlgebra.quadShiftC`, invariants `QuaternionAlgebra.quadParamA`, `QuaternionAlgebra.quadParamB`, and `QuaternionAlgebra.quadParamC`, and ordered-field sign bounds (`quadParamB_nonneg`, `quadParamA_neg_imp_sq_lt`).
2. **Complete four-case classification in `ℍ[ℝ,α,β]`**: exact `↔` characterizations for Case 1 (infinite pure sphere, `sq_add_mul_add_eq_zero_iff_case1`, `infinite_sols_of_case1`), Case 2 (real scalar roots, `sq_add_mul_add_eq_zero_iff_case2`), Case 3 (conjugate-axis pair via `quadCase3Modulus`, `sq_add_mul_add_eq_zero_iff_case3`), and Case 4 (non-scalar Huang–So algebraic and coordinate formulas `sq_add_mul_add_eq_zero_iff_case4`, `sq_add_mul_add_eq_zero_iff_case4_coords` with positive denominator `case4_denom_pos`), together with universal existence (`exists_sq_add_mul_add_eq_zero`), infinitude (`infinite_sq_add_mul_add_eq_zero_iff`), and uniqueness (`existsUnique_sq_add_mul_add_eq_zero_iff`).
3. **Specializations to `ℍ[ℝ]` and concrete witnesses**: `Quaternion.*` counterparts replacing `normForm (-1) 0 (-1)` with `Quaternion.normSq` and `normInv` with `(·)⁻¹`, plus concrete non-vacuity witnesses at `(α, β) = (-2, -3)` and split failure at `(α, β) = (1, 1)`.

**Main declarations**

- `QuaternionAlgebra.quadShiftB`, `QuaternionAlgebra.quadShiftC`, `QuaternionAlgebra.quadParamA`, `QuaternionAlgebra.quadParamB`, `QuaternionAlgebra.quadParamC`, `QuaternionAlgebra.sq_add_mul_add_eq_shift`, `QuaternionAlgebra.quadParamB_nonneg`, `QuaternionAlgebra.quadParamA_neg_imp_sq_lt`
- `QuaternionAlgebra.quadCase3Modulus`, `QuaternionAlgebra.sq_add_mul_add_eq_zero_iff_case1`, `QuaternionAlgebra.infinite_sols_of_case1`, `QuaternionAlgebra.sq_add_mul_add_eq_zero_iff_case2`, `QuaternionAlgebra.sq_add_mul_add_eq_zero_iff_case3`, `QuaternionAlgebra.case4_denom_pos`, `QuaternionAlgebra.sq_add_mul_add_eq_zero_iff_case4`, `QuaternionAlgebra.sq_add_mul_add_eq_zero_iff_case4_coords`, `QuaternionAlgebra.exists_sq_add_mul_add_eq_zero`, `QuaternionAlgebra.infinite_sq_add_mul_add_eq_zero_iff`, `QuaternionAlgebra.existsUnique_sq_add_mul_add_eq_zero_iff`
- `Quaternion.normInv_neg_one_eq_inv`, `Quaternion.quadParamA_eq_normSq`, `Quaternion.quadParamB_eq_normSq`, `Quaternion.sq_add_mul_add_eq_zero_iff_case1`, `Quaternion.infinite_sols_of_case1`, `Quaternion.sq_add_mul_add_eq_zero_iff_case2`, `Quaternion.sq_add_mul_add_eq_zero_iff_case3`, `Quaternion.sq_add_mul_add_eq_zero_iff_case4`, `Quaternion.sq_add_mul_add_eq_zero_iff_case4_coords`, `Quaternion.exists_sq_add_mul_add_eq_zero`, `Quaternion.infinite_sq_add_mul_add_eq_zero_iff`, `Quaternion.existsUnique_sq_add_mul_add_eq_zero_iff`
- `QuaternionAlgebra.witness_neg2_neg3_case1_infinite`, `QuaternionAlgebra.witness_neg2_neg3_case4_cubic_root_four`, `QuaternionAlgebra.witness_neg2_neg3_case4_unique`, `QuaternionAlgebra.witness_split_one_one_failure`

**Literature-linked results**

- *theorem, exact match* — Closed-form four-case classification of all solutions to monic quadratic equations x² + b x + c = 0 in negative-parameter real division quaternion algebras and Hamilton's quaternions. (50 declarations; Huang & So 2002; Voight 2021; Conway & Smith 2003)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Huang & So 2002](https://doi.org/10.1016/s0893-9659(02)80003-9), *Quadratic formulas for quaternions*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*


### Split Quaternion Orders in `M₂(ℝ)` and Commensurators

`PaperLib.Algebra.Quaternion.QuaternionOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/QuaternionOrder.lean) · 18 public theorems · 11 definitions · 1,274 lines

This module develops the algebraic and topological theory of split real quaternion orders `(k, B, 𝒪)` in `M₂(ℝ)` and their norm-`1` unit groups in `PSL(2, ℝ)` solely under standard Lean axioms:

- A **split quaternion order** (`PaperLib.Fuchsian.QuaternionOrder`) consists of a finite-degree subfield `k ⊆ ℝ`, a `4`-dimensional `k`-subalgebra `B ⊆ M₂(ℝ)` whose `ℝ`-span equals `M₂(ℝ)`, and a `ℤ`-order `𝒪 ⊆ B` (a subring finitely generated over `ℤ` that spans `B` over `ℚ`).
- Every element of `B` has trace and determinant in `k` and adjugate and inverse in `B`; moreover `B` is dense in `M₂(ℝ)`.
- Three `ℝ`-linearly independent traceless elements of `B` span `B⁰` over `k`, and any `G ∈ SL(2, ℝ)` whose conjugation preserves `B` on those three elements admits a nonzero intertwiner `b ∈ B` satisfying `b * eᵢ = Ad(G)(eᵢ) * b`.
- The projective positive-determinant group `Q.projectiveGroup ≤ PSL(2, ℝ)` commensurates the norm-`1` unit group `Q.unitSubgroup` via principal congruence subgroups of finite index, and is dense in `PSL(2, ℝ)` — hence `commensurator Q.unitSubgroup` is dense in `PSL(2, ℝ)`.
- Equality of projective groups forces equality of the underlying fields `k₁ = k₂` and algebras `B₁ = B₂`, and any two orders in the same algebra have commensurable unit groups.
- The modular split quaternion order `(ℚ, M₂(ℚ), M₂(ℤ))` has unit group `psl2zToPSL2R.range`.

**Main definitions**

- `PaperLib.Fuchsian.QuaternionOrder`
- `PaperLib.Fuchsian.QuaternionOrder.unitSubgroup`
- `PaperLib.Fuchsian.QuaternionOrder.projectiveGroup`
- `PaperLib.Fuchsian.modularQuaternionOrder`

**Main results**

- `PaperLib.Fuchsian.QuaternionOrder.trace_mem_field`, `PaperLib.Fuchsian.QuaternionOrder.det_mem_field`, `PaperLib.Fuchsian.QuaternionOrder.adjugate_mem_alg`, `PaperLib.Fuchsian.QuaternionOrder.inv_mem_alg`, `PaperLib.Fuchsian.QuaternionOrder.dense_alg`
- `PaperLib.Fuchsian.QuaternionOrder.span_algTraceless_of_linearIndependent`, `PaperLib.Fuchsian.QuaternionOrder.exists_nonzero_intertwiner_in_alg`
- `PaperLib.Fuchsian.QuaternionOrder.projectiveGroup_le_commensurator`, `PaperLib.Fuchsian.QuaternionOrder.dense_projectiveGroup`, `PaperLib.Fuchsian.QuaternionOrder.dense_commensurator`
- `PaperLib.Fuchsian.QuaternionOrder.field_eq_of_projectiveGroup_eq`, `PaperLib.Fuchsian.QuaternionOrder.alg_eq_of_projectiveGroup_eq`, `PaperLib.Fuchsian.QuaternionOrder.commensurable_unitSubgroup_of_alg_eq`
- `PaperLib.Fuchsian.modularQuaternionOrder_unitSubgroup`

**Literature-linked results**

- *theorem, exact match* — Commensuration of quaternion order unit groups by P(B^{x,+}) via principal congruence subgroups and density of the commensurator in PSL(2, R). (3 declarations; Borel 1966; Maclachlan & Reid 2003)
- *theorem, exact match* — Field and quaternion algebra recovery from P(B^{x,+}) and commensurability of norm-1 unit groups of orders in the same quaternion algebra. (3 declarations; Long & Reid 1998; Maclachlan & Reid 2003)

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Takeuchi 1975](https://doi.org/10.2969/jmsj/02740600), *A characterization of arithmetic Fuchsian groups*; [Borel 1966](https://doi.org/10.1515/crll.1966.224.78), *Density and maximality of arithmetic subgroups.*; [Long & Reid 1998](https://doi.org/10.1112/s002460939800455x), *On Fuchsian Groups with the Same Set of Axes*


### Axis-Automorphism Rigidity and Isoaxial Commensurability for Quaternion Orders

`PaperLib.Algebra.Quaternion.QuaternionOrderRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/QuaternionOrderRigidity.lean) · 3 public theorems · 4 definitions · 828 lines

This module proves the geometric rigidity theorems for norm-`1` unit groups `Q.unitSubgroup` of split quaternion orders `Q : PaperLib.Fuchsian.QuaternionOrder` in `PSL(2, ℝ)` solely under standard Lean axioms:

- Whenever `Fuchsian.axisSet Q.unitSubgroup` is nonempty, the axis-automorphism group `Fuchsian.autAxes Q.unitSubgroup` coincides with `Q.projectiveGroup`, and therefore with `Subgroup.Commensurable.commensurator Q.unitSubgroup`.
- Whenever two split quaternion orders `Q₁, Q₂` have unit groups with the same nonempty set of hyperbolic axes (`Fuchsian.IsIsoaxial Q₁.unitSubgroup Q₂.unitSubgroup`), their unit groups are commensurable in `PSL(2, ℝ)`.

**Main results**

- `PaperLib.Fuchsian.QuaternionOrder.autAxes_eq_projectiveGroup`
- `PaperLib.Fuchsian.QuaternionOrder.commensurator_eq_autAxes`
- `PaperLib.Fuchsian.QuaternionOrder.commensurable_unitSubgroup_of_isIsoaxial`

**Literature-linked results**

- *theorem, exact match* — Axis-automorphism rigidity Aut(ax(P(O^1))) = Comm(P(O^1)) = P(B^{x,+}) and isoaxial commensurability of quaternion order unit groups. (3 declarations; Long & Reid 1998; Maclachlan & Reid 2003)

**Sources**: [Long & Reid 1998](https://doi.org/10.1112/s002460939800455x), *On Fuchsian Groups with the Same Set of Axes*; [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*


### Rigid-Body Screw Actions and Semidirect-Product Structure of Unit Dual Quaternions

`PaperLib.Algebra.Quaternion.RigidScrew` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/RigidScrew.lean) · 30 public theorems · 7 definitions · 501 lines

This module develops the twisted adjoint rigid-screw action of unit dual quaternions on pure quaternions and the explicit semidirect-product decomposition over a commutative ring `R`, building on `PaperLib.Algebra.Quaternion.DualQuaternion`:

1. **Affine point embedding and rigid-screw action (`QuaternionAlgebra.pointEmbed`, `QuaternionAlgebra.screwTranslation`, `QuaternionAlgebra.screwAct`)**: embedding pure vectors `v ∈ ker reₗ` as `1 + ε v` into `ℍ[R[ε],inl a,0,inl b]`, twisted conjugation `q * (1 + ε v) * screwStarTwoParams q = 1 + ε (q ▷ v)` where `q ▷ v = p * v * star p + (d * star p - p * star d)`, canonical `MulAction` of `unitary ℍ[R[ε],inl a,0,inl b]` on `ker (reₗ a 0 b)`, and preservation of the quadratic distance `pureNormForm a b (u - v)`.
2. **Semidirect-product isomorphism when `Invertible (2 : R)` (`QuaternionAlgebra.screwParamEquiv`, `QuaternionAlgebra.screwSemidirectMulEquiv`)**: unitary conjugation automorphisms `QuaternionAlgebra.unitaryConjLinearEquiv` and `QuaternionAlgebra.unitaryConjAut`, explicit bijection `(p, t) ↦ p + (1/2) ε t p` with inverse `p + ε d ↦ (p, 2 • (d * star p))`, action formula `Υ(p, t) ▷ v = p * v * star p + t`, and group isomorphism `(Multiplicative (ker reₗ) ⋊[unitaryConjAut a b] unitary ℍ[R,a,b]) ≃* unitary ℍ[R[ε],inl a,0,inl b]`.

**Main declarations**

- `QuaternionAlgebra.pointEmbed`, `QuaternionAlgebra.screwTranslation`, `QuaternionAlgebra.screwAct`, `QuaternionAlgebra.instMulActionUnitaryDualQuaternionKerReₗ`.
- `QuaternionAlgebra.coe_screwAct_sub`, `QuaternionAlgebra.pureNormForm_screwAct_sub`.
- `QuaternionAlgebra.unitaryConjLinearEquiv`, `QuaternionAlgebra.unitaryConjAut`.
- `QuaternionAlgebra.mem_unitary_dualQuaternionTwoParams_iff_two_mul_snd_mul_star_mem_ker`, `QuaternionAlgebra.screwParamEquiv`, `QuaternionAlgebra.screwAct_screwParamEquiv`, `QuaternionAlgebra.screwParamEquiv_mul`, `QuaternionAlgebra.screwSemidirectMulEquiv`.
- `QuaternionAlgebra.screwAct_nontrivial_rat_witness`.

**Literature-linked results**

- *theorem, exact match* — Affine point embedding into pure dual quaternions, twisted adjoint rigid-screw action preserving distances, and semidirect-product decomposition over a commutative ring. (30 declarations; Selig 2005; Porteous 1995; Kuipers 1999)

**Sources**: [Selig 2005](https://doi.org/10.1007/b138859), *Geometric Fundamentals of Robotics*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Kuipers 1999](https://doi.org/10.1515/9780691211701), *Quaternions and Rotation Sequences*


### The Quaternionic Double Cover of $\mathrm{SO}(4)$, $\mathrm{U}(2)$, and Hopf Equivariance

`PaperLib.Algebra.Quaternion.RotationCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/RotationCover.lean) · 92 public theorems · 19 definitions · 885 lines

Coordinate and Cayley–Dickson identifications of $\mathbb{H}[\mathbb{R}]$, the double cover $\phi \colon \mathrm{U}(\mathbb{H}[\mathbb{R}]) \times \mathrm{U}(\mathbb{H}[\mathbb{R}]) \to \mathrm{SO}(4)$ given by $(a, b) \mapsto (x \mapsto a x \overline{b})$, its exact kernel $\{(1, 1), (-1, -1)\}$ and reduced-trace free-action criterion on $\mathbb{R}^4 \setminus \{0\}$, the canonical injective embedding $\mathrm{U}(2) \hookrightarrow \mathrm{SO}(4)$ with orientation-reversing $\mathrm{O}(4)$ conjugation, and equivariance of the Hopf ratio map $\mathbb{H}[\mathbb{R}] \to \mathbb{C} \cup \{\infty\}$ (`OnePoint ℂ`).

**Main declarations**

- `finFourLinearEquiv`, `complexProdLinearEquiv`, `finFourToComplexProd`, `finFourToFinTwoComplex`: real coordinate and Cayley–Dickson equivalences on `ℍ[ℝ]`.
- `unitCircleQuat`, `jUnitary`: unit circle `e^{iθ}` and `j` in `unitary ℍ[ℝ]`.
- `doubleCoverSO4`, `doubleCoverSO4_eq_one_iff`, `card_ker_doubleCoverSO4`, `fixed_point_imp_re_eq`: double cover `unitary ℍ[ℝ] × unitary ℍ[ℝ] →* SO(4)`, kernel, and reduced-trace fixed-point obstruction.
- `u2ToSO4`, `unitCirclePairToU2`, `quatConjO4`, `orientRevConjSO4`: injective embedding `U(2) →* SO(4)`, bridge to `doubleCoverSO4`, and factor-swapping `O(4)` conjugation.
- `quatHopfOnePoint`, `onePointAntipode`, `hopfBaseAction`: Hopf ratio map into `OnePoint ℂ`, fixed-point-free antipode, and commuting Möbius base action.

**Literature-linked results**

- *theorem, exact match* — Cayley–Dickson complex identification of ℍ[ℝ], spin double cover (a, b) ↦ (x ↦ a x b̄) onto SO(4) with kernel ±(1, 1), U(2) embedding, and Hopf map equivariance on OnePoint ℂ. (92 declarations; Conway & Smith 2003; Porteous 1995; Brown 1967)

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Brown 1967](https://doi.org/10.2140/pjm.1967.20.415), *On generalized Cayley–Dickson algebras*


### Unit Quaternions and Three-Dimensional Spatial Rotations

`PaperLib.Algebra.Quaternion.SpatialRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/SpatialRotation.lean) · 66 public theorems · 6 definitions · 710 lines

This module develops the canonical real quaternion calculus on `ℍ[ℝ]` (`Quaternion ℝ`) and `EuclideanSpace ℝ (Fin 3)` for three-dimensional spatial rotations, building directly on `Mathlib.Analysis.Quaternion`, `Mathlib.LinearAlgebra.CrossProduct`, and `Mathlib.Geometry.Euclidean.Angle.Unoriented.Basic`:

1. **Scalar–vector decomposition (`Quaternion.mkVec`, `Quaternion.vecPart`, `Quaternion.ofVec`)**: explicit identification of `ℍ[ℝ]` with pairs `(u, v) ∈ ℝ × EuclideanSpace ℝ (Fin 3)`, Hamilton's product law in inner and cross products, conjugation and reduced-norm identities, and the pure quaternion embedding `ofVec v = mkVec 0 v`.
2. **Spatial rotation action and axis–angle quaternions (`Quaternion.rotateVec`, `Quaternion.axisAngleQuat`)**: adjoint rotation action `rotateVec q v = (q * ofVec v * star q).vecPart`, group-action and linearity laws, preservation of the Euclidean inner product, norm, and cross product for unit quaternions (`normSq q = 1`), Rodrigues's rotation formula for `axisAngleQuat N θ`, axis invariance, kernel characterization (`±1`), and conjugation equivariance.
3. **Shortest-arc rotation quaternion (`Quaternion.arcQuat`)**: closed-form unit quaternion carrying a unit vector `U` to a non-antipodal unit vector `V`, its axis–angle identification at half the Euclidean angle `InnerProductGeometry.angle U V`, and the intertwining identity `axisAngleQuat V θ * arcQuat U V = arcQuat U V * axisAngleQuat U θ`.
4. **Concrete nontriviality witnesses**: explicit `90°` rotation about the `z`-axis via `axisAngleQuat` and `arcQuat` carrying the first standard basis vector to the second.

**Main declarations**

- `Quaternion.mkVec`, `Quaternion.vecPart`, `Quaternion.ofVec`: scalar–vector construction, vector part projection, and pure quaternion embedding on `ℍ[ℝ]` and `EuclideanSpace ℝ (Fin 3)`.
- `Quaternion.mkVec_mul_mkVec`, `Quaternion.ofVec_mul_ofVec`: Hamilton's scalar–vector product law in terms of inner and cross products.
- `Quaternion.rotateVec`, `Quaternion.ofVec_rotateVec`, `Quaternion.rotateVec_mul`, `Quaternion.inner_rotateVec`, `Quaternion.norm_rotateVec`, `Quaternion.rotateVec_cross`: quaternionic spatial rotation action and its $\mathrm{SO}(3)$ invariance properties for unit quaternions.
- `Quaternion.axisAngleQuat`, `Quaternion.rotateVec_axisAngleQuat`, `Quaternion.rotateVec_axisAngleQuat_self`, `Quaternion.rotateVec_eq_id_iff_of_normSq_one`, `Quaternion.rotateVec_axisAngleQuat_eq_id_iff`: axis–angle unit quaternions, Rodrigues's rotation formula, fixed axis, and kernel characterization.
- `Quaternion.mul_axisAngleQuat_mul_star`, `Quaternion.axisAngleQuat_mul_eq_mul_axisAngleQuat`: conjugation equivariance and intertwining law for axis–angle quaternions.
- `Quaternion.arcQuat`, `Quaternion.normSq_arcQuat`, `Quaternion.rotateVec_arcQuat`, `Quaternion.arcQuat_eq_axisAngleQuat`, `Quaternion.axisAngleQuat_mul_arcQuat`: shortest-arc unit quaternion rotating a unit vector `U` to a non-antipodal unit vector `V`, its axis–angle identification, and intertwining with axis rotations.
- `Quaternion.rotateVec_axisAngleQuat_e2_quarter_pi`, `Quaternion.axisAngleQuat_e2_quarter_pi_ne_id`, `Quaternion.rotateVec_arcQuat_e0_e1`: concrete nontrivial spatial rotation witnesses on `EuclideanSpace ℝ (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Scalar–vector quaternion calculus on ℍ[ℝ] and ℝ³, conjugation rotation action q v q̄, orthogonality, norm/inner-product/cross-product preservation, and composition laws. (66 declarations; Kuipers 1999; Horn 1987; Conway & Smith 2003)

**Sources**: [Kuipers 1999](https://doi.org/10.1515/9780691211701), *Quaternions and Rotation Sequences*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Horn 1987](https://doi.org/10.1364/josaa.4.000629), *Closed-form solution of absolute orientation using unit quaternions*


### Split Quaternions (Coquaternions): Involutions, Matrix Representations, Exponential, and Rotors

`PaperLib.Algebra.Quaternion.SplitQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/SplitQuaternion.lean) · 205 public theorems · 24 definitions · 1,370 lines

Flags: 1 formalization caveat

This module develops Cockle's split quaternion (coquaternion) algebra `SplitQuaternion R = QuaternionAlgebra R (-1) 0 1 = ℍ[R, -1, 0, 1]` over commutative rings, fields, and `ℝ`, building on `Mathlib.Algebra.Quaternion`, `TauCeti.Algebra.Quaternion`, and `PaperLib.Algebra.Quaternion.Basic`:

1. **Basis units, coordinate multiplication, reduced norm, and pure part**: generators `i`, `j`, `k` (`i^2 = -1`, `j^2 = k^2 = 1`, `ij = -ji = k`, `jk = -kj = -i`, `ki = -ik = j`), indefinite reduced norm `normForm (-1) 0 1 q = q.re^2 + q.imI^2 - q.imJ^2 - q.imK^2`, pure part `im`, and `sq_of_re_eq_zero`.
2. **Component involutions (`conjI`, `conjJ`, `conjK`)**: three involutive `R`-linear anti-automorphisms preserving `normForm`, inner-conjugation identities (`conjI q = -i * star q * i`, `conjJ q = j * star q * j`, `conjK q = k * star q * k`), bundled `conjILinearEquiv` and `conjIAlgEquiv`, and Euclidean `(q * conjI q).re`.
3. **Inversion, causal classification, and Euclidean norm**: explicit field inversion `inv`; over `ℝ`, the four-way partition into `0`, `IsElliptic`, `IsHyperbolic`, and `IsParabolic` with exclusivity, witnesses, and zero divisors; plus `euclidNormSq` and `euclidNorm`.
4. **Matrix representations**: `toRealMatrixEquiv` (`SplitQuaternion R ≃ₐ[R] M₂(R)` for `[Invertible (2 : R)]`) inducing `unitaryEquivSL2`, complex `2 × 2` embedding `toComplexMatrix` intertwining `conjI` with `ᴴ`, and left-regular `4 × 4` representation `toRealMatrix4` intertwining `conjI` with `ᵀ`.
5. **Exponential, principal logarithm, and rotor action on `SplitQuaternion ℝ`**: three-branch `exp` with `normForm (exp q) = Real.exp (2 * q.re)`, `exp_add_smul`, `exp_noncomm_witness`, principal `log` with `exp_log` and `exp_log_of_pureNormSq_pos`, and unit-rotor invariance.

**Main declarations**

- `SplitQuaternion`: Cockle's split quaternion algebra `QuaternionAlgebra R (-1) 0 1`.
- `SplitQuaternion.i`, `SplitQuaternion.j`, `SplitQuaternion.k`, `SplitQuaternion.im`, `SplitQuaternion.normForm_apply_eq`, `SplitQuaternion.sq_of_re_eq_zero`.
- `SplitQuaternion.conjI`, `SplitQuaternion.conjJ`, `SplitQuaternion.conjK`, `SplitQuaternion.conjILinearEquiv`, `SplitQuaternion.conjIAlgEquiv`, `SplitQuaternion.re_mul_conjI`.
- `SplitQuaternion.inv`, `SplitQuaternion.IsElliptic`, `SplitQuaternion.IsHyperbolic`, `SplitQuaternion.IsParabolic`, `SplitQuaternion.euclidNormSq`, `SplitQuaternion.euclidNorm`.
- `SplitQuaternion.toRealMatrixEquiv`, `SplitQuaternion.unitaryEquivSL2`, `SplitQuaternion.toComplexMatrix`, `SplitQuaternion.toRealMatrix4`.
- `SplitQuaternion.pureNormSq`, `SplitQuaternion.exp`, `SplitQuaternion.log`, `SplitQuaternion.exp_add_smul`, `SplitQuaternion.exp_log`, `SplitQuaternion.normForm_conj_of_mem_unitary`, `SplitQuaternion.re_conj_of_mem_unitary`.

**Literature-linked results**

- *theorem, exact match* — Split quaternion basis multiplication, involutions, split-norm form, 2×2 matrix representation, exponential/logarithm formulas on ℝ, and hyperbolic/elliptic rotors. (205 declarations; Voight 2021; Porteous 1995; Lam 2004; Scharlau 1985)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Porteous 1995](https://doi.org/10.1017/cbo9780511470912), *Clifford Algebras and the Classical Groups*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Three-Parameter Generalized Quaternion Algebras

`PaperLib.Algebra.Quaternion.ThreeParamQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Quaternion/ThreeParamQuaternion.lean) · 204 public theorems · 27 definitions · 1,432 lines

This module develops Şentürk and Ünal's three-parameter generalized quaternion algebra `ThreeParamQuaternion R c₁ c₂ c₃` (`ℍ₃[R,c₁,c₂,c₃]`) over an arbitrary commutative ring `R` with arbitrary scalar parameters `c₁ c₂ c₃ : R`, building on `Mathlib`, `TauCeti`, and `PaperLib.Algebra.Quaternion.SplitQuaternion`:

1. **Module, ring, star-ring, and algebra structure**: four-coordinate structure `⟨re, im₁, im₂, im₃⟩`, tuple/product equivalences `equivProd` and `equivTuple`, scalar coercion `coe`, pure part `im`, basis units `e₁`, `e₂`, `e₃`, associative ring multiplication, quaternion conjugation `star`, `StarRing` and `Algebra R` instances, complete `@[simp, grind =]` coordinate and basis multiplication rules, and rank-`4` free module basis `basisOneE`.
2. **Reduced trace, norm quadratic form, Cayley–Hamilton identity, and units**: bundled linear reduced trace `reducedTrace` (`2 * q.re`), diagonal reduced norm `normForm` (`q.re ^ 2 + c₁ * c₂ * q.im₁ ^ 2 + c₁ * c₃ * q.im₂ ^ 2 + c₂ * c₃ * q.im₃ ^ 2`), conjugate norm identities `mul_star_self` and `star_mul_self`, multiplicativity `normForm_mul` and `normFormMonoidHom`, characteristic-free quadratic Cayley–Hamilton identity `sq_sub_reducedTrace_smul_add_normForm`, and unit criterion `isUnit_iff_isUnit_normForm`.
3. **Universal ternary even Clifford algebra isomorphism**: without any invertibility or characteristic assumptions on `R` or `c₁, c₂, c₃`, `evenCliffordEquiv` establishes a canonical `R`-algebra isomorphism `ℍ₃[R,c₁,c₂,c₃] ≃ₐ[R] CliffordAlgebra.even (ternaryQuadForm c₁ c₂ c₃)` where `ternaryQuadForm c₁ c₂ c₃ = QuadraticMap.weightedSumSquares R ![-c₃, -c₂, -c₁]`, intertwining `star` with `CliffordAlgebra.reverseEven` (`evenCliffordEquiv_star`).
4. **Quaternion specializations**: star-preserving `R`-algebra isomorphisms `toQuaternionAlgebraEquiv` (`ℍ₃[R,1,c₂,c₃] ≃ₐ[R] QuaternionAlgebra R (-c₂) 0 (-c₃)`), `toHamiltonEquiv` (`ℍ₃[R,1,1,1] ≃ₐ[R] ℍ[R]`), `toSplitQuaternionEquiv` (`ℍ₃[R,1,1,-1] ≃ₐ[R] SplitQuaternion R`), `semiQuaternionEquiv` (`ℍ₃[R,1,1,0] ≃ₐ[R] QuaternionAlgebra R (-1) 0 0`), and `splitSemiQuaternionEquiv` (`ℍ₃[R,1,-1,0] ≃ₐ[R] QuaternionAlgebra R 1 0 0`).
5. **Product topology, summability, and parameter-regime benchmarks**: induced product topology, `IsTopologicalRing`, `ContinuousSMul`, `ContinuousStar`, `continuousLinearEquivTuple`, coordinatewise `hasSum_iff`, `summable_iff`, and `@[simp]` `tsum` coordinate projections, plus the exact commutativity criterion `mul_comm_iff`, degenerate Grassmann witness on `ℍ₃[ℤ,0,0,1]`, zero-divisor witness on `ℍ₃[ℤ,1,1,-1]`, and positive-parameter real division-algebra anisotropy `normForm_eq_zero_iff_of_pos` and `isUnit_iff_ne_zero_of_pos`.

**Main declarations**

- `ThreeParamQuaternion`, `ℍ₃[R,c₁,c₂,c₃]`: three-parameter generalized quaternion algebra over `R`.
- `ThreeParamQuaternion.e₁`, `ThreeParamQuaternion.e₂`, `ThreeParamQuaternion.e₃`, `ThreeParamQuaternion.coe`, `ThreeParamQuaternion.im`, `ThreeParamQuaternion.linearEquivTuple`, `ThreeParamQuaternion.basisOneE`, `ThreeParamQuaternion.finrank_eq_four`.
- `ThreeParamQuaternion.reducedTrace`, `ThreeParamQuaternion.normForm`, `ThreeParamQuaternion.normFormMonoidHom`, `ThreeParamQuaternion.mul_star_self`, `ThreeParamQuaternion.star_mul_self`, `ThreeParamQuaternion.sq_sub_reducedTrace_smul_add_normForm`, `ThreeParamQuaternion.isUnit_iff_isUnit_normForm`.
- `ThreeParamQuaternion.ternaryQuadForm`, `ThreeParamQuaternion.evenCliffordEquiv`, `ThreeParamQuaternion.evenCliffordEquiv_star`.
- `ThreeParamQuaternion.toQuaternionAlgebraEquiv`, `ThreeParamQuaternion.toHamiltonEquiv`, `ThreeParamQuaternion.toSplitQuaternionEquiv`, `ThreeParamQuaternion.semiQuaternionEquiv`, `ThreeParamQuaternion.splitSemiQuaternionEquiv`.
- `ThreeParamQuaternion.continuousLinearEquivTuple`, `ThreeParamQuaternion.hasSum_iff`, `ThreeParamQuaternion.summable_iff`, `ThreeParamQuaternion.tsum_re`, `ThreeParamQuaternion.tsum_im₁`, `ThreeParamQuaternion.tsum_im₂`, `ThreeParamQuaternion.tsum_im₃`.
- `ThreeParamQuaternion.mul_comm_iff`, `ThreeParamQuaternion.exists_mul_comm_ne_of_ne_zero`, `ThreeParamQuaternion.normForm_eq_zero_iff_of_pos`, `ThreeParamQuaternion.isUnit_iff_ne_zero_of_pos`.

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Jafari & Yaylı 2015](https://doi.org/10.1501/commua1_0000000724), *Generalized quaternions and their algebraic properties*


