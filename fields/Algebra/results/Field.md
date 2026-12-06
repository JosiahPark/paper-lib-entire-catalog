# Field

Area `PaperLib.Algebra.Field` of DeepMind's PaperLib: 9 modules, 325 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 19 | Inversion Identities, Binomial Inverse, and Hua's Identity on Division Rings |
| `Centralizer` | 31 | Center, Centralizers, Normal Subfields, and the Cartan–Brauer–Hua Theorem |
| `Conic` | 18 | Sharpness and Dichotomy for Nonzero Coordinate Points on Binary Conics |
| `CrossRatio` | 40 | Affine Cross-Ratios and Harmonic Quadruples over a Field |
| `Finite/SubgroupLagrange` | 35 | Vanishing and Lagrange Basis Polynomials on Finite Multiplicative Subgroups |
| `FiniteUnion` | 15 | Finite Unions of Proper Subfields and Intermediate Fields |
| `G2OctonionBiderivInterop/BiderivationKillingBridge` | 81 | Compact $G_2$ Quaternion Derivations, Short-Root Trace Forms, and Symmetric Biderivation Vanishing |
| `JordanHom` | 37 | Jordan Ring Homomorphisms, the Herstein–Jacobson–Rickart Theorem, and Hua's Theorem |
| `OrbitWeight/Basic` | 49 | Orbit Multiplicity Functions, Generating Polynomials, and Base-`p` Digit Decompositions |

### Inversion Identities, Binomial Inverse, and Hua's Identity on Division Rings

`PaperLib.Algebra.Field.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/Basic.lean) · 19 public theorems · 0 definitions · 241 lines

This module bridges `TauCeti.Algebra.Field.Basic` and develops foundational rational identities under inversion in a (not necessarily commutative) division ring `D`: the symmetric factorization and reciprocals of a difference of inverses, the scalar Woodbury/Searle binomial inverse formula for `(1 + b * a)⁻¹`, Hua's identity expressing the Jordan triple product `a * b * a` purely via addition, subtraction, and inversion, the resulting closure of inversion-stable additive subgroups under Jordan triple products `a * b * a` and squares `a ^ 2`, and explicit Cayley conjugation of square roots of `-1` via `1 - u * x`.

**Main declarations**

- `DivisionRing.inv_sub_inv_right`: `a⁻¹ - b⁻¹ = b⁻¹ * (b - a) * a⁻¹` for nonzero `a`, `b`.
- `DivisionRing.inv_inv_sub_inv`: `(a⁻¹ - b⁻¹)⁻¹ = b * (b - a)⁻¹ * a` for nonzero `a`, `b`.
- `DivisionRing.inv_inv_sub_inv'`: `(a⁻¹ - b⁻¹)⁻¹ = a * (b - a)⁻¹ * b` for nonzero `a`, `b`.
- `DivisionRing.mul_inv_sub_mul_comm`: `a * (b - a)⁻¹ * b = b * (b - a)⁻¹ * a` for all `a`, `b`.
- `DivisionRing.one_add_mul_ne_zero_iff`: `1 + a * b ≠ 0 ↔ 1 + b * a ≠ 0`.
- `DivisionRing.inv_one_add_mul_mul`: `(1 + b * a)⁻¹ * b = b * (1 + a * b)⁻¹` for all `a`, `b`.
- `DivisionRing.inv_one_add_mul`: `(1 + b * a)⁻¹ = 1 - b * (1 + a * b)⁻¹ * a` when `1 + a * b ≠ 0`.
- `DivisionRing.inv_sub_ne_zero_of_mul_ne_one`: `b⁻¹ - a ≠ 0` when `b ≠ 0` and `a * b ≠ 1`.
- `DivisionRing.inv_add_inv_sub_ne_zero`: `a⁻¹ + (b⁻¹ - a)⁻¹ ≠ 0` when `a ≠ 0`, `b ≠ 0`, and `a * b ≠ 1`.
- `DivisionRing.inv_inv_add_inv_sub`: `(a⁻¹ + (b⁻¹ - a)⁻¹)⁻¹ = a - a * b * a` when `a ≠ 0`, `b ≠ 0`, and `a * b ≠ 1`.
- `DivisionRing.sub_inv_inv_add_inv_sub`: `a - (a⁻¹ + (b⁻¹ - a)⁻¹)⁻¹ = a * b * a` when `a ≠ 0`, `b ≠ 0`, and `a * b ≠ 1`.
- `DivisionRing.mul_self_mem_of_inv_mem`: an additive subgroup closed under nonzero inversion is closed under the Jordan triple product `a * b * a`.
- `DivisionRing.sq_mem_of_inv_mem`: an additive subgroup containing `1` and closed under nonzero inversion is closed under squares `a ^ 2`.
- `DivisionRing.inv_eq_neg_of_sq_eq_neg_one`: `x⁻¹ = -x` when `x ^ 2 = -1`.
- `DivisionRing.mul_eq_one_iff_eq_neg_of_sq_eq_neg_one`: `u * x = 1 ↔ u = -x` when `x ^ 2 = -1`.
- `DivisionRing.one_sub_mul_ne_zero_of_mul_ne_one`: `1 - u * x ≠ 0` when `u * x ≠ 1`.
- `DivisionRing.conj_one_sub_mul_of_sq_eq_neg_one`, `DivisionRing.conj_one_sub_mul_of_ne_neg`: explicit Cayley conjugation `(1 - u * x) * x * (1 - u * x)⁻¹ = u` for square roots of `-1` satisfying `u * x ≠ 1` (equivalently `u ≠ -x`).
- `DivisionRing.exists_hua_witness_rat`: non-vacuity witness for Hua's identity over `ℚ`.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*; [Brauer 1949](https://doi.org/10.1090/s0002-9904-1949-09264-9), *On a theorem of H. Cartan*


### Center, Centralizers, Normal Subfields, and the Cartan–Brauer–Hua Theorem

`PaperLib.Algebra.Field.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/Centralizer.lean) · 31 public theorems · 3 definitions · 382 lines

For a division ring `D`, the center and the centralizer of any subset `s : Set D` are closed under multiplicative inversion and therefore form subfields (`Subfield.center D` and `Subfield.centralizer s`), with `Subfield.center D` carrying a canonical commutative `Field` instance extending `Subfield.toDivisionRing`.

**Main declarations**

- `Subfield.center`
- `Subfield.coe_center`
- `Subfield.center_toSubring`
- `Subfield.mem_center_iff`
- `Subfield.instFieldCenter`
- `Subfield.center_eq_top`
- `Subfield.centralizer`
- `Subfield.coe_centralizer`
- `Subfield.centralizer_toSubring`
- `Subfield.mem_centralizer_iff`
- `Subfield.center_le_centralizer`
- `Subfield.centralizer_le`
- `Subfield.centralizer_empty`
- `Subfield.centralizer_univ`
- `Subfield.centralizer_eq_top_iff_subset`
- `Subfield.centralizer_union`
- `Subfield.subset_centralizer_centralizer`
- `Subfield.closure_le_centralizer_centralizer`
- `Subfield.centralizer_setCentralizer_setCentralizer`
- `Subfield.centralizer_centralizer_centralizer`
- `Subfield.IsNormal`
- `Subfield.isNormal_def`
- `Subfield.isNormal_iff`
- `Subfield.isNormal_iff_units`
- `Subfield.isNormal_top`
- `Subfield.isNormal_bot`
- `Subfield.isNormal_center`
- `Subfield.IsNormal.of_le_center`
- `Subfield.IsNormal.inf`
- `Subfield.IsNormal.commute_of_notMem`
- `Subfield.IsNormal.eq_top_or_le_center`
- `Subfield.isNormal_iff_eq_top_or_le_center`
- `Subfield.closure_conjugates_eq_top_of_notMem_center`
- `Subfield.exists_subfield_not_isNormal_quaternionRat`
- `Subfield.exists_subfield_isNormal_ne_top_quaternionRat`

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Brauer 1949](https://doi.org/10.1090/s0002-9904-1949-09264-9), *On a theorem of H. Cartan*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*


### Sharpness and Dichotomy for Nonzero Coordinate Points on Binary Conics

`PaperLib.Algebra.Field.Conic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/Conic.lean) · 18 public theorems · 0 definitions · 274 lines

Over every field `F` satisfying `5 < Cardinal.mk F` and `(2 : F) ≠ 0`, every binary conic `a ^ 2 + b ^ 2 * δ = 1` admits a rational point `(a, b)` with `a ≠ 0` and `b ≠ 0` (`PaperLib.Field.exists_sq_add_sq_mul_eq_one`). This module exposes that existence theorem and establishes unconditionally under standard Lean axioms that neither hypothesis can be weakened, recording also the characteristic dichotomy over rational function fields `RatFunc K`:

- Over `ZMod 3` (characteristic `3 ≠ 2`, cardinality `3`) and `ZMod 5` (characteristic `5 ≠ 2`, cardinality `5`), every solution to `a ^ 2 + b ^ 2 = 1` satisfies `a = 0` or `b = 0`, so the unit circle `a ^ 2 + b ^ 2 * 1 = 1` has no point with both coordinates nonzero.
- Over any field `F` of characteristic `2`, if `δ : F` is not a square (`¬ IsSquare δ`), then every solution `(a, b)` to `a ^ 2 + b ^ 2 * δ = 1` is `(1, 0)`.
- Over any integral domain `K`, `RatFunc K` is infinite (hence `5 < Cardinal.mk (RatFunc K)`). When `K` is a field with `(2 : K) ≠ 0`, every binary conic `a ^ 2 + b ^ 2 * δ = 1` over `RatFunc K` has a solution with `a ≠ 0` and `b ≠ 0`; by contrast, when `CharP K 2`, elements of odd `RatFunc.intDegree` (in particular `RatFunc.X`) are non-squares, so `a ^ 2 + b ^ 2 * RatFunc.X = 1` has no solution in `RatFunc K` (in particular in `RatFunc (ZMod 2)`, which has cardinality `> 5`) with both coordinates nonzero.

**Main results**

- `PaperLib.ZMod.eq_zero_or_eq_zero_of_sq_add_sq_eq_one_zmod_three`: in `ZMod 3`, `a ^ 2 + b ^ 2 = 1` forces `a = 0 ∨ b = 0`.
- `PaperLib.ZMod.not_exists_ne_zero_sq_add_sq_eq_one_zmod_three`: in `ZMod 3`, there are no nonzero `a, b` with `a ^ 2 + b ^ 2 * 1 = 1`.
- `PaperLib.ZMod.eq_zero_or_eq_zero_of_sq_add_sq_eq_one_zmod_five`: in `ZMod 5`, `a ^ 2 + b ^ 2 = 1` forces `a = 0 ∨ b = 0`.
- `PaperLib.ZMod.not_exists_ne_zero_sq_add_sq_eq_one_zmod_five`: in `ZMod 5`, there are no nonzero `a, b` with `a ^ 2 + b ^ 2 * 1 = 1`.
- `PaperLib.Field.exists_sq_add_sq_mul_eq_one`: over any field `F` with `NeZero (2 : F)` and `5 < Cardinal.mk F`, every conic `a ^ 2 + b ^ 2 * δ = 1` admits a solution with `a ≠ 0` and `b ≠ 0`.
- `PaperLib.Field.eq_one_and_eq_zero_of_sq_add_sq_mul_eq_one_of_not_isSquare`: over any characteristic-`2` field `F` and non-square `δ : F`, `a ^ 2 + b ^ 2 * δ = 1` forces `a = 1 ∧ b = 0`.
- `PaperLib.Field.not_exists_ne_zero_sq_add_sq_mul_eq_one_of_not_isSquare`: over any characteristic-`2` field `F` and non-square `δ : F`, `a ^ 2 + b ^ 2 * δ = 1` has no solution with `a ≠ 0` and `b ≠ 0`.
- `PaperLib.Field.exists_ne_zero_sq_add_sq_mul_sq_eq_one`: over any characteristic-`2` field `F` and `c ≠ 1`, `a ^ 2 + b ^ 2 * c ^ 2 = 1` admits a solution with `a ≠ 0` and `b ≠ 0`.
- `PaperLib.RatFunc.instInfinite`: `RatFunc K` is infinite for any integral domain `K` (scoped in `PaperLib.RatFunc`).
- `PaperLib.RatFunc.natCast_lt_card`: `(n : Cardinal) < Cardinal.mk (RatFunc K)` for any integral domain `K` and natural number `n`.
- `PaperLib.RatFunc.five_lt_card`: `5 < Cardinal.mk (RatFunc K)` for any integral domain `K`.
- `PaperLib.RatFunc.card_ratFunc_zmod_two_gt_five`: `5 < Cardinal.mk (RatFunc (ZMod 2))`.
- `PaperLib.RatFunc.exists_sq_add_sq_mul_eq_one`: over any field `K` with `NeZero (2 : K)`, every conic `a ^ 2 + b ^ 2 * δ = 1` over `RatFunc K` admits a solution with `a ≠ 0` and `b ≠ 0`.
- `PaperLib.RatFunc.not_isSquare_of_odd_intDegree`: every nonzero element of `RatFunc K` of odd `RatFunc.intDegree` is a non-square.
- `PaperLib.RatFunc.not_isSquare_X`: `RatFunc.X` is not a square in `RatFunc K`.
- `PaperLib.RatFunc.eq_one_and_eq_zero_of_sq_add_sq_mul_X_eq_one`: over any field `K` of characteristic `2`, `a ^ 2 + b ^ 2 * RatFunc.X = 1` in `RatFunc K` implies `a = 1 ∧ b = 0`.
- `PaperLib.RatFunc.eq_zero_of_sq_add_sq_mul_X_eq_one`: in `RatFunc (ZMod 2)`, `a ^ 2 + b ^ 2 * RatFunc.X = 1` implies `b = 0`.
- `PaperLib.RatFunc.not_exists_ne_zero_sq_add_sq_mul_X_eq_one_of_charTwo`: over any field `K` of characteristic `2`, `a ^ 2 + b ^ 2 * RatFunc.X = 1` has no solution in `RatFunc K` with `a ≠ 0` and `b ≠ 0`.
- `PaperLib.RatFunc.not_exists_ne_zero_sq_add_sq_mul_X_eq_one`: in `RatFunc (ZMod 2)`, there are no nonzero `a, b` with `a ^ 2 + b ^ 2 * RatFunc.X = 1`.

**Sources**: [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*


### Affine Cross-Ratios and Harmonic Quadruples over a Field

`PaperLib.Algebra.Field.CrossRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/CrossRatio.lean) · 40 public theorems · 3 definitions · 422 lines

Flags: 2 formalization caveats

This module bridges `TauCeti.Algebra.Field.LinearFractional` and develops the algebraic theory of the affine cross-ratio `(d - a) * (b - c) / ((d - c) * (b - a))`, its nonvanishing and non-unit criteria, its Klein four-group invariance and anharmonic `S₃` symmetries, injectivity and cross-ratio invariance under maps with factorized difference quotients and Möbius transformations, harmonic quadruples `2 * (a * c + b * d) = (a + c) * (b + d)` and their classical characterizations (cross-ratio `-1`, Newton's midpoint relation, Descartes' reciprocal relation), and the involutive harmonic conjugate operator.

**Main declarations**

- `Field.crossRatio`: affine cross-ratio `(d - a) * (b - c) / ((d - c) * (b - a))` over a field.
- `Field.crossRatio_def`: explicit formula for `Field.crossRatio`.
- `Field.crossRatio_self_fourth_first`, `Field.crossRatio_self_second_third`, `Field.crossRatio_fourth_eq_second`: boundary evaluations at `d = a`, `b = c`, and `d = b`.
- `Field.crossRatio_ne_zero_iff`, `Field.crossRatio_ne_zero`, `Field.crossRatio_ne_one_iff`, `Field.crossRatio_ne_one`: nonvanishing and non-unit criteria for `Field.crossRatio`.
- `Field.crossRatio_swap_pairs`, `Field.crossRatio_swap_both`, `Field.crossRatio_reverse`: Klein four-group symmetries preserving `Field.crossRatio`.
- `Field.crossRatio_swap_first_second`, `Field.crossRatio_swap_third_fourth`, `Field.crossRatio_swap_first_third`, `Field.crossRatio_swap_second_fourth`, `Field.crossRatio_swap_second_third`: anharmonic `S₃` transformations of `Field.crossRatio`.
- `Field.crossRatio_mul_crossRatio`: multiplicative cocycle identity in the second/fourth slots.
- `Field.injOn_of_sub_eq_div`, `Field.crossRatio_comp_of_sub_eq_div`, `Field.injOn_moebius`, `Field.moebius_ne_moebius`, `Field.crossRatio_moebius`: injectivity, distinctness preservation, and cross-ratio invariance under maps with factorized difference quotients and linear fractional transformations.
- `Field.IsHarmonicQuadruple`, `Field.isHarmonicQuadruple_def`, `Field.isHarmonicQuadruple_iff`: cleared-denominator harmonicity predicate `2 * (a * c + b * d) = (a + c) * (b + d)` over a commutative ring, together with dihedral symmetries `Field.IsHarmonicQuadruple.swap_first_third`, `Field.IsHarmonicQuadruple.swap_second_fourth`, and `Field.IsHarmonicQuadruple.swap_pairs`.
- `Field.crossRatio_eq_neg_one_iff`, `Field.isHarmonicQuadruple_iff_mul_sub_midpoint`, `Field.isHarmonicQuadruple_iff_inv_add_inv`, `Field.isHarmonicQuadruple_tfae`: equivalent characterizations of harmonic quadruples.
- `Field.harmonicConjugate`, `Field.harmonicConjugate_def`, `Field.harmonicConjugate_swap`, `Field.harmonicConjugate_zero_left`, `Field.isHarmonicQuadruple_harmonicConjugate`, `Field.eq_harmonicConjugate_iff`, `Field.two_mul_harmonicConjugate_ne_add`, `Field.harmonicConjugate_involutive`: affine harmonic conjugate and its involution property.
- `Field.exists_isHarmonicQuadruple_rat`, `Field.exists_not_isHarmonicQuadruple_rat`: non-vacuity and non-tautology witnesses over `ℚ`.

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Vanishing and Lagrange Basis Polynomials on Finite Multiplicative Subgroups

`PaperLib.Algebra.Field.Finite.SubgroupLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/Finite/SubgroupLagrange.lean) · 35 public theorems · 4 definitions · 423 lines

Flags: 1 formalization caveat

This module develops the theory of vanishing polynomials, univariate Lagrange basis polynomials, first-moment interpolation, and bivariate Lagrange kernels on a finite multiplicative subgroup `H : Subgroup Fˣ` of the unit group of a field `F`, under standard Lean axioms.

**Main definitions**

- `Field.SubgroupLagrange.subgroupNodes`: the finite set of nodes in `Fˣ` belonging to `H`.
- `Field.SubgroupLagrange.vanishingPoly`: the subgroup vanishing polynomial $Z_H(X) = X^{|H|} - 1$.
- `Field.SubgroupLagrange.subgroupLagrangeBasis`: the univariate Lagrange basis polynomial $\Delta_h(X)$ for $h \in H$.
- `Field.SubgroupLagrange.subgroupBivariateLagrange`: the off-diagonal rational form of the bivariate Lagrange kernel $\Lambda_H(x, y) = \frac{Z_H(x) y - x Z_H(y)}{|H| (x - y)}$.

**Main results**

- `Field.SubgroupLagrange.nodal_subgroupNodes_eq_vanishingPoly`: identifies the nodal polynomial on `H` with $Z_H(X) = X^{|H|} - 1$.
- `Field.SubgroupLagrange.card_subgroup_cast_ne_zero`: proves `(|H| : F) ≠ 0` in any field `F` containing a finite subgroup `H ≤ Fˣ`.
- `Field.SubgroupLagrange.subgroupLagrangeBasis_eq_vanishingPoly_div` and `Field.SubgroupLagrange.mul_X_sub_C_subgroupLagrangeBasis`: closed-form factorization of $\Delta_h(X)$ in terms of $Z_H(X)$.
- `Field.SubgroupLagrange.sum_C_mul_subgroupLagrangeBasis_eq_X`: first-moment Lagrange interpolation $\sum_{h \in H} h \cdot \Delta_h(X) = X$ when `1 < Fintype.card H`.
- `Field.SubgroupLagrange.subgroupBivariateLagrange_eq_sum_subgroupLagrangeBasis_mul`: proves $\Lambda_H(x, y) = \sum_{h \in H} \Delta_h(x) \Delta_h(y)$ for all $x \neq y$ in `F`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*


### Finite Unions of Proper Subfields and Intermediate Fields

`PaperLib.Algebra.Field.FiniteUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/FiniteUnion.lean) · 15 public theorems · 2 definitions · 510 lines

A field cannot be written as the union of finitely many proper subfields (Białynicki-Birula–Browkin– Schinzel theorem): whenever a finite family or finite collection of subfields covers a field `K`, at least one of them equals `⊤`. Equivalently, for any finite collection of proper subfields (or proper intermediate fields of an arbitrary extension `L / K`), there exists an element of `K` (respectively `L`) avoiding every member of the collection.

**Main declarations**

- `Subfield.eq_top_of_biUnion_eq_univ`, `Subfield.eq_top_of_iUnion_eq_univ`, `Subfield.eq_top_mem_of_sUnion_eq_univ`: if a finite union of subfields of a field `K` covers `K`, at least one subfield equals `⊤`.
- `Subfield.exists_notMem_of_finset_ne_top`, `Subfield.exists_notMem_of_ne_top`, `Subfield.exists_notMem_of_finite_ne_top`: existence of an element outside every proper subfield in a finite family or finite set.
- `IntermediateField.eq_top_of_biUnion_eq_univ`, `IntermediateField.eq_top_of_iUnion_eq_univ`, `IntermediateField.eq_top_mem_of_sUnion_eq_univ`, `IntermediateField.exists_notMem_of_finset_ne_top`, `IntermediateField.exists_notMem_of_ne_top`, `IntermediateField.exists_notMem_of_finite_ne_top`: corresponding results for intermediate fields of an arbitrary field extension `L / K`.
- `Subfield.exists_notMem_two_proper_ratFunc_rat`: infinite-field example on `RatFunc ℚ` exhibiting two distinct proper subfields whose union avoids some element.
- `Subfield.exists_notMem_two_proper_finite`: finite-field example on `GaloisField 2 6` exhibiting two proper subfields whose union avoids some element.
- `Subfield.iUnion_proper_eq_univ_algebraicClosure_rat`: counterexample showing that finiteness cannot be omitted, expressing `AlgebraicClosure ℚ` as the infinite union of its proper simple subextensions `ℚ⟮x⟯`.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Białynicki-Birula, Browkin & Schinzel 1959](https://doi.org/10.4064/cm-7-1-31-32), *On the representation of fields as finite unions of subfields*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*


### Compact $G_2$ Quaternion Derivations, Short-Root Trace Forms, and Symmetric Biderivation Vanishing

`PaperLib.Algebra.Field.G2OctonionBiderivInterop.BiderivationKillingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/G2OctonionBiderivInterop/BiderivationKillingBridge.lean) · 81 public theorems · 13 definitions · 1,377 lines

This module bridges three independent algebraic structures:

1. **Seven-dimensional $G_2$ short-root trace geometry** (`TauCeti.Algebra.Lie.G2.ShortRoot.AdmissibleLattice`): we construct the invariant symmetric trace bilinear form `shortRootTraceForm` on the Serre Lie algebra `Matrix.ToLieAlgebra ℚ CartanMatrix.G₂`, evaluate its exact Cartan Gram matrix `![![12, -6], ![-6, 4]]` (determinant `12 ≠ 0`) and root Gram matrix `![![6, 0], ![0, 2]]`, and prove exact Dynkin-index proportionality (`3/2` for the short simple root and `1/2` for the long simple root) against the Killing form of `SpecialLinear.sl (Fin 2) ℚ`.
2. **Compact $\mathfrak{so}(3)$ Lie subalgebra of inner quaternion derivations** (`PaperLib.Algebra.Octonion.CompactG2`): we realize the three normalized inner derivations `quatImagDeriv j : x ↦ 2⁻¹ • (ρ_j * x - x * ρ_j)` of `ℍ[ℝ]` as a 3-dimensional Lie subalgebra `quatImagBasis_derivation_lieSubalgebra` of `Module.End ℝ ℍ[ℝ]`, prove its cyclic $\mathfrak{so}(3)$ brackets, Casimir identity via `Quaternion.sum_quatImagBasis_mul_mul` and `Quaternion.sum_quatBasis_mul_mul_star`, negative-definite Killing form `κ(D_i, D_j) = -2 δ_{ij}`, `LieAlgebra.IsKilling`, and conjugation compatibility with `TauCeti.DivisionOctonionReal.quatEmbed` and `TauCeti.DivisionOctonionReal.frameEquiv`.
3. **Symmetric biderivation radical-center bounds, commutator projections, and abelian equivalences** (`PaperLib.Algebra.Lie.Biderivation.KillingVanishing`): we prove the structural bound `symmBiderivation_radical_center_bound` for reductive Lie algebras in characteristic zero (yielding vanishing of symmetric biderivations, $A_{BD}$-structures, and CPA-structures on `quatImagBasis_derivation_lieSubalgebra`), establish explicit `LieModule.commutatorProj` compatibility `commutatorProj_rationalSerre_compat` on the non-orphan wrapper `ShortRootModule (i : Fin 2)`, and construct the canonical equivalence `abelianLie_ofLinearEquiv_bideriv` together with semidirect-product radical containment and a concrete perfect semidirect-product witness over `ShortRootModule 0`.

**Main declarations**

- `Algebra.G2PrimeChevalleyInterop.shortRootCartan_trace_killing`: exact Cartan trace Gram matrix `![![12, -6], ![-6, 4]]` of the 7-dimensional rational $G_2$ short-root representation.
- `Algebra.G2PrimeChevalleyInterop.quatImagBasis_derivation_lieSubalgebra`: the 3-dimensional $\mathfrak{so}(3)$ Lie subalgebra of inner derivations of `ℍ[ℝ]`.
- `Algebra.G2PrimeChevalleyInterop.symmBiderivation_radical_center_bound`: central-radical bound and derived-series vanishing for symmetric Lie biderivations.
- `Algebra.G2PrimeChevalleyInterop.commutatorProj_rationalSerre_compat`: explicit coordinate formula and `rationalSerreRepresentation` equivariance for `LieModule.commutatorProj` (via `isKilling_sl_finTwo_rat`).
- `Algebra.G2PrimeChevalleyInterop.abelianLie_ofLinearEquiv_bideriv`: canonical linear equivalence between bilinear maps on `M` and Lie biderivations on `AbelianLie M`.

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Brešar 1995](https://doi.org/10.1006/jabr.1995.1069), *On Generalized Biderivations and Related Maps*; [Tang 2017](https://doi.org/10.1080/03081087.2017.1295433), *Biderivations of finite-dimensional complex simple Lie algebras*


### Jordan Ring Homomorphisms, the Herstein–Jacobson–Rickart Theorem, and Hua's Theorem

`PaperLib.Algebra.Field.JordanHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/JordanHom.lean) · 37 public theorems · 3 definitions · 529 lines

A map `f : R → S` between semirings is a *Jordan ring homomorphism* (`IsJordanRingHom f`) if it preserves `0`, `1`, addition, and the quadratic Jordan product `a * b * a` (`f (a * b * a) = f a * f b * f a`). Expressing the multiplicative law via `a * b * a` rather than `a ^ 2` gives the characteristic-free notion of Jordan homomorphism valid even in characteristic `2`.

**Main declarations**

- `IsJordanRingHom`
- `isJordanRingHom_def`
- `isJordanRingHom_iff`
- `IsJordanRingHom.map_zero`
- `IsJordanRingHom.map_one`
- `IsJordanRingHom.map_add`
- `IsJordanRingHom.map_mul_self`
- `IsJordanRingHom.toAddMonoidHom`
- `IsJordanRingHom.coe_toAddMonoidHom`
- `IsJordanRingHom.toAddMonoidHom_apply`
- `IsJordanRingHom.of_isCancelAdd`
- `IsJordanRingHom.id`
- `IsJordanRingHom.comp`
- `IsJordanRingHom.of_ringHomClass`
- `IsJordanRingHom.of_mulOpposite_ringHom`
- `IsJordanRingHom.map_sq`
- `IsJordanRingHom.map_pow`
- `IsJordanRingHom.map_units_inv`
- `IsJordanRingHom.isUnit_map`
- `IsJordanRingHom.map_neg`
- `IsJordanRingHom.map_sub`
- `IsJordanRingHom.map_mul_add_mul`
- `IsJordanRingHom.map_anticommutator`
- `IsJordanRingHom.jacobson_rickart_identity`
- `IsJordanRingHom.mul_or_mul_swap_of_noZeroDivisors`
- `isJordanRingHom_iff_ringHom_or_mulOpposite`
- `IsJordanRingHom.existsUnique_ringHom_of_commRing_target`
- `IsJordanRingHom.existsUnique_ringHom_of_commRing_source`
- `AddMonoidHom.injective_of_mul_map_inv_eq_one`
- `AddMonoidHom.isJordanRingHom_of_mul_map_inv_eq_one`
- `AddMonoidHom.eq_ringHom_or_mulOpposite_of_mul_map_inv_eq_one`
- `AddMonoidHom.existsUnique_ringHom_of_mul_map_inv_eq_one`
- `AddMonoidHom.map_one_ne_zero_of_equivariant`
- `AddMonoidHom.mul_comm_of_equivariant`
- `AddMonoidHom.isJordanRingHom_of_equivariant`
- `isJordanRingHom_star_quaternionRat`
- `exists_isJordanRingHom_not_map_mul_quaternionRat`
- `exists_addMonoidHom_not_isJordanRingHom_rat`
- `exists_not_isJordanRingHom_rat`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson & Rickart 1950](https://doi.org/10.1090/s0002-9947-1950-0038335-x), *Jordan homomorphisms of rings*; [Herstein 1956](https://doi.org/10.1090/s0002-9947-1956-0076751-6), *Jordan Homomorphisms*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*


### Orbit Multiplicity Functions, Generating Polynomials, and Base-`p` Digit Decompositions

`PaperLib.Algebra.Field.OrbitWeight.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Field/OrbitWeight/Basic.lean) · 49 public theorems · 14 definitions · 743 lines

This module develops foundational structures and identities for symmetric-group orbits on `Fin n → F` over a finite field `F` of prime-power cardinality `q = p ^ (e + 1)`:

- Prime-power parameters `PaperLib.FiniteField.cardPrime` (`p`), `PaperLib.FiniteField.cardExponent` (`e + 1`), and `PaperLib.FiniteField.cardExponentPred` (`e`), with `PaperLib.FiniteField.natCard_eq_cardPrime_pow_succ`.
- Orbit multiplicity functions `PaperLib.FiniteField.OrbitWeight F n` sending nonzero elements `a : Fˣ` to multiplicities `O.count a : ℕ` with `∑ a : Fˣ, O.count a ≤ n`, the canonical equivalence `PaperLib.FiniteField.orbitWeightEquivOrbit` with `S_n`-orbits on `Fin n → F`, orbit elementary symmetric values `PaperLib.FiniteField.orbitEsymm` (`s_k(O)`), and generating polynomials `PaperLib.FiniteField.genPolyFn` and `PaperLib.FiniteField.genPoly` (`G_O(x) = ∏_{a ∈ Fˣ} (1 + a x)^{O(a)} = ∑_{j=0}^n s_j(O) x^j`).
- Base-`p` digit truncation `PaperLib.FiniteField.truncDigits` (`O_{\{k\}}`), high-part remainder `PaperLib.FiniteField.remDigits` (`O^{[k]}`), and shifted remainder `PaperLib.FiniteField.shiftRemDigits` (`O^{[k]/p^{k+1}}`), establishing the generating polynomial factorization `PaperLib.FiniteField.genPoly_eq_mul_remDigits` and Frobenius power identity `PaperLib.FiniteField.genPoly_remDigits_eq_pow`, together with digit-by-digit recovery `PaperLib.FiniteField.truncDigits_succ_eq_iff` and `PaperLib.FiniteField.truncDigits_log_eq_self`.

**Main definitions**

- `PaperLib.FiniteField.cardPrime`, `PaperLib.FiniteField.cardExponent`, `PaperLib.FiniteField.cardExponentPred`: characteristic prime `p`, prime-power exponent `e + 1`, and predecessor `e` of a finite field `F`.
- `PaperLib.FiniteField.OrbitWeight`: multiplicity functions `O : Fˣ → ℕ` with `∑ a : Fˣ, O.count a ≤ n`, together with `PaperLib.FiniteField.orbitWeightOfVec`, `PaperLib.FiniteField.orbitMultiset`, `PaperLib.FiniteField.orbitWeightRep`, and `PaperLib.FiniteField.orbitWeightEquivOrbit`.
- `PaperLib.FiniteField.orbitEsymm`, `PaperLib.FiniteField.genPolyFn`, `PaperLib.FiniteField.genPoly`: orbit elementary symmetric values and generating polynomials.
- `PaperLib.FiniteField.truncDigits`, `PaperLib.FiniteField.remDigits`, `PaperLib.FiniteField.shiftRemDigits`: base-`p` digit truncation, high-part remainder, and shifted remainder of an `OrbitWeight`.

**Main results**

- `PaperLib.FiniteField.charP_cardPrime`, `PaperLib.FiniteField.prime_cardPrime`, `PaperLib.FiniteField.one_lt_cardPrime`, `PaperLib.FiniteField.pos_cardExponent`, `PaperLib.FiniteField.natCard_eq_cardPrime_pow_succ`, `PaperLib.FiniteField.cardPrime_dvd_natCard`, `PaperLib.FiniteField.one_lt_natCard`: prime-power cardinality bounds and identities for finite fields.
- `PaperLib.FiniteField.orbitWeightOfVec_eq_iff`, `PaperLib.FiniteField.orbitWeightEquivOrbit_apply`, `PaperLib.FiniteField.orbitWeightEquivOrbit_symm_mk`: bijection between `OrbitWeight F n` and `S_n`-orbits on `Fin n → F`.
- `PaperLib.FiniteField.genPoly_eq_sum`, `PaperLib.FiniteField.coeff_genPoly`, `PaperLib.FiniteField.genPoly_coeff_zero`, `PaperLib.FiniteField.natDegree_genPoly_le`, `PaperLib.FiniteField.genPolyFn_splits`, `PaperLib.FiniteField.genPolyFn_add`: coefficient expansion, splitting, and multiplicativity of generating polynomials.
- `PaperLib.FiniteField.genPoly_eq_mul_remDigits`, `PaperLib.FiniteField.genPoly_remDigits_eq_pow`, `PaperLib.FiniteField.truncDigits_log_eq_self`, `PaperLib.FiniteField.truncDigits_succ_eq_iff`: base-`p` generating polynomial factorization, Frobenius power law, stabilization, and digit recovery.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*


