# Algebra — WordFiltration – ZeroProductDetermined

Area `PaperLib.Algebra.Algebra` of DeepMind's PaperLib: 81 modules, 4,570 public theorems, 971 definitions. This file is part 2 of 2 (14 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WordFiltration/Basic` | 64 | Exhaustive Word Filtrations, Word Degree, Opposite Symmetry, and Graded Compatibility |
| `WordFiltration/Functoriality` | 85 | Functoriality of Word Filtrations, Associated Graded Algebras, Quotients, and Symbol Ideals |
| `WordFiltration/Noetherian` | 4 | Noncommutative Hilbert Basis Theorem and Rees Noetherian Equivalence |
| `WordFiltration/Rees` | 45 | Rees Algebra Deformation, Unit Fibres, Degree-One Generation, and Domain Transfers |
| `ZAlgebra/Basic` | 65 | Bondal--Polishchuk and Gordon--Stafford $\mathbb{Z}$-Algebras |
| `Zeon/Basic` | 95 | Zeon Algebras, Blade Bases, Universal Property, and Nilpotency Invariants |
| `Zeon/Generalized` | 27 | Generalized Zeon Algebras, Truncated Monomial Bases, and Signature Sharpness |
| `Zeon/IdemClifford` | 72 | Idem-Clifford Algebras and Tensor-Product Blade Bases |
| `Zeon/Involution` | 40 | Involutive Zeon Algebras, Neumann Inverses, and Roots |
| `ZeroProductDetermined/Basic` | 37 | Zero Product, Zero Lie Product, and Two-Sided Zero Product Determined Algebras |
| `ZeroProductDetermined/Derivations` | 15 | Bimodule Derivations, Separable Algebras, and Square-Zero Obstructions |
| `ZeroProductDetermined/Matrix` | 13 | Zero Product Properties of Upper Triangular and Full Matrix Algebras |
| `ZeroProductDetermined/Simple` | 32 | Zero Product Properties of Finite-Dimensional Simple and Semisimple Algebras |
| `ZeroProductDetermined/Tensor` | 18 | Universal Vector-Valued and Tensor Product Characterizations of 2-zpd and zLpd Algebras |

### Exhaustive Word Filtrations, Word Degree, Opposite Symmetry, and Graded Compatibility

`PaperLib.Algebra.Algebra.WordFiltration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/WordFiltration/Basic.lean) · 64 public theorems · 12 definitions · 995 lines

Flags: 1 formalization caveat

Given an associative `R`-algebra `A` and an `R`-linear generator family `f : M →ₗ[R] A`, `TauCeti.Algebra.wordFiltration f k = (1 ⊔ LinearMap.range f) ^ k` filters `A` by products of at most `k` elements of `LinearMap.range f`, with associated graded `R`-algebra `TauCeti.Algebra.wordFiltration.AssociatedGraded f = ⨁ k, GradedPiece f k`.

**Main definitions**

- `PaperLib.Algebra.opLinearMap`: opposite `R`-linear generator map `M →ₗ[R] Aᵐᵒᵖ`.
- `PaperLib.Algebra.wordFiltration.opGradedPieceEquiv`, `PaperLib.Algebra.wordFiltration.associatedGradedOpAlgEquiv`: opposite graded-piece linear equivalence and associated-graded `R`-algebra isomorphism.
- `PaperLib.Algebra.wordDegree`: minimal word-filtration step index of an element.
- `PaperLib.Algebra.leadingSymbol`: homogeneous leading symbol in `AssociatedGraded f`.
- `PaperLib.Algebra.wordFiltration.gradedPieceEquivGrade`, `PaperLib.Algebra.wordFiltration.associatedGradedAlgEquiv`: graded-piece and associated-graded isomorphisms with an internally `ℕ`-graded algebra.
- `PaperLib.Algebra.polyGenLinearMap`: generator map `Polynomial.monomial 1 : R →ₗ[R] R[X]` for the polynomial degree filtration.

**Main results**

- `PaperLib.Algebra.wordFiltration_congr_range`, `PaperLib.Algebra.wordFiltrationPrevious_congr_range`, `PaperLib.Algebra.wordFiltration_zero_map`, `PaperLib.Algebra.wordFiltration_comp_surjective`: generator-range invariance, zero generator map, and surjective linear precomposition.
- `PaperLib.Algebra.fg_wordFiltration`, `PaperLib.Algebra.fg_wordFiltrationPrevious`, `PaperLib.Algebra.wordFiltration.finite_gradedPiece`: finite generation of filtration steps and graded pieces when `Module.Finite R M`.
- `PaperLib.Algebra.map_op_wordFiltration`, `PaperLib.Algebra.mem_wordFiltration_opLinearMap_iff`: opposite transport of word-filtration steps.
- `PaperLib.Algebra.wordFiltration.isNoetherianRing_of_isExhaustive`, `PaperLib.Algebra.wordFiltration.isNoetherianRing_mulOpposite_of_isExhaustive`, and `wordFiltration.isNoetherianRing_mulOpposite_of_isNoetherianRing_associatedGraded_mulOpposite` (in `PaperLib.Algebra`): left- and right-Noetherian filtered-to-graded transfer.
- `PaperLib.Algebra.wordFiltration.isExhaustive_iff_adjoin_range_eq_top`, `PaperLib.Algebra.wordFiltration.isExhaustive_opLinearMap_iff`, `PaperLib.Algebra.wordFiltration.instIsExhaustiveOpLinearMap`, `PaperLib.Algebra.wordFiltration.isExhaustive_of_surjective`: exhaustive word filtrations (on `_root_.Algebra.Filtration.IsExhaustive`).
- `PaperLib.Algebra.wordDegree_eq_iff`, `PaperLib.Algebra.wordDegree_add_le`, `PaperLib.Algebra.wordDegree_smul_le`, `PaperLib.Algebra.wordDegree_mul_le`, `PaperLib.Algebra.wordDegree_sub_le`, `PaperLib.Algebra.wordDegree_mul`, `PaperLib.Algebra.leadingSymbol_eq_zero_iff`, `PaperLib.Algebra.leadingSymbol_mul`: exact word degree, ultrametric laws, and multiplicativity.
- `PaperLib.Algebra.range_pow_eq_of_gradedAlgebra`, `PaperLib.Algebra.wordFiltration_eq_iSup_grade`, `PaperLib.Algebra.coe_decompose_eq_zero_of_mem_wordFiltration`, `PaperLib.Algebra.disjoint_grade_wordFiltrationPrevious`, `PaperLib.Algebra.isExhaustive_of_range_pow_eq`: comparison with internally `ℕ`-graded algebras.
- `PaperLib.Algebra.mem_wordFiltration_polyGenLinearMap_iff`, `PaperLib.Algebra.instIsExhaustivePolyGenLinearMap`, `PaperLib.Algebra.wordDegree_polyGenLinearMap`, `PaperLib.Algebra.isExhaustive_polyGenLinearMap_int`, `PaperLib.Algebra.not_isExhaustive_zero_poly_int`: polynomial degree filtration and nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Generator-range invariance and finite generation of word-filtration steps, opposite-algebra isomorphism `gr(Aᵐᵒᵖ) ≃ₐ gr(A)ᵐᵒᵖ`, filtered-to-graded right-Noetherian transfer, equivalence of exhaustivity with `Algebra.adjoin R (range f) = ⊤`, and ultrametric/domain laws for `wordDegree` and `leadingSymbol`. (64 declarations; McConnell & Robson 2001; Năstăsescu & Van Oystaeyen 2004; Li & Van Oystaeyen 1996)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Li & Van Oystaeyen 1996](https://doi.org/10.1007/978-94-015-8759-4), *Zariskian Filtrations*


### Functoriality of Word Filtrations, Associated Graded Algebras, Quotients, and Symbol Ideals

`PaperLib.Algebra.Algebra.WordFiltration.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/WordFiltration/Functoriality.lean) · 85 public theorems · 10 definitions · 979 lines

Given `R`-algebras `A`, `B`, `C` equipped with `R`-linear generating families `f : M →ₗ[R] A`, `f' : N →ₗ[R] B`, and `f'' : P →ₗ[R] C`, an algebra homomorphism `g : A →ₐ[R] B` is compatible with the word filtrations (`PaperLib.Algebra.IsFilteredAlgHom f f' g`) when `g` carries every generator `f m` into `TauCeti.Algebra.wordFiltration f' 1`. This module develops the covariant functoriality of word filtrations, their homogeneous successive quotients, and their associated graded algebras, together with the lattice properties of symbol ideals and the canonical graded quotient isomorphism for two-sided ideals.

**Main definitions**

- `PaperLib.Algebra.IsFilteredAlgHom`: predicate that `g : A →ₐ[R] B` sends every generator `f m` into `wordFiltration f' 1`.
- `PaperLib.Algebra.wordFiltration.mapStep`: induced `R`-linear map `wordFiltration f k →ₗ[R] wordFiltration f' k`.
- `PaperLib.Algebra.wordFiltration.mapEquivStep`: induced `R`-linear equivalence `wordFiltration f k ≃ₗ[R] wordFiltration f' k` for a filtered algebra equivalence.
- `PaperLib.Algebra.wordFiltration.mapGradedPiece`: induced `R`-linear map `GradedPiece f k →ₗ[R] GradedPiece f' k` on successive quotients.
- `PaperLib.Algebra.wordFiltration.mapAssociatedGraded`: induced `R`-algebra homomorphism `AssociatedGraded f →ₐ[R] AssociatedGraded f'`.
- `PaperLib.Algebra.wordFiltration.mapAssociatedGradedAlgEquiv`: induced `R`-algebra equivalence `AssociatedGraded f ≃ₐ[R] AssociatedGraded f'`.
- `PaperLib.Algebra.wordFiltration.quotientLinearMap`: the projected generating family `M →ₗ[R] A ⧸ I` of a quotient algebra.
- `PaperLib.Algebra.wordFiltration.quotientSymbolIdealAlgEquiv`: canonical `R`-algebra equivalence `(AssociatedGraded f ⧸ symbolIdeal f I) ≃ₐ[R] AssociatedGraded (quotientLinearMap f I)`.

**Main results**

- `PaperLib.Algebra.IsFilteredAlgHom.map_wordFiltration_le`, `PaperLib.Algebra.wordFiltration.mapStep_id`, `PaperLib.Algebra.wordFiltration.mapStep_comp`: step preservation and functoriality of `mapStep`.
- `PaperLib.Algebra.map_wordFiltration_eq_of_rightInverse`, `PaperLib.Algebra.comap_wordFiltration_eq_of_leftInverse`: exact filtration-step images and preimages under split epimorphisms and split monomorphisms.
- `PaperLib.Algebra.wordFiltration.mapAssociatedGraded_id`, `PaperLib.Algebra.wordFiltration.mapAssociatedGraded_comp`, `PaperLib.Algebra.wordFiltration.mapAssociatedGraded_surjective_iff`, `PaperLib.Algebra.wordFiltration.mapAssociatedGraded_injective_iff`: functoriality and degreewise exactness characterizations for `mapAssociatedGraded`.
- `PaperLib.Algebra.wordFiltration.symbolIdeal_isTwoSided`: `symbolIdeal f I` is two-sided whenever `I` is two-sided.
- `PaperLib.Algebra.wordFiltration.mapAssociatedGraded_quotientMkₐ_surjective`, `PaperLib.Algebra.wordFiltration.ker_mapAssociatedGraded_quotientMkₐ`: surjectivity and kernel identification for the induced associated-graded quotient homomorphism.

**Literature-linked results**

- *theorem, exact match* — Covariant functoriality of `mapStep` and `mapAssociatedGraded`, exactness under split monomorphisms and epimorphisms, graded ideal lattice properties of `symbolIdeal`, and canonical graded algebra isomorphism `gr(A ⧸ I) ≃ₐ[R] gr(A) ⧸ symbolIdeal I`. (85 declarations; McConnell & Robson 2001; Năstăsescu & Van Oystaeyen 2004; Li & Van Oystaeyen 1996)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Li & Van Oystaeyen 1996](https://doi.org/10.1007/978-94-015-8759-4), *Zariskian Filtrations*


### Noncommutative Hilbert Basis Theorem and Rees Noetherian Equivalence

`PaperLib.Algebra.Algebra.WordFiltration.Noetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/WordFiltration/Noetherian.lean) · 4 public theorems · 9 definitions · 695 lines

Let `f : M →ₗ[R] A` be a linear generating family of an associative `R`-algebra `A` over a commutative ring `R`, with associated graded algebra `TauCeti.Algebra.wordFiltration.AssociatedGraded f` and Rees algebra `TauCeti.Algebra.wordFiltration.Rees f` inside `A[X]`.

**Main definitions**

- None (this module proves structural Noetherianity theorems on `Polynomial B`, `TauCeti.Algebra.wordFiltration.Rees f`, and `TauCeti.Algebra.wordFiltration.AssociatedGraded f`).

**Main results**

- `PaperLib.Polynomial.isNoetherianRing_of_ring`: noncommutative Hilbert basis theorem for `B[X]` over a left-Noetherian associative ring `B`.
- `PaperLib.Algebra.wordFiltration.isNoetherianRing_associatedGraded_of_isNoetherianRing_rees`: left Noetherianity descends from `Rees f` to `AssociatedGraded f`.
- `PaperLib.Algebra.wordFiltration.isNoetherianRing_rees_of_isNoetherianRing_associatedGraded`: left Noetherianity lifts from `AssociatedGraded f` to `Rees f`.
- `PaperLib.Algebra.wordFiltration.isNoetherianRing_rees_iff`: `IsNoetherianRing (Rees f) ↔ IsNoetherianRing (AssociatedGraded f)`.

**Literature-linked results**

- *theorem, exact match* — Noncommutative Hilbert basis theorem (`PaperLib.Polynomial.isNoetherianRing_of_ring`) for `B[X]` over any left-Noetherian associative ring `B`, and exact equivalence `IsNoetherianRing (Rees f) ↔ IsNoetherianRing (AssociatedGraded f)` without commutativity or exhaustivity assumptions. (4 declarations; McConnell & Robson 2001; Năstăsescu & Van Oystaeyen 2004; Li & Van Oystaeyen 1996)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Li & Van Oystaeyen 1996](https://doi.org/10.1007/978-94-015-8759-4), *Zariskian Filtrations*


### Rees Algebra Deformation, Unit Fibres, Degree-One Generation, and Domain Transfers

`PaperLib.Algebra.Algebra.WordFiltration.Rees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/WordFiltration/Rees.lean) · 45 public theorems · 8 definitions · 686 lines

Let `f : M →ₗ[R] A` be a linear generating family of an associative `R`-algebra `A` over a commutative ring `R`, with associated word filtration `TauCeti.Algebra.wordFiltration f`, associated graded algebra `TauCeti.Algebra.wordFiltration.AssociatedGraded f`, and Rees algebra `TauCeti.Algebra.wordFiltration.Rees f` inside `A[X]`.

**Main definitions**

- `PaperLib.Algebra.wordFiltration.reesParam`, `PaperLib.Algebra.wordFiltration.reesGen`: the central parameter and degree-one linear generator lift into `Rees f`.
- `PaperLib.Algebra.wordFiltration.reesEval`, `PaperLib.Algebra.wordFiltration.reesUnitFiberEquiv`, `PaperLib.Algebra.wordFiltration.reesOneFiberEquiv`: scalar evaluation and unit/one fibre algebra equivalences onto `A`.
- `PaperLib.Algebra.wordFiltration.reesParamPolyHom`: polynomial evaluation in `reesParam f` as an `R`-algebra homomorphism `R[X] →ₐ[R] Rees f`.
- `PaperLib.Algebra.wordFiltration.gaussianRatGen`, `PaperLib.Algebra.wordFiltration.gaussianRatGradedNilpotent`: Gaussian-rational generating map and degree-one square-zero symbol class.

**Main results**

- `PaperLib.Algebra.wordFiltration.commute_reesParam`, `PaperLib.Algebra.wordFiltration.reesParam_mul_injective`, `PaperLib.Algebra.wordFiltration.reesParam_pow_mul_injective`, `PaperLib.Algebra.wordFiltration.ker_reesSymbol_eq_span_reesParam`: centrality, regularity, and symbol-kernel property of `reesParam f`.
- `PaperLib.Algebra.wordFiltration.adjoin_grade_one_rees_eq_top`, `PaperLib.Algebra.wordFiltration.adjoin_reesParam_insert_range_reesGen_eq_top`, `PaperLib.Algebra.wordFiltration.finiteType_rees`: degree-one generation and finite-type algebra structure of `Rees f`.
- `PaperLib.Algebra.wordFiltration.ker_reesEval`, `PaperLib.Algebra.wordFiltration.reesEval_surjective`: kernel and surjectivity of scalar evaluation at units.
- `PaperLib.Algebra.wordFiltration.reesParamPolyHom_mul_eq_zero_iff`, `PaperLib.Algebra.wordFiltration.reesParamPolyHom_injective`: torsion-free polynomial multiplication and injectivity of `reesParamPolyHom`.
- `PaperLib.Algebra.wordFiltration.exists_reesParam_pow_mul_reesSymbol_ne_zero`, `PaperLib.Algebra.wordFiltration.noZeroDivisors_rees_of_noZeroDivisors_associatedGraded`, `PaperLib.Algebra.wordFiltration.isDomain_rees_of_noZeroDivisors_associatedGraded`, `PaperLib.Algebra.wordFiltration.noZeroDivisors_rees_of_noZeroDivisors`, `PaperLib.Algebra.wordFiltration.isDomain_rees_of_isDomain`: maximal parameter extraction and graded-to-Rees / ambient-to-Rees domain transfers.
- `PaperLib.Algebra.wordFiltration.isDomain_quadraticAlgebra_rat_neg_one`, `PaperLib.Algebra.wordFiltration.iSup_wordFiltration_gaussianRatGen`, `PaperLib.Algebra.wordFiltration.isDomain_rees_gaussianRatGen`, `PaperLib.Algebra.wordFiltration.gaussianRatGradedNilpotent_ne_zero`, `PaperLib.Algebra.wordFiltration.gaussianRatGradedNilpotent_sq_eq_zero`, `PaperLib.Algebra.wordFiltration.not_noZeroDivisors_associatedGraded_gaussianRatGen`: counterexample to the converse of the domain transfer on `ℚ[i]`.

**Literature-linked results**

- *theorem, close match* — Degree-1 algebra generation and finite-type transfer for `Rees f`, exact kernel `(X - r)` and unit-fiber isomorphism `Rees f ⧸ (X - r) ≃ₐ[R] A` for exhaustive filtrations, `X`-torsion-freeness and maximal `X^m`-factorization, and domain transfer from `AssociatedGraded f` to `Rees f`. (45 declarations; McConnell & Robson 2001; Năstăsescu & Van Oystaeyen 2004; Li & Van Oystaeyen 1996)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Li & Van Oystaeyen 1996](https://doi.org/10.1007/978-94-015-8759-4), *Zariskian Filtrations*


### Bondal--Polishchuk and Gordon--Stafford $\mathbb{Z}$-Algebras

`PaperLib.Algebra.Algebra.ZAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/ZAlgebra/Basic.lean) · 65 public theorems · 43 definitions · 894 lines

Foundational theory of Bondal--Polishchuk and Gordon--Stafford $\mathbb{Z}$-algebras over a commutative semiring `R`, formalized under standard Lean axioms: diagonal associative algebras, homomorphisms and equivalences, opposite and shifted $\mathbb{Z}$-algebras, embeddings of $\mathbb{N}$-graded algebras and modules, finite-generation criteria for $\mathbb{N}$-graded modules, and non-shift-periodic separation examples.

**Main definitions**

- `PaperLib.ZAlgebra`, `PaperLib.ZAlgebra.IsUpperTriangular`, `PaperLib.ZAlgebra.Diag`, `PaperLib.ZAlgebraHom`, `PaperLib.ZAlgebraEquiv`, `PaperLib.ZAlgebra.op`, `PaperLib.ZAlgebra.shift`, `PaperLib.ZAlgebra.IsShiftPeriodic`
- `PaperLib.ZAlgebra.gradedPiece`, `PaperLib.ZAlgebra.ofGraded`, `PaperLib.ZAlgebra.ofGradedPieceEquiv`, `PaperLib.ZAlgebra.ofGradedDiagAlgEquiv`, `PaperLib.ZAlgebra.ofGradedShiftEquiv`
- `PaperLib.ZAlgebraModule`, `PaperLib.ZAlgebraModuleHom`, `PaperLib.ZAlgebraModule.shift`, `PaperLib.ZAlgebraModule.comap`, `PaperLib.ZAlgebraModule.ofGraded`, `PaperLib.ZAlgebraModule.toGradedAlgHom`, `PaperLib.ZAlgebraModule.toGradedModule`
- `PaperLib.GradedModule.gradeZeroSubmodule`, `PaperLib.ZAlgebra.polynomialNatGrade`, `PaperLib.ZAlgebra.diagVarySubmodule`, `PaperLib.ZAlgebra.diagVaryZAlgebra`

**Main results**

- `PaperLib.ZAlgebra.isUpperTriangular_op_iff`, `PaperLib.ZAlgebra.isUpperTriangular_shift_iff`, `PaperLib.ZAlgebra.ofGraded_isUpperTriangular`, `PaperLib.ZAlgebra.ofGraded_isShiftPeriodic`
- `PaperLib.GradedModule.moduleFinite_of_fg_step`, `PaperLib.GradedModule.moduleFinite_of_fg_cyclic`
- `PaperLib.ZAlgebra.diagVaryZAlgebra_isUpperTriangular`, `PaperLib.ZAlgebra.not_isShiftPeriodic_diagVary`

**Literature-linked results**

- *theorem, close match* — Proves upper-triangularity invariance under shift and opposite, upper-triangularity of Z-algebras from N-graded algebras, and finite-generation criteria for graded modules. (7 declarations; Bondal & Polishchuk 1994; Gordon & Stafford 2005; Sierra 2009)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bondal & Polishchuk 1994](https://doi.org/10.1070/im1994v042n02abeh001536), *Homological properties of associative algebras: the method of helices*; [Gordon & Stafford 2005](https://doi.org/10.1016/j.aim.2004.12.005), *Rational Cherednik algebras and Hilbert schemes*; [Sierra 2009](https://doi.org/10.1007/s10468-009-9193-y), *G-algebras, Twistings, and Equivalences of Graded Categories*; [Artin & Zhang 1994](https://doi.org/10.1006/aima.1994.1087), *Noncommutative Projective Schemes*


### Zeon Algebras, Blade Bases, Universal Property, and Nilpotency Invariants

`PaperLib.Algebra.Algebra.Zeon.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/Zeon/Basic.lean) · 95 public theorems · 17 definitions · 1,229 lines

This module develops the commutative zeon (nil-Clifford) algebra $\mathcal{Z}_\iota(R)$ over a commutative semiring `R` on an arbitrary index type `ι` without requiring `[DecidableEq ι]` on the carrier or its ring and algebra instances. Elements are finitely supported formal `R`-linear combinations of finite subsets `I : Finset ι` (basis blades $\zeta_I$), multiplied by the disjoint-union rule $\zeta_I \zeta_J = \zeta_{I \cup J}$ when `Disjoint I J` and `0` otherwise.

**Main definitions**

- `PaperLib.ZeonAlgebra`: the zeon algebra $\mathcal{Z}_\iota(R)$ over `R` on index type `ι`.
- `PaperLib.ZeonAlgebra.coeff`, `PaperLib.ZeonAlgebra.support`, `PaperLib.ZeonAlgebra.blade`, `PaperLib.ZeonAlgebra.gen`: blade coordinates, finite support, basis blades $\zeta_I$, and generators $\zeta_i$.
- `PaperLib.ZeonAlgebra.bladeBasis`: the canonical `R`-module basis indexed by `Finset ι`.
- `PaperLib.ZeonAlgebra.lift`, `PaperLib.ZeonAlgebra.mapEmbed`, `PaperLib.ZeonAlgebra.mvPolynomialQuotientAlgEquiv`: universal property for square-zero families, injective functoriality along `ι ↪ κ`, and the polynomial quotient isomorphism $R[X_i \mid i \in \iota] / \langle X_i^2 \rangle \simeq \mathcal{Z}_\iota(R)$.
- `PaperLib.ZeonAlgebra.gradeProj`, `PaperLib.ZeonAlgebra.scalarPart`, `PaperLib.ZeonAlgebra.dualPart`, `PaperLib.ZeonAlgebra.scalarSum`, `PaperLib.ZeonAlgebra.nilpotencyIndex`, `PaperLib.ZeonAlgebra.minGrade`: homogeneous grade projections $\langle z \rangle_k$, scalar part $\mathfrak{R} z$, nilpotent dual part $\mathfrak{D} z$, scalar sum $\langle\!\langle z \rangle\!\rangle$, nilpotency index $\kappa(z)$, and minimal grade $\natural z$.

**Main results**

- `PaperLib.ZeonAlgebra.coeff_mul`: subset-convolution formula for blade coordinates of a product.
- `PaperLib.ZeonAlgebra.prod_gen`, `PaperLib.ZeonAlgebra.gen_sq`: generator product and square-zero identities.
- `PaperLib.ZeonAlgebra.mapEmbed_injective`: injectivity of functorial embeddings along `ι ↪ κ`.
- `PaperLib.ZeonAlgebra.gradeProj_mul_gradeProj`: multiplicativity of the homogeneous grading.
- `PaperLib.ZeonAlgebra.sum_gen_pow`, `PaperLib.ZeonAlgebra.nilpotencyIndex_sum_gen`: factorial power law and sharp nilpotency index for sums of generators.
- `PaperLib.ZeonAlgebra.isNilpotent_dualPart`, `PaperLib.ZeonAlgebra.isNilpotent_iff_scalarPart_eq_zero`: nilpotency of the dual part and characterization of nilpotent elements over reduced rings.

**Literature-linked results**

- *theorem, close match* — Proves square-zero generator laws, vanishing of non-disjoint blade products, multiplicativity of grading, sharpness of the nilpotency index, and canonical scalar-plus-dual decomposition. (8 declarations; Neto & dos Anjos 2014; Schott & Staples 2012)

**Sources**: [Schott & Staples 2012](https://doi.org/10.1142/p843), *Operator Calculus on Graphs*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neto & dos Anjos 2014](https://doi.org/10.1137/130906684), *Zeon Algebra and Combinatorial Identities*


### Generalized Zeon Algebras, Truncated Monomial Bases, and Signature Sharpness

`PaperLib.Algebra.Algebra.Zeon.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/Zeon/Generalized.lean) · 27 public theorems · 10 definitions · 503 lines

This module develops generalized zeon algebras $\mathcal{Z}_{\mathbf{s}}(R) = R[X_i \mid i \in \iota] / \langle X_i^{s_i} \mid i \in \iota \rangle$ over a commutative ring `R` for an arbitrary index type `ι` and signature `s : ι → ℕ`. We construct the truncated monomial `R`-module basis indexed by `{a : ι →₀ ℕ // ∀ i, a i < s i}` when `∀ i, 0 < s i`, establish the universal property and constant-signature-`2` isomorphism with `PaperLib.ZeonAlgebra R ι`, prove the exact generator nilpotency and pairwise-product vanishing characterizations, prove the impossibility of satisfying both generator equivalences when some `s i = 1`, and verify concrete identities in $\mathcal{Z}_{(2, 3, 5)}(\mathbb{R})$.

**Main definitions**

- `PaperLib.GenZeonAlgebra`: the generalized zeon algebra $R[X_i \mid i \in \iota] / \langle X_i^{s_i} \rangle$ of signature `s : ι → ℕ`.
- `PaperLib.GenZeonAlgebra.TruncExp`, `PaperLib.GenZeonAlgebra.gen`, `PaperLib.GenZeonAlgebra.monomial`: truncated exponent tuples, generators $\nu_i$, and monomial cosets $\nu^a$.
- `PaperLib.GenZeonAlgebra.basis`: the `R`-module basis of truncated monomials when `∀ i, 0 < s i`.
- `PaperLib.GenZeonAlgebra.lift`, `PaperLib.GenZeonAlgebra.zeonAlgEquiv`: universal property for families satisfying `f i ^ s i = 0`, and canonical isomorphism `PaperLib.GenZeonAlgebra R (fun _ : ι ↦ 2) ≃ₐ[R] PaperLib.ZeonAlgebra R ι`.

**Main results**

- `PaperLib.GenZeonAlgebra.monomial_mul_monomial`: truncated monomial multiplication rule.
- `PaperLib.GenZeonAlgebra.gen_pow_eq_zero_iff`, `PaperLib.GenZeonAlgebra.gen_mul_gen_eq_zero_iff`, `PaperLib.GenZeonAlgebra.not_exists_gen_relations_of_eq_one`: generator relation characterizations and signature sharpness at `s i = 1`.
- `PaperLib.GenZeonAlgebra.example_235_sq`, `PaperLib.GenZeonAlgebra.example_235_mul`: concrete identities in `PaperLib.GenZeonAlgebra ℝ ![2, 3, 5]`.

**Literature-linked results**

- *theorem, close match* — Proves truncated monomial multiplication, basis representation, exact generator nilpotency index s_i, pairwise-product vanishing criterion, and impossibility of degree-1 signature relations. (9 declarations; Staples 2019; Feinsilver 2008; Neto & dos Anjos 2014)

**Sources**: [Staples 2019](https://doi.org/10.1142/11340), *Clifford Algebras and Zeons*; [Schott & Staples 2012](https://doi.org/10.1142/p843), *Operator Calculus on Graphs*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Feinsilver 2008](https://doi.org/10.31390/cosa.2.2.06), *Zeon algebra, Fock space, and Markov chains*; [Neto & dos Anjos 2014](https://doi.org/10.1137/130906684), *Zeon Algebra and Combinatorial Identities*


### Idem-Clifford Algebras and Tensor-Product Blade Bases

`PaperLib.Algebra.Algebra.Zeon.IdemClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/Zeon/IdemClifford.lean) · 72 public theorems · 15 definitions · 919 lines

This module develops the commutative idem-Clifford (union-semilattice) algebra $\mathcal{I}_\iota(R)$ over a commutative semiring `R` on an arbitrary index type `ι` without requiring `[DecidableEq ι]` on the carrier or its ring and algebra instances, together with its universal property for families of idempotents, functoriality along injections, polynomial quotient presentation $R[X_i \mid i \in \iota] / \langle X_i^2 - X_i \rangle \simeq \mathcal{I}_\iota(R)$, coproduct tensor isomorphism $\mathcal{I}_\iota(R) \otimes_R \mathcal{I}_\kappa(R) \simeq \mathcal{I}_{\iota \sqcup \kappa}(R)$, canonical tensor-product blade bases for $\mathcal{Z}_\iota(R) \otimes_R \mathcal{I}_\kappa(R)$, $\mathcal{Z}_{\mathbf{s}}(R) \otimes_R \mathcal{I}_\kappa(R)$, and $\mathcal{I}_\iota(R) \otimes_R \mathcal{I}_\kappa(R)$, and concrete identities in $\mathcal{I}_6(\mathbb{R})$.

**Main definitions**

- `PaperLib.IdemCliffordAlgebra`: the idem-Clifford algebra $\mathcal{I}_\iota(R)$ over `R` on index type `ι`.
- `PaperLib.IdemCliffordAlgebra.coeff`, `PaperLib.IdemCliffordAlgebra.support`, `PaperLib.IdemCliffordAlgebra.blade`, `PaperLib.IdemCliffordAlgebra.gen`, `PaperLib.IdemCliffordAlgebra.bladeBasis`: blade coordinates, finite support, idempotent blades $\varepsilon_I$, generators $\varepsilon_i$, and canonical `R`-module basis.
- `PaperLib.IdemCliffordAlgebra.lift`, `PaperLib.IdemCliffordAlgebra.mapEmbed`, `PaperLib.IdemCliffordAlgebra.mvPolynomialQuotientAlgEquiv`, `PaperLib.IdemCliffordAlgebra.tensorAlgEquiv`: universal property, injective functoriality, polynomial quotient presentation, and tensor coproduct isomorphism.
- `PaperLib.IdemCliffordAlgebra.idemTensorBasis`, `PaperLib.ZeonAlgebra.idemTensorBasis`, `PaperLib.GenZeonAlgebra.idemTensorBasis`: canonical tensor-product blade bases.

**Main results**

- `PaperLib.IdemCliffordAlgebra.blade_mul_blade`, `PaperLib.IdemCliffordAlgebra.gen_sq`, `PaperLib.IdemCliffordAlgebra.prod_gen`: union-semilattice blade arithmetic and idempotence.
- `PaperLib.IdemCliffordAlgebra.mapEmbed_injective`: injectivity of functorial embeddings along `ι ↪ κ`.
- `PaperLib.IdemCliffordAlgebra.blade_tmul_blade_mul`, `PaperLib.ZeonAlgebra.blade_tmul_idem_blade_mul`, `PaperLib.GenZeonAlgebra.monomial_tmul_idem_blade_mul`: pure-tensor multiplication rules.
- `PaperLib.IdemCliffordAlgebra.example_fin6_sq`, `PaperLib.IdemCliffordAlgebra.example_fin6_mul`: concrete identities in `PaperLib.IdemCliffordAlgebra ℝ (Fin 6)`.

**Literature-linked results**

- *theorem, close match* — Proves commutativity and idempotence of generators, universal factorization, injectivity of index-embedding maps, tensor-coproduct generator images, and polynomial quotient presentation. (8 declarations; Staples 2019; Schott & Staples 2012; Neto & dos Anjos 2014)

**Sources**: [Staples 2019](https://doi.org/10.1142/11340), *Clifford Algebras and Zeons*; [Schott & Staples 2012](https://doi.org/10.1142/p843), *Operator Calculus on Graphs*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Feinsilver 2008](https://doi.org/10.31390/cosa.2.2.06), *Zeon algebra, Fock space, and Markov chains*; [Neto & dos Anjos 2014](https://doi.org/10.1137/130906684), *Zeon Algebra and Combinatorial Identities*


### Involutive Zeon Algebras, Neumann Inverses, and Roots

`PaperLib.Algebra.Algebra.Zeon.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/Zeon/Involution.lean) · 40 public theorems · 8 definitions · 857 lines

This module extends `PaperLib.ZeonAlgebra R ι` with the canonical coefficientwise involution (`Star` / `StarRing`) induced by a star operation on the base ring `R`, together with its fixed-point real zeon subalgebra $\mathfrak{Z}_\iota(\mathbb{C}) = \{u \in \mathcal{Z}_\iota(\mathbb{C}) \mid \overline{u} = u\}$, the scalar-part invertibility characterization and explicit Neumann series inverse formula, and recursive $k$-th root extraction over $\mathbb{C}$.

**Main definitions**

- `PaperLib.ZeonAlgebra.instStar`, `PaperLib.ZeonAlgebra.instStarRing`, `PaperLib.ZeonAlgebra.instStarModule`: coefficientwise involution $\overline{\sum_I u_I \zeta_I} = \sum_I \overline{u_I} \zeta_I$ fixing all basis blades.
- `PaperLib.ZeonAlgebra.realSubring`, `PaperLib.ZeonAlgebra.complexRealSubalgebra`: fixed-point real subring and $\mathbb{R}$-subalgebra $\{u \in \mathcal{Z}_\iota(R) \mid \overline{u} = u\}$.
- `PaperLib.ZeonAlgebra.neumannInv`: explicit finite Neumann-series inverse over a field using `PaperLib.ZeonAlgebra.nilpotencyIndex`.
- `PaperLib.ZeonAlgebra.finSuccEmbed`, `PaperLib.ZeonAlgebra.finPredSubset`, `PaperLib.ZeonAlgebra.finSuccSplitFst`, `PaperLib.ZeonAlgebra.finSuccSplitSnd`: recursive splitting $\mathcal{Z}_{\mathrm{Fin}\,(n+1)}(R) \cong \mathcal{Z}_{\mathrm{Fin}\,n}(R) + \zeta_n \mathcal{Z}_{\mathrm{Fin}\,n}(R)$.
- `PaperLib.ZeonAlgebra.recRoot`: recursive $k$-th root extraction on `PaperLib.ZeonAlgebra ℂ (Fin n)`.

**Main results**

- `PaperLib.ZeonAlgebra.isSelfAdjoint_iff_coeff`: coordinatewise characterization of self-adjoint zeon elements.
- `PaperLib.ZeonAlgebra.isUnit_iff_scalarPart_isUnit`, `PaperLib.ZeonAlgebra.isUnit_iff_scalarPart_ne_zero`, `PaperLib.ZeonAlgebra.mul_neumannInv_eq_one`, `PaperLib.ZeonAlgebra.neumannInv_mul_eq_one`: invertibility characterization and exactness of the finite Neumann inverse.
- `PaperLib.ZeonAlgebra.finSuccEmbed_split_add_gen_mul`, `PaperLib.ZeonAlgebra.eq_and_eq_of_finSuccEmbed_add_gen_mul`: existence and uniqueness of the inductive dimension splitting.
- `PaperLib.ZeonAlgebra.pow_recRoot_eq`, `PaperLib.ZeonAlgebra.scalarPart_recRoot`, `PaperLib.ZeonAlgebra.exists_pow_eq`, `PaperLib.ZeonAlgebra.existsUnique_pow_eq_with_scalarPart`, `PaperLib.ZeonAlgebra.ncard_pow_eq`: existence, recursive formula, scalar-part uniqueness, and exact $k$-fold root count for $k$-th roots of invertible complex zeons.

**Literature-linked results**

- *theorem, close match* — Proves coefficientwise conjugation and real-subalgebra characterization, exactness and uniqueness of the Neumann inverse, inductive splitting u = u_0 + zeta_n u_1, and existence of k-th roots in zeon algebras. (9 declarations; Dollar & Staples 2017; Staples 2019)

**Sources**: [Staples 2019](https://doi.org/10.1142/11340), *Clifford Algebras and Zeons*; [Schott & Staples 2012](https://doi.org/10.1142/p843), *Operator Calculus on Graphs*; [Dollar & Staples 2017](https://doi.org/10.1007/s00006-016-0732-4), *Zeon Roots*; [Feinsilver 2008](https://doi.org/10.31390/cosa.2.2.06), *Zeon algebra, Fock space, and Markov chains*


### Zero Product, Zero Lie Product, and Two-Sided Zero Product Determined Algebras

`PaperLib.Algebra.Algebra.ZeroProductDetermined.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/ZeroProductDetermined/Basic.lean) · 37 public theorems · 5 definitions · 942 lines

This module develops the foundational theory of zero product determined (zpd), zero Lie product determined (zLpd), and two-sided zero product determined (2-zpd) unital associative algebras over a commutative semiring or ring `R`:

1. **Core classes and idempotent generation**: `PaperLib.Algebra.IsZeroProductDetermined`, `PaperLib.Algebra.IsZeroLieProductDetermined`, `PaperLib.Algebra.IsTwoSidedZeroProductDetermined`, and `PaperLib.Algebra.IsIdempotentGenerated`, together with `*_iff` unfolding characterizations and a bridge to the ring Lie bracket `⁅x, y⁆`.
2. **Commutator reformulation, isomorphism invariance, commutativity, and base rings**: the equivalence between `τ₁ (x * y) + τ₂ (y * x)` and `φ x y - φ (x * y) 1 = τ (x * y - y * x)`, invariance under `R`-algebra equivalences (`AlgEquiv`), collapse of 2-zpd to zpd for commutative algebras, and base-ring instances on `R`.
3. **Brešar's symmetry criterion and basic implications**: the symmetry characterization `φ x 1 = φ 1 x` for zpd algebras, the implications from 2-zpd to both zpd and zLpd, and the sufficiency of idempotent generation over a commutative ring.
4. **Four-variable transition identity and symmetric specialization**: the associative four-variable identity for zpd algebras applied to bilinear functionals vanishing on two-sided zero products, and its specialization to symmetric bilinear functionals when `2` is invertible.
5. **Square-zero spans, commutators, products, and infinite-product failure**: the square-zero span `PaperLib.Algebra.squareZeroSpan`, center stability, isomorphism transport, the inclusions `[A, A]_F ≤ squareZeroSpan F A` for zpd algebras over a field and `squareZeroSpan R A ≤ [A, A]_R` for von Neumann regular algebras, binary and finite direct product permanence of 2-zpd, and the counterexample `ℕ → ℚ` showing that infinite products fail both zpd and 2-zpd over `ℚ`.

**Main definitions**

- `PaperLib.Algebra.IsZeroProductDetermined`: zero product determined (zpd) algebras.
- `PaperLib.Algebra.IsZeroLieProductDetermined`: zero Lie product determined (zLpd) algebras.
- `PaperLib.Algebra.IsTwoSidedZeroProductDetermined`: two-sided zero product determined (2-zpd) algebras.
- `PaperLib.Algebra.IsIdempotentGenerated`: idempotent-generated algebras.
- `PaperLib.Algebra.squareZeroSpan`: `R`-submodule spanned by square-zero elements.

**Main results**

- `PaperLib.Algebra.isZeroProductDetermined_iff`, `PaperLib.Algebra.isZeroLieProductDetermined_iff`, `PaperLib.Algebra.isZeroLieProductDetermined_iff_lie`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_iff`, `PaperLib.Algebra.exists_linearMap_twoSided_iff_sub_one_eq_lie`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_iff_sub_one_eq_lie`: unfolding and commutator characterizations.
- `PaperLib.Algebra.isIdempotentGenerated_def`, `PaperLib.Algebra.isIdempotentGenerated_iff`, `PaperLib.Algebra.IsIdempotentGenerated.of_algEquiv`, `PaperLib.AlgEquiv.isIdempotentGenerated_iff`: idempotent generation and isomorphism invariance.
- `PaperLib.Algebra.IsZeroProductDetermined.of_algEquiv`, `PaperLib.AlgEquiv.isZeroProductDetermined_iff`, `PaperLib.Algebra.IsZeroLieProductDetermined.of_algEquiv`, `PaperLib.AlgEquiv.isZeroLieProductDetermined_iff`, `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.of_algEquiv`, `PaperLib.AlgEquiv.isTwoSidedZeroProductDetermined_iff`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_iff_isZeroProductDetermined_of_comm`, `PaperLib.Algebra.instIsZeroProductDeterminedSelf`, `PaperLib.Algebra.instIsTwoSidedZeroProductDeterminedSelf`, `PaperLib.Algebra.instIsZeroLieProductDeterminedSelf`: invariance, commutative collapse, and base rings.
- `PaperLib.Algebra.isZeroProductDetermined_iff_apply_one_eq_one_apply`, `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.isZeroProductDetermined`, `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.isZeroLieProductDetermined`, `PaperLib.Algebra.IsIdempotentGenerated.isZeroProductDetermined`, `PaperLib.Algebra.IsIdempotentGenerated.isTwoSidedZeroProductDetermined_of_comm`: symmetry criterion, implications, and idempotent generation.
- `PaperLib.Algebra.IsZeroProductDetermined.bilinForm_four_var_identity`, `PaperLib.Algebra.IsZeroProductDetermined.two_smul_eq_of_isSymm`, `PaperLib.Algebra.IsZeroProductDetermined.apply_eq_inv_two_mul_of_isSymm`, `PaperLib.Algebra.IsZeroProductDetermined.apply_eq_two_inv_mul_of_isSymm`: four-variable transition identity and symmetric specialization.
- `PaperLib.Algebra.squareZeroSpan_def`, `PaperLib.Algebra.pow_two_eq_zero_mem_squareZeroSpan`, `PaperLib.Algebra.center_mul_mem_squareZeroSpan`, `PaperLib.AlgEquiv.map_squareZeroSpan`, `PaperLib.AlgEquiv.mem_squareZeroSpan_iff`, `PaperLib.Algebra.IsZeroProductDetermined.commutatorSubmodule_le_squareZeroSpan`, `PaperLib.Algebra.squareZeroSpan_le_commutatorSubmodule_of_forall_mul_self`: square-zero span and commutator inclusions.
- `PaperLib.Algebra.isTwoSidedZeroProductDetermined_prod_iff`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_pi_iff`, `PaperLib.Algebra.not_isZeroProductDetermined_nat_fun_rat`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_nat_fun_rat`: finite product permanence and infinite product counterexample.

**Literature-linked results**

- *theorem, close match* — Proves implication 2-zpd => zLpd, coincidence of 2-zpd and zpd for commutative algebras, containment of commutators in the square-zero span for zpd algebras, product preservation, and an infinite-product non-zpd witness. (8 declarations; Brešar 2021; Brešar, Grašič & Ortega 2009; Brešar 2007; Grašič 2010)

**Sources**: [Brešar 2021](https://doi.org/10.1007/978-3-030-80242-4), *Zero Product Determined Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Brešar, Grašič & Ortega 2009](https://doi.org/10.1016/j.laa.2007.11.018), *Zero product determined matrix algebras*; [Brešar 2007](https://doi.org/10.1017/s0308210504001088), *Characterizing homomorphisms, derivations and multipliers in rings with idempotents*; [Grašič 2010](https://doi.org/10.1080/03081080903191672), *Zero product determined classical Lie algebras*


### Bimodule Derivations, Separable Algebras, and Square-Zero Obstructions

`PaperLib.Algebra.Algebra.ZeroProductDetermined.Derivations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/ZeroProductDetermined/Derivations.lean) · 15 public theorems · 9 definitions · 862 lines

This module connects two-sided zero product determination (2-zpd) with associative bimodule derivations, associative separability, and truncated polynomial obstructions:

1. **Innerness of bimodule derivations and the annihilator action submodule**: the predicate `PaperLib.BimoduleDerivation.IsInner` for associative bimodule derivations into `A`-bimodules and the annihilator action submodule `PaperLib.Algebra.annihilatorActSubmodule R A M = span_R {a • m | (op a) • (a • m) = 0}`, together with its containment `PaperLib.Algebra.annihilatorActSubmodule R A A ≤ PaperLib.Algebra.squareZeroSpan R A`.
2. **Sufficient and necessary derivation criteria for 2-zpd**: a zero product determined `R`-algebra `A` is 2-zpd whenever every `R`-linear bimodule derivation `A → A*` into the dual bimodule is inner (`PaperLib.Algebra` theorem `IsZeroProductDetermined.isTwoSidedZeroProductDetermined_of_forall_dual_isInner`); conversely, over a field `F`, every `F`-linear bimodule derivation `D : A → M` on a 2-zpd algebra takes values in `PaperLib.Algebra.annihilatorActSubmodule F A M`, forcing self-derivations, elements of `TauCeti.derivationLieAlgebra F A`, and algebra-homomorphism bimodule derivations to land in `PaperLib.Algebra.squareZeroSpan`, and decomposing inner derivations into finite sums of left-right multiplication operators `L_{x_i} ∘ R_{y_i}` with `x_i y_i = y_i x_i = 0`.
3. **Associative separable algebras and the truncated polynomial obstruction**: every associative separable zpd `R`-algebra is 2-zpd (`PaperLib.Algebra.IsAssociativeSeparable.isTwoSidedZeroProductDetermined`), whereas `A₀ ⊗[F] (F[X] ⧸ (X^n))` fails to be 2-zpd whenever `n ≥ 2` and `PaperLib.Algebra.squareZeroSpan F A₀ ≠ ⊤`, in every characteristic.

**Main definitions**

- `PaperLib.BimoduleDerivation.IsInner`: innerness predicate for associative bimodule derivations `TauCeti.BimoduleDerivation k A M`.
- `PaperLib.Algebra.annihilatorActSubmodule`: annihilator action submodule `Θ(M)` spanned by elements `a • m` with `MulOpposite.op a • (a • m) = 0`.

**Main results**

- `PaperLib.BimoduleDerivation.isInner_def`, `PaperLib.BimoduleDerivation.isInner_zero`: characterization and zero witness for `PaperLib.BimoduleDerivation.IsInner`.
- `PaperLib.Algebra.annihilatorActSubmodule_def`, `PaperLib.Algebra.smul_mem_annihilatorActSubmodule`, `PaperLib.Algebra.annihilatorActSubmodule_self_le_squareZeroSpan`: basic API for `Θ(M)` and self-action inclusion `Θ(A) ⊆ PaperLib.Algebra.squareZeroSpan R A`.
- In `PaperLib.Algebra`, `IsZeroProductDetermined.isTwoSidedZeroProductDetermined_of_forall_dual_isInner`: innerness of all dual-bimodule derivations implies 2-zpd for zpd algebras.
- In `PaperLib.Algebra`, `IsTwoSidedZeroProductDetermined.bimoduleDerivation_apply_mem_annihilatorActSubmodule`, `IsTwoSidedZeroProductDetermined.bimoduleDerivation_self_apply_mem_squareZeroSpan`, `IsTwoSidedZeroProductDetermined.derivationLieAlgebra_apply_mem_squareZeroSpan`, and `IsTwoSidedZeroProductDetermined.bimoduleDerivation_algHom_apply_mem_squareZeroSpan`: range containment in `Θ(M)` and `N_A` (or `N_B`) for derivations on 2-zpd algebras over a field.
- In `PaperLib.Algebra`, `IsTwoSidedZeroProductDetermined.exists_innerDerivation_eq_sum_mulLeft_comp_mulRight` and `IsTwoSidedZeroProductDetermined.exists_sub_eq_sum_mulLeft_comp_mulRight`: finite two-sided zero-product decomposition of inner derivations `u ↦ [u, w]` and `u ↦ u * w - w * u`.
- `PaperLib.Algebra.IsAssociativeSeparable.isTwoSidedZeroProductDetermined`: separable zpd algebras are 2-zpd over any commutative ring.
- `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_tensor_quotient_X_pow`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_tensor_of_algEquiv_quotient_X_pow`: characteristic-free non-2-zpd obstruction on `A₀ ⊗[F] (F[X] ⧸ (X^n))` for `n ≥ 2` when `N_{A₀} ≠ A₀`.

**Literature-linked results**

- *theorem, close match* — Proves dual-derivation innerness upgrades zpd to 2-zpd, every derivation of a 2-zpd algebra maps into the square-zero span, separable algebras are 2-zpd, and tensoring with truncated polynomials destroys 2-zpd. (7 declarations; Brešar 2021; Hochschild 1945; Janusz 1966; Rosenberg & Zelinsky 1961)

**Sources**: [Brešar 2021](https://doi.org/10.1007/978-3-030-80242-4), *Zero Product Determined Algebras*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*; [Brešar 2007](https://doi.org/10.1017/s0308210504001088), *Characterizing homomorphisms, derivations and multipliers in rings with idempotents*; [Janusz 1966](https://doi.org/10.1090/s0002-9947-1966-0210699-5), *Separable algebras over commutative rings*; [Rosenberg & Zelinsky 1961](https://doi.org/10.2140/pjm.1961.11.1109), *Automorphisms of separable algebras*


### Zero Product Properties of Upper Triangular and Full Matrix Algebras

`PaperLib.Algebra.Algebra.ZeroProductDetermined.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/ZeroProductDetermined/Matrix.lean) · 13 public theorems · 2 definitions · 789 lines

This module establishes the zero product determined (zpd), zero Lie product determined (zLpd), and two-sided zero product determined (2-zpd) properties of upper triangular matrix algebras and full matrix algebras, together with the separating truncated-polynomial matrix witnesses:

1. **Upper triangular matrix algebras**: for any commutative ring `R` and finite linearly ordered index type `ι` with decidable equality, Mathlib's upper triangular matrix algebra `Matrix.blockTriangularSubalgebra R R (id : ι → ι)` is idempotent-generated over `R`, hence zpd over `R`; every `R`-linear bimodule derivation from it into its dual bimodule is inner; and consequently it is 2-zpd over `R`.
2. **Full matrix algebras**: for any finite index type `ι` with decidable equality satisfying `2 ≤ Fintype.card ι`:
- over any `R`-algebra `B` (neither commutativity nor finiteness of `B` assumed), `Matrix ι ι B` is idempotent-generated and zpd over `R`;
- over any commutative `R`-algebra `C`, `Matrix ι ι C` is zLpd over `R`.
3. **Square-zero spans versus trace and separating witnesses**: over any reduced commutative ring `R`, every matrix in `PaperLib.Algebra.squareZeroSpan R (Matrix ι ι R)` has trace zero, so over a reduced nontrivial commutative ring with nonempty index type `ι`, diagonal units `Matrix.single i₀ i₀ 1` do not lie in `PaperLib.Algebra.squareZeroSpan R (Matrix ι ι R)` and `PaperLib.Algebra.squareZeroSpan R (Matrix ι ι R) ≠ ⊤`. Combining this with the truncated polynomial obstruction shows that for any field `F` and integers `m, n ≥ 2`, the matrix algebra `Matrix (Fin m) (Fin m) (F[X] ⧸ Ideal.span {(Polynomial.X : F[X]) ^ n})` is both zpd and zLpd over `F`, yet fails to be 2-zpd over `F`.

**Main results**

- `PaperLib.Algebra.isIdempotentGenerated_blockTriangularSubalgebra`, `PaperLib.Algebra.isZeroProductDetermined_blockTriangularSubalgebra`, `PaperLib.Algebra.isInner_bimoduleDerivation_dual_blockTriangularSubalgebra`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_blockTriangularSubalgebra`: idempotent generation, zpd, innerness of dual-bimodule derivations, and 2-zpd for upper triangular matrix algebras.
- `PaperLib.Matrix.isIdempotentGenerated`, `PaperLib.Matrix.isZeroProductDetermined`: idempotent generation and zpd for full matrix algebras `Matrix ι ι B` with `2 ≤ Fintype.card ι`.
- `PaperLib.Matrix.isZeroLieProductDetermined`: zLpd for matrix algebras `Matrix ι ι C` over a commutative `R`-algebra `C` with `2 ≤ Fintype.card ι`.
- `PaperLib.Matrix.trace_eq_zero_of_mem_squareZeroSpan`, `PaperLib.Matrix.single_diag_one_notMem_squareZeroSpan`, `PaperLib.Matrix.squareZeroSpan_ne_top`: vanishing of trace on `PaperLib.Algebra.squareZeroSpan` and non-containment of diagonal matrix units.
- `PaperLib.Algebra.isZeroProductDetermined_matrix_quotient_X_pow`, `PaperLib.Algebra.isZeroLieProductDetermined_matrix_quotient_X_pow`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_matrix_quotient_X_pow`: separating witnesses `Matrix (Fin m) (Fin m) (F[X] ⧸ Ideal.span {(Polynomial.X : F[X]) ^ n})` for `2 ≤ m` and `2 ≤ n`.

**Literature-linked results**

- *theorem, close match* — Proves idempotent generation and zpd/2-zpd/zLpd for upper-triangular and full matrix algebras, trace vanishing on the square-zero span, and separation of zpd/zLpd from 2-zpd on M_n(R[X]/(X^k)). (11 declarations; Brešar, Grašič & Ortega 2009; Brešar 2021; Brešar 2007)

**Sources**: [Brešar 2021](https://doi.org/10.1007/978-3-030-80242-4), *Zero Product Determined Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Brešar, Grašič & Ortega 2009](https://doi.org/10.1016/j.laa.2007.11.018), *Zero product determined matrix algebras*; [Brešar 2007](https://doi.org/10.1017/s0308210504001088), *Characterizing homomorphisms, derivations and multipliers in rings with idempotents*


### Zero Product Properties of Finite-Dimensional Simple and Semisimple Algebras

`PaperLib.Algebra.Algebra.ZeroProductDetermined.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/ZeroProductDetermined/Simple.lean) · 32 public theorems · 3 definitions · 939 lines

This module characterizes two-sided zero product determination (2-zpd) for finite-dimensional simple and semisimple associative unital algebras over a field `F`:

1. **Centers, associative separability of CSAs, and square-zero span bounds**: for any simple `F`-algebra `A`, `Subalgebra.center F A` is a field (`PaperLib.IsSimpleRing.isField_centerSubalgebra`); every finite-dimensional central simple `K`-algebra is associative separable over `K` (`PaperLib.IsSimpleRing.isAssociativeSeparable_of_isCentral`); every square-zero element has reduced trace zero (`PaperLib.Algebra.reducedTrace_eq_zero_of_pow_two_eq_zero`), so `PaperLib.Algebra.squareZeroSpan K A` is contained in `TauCeti.commutatorSubmodule K A` and is proper (`PaperLib.Algebra.squareZeroSpan K A ≠ ⊤`), extending to all finite-dimensional simple `F`-algebras (`PaperLib.Algebra.squareZeroSpan_ne_top_of_isSimpleRing`).
2. **Derivation lifting and Hochschild's derivation extension theorem**: derivations extend across separable field extensions (`PaperLib.Derivation.exists_extend_of_isSeparable`) and hence from the base field `K` of a finite-dimensional central simple `K`-algebra `A` to `TauCeti.derivationLieAlgebra F A` (`PaperLib.IsSimpleRing.exists_derivationLieAlgebra_extend_of_isCentral`). Consequently, if a finite-dimensional simple `F`-algebra `A` is not associative separable over `F`, its center `Z / F` is inseparable, admits an `F`-derivation taking the value `1` (`PaperLib.IsSimpleRing.exists_derivation_eq_one_of_not_isSeparable`), and lifts to an `F`-derivation of `A` whose image escapes `PaperLib.Algebra.squareZeroSpan F A` (`PaperLib.IsSimpleRing.` `exists_derivationLieAlgebra_notMem_squareZeroSpan_of_not_isAssociativeSeparable`).
3. **Classification of 2-zpd simple/semisimple algebras and concrete witnesses**: a finite-dimensional simple `F`-algebra `A` that is not a division algebra is zpd (`PaperLib.IsSimpleRing.isZeroProductDetermined_of_not_forall_isUnit`), has `PaperLib.Algebra.squareZeroSpan F A = TauCeti.commutatorSubmodule F A` (`PaperLib.IsSimpleRing.squareZeroSpan_eq_commutatorSubmodule_of_not_forall_isUnit`), and is 2-zpd if and only if it is associative separable over `F` (`PaperLib.IsSimpleRing.isTwoSidedZeroProductDetermined_iff_isAssociativeSeparable`), equivalently if and only if every `F`-derivation maps into `[A, A]_F` (`PaperLib.IsSimpleRing.` `isTwoSidedZeroProductDetermined_iff_forall_derivation_mem_commutatorSubmodule`). This extends to finite-dimensional semisimple algebras with no division-algebra factors, both in Wedderburn presentation form and intrinsically via maximal two-sided ideals (`PaperLib.IsSemisimpleRing.isTwoSidedZeroProductDetermined_iff_isAssociativeSeparable`). Concrete witnesses illustrate every case: `M₂(ℚ)` and `M₂(𝔽₂(T))` (2-zpd), `M₂(InseparableQuadraticField)` over `𝔽₂(T)` (simple, non-division, non-separable, not 2-zpd), and `ℂ` and `ℍ[ℝ]` over `ℝ` (simple, associative separable, division algebras, not zpd or 2-zpd).

**Main results**

- `PaperLib.IsSimpleRing.isField_centerSubalgebra`, `PaperLib.IsSimpleRing.isAssociativeSeparable_of_isCentral`: field structure on `Subalgebra.center F A` and associative separability of finite-dimensional central simple algebras.
- `PaperLib.Algebra.reducedTrace_eq_zero_of_pow_two_eq_zero`, `PaperLib.Algebra.squareZeroSpan_le_commutatorSubmodule_of_isCentral`, `PaperLib.Algebra.squareZeroSpan_ne_top_of_isCentral`, `PaperLib.Algebra.squareZeroSpan_ne_top_of_isSimpleRing`: reduced-trace bound and properness of `PaperLib.Algebra.squareZeroSpan` for simple algebras.
- `PaperLib.Derivation.exists_extend_of_isSeparable`, `PaperLib.IsSimpleRing.exists_derivationLieAlgebra_extend_of_isCentral`, `PaperLib.IsSimpleRing.exists_derivation_eq_one_of_not_isSeparable`, `PaperLib.IsSimpleRing.` `exists_derivationLieAlgebra_notMem_squareZeroSpan_of_not_isAssociativeSeparable`: separable field derivation lifting, Hochschild's derivation extension theorem, and the inseparable derivation obstruction.
- `PaperLib.IsSimpleRing.isZeroProductDetermined_of_not_forall_isUnit`, `PaperLib.IsSimpleRing.isTwoSidedZeroProductDetermined_iff_isAssociativeSeparable`, `PaperLib.IsSimpleRing.squareZeroSpan_eq_commutatorSubmodule_of_not_forall_isUnit`, `PaperLib.IsSimpleRing.` `isTwoSidedZeroProductDetermined_iff_forall_derivation_mem_commutatorSubmodule`: 2-zpd classification for finite-dimensional non-division simple algebras.
- `PaperLib.Algebra.isAssociativeSeparable_pi_iff`, `PaperLib.FiniteWedderburnAlgebraPresentation.` `isTwoSidedZeroProductDetermined_iff_isAssociativeSeparable`, `PaperLib.IsSemisimpleRing.isTwoSidedZeroProductDetermined_iff_isAssociativeSeparable_of_pi`, `PaperLib.IsSemisimpleRing.isTwoSidedZeroProductDetermined_iff_isAssociativeSeparable`: 2-zpd classification for finite-dimensional semisimple algebras without division-algebra factors.
- `PaperLib.Algebra.not_isZeroProductDetermined_of_noZeroDivisors`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_of_noZeroDivisors`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_matrix_fin_two_rat`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_matrix_fin_two_ratFunc_zmod_two`, `PaperLib.Algebra.not_forall_isUnit_matrix_fin_two_inseparableQuadraticField`, `PaperLib.Algebra.not_isAssociativeSeparable_matrix_fin_two_inseparableQuadraticField`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_matrix_fin_two_inseparableQuadraticField`, `PaperLib.Algebra.isSimpleRing_not_isAssociativeSeparable_matrix_fin_two_inseparable`, `PaperLib.Algebra.isAssociativeSeparable_real_complex`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_real_complex`, `PaperLib.Algebra.` `isSimpleRing_finiteDimensional_not_isTwoSidedZeroProductDetermined_real_complex`, `PaperLib.Algebra.isAssociativeSeparable_real_quaternion`, `PaperLib.Algebra.not_isTwoSidedZeroProductDetermined_real_quaternion`, `PaperLib.Algebra.` `isSimpleRing_finiteDimensional_not_isTwoSidedZeroProductDetermined_real_quaternion`: non-division/division sharpness and concrete positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves a finite-dimensional simple or Wedderburn-semisimple algebra is 2-zpd iff it is associative separable (and not a nontrivial domain), with inseparable field-extension and real quaternion witnesses. (10 declarations; Brešar 2021; Janusz 1966; Rosenberg & Zelinsky 1961; Brešar, Grašič & Ortega 2009)

**Sources**: [Brešar 2021](https://doi.org/10.1007/978-3-030-80242-4), *Zero Product Determined Algebras*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras over Commutative Rings*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Janusz 1966](https://doi.org/10.1090/s0002-9947-1966-0210699-5), *Separable algebras over commutative rings*; [Rosenberg & Zelinsky 1961](https://doi.org/10.2140/pjm.1961.11.1109), *Automorphisms of separable algebras*; [Brešar, Grašič & Ortega 2009](https://doi.org/10.1016/j.laa.2007.11.018), *Zero product determined matrix algebras*


### Universal Vector-Valued and Tensor Product Characterizations of 2-zpd and zLpd Algebras

`PaperLib.Algebra.Algebra.ZeroProductDetermined.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Algebra/ZeroProductDetermined/Tensor.lean) · 18 public theorems · 5 definitions · 551 lines

This module develops the tensor-product and universal vector-valued characterizations of two-sided zero product determined (2-zpd) and zero Lie product determined (zLpd) unital associative algebras over a commutative ring or field:

1. **Zero-product and Lie-commuting tensor submodules**: the submodules `PaperLib.Algebra.zeroProductTensorSubmodule` (`(A ⊗[R] A)_0`, spanned by pure tensors `x ⊗ₜ y` with `x * y = 0` and `y * x = 0`) and `PaperLib.Algebra.zeroLieTensorSubmodule` (`(A ⊗[R] A)_Lie`, spanned by pure tensors `x ⊗ₜ y` with `x * y - y * x = 0`), together with kernel criteria for `TensorProduct.lift` and `AlgEquiv` invariance.
2. **Universal vector-valued and tensor characterizations**: the vector-valued commutator factorization `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.exists_linearMap_commutator`, the commuting-pair tensor relation `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.tmul_sub_mul_tmul_one_mem` (and its specialization `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.one_tmul_sub_tmul_one_mem`), the converse from zLpd and this tensor relation `PaperLib.Algebra.isTwoSidedZeroProductDetermined_of_isZeroLieProductDetermined_and_tmul_mem`, the three-way `List.TFAE` equivalence `PaperLib.Algebra.tfae_isTwoSidedZeroProductDetermined` and its equivalence corollary `PaperLib.Algebra.isTwoSidedZeroProductDetermined_iff_isZeroLieProductDetermined_and_tmul_mem`, and the finite-sum tensor characterization of zLpd algebras `PaperLib.Algebra.IsZeroLieProductDetermined.sum_finset_tmul_mem_zeroLieTensorSubmodule` and `PaperLib.Algebra.isZeroLieProductDetermined_iff_sum_fin_tmul_mem_zeroLieTensorSubmodule`.

**Main definitions**

- `PaperLib.Algebra.zeroProductTensorSubmodule`: `R`-submodule of `A ⊗[R] A` spanned by two-sided zero-product pure tensors `x ⊗ₜ[R] y` (`x * y = 0` and `y * x = 0`).
- `PaperLib.Algebra.zeroLieTensorSubmodule`: `R`-submodule of `A ⊗[R] A` spanned by commuting pure tensors `x ⊗ₜ[R] y` (`x * y - y * x = 0`).

**Main results**

- `PaperLib.Algebra.zeroProductTensorSubmodule_def`, `PaperLib.Algebra.tmul_mem_zeroProductTensorSubmodule`, `PaperLib.Algebra.zeroProductTensorSubmodule_le_ker_lift`, `PaperLib.AlgEquiv.map_zeroProductTensorSubmodule`, `PaperLib.AlgEquiv.mem_zeroProductTensorSubmodule_iff`: basic API, kernel criterion, and isomorphism invariance for `PaperLib.Algebra.zeroProductTensorSubmodule`.
- `PaperLib.Algebra.zeroLieTensorSubmodule_def`, `PaperLib.Algebra.tmul_mem_zeroLieTensorSubmodule`, `PaperLib.Algebra.zeroLieTensorSubmodule_le_ker_lift`, `PaperLib.AlgEquiv.map_zeroLieTensorSubmodule`, `PaperLib.AlgEquiv.mem_zeroLieTensorSubmodule_iff`: basic API, kernel criterion, and isomorphism invariance for `PaperLib.Algebra.zeroLieTensorSubmodule`.
- `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.exists_linearMap_commutator`: universal vector-valued factorization through `TauCeti.commutatorSubmodule` for 2-zpd algebras over a field.
- `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.tmul_sub_mul_tmul_one_mem`, `PaperLib.Algebra.IsTwoSidedZeroProductDetermined.one_tmul_sub_tmul_one_mem`: tensor-submodule relation `z ⊗ₜ[F] w - (z * w) ⊗ₜ[F] 1 ∈ PaperLib.Algebra.zeroProductTensorSubmodule F A` for commuting pairs.
- `PaperLib.Algebra.isTwoSidedZeroProductDetermined_of_isZeroLieProductDetermined_and_tmul_mem`, `PaperLib.Algebra.tfae_isTwoSidedZeroProductDetermined`, `PaperLib.Algebra.isTwoSidedZeroProductDetermined_iff_isZeroLieProductDetermined_and_tmul_mem`: three-way characterization of 2-zpd algebras over a field.
- `PaperLib.Algebra.IsZeroLieProductDetermined.sum_finset_tmul_mem_zeroLieTensorSubmodule`, `PaperLib.Algebra.isZeroLieProductDetermined_iff_sum_fin_tmul_mem_zeroLieTensorSubmodule`: tensor characterization of zLpd algebras over a field.

**Literature-linked results**

- *theorem, close match* — Proves exact tensor-submodule membership criteria characterizing 2-zpd and zLpd unital algebras universally over arbitrary vector-valued bilinear maps. (8 declarations; Brešar 2021; Brešar, Grašič & Ortega 2009; Grašič 2010)

**Sources**: [Brešar 2021](https://doi.org/10.1007/978-3-030-80242-4), *Zero Product Determined Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Brešar, Grašič & Ortega 2009](https://doi.org/10.1016/j.laa.2007.11.018), *Zero product determined matrix algebras*; [Grašič 2010](https://doi.org/10.1080/03081080903191672), *Zero product determined classical Lie algebras*


