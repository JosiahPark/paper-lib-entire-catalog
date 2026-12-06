# Quadratic Form

Area `PaperLib.FieldTheory.QuadraticForm` of DeepMind's PaperLib: 17 modules, 554 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlbertPfister` | 23 | Albert's Biquaternion Isotropy Theorem and Pfister's Ten-Dimensional Theorem |
| `CharFreeWitt` | 41 | Characteristic-Free Witt Group of Nonsingular Quadratic Spaces |
| `FinitePointCount` | 41 | Smooth Affine Conic Point Counting and Quadratic-Form Fiber Enumeration over Finite Fields |
| `FiniteWitt/CharTwoClassification` | 16 | Arf Classification, Witt Cancellation, and Witt Extension in Characteristic Two |
| `FiniteWitt/CharTwoPlanes` | 26 | Characteristic-Two Finite-Field Binary Planes and Double-Elliptic Collapse |
| `FiniteWitt/CharTwoTransitivity` | 6 | Orthogonal and Dickson-Kernel Transitivity Across Finite Fields |
| `FiniteWitt/QuadraticCounting` | 12 | Finite-Field Quadratic Level-Set Counting and Bereczky's Irreducible Isometry Theorem |
| `FiniteWitt/QuadraticSign` | 54 | Finite-Field Orthogonal Sign Algebra, Nondegeneracy Bridge, and Witt Sign Classification |
| `FiniteWitt/Structure` | 34 | Complete Ring Structure and Isomorphism Classification of Finite-Field Witt Rings |
| `FiniteWitt/UInvariant` | 30 | Kaplansky's General $u$-Invariant and Universal Binary Capacity over Finite Fields |
| `PfisterWitt` | 67 | Pfister Arithmetic, Quaternion Norm Forms, Higher Powers `I³(K)/I⁴(K)`, and Albert Forms |
| `PythagorasLevel` | 83 | Stufe (Level), Pythagoras Number, Pythagorean Fields, and Kaplansky's Radical |
| `RationalAnisotropic` | 28 | Rational-Extension Anisotropy, Multiplier Forms, and Clifford Invariants |
| `Springer/OddDegree` | 16 | Springer's Odd-Degree Extension Theorem |
| `Springer/QuadraticExact` | 21 | Quadratic-Extension Plane Splitting, Witt Exactness, and Separating Witnesses |
| `WittPrime/Harrison` | 40 | Ordering Signatures and the Lorenz–Leicht–Harrison Prime Ideal Classification |
| `WittPrime/LocalGlobal` | 16 | Pfister's Local–Global Principle, Diller–Dress Theorem, and Odd-Degree Level Conservation |

### Albert's Biquaternion Isotropy Theorem and Pfister's Ten-Dimensional Theorem

`PaperLib.FieldTheory.QuadraticForm.AlbertPfister` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/AlbertPfister.lean) · 23 public theorems · 0 definitions · 1,052 lines

Over a field $K$ with $\mathrm{char}(K) \neq 2$ (`[Invertible (2 : K)]`), this module establishes two classical pillars of the algebraic theory of quadratic forms via elementary Witt-ring and Brauer-index arguments under standard Lean axioms:

1. **Albert's Biquaternion Isotropy Theorem** (Albert 1939; Lam, Ch. III, Thm. 4.8): for units $a_1, b_1, a_2, b_2 \in K^\times$, the biquaternion tensor product $(a_1, b_1)_K \otimes_K (a_2, b_2)_K$ fails to be a division algebra (equivalently has zero divisors, or has Schur index $\le 2$, or equals a single quaternion Brauer class $[(c, d)]$) if and only if the six-dimensional Albert form $\langle a_1, b_1, -a_1 b_1, -a_2, -b_2, a_2 b_2 \rangle$ (equivalently $\langle -a_1, -b_1, a_1 b_1, a_2, b_2, -a_2 b_2 \rangle$) is isotropic. Consequently, every $6$-dimensional regular form over $K$ with trivial signed discriminant and Clifford invariant of Schur index $\le 2$ (in particular, trivial Clifford invariant) is isotropic.
2. **Pfister's $10$-Dimensional Isotropy Theorem** (Pfister 1966, Satz 14; Lam, Ch. V, Prop. 2.8): every $10$-dimensional regular quadratic form over $K$ with trivial signed discriminant and trivial Clifford invariant is isotropic.
3. **Sharpness and non-vacuity witnesses**: over $\mathbb{R}$, the $8$-dimensional form $8 \langle 1 \rangle$ has trivial signed discriminant and trivial Clifford invariant yet is anisotropic (rank $8$ is sharp), and $10 \langle 1 \rangle$ is anisotropic of rank $10$ with nontrivial signed discriminant.

**Main declarations**

- `PaperLib.RegularFormClass.exists_mkRankOne_mul_eq_pfisterFormClass_of_rank_eq_four`, `PaperLib.RegularFormClass.cliffordInvariant_eq_quaternionClass_of_rank_eq_four`: quaternion representation for rank-$4$ forms with trivial signed discriminant.
- `PaperLib.BrauerGroup.index_quaternionClass_le_two`: Schur index bound $\le 2$ for quaternion classes.
- `PaperLib.BrauerGroup.index_quaternionClass_mul_le_two_iff_not_anisotropic_albertForm`, `PaperLib.BrauerGroup.exists_eq_quaternionClass_iff_not_anisotropic_albertForm`, `PaperLib.QuaternionAlgebra.tensorProduct_not_division_iff_not_anisotropic_albertForm`, `PaperLib.QuaternionAlgebra.tensorProduct_exists_zeroDivisor_iff_not_anisotropic_albertForm`, `PaperLib.QuaternionAlgebra.tensorProduct_not_division_iff_not_anisotropic_signedAlbert`: **Albert's Biquaternion Isotropy Theorem**.
- `PaperLib.RegularFormClass.not_anisotropic_of_rank_eq_six_signedDiscr_zero_index_le_two`, `PaperLib.RegularFormClass.not_anisotropic_of_rank_eq_six_signedDiscr_zero_cliffordInvariant_one`: $6$-dimensional isotropy corollaries.
- `PaperLib.RegularFormClass.not_anisotropic_of_rank_ten_signedDiscr_zero_cliffordInvariant_one`: **Pfister's $10$-Dimensional Isotropy Theorem**.
- `PaperLib.RegularFormClass.anisotropic_nsmul_one_real`, `PaperLib.RegularFormClass.signedDiscr_eight_one_real`, `PaperLib.RegularFormClass.cliffordInvariant_eight_one_real`, `PaperLib.RegularFormClass.signedDiscr_ten_one_real_ne_zero`, `PaperLib.RegularFormClass.not_anisotropic_five_hyperbolic_real`: sharpness and non-vacuity witnesses over $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Albert's biquaternion isotropy theorem characterizing non-division (zero divisors / Schur index ≤ 2 / single-quaternion Brauer class) of (a₁, b₁)_K ⊗_K (a₂, b₂)_K by isotropy of the 6-dimensional Albert form ⟨a₁, b₁, -a₁b₁, -a₂, -b₂, a₂b₂⟩. (8 declarations; Albert 1939)
- *theorem, exact match* — Pfister's 10-dimensional isotropy theorem: every 10-dimensional regular quadratic form over a field of characteristic ≠ 2 with trivial signed discriminant and trivial Clifford invariant is isotropic. (1 declaration; Pfister 1966)
- *theorem, exact match* — Witt-ring proofs of Albert's biquaternion isotropy theorem and Pfister's 10-dimensional isotropy theorem, together with the rank-8 real sharpness witness 8⟨1⟩. (5 declarations; Lam 2005)

**Sources**: [Albert 1939](https://doi.org/10.1090/coll/024), *Structure of Algebras*; [Pfister 1966](https://doi.org/10.1007/bf01389724), *Quadratische Formen in beliebigen Körpern*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Characteristic-Free Witt Group of Nonsingular Quadratic Spaces

`PaperLib.FieldTheory.QuadraticForm.CharFreeWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/CharFreeWitt.lean) · 41 public theorems · 16 definitions · 974 lines

Over a field `K` of characteristic `2`, `TauCeti.WittRing K` is unavailable because `[Invertible (2 : K)]` fails and nonsingular quadratic spaces are not diagonalizable. Building on `PaperLib.LinearAlgebra.QuadraticForm.PolarNeutral` and following Baeza (1978) and Elman–Karpenko–Merkurjev (2008, Ch. II, §§7–8; Ch. III, §18), this module constructs the characteristic-free quadratic Witt group `QuadraticForm.PolarWittGroup K` of finite-dimensional polar-regular quadratic spaces, develops Witt class calculus, proves functorial characteristic-free scalar extension and Springer's odd-degree injectivity theorem, establishes the canonical additive isomorphism `PolarWittGroup K ≃+ TauCeti.WittRing K` when `[Invertible (2 : K)]`, and proves `2`-torsion in characteristic `2` together with nontriviality over `ZMod 2`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `QuadraticForm.PolarWittEquiv`: Witt equivalence of polar-regular quadratic spaces (`Q₁ ⊥ (-Q₂)` is neutral).
- `QuadraticForm.PolarRegularPresentation`, `QuadraticForm.PolarWittGroup`, `QuadraticForm.polarWittClass`: small coordinate presentations, the characteristic-free Witt group `W_q(K)`, and the Witt class map `[Q] ∈ W_q(K)`.
- `QuadraticForm.PolarWittGroup.dimMod2`: dimension-parity homomorphism `W_q(K) →+ ZMod 2`.
- `QuadraticForm.PolarWittGroup.baseChange`: characteristic-free scalar extension `W_q(K) →+ W_q(L)` along any field extension `L / K`.
- `QuadraticForm.polarWittToWittRingHom`, `QuadraticForm.polarWittAddEquivWittRing`: canonical additive isomorphism `W_q(K) ≃+ W(K)` when `[Invertible (2 : K)]`.
- `QuadraticForm.charTwoNormOnePlane`: anisotropic norm-one binary quadratic form `x 0 ^ 2 + x 0 * x 1 + x 1 ^ 2` over `ZMod 2`.

**Main results**

- `QuadraticForm.exists_anisotropic_polarWittClass_eq`, `QuadraticForm.polarWittClass_eq_iff_equivalent_of_anisotropic`: existence and uniqueness up to isometry of anisotropic representatives in `PolarWittGroup K`.
- `QuadraticForm.PolarWittGroup.baseChange_injective_of_odd_finrank`: Springer's odd-degree injectivity theorem for `PolarWittGroup.baseChange` in arbitrary characteristic.
- `QuadraticForm.isNeutral_iff_wittClass_eq_zero`: neutrality coincides with vanishing in `TauCeti.WittRing K` when `[Invertible (2 : K)]`.
- `QuadraticForm.two_nsmul_polarWittGroup_eq_zero`, `QuadraticForm.two_nsmul_polarWittClass_eq_zero_of_charTwo`: `PolarWittGroup K` has exponent `2` whenever `[CharP K 2]`.
- `QuadraticForm.isPolarRegular_charTwoNormOnePlane`, `QuadraticForm.anisotropic_charTwoNormOnePlane`, `QuadraticForm.polarWittClass_charTwoNormOnePlane_ne_zero`, `QuadraticForm.nontrivial_polarWittGroup_zmod_two`: nontriviality of `PolarWittGroup (ZMod 2)`.

**Literature-linked results**

- *theorem, close match* — Witt groups of nonsingular quadratic spaces without 2 invertible, hyperbolic/metabolic splitting, and binary norm-one planes in characteristic 2. (4 declarations; Baeza 1978)

**Sources**: [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Baeza 1978](https://doi.org/10.1007/bfb0070341), *Quadratic Forms Over Semilocal Rings*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Smooth Affine Conic Point Counting and Quadratic-Form Fiber Enumeration over Finite Fields

`PaperLib.FieldTheory.QuadraticForm.FinitePointCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FinitePointCount.lean) · 41 public theorems · 15 definitions · 1,402 lines

This module develops exact point-counting formulas for smooth affine conics and Lidl–Niederreiter's fiber and isotropic-vector enumeration for finite-dimensional non-degenerate quadratic forms over finite fields of odd characteristic under standard Lean axioms, building on the finite-field Witt classification in `PaperLib.FieldTheory.QuadraticForm.FiniteWitt.Structure`, `TauCeti.hyperbolicPlane`, and `quadraticChar`.

**Main declarations**

- `FiniteField.conicEval`, `FiniteField.conicEval_def`, `FiniteField.conicEval_apply`, `FiniteField.conicDiscr`, `FiniteField.conicDiscr_def`, `FiniteField.conicShiftedConst`, `FiniteField.conicShiftedConst_def`: affine conic polynomial evaluation, quadratic discriminant $b^2 - 4 a c$, and center-shifted constant term $f + (c d^2 - b d e + a e^2) / (b^2 - 4 a c)$.
- `FiniteField.three_le_natCard`, `FiniteField.natCard_conic_eq`, `FiniteField.natCard_conic_eq_one`, `FiniteField.natCard_conic_eq_sub_one`, `FiniteField.natCard_conic_eq_add_one`, `FiniteField.natCard_conic_eq_two_mul_sub_one`, `FiniteField.conic_nonempty`: exact four-regime point count ($1$, $q - 1$, $q + 1$, $2 q - 1$) and universal nonemptiness of smooth affine conics over finite fields with $2 \in K^\times$.
- `QuadraticForm.detSquareClass`, `QuadraticForm.detSquareClass_def`, `QuadraticForm.detSquareClass_eq_of_basis`, `QuadraticForm.detSquareClass_of_subsingleton`, `QuadraticForm.detSquareClass_of_finrank_eq_zero`, `QuadraticForm.detSquareClass_weightedSumSquares`, `QuadraticForm.Equivalent.detSquareClass_eq`, `QuadraticForm.detSquareClass_eq_one_or_neg_one`, `QuadraticForm.detSquareClass_ne_zero_iff`, `QuadraticForm.discr_formClass_eq_zero_iff_detSquareClass_eq_one`, `QuadraticForm.discr_formClass_eq_iff_detSquareClass_eq`, `QuadraticForm.equivalent_iff_finrank_eq_and_detSquareClass_eq`, `QuadraticForm.detSquareClass_prod`, `QuadraticForm.detSquareClass_hyperbolicPlane`: basis-independent Gram-determinant quadratic character invariant in $\{-1, 0, 1\}$, isometry classification bridge to `TauCeti.RegularFormClass.discr`, orthogonal-sum multiplicativity, and evaluation on `TauCeti.hyperbolicPlane`.
- `QuadraticForm.natCard_fiber_eq_of_nondegenerate`, `QuadraticForm.natCard_fiber_eq_of_odd`, `QuadraticForm.natCard_fiber_eq_of_odd_of_ne_zero`, `QuadraticForm.natCard_fiber_eq_of_even_of_ne_zero`, `QuadraticForm.natCard_fiber_zero_of_finrank_eq_zero`, `QuadraticForm.natCard_fiber_zero_of_odd`, `QuadraticForm.natCard_fiber_zero_of_even`, `QuadraticForm.natCard_ne_zero_isotropic_eq`, `QuadraticForm.natCard_ne_zero_isotropic_of_finrank_eq_zero`, `QuadraticForm.natCard_ne_zero_isotropic_of_odd`, `QuadraticForm.natCard_ne_zero_isotropic_of_even`: Lidl–Niederreiter exact fiber and nonzero isotropic-vector counts in all ranks and parities.
- `QuadraticForm.natCard_sum_two_sq_zmod_three`, `QuadraticForm.natCard_hyperbolicPlane_zmod_three`, `QuadraticForm.not_equivalent_sum_two_sq_hyperbolicPlane_zmod_three`, `QuadraticForm.equivalent_sum_two_sq_hyperbolicPlane_zmod_five`, `QuadraticForm.natCard_sum_two_sq_zmod_five`, `QuadraticForm.natCard_nonsplit_binary_zmod_five`: concrete witnesses over `ZMod 3` and `ZMod 5`.

**Literature-linked results**

- *theorem, exact match* — Exact fiber and nonzero isotropic-vector enumeration formulas for nondegenerate quadratic forms in odd and even dimensions over finite fields of odd characteristic, together with four-regime point counts (1, q-1, q+1, 2q-1) on smooth affine conics. (11 declarations; Lidl & Niederreiter 1997)
- *theorem, close match* — Closed-form solution counts for Q(x) = c over finite fields of odd characteristic in terms of dimension parity and quadratic character of the signed determinant. (2 declarations; Carlitz 1954)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Carlitz 1954](https://doi.org/10.1215/s0012-7094-54-02114-6), *Representations by quadratic forms in a finite field*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Arf Classification, Witt Cancellation, and Witt Extension in Characteristic Two

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.CharTwoClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/CharTwoClassification.lean) · 16 public theorems · 1 definitions · 585 lines

Building on the standard binary planes `QuadraticForm.hyperbolicPlane` and `QuadraticForm.ellipticPlane` in `PaperLib.FieldTheory.QuadraticForm.FiniteWitt.CharTwoPlanes`, this module establishes the finite-field characteristic-$2$ Arf classification theorem, Witt cancellation, orthogonal complement splitting, and unified finite-field Witt extension:

1. **Symplectic polar coordinate expansion and existence**: coordinate expansion `QuadraticForm.IsSymplecticPolarFrame.charTwo_eq_sum` and existence of a symplectic polar basis `QuadraticForm.hasSymplecticPolarBasis_of_charTwo` for any finite-dimensional polar-nondegenerate quadratic form in characteristic $2$.
2. **Arf classification and Witt cancellation in characteristic $2$**: canonical decomposition into `hyperbolicPi K m` or `(ellipticPlane K c).prod (hyperbolicPi K k)`, the rank–Arf classification `QuadraticForm.equivalent_iff_finrank_eq_and_arfInvariant_eq_of_charTwo` (and its explicit-basis variant), and right/left Witt cancellation `QuadraticForm.equivalent_of_prod_equivalent_of_charTwo` and `QuadraticForm.equivalent_of_prod_equivalent_right_of_charTwo`.
3. **Orthogonal complements and unified finite-field Witt extension**: complementary splitting of finite-dimensional polar-nondegenerate subspaces, characteristic-$2$ Witt extension `QuadraticForm.exists_isometryEquiv_extension_of_charTwo`, and the characteristic-free finite-field Witt extension `QuadraticForm.exists_isometryEquiv_extension_of_finite`.

**Main declarations**

- `QuadraticForm.IsSymplecticPolarFrame.charTwo_eq_sum`, `QuadraticForm.hasSymplecticPolarBasis_of_charTwo`.
- `QuadraticForm.hyperbolicPi`, `QuadraticForm.hyperbolicPi_def`, `QuadraticForm.hyperbolicPi_apply`, `QuadraticForm.hasSymplecticPolarBasis_hyperbolicPi`, `QuadraticForm.arfInvariant_hyperbolicPi`, `QuadraticForm.equivalent_hyperbolicPi_or_ellipticProdHyperbolicPi_of_charTwo`, `QuadraticForm.arfInvariant_eq_zero_iff_equivalent_hyperbolicPi`, `QuadraticForm.equivalent_iff_finrank_eq_and_arfInvariant_eq_of_hasSymplecticPolarBasis`, `QuadraticForm.equivalent_iff_finrank_eq_and_arfInvariant_eq_of_charTwo`, `QuadraticForm.equivalent_of_prod_equivalent_of_charTwo`, `QuadraticForm.equivalent_of_prod_equivalent_right_of_charTwo`.
- `QuadraticForm.isCompl_orthogonal_of_polarBilin_nondegenerate`, `QuadraticForm.nondegenerate_polarBilin_restrict_orthogonal`, `QuadraticForm.exists_isometryEquiv_extension_of_charTwo`, `QuadraticForm.exists_isometryEquiv_extension_of_finite`.

**Literature-linked results**

- *theorem, close match* — Symplectic polar normal form, Arf invariant classification of finite-dimensional polar-nondegenerate quadratic spaces over finite fields of characteristic 2 into ℍ^m or 𝔼_c ⊥ ℍ^k, and Witt cancellation. (8 declarations; Arf 1941)
- *theorem, close match* — Orthogonal complement splitting of polar-nondegenerate subspaces and Witt's isometry extension theorem across finite fields of characteristic 2 and arbitrary characteristic. (3 declarations; Grove 2002)

**Sources**: [Arf 1941](https://doi.org/10.1515/crll.1941.183.148), *Untersuchungen über quadratische Formen in Körpern der Charakteristik 2. (Teil I.)*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Characteristic-Two Finite-Field Binary Planes and Double-Elliptic Collapse

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.CharTwoPlanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/CharTwoPlanes.lean) · 26 public theorems · 5 definitions · 599 lines

This module develops finite-field characteristic-$2$ Artin–Schreier preliminaries and the theory of standard nondegenerate binary quadratic planes (`hyperbolicPlane` and `ellipticPlane`):

1. **Finite fields of characteristic $2$ (`FiniteField`, `ExpChar`, `Aschbacher`)**: surjectivity of squaring `FiniteField.exists_sq_eq_of_charTwo`, exact index-`2` Artin–Schreier quotient `ExpChar.natCard_quotient_artinSchreierHom_charTwo`, uniqueness of the nonzero Artin–Schreier coset, and proof that `Aschbacher.anisotropicCoeff K` lies outside the Artin–Schreier image and represents its unique nonzero coset.
2. **Standard binary planes and double-elliptic collapse**: `QuadraticForm.hyperbolicPlane` and `QuadraticForm.ellipticPlane`, nondegeneracy of their polar bilinear forms, anisotropy of `ellipticPlane K (Aschbacher.anisotropicCoeff K)`, exact evaluation of `QuadraticForm.arfInvariant`, binary symplectic-pair classification, and the universal double-elliptic collapse `(ellipticPlane K c).prod (ellipticPlane K c) ≃ (hyperbolicPlane K).prod (hyperbolicPlane K)`.

**Main declarations**

- `FiniteField.exists_sq_eq_of_charTwo`, `ExpChar.artinSchreierHom_charTwo_apply`, `ExpChar.natCard_quotient_artinSchreierHom_charTwo`, `ExpChar.eq_of_ne_zero_of_ne_zero_artinSchreier`, `Aschbacher.anisotropicCoeff_spec`, `Aschbacher.anisotropicCoeff_notMem_artinSchreier`, `Aschbacher.mk_anisotropicCoeff_ne_zero`, `Aschbacher.mk_eq_mk_anisotropicCoeff_of_notMem`.
- `QuadraticForm.hyperbolicPlane`, `QuadraticForm.hyperbolicPlane_def`, `QuadraticForm.hyperbolicPlane_apply`, `QuadraticForm.ellipticPlane`, `QuadraticForm.ellipticPlane_def`, `QuadraticForm.ellipticPlane_apply`, `QuadraticForm.polarBilin_hyperbolicPlane_apply`, `QuadraticForm.polarBilin_hyperbolicPlane_nondegenerate`, `QuadraticForm.polarBilin_ellipticPlane_eq_hyperbolicPlane`, `QuadraticForm.polarBilin_ellipticPlane_nondegenerate`, `QuadraticForm.anisotropic_ellipticPlane_anisotropicCoeff`, `QuadraticForm.hasSymplecticPolarBasis_hyperbolicPlane`, `QuadraticForm.hasSymplecticPolarBasis_ellipticPlane`, `QuadraticForm.arfInvariant_hyperbolicPlane`, `QuadraticForm.arfInvariant_ellipticPlane`, `QuadraticForm.arfInvariant_ellipticPlane_anisotropicCoeff_ne_zero`, `QuadraticForm.isometryEquiv_hyperbolicPlane_or_ellipticPlane_of_polar_eq_one`, `QuadraticForm.ellipticProdEquivHyperbolicProd`, `QuadraticForm.ellipticProdEquivHyperbolicProd_apply`, `QuadraticForm.ellipticProdEquivHyperbolicProd_symm_apply`, `QuadraticForm.equivalent_ellipticPlane_prod`.

**Literature-linked results**

- *theorem, close match* — Index-2 Artin–Schreier additive quotient over finite fields of characteristic 2, binary hyperbolic and anisotropic elliptic planes, Arf invariants, and double-elliptic collapse 𝔼_c ⊥ 𝔼_c ≃ ℍ ⊥ ℍ. (10 declarations; Arf 1941)

**Sources**: [Arf 1941](https://doi.org/10.1515/crll.1941.183.148), *Untersuchungen über quadratische Formen in Körpern der Charakteristik 2. (Teil I.)*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Orthogonal and Dickson-Kernel Transitivity Across Finite Fields

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.CharTwoTransitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/CharTwoTransitivity.lean) · 6 public theorems · 2 definitions · 731 lines

Building on the characteristic-$2$ Arf classification and Witt extension theory in `PaperLib.FieldTheory.QuadraticForm.FiniteWitt.CharTwoClassification` and the Dickson invariant in `PaperLib.LinearAlgebra.QuadraticForm.DicksonInvariant`, this module proves Witt transitivity for finite-dimensional polar-nondegenerate quadratic spaces over finite fields of every characteristic, together with separation, collapse, and sharpness witnesses over `ZMod 2`:

1. **Transitivity in characteristic $2$ and across finite fields**: two-reflection Dickson-kernel transitivity `QuadraticForm.exists_dicksonKer_apply_eq_of_map_eq_charTwo` for `4 ≤ Nat.card K`, full orthogonal transitivity `QuadraticForm.exists_isometryEquiv_apply_eq_of_map_eq_charTwo` for all finite fields of characteristic $2$ (including `ZMod 2`), and unified finite-field transitivity `QuadraticForm.exists_isometryEquiv_apply_eq_of_map_eq_of_finite`.
2. **Non-vacuity and sharpness witnesses over `ZMod 2`**: Arf separation of `hyperbolicPlane` and `ellipticPlane`, double-elliptic collapse, and failure of Witt extension when the subspace polar bilinear form is degenerate.

**Main declarations**

- `QuadraticForm.exists_dicksonKer_apply_eq_of_map_eq_charTwo`, `QuadraticForm.exists_isometryEquiv_apply_eq_of_map_eq_charTwo`, `QuadraticForm.exists_isometryEquiv_apply_eq_of_map_eq_of_finite`.
- `QuadraticForm.zmod2_hyperbolic_not_equivalent_elliptic`, `QuadraticForm.zmod2_elliptic_prod_equivalent_hyperbolic_prod`, `QuadraticForm.zmod2_degenerate_subspace_witt_extension_counterexample`.

**Literature-linked results**

- *theorem, close match* — Witt transitivity of orthogonal groups (and Dickson-kernel two-reflection transitivity for |K| ≥ 4) on nonzero vectors of equal quadratic value across finite fields of all characteristics, plus degenerate-subspace Witt extension counterexamples over 𝔽₂. (6 declarations; Grove 2002)

**Sources**: [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Finite-Field Quadratic Level-Set Counting and Bereczky's Irreducible Isometry Theorem

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.QuadraticCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/QuadraticCounting.lean) · 12 public theorems · 0 definitions · 1,227 lines

This module develops exact quadratic level-set and $1$-subspace counting and Bereczky's irreducible isometry theorem over arbitrary finite fields `K` (both characteristic `2` and odd characteristic), building on `PaperLib.FieldTheory.QuadraticForm.FiniteWitt.QuadraticSign`:

1. **Level-set and $1$-subspace counts**: exact formulas in all characteristics for `Nat.card {v : V // Q v = c}`, isotropic $1$-subspaces, nonsingular $1$-subspaces, and (in odd characteristic) square-value and nonsquare-value nonsingular $1$-subspaces, plus odd-dimensional isotropic vector counts.
2. **Bereczky's irreducible isometry theorem**: any quadratic space of dimension at least `2` with nondegenerate polar bilinear form admitting an irreducible isometry has even dimension and orthogonal sign `.minus`.

**Main declarations**

- `QuadraticForm.natCard_preimage_ellipticPlane_anisotropicCoeff_zero`, `QuadraticForm.natCard_preimage_ellipticPlane_anisotropicCoeff_ne_zero`, `QuadraticForm.natCard_preimage_prod_hyperbolicPlane`, `QuadraticForm.natCard_preimage_zero_even_int`, `QuadraticForm.natCard_preimage_ne_zero_even_int`, `QuadraticForm.natCard_isotropic_line_mul_int`, `QuadraticForm.natCard_isotropic_line_int`, `QuadraticForm.natCard_nonsingular_line_int`, `QuadraticForm.natCard_square_nonsingular_line`, `QuadraticForm.natCard_nonsquare_nonsingular_line`, `QuadraticForm.natCard_preimage_zero_odd`.
- `QuadraticForm.even_finrank_and_orthogonalSign_eq_minus_of_irreducible`.

**Literature-linked results**

- *theorem, close match* — Bereczky's irreducible isometry theorem: any finite-field quadratic space of dimension ≥ 2 with nondegenerate polar bilinear form admitting an irreducible isometry (Singer element) has even dimension and orthogonal sign minus. (1 declaration; Bereczky 2000)
- *theorem, close match* — Existence criterion for Singer cycles (irreducible linear isometries) in finite orthogonal groups forcing even dimension and non-split minus Witt type. (1 declaration; Huppert 1970)
- *theorem, close match* — Characteristic-free level-set, isotropic 1-subspace, and nonsingular 1-subspace cardinality formulas in finite orthogonal geometries. (7 declarations; Kleidman & Liebeck 1990)

**Sources**: [Bereczky 2000](https://doi.org/10.1006/jabr.2000.8458), *Maximal Overgroups of Singer Elements in Classical Groups*; [Huppert 1970](https://doi.org/10.1007/bf01109836), *Singer-Zyklen in klassischen Gruppen*; [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Finite-Field Orthogonal Sign Algebra, Nondegeneracy Bridge, and Witt Sign Classification

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.QuadraticSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/QuadraticSign.lean) · 54 public theorems · 7 definitions · 1,212 lines

This module develops the universal finite-field Witt sign algebra and orthogonal-sum sign law over arbitrary finite fields `K` (both characteristic `2` and odd characteristic):

1. **Orthogonal sign algebra (`Aschbacher.OrthogonalSign`)**: multiplication `mul`, sign reversal `flip`, and integer sign value `intVal : OrthogonalSign → ℤ` with `@[simp]` evaluation laws.
2. **Nondegeneracy bridge and universal sign classification (`QuadraticForm`)**: characteristic-free `QuadraticForm.orthogonalSign`, the even-dimensional nondegeneracy equivalence `Q.Nondegenerate ↔ Q.polarBilin.Nondegenerate`, universal finite-field sign classification of even-dimensional polar-nondegenerate quadratic forms, and matching with `Aschbacher.standardQuadraticForm`.
3. **Orthogonal-sum sign law (`[KL Prop 2.5.11(ii)]`)**: multiplicative behavior of `orthogonalSign` on orthogonal products and polar orthogonal decompositions when at least one summand is even-dimensional (or the ambient space is odd-dimensional), together with an explicit counterexample when two odd-dimensional subspaces sum to an even-dimensional space.

**Main declarations**

- `Aschbacher.OrthogonalSign.mul`, `Aschbacher.OrthogonalSign.flip`, `Aschbacher.OrthogonalSign.intVal`, `Aschbacher.OrthogonalSign.intVal_mul`.
- `QuadraticForm.orthogonalSign`, `QuadraticForm.polarBilin_nondegenerate_of_nondegenerate`, `QuadraticForm.nondegenerate_of_polarBilin_nondegenerate`, `QuadraticForm.nondegenerate_iff_polarBilin_nondegenerate_of_even_finrank`, `QuadraticForm.orthogonalSign_congr`, `QuadraticForm.orthogonalSign_hyperbolicPi`, `QuadraticForm.orthogonalSign_ellipticPlane_anisotropicCoeff`, `QuadraticForm.equivalent_iff_finrank_eq_and_orthogonalSign_eq_of_even_of_finite`, `QuadraticForm.polarBilin_standardQuadraticForm_nondegenerate_of_ne_zero`, `QuadraticForm.polarBilin_standardQuadraticForm_zero_nondegenerate`, `QuadraticForm.orthogonalSign_standardQuadraticForm_plus`, `QuadraticForm.orthogonalSign_standardQuadraticForm_zero`, `QuadraticForm.orthogonalSign_standardQuadraticForm_minus`, `QuadraticForm.exists_nondegenerate_orthogonalSign`.
- `QuadraticForm.orthogonalSign_prod_of_even_left`, `QuadraticForm.orthogonalSign_prod_of_even_right`, `QuadraticForm.orthogonalSign_prod`, `QuadraticForm.orthogonalSign_eq_mul_restrict_orthogonal`, `QuadraticForm.hyperbolicPlane_zmod3_orthogonalSign_ne_mul_restrict`.

**Literature-linked results**

- *theorem, exact match* — Universal finite-field orthogonal sign ε ∈ {0, +, -} across all characteristics, dimension–sign classification of even-dimensional polar-nondegenerate quadratic spaces, and multiplicative orthogonal-sum sign law ε(V₁ ⊥ V₂) = ε(V₁)ε(V₂). (9 declarations; Kleidman & Liebeck 1990)

**Sources**: [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; [Grove 2002](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*


### Complete Ring Structure and Isomorphism Classification of Finite-Field Witt Rings

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/Structure.lean) · 34 public theorems · 15 definitions · 781 lines

This module establishes the rank–discriminant classification of regular quadratic forms and the complete ring structure and isomorphism classification of `TauCeti.WittRing K` over finite fields $K$ of odd characteristic: vanishing of two-fold Pfister classes and `I(K)^2`, finiteness and exact cardinality `Nat.card (WittRing K) = 4`, the explicit group-algebra isomorphism $(\mathbb{Z}/2\mathbb{Z})[K^\times / (K^\times)^2] \simeq_{+\ast} W(K)$ and dual-number isomorphism $(\mathbb{Z}/2\mathbb{Z})[\varepsilon]/(\varepsilon^2) \simeq_{+\ast} W(K)$ when $-1 \in (K^\times)^2$, the explicit ring isomorphism $\mathbb{Z}/4\mathbb{Z} \simeq_{+\ast} W(K)$ when $-1 \notin (K^\times)^2$, and concrete separating witnesses over `ZMod 3` and `ZMod 5`.

**Main declarations**

- `TauCeti.natCard_squareClassGroup_of_finite`, `TauCeti.natCard_multiplicativeSquareClassGroup_of_finite`, `TauCeti.pfisterClass_two_eq_zero_of_finite`, `TauCeti.fundamentalIdeal_sq_eq_bot_of_finite`, `TauCeti.WittRing.eq_iff_dimMod2_eq_and_signedDiscr_eq_of_finite`, `TauCeti.RegularFormClass.eq_iff_rank_eq_and_discr_eq_of_finite`, `QuadraticForm.equivalent_iff_finrank_eq_and_discr_eq_of_finite`, `TauCeti.WittRing.instFiniteOfFinite`, `TauCeti.WittRing.natCard_of_finite`: order-$2$ square-class groups, vanishing of two-fold Pfister classes and `I(K)^2`, rank–discriminant classification of regular forms, finiteness, and exact cardinality `Nat.card (WittRing K) = 4`.
- `TauCeti.WittRing.two_eq_zero_of_isSquare_neg_one`, `TauCeti.WittRing.charP_two_of_isSquare_neg_one`, `TauCeti.WittRing.squareClassToWittHom`, `TauCeti.WittRing.groupAlgebraEquivOfIsSquareNegOne`, `TauCeti.WittRing.dualNumberEquivOfNotIsSquare`: characteristic-$2$ structure and explicit group-algebra and dual-number ring isomorphisms when `IsSquare (-1 : K)`.
- `TauCeti.WittRing.two_eq_oneFoldPfisterClass_neg_one`, `TauCeti.WittRing.two_ne_zero_of_not_isSquare_neg_one`, `TauCeti.WittRing.four_eq_zero_of_finite`, `TauCeti.WittRing.charP_four_of_not_isSquare_neg_one`, `TauCeti.WittRing.addOrderOf_one_of_not_isSquare_neg_one`, `TauCeti.WittRing.zmodFourEquivOfNotIsSquareNegOne`: additive order $4$ and the explicit ring isomorphism `ZMod 4 ≃+* WittRing K` when `¬ IsSquare (-1 : K)`.
- `TauCeti.WittRing.zmodThreeEquivZModFour`, `TauCeti.WittRing.zmodFiveEquivDualNumberZModTwo`, `TauCeti.WittRing.not_nonempty_ringEquiv_zmod_three_zmod_five`: concrete witnesses over `ZMod 3` and `ZMod 5` separating the two Witt-ring isomorphism classes.

**Literature-linked results**

- *theorem, exact match* — Complete ring structure and isomorphism classification of finite-field Witt rings W(𝔽_q) in odd characteristic: |W(𝔽_q)| = 4, I²(𝔽_q) = 0, rank–discriminant classification, W(𝔽_q) ≃ 𝔽₂[𝔽_qˣ/(𝔽_qˣ)²] ≃ 𝔽₂[ε]/(ε²) when -1 ∈ (𝔽_qˣ)², and W(𝔽_q) ≃ ℤ/4ℤ when -1 ∉ (𝔽_qˣ)². (10 declarations; Lam 2005)
- *theorem, close match* — Witt's classification of nondegenerate quadratic forms by rank and discriminant and order-4 Witt ring calculation over finite fields of odd characteristic. (2 declarations; Witt 1937)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.31), *Theorie der quadratischen Formen in beliebigen Körpern*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Kaplansky's General $u$-Invariant and Universal Binary Capacity over Finite Fields

`PaperLib.FieldTheory.QuadraticForm.FiniteWitt.UInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/FiniteWitt/UInvariant.lean) · 30 public theorems · 2 definitions · 537 lines

This module develops Kaplansky's general $u$-invariant `Field.uInvariant` for fields of arbitrary characteristic, evaluates `Field.uInvariant` over algebraically closed fields (`1`), formally real fields (`⊤`), and finite fields (`2` in all characteristics via Chevalley–Warning and irreducible quadratic norm forms), proves universal binary diagonal and regular quadratic-form representation over finite fields of odd characteristic, and evaluates the Pythagoras number (`Ring.pythagorasNumber`) and level (`Ring.stufe`) over finite fields and fields of characteristic $2$.

**Main declarations**

- `Field.uInvariant`, `Field.uInvariant_def`, `Field.exists_anisotropic_finrank_eq_iff`, `Field.one_le_uInvariant`, `Field.le_uInvariant_of_anisotropic`, `Field.not_anisotropic_of_uInvariant_lt_finrank`, `Field.uInvariant_le_iff`, `RingEquiv.uInvariant_eq`: Kaplansky's general $u$-invariant in `ℕ∞`, coordinate-free dimension characterization, isotropy bounds, and invariance under ring isomorphism.
- `Field.uInvariant_of_isAlgClosed`, `Field.uInvariant_of_isFormallyReal`: fundamental values `Field.uInvariant K = 1` for algebraically closed fields (in arbitrary characteristic) and `Field.uInvariant K = ⊤` for formally real fields.
- `QuadraticForm.exists_ne_zero_eq_zero_of_finite_of_finrank_ge_three`, `QuadraticForm.not_anisotropic_of_finite_of_finrank_ge_three`, `QuadraticForm.exists_anisotropic_fin_two_of_finite`, `Field.uInvariant_of_finite`: characteristic-free Chevalley–Warning isotropy in dimension at least $3$, existence of an anisotropic binary quadratic form, and `Field.uInvariant K = 2` over any finite field.
- `FiniteField.exists_mul_sq_add_mul_sq_eq`, `FiniteField.exists_sq_add_sq_eq`, `FiniteField.not_forall_isSquare`, `FiniteField.isSquare_neg_one_iff_natCard_mod_four_eq_one`, `FiniteField.not_isSquare_neg_one_iff_natCard_mod_four_eq_three`, `QuadraticForm.surjective_of_finite_of_finrank_eq_two`, `QuadraticForm.mem_unitValueSet_of_finite_of_finrank_eq_two`: universal binary capacity, sums of two squares, and the `-1` square modulo $4$ dichotomy over finite fields of odd characteristic.
- `Ring.pythagorasNumber_of_finite`, `Ring.stufe_of_finite_of_natCard_mod_four_eq_one`, `Ring.stufe_of_finite_of_not_isSquare_neg_one`, `Ring.stufe_of_finite_of_natCard_mod_four_eq_three`, `Ring.stufe_of_finite_eq_one_or_two`, `Ring.stufe_of_finite_eq_one_iff`, `Ring.stufe_of_finite_eq_two_iff`, `Ring.stufe_of_charTwo`, `Ring.pythagorasNumber_of_charTwo`: Pythagoras number `p(K) = 2` and level `s(K) ∈ {1, 2}` modulo $4$ over finite fields of odd characteristic (with `TauCeti.kaplanskyRadical_eq_top_of_finite` re-exported from `PaperLib.NumberTheory.HilbertSymbol.KaplanskyRadical`), plus `s(K) = 1` and `p(K) = 1` in characteristic $2$.
- `Field.uInvariant_zmod_two`: concrete characteristic-$2$ finite-field witness over `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Chevalley's theorem implying isotropy of every quadratic form of dimension ≥ 3 over a finite field of arbitrary characteristic. (2 declarations; Chevalley 1935)

**Sources**: [Kaplansky 1953](https://doi.org/10.2969/jmsj/00520200), *Quadratic forms*; [Chevalley 1935](https://doi.org/10.1007/bf02940714), *Démonstration d’une hypothèse de M. Artin*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Pfister Arithmetic, Quaternion Norm Forms, Higher Powers `I³(K)/I⁴(K)`, and Albert Forms

`PaperLib.FieldTheory.QuadraticForm.PfisterWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/PfisterWitt.lean) · 67 public theorems · 6 definitions · 904 lines

Over a field $K$ with $\mathrm{char}(K) \neq 2$ (`[Invertible (2 : K)]`), this module develops the elementary and higher-power Pfister arithmetic in the Witt ring `TauCeti.WittRing K`, links two-fold Pfister classes directly to quaternion symbols in `TauCeti.BrauerGroup K`, constructs the graded quotient `I(K)³ / I(K)⁴` (`TauCeti.FundamentalIdealCubeQuot K`) and six-dimensional Albert forms (`TauCeti.albertForm`), and provides nontrivial real and algebraically closed witnesses.

**Main declarations**

- `TauCeti.RegularFormClass.mkRankOne`: canonical rank-one regular-form class $\langle a \rangle$ with definitional and multiplicative API.
- `TauCeti.pfisterClass_two_eq_mul`, `TauCeti.pfisterClass_three_eq_mul`, `TauCeti.pfisterClass_four_eq_mul`, `TauCeti.pfisterClass_two_comm`, `TauCeti.pfisterClass_three_comm_left`, `TauCeti.pfisterClass_three_comm_right`, `TauCeti.pfisterClass_two_add_left`, `TauCeti.pfisterClass_two_add_right`, `TauCeti.two_nsmul_oneFoldPfisterClass`, `TauCeti.two_nsmul_pfisterClass_two`, `TauCeti.two_nsmul_pfisterClass_three`, `TauCeti.pfisterClass_two_self`, `TauCeti.pfisterClass_two_neg_self`, `TauCeti.pfisterClass_two_mul_left_self`, `TauCeti.pfisterClass_three_mul_second`, `TauCeti.pfisterClass_two_neg_add_neg_one`, `TauCeti.pfisterClass_two_mul_sq_right`, `TauCeti.pfisterClass_two_mul_sq_left`, `TauCeti.pfisterClass_three_add_two_neg_one`: Pfister arithmetic identities in `WittRing K`.
- `TauCeti.pfisterClass_two_eq_zero_iff_quaternionClass_eq_one`, `TauCeti.pfisterClass_two_eq_of_quaternionClass_eq`, `TauCeti.pfisterClass_two_eq_iff_quaternionClass_eq`, `TauCeti.pfisterClass_three_term_linked`, `TauCeti.pfisterClass_three_term_linked_sub_mem_fundamentalIdeal_pow_four`, `TauCeti.pfisterClass_four_term_chain_identity`, `TauCeti.pfisterClass_four_term_chain_eq_of_quaternionClass_eq_one`, `TauCeti.pfisterClass_three_sub_neg_one_mem_fundamentalIdeal_pow_four_of_quaternionClass_eq_one`: quaternion norm-form splitting, isomorphism invariance, and three- and four-term chain identities.
- `TauCeti.fundamentalI4InI3`, `TauCeti.FundamentalIdealCubeQuot`, `TauCeti.pfisterClassThreeModI4`, `TauCeti.two_nsmul_fundamentalIdealCubeQuot_eq_zero`, `TauCeti.pfisterClassThreeModI4_mul_third`, `TauCeti.pfisterClassThreeModI4_mul_second`, `TauCeti.pfisterClassThreeModI4_mul_first`, `TauCeti.pfisterClassThreeModI4_comm_left`, `TauCeti.pfisterClassThreeModI4_comm_right`, `TauCeti.pfisterClassThreeModI4_eq_zero_of_quaternionClass_eq_one`, `TauCeti.pfisterClassThreeModI4_eq_of_quaternionClass_eq`, `TauCeti.pfisterClassThreeModI4_eq_zero_of_isSquare_third`: the quotient $I^3(K) / I^4(K)$ and multilinearity/symbol invariance of three-fold Pfister classes modulo $I^4(K)$.
- `TauCeti.albertForm`, `TauCeti.wittClass_albertForm_eq_sub`, `TauCeti.albertForm_smul_wittClass_sub_eq`, `TauCeti.mem_similarityFactorGroup_albertForm_iff_pfisterClass_three_sub_eq_zero`, `TauCeti.pfisterClassThreeModI4_eq_of_mem_similarityFactorGroup_albertForm`: six-dimensional Albert forms and their similarity factors.
- `TauCeti.two_pow_dvd_orderingSignature_of_mem_fundamentalIdeal_pow`, `TauCeti.pfisterClass_three_neg_one_real_notMem_fundamentalIdeal_pow_four`, `TauCeti.pfisterClassThreeModI4_neg_one_real_ne_zero`, `TauCeti.nontrivial_fundamentalIdealCubeQuot_real`, `TauCeti.pfisterClass_two_eq_zero_of_isAlgClosed`, `TauCeti.subsingleton_fundamentalIdealCubeQuot_of_isAlgClosed`: real non-vanishing and algebraically closed vanishing witnesses.

**Literature-linked results**

- *theorem, close match* — Pfister-class identities in WittRing K, equivalence of two-fold Pfister class vanishing ⟨⟨a, b⟩⟩ = 0 with quaternion Brauer triviality [(a, b)] = 1, and 2^n divisibility of ordering signatures on I^n(K). (6 declarations; Pfister 1966)

**Sources**: [Pfister 1966](https://doi.org/10.1007/bf01389724), *Quadratische Formen in beliebigen Körpern*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Stufe (Level), Pythagoras Number, Pythagorean Fields, and Kaplansky's Radical

`PaperLib.FieldTheory.QuadraticForm.PythagorasLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/PythagorasLevel.lean) · 83 public theorems · 6 definitions · 1,068 lines

Quantitative invariants of sums of squares in commutative semirings, commutative rings, and fields, Pfister's multiplicative closure and power-of-two level theorem, characterizations of Pythagorean fields, and the quadratic-form theory of Kaplansky's radical.

**Main declarations**

- `Ring.sumSqBounded`, `Ring.iUnion_sumSqBounded_eq_sumSq`, `Ring.stufe`, `Ring.stufe_eq_top_iff`, `Ring.pythagorasNumber`, `IsPythagorean`, `TauCeti.kaplanskyRadical_eq_iInf_unitValueSubgroup`.
- `Ring.mul_mem_sumSqBounded_two_pow`, `Field.sumSqPowTwoSubgroup`, `Field.stufe_eq_top_or_exists_two_pow`, `Field.existsUnique_two_pow_eq_stufe`, `Ring.stufe_le_of_ringHom`, `TauCeti.WittRing.two_pow_succ_nsmul_eq_zero_of_stufe_eq`, `Field.sumSqBounded_succ_eq_univ_of_stufe_eq_nat`, `Field.stufe_le_pythagorasNumber_and_le_succ`.
- `Field.isPythagorean_tfae`, `Field.isPythagorean_iff_forall_isSquare_of_not_isFormallyReal`, `TauCeti.RegularFormClass.mk_rankOne_eq_one_of_isSquare`, `TauCeti.RegularFormClass.mk_rankOne_add_mk_rankOne_eq_two`, `TauCeti.WittRing.wittClass_rankOne_sq`, `TauCeti.WittRing.equivZModTwoOfPythagorean`, `TauCeti.mem_kaplanskyRadical_iff_forall_pfisterClass_eq_zero`, `TauCeti.neg_one_mem_kaplanskyRadical_iff_sumSqBounded`.
- `Ring.stufe_complex`, `Ring.pythagorasNumber_real`, `Ring.pythagorasNumber_rat`, `Ring.stufe_zmod_three`, `Ring.stufe_zmod_five`, `Ring.pythagorasNumber_zmod_five`.

**Literature-linked results**

- *theorem, exact match* — Multiplicative closure of sums of 2^k squares over a field and Pfister's theorem that the level (Stufe) s(K) of any non-formally-real field is a power of 2, with s(K) ≤ p(K) ≤ s(K) + 1. (10 declarations; Pfister 1965)

**Sources**: [Pfister 1965](https://doi.org/10.1112/jlms/s1-40.1.159), *Zur Darstellung von -1 als Summe von Quadraten in einem Körper*; [Kaplansky 1953](https://doi.org/10.2969/jmsj/00520200), *Quadratic forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Rational-Extension Anisotropy, Multiplier Forms, and Clifford Invariants

`PaperLib.FieldTheory.QuadraticForm.RationalAnisotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/RationalAnisotropic.lean) · 28 public theorems · 5 definitions · 1,289 lines

Over any field $K$ (including characteristic $2$), Lam's exercise on polynomial/rational function extensions (Lam IX, Exercise 1) asserts that if $Q_1$ and $Q_2$ are anisotropic quadratic forms over $K$, then the orthogonal sum $Q_{1, K(X)} \perp X \cdot Q_{2, K(X)}$ remains anisotropic over $K(X)$, proved via degree parity of $Q(p)$ in $K[X] \otimes_K V$. Iterating $K \mapsto K(X)$ yields (under standard Lean axioms) anisotropic multipliers of every rank $n \neq 2$ with trivial discriminant (with a sharp counterexample at $n = 2$ whenever $-1$ is a square, e.g. over any extension of $\mathbb{C}$), together with Clifford-invariant formulas on even-rank forms and explicit $10$-dimensional anisotropic forms realizing prescribed quaternion classes and signed discriminants.

**Main declarations**

- `PaperLib.QuadraticForm.anisotropic_charFreeBaseChange_prod_X_smul`, `PaperLib.QuadraticForm.anisotropic_charFreeBaseChange_ratFunc_iff`, `PaperLib.QuadraticForm.anisotropic_baseChange_prod_X_smul`, `PaperLib.QuadraticForm.anisotropic_baseChange_ratFunc_iff`, `PaperLib.RegularFormClass.anisotropic_baseChange_add_mkRankOne_X_mul`, `PaperLib.RegularFormClass.anisotropic_baseChange_ratFunc_iff`: **Lam IX Exercise 1** over `RatFunc K` in characteristic-free form and for `RegularFormClass`.
- `PaperLib.RegularFormClass.exists_anisotropic_multiplier`, `PaperLib.RegularFormClass.not_anisotropic_of_rank_eq_two_of_discr_eq_zero_of_isSquare_neg_one`, `PaperLib.RegularFormClass.not_anisotropic_rank_two_discr_zero_algebra_complex`: iterated rational-extension anisotropic multipliers of every rank $n \neq 2$ with trivial discriminant, and the sharp $n = 2$ counterexample over $\mathbb{C}$.
- `PaperLib.RegularFormClass.cliffordInvariant_mkRankOne_mul_of_even`, `PaperLib.RegularFormClass.cliffordInvariant_add_of_even`, `PaperLib.RegularFormClass.cliffordInvariant_mk_pfisterTwo`: Clifford-invariant scaling and orthogonal-sum formulas in even rank and on two-fold Pfister presentations.
- `PaperLib.RatFunc.isSquare_C_iff`, `PaperLib.RatFunc.isSquare_algebraMap_iff`, `PaperLib.RatFunc.not_isSquare_of_not_isSquare`, `PaperLib.RegularFormClass.exists_anisotropic_rank_ten_cliffordInvariant_quaternion`, `PaperLib.RegularFormClass.exists_anisotropic_rank_ten_cliffordInvariant_signedDiscr`: persistence of non-squares in `RatFunc K` and $10$-dimensional anisotropic forms over rational extensions realizing prescribed quaternion Brauer classes and signed discriminants.

**Literature-linked results**

- *theorem, exact match* — Anisotropy of Q₁_{K(X)} ⊥ X·Q₂_{K(X)} over RatFunc K for anisotropic forms Q₁, Q₂ over K, iterated rational-extension anisotropic multipliers of every rank n ≠ 2 with trivial discriminant, even-rank Clifford-invariant formulas, and 10-dimensional anisotropic forms realizing nontrivial quaternion or signed-discriminant invariants. (17 declarations; Lam 2005)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Springer's Odd-Degree Extension Theorem

`PaperLib.FieldTheory.QuadraticForm.Springer.OddDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/Springer/OddDegree.lean) · 16 public theorems · 1 definitions · 652 lines

Over an arbitrary field `K` (including characteristic `2`), Roby's characteristic-free base change `QuadraticForm.charFreeBaseChange A Q` extends any quadratic form `Q : QuadraticForm K V` along any commutative `K`-algebra `A`, coinciding with `Q.baseChange A` when `[Invertible (2 : K)]`. Over a finite field extension `L / K` of odd degree, Springer's theorem asserts that `Q` remains anisotropic over `L` whenever `Q` is anisotropic over `K`, without separability, finite-dimensionality, or nondegeneracy assumptions. When `[Invertible (2 : K)]`, this yields conservation of the Witt index and anisotropic part, injectivity of `WittRing.baseChange`, and odd-degree descent of represented units.

**Main declarations**

- `QuadraticForm.charFreeBaseChange_polynomial_sum_ne_zero`, `QuadraticForm.natDegree_charFreeBaseChange_polynomial_sum`, `QuadraticForm.leadingCoeff_charFreeBaseChange_polynomial_sum`, `QuadraticForm.anisotropic_charFreeBaseChange_polynomial_iff`: polynomial degree exactness and anisotropy persistence for `Q.charFreeBaseChange K[X]` in arbitrary characteristic.
- `QuadraticForm.not_dvd_charFreeBaseChange_polynomial_of_odd_natDegree`, `QuadraticForm.not_exists_dvd_charFreeBaseChange_polynomial_of_odd_natDegree`: irreducible odd-degree polynomial descent for `Q.charFreeBaseChange K[X]`.
- `QuadraticForm.anisotropic_charFreeBaseChange_iff_of_odd_finrank`, `QuadraticForm.anisotropic_baseChange_iff_of_odd_finrank`, `TauCeti.RegularFormClass.anisotropic_baseChange_iff_of_odd_finrank`: **Springer's odd-degree extension theorem** in arbitrary characteristic and its `[Invertible (2 : K)]` specializations.
- `TauCeti.RegularFormClass.wittIndex_baseChange_of_odd_finrank`, `TauCeti.RegularFormClass.anisotropicPart_baseChange_of_odd_finrank`, `QuadraticForm.wittIndex_baseChange_of_odd_finrank`, `QuadraticForm.anisotropicPart_formClass_baseChange_of_odd_finrank`: Witt-index conservation and commutation of `anisotropicPart` with odd-degree scalar extension.
- `TauCeti.WittRing.baseChange_injective_of_odd_finrank`, `TauCeti.WittRing.ker_baseChange_of_odd_finrank`, `QuadraticForm.represents_baseChange_iff_of_odd_finrank`: injectivity of `W(K) → W(L)` and odd-degree descent of represented units.

**Literature-linked results**

- *theorem, exact match* — Springer's odd-degree extension theorem in arbitrary characteristic (without separability, finite-dimensionality, or nondegeneracy assumptions) via polynomial degree parity and irreducible odd-degree polynomial descent, together with Witt-index conservation, Witt-ring injectivity, and represented-unit descent. (9 declarations; Elman, Karpenko & Merkurjev 2008)

**Sources**: [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Quadratic-Extension Plane Splitting, Witt Exactness, and Separating Witnesses

`PaperLib.FieldTheory.QuadraticForm.Springer.QuadraticExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/Springer/QuadraticExact.lean) · 21 public theorems · 1 definitions · 569 lines

Over a quadratic extension `L = K(√d)` (`[Invertible (2 : K)]`), anisotropic regular quadratic forms becoming isotropic split off a scaled one-fold Pfister plane `c ⟨⟨d⟩⟩`, and any nonzero functional `s : L →ₗ[K] K` vanishing on `1` transfers `⟨1⟩_L` to the hyperbolic plane and yields the exact Witt sequence `⟨⟨d⟩⟩ W(K) → W(K) → W(L) → W(K)`. Separating witnesses over `ℚ(∛2)` and `ℚ(i)` contrast odd-degree anisotropy persistence with quadratic splitting for `⟨1, 1⟩`.

**Main declarations**

- `TauCeti.quadImagFunctional`, `TauCeti.quadImagFunctional_def`, `TauCeti.quadImagFunctional_one`, `TauCeti.quadImagFunctional_gen`, `TauCeti.quadImagFunctional_ne_zero`, `TauCeti.ker_eq_range_algebraMap_of_finrank_eq_two`: explicit imaginary-coordinate functional `u + v x ↦ v` and kernel of trace-zero functionals.
- `TauCeti.RegularFormClass.not_anisotropic_baseChange_quadratic_iff`, `QuadraticForm.not_anisotropic_baseChange_quadratic_iff`: Pfister plane splitting criterion.
- `TauCeti.scharlauTransfer_sq_nondegenerate_of_ne_zero`, `TauCeti.scharlauTransfer_sq_equivalent_hyperbolicPlane`, `TauCeti.RegularFormClass.rank_scharlauTransfer_of_finrank_eq_two`, `TauCeti.RegularFormClass.scharlauTransfer_one_eq_hyperbolicClass`, `TauCeti.WittRing.scharlauTransfer_one_eq_zero`: regularity and hyperbolicity of `s_*(⟨1⟩_L)`.
- `TauCeti.WittRing.ker_baseChange_of_quadratic`, `TauCeti.WittRing.baseChange_eq_zero_iff_of_quadratic`, `TauCeti.WittRing.ker_scharlauTransfer_eq_range_baseChange`, `TauCeti.WittRing.scharlauTransfer_eq_zero_iff_mem_range_baseChange`, `TauCeti.WittRing.exact_baseChange_scharlauTransfer`: **Exact Witt sequence of a quadratic field extension**.
- `QuadraticForm.finrank_rat_adjoinRoot_X_pow_three_sub_two`, `QuadraticForm.finrank_rat_adjoinRoot_X_sq_add_one`, `QuadraticForm.anisotropic_sum_two_sq_rat_adjoin_cbrt_two`, `QuadraticForm.equivalent_sum_two_sq_rat_adjoin_sqrt_neg_one_hyperbolicPlane`: separating witnesses for `⟨1, 1⟩` over `ℚ(∛2)` (odd degree `3`) versus `ℚ(i)` (even degree `2`).

**Literature-linked results**

- *theorem, exact match* — Pfister plane splitting c⟨⟨d⟩⟩ for anisotropic forms becoming isotropic over K(√d), trace-zero Scharlau transfer s_*(⟨1⟩_L) ≃ ℍ, and the exact Witt sequence ⟨⟨d⟩⟩W(K) → W(K) → W(L) → W(K). (8 declarations; Scharlau 1985)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Ordering Signatures and the Lorenz–Leicht–Harrison Prime Ideal Classification

`PaperLib.FieldTheory.QuadraticForm.WittPrime.Harrison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/WittPrime/Harrison.lean) · 40 public theorems · 7 definitions · 693 lines

Over a field $K$ with $\mathrm{char}(K) \neq 2$ (`[Invertible (2 : K)]`), every prime cone $\alpha \in \mathrm{Sper}(K)$ (`RealSpectrum K`) induces a compatible strict linear order `RealSpectrum.linearOrder` on $K$ (from `PaperLib.FieldTheory.RealClosure.OrderConvexValuation.Basic`) whose Sylvester integer signature defines a surjective ring homomorphism `TauCeti.WittRing.orderingSignature α : WittRing K →+* ℤ`. Assembling all orderings produces the total signature map `TauCeti.WittRing.totalSignature K : WittRing K →+* (RealSpectrum K → ℤ)`.

**Main declarations**

- `TauCeti.WittRing.orderingSignature`, `TauCeti.WittRing.orderingPrimeIdeal`, `TauCeti.WittRing.orderingModPrimeIdeal`, `TauCeti.WittRing.totalSignature`: ordering signatures $\sigma_\alpha : W(K) \to \mathbb{Z}$, ideals $\mathfrak{p}_\alpha$ and $\mathfrak{p}_{\alpha, p}$, base change, and total signature $\sigma_{\mathrm{tot}}$.
- `TauCeti.WittRing.quotient_mk_wittClass_rankOne_eq_one_or_neg_one`, `TauCeti.WittRing.intCast_surjective_quotient_prime`: rank-one involutivity (using `TauCeti.WittRing.wittClass_rankOne_sq` from `PythagorasLevel`) and surjectivity of $\mathbb{Z} \to W(K)/\mathfrak{p}$.
- `TauCeti.WittRing.isMaximal_fundamentalIdeal`, `TauCeti.WittRing.quotientFundamentalIdealEquiv`, `TauCeti.WittRing.two_mem_prime_iff`, `TauCeti.WittRing.orderingModPrimeIdeal_two`: maximality of $I(K)$, isomorphism $W(K)/I(K) \simeq \mathbb{Z}/2\mathbb{Z}$, and uniqueness of $I(K)$ among prime ideals containing $2$.
- `TauCeti.WittRing.orderingOfPrimeIdeal`, `TauCeti.WittRing.orderingPrimeIdeal_orderingOfPrimeIdeal_le`, `TauCeti.WittRing.prime_dichotomy_of_two_notMem`, `TauCeti.WittRing.realSpectrumEquivCharZeroPrime`, `TauCeti.WittRing.mem_minimalPrimes_iff`: Harrison prime ideal classification and bijection with `RealSpectrum K`.

**Literature-linked results**

- *theorem, exact match* — Lorenz–Leicht–Harrison classification of all prime ideals of WittRing K: uniqueness of I(K) containing 2, surjectivity of ℤ → W(K)/𝔭, bijection between RealSpectrum K and characteristic-zero prime ideals 𝔭_α = ker(σ_α), maximal ideals 𝔭_{α,p}, and identification with minimal primes when K is formally real. (10 declarations; Lorenz & Leicht 1970)

**Sources**: [Lorenz & Leicht 1970](https://doi.org/10.1007/bf01402972), *Die Primideale des Wittschen Ringes*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Pfister's Local–Global Principle, Diller–Dress Theorem, and Odd-Degree Level Conservation

`PaperLib.FieldTheory.QuadraticForm.WittPrime.LocalGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/QuadraticForm/WittPrime/LocalGlobal.lean) · 16 public theorems · 0 definitions · 629 lines

Building on the ordering signatures and Harrison prime ideal classification in `PaperLib.FieldTheory.QuadraticForm.WittPrime.Harrison`, this module proves Pfister's local–global principle characterizing additive torsion in `WittRing K` as purely $2$-primary and equal to `RingHom.ker (totalSignature K)`, exact formulas for `nilradical (WittRing K)` and the unit group `(WittRing K)ˣ`, the Diller–Dress theorem characterizing formally real Pythagorean fields by torsion-freeness of `WittRing K`, odd-degree conservation of `Ring.stufe` and `IsFormallyReal` in arbitrary characteristic, and concrete separating witnesses on `ℚ` and `ℝ`.

**Main declarations**

- `TauCeti.WittRing.exists_two_pow_nsmul_eq_zero_of_mem_ker_totalSignature`, `TauCeti.WittRing.tfae_mem_ker_totalSignature`, `TauCeti.WittRing.mem_ker_totalSignature_iff_exists_nsmul_eq_zero`, `TauCeti.WittRing.mem_ker_totalSignature_iff_exists_two_pow_nsmul_eq_zero`, `TauCeti.WittRing.exists_nsmul_eq_zero_iff_exists_two_pow_nsmul_eq_zero`: Pfister's local–global principle characterizing `RingHom.ker (totalSignature K)` as $2$-primary torsion.
- `TauCeti.WittRing.ker_totalSignature_le_fundamentalIdeal`, `TauCeti.WittRing.nilradical_eq_ker_totalSignature`, `TauCeti.WittRing.nilradical_eq_fundamentalIdeal_of_not_isFormallyReal`, `TauCeti.WittRing.isUnit_iff_dimMod2_eq_one_and_orderingSignature`: nilradical and unit-group classifications of `WittRing K`.
- `Field.isPythagorean_iff_injective_totalSignature`, `Field.isPythagorean_iff_torsion_free_wittRing`, `Field.stufe_eq_of_odd_finrank`, `Field.isFormallyReal_iff_of_odd_finrank`: the Diller–Dress theorem and odd-degree level conservation.
- `TauCeti.WittRing.exists_ne_zero_mem_ker_totalSignature_rat`, `TauCeti.WittRing.not_injective_totalSignature_rat`, `TauCeti.WittRing.injective_totalSignature_real`: concrete separating witnesses on `ℚ` and `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Pfister's local–global principle identifying ker(totalSignature K) with the 2-primary torsion ideal of WittRing K, together with nilradical and unit-group characterizations. (7 declarations; Pfister 1966)
- *theorem, close match* — Diller–Dress theorem characterizing formally real Pythagorean fields by torsion-freeness of WittRing K and injectivity of totalSignature K. (2 declarations; Diller & Dress 1965)
- *theorem, close match* — Conservation of level Ring.stufe and formal reality IsFormallyReal across finite field extensions of odd degree in arbitrary characteristic. (2 declarations; Lam 2005)

**Sources**: [Pfister 1966](https://doi.org/10.1007/bf01389724), *Quadratische Formen in beliebigen Körpern*; [Diller & Dress 1965](https://doi.org/10.1007/bf01220014), *Zur Galoistheorie pythagoreischer Körper*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


