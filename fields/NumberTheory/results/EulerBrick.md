# Euler Brick

Area `PaperLib.NumberTheory.EulerBrick` of DeepMind's PaperLib: 3 modules, 251 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 148 | Euler Bricks, Perfect Cuboids, and Real Parallelepiped Classification |
| `PrimitiveCounting` | 20 | Counting Primitive Pythagorean Triples and Convergent Hypotenuse Series |
| `PythagoreanProduct` | 83 | Complex Matrix Representation, Primitive Pythagorean Products, and Quartic Obstructions |

### Euler Bricks, Perfect Cuboids, and Real Parallelepiped Classification

`PaperLib.NumberTheory.EulerBrick.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerBrick/Basic.lean) · 148 public theorems · 21 definitions · 1,091 lines

Foundational arithmetic and geometric theory of integer Euler bricks, perfect cuboids, the Saunderson–Euler parametric families, and seven-element real rectangular parallelepipeds directly on canonical edge triples `(a, b, c) : ℤ × ℤ × ℤ` and `(a, b, c) : ℝ × ℝ × ℝ`.

**Main declarations**

- `EulerBrick.IsEulerBrick`, `EulerBrick.IsPrimitiveEulerBrick`, `EulerBrick.IsPerfectCuboid`, `EulerBrick.IsPrimitivePerfectCuboid`: canonical predicates on integer edge triples.
- `EulerBrick.IsEulerBrick.exists_primitive`, `EulerBrick.IsPerfectCuboid.exists_primitive`, `EulerBrick.IsEulerBrick.ne₁₂`, `EulerBrick.IsPrimitiveEulerBrick.exactly_one_odd`, `EulerBrick.IsPrimitiveEulerBrick.parity_and_four_dvd`, `EulerBrick.IsEulerBrick.reciprocal`: primitive reduction, edge distinctness, parity/mod-4 structure, and reciprocal brick duality.
- `EulerBrick.saundersonX`, `EulerBrick.saundersonY`, `EulerBrick.saundersonZ`, `EulerBrick.saunderson_isEulerBrick`, `EulerBrick.eulerPolyX`, `EulerBrick.eulerPolyY`, `EulerBrick.eulerPolyZ`, `EulerBrick.eulerPoly_isEulerBrick`: Saunderson–Euler parametric families.
- `EulerBrick.faceDiag`, `EulerBrick.spaceDiag`, `EulerBrick.cuboidElements`, `EulerBrick.IsIntReal`, `EulerBrick.intElementCount`, `EulerBrick.nonIntElementCount`: seven-element real parallelepiped lengths and integrality counts with $S_3$ symmetry.
- `EulerBrick.IsRealEulerBrick`, `EulerBrick.IsRealPerfectCuboid`, `EulerBrick.IsBodyCuboid`, `EulerBrick.IsFaceCuboid`, `EulerBrick.IsEdgeCuboid`, `EulerBrick.six_int_cuboid_trichotomy`: orientation-free classification and pairwise-disjoint trichotomy of six-integer cuboids.
- `EulerBrick.IsPerfectCuboid.exists_three_distinct_pythagoreanTriples`: three distinct unordered positive integer Pythagorean triangles sharing the space diagonal of any perfect cuboid.

**Sources**: [Guy 1994](https://doi.org/10.1007/978-1-4899-3585-4), *Unsolved Problems in Number Theory*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Leech 1977](https://doi.org/10.1080/00029890.1977.11994405), *The Rational Cuboid Revisited*; [Leech 1978](https://doi.org/10.2307/2006181), *Five Tables Relating to Rational Cuboids*; [Leech 1981](https://doi.org/10.4153/cmb-1981-058-1), *A Remark on Rational Cuboids*


### Counting Primitive Pythagorean Triples and Convergent Hypotenuse Series

`PaperLib.NumberTheory.EulerBrick.PrimitiveCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerBrick/PrimitiveCounting.lean) · 20 public theorems · 13 definitions · 1,058 lines

Asymptotic enumeration of positive primitive Pythagorean triples ordered by hypotenuse following D. N. Lehmer, *Asymptotic evaluation of certain totient sums*, Amer. J. Math. 22(4) (1900), 293–335, together with sharp two-sided bounds on the convergent inverse-square hypotenuse series:

1. **Finite sets and Euclid bijection**: `PythagoreanTriple.posPrimitiveBelow` and `PythagoreanTriple.euclidPairBelow` satisfy `(posPrimitiveBelow K).card = 2 * (euclidPairBelow K).card` and agree with the symmetric opposite-parity coprime lattice count on `Ico 1 K ×ˢ Ico 1 K`.
2. **Lehmer's asymptotic formula**: Möbius inversion on coprime versus odd-odd coprime lattice points in the quarter-disk of radius `√K`, antitone sum-integral comparisons, and the Dirichlet series `∑ μ(d) / d ^ 2 = 6 / π ^ 2` and `∑_{d odd} μ(d) / d ^ 2 = 8 / π ^ 2` yield `(posPrimitiveBelow K).card = K / π + o(K)` as `K → ∞`.
3. **Convergent inverse-square hypotenuse series**: on `PythagoreanTriple.PosPrimitiveTriple`, the series `∑' t, 1 / r(t) ^ 2` and `∑' t, 1 / (2 * r(t) ^ 2)` converge, with explicit two-sided bounds `0.0537 < ∑' t, 1 / (2 * r(t) ^ 2) < 0.06`.

**Main declarations**

- `PythagoreanTriple.instDecidableIsPosPrimitive`, `PythagoreanTriple.posPrimitiveBelow`, `PythagoreanTriple.posPrimitiveBelow_def`, `PythagoreanTriple.mem_posPrimitiveBelow`, `PythagoreanTriple.posPrimitiveBelow_mono`, `PythagoreanTriple.posPrimitiveBelow_eq_empty_of_le_five`.
- `PythagoreanTriple.euclidPairBelow`, `PythagoreanTriple.euclidPairBelow_def`, `PythagoreanTriple.mem_euclidPairBelow`, `PythagoreanTriple.card_posPrimitiveBelow_eq_two_mul`, `PythagoreanTriple.card_posPrimitiveBelow_eq_card_coprime_odd_sum`, `PythagoreanTriple.card_posPrimitiveBelow_six`.
- `PythagoreanTriple.tendsto_card_posPrimitiveBelow_div`, `PythagoreanTriple.card_posPrimitiveBelow_sub_div_pi_isLittleO`.
- `PythagoreanTriple.PosPrimitiveTriple`, `PythagoreanTriple.posPrimitiveTriple_def`, `PythagoreanTriple.instCountablePosPrimitiveTriple`, `PythagoreanTriple.summable_inv_two_mul_hyp_sq`, `PythagoreanTriple.summable_inv_hyp_sq`, `PythagoreanTriple.tsum_inv_hyp_sq_eq_two_mul`, `PythagoreanTriple.sum_posPrimitiveBelow_inv_two_mul_hyp_sq_le_tsum`, `PythagoreanTriple.tsum_inv_two_mul_hyp_sq_gt`, `PythagoreanTriple.tsum_inv_two_mul_hyp_sq_lt_six_hundredths`, `PythagoreanTriple.tsum_inv_two_mul_hyp_sq_lt`, `PythagoreanTriple.sum_posPrimitiveBelow_inv_two_mul_hyp_sq_lt`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Lehmer 1900](https://doi.org/10.2307/2369728), *Asymptotic Evaluation of Certain Totient Sums*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Complex Matrix Representation, Primitive Pythagorean Products, and Quartic Obstructions

`PaperLib.NumberTheory.EulerBrick.PythagoreanProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/EulerBrick/PythagoreanProduct.lean) · 83 public theorems · 3 definitions · 926 lines

Foundational arithmetic infrastructure for Euler bricks and rational cuboids:

1. **$2 \times 2$ real matrix representation of $\mathbb{C}$ and Brahmagupta–Fibonacci identities**: `Complex.complexBlock` and `Complex.complexBlockRingHom` realize $x + y i \mapsto \begin{pmatrix} x & y \\ -y & x \end{pmatrix}$ as an injective ring homomorphism $\mathbb{C} \hookrightarrow M_2(\mathbb{R})$ intertwining conjugation with transposition and `Complex.normSq` with `Matrix.det`. Determinant multiplicativity recovers both Brahmagupta–Fibonacci identities, paired with ring-polymorphic `brahmagupta_fibonacci_sub` and `brahmagupta_fibonacci_add`.
2. **Primitive positive Pythagorean triples and scaled Euclid parametrization**: `PythagoreanTriple.IsPosPrimitive`, equivalence with $\gcd(x, y, z) = 1$, parity and bound properties, normalization of arbitrary positive triples, Euclid's bidirectional classification (`PythagoreanTriple.isPosPrimitive_iff_euclid`), and scaled Euclid parametrizations.
3. **Brahmagupta–Sierpiński product and sharp primitivity**: multiplying $(a, b, c)$ and $(d, e, f)$ gives two triples of hypotenuse $c f$ whose leg-gcds divide $\gcd(c^2, f^2)$, so $\gcd(c, f) = 1$ yields two distinct positive primitive triples, with sharpness witnessed by $(4, 3, 5)$ and $(24, 7, 25)$.
4. **Coprime square splitting, Fermat quartic descent, and Fauquembergue's identity**: coprime square splitting on $\mathbb{Z}_{\ge 0}$, Fermat's nonexistence theorems for $a^4 + b^4 = c^2$, $x^4 - y^4 = z^2$, and simultaneous $u^2 \pm v^2 = \square$, and Fauquembergue's identity $(a b)^4 + (a c)^4 + (b c)^4 = (c^4 - a^2 b^2)^2$ for $a^2 + b^2 = c^2$.

**Main declarations**

- `Complex.complexBlock`, `Complex.complexBlockRingHom`, `Complex.det_complexBlock`, `Complex.det_complexBlock_mul`, `Complex.det_complexBlock_mul_conj`, `brahmagupta_fibonacci_sub`, `brahmagupta_fibonacci_add`.
- `PythagoreanTriple.IsPosPrimitive`, `PythagoreanTriple.isPosPrimitive_iff_gcd_three`, `PythagoreanTriple.exists_pos_mul_isPosPrimitive`, `PythagoreanTriple.isPosPrimitive_iff_euclid`, `PythagoreanTriple.exists_scaled_euclid`, `PythagoreanTriple.exists_scaled_euclid_of_odd_left`.
- `PythagoreanTriple.prod_sub`, `PythagoreanTriple.prod_add`, `PythagoreanTriple.IsPosPrimitive.gcd_prod_sub_dvd_gcd_sq`, `PythagoreanTriple.IsPosPrimitive.prod_abs_sub`, `PythagoreanTriple.IsPosPrimitive.prod_add_abs_sub`, `PythagoreanTriple.IsPosPrimitive.prod_legs_ne`, `PythagoreanTriple.exists_isPosPrimitive_not_isPosPrimitive_prod`.
- `Int.isSquare_of_mul_sq_left`, `Int.isSquare_mul_iff_of_gcd_eq_one`, `Int.isSquare_and_isSquare_of_isSquare_mul_pairs`, `Int.not_isSquare_pow_four_add_pow_four`, `PythagoreanTriple.not_sq_legs`, `Int.not_pow_four_sub_pow_four_eq_sq`, `Int.not_sq_add_sq_and_sq_sub_sq`, `fauquembergue_quartic_identity`, `PythagoreanTriple.fauquembergue_quartic_sum`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Leech 1977](https://doi.org/10.1080/00029890.1977.11994405), *The Rational Cuboid Revisited*; [Bremner 1988](https://doi.org/10.1216/rmj-1988-18-1-105), *The rational cuboid a quartic surface*; [Rathbun & Granlund 1994](https://doi.org/10.2307/2153431), *The Classical Rational Cuboid Table of Maurice Kraitchik*


