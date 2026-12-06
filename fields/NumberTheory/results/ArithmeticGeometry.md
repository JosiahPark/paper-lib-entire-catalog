# Arithmetic Geometry

Area `PaperLib.NumberTheory.ArithmeticGeometry` of DeepMind's PaperLib: 12 modules, 555 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AxKatz/Basic` | 24 | Ax–Katz Combinatorial Weight Bounds and Teichmüller–Fourier Expansion |
| `AxKatz/Congruence` | 10 | The Ax–Katz Congruence Theorem and Affine-Scheme Specialization |
| `AxKatz/Sharpness` | 2 | Sharpness of the Ax–Katz Congruence Exponent |
| `BrauerManin` | 72 | Azumaya–Brauer Point Evaluation and the Global Brauer–Manin Obstruction |
| `CartierManin` | 17 | Superelliptic Cartier--Manin Matrices and Binomial Congruences |
| `DiagonalHypersurface` | 35 | Diagonal Hypersurface Character Sums, Gauss--Jacobi Formulas, and Weil Bounds |
| `DynamicalBelyi/Basic` | 98 | Dynamical Belyi Types and Normalized Padé–Jacobi Belyi Maps |
| `DynamicalBelyi/Discriminant` | 56 | Discriminants and Iterates of Normalized Dynamical Belyi Maps |
| `DynamicalBelyi/Reduction` | 76 | Primitive Integer Models and Modulo-$p$ Reduction of Dynamical Belyi Maps |
| `HasseWeilZeta` | 67 | Hasse–Weil Zeta Series, Closed-Point Euler Products, and Cellular Rationality |
| `MordellWeilSieve` | 56 | The Mordell–Weil Sieve on Commutative Group Quotients |
| `SingularCharSum` | 42 | Projective Subschemes, Singular Dimension, and Homogeneous Character-Sum Ratios |

### Ax–Katz Combinatorial Weight Bounds and Teichmüller–Fourier Expansion

`PaperLib.NumberTheory.ArithmeticGeometry.AxKatz.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/AxKatz/Basic.lean) · 24 public theorems · 3 definitions · 431 lines

Flags: 2 formalization caveats

Combinatorial foundations for the Moreno–Moreno proof of the Ax–Katz theorem over finite fields of cardinality `q = p ^ f`: the Ax–Katz exponent `μ_AK(n, S, D)`, the positive modulo-`m` representative `posModRep`, cyclic Frobenius digit-sum shifts, the combinatorial weight bound, and the Fourier–Teichmüller additive character expansion with Stickelberger ideal-power bounds.

**Main declarations**

- `Nat.axKatzExponent`, `Nat.posModRep`, `Nat.pow_sub_one_mul_sum_digits_eq`, `Nat.axKatz_combinatorial_weight_bound`
- `MulChar.teichmullerFourierCoeff`, `MulChar.teichmullerFourierCoeff_def`, `MulChar.teichmullerFourierCoeff_zero`, `MulChar.teichmullerFourierCoeff_of_pos_of_lt`, `MulChar.teichmullerFourierCoeff_of_le`, `MulChar.card_sub_one_mul_addChar_eq_sum_teichmullerFourierCoeff`, `MulChar.teichmullerFourierCoeff_mem_pow`

**Literature-linked results**

- *theorem, exact match* — Proves cyclic Frobenius base-p digit-sum identities, the Moreno-Moreno combinatorial weight bound, and Teichmuller-Fourier Gauss-sum expansions with Stickelberger ideal-power divisibility. (24 declarations; Moreno & Moreno 1995; Katz 1971; Ax 1964)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Ax 1964](https://doi.org/10.2307/2373163), *Zeroes of Polynomials Over Finite Fields*; [Katz 1971](https://doi.org/10.2307/2373389), *On a Theorem of Ax*; [Moreno & Moreno 1995](https://doi.org/10.2307/2375042), *Improvements of the Chevalley-Warning and the Ax-Katz Theorems*


### The Ax–Katz Congruence Theorem and Affine-Scheme Specialization

`PaperLib.NumberTheory.ArithmeticGeometry.AxKatz.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/AxKatz/Congruence.lean) · 10 public theorems · 0 definitions · 498 lines

Using the combinatorial weight bound and Stickelberger–Teichmüller Fourier expansion from `PaperLib.NumberTheory.ArithmeticGeometry.AxKatz.Basic`, we prove Katz's `q ^ μ` congruence theorem for multivariate polynomial systems over a finite field `F` of cardinality `q = p ^ f`, together with Ax's single-polynomial theorem, Warning's divisibility and lower-bound theorems, and the affine-scheme specialization for `Spec (F[X_i] / (f_j))`.

**Main declarations**

- `MvPolynomial.card_pow_axKatzExponent_dvd_natCard_solutions_univ`, `MvPolynomial.card_pow_axKatzExponent_dvd_natCard_solutions`, `MvPolynomial.card_pow_axKatzExponent_dvd_card_solutions`, `MvPolynomial.card_pow_axKatzExponent_dvd_card_solutions_univ`
- `MvPolynomial.card_pow_axKatzExponent_dvd_solutions`, `MvPolynomial.card_pow_div_dvd_solutions`
- `MvPolynomial.card_dvd_natCard_solutions_of_sum_lt`, `MvPolynomial.card_le_natCard_solutions_of_sum_lt`, `MvPolynomial.card_le_natCard_solutions_of_constantCoeff_eq_zero`
- `MvPolynomial.natCard_pow_axKatzExponent_dvd_numberOfRationalPoints_spec_quotient`

**Literature-linked results**

- *theorem, exact match* — Proves Katz's q^mu congruence theorem for polynomial systems and affine schemes over finite fields together with Ax's single-polynomial theorem and Warning's divisibility and lower-bound theorems. (10 declarations; Katz 1971; Ax 1964; Moreno & Moreno 1995)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Katz 1971](https://doi.org/10.2307/2373389), *On a Theorem of Ax*; [Ax 1964](https://doi.org/10.2307/2373163), *Zeroes of Polynomials Over Finite Fields*; [Moreno & Moreno 1995](https://doi.org/10.2307/2375042), *Improvements of the Chevalley-Warning and the Ax-Katz Theorems*


### Sharpness of the Ax–Katz Congruence Exponent

`PaperLib.NumberTheory.ArithmeticGeometry.AxKatz.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/AxKatz/Sharpness.lean) · 2 public theorems · 0 definitions · 360 lines

We prove that the Ax–Katz `q`-adic congruence exponent `Nat.axKatzExponent n d d` is sharp across all finite fields `F` and all positive integers `(d, n)`: there always exists a polynomial `f : MvPolynomial (Fin n) F` of total degree `d` whose number of affine zeros over `F` is not divisible by `Fintype.card F ^ (Nat.axKatzExponent n d d + 1)`.

**Main declarations**

- `MvPolynomial.exists_totalDegree_eq_and_card_zero_eq_one`: restricted norm form of total degree `d` in `n ≤ d` variables over a finite field with a unique affine zero.
- `MvPolynomial.exists_totalDegree_eq_and_not_card_pow_succ_dvd`: sharpness of the Ax–Katz `q`-adic congruence exponent across all finite fields and positive integers `(d, n)`.

**Literature-linked results**

- *theorem, exact match* — Proves sharpness of the Ax-Katz q-adic congruence exponent across all finite fields and positive (d, n) via restricted finite-field norm forms and disjoint block-monomial hypersurfaces. (2 declarations; Ax 1964; Katz 1971; Moreno & Moreno 1995)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Ax 1964](https://doi.org/10.2307/2373163), *Zeroes of Polynomials Over Finite Fields*; [Katz 1971](https://doi.org/10.2307/2373389), *On a Theorem of Ax*; [Moreno & Moreno 1995](https://doi.org/10.2307/2375042), *Improvements of the Chevalley-Warning and the Ax-Katz Theorems*


### Azumaya–Brauer Point Evaluation and the Global Brauer–Manin Obstruction

`PaperLib.NumberTheory.ArithmeticGeometry.BrauerManin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/BrauerManin.lean) · 72 public theorems · 25 definitions · 1,021 lines

This module develops global Azumaya–Brauer evaluation pairings on rational points of schemes, establishes contravariant functoriality, scalar-extension compatibility, and constant-class invariance, proves Manin's global reciprocity theorem over number fields (`Δ_X(X(K)) ⊆ X(𝔸_K)^Br`), deduces the cohomological Brauer–Manin criterion for failures of the Hasse principle, and constructs explicit quaternion Azumaya algebras over commutative rings together with a concrete Brauer–Manin separation witness on `𝔾_{m, ℚ} = Spec ℚ[T; T⁻¹]`.

**Main declarations**

- `AzumayaBrauerGroup.baseChangeOfRingHom`, `AzumayaBrauerGroup.baseChangeOfRingHom_comp`, `AzumayaBrauerGroup.baseChangeOfRingHom_algebraMap`, `AzumayaBrauerGroup.pullbackHom`: ring-homomorphism functoriality and scheme pullback on `AzumayaBrauerGroup`.
- `AlgebraicGeometry.Scheme.Hom.constBrauerHom`, `AlgebraicGeometry.Scheme.Hom.RationalPoint.evalGlobalRingHom`, `AlgebraicGeometry.Scheme.Hom.RationalPoint.brauerEval`, `AlgebraicGeometry.Scheme.Hom.RationalPoint.brauerEval_pullbackHom`, `AlgebraicGeometry.Scheme.Hom.RationalPoint.brauerEval_extendScalars`, `AlgebraicGeometry.Scheme.Hom.RationalPoint.brauerEval_constBrauerHom`: constant-class pullback, global-section evaluation `Γ(X, ⊤) →+* L`, Azumaya–Brauer evaluation `Br_Az(Γ(X, ⊤)) →* Br(L)`, contravariant functoriality, and field-extension naturality.
- `AlgebraicGeometry.Scheme.Hom.LocalPointFamily`, `diagonalLocalPoint`, `localFiniteBrauerInv`, `localInfiniteBrauerInv`, `IsBrauerManinOrthogonal`, `orthogonalBrauerSubgroup`, `brauerManinSetOf`, `brauerManinSet`: everywhere-local point families, diagonal localization, local Hasse invariant evaluations, orthogonality subgroup, and Brauer–Manin sets.
- `AlgebraicGeometry.Scheme.Hom.diagonalLocalPoint_mem_brauerManinSet`, `AlgebraicGeometry.Scheme.Hom.range_diagonalLocalPoint_subset_brauerManinSet`, `AlgebraicGeometry.Scheme.Hom.isEmpty_rationalPoint_of_brauerManinSetOf_eq_empty`: Manin's global reciprocity law and the Hasse-principle obstruction criterion.
- `QuaternionAlgebra.isAzumaya_of_units`, `AzumayaAlg.quaternion`, `AzumayaBrauerGroup.quaternionClass`: Azumaya structure on `ℍ[R, a, b]` for `a, b : Rˣ` when `2` is invertible in `R`.
- `AlgebraicGeometry.ratGmHom`, `AlgebraicGeometry.ratGmQuatClass`, `AlgebraicGeometry.brauerEval_ratGmQuatClass`, `AlgebraicGeometry.diagonalLocalPoint_ratGmOne_mem_brauerManinSet`, `AlgebraicGeometry.ratGmTwistedLocalPoint_notMem_brauerManinSetOf`, `AlgebraicGeometry.not_isBrauerManinOrthogonal_ratGmTwistedLocalPoint`, `AlgebraicGeometry.brauerManinSet_ratGmHom_ne_univ`: explicit quaternion Brauer–Manin separation witness on `𝔾_{m, ℚ}`.

**Literature-linked results**

- *theorem, exact match* — Proves contravariant functoriality and field-extension naturality of Azumaya-Brauer evaluation, Manin's global reciprocity inclusion into the Brauer-Manin set over number fields, Hasse-principle obstruction criteria, and an explicit quaternion witness on G_{m, Q}. (72 declarations; Manin 1996; Sansuc 1981)

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Skorobogatov 2001](https://doi.org/10.1017/cbo9780511549588), *Torsors and Rational Points*; [Manin 1996](https://doi.org/10.1142/9789812830517_0009), *Le groupe de Brauer-Grothendieck en géométrie diophantienne*; [Sansuc 1981](https://doi.org/10.1515/crll.1981.327.12), *Groupe de Brauer et arithmétique des groupes algébriques linéaires sur un corps de nombres*


### Superelliptic Cartier--Manin Matrices and Binomial Congruences

`PaperLib.NumberTheory.ArithmeticGeometry.CartierManin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/CartierManin.lean) · 17 public theorems · 1 definitions · 1,111 lines

Explicit Cartier--Manin matrices for superelliptic curves over prime fields $\mathbb{F}_p$, together with three closed-form coefficient ratio theorems used in computing crystalline and Cartier actions on regular differentials:

1. **Superelliptic Cartier--Manin matrices**: `Polynomial.cartierManinMatrix` packages the $g \times g$ matrix $((f^m)_{(i+1)p - (j+1)})_{0 \le i, j < g}$ over `ZMod p`.
2. **Binomial even-genus hyperelliptic curves**: for even $g \ge 2$, prime $p \equiv 1 \pmod{4g}$, $m = (p - 1) / 2$, and $c \in \mathbb{F}_p^\times$, the Cartier--Manin matrix of $f(X) = X^{2g+1} + c X$ is diagonal and invertible, and the product of its even-index diagonal entries equals $c^{(p-1)/4}$ times the product of its odd-index diagonal entries.
3. **Genus-2 palindromic curves**: for a prime $p = 4m + 1$ and any $a \in \mathbb{F}_p$, the polynomial $f(X) = X^5 + (a - 7) X^3 + 4(3 - a) X$ satisfies $(f^{2m})_{4m} = (a - 3)^m (f^{2m})_{8m}$ in $\mathbb{F}_p$.
4. **Prime $p = 6m + 1$ binomial congruences and bielliptic Picard curves**: a factorial ratio congruence modulo $p = 6m + 1$, the resulting binomial product congruence, a Vandermonde--Taylor polynomial identity in $\mathbb{F}_p[X]$, and the bielliptic Picard coefficient ratio $(f^{4m})_{6m} = (16 c (a^2 - 4c))^m (f^{2m})_{6m}$ for $f(X) = X^4 + a X^2 + c$.

**Main declarations**

- `Polynomial.cartierManinMatrix`, `Polynomial.cartierManinMatrix_def`, `Polynomial.cartierManinMatrix_apply`: superelliptic Cartier--Manin matrix over `ZMod p`.
- `Polynomial.binomialHyperelliptic_pow_eq`, `Polynomial.cartierManinMatrix_binomial_eq_zero_of_ne`, `Polynomial.cartierManinMatrix_binomial_diag`, `Polynomial.det_cartierManinMatrix_binomial_ne_zero`, `Polynomial.cartierManinMatrix_binomial_even_odd_ratio`: diagonal structure, invertibility, and alternating diagonal product ratio for $f(X) = X^{2g+1} + c X$.
- `Polynomial.four_pow_eq_neg_one_pow_of_four_mul_add_one`, `Polynomial.coeff_palindromic_genus2_cartierManin`: palindromic genus-2 coefficient ratio for $p = 4m + 1$.
- `Polynomial.factorial_ratio_mod_six_mul_add_one`, `Polynomial.choose_mul_choose_congr_mod_six_mul_add_one`, `Polynomial.picard_vandermonde_taylor_poly_eq`, `Polynomial.coeff_bielliptic_picard_cartierManin`: prime $p = 6m + 1$ factorial/binomial congruences, Vandermonde--Taylor polynomial identity, and bielliptic Picard coefficient ratio.
- `Polynomial.cartierManinMatrix_binomial_p17_witness`, `Polynomial.coeff_palindromic_genus2_p5_witness`, `Polynomial.coeff_bielliptic_picard_p7_witness`, `Polynomial.coeff_bielliptic_picard_p13_witness`: concrete prime-field witnesses.

**Literature-linked results**

- *theorem, close match* — Proves explicit binomial and Vandermonde congruence closed forms and determinant/rank formulas for Cartier-Manin matrices of hyperelliptic and superelliptic curves over F_p. (17 declarations; Manin 1996; Bostan, Gaudry & Schost 2007; Harvey & Sutherland 2014; Miller 1972)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Manin 1996](https://doi.org/10.1142/9789812830517_0001), *The Hasse-Witt Matrix of an Algebraic Curve*; [Bostan, Gaudry & Schost 2007](https://doi.org/10.1137/s0097539704443793), *Linear Recurrences with Polynomial Coefficients and Application to Integer Factorization and Cartier-Manin Operator*; [Harvey & Sutherland 2014](https://doi.org/10.1112/s1461157014000187), *Computing Hasse-Witt matrices of hyperelliptic curves in average polynomial time*; [Miller 1972](https://doi.org/10.2140/pjm.1972.43.443), *The Hasse-Witt-matrix of special projective varieties*; [González 1997](https://doi.org/10.2748/tmj/1178225144), *Hasse-Witt matrices for the Fermat curves of prime degree*


### Diagonal Hypersurface Character Sums, Gauss--Jacobi Formulas, and Weil Bounds

`PaperLib.NumberTheory.ArithmeticGeometry.DiagonalHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/DiagonalHypersurface.lean) · 35 public theorems · 5 definitions · 940 lines

Affine and projective diagonal hypersurface solution counts over finite fields, nontrivial torsion character finsets, balanced zero-sum tuple enumeration, power-fiber character orthogonality, Weil's Gauss-sum formulas and archimedean error bounds, and the Fermat cubic curve over $\mathbb{F}_4$.

**Main declarations**

- `FiniteField.affineDiagonalCount`, `FiniteField.projDiagonalCount`: affine and projective counts.
- `MulChar.nontrivialTorsionFinset`, `MulChar.diagonalTupleFinset`, `MulChar.balancedDiagonalTupleFinset`, `Nat.balancedZeroSumCount`, `Nat.mul_balancedZeroSumCount_int`: character finsets and balanced zero-sum tuple closed form.
- `MulChar.card_nontrivialTorsionFinset`, `FiniteField.natCard_pow_eq_sum_nontrivialTorsionFinset`: torsion character cardinality and power-fiber orthogonality.
- `FiniteField.affineDiagonalCount_zero_eq`, `FiniteField.abs_affineDiagonalCount_zero_sub_le`, `FiniteField.affineDiagonalCount_ne_zero_eq`, `FiniteField.abs_affineDiagonalCount_ne_zero_sub_le_refined`, `FiniteField.abs_affineDiagonalCount_ne_zero_sub_le`: Weil's affine formulas and bounds.
- `FiniteField.card_sub_one_mul_projDiagonalCount`, `FiniteField.projDiagonalCount_eq`, `FiniteField.abs_projDiagonalCount_sub_geom_sum_le`, `FiniteField.abs_projDiagonalCount_sub_geom_sum_le_div`, `FiniteField.projDiagonalCount_eq_geom_sum_of_coprime`: projective Weil bounds and coprime case.
- `GaloisField.affineDiagonalCount_fermatCubic_f4`, `GaloisField.projDiagonalCount_fermatCubic_f4`, `GaloisField.abs_projDiagonalCount_fermatCubic_f4_sub`: Fermat cubic witness over $\mathbb{F}_4$.

**Literature-linked results**

- *theorem, exact match* — Proves power-fiber character orthogonality, Weil's Gauss-sum point-counting formulas, archimedean square-root error bounds for affine and projective diagonal hypersurfaces, and exact counts on the Fermat cubic over F_4. (35 declarations; Weil 1949; Katz 1988)

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1949](https://doi.org/10.1090/s0002-9904-1949-09219-4), *Numbers of solutions of equations in finite fields*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*


### Dynamical Belyi Types and Normalized Padé–Jacobi Belyi Maps

`PaperLib.NumberTheory.ArithmeticGeometry.DynamicalBelyi.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/DynamicalBelyi/Basic.lean) · 98 public theorems · 20 definitions · 1,449 lines

Flags: 3 formalization caveats

This module formalizes combinatorial Belyi types $(d; e_1, e_2, e_3)$, the genus-$0$ single-cycle Riemann–Hurwitz relation $2d + 1 = e_1 + e_2 + e_3$, abstract Belyi types $2 \le e_1 \le e_2 \le e_3 \le d$, explicit Padé–Jacobi polynomials (`PaperLib.Polynomial.padeJacobiQ` and `PaperLib.Polynomial.padeJacobiF1`), the canonical normalized Belyi rational map pair `(T.belyiP, T.belyiQ)` over $\mathbb{Q}[X]$ satisfying `T.belyiP = X ^ T.e₁ * T.belyiF1` and `T.belyiP - T.belyiQ = (X - 1) ^ T.e₂ * T.belyiF2`, its Wronskian differential identity, `Polynomial.IsRationalMapPair`, branch-point normalization on $\mathbb{P}^1$, uniqueness up to scalar over characteristic-$0$ fields, and explicit formulas for the polynomial and symmetric Belyi families.

**Main definitions**

- `PaperLib.BelyiType`, `PaperLib.BelyiType.IsGenusZeroSingleCycle`, `PaperLib.BelyiType.IsAbstractBelyiType`: combinatorial Belyi types, the genus-$0$ single-cycle condition, and ordered abstract Belyi types.
- `PaperLib.Polynomial.padeJacobiQ`, `PaperLib.Polynomial.padeJacobiF1`: explicit Padé–Jacobi polynomials over any commutative ring.
- `PaperLib.BelyiType.belyiF1`, `PaperLib.BelyiType.belyiF2`, `PaperLib.BelyiType.belyiP`, `PaperLib.BelyiType.belyiQ`, `PaperLib.BelyiType.belyiLeadCoeff`: normalized Belyi polynomials over $\mathbb{Q}[X]$ with $P(1) = Q(1) = 1$.
- `PaperLib.BelyiType.IsNormalizedBelyiPair`, `PaperLib.BelyiType.polynomialFamilyType`, `PaperLib.BelyiType.symmetricFamilyType`, `PaperLib.BelyiType.symmetricFamilyCoeff`: normalized Belyi pairs and explicit polynomial/symmetric dynamical Belyi families.

**Main results**

- `PaperLib.BelyiType.dvd_X_pow_mul_padeJacobiF1_sub_padeJacobiQ`, `PaperLib.BelyiType.wronskian_X_pow_mul_padeJacobiF1_padeJacobiQ`, `PaperLib.BelyiType.X_pow_mul_padeJacobiF1_sub_padeJacobiQ_eq`, `PaperLib.BelyiType.wronskian_belyiP_belyiQ`, `PaperLib.BelyiType.isRationalMapPair_belyiP_belyiQ`, `PaperLib.BelyiType.evalP1_belyi_zero`, `PaperLib.BelyiType.evalP1_belyi_one`, `PaperLib.BelyiType.evalP1_belyi_infty`: divisibility, Wronskian, and branch-point normalization.
- `PaperLib.BelyiType.IsNormalizedBelyiPair.eq_C_mul_belyiP`, `PaperLib.BelyiType.IsNormalizedBelyiPair.eq_C_mul_belyiQ`, `PaperLib.BelyiType.IsNormalizedBelyiPair.evalP1_eq`: uniqueness of normalized Belyi pairs.
- `PaperLib.BelyiType.belyiP_polynomialFamilyType`, `PaperLib.BelyiType.belyiLeadCoeff_polynomialFamilyType`, `PaperLib.BelyiType.evalP1_finite_symmetricFamilyType`: polynomial and symmetric family formulas.

**Literature-linked results**

- *theorem, close match* — Proves the explicit Padé-Jacobi identity P(X) - Q(X) = (X - 1)^(e_2) F_2(X), Wronskian non-vanishing and coprimality, uniqueness of normalized genus-zero single-cycle Belyi pairs over Q, and dynamical fixed-point properties on {0, 1, infty}. (97 declarations; Belyi 1980; Szegő 1939; Benedetto, Ingram, Jones et al. 2019)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Schneps 1994](https://doi.org/10.1017/cbo9780511569302), *The Grothendieck Theory of Dessins d'Enfants*; [Belyi 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*; [Szegő 1939](https://doi.org/10.1090/coll/023), *Orthogonal Polynomials*; [Benedetto, Ingram, Jones et al. 2019](https://doi.org/10.1090/bull/1665), *Current trends and open problems in arithmetic dynamics*


### Discriminants and Iterates of Normalized Dynamical Belyi Maps

`PaperLib.NumberTheory.ArithmeticGeometry.DynamicalBelyi.Discriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/DynamicalBelyi/Discriminant.lean) · 56 public theorems · 7 definitions · 872 lines

Flags: 1 formalization caveat

This module establishes the closed-form discriminant formula for rational and polynomial normalized dynamical Belyi maps, the root-product discriminant identities underlying the wreath-product sign criterion for arithmetic Galois groups, and the dehomogenized rational iterates and integer specialization polynomials of normalized dynamical Belyi maps.

**Main definitions**

- `PaperLib.BelyiType.belyiDiscrConst`, `PaperLib.BelyiType.belyiProductDiscrConst`: rational constants in the specialized discriminant and root-product discriminant formulas.
- `PaperLib.BelyiType.iterP`, `PaperLib.BelyiType.iterQ`, `PaperLib.BelyiType.iterPInt`, `PaperLib.BelyiType.iterQInt`, `PaperLib.BelyiType.specializedPolyInt`: dehomogenized rational and primitive integer iterates via `Polynomial.iterateP`/`Polynomial.iterateQ`, and affine specialization polynomials.

**Main results**

- `PaperLib.BelyiType.belyiDiscrConst_ne_zero`, `PaperLib.BelyiType.discr_belyiP_sub_C_mul_belyiQ`, `PaperLib.BelyiType.belyiDiscrConst_of_e₃_eq_d`, `PaperLib.BelyiType.discr_belyiP_sub_C`, `PaperLib.BelyiType.discr_belyiPInt_sub_C_mul_belyiQInt`: closed-form discriminant identities for rational, polynomial ($e_3 = d$), and primitive integer Belyi models.
- `PaperLib.BelyiType.prod_roots_eq_of_belyi_sub_C_mul_eq_prod`, `PaperLib.BelyiType.prod_one_sub_roots_eq_of_belyi_sub_C_mul_eq_prod`, `PaperLib.BelyiType.discr_mul_prod_discr_roots`, `PaperLib.BelyiType.isSquare_belyiProductDiscrConst_of_e₃_eq_d_of_odd`, `PaperLib.BelyiType.isSquare_belyiProductDiscrConst_symmetricFamilyType_of_odd`: Vieta root products, product discriminant formula, and odd-degree squareness for polynomial and symmetric families.
- `PaperLib.BelyiType.HasGoodMonomialReduction.map_iterPInt_and_iterQInt_mod`, `PaperLib.BelyiType.HasGoodMonomialReduction.map_iterPInt_mod`, `PaperLib.BelyiType.HasGoodMonomialReduction.map_iterQInt_mod`, `PaperLib.BelyiType.aeval_specializedPolyInt_eq_zero_iff`: mod-$p$ monomial iterate formulas and affine preimage characterization of `PaperLib.BelyiType.specializedPolyInt`.

**Literature-linked results**

- *theorem, close match* — Proves closed-form discriminant formulas for P(X) - t Q(X), squareness criteria for product discriminant constants in odd degree, coprimality and ramification invariance of n-fold iterates, and compatibility with good monomial reduction. (56 declarations; Beckmann 1991; Boston & Jones 2007; Belyi 1980)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Beckmann 1991](https://doi.org/10.1515/crll.1991.419.27), *On extensions of number fields obtained by specializing branched coverings*; [Boston & Jones 2007](https://doi.org/10.1007/s10711-006-9113-9), *Arboreal Galois representations*; [Belyi 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*


### Primitive Integer Models and Modulo-$p$ Reduction of Dynamical Belyi Maps

`PaperLib.NumberTheory.ArithmeticGeometry.DynamicalBelyi.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/DynamicalBelyi/Reduction.lean) · 76 public theorems · 23 definitions · 1,113 lines

Flags: 4 formalization caveats

This module constructs the canonical primitive integer model `(T.belyiPInt, T.belyiQInt)` over $\mathbb{Z}[X]$ of a normalized dynamical Belyi map of type `T`, defines its modulo-$p$ reduction `(T.belyiPRed p, T.belyiQRed p)` over $\mathbb{F}_p[X]$, proves non-constancy and branch-point preservation (`0`, `1`, $\infty$) at every prime $p$, and establishes the combinatorial reduction criteria for good, good separable, and good monomial reduction.

**Main definitions**

- `PaperLib.Polynomial.exactDivNat`: coefficient-wise integer division of a polynomial in $\mathbb{Z}[X]$ by a natural number.
- `PaperLib.BelyiType.belyiF1Raw`, `PaperLib.BelyiType.belyiQRaw`, `PaperLib.BelyiType.belyiPRaw`, `PaperLib.BelyiType.belyiF2Raw`, `PaperLib.BelyiType.belyiContentGcd`, `PaperLib.BelyiType.belyiDenom`: raw Padé–Jacobi integer polynomials, their content gcd, and the exact clearing denominator `T.belyiDenom`.
- `PaperLib.BelyiType.belyiF1Int`, `PaperLib.BelyiType.belyiQInt`, `PaperLib.BelyiType.belyiPInt`, `PaperLib.BelyiType.belyiF2Int`: primitive integer model over $\mathbb{Z}[X]$ with `Nat.gcd content = 1`.
- `PaperLib.BelyiType.belyiF1Mod`, `PaperLib.BelyiType.belyiQMod`, `PaperLib.BelyiType.belyiPMod`, `PaperLib.BelyiType.belyiF2Mod`, `PaperLib.BelyiType.belyiGcdMod`, `PaperLib.BelyiType.belyiPRed`, `PaperLib.BelyiType.belyiQRed`, `PaperLib.BelyiType.reducedDegree`, `PaperLib.BelyiType.evalP1Red`: modulo-$p$ reduction and reduced coprime model.
- `PaperLib.BelyiType.HasGoodReduction`, `PaperLib.BelyiType.HasGoodSeparableReduction`, `PaperLib.BelyiType.HasGoodMonomialReduction`: reduction predicates modulo $p$.

**Main results**

- `PaperLib.BelyiType.belyiPInt_sub_belyiQInt_eq`, `PaperLib.BelyiType.map_belyiPInt`, `PaperLib.BelyiType.map_belyiQInt`, `PaperLib.BelyiType.gcd_content_belyiPInt_belyiQInt`, `PaperLib.BelyiType.C_sq_mul_wronskian_belyiPInt_belyiQInt`: primitive integer model identities.
- `PaperLib.BelyiType.belyiPMod_ne_zero`, `PaperLib.BelyiType.belyiQMod_ne_zero`, `PaperLib.BelyiType.one_le_reducedDegree`, `PaperLib.BelyiType.reducedDegree_le_d`, `PaperLib.BelyiType.evalP1Red_zero`, `PaperLib.BelyiType.evalP1Red_one`, `PaperLib.BelyiType.evalP1Red_infty`: non-vanishing, degree bounds, and branch-point preservation modulo $p$.
- `PaperLib.BelyiType.hasGoodSeparableReduction_of_gt`, `PaperLib.BelyiType.hasGoodMonomialReduction_iff`, `PaperLib.BelyiType.hasGoodMonomialReduction_iff_of_eq_pow_mul`: prime threshold and combinatorial good monomial reduction criteria.

**Literature-linked results**

- *theorem, close match* — Proves coprimality of primitive integer Belyi models, degree drop characterizations for bad reduction, preservation of {0, 1, infty} ramification under mod-p reduction, and prime-divisibility criteria for good separable and monomial reduction. (76 declarations; Beckmann 1991; Benedetto, Ingram, Jones et al. 2019; Boston & Jones 2007)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Schneps 1994](https://doi.org/10.1017/cbo9780511569302), *The Grothendieck Theory of Dessins d'Enfants*; [Beckmann 1991](https://doi.org/10.1515/crll.1991.419.27), *On extensions of number fields obtained by specializing branched coverings*; [Benedetto, Ingram, Jones et al. 2019](https://doi.org/10.1090/bull/1665), *Current trends and open problems in arithmetic dynamics*; [Boston & Jones 2007](https://doi.org/10.1007/s10711-006-9113-9), *Arboreal Galois representations*


### Hasse–Weil Zeta Series, Closed-Point Euler Products, and Cellular Rationality

`PaperLib.NumberTheory.ArithmeticGeometry.HasseWeilZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/HasseWeilZeta.lean) · 67 public theorems · 7 definitions · 967 lines

Flags: 2 formalization caveats

For a finite field `F` and `a : X ⟶ Spec (.of F)`, counting rational points along degree-`n` extensions defines `a.extensionPointCount : ℕ → ℕ` and `a.hasseWeilZeta : ℚ⟦X⟧` via `PowerSeries.seqZeta`, developing logarithmic calculus, open–closed stratification, affine-space Tate twists, closed-point Euler products, projective rationality, and `𝔽₂` quadratic witnesses.

**Main declarations**

- `PowerSeries.seqZeta`, `PowerSeries.eulerFactor`, `PowerSeries.eulerFactor_mul_one_sub_X_pow`, `PowerSeries.logOf_eulerFactor`, `PowerSeries.prod_eulerFactor_eq_seqZeta`, `PowerSeries.seqZeta_cellular_mul_prod`
- `AlgebraicGeometry.Scheme.Hom.extensionPointCount`, `AlgebraicGeometry.Scheme.Hom.hasseWeilZeta`, `AlgebraicGeometry.Scheme.Hom.numberOfRationalPoints_eq_extensionPointCount`, `AlgebraicGeometry.Scheme.Hom.extensionPointCount_pullback`, `AlgebraicGeometry.Scheme.Hom.hasseWeilZeta_eq_mul_of_compl_of_finiteType`, `AlgebraicGeometry.Scheme.Hom.hasseWeilZeta_affineSpace_mul_one_sub`, `AlgebraicGeometry.Scheme.Hom.extensionPointCount_eq_finsum_closedPoints`, `AlgebraicGeometry.Scheme.Hom.hasseWeilZeta_eq_prod_eulerFactor`
- `TauCeti.SymmetricAlgebra.extensionPointCount_projToSpec`, `TauCeti.SymmetricAlgebra.hasseWeilZeta_projToSpec_mul_prod`
- `AlgebraicGeometry.zmod2IrredQuadHom`, `AlgebraicGeometry.zmod2SplitQuadHom`, `AlgebraicGeometry.hasseWeilZeta_zmod2IrredQuadHom_ne_zmod2SplitQuadHom`

**Literature-linked results**

- *theorem, exact match* — Proves logarithmic Euler-factor identities, open-closed stratification multiplicativity, affine and projective space rationality formulas, closed-point Euler product expansions, and explicit F_2 quadratic witnesses. (67 declarations; Weil 1949; Dwork 1960)

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Weil 1949](https://doi.org/10.1090/s0002-9904-1949-09219-4), *Numbers of solutions of equations in finite fields*; [Dwork 1960](https://doi.org/10.2307/2372974), *On the Rationality of the Zeta Function of an Algebraic Variety*


### The Mordell–Weil Sieve on Commutative Group Quotients

`PaperLib.NumberTheory.ArithmeticGeometry.MordellWeilSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/MordellWeilSieve.lean) · 56 public theorems · 10 definitions · 638 lines

This module develops the abstract algebraic and set-theoretic framework of Scharaschkin's Mordell–Weil sieve for obstructing rational points, residue disks, and Mordell–Weil cosets via reduction modulo finite sets of places and integer multiples.

**Main definitions**

- `MordellWeilSieve.modSubgroup`: the subgroup `M • A` of integer `M`-multiples in an additive commutative group `A`.
- `MordellWeilSieve.quotModHom`, `MordellWeilSieve.quotModFactor`: canonical quotient projection `A →+ A ⧸ modSubgroup A M` and surjective transition maps for `M₁ ∣ M₂`.
- `MordellWeilSieve.alphaSieve`, `MordellWeilSieve.alphaSieveQuot`, `MordellWeilSieve.betaSieve`, `MordellWeilSieve.diagRedX`: global-to-local homomorphisms and local reduction maps of the Mordell–Weil sieve diagram.
- `MordellWeilSieve.modSixLocalSet`, `MordellWeilSieve.globalEvenModSixSet`, `MordellWeilSieve.modSixRedX`: concrete nontrivial sieve setup on `J = ℤ` with local groups `ZMod n` at `S = {6}` and `M = 2`.

**Main results**

- `MordellWeilSieve.modSubgroup_zero`, `MordellWeilSieve.modSubgroup_one`, `MordellWeilSieve.modSubgroup_neg`, `MordellWeilSieve.modSubgroup_dvd`: elementary laws and divisibility antitone law for `modSubgroup`.
- `MordellWeilSieve.alphaSieve_comp_ι`, `MordellWeilSieve.alphaSieveQuot_mk_ι`: commutativity of the Mordell–Weil sieve square.
- `MordellWeilSieve.mem_range_betaSieve_iff`, `MordellWeilSieve.not_exists_point_in_coset_of_notMem_range_betaSieve`, `MordellWeilSieve.not_exists_point_in_coset_of_exists_place`: dependent-product range factorization and global/single-place coset exclusion criteria.
- `MordellWeilSieve.eq_empty_of_disjoint_betaSieve_image`, `MordellWeilSieve.eq_empty_of_exists_place_notMem_range`, `MordellWeilSieve.isEmpty_of_disjoint_range_alphaSieve_betaSieve`, `MordellWeilSieve.subset_sUnion_empty_of_coset_excluded`, `MordellWeilSieve.eq_empty_of_coset_finset_excluded`: residue-disk / subset emptiness and finite-coset exhaustion criteria.
- `MordellWeilSieve.notMem_range_betaSieve_of_subset`, `MordellWeilSieve.disjoint_betaSieve_image_of_subset`, `MordellWeilSieve.notMem_range_betaSieve_of_dvd`, `MordellWeilSieve.disjoint_betaSieve_image_of_dvd`: monotonicity of coset exclusion and subset disjointness under enlarging `S₁ ⊆ S₂` and refining `M₁ ∣ M₂`.
- `MordellWeilSieve.oddCoset_excluded_modSix`, `MordellWeilSieve.evenCoset_inhabited_modSix`: positive and negative coset exclusion examples on `ℤ` via `ZMod 6` modulo `2`.

**Literature-linked results**

- *theorem, exact match* — Proves coset, single-place, and residue-disk rational-point exclusion criteria, finite-coset exhaustion, and monotonicity of the Mordell-Weil sieve under enlarging place sets and divisible moduli. (56 declarations; Bruin & Stoll 2010; Skorobogatov 2001)

**Sources**: [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Bruin & Stoll 2010](https://doi.org/10.1112/s1461157009000187), *The Mordell-Weil sieve: proving non-existence of rational points on curves*; [Skorobogatov 2001](https://doi.org/10.1017/cbo9780511549588), *Torsors and Rational Points*


### Projective Subschemes, Singular Dimension, and Homogeneous Character-Sum Ratios

`PaperLib.NumberTheory.ArithmeticGeometry.SingularCharSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticGeometry/SingularCharSum.lean) · 42 public theorems · 12 definitions · 1,209 lines

Flags: 2 formalization caveats

This module develops scheme-theoretic carriers, singular-dimension invariants, homogeneous rational ratios on projective space, and unconditional base-case evaluations and sharpness witnesses for multiplicative character sums over projective schemes over finite fields:

1. **Projective closed and intersection subschemes (`MvPolynomial`, `HomogeneousIdeal`)**: given homogeneous polynomials `G : Fin r → MvPolynomial (Fin (N + 1)) R` of degrees `a : Fin r → ℕ`, `MvPolynomial.homogeneousSpanIdeal hG` and `MvPolynomial.projectiveClosedSubscheme hG` construct `Proj (R[X_0, …, X_N] ⧸ (G_0, …, G_{r-1}))` as a proper quasi-compact scheme over `Spec R`; intersecting with two homogeneous forms `H` (degree `d`) and `Z` (degree `e`) yields `MvPolynomial.homogeneousIntersectionIdeal hG hH hZ` and `MvPolynomial.projectiveIntersectionSubscheme hG hH hZ`. Standard dehomogenized chart open covers (`HomogeneousIdeal.chartOpenCover`) reduce pure-dimensionality and singular-locus Krull dimension to the affine coordinate quotients `R[Y_0, …, Y_{N-1}] ⧸ I|_{X_j = 1}`.
2. **Singular locus and singular Krull dimension (`AlgebraicGeometry.Scheme`)**: reusing `PaperLib.AlgebraicGeometry.Scheme.nonRegularLocus` from `PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.Varieties` (the set of points with non-regular local ring), `AlgebraicGeometry.Scheme.singularDim W : ℤ` sends `⊥` to `-1` and `((k : ℕ) : ℕ∞)` to `(k : ℤ)`, guarded by finiteness of `topologicalKrullDim ↥(PaperLib.AlgebraicGeometry.Scheme.nonRegularLocus W)` for quasi-compact schemes locally of finite type over a field (`topologicalKrullDim_singularLocus_ne_top`).
3. **Ambient projective space (`r = 0`) regularity and pure dimension**: for `r = 0`, `MvPolynomial.projectiveClosedSubscheme` is unconditionally `Nonempty` (over any nontrivial commutative ring), `IsRegular` and hence `IsCohenMacaulay` (over any regular ring), and `TauCeti.IsPureDimensional N` (over any field).
4. **Open projective complement and homogeneous rational ratios (`MvPolynomial`)**: `MvPolynomial.projectiveOpenComplSet F G H Z` and `MvPolynomial.projHomogeneousRatio H Z d e` with full representative-independence theorems `mem_projectiveOpenComplSet_mk_iff` and `projHomogeneousRatio_mk`.
5. **Base-case evaluations and sharpness witnesses**: exact evaluation `q * χ(-1)` (norm `q > 0`) and unconditional Rojas-León inequality on `ℙ²_F` for the smooth conic `X_1 X_2 - X_0^2` and secant `X_0`; failure of the `q^{3/2}` bound at `χ = 1` on `GaloisField 3 16`; and failure of the smooth (`δ = -1`) bound on the scheme-theoretic double-point intersection `V(X_1^2, X_0) ⊆ ℙ²_F` (`singularDim = 0`) with complexified `quadraticChar F` on `GaloisField 3 16`.

**Main declarations**

- `HomogeneousIdeal.chartOpenCover`, `HomogeneousIdeal.isPureDimensional_proj_iff`, `HomogeneousIdeal.topologicalKrullDim_singularLocus_proj_eq_iSup`, `HomogeneousIdeal.topologicalKrullDim_singularLocus_proj_ne_top`.
- `MvPolynomial.homogeneousSpanIdeal`, `MvPolynomial.projectiveClosedSubscheme`, `MvPolynomial.homogeneousIntersectionIdeal`, `MvPolynomial.projectiveIntersectionSubscheme`, `MvPolynomial.instNonemptyProjectiveClosedSubschemeZero`, `MvPolynomial.instIsRegularProjectiveClosedSubschemeZero`, `MvPolynomial.isCohenMacaulay_projectiveClosedSubscheme_zero`, `MvPolynomial.isPureDimensional_projectiveClosedSubscheme_zero`.
- `AlgebraicGeometry.Scheme.singularDim`, `AlgebraicGeometry.Scheme.topologicalKrullDim_singularLocus_ne_top`, `AlgebraicGeometry.Scheme.neg_one_le_singularDim`, `AlgebraicGeometry.Scheme.singularDim_eq_neg_one_iff_singularLocus_eq_empty`, `AlgebraicGeometry.Scheme.singularDim_eq_neg_one_iff_isRegular`, `AlgebraicGeometry.Scheme.singularDim_eq_natCast_iff` (reusing `PaperLib.AlgebraicGeometry.Scheme.nonRegularLocus` from `PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.Varieties`).
- `MvPolynomial.projectiveOpenComplSet`, `MvPolynomial.projHomogeneousRatio`, `MvPolynomial.mem_projectiveOpenComplSet_mk_iff`, `MvPolynomial.projHomogeneousRatio_mk`.
- `AlgebraicGeometry.sum_projHomogeneousRatio_conic_eq`, `AlgebraicGeometry.norm_sum_projHomogeneousRatio_conic_eq_card`, `AlgebraicGeometry.rojasLeon_base_case_conic_le`, `AlgebraicGeometry.exists_not_rojasLeon_bound_of_trivialChar`, `AlgebraicGeometry.exists_not_smooth_rojasLeon_bound_doubleLine`.

**Literature-linked results**

- *theorem, close match* — Proves chart reductions for pure-dimensionality and singular-locus Krull dimension, degree-zero representative invariance of homogeneous ratios, and explicit projective multiplicative character-sum evaluations and sharpness witnesses. (42 declarations; Katz 2007; Rojas-León 2006; Cochrane & Zheng 1999; Weil 1949)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Katz 1990](https://doi.org/10.1515/9781400882434), *Exponential Sums and Differential Equations*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Katz 2007](https://doi.org/10.1093/imrn/rnm069), *Estimates for Nonsingular Mixed Character Sums*; [Rojas-León 2006](https://doi.org/10.1112/s0010437x05001697), *Purity of exponential sums on A^n*; [Cochrane & Zheng 1999](https://doi.org/10.4064/aa-91-3-249-278), *Pure and mixed exponential sums*; [Weil 1949](https://doi.org/10.1090/s0002-9904-1949-09219-4), *Numbers of solutions of equations in finite fields*


