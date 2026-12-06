# Quadratic Order

Area `PaperLib.NumberTheory.QuadraticOrder` of DeepMind's PaperLib: 18 modules, 637 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConductorLattice/Discriminant` | 32 | Quadratic Discriminants and the Fundamental-Conductor Decomposition |
| `ConductorLattice/Lattice` | 31 | Divisibility Poset and the Antitone Lattice of Quadratic Orders |
| `ConductorLattice/OverorderPicard` | 22 | Functorial Overorder Picard Surjections and Relative Class Number Formula |
| `HuaBound` | 22 | Hua's Bound for Real Quadratic L-Functions and Fundamental Pell Units |
| `HurwitzBound` | 19 | Landau–Gronwall Prime-Divisor Bounds and Hurwitz–Kronecker Class Number Envelopes |
| `IdealClassMonoid` | 27 | Ideal Class Monoid Stratification, Gauss Correspondence, and Hurwitz Class Numbers |
| `ImaginaryClassNumber` | 23 | Dirichlet's Finite Class Number Formula for Imaginary Quadratic Fields |
| `MultiplierOrder` | 81 | Galois Conjugation, Multiplier Orders, and Picard Inversion in Quadratic Orders |
| `NormOneEllipse` | 69 | Rational Points on the Norm-One Ellipse and Normalized Pell Triples |
| `NormOneSplitting` | 35 | Split Odd Primes, Prime Generators, and Ideal Factorization in Imaginary Quadratic Orders |
| `PellUnits/NarrowPicard` | 48 | Negative-Norm Units, Narrow-to-Wide Picard Dichotomy, and Quadratic Unit Index Finiteness |
| `PellUnits/OrderUnits` | 34 | Radical Element, Trace/Norm Identities, and Quadratic Order Unit Isomorphisms |
| `PellUnits/PellFour` | 42 | Signed `±4` Pell Solutions, Parity Congruence, and Brahmagupta Group Law |
| `PseudoLattice` | 63 | Real Pseudo-Lattices, Real Multiplication, and Möbius Homothety Equivalence |
| `RealClassNumber` | 22 | Analytic Class Number Formula for Real Quadratic Orders |
| `SingularPrime/Defs` | 22 | Conductor Contractions, Regular/Singular Prime Dichotomy, and Dedekind Orders |
| `SingularPrime/Kronecker` | 18 | Canonical Quadratic Orders and Kronecker Symbol Prime Trichotomy |
| `SingularPrime/Structure` | 27 | Singular Primes, Multiplier Overorders, and Invertibility Criteria in Quadratic Orders |

### Quadratic Discriminants and the Fundamental-Conductor Decomposition

`PaperLib.NumberTheory.QuadraticOrder.ConductorLattice.Discriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/ConductorLattice/Discriminant.lean) · 32 public theorems · 3 definitions · 333 lines

Flags: 1 formalization caveat

This module develops the fundamental-conductor decomposition $D = f^2 D_0$ of nonzero quadratic discriminants ($D \equiv 0, 1 \pmod{4}$), establishes existence and uniqueness of the fundamental discriminant part `Int.fundamentalDiscrPart` and conductor part `Int.conductorPart`, and realizes the canonical quadratic order $\mathbb{Z}[(D + \sqrt{D}) / 2]$ inside $K = \mathbb{Q}(\sqrt{D})$ as $\mathcal{O}_f = \mathbb{Z} + f \mathcal{O}_K$ with index $f$ and conductor $f \mathcal{O}_K$.

**Main declarations**

- `Int.IsQuadraticDiscr`, `Int.fundamentalDiscrPart`, `Int.conductorPart`, `Int.isFundamentalDiscr_fundamentalDiscrPart`, `Int.conductorPart_pos`, `Int.eq_conductorPart_sq_mul_fundamentalDiscrPart`, `Int.eq_fundamentalDiscrPart_and_conductorPart_of_eq`, `Int.existsUnique_isFundamentalDiscr_mul_sq`, `Int.isSquare_iff_fundamentalDiscrPart_eq_one`, `Int.conductorPart_eq_one_iff_isFundamentalDiscr`: quadratic discriminants and $D = f^2 D_0$.
- `TauCeti.QuadraticOrder.discr_quadraticAlgebra_eq_fundamentalDiscrPart`, `TauCeti.QuadraticOrder.index_numberFieldOrder`, `TauCeti.QuadraticOrder.numberFieldOrder_eq_intAddMulOrder`, `TauCeti.QuadraticOrder.conductor_numberFieldOrder`: canonical quadratic order realization.
- `Int.fundamentalDiscrPart_and_conductorPart_neg_twelve`, `Int.fundamentalDiscrPart_and_conductorPart_neg_thirty_six`: concrete decomposition witnesses.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of the fundamental-conductor factorization D = f² D₀ and canonical quadratic algebra models. (32 declarations; Cox 2013; Cohen 1993)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Divisibility Poset and the Antitone Lattice of Quadratic Orders

`PaperLib.NumberTheory.QuadraticOrder.ConductorLattice.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/ConductorLattice/Lattice.lean) · 31 public theorems · 6 definitions · 623 lines

This module introduces the divisibility poset wrapper `Divisibility`, equips orders in a number field with their natural inclusion partial order and maximal-order top element, and establishes the antitone distributive lattice isomorphism between $(\mathbb{N}_+, \mid)$ and orders in a quadratic number field, realizing binary joins as $\gcd$-indexed additive sums, binary meets as $\mathrm{lcm}$-indexed intersections, and overorder posets as dual divisor posets of cardinality $\tau(f)$.

**Main declarations**

- `Divisibility`, `Divisibility.toDiv`, `Divisibility.instDistribLatticePNat`, `Divisibility.instOrderBotPNat`, `Divisibility.instPartialOrderDivisors`: divisibility poset and $\gcd$/$\mathrm{lcm}$ distributive lattice wrapper.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.instPartialOrder`, `TauCeti.GlobalNumberFields.NumberFieldOrder.instOrderTop`: inclusion partial order and maximal top element on `NumberFieldOrder K`.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.quadraticOrderIsoDualPNat`, `TauCeti.GlobalNumberFields.NumberFieldOrder.toRingOfIntegers_intAddMulOrder_inf`, `TauCeti.GlobalNumberFields.NumberFieldOrder.toSubalgebra_intAddMulOrder_inf`, `TauCeti.GlobalNumberFields.NumberFieldOrder.toSubmodule_intAddMulOrder_add`, `TauCeti.GlobalNumberFields.NumberFieldOrder.toSubalgebra_intAddMulOrder_sup`, `TauCeti.GlobalNumberFields.NumberFieldOrder.quadraticSup`, `TauCeti.GlobalNumberFields.NumberFieldOrder.quadraticInf`, `TauCeti.GlobalNumberFields.NumberFieldOrder.isLUB_quadraticSup`, `TauCeti.GlobalNumberFields.NumberFieldOrder.isGLB_quadraticInf`, `TauCeti.GlobalNumberFields.NumberFieldOrder.instDistribLattice`, `TauCeti.GlobalNumberFields.NumberFieldOrder.overorderOrderIsoDivisors`, `TauCeti.GlobalNumberFields.NumberFieldOrder.finite_overorders`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_overorders_eq_card_divisors`: antitone divisor isomorphisms, binary $\gcd$-sum join and $\mathrm{lcm}$-intersection meet, and overorder count.
- `TauCeti.QuadraticOrder.strict_lt_and_overorders_neg_twelve`: concrete strict-inclusion and overorder-cardinality witness in $\mathbb{Q}(\sqrt{-12})$.

**Literature-linked results**

- *theorem, exact match* — Antitone distributive lattice isomorphism between positive conductors under divisibility and orders in a quadratic number field. (31 declarations; Cox 2013; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Functorial Overorder Picard Surjections and Relative Class Number Formula

`PaperLib.NumberTheory.QuadraticOrder.ConductorLattice.OverorderPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/ConductorLattice/OverorderPicard.lean) · 22 public theorems · 1 definitions · 366 lines

This module establishes functoriality and surjectivity of the wide and narrow Picard extension homomorphisms $\mathrm{Pic}(\mathcal{O}) \twoheadrightarrow \mathrm{Pic}(\mathcal{O}')$ and $\mathrm{Pic}^+(\mathcal{O}) \twoheadrightarrow \mathrm{Pic}^+(\mathcal{O}')$ along arbitrary inclusions $\mathcal{O} \subseteq \mathcal{O}'$ of orders in a number field $K$, introduces the order unit subgroup `orderUnitRange` inside $\mathcal{O}_K^\times$ with its multiplicative index tower, and proves the relative Picard cardinality formula connecting $|\mathrm{Pic}(\mathcal{O}_f)|$ and $|\mathrm{Pic}(\mathcal{O}_g)|$ for $g \mid f$ in a quadratic number field.

**Main declarations**

- `TauCeti.GlobalNumberFields.NumberFieldOrder.mapInvertible_ofLE_contraction`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapPic_ofLE_picClass`, `TauCeti.GlobalNumberFields.NumberFieldOrder.narrowConductorModulus_dvd_narrowConductorModulus`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapNarrowPic_ofLE_narrowPicClass`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapPic_ofLE_comp_rayClassToPic`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapNarrowPic_ofLE_comp_rayClassToNarrowPic`: compatibility of ideal contraction and ray class surjections along $\mathcal{O} \subseteq \mathcal{O}'$.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.mapPic_ofLE_surjective`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapNarrowPic_ofLE_surjective`, `TauCeti.GlobalNumberFields.NumberFieldOrder.Hom.ofLE_comp`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapPic_ofLE_comp`, `TauCeti.GlobalNumberFields.NumberFieldOrder.mapNarrowPic_ofLE_comp`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_pic_dvd_of_le`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_narrowPic_dvd_of_le`: functorial Picard surjectivity and class-number divisibility along order inclusions.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.orderUnitRange`, `TauCeti.GlobalNumberFields.NumberFieldOrder.orderUnitRange_mono`, `TauCeti.GlobalNumberFields.NumberFieldOrder.relIndex_orderUnitRange_mul_index`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_pic_intAddMulOrder_mul_relIndex_mul_prod_eq`: unit-index tower and relative Picard cardinality identity for quadratic overorders.

**Literature-linked results**

- *theorem, exact match* — Functoriality, surjectivity, and exact relative class-number index formula for Picard groups along quadratic overorder inclusions. (22 declarations; Cox 2013; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Hua's Bound for Real Quadratic L-Functions and Fundamental Pell Units

`PaperLib.NumberTheory.QuadraticOrder.HuaBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/HuaBound.lean) · 22 public theorems · 1 definitions · 1,304 lines

This module formalizes Hua's (1942) double-character-sum estimate for primitive even Dirichlet characters, its extension via Möbius inversion to arbitrary positive nonsquare quadratic discriminants `Δ ≡ 0, 1 (mod 4)`, the resulting upper bound `‖L(1, χ_Δ)‖ < log Δ / 2 + 1` via double Abel summation, and the consequences for the fundamental positive-norm Pell unit `ε_Δ` and the classical Pell equation `x² - d y² = 1`.

**Main declarations**

- `DirichletCharacter.doubleCharSum`, `DirichletCharacter.doubleCharSum_def`, `DirichletCharacter.doubleCharSum_zero`, `DirichletCharacter.doubleCharSum_eq_sum_sum`, `DirichletCharacter.doubleCharSum_succ`, `DirichletCharacter.norm_doubleCharSum_le_mul_succ_div_two`: the second-order character partial sum `T(χ, n) = ∑_{m=1}^n ∑_{k=1}^m χ(k)` and its basic identities and trivial bound.
- `DirichletCharacter.doubleCharSum_sub_one_eq_zero`, `DirichletCharacter.doubleCharSum_add_level`, `DirichletCharacter.norm_doubleCharSum_le_of_isPrimitive_even`, `DirichletCharacter.norm_doubleCharSum_le_level_mul_sqrt_div_eight`: periodicity and Fejér–Parseval upper bounds `|T(χ, n)| ≤ (n + 1) √D / 2` and `|T(χ, n)| ≤ D √D / 8` for primitive even Dirichlet characters modulo `D ≥ 2`.
- `QuadraticOrder.norm_doubleCharSum_kroneckerChar_le`, `QuadraticOrder.exists_norm_doubleCharSum_kroneckerChar_le`: Möbius-inversion lifting of Hua's double-sum bound to every positive nonsquare quadratic discriminant `Δ = f² D`.
- `QuadraticOrder.hasSum_LFunction_kroneckerChar_one_doubleCharSum`, `QuadraticOrder.norm_LFunction_kroneckerChar_one_lt`, `QuadraticOrder.re_LFunction_kroneckerChar_one_lt`: double Abel summation for `L(1, χ_Δ)` and Hua's inequality `‖L(1, χ_Δ)‖ < log Δ / 2 + 1`.
- `QuadraticOrder.log_fundamentalPellUnit_lt_hua`: `log ε_Δ < √Δ (log Δ / 2 + 1)` for every positive nonsquare discriminant `Δ ≡ 0, 1 (mod 4)`.
- `Pell.IsFundamental.fundamentalPellUnit_four_mul_eq`, `Pell.IsFundamental.log_unit_lt_hua`, `Pell.IsFundamental.x_lt_hua`: identification `ε_{4d} = x + y √d` and Hua's exponential upper bound `x < (4 e² d)^{√d}` for the fundamental solution of Pell's equation `x² - d y² = 1`.
- `QuadraticOrder.log_fundamentalPellUnit_five_lt_hua`, `QuadraticOrder.log_fundamentalPellUnit_twenty_lt_hua`, `Pell.IsFundamental.isFundamental_mk_three_two`, `Pell.IsFundamental.pell_two_x_lt_hua`: concrete benchmark instantiations at fundamental `Δ = 5`, non-fundamental `Δ = 20`, and classical Pell `d = 2`.

**Literature-linked results**

- *theorem, exact match* — Hua's 1942 upper bound |L(1, χ_Δ)| &lt; (log Δ)/2 + 1 for nonsquare positive discriminants Δ and resulting upper bounds on fundamental Pell units. (22 declarations; Hua 1942; Cohen 1993)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Hua 1942](https://doi.org/10.1090/s0002-9904-1942-07768-8), *On the least solution of Pell's equation*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Landau–Gronwall Prime-Divisor Bounds and Hurwitz–Kronecker Class Number Envelopes

`PaperLib.NumberTheory.QuadraticOrder.HurwitzBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/HurwitzBound.lean) · 19 public theorems · 0 definitions · 1,026 lines

This module establishes unconditional upper bounds of Landau–Gronwall type on prime-divisor Euler products, reciprocal Euler totient ratios, and the sum-of-divisors function, and combines them with Dirichlet's imaginary quadratic class number bound and Cox's conductor-order formula to prove explicit and asymptotic upper bounds on primitive reduced forms, reduced positive-definite binary quadratic forms, and the Hurwitz class number (H. W. Lenstra Jr., *Ann. of Math.* (2) **126** (1987), Proposition 1.8).

**Main declarations**

- Landau–Gronwall Euler-product, totient, and abundancy bounds: `Nat.prod_primeFactors_one_add_inv_le_abundancyEulerProd`, `Nat.div_totient_eq_abundancyEulerProd`, `Nat.exists_abundancyEulerProd_le_log_log`, `Nat.exists_prod_primeFactors_one_add_inv_le_log_log`, `Nat.exists_div_totient_le_log_log`, `Nat.exists_abundancyIndex_le_log_log`, `ArithmeticFunction.exists_sigma_one_le_mul_log_log`.
- Explicit reduced-form and Hurwitz class number comparisons and conductor-product bounds: `QuadraticOrder.hurwitzClassNumber_le_card_reducedForms`, `QuadraticOrder.card_reducedForms_le_three_mul_hurwitzClassNumber`, `QuadraticOrder.card_primitiveReducedForms_le_of_isFundamentalDiscr`, `QuadraticOrder.card_primitiveReducedForms_le_sqrt_mul_log_mul_prod`, `QuadraticOrder.card_reducedForms_le_sqrt_mul_log_mul_abundancy_mul_prod`, `QuadraticOrder.hurwitzClassNumber_le_sqrt_mul_log_mul_abundancy_mul_prod`.
- Asymptotic class number envelopes and fourfold-prime-interval bounds: `QuadraticOrder.exists_card_primitiveReducedForms_le`, `QuadraticOrder.exists_card_reducedForms_le`, `QuadraticOrder.exists_hurwitzClassNumber_le`, `QuadraticOrder.exists_card_reducedForms_le_of_le_four_mul`, `QuadraticOrder.exists_hurwitzClassNumber_le_of_le_four_mul`.
- Concrete benchmark witnesses: `QuadraticOrder.hurwitzClassNumber_and_reducedForms_twelve_fifteen_witness`.

**Literature-linked results**

- *theorem, close match* — Landau–Gronwall prime-divisor product bounds and explicit upper envelopes for Hurwitz–Kronecker class numbers. (19 declarations; Cox 2013; Zagier 1975)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Zagier 1975](https://openalex.org/W182119968), *Nombres de classes et formes modulaires de poids 3/2*


### Ideal Class Monoid Stratification, Gauss Correspondence, and Hurwitz Class Numbers

`PaperLib.NumberTheory.QuadraticOrder.IdealClassMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/IdealClassMonoid.lean) · 27 public theorems · 9 definitions · 645 lines

This module classifies multiplier orders of fractional ideals over $\mathcal{O}_f = \mathbb{Z} + f \mathcal{O}_K$ in a quadratic number field $K$, constructs the scalar-forgetting multiplicative embeddings $\mathrm{Pic}(\mathcal{O}') \hookrightarrow \mathrm{ICM}(\mathcal{O})$ onto conductor strata, establishes the disjoint-union overorder stratification and cardinality formulas for $\mathrm{ICM}(\mathcal{O})$ and $\mathrm{ICM}(\mathcal{O}_f)$, and deduces the Gauss correspondence, proper automorphism count, and Hurwitz class number formula over the divisor lattice of overorders.

**Main declarations**

- `TauCeti.GlobalNumberFields.NumberFieldOrder.existsUnique_divisor_multiplierOrder`, `TauCeti.GlobalNumberFields.NumberFieldOrder.restrictNonzeroFractionalIdeals`, `TauCeti.GlobalNumberFields.NumberFieldOrder.picToIdealClassMonoid`, `TauCeti.GlobalNumberFields.NumberFieldOrder.idealClassMonoidEquivSigmaPicOverorders`, `TauCeti.GlobalNumberFields.NumberFieldOrder.idealClassMonoidIntAddMulOrderEquivSigmaPic`, `TauCeti.GlobalNumberFields.NumberFieldOrder.finite_idealClassMonoid_of_finrank_eq_two`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_idealClassMonoid_eq_sum_overorders`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_idealClassMonoid_intAddMulOrder`, `NumberFieldOrder.card_idealClassMonoid_intAddMulOrder_eq_sum_divisors`: overorder stratification and cardinality formulas for $\mathrm{ICM}(\mathcal{O})$ and $\mathrm{ICM}(\mathcal{O}_f)$.
- `TauCeti.BinaryQuadraticForm.posDefProperClassEquivPicIntAddMulOrderOfSqrt`, `TauCeti.BinaryQuadraticForm.posDefProperClassEquivPicIntAddMulOrder`, `TauCeti.BinaryQuadraticForm.stabilizerMulEquivUnitsIntAddMulOrderOfSqrt`, `TauCeti.BinaryQuadraticForm.stabilizerMulEquivUnitsIntAddMulOrder`, `TauCeti.BinaryQuadraticForm.card_stabilizer_eq_card_units_intAddMulOrder`, `TauCeti.BinaryQuadraticForm.card_units_intAddMulOrder_of_discr_neg`, `TauCeti.BinaryQuadraticForm.hurwitzClassNumber_eq_sum_divisors_pic_div_units`, `TauCeti.BinaryQuadraticForm.hurwitzClassNumber_mul_natAbs_discr`: Gauss correspondence, proper automorphism group isomorphism, and Hurwitz class number overorder formula.

**Literature-linked results**

- *theorem, exact match* — Partition of ICM(O_f) into Picard groups of overorders O_{f/d} and identity with the Hurwitz class number sum. (27 declarations; Cox 2013; Cohen 1993; Zagier 1975)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Zagier 1975](https://openalex.org/W182119968), *Nombres de classes et formes modulaires de poids 3/2*


### Dirichlet's Finite Class Number Formula for Imaginary Quadratic Fields

`PaperLib.NumberTheory.QuadraticOrder.ImaginaryClassNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/ImaginaryClassNumber.lean) · 23 public theorems · 0 definitions · 1,254 lines

This module proves Dirichlet's finite class number formula for imaginary quadratic fields, deduces the logarithmic class number bound `h_K = O(√|D_K| log |D_K|)` (and `O(√d log d)` on `ℚ(√-d)`), specializes the finite formula to `QuadraticAlgebra ℚ (-(d : ℤ) : ℚ) 0` for `d ≡ 3 (mod 4)` and prime `p ≡ 1, 3 (mod 4)`, establishes the Johnson–Mitchell quarter-interval Legendre symbol sum formula for primes `p ≡ 3 (mod 4)`, and verifies concrete class number benchmarks at `d = 3, 5, 7, 23` and Johnson–Mitchell checks at `p = 11, 23`.

**Main declarations**

- `DirichletCharacter.LFunction_fundamentalDiscriminantChar_one_of_neg`: exact finite-sum evaluation of `L(1, χ_D)` for any negative fundamental discriminant `D < 0`.
- `NumberField.two_mul_natAbs_discr_mul_classNumber_eq_neg_card_units_mul_sum`, `NumberField.classNumber_eq_neg_card_units_mul_sum_kroneckerSym`, `NumberField.classNumber_eq_neg_div_natAbs_discr_mul_sum_kroneckerSym`, `NumberField.two_mul_classNumber_div_card_units_eq_neg_sum`: Dirichlet's finite class number formula for arbitrary imaginary quadratic fields.
- `NumberField.classNumber_le_card_units_mul_sqrt_discr_mul_log`, `NumberField.classNumber_div_card_units_le_sqrt_discr_mul_log`, `QuadraticAlgebra.classNumber_div_card_units_neg_le`, `QuadraticAlgebra.classNumber_neg_le`: logarithmic class number bounds via `DirichletCharacter.norm_LFunction_one_le_one_add_log`.
- `Rat.not_isSquare_neg_natCast`, `QuadraticAlgebra.classNumber_neg_of_mod_four_eq_three`, `QuadraticAlgebra.classNumber_neg_prime_of_mod_four_eq_three`, `QuadraticAlgebra.two_mul_classNumber_div_card_units_neg_prime_three`, `QuadraticAlgebra.classNumber_neg_prime_of_mod_four_eq_one_eq_half_sum`, `QuadraticAlgebra.classNumber_neg_prime_of_mod_four_eq_one_eq_div_sum`: specializations to `QuadraticAlgebra ℚ (-(d : ℤ) : ℚ) 0`.
- `legendreSym.sum_Icc_eq_zero_of_mod_eight_eq_three`, `legendreSym.sum_Icc_eq_classNumber_of_mod_eight_eq_seven`: Johnson–Mitchell quarter-interval Legendre sum formulas.
- `QuadraticAlgebra.classNumber_neg_three`, `QuadraticAlgebra.classNumber_neg_five`, `QuadraticAlgebra.classNumber_neg_seven`, `QuadraticAlgebra.classNumber_neg_twenty_three`, `legendreSym.sum_Icc_eleven`, `legendreSym.sum_Icc_twenty_three`: concrete benchmark evaluations.

**Literature-linked results**

- *theorem, exact match* — Dirichlet's finite character-sum formula for imaginary quadratic class numbers and O(|D|^{1/2} log |D|) upper bounds. (23 declarations; Cox 2013; Cohen 1993)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Galois Conjugation, Multiplier Orders, and Picard Inversion in Quadratic Orders

`PaperLib.NumberTheory.QuadraticOrder.MultiplierOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/MultiplierOrder.lean) · 81 public theorems · 12 definitions · 1,117 lines

Galois conjugation on quadratic number fields and induced involutive automorphisms on orders, fractional ideals, ideal class monoids, and Picard groups; multiplier overorders and scalar restriction of fractional ideals; and the primitive quadratic polynomial formula for multiplier orders, explicit inverses, conjugate ideal products, and inversion on $\mathrm{Pic}(\mathcal{O})$.

**Main declarations**

- `TauCeti.GlobalNumberFields.quadraticFieldConj`, `NumberFieldOrder.Hom.mapIdealClassMonoid`, `NumberFieldOrder.conjHom`, `NumberFieldOrder.orderConj`, `NumberFieldOrder.fractionalIdealConj`, `NumberFieldOrder.picConj`, `IdealClassMonoid.conj`: quadratic conjugation and induced actions.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.multiplierOrder`, `NumberFieldOrder.restrictFractionalIdeal`, `IdealClassMonoid.multiplierOrder`: multiplier overorders and scalar restriction of fractional ideals.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.exists_zspan_pair_of_finrank_eq_two`, `NumberFieldOrder.multiplierOrder_and_mul_conj_of_zspan_pair`, `NumberFieldOrder.inv_mapFractionalIdeal_multiplierOrder`, `NumberFieldOrder.isUnit_mapFractionalIdeal_multiplierOrder`, `NumberFieldOrder.isUnit_iff_multiplierOrder_eq_self`, `NumberFieldOrder.exists_rat_pos_mul_fractionalIdealConj_of_isUnit`, `NumberFieldOrder.picConj_apply_eq_inv`, `NumberFieldOrder.picConj_apply_eq_self_iff`: primitive polynomial formula, explicit inverse over $\mathcal{O}(I)$, Picard inversion, and $2$-torsion.

**Literature-linked results**

- *theorem, exact match* — Picard inversion via Galois conjugation I · σ(I) = N(I) O when Multiplier(I) = O and exact conductor formula for multiplier orders. (81 declarations; Cox 2013; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Rational Points on the Norm-One Ellipse and Normalized Pell Triples

`PaperLib.NumberTheory.QuadraticOrder.NormOneEllipse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/NormOneEllipse.lean) · 69 public theorems · 13 definitions · 868 lines

This module establishes the foundational correspondence between the multiplicative group of rational points on the generalized Pell ellipse $x^2 + D y^2 = 1$, i.e., `unitary (QuadraticAlgebra ℚ (-(D : ℚ)) 0)`, and normalized positive integer solutions to $x^2 + D y^2 = z^2$ (and normalized Pythagorean triples when $D = 1$).

**Main declarations**

- `QuadraticAlgebra.mem_unitary_neg_natCast_iff`: characterizes elements of `unitary (QuadraticAlgebra ℚ (-(D : ℚ)) 0)` by $z_{\mathrm{re}}^2 + D z_{\mathrm{im}}^2 = 1$.
- `QuadraticAlgebra.omegaUnitary`: the imaginary unit $i \in G_1(\mathbb{Q})$.
- `QuadraticAlgebra.reducedDenom`, `QuadraticAlgebra.reducedRe`, `QuadraticAlgebra.reducedIm`: canonical reduced integer coordinates $(a, b, c) \in \mathbb{Z} \times \mathbb{Z} \times \mathbb{N}$ of $z = (a + b\sqrt{-D})/c$ with $c > 0$ and $\gcd(|a|, |b|, c) = 1$.
- `QuadraticAlgebra.IsNormalizedPellSolution`, `QuadraticAlgebra.normalizedPellSolutions`: predicate and finset for positive coprime solutions $(a, b, c)$ to $a^2 + D b^2 = c^2$.
- `QuadraticAlgebra.IsNormalizedPythagTriple`, `QuadraticAlgebra.normalizedPythagTriples`: predicate and finset for normalized Pythagorean triples ($D = 1$ with $a \le b$).
- `QuadraticAlgebra.ofPellSolution`, `QuadraticAlgebra.pellTripleOfNormOne`, `QuadraticAlgebra.pythagTripleOfNormOne`: maps between the norm-one group and normalized triples.
- `QuadraticAlgebra.equivNormalizedPellSolutionsOfDenom`, `QuadraticAlgebra.equivNormalizedPythagTriplesOfDenom`: explicit bijections between positive representatives and normalized solutions of denominator $c$.

**Literature-linked results**

- *theorem, close match* — Bijection between rational norm-one ellipse points and primitive positive integer solutions to x² + D y² = z², specializing to Euclid's Pythagorean parametrization. (69 declarations; Buell 1989; Cohen 1993)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Split Odd Primes, Prime Generators, and Ideal Factorization in Imaginary Quadratic Orders

`PaperLib.NumberTheory.QuadraticOrder.NormOneSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/NormOneSplitting.lean) · 35 public theorems · 7 definitions · 767 lines

For a positive squarefree integer $D \equiv 1, 2 \pmod 4$ such that every element of the class group $\mathrm{Cl}(\mathcal{O}_{\mathbb{Q}(\sqrt{-D})})$ has order dividing $2$, this module identifies $\mathcal{O}_{\mathbb{Q}(\sqrt{-D})} = \mathbb{Z}[\sqrt{-D}]$, characterizes its unit group, proves existence and uniqueness of canonical prime-denominator solutions to $a^2 + D b^2 = p^2$ at split odd primes $\bigl(\frac{-D}{p}\bigr) = 1$, and constructs the canonical prime generators $\zeta_p \in G_D(\mathbb{Q})$ together with their prime ideal factorizations.

**Main declarations**

- `QuadraticAlgebra.sqrtNegNat`, `QuadraticAlgebra.intOfCoords`: the integral generator $\sqrt{-D} \in \mathcal{O}_{\mathbb{Q}(\sqrt{-D})}$ and $\mathbb{Z}[\sqrt{-D}]$ coordinates.
- `QuadraticAlgebra.classGroup_sq_eq_one_of_classNumber_le_two`, `QuadraticAlgebra.units_eq_one_or_neg_one_of_one_lt`, `QuadraticAlgebra.units_eq_of_one`: elementary-$2$ class group condition and unit group identification.
- `QuadraticAlgebra.IsSplitOddPrime`, `QuadraticAlgebra.IsCanonPrimeSolution`: split odd primes and canonical prime-denominator solutions.
- `QuadraticAlgebra.existsUnique_canonPrimeSolution`: existence and uniqueness of prime solutions.
- `QuadraticAlgebra.splitPrimeGen`, `QuadraticAlgebra.splitPrimeIdeal`: canonical prime generators and split prime ideals $\mathfrak{p}_p$ with $(a_p + b_p\sqrt{-D})=\mathfrak{p}_p^2$.

**Literature-linked results**

- *theorem, close match* — Unique prime-square norm representations and principal-square ideal factorizations when Cl(ℚ(√-D)) has exponent dividing 2. (35 declarations; Cox 2013; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Negative-Norm Units, Narrow-to-Wide Picard Dichotomy, and Quadratic Unit Index Finiteness

`PaperLib.NumberTheory.QuadraticOrder.PellUnits.NarrowPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/PellUnits/NarrowPicard.lean) · 48 public theorems · 4 definitions · 676 lines

This module defines `TauCeti.GlobalNumberFields.NumberFieldOrder.HasNegOneNormUnit` for orders in number fields, establishes the narrow-to-wide Picard group dichotomy for orders in quadratic number fields, proves overorder relative unit-index parity and same-field separation witnesses in `ℚ(√5)`, and establishes finiteness and conductor-totient divisibility of the quadratic unit index `[(𝓞 K)ˣ : O_fˣ]`.

**Main declarations**

- `TauCeti.GlobalNumberFields.NumberFieldOrder.HasNegOneNormUnit`, `TauCeti.GlobalNumberFields.NumberFieldOrder.coe_norm_toSubalgebra`, `TauCeti.GlobalNumberFields.NumberFieldOrder.norm_rat_unit_eq_one_or_neg_one`, `TauCeti.GlobalNumberFields.NumberFieldOrder.hasNegOneNormUnit_iff_norm_int`, `TauCeti.GlobalNumberFields.NumberFieldOrder.unitsToRingOfIntegers`, `TauCeti.GlobalNumberFields.NumberFieldOrder.hasNegOneNormUnit_congr`, `TauCeti.GlobalNumberFields.NumberFieldOrder.not_hasNegOneNormUnit_of_isTotallyComplex`, `TauCeti.GlobalNumberFields.NumberFieldOrder.narrowToPic_bijective_of_isTotallyComplex`, `TauCeti.GlobalNumberFields.NumberFieldOrder.HasNegOneNormUnit.mono`, `TauCeti.GlobalNumberFields.NumberFieldOrder.two_dvd_relIndex_units_of_hasNegOneNormUnit`, `TauCeti.GlobalNumberFields.NumberFieldOrder.hasNegOneNormUnit_iff_of_odd_relIndex_units`: negative-norm units in general number-field orders and overorder unit-index parity.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.discr_lt_zero_iff_isTotallyComplex`, `TauCeti.GlobalNumberFields.NumberFieldOrder.narrowToPicMulEquivOfDiscrNeg`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_narrowPic_eq_card_pic_of_discr_lt_zero`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_ker_narrowToPic_le_two`, `TauCeti.GlobalNumberFields.NumberFieldOrder.ker_narrowToPic_eq_bot_iff_hasNegOneNormUnit`, `TauCeti.GlobalNumberFields.NumberFieldOrder.narrowToPic_bijective_iff_hasNegOneNormUnit`, `TauCeti.GlobalNumberFields.NumberFieldOrder.narrowToPicMulEquivOfHasNegOneNormUnit`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_ker_narrowToPic_of_discr_pos`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_narrowPic_eq_card_pic_iff_hasNegOneNormUnit`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_narrowPic_eq_two_mul_card_pic`: narrow-to-wide Picard group dichotomy for orders in quadratic number fields.
- `TauCeti.QuadraticOrder.hasNegOneNormUnit_numberFieldOrder_five`, `TauCeti.QuadraticOrder.not_hasNegOneNormUnit_numberFieldOrder_fortyFive`, `TauCeti.GlobalNumberFields.NumberFieldOrder.exists_hasNegOneNormUnit_and_not_same_field`: positive and negative witnesses separating `ℤ[(1 + √5) / 2]` and `ℤ + 3 ℤ[(1 + √5) / 2]`.
- `TauCeti.GlobalNumberFields.NumberFieldOrder.unitIndex_pos`, `TauCeti.GlobalNumberFields.NumberFieldOrder.finiteIndex_units`, `TauCeti.GlobalNumberFields.NumberFieldOrder.unitIndex_intAddMulOrder_pos`, `TauCeti.GlobalNumberFields.NumberFieldOrder.finiteIndex_units_intAddMulOrder`, `TauCeti.GlobalNumberFields.NumberFieldOrder.card_classGroup_dvd_card_pic_intAddMulOrder`, `TauCeti.GlobalNumberFields.NumberFieldOrder.unitIndex_intAddMulOrder_dvd_quotient_div_totient`, `TauCeti.GlobalNumberFields.NumberFieldOrder.unitIndex_intAddMulOrder_dvd_prod`: finiteness and conductor-totient divisibility of the quadratic unit index.

**Literature-linked results**

- *theorem, exact match* — Exact dichotomy |Pic⁺(O)| / |Pic(O)| ∈ {1, 2} governed by norm -1 units and finiteness of relative unit indices across overorders. (48 declarations; Cohen 1993; Cox 2013)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Radical Element, Trace/Norm Identities, and Quadratic Order Unit Isomorphisms

`PaperLib.NumberTheory.QuadraticOrder.PellUnits.OrderUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/PellUnits/OrderUnits.lean) · 34 public theorems · 11 definitions · 512 lines

This module defines the radical generator `δ_D = 2 ω - D` in `QuadraticAlgebra ℤ ((D - D ^ 2) / 4) D`, proves the trace and `4 N(z) = u ^ 2 - D * v ^ 2` identities on both the integral quadratic model and `TauCeti.QuadraticOrder.toSubalgebra D hD`, and constructs explicit multiplicative isomorphisms and norm-`-1` bijections between signed `±4` Pell solutions and quadratic order units.

**Main declarations**

- `TauCeti.QuadraticOrder.radicalGen`, `TauCeti.QuadraticOrder.radicalGen_sq`, `TauCeti.QuadraticOrder.trace_eq`, `TauCeti.QuadraticOrder.two_mul_eq_trace_add_im_mul_radicalGen`, `TauCeti.QuadraticOrder.four_mul_norm_eq_trace_sq_sub`, `TauCeti.QuadraticOrder.trace_equivToSubalgebra`, `TauCeti.QuadraticOrder.trace_toSubalgebra`, `TauCeti.QuadraticOrder.four_mul_norm_toSubalgebra`, `TauCeti.QuadraticOrder.isUnit_model_iff_norm_eq_one_or_neg_one`, `TauCeti.QuadraticOrder.isUnit_toSubalgebra_iff_norm_eq_one_or_neg_one`: the radical generator `δ_D`, trace/norm identities, and unit characterizations.
- `TauCeti.QuadraticOrder.pellFourMulEquivModelUnits`, `TauCeti.QuadraticOrder.pellFourMulEquivOrderUnits`, `TauCeti.QuadraticOrder.posPellFourMulEquivNormOneUnits`, `TauCeti.QuadraticOrder.negPellFourEquivModelNegOneNormUnits`, `TauCeti.QuadraticOrder.negPellFourEquivNegOneNormUnits`: explicit `MulEquiv`s and norm-`-1` bijections between signed `±4` Pell solutions and quadratic order units with coordinate and norm `simp` APIs.

**Literature-linked results**

- *theorem, exact match* — Trace/norm identity 4 N(z) = u² - D v² and group isomorphisms identifying O_Dˣ with u² - D v² = ±4 and norm-1 units with u² - D v² = 4. (34 declarations; Cohen 1993; Cox 2013)

**Sources**: [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Signed `±4` Pell Solutions, Parity Congruence, and Brahmagupta Group Law

`PaperLib.NumberTheory.QuadraticOrder.PellUnits.PellFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/PellUnits/PellFour.lean) · 42 public theorems · 8 definitions · 398 lines

This module formalizes integer solutions `(u, v) ∈ ℤ²` to the signed `±4` Pell equations `u ^ 2 - D * v ^ 2 = 4`, `-4`, and `±4`, the parity congruence `4 ∣ u ^ 2 - D * v ^ 2 ↔ 2 ∣ u - D * v` for `D ≡ 0, 1 (mod 4)`, and the `CommGroup` structures on `Pell.PellFourGroup D` and `Pell.PosPellFourGroup D` under Brahmagupta multiplication `((u₁ * u₂ + D * v₁ * v₂) / 2, (u₁ * v₂ + u₂ * v₁) / 2)`.

**Main declarations**

- `Pell.IsPosSignedPellFourSol`, `Pell.IsNegSignedPellFourSol`, `Pell.IsSignedPellFourSol`: predicates for integer solutions to `u ^ 2 - D * v ^ 2 = 4`, `-4`, and `±4`, with decidability instances and positive/negative witnesses.
- `Pell.emod_four_sq_sub_mul_sq_eq_zero_iff`, `Pell.two_dvd_sub_mul_iff_four_dvd_sq_sub_mul_sq`, `Pell.IsSignedPellFourSol.two_dvd_sub_mul`, `Pell.IsSignedPellFourSol.two_mul_ediv_two_add`, `Pell.IsSignedPellFourSol.brahmagupta_dvd`: parity congruences and exact division identities.
- `Pell.PellFourGroup`, `Pell.PosPellFourGroup`, `Pell.instCommGroupPellFourGroup`, `Pell.instCommGroupPosPellFourGroup`, `Pell.posPellFourToGroup`, `Pell.negPellFourToGroup`: bundled Brahmagupta groups of `±4` and `+4` Pell solutions with coordinate `simp` APIs.

**Literature-linked results**

- *theorem, exact match* — Mod-4 parity congruences for D ≡ 0, 1 (mod 4), Brahmagupta norm multiplicativity, and group axioms on ±4 Pell solutions. (42 declarations; Cohen 1993; Cox 2013)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*


### Real Pseudo-Lattices, Real Multiplication, and Möbius Homothety Equivalence

`PaperLib.NumberTheory.QuadraticOrder.PseudoLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/PseudoLattice.lean) · 63 public theorems · 6 definitions · 719 lines

Flags: 1 formalization caveat

Real pseudo-lattices $\Lambda_\theta = \mathbb{Z} + \mathbb{Z}\theta \subseteq \mathbb{R}$, positive cones $\Lambda_\theta^+ = \Lambda_\theta \cap [0, \infty)$, endomorphism (multiplier) subrings $\mathrm{End}(\Lambda_\theta) = \{\alpha \in \mathbb{R} \mid \alpha \Lambda_\theta \subseteq \Lambda_\theta\}$, real multiplication in the sense of Manin (2004), and the $\mathrm{GL}_2(\mathbb{Z})$ Möbius fractional linear action implementing Rieffel--Manin homothety / Morita equivalence.

**Main declarations**

- Real pseudo-lattices & positive cones: `pseudoLattice`, `pseudoLattice_def`, `mem_pseudoLattice_iff`, `one_mem_pseudoLattice`, `self_mem_pseudoLattice`, `intCast_mem_pseudoLattice`, `pseudoLattice_rat`, `eq_of_int_add_mul_eq`, `pseudoLatticeAddEquiv`, `pseudoLatticePos`, `pseudoLatticePos_def`, `mem_pseudoLatticePos_iff`, `mem_pseudoLatticePos_and_neg_iff`, `mem_pseudoLatticePos_or_neg`.
- Endomorphism ring & real multiplication: `pseudoLatticeEnd`, `pseudoLatticeEnd_def`, `mem_pseudoLatticeEnd_iff`, `intCast_mem_pseudoLatticeEnd`, `mem_pseudoLatticeEnd_iff_generators`, `pseudoLatticeEnd_eq_pseudoLattice_iff`, `HasRealMultiplication`, `hasRealMultiplication_def`, `hasRealMultiplication_iff`, `exists_monic_quadratic_of_mem_pseudoLatticeEnd`, `isIntegral_of_mem_pseudoLatticeEnd`, `hasRealMultiplication_iff_exists_quadratic`, `hasRealMultiplication_iff_exists_polynomial`, `pseudoLatticeEnd_sqrt`, `hasRealMultiplication_sqrt_iff`, `pseudoLatticeEnd_half_one_add_sqrt`, `hasRealMultiplication_half_one_add_sqrt`.
- $\mathrm{GL}_2(\mathbb{Z})$ Möbius action & homothety equivalence: `mobiusAction`, `mobiusDenom_ne_zero`, `irrational_mobiusAction`, `mobiusAction_one`, `mobiusAction_mul`, `exists_homothety_iff_exists_mobiusAction`, `exists_pos_homothety_iff_exists_mobiusAction`, `exists_pos_cone_homothety_of_mobiusAction`, `pseudoLatticeEnd_eq_of_homothety`, `pseudoLatticeEnd_mobiusAction`, `hasRealMultiplication_mobiusAction_iff`, `pseudoLatticeEnd_slAction`.
- Concrete examples: `hasRealMultiplication_sqrt_two`, `hasRealMultiplication_sqrt_fifteen`, `hasRealMultiplication_goldenRatio`, `pseudoLatticeEnd_rat`, `not_hasRealMultiplication_rat`, `not_hasRealMultiplication_zero`, `irrational_cbrt_two`, `not_hasRealMultiplication_cbrt_two`, `pseudoLatticeEnd_cbrt_two_eq_bot`.

**Literature-linked results**

- *theorem, exact match* — Dichotomy between trivial endomorphisms (ℤ) and real multiplication by a quadratic order (when θ is quadratic irrational) and homothety equivalence iff GL₂(ℤ)-equivalent. (63 declarations; Manin & Marcolli 2002; Cox 2013; Cohen 1993)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Manin & Marcolli 2002](https://doi.org/10.1007/s00029-002-8113-3), *Continued fractions, modular symbols, and noncommutative geometry*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Analytic Class Number Formula for Real Quadratic Orders

`PaperLib.NumberTheory.QuadraticOrder.RealClassNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/RealClassNumber.lean) · 22 public theorems · 10 definitions · 959 lines

Flags: 2 formalization caveats

This module develops the fundamental positive-norm Pell unit `ε_d > 1` for every positive nonsquare integer `d`, proves Dirichlet's analytic class number formula for real quadratic number fields `2 h_K R_K = √D_K L(1, χ_{D_K})`, and establishes the general narrow class number formula for arbitrary real quadratic orders of positive nonsquare discriminant `d ≡ 0, 1 (mod 4)`: `h⁺(d) log ε_d = √d L(1, χ_d) = √d L(1, χ_D) ∏_{p ∣ f} (1 - χ_D(p) / p)`, both in terms of `NarrowPic (numberFieldOrder d hd)` and in terms of `SL(2, ℤ)`-proper equivalence classes of primitive binary quadratic forms of discriminant `d`.

**Main declarations**

- `TauCeti.QuadraticOrder.HasPosPellFourSol`, `TauCeti.QuadraticOrder.exists_hasPosPellFourSol`, `TauCeti.QuadraticOrder.fundamentalPellU`, `TauCeti.QuadraticOrder.fundamentalPellT`, `TauCeti.QuadraticOrder.fundamentalPellUnit`, `TauCeti.QuadraticOrder.fundamentalPellT_sq_sub_mul_sq`, `TauCeti.QuadraticOrder.fundamentalPellU_pos`, `TauCeti.QuadraticOrder.fundamentalPellT_pos`, `TauCeti.QuadraticOrder.two_lt_fundamentalPellT`, `TauCeti.QuadraticOrder.one_lt_fundamentalPellUnit`, `TauCeti.QuadraticOrder.log_fundamentalPellUnit_pos`, `TauCeti.QuadraticOrder.posPellFour_eq_pow_fundamentalPellUnit`: the fundamental positive-norm Pell unit `ε_d = (t_0 + u_0 √d) / 2` and its generator property for all positive `+4` Pell solutions.
- `TauCeti.NumberField.real_quadratic_classNumber_formula`: `2 h_K R_K = √D_K L(1, χ_{D_K})` for any real quadratic field `K`.
- `TauCeti.QuadraticOrder.LFunction_kroneckerChar_one_eq_mul_prod`, `TauCeti.QuadraticOrder.card_narrowPic_mul_log_fundamentalPellUnit_eq`, `TauCeti.QuadraticOrder.narrowClassNumber_mul_log_fundamentalPellUnit_eq`, `TauCeti.QuadraticOrder.narrowClassNumber_mul_log_fundamentalPellUnit_eq_kroneckerChar`: the analytic narrow class number formula for every real quadratic order of positive nonsquare discriminant `d ≡ 0, 1 (mod 4)`.
- `TauCeti.QuadraticOrder.fundamentalPellUnit_five`, `TauCeti.QuadraticOrder.fundamentalPellUnit_twelve`, `TauCeti.QuadraticOrder.fundamentalPellUnit_twenty`: concrete benchmark evaluations of `fundamentalPellUnit`.

**Literature-linked results**

- *theorem, exact match* — Dirichlet's analytic class number formula 2 h_K R_K = √D_K L(1, χ_{D_K}) and narrow class number extension to non-maximal real quadratic orders. (22 declarations; Cohen 1993; Buell 1989)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Conductor Contractions, Regular/Singular Prime Dichotomy, and Dedekind Orders

`PaperLib.NumberTheory.QuadraticOrder.SingularPrime.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/SingularPrime/Defs.lean) · 22 public theorems · 3 definitions · 288 lines

Conductor contractions `𝔣(O) ∩ O`, the mutually exclusive regular-versus-singular dichotomy for nonzero prime ideals of orders in number fields, Krull dimension `≤ 1` and Noetherianity of orders, and the four-way and five-way characterizations of Dedekind and integrally closed orders.

**Main declarations**

- **Conductor contraction & dichotomy**: `NumberFieldOrder.conductorContraction`, `NumberFieldOrder.conductorContraction_def`, `NumberFieldOrder.mem_conductorContraction_iff`, `NumberFieldOrder.comap_toRingOfIntegersEquiv_conductorContraction`, `NumberFieldOrder.natCast_index_mem_conductorContraction`, `NumberFieldOrder.conductorContraction_ne_bot`, `NumberFieldOrder.conductorContraction_eq_top_iff`, `NumberFieldOrder.mem_integralIdealsAwayConductor_comap_iff`, `NumberFieldOrder.isUnit_coeIdeal_of_sup_conductorContraction_eq_top`, `NumberFieldOrder.IsRegularPrime`, `NumberFieldOrder.IsSingularPrime`, `NumberFieldOrder.instIsNoetherianRing`, `NumberFieldOrder.instDimensionLEOne`, `NumberFieldOrder.isMaximal_of_isPrime_ne_bot`, `NumberFieldOrder.finite_quotient_of_ne_bot`, `NumberFieldOrder.existsUnique_prime_int_mem`, `NumberFieldOrder.isRegularPrime_or_isSingularPrime`, `NumberFieldOrder.not_isRegularPrime_and_isSingularPrime`.
- **Dedekind & integral closure**: `NumberFieldOrder.isIntegrallyClosed_toSubalgebra_iff`, `NumberFieldOrder.isDedekindDomain_toSubalgebra_iff`, `NumberFieldOrder.tfae_isDedekindDomain_toSubalgebra`, `NumberFieldOrder.isFundamentalDiscr_discr_iff_of_finrank_eq_two`, `NumberFieldOrder.isDedekindDomain_iff_isFundamentalDiscr`, `NumberFieldOrder.isIntegrallyClosed_iff_isFundamentalDiscr`, `NumberFieldOrder.tfae_isDedekindDomain_of_finrank_eq_two`.

**Literature-linked results**

- *theorem, exact match* — Mutually exclusive regular-singular prime dichotomy, Krull dimension ≤ 1, and characterizations of Dedekind/maximal orders. (22 declarations; Cox 2013; Buell 1989)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Canonical Quadratic Orders and Kronecker Symbol Prime Trichotomy

`PaperLib.NumberTheory.QuadraticOrder.SingularPrime.Kronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/SingularPrime/Kronecker.lean) · 18 public theorems · 1 definitions · 587 lines

Canonical isomorphism between `QuadraticAlgebra ℤ ((D - D ^ 2) / 4) D` and `(numberFieldOrder D hD).toSubalgebra`, fundamental-discriminant Dedekind criteria, the full Kronecker symbol prime trichotomy (`(D / p) ∈ {1, -1, 0}`) above all rational primes (including `p = 2`), and non-vacuity witnesses for regular and singular primes in `ℤ[2i]`.

**Main declarations**

- **Canonical order & Dedekind criteria**: `QuadraticOrder.equivNumberFieldOrder`, `QuadraticOrder.equivNumberFieldOrder_def`, `QuadraticOrder.coe_equivNumberFieldOrder_apply`, `QuadraticOrder.isDedekindDomain_toSubalgebra_iff_isFundamentalDiscr`, `QuadraticOrder.isIntegrallyClosed_toSubalgebra_iff_isFundamentalDiscr`.
- **Kronecker prime trichotomy**: `QuadraticOrder.exists_root_mod_prime_iff_kroneckerSym_ne_neg_one`, `QuadraticOrder.kroneckerSym_eq_zero_iff_dvd`, `QuadraticOrder.kroneckerSym_eq_ite_dvd_index`, `QuadraticOrder.kroneckerSym_eq_one_iff`, `QuadraticOrder.exists_split_primes_of_kroneckerSym_eq_one`, `QuadraticOrder.kroneckerSym_eq_neg_one_iff`, `QuadraticOrder.isMaximal_span_natCast_of_kroneckerSym_eq_neg_one`, `QuadraticOrder.kroneckerSym_eq_zero_iff_dvd_index_or_ramified`, `QuadraticOrder.existsUnique_ramified_prime_of_kroneckerSym_eq_zero`, `QuadraticOrder.existsUnique_singular_prime_of_dvd_index`.
- **Non-vacuity witnesses**: `QuadraticOrder.exists_isRegularPrime`, `QuadraticOrder.exists_not_isSingularPrime`, `QuadraticOrder.exists_isSingularPrime`, `QuadraticOrder.exists_not_isRegularPrime`.

**Literature-linked results**

- *theorem, exact match* — Fundamental-discriminant Dedekind criterion and Kronecker-symbol trichotomy (split, inert, ramified/singular) across all primes including p = 2. (18 declarations; Cox 2013; Buell 1989)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*


### Singular Primes, Multiplier Overorders, and Invertibility Criteria in Quadratic Orders

`PaperLib.NumberTheory.QuadraticOrder.SingularPrime.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticOrder/SingularPrime/Structure.lean) · 27 public theorems · 3 definitions · 479 lines

Construction and arithmetic structure of the singular prime ideal `𝔭_{f, p} = p O_f + f 𝓞 K` above a prime divisor `p ∣ f` of the conductor of a quadratic order `O_f = ℤ + f 𝓞 K`, its residue field `O_f ⧸ 𝔭_{f, p} ≃+* ZMod p`, uniqueness above `p`, exact multiplier ring `(O_f : 𝔭_{f, p}) = O_{f / p}`, non-invertibility, and the equivalence between invertibility and regularity for nonzero prime ideals of orders in quadratic number fields.

**Main declarations**

- **Singular prime ideal & residue field**: `TauCeti.GlobalNumberFields.singularPrime`, `NumberFieldOrder.singularPrime_def`, `NumberFieldOrder.neZero_div_of_dvd`, `NumberFieldOrder.mem_conductorContraction_intAddMulOrder_iff`, `NumberFieldOrder.mem_singularPrime_iff`, `NumberFieldOrder.quotientSingularPrimeEquivZMod`, `NumberFieldOrder.quotientSingularPrimeEquivZMod_mk_intCast`, `NumberFieldOrder.quotientSingularPrimeEquivZMod_symm_intCast`, `NumberFieldOrder.card_quotient_singularPrime`, `NumberFieldOrder.isMaximal_singularPrime`, `NumberFieldOrder.singularPrime_ne_bot`, `NumberFieldOrder.isSingularPrime_singularPrime`, `NumberFieldOrder.comap_intCastRingHom_singularPrime`, `NumberFieldOrder.comap_int_singularPrime`, `NumberFieldOrder.conductorContraction_le_of_natCast_mem_isPrime`, `NumberFieldOrder.isPrime_and_natCast_mem_iff_eq_singularPrime`.
- **Multiplier overorder & invertibility**: `NumberFieldOrder.mem_coeIdeal_singularPrime_iff`, `NumberFieldOrder.coe_coeIdeal_singularPrime`, `NumberFieldOrder.singularPrime_sq_eq`, `NumberFieldOrder.singularPrime_sq_ne_span`, `NumberFieldOrder.multiplierRing_singularPrime`, `NumberFieldOrder.intAddMulOrder_lt_div_of_dvd`, `NumberFieldOrder.not_isProperFractionalIdeal_singularPrime`, `NumberFieldOrder.not_isUnit_coeIdeal_singularPrime`, `NumberFieldOrder.isRegularPrime_iff_not_dvd_of_natCast_mem`, `NumberFieldOrder.isUnit_coeIdeal_iff_isRegularPrime`, `NumberFieldOrder.isUnit_coeIdeal_iff_not_dvd_of_natCast_mem`, `NumberFieldOrder.isUnit_coeIdeal_iff_not_dvd_index_of_natCast_mem`, `NumberFieldOrder.isUnit_coeIdeal_iff_isRegularPrime_of_finrank_eq_two`.

**Literature-linked results**

- *theorem, exact match* — Residue isomorphism O_f / 𝔭_{f, p} ≃ ℤ/pℤ, uniqueness above p, exact multiplier overorder O_{f/p}, and failure of invertibility. (27 declarations; Cox 2013; Cohen 1993)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Buell 1989](https://doi.org/10.1007/978-1-4612-4542-1), *Binary Quadratic Forms*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


