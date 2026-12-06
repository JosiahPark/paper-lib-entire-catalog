# Finite Direction

Area `PaperLib.FieldTheory.FiniteDirection` of DeepMind's PaperLib: 9 modules, 149 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CarlitzMcConnel` | 34 | Yip's Permutation Rigidity and the Carlitz--McConnel Theorem |
| `Defs` | 40 | Directions Determined by Functions over Finite Fields: Definitions and Basic API |
| `Linearized` | 5 | Linearized Projection and Uniform Line Sizes for the Finite-Field Direction Theorem |
| `PartialCurvePlaces` | 3 | Function-Field Places of Partial Rédei Quotient Curves |
| `PartialExtension` | 3 | Negated-Square Carlitz–McConnel Theorem and Partial Rédei Quotient Factorization |
| `PartialRedei` | 22 | Partial Direction Sets and Partial Rédei Polynomials |
| `Redei` | 33 | Rédei Polynomials, Hasse Derivatives, and Bivariate Factorizations over Finite Fields |
| `SzonyiExtension` | 6 | Szőnyi's Partial Function Extension Theorems and Concrete Witnesses |
| `Theorem` | 3 | The BBBSSz (1999) and Ball (2003) Direction Theorem over Finite Fields |

### Yip's Permutation Rigidity and the Carlitz--McConnel Theorem

`PaperLib.FieldTheory.FiniteDirection.CarlitzMcConnel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/CarlitzMcConnel.lean) · 34 public theorems · 2 definitions · 907 lines

This module builds on the BBBSSz (1999) and Ball (2003) Direction Theorem and Ore's $p$-linearized polynomial theory to establish Yip's (2024) permutation rigidity theorem and the classical Carlitz (1960) and McConnel (1963) theorem on functions over finite fields whose determined directions lie in a multiplicative subgroup of $d$-th powers:

1. **Nonzero-inversion set and multiplicative power subgroup (`FiniteField.nonzeroInvSet`, `FiniteField.powSet`)**: for any field `F` and `A : Set F`, `nonzeroInvSet A` is the set `{x : F | x ≠ 0 ∧ x⁻¹ ∈ A}` (faithfully excluding `0⁻¹ = 0`), and `powSet F d` is the multiplicative subgroup `{x ^ d | x ≠ 0}` of nonzero `d`-th powers, with basic algebraic, pointwise-product, and finite-field cardinality APIs.
2. **Additive maps and $p$-linearized polynomials (`FiniteField.exists_pLinearized_poly_of_addMonoidHom`)**: over a finite field `F` of characteristic `p` and cardinality `q`, every additive map `L : F →+ F` is represented by a $p$-linearized polynomial `P : Polynomial F` of degree at most `q / p`.
3. **BBBSSz--Ball affine-polynomial direction theorem (`FiniteField.exists_addMonoidHom_add_const_of_ncard_directionSet_le`, `FiniteField.exists_addMonoidHom_add_const_of_ncard_directionSet_le_div`, `FiniteField.exists_linearized_poly_add_const_of_ncard_directionSet_le`)**: any function `f : F → F` determining at most `(q + 1) / 2` directions is an affine translate `L x + b` of an additive map (equivalently, of a $p$-linearized polynomial of degree at most `q / p`).
4. **Yip's permutation rigidity theorem (`FiniteField.exists_const_add_mul_pow_char_of_bijective`)**: any bijection `f : F → F` with `|(directionSet f)⁻¹ ∪ (directionSet f)⁻¹ * (directionSet f) * (directionSet f)⁻¹| ≤ (q + 1) / 2` has the form `f x = a * x ^ (p ^ k) + b`.
5. **The Carlitz--McConnel theorem (`FiniteField.exists_const_add_mul_pow_char_of_directionSet_subset_powSet`)**: if `1 < d` divides `q - 1` and `directionSet f ⊆ powSet F d`, then `f x = a + b * x ^ (p ^ k)`.
6. **Concrete non-vacuity and sharpness witnesses (`FiniteField.witness_carlitzMcConnel_galoisField_three_two`, `FiniteField.witness_cube_zmod_five`)**: positive witness `x ↦ x ^ 3` on `GaloisField 3 2` with `d = 2`, and sharpness counterexample `x ↦ x ^ 3` on `ZMod 5` where the direction set has cardinality `4 = (5 + 1) / 2 + 1`.

**Main declarations**

- `FiniteField.nonzeroInvSet`: nonzero multiplicative inverses of elements of `A : Set F`.
- `FiniteField.powSet`: nonzero `d`-th powers `{x ^ d | x ≠ 0}` in a field `F`.
- `FiniteField.exists_pLinearized_poly_of_addMonoidHom`: representation of `L : F →+ F` by a `ringChar F`-linearized polynomial of degree at most `Nat.card F / ringChar F`.
- `FiniteField.exists_addMonoidHom_add_const_of_ncard_directionSet_le`, `FiniteField.exists_addMonoidHom_add_const_of_ncard_directionSet_le_div`, `FiniteField.exists_linearized_poly_add_const_of_ncard_directionSet_le`: BBBSSz + Ball affine-additive and linearized-polynomial characterizations for `(directionSet f).ncard ≤ (Nat.card F + 1) / 2`.
- `FiniteField.exists_const_add_mul_pow_char_of_bijective`: Yip's (2024) Theorem 1.2 on permutations with small `(D_f)⁻¹ ∪ (D_f)⁻¹ D_f (D_f)⁻¹`.
- `FiniteField.exists_const_add_mul_pow_char_of_directionSet_subset_powSet`: Carlitz (1960) and McConnel (1963) theorem.
- `FiniteField.witness_carlitzMcConnel_galoisField_three_two`, `FiniteField.witness_cube_zmod_five`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Carlitz's theorem (d = 2 case, generalized to arbitrary proper d-th power subgroups by McConnel 1963): functions over F_q whose difference quotients lie in nonzero d-th powers have the form a x^{p^h} + b. (1 declaration; Carlitz 1960)
- *theorem, exact match* — McConnel's generalization of Carlitz's theorem to arbitrary proper multiplicative subgroups of d-th powers in F_qˣ. (1 declaration; McConnel 1963)
- *theorem, exact match* — Yip's strengthening of McConnel's permutation rigidity theorem using multiplicative doubling bounds on direction sets. (2 declarations; Yip 2025)
- *theorem, close match* — BBBSSz–Ball affine-additive consequence: functions determining at most (q + 1)/2 directions are translates of additive maps / p-linearized polynomials. (3 declarations; Ball 2003)

**Sources**: [Carlitz 1960](https://doi.org/10.1090/s0002-9939-1960-0117223-6), *A theorem on permutations in a finite field*; [McConnel 1963](https://doi.org/10.4064/aa-8-2-127-151), *Pseudo-ordered polynomials over a finite field*; [Yip 2025](https://doi.org/10.4153/s0008439524000742), *A strengthening of McConnel's theorem on permutations over finite fields*; [Ball 2003](https://doi.org/10.1016/j.jcta.2003.09.006), *The number of directions determined by a function over a finite field*


### Directions Determined by Functions over Finite Fields: Definitions and Basic API

`PaperLib.FieldTheory.FiniteDirection.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/Defs.lean) · 40 public theorems · 6 definitions · 643 lines

Let `F` be a field and `f : F → F` a function. The graph `{(x, f x) | x : F}` in the affine plane `F × F` determines a set of affine directions `FiniteField.directionSet f` consisting of all slopes `(f x - f y) / (x - y)` for distinct `x, y : F`. For each slope `d : F` and intercept `c : F`, `FiniteField.lineIntersectionCount f d c` counts the points `(x, f x)` on the line `y = d * x + c`.

**Main declarations**

- `FiniteField.directionSet`: the set of slopes `(f x - f y) / (x - y)` for `x ≠ y`.
- `FiniteField.lineIntersectionCount`: the number of `x : F` with `f x - d * x = c`.
- `FiniteField.HasLineMultiplicityDvd`: divisibility of all line intersection counts along determined directions by a natural number `s`.
- `FiniteField.IsMaxDirectionPrimePow`: maximality of the exponent `e` with `HasLineMultiplicityDvd (ringChar F ^ e) f`.
- `FiniteField.existsUnique_isMaxDirectionPrimePow`: existence and uniqueness of the maximal prime-power exponent `e` over a finite field, together with the upper bound `e ≤ Module.finrank (ZMod (ringChar F)) F`.
- `FiniteField.IsSubfieldLinearGraph`: `K`-linearity of `f` for a subfield `K : Subfield F`, characterized equivalently by the graph being a `K`-submodule of `F × F`.

**Sources**: [Blokhuis, Ball, Brouwer et al. 1999](https://doi.org/10.1006/jcta.1998.2915), *On the Number of Slopes of the Graph of a Function Defined on a Finite Field*; Rédei 1973, *Lacunary Polynomials over Finite Fields*


### Linearized Projection and Uniform Line Sizes for the Finite-Field Direction Theorem

`PaperLib.FieldTheory.FiniteDirection.Linearized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/Linearized.lean) · 5 public theorems · 0 definitions · 1,046 lines

This module develops the intermediate machinery for the Ball–Blokhuis–Brouwer–Storme–Szőnyi (1999) and Ball (2003) Direction Theorem over a finite field `F` of cardinality `q = p ^ h` (`p = ringChar F`):

1. **Case `s = 1` lower bound (`FiniteField.case_s_eq_one_bound`)**: if `IsMaxDirectionPrimePow 0 f`, then `q + 3 ≤ 2 * (directionSet f).ncard`, via the derivative of `evalY d₀ (redeiPoly f)`.
2. **Upper bound (`FiniteField.upper_bound_of_one_lt_pow`)**: if `HasLineMultiplicityDvd s f` with `1 ≤ s`, then `(s - 1) * (directionSet f).ncard ≤ q - 1`.
3. **Uniform line intersection counts (`FiniteField.uniform_lineIntersectionCount_of_one_lt_pow`)**: if `HasLineMultiplicityDvd (p ^ e) f` with `1 ≤ e`, then along every direction `d`, all nonempty lines of slope `d` meet the graph of `f` in the exact same number of points.
4. **Existence of an exact-size direction and lower bound (`FiniteField.exists_dir_exact_lineSize_and_lower_bound`)**: if `IsMaxDirectionPrimePow e f` with `1 ≤ e` and `p ^ e < q`, then there exists `d₀ ∈ directionSet f` whose nonempty lines have size `p ^ e`, and `q / p ^ e + 1 ≤ (directionSet f).ncard`.
5. **Ball's linearized projection lemma (`FiniteField.exists_linearized_image_poly`)**: if `2 < s = p ^ e < q`, `f 0 = 0`, and `lineIntersectionCount f d 0 = s`, then there exists a subfield `K ≤ F` of size `s` and a `K`-linearized polynomial `u ∈ F[X]` of degree `q / s` whose roots are precisely `{f x - d * x | x : F}`.

**Main declarations**

- `FiniteField.upper_bound_of_one_lt_pow`: `(s - 1) * N ≤ q - 1`.
- `FiniteField.case_s_eq_one_bound`: `q + 3 ≤ 2 * N` when `IsMaxDirectionPrimePow 0 f`.
- `FiniteField.uniform_lineIntersectionCount_of_one_lt_pow`: uniformity of nonempty line sizes.
- `FiniteField.exists_dir_exact_lineSize_and_lower_bound`: exact-size slope and `q / s + 1 ≤ N`.
- `FiniteField.exists_linearized_image_poly`: Ball's (2003) linearized projection polynomial `u`.

**Literature-linked results**

- *theorem, exact match* — Direction-count upper and lower bounds and uniform line-intersection sizes for functions over finite fields with prime-power line multiplicity divisibility. (4 declarations; Blokhuis, Ball, Brouwer et al. 1999)
- *theorem, exact match* — Ball's linearized projection lemma constructing a K-linearized polynomial of degree q/s vanishing precisely on {f(x) - d x | x ∈ F}. (1 declaration; Ball 2003)

**Sources**: [Blokhuis, Ball, Brouwer et al. 1999](https://doi.org/10.1006/jcta.1998.2915), *On the Number of Slopes of the Graph of a Function Defined on a Finite Field*; [Ball 2003](https://doi.org/10.1016/j.jcta.2003.09.006), *The number of directions determined by a function over a finite field*


### Function-Field Places of Partial Rédei Quotient Curves

`PaperLib.FieldTheory.FiniteDirection.PartialCurvePlaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/PartialCurvePlaces.lean) · 3 public theorems · 0 definitions · 1,177 lines

This module establishes under standard Lean axioms the function-field rational-place decomposition for non-linear monic irreducible factors `F₀ ∈ F[Y][X]` of the partial Rédei quotient `(X ^ q - X) /ₘ partialRedeiH S g`, together with the restriction partition of degree-one places over `RatFunc F`.

**Main declarations**

- `FiniteField.partialRedei_curve_places`: genus bound, Hasse–Weil upper bound, at least `d` degree-one places over `∞`, at least `d` degree-one places over every `m ∉ D_{S, g}`, exact count `q + 1` at `d = 2`, and quadratic discriminant splitting at `d = 2` for `K = Frac(F[Y, X] / (F₀))`.
- `FiniteField.card_places_infty_add_sum_le`, `FiniteField.card_places_infty_add_sum_univ_eq`: partition of degree-one places of a function field `K / F` over `RatFunc F` into places over `∞` and places over `(Y - m)` for `m : F`.

**Literature-linked results**

- *theorem, close match* — Function-field rational-place decomposition, genus bound, Hasse–Weil upper bound, and place splitting over ∞ and m ∉ D_{S,g} for irreducible factors of the partial Rédei quotient curve. (1 declaration; Szőnyi 1996)

**Sources**: [Szőnyi 1996](https://doi.org/10.1006/jcta.1996.0042), *On the Number of Directions Determined by a Set of Points in an Affine Galois Plane*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*


### Negated-Square Carlitz–McConnel Theorem and Partial Rédei Quotient Factorization

`PaperLib.FieldTheory.FiniteDirection.PartialExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/PartialExtension.lean) · 3 public theorems · 0 definitions · 1,078 lines

This module formalizes under standard Lean axioms the odd-characteristic negated-square extension of the Carlitz–McConnel theorem together with Frobenius-descent absolute irreducibility and unique extension from linear factors for the bivariate partial Rédei quotient:

1. **Carlitz–McConnel theorem for negated-square directions (`FiniteField.exists_mul_pow_char_add_const_of_directionSet_subset_neg_sq`)**: over a finite field `F` with `ringChar F ≠ 2`, if `directionSet f ⊆ {d : F | IsSquare (-d)}` (allowing `0 ∈ directionSet f`), then `f x = s * x ^ (ringChar F ^ h) + t` with `ringChar F ^ h < |F|` and `IsSquare (-s)`, proved by combining the BBBSSz–Ball affine-additive theorem, an exact quadratic character sum kernel-obstruction ruling out nontrivial kernels, and Carlitz–McConnel.
2. **Frobenius-descent absolute irreducibility and linear-factor extension (`FiniteField.isAbsolutelyIrreducible_of_irreducible_dvd_Q`, `FiniteField.partialRedei_extension_of_linear_factors`)**: absolute irreducibility over `AlgebraicClosure F` for monic irreducible divisors of `Q = (X ^ q - X) /ₘ partialRedeiH S g` of `X`-degree `d ≥ 2`, and unique extension of `g|_S` whenever `Q` splits into linear `X`-factors and `|F \ D_{S, g}| > |F| - |S|`.

**Main declarations**

- `FiniteField.exists_mul_pow_char_add_const_of_directionSet_subset_neg_sq`: generalized Carlitz–McConnel theorem for `directionSet f ⊆ {d : F | IsSquare (-d)}` in odd characteristic.
- `FiniteField.isAbsolutelyIrreducible_of_irreducible_dvd_Q`: absolute irreducibility of monic irreducible divisors of `(X ^ q - X) /ₘ partialRedeiH S g` of `X`-degree `d ≥ 2`.
- `FiniteField.partialRedei_extension_of_linear_factors`: unique extension of `g|_S` preserving `partialDirectionSet S g` when all monic irreducible factors of `Q` have `X`-degree `1`.

**Literature-linked results**

- *theorem, close match* — Frobenius-descent absolute irreducibility for non-linear factors of the partial Rédei quotient Q and unique total extension of g|_S when Q splits into linear factors. (2 declarations; Szőnyi 1996)
- *theorem, broader than source* — Odd-characteristic negated-square extension of the Carlitz–McConnel theorem allowing 0 ∈ D_f when D_f ⊆ {-z^2 : z ∈ F}. (1 declaration; McConnel 1963)

**Sources**: [Szőnyi 1996](https://doi.org/10.1006/jcta.1996.0042), *On the Number of Directions Determined by a Set of Points in an Affine Galois Plane*; [McConnel 1963](https://doi.org/10.4064/aa-8-2-127-151), *Pseudo-ordered polynomials over a finite field*


### Partial Direction Sets and Partial Rédei Polynomials

`PaperLib.FieldTheory.FiniteDirection.PartialRedei` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/PartialRedei.lean) · 22 public theorems · 2 definitions · 1,296 lines

This module defines the partial direction set `FiniteField.partialDirectionSet S g` of a function `g : F → F` restricted to a subset `S ⊆ F`, proves its basic API under standard Lean axioms, and establishes the Euclidean quotient and homogeneous top-component factorization for the partial Rédei polynomial underlying Szőnyi's (1996) partial function extension theorems.

**Main declarations**

- `FiniteField.partialDirectionSet`: the slope set `D_{S, g} = { (g(x) - g(y)) / (x - y) : x, y ∈ S, x ≠ y }`.
- `FiniteField.partialDirectionSet_def`, `FiniteField.mem_partialDirectionSet_iff`, `FiniteField.mem_partialDirectionSet_iff_exists_eq`, `FiniteField.notMem_partialDirectionSet_iff_injOn`, `FiniteField.partialDirectionSet_empty`, `FiniteField.partialDirectionSet_singleton`, `FiniteField.partialDirectionSet_univ`, `FiniteField.partialDirectionSet_mono`, `FiniteField.partialDirectionSet_congr`, `FiniteField.partialDirectionSet_subset_directionSet`, `FiniteField.partialDirectionSet_finite`.
- `FiniteField.partialRedeiH`, `FiniteField.partialRedeiH_def`, `FiniteField.monic_partialRedeiH`, `FiniteField.natDegree_partialRedeiH`, `FiniteField.evalY_partialRedeiH`: the monic bivariate polynomial `H(X, Y) = ∏_{x ∈ S} (X + (x Y - g(x))) ∈ F[Y][X]`.
- `FiniteField.coeff_partialRedeiQ_deg_and_top`: Euclidean division of `X^q - X` by `H(X, Y)` in `F[Y][X]` yields a monic quotient `Q` of `X`-degree `q - |S|` whose specialization at every `m ∉ D_{S, g}` satisfies `X^q - X = H(X, m) Q(X, m)` and whose top homogeneous component equals `∏_{u ∈ F \ S} (X + u Y)`.
- `FiniteField.coeff_equivMvPolynomial`, `FiniteField.homogeneousComponent_top_mul`, `FiniteField.totalDegree_le_of_coeff_deg_le`, `FiniteField.natDegree_coeff_dvd_le_of_monic_top`, `FiniteField.linear_factor_of_dvd_Q`, `FiniteField.topHom_factors_of_dvd_Q`: total-degree additivity, linear-factor structure, and top homogeneous factorizations of divisors of `Q`.

**Literature-linked results**

- *theorem, exact match* — Partial direction set D_{S,g}, partial Rédei polynomial H(X, Y) = ∏_{x ∈ S} (X + xY - g(x)), and homogeneous top-component factorization of divisors of the quotient (X^q - X) /ₘ H(X, Y). (5 declarations; Szőnyi 1996)

**Sources**: [Szőnyi 1996](https://doi.org/10.1006/jcta.1996.0042), *On the Number of Directions Determined by a Set of Points in an Affine Galois Plane*; Rédei 1973, *Lacunary Polynomials over Finite Fields*


### Rédei Polynomials, Hasse Derivatives, and Bivariate Factorizations over Finite Fields

`PaperLib.FieldTheory.FiniteDirection.Redei` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/Redei.lean) · 33 public theorems · 3 definitions · 997 lines

For a function `f : F → F` on a finite field `F` of cardinality `q = p ^ h` (`p = ringChar F`), its Rédei polynomial is the bivariate polynomial `H(X, Y) ∈ F[Y][X]` defined by `H(X, Y) = ∏ a : F, (X + C (Y * C a - C (f a)))` (so specializing `Y ↦ d` yields `∏ a : F, (X - C (f a - d * a))`).

**Main declarations**

- `FiniteField.evalY`: ring homomorphism `F[Y][X] →+* F[X]` evaluating coefficients at `d : F`.
- `FiniteField.redeiPoly`: the Rédei polynomial `∏ a : F, (X - C (C (f a) - C a * Y))` in `F[Y][X]`.
- `FiniteField.evalY_redeiPoly`: `evalY d (redeiPoly f) = ∏ a : F, (X - C (f a - d * a))`.
- `FiniteField.notMem_directionSet_iff_evalY_redeiPoly`: `d ∉ directionSet f ↔ evalY d (redeiPoly f) = X ^ Nat.card F - X`.
- `FiniteField.hasLineMultiplicityDvd_iff_exists_pow`: `HasLineMultiplicityDvd s f ↔ ∀ d ∈ directionSet f, ∃ g : F[X], evalY d (redeiPoly f) = g ^ s`.
- `FiniteField.forall_hasseDeriv_eq_zero_iff_coeff_eq_zero`: over a ring of prime characteristic `p`, `∀ k, 0 < k → k < p ^ e → hasseDeriv k g = 0` iff `∀ n, ¬ p ^ e ∣ n → g.coeff n = 0`.
- `FiniteField.exists_pow_iff_forall_hasseDeriv_eq_zero`: over a finite field, `g` is a `(p^e)`-th power iff `hasseDeriv k g = 0` for all `0 < k < p^e`.
- `FiniteField.nonDirectionPoly`: the monic polynomial `∏ d ∉ directionSet f, (Y - C d) ∈ F[Y]`.
- `FiniteField.exists_redeiPoly_decomposition`: existence and degree bounds for the Rédei quotient `H(X, Y) = X ^ q - X + C (nonDirectionPoly f) * R(X, Y)`.

**Literature-linked results**

- *theorem, exact match* — Hasse-derivative characterization of p^e-th powers in characteristic p and the fundamental BBBSSz bivariate decomposition H_f(X, Y) = X^q - X + nonDirectionPoly(Y) * Q(X, Y). (4 declarations; Blokhuis, Ball, Brouwer et al. 1999)

**Sources**: Rédei 1973, *Lacunary Polynomials over Finite Fields*; [Blokhuis, Ball, Brouwer et al. 1999](https://doi.org/10.1006/jcta.1998.2915), *On the Number of Slopes of the Graph of a Function Defined on a Finite Field*


### Szőnyi's Partial Function Extension Theorems and Concrete Witnesses

`PaperLib.FieldTheory.FiniteDirection.SzonyiExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/SzonyiExtension.lean) · 6 public theorems · 0 definitions · 1,066 lines

This module proves Szőnyi's (1996) partial function extension theorems over finite fields under standard Lean axioms and provides boundary, non-affine Frobenius, and sharpness witnesses:

1. **Szőnyi's partial extension theorem for `≤ q / 2` directions (`FiniteField.existsUnique_extension_directionSet_eq_of_ncard_le_half`)**: any function `g` defined on a subset `S ⊆ F` with `|D_{S, g}| ≤ ⌊|F| / 2⌋` and `|F| - √|F| / 2 ≤ |S|` admits a unique total extension `g' : F → F` satisfying `Set.EqOn g' g S` and `directionSet g' = partialDirectionSet S g`.
2. **Negated-square refinement (`FiniteField.existsUnique_extension_directionSet_eq_of_subset_neg_sq`)**: in odd characteristic (`ringChar F ≠ 2`), if `partialDirectionSet S g ⊆ {d : F | IsSquare (-d)}` and `|F| - √|F| / 2 + 1 / 2 < |S|`, then the unique extension still exists, proved by ruling out genus-zero quadratic quotient factors via exact quadratic character sums and Weil's cubic character sum bound.
3. **Witnesses**: boundary witness on `GaloisField 2 2`, negated-square partial extension witness on `ZMod 11`, non-affine Frobenius witness on `GaloisField 3 2`, and simultaneous sharpness counterexample on `ZMod 7`.

**Main declarations**

- `FiniteField.existsUnique_extension_directionSet_eq_of_ncard_le_half`
- `FiniteField.existsUnique_extension_directionSet_eq_of_subset_neg_sq`
- `FiniteField.witness_partialExtension_galoisField_two_two`
- `FiniteField.witness_partialExtension_neg_sq_zmod_eleven`
- `FiniteField.witness_neg_sq_frobenius_galoisField_three_two`
- `FiniteField.witness_partialExtension_sharpness_zmod_seven`

**Literature-linked results**

- *theorem, exact match* — Szőnyi's partial function extension theorem: a partial function on S ⊆ F with |S| ≥ q - √q / 2 determining at most ⌊q/2⌋ directions (or odd-characteristic negated-square directions) extends uniquely to F with the same direction set. (2 declarations; Szőnyi 1996)

**Sources**: [Szőnyi 1996](https://doi.org/10.1006/jcta.1996.0042), *On the Number of Directions Determined by a Set of Points in an Affine Galois Plane*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*


### The BBBSSz (1999) and Ball (2003) Direction Theorem over Finite Fields

`PaperLib.FieldTheory.FiniteDirection.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FiniteDirection/Theorem.lean) · 3 public theorems · 0 definitions · 639 lines

This module proves the complete Ball–Blokhuis–Brouwer–Storme–Szőnyi (1999) and Ball (2003) Direction Theorem for arbitrary functions `f : F → F` on a finite field `F` of cardinality `q = p ^ h` (`p = ringChar F`, `h = Module.finrank (ZMod p) F`), together with its direct bridge to `K`-linear endomorphisms of finite field extensions `E / K`:

1. **Ball's subfield-linearity theorem** (`FiniteField.isSubfieldLinearGraph_of_two_lt_maxDirectionPrimePow`): if `2 < s = p ^ e` and `f 0 = 0`, then there exists a subfield `K : Subfield F` with `Nat.card K = s` such that `IsSubfieldLinearGraph K f` (equivalently, the graph of `f` is a `K`-subspace of `F × F`).
2. **Direction-set trichotomy (`FiniteField.directionSet_trichotomy`)**: letting `N = (directionSet f).ncard`, `IsMaxDirectionPrimePow e f`, and `s = p ^ e`, one of three cases holds:
- `s = 1`, `q + 3 ≤ 2 * N`, and `N ≤ q + 1`;
- `e ∣ h`, `1 < s`, `s < q`, `q / s + 1 ≤ N`, and `(s - 1) * N ≤ q - 1`;
- `s = q` and `N = 1`.
3. **Bridge to `K`-linear endomorphisms (`FiniteField.isLinearOver_of_linearMap_minWeight`)**: if `E / K` is a finite extension of finite fields, `f : E →ₗ[K] E`, and `d ≥ 1` is maximal such that every `a ∈ directionSet f` satisfies `d ≤ Module.finrank K (LinearMap.ker (f - LinearMap.mulLeft K a))`, then `d ∣ Module.finrank K E` and `f` is linear over `IntermediateField.frobeniusPow K E d`.

**Main declarations**

- `FiniteField.isSubfieldLinearGraph_of_two_lt_maxDirectionPrimePow`: Ball's (2003) theorem that `2 < p ^ e` and `f 0 = 0` imply `K`-linearity of `f` over the subfield `K ≤ F` of size `p ^ e`.
- `FiniteField.directionSet_trichotomy`: the complete BBBSSz (1999) + Ball (2003) trichotomy on `(s, N)` and divisibility `e ∣ h`.
- `FiniteField.isLinearOver_of_linearMap_minWeight`: bridge to `K`-linear maps `E →ₗ[K] E` and `IntermediateField.frobeniusPow K E d`.

**Literature-linked results**

- *theorem, exact match* — BBBSSz Direction Theorem: exact trichotomy for the number of directions determined by a function f : F_q → F_q governed by the maximal prime-power line multiplicity s = p^e. (1 declaration; Blokhuis, Ball, Brouwer et al. 1999)
- *theorem, exact match* — Ball's completion of the finite-field Direction Theorem: for s = p^e > 2, f is linear over the subfield of order s (so e | h), with corollary for K-linear endomorphisms. (3 declarations; Ball 2003)

**Sources**: [Blokhuis, Ball, Brouwer et al. 1999](https://doi.org/10.1006/jcta.1998.2915), *On the Number of Slopes of the Graph of a Function Defined on a Finite Field*; [Ball 2003](https://doi.org/10.1016/j.jcta.2003.09.006), *The number of directions determined by a function over a finite field*


