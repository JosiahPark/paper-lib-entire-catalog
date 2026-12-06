# Adjoin

Area `PaperLib.RingTheory.Adjoin` of DeepMind's PaperLib: 5 modules, 239 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 32 | Scalar Extension of Subalgebras and Base Change of Algebra Generation |
| `Directed` | 30 | Compactness, Finitary Exhaustion, and Directed Colimits of Subalgebras |
| `GradedLaurentAut` | 97 | Graded Automorphisms of the Two-Variable Laurent Algebra `k[x±¹, u±¹]` |
| `Laurent` | 41 | Laurent Evaluation Ranges, Unit-Inverse Subalgebras, and Transcendental Laurent Presentations |
| `Unit` | 39 | Integral Units, Inverse Membership Equivalences, and Artinian Unit Criteria |

### Scalar Extension of Subalgebras and Base Change of Algebra Generation

`PaperLib.RingTheory.Adjoin.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Adjoin/BaseChange.lean) · 32 public theorems · 4 definitions · 702 lines

Given a commutative semiring `R`, a commutative `R`-algebra `B`, and an associative unital `R`-algebra `A`, Mathlib defines the scalar-extended subalgebra `C.baseChange B` of an `R`-subalgebra `C ≤ A` inside `B ⊗[R] A` as the range of `id_B ⊗ C.val : B ⊗[R] C →ₐ[B] B ⊗[R] A`, and `TauCeti.RingTheory.TensorProduct.Maps` identifies its underlying `B`-submodule via `Subalgebra.toSubmodule_baseChange`. This module develops the lattice, functorial, scalar-tower, generation, finite-generation, and flatness calculus of `Subalgebra.baseChange`:

1. **Generator presentation, Galois connection, bounds, naturality, and scalar towers**: `C.baseChange B` coincides with `Algebra.adjoin B (((1 : B) ⊗ₜ[R] ·) '' C)` and forms the left adjoint of preimage along `Algebra.TensorProduct.includeRight`, yielding monotonicity, bottom and top preservation, naturality along ambient `R`-algebra homomorphisms `f : A →ₐ[R] A'`, and transitivity along scalar towers `R → B → B'` for both noncommutative `A` (via `TauCeti.Algebra.TensorProduct.baseChangeTowerAlgEquiv`) and commutative `A` (via `Algebra.TensorProduct.cancelBaseChange`), packaged as `Subalgebra.cancelBaseChangeSubalgebraEquiv`.
2. **Commutation with `Algebra.adjoin`, finite generation, and arbitrary suprema**: `(Algebra.adjoin R s).baseChange B = Algebra.adjoin B (((1 : B) ⊗ₜ[R] ·) '' s)`, preserving finite generation (`Subalgebra.FG.baseChange`) and commuting with binary, indexed, and set suprema (`Subalgebra.baseChange_sup`, `Subalgebra.baseChange_iSup`, `Subalgebra.baseChange_sSup`).
3. **Flat base change of subalgebras and binary intersections, with non-flat failure**: when `B` is `R`-flat, `B ⊗[R] C` maps isomorphically onto `C.baseChange B` (`Subalgebra.flatBaseChangeAlgEquiv`), and over commutative rings `R` and `B` and a ring `A`, scalar extension commutes with binary intersections of submodules (`Submodule.baseChange_inf_of_flat`) and subalgebras (`Subalgebra.baseChange_inf_of_flat`). Over `R = ℤ`, `B = ZMod 2`, and `A = TrivSqZeroExt ℤ (ℤ × ℤ)`, explicit monogenic subalgebras witness strict containment `(C₁ ⊓ C₂).baseChange (ZMod 2) < C₁.baseChange (ZMod 2) ⊓ C₂.baseChange (ZMod 2)`, contrasted with nontrivial flat equality witnesses over `ℚ`.

**Main declarations**

- `Subalgebra.one_tmul_mem_baseChange`, `Subalgebra.baseChange_eq_adjoin_one_tmul`, `Subalgebra.baseChange_le_iff_le_comap`, `Subalgebra.baseChange_gc`: pure-tensor generator description and Galois connection for `Subalgebra.baseChange`.
- `Subalgebra.baseChange_top`, `Subalgebra.map_lTensor_baseChange` (alongside re-exported `Subalgebra.baseChange_mono` and `Subalgebra.baseChange_bot`): monotonicity, extremal bounds, and ambient naturality.
- `Subalgebra.map_baseChangeTowerAlgEquiv_baseChange`, `Subalgebra.map_cancelBaseChange_baseChange`, `Subalgebra.cancelBaseChangeSubalgebraEquiv`, `Subalgebra.cancelBaseChangeSubalgebraEquiv_def`, `Subalgebra.cancelBaseChangeSubalgebraEquiv_apply`, `Subalgebra.cancelBaseChangeSubalgebraEquiv_symm_apply`, `Subalgebra.cancelBaseChangeSubalgebraEquiv_eq_cancelBaseChange`: transitivity of `Subalgebra.baseChange` in scalar towers `R → B → B'`.
- `Algebra.baseChange_adjoin`, `Algebra.baseChange_adjoin_singleton`, `Subalgebra.FG.baseChange`, `Subalgebra.baseChange_sup`, `Subalgebra.baseChange_iSup`, `Subalgebra.baseChange_sSup`, `Subalgebra.baseChange_inf_le`: commutation with subalgebra generation, finite generation, and suprema, plus unconditional binary-infimum containment.
- `Subalgebra.flatBaseChangeAlgEquiv`, `Subalgebra.flatBaseChangeAlgEquiv_def`, `Subalgebra.coe_flatBaseChangeAlgEquiv_tmul`, `Subalgebra.flatBaseChangeAlgEquiv_symm_tmul`, `Submodule.baseChange_inf_of_flat`, `Subalgebra.baseChange_inf_of_flat`: flat `B`-algebra isomorphism `B ⊗[R] C ≃ₐ[B] C.baseChange B` and flat commutation with binary intersections.
- `TrivSqZeroExt.adjoin_inr_one_zero_inf_adjoin_inr_one_two_eq_bot`, `TrivSqZeroExt.baseChange_zmod_two_adjoin_inr_one_zero_inf_eq_bot`, `TrivSqZeroExt.one_tmul_inr_one_zero_mem_baseChange_zmod_two_inf`, `TrivSqZeroExt.one_tmul_inr_one_zero_notMem_baseChange_zmod_two_inf`, `TrivSqZeroExt.baseChange_zmod_two_adjoin_inr_inf_lt`, `Subalgebra.exists_baseChange_inf_lt_zmod_two`, `TrivSqZeroExt.baseChange_rat_adjoin_inr_inf_eq_bot`, `Subalgebra.exists_flat_baseChange_inf_rat`: non-flat counterexample over `ℤ` and `ZMod 2` in `TrivSqZeroExt ℤ (ℤ × ℤ)` and nontrivial positive flat witnesses over `ℤ` and `ℚ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Compactness, Finitary Exhaustion, and Directed Colimits of Subalgebras

`PaperLib.RingTheory.Adjoin.Directed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Adjoin/Directed.lean) · 30 public theorems · 3 definitions · 548 lines

For a commutative semiring $R$ and an associative unital $R$-algebra $A$ (not assumed commutative), this module establishes the finitary support formulas for subalgebra generation (`Algebra.adjoin`), proves that finitely generated $R$-subalgebras (`Subalgebra.FG`) coincide with the compact elements of the complete lattice `Subalgebra R A`, equips `Subalgebra R A` with its algebraic (`IsCompactlyGenerated`) lattice structure, characterizes the ascending chain condition on `Subalgebra R A` by universal finite generation with explicit separation witnesses over $\mathbb{Q}[X_n : n \in \mathbb{N}]$, and constructs the canonical $R$-algebra isomorphism from the directed colimit of finitely generated $R$-subalgebras onto $A$.

**Main declarations**

- `Algebra.biSup_adjoin_singleton`, `Algebra.adjoin_eq_biSup_finset`, `Subalgebra.eq_biSup_finset`, `Subalgebra.iSup_adjoin_finset_eq_top`: singleton and finite-subset supremum decompositions of generated and arbitrary subalgebras.
- `Algebra.mem_adjoin_iff_exists_finset`, `Algebra.exists_finset_of_mem_adjoin`, `Subalgebra.mem_iSup_iff_exists_finset`, `Subalgebra.exists_finset_of_mem_iSup`, `Algebra.exists_finset_subset_and_subset_adjoin`, `Algebra.exists_finset_subset_and_adjoin_le`: finitary support characterizations of membership in `Algebra.adjoin R s` and indexed suprema, plus simultaneous finite-subset descent.
- `Algebra.isCompactElement_adjoin_singleton`, `Algebra.isCompactElement_adjoin_finset`, `Algebra.isCompactElement_adjoin_of_finite`, `Subalgebra.FG.isCompactElement`, `Subalgebra.fg_iff_isCompactElement`, `Subalgebra.instIsCompactlyGenerated`, `Subalgebra.forall_fg_iff_wellFoundedGT`: compactness of finitely generated subalgebras, compact generation of `Subalgebra R A`, and the ascending chain condition equivalence.
- `Subalgebra.fg_adjoin_X_zero_rat`, `Subalgebra.isCompactElement_adjoin_X_zero_rat`, `Subalgebra.not_fg_top_mvPolynomial_nat_rat`, `Subalgebra.not_isCompactElement_top_mvPolynomial_nat_rat`: nontrivial positive and negative separation witnesses in $\mathbb{Q}[X_n : n \in \mathbb{N}]$.
- `Subalgebra.FG.instOrderBot`, `Subalgebra.FG.instSemilatticeSup`, `Subalgebra.FG.instInhabited`, `Subalgebra.FG.directedSystem`, `Subalgebra.FG.directLimitToAlg`, `Subalgebra.FG.directLimitAlgEquiv`, `Subalgebra.FG.directLimitAlgEquiv_symm_X_rat`: directed poset structure on `{C : Subalgebra R A // C.FG}`, its directed system of $R$-algebras, and the canonical $R$-algebra isomorphism $\varinjlim_{C} C \simeq_{\text{$R$-alg}} A$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [El Bashir 2006](https://doi.org/10.1007/s10468-006-9030-5), *Covers and Directed Colimits*


### Graded Automorphisms of the Two-Variable Laurent Algebra `k[x±¹, u±¹]`

`PaperLib.RingTheory.Adjoin.GradedLaurentAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Adjoin/GradedLaurentAut.lean) · 97 public theorems · 31 definitions · 1,068 lines

Given a commutative ring `k`, we model `k[x±¹, u±¹]` as `GradedLaurentTwo k := AddMonoidAlgebra k (ℤ × ℤ)` (`deg varX = 0`, `deg varU = 2`), construct `upperSignShearSubgroup ≤ GL (Fin 2) ℤ`, prove `gradedAutGroup k ≃* (kˣ × kˣ) ⋊ upperSignShearSubgroup` over any integral domain `k` via `TauCeti`'s `AddMonoidAlgebra.unitsEquiv`, and establish `shearAlgEquiv`, the degree-`2` unit torsor, and `stabilizerVarU k ≃* (LaurentPolynomial k ≃ₐ[k] LaurentPolynomial k)`.

**Main declarations**

- `LaurentPolynomial.GradedLaurentTwo`, `LaurentPolynomial.varX`, `LaurentPolynomial.varU`, `LaurentPolynomial.unitX`, `LaurentPolynomial.unitU`, `LaurentPolynomial.monomial`, `LaurentPolynomial.gradedLaurentTwoGrading`, `LaurentPolynomial.IsGradedAlgEquiv`, `LaurentPolynomial.gradedAutGroup`: two-variable Laurent algebra, grading, and graded `Aut`.
- `Matrix.upperSignShearGL`, `Matrix.upperSignShearSubgroup`, `Matrix.upperSignShearUnipotent`, `Matrix.upperSignShearReflection`, `Matrix.upperSignShearInvolution`: sign-shear matrix subgroup.
- `LaurentPolynomial.gradedLaurentAut`, `LaurentPolynomial.gradedAutGroupMulEquiv`, `LaurentPolynomial.shearAlgEquiv`, `LaurentPolynomial.degTwoUnit_existsUnique_degZeroUnit_mul`, `LaurentPolynomial.stabilizerVarUMulEquiv`: graded automorphisms, `(kˣ)² ⋊ H` classification, shears, degree-`2` unit torsor, `varU`-stabilizer, and concrete witnesses over `ℚ`.

**Sources**: [Swan 1968](https://doi.org/10.1007/bfb0080281), *Algebraic K-theory*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Laurent Evaluation Ranges, Unit-Inverse Subalgebras, and Transcendental Laurent Presentations

`PaperLib.RingTheory.Adjoin.Laurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Adjoin/Laurent.lean) · 41 public theorems · 4 definitions · 651 lines

Given a commutative semiring `R`, an associative unital `R`-algebra `A` (not assumed commutative), and a unit `u : Aˣ`, `TauCeti.laurentEval u : R[T;T⁻¹] →ₐ[R] A` evaluates Laurent polynomials at `u` by sending `T ↦ u` and `T⁻¹ ↦ u⁻¹`. This module identifies the range of `TauCeti.laurentEval u` with the two-generator subalgebra `Algebra.adjoin R {(u : A), ((u⁻¹ : Aˣ) : A)}`, equips that subalgebra with canonical commutative algebra instances free of typeclass diamonds, establishes the noncommutative additive submodule splitting `R⟨x, y⟩ = R⟨x⟩ + R⟨y⟩` for any two-sided inverse pair `x * y = 1`, `y * x = 1` together with the universal generation-rank bound `≤ 2` and homomorphism transport, and proves that over a commutative ring `R` a transcendental unit `u : Aˣ` induces a canonical `R`-algebra isomorphism `R[T;T⁻¹] ≃ₐ[R] R⟨u, u⁻¹⟩`, universal unit-evaluation maps into arbitrary associative `R`-algebras, and transfer of `IsDomain` and `UniqueFactorizationMonoid` structures.

**Main declarations**

- `LaurentPolynomial.adjoin_T_inv_eq_top`: the Laurent polynomial algebra `R[T;T⁻¹]` is generated over `R` by `{T 1, T (-1)}`.
- `LaurentPolynomial.range_laurentEval`, `Algebra.adjoin_unit_inv_eq_range_laurentEval`, `Units.zpow_mem_adjoin_unit_inv`, `LaurentPolynomial.laurentEval_mem_adjoin_unit_inv`, `Algebra.mem_adjoin_unit_inv_iff_exists_laurentEval`: the range of `TauCeti.laurentEval u` equals `Algebra.adjoin R {(u : A), ((u⁻¹ : Aˣ) : A)}`, giving `ℤ`-power closure and Laurent polynomial surjectivity onto `R⟨u, u⁻¹⟩`.
- `Algebra.instIsMulCommutativeAdjoinUnitInv`, `Algebra.instCommSemiringAdjoinUnitInv`, `Algebra.instCommRingAdjoinUnitInv`: canonical commutative algebra instances on `↥(Algebra.adjoin R {(u : A), ((u⁻¹ : Aˣ) : A)})` for associative `A`.
- `Algebra.toSubmodule_adjoin_pair_eq_sup_of_mul_eq_one`, `Units.toSubmodule_adjoin_unit_inv_eq_sup`, `Algebra.genRank_adjoin_pair_le_two`, `AlgHom.map_adjoin_unit_inv`: noncommutative additive splitting `R⟨x, y⟩ = R⟨x⟩ ⊔ R⟨y⟩` as `R`-submodules for two-sided inverses, generation-rank bound `≤ 2`, and transport of `R⟨u, u⁻¹⟩` along `R`-algebra homomorphisms.
- `LaurentPolynomial.laurentEval_injective_of_transcendental`, `LaurentPolynomial.algEquivAdjoinUnitInv`: injectivity of `TauCeti.laurentEval u` for a transcendental unit `u : Aˣ` (without commutativity of `A`) and the canonical `R`-algebra isomorphism `R[T;T⁻¹] ≃ₐ[R] R⟨u, u⁻¹⟩`.
- `Algebra.adjoin.evalUnitOfTranscendental`, `Algebra.adjoin.evalUnitOfTranscendental_unique`, `Algebra.adjoin.algHomUnitEquivOfTranscendental`: universal `R`-algebra homomorphism `R⟨u, u⁻¹⟩ →ₐ[R] B` sending `u ↦ v` for any unit `v : Bˣ` in an arbitrary `R`-algebra `B`, and the natural equivalence `(R⟨u, u⁻¹⟩ →ₐ[R] B) ≃ Bˣ`.
- `Transcendental.isDomain_adjoin_unit_inv`, `Transcendental.uniqueFactorizationMonoid_adjoin_unit_inv`, `Transcendental.inv_notMem_adjoin_singleton`: transfer of `IsDomain` and `UniqueFactorizationMonoid` from `R` to `R⟨u, u⁻¹⟩`, non-membership `u⁻¹ ∉ R⟨u⟩` over nontrivial `R`, and concrete examples `LaurentPolynomial.transcendental_genericUnit`, `Matrix.diagonalGenericUnit`, and `Matrix.transcendental_diagonalGenericUnit` in `Matrix (Fin 2) (Fin 2) ℚ[T;T⁻¹]`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Integral Units, Inverse Membership Equivalences, and Artinian Unit Criteria

`PaperLib.RingTheory.Adjoin.Unit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Adjoin/Unit.lean) · 39 public theorems · 3 definitions · 560 lines

For a commutative ring $R$, an associative unital $R$-algebra $A$ (not assumed commutative), and a unit $u \in A^\times$, this module characterizes when the inverse $u^{-1}$ belongs to the monogenic $R$-subalgebra $R[u] := R\langle \{u\} \rangle$, extends `TauCeti.RingTheory.Adjoin.Unit` (`Units.inv_mem_adjoin`) to the full bidirectional equivalence over Artinian commutative rings, establishes the field criterion for monogenic subalgebras generated by units over fields, and provides explicit arithmetic, matrix, and Laurent-polynomial witnesses separating the general and Artinian regimes.

**Main declarations**

- `Units.inv_mem_adjoin_of_isIntegral_inv`, `Units.isIntegral_inv_of_inv_mem_adjoin`, `Units.inv_mem_adjoin_iff_isIntegral_inv`, `Units.adjoin_eq_adjoin_unit_inv_iff_inv_mem`, `Units.adjoin_eq_adjoin_unit_inv_iff_isIntegral_inv`, `Units.isUnit_adjoin_self_iff_inv_mem`, `Units.isUnit_adjoin_self_iff_isIntegral_inv`, `Units.inv_mem_adjoin_tfae`, `Units.mem_adjoin_inv_iff_isIntegral`, `Units.adjoin_eq_adjoin_inv_iff`: four-way equivalence characterizing $u^{-1} \in R[u]$ via integrality of $u^{-1}$ over $R$, together with dual and symmetric corollaries.
- `Units.isIntegral_iff_isIntegral_inv`, `Units.inv_mem_adjoin_iff_isIntegral`, `Units.mem_adjoin_inv_iff_inv_mem_adjoin`, `Units.artinian_adjoin_tfae`, `Units.adjoin_eq_adjoin_inv_of_isIntegral`, `Units.adjoin_eq_adjoin_unit_inv_of_isIntegral`, `Units.moduleFinite_adjoin_of_isIntegral`, `Units.isArtinianRing_adjoin_of_isIntegral`: bidirectional integrality and inverse-membership equivalences over Artinian commutative rings $K$, plus module-finiteness and Artinianity of $K[u] = K[u^{-1}] = K\langle u, u^{-1} \rangle$.
- `Units.isField_adjoin_iff_isIntegral`, `Units.isField_adjoin_iff_isAlgebraic`, `Units.isField_adjoin_divisionRing_iff_isIntegral`: field criteria for $K[u]$ when $K$ is a field and $K[u]$ is a domain (in particular when $A$ is a division ring).
- `Units.ratTwoUnit`, `Units.ratHalfUnit`, `Units.isIntegral_int_ratTwoUnit`, `Units.inv_ratTwoUnit_notMem_adjoin_int`, `Units.not_isIntegral_int_inv_ratTwoUnit`, `Units.inv_ratHalfUnit_mem_adjoin_int`, `Units.not_isIntegral_int_ratHalfUnit`, `Units.zmodFourShearUnit`, `Units.isIntegral_zmodFourShearUnit`, `Units.val_inv_zmodFourShearUnit_eq`, `Units.inv_zmodFourShearUnit_mem_adjoin`, `Units.genericUnit_inv_notMem_adjoin_rat`: concrete nontrivial separation witnesses over $\mathbb{Z} \subset \mathbb{Q}$, $M_2(\mathbb{Z}/4\mathbb{Z})$, and $\mathbb{Q}[T, T^{-1}]$.

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


