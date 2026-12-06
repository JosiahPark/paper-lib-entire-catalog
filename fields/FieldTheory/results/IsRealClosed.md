# Is Real Closed

Area `PaperLib.FieldTheory.IsRealClosed` of DeepMind's PaperLib: 7 modules, 286 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreier` | 36 | The Artin–Schreier Finite-Codimension Theorem and Absolute Galois Group of Real Closed Fields |
| `Basic` | 33 | Intrinsic Order, Homomorphism Transport, and Artin–Schreier Theory of Real Closed Fields |
| `MatrixPosDef` | 83 | Positive Semidefinite and Positive Definite Matrices over Ordered and Real Closed Fields |
| `Polynomial` | 21 | Polynomial Factorization, Positivity, Sums of Squares, and Extrema over Real Closed Fields |
| `RealClosure` | 38 | Real Closures: Relative Algebraic Closure, Existence, Uniqueness, and Rigidity |
| `RealClosure/OrderConvexValuation/BaerKrull` | 30 | The Baer–Krull Theorem for Compatible Orderings of Valued Fields |
| `Ultraproduct` | 45 | Ultraproducts, Ultrapowers, and Non-Archimedean Real Closed Fields |

### The Artin–Schreier Finite-Codimension Theorem and Absolute Galois Group of Real Closed Fields

`PaperLib.FieldTheory.IsRealClosed.ArtinSchreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/ArtinSchreier.lean) · 36 public theorems · 2 definitions · 911 lines

This module formalizes the full characteristic-free 1927 Artin–Schreier finite-codimension theorem together with the absolute Galois structure of real closed fields:

1. **Separability and Galois property of finite algebraic closures**: if `C` is an algebraically closed field of finite dimension over a subfield `R` (with no characteristic assumption on `R` or `C`), then `C / R` is separable (`IsAlgClosed.isSeparable_of_finiteDimensional`) and Galois (`IsAlgClosed.isGalois_of_finiteDimensional`).
2. **Elimination of odd prime cyclic Galois degrees**: if `[C : F]` is prime with `C` algebraically closed, both Artin–Schreier theory in characteristic `p` and Kummer theory via Hilbert's Theorem 90 in characteristic different from `p` rule out every odd prime degree, forcing `[C : F] = 2`, `IsRealClosed F`, and `CharZero F` (`IsAlgClosed.finrank_eq_two_of_prime`, `IsAlgClosed.isRealClosed_of_finrank_prime`, `IsAlgClosed.charZero_of_finrank_prime`).
3. **Artin–Schreier finite-codimension classification and rigidity**: no real closed field has a subfield of codimension `2` (`IsRealClosed.finrank_ne_two`), so Cauchy's theorem and Sylow's theorem force `[C : R] ∈ {1, 2}` (`IsAlgClosed.finrank_eq_one_or_two`) and establish the four-way equivalence (`IsAlgClosed.artin_schreier_tfae`) between `1 < [C : R]`, `[C : R] = 2`, `¬ IsAlgClosed R`, and `IsRealClosed R`. In positive characteristic, an algebraically closed field has no proper finite-codimension subfield (`IsAlgClosed.finrank_eq_one_of_charP`, `IsAlgClosed.isAlgClosed_of_finiteDimensional_of_charP`, `IsAlgClosed.eq_top_of_finiteDimensional_of_charP`); likewise, a real closed field has no proper finite-codimension subfield (`IsRealClosed.finrank_eq_one_of_finiteDimensional`, `IsRealClosed.surjective_algebraMap_of_finiteDimensional`, `IsRealClosed.eq_top_of_finiteDimensional`).
4. **Absolute Galois group of real closed fields**: any algebraically closed algebraic extension `C` of a real closed field `R` is finite-dimensional of degree `2`, Galois, and has cyclic automorphism group of order `2` (`IsRealClosed.finiteDimensional_of_isAlgClosed`, `IsRealClosed.finrank_of_isAlgClosed`, `IsRealClosed.isGalois_of_isAlgClosed`, `IsRealClosed.card_algEquiv_of_isAlgClosed`, `IsRealClosed.isCyclic_algEquiv_of_isAlgClosed`), with explicit conjugation isomorphism `IsRealClosed.quadraticAlgebraAutMulEquiv` identifying `Gal(R[i]/R)` with `Multiplicative (ZMod 2)` via `QuadraticAlgebra.starAlgEquiv`.

**Main declarations**

- `IsAlgClosed.isSeparable_of_finiteDimensional`, `IsAlgClosed.isGalois_of_finiteDimensional`: every finite-dimensional algebraically closed extension `C / R` is separable and Galois.
- `IsAlgClosed.finrank_eq_two_of_prime`, `IsAlgClosed.isRealClosed_of_finrank_prime`, `IsAlgClosed.charZero_of_finrank_prime`: a prime-degree algebraically closed extension `C / F` has degree `2`, with `F` real closed of characteristic zero.
- `IsRealClosed.finrank_ne_two`: no real closed field is a degree-`2` extension of a subfield.
- `IsAlgClosed.finrank_eq_one_or_two`, `IsAlgClosed.finrank_eq_two_of_ne_one`, `IsAlgClosed.isRealClosed_of_finrank_ne_one`, `IsAlgClosed.charZero_of_finrank_ne_one`, `IsAlgClosed.artin_schreier_tfae`: the characteristic-free Artin–Schreier finite-codimension theorem and its four-way `List.TFAE`.
- `IsAlgClosed.finrank_eq_one_of_charP`, `IsAlgClosed.isAlgClosed_of_finiteDimensional_of_charP`, `IsAlgClosed.eq_top_of_finiteDimensional_of_charP`: positive-characteristic finite-codimension rigidity for algebraically closed fields.
- `IsRealClosed.finrank_eq_one_of_finiteDimensional`, `IsRealClosed.surjective_algebraMap_of_finiteDimensional`, `IsRealClosed.eq_top_of_finiteDimensional`: finite-codimension rigidity for real closed fields.
- `IsRealClosed.finiteDimensional_of_isAlgClosed`, `IsRealClosed.finrank_of_isAlgClosed`, `IsRealClosed.isGalois_of_isAlgClosed`, `IsRealClosed.card_algEquiv_of_isAlgClosed`, `IsRealClosed.isCyclic_algEquiv_of_isAlgClosed`: degree and Galois structure of any algebraically closed algebraic extension of a real closed field.
- `QuadraticAlgebra.star_omega`, `QuadraticAlgebra.starAlgEquiv_mul_self`, `QuadraticAlgebra.algEquiv_eq_one_or_eq_starAlgEquiv`, `QuadraticAlgebra.starAlgEquiv_ne_one`, `IsRealClosed.quadraticAlgebraAutMulEquiv`, `IsRealClosed.quadraticAlgebraAutMulEquiv_def`, `IsRealClosed.quadraticAlgebraAutMulEquiv_apply`, `IsRealClosed.quadraticAlgebraAutMulEquiv_starAlgEquiv`, `IsRealClosed.quadraticAlgebraAutMulEquiv_symm_apply`, `IsRealClosed.quadraticAlgebraAutMulEquiv_symm_ofAdd_one`, `IsRealClosed.quadraticAlgebraAutMulEquiv_eq_ofAdd_one_iff`: explicit order-`2` Galois group isomorphism `Gal(R[i]/R) ≃* Multiplicative (ZMod 2)`.
- `IsRealClosed.finrank_and_card_algEquiv_complex`, `IsAlgClosed.exists_subfield_finrank_eq_two_complex`, `IsAlgClosed.not_exists_subfield_finrank_eq_two_zmod`, `IsAlgClosed.not_exists_subfield_finrank_eq_two_zmod_two`: nontrivial characteristic-zero and separating positive-characteristic witnesses.

**Sources**: [Artin & Schreier 1927](https://doi.org/10.1007/bf02952522), *Eine Kennzeichnung der reell abgeschlossenen Körper*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*


### Intrinsic Order, Homomorphism Transport, and Artin–Schreier Theory of Real Closed Fields

`PaperLib.FieldTheory.IsRealClosed.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/Basic.lean) · 33 public theorems · 2 definitions · 610 lines

This module extends `Mathlib.FieldTheory.IsRealClosed.Basic` and `TauCeti.FieldTheory.RealClosure` with the intrinsic Pythagorean and order-uniqueness properties of real closed fields, square reflection and ordered-ring isomorphism upgrades along ring homomorphisms and equivalences, and both the ordered intermediate-value and order-free Artin–Schreier `List.TFAE` characterizations.

**Main declarations**

- `IsRealClosed.not_isSquare_neg_one`
- `IsRealClosed.not_isAlgClosed`
- `IsSquare.of_isSumSq`
- `IsRealClosed.isSumSq_iff_isSquare`
- `IsRealClosed.mem_sumSq_iff_isSquare`
- `IsRealClosed.isOrdering_sumSq`
- `IsRealClosed.eq_sumSq_of_isPreordering`
- `IsRealClosed.eq_sumSq_of_isOrdering`
- `IsRealClosed.instUniqueSubtypeIsPreordering`
- `IsRealClosed.instUniqueSubtypeIsOrdering`
- `IsRealClosed.linearOrder`
- `IsRealClosed.isStrictOrderedRing`
- `IsRealClosed.le_iff_isSquare_sub`
- `IsRealClosed.linearOrder_unique`
- `IsRealClosed.instSubsingletonOrderedLinearOrder`
- `RingHom.isSquare_map_iff_of_isRealClosed`
- `IsSumSq.map`
- `RingEquiv.isRealClosed`
- `RingEquiv.isRealClosed_iff`
- `RingEquiv.toOrderRingIsoOfIsRealClosed`
- `IsRealClosed.of_intermediate_value`
- `IsRealClosed.ordered_tfae`
- `IsRealClosed.surjective_algebraMap_of_isAlgebraic_of_isSemireal`
- `IsRealClosed.eq_bot_of_isSemireal`
- `IsRealClosed.of_maximal_isSemireal`
- `IsRealClosed.tfae`
- `IsRealClosed.real_isRealClosed_and_linearOrder_eq`
- `IsRealClosed.rat_isSemireal_and_not_isRealClosed`
- `IsRealClosed.complex_odd_roots_and_not_isRealClosed`

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Prestel 1984](https://doi.org/10.1007/bfb0101548), *Lectures on Formally Real Fields*; [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952522), *Eine Kennzeichnung der reell abgeschlossenen Körper*


### Positive Semidefinite and Positive Definite Matrices over Ordered and Real Closed Fields

`PaperLib.FieldTheory.IsRealClosed.MatrixPosDef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/MatrixPosDef.lean) · 83 public theorems · 2 definitions · 1,043 lines

Flags: 1 formalization caveat

Star-free positive semidefiniteness (`Matrix.IsRealPosSemidef`) and positive definiteness (`Matrix.IsRealPosDef`) over ordered rings, ordered fields, and real closed fields, avoiding `[StarRing R]` instance diamonds on `ℝ` while shipping `@[simp, grind =]` bridges to Mathlib's `Matrix.PosSemidef`, `Matrix.PosDef`, and `LinearMap.BilinForm.IsPosSemidef`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.IsRealPosSemidef`: star-free positive semidefiniteness (`A.IsSymm` and `0 ≤ x ⬝ᵥ A *ᵥ x` for all `x`).
- `Matrix.IsRealPosDef`: star-free positive definiteness (`A.IsSymm` and `0 < x ⬝ᵥ A *ᵥ x` for all `x ≠ 0`).

**Main results**

- `Matrix.isRealPosSemidef_iff_posSemidef`, `Matrix.isRealPosDef_iff_posDef`, `Matrix.isRealPosSemidef_iff_toBilin'`: bridges to Mathlib's `Matrix.PosSemidef`, `Matrix.PosDef`, and `LinearMap.BilinForm.IsPosSemidef`.
- `Matrix.IsRealPosSemidef.transpose_congruence_iff`, `Matrix.IsRealPosDef.transpose_congruence_iff`, `Matrix.IsRealPosSemidef.submatrix`, `Matrix.IsRealPosDef.submatrix`, `Matrix.IsRealPosSemidef.two_by_two_det_nonneg`: congruence invariance, principal submatrix closure, and division-free `2 × 2` determinant nonnegativity.
- `Matrix.IsRealPosSemidef.dotProduct_mulVec_sq_le`, `Matrix.IsRealPosSemidef.dotProduct_mulVec_zero_iff`, `Matrix.IsRealPosDef.det_pos`, `Matrix.IsRealPosSemidef.det_nonneg`: Cauchy–Schwarz inequality, kernel characterization, and determinant positivity/nonnegativity.
- `Matrix.IsSymm.isRealPosDef_iff_leadingPrincipalMinor_pos`, `Matrix.IsSymm.isRealPosSemidef_iff_principalMinor_nonneg`: Sylvester's leading-minor criterion and the all-principal-minors PSD criterion over any ordered field.
- `Matrix.isRealPosSemidef_iff_exists_sum_smul_vecMulVec`, `Matrix.IsRealPosSemidef.hadamard`, `Matrix.IsRealPosDef.hadamard_of_isRealPosSemidef_of_diag_pos`, `Matrix.IsRealPosDef.hadamard`: weighted rank-one decomposition and Schur's Hadamard product theorem over any ordered field.
- `Matrix.isRealPosSemidef_iff_exists_transpose_mul_self`, `Matrix.isRealPosDef_iff_exists_isUnit_transpose_mul_self`, `Matrix.isRealPosSemidef_iff_exists_sum_vecMulVec`, `Matrix.IsRealPosSemidef.map`, `Matrix.IsRealPosDef.map`: Gram factorization, unweighted rank-one sum decomposition, and ring homomorphism pushforward/reflection over real closed fields.

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*


### Polynomial Factorization, Positivity, Sums of Squares, and Extrema over Real Closed Fields

`PaperLib.FieldTheory.IsRealClosed.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/Polynomial.lean) · 21 public theorems · 0 definitions · 805 lines

This module develops the univariate polynomial theory over arbitrary real closed fields `R`, separating purely algebraic order-free factorization results over `[Field R] [IsRealClosed R]` from ordered positivity, sum-of-squares, and extremal theorems over `[Field R] [LinearOrder R] [IsStrictOrderedRing R] [IsRealClosed R]`:

1. **Irreducible polynomial classification and conjugate quadratic divisibility**: over any real closed field `R` (without fixing an order), every irreducible polynomial in `R[X]` has degree `1` or `2` (`Polynomial.natDegree_eq_one_or_two_of_irreducible`), and irreducibility is characterized equivalently by degree `1` or root-free degree `2` (`Polynomial.irreducible_iff_of_isRealClosed`), or over an ordered real closed field by negative quadratic discriminant (`Polynomial.irreducible_iff_natDegree_or_discrim_neg`). Evaluating in a quadratic algebra commutes with `star` (`Polynomial.aeval_star_quadraticAlgebra`), so any non-scalar root `z` in the complexification `QuadraticAlgebra R (-1) 0` yields conjugate linear divisibility in `R[i][X]` (`Polynomial.mul_star_dvd_map_quadraticAlgebra`) and irreducible monic quadratic divisibility in `R[X]` (`Polynomial.quadratic_dvd_of_aeval_quadraticAlgebra_eq_zero`, `Polynomial.irreducible_quadratic_of_im_ne_zero`).
2. **Real fundamental theorem of algebra and root-multiplicity consequences**: every nonzero polynomial `p : R[X]` over a real closed field factors into its leading coefficient, linear factors over `p.roots`, and monic irreducible quadratics (`Polynomial.exists_prod_linear_mul_quadratics_of_isRealClosed`). Consequently `p.natDegree - p.roots.card` is always even (`Polynomial.even_natDegree_sub_card_roots`), every odd-degree polynomial has a root in `R` of odd multiplicity (`Polynomial.exists_odd_rootMultiplicity_of_odd_natDegree`), and root multiplicities in any quadratic algebra `QuadraticAlgebra R a b` are invariant under conjugation (`Polynomial.rootMultiplicity_star_quadraticAlgebra`).
3. **Univariate positivity and two-square Positivstellensatz (`List.TFAE`)**: over an ordered real closed field, every globally nonnegative polynomial `p : R[X]` is a sum of two squares in `R[X]` (`Polynomial.exists_eq_add_sq_of_forall_eval_nonneg`), giving the four-way equivalence (`Polynomial.forall_eval_nonneg_tfae`) between global nonnegativity, representation as `a ^ 2 + b ^ 2`, `IsSumSq p`, and positivity of the leading coefficient with even degree and even root multiplicities; strict global positivity is characterized by `0 < p.leadingCoeff ∧ p.roots = 0` (`Polynomial.forall_eval_pos_iff`).
4. **Algebraic extreme value theorem and coercive global minima**: over any ordered real closed field (including non-Archimedean fields where closed intervals are neither compact nor Dedekind complete), every polynomial attains its minimum and maximum on `Set.Icc a b` (`Polynomial.exists_isMinOn_Icc`, `Polynomial.exists_isMaxOn_Icc`), and every even-degree polynomial with positive leading coefficient attains a global minimum on `R` (`Polynomial.exists_forall_eval_le_of_even_natDegree`), accompanied by concrete witnesses on `ℝ[X]` (`Polynomial.real_quartic_pos_sum_two_sq_and_min`) and a separating witness on `ℚ[X]` (`Polynomial.rat_forall_eval_nonneg_and_not_sum_two_sq`).

**Main declarations**

- `Polynomial.natDegree_eq_one_or_two_of_irreducible`
- `Polynomial.irreducible_iff_of_isRealClosed`
- `Polynomial.irreducible_iff_natDegree_or_discrim_neg`
- `Polynomial.aeval_star_quadraticAlgebra`
- `Polynomial.map_quadratic_eq_mul_star`
- `Polynomial.mul_star_dvd_map_quadraticAlgebra`
- `Polynomial.quadratic_dvd_of_aeval_quadraticAlgebra_eq_zero`
- `Polynomial.irreducible_quadratic_of_im_ne_zero`
- `Polynomial.exists_prod_linear_mul_quadratics_of_isRealClosed`
- `Polynomial.existsUnique_prod_linear_mul_quadratics_of_isRealClosed`
- `Polynomial.even_natDegree_sub_card_roots`
- `Polynomial.exists_odd_rootMultiplicity_of_odd_natDegree`
- `Polynomial.rootMultiplicity_star_quadraticAlgebra`
- `Polynomial.exists_eq_add_sq_of_forall_eval_nonneg`
- `Polynomial.forall_eval_nonneg_tfae`
- `Polynomial.forall_eval_pos_iff`
- `Polynomial.exists_isMinOn_Icc`
- `Polynomial.exists_isMaxOn_Icc`
- `Polynomial.exists_forall_eval_le_of_even_natDegree`
- `Polynomial.real_quartic_pos_sum_two_sq_and_min`
- `Polynomial.rat_forall_eval_nonneg_and_not_sum_two_sq`

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Prestel & Delzell 2001](https://doi.org/10.1007/978-3-662-04648-7), *Positive Polynomials*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Artin 1927](https://doi.org/10.1007/bf02952513), *Über die Zerlegung definiter Funktionen in Quadrate*; [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*


### Real Closures: Relative Algebraic Closure, Existence, Uniqueness, and Rigidity

`PaperLib.FieldTheory.IsRealClosed.RealClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/RealClosure.lean) · 38 public theorems · 8 definitions · 1,047 lines

This module develops the relative and universal Artin–Schreier theory of real closures over ordered base fields, building on `PaperLib.FieldTheory.IsRealClosed.Basic`, `Mathlib.FieldTheory.AlgebraicClosure`, `TauCeti.FieldTheory.RealClosure`, and the Sturm–Tarski and Thom sign-determination machinery of `TauCeti`:

1. **Relative algebraic closure inside real closed and formally real fields**: for any field extension `E / F`, `algebraicClosure F E` inherits `IsSemireal` from `E` (`algebraicClosure.instIsSemireal`) and `IsRealClosed` from `E` (`algebraicClosure.instIsRealClosed`). Conversely, every real closed field `F` is relatively algebraically closed in every formally real extension field `E` (`IsRealClosed.algebraicClosure_eq_bot`), yielding the exact characterization `algebraicClosure F E = ⊥ ↔ IsRealClosed F` whenever `E` is real closed (`IsRealClosed.algebraicClosure_eq_bot_iff`).
2. **Real closure predicate `IsRealClosure K R` and canonical carrier `RealClosure K`**: `IsRealClosure K R` characterizes real closures of an ordered field `K` without requiring a pre-existing `LinearOrder` on `R` (`isRealClosure_iff`), while upgrading automatically to strict monotonicity and `IsOrderedModule K R` when `R` carries a compatible order (`IsRealClosure.algebraMap_strictMono`, `IsRealClosure.instIsOrderedModule`, `isRealClosure_iff_strictMono`). Relative algebraic closures inside ordered real closed extensions furnish concrete models (`algebraicClosure.isRealClosure`, `algebraicClosure.instIsRealClosure`), and `RealClosure K` provides a canonical `Type u` real closure of any ordered field `K : Type u`.
3. **Sturm–Tarski–Thom invariance over ordered base fields**: for any two strictly monotone field homomorphisms `f₁ : K →+* R₁` and `f₂ : K →+* R₂` into ordered real closed fields, Sturm sequences and Ben-Or–Kozen–Reif sign determination show that Tarski queries (`Polynomial.tarskiQuery_map_eq_of_strictMono`), distinct root counts (`Polynomial.card_roots_toFinset_map_eq_of_strictMono`), root sign counts (`Polynomial.signCount_roots_map_eq_of_strictMono`), realized Thom encodings (`Polynomial.mem_thomEncodings_map_iff_of_strictMono`, `Polynomial.thomEncodings_map_image_eq_of_strictMono`), and polynomial evaluation signs at roots with matching Thom encodings (`Polynomial.sign_eval_map_eq_of_thomEncoding_eq`) are completely independent of the target real closed extension.
4. **Artin–Schreier extension, uniqueness, canonical isomorphism, and rigidity**: homomorphisms out of an algebraic real closed extension into any formally real integral domain are uniquely determined by their restriction to the base field (`IsRealClosed.ringHom_ext_of_isAlgebraic`, `IsRealClosed.instSubsingletonAlgHom`). Every positive-cone-preserving homomorphism `f : K →+* L` from an ordered field `K` into a real closed field `L` lifts uniquely to any real closure `R` of `K` (`IsRealClosure.liftRingHom`, `IsRealClosure.existsUnique_ringHom`, `IsRealClosure.lift`, `IsRealClosure.instUniqueAlgHom`). Consequently any two real closures `R₁, R₂` of `K` are canonically and uniquely `K`-isomorphic (`IsRealClosure.equiv`, `IsRealClosure.instUniqueAlgEquiv`, `IsRealClosure.orderRingIso`), and every real closure is rigid over `K` (`Unique (R ≃ₐ[K] R)`).
5. **Non-vacuity and separating witnesses**: the field of real algebraic numbers `algebraicClosure ℚ ℝ` is a real closure of `ℚ` canonically `ℚ`-isomorphic to `RealClosure ℚ`, `RealClosure ℚ` has trivial `ℚ`-automorphism group of cardinality `1`, whereas neither `ℚ` (`¬ IsRealClosed ℚ`) nor `ℝ` (`¬ Algebra.IsAlgebraic ℚ ℝ`) is a real closure of `ℚ`.

**Main declarations**

- `algebraicClosure.instIsSemireal`
- `algebraicClosure.instIsRealClosed`
- `IsRealClosed.algebraicClosure_eq_bot`
- `IsRealClosed.algebraicClosure_eq_bot_iff`
- `IsRealClosure`
- `isRealClosure_iff`
- `isRealClosure_iff_strictMono`
- `IsRealClosure.toIsRealClosed`
- `IsRealClosure.algebraMap_monotone`
- `IsRealClosure.algebraMap_strictMono`
- `IsRealClosure.instIsOrderedModule`
- `algebraicClosure.isRealClosure`
- `algebraicClosure.instIsRealClosure`
- `RealClosure`
- `Polynomial.tarskiQuery_map_eq_of_strictMono`
- `Polynomial.card_roots_toFinset_map_eq_of_strictMono`
- `Polynomial.signCount_roots_map_eq_of_strictMono`
- `Polynomial.mem_thomEncodings_map_iff_of_strictMono`
- `Polynomial.thomEncodings_map_image_eq_of_strictMono`
- `Polynomial.sign_eval_map_eq_of_thomEncoding_eq`
- `IsRealClosed.ringHom_ext_of_isAlgebraic_of_linearOrder`
- `IsRealClosed.ringHom_ext_of_isAlgebraic`
- `IsRealClosed.instSubsingletonAlgHom`
- `IsRealClosed.instUniqueRingEquivOfIsAlgebraicRat`
- `IsRealClosure.liftRingHom`
- `IsRealClosure.existsUnique_ringHom`
- `IsRealClosure.lift`
- `IsRealClosure.instUniqueAlgHom`
- `IsRealClosure.equiv`
- `IsRealClosure.instUniqueAlgEquiv`
- `IsRealClosure.orderRingIso`
- `IsRealClosure.rat_algebraicClosure_real_isRealClosure`
- `IsRealClosure.card_algEquiv_realClosure_rat`
- `IsRealClosure.card_ringEquiv_algebraicClosure_rat_real`
- `IsRealClosure.not_isRealClosure_rat_self`
- `IsRealClosure.not_isRealClosure_rat_real`

**Sources**: [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Prestel 1984](https://doi.org/10.1007/bfb0101548), *Lectures on Formally Real Fields*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### The Baer–Krull Theorem for Compatible Orderings of Valued Fields

`PaperLib.FieldTheory.IsRealClosed.RealClosure.OrderConvexValuation.BaerKrull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/RealClosure/OrderConvexValuation/BaerKrull.lean) · 30 public theorems · 12 definitions · 683 lines

This module proves the Baer–Krull representation theorem classifying orderings of a field `F` compatible with a valuation subring `V : ValuationSubring F`, together with its concrete instantiations on the formal Laurent series fields `ℝ⸨X⸩` and `ℂ⸨X⸩`:

1. **Compatible orderings and residue reduction**: `PaperLib.OrderConvexValuation.compatibleOrderings` (`mem_compatibleOrderings_iff_isOrderConvex`, `ofLinearOrder_mem_compatibleOrderings_iff`), `PaperLib.OrderConvexValuation.residueOrdering` (`unit_mem_iff_residue_mem`, `isSemireal_residueField_of_nonempty`).
2. **Baer–Krull character and fiber equivalence**: the Baer–Krull subgroup `PaperLib.OrderConvexValuation.baerKrullSubgroup`, unit image subgroup `PaperLib.OrderConvexValuation.baerKrullUnitSubgroup`, Baer–Krull character `PaperLib.OrderConvexValuation.baerKrullChar` (`baerKrullChar_injective`), residue-sign homomorphism `PaperLib.OrderConvexValuation.residueSignHom`, canonical fiber equivalence `PaperLib.OrderConvexValuation.baerKrullFiberEquiv`, noncanonical value-group square dual bijection `PaperLib.OrderConvexValuation.nonempty_fiber_equiv_valueGroupSquareDual`, surjectivity of residue reduction `PaperLib.OrderConvexValuation.residueOrdering_surjective`, semireality criterion `PaperLib.OrderConvexValuation.compatibleOrderings_nonempty_iff_isSemireal`, and exact fiber cardinality `PaperLib.OrderConvexValuation.natCard_fiber_residueOrdering`.
3. **Laurent series witnesses**: `PaperLib.OrderConvexValuation.LaurentSeries.powerSeriesValuationSubring`, `PaperLib.OrderConvexValuation.LaurentSeries.natCard_compatibleOrderings_real`, and `compatibleOrderings_powerSeriesValuationSubring_complex_eq_empty` (in `PaperLib.OrderConvexValuation.LaurentSeries`).

**Main definitions**

- `PaperLib.OrderConvexValuation.compatibleOrderings`
- `PaperLib.OrderConvexValuation.residueOrdering`
- `PaperLib.OrderConvexValuation.baerKrullSubgroup`
- `PaperLib.OrderConvexValuation.baerKrullUnitSubgroup`
- `PaperLib.OrderConvexValuation.baerKrullChar`
- `PaperLib.OrderConvexValuation.residueSignHom`
- `PaperLib.OrderConvexValuation.baerKrullFiberEquiv`
- `PaperLib.OrderConvexValuation.LaurentSeries.powerSeriesValuationSubring`

**Main results**

- `PaperLib.OrderConvexValuation.mem_compatibleOrderings_iff_isOrderConvex`
- `PaperLib.OrderConvexValuation.ofLinearOrder_mem_compatibleOrderings_iff`
- `PaperLib.OrderConvexValuation.unit_mem_iff_residue_mem`
- `PaperLib.OrderConvexValuation.isSemireal_residueField_of_nonempty`
- `PaperLib.OrderConvexValuation.sq_eq_one_baerKrullQuotient`
- `PaperLib.OrderConvexValuation.baerKrullChar_injective`
- `PaperLib.OrderConvexValuation.residueOrdering_prod_baerKrullChar_injective`
- `PaperLib.OrderConvexValuation.isSquare_residue_of_mem_unitGroup_inter_baerKrullSubgroup`
- `PaperLib.OrderConvexValuation.nonempty_fiber_equiv_valueGroupSquareDual`
- `PaperLib.OrderConvexValuation.residueOrdering_surjective`
- `PaperLib.OrderConvexValuation.compatibleOrderings_nonempty_iff_isSemireal`
- `PaperLib.OrderConvexValuation.natCard_fiber_residueOrdering`
- `PaperLib.OrderConvexValuation.LaurentSeries.natCard_compatibleOrderings_real`
- `compatibleOrderings_powerSeriesValuationSubring_complex_eq_empty` (in `PaperLib.OrderConvexValuation.LaurentSeries`)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Lam 1983](https://doi.org/10.1090/cbms/052), *Orderings, Valuations and Quadratic Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Prestel & Delzell 2001](https://doi.org/10.1007/978-3-662-04648-7), *Positive Polynomials*


### Ultraproducts, Ultrapowers, and Non-Archimedean Real Closed Fields

`PaperLib.FieldTheory.IsRealClosed.Ultraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsRealClosed/Ultraproduct.lean) · 45 public theorems · 4 definitions · 847 lines

This module develops the algebraic and order-theoretic infrastructure for dependent filter reduced products `Filter.Product` and ultraproducts along an ultrafilter `φ : Ultrafilter α`, establishes preservation of semireality under reduced products and the sharp bidirectional Łoś-type ultraproduct criterion for `IsRealClosed`, transfers these results across the canonical ring equivalence `Filter.Germ.productRingEquiv` to filter-germ ultrapowers `Filter.Germ`, and deduces that the hyperreal field `ℝ*` (`Hyperreal`) is a non-Archimedean real closed field.

**Main declarations**

- `Filter.Product.ofPi`, `Filter.Product.ofPi_def`
- `Filter.Product.inductionOn`, `Filter.Product.inductionOn₂`, `Filter.Product.inductionOn₃`
- `Filter.Product.coeRingHom`, `Filter.Product.coeRingHom_def`
- `Filter.Product.instCommRing`, `Filter.Product.instPartialOrder`, `Filter.Product.instIsOrderedAddMonoid`, `Filter.Product.instIsOrderedRing`
- `Filter.Product.exists_lift_poly`, `Filter.Product.eval_coe_eq_of_lift`
- `Filter.Product.eventually_isSumSq_of_isSumSq`, `Filter.Product.isSemireal_of_frequently`, `Filter.Product.instIsSemireal`
- `Filter.Product.instField`, `Filter.Product.instLinearOrder`, `Filter.Product.instIsStrictOrderedRing`, `Filter.Product.isSquare_coe_iff`
- `Filter.Product.isRealClosed_iff`, `Filter.Product.isRealClosed_of_eventually`, `Filter.Product.instIsRealClosed`
- `Filter.Germ.productRingEquiv`, `Filter.Germ.productRingEquiv_def`, `Filter.Germ.productRingEquiv_coe`, `Filter.Germ.productRingEquiv_symm_coe`
- `Filter.Germ.eventually_isSumSq_of_isSumSq`, `Filter.Germ.instIsSemireal`, `Filter.Germ.isSquare_coe_iff`, `Filter.Germ.instIsRealClosed`, `Filter.Germ.isRealClosed_iff`
- `Filter.Germ.constRingHom`, `Filter.Germ.constRingHom_def`, `Filter.Germ.mem_range_constRingHom_of_isRoot`, `Filter.Germ.const_lt_natCast_of_le_cofinite`, `Filter.Germ.not_archimedean_real_of_le_cofinite`, `Filter.Germ.isSemireal_and_not_isRealClosed_rat`, `Filter.Germ.not_isRealClosed_hyperfilter_rat`
- `Hyperreal.instIsRealClosed`, `Hyperreal.not_archimedean`, `Hyperreal.isRealClosed_and_not_archimedean`

**Sources**: [Prestel 1984](https://doi.org/10.1007/bfb0101548), *Lectures on Formally Real Fields*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts: An Introduction*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*


