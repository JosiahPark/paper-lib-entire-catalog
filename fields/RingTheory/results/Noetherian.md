# Noetherian

Area `PaperLib.RingTheory.Noetherian` of DeepMind's PaperLib: 15 modules, 869 public theorems, 162 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinTate` | 30 | Zariski's Lemma, Noncommutative Artin--Tate Reduction, and Central Multiples |
| `DuallySlender` | 19 | Dually Slender Modules |
| `Equivariant` | 51 | Equivariant Noetherian Rings and Spaces, Monomial Divisibility, and Colex Orders |
| `FormalTriangular` | 114 | Formal Upper-Triangular Matrix Rings |
| `FormalTriangularIdeals` | 36 | Units, Cardinality, Jacobson Radical, and Maximal Ideals of Formal Triangular Matrix Rings |
| `Formanek` | 60 | Formanek's Faithful-Module Theorem and Eakin--Nagata--Eisenbud Central Descent |
| `GoldieUniformDimension/GoldieUniformRank` | 64 | Essential Submodules, Uniform Submodules, Complements, and Goldie Uniform Dimension |
| `HallGroupRing` | 32 | Philip Hall's Group-Ring Theorem and Noetherian Solvable Groups |
| `Hopfian` | 43 | Hopfian Rings and Vasconcelos's Surjective Endomorphism Theorem |
| `InfDivisible` | 73 | Infinitely Divisible Submodules, Inverse Systems, and Laurent Polynomial Evaluation |
| `MonoidFinite` | 74 | Monoid-Finite Vectors, Locally Finite Actions, and Endomorphism-Finite Trajectories |
| `NormalizingExtension` | 46 | Finite Unit-Normalizing Extensions, Formanek–Jategaonkar Descent, and Finite-Index Group Rings |
| `OiAlgebra` | 112 | $\mathrm{OI}$-Algebras, $\mathrm{OI}$-Modules, Free Modules, and Noetherianity |
| `OiNoetherian` | 48 | Nagel--Römer Noetherianity Theorem for Polynomial $\mathrm{OI}$-Modules |
| `SerreSubcategory` | 67 | Minimax, Weakly Laskerian, and Support-Dimension Serre Subcategories |

### Zariski's Lemma, Noncommutative Artin--Tate Reduction, and Central Multiples

`PaperLib.RingTheory.Noetherian.ArtinTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/ArtinTate.lean) · 30 public theorems · 2 definitions · 608 lines

This module develops finiteness, centrality, and polynomial-divisibility theorems for commutative and noncommutative algebras over fields and Noetherian commutative rings, building on the center algebra infrastructure of `TauCeti.Algebra.Subalgebra.Center`:

1. **Centers, matrix-algebraic algebras, and column companion matrices**:
- The field structure `PaperLib.Subalgebra.instFieldCenter` on `Subalgebra.center R D` for a division `R`-algebra `D`, extending `CommRing (Subalgebra.center R D)` without diamonds, together with coercion lemmas `PaperLib.Subalgebra.coe_inv_center` and `PaperLib.Subalgebra.coe_div_center`.
- Matrix-algebraic algebras `PaperLib.Algebra.IsMatrixAlgebraic R A`, requiring every matrix algebra `Matrix (Fin n) (Fin n) A` to be algebraic over `R`, with `PaperLib.Algebra.isMatrixAlgebraic_iff`, `PaperLib.Algebra.IsMatrixAlgebraic.instMatrix`, `PaperLib.Algebra.IsMatrixAlgebraic.instSelf`, `PaperLib.AlgEquiv.isMatrixAlgebraic_iff`, `PaperLib.Algebra.IsMatrixAlgebraic.of_finite`, and the positive and negative nontrivial witnesses `PaperLib.Algebra.isMatrixAlgebraic_rat` and `PaperLib.Polynomial.not_isMatrixAlgebraic_rat`.
- Column companion matrices `PaperLib.Matrix.colCompanion n b` and entry evaluation lemmas `PaperLib.Matrix.colCompanion_def`, `PaperLib.Matrix.colCompanion_apply`, `PaperLib.Matrix.colCompanion_apply_of_add_one_eq`, and `PaperLib.Matrix.colCompanion_apply_of_add_one_ne`.
2. **Finite-type invariance, Zariski's Lemma, and rational function fields**:
- Isomorphism invariance `PaperLib.AlgEquiv.finiteType_iff` and the separation witness `PaperLib.Algebra.exists_nontrivial_finiteType_and_not_moduleFinite` (`ℚ[X]`).
- Zariski's Lemma (`PaperLib.Field.finiteType_iff_moduleFinite`, `PaperLib.Field.finiteType_iff_finiteType_and_isAlgebraic`, `PaperLib.Field.finiteType_tfae`) and the non-finiteness of `RatFunc k` (`PaperLib.RatFunc.not_moduleFinite`, `PaperLib.RatFunc.not_finiteType`).
3. **Noncommutative Artin--Tate lemma and division-algebra center reductions**:
- Noncommutative Artin--Tate descent `PaperLib.Algebra.fg_of_fg_of_fg_noncomm` and center finite-type descent `PaperLib.Algebra.FiniteType.center_of_moduleFinite`.
- Base-versus-center finiteness reductions for division algebras over a field (`PaperLib.DivisionRing.moduleFinite_center_of_finiteType`, `PaperLib.DivisionRing.moduleFinite_of_finiteType_of_moduleFinite_center`, `PaperLib.DivisionRing.moduleFinite_of_finiteType_of_center_imp`).
4. **Companion-matrix column power congruences and Goodearl--Warfield's central multiple theorem**:
- Column power congruences modulo `f * R[X]` (`PaperLib.Polynomial.exists_sum_C_pow_mul_X_pow_eq`, `PaperLib.Polynomial.exists_sum_C_colCompanion_mul_X_pow_eq`, `PaperLib.Polynomial.exists_sum_C_colCompanion_pow_mul_X_pow_eq`).
- Units in algebraic domains over a field (`PaperLib.Algebra.IsAlgebraic.isUnit_of_ne_zero`), centrality of base polynomials (`PaperLib.Polynomial.C_algebraMap_comm`, `PaperLib.Polynomial.map_algebraMap_comm`), and Goodearl--Warfield's central multiple theorem (`PaperLib.Polynomial.exists_central_mul_eq_of_isMatrixAlgebraic`, `PaperLib.Polynomial.exists_central_mul_eq_of_finite`).

**Main declarations**

- `PaperLib.Subalgebra.instFieldCenter`, `PaperLib.Subalgebra.coe_inv_center`, `PaperLib.Subalgebra.coe_div_center`
- `PaperLib.Algebra.IsMatrixAlgebraic`, `PaperLib.Algebra.isMatrixAlgebraic_iff`, `PaperLib.Algebra.IsMatrixAlgebraic.instMatrix`, `PaperLib.Algebra.IsMatrixAlgebraic.instSelf`, `PaperLib.AlgEquiv.isMatrixAlgebraic_iff`, `PaperLib.Algebra.IsMatrixAlgebraic.of_finite`, `PaperLib.Algebra.isMatrixAlgebraic_rat`, `PaperLib.Polynomial.not_isMatrixAlgebraic_rat`
- `PaperLib.Matrix.colCompanion`, `PaperLib.Matrix.colCompanion_def`, `PaperLib.Matrix.colCompanion_apply`, `PaperLib.Matrix.colCompanion_apply_of_add_one_eq`, `PaperLib.Matrix.colCompanion_apply_of_add_one_ne`
- `PaperLib.AlgEquiv.finiteType_iff`, `PaperLib.Algebra.exists_nontrivial_finiteType_and_not_moduleFinite`, `PaperLib.Field.finiteType_iff_moduleFinite`, `PaperLib.Field.finiteType_iff_finiteType_and_isAlgebraic`, `PaperLib.Field.finiteType_tfae`, `PaperLib.RatFunc.not_moduleFinite`, `PaperLib.RatFunc.not_finiteType`
- `PaperLib.Algebra.fg_of_fg_of_fg_noncomm`, `PaperLib.Algebra.FiniteType.center_of_moduleFinite`, `PaperLib.DivisionRing.moduleFinite_center_of_finiteType`, `PaperLib.DivisionRing.moduleFinite_of_finiteType_of_moduleFinite_center`, `PaperLib.DivisionRing.moduleFinite_of_finiteType_of_center_imp`
- `PaperLib.Polynomial.exists_sum_C_pow_mul_X_pow_eq`, `PaperLib.Polynomial.exists_sum_C_colCompanion_mul_X_pow_eq`, `PaperLib.Polynomial.exists_sum_C_colCompanion_pow_mul_X_pow_eq`, `PaperLib.Algebra.IsAlgebraic.isUnit_of_ne_zero`, `PaperLib.Polynomial.C_algebraMap_comm`, `PaperLib.Polynomial.map_algebraMap_comm`, `PaperLib.Polynomial.exists_central_mul_eq_of_isMatrixAlgebraic`, `PaperLib.Polynomial.exists_central_mul_eq_of_finite`

**Literature-linked results**

- *theorem, exact match* — Proves Zariski lemma for field extensions, the noncommutative Artin–Tate lemma, finiteness of centers of finite-type division algebras, and central polynomial-multiple existence. (7 declarations; Artin & Tate 1951)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Artin & Tate 1951](https://doi.org/10.2969/jmsj/00310074), *A Note on Finite Ring Extensions*


### Dually Slender Modules

`PaperLib.RingTheory.Noetherian.DuallySlender` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/DuallySlender.lean) · 19 public theorems · 1 definitions · 604 lines

This module introduces dually slender (also called small) modules over semirings and rings, together with their chain, direct-sum, and finiteness characterizations:

1. **Definition and universe lifting** (`PaperLib.Module.IsDuallySlender`, `PaperLib.Module.isDuallySlender_def`, `PaperLib.Module.isDuallySlender_iff`, `PaperLib.Module.IsDuallySlender.exists_finset_of_directSum`): a module `M : Type v` over a semiring `R : Type u` is dually slender if every `R`-linear map `M →ₗ[R] ⨁ i, E i` vanishes outside some finite subset of the index type. Shrinking the active indices and coordinate ranges lifts this property to direct sums in arbitrary universes.
2. **Chain and direct-sum characterizations** (`PaperLib.Module.IsDuallySlender.not_monotone_iSup_eq_top`, `PaperLib.Module.IsDuallySlender.not_strictMono_iSup_eq_top`, `PaperLib.Module.IsDuallySlender.of_not_strictMono_iSup_eq_top`, `PaperLib.Module.isDuallySlender_iff_not_strictMono_iSup_eq_top`, `PaperLib.Module.IsDuallySlender.range_le_biSup_summand`, `PaperLib.Module.IsDuallySlender.le_biSup_of_iSupIndep`): over a ring `R`, a module `M` is dually slender if and only if it admits no strictly increasing `ℕ`-indexed chain of submodules whose supremum is `⊤` (and equivalently no monotone chain of proper submodules with supremum `⊤`); equivalently, images in direct sums and independent submodule families lie inside finite partial sums.
3. **Finite-generation sufficiency, closure, and countable rigidity** (`PaperLib.Module.exists_finset_eq_zero_of_fg`, `PaperLib.Module.Finite.isDuallySlender`, `PaperLib.Module.IsDuallySlender.fg_of_countable_span`, `PaperLib.Module.IsDuallySlender.finite_of_countable_span`, `PaperLib.Module.IsDuallySlender.of_surjective_of_ring`, `PaperLib.Module.IsDuallySlender.of_surjective`, `PaperLib.Module.IsDuallySlender.congr_of_ring`, `PaperLib.Module.IsDuallySlender.congr`, `PaperLib.Module.IsDuallySlender.prod`, `PaperLib.Module.IsDuallySlender.pi`): every finitely generated module is dually slender, every countably spanned dually slender module over a ring is finitely generated, and dually slender modules are closed under surjective images, equivalences, binary products, and finite products.
4. **Concrete witnesses** (`PaperLib.Module.isDuallySlender_int`, `PaperLib.Module.not_isDuallySlender_int_rat`, `PaperLib.Module.not_isDuallySlender_directSum_nat`): `ℤ` is dually slender over `ℤ`, whereas `ℚ` over `ℤ` and `⨁ _ : ℕ, R` over any nontrivial semiring `R` fail to be dually slender.

**Main declarations**

- `PaperLib.Module.IsDuallySlender`, `PaperLib.Module.isDuallySlender_def`, `PaperLib.Module.isDuallySlender_iff`, `PaperLib.Module.IsDuallySlender.exists_finset_of_directSum`
- `PaperLib.Module.IsDuallySlender.not_monotone_iSup_eq_top`, `PaperLib.Module.IsDuallySlender.not_strictMono_iSup_eq_top`, `PaperLib.Module.IsDuallySlender.of_not_strictMono_iSup_eq_top`, `PaperLib.Module.isDuallySlender_iff_not_strictMono_iSup_eq_top`, `PaperLib.Module.IsDuallySlender.range_le_biSup_summand`, `PaperLib.Module.IsDuallySlender.le_biSup_of_iSupIndep`
- `PaperLib.Module.exists_finset_eq_zero_of_fg`, `PaperLib.Module.Finite.isDuallySlender`, `PaperLib.Module.IsDuallySlender.fg_of_countable_span`, `PaperLib.Module.IsDuallySlender.finite_of_countable_span`, `PaperLib.Module.IsDuallySlender.of_surjective_of_ring`, `PaperLib.Module.IsDuallySlender.of_surjective`, `PaperLib.Module.IsDuallySlender.congr_of_ring`, `PaperLib.Module.IsDuallySlender.congr`, `PaperLib.Module.IsDuallySlender.prod`, `PaperLib.Module.IsDuallySlender.pi`
- `PaperLib.Module.isDuallySlender_int`, `PaperLib.Module.not_isDuallySlender_int_rat`, `PaperLib.Module.not_isDuallySlender_directSum_nat`

**Literature-linked results**

- *theorem, exact match* — Proves equivalence with having no strictly increasing countable chain of submodules covering the module, finite generation of countably generated dually slender modules, and stability under quotients. (7 declarations; Eklof, Goodearl & Trlifaj 1997)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Eklof, Goodearl & Trlifaj 1997](https://doi.org/10.1515/form.1997.9.61), *Dually slender modules and steady rings*


### Equivariant Noetherian Rings and Spaces, Monomial Divisibility, and Colex Orders

`PaperLib.RingTheory.Noetherian.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/Equivariant.lean) · 51 public theorems · 7 definitions · 955 lines

This module develops foundational algebraic and topological equivariant Noetherianity alongside Aschenbrenner--Hillar's monomial divisibility quasi-order and the colexicographic monomial order on well-ordered variable sets:

1. **Group-stable ideals and equivariant Noetherian rings**: `PaperLib.Ideal.IsStable`, `PaperLib.Ideal.stableClosure`, lattice/homomorphism closure properties, `PaperLib.Ring.IsEquivariantlyNoetherian`, characterizations via absence of strictly ascending chains (`PaperLib.Ring.isEquivariantlyNoetherian_iff_not_exists_strictMono`), well-foundedness (`PaperLib.Ring.isEquivariantlyNoetherian_iff_wellFoundedGT`), and finite $G$-generation (`PaperLib.Ring.isEquivariantlyNoetherian_iff_forall_exists_finset`), permanence under Noetherian rings, equivariant surjections, and equivariant ring isomorphisms.
2. **Equivariantly Noetherian topological spaces**: `PaperLib.TopologicalSpace.IsEquivariantlyNoetherian`, open-set ACC characterization (`PaperLib.TopologicalSpace.isEquivariantlyNoetherian_iff_isOpen_monotone`), equivariant homeomorphism invariance, and descent from `NoetherianSpace`.
3. **Equivariant monomial divisibility and unit-twisted actions**: `PaperLib.MonomialOrder.equivariantDvd` as a preorder (`IsPreorder`) on `X →₀ ℕ`, unit-twisted monomial action and ideal-membership equivalence (`PaperLib.MonomialOrder.smul_monomial_one_exists_unit`, `PaperLib.MonomialOrder.monomial_one_mem_stableClosure_iff`), and the Aschenbrenner--Hillar non-Noetherianity criterion (`PaperLib.MonomialOrder.strictMono_stableClosure_of_not_equivariantDvd`, `PaperLib.MonomialOrder.not_isEquivariantlyNoetherian_of_not_wellQuasiOrdered`).
4. **Colexicographic monomial order and left-to-right lex failure**: `PaperLib.MonomialOrder.colex` on any well-ordered type `(X, LinearOrder, WellFoundedLT)` via order-dual transport, its largest-differing-coordinate characterization (`PaperLib.MonomialOrder.colex_lt_iff`), and non-well-foundedness of left-to-right lex on `ℕ →₀ ℕ` (`PaperLib.MonomialOrder.not_wellFoundedLT_lex_finsupp_nat`).
5. **Concrete nontrivial witnesses**: Noetherian descent (`PaperLib.Ring.isEquivariantlyNoetherian_of_isNoetherianRing`, `PaperLib.TopologicalSpace.isEquivariantlyNoetherian_of_noetherianSpace`) and failure of equivariant Noetherianity for `MvPolynomial ℕ ℚ` under the trivial group `Multiplicative (ULift Unit)`.

**Main declarations**

- `PaperLib.Ideal.IsStable`, `PaperLib.Ideal.isStable_def`, `PaperLib.Ideal.isStable_bot`, `PaperLib.Ideal.isStable_top`, `PaperLib.Ideal.IsStable.sup`, `PaperLib.Ideal.IsStable.inf`, `PaperLib.Ideal.IsStable.iSup`, `PaperLib.Ideal.IsStable.iInf`, `PaperLib.Ideal.IsStable.comap`, `PaperLib.Ideal.IsStable.map`, `PaperLib.Ideal.stableClosure`, `PaperLib.Ideal.stableClosure_def`, `PaperLib.Ideal.isStable_stableClosure`, `PaperLib.Ideal.subset_stableClosure`, `PaperLib.Ideal.stableClosure_le_iff`
- `PaperLib.Ring.IsEquivariantlyNoetherian`, `PaperLib.Ring.isEquivariantlyNoetherian_def`, `PaperLib.Ring.isEquivariantlyNoetherian_iff_not_exists_strictMono`, `PaperLib.Ring.isEquivariantlyNoetherian_iff_wellFoundedGT`, `PaperLib.Ring.isEquivariantlyNoetherian_iff_forall_exists_finset`, `PaperLib.Ring.isEquivariantlyNoetherian_of_surjective`, `PaperLib.Ring.isEquivariantlyNoetherian_iff_of_equivariant`, `PaperLib.Ring.isEquivariantlyNoetherian_of_isNoetherianRing`
- `PaperLib.TopologicalSpace.IsEquivariantlyNoetherian`, `PaperLib.TopologicalSpace.isEquivariantlyNoetherian_def`, `PaperLib.TopologicalSpace.isEquivariantlyNoetherian_iff_isOpen_monotone`, `PaperLib.TopologicalSpace.isEquivariantlyNoetherian_iff_of_equivariant`, `PaperLib.TopologicalSpace.isEquivariantlyNoetherian_of_noetherianSpace`
- `PaperLib.MonomialOrder.equivariantDvd`, `PaperLib.MonomialOrder.equivariantDvd_def`, `PaperLib.MonomialOrder.equivariantDvd_iff`, `PaperLib.MonomialOrder.instIsPreorderEquivariantDvd`, `PaperLib.MonomialOrder.smul_monomial_one_exists_unit`, `PaperLib.MonomialOrder.smul_monomial_exists_unit`, `PaperLib.MonomialOrder.monomial_one_mem_stableClosure_iff`, `PaperLib.MonomialOrder.strictMono_stableClosure_of_not_equivariantDvd`, `PaperLib.MonomialOrder.not_isEquivariantlyNoetherian_of_not_equivariantDvd`, `PaperLib.MonomialOrder.not_isEquivariantlyNoetherian_of_not_wellQuasiOrdered`
- `PaperLib.MonomialOrder.colex`, `PaperLib.MonomialOrder.colex_lt_iff`, `PaperLib.MonomialOrder.colex_le_iff`, `PaperLib.MonomialOrder.colex_single_lt_iff`, `PaperLib.MonomialOrder.not_wellFoundedLT_lex_finsupp_nat`
- `PaperLib.Ring.trivialMulSemiringAction`, `PaperLib.Ring.not_isEquivariantlyNoetherian_multiplicative_ulift_unit`, `PaperLib.Ring.exists_mulSemiringAction_not_isEquivariantlyNoetherian_multiplicative_ulift_unit`

**Literature-linked results**

- *theorem, close match* — Proves that failure of well-quasi-ordering for equivariant monomial divisibility obstructs equivariant Noetherianity and establishes colexicographic order properties. (4 declarations; Aschenbrenner & Hillar 2007)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Aschenbrenner & Hillar 2007](https://doi.org/10.1090/s0002-9947-07-04116-5), *Finite generation of symmetric ideals*; [Nagel & Römer 2017](https://doi.org/10.1016/j.jalgebra.2017.05.011), *Equivariant Hilbert series in non-noetherian polynomial rings*


### Formal Upper-Triangular Matrix Rings

`PaperLib.RingTheory.Noetherian.FormalTriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/FormalTriangular.lean) · 114 public theorems · 12 definitions · 999 lines

Given semirings or rings `A` and `B` and an `(A, B)`-bimodule `M`, this module constructs the formal `2 × 2` upper-triangular matrix semiring and ring $T(A, B, M) = \begin{pmatrix} A & M \\ 0 & B \end{pmatrix}$ on the canonical carrier `FormalTriangular A B M`, and develops its coordinate calculus, orthogonal corner idempotents, nontriviality criteria, diagonal semiring projections and splitting, square-zero two-sided off-diagonal ideal, diagonal quotient ring isomorphism, opposite-ring transpose isomorphism, and concrete noncommutativity and nilpotency witnesses over `ℤ`. Left-ideal Peirce decompositions, Hesselink--Goodearl--Warfield Noetherian criteria, and Small's asymmetric examples are planned for a future companion module.

**Main declarations**

- `FormalTriangular`: formal `2 × 2` upper-triangular matrix carrier `(fst, offDiag, snd)` with componentwise `AddCommMonoid` / `AddCommGroup` instances and matrix `Semiring` / `Ring` multiplication `(a₁, m₁, b₁) * (a₂, m₂, b₂) = (a₁ * a₂, a₁ • m₂ + op b₂ • m₁, b₁ * b₂)`.
- `FormalTriangular.idemLeft`, `FormalTriangular.idemRight`: orthogonal corner idempotents `e₁ = ⟨1, 0, 0⟩` and `e₂ = ⟨0, 0, 1⟩` decomposing `1 = e₁ + e₂`.
- `FormalTriangular.subsingleton_iff`, `FormalTriangular.nontrivial_iff`, `FormalTriangular.instNontrivialLeft`, `FormalTriangular.instNontrivialRight`: subsingleton and nontriviality characterizations of `FormalTriangular A B M`.
- `FormalTriangular.fstHom`, `FormalTriangular.sndHom`, `FormalTriangular.diagHom`, `FormalTriangular.diagInl`: surjective diagonal `RingHom` projections onto `A`, `B`, `A × B` and the injective diagonal `RingHom` section `A × B →+* FormalTriangular A B M`.
- `FormalTriangular.offDiagIdeal`, `FormalTriangular.offDiagIdeal_eq_bot_iff`, `FormalTriangular.quotientOffDiagIdealRingEquiv`: the square-zero two-sided off-diagonal ideal `I_M = ker diagHom`, its triviality characterization, and the explicit quotient ring isomorphism `(FormalTriangular A B M ⧸ offDiagIdeal A B M) ≃+* A × B`.
- `FormalTriangular.OpBimodule`, `FormalTriangular.OpBimodule.linearEquiv`, `FormalTriangular.OpBimodule.isNoetherian_iff`, `FormalTriangular.opRingEquiv`: diamond-free transposed `(Bᵐᵒᵖ, Aᵐᵒᵖ)`-bimodule wrapper on `M`, its `Bᵐᵒᵖ`-linear equivalence with `M`, and the explicit opposite-ring transpose isomorphism `(FormalTriangular A B M)ᵐᵒᵖ ≃+* FormalTriangular Bᵐᵒᵖ Aᵐᵒᵖ (OpBimodule A M)`.
- `FormalTriangular.offDiagIdeal_int_ne_bot`, `FormalTriangular.exists_ne_zero_mul_self_eq_zero_int`, `FormalTriangular.exists_mul_ne_mul_int`: concrete witnesses of a nonzero square-zero off-diagonal ideal, nonzero square-zero elements, and noncommutativity in `FormalTriangular ℤ ℤ ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves orthogonal Peirce idempotent identities, square-zero nilpotency of the off-diagonal ideal, Noetherianity transfer across `OpBimodule`, and opposite-ring duality for formal triangular matrix rings. (8 declarations; Lam 2001; Goodearl & Warfield 2004; McConnell & Robson 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Units, Cardinality, Jacobson Radical, and Maximal Ideals of Formal Triangular Matrix Rings

`PaperLib.RingTheory.Noetherian.FormalTriangularIdeals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/FormalTriangularIdeals.lean) · 36 public theorems · 5 definitions · 569 lines

Building on the canonical carrier `FormalTriangular A B M` from `PaperLib.RingTheory.Noetherian.FormalTriangular`, this module develops the finite-cardinality calculus, explicit unit characterization, Jacobson radical decomposition, canonical diagonal kernel ideals, complete classification of maximal left and right ideals over division rings, and one-sided principality vs.\ non-principality asymmetry of formal $2 \times 2$ upper-triangular matrix rings $T(A, B, M) = \begin{pmatrix} A & M \\ 0 & B \end{pmatrix}$.

**Main declarations**

- `FormalTriangular.equivProd`, `FormalTriangular.instDecidableEq`, `FormalTriangular.instFinite`, `FormalTriangular.instFintype`, `FormalTriangular.card_eq`, `FormalTriangular.natCard_eq`: explicit coordinate equivalence `FormalTriangular A B M ≃ A × M × B`, decidable equality, finiteness instances, and cardinality formulas `|T(A, B, M)| = |A| * |M| * |B|`.
- `FormalTriangular.isUnit_iff`, `FormalTriangular.isUnit_mk_iff`: characterization of units in `FormalTriangular A B M` as elements with invertible diagonal entries, via the explicit inverse `⟨u⁻¹, -(u⁻¹ • (op v⁻¹ • m)), v⁻¹⟩`.
- `FormalTriangular.offDiagIdeal_le_jacobson`, `FormalTriangular.mem_jacobson_iff`, `FormalTriangular.jacobson_eq_offDiagIdeal`: inclusion of the square-zero off-diagonal ideal in `Ring.jacobson (FormalTriangular A B M)`, exact diagonal membership characterization `x ∈ J(T(A, B, M)) ↔ x.fst ∈ J(A) ∧ x.snd ∈ J(B)`, and the equality `Ring.jacobson (FormalTriangular K L M) = offDiagIdeal K L M` over division rings `K` and `L`.
- `FormalTriangular.kerFstIdeal`, `FormalTriangular.kerSndIdeal`, `FormalTriangular.kerFstRightIdeal`, `FormalTriangular.kerSndRightIdeal`, `FormalTriangular.kerFstIdeal_ne_kerSndIdeal`, `FormalTriangular.kerFstRightIdeal_ne_kerSndRightIdeal`: canonical diagonal kernel left and right ideals and their distinctness on nontrivial triangular semirings.
- `FormalTriangular.kerFstIdeal_eq_span_idemRight`, `FormalTriangular.isPrincipal_kerFstIdeal`, `FormalTriangular.kerSndRightIdeal_eq_span_idemLeft`, `FormalTriangular.isPrincipal_kerSndRightIdeal`, `FormalTriangular.not_isPrincipal_kerSndIdeal`, `FormalTriangular.not_isPrincipal_kerFstRightIdeal`: universal principality of the left ideal `kerFstIdeal` (generated by `idemRight`) and right ideal `kerSndRightIdeal` (generated by `op idemLeft`), contrasted with non-principality of `kerSndIdeal` and `kerFstRightIdeal` when `M` is nontrivial over zero-divisor-free nontrivial diagonal semirings.
- `FormalTriangular.isMaximal_kerFstIdeal`, `FormalTriangular.isMaximal_kerSndIdeal`, `FormalTriangular.isMaximal_kerFstRightIdeal`, `FormalTriangular.isMaximal_kerSndRightIdeal`, `FormalTriangular.isMaximal_left_iff`, `FormalTriangular.isMaximal_right_iff`: complete classification of maximal left and right ideals of `FormalTriangular K L M` over division rings `K` and `L`.
- `FormalTriangular.card_zmod_two`, `FormalTriangular.zmod_two_maximal_principality_witness`: concrete `[Nontrivial]` witness over `FormalTriangular (ZMod 2) (ZMod 2) (ZMod 2)` of cardinality `8` separating principal and non-principal maximal left and right ideals.

**Literature-linked results**

- *theorem, exact match* — Proves unit and Jacobson-radical characterizations of `FormalTriangular`, left/right maximal ideal classifications, and the left-vs-right principality asymmetry witness over `ZMod 2`. (9 declarations; Lam 2001; Goodearl & Warfield 2004; Jacobson 1956)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Formanek's Faithful-Module Theorem and Eakin--Nagata--Eisenbud Central Descent

`PaperLib.RingTheory.Noetherian.Formanek` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/Formanek.lean) · 60 public theorems · 3 definitions · 937 lines

Following E. Formanek (1973), a commutative ring $R$ admitting a finitely generated faithful $R$-module $M$ whose proper scalar quotients $M / a M$ ($a \in R \setminus \{0\}$) are Noetherian $R$-modules is itself a Noetherian ring, and $M$ is a Noetherian $R$-module. Combining Formanek's criterion with the ascending chain condition on extended left ideals yields the Eakin--Nagata--Eisenbud descent theorem (Eakin 1968, Nagata 1968, Eisenbud 1970) for module-finite associative unital $R$-algebras $S$ over a commutative ring $R$.

**Main declarations**

- `Rat.instModuleIntOpposite`, `Rat.instIsCentralScalarInt`, `Rat.not_module_finite_int`, `Rat.not_isNoetherian_int`: right $\mathbb{Z}$-module structure, central scalar compatibility, and non-finiteness / non-Noetherianity of $\mathbb{Q}$ over $\mathbb{Z}$.
- `Module.HasPrincipalFormanekQuotient`, `Module.hasPrincipalFormanekQuotient_def`, `Module.hasPrincipalFormanekQuotient_iff`, `LinearEquiv.hasPrincipalFormanekQuotient_iff`, `Module.HasIdealFormanekQuotient`, `Module.hasIdealFormanekQuotient_def`, `Module.hasIdealFormanekQuotient_iff`, `LinearEquiv.hasIdealFormanekQuotient_iff`, `Module.HasIdealFormanekQuotient.hasPrincipalFormanekQuotient`, `Module.hasIdealFormanekQuotient_of_isNoetherian`, `Module.hasPrincipalFormanekQuotient_of_isNoetherian`: principal and ideal Formanek quotient conditions on an $R$-module $M$.
- `LinearMap.tupleEval`, `LinearMap.tupleEval_def`, `LinearMap.tupleEval_apply`, `LinearMap.tupleEval_apply_apply`, `LinearMap.ker_tupleEval_of_span_range_eq_top`, `LinearMap.injective_tupleEval_iff_faithfulSMul`, `isNoetherianRing_of_isNoetherian_of_faithfulSMul`, `Submodule.annihilator_quotient_eq_colon_univ`, `Submodule.faithfulSMul_quotient_iff_colon_univ_eq_bot`, `Submodule.sSup_colon_univ_eq_bot_of_isChain`, `Submodule.exists_maximal_colon_univ_eq_bot`, `Submodule.faithfulSMul_quotient_of_maximal_colon_univ_eq_bot`, `Submodule.finite_and_faithfulSMul_quotient_of_maximal_colon_univ_eq_bot`, `Submodule.colon_univ_ne_bot_of_maximal_colon_univ_eq_bot`, `Submodule.exists_ne_zero_smul_top_le_of_maximal_colon_univ_eq_bot`: tuple evaluation, colon characterizations, Zorn maximal faithful quotients, and essential scalar multiples.
- `Module.isNoetherian_of_hasPrincipalFormanekQuotient`, `Module.hasPrincipalFormanekQuotient_iff_isNoetherian`, `Module.hasIdealFormanekQuotient_iff_isNoetherian`, `Module.hasPrincipalFormanekQuotient_iff_isNoetherianRing`, `Module.hasIdealFormanekQuotient_iff_isNoetherianRing`, `Module.isNoetherian_iff_isNoetherianRing`, `Module.formanek_tfae`: Formanek's four-way equivalence for finitely generated faithful modules over commutative rings.
- `Algebra.isNoetherian_of_isNoetherianRing`, `Algebra.isNoetherianRing_quotient_ker_of_isNoetherianRing`, `Algebra.isNoetherian_of_isNoetherianRing_mulOpposite`, `Algebra.isNoetherianRing_quotient_ker_of_isNoetherianRing_mulOpposite`, `Algebra.isNoetherian_iff_of_finite`, `Algebra.isNoetherianRing_iff_left_of_finite`, `Algebra.isNoetherianRing_iff_left_of_finite_of_injective`, `Algebra.isNoetherianRing_iff_right_of_finite`, `Algebra.isNoetherianRing_iff_right_of_finite_of_injective`, `Algebra.eakin_nagata_eisenbud_tfae`, `Algebra.eakin_nagata_eisenbud_tfae_of_injective`, `Algebra.isNoetherianRing_iff_of_finite`, `Algebra.isNoetherianRing_iff_of_finite_of_injective`: Eakin--Nagata--Eisenbud central descent along module-finite associative algebras.
- `Module.hasIdealFormanekQuotient_of_subsingleton`, `Module.hasPrincipalFormanekQuotient_of_subsingleton`, `Module.hasIdealFormanekQuotient_of_subsingleton_module`, `Module.hasPrincipalFormanekQuotient_of_subsingleton_module`, `Module.hasIdealFormanekQuotient_punit_mvPolynomial_nat_rat`, `Module.hasPrincipalFormanekQuotient_punit_mvPolynomial_nat_rat`, `Module.not_faithfulSMul_punit_mvPolynomial_nat_rat`, `Rat.smul_top_int_eq_top_of_ne_zero`, `Rat.hasPrincipalFormanekQuotient_int`, `Module.hasIdealFormanekQuotient_int_self`, `Module.hasPrincipalFormanekQuotient_int_self`, `Module.not_hasPrincipalFormanekQuotient_mvPolynomial_nat_rat`, `Module.not_hasIdealFormanekQuotient_mvPolynomial_nat_rat`, `Module.exists_nontrivial_hasIdealFormanekQuotient`, `Module.exists_nontrivial_not_hasPrincipalFormanekQuotient`: boundary sharpness witnesses and nontrivial positive/negative Formanek quotient witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Formanek's characterization of Noetherianness for faithful finitely generated modules and deduces the Eakin–Nagata–Eisenbud theorem for finite commutative and central extensions. (7 declarations; Formanek 1973; Eakin 1968; Eisenbud 1970; Formanek & Jategaonkar 1974)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Formanek 1973](https://doi.org/10.1090/s0002-9939-1973-0379477-x), *Faithful Noetherian modules*; [Eakin 1968](https://doi.org/10.1007/bf01350720), *The converse to a well known theorem on Noetherian rings*; [Eisenbud 1970](https://doi.org/10.1007/bf01350264), *Subrings of Artinian and Noetherian rings*; [Formanek & Jategaonkar 1974](https://doi.org/10.1090/s0002-9939-1974-0414625-5), *Subrings of Noetherian rings*


### Essential Submodules, Uniform Submodules, Complements, and Goldie Uniform Dimension

`PaperLib.RingTheory.Noetherian.GoldieUniformDimension.GoldieUniformRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/GoldieUniformDimension/GoldieUniformRank.lean) · 64 public theorems · 6 definitions · 1,282 lines

This module develops Goodearl--Warfield and McConnell--Robson's theory of essential submodules, complement (essentially closed) submodules, uniform submodules, and Goldie uniform dimension over arbitrary associative unital rings, extending `TauCeti.IsEssential`, `Submodule.IsClosedSubmodule`, `Module.IsUniform`, `Module.HasFiniteGoldieDim`, and `Module.uniformDim`.

**Main declarations**

- `RingTheory.GoldieUniformSingular.IsEssentialSubmodule`: transparent alias of `TauCeti.IsEssential`, together with transitivity (`isEssentialSubmodule_trans_iff`), finite intersections (`isEssentialSubmodule_biInf_finset`), products (`IsEssentialSubmodule.prod`), and arbitrary independent direct sums (`isEssentialSubmodule_iSup_of_iSupIndep`).
- `RingTheory.GoldieUniformSingular.IsComplementSubmodule`, `RingTheory.GoldieUniformSingular.IsClosedSubmodule`: maximal disjoint complements (via Zorn's lemma in `exists_complementSubmodule` and `exists_complementSubmodule_of_disjoint`), transparent alias of `Submodule.IsClosedSubmodule`, essentiality of `N ⊔ K`, equivalence between complements and essentially closed submodules (`isClosedSubmodule_iff_exists_isComplementSubmodule`), and maximal essential extensions (`exists_maximalEssentialExtension`).
- `RingTheory.GoldieUniformSingular.IsUniformSubmodule`, `RingTheory.GoldieUniformSingular.HasFiniteUniformDim`, `RingTheory.GoldieUniformSingular.goldieUniformRank`: uniform submodules and Goldie uniform dimension.
- `RingTheory.GoldieUniformSingular.goldieRank_wellDefined_steinitzReplacement`: **Goldie--Steinitz replacement theorem** showing that any two essential finite independent sums of uniform submodules have the same cardinality, equal to `goldieUniformRank R M`.
- `RingTheory.GoldieUniformSingular.hasFiniteUniformDim_iff_exists_essential_uniform`, `RingTheory.GoldieUniformSingular.hasFiniteUniformDim_iff_goldieUniformRank_lt_top`: equivalence between having no infinite independent family, admitting an essential finite uniform direct sum, and having finite Goldie rank.
- `RingTheory.GoldieUniformSingular.goldieRank_directSum_additive`, `RingTheory.GoldieUniformSingular.goldieUniformRank_eq_of_isEssentialSubmodule`, `RingTheory.GoldieUniformSingular.noetherian_implies_finiteUniformDim`: exact additivity on direct sums, invariance under essential submodules, and finiteness for Noetherian modules.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of closed and complement submodules, invariance of Goldie uniform rank under essential extensions and Steinitz replacement, finite uniform dimension of Noetherian modules, and additivity over direct sums. (8 declarations; Goldie 1958; Goldie 1960; Lam 1999; Goodearl & Warfield 2004)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl 1976](https://openalex.org/W1507519150), *Ring Theory: Nonsingular Rings and Modules*; [Goldie 1958](https://doi.org/10.1112/plms/s3-8.4.589), *The Structure of Prime Rings Under Ascending Chain Conditions*; [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*


### Philip Hall's Group-Ring Theorem and Noetherian Solvable Groups

`PaperLib.RingTheory.Noetherian.HallGroupRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/HallGroupRing.lean) · 32 public theorems · 8 definitions · 824 lines

This module develops the group-ring opposite involution, cyclic-quotient Noetherian ascent via the skew-unit Hilbert basis theorem, Philip Hall's 1954 theorem for polycyclic and virtually polycyclic group rings, Passman's subgroup-lattice Noetherian descent, and the Robinson characterization of Noetherian solvable and virtually solvable groups:

- **Opposite involution on group rings**: for any semiring `R` and group `G`, the canonical ring isomorphisms `MonoidAlgebra.invOpRingEquiv : MonoidAlgebra R G ≃+* (MonoidAlgebra Rᵐᵒᵖ G)ᵐᵒᵖ` and `MonoidAlgebra.mulOppositeRingEquiv : (MonoidAlgebra R G)ᵐᵒᵖ ≃+* MonoidAlgebra Rᵐᵒᵖ G` sending `single g r ↦ op (single g⁻¹ (op r))`, giving the two-sided transfer `MonoidAlgebra.isNoetherianRing_mulOpposite_iff`; over a commutative semiring `R`, the `R`-algebra anti-involution `MonoidAlgebra.invOpAlgEquiv : MonoidAlgebra R G ≃ₐ[R] (MonoidAlgebra R G)ᵐᵒᵖ` and left–right equivalence `MonoidAlgebra.isNoetherianRing_iff_mulOpposite`.
- **Cyclic-quotient normal extension ascent**: if `N ⊴ G` has cyclic quotient `G ⧸ N` and `MonoidAlgebra R N` is left (resp. right) Noetherian, then `MonoidAlgebra R G` is left (resp. right) Noetherian (`MonoidAlgebra.isNoetherianRing_of_normal_isCyclic_quotient`, `MonoidAlgebra.isNoetherianRing_mulOpposite_of_normal_isCyclic_quotient`), proved via `SkewPolynomial.isNoetherianRing_of_skewUnitSpan`.
- **Philip Hall's theorem (1954)**: over any left (resp. right) Noetherian ring `R`, the group ring `MonoidAlgebra R G` is left (resp. right) Noetherian whenever `G` is polycyclic or virtually polycyclic (`MonoidAlgebra.isNoetherianRing_of_isPolycyclic`, `MonoidAlgebra.isNoetherianRing_of_isVirtuallyPolycyclic`, and their `MulOpposite` counterparts), with corollaries for finitely generated nilpotent and virtually nilpotent groups.
- **Noetherian group-ring descent (Passman)**: over any nontrivial ring `R`, if `MonoidAlgebra R G` is left or right Noetherian then `G` satisfies the ascending chain condition on subgroups (`WellFoundedGT (Subgroup G)`), is finitely generated (`Group.FG G`), and is countable (`Countable G`).
- **Noetherian solvable and virtually solvable groups (Robinson)**: a solvable (resp. virtually solvable) group `G` is polycyclic (resp. virtually polycyclic) if and only if `WellFoundedGT (Subgroup G)`; combined with Hall's theorem and Passman's descent, over any nontrivial left Noetherian ring `R`, `MonoidAlgebra R G` is left Noetherian if and only if `G` is polycyclic (resp. virtually polycyclic).
- **Concrete positive and negative examples**: `MonoidAlgebra ℚ (DihedralGroup 0)` is left and right Noetherian, while `MonoidAlgebra ℚ (Multiplicative ℚ)` and `MonoidAlgebra ℚ (FreeGroup (Fin 2))` are not left Noetherian.

**Main declarations**

- `MonoidAlgebra.invOpRingEquiv`, `MonoidAlgebra.invOpRingEquiv_single`, `MonoidAlgebra.invOpRingEquiv_symm_op_single`, `MonoidAlgebra.coeff_unop_invOpRingEquiv`, `MonoidAlgebra.mulOppositeRingEquiv`, `MonoidAlgebra.mulOppositeRingEquiv_op_single`, `MonoidAlgebra.mulOppositeRingEquiv_symm_single`, `MonoidAlgebra.coeff_mulOppositeRingEquiv`, `MonoidAlgebra.isNoetherianRing_mulOpposite_iff`, `MonoidAlgebra.invOpAlgEquiv`, `MonoidAlgebra.invOpAlgEquiv_single`, `MonoidAlgebra.invOpAlgEquiv_symm_op_single`, `MonoidAlgebra.unop_invOpAlgEquiv_apply`, `MonoidAlgebra.isNoetherianRing_iff_mulOpposite`.
- `MonoidAlgebra.isNoetherianRing_of_normal_isCyclic_quotient`, `MonoidAlgebra.isNoetherianRing_mulOpposite_of_normal_isCyclic_quotient`.
- `MonoidAlgebra.isNoetherianRing_of_isPolycyclic`, `MonoidAlgebra.isNoetherianRing_mulOpposite_of_isPolycyclic`, `MonoidAlgebra.isNoetherianRing_of_isVirtuallyPolycyclic`, `MonoidAlgebra.isNoetherianRing_mulOpposite_of_isVirtuallyPolycyclic`, `MonoidAlgebra.isNoetherianRing_of_fg_isNilpotent`, `MonoidAlgebra.isNoetherianRing_of_fg_isVirtuallyNilpotent`.
- `MonoidAlgebra.wellFoundedGT_subgroup_of_isNoetherianRing`, `MonoidAlgebra.wellFoundedGT_subgroup_of_isNoetherianRing_mulOpposite`, `MonoidAlgebra.fg_of_isNoetherianRing`, `MonoidAlgebra.countable_of_isNoetherianRing`.
- `Group.isPolycyclic_iff_wellFoundedGT_of_isSolvable`, `Group.isVirtuallyPolycyclic_iff_wellFoundedGT_of_isVirtuallySolvable`, `MonoidAlgebra.isNoetherianRing_iff_isPolycyclic_of_isSolvable`, `MonoidAlgebra.isNoetherianRing_iff_isVirtuallyPolycyclic_of_isVirtuallySolvable`.
- `MonoidAlgebra.isNoetherianRing_rat_dihedralGroup_zero`, `MonoidAlgebra.isNoetherianRing_mulOpposite_rat_dihedralGroup_zero`, `MonoidAlgebra.not_isNoetherianRing_rat_multiplicative_rat`, `Group.not_wellFoundedGT_subgroup_freeGroup_fin_two`, `MonoidAlgebra.not_isNoetherianRing_rat_freeGroup_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves Philip Hall's theorem that `R[G]` is left and right Noetherian for virtually polycyclic `G` and Noetherian `R`, the ACC-on-subgroups necessity, the exact characterization for virtually solvable groups, and non-Noetherianity of `ℚ[F_2]`. (8 declarations; Hall 1954; Passman 1977; Goodearl & Warfield 2004)

**Sources**: [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Hall 1954](https://doi.org/10.1112/plms/s3-4.1.419), *Finiteness Conditions for Soluble Groups*


### Hopfian Rings and Vasconcelos's Surjective Endomorphism Theorem

`PaperLib.RingTheory.Noetherian.Hopfian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/Hopfian.lean) · 43 public theorems · 7 definitions · 739 lines

A semiring `R` is *Hopfian* (`PaperLib.Ring.IsHopfian R`) if every surjective ring endomorphism `R →+* R` is injective (hence a ring automorphism), and an `R`-algebra `A` over a commutative semiring `R` is a *Hopfian `R`-algebra* (`PaperLib.Algebra.IsHopfian R A`) if every surjective `R`-algebra endomorphism `A →ₐ[R] A` is injective (hence an `R`-algebra automorphism). These ring- and algebra-endomorphism notions complement the group- and additive-group-endomorphism classes `Group.IsHopfian` and `AddGroup.IsHopfian` in `PaperLib.GroupTheory.Quotient.Hopfian`.

**Main declarations**

- `PaperLib.Ring.IsHopfian`, `PaperLib.Ring.isHopfian_iff`, `PaperLib.Ring.IsHopfian.bijective_of_surjective`, `PaperLib.Ring.isHopfian_iff_forall_bijective`, `PaperLib.RingEquiv.ofSurjectiveEndomorphism`.
- `PaperLib.Algebra.IsHopfian`, `PaperLib.Algebra.isHopfian_iff`, `PaperLib.Algebra.IsHopfian.bijective_of_surjective`, `PaperLib.Algebra.isHopfian_iff_forall_bijective`, `PaperLib.AlgEquiv.ofSurjectiveEndomorphism`.
- `PaperLib.Ring.IsHopfian.of_ringEquiv`, `PaperLib.Ring.isHopfian_congr`, `PaperLib.Algebra.IsHopfian.of_algEquiv`, `PaperLib.Algebra.isHopfian_congr`, `PaperLib.Ring.IsHopfian.of_addGroupIsHopfian`, `PaperLib.Algebra.IsHopfian.of_ringIsHopfian`, `PaperLib.Ring.isHopfian_iff_algebra_nat`, `PaperLib.Ring.isHopfian_iff_algebra_int`.
- `PaperLib.Ring.IsHopfian.of_finite`, `PaperLib.Algebra.IsHopfian.of_module_finite`, `PaperLib.RingHom.ker_pow_le_succ`, `PaperLib.RingHom.ker_pow_mono`, `PaperLib.RingHom.injective_of_surjective_of_ker_pow_eq`, `PaperLib.Ring.IsHopfian.of_isNoetherianRing`.
- `PaperLib.Algebra.FiniteType.isHopfian`, `PaperLib.AlgHom.bijective_of_surjective_endomorphism`, `PaperLib.AlgHom.bijective_of_surjective_of_surjective`, `PaperLib.AlgEquiv.ofMutualSurjective`.
- `PaperLib.Polynomial.divXAddMonoidHom`, `PaperLib.Polynomial.divXAddMonoidHom_surjective`, `PaperLib.Polynomial.not_injective_divXAddMonoidHom`, `PaperLib.Polynomial.not_addGroup_isHopfian`, `PaperLib.Polynomial.ring_isHopfian_and_not_addGroup_isHopfian_int`.
- `PaperLib.MvPolynomial.shiftLeftAlgHom`, `PaperLib.MvPolynomial.shiftLeftAlgHom_surjective`, `PaperLib.MvPolynomial.not_injective_shiftLeftAlgHom`, `PaperLib.MvPolynomial.not_algebra_isHopfian_nat`, `PaperLib.MvPolynomial.not_ring_isHopfian_nat`, `PaperLib.MvPolynomial.polynomial_mvPolynomial_nat_int_separation`.

**Literature-linked results**

- *theorem, exact match* — Proves Vasconcelos surjective endomorphism theorem for finite-type commutative algebras and provides non-Hopfian separation witnesses via shift endomorphisms on infinitely many variables. (6 declarations; Vasconcelos 1969)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Vasconcelos 1969](https://doi.org/10.1090/s0002-9947-1969-0238839-5), *On Finitely Generated Flat Modules*


### Infinitely Divisible Submodules, Inverse Systems, and Laurent Polynomial Evaluation

`PaperLib.RingTheory.Noetherian.InfDivisible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/InfDivisible.lean) · 73 public theorems · 20 definitions · 932 lines

For a module `V` over a semiring `R` and an `R`-linear endomorphism `t : V →ₗ[R] V`, this module develops the infinitely `t`-divisible submodule `PaperLib.LinearMap.infDivisibleSubmodule t` (`⨅ n : ℕ, range (t ^ n)`) and its restricted endomorphism `PaperLib.LinearMap.infDivisibleEndo t`. Over a ring `R`, we construct the submodule `PaperLib.LinearMap.invDivisibleSystem t` of compatible inverse `t`-divisible sequences `(m_n)_{n ≥ 0}` satisfying `t (m (n + 1)) = m n`, the zero-term evaluation map `PaperLib.LinearMap.invDivisibleEvalZero t`, and the canonical `R`-linear extension to `ℤ`-indexed orbits `PaperLib.LinearMap.intSeqOfInvDivisibleSystem t`. When `V` is a left Noetherian `R`-module, stabilization of the ascending chain `ker (t ^ n)` forces `PaperLib.LinearMap.infDivisibleEndo t` to be an `R`-linear automorphism (`PaperLib.LinearMap.infDivisibleEndoEquiv t`) and `PaperLib.LinearMap.invDivisibleEvalZero t` to be an `R`-linear isomorphism (`PaperLib.LinearMap.invDivisibleEvalZeroEquiv t`). Over a commutative ring `R`, we identify `t`-equivariant homomorphisms out of `LaurentPolynomial R` (`PaperLib.LinearMap.laurentEquivariantHom t`) and `LaurentPolynomial ℤ` (`PaperLib.LinearMap.intLaurentEquivariantHom t`) with `PaperLib.LinearMap.invDivisibleSystem t` and, in the Noetherian case, with `PaperLib.LinearMap.infDivisibleSubmodule t` via evaluation at `1 = T 0`.

**Main declarations**

- `PaperLib.LinearMap.infDivisibleSubmodule`, `PaperLib.LinearMap.infDivisibleEndo`, `PaperLib.LinearMap.infDivisibleEndoEquiv`: the infinitely `t`-divisible submodule `⨅ n, range (t ^ n)`, its restricted `R`-linear endomorphism, and its Noetherian `R`-linear automorphism.
- `PaperLib.LinearMap.invDivisibleSystemDefect`, `PaperLib.LinearMap.invDivisibleSystem`, `PaperLib.LinearMap.invDivisibleEvalZero`, `PaperLib.LinearMap.invDivisibleEvalZeroEquiv`: the defect map and submodule of compatible `t`-divisible sequences `ℕ → V`, zero-term evaluation, and its Noetherian `R`-linear isomorphism with `PaperLib.LinearMap.infDivisibleSubmodule`.
- `PaperLib.LinearMap.intSeqOfInvDivisibleSystem`, `PaperLib.LinearMap.intSeqOfInvDivisibleSystemLinearMap`: `R`-linear extension of compatible inverse systems from `ℕ` to `ℤ`.
- `PaperLib.LinearMap.laurentEquivariantDefect`, `PaperLib.LinearMap.laurentEquivariantHom`, `PaperLib.LinearMap.laurentHomOfIntSeq`, `PaperLib.LinearMap.laurentHomOfIntSeqLinearMap`, `PaperLib.LinearMap.laurentEquivariantHomEquiv`, `PaperLib.LinearMap.laurentEvalOneEquiv`: `t`-equivariant `R`-linear maps `LaurentPolynomial R →ₗ[R] V` and their canonical `R`-linear isomorphisms.
- `PaperLib.LinearMap.intLaurentEquivariantDefect`, `PaperLib.LinearMap.intLaurentEquivariantHom`, `PaperLib.LinearMap.intLaurentHomOfIntSeqLinearMap`, `PaperLib.LinearMap.intLaurentEquivariantHomEquiv`, `PaperLib.LinearMap.intLaurentEvalOneEquiv`: `t`-equivariant `ℤ`-linear maps `LaurentPolynomial ℤ →ₗ[ℤ] V` and their canonical `R`-linear isomorphisms.

**Literature-linked results**

- *theorem, close match* — Proves kernel stabilization for endomorphisms of Noetherian modules, triviality of ker(t) intersect the infinitely divisible submodule, and bijectivity of the restricted endomorphism. (4 declarations; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Monoid-Finite Vectors, Locally Finite Actions, and Endomorphism-Finite Trajectories

`PaperLib.RingTheory.Noetherian.MonoidFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/MonoidFinite.lean) · 74 public theorems · 7 definitions · 942 lines

This module develops the finiteness theory of monoid actions and linear endomorphisms on modules over semirings, rings, and Noetherian commutative rings, connecting directly to `TauCeti.IsLocallyFiniteModule`:

1. **Monoid-finite vectors and locally finite actions (`PaperLib.Module.IsMonoidFinite`, `PaperLib.Module.monoidFiniteSubmodule`, `PaperLib.Module.IsLocallyFiniteAction`)**: orbit-span finite generation, equivariant linear maps and equivalences, and automatic local finiteness on Noetherian modules.
2. **Algebra-module equivalence (`PaperLib.Submodule.restrictScalars_span_singleton_eq_span_range`, `PaperLib.Module.isMonoidFinite_algebra_iff`, `PaperLib.Module.isLocallyFiniteAction_algebra_iff`, `PaperLib.Module.isLocallyFiniteAction_iff_monoidAlgebra`)**: equality of `(Submodule.span A {v}).restrictScalars k` with the `k`-span of `{a • v | a : A}`, identifying locally finite `A`-actions and `G`-actions with `TauCeti.IsLocallyFiniteModule`.
3. **Noetherian invariant submodules and subgroup decompositions**: characterization via finitely generated `A`-invariant submodules and reduction along `G = S H₂ H₁ H₃` and finite-index joins.
4. **Endomorphism-finite trajectories (`PaperLib.LinearMap.IsEndoFinite`, `PaperLib.LinearMap.endoFiniteSubmodule`)**: power-submonoid equivalence, truncated span and linear recurrence criteria, Noetherian `t`-invariance, and nontrivial witnesses on `ℤ × ℤ`, `ℕ →₀ ℤ`, and `LaurentPolynomial ℤ`.

**Main declarations**

- `PaperLib.Module.IsMonoidFinite`, `PaperLib.Module.monoidFiniteSubmodule`, `PaperLib.Module.IsLocallyFiniteAction`, `PaperLib.Module.instIsLocallyFiniteActionOfIsNoetherian`: monoid-finite vectors and locally finite actions.
- `PaperLib.Submodule.restrictScalars_span_singleton_eq_span_range`, `PaperLib.Module.isMonoidFinite_algebra_iff`, `PaperLib.Module.isLocallyFiniteAction_algebra_iff`, `PaperLib.Module.isLocallyFiniteAction_iff_monoidAlgebra`: orbit-span scalar restriction and equivalence with `TauCeti.IsLocallyFiniteModule`.
- `PaperLib.Module.isMonoidFinite_iff_exists_fg_invariant`, `PaperLib.Module.mem_monoidFiniteSubmodule_iff`, `PaperLib.Module.isMonoidFinite_iff_of_finset_mul_subgroup`, `PaperLib.Module.isMonoidFinite_iff_of_finiteIndex_sup`: Noetherian invariance and subgroup reductions.
- `PaperLib.LinearMap.IsEndoFinite`, `PaperLib.LinearMap.endoFiniteSubmodule`, `PaperLib.LinearMap.isEndoFinite_iff_exists_finset_range_span`, `PaperLib.LinearMap.isEndoFinite_iff_exists_pow_eq_sum`, `PaperLib.LinearMap.isEndoFinite_iff_exists_pos_pow_eq_sum`, `PaperLib.LinearMap.isEndoFinite_iff_exists_fg_invariant`: endomorphism-finite vectors and recurrences.
- `PaperLib.LaurentPolynomial.shiftEndo`, `PaperLib.LaurentPolynomial.not_isEndoFinite_shiftEndo_T_zero`: Laurent shift endomorphism and non-finiteness of `T 0`.

**Literature-linked results**

- *theorem, close match* — Characterizes monoid-finite vectors via finitely generated invariant submodules and monoid-algebra cyclic submodules, proves automatic finiteness over Noetherian modules, and separates locally finite from shift actions. (4 declarations; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Finite Unit-Normalizing Extensions, Formanek–Jategaonkar Descent, and Finite-Index Group Rings

`PaperLib.RingTheory.Noetherian.NormalizingExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/NormalizingExtension.lean) · 46 public theorems · 4 definitions · 889 lines

Given a ring homomorphism `φ : R →+* S` between associative unital rings, `φ` is a *finite unit-normalizing extension* (`RingHom.IsFiniteUnitNormalizing`) if there exist `n : ℕ`, units `u : Fin n → Sˣ`, and ring automorphisms `α : Fin n → R ≃+* R` such that `(u i : S) * φ r = φ (α i r) * (u i : S)` for all `i, r` and every `s : S` decomposes as `s = ∑ i, φ (c i) * (u i : S)`.

**Main declarations**

- `RingHom.IsFiniteUnitNormalizing`, `RingHom.isFiniteUnitNormalizing_def`, `RingHom.isFiniteUnitNormalizing_iff`
- `RingHom.IsFiniteUnitNormalizing.of_fintype`, `RingHom.IsFiniteUnitNormalizing.of_finite`, `RingHom.isFiniteUnitNormalizing_id`, `RingHom.isFiniteUnitNormalizing_of_surjective`, `RingEquiv.isFiniteUnitNormalizing`, `RingHom.IsFiniteUnitNormalizing.comp_ringEquiv`, `RingHom.IsFiniteUnitNormalizing.ringEquiv_comp`, `RingHom.IsFiniteUnitNormalizing.op`, `RingHom.isFiniteUnitNormalizing_op_iff`, `RingHom.IsFiniteUnitNormalizing.finite`
- `RingHom.IsFiniteUnitNormalizing.isNoetherian_iff`, `RingHom.IsFiniteUnitNormalizing.isNoetherian_compHom_iff`, `RingHom.IsFiniteUnitNormalizing.isNoetherian_iff_of_isScalarTower`, `RingHom.IsFiniteUnitNormalizing.isNoetherian_restrictScalars_iff`, `RingHom.IsFiniteUnitNormalizing.isNoetherianRing_codomain`, `RingHom.IsFiniteUnitNormalizing.isNoetherianRing_domain_of_injective`, `RingHom.IsFiniteUnitNormalizing.isNoetherianRing_iff_of_injective`, `RingHom.IsFiniteUnitNormalizing.isNoetherianRing_mulOpposite_codomain`, `RingHom.IsFiniteUnitNormalizing.isNoetherianRing_mulOpposite_domain_of_injective`, `RingHom.IsFiniteUnitNormalizing.isNoetherianRing_mulOpposite_iff_of_injective`
- `MonoidAlgebra.mapDomainRingHom_subtype_injective`, `MonoidAlgebra.isFiniteUnitNormalizing_mapDomainRingHom_subtype`, `MonoidAlgebra.isNoetherian_iff_of_finiteIndex`, `MonoidAlgebra.isNoetherian_compHom_iff_of_finiteIndex`, `MonoidAlgebra.isNoetherian_restrictScalars_iff_of_finiteIndex`, `MonoidAlgebra.isNoetherianRing_iff_of_finiteIndex`, `MonoidAlgebra.isNoetherianRing_mulOpposite_iff_of_finiteIndex`, `MonoidAlgebra.isNoetherianRing_of_isNoetherianRing_group`, `MonoidAlgebra.isNoetherianRing_mulOpposite_of_isNoetherianRing_group`, `MonoidAlgebra.isNoetherianRing_iff_of_finite`, `MonoidAlgebra.isNoetherianRing_mulOpposite_iff_of_finite`
- `Matrix.exists_mul_ne_mul_fin_two_int`, `Matrix.module_finite_fin_two_int`, `Matrix.faithfulSMul_fin_two_int`, `Matrix.isNoetherianRing_fin_two_int`, `Matrix.isNoetherianRing_mulOpposite_fin_two_int`, `MonoidAlgebra.isNoetherianRing_int_of_finite`, `MonoidAlgebra.isNoetherianRing_mulOpposite_int_of_finite`, `MonoidAlgebra.not_isNoetherianRing_mvPolynomial_nat_rat`, `MonoidAlgebra.not_isNoetherianRing_mulOpposite_mvPolynomial_nat_rat`, `Polynomial.not_isFiniteUnitNormalizing_C`, `RingHom.exists_isFiniteUnitNormalizing_int`, `RingHom.exists_isFiniteUnitNormalizing_zmod_two_groupRing`, `RingHom.exists_not_isFiniteUnitNormalizing_int`

**Literature-linked results**

- *theorem, exact match* — Proves ascent and descent of left and right Noetherianity along injective finite unit-normalizing extensions, and applies it to finite-index subgroup embeddings in group rings. (7 declarations; Formanek & Jategaonkar 1974; McConnell & Robson 2001; Passman 1977)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Passman 1977](https://openalex.org/W1594873819), *The Algebraic Structure of Group Rings*; [Formanek & Jategaonkar 1974](https://doi.org/10.1090/s0002-9939-1974-0414625-5), *Subrings of Noetherian rings*


### $\mathrm{OI}$-Algebras, $\mathrm{OI}$-Modules, Free Modules, and Noetherianity

`PaperLib.RingTheory.Noetherian.OiAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/OiAlgebra.lean) · 112 public theorems · 52 definitions · 1,442 lines

Foundational theory of $\mathrm{OI}$-algebras and $\mathrm{OI}$-modules over a commutative ring $R$, where $\mathrm{OI}$ is the category of finite totally ordered sets $\mathrm{Fin}\,n$ and order-preserving injections (`Fin m ↪o Fin n`):

1. **$\mathrm{OI}$-algebras (`PaperLib.OIAlgebra`)**: covariant functors from $\mathrm{OI}$ to commutative $R$-algebras, morphisms (`PaperLib.OIAlgebra.Hom`), isomorphisms (`PaperLib.OIAlgebra.Iso`), constant $\mathrm{OI}$-algebras (`PaperLib.OIAlgebra.const`), and canonical polynomial $\mathrm{OI}$-algebras (`PaperLib.OIAlgebra.mvPoly`, `PaperLib.OIAlgebra.stdPoly`, `PaperLib.OIAlgebra.mvPolyOneIsoStdPoly`).
2. **$\mathrm{OI}$-modules (`PaperLib.OIAlgebra.Mod`)**: $A_n$-modules $M_n$ with semilinear transition maps along `Fin m ↪o Fin n`, morphisms (`PaperLib.OIAlgebra.Mod.Hom`), isomorphisms (`PaperLib.OIAlgebra.Mod.Iso`), regular modules (`PaperLib.OIAlgebra.Mod.ofSelf`), scalar restriction (`PaperLib.OIAlgebra.Mod.ofHom`), products (`PaperLib.OIAlgebra.Mod.prod`, `PaperLib.OIAlgebra.Mod.pi`), and direct sums (`PaperLib.OIAlgebra.Mod.directSum`).
3. **$\mathrm{OI}$-submodules and Noetherianity (`PaperLib.OIAlgebra.Mod.Submodule`, `PaperLib.OIAlgebra.Mod.IsNoetherian`)**: complete modular lattice of $\mathrm{OI}$-submodules, span, quotients, finite generation (`PaperLib.OIAlgebra.Mod.IsFinitelyGenerated`), equivalence between finite generation of all submodules and `WellFoundedGT` / ACC (`PaperLib.OIAlgebra.Mod.isNoetherian_iff_wellFoundedGT`, `PaperLib.OIAlgebra.Mod.isNoetherian_iff_monotone_stabilizes`, `PaperLib.OIAlgebra.Mod.isNoetherian_iff_not_exists_strictMono`), and closure under submodules, quotients, exact sequences, finite products, finite direct sums, and surjective morphisms.
4. **Free $\mathrm{OI}$-modules (`PaperLib.OIAlgebra.Mod.free`)**: $\mathrm{free}_A(d)_n = (\mathrm{Fin}\,d \hookrightarrow_o \mathrm{Fin}\,n) \to_0 A_n$, universal property (`PaperLib.OIAlgebra.Mod.freeHomEquiv`), finite-generation characterizations via surjective maps from finite direct sums of free modules (`PaperLib.OIAlgebra.Mod.isFinitelyGenerated_iff_exists_surjective_directSum_free`), and the reduction criterion showing that Noetherianity of all `PaperLib.OIAlgebra.Mod.free A d` implies Noetherianity of all finitely generated $\mathrm{OI}$-modules over $A$ (`PaperLib.OIAlgebra.Mod.isNoetherian_of_isFinitelyGenerated_of_forall_free`).

**Main declarations**

- `PaperLib.OIAlgebra`, `PaperLib.OIAlgebra.Hom`, `PaperLib.OIAlgebra.Iso`, `PaperLib.OIAlgebra.const`, `PaperLib.OIAlgebra.mvPoly`, `PaperLib.OIAlgebra.stdPoly`, `PaperLib.OIAlgebra.mvPolyOneIsoStdPoly`: $\mathrm{OI}$-algebras and polynomial constructions.
- `PaperLib.OIAlgebra.Mod`, `PaperLib.OIAlgebra.Mod.Hom`, `PaperLib.OIAlgebra.Mod.Iso`, `PaperLib.OIAlgebra.Mod.Submodule`, `PaperLib.OIAlgebra.Mod.Submodule.span`, `PaperLib.OIAlgebra.Mod.Submodule.toMod`, `PaperLib.OIAlgebra.Mod.Submodule.quotient`, `PaperLib.OIAlgebra.Mod.IsFinitelyGenerated`, `PaperLib.OIAlgebra.Mod.IsNoetherian`, `PaperLib.OIAlgebra.IsNoetherian`: $\mathrm{OI}$-modules, submodules, finite generation, and Noetherianity.
- `PaperLib.OIAlgebra.Mod.isNoetherian_iff_wellFoundedGT`, `PaperLib.OIAlgebra.Mod.isNoetherian_iff_monotone_stabilizes`, `PaperLib.OIAlgebra.Mod.isNoetherian_iff_not_exists_strictMono`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_surjective`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_injective`, `PaperLib.OIAlgebra.Mod.isNoetherian_iff_submodule_quotient`, `PaperLib.OIAlgebra.Mod.isNoetherian_directSum`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_isFinitelyGenerated_of_forall_free`: Noetherian equivalences, closure properties, and reduction to free $\mathrm{OI}$-modules.
- `PaperLib.OIAlgebra.Mod.free`, `PaperLib.OIAlgebra.Mod.freeHomEquiv`, `PaperLib.OIAlgebra.Mod.freeZeroIsoOfSelf`, `PaperLib.OIAlgebra.Mod.isFinitelyGenerated_iff_exists_surjective_directSum_free`, `PaperLib.OIAlgebra.Mod.isFinitelyGenerated_iff_exists_jointly_surjective_free`: free $\mathrm{OI}$-modules and finite-generation characterizations.

**Literature-linked results**

- *theorem, exact match* — Proves finite generation of free OI-modules, characterization of finitely generated OI-modules as quotients of finite direct sums of free OI-modules, and reduction of OI-Noetherianity to free OI-modules. (3 declarations; Nagel & Römer 2017; Nagel & Römer 2019)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Nagel & Römer 2017](https://doi.org/10.1016/j.jalgebra.2017.05.011), *Equivariant Hilbert series in non-noetherian polynomial rings*; [Nagel & Römer 2019](https://doi.org/10.1016/j.jalgebra.2019.06.029), *FI- and OI-modules with varying coefficients*


### Nagel--Römer Noetherianity Theorem for Polynomial $\mathrm{OI}$-Modules

`PaperLib.RingTheory.Noetherian.OiNoetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/OiNoetherian.lean) · 48 public theorems · 21 definitions · 1,179 lines

Proves the **Nagel--Römer Noetherianity theorem** for finitely generated $\mathrm{OI}$-modules over the polynomial $\mathrm{OI}$-algebras `PaperLib.OIAlgebra.mvPoly R c` and `PaperLib.OIAlgebra.stdPoly R` when $R$ is a commutative Noetherian ring (`[CommRing R] [IsNoetherianRing R]`):

1. **WQO + Noetherian ring stabilization**: `PaperLib.WellQuasiOrdered.exists_finset_iSup_eq` shows that any monotone ideal-valued map `J : Q → Ideal R` from a WQO `(Q, r)` into a Noetherian ring $R$ is generated by a finite subset $S \subseteq Q$.
2. **Degree-$n$ free monomials and total well-order**: `PaperLib.OIAlgebra.FreeMon c d n` models pairs `⟨α, μ⟩` with `α : Fin d ↪o Fin n` and `μ : (Fin c × Fin n) →₀ ℕ`, equipped with the reverse-lexicographic (colex) total well-order comparing `μ` at the largest differing `(i, j)` in `Lex (Fin n × Fin c)` and breaking ties at the largest differing `t : Fin d` of `α`. This defines a `LinearOrder` + `WellFoundedLT`, strictly preserved by monomial multiplication and by $\mathrm{OI}$-morphisms `Fin m ↪o Fin n`.
3. **Higman WQO for $\mathrm{OI}$-divisibility**: `PaperLib.OIAlgebra.OIMon c d` and `PaperLib.OIAlgebra.oiDvd` model equivariant $\mathrm{OI}$-divisibility of monomials across degrees, proven well-quasi-ordered (`PaperLib.OIAlgebra.wellQuasiOrdered_oiDvd`) via `WellQuasiOrdered.dominatedSubword` on words over `Bool × (Fin c → ℕ)`.
4. **Nagel--Römer Noetherianity**: Using leading-coefficient ideals `PaperLib.OIAlgebra.Mod.lcIdeal` and well-founded induction on `FreeMon c d n`, we prove `PaperLib.OIAlgebra.Mod.isNoetherian_free_mvPoly`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_isFinitelyGenerated_mvPoly`, `PaperLib.OIAlgebra.Mod.isNoetherian_free_stdPoly`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_isFinitelyGenerated_stdPoly`, `PaperLib.OIAlgebra.isNoetherian_mvPoly`, and `PaperLib.OIAlgebra.isNoetherian_stdPoly`.
5. **Nontrivial positive and sharpness witnesses**: Noetherianity over `ℤ`, failure when finite generation fails, and failure when the coefficient ring $R$ is non-Noetherian (`MvPolynomial ℕ ℚ`).

**Main declarations**

- `PaperLib.WellQuasiOrdered.exists_finset_iSup_eq`: finite-basis stabilization for monotone maps from a WQO into ideals of a Noetherian ring.
- `PaperLib.OIAlgebra.FreeMon`, `PaperLib.OIAlgebra.FreeMon.lt_iff`, `PaperLib.OIAlgebra.FreeMon.addExp`, `PaperLib.OIAlgebra.FreeMon.addExp_strictMono`, `PaperLib.OIAlgebra.FreeMon.map`, `PaperLib.OIAlgebra.FreeMon.map_strictMono`, `PaperLib.OIAlgebra.FreeMon.coeff`, `PaperLib.OIAlgebra.FreeMon.support`, `PaperLib.OIAlgebra.FreeMon.lm`, `PaperLib.OIAlgebra.FreeMon.lc`: degree-$n$ free monomials, colex total well-order, and leading data.
- `PaperLib.OIAlgebra.OIMon`, `PaperLib.OIAlgebra.oiDvd`, `PaperLib.OIAlgebra.instIsPreorderOiDvd`, `PaperLib.OIAlgebra.wellQuasiOrdered_oiDvd`: $\mathrm{OI}$-divisibility preorder and Higman WQO proof.
- `PaperLib.OIAlgebra.Mod.lcIdeal`, `PaperLib.OIAlgebra.Mod.isNoetherian_free_mvPoly`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_isFinitelyGenerated_mvPoly`, `PaperLib.OIAlgebra.Mod.isNoetherian_free_stdPoly`, `PaperLib.OIAlgebra.Mod.isNoetherian_of_isFinitelyGenerated_stdPoly`, `PaperLib.OIAlgebra.isNoetherian_mvPoly`, `PaperLib.OIAlgebra.isNoetherian_stdPoly`: Nagel--Römer theorem.
- `PaperLib.OIAlgebra.isNoetherian_stdPoly_int`, `PaperLib.OIAlgebra.Mod.isNoetherian_free_stdPoly_int`, `PaperLib.OIAlgebra.Mod.not_isNoetherian_infConstMod_stdPoly_int`, `PaperLib.OIAlgebra.not_isNoetherian_stdPoly_mvPolynomial_nat_rat`: concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Nagel-Römer Noetherianity theorem that polynomial OI-algebras over any commutative Noetherian ring are Noetherian. (4 declarations; Nagel & Römer 2017; Nagel & Römer 2019)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Nagel & Römer 2017](https://doi.org/10.1016/j.jalgebra.2017.05.011), *Equivariant Hilbert series in non-noetherian polynomial rings*; [Nagel & Römer 2019](https://doi.org/10.1016/j.jalgebra.2019.06.029), *FI- and OI-modules with varying coefficients*


### Minimax, Weakly Laskerian, and Support-Dimension Serre Subcategories

`PaperLib.RingTheory.Noetherian.SerreSubcategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Noetherian/SerreSubcategory.lean) · 67 public theorems · 7 definitions · 1,049 lines

This module develops minimax modules (`Module.IsMinimax`), closure and Artinian/minimax containment for weakly Laskerian modules (`Module.IsWeaklyLaskerian`), extension closure for finite-length modules (`IsFiniteLength.of_exact`), realizes minimax, weakly Laskerian, finite, Artinian, finite-length, and bounded support-dimension modules as Serre subcategories (`CategoryTheory.ObjectProperty.IsSerreClass`) of `ModuleCat R`, establishes a general finite-filtration criterion for membership in any Serre class of an abelian category, and exhibits separating intended-domain witnesses over `ℤ`.

**Main declarations**

- `Module.IsMinimax`, `Module.isMinimax_def`, `Module.isMinimax_iff`, `Module.IsMinimax.of_finite`, `Module.IsMinimax.of_isNoetherian`, `Module.IsMinimax.of_isArtinian`, `Module.IsMinimax.subsingleton`, `Module.IsMinimax.bot`, `Module.IsMinimax.congr`, `LinearEquiv.isMinimax_iff`, `Module.IsMinimax.of_surjective`, `Module.IsMinimax.of_injective`, `Module.IsMinimax.of_exact`: minimax modules and their closure under isomorphisms, quotients, submodules (over left Noetherian rings), and extensions.
- `Module.IsWeaklyLaskerian.of_surjective`, `Module.IsWeaklyLaskerian.of_exact`, `Module.IsWeaklyLaskerian.of_finite`, `Module.finite_associatedPrimes_of_isArtinian`, `Module.IsWeaklyLaskerian.of_isArtinian`, `Module.IsWeaklyLaskerian.of_isMinimax`: surjective and extension permanence of weakly Laskerian modules over commutative rings, and containment of Artinian, finitely generated Noetherian, and minimax modules.
- `IsFiniteLength.of_exact`: extension closure for finite-length modules along exact sequences.
- `ModuleCat.isFiniteProperty`, `ModuleCat.isArtinianProperty`, `ModuleCat.isMinimaxProperty`, `ModuleCat.isWeaklyLaskerianProperty`, `ModuleCat.supportDimLeProperty`, `ModuleCat.isFiniteLength_eq_inf`, `ModuleCat.isSerreClass_isFiniteLength`: `ObjectProperty (ModuleCat.{u} R)` realizations together with `CategoryTheory.ObjectProperty.IsSerreClass` closures and inclusion hierarchy.
- `CategoryTheory.ObjectProperty.prop_of_antitone_filtration`, `CategoryTheory.ObjectProperty.prop_of_monotone_filtration`: general finite-filtration criteria for Serre classes in an abelian category.
- Concrete separating witnesses over `ℤ` (`ZMod 2`, `ℤ`, `Rat.PruferGroup 2`, `ℤ × Rat.PruferGroup 2`, `ℕ →₀ ZMod 2`, `ℕ →₀ ℤ`, and `ℤ ⧸ Ideal.span {(2 : ℤ)}`), establishing strict inclusions across all Serre subcategories considered here.

**Literature-linked results**

- *theorem, exact match* — Proves Serre-subcategory closure (exact sequences) for minimax, weakly Laskerian, and finite-length modules, the strict inclusion chain over `ℤ` via `ℤ`, Prüfer `ℤ(2^∞)`, and `⨁ ℤ/2ℤ`. (9 declarations; Zöschinger 1986; Divaani-Aazar & Mafi 2006; Bahmanpour 2014)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Zöschinger 1986](https://doi.org/10.1016/0021-8693(86)90125-0), *Minimax-Moduln*; [Divaani-Aazar & Mafi 2006](https://doi.org/10.1080/00927870500387945), *Associated Primes of Local Cohomology Modules of Weakly Laskerian Modules*; [Bahmanpour 2014](https://doi.org/10.7146/math.scand.a-18002), *On the Category of Weakly Laskerian Cofinite Modules*


