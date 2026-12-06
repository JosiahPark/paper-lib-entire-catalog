# Polynomial

Area `PaperLib.RingTheory.Polynomial` of DeepMind's PaperLib: 31 modules, 1,091 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Armendariz` | 23 | Armendariz Semirings and Rings, Polynomial Annihilators, and Zero Divisors |
| `AugmentationKoszul` | 8 | Koszul Resolution and `Ext`-Concentration of the Polynomial Augmentation Ideal |
| `BinaryDiscriminant` | 86 | Homogeneous Binary-Form Discriminants and Symmetric Matrix Pencils |
| `FixedDivisor` | 39 | Fixed Divisors, Membership Criterion, and Bounded Factorization in Integer-Valued Polynomials |
| `Gaussian` | 45 | Gaussian Polynomials and Gaussian Rings |
| `GaussianContent` | 15 | Invertibility and Local Principality of Gaussian Polynomial Content Ideals |
| `GaussianFiberCone` | 5 | Graded Fiber-Cone Algebra and Rank-One Theorem for Gaussian Polynomials |
| `GaussianSubspace` | 8 | Subspace Rank-One Theorems for Gaussian Polynomials |
| `GeneralizedEisenstein` | 6 | Generalized Eisenstein Criterion via Resultants |
| `Ideal` | 83 | Extended Ideals, Snapper's Radical Theorem, and Prime Fibers in Polynomial Rings |
| `IntValued` | 73 | Integer-Valued Polynomials and Pólya's Binomial Basis Theorem |
| `IntValuedDimension` | 40 | Krull Dimension of Integer-Valued Polynomial Rings and Cahen's Universal Bounds |
| `JacobiResidue` | 6 | Euler–Jacobi Polynomial Residue Vanishing Theorem |
| `LacunaryRoots` | 10 | Distinct Roots of Lacunary Polynomials with Vanishing Low Coefficients |
| `LagrangeInterpolation/Basic` | 80 | General Lagrange Interpolation over Commutative Unital Rings |
| `LagrangeInterpolation/Witnesses` | 16 | Concrete Witnesses for Ring-Theoretic Lagrange Interpolation |
| `McCoy` | 79 | McCoy Rings, Central Armendariz Rings, and Central Peirce Decompositions |
| `ModularResultant` | 17 | Common-Root, Complex Poisson, and Modular Reduction Theory of Resultants |
| `MultiplicityInterpolation` | 14 | Polynomial Multiplicity Interpolation and Matrix Row-Blend Determinant Identities |
| `PolynomialLaw/Bilinear` | 65 | Bilinear Composition, Bihomogeneous Laws, and Polarization of Quadratic Laws |
| `QDiscriminant` | 39 | Polynomial $q$-Discriminants, Root-Product Formulas, and Trinomials |
| `Quintessential` | 15 | Quintessential Factorizations in Integer-Valued Polynomials |
| `ReciprocalVieta` | 27 | Reciprocal Polynomials, Vieta Divisibility, and Homogeneous Symmetric Polynomials |
| `ReducedFraction` | 37 | Image-Primitivity, Reduced Fractions, and Squarefree Denominators |
| `Sections` | 26 | Modulo-$h$ Polynomial Sections and Expansion Divisibility |
| `SquarefreeBound` | 10 | Squarefree Denominator Criterion for Absolute Irreducibility in `Int(D)` |
| `Subresultant` | 60 | Descending Subresultant Matrices and Polynomial Remainder Sequences |
| `SubsetValued` | 22 | Subset-Valued Polynomials and Integral Extensions |
| `TruncatedPolynomial/Basic` | 99 | Truncated Polynomial Algebras, Coordinate Vectors, Shifts, and Unit Inversion |
| `TruncatedPolynomial/PowerSeries` | 32 | Power-Series Truncation and Hahn Series Embeddings |
| `WeightedResultant` | 6 | Weighted and Graded Degree Bounds for Sylvester Resultants |

### Armendariz Semirings and Rings, Polynomial Annihilators, and Zero Divisors

`PaperLib.RingTheory.Polynomial.Armendariz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/Armendariz.lean) · 23 public theorems · 2 definitions · 690 lines

For an associative unital semiring `R`, we say that `R` is *Armendariz* (`Ring.IsArmendariz R`) if for all polynomials `f, g : R[X]`, the product relation `f * g = 0` forces pairwise annihilation `f.coeff i * g.coeff j = 0` for all `i j : ℕ`. Following Armendariz (1974), Rege and Chabert (1997), Anderson and Camillo (1998), and Kim and Lee (2000), this module develops the foundational permanence theory, reduced-ring and central-idempotent structure, polynomial annihilator and content ideal characterizations, and dual-number and matrix separation witnesses:

1. **Definition and zero-divisor instances (`Ring.IsArmendariz`)**: coefficientwise product characterization `f * g = 0 ↔ ∀ i j : ℕ, f.coeff i * g.coeff j = 0`, together with instances for semirings without nonzero zero divisors (`NoZeroDivisors`) and subsingleton semirings.
2. **Structural permanence**: pullback along injective ring homomorphisms (`Ring.IsArmendariz.of_injective`), invariance under semiring isomorphisms (`RingEquiv.isArmendariz_iff`), inheritance by subsemirings and subrings, closure and equivalence under binary and indexed direct products (`Prod.isArmendariz_iff`, `Pi.isArmendariz_iff`), and opposite-semiring duality (`MulOpposite.isArmendariz_iff`).
3. **Anderson--Camillo polynomial permanence**: `R[X]` is Armendariz if and only if `R` is Armendariz (`Polynomial.isArmendariz_iff`), proved over arbitrary unital semirings via Kronecker substitution `Y ↦ X ^ d`.
4. **Armendariz's theorem for reduced rings and centrality of idempotents**: every reduced semiring is reversible, semicommutative, and Armendariz (`Ring.instIsArmendarizOfIsReduced`); conversely, every idempotent in an Armendariz ring commutes with all elements and lies in the center (`IsIdempotentElem.commute_of_isArmendariz`, `IsIdempotentElem.mem_center_of_isArmendariz`), so every Armendariz ring is abelian.
5. **Kim--Lee polynomial annihilator correspondence**: `List.TFAE` equivalence (`Ring.isArmendariz_annihilator_tfae`) over `[Semiring R]` between `Ring.IsArmendariz R`, coefficientwise decomposition of right polynomial annihilators `Ring.rightAnnihilator {f}`, and coefficientwise decomposition of left polynomial annihilators `Ring.leftAnnihilator {g}`, extended over `[CommSemiring R]` (`Ring.isArmendariz_comm_tfae`) by the content-ideal product criterion `f * g = 0 ↔ f.contentIdeal * g.contentIdeal = ⊥`.
6. **Rege--Chabert dual-number dichotomy and non-Armendariz witnesses**: `DualNumber D` is Armendariz over every commutative integral domain `D` (`DualNumber.instIsArmendariz`), making `DualNumber ℤ` a nontrivial commutative Armendariz ring that is not reduced (`DualNumber.isArmendariz_and_not_isReduced_int`), whereas `DualNumber (ZMod 4)` fails to be Armendariz (`DualNumber.not_isArmendariz_zmod_four`) and `Matrix (Fin 2) (Fin 2) R` is never Armendariz over a nontrivial ring `R` (`Matrix.not_isArmendariz_fin_two`).

**Main declarations**

- `Ring.IsArmendariz`, `Ring.isArmendariz_iff`, `Polynomial.mul_eq_zero_of_coeff_mul_eq_zero`, `Polynomial.mul_eq_zero_iff_coeff_mul_eq_zero`, `Ring.instIsArmendarizOfNoZeroDivisors`, `Ring.instIsArmendarizOfSubsingleton`.
- `Ring.IsArmendariz.of_injective`, `RingEquiv.isArmendariz_iff`, `Subsemiring.instIsArmendariz`, `Subring.instIsArmendariz`, `Ring.instIsArmendarizProd`, `Prod.isArmendariz_iff`, `Ring.instIsArmendarizPi`, `Pi.isArmendariz_iff`, `Ring.instIsArmendarizMulOpposite`, `MulOpposite.isArmendariz_iff`.
- `Ring.instIsArmendarizPolynomial`, `Polynomial.isArmendariz_iff`.
- `Ring.isArmendariz_of_isReduced`, `Ring.instIsArmendarizOfIsReduced`, `IsIdempotentElem.commute_of_isArmendariz`, `IsIdempotentElem.mem_center_of_isArmendariz`, `IsIdempotentElem.mem_subsemiringCenter_of_isArmendariz`.
- `Ring.isArmendariz_annihilator_tfae`, `Polynomial.contentIdeal_mul_eq_bot_iff`, `Ring.isArmendariz_comm_tfae`.
- `DualNumber.instIsArmendariz`, `DualNumber.isArmendariz_and_not_isReduced_int`, `DualNumber.exists_mul_eq_zero_and_coeff_mul_ne_zero_zmod_four`, `DualNumber.not_isArmendariz_zmod_four`, `Matrix.not_isArmendariz_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Reduced rings are Armendariz, R[X] is Armendariz iff R is, idempotents are central, and separating witnesses ℤ[ε] vs. M₂(R). (7 declarations; Armendariz 1974; Rege & Chhawchharia 1997)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Rege & Chhawchharia 1997](https://doi.org/10.3792/pjaa.73.14), *Armendariz rings*; [Armendariz 1974](https://doi.org/10.1017/s1446788700029190), *A note on extensions of Baer and P.P.-rings*


### Koszul Resolution and `Ext`-Concentration of the Polynomial Augmentation Ideal

`PaperLib.RingTheory.Polynomial.AugmentationKoszul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/AugmentationKoszul.lean) · 8 public theorems · 5 definitions · 221 lines

For an arbitrary commutative ring `k`, left multiplication by the indeterminate `X` on the univariate polynomial ring `k[X]` is an injective `k[X]`-linear endomorphism without any integral-domain or nontriviality assumption on `k`. Consequently, `X` is a regular element of `k[X]` and the length-`1` sequence `(X)` is weakly `k[X]`-regular.

**Main definitions**

- `PaperLib.RingTheory.Polynomial.mulXLinearMap`: left multiplication by `X` as a `k[X]`-linear endomorphism of `k[X]`.
- `PaperLib.RingTheory.Polynomial.quotientSpanXAlgEquiv`: the canonical `k`-algebra equivalence `(k[X] ⧸ (X)) ≃ₐ[k] k` induced by evaluation at `0`.
- `PaperLib.RingTheory.Polynomial.extQuotientSpanXSelfOneIso`: the canonical `ModuleCat (Polynomial k)` isomorphism `Ext^1_{k[X]}(k[X] ⧸ (X), k[X]) ≅ k[X] ⧸ (X)`.
- `PaperLib.RingTheory.Polynomial.extQuotientSpanXSelfOneLinearEquiv`: the `k`-linear equivalence `Ext^1_{k[X]}(k[X] ⧸ (X), k[X]) ≃ₗ[k] k`.

**Main results**

- `PaperLib.RingTheory.Polynomial.ker_mulXLinearMap`, `PaperLib.RingTheory.Polynomial.isSMulRegular_X`, and `PaperLib.RingTheory.Polynomial.isWeaklyRegular_singleton_X`: injectivity of multiplication by `X` and weak regularity of `(X)` in `k[X]` over an arbitrary commutative ring `k`.
- `PaperLib.RingTheory.Polynomial.ext_quotientSpanX_self_isZero_of_ne_one`: vanishing of `Ext^j_{k[X]}(k[X] ⧸ (X), k[X])` for all `j ≠ 1`.
- `PaperLib.RingTheory.Polynomial.ext_concentration_degree_unique`: uniqueness of the concentration degree for a graded family of `k`-modules over a nontrivial commutative ring `k`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dwyer, Greenlees & Iyengar 2006](https://doi.org/10.1016/j.aim.2005.11.004), *Duality in algebra and topology*


### Homogeneous Binary-Form Discriminants and Symmetric Matrix Pencils

`PaperLib.RingTheory.Polynomial.BinaryDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/BinaryDiscriminant.lean) · 86 public theorems · 11 definitions · 1,478 lines

This module develops the homogeneous Sylvester discriminant of binary forms of fixed degree `d` over a commutative ring `R`, its $(\mathrm{GL}_1 \times \mathrm{GL}_2)$-semi-invariance and multiple-root characterization, and its application to symmetric matrix pencils `(K, L)`:

1. **Binary forms, partial derivatives, Euler identity, and substitution**: representing $F(u, v) = \sum_{k=0}^d f_k u^{d-k} v^k$ by `f : Fin (d + 1) → R` (matching `AlgebraicGeometry.evalBinaryForm d f u v`), we define `Polynomial.binaryFormToPoly`, partial derivatives `Polynomial.binaryFormDerivX` ($\partial_u F$) and `Polynomial.binaryFormDerivY` ($\partial_v F$), linear substitution `Polynomial.binaryFormSubst`, linear-form products `Polynomial.prodLinearForm`, and prove Euler's identity `Polynomial.evalBinaryForm_euler`.
2. **Homogeneous binary-form discriminant (`Polynomial.binaryFormDiscr`)**: defined via `AlgebraicGeometry.sylvesterMat` of the partial derivatives, bridged to `Polynomial.resultant` and `Polynomial.discr` (`Polynomial.binaryFormDiscr_eq_discr`), characterized over algebraically closed fields (`Polynomial.binaryFormDiscr_eq_zero_iff_common_zero_deriv`, `Polynomial.binaryFormDiscr_eq_zero_iff_singular`), evaluated on linear-form products (`Polynomial.binaryFormDiscr_prodLinearForm`), shown $(\mathrm{GL}_1 \times \mathrm{GL}_2)$-semi-invariant of exact weights `(2 * (d - 1), d * (d - 1))` (`Polynomial.binaryFormDiscr_smul`, `Polynomial.binaryFormDiscr_subst`), and evaluated on $u^d + v^d$ (`Polynomial.binaryFormDiscr_sumPowBinaryForm`) for weight uniqueness over `ℚ`.
3. **Symmetric matrix pencils, Jacobi's identity, and discriminant tangency**: for `K, L` of size `e × e`, we define `Polynomial.pencilDetPoly` ($\det(X K + L)$), `Polynomial.pencilDetBinaryForm`, and `Polynomial.pencilDiscr`, prove Jacobi's derivative identity `Polynomial.eval_derivative_pencilDetPoly`, exact $(\mathrm{GL}_e \times \mathrm{GL}_2)$-semi-invariance (`Polynomial.pencilDiscr_congruence`, `Polynomial.pencilDiscr_linearComb`), a nondegenerate diagonal witness and universal Sylvester diagonal monomial coefficient $e^{e - 2} e!$ (`Polynomial.coeff_sylvester_diag_monomial_pencilDiscr`) with weight uniqueness over `ℚ`, the corank-1 symmetric adjugate tangency equivalence `Polynomial.trace_adjugate_mul_eq_zero_iff_dotProduct`, and the virtual divisor class `Polynomial.discriminantPencilClass` with `[Nontrivial]` witnesses.

**Main declarations**

- `Polynomial.binaryFormToPoly`, `Polynomial.binaryFormDerivX`, `Polynomial.binaryFormDerivY`, `Polynomial.evalBinaryForm_euler`, `Polynomial.binaryFormSubst`, `Polynomial.prodLinearForm`.
- `Polynomial.binaryFormDiscr`, `Polynomial.binaryFormDiscr_eq_discr`, `Polynomial.binaryFormDiscr_eq_zero_iff_common_zero_deriv`, `Polynomial.binaryFormDiscr_eq_zero_iff_singular`, `Polynomial.binaryFormDiscr_prodLinearForm`, `Polynomial.binaryFormDiscr_smul`, `Polynomial.binaryFormDiscr_subst`, `Polynomial.sumPowBinaryForm`, `Polynomial.binaryFormDiscr_sumPowBinaryForm`, `Polynomial.eq_two_mul_sub_one_of_binaryFormDiscr_smul_rat`, `Polynomial.eq_mul_sub_one_of_binaryFormDiscr_subst_rat`.
- `Polynomial.pencilDetPoly`, `Polynomial.pencilDetBinaryForm`, `Polynomial.eval_derivative_pencilDetPoly`, `Polynomial.pencilDiscr`, `Polynomial.pencilDiscr_diagonal`, `Polynomial.pencilDiscr_congruence`, `Polynomial.pencilDiscr_linearComb`, `Polynomial.pencilDiscr_one_diagonal_nat_ne_zero`, `Polynomial.coeff_sylvester_diag_monomial_pencilDiscr`, `Polynomial.eq_four_mul_sub_one_of_pencilDiscr_congruence_rat`, `Polynomial.eq_mul_sub_one_of_pencilDiscr_linearComb_rat`.
- `Polynomial.two_le_finrank_ker_of_adjugate_eq_zero`, `Polynomial.exists_ne_zero_trace_adjugate_mul_eq_dotProduct`, `Polynomial.trace_adjugate_mul_eq_zero_iff_dotProduct`.
- `Polynomial.discriminantPencilClass`, `Polynomial.exists_discriminantPencilClass_ne_zero`, `Polynomial.exists_discriminantPencilClass_eq_zero_of_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Nonvanishing of the pencil discriminant on generic diagonal pencils and adjugate-trace characterization of kernel rank ≥ 2. (4 declarations; Gelfand, Kapranov & Zelevinsky 1994; Cox, Little & O'Shea 2005)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*


### Fixed Divisors, Membership Criterion, and Bounded Factorization in Integer-Valued Polynomials

`PaperLib.RingTheory.Polynomial.FixedDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/FixedDivisor.lean) · 39 public theorems · 4 definitions · 757 lines

Given a commutative ring `D` with fraction ring `K`, this module develops the fixed-divisor theory for polynomials in `D[X]` and integer-valued polynomials in `Polynomial.intValued D K`:

1. **Fixed divisor ideals (`\label{def:poly-fixed-div-ideal}`)**: the polynomial fixed divisor `Polynomial.fixedDivisorPoly D f := Ideal.span (Set.range fun a : D ↦ f.eval a)` over any commutative semiring `D`, the integer-valued fixed divisor `Polynomial.fixedDivisor F` over `(D, K)` with `IsFractionRing D K`, and image-primitivity `Polynomial.IsImagePrimitive F` (`fixedDivisor F = ⊤`), together with prime-ideal, height-one-spectrum, and PID prime-element characterizations and concrete witnesses (`1` and `2 : intValued ℤ ℚ`).
2. **Membership and divisibility criterion (`\label{prop:poly-fixed-div-membership}`)**: exact equivalence between `C (algebraMap D K b)⁻¹ * f.map (algebraMap D K) ∈ intValued D K`, `fixedDivisorPoly D f ≤ Ideal.span {b}`, and pointwise divisibility `∀ a : D, b ∣ f.eval a`, together with divisibility by scalar multiples `algebraMap D (intValued D K) d ∣ F` and clean evaluation identities for scalar quotients.
3. **Primes dividing the fixed divisor (`\label{prop:poly-fixed-div-primes}`)**: if a prime ideal `P` of `D` contains `fixedDivisorPoly D f`, then either `f ∈ P.map C` or the quotient `D ⧸ P` is finite of cardinality at most `f.natDegree`, with the prime-element corollary `Polynomial.prime_dvd_eval_imp`.
4. **Units and bounded factorization monoid structure (`\label{prop:poly-fixed-div-units-bfm}`)**: characterization of units of `intValued D K` as units of `D`, and proof that `intValued D K` is a bounded factorization monoid (`IsBoundedFactorizationMonoid`) whenever `D` is a Dedekind domain with fraction field `K` (yielding `IsAtomicMonoid` and `WfDvdMonoid` automatically).

**Main declarations**

- `Polynomial.fixedDivisorPoly`, `Polynomial.fixedDivisorPoly_def`, `Polynomial.fixedDivisorPoly_le_iff`, `Polynomial.eval_mem_fixedDivisorPoly`, `Polynomial.mem_range_eval_mem_fixedDivisorPoly`: fixed divisor ideal of `f : D[X]`.
- `Polynomial.fixedDivisor`, `Polynomial.fixedDivisor_def`, `Polynomial.fixedDivisor_le_iff`, `Polynomial.eval_mem_fixedDivisor`, `Polynomial.fixedDivisor_toIntValuedAlgHom`, `Polynomial.fixedDivisor_one`, `Polynomial.fixedDivisor_zero`, `Polynomial.fixedDivisor_algebraMap`, `Polynomial.fixedDivisor_C_algebraMap`: fixed divisor ideal of `F : intValued D K`.
- `Polynomial.IsImagePrimitive`, `Polynomial.isImagePrimitive_def`, `Polynomial.isImagePrimitive_iff`, `Polynomial.isImagePrimitive_iff_forall_isPrime`, `Polynomial.IsImagePrimitive.not_le_prime`, `Polynomial.isImagePrimitive_iff_forall_heightOneSpectrum`, `Polynomial.isImagePrimitive_iff_forall_prime`, `Polynomial.isImagePrimitive_one`, `Polynomial.not_isImagePrimitive_two_intValued`: image-primitive integer-valued polynomials.
- `Polynomial.C_inv_mul_map_mem_intValued_iff`, `Polynomial.C_inv_mul_map_mem_intValued_iff_forall_dvd`, `Polynomial.C_inv_mul_map_mem_intValued_iff_dvd_generator`, `Polynomial.algebraMap_dvd_intValued_iff`, `Polynomial.mul_intValuedEvalAlgHom_C_inv_mul_map`, `Polynomial.mul_intValuedEvalAlgHom_C_inv_mul`: fixed-divisor membership and divisibility criteria.
- `Polynomial.fixedDivisorPoly_le_prime_imp`, `Polynomial.prime_dvd_eval_imp`: dichotomy for prime ideals and prime elements dividing all polynomial values.
- `Polynomial.isUnit_algebraMap_intValued_iff`, `Polynomial.isUnit_intValued_iff`, `Polynomial.isUnit_intValued_iff_natDegree_eq_zero_and`, `Polynomial.instIsBoundedFactorizationMonoidIntValued`: unit group identification and bounded factorization monoid instance on `intValued D K`.

**Literature-linked results**

- *theorem, exact match* — Characterization of f / b ∈ Int(D) via divisibility of the fixed divisor ideal and characterization of units in Int(D). (4 declarations; Cahen & Chabert 1997)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*


### Gaussian Polynomials and Gaussian Rings

`PaperLib.RingTheory.Polynomial.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/Gaussian.lean) · 45 public theorems · 3 definitions · 850 lines

Let $R$ be a commutative semiring, and for $h \in R[X]$ denote by $c(h) \subseteq R$ its content ideal (`Polynomial.contentIdeal`). One always has the submultiplicative inclusion $c(f g) \subseteq c(f)\,c(g)$. A polynomial $f \in R[X]$ is *Gaussian* (`Polynomial.IsGaussian f`) if $c(f g) = c(f)\,c(g)$ for every $g \in R[X]$, and $R$ is a *Gaussian semiring* (or *Gaussian ring*, `Ring.IsGaussian R`) if every polynomial in $R[X]$ is Gaussian.

**Main declarations**

- `Polynomial.IsGaussian`, `Polynomial.isGaussian_iff`, `Polynomial.IsGaussian.contentIdeal_mul`, `Polynomial.IsGaussian.contentIdeal_mul_right`, `Ring.IsGaussian`, `Ring.isGaussian_iff`, `Ring.isGaussian_iff_contentIdeal_mul`, `Polynomial.isGaussian_of_isGaussian`: Gaussian polynomials and Gaussian commutative semirings.
- `Polynomial.isGaussian_iff_mul_contentIdeal_le`, `Polynomial.isGaussian_zero`, `Polynomial.isGaussian_one`, `Polynomial.isGaussian_C`, `Polynomial.isGaussian_monomial`, `Polynomial.isGaussian_C_mul_X_pow`, `Polynomial.isGaussian_X`, `Polynomial.isGaussian_X_pow`, `Polynomial.IsGaussian.C_mul`, `Polynomial.IsGaussian.mul`, `Polynomial.gaussianSubmonoid`, `Polynomial.gaussianSubmonoid_def`, `Polynomial.mem_gaussianSubmonoid_iff`: monomial Gaussianity and multiplicative submonoid structure.
- `Polynomial.isGaussian_of_contentIdeal_eq_top`, `Polynomial.Monic.isGaussian`, `Polynomial.isGaussian_of_mul_left_cancel`, `Polynomial.isGaussian_of_isUnit_coeIdeal`, `Polynomial.IsGaussian.map_of_surjective`, `Ring.IsGaussian.of_surjective`, `Ideal.Quotient.instIsGaussian`, `RingEquiv.isGaussian_polynomial_iff`, `RingEquiv.isGaussian_iff`: Dedekind–Mertens cancellation criteria and surjective/isomorphic permanence.
- `Polynomial.IsGaussian.map_algebraMap_of_isLocalization`, `Ring.IsGaussian.of_isLocalization`, `Localization.instIsGaussian`, `Localization.AtPrime.instIsGaussian`, `Polynomial.isGaussian_iff_forall_isMaximal`, `Polynomial.isGaussian_iff_forall_isPrime`, `Ring.isGaussian_iff_forall_isMaximal`, `Ring.isGaussian_iff_forall_isPrime`: localization stability and maximal/prime local-global principles.
- `Ring.IsGaussian.span_pair_sq`, `Ring.IsGaussian.mul_mem_span_pair_sq`, `Ring.IsGaussian.span_pair_sq_of_mul_eq_zero`, `PreValuationRing.exists_eq_C_mul_and_contentIdeal_eq_top`, `Ring.instIsGaussianOfPreValuationRing`, `Ring.isGaussian_of_forall_isMaximal_preValuationRing`: Tsang's quadratic ideal identities, primitive factorization over pre-valuation rings, and Gaussianity of pre-valuation and arithmetical rings.
- `Ring.isGaussian_iff_isPruferDomain`, `IsPruferDomain.toIsGaussian`, `Ring.IsGaussian.isDomain_of_isLocalRing_of_isReduced`, `Ring.isGaussian_iff_valuationRing`, `Ring.isGaussian_iff_isDomain_and_preValuationRing`, `Ring.isGaussian_reduced_tfae`, `Int.instIsGaussian`, `ZMod.isGaussian_four_and_not_isReduced`, `Polynomial.not_isGaussian_int`, `Polynomial.not_isGaussian_cuspSubalgebra`: Tsang–Gilmer–Bazzoni–Glaz domain/reduced characterizations and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Local-global principles for Gaussian polynomials/rings, Tsang–Gilmer equivalence of Gaussian domains with Prüfer domains, and ZMod 4 non-reduced witness. (6 declarations; Gilmer 1968; Heinzer & Huneke 1997; Glaz & Vasconcelos 1998)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Heinzer & Huneke 1997](https://doi.org/10.1090/s0002-9939-97-03921-x), *Gaussian polynomials and content ideals*; [Glaz & Vasconcelos 1998](https://doi.org/10.1006/jabr.1997.7333), *The Content of Gaussian Polynomials*


### Invertibility and Local Principality of Gaussian Polynomial Content Ideals

`PaperLib.RingTheory.Polynomial.GaussianContent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/GaussianContent.lean) · 15 public theorems · 1 definitions · 791 lines

Let $R$ be a commutative ring and let $f \in R[X]$ be a Gaussian polynomial (`Polynomial.IsGaussian f`), meaning $c(f g) = c(f)\,c(g)$ for every $g \in R[X]$. While Dedekind–Mertens cancellation shows unconditionally that fractional invertibility of $c(f)$ in the total ring of fractions implies $f$ is Gaussian (`Polynomial.isGaussian_of_isUnit_coeIdeal`), the converse fails without a regularity hypothesis on $c(f)$ (even over local Artinian rings with square-zero maximal ideal).

**Main results**

- `Polynomial.isGaussian_of_isPrincipal_contentIdeal`, `Polynomial.isGaussian_of_forall_isMaximal_isPrincipal`: principal and locally principal content ideals imply Gaussianity.
- `Polynomial.IsGaussian.isPrincipal_contentIdeal_of_mem_nonZeroDivisors`, `Polynomial.isGaussian_iff_isPrincipal_contentIdeal_of_mem_nonZeroDivisors`: local Lucas theorem over local commutative rings.
- `Polynomial.IsGaussian.isPrincipal_map_atPrime_of_mem_nonZeroDivisors`, `Polynomial.IsGaussian.isUnit_coeIdeal_of_mem_nonZeroDivisors`, `Polynomial.isGaussian_iff_isUnit_coeIdeal_of_mem_nonZeroDivisors`: global Lucas theorem over commutative rings with total ring of fractions.
- `Polynomial.IsGaussian.isPrincipal_contentIdeal_of_isDomain`, `Polynomial.isGaussian_iff_isPrincipal_contentIdeal_of_isDomain`, `Polynomial.IsGaussian.isUnit_coeIdeal`, `Polynomial.isGaussian_iff_isUnit_coeIdeal`, `Polynomial.isGaussian_iff_forall_isMaximal_isPrincipal_of_isDomain_atPrime`: Loper–Roitman theorem for integral domains and locally-domain commutative rings.
- `Polynomial.isGaussian_two_add_two_mul_X_int`, `Polynomial.not_isGaussian_two_add_X_mul_X_int`, `Polynomial.isGaussian_and_not_isPrincipal_trivSqZeroExt_rat`: positive, non-Gaussian domain, and zero-divisor sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Loper–Roitman invertibility and local principality theorem for Gaussian polynomial content ideals, with trivial square-zero extension counterexample. (6 declarations; Loper & Roitman 2005; Lucas 2008; Heinzer & Huneke 1997)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Loper & Roitman 2005](https://doi.org/10.1090/s0002-9939-04-07826-8), *The content of a Gaussian polynomial is invertible*; [Lucas 2008](https://openalex.org/W201601599), *The Gaussian property for rings and polynomials*; [Heinzer & Huneke 1997](https://doi.org/10.1090/s0002-9939-97-03921-x), *Gaussian polynomials and content ideals*


### Graded Fiber-Cone Algebra and Rank-One Theorem for Gaussian Polynomials

`PaperLib.RingTheory.Polynomial.GaussianFiberCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/GaussianFiberCone.lean) · 5 public theorems · 1 definitions · 1,039 lines

This module establishes Lucas's graded fiber-cone rank-one theorem using the subspace rank-one theorem from `PaperLib.RingTheory.Polynomial.GaussianSubspace`:

1. **Fiber-cone linear-form polynomial**: defines `Polynomial.fiberConeHomPoly`, the polynomial $\sum_{i=0}^{m-1} \varphi(X_i) T^i \in Q[T]$ associated to a $k$-algebra homomorphism $\varphi \colon k[X_0, \dots, X_{m-1}] \to_k Q$, together with its definitional and coefficient API (`Polynomial.fiberConeHomPoly_def`, `Polynomial.coeff_fiberConeHomPoly`).
2. **Lucas graded fiber-cone rank-one theorem** (`Polynomial.exists_finrank_homogeneousSubmodule_quotient_le_one`): if $k$ is a field and $J \subseteq k[X_0, \dots, X_{m-1}]$ is a homogeneous ideal satisfying the universal $k$-algebra Gaussian coefficient-span identity $c_k(F_\varphi H_Q) = V_\varphi \cdot c_k(H_Q)$ for $V_\varphi = \varphi((k[\underline{X}])_1)$, then some graded piece $(k[\underline{X}] / J)_N$ ($N \ge 1$) has $k$-dimension at most $1$.
3. **Fiber-cone quotient witnesses**: verifies every hypothesis and the rank-one conclusion for $m = 1$, $J = \bot$ over $\mathbb{Q}$ (`Polynomial.fiberCone_rank_one_rat_one_var`) and exhibits the rank-at-least-two obstruction for $m = 2$, $J = \bot$ over $\mathbb{Q}$ via $\varphi \colon \mathbb{Q}[X_0, X_1] \to_{\mathbb{Q}} \mathrm{Frac}(\mathbb{Q}[X])$ sending $(X_0, X_1) \mapsto (1, X)$ (`Polynomial.not_fiberCone_gaussian_rat_two_vars`).

**Main declarations**

- `Polynomial.fiberConeHomPoly`, `Polynomial.fiberConeHomPoly_def`, `Polynomial.coeff_fiberConeHomPoly`.
- `Polynomial.exists_finrank_homogeneousSubmodule_quotient_le_one`.
- `Polynomial.fiberCone_rank_one_rat_one_var`, `Polynomial.not_fiberCone_gaussian_rat_two_vars`.

**Literature-linked results**

- *theorem, exact match* — Lucas's rank-one theorem on homogeneous quotients of fiber cones of Gaussian ideals, with 1- and 2-variable witnesses. (3 declarations; Lucas 2008; Loper & Roitman 2005)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lucas 2008](https://openalex.org/W201601599), *The Gaussian property for rings and polynomials*; [Heinzer & Huneke 1997](https://doi.org/10.1090/s0002-9939-97-03921-x), *Gaussian polynomials and content ideals*; [Loper & Roitman 2005](https://doi.org/10.1090/s0002-9939-04-07826-8), *The content of a Gaussian polynomial is invertible*


### Subspace Rank-One Theorems for Gaussian Polynomials

`PaperLib.RingTheory.Polynomial.GaussianSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/GaussianSubspace.lean) · 8 public theorems · 1 definitions · 708 lines

This module establishes the field-extension subspace rank-one theorem behind the Loper–Roitman and Lucas theorems on Gaussian polynomials:

1. **Coefficient span**: defines `Polynomial.coeffSpan` (the $k$-submodule $c_k(P) \subseteq Q$ spanned by the coefficients of a polynomial $P \in Q[X]$) together with its definitional, membership, and containment API (`Polynomial.coeffSpan_def`, `Polynomial.coeffSpan_eq_span_range`, `Polynomial.mem_coeffSpan_of_coeff`, `Polynomial.coeffSpan_le_iff`).
2. **Loper–Roitman subspace rank-one theorem** (`Polynomial.finrank_le_one_of_coeffSpan_mul`, `Polynomial.finrank_eq_one_of_coeffSpan_mul`): if $k \subseteq L$ is a field extension, $V \subseteq L$ is a finite-dimensional $k$-subspace with $1 \in V$, and a nonzero polynomial $f_0 \in L[X]$ satisfies $c_k(f_0 H) = V \cdot c_k(H)$ whenever $H \in L[X]$ has all coefficients in $V^N$, then $\dim_k V = 1$.
3. **Rank-one and rank-two subspace witnesses**: verifies the Gaussian coefficient-span identity for the $1$-dimensional subspace $\mathbb{Q} \cdot 1 \subseteq \mathbb{Q}$ (`Polynomial.coeffSpan_mul_singleton_one_rat`) and refutes it for the $2$-dimensional subspace $\mathbb{Q} + \mathbb{Q} X \subseteq \mathrm{Frac}(\mathbb{Q}[X])$ via $1 + X T$ and $1 - X T$ (`Polynomial.exists_not_coeffSpan_mul_span_one_X_rat`).

**Main declarations**

- `Polynomial.coeffSpan`, `Polynomial.coeffSpan_def`, `Polynomial.coeffSpan_eq_span_range`, `Polynomial.mem_coeffSpan_of_coeff`, `Polynomial.coeffSpan_le_iff`.
- `Polynomial.finrank_le_one_of_coeffSpan_mul`, `Polynomial.finrank_eq_one_of_coeffSpan_mul`.
- `Polynomial.coeffSpan_mul_singleton_one_rat`, `Polynomial.exists_not_coeffSpan_mul_span_one_X_rat`.

**Literature-linked results**

- *theorem, exact match* — Loper–Roitman subspace rank-one theorem for multiplicative coefficient spans over a field extension. (3 declarations; Loper & Roitman 2005; Lucas 2008)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Loper & Roitman 2005](https://doi.org/10.1090/s0002-9939-04-07826-8), *The content of a Gaussian polynomial is invertible*; [Lucas 2008](https://openalex.org/W201601599), *The Gaussian property for rings and polynomials*


### Generalized Eisenstein Criterion via Resultants

`PaperLib.RingTheory.Polynomial.GeneralizedEisenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/GeneralizedEisenstein.lean) · 6 public theorems · 0 definitions · 433 lines

This module establishes a resultant-based generalized Eisenstein irreducibility criterion for monic polynomials over integral domains, its fraction-field lifting over GCD domains (in particular UFDs), and concrete univariate and bivariate specializations over `ℤ` and `ℚ` via reduction modulo a prime `p`.

**Main results**

- `PaperLib.Polynomial.resultant_C_add_mul`: explicit formula for the resultant of `C c + h * q` with a monic polynomial `h`.
- `PaperLib.Polynomial.irreducible_of_resultant_not_dvd_pow`: resultant-based generalized Eisenstein criterion in `R[X]` over an integral domain `R` reducing to a UFD `S` with principal kernel `(p)`.
- `PaperLib.Polynomial.irreducible_map_fractionRing_of_resultant`: fraction-field irreducibility corollary in `K[X]` over a GCD domain `R` with fraction field `K`.
- `PaperLib.Polynomial.irreducible_map_rat_of_resultant_zmod`: univariate specialization over `ℤ` certifying irreducibility in `ℚ[X]` via reduction modulo a prime `p`.
- `PaperLib.MvPolynomial.irreducible_map_rat_of_resultant_zmod`: bivariate specialization over `ℤ` certifying irreducibility in `MvPolynomial (Fin 2) ℚ` via reduction modulo a prime `p`.

**Literature-linked results**

- *theorem, close match* — Generalized Eisenstein irreducibility criteria via prime-power non-divisibility of resultants, over domains, fraction fields, and ℤ/pℤ reductions. (4 declarations; Lang 2002; Cox, Little & O'Shea 2007)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*


### Extended Ideals, Snapper's Radical Theorem, and Prime Fibers in Polynomial Rings

`PaperLib.RingTheory.Polynomial.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/Ideal.lean) · 83 public theorems · 7 definitions · 946 lines

This module develops the ideal-theoretic, radical-theoretic, and prime-fiber calculus of univariate polynomial rings $R[X]$ along `Polynomial.C`:

1. **Extended ideals**: coefficientwise membership, `Ideal.mapPolynomialCOrderEmbedding`, and commutation with infima, suprema, products, powers, two-sidedness, and colons.
2. **Leading-coefficient rigidity**: $L_0(J) = J \cap R$, degree-by-degree rigidity, constancy on extended ideals, and the four-way equivalence `Ideal.isExtended_polynomial_tfae`.
3. **Snapper & primary extension**: radical commutation, $\mathrm{jac}(I R[X]) = \sqrt{I}\,R[X]$, and primary ideal extension via McCoy's zero-divisor theorem.
4. **Uppers & Kaplansky's three-prime theorem**: `Ideal.IsUpperTo`, generic-fiber localization and `Polynomial.genericFiberOrderIso`, fiber maximality, three-prime theorem, and $\mathbb{Z}[X]$ witnesses.

**Main declarations**

- `Ideal.mem_map_polynomial_C_iff`, `Ideal.comap_C_map_C`, `Ideal.mapPolynomialCOrderEmbedding`, `Ideal.map_C_inf`, `Ideal.map_C_iInf`, `Ideal.map_C_sup`, `Ideal.map_C_iSup`, `Ideal.instIsTwoSidedMapC`, `Ideal.map_C_mul`, `Ideal.map_C_colon_set`, `Ideal.map_C_colon_ideal`
- `Ideal.leadingCoeffNth_zero_eq_comap_C`, `Ideal.eq_of_le_of_leadingCoeffNth_eq`, `Ideal.map_C_leadingCoeffNth`, `Ideal.isExtended_polynomial_tfae`
- `Ideal.radical_map_C`, `Ideal.jacobson_map_C_eq_radical_map_C`, `Ideal.jacobson_map_C`, `Ideal.isPrimary_map_C_iff`
- `Ideal.IsUpperTo`, `Polynomial.nonZeroConstantSubmonoid`, `Polynomial.genericFiberOrderIso`, `Polynomial.upperToBotEquivHeightOneSpectrum`, `Polynomial.upperToBotEquivMaximalIdeal`, `Polynomial.upperToBotEquivMonicIrreducible`, `Ideal.IsUpperTo.eq_of_le`, `Ideal.comap_C_lt_of_lt_of_lt`

**Literature-linked results**

- *theorem, exact match* — Incomparability of uppers over a common prime and absence of three distinct primes of R[X] contracting to the same prime of R. (3 declarations; Gilmer 1968; Matsumura 1987; Snapper 1950)

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Snapper 1950](https://doi.org/10.2307/1969441), *Completely Primary Rings. I*


### Integer-Valued Polynomials and Pólya's Binomial Basis Theorem

`PaperLib.RingTheory.Polynomial.IntValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/IntValued.lean) · 73 public theorems · 12 definitions · 961 lines

Given a commutative semiring `R` and a commutative `R`-algebra `S`, this module defines the `R`-subalgebra `Polynomial.intValued R S : Subalgebra R S[X]` consisting of all polynomials `f : S[X]` sending the image of `R` in `S` back into `Set.range (algebraMap R S)`, together with its classical specialization `Polynomial.intValuedInt := Polynomial.intValued ℤ ℚ`.

**Main declarations**

- `Polynomial.intValued`: the `R`-subalgebra of `R`-valued polynomials in `S[X]`.
- `Polynomial.intValuedInt`: specialization `Polynomial.intValued ℤ ℚ`.
- `Polynomial.toIntValuedAlgHom`: canonical `R`-algebra homomorphism `R[X] →ₐ[R] intValued R S`.
- `Polynomial.intValuedEvalAlgHom`: surjective `R`-algebra evaluation map `intValued R S →ₐ[R] R` under `Function.Injective (algebraMap R S)`.
- `Polynomial.stepFwdDiff`: step-`a` forward-difference `S`-linear map `f ↦ f.comp (X + C a) - f`.
- `Polynomial.binomialPolynomialBasis_repr_apply` and `Polynomial.eq_sum_range_natDegree_ringChoose_X`: Newton–Gregory binomial coordinates and finite expansion over a nontrivial commutative `ℚ`-algebra `K`.
- `Polynomial.mem_intValued_int_tfae` and `Polynomial.intValued_int_eq_adjoin`: five-way Pólya–Ostrowski characterization of `Polynomial.intValued ℤ K`.
- `Polynomial.intValuedIntBasis`, `Polynomial.intValuedDegreeLE`, and `Polynomial.intValuedDegreeLEBasis`: free `ℤ`-bases of `Polynomial.intValued ℤ K` and its bounded-degree stages of rank `d + 1`.
- `Polynomial.irreducible_two_intValued`, `Polynomial.not_prime_two_intValued`, `Polynomial.not_uniqueFactorizationMonoid_intValued`, `Polynomial.intValuedMaxIdealTwoZero`, `Polynomial.not_isBezout_intValued`, `Polynomial.intValuedKerEvalZero`, and `Polynomial.not_isNoetherianRing_intValued`: ring-theoretic counterexamples in `intValued ℤ ℚ`.

**Literature-linked results**

- *theorem, exact match* — Classical structural properties of Int(ℤ): binomial polynomials belong to Int(ℤ), 2 is irreducible but not prime, and Int(ℤ) is neither a UFD, Bézout, nor Noetherian. (6 declarations; Cahen & Chabert 1997; Pólya 1919)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Pólya 1919](https://doi.org/10.1515/crll.1919.149.97), *Über ganzwertige Polynome in algebraischen Zahlkörpern*


### Krull Dimension of Integer-Valued Polynomial Rings and Cahen's Universal Bounds

`PaperLib.RingTheory.Polynomial.IntValuedDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/IntValuedDimension.lean) · 40 public theorems · 3 definitions · 907 lines

Given an integral domain `D` with fraction field `K`, this module establishes the fraction-field invariance and rational-function fraction-field structure of the integer-valued polynomial algebra `Polynomial.intValued D K`, proves the infinite-residue Lagrange denominator-clearing lemma and the global triviality criterion identifying `Polynomial.intValued D K` with `D[X]` whenever every maximal ideal of `D` has infinite residue field, constructs prime-ideal lifts across infinite-residue primes of `D`, and establishes Cahen's universal lower and valuative upper bounds on `ringKrullDim (Polynomial.intValued D K)`:

1. **Fraction-field invariance and rational function field**:
- `Polynomial.intValuedAlgEquiv` transports `Polynomial.intValued R S` along any `R`-algebra equivalence `S₁ ≃ₐ[R] S₂`; `Polynomial.intValuedAlgEquivOfIsFractionRing` and `Polynomial.ringKrullDim_intValued_eq_of_isFractionRing` deduce canonical isomorphism and Krull/valuative dimension invariance across any two fraction fields `K₁, K₂` of `D`.
- `Polynomial.isFractionRing_intValued` identifies `RatFunc K` as a fraction field of `Polynomial.intValued D K`.
2. **Lagrange denominator clearing and `Int(D) = D[X]` over infinite residue fields**:
- For any prime ideal `q` of `D` with `Infinite (D ⧸ q)` and any `f ∈ Polynomial.intValued D K`, Lagrange interpolation over `deg(f) + 1` pairwise `q`-incongruent elements clears denominators outside `q`: there exist `s ∉ q` and `H ∈ D[X]` with `C (algebraMap D K s) * f = H.map (algebraMap D K)` (`Polynomial.exists_notMem_C_mul_eq_map_of_mem_intValued`).
- Consequently, if `D ⧸ m` is infinite for every maximal ideal `m` of `D`, then `Polynomial.toIntValuedAlgHom D K : D[X] →ₐ[D] Polynomial.intValued D K` is bijective (`Polynomial.toIntValuedAlgHom_bijective_of_forall_isMaximal_infinite`); in particular, `Int(k[X]) = k[X][Y]` of Krull dimension `2` over every infinite (hence every algebraically closed) field `k`, while `Int(D) = D[X]` unconditionally whenever `IsField D`.
3. **Evaluation lower bound, Cahen's universal lower bound, and valuative upper bound**:
- Surjectivity of evaluation at `0` with nonzero kernel element `X` yields `ringKrullDim D + 1 ≤ ringKrullDim (Polynomial.intValued D K)` (`Polynomial.ringKrullDim_add_one_le_intValued`).
- At any prime `q` of `D` with `Infinite (D ⧸ q)`, `Polynomial.liftIntValuedPrime K q P` lifts every prime `P` of `D[X]` with `P ∩ D ≤ q` to a prime ideal of `Polynomial.intValued D K` contracting to `P` in `D[X]`, with `liftIntValuedPrime K q (q D[X])` strictly contained in `ev₀⁻¹(q)`. Combining prime-chain lifting with Kaplansky's fiber rigidity yields Cahen's universal lower bound `ringKrullDim D[X] ≤ ringKrullDim (Polynomial.intValued D K) + 1` (`Polynomial.ringKrullDim_le_ringKrullDim_intValued_add_one`).
- Overring monotonicity of valuative dimension inside `RatFunc K` together with Arnold's polynomial formula yields the valuative upper bound `ringKrullDim (Polynomial.intValued D K) ≤ Ring.valuativeDim D + 1` (`Polynomial.ringKrullDim_intValued_le_valuativeDim_add_one`), giving exact equality `ringKrullDim (Polynomial.intValued D K) = ringKrullDim D + 1` whenever `Ring.valuativeDim D = ringKrullDim D` (including valuation domains and `dim Int(ℤ) = 2`, `Polynomial.ringKrullDim_intValued_int`).

**Main declarations**

- `Polynomial.intValuedAlgEquiv`, `Polynomial.intValuedAlgEquivOfIsFractionRing`, `Polynomial.ringKrullDim_intValued_eq_of_isFractionRing`, `Polynomial.valuativeDim_intValued_eq_of_isFractionRing`, `Polynomial.isFractionRing_intValued`.
- `Polynomial.toIntValuedAlgHom_injective`, `Polynomial.exists_notMem_C_mul_eq_map_of_mem_intValued`, `Polynomial.toIntValuedAlgHom_bijective_of_forall_isMaximal_infinite`, `Polynomial.ringKrullDim_intValued_eq_of_forall_isMaximal_infinite`, `Polynomial.toIntValuedAlgHom_bijective_of_isField`, `Polynomial.toIntValuedAlgHom_bijective_polynomial_of_infinite`, `Polynomial.ringKrullDim_intValued_polynomial_of_infinite`, `Polynomial.toIntValuedAlgHom_bijective_polynomial_of_isAlgClosed`, `Polynomial.ringKrullDim_intValued_polynomial_of_isAlgClosed`.
- `Polynomial.ringKrullDim_add_one_le_intValued_of_injective`, `Polynomial.ringKrullDim_add_one_le_intValued`, `Polynomial.liftIntValuedPrime`, `Polynomial.comap_toIntValuedAlgHom_liftIntValuedPrime`, `Polynomial.isPrime_liftIntValuedPrime`, `Polynomial.liftIntValuedPrime_lt_liftIntValuedPrime`, `Polynomial.liftIntValuedPrime_map_C_lt_comap_eval_zero`, `Polynomial.ringKrullDim_le_ringKrullDim_intValued_add_one`, `Polynomial.sub_one_le_ringKrullDim_intValued_of_eq_natCast`, `Polynomial.valuativeDim_intValued_le_valuativeDim_add_one`, `Polynomial.ringKrullDim_intValued_le_valuativeDim_add_one`, `Polynomial.ringKrullDim_intValued_eq_of_valuativeDim_eq`, `Polynomial.ringKrullDim_intValued_of_valuationRing`, `Polynomial.ringKrullDim_intValued_int`.

**Literature-linked results**

- *theorem, exact match* — Cahen's Krull and valuative dimension inequalities for Int(D), valuation-ring case, and dim Int(ℤ) = 2. (6 declarations; Cahen 1990; Cahen & Chabert 1997; Chabert 1977)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Chabert 1977](https://doi.org/10.1515/crll.1977.293-294.275), *Les idéaux premiers de l'anneau des polynômes à valeurs entières*; [Cahen 1990](https://doi.org/10.1007/bf02568436), *Dimension de l'anneau des polynômes à valeurs entières*


### Euler–Jacobi Polynomial Residue Vanishing Theorem

`PaperLib.RingTheory.Polynomial.JacobiResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/JacobiResidue.lean) · 6 public theorems · 0 definitions · 180 lines

For a univariate polynomial `F : K[X]` over a field `K` of degree `d ≥ 2` that splits into distinct linear factors `F(X) = c ∏ α ∈ S, (X - C α)` (`c ≠ 0`, `S.card = d`), and any polynomial `R : K[X]` with `R.natDegree + 2 ≤ d`, the sum of residues of `R / F` over all roots of `F` vanishes: $$\sum_{\alpha \in S} \frac{R(\alpha)}{F'(\alpha)} = 0.$$ All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Polynomial.derivative_prod_X_sub_C_eval`: derivative of `∏ α ∈ S, (X - C α)` evaluated at `γ ∈ S` equals `∏ β ∈ S.erase γ, (γ - β)`.
- `Polynomial.derivative_C_mul_prod_X_sub_C_eval_ne_zero`: nonvanishing of `F'(γ)` at each root `γ ∈ S` when `F = C c * ∏ α ∈ S, (X - C α)` with `c ≠ 0`.
- `Polynomial.eq_sum_eval_div_derivative_mul_nodal`: Lagrange-type expansion of any polynomial `R` of degree `< S.card` in terms of `R.eval α / F'.eval α` and the nodal factors `C c * ∏ β ∈ S.erase α, (X - C β)`.
- `Polynomial.sum_eval_div_derivative_eq_zero`: univariate Euler–Jacobi vanishing theorem `∑ α ∈ S, R.eval α / F'.eval α = 0` whenever `R.natDegree + 2 ≤ S.card`.
- `Polynomial.sum_roots_eval_div_derivative_eq_zero`: specialization to `F.roots.toFinset` for any separable splitting polynomial `F` with `R.natDegree + 2 ≤ F.natDegree`.
- `Polynomial.sum_roots_eval_div_derivative_eq_zero_of_isAlgClosed`: specialization over an algebraically closed field `K`.

**Literature-linked results**

- *theorem, exact match* — Lagrange interpolation identity and univariate Euler–Jacobi vanishing of the sum of residues ∑ R(α) / F'(α) = 0. (4 declarations; Griffiths & Harris 1994; Cox, Little & O'Shea 2005)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*


### Distinct Roots of Lacunary Polynomials with Vanishing Low Coefficients

`PaperLib.RingTheory.Polynomial.LacunaryRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/LacunaryRoots.lean) · 10 public theorems · 0 definitions · 248 lines

This module proves the Domokos–Miklósi distinct-root lower bound for univariate polynomials over fields whose coefficients in degrees `1, ..., m` vanish, along with concrete positive and sharpness witnesses over `ℚ` and `ZMod 3`.

**Main declarations**

- `Polynomial.X_pow_dvd_derivative_of_vanishing_low_coeffs`: vanishing of coefficients in degrees `1, ..., m` implies `X ^ m ∣ f.derivative`.
- `Polynomial.card_roots_toFinset_ge_of_vanishing_low_coeffs_of_splits`: single-field version over `K` when `f : K[X]` splits.
- `Polynomial.card_roots_toFinset_ge_of_vanishing_low_coeffs`: arbitrary extension `K / F` in which `f.map (algebraMap F K)` splits gives `m + 1 ≤ (f.map (algebraMap F K)).roots.toFinset.card`.
- `Polynomial.ncard_rootSet_ge_of_vanishing_low_coeffs`, `Polynomial.ncard_rootSet_algebraicClosure_ge_of_vanishing_low_coeffs`, `Polynomial.card_setOf_isRoot_ge_of_vanishing_low_coeffs`, `Polynomial.card_setOf_aeval_eq_zero_ge_of_vanishing_low_coeffs`: `[DecidableEq]`-free `Set.ncard` corollaries using `f.rootSet`, `IsRoot`, and `aeval`.
- `Polynomial.three_le_ncard_rootSet_X_pow_three_sub_one_rat`: positive witness on `X ^ 3 - 1 : ℚ[X]` with `m = 2`.
- `Polynomial.vanishing_low_coeffs_sharpness_zmod_three`, `Polynomial.ncard_rootSet_X_pow_three_sub_one_zmod_three`: sharpness counterexamples on `X ^ 3 - 1 : (ZMod 3)[X]` showing that `derivative f ≠ 0` cannot be dropped.

**Literature-linked results**

- *theorem, close match* — Distinct-root lower bound for polynomials with m consecutive zero low-degree coefficients and sharpness in ZMod 3. (4 declarations; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### General Lagrange Interpolation over Commutative Unital Rings

`PaperLib.RingTheory.Polynomial.LagrangeInterpolation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/LagrangeInterpolation/Basic.lean) · 80 public theorems · 8 definitions · 917 lines

This module develops Lagrange interpolation over arbitrary commutative unital rings `R` at finite families of nodes with pairwise unit differences `IsUnit (v i - v j)` (`i ≠ j`), together with the ideal-product expansion and finite-index Chinese Remainder Theorem underlying both coprime quotient decompositions and the ring-theoretic Lagrange basis.

**Main definitions**

- `PaperLib.Ideal.quotientProdRingEquivPiQuotient`: Chinese Remainder ring isomorphism for a finite family of pairwise coprime ideals.
- `PaperLib.Lagrange.ringBasisDivisor`, `PaperLib.Lagrange.ringBasis`, `PaperLib.Lagrange.ringInterpolate`, `PaperLib.Lagrange.ringFunEquivDegreeLT`: ring-theoretic Lagrange basis divisors, basis polynomials, linear interpolant, and evaluation linear equivalence.
- `PaperLib.AdjoinRoot.finsetProdXSubCAlgEquiv`, `PaperLib.AdjoinRoot.degreeLTEquivProdXSubC`, `PaperLib.AdjoinRoot.degreeLTEquivProdXSubCUniv`: finite-subset and `Finset.univ` CRT dualities on `AdjoinRoot` quotients.

**Main results**

- `PaperLib.Ideal.prod_sup_le_sup_prod`, `PaperLib.Ideal.add_prod_eq_top_of_forall_add_eq_top`, `PaperLib.Ideal.add_prod_erase_eq_top_of_pairwise`, `PaperLib.Ideal.prod_eq_iInf_finset_of_pairwise_add_eq_top`, `PaperLib.Ideal.piQuotientMap_surjective`, `PaperLib.Ideal.ker_piQuotientMap_eq_prod`: ideal-product bounds and finite-index CRT splitting.
- `PaperLib.Polynomial.eq_zero_of_degree_lt_of_eval_index_eq_zero_of_isUnit_sub`, `PaperLib.Polynomial.eq_zero_of_degree_lt_of_eval_finset_eq_zero_of_isUnit_sub`, `PaperLib.Polynomial.eq_of_degree_sub_lt_of_eval_index_eq_of_isUnit_sub`, `PaperLib.Polynomial.eq_of_degrees_lt_of_eval_index_eq_of_isUnit_sub`, `PaperLib.Polynomial.eq_of_degrees_lt_of_eval_finset_eq_of_isUnit_sub`: polynomial determination.
- `PaperLib.Lagrange.degree_ringBasisDivisor_le_one`, `PaperLib.Lagrange.leadingCoeff_ringBasisDivisor`, `PaperLib.Lagrange.ringBasisDivisor_eq_zero_iff`, `PaperLib.Lagrange.ringBasis_eq_C_mul_nodal`, `PaperLib.Lagrange.degree_ringBasis_lt`, `PaperLib.Lagrange.sum_ringBasis`, `PaperLib.Lagrange.existsUnique_degree_lt_eval_eq_of_isUnit_sub`: Lagrange basis properties and existence/uniqueness of degree-`< #s` interpolants.
- `PaperLib.AdjoinRoot.prod_span_X_sub_C_eq_span_nodal`, `PaperLib.AdjoinRoot.prod_span_X_sub_C_eq_iInf`, `PaperLib.AdjoinRoot.mk_ringBasis_finset`, `PaperLib.AdjoinRoot.mk_ringBasis_univ`, `PaperLib.AdjoinRoot.mk_ringInterpolate_univ`, `PaperLib.AdjoinRoot.prodXSubCAlgEquiv_symm_eq_mk_ringInterpolate`: CRT duality formulas.
- `PaperLib.Polynomial.modByMonic_nodal_eq_ringInterpolate`, `PaperLib.Polynomial.modByMonic_prod_X_sub_C_eq_ringInterpolate`: monic Euclidean remainder.

**Literature-linked results**

- *theorem, close match* — Pairwise comaximal ideal product-intersection equality and CRT ring isomorphism, uniqueness and existence of degree-&lt; #s polynomial interpolants when IsUnit (v i - v j) for i ≠ j, partition-of-unity ∑ ringBasis = 1, and CRT splitting of R[X] ⧸ ∏ (X - v_i). (80 declarations; Berrut & Trefethen 2004; Bourbaki 1990; Lang 2002)

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Berrut & Trefethen 2004](https://doi.org/10.1137/s0036144502417715), *Barycentric Lagrange Interpolation*


### Concrete Witnesses for Ring-Theoretic Lagrange Interpolation

`PaperLib.RingTheory.Polynomial.LagrangeInterpolation.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/LagrangeInterpolation/Witnesses.lean) · 16 public theorems · 2 definitions · 244 lines

Concrete domain and non-domain counterexamples and witnesses illustrating the sharpness of the pairwise unit-difference hypothesis and the degree bound `< #s` in `PaperLib.RingTheory.Polynomial.LagrangeInterpolation.Basic`:

1. **Integral-domain vs. unit-difference sharpness (`ℤ`)**: while polynomial determination over any integral domain still holds under mere node injectivity (`Set.InjOn v s`, via Mathlib's `Polynomial.eq_zero_of_degree_lt_of_eval_index_eq_zero` and `Polynomial.eq_of_degrees_lt_of_eval_index_eq`), existence in `ℤ[X]` fails when a difference is nonzero yet not a unit (`2 ∉ ℤˣ`).
2. **Positive and sharpness witnesses over `ZMod 91`**: unique degree-`< 4` interpolation on `![0, 1, 2, 3]` in the non-domain `ZMod 91`, alongside non-existence on `{9, 16}` (`9 - 16 = -7` is a zero divisor).
3. **Failure of polynomial determination and excess roots over `ZMod 91`**: the nonzero linear polynomial `13 * (X - 9)` vanishes at both `9` and `16`, and the monic quadratic `X ^ 2 + X + 1` vanishes at the four distinct residues `{9, 16, 74, 81}` (matching the root set of `(X - 9) * (X - 16) * (X - 74) * (X - 81)`).

**Main definitions**

- `PaperLib.Lagrange.nonuniqueLinearZMod91`: nonzero linear witness `13 * (X - 9)` in `(ZMod 91)[X]`.
- `PaperLib.Lagrange.nonuniqueQuadZMod91`: monic quadratic witness `X ^ 2 + X + 1` in `(ZMod 91)[X]` with four roots `{9, 16, 74, 81}`.

**Main results**

- `PaperLib.Lagrange.not_isUnit_two_int`, `PaperLib.Lagrange.not_exists_int_poly_eval_zero_two`: sharpness witnesses over `ℤ` showing `¬ IsUnit (2 : ℤ)` and non-existence of `p : ℤ[X]` with `p.eval 0 = 0` and `p.eval 2 = 1`.
- `PaperLib.Lagrange.pairwise_isUnit_sub_zmod91`, `PaperLib.Lagrange.existsUnique_degree_lt_eval_eq_zmod91`, `PaperLib.Lagrange.not_isUnit_nine_sub_sixteen_zmod91`, `PaperLib.Lagrange.not_exists_eval_nine_zero_sixteen_one_zmod91`: positive and sharpness witnesses over the non-domain `ZMod 91`.
- `PaperLib.Lagrange.nonuniqueLinearZMod91_ne_zero`, `PaperLib.Lagrange.degree_nonuniqueLinearZMod91`, `PaperLib.Lagrange.eval_nonuniqueLinearZMod91_roots`: degree and vanishing properties of `13 * (X - 9)` in `(ZMod 91)[X]`.
- `PaperLib.Lagrange.degree_nonuniqueQuadZMod91`, `PaperLib.Lagrange.nonuniqueQuadZMod91_isRoot_iff`, `PaperLib.Lagrange.nonuniqueQuadZMod91_sq_eq`, `PaperLib.Lagrange.nonuniqueQuadZMod91_isRoot_iff_quartic`, `PaperLib.Lagrange.nonuniqueQuadZMod91_ne_quartic`: degree and four-root coincidence properties of `X ^ 2 + X + 1` in `(ZMod 91)[X]`.

**Literature-linked results**

- *theorem, close match* — Non-existence of interpolants in ℤ[X] across non-unit node differences (2 ∉ ℤˣ), unique 4-node interpolation on ![0, 1, 2, 3] in ZMod 91, failure at zero-divisor node gap {9, 16}, and excess roots {9, 16, 74, 81} of X² + X + 1 in ZMod 91. (16 declarations; Berrut & Trefethen 2004; Bourbaki 1990; Lang 2002)

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Berrut & Trefethen 2004](https://doi.org/10.1137/s0036144502417715), *Barycentric Lagrange Interpolation*


### McCoy Rings, Central Armendariz Rings, and Central Peirce Decompositions

`PaperLib.RingTheory.Polynomial.McCoy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/McCoy.lean) · 79 public theorems · 9 definitions · 982 lines

Noncommutative theory of McCoy semirings and rings (McCoy 1942; Nielsen 2006; Lei–Chen–Ying 2007), central Armendariz semirings and rings (Agayev–Güngöroğlu–Harmanci–Halicioğlu 2011), Kronecker-substitution polynomial permanence, and central-idempotent Peirce product decompositions.

**Main declarations**

- `Ring.IsRightMcCoy`, `Ring.IsLeftMcCoy`, `Ring.IsMcCoy`, `Ring.isRightMcCoy_iff`, `Ring.isLeftMcCoy_iff`, `Ring.isMcCoy_iff_left_and_right`, `Ring.isLeftMcCoy_iff_isRightMcCoy_mop`, `Ring.isRightMcCoy_iff_isLeftMcCoy_mop`, `Ring.isMcCoy_iff_isMcCoy_mop`, `RingEquiv.isRightMcCoy_iff`, `RingEquiv.isLeftMcCoy_iff`, `RingEquiv.isMcCoy_iff`, `Ring.isRightMcCoy_iff_polynomial`, `Ring.isLeftMcCoy_iff_polynomial`, `Ring.isRightMcCoy_iff_polynomial_mul_C`, `Ring.isLeftMcCoy_iff_polynomial_C_mul`.
- `Ring.IsReversible.isMcCoy`, `Ring.IsMcCoy.of_nonUnitalCommSemiring`, `Ring.IsMcCoy.of_commRing`, `Ring.IsArmendariz.isMcCoy`, `Ring.IsMcCoy.of_isReduced`.
- `Ring.IsCentralArmendariz`, `Ring.isCentralArmendariz_iff_polynomial`, `RingEquiv.isCentralArmendariz_iff`, `Ring.isCentralArmendariz_mop_iff`, `Ring.IsArmendariz.isCentralArmendariz`, `Ring.IsCentralArmendariz.isIdempotentCentral`.
- `Polynomial.kroneckerEval`, `Polynomial.kroneckerEval_coeff`, `Polynomial.kroneckerEval_ne_zero`, `Polynomial.mem_center_iff`, `Polynomial.C_add_C_mul_X_mul_C_sub_C_mul_X_eq_zero`, `Polynomial.isRightMcCoy_iff`, `Polynomial.isLeftMcCoy_iff`, `Polynomial.isMcCoy_iff`, `Polynomial.isCentralArmendariz_iff`.
- `IsIdempotentElem.ringEquivCornerProd`, `CompleteOrthogonalIdempotents.ringEquivPiCorner`.
- `Ring.isMcCoy_int`, `Ring.isCentralArmendariz_int`, `Matrix.not_isRightMcCoy_fin_two`, `Matrix.not_isLeftMcCoy_fin_two`, `Matrix.not_isCentralArmendariz_fin_two`.

**Literature-linked results**

- *theorem, exact match* — McCoy and central-Armendariz properties for ℤ and failure for 2 × 2 matrix rings. (5 declarations; McCoy 1942; Nielsen 2006; Rege & Chhawchharia 1997)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [McCoy 1942](https://doi.org/10.1080/00029890.1942.11991226), *Remarks on Divisors of Zero*; [Nielsen 2006](https://doi.org/10.1016/j.jalgebra.2005.10.008), *Semi-commutativity and the McCoy condition*; [Rege & Chhawchharia 1997](https://doi.org/10.3792/pjaa.73.14), *Armendariz rings*


### Common-Root, Complex Poisson, and Modular Reduction Theory of Resultants

`PaperLib.RingTheory.Polynomial.ModularResultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/ModularResultant.lean) · 17 public theorems · 0 definitions · 389 lines

This module develops reusable Layer 3 resultant infrastructure connecting common roots over algebraic closures, Poisson's complex absolute-value product formula, and modular prime-divisibility reductions over `ℤ[X]`:

1. **Common-root characterization over fields**: for polynomials `f, g : K[X]` over a field `K` that are not both zero, `f.resultant g = 0` holds if and only if `f` and `g` share a root in an algebraically closed extension `L` of `K` (`Polynomial.resultant_eq_zero_iff_exists_aeval_eq_zero_of_isAlgClosed`), specialized to `AlgebraicClosure K` (`Polynomial.resultant_eq_zero_iff_exists_aeval_eq_zero`) and to `K` itself when `K` is algebraically closed (`Polynomial.resultant_eq_zero_iff_exists_isRoot`).
2. **Complex Poisson absolute-value product formulas**: over any algebraically closed normed field `L`, `‖f.resultant g‖ = ‖g.leadingCoeff‖ ^ f.natDegree * (g.roots.map fun α ↦ ‖f.eval α‖).prod` (`Polynomial.norm_resultant_eq_norm_leadingCoeff_pow_mul_prod_norm_eval`), specializing over `ℂ` for monic `g` to `‖f.resultant g‖ = (g.roots.map fun α ↦ ‖f.eval α‖).prod` (`Polynomial.norm_resultant_eq_prod_norm_eval`), for arbitrary coefficient homomorphisms into `L` with monic `g` (`Polynomial.norm_map_resultant_eq_prod_norm_eval`), and for integer polynomials (`Polynomial.abs_resultant_int_eq_abs_leadingCoeff_pow_mul_prod_norm_eval`, `Polynomial.abs_resultant_int_eq_prod_norm_eval`).
3. **Modular reduction of resultants**: if `φ : R →+* F` maps into a field `F`, `f, g : R[X]` satisfy `0 < f.natDegree ∨ 0 < g.natDegree`, and `f.map φ` and `g.map φ` share a root in a field extension `K` of `F`, then `φ (f.resultant g) = 0` (`Polynomial.map_resultant_eq_zero_of_common_root`). Specializing to `ℤ →+* ZMod p` yields `(p : ℤ) ∣ f.resultant g` (`Polynomial.prime_dvd_resultant_of_common_root`, `Polynomial.prime_dvd_resultant_of_exists_aeval_eq_zero`), together with a full equivalence when `p` does not divide at least one leading coefficient (`Polynomial.prime_dvd_resultant_iff_exists_aeval_eq_zero_of_not_dvd_leadingCoeff`).
4. **Witnesses and boundary sharpness**: concrete verification of `3 ∣ (X - 2).resultant (X^2 - 7)` via the shared root `2` in `ZMod 3` (`Polynomial.prime_three_dvd_resultant_witness`), failure of divisibility for constants `f = C 2, g = C 2` at `p = 2` despite shared root `0` mod `2` (`Polynomial.not_prime_dvd_resultant_C_two`), nonvanishing of `(0 : ℚ[X]).resultant 0`, common roots at infinity when both leading coefficients vanish mod `2`, and a concrete complex Poisson witness.

**Main declarations**

- `Polynomial.resultant_eq_zero_iff_exists_aeval_eq_zero_of_isAlgClosed`, `Polynomial.resultant_eq_zero_iff_exists_aeval_eq_zero`, `Polynomial.resultant_eq_zero_iff_exists_isRoot`.
- `Polynomial.norm_resultant_eq_norm_leadingCoeff_pow_mul_prod_norm_eval`, `Polynomial.norm_resultant_eq_prod_norm_eval`, `Polynomial.norm_map_resultant_eq_prod_norm_eval`, `Polynomial.abs_resultant_int_eq_abs_leadingCoeff_pow_mul_prod_norm_eval`, `Polynomial.abs_resultant_int_eq_prod_norm_eval`.
- `Polynomial.map_resultant_eq_zero_of_common_root`, `Polynomial.prime_dvd_resultant_of_common_root`, `Polynomial.prime_dvd_resultant_of_exists_aeval_eq_zero`, `Polynomial.prime_dvd_resultant_iff_exists_aeval_eq_zero_of_not_dvd_leadingCoeff`.
- `Polynomial.prime_three_dvd_resultant_witness`, `Polynomial.not_prime_dvd_resultant_C_two`, `Polynomial.not_resultant_zero_zero_eq_zero`, `Polynomial.prime_two_dvd_resultant_without_affine_root`, `Polynomial.abs_resultant_int_poisson_witness`.

**Literature-linked results**

- *theorem, exact match* — Resultant vanishing iff common root in algebraic closure, Poisson product formula for |Res(f, g)|, and prime divisibility of integer resultants. (5 declarations; Gelfand, Kapranov & Zelevinsky 1994; Cox, Little & O'Shea 2007; Lang 2002)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Polynomial Multiplicity Interpolation and Matrix Row-Blend Determinant Identities

`PaperLib.RingTheory.Polynomial.MultiplicityInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/MultiplicityInterpolation.lean) · 14 public theorems · 3 definitions · 426 lines

This module establishes two general algebraic tools for characteristic polynomials and power-series minor expansions:

1. **Multiplicity-aware Hermite–Lagrange partial-fraction interpolation** (`Polynomial.prodRootPow`, `Polynomial.lagrangeHatFactor`, `Polynomial.exists_multiplicityInterpolation`, `Polynomial.multiplicityInterpolation_unique`): over any field `K`, given a finite index set `s`, pairwise distinct roots `r : ι → K` on `s`, and positive multiplicities `m : ι → ℕ` on `s`, every polynomial `c ∈ K[X]` decomposes uniquely as `c = ∑_{k ∈ s} A_k * ∏_{j ∈ s \ {k}} (X - C (r j))^{m j} + h * ∏_{j ∈ s} (X - C (r j))^{m j}` with `A_k = 0` outside `s` and `(A_k).degree < m k` for `k ∈ s`.
2. **Matrix sum determinant row-blend expansion and vanishing-row root divisibility** (`Matrix.rowBlend`, `Matrix.det_add_eq_sum_rowBlend`, `Matrix.pow_X_sub_C_dvd_det_of_rows_eval_zero`): over any commutative ring `R`, the determinant `det (A + B)` equals the sum over all row subsets `S` of `det (rowBlend S A B)`, and if `Z` rows of a polynomial matrix `M : Matrix ι ι R[X]` vanish at `u₀ ∈ R`, then `(X - C u₀) ^ Z.card` divides `M.det`.

**Main declarations**

- `Polynomial.prodRootPow`, `Polynomial.monic_prodRootPow`, `Polynomial.natDegree_prodRootPow`.
- `Polynomial.lagrangeHatFactor`, `Polynomial.lagrangeHatFactor_mul_pow_eq`, `Polynomial.isCoprime_lagrangeHatFactor`.
- `Polynomial.exists_multiplicityInterpolation`, `Polynomial.multiplicityInterpolation_unique`, `Polynomial.existsUnique_multiplicityInterpolation`.
- `Matrix.rowBlend`, `Matrix.det_add_eq_sum_rowBlend`, `Matrix.pow_X_sub_C_dvd_det_of_rows_eval_zero`.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of Hermite–Lagrange interpolation with multiplicities and multilinearity row-blend determinant expansion. (4 declarations; Hermite 1878; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Hermite 1878](https://doi.org/10.1515/crelle-1878-18788405), *Sur la formule d'interpolation de Lagrange*


### Bilinear Composition, Bihomogeneous Laws, and Polarization of Quadratic Laws

`PaperLib.RingTheory.Polynomial.PolynomialLaw.Bilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/PolynomialLaw/Bilinear.lean) · 65 public theorems · 9 definitions · 1,015 lines

Pointwise evaluation of `B.baseChange₂ S` defines the `R`-trilinear bilinear composition `PaperLib.LinearMap.compPolynomialLaw₂ B f₁ f₂ : Q →ₚₗ[R] P`, which adds homogeneous degrees and factors as `B.toPolynomialLaw₂.comp (f₁.prod f₂)`. On `M₁ × M₂`, we define `(d₁, d₂)`-bihomogeneous polynomial laws (`PaperLib.PolynomialLaw.IsBihomogeneousOfDegree`), the submodule `PaperLib.PolynomialLaw.bihomogeneousSubmodule` inside `PolynomialLaw.homogeneousSubmodule`, and the classification equivalence `PaperLib.PolynomialLaw.bihomogeneousOneOneEquiv` identifying `(1, 1)`-bihomogeneous laws with `R`-bilinear maps.

**Main definitions**

- `PaperLib.LinearMap.compPolynomialLaw₂`, `PaperLib.LinearMap.compPolynomialLaw₂_def`, `PaperLib.LinearMap.toPolynomialLaw₂LinearMap`: bilinear composition of polynomial laws along an `R`-bilinear map and the `R`-linear embedding `B ↦ B.toPolynomialLaw₂`.
- `PaperLib.PolynomialLaw.IsBihomogeneousOfDegree`, `PaperLib.PolynomialLaw.bihomogeneousSubmodule`, `PaperLib.PolynomialLaw.IsBihomogeneousOfDegree.toBilinMap`, `PaperLib.PolynomialLaw.bihomogeneousOneOneEquiv`: `(d₁, d₂)`-bihomogeneous polynomial laws on `M₁ × M₂` and the canonical `R`-linear isomorphism between `R`-bilinear maps and `(1, 1)`-bihomogeneous laws.
- `PaperLib.PolynomialLaw.polarize`, `PaperLib.PolynomialLaw.IsHomogeneousOfDegree.polarBilin`, `PaperLib.PolynomialLaw.quadraticSymmBilinEquiv`: polarization of quadratic polynomial laws and the correspondence with symmetric bilinear maps when `2` is invertible.

**Main results**

- `PaperLib.LinearMap.compPolynomialLaw₂_eq_toPolynomialLaw₂_comp_prod`, `PaperLib.PolynomialLaw.IsHomogeneousOfDegree.compPolynomialLaw₂`, `PaperLib.LinearMap.toPolynomialLaw₂_zero`, `PaperLib.LinearMap.toPolynomialLaw₂_injective`: factorization, degree additivity, linearity, and injectivity of `B ↦ B.toPolynomialLaw₂`.
- `PaperLib.PolynomialLaw.bihomogeneousSubmodule_le_homogeneousSubmodule`, `PaperLib.LinearMap.isBihomogeneousOfDegree_toPolynomialLaw₂`, `PaperLib.PolynomialLaw.isBihomogeneousOfDegree_one_one_iff`: inclusion into total degree `d₁ + d₂` and classification of `(1, 1)`-bihomogeneous laws.
- `PaperLib.PolynomialLaw.IsHomogeneousOfDegree.isBihomogeneousOfDegree_polarize`, `PaperLib.PolynomialLaw.IsHomogeneousOfDegree.toFun_add_eq_add_baseChange_polarBilin`, `PaperLib.PolynomialLaw.IsHomogeneousOfDegree.baseChange_polarBilin_self`, `PaperLib.PolynomialLaw.IsHomogeneousOfDegree.eq_invOf_two_smul_compPolynomialLaw₂`, `PaperLib.PolynomialLaw.polarize_power_two_zmod_two`: universal polarization identities, reconstruction away from characteristic `2`, and vanishing of polarization on `ZMod 2`.

**Sources**: [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Polynomial $q$-Discriminants, Root-Product Formulas, and Trinomials

`PaperLib.RingTheory.Polynomial.QDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/QDiscriminant.lean) · 39 public theorems · 2 definitions · 1,380 lines

Flags: 1 formalization caveat

This module develops the characteristic-free theory of polynomial $q$-discriminants over commutative rings and fields, together with binomial resultant identities and the repaired trinomial $q$-discriminant formulas:

1. **$q$-Sylvester derivative matrix and $q$-discriminant**: `Polynomial.qSylvesterDeriv` replaces the ordinary derivative in `Polynomial.sylvesterDeriv` by `QAnalogue.polyQDeriv q f` and the bottom-right entry by `QAnalogue.qInt q n`, recovering `Polynomial.sylvesterDeriv` at $q = 1$. `Polynomial.qDiscr` is its signed determinant, satisfying `Polynomial.qDiscr_one`, `Polynomial.qDiscr_C`, base change, exact degree-one, quadratic, and cubic formulas, scaling `Polynomial.qDiscr_C_mul`, and the resultant identity `Polynomial.resultant_polyQDeriv`.
2. **Root-evaluation and division-free root-product formulas**: over any commutative ring, when $f = C(a) \prod_{i=0}^{n-1} (X - C(r_i))$ with $n \ge 1$, `f.leadingCoeff * f.qDiscr q` is expressed via evaluations of `QAnalogue.polyQDeriv q f` at $r_i$, and universally via `MvPolynomial` over `ℤ` we obtain the division-free product formula `a ^ (2 * n - 2) * ∏ i, ∏ j ∈ Finset.Ioi i, (r i - q * r j) * (q * r i - r j)` together with its field Laurent factorization and root-ratio vanishing criterion.
3. **Coprime binomial resultants and trinomial $q$-discriminants**: `Polynomial.resultant_binomial_coprime` computes `resultant (C c * X ^ m + C d) (C a * X ^ n + C b) m n` for coprime $m, n \ge 1$ universally over any commutative ring, and `Polynomial.qDiscr_trinomial_qInt`, `Polynomial.qDiscr_trinomial`, `Polynomial.qDiscr_trinomial_field`, and `Polynomial.qDiscr_trinomial_one_right` establish the repaired trinomial $q$-discriminant formulas alongside concrete benchmark specializations.

**Main declarations**

- `Polynomial.qSylvesterDeriv`, `Polynomial.qSylvesterDeriv_def`, `Polynomial.qSylvesterDeriv_one`, `Polynomial.qSylvesterDeriv_map_map`, `Polynomial.qSylvesterDeriv_updateRow`.
- `Polynomial.qDiscr`, `Polynomial.qDiscr_def`, `Polynomial.qDiscr_one`, `Polynomial.qDiscr_C`, `Polynomial.qDiscr_map_map`, `Polynomial.qDiscr_of_degree_eq_one`, `Polynomial.qDiscr_of_degree_eq_two`, `Polynomial.qDiscr_of_degree_eq_three`, `Polynomial.resultant_polyQDeriv`, `Polynomial.qDiscr_C_mul`.
- `Polynomial.qDiscr_prod_X_sub_C`, `Polynomial.leadingCoeff_mul_qDiscr_eq_prod_eval_polyQDeriv`, `Polynomial.qDiscr_eq_prod_roots`, `Polynomial.qDiscr_eq_q_pow_prod_field`, `Polynomial.qDiscr_eq_zero_iff_exists_root_ratio`.
- `Polynomial.resultant_binomial_coprime`, `Polynomial.resultant_trinomial_polyQDeriv`, `Polynomial.qDiscr_trinomial_qInt`, `Polynomial.qDiscr_trinomial`, `Polynomial.qDiscr_trinomial_field`, `Polynomial.qDiscr_trinomial_one_right`, `Polynomial.qDiscr_trinomial_three_two`, `Polynomial.qDiscr_trinomial_four_three`.

**Literature-linked results**

- *theorem, exact match* — Root-product formula, root-ratio vanishing criterion, and explicit trinomial q-discriminant formulas. (5 declarations; Ismail 2003)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Ismail 2003](https://doi.org/10.1016/s0196-8858(02)00547-x), *Difference equations and quantized discriminants for q-orthogonal polynomials*


### Quintessential Factorizations in Integer-Valued Polynomials

`PaperLib.RingTheory.Polynomial.Quintessential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/Quintessential.lean) · 15 public theorems · 0 definitions · 602 lines

Given a principal ideal domain `D` with fraction field `K` and a prime element `p : D`, this module develops the adic-valuation bridge between `IsDedekindDomain.HeightOneSpectrum` and prime powers in `D`, and proves the quintessential factorization theorem for integer-valued polynomials of the form `F = (∏ i : Fin q, f i) / p ^ e`, together with concrete `(ℤ, ℚ)` sharpness examples. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `IsDedekindDomain.HeightOneSpectrum.exists_irreducible_eq_ofIrreducible`: every height-one prime of a principal ideal domain arises from an irreducible element via `ofIrreducible`.
- `IsDedekindDomain.HeightOneSpectrum.intValuation_ofIrreducible_le_exp_iff`, `IsDedekindDomain.HeightOneSpectrum.exp_le_intValuation_ofIrreducible_iff`, `IsDedekindDomain.HeightOneSpectrum.intValuation_ofIrreducible_eq_exp_iff`, `IsDedekindDomain.HeightOneSpectrum.intValuation_ofIrreducible_eq_one_iff`, `IsDedekindDomain.HeightOneSpectrum.intValuation_ofIrreducible_self`, `IsDedekindDomain.HeightOneSpectrum.intValuation_ofIrreducible_pow`: exact dictionary between `(ofIrreducible hp).intValuation` and `p ^ n ∣ r` over a Dedekind decomposition domain.
- `Polynomial.quintessential_mem_intValued`, `Polynomial.quintessential_isImagePrimitive`, `Polynomial.quintessential_factorization_prod`, `Polynomial.quintessential_factorization_mul`, `Polynomial.quintessential_factorization_multiset`: quintessential factorization theorem in `intValued D K`.
- `Polynomial.fixedDivisorPoly_X_mul_X_sub_one`, `Polynomial.quintessential_ringChoose_X_two_witness`, and `Polynomial.not_quintessential_half_X_sq_add_three_mul_X`: positive and negative sharpness examples on `(ℤ, ℚ)`.

**Literature-linked results**

- *theorem, exact match* — Membership, image-primitivity, and uniqueness of factorizations of powers of quintessential integer-valued polynomials. (5 declarations; Frisch 2013; Frisch, Nakato & Rissner 2019; Nakato 2020)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Frisch 2013](https://doi.org/10.1007/s00605-013-0508-z), *A construction of integer-valued polynomials with prescribed sets of lengths of factorizations*; [Frisch, Nakato & Rissner 2019](https://doi.org/10.1016/j.jalgebra.2019.02.040), *Sets of lengths of factorizations of integer-valued polynomials on Dedekind domains with finite residue fields*; [Nakato 2020](https://doi.org/10.1080/00927872.2019.1705474), *Non-absolutely irreducible elements in the ring of integer-valued polynomials*


### Reciprocal Polynomials, Vieta Divisibility, and Homogeneous Symmetric Polynomials

`PaperLib.RingTheory.Polynomial.ReciprocalVieta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/ReciprocalVieta.lean) · 27 public theorems · 0 definitions · 1,496 lines

This module connects `PaperLib.Multiset.hsymm` and `Multiset.esymm` from `PaperLib.RingTheory.MvPolynomial.CompleteSymmetric` to univariate polynomials `R[X]` via `Polynomial.reflect`:

1. **Reciprocal polynomial generating relation**: for `P = C a₀ * (X_m.map (X - C ·)).prod` with `X_m.card = m`, the reciprocal polynomial `P.reflect m` viewed in `PowerSeries R` equals `PowerSeries.C a₀ * PowerSeries.mk (fun j ↦ (-1) ^ j * X_m.esymm j)`, and `((P.reflect m : R[X]) : PowerSeries R) * PowerSeries.mk (PaperLib.Multiset.hsymm X_m) =` `PowerSeries.C a₀`, with split-domain and field variants at `m = P.natDegree`.
2. **Formal-derivative formula**: over a field `F` of characteristic zero, `PaperLib.Multiset.hsymm P.roots n` for a nonzero split polynomial `P` is recovered from the `n`-th formal derivative at `0` of `∑ k ∈ Finset.Icc 1 n, (1 - C P.leadingCoeff⁻¹ * P.reflect P.natDegree) ^ k`.
3. **Generalized Vieta root-submultiset and divisibility characterization**: over any commutative ring `R`, divisibility of `P` (with `P.natDegree ≤ m`) by `Q = (J.map (X - C ·)).prod` (`J.card ≤ m`) and the explicit quotient expansion via `PaperLib.Multiset.hsymm J` are equivalent to vanishing of `c k = ∑ j ∈ Finset.range (k + 1), P.coeff (m - j) * PaperLib.Multiset.hsymm J (k - j)` for `m - J.card < k ≤ m`; over an integral domain with `P.roots.card = P.natDegree` (or `P.Splits`), this yields the 3-way `List.TFAE` equivalence with `J ≤ P.roots`.
4. **Coefficient-only monic divisibility criteria**: for any monic `Q : R[X]` of degree `n ≤ m` and `P : R[X]` with `P.natDegree ≤ m`, `Q ∣ P` is characterized directly in terms of the coefficients of `P` and `Q` in both ordered-composition and multinomial forms; counterexamples over `ℚ` and `ℤ` witness that monicity of `Q` cannot be dropped.
5. **Division of `X ^ (m + r)` and non-vanishing**: explicit quotient and remainder formulas for dividing `X ^ (m + r)` by `P = (X_m.map (X - C ·)).prod`, characterization of `P ∣ X ^ (m + r) - C s`, and non-divisibility of `X ^ (m + r)` whenever `X_m` has a nonzero element over an integral domain.
6. **Prescribed-coefficient monic multiple criterion**: characterization of monic degree-`N` multiples of `P` with prescribed coefficient set `D : Set R`.

**Main declarations**

- `PaperLib.Polynomial.reflect_eq_C_mul_mk_neg_one_pow_mul_esymm`, `PaperLib.Polynomial.reflect_mul_mk_hsymm_eq_C`, `PaperLib.Polynomial.reflect_natDegree_eq_C_mul_mk_neg_one_pow_mul_esymm`, `PaperLib.Polynomial.reflect_natDegree_mul_mk_hsymm_eq_C`, `PaperLib.Polynomial.reflect_natDegree_eq_C_mul_mk_neg_one_pow_mul_esymm_of_splits`, `PaperLib.Polynomial.reflect_natDegree_mul_mk_hsymm_eq_C_of_splits`
- `PaperLib.Polynomial.hsymm_roots_eq_sum_coeff_pow_reflect`, `PaperLib.Polynomial.hsymm_roots_eq_eval_zero_iterate_derivative`
- `PaperLib.Polynomial.prod_X_sub_C_dvd_and_eq_iff`, `PaperLib.Polynomial.prod_X_sub_C_dvd_iff_forall_sum_coeff_mul_hsymm_eq_zero`, `PaperLib.Polynomial.submultiset_roots_tfae`, `PaperLib.Polynomial.submultiset_roots_tfae_of_splits`
- `PaperLib.Polynomial.dvd_iff_forall_composition_eq_zero`, `PaperLib.Polynomial.dvd_iff_forall_multinomial_eq_zero`
- `PaperLib.Polynomial.prod_X_sub_C_mul_hsymm_quot`, `PaperLib.Polynomial.prod_X_sub_C_dvd_X_pow_sub_C_iff`, `PaperLib.Polynomial.not_forall_sum_coeff_mul_hsymm_eq_zero_of_exists_ne_zero`
- `PaperLib.Polynomial.prod_X_sub_C_dvd_monic_iff`, `PaperLib.Polynomial.exists_monic_mul_prod_X_sub_C_coeff_mem_iff`, `PaperLib.Polynomial.exists_monic_mul_prod_X_sub_C_coeff_mem_iff_fin`, `PaperLib.Polynomial.exists_monic_mul_coeff_mem_iff_of_splits`

**Literature-linked results**

- *theorem, close match* — Root-submultiset divisibility equivalences, complete-homogeneous quotient formula for dividing by ∏ (X − α), and characterization of divisibility of X^n − c. (7 declarations; Macdonald 1995; Stanley 1999; Lang 2002)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Image-Primitivity, Reduced Fractions, and Squarefree Denominators

`PaperLib.RingTheory.Polynomial.ReducedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/ReducedFraction.lean) · 37 public theorems · 2 definitions · 781 lines

Given an integral domain `D` with fraction field `K`, this module develops the bridge between irreducibility and image-primitivity in `Polynomial.intValued D K`, together with reduced fraction representations `f / b` (`f : D[X]`, `b : D`) and squarefree denominators:

1. **Irreducibility, powers, and image-primitivity (`\label{prop:poly-red-frac-img-prim}`)**: over any domain, divisors and powers of image-primitive elements remain image-primitive, and any image-primitive polynomial that is irreducible in `K[X]` is irreducible in `intValued D K`. Over a principal ideal domain `D`, every irreducible element `F : intValued D K` of positive degree is image-primitive (`Polynomial.Irreducible.isImagePrimitive_of_natDegree_pos`). Conversely, if `fixedDivisorPoly D f = Ideal.span {b}` with `b ≠ 0`, then `f / b` is image-primitive.
2. **Reduced fractions and squarefree denominators (`\label{def:poly-red-frac}`, `\label{thm:poly-red-frac-exists-uniq}`)**: the predicate `Polynomial.IsReducedFraction f b F` (allowing non-primitive numerators `f` for constant polynomials), degree preservation, fixed-divisor membership bridge, construction from primitive polynomials and closure under products and powers over UFDs, existence over ACCP domains (`WfDvdMonoid D`), uniqueness up to associates over UFDs (`Polynomial.IsReducedFraction.associated_of_isReducedFraction`), invariance of reduced fractions and degree under `Associated` in `intValued D K`, primitivity of reduced numerators for image-primitive and positive-degree irreducible elements, and `Polynomial.HasSquarefreeDenom` with positive and negative `(ℤ, ℚ)` benchmark witnesses.

**Main declarations**

- `Polynomial.Irreducible.isImagePrimitive_of_natDegree_pos`, `Polynomial.IsImagePrimitive.of_dvd`, `Polynomial.isImagePrimitive_pow`, `Polynomial.isImagePrimitive_of_fixedDivisorPoly_eq_span_singleton`, `Polynomial.irreducible_of_isImagePrimitive_of_irreducible_map`: image-primitivity criteria.
- `Polynomial.IsReducedFraction`, `Polynomial.isReducedFraction_def`, `Polynomial.isReducedFraction_iff`, `Polynomial.IsReducedFraction.of_isPrimitive`, `Polynomial.IsReducedFraction.toIntValuedAlgHom`, `Polynomial.IsReducedFraction.mul`, `Polynomial.IsReducedFraction.pow`, `Polynomial.IsReducedFraction.finset_prod`, `Polynomial.IsReducedFraction.multiset_prod`, `Polynomial.exists_isReducedFraction`, `Polynomial.IsReducedFraction.associated_of_isReducedFraction`, `Polynomial.IsReducedFraction.isPrimitive_of_irreducible_of_natDegree_pos`, `Polynomial.IsReducedFraction.isPrimitive_of_isImagePrimitive`, `Polynomial.IsReducedFraction.associated_of_associated_intValued`, `Polynomial.associated_intValued_of_associated_isReducedFraction`, `Polynomial.natDegree_eq_of_associated_intValued`: reduced fraction API over ACCP domains and UFDs.
- `Polynomial.HasSquarefreeDenom`, `Polynomial.hasSquarefreeDenom_def`, `Polynomial.hasSquarefreeDenom_iff`, `Polynomial.IsReducedFraction.hasSquarefreeDenom_iff`, `Polynomial.HasSquarefreeDenom.squarefree_of_isReducedFraction`, `Polynomial.hasSquarefreeDenom_two_rat`, `Polynomial.hasSquarefreeDenom_ringChoose_two_rat`, `Polynomial.not_hasSquarefreeDenom_X_div_four_rat`: squarefree denominators and `(ℤ, ℚ)` benchmark witnesses.

**Literature-linked results**

- *theorem, exact match* — Existence of reduced fractions, primitivity from image-primitivity, associate correspondence, and squarefree denominator transfer. (4 declarations; Cahen & Chabert 1997; Nakato 2020)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Nakato 2020](https://doi.org/10.1080/00927872.2019.1705474), *Non-absolutely irreducible elements in the ring of integer-valued polynomials*


### Modulo-$h$ Polynomial Sections and Expansion Divisibility

`PaperLib.RingTheory.Polynomial.Sections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/Sections.lean) · 26 public theorems · 1 definitions · 366 lines

Given a polynomial $p(X) = \sum_k a_k X^k \in R[X]$ over a semiring $R$, a modulus $h \in \mathbb{N}$, and a residue index $s \in \mathbb{N}$, the $(h, s)$-section polynomial `PaperLib.Polynomial.sectionPoly p h s` collects the coefficients of $p$ in the arithmetic progression $q h + s$: $$ \mathcal{P}_{h,s}(X) = \sum_{q = 0}^{\lfloor \deg p / h \rfloor} a_{q h + s} X^q \qquad (h > 0), $$ with the convention $\mathcal{P}_{0,s} = 0$. Over a commutative semiring $R$, every polynomial admits a unique decomposition $$ p(X) = \sum_{s = 0}^{h - 1} X^s \, \mathcal{P}_{h,s}(X^h) $$ into $h$ sections expanded by `Polynomial.expand R h`, and `expand R h g = g.comp (X ^ h)` divides `p` if and only if `g` divides every section `sectionPoly p h s` for `0 ≤ s < h`.

**Main declarations**

- `PaperLib.Polynomial.sectionPoly`: the $(h, s)$-section polynomial extracting coefficients at exponents `q * h + s`.
- `PaperLib.Polynomial.coeff_sectionPoly`: coefficient formula `(sectionPoly p h s).coeff q = p.coeff (q * h + s)` for `0 < h`.
- `PaperLib.Polynomial.sectionPoly_eq_sum_sub`: finite-sum expression up to `(m - s) / h` whenever `p.natDegree ≤ m` and `0 < h`.
- `PaperLib.Polynomial.natDegree_sectionPoly_le` and `PaperLib.Polynomial.natDegree_sectionPoly_eq_of_dvd`: sharp upper bound `(sectionPoly p h s).natDegree ≤ (p.natDegree - s) / h` and equality when `h ∣ p.natDegree - s`.
- `PaperLib.Polynomial.sum_X_pow_mul_expand_sectionPoly_eq`: reconstruction identity `∑ s ∈ Finset.range h, X ^ s * expand R h (sectionPoly p h s) = p`.
- `PaperLib.Polynomial.sectionPoly_sum_X_pow_mul_expand`, `PaperLib.Polynomial.sum_X_pow_mul_expand_inj`, and `PaperLib.Polynomial.eq_zero_of_sum_X_pow_mul_expand_eq_zero`: disjoint-support projection and uniqueness of section decompositions.
- `PaperLib.Polynomial.sectionPoly_expand_mul`: `R[X]`-linearity with respect to `expand R h g`.
- `PaperLib.Polynomial.expand_dvd_iff_forall_dvd_sectionPoly` and `PaperLib.Polynomial.comp_X_pow_dvd_iff_forall_dvd_sectionPoly`: the $h$-section divisibility criterion over any commutative semiring `R`.

**Literature-linked results**

- *theorem, close match* — Unique decomposition of a polynomial into modulo-h sections and equivalence g(X^h) ∣ p(X) iff g(X) divides every section p_s(X). (4 declarations; Lang 2002; Stanley 1999)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*


### Squarefree Denominator Criterion for Absolute Irreducibility in `Int(D)`

`PaperLib.RingTheory.Polynomial.SquarefreeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/SquarefreeBound.lean) · 10 public theorems · 2 definitions · 1,229 lines

Given a principal ideal domain `D` with fraction field `K`, this module proves the cubic unique factorization criterion for squarefree denominators: every irreducible integer-valued polynomial `F : intValued D K` having a squarefree denominator over `D` such that `F ^ 3` admits a unique irreducible factorization is an absolutely irreducible atom in `intValued D K`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Polynomial.isAbsolutelyIrreducibleAtom_of_hasSquarefreeDenom_of_cube`: cubic unique factorization criterion for squarefree denominators over a PID.
- `Polynomial.irreducible_ringChoose_X_two_intValued`, `Polynomial.hasUniqueIrreducibleFactorization_ringChoose_X_two_cube`, `Polynomial.isAbsolutelyIrreducibleAtom_ringChoose_X_two`: positive `(ℤ, ℚ)` witness.
- `Polynomial.half_X_mul_X_sq_add_three_mem_intValued`, `Polynomial.irreducible_half_X_mul_X_sq_add_three`, `Polynomial.hasSquarefreeDenom_half_X_mul_X_sq_add_three`, `Polynomial.not_hasUniqueIrreducibleFactorization_half_X_mul_X_sq_add_three_sq`, `Polynomial.not_hasUniqueIrreducibleFactorization_half_X_mul_X_sq_add_three_cube`, `Polynomial.not_isAbsolutelyIrreducibleAtom_half_X_mul_X_sq_add_three`: negative sharpness witness on `(ℤ, ℚ)`.

**Literature-linked results**

- *theorem, exact match* — Absolute irreducibility from unique factorization of F³ when F has squarefree denominator, separating X(X−1)/2 from non-absolutely irreducible X(X²+3)/2. (4 declarations; Frisch, Nakato & Rissner 2022; Nakato 2020)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Frisch, Nakato & Rissner 2022](https://doi.org/10.1016/j.jalgebra.2022.03.006), *Split absolutely irreducible integer-valued polynomials over discrete valuation domains*; [Nakato 2020](https://doi.org/10.1080/00927872.2019.1705474), *Non-absolutely irreducible elements in the ring of integer-valued polynomials*


### Descending Subresultant Matrices and Polynomial Remainder Sequences

`PaperLib.RingTheory.Polynomial.Subresultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/Subresultant.lean) · 60 public theorems · 7 definitions · 905 lines

This module provides reusable Layer 3 infrastructure for descending-degree Sylvester and rectangular subresultant matrices over arbitrary semirings and commutative rings, an exact bridge to the ascending-degree Layer 2 subresultants of `TauCeti.RingTheory.Polynomial.Subresultant` and Layer 1 `Polynomial.resultant`, and canonical polynomial remainder sequences (PRSs) on `List R[X]`:

1. **Descending Sylvester and rectangular subresultant matrices**: `Polynomial.descSylvesterMatrix` arranges the $n$ shifts $X^{n - 1} f, \dots, f$ and $m$ shifts $X^{m - 1} g, \dots, g$ in descending degree order $m + n - 1, \dots, 0$; more generally, `Polynomial.descSubresultantMatrix f g m n j` is the $(m + n - j) \times (m + n - 2j)$ descending subresultant matrix, `Polynomial.descSubresultantMinorMatrix` extracts its square minors via `Polynomial.descSubresultantRowIndex`, and `Polynomial.descSubresultantPoly` assembles the $j$-th descending subresultant polynomial, with full specialization and scalar homogeneity APIs.
2. **Exact bridge to Layer 2 subresultants and Layer 1 resultant**: reversing both rows and columns by `Fin.revPerm` identifies `Polynomial.subresultantCoeffMatrix` entry-for-entry with `Polynomial.descSubresultantMinorMatrix` (`Polynomial.subresultantCoeffMatrix_eq_submatrix_descSubresultantMinorMatrix`). Since conjugation by `Fin.revPerm` preserves determinants with sign $+1$, the minors, subresultant polynomials (for $j < \min(m, n)$), and Sylvester determinant match `Polynomial.subresultantCoeff`, `Polynomial.subresultant`, and `Polynomial.resultant` on the nose (`Polynomial.det_descSubresultantMinorMatrix_eq_subresultantCoeff`, `Polynomial.descSubresultantPoly_eq_subresultant`, `Polynomial.det_descSylvesterMatrix_eq_resultant`), transferring the GCD degree nonvanishing and below-GCD vanishing criteria (`Polynomial.coeff_descSubresultantPoly_natDegree_gcd_ne_zero`, `Polynomial.descSubresultantPoly_eq_zero_of_lt_natDegree_gcd`).
3. **Canonical polynomial remainder sequences**: `Polynomial.IsRemainderSeq` and `Polynomial.IsCompleteRemainderSeq` encode pseudo-remainder sequences on `List R[X]` governed by nonzero scalar rules `List (R × R)` over any semiring `R`. Over an integral domain `R` with fraction field `FractionRing R`, common divisors are invariant along every step, the GCD of the initial pair is associated to the GCD of the final pair (`Polynomial.IsRemainderSeq.associated_gcd_first_last`), the last entry is associated to the GCD iff it divides the penultimate entry (`Polynomial.IsRemainderSeq.associated_last_gcd_iff_dvd_penult`), and complete sequences certify coprimality over `FractionRing R` (`Polynomial.IsCompleteRemainderSeq.associated_gcd_one`), together with positive and negative witnesses on `ℤ[X]`.

**Main declarations**

- `Polynomial.descSylvesterMatrix`, `Polynomial.descSylvesterMatrix_def`, `Polynomial.descSylvesterMatrix_apply`, `Polynomial.descSylvesterMatrix_map`.
- `Polynomial.descSubresultantMatrix`, `Polynomial.descSubresultantMatrix_def`, `Polynomial.descSubresultantMatrix_apply`, `Polynomial.descSubresultantMatrix_zero`, `Polynomial.descSubresultantMatrix_map`.
- `Polynomial.descSubresultantRowIndex`, `Polynomial.descSubresultantMinorMatrix`, `Polynomial.det_descSubresultantMinorMatrix_map`, `Polynomial.det_descSubresultantMinorMatrix_C_mul_left`, `Polynomial.det_descSubresultantMinorMatrix_C_mul_right`, `Polynomial.det_descSubresultantMinorMatrix_C_mul`.
- `Polynomial.descSubresultantPoly`, `Polynomial.coeff_descSubresultantPoly`, `Polynomial.natDegree_descSubresultantPoly_le`, `Polynomial.descSubresultantPoly_map`, `Polynomial.descSubresultantPoly_C_mul_left`, `Polynomial.descSubresultantPoly_C_mul_right`, `Polynomial.descSubresultantPoly_C_mul`.
- `Polynomial.subresultantCoeffMatrix_eq_submatrix_descSubresultantMinorMatrix`, `Polynomial.det_descSubresultantMinorMatrix_eq_subresultantCoeff`, `Polynomial.det_descSubresultantMinorMatrix_self_eq_psc`, `Polynomial.descSubresultantPoly_eq_subresultant`, `Polynomial.det_descSylvesterMatrix_eq_resultant`, `Polynomial.descSubresultantPoly_eq_zero_of_lt_natDegree_commonDivisor`, `Polynomial.coeff_descSubresultantPoly_natDegree_gcd_ne_zero`, `Polynomial.descSubresultantPoly_eq_zero_of_lt_natDegree_gcd`.
- `Polynomial.IsRemainderSeq`, `Polynomial.IsCompleteRemainderSeq`, `Polynomial.IsRemainderSeq.common_dvd_step_iff`, `Polynomial.IsRemainderSeq.common_dvd_first_second_iff_penult_last`, `Polynomial.IsRemainderSeq.associated_gcd_first_last`, `Polynomial.IsRemainderSeq.associated_last_gcd_iff_dvd_penult`, `Polynomial.IsCompleteRemainderSeq.associated_gcd_one`, `Polynomial.exists_isCompleteRemainderSeq_int`, `Polynomial.exists_not_isRemainderSeq_int`.

**Literature-linked results**

- *theorem, exact match* — Strict degree decrease and gcd invariance along polynomial remainder sequences. (3 declarations; Collins 1967; Brown & Traub 1971; Basu, Pollack & Roy 2006)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Collins 1967](https://doi.org/10.1145/321371.321381), *Subresultants and Reduced Polynomial Remainder Sequences*; [Brown & Traub 1971](https://doi.org/10.1145/321662.321665), *On Euclid's Algorithm and the Theory of Subresultants*


### Subset-Valued Polynomials and Integral Extensions

`PaperLib.RingTheory.Polynomial.SubsetValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/SubsetValued.lean) · 22 public theorems · 1 definitions · 719 lines

Given commutative rings `D`, `K`, `Ω` forming a scalar tower `D → K → Ω`, a `D`-subalgebra `A : Subalgebra D Ω`, and a subset `S : Set Ω`, this module defines the `D`-subalgebra `Polynomial.intValuedOn K A S : Subalgebra D K[X]` of polynomials `f : K[X]` whose evaluations `f.aeval s` lie in `A` for all `s ∈ S`.

**Main declarations**

- `Polynomial.intValuedOn`: the `D`-subalgebra of `K[X]` consisting of polynomials evaluating into `A` on `S`.
- `Polynomial.intValuedOn_def`, `Polynomial.mem_intValuedOn_iff`, `Polynomial.coe_intValuedOn`, `Polynomial.intValuedOn_antitone`, `Polynomial.intValuedOn_mono_right`, `Polynomial.intValuedOn_empty`, `Polynomial.intValuedOn_singleton`, `Polynomial.intValuedOn_union`, `Polynomial.intValuedOn_iUnion`, `Polynomial.map_mem_intValuedOn`, and `Polynomial.intValuedOn_self_eq_restrictScalars`: membership, lattice, scalar-pushforward, and `Polynomial.intValued` bridge API.
- `Polynomial.isFractionRing_intValuedOn`: `RatFunc K` is the fraction field of `intValuedOn K A S` when `IsFractionRing D K` and `S ⊆ A`.
- `Polynomial.intValuedOn_algEquiv_image` and `Polynomial.intValuedOn_galoisClosure`: invariance under `K`-algebra automorphisms of `Ω` and Galois-orbit closure for `integralClosure D Ω`.
- `Polynomial.isIntegrallyClosed_intValuedOn`: `intValuedOn F (integralClosure D Ω) S` is an integrally closed domain for any field `F`.
- `Polynomial.isIntegral_of_mem_intValuedOn_of_invariant` and `Polynomial.isIntegralClosure_intValuedOn`: for an algebraic extension `F / K` inside an algebraically closed field `Ω` and an `AlgEquiv K Ω`-invariant subset `S : Set Ω`, `intValuedOn F (integralClosure D Ω) S` is the integral closure of `intValuedOn K (integralClosure D Ω) S` in `RatFunc F`.
- `Polynomial.instNontrivialIntValuedOn`, `Polynomial.ringChoose_X_two_mem_intValuedOn_int`, `Polynomial.half_X_mem_intValuedOn_even`, and `Polynomial.half_X_notMem_intValuedOn_singleton_one`: `[Nontrivial]` instance and concrete positive and negative membership witnesses.

**Literature-linked results**

- *theorem, exact match* — Union decomposition, Galois-closure invariance, and integral-closure properties of subset-valued polynomial rings. (4 declarations; Cahen & Chabert 1997; Frisch 2012)

**Sources**: [Cahen & Chabert 1997](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Frisch 2012](https://doi.org/10.1016/j.jalgebra.2012.10.003), *Integer-valued polynomials on algebras*


### Truncated Polynomial Algebras, Coordinate Vectors, Shifts, and Unit Inversion

`PaperLib.RingTheory.Polynomial.TruncatedPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/TruncatedPolynomial/Basic.lean) · 99 public theorems · 14 definitions · 952 lines

Flags: 3 formalization caveats

Over an arbitrary commutative ring `R`, the truncated polynomial algebra $R[\varepsilon]/(\varepsilon^{n+1})$ is realized on the canonical Mathlib quotient carrier `PaperLib.TruncatedPolynomial R n := AdjoinRoot ((Polynomial.X : R[X]) ^ (n + 1))`. This provides automatic `CommRing`, `Algebra R`, and `IsLocalRing` (via `TauCeti.isLocalRing_adjoinRoot_X_pow`) structures together with a complete coordinate-vector, shift-operator, unit-inversion, product-algebra, and polynomial-evaluation API.

**Main declarations**

- `PaperLib.TruncatedPolynomial`, `PaperLib.TruncatedPolynomial.eps`, `PaperLib.TruncatedPolynomial.eps_pow_succ_eq_zero`, `PaperLib.TruncatedPolynomial.isNilpotent_eps`, `PaperLib.TruncatedPolynomial.eps_pow_eq_zero_of_lt`, `PaperLib.TruncatedPolynomial.mk_X_eq_eps`, `PaperLib.TruncatedPolynomial.mk_C_eq_algebraMap`, `PaperLib.TruncatedPolynomial.isLocalRing`, `PaperLib.TruncatedPolynomial.nontrivial`: canonical carrier, nilpotent generator $\varepsilon$, and locality/nontriviality bridges to `TauCeti` and `AdjoinRoot`.
- `PaperLib.TruncatedPolynomial.coeff`, `PaperLib.TruncatedPolynomial.coeffHom`, `PaperLib.TruncatedPolynomial.ofCoeff`, `PaperLib.TruncatedPolynomial.coeffVecEquiv`, `PaperLib.TruncatedPolynomial.coeff_mk_of_le`, `PaperLib.TruncatedPolynomial.coeff_of_lt`, `PaperLib.TruncatedPolynomial.eq_sum_coeff_mul_eps_pow`, `PaperLib.TruncatedPolynomial.ext`, `PaperLib.TruncatedPolynomial.ext_iff`, `PaperLib.TruncatedPolynomial.finrank_eq`: coefficient extraction, vector reconstruction, `R`-linear isomorphism with `Fin (n + 1) → R`, extensionality, and rank `n + 1`.
- `PaperLib.TruncatedPolynomial.coeff_zero`, `PaperLib.TruncatedPolynomial.coeff_one`, `PaperLib.TruncatedPolynomial.coeff_algebraMap`, `PaperLib.TruncatedPolynomial.coeff_eps`, `PaperLib.TruncatedPolynomial.coeff_eps_pow`, `PaperLib.TruncatedPolynomial.coeff_add`, `PaperLib.TruncatedPolynomial.coeff_sub`, `PaperLib.TruncatedPolynomial.coeff_neg`, `PaperLib.TruncatedPolynomial.coeff_smul`, `PaperLib.TruncatedPolynomial.coeff_mul_of_le`, `PaperLib.TruncatedPolynomial.coeff_mul_eq_sum_range`: `@[simp, grind =]` coordinate-extraction API and Cauchy multiplication formulas.
- `PaperLib.TruncatedPolynomial.truncMap`, `PaperLib.TruncatedPolynomial.coeff_truncMap`: canonical truncation projection $R[\varepsilon]/(\varepsilon^{n+1}) \to_R R[\varepsilon]/(\varepsilon^{m+1})$ for `m ≤ n`.
- `PaperLib.TruncatedPolynomial.rightShift`, `PaperLib.TruncatedPolynomial.leftShift`, `PaperLib.TruncatedPolynomial.leftShift_rightShift_eq`, `PaperLib.TruncatedPolynomial.rightShift_leftShift_eq_iff`: nilpotent right shift by $\varepsilon^k$ and truncated left shift on coordinate vectors.
- `PaperLib.TruncatedPolynomial.invCoeffAux`, `PaperLib.TruncatedPolynomial.invOfUnit`, `PaperLib.TruncatedPolynomial.divOfUnit`, `PaperLib.TruncatedPolynomial.mul_invOfUnit_eq_one`, `PaperLib.TruncatedPolynomial.invOfUnit_mul_eq_one`, `PaperLib.TruncatedPolynomial.isUnit_iff_isUnit_coeff_zero`, `PaperLib.TruncatedPolynomial.divOfUnit_mul_eq`, `PaperLib.TruncatedPolynomial.coeff_invOfUnit_zero`, `PaperLib.TruncatedPolynomial.coeff_invOfUnit_succ`: constructive recursive unit inversion and division modulo $X^{n+1}$.
- `PaperLib.TruncatedPolynomial.piAlgEquiv`: canonical `R`-algebra isomorphism `(ι → TruncatedPolynomial R n) ≃ₐ[R] TruncatedPolynomial (ι → R) n`.
- `PaperLib.TruncatedPolynomial.eval`, `PaperLib.TruncatedPolynomial.eval_mul_mod`: finite polynomial evaluation at `t : R` and multiplicativity modulo $t^{n+1}$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Power-Series Truncation and Hahn Series Embeddings

`PaperLib.RingTheory.Polynomial.TruncatedPolynomial.PowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/TruncatedPolynomial/PowerSeries.lean) · 32 public theorems · 5 definitions · 446 lines

This module connects `PaperLib.TruncatedPolynomial R n` (`R[ε]/(ε^(n+1))`) to formal power series, Hahn series, and finite-support Laurent group algebras:

1. **Power-series truncation quotient homomorphism**: `PaperLib.TruncatedPolynomial.truncQuotHom` lifts `PowerSeries.trunc (n + 1)` to a surjective `R`-algebra homomorphism `R⟦X⟧ →ₐ[R] TruncatedPolynomial R n` with kernel `Ideal.span {(PowerSeries.X) ^ (n + 1)}`, bridged to `PowerSeries.trunc_eq_zero_iff_le_order` and `PowerSeries.aeval_trunc_eq_aeval_of_pow_eq_zero`.
2. **Hahn series embeddings**: `PaperLib.TruncatedPolynomial.toHahnSeries` and `PaperLib.TruncatedPolynomial.toRealHahnSeries` embed `TruncatedPolynomial R n` and `TruncatedPolynomial ℝ n` `R`-linearly and injectively into `HahnSeries ℕ R` and `HahnSeries ℝ ℝ`; `PaperLib.TruncatedPolynomial.negExponentAlgEquiv` gives the finite-support order-reversing exponent-negation automorphism on `AddMonoidAlgebra R Γ` paired with the `R`-algebra embedding `PaperLib.TruncatedPolynomial.addMonoidAlgebraToHahnSeries` into `HahnSeries Γ R` (capturing the infinite element $\omega = \varepsilon^{-1}$).

**Main declarations**

- `PaperLib.TruncatedPolynomial.truncQuotHom`, `PaperLib.TruncatedPolynomial.coeff_truncQuotHom`, `PaperLib.TruncatedPolynomial.truncQuotHom_X`, `PaperLib.TruncatedPolynomial.truncQuotHom_eq_zero_iff_le_order`, `PaperLib.TruncatedPolynomial.ker_truncQuotHom`, `PaperLib.TruncatedPolynomial.surjective_truncQuotHom`, `PaperLib.TruncatedPolynomial.truncMap_comp_truncQuotHom`.
- `PaperLib.TruncatedPolynomial.toHahnSeries`, `PaperLib.TruncatedPolynomial.coeff_toHahnSeries`, `PaperLib.TruncatedPolynomial.toHahnSeries_injective`.
- `PaperLib.TruncatedPolynomial.toRealHahnSeries`, `PaperLib.TruncatedPolynomial.coeff_toRealHahnSeries`, `PaperLib.TruncatedPolynomial.toRealHahnSeries_injective`.
- `PaperLib.TruncatedPolynomial.negExponentAlgEquiv`, `PaperLib.TruncatedPolynomial.coeff_negExponentAlgEquiv`, `PaperLib.TruncatedPolynomial.negExponentAlgEquiv_single`, `PaperLib.TruncatedPolynomial.addMonoidAlgebraToHahnSeries`, `PaperLib.TruncatedPolynomial.coeff_addMonoidAlgebraToHahnSeries`, `PaperLib.TruncatedPolynomial.addMonoidAlgebraToHahnSeries_single_mul_negExponent`, `PaperLib.TruncatedPolynomial.orderTop_addMonoidAlgebraToHahnSeries_negExponent`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Weighted and Graded Degree Bounds for Sylvester Resultants

`PaperLib.RingTheory.Polynomial.WeightedResultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Polynomial/WeightedResultant.lean) · 6 public theorems · 0 definitions · 399 lines

This module develops weighted and graded degree bounds for `Polynomial.resultant` over filtered and multivariate polynomial rings, together with bounded-degree common-root vanishing, an explicit $3 \times 3$ linear–quadratic Sylvester determinant formula, and complex root-count corollaries:

1. **Weighted Sylvester degree bound**: over any commutative ring `A` equipped with an additive degree filtration `w : A → WithBot ℕ`, if `f, g : A[X]` satisfy `w (f.coeff i) + i ≤ D_f` and `w (g.coeff j) + j ≤ D_g`, then `w (f.resultant g m n) + m * n ≤ m * D_g + n * D_f`.
2. **Bivariate and multivariate specializations**: specializing to `Polynomial.natDegree` on `k[Y]` and `MvPolynomial.totalDegree` on `MvPolynomial σ k` yields `deg (f.resultant g m n) ≤ m * D_g + n * D_f - m * n`.
3. **Common-root vanishing, linear–quadratic formula, and complex root counts**: bounded-degree modular common-root vanishing, the closed-form $3 \times 3$ resultant of a linear and quadratic polynomial, and distinct complex root counts when `f.discr ≠ 0`.

**Main results**

- `Polynomial.degree_resultant_le`, `Polynomial.natDegree_resultant_le`, `Polynomial.totalDegree_resultant_le`: weighted, bivariate, and multivariate degree bounds for `Polynomial.resultant`.
- `Polynomial.map_resultant_eq_zero_of_common_root_le`: modular common-root vanishing for bounded-degree Sylvester resultants.
- `Polynomial.resultant_linear_quadratic`: closed-form $3 \times 3$ resultant of `a₁ * X + a₀` and `b₂ * X ^ 2 + b₁ * X + b₀`.
- `Polynomial.card_toFinset_roots_complex_of_discr_ne_zero`: `d` distinct complex roots for a real polynomial of positive degree `d` with nonvanishing discriminant.

**Literature-linked results**

- *theorem, exact match* — Weighted/total-degree bounds for polynomial resultants and nonvanishing-discriminant complex root count. (6 declarations; Gelfand, Kapranov & Zelevinsky 1994; Cox, Little & O'Shea 2007)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*


