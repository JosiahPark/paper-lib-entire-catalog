# Morita

Area `PaperLib.RingTheory.Morita` of DeepMind's PaperLib: 14 modules, 525 public theorems, 186 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bimodule` | 32 | Bimodule Realization (Morita II) and the Morita–Picard Autoequivalence Group (Morita III) |
| `BoundedFgDerived/Defs` | 41 | Derived Equivalence Levels and Bounded Finitely Generated Derived Categories |
| `Cogenerator` | 24 | Cogenerator Modules, Categorical Coseparators, and Injective Cogenerators |
| `Context/Defs` | 77 | Morita Pairings, Trace Ideals, Strictness, and Generalized Matrix Algebras |
| `Context/Examples` | 17 | Standard Endomorphism and Idempotent-Corner Morita Pairings |
| `Context/MoritaOne` | 50 | Bass's Morita I Theorem and Strict/Non-Strict `ℤ`-Witnesses |
| `FormalMatrix/Block` | 33 | Block Morita Decompositions, Triangular Embeddings, and Associativity Converse |
| `FormalMatrix/Defs` | 49 | Krylov--Tuganbaev Formal Matrix Rings of Arbitrary Finite Order |
| `FormalMatrix/Involution` | 19 | The Involution Property for Triangular, Morita Context, and Formal Matrix Rings |
| `HochschildInvariance` | 28 | Derived Morita Invariance of Algebraic Hochschild Cohomology |
| `Injective` | 35 | Injective Modules, Essential/Superfluous Submodules, and Envelopes under Morita Equivalence |
| `Invariants` | 64 | Categorical Centers, Commutative Rigidity, and Ring-Theoretic Morita Invariants |
| `Progenerator` | 40 | Progenerators, Full Matrix Corners, and Universe-Polymorphic Morita Theory |
| `TiltingComplex/Defs` | 16 | Tilting Realizations, Derived Morita Equivalence, and Abstract Tilting Equivalence |

### Bimodule Realization (Morita II) and the Morita–Picard Autoequivalence Group (Morita III)

`PaperLib.RingTheory.Morita.Bimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Bimodule.lean) · 32 public theorems · 36 definitions · 1,015 lines

This module develops the canonical bimodule representation of `R`-Morita equivalences and the group theory of Morita autoequivalences modulo natural isomorphism, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Canonical bimodules & Morita autoequivalences**: `MoritaEquivalence.FwdBimodule`, `MoritaEquivalence.InvBimodule`, `MoritaEquivalence.natIsoSetoid`, and `MoritaAut R A`.
2. **Morita II**: `MoritaEquivalence.homInvBimoduleEquiv` and `functorIsoHomInvBimodule` over `[CommSemiring R]`; `balancedTensorEquiv`, `functorIsoBalancedTensor`, `invBalancedTensorEquiv`, `inverseIsoBalancedTensor`, `fwdInvBalancedTensorEquiv`, and `invFwdBalancedTensorEquiv` over `[CommRing R]`.
3. **Morita III**: `MoritaAut.instGroup`, `MoritaAut.ofAlgEquivHom`, `MoritaEquivalence.instInvertibleFwdBimodule`, `MoritaEquivalence.ofInvertibleModule`, `MoritaAut.equivPic : MoritaAut R R ≃* CommRing.Pic R`, `Subsingleton (MoritaAut ℂ ℂ)`, and the order-`2` witness `MoritaAut.complexConjInt : MoritaAut ℤ ℂ` (`Nontrivial (MoritaAut ℤ ℂ)`).

**Main definitions**

- `MoritaEquivalence.FwdBimodule`, `MoritaEquivalence.InvBimodule`, `MoritaEquivalence.FwdBimodule.equiv`, `MoritaEquivalence.InvBimodule.equiv`, `MoritaEquivalence.FwdBimodule.rightActionHom`, `MoritaEquivalence.FwdBimodule.endAlgEquiv`, `MoritaEquivalence.InvBimodule.endAlgEquiv`: canonical `(B, A)`- and `(A, B)`-bimodules and endomorphism algebra identifications.
- `MoritaEquivalence.natIsoSetoid`, `MoritaAut`, `MoritaAut.mk`, `MoritaAut.ofAlgEquivHom`: natural-isomorphism quotient group of Morita autoequivalences and algebra-automorphism map.
- `MoritaEquivalence.homInvBimoduleEquiv`, `MoritaEquivalence.homInvBimoduleFunctor`, `MoritaEquivalence.functorIsoHomInvBimodule`: representable Hom realization `F(M) ≃ₗ[B] (e.InvBimodule →ₗ[A] M)`.
- `MoritaEquivalence.FwdBimodule.balancedTensorModule`, `MoritaEquivalence.balancedTensorEquiv`, `MoritaEquivalence.balancedTensorFunctor`, `MoritaEquivalence.functorIsoBalancedTensor`, `MoritaEquivalence.invBalancedTensorEquiv`, `MoritaEquivalence.inverseIsoBalancedTensor`, `MoritaEquivalence.fwdInvBalancedTensorEquiv`, `MoritaEquivalence.invFwdBalancedTensorEquiv`: balanced tensor realization `Q_e ⊗_A M ≃ₗ[B] F(M)` and bimodule cancellation isomorphisms.
- `MoritaEquivalence.ofInvertibleModule`, `MoritaAut.equivPic`: Morita–Picard isomorphism `MoritaAut R R ≃* CommRing.Pic R`.
- `Complex.conjIntAlgEquiv`, `MoritaAut.complexConjInt`: complex conjugation as an order-`2` `ℤ`-linear Morita autoequivalence of `ℂ`.

**Main results**

- `MoritaEquivalence.FwdBimodule.instIsProgenerator`: `e.FwdBimodule` is a left `B`-progenerator.
- `MoritaAut.instGroup`: `MoritaAut R A` forms a group under equivalence composition.
- `MoritaEquivalence.FwdBimodule.op_smul_eq_smul`, `MoritaEquivalence.instInvertibleFwdBimodule`: for `[CommRing R]` and `e : MoritaEquivalence R R R`, left and right `R`-actions on `e.FwdBimodule` agree and `e.FwdBimodule` is invertible.
- `MoritaAut.instSubsingletonComplex`, `MoritaAut.complexConjInt_sq`, `MoritaAut.complexConjInt_ne_one`, `MoritaAut.instNontrivialIntComplex`: sharpness of `R`-linearity comparing `MoritaAut ℂ ℂ` and `MoritaAut ℤ ℂ`.

**Sources**: [Morita 1958](https://openalex.org/W1602931685), *Duality for modules and its applications to the theory of rings with minimum condition*; [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Derived Equivalence Levels and Bounded Finitely Generated Derived Categories

`PaperLib.RingTheory.Morita.BoundedFgDerived.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/BoundedFgDerived/Defs.lean) · 41 public theorems · 14 definitions · 580 lines

This module defines the unbounded, bounded, and bounded finitely generated derived equivalence relations (`D(Mod-A)`, `D^b(Mod-A)`, `D^b_{fg}(Mod-A)`) using `PaperLib.Triangulated.LinearTriangulatedEquivalence`, the canonical embedding `K^b(proj-A) ⥤ D^b_{fg}(Mod-A)` over left Noetherian rings, and explicit separating witnesses between `D(Mod-A)`, `D^b(Mod-A)`, and `D^b_{fg}(Mod-A)`.

**Main declarations**

- `PaperLib.RingTheory.Morita.IsUnboundedDerivedEquivalent`, `PaperLib.RingTheory.Morita.IsBoundedDerivedEquivalent`, `PaperLib.RingTheory.Morita.isFgCohomology`, `PaperLib.RingTheory.Morita.isBoundedFgDerived`, `PaperLib.RingTheory.Morita.boundedProjectiveToBoundedFgDerived`, `PaperLib.RingTheory.Morita.boundedFgDerivedRegularObj`, `PaperLib.RingTheory.Morita.boundedFgDerivedRegularEndOpAlgEquiv`, `PaperLib.RingTheory.Morita.IsBoundedFgDerivedEquivalent`.
- `PaperLib.RingTheory.Morita.constCochainComplex`, `PaperLib.RingTheory.Morita.not_isBounded_constCochainComplex`, `PaperLib.RingTheory.Morita.not_isBoundedFgDerived_constCochainComplex`, `PaperLib.RingTheory.Morita.isBounded_single_finsupp_nat`, `PaperLib.RingTheory.Morita.not_isFgCohomology_single_finsupp_nat`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Cogenerator Modules, Categorical Coseparators, and Injective Cogenerators

`PaperLib.RingTheory.Morita.Cogenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Cogenerator.lean) · 24 public theorems · 2 definitions · 569 lines

This module develops the theory of cogenerator modules over arbitrary associative unital rings and commutative rings, matching the universe polymorphism of Mathlib's `Module.Injective` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Definition and elementwise characterizations (`PaperLib.Module.IsCogenerator`)**: a left `R`-module `E : Type v` over a ring `R : Type u` is a *cogenerator* if `Hom_R(-, E)` is faithful on `R`-linear maps (`PaperLib.Module.IsCogenerator.eq_of_forall_comp_eq`), equivalently if nonzero elements of arbitrary modules `M : Type v` are separated by `R`-linear maps into `E` (`PaperLib.Module.isCogenerator_iff_forall_ne_zero`, `PaperLib.Module.IsCogenerator.exists_apply_ne_zero`), and equivalently if `E` is a categorical coseparator in `ModuleCat.{v} R` (`PaperLib.ModuleCat.isCoseparator_iff_isCogenerator`).
2. **Submodule separation and permanence**: reflection of submodule inclusion and equality from kernels of linear maps into `E` (`PaperLib.Module.IsCogenerator.le_of_forall_le_ker`, `PaperLib.Module.IsCogenerator.submodule_eq_of_forall_le_ker`, `PaperLib.Module.IsCogenerator.eq_of_forall_le_ker_iff`), ascent along injective linear maps (`PaperLib.Module.IsCogenerator.of_injective`), linear isomorphism invariance (`PaperLib.LinearEquiv.isCogenerator_iff`), binary products (`PaperLib.Module.IsCogenerator.prod_left`, `PaperLib.Module.IsCogenerator.prod_right`), and indexed products (`PaperLib.Module.IsCogenerator.pi`).
3. **Exactness reflection, double-dual evaluation, and maximal-ideal criterion**: reflection of subsingletons, surjectivity, injectivity, and bijectivity by `Hom_R(-, E)` (`PaperLib.Module.IsCogenerator.subsingleton_of_subsingleton_hom`, `PaperLib.Module.IsCogenerator.subsingleton_hom_iff`, `PaperLib.Module.IsCogenerator.surjective_of_comp_eq_zero`, `PaperLib.Module.IsCogenerator.injective_of_forall_exists_comp`, `PaperLib.Module.IsCogenerator.bijective_of_lcomp_bijective`, `PaperLib.Module.IsCogenerator.bijective_lcomp_iff`), injectivity of double-dual evaluation (`PaperLib.Module.IsCogenerator.injective_apply`, `PaperLib.Module.isCogenerator_iff_injective_apply`, `PaperLib.Module.IsCogenerator.injective_apply_univ`), the maximal-ideal test `PaperLib.Module.isCogenerator_iff_forall_isMaximal` for injective cogenerators over commutative rings, and existence of an injective cogenerator over every ring (`PaperLib.Module.exists_injective_cogenerator`).
4. **Canonical witnesses and sharpness**: every division ring `K` is an injective cogenerator over itself (`PaperLib.Module.IsCogenerator.divisionRingSelf`), the rational circle `ℚ ⧸ (1 : Submodule ℤ ℚ)` is an injective cogenerator over `ℤ` (`PaperLib.Rat.injective_int_quotient_one`, `PaperLib.Rat.instIsCogeneratorIntQuotientOne`), whereas the regular module `ℤ` fails to cogenerate `ℤ`-modules (`PaperLib.Int.not_isCogenerator_self`).

**Main definitions**

- `PaperLib.Module.IsCogenerator`: left `R`-module `E : Type v` for which `Hom_R(-, E)` is faithful on `R`-linear maps between `R`-modules in `Type v`.

**Main results**

- `PaperLib.Module.isCogenerator_def`, `PaperLib.Module.isCogenerator_iff`, `PaperLib.Module.isCogenerator_iff_forall_ne_zero`, `PaperLib.Module.IsCogenerator.exists_apply_ne_zero`
- `PaperLib.Module.IsCogenerator.le_of_forall_le_ker`, `PaperLib.Module.IsCogenerator.submodule_eq_of_forall_le_ker`, `PaperLib.Module.IsCogenerator.eq_of_forall_le_ker_iff`
- `PaperLib.Module.IsCogenerator.of_injective`, `PaperLib.LinearEquiv.isCogenerator_iff`, `PaperLib.Module.IsCogenerator.prod_left`, `PaperLib.Module.IsCogenerator.prod_right`, `PaperLib.Module.IsCogenerator.pi`
- `PaperLib.Module.IsCogenerator.subsingleton_of_subsingleton_hom`, `PaperLib.Module.IsCogenerator.subsingleton_hom_iff`, `PaperLib.Module.IsCogenerator.surjective_of_comp_eq_zero`, `PaperLib.Module.IsCogenerator.injective_of_forall_exists_comp`, `PaperLib.Module.IsCogenerator.injective_apply`, `PaperLib.Module.isCogenerator_iff_injective_apply`, `PaperLib.Module.IsCogenerator.bijective_of_lcomp_bijective`, `PaperLib.Module.IsCogenerator.bijective_lcomp_iff`
- `PaperLib.Module.isCogenerator_iff_forall_isMaximal`, `PaperLib.Module.IsCogenerator.injective_apply_univ`, `PaperLib.ModuleCat.isCoseparator_iff_isCogenerator`, `PaperLib.Module.exists_injective_cogenerator`
- `PaperLib.Module.IsCogenerator.divisionRingSelf`, `PaperLib.Rat.injective_int_quotient_one`, `PaperLib.Rat.instIsCogeneratorIntQuotientOne`, `PaperLib.Int.not_isCogenerator_self`

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Morita Pairings, Trace Ideals, Strictness, and Generalized Matrix Algebras

`PaperLib.RingTheory.Morita.Context.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Context/Defs.lean) · 77 public theorems · 15 definitions · 590 lines

This module defines `R`-linear Morita pairings (`Algebra.MoritaPairing`), their dual pairings (`symm`), context trace two-sided ideals (`fstTraceIdeal`, `sndTraceIdeal`), strictness (`IsStrict`), and the generalized `2 × 2` Morita matrix algebra (`MatrixRing`) together with its diagonal idempotent corner `R`-algebra equivalences (`diagFstCornerAlgEquiv`, `diagSndCornerAlgEquiv`) and fullness criteria.

**Main declarations**

- `Algebra.MoritaPairing`, `Algebra.MoritaPairing.symm`
- `Algebra.MoritaPairing.fstTraceIdeal`, `Algebra.MoritaPairing.sndTraceIdeal`, `Algebra.MoritaPairing.mem_fstTraceIdeal_iff`, `Algebra.MoritaPairing.mem_sndTraceIdeal_iff`
- `Algebra.MoritaPairing.IsStrict`, `Algebra.MoritaPairing.isStrict_iff`, `Algebra.MoritaPairing.isStrict_iff_traceIdeal_eq_top`
- `Algebra.MoritaPairing.MatrixRing`, `Algebra.MoritaPairing.diagFst`, `Algebra.MoritaPairing.diagSnd`, `Algebra.MoritaPairing.MatrixRing.instRing`, `Algebra.MoritaPairing.MatrixRing.instAlgebra`
- `Algebra.MoritaPairing.diagFstCornerAlgEquiv`, `Algebra.MoritaPairing.diagSndCornerAlgEquiv`, `Algebra.MoritaPairing.span_diagFst_eq_top_iff`, `Algebra.MoritaPairing.span_diagSnd_eq_top_iff`, `Algebra.MoritaPairing.span_diagFst_eq_top_and_span_diagSnd_eq_top_iff_isStrict`

**Sources**: [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Standard Endomorphism and Idempotent-Corner Morita Pairings

`PaperLib.RingTheory.Morita.Context.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Context/Examples.lean) · 17 public theorems · 2 definitions · 352 lines

This module constructs the two fundamental examples of `R`-linear Morita pairings:

1. The standard endomorphism pairing `Algebra.MoritaPairing.ofModule R A P` between `A` and `(Module.End A P)ᵐᵒᵖ`, whose strictness characterizes left `A`-progenerators.
2. The idempotent-corner pairing `Algebra.MoritaPairing.ofIdempotent R he` between `A` and `he.Corner` (`e A e`), whose strictness characterizes full idempotents `TwoSidedIdeal.span {e} = ⊤`.

**Main declarations**

- `Algebra.MoritaPairing.ofModule`, `Algebra.MoritaPairing.asIdeal_fstTraceIdeal_ofModule`, `Algebra.MoritaPairing.one_mem_fstTraceIdeal_ofModule_iff`, `Algebra.MoritaPairing.one_mem_sndTraceIdeal_ofModule_iff`, `Algebra.MoritaPairing.isStrict_ofModule_iff`
- `Algebra.MoritaPairing.ofIdempotent`, `Algebra.MoritaPairing.one_mem_sndTraceIdeal_ofIdempotent`, `Algebra.MoritaPairing.sndTraceIdeal_ofIdempotent`, `Algebra.MoritaPairing.fstTraceIdeal_ofIdempotent`, `Algebra.MoritaPairing.isStrict_ofIdempotent_iff`

**Sources**: [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Bass's Morita I Theorem and Strict/Non-Strict `ℤ`-Witnesses

`PaperLib.RingTheory.Morita.Context.MoritaOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Context/MoritaOne.lean) · 50 public theorems · 27 definitions · 845 lines

This module proves Bass's Morita I theorem for `R`-linear Morita pairings (`Algebra.MoritaPairing`): progenerator properties on all four sides under strictness, balanced tensor equivalences `fstBalancedTensorEquiv` and `sndBalancedTensorEquiv`, dual bimodule equivalences `toLeftDualEquiv` and `toRightDualEquiv`, endomorphism `R`-algebra isomorphisms `rightEndAlgEquiv` and `leftEndAlgEquiv`, the representable `MoritaEquivalence` (`moritaEquivalence`), balanced-tensor Hom comparisons (`balancedTensorHomEquiv`, `sndBalancedTensorHomEquiv`), and `[Nontrivial]` strict and non-strict witnesses over `ℤ`.

**Main declarations**

- `Algebra.MoritaPairing.IsStrict.isProgenerator_left_fst`, `Algebra.MoritaPairing.IsStrict.isProgenerator_right_fst`, `Algebra.MoritaPairing.IsStrict.isProgenerator_left_snd`, `Algebra.MoritaPairing.IsStrict.isProgenerator_right_snd`
- `Algebra.MoritaPairing.fstBalancedTensorEquiv`, `Algebra.MoritaPairing.sndBalancedTensorEquiv`
- `Algebra.MoritaPairing.toLeftDualEquiv`, `Algebra.MoritaPairing.toRightDualEquiv`, `Algebra.MoritaPairing.rightEndAlgEquiv`, `Algebra.MoritaPairing.leftEndAlgEquiv`
- `Algebra.MoritaPairing.homP`, `Algebra.MoritaPairing.homQ`, `Algebra.MoritaPairing.moritaEquivalence`, `Algebra.MoritaPairing.isMoritaEquivalent`
- `Algebra.MoritaPairing.balancedTensorHomEquiv`, `Algebra.MoritaPairing.sndBalancedTensorHomEquiv`
- `Algebra.MoritaPairing.isStrict_ofModule_int_fin_two`, `Algebra.MoritaPairing.twoIntMoritaPairing`, `Algebra.MoritaPairing.not_isStrict_twoIntMoritaPairing`

**Sources**: [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Morita 1958](https://openalex.org/W1602931685), *Duality for modules and its applications to the theory of rings with minimum condition*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Block Morita Decompositions, Triangular Embeddings, and Associativity Converse

`PaperLib.RingTheory.Morita.FormalMatrix.Block` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/FormalMatrix/Block.lean) · 33 public theorems · 29 definitions · 1,482 lines

This module develops block decompositions and Morita context bridges for formal matrix rings:

- Empty, subsingleton, and unique index specializations (`Ring.FormalMatrix.instSubsingletonOfIsEmpty`, `Ring.FormalMatrix.subsingletonRingEquiv`, `Ring.FormalMatrix.uniqueRingEquiv`).
- Restrictions of formal matrix pairings along embeddings (`Ring.FormalMatrixPairing.restrict`) and diamond-free rectangular off-diagonal bimodules (`Ring.BlockBimodule`) with associative two-block Morita decompositions (`Ring.FormalMatrixPairing.sumMoritaPairing`, `Ring.FormalMatrix.sumRingEquiv`, `Ring.FormalMatrix.sumBijectiveRingEquiv`, `Ring.FormalMatrix.finSuccBlockRingEquiv`).
- Bridges embedding `FormalTriangular` and `Algebra.MoritaPairing.MatrixRing` into `FormalMatrix` and realizing `FormalTriangular` as a zero-pairing `MoritaPairing` (`Algebra.MoritaPairing.ofTriangular`, `Algebra.MoritaPairing.triangularMatrixRingEquiv`, `Ring.FormalMatrixPairing.ofTriangular`, `Ring.FormalMatrix.triangularRingEquiv`, `Ring.FormalMatrixPairing.ofMoritaPairing`, `Ring.FormalMatrix.moritaRingEquiv`).
- The associativity converse for `2 × 2` formal matrix multiplication (`Algebra.MoritaPairing.ofBlockMulAssoc`).

**Main declarations**

- `Ring.FormalMatrix.instSubsingletonOfIsEmpty`, `Ring.FormalMatrix.subsingletonRingEquiv`, `Ring.FormalMatrix.uniqueRingEquiv`.
- `Ring.FormalMatrixPairing.restrict`, `Ring.BlockBimodule`, `Ring.FormalMatrixPairing.sumMoritaPairing`, `Ring.FormalMatrix.sumRingEquiv`, `Ring.FormalMatrix.sumBijectiveRingEquiv`, `Ring.FormalMatrix.finSuccBlockRingEquiv`.
- `Algebra.MoritaPairing.ofTriangular`, `Algebra.MoritaPairing.triangularMatrixRingEquiv`, `Ring.FormalMatrixPairing.ofTriangular`, `Ring.FormalMatrix.triangularRingEquiv`, `Ring.FormalMatrixPairing.ofMoritaPairing`, `Ring.FormalMatrix.moritaRingEquiv`.
- `Algebra.MoritaPairing.blockMul`, `Algebra.MoritaPairing.ofBlockMulAssoc`.

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Krylov--Tuganbaev Formal Matrix Rings of Arbitrary Finite Order

`PaperLib.RingTheory.Morita.FormalMatrix.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/FormalMatrix/Defs.lean) · 49 public theorems · 9 definitions · 983 lines

This module defines Krylov--Tuganbaev formal matrix pairings `Ring.FormalMatrixPairing` over an arbitrary index type `ι`, the associated formal matrix rings `Ring.FormalMatrix` of arbitrary finite order (`[Fintype ι] [DecidableEq ι]`), their coordinatewise ring/module/algebra structures, their diagonal corner idempotents and corner ring isomorphisms, subsingleton/nontriviality criteria, reindexing equivalences, and canonical matrix and block-matrix formal matrix pairings.

**Main declarations**

- `Ring.FormalMatrixPairing`, `Ring.FormalMatrix`
- `Ring.FormalMatrix.instRing`, `Ring.FormalMatrix.instModule`, `Ring.FormalMatrix.instAlgebra`
- `Ring.FormalMatrix.diagIdem`, `Ring.FormalMatrix.isIdempotentElem_diagIdem`, `Ring.FormalMatrix.orthogonalIdempotents_diagIdem`, `Ring.FormalMatrix.completeOrthogonalIdempotents_diagIdem`, `Ring.FormalMatrix.diagIdem_mul_mul_diagIdem`, `Ring.FormalMatrix.diagCornerRingEquiv`
- `Ring.FormalMatrix.subsingleton_iff`, `Ring.FormalMatrix.nontrivial_iff`
- `Ring.FormalMatrixPairing.reindex`, `Ring.FormalMatrix.reindexRingEquiv`
- `Ring.FormalMatrixPairing.ofMatrix`, `Ring.FormalMatrix.matrixRingEquiv`, `Ring.FormalMatrixPairing.ofBlockMatrix`

**Sources**: [Krylov & Tuganbaev 2017](https://doi.org/10.1007/978-3-319-53907-2), *Formal Matrices*


### The Involution Property for Triangular, Morita Context, and Formal Matrix Rings

`PaperLib.RingTheory.Morita.FormalMatrix.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/FormalMatrix/Involution.lean) · 19 public theorems · 0 definitions · 469 lines

This module develops the theory of involution elements and the involution property (every element is a sum of a unit and an involution `v ^ 2 = 1`) for `2 × 2` formal triangular matrix rings (`FormalTriangular`), lower-triangular and general Morita context rings (`Algebra.MoritaPairing.MatrixRing`), Krylov--Tuganbaev formal matrix rings of arbitrary finite order (`Ring.FormalMatrix`), and ordinary finite matrix rings (`Matrix`).

**Main results**

- `PaperLib.FormalTriangular.isInvolutionElem_iff`, `PaperLib.FormalTriangular.isInvolutionElem_mk_iff`, `PaperLib.FormalTriangular.isInvolutionElem_fst`, `PaperLib.FormalTriangular.isInvolutionElem_snd`, `PaperLib.FormalTriangular.fst_smul_offDiag_of_isInvolutionElem`, `PaperLib.FormalTriangular.isInvolutionElem_diagInl`, `PaperLib.FormalTriangular.isInvolutionElem_diagInl_iff`: characterization and coordinate projections of involutions in `FormalTriangular A B M`.
- `PaperLib.FormalTriangular.hasInvolutionDecomp_iff`, `PaperLib.FormalTriangular.hasInvolutionProperty_iff`, `PaperLib.FormalTriangular.instHasInvolutionProperty`: elementwise involution-decomposition splitting and necessary-and-sufficient criterion for `FormalTriangular A B M` to have the involution property.
- `PaperLib.Algebra.MoritaPairing.hasInvolutionProperty_lowerTriangular_iff`, `PaperLib.Algebra.MoritaPairing.isInvolutionElem_diag`, `PaperLib.Algebra.MoritaPairing.isInvolutionElem_diag_iff`, `PaperLib.Algebra.MoritaPairing.isUnit_upperTriangular`, `PaperLib.Algebra.MoritaPairing.isUnit_lowerTriangular`, `PaperLib.Algebra.MoritaPairing.isUnit_of_isUnit_schurComplement`, `PaperLib.Algebra.MoritaPairing.hasInvolutionProperty_matrixRing`, `PaperLib.Algebra.MoritaPairing.instHasInvolutionPropertyMatrixRing`: triangular and Schur-complement unit criteria, lower-triangular involution property, and involution lifting for general `2 × 2` Morita context rings.
- `PaperLib.Ring.FormalMatrix.fin_hasInvolutionProperty`, `PaperLib.Ring.FormalMatrix.hasInvolutionProperty`, `PaperLib.Ring.FormalMatrix.instHasInvolutionProperty`: induction on finite order establishing the involution property for formal matrix rings whenever all diagonal rings have the involution property.
- `PaperLib.Matrix.hasInvolutionProperty`, `PaperLib.Matrix.instHasInvolutionProperty`: specialization to full matrix rings `Matrix ι ι A` over a finite index type `ι`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### Derived Morita Invariance of Algebraic Hochschild Cohomology

`PaperLib.RingTheory.Morita.HochschildInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/HochschildInvariance.lean) · 28 public theorems · 5 definitions · 525 lines

Flags: **1 megatheorem** (stated, not proved) · 12 results depend on megatheorems

This module establishes the derived Morita invariance of algebraic Hochschild cohomology `PaperLib.HochschildCohomology.BimoduleCohomology R A A n` (`HHⁿ(A, A)`):

1. **Degree-zero invariance and isomorphism/commutative base cases (standard Lean axioms)**: combining Rickard's center invariance (`Z(A) ≃ₐ[R] Z(B)`) with `BimoduleCohomology.zeroEquiv : HH⁰(A, A) ≃ₗ[R] Z(A)` yields `HH⁰(A, A) ≃ₗ[R] HH⁰(B, B)` for arbitrary derived Morita equivalent `R`-algebras without `R`-projectivity assumptions, while `R`-algebra isomorphisms and commutative derived Morita equivalences preserve `HHⁿ` in all degrees under standard Lean axioms.
2. **Commutative `HH¹`, base-ring vanishing, and dual-number sharpness (standard Lean axioms)**: for commutative `R`-algebras `A`, `innerDerivations R A = ⊥` and `HH¹(A, A) ≃ₗ[R] Der_R(A)`. In particular `HH¹(R, R)` is subsingleton, whereas for `DualNumber K = K[ε]/(ε²)` over a field `K` we prove `finrank_K HH¹(K[ε], K[ε]) = 1` when `(2 : K) ≠ 0` and `2` when `(2 : K) = 0`, showing that dropping `IsDerivedMoritaEquivalent` breaks invariance of both `HH⁰` and `HH¹` dimensions even for finite-dimensional commutative projective `K`-algebras.
3. **Rickard–Keller derived invariance of `HHⁿ` (`megatheorem` and corollaries)**: `rickard_derivedInvariant_hochschildBimoduleCohomology` records the published theorem of Rickard (1991, Proposition 2.5 and Theorem 3.3) and Keller (1994, Section 4) that derived Morita equivalent `R`-projective associative `R`-algebras satisfy `HHⁿ(A, A) ≃ₗ[R] HHⁿ(B, B)` in every degree `n`, with `@[megatheorem_corollary]` transfers over fields, Morita equivalences, matrix algebras, and `D(Mod)`, `D^b(Mod)`, and `D^b_{fg}(Mod)` equivalences.

**Megatheorems (literature results taken as axioms)**

- `rickard_derivedInvariant_hochschildBimoduleCohomology` — Rickard–Keller Derived Invariance of Algebraic Hochschild Cohomology [Rickard 1991; Keller 1994; Zimmermann 2014]

**Main results**

- Proved under standard Lean axioms (`PaperLib.HochschildCohomology`): `nonempty_bimoduleCohomology_zero_equiv_of_isDerivedMoritaEquivalent`, `isDerivedMoritaEquivalent_and_bimoduleCohomology_equiv_of_algEquiv`, `nonempty_bimoduleCohomology_equiv_of_isDerivedMoritaEquivalent_commRing`, `BimoduleCohomology.oneEquivDerOfCommRing`, `subsingleton_bimoduleCohomology_self_one`, `finrank_bimoduleCohomology_dualNumber_one_of_two_ne_zero`, `finrank_bimoduleCohomology_dualNumber_one_of_two_eq_zero`, `not_isDerivedMoritaEquivalent_self_dualNumber`.
- Canonical `megatheorem`: `PaperLib.HochschildCohomology.rickard_derivedInvariant_hochschildBimoduleCohomology`.
- `@[megatheorem_corollary]` transfers (`PaperLib.HochschildCohomology`): `nonempty_bimoduleCohomology_equiv_of_isDerivedMoritaEquivalent_field`, `finrank_bimoduleCohomology_eq_of_isDerivedMoritaEquivalent`, `nonempty_bimoduleCohomology_equiv_of_isUnboundedDerivedEquivalent`, `nonempty_bimoduleCohomology_equiv_of_isBoundedDerivedEquivalent`, `nonempty_bimoduleCohomology_equiv_of_isBoundedFgDerivedEquivalent`, `finrank_bimoduleCohomology_eq_of_isBoundedFgDerivedEquivalent`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rickard 1991](https://doi.org/10.1112/jlms/s2-43.1.37), *Derived Equivalences as Derived Functors*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*


### Injective Modules, Essential/Superfluous Submodules, and Envelopes under Morita Equivalence

`PaperLib.RingTheory.Morita.Injective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Injective.lean) · 35 public theorems · 0 definitions · 723 lines

Equivalences `E : ModuleCat.{v} A ≌ ModuleCat.{v'} B` between left module categories preserve and reflect injective modules (`Module.Injective`), Baer modules (`Module.Baer`), injective and surjective linear maps, and the lattice operations `map`, `comap`, `range`, and `ker` under `E.submoduleOrderIso`. Consequently they preserve and reflect essential submodules (`TauCeti.IsEssential`), superfluous submodules (`TauCeti.IsSuperfluous`), injective envelopes (`TauCeti.IsInjectiveEnvelope`), projective covers (`TauCeti.IsProjectiveCover`), categorical essential monomorphisms and epimorphisms (`TauCeti.IsEssentialMono`, `TauCeti.IsEssentialEpi`), and left self-injectivity (`Module.Injective A A`).

**Main results**

- `CategoryTheory.Equivalence.injective_functor_obj_iff`, `CategoryTheory.Equivalence.baer_functor_obj_iff`, `CategoryTheory.Equivalence.injective_functor_map_iff`, `CategoryTheory.Equivalence.surjective_functor_map_iff`: transport of injective and Baer modules and of injective/surjective linear maps across module-category equivalences.
- `CategoryTheory.Equivalence.submoduleOrderIso_map`, `CategoryTheory.Equivalence.submoduleOrderIso_comap`, `CategoryTheory.Equivalence.submoduleOrderIso_range`, `CategoryTheory.Equivalence.submoduleOrderIso_ker`: compatibility of `E.submoduleOrderIso` with submodule images, preimages, ranges, and kernels.
- `CategoryTheory.Equivalence.isEssential_submoduleOrderIso_iff`, `CategoryTheory.Equivalence.isSuperfluous_submoduleOrderIso_iff`, `CategoryTheory.Equivalence.isEssential_range_functor_map_iff`, `CategoryTheory.Equivalence.isSuperfluous_ker_functor_map_iff`: invariance of essential and superfluous submodules.
- `CategoryTheory.Equivalence.isInjectiveEnvelope_functor_map_iff`, `CategoryTheory.Equivalence.isProjectiveCover_functor_map_iff`, `CategoryTheory.Equivalence.isEssentialMono_functor_map_iff`, `CategoryTheory.Equivalence.isEssentialEpi_functor_map_iff`, `ModuleCat.isInjectiveEnvelope_iff_injective_and_isEssentialMono`, `CategoryTheory.Equivalence.moduleInjective_self_iff`: invariance of injective envelopes, projective covers, categorical essential morphisms, and left self-injectivity.
- `MoritaEquivalence.injective_functor_obj_iff`, `MoritaEquivalence.baer_functor_obj_iff`, `MoritaEquivalence.projective_functor_obj_iff`, `MoritaEquivalence.injective_functor_map_iff`, `MoritaEquivalence.surjective_functor_map_iff`, `MoritaEquivalence.isEssential_submoduleOrderIso_iff`, `MoritaEquivalence.isSuperfluous_submoduleOrderIso_iff`, `MoritaEquivalence.isInjectiveEnvelope_functor_map_iff`, `MoritaEquivalence.isProjectiveCover_functor_map_iff`, `MoritaEquivalence.isEssentialMono_functor_map_iff`, `MoritaEquivalence.isEssentialEpi_functor_map_iff`, `MoritaEquivalence.moduleInjective_self_iff`, `IsMoritaEquivalent.moduleInjective_self_iff`: `MoritaEquivalence` and `IsMoritaEquivalent` specializations.
- `Matrix.not_nonempty_ringEquiv_rat_fin_two`, `Matrix.moduleInjective_matrix_fin_two_rat`, `Matrix.morita_injective_witness_rat_fin_two`, `Matrix.morita_injective_witness_int_fin_two`: concrete `Matrix (Fin 2) (Fin 2) ℚ` and `Matrix (Fin 2) (Fin 2) ℤ` witnesses.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Categorical Centers, Commutative Rigidity, and Ring-Theoretic Morita Invariants

`PaperLib.RingTheory.Morita.Invariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Invariants.lean) · 64 public theorems · 15 definitions · 959 lines

For any `R`-linear preadditive category `C` over a commutative semiring `R`, the categorical center `CategoryTheory.CatCenter C` (`End (𝟭 C)`) carries a canonical commutative `R`-algebra structure (`CategoryTheory.CatCenter.instAlgebra`) preserved by `R`-linear equivalences of categories (`CategoryTheory.Equivalence.catCenterAlgEquiv`). When `A` is a `v`-small `R`-algebra, central scalar multiplication and evaluation at `1` on `Shrink.{v} A` identify `Subalgebra.center R A` with `CatCenter (ModuleCat.{v} A)` as `R`-algebras (`ModuleCat.subalgebraCenterAlgEquiv`), yielding canonical center isomorphisms (`MoritaEquivalence.subalgebraCenterAlgEquiv`) and commutative Morita rigidity (`MoritaEquivalence.commAlgEquiv`, `isMoritaEquivalent_iff_nonempty_algEquiv_of_commRing`).

**Main declarations**

- `CategoryTheory.CatCenter.instAlgebra`, `CategoryTheory.CatCenter.algebraMap_app`, `CategoryTheory.Equivalence.catCenterAlgEquiv`.
- `ModuleCat.subringCenterRingEquiv`, `ModuleCat.subalgebraCenterAlgEquiv`, `CategoryTheory.Equivalence.subringCenterRingEquiv`, `MoritaEquivalence.subalgebraCenterAlgEquiv`, `MoritaEquivalence.subringCenterRingEquiv`.
- `MoritaEquivalence.commAlgEquiv`, `isMoritaEquivalent_iff_nonempty_algEquiv_of_commRing`, `CategoryTheory.Equivalence.commRingEquiv`, `ModuleCat.nonempty_equivalence_iff_nonempty_ringEquiv`.
- `CategoryTheory.Equivalence.isSimpleModule_functor_obj_iff`, `CategoryTheory.Equivalence.isSemisimpleModule_functor_obj_iff`, `CategoryTheory.Equivalence.isNoetherian_functor_obj_iff`, `CategoryTheory.Equivalence.isArtinian_functor_obj_iff`, `CategoryTheory.Equivalence.indecomposable_functor_obj_iff_invariants`, `CategoryTheory.Equivalence.isIndecomposableModule_functor_obj_iff`, `CategoryTheory.Equivalence.moduleEndRingEquiv`, `CategoryTheory.Equivalence.isLocalRing_moduleEnd_functor_obj_iff`, `CategoryTheory.Equivalence.faithfulSMul_functor_obj_iff`.
- `MoritaEquivalence.isSemisimpleRing_iff`, `IsMoritaEquivalent.isSemisimpleRing_iff`, `MoritaEquivalence.isNoetherianRing_iff`, `IsMoritaEquivalent.isNoetherianRing_iff`, `MoritaEquivalence.isArtinianRing_iff`, `IsMoritaEquivalent.isArtinianRing_iff`, `MoritaEquivalence.isLeftPrimitiveRing_iff`, `IsMoritaEquivalent.isLeftPrimitiveRing_iff`, `MoritaEquivalence.twoSidedIdealOrderIso_jacobson_bot`, `MoritaEquivalence.jacobson_eq_bot_iff`, `IsMoritaEquivalent.jacobson_eq_bot_iff`.
- `Matrix.morita_invariant_witness_int_fin_two`, `upperTriangularTwoRat`, `centerUpperTriangularTwoRatAlgEquiv`, `jacobson_upperTriangularTwoRat_ne_bot`, `not_isSemisimpleRing_upperTriangularTwoRat`, `not_isMoritaEquivalent_upperTriangularTwoRat_rat`, `morita_separation_witness_upperTriangularTwoRat`.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*


### Progenerators, Full Matrix Corners, and Universe-Polymorphic Morita Theory

`PaperLib.RingTheory.Morita.Progenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/Progenerator.lean) · 40 public theorems · 18 definitions · 911 lines

This module establishes the equivalence between generators and categorical separators in `ModuleCat`, proves invariance of progenerators under equivalences of module categories and explicit universe lowering for finitely generated projective modules, proves the four-way progenerator and full-matrix-corner characterization of `R`-Morita equivalence over any `[CommSemiring R]`, and deduces unrestricted universe-polymorphic transitivity and opposite-algebra symmetry together with cross-universe and non-full idempotent witnesses.

**Main declarations**

- `CategoryTheory.Equivalence.isSeparator_functor_obj_iff`, `ModuleCat.isSeparator_iff_isGenerator`, `CategoryTheory.Equivalence.isGenerator_functor_obj_iff`, `CategoryTheory.Equivalence.isProgenerator_functor_obj_iff`
- `Module.Projective.ringUniverseModel`, `Module.Projective.ringUniverseModelEquiv`, `Module.Projective.ringUniverseModelEndAlgEquiv`
- `ModuleCat.instLinearToMatrixModCat`, `MoritaEquivalence.matrix`, `IsIdempotentElem.cornerAlgEquiv`, `LinearMap.endAlgEquivCorner`
- `MoritaEquivalence.ofMatrixCorner`, `MoritaEquivalence.ofProgeneratorEndOp`, `isMoritaEquivalent_tfae`, `isMoritaEquivalent_iff_exists_progenerator_endOp`, `isMoritaEquivalent_iff_exists_full_matrix_corner`
- `MoritaEquivalence.transUniv`, `IsMoritaEquivalent.trans_univ`, `MoritaEquivalence.op`, `IsMoritaEquivalent.op_iff`, `Int.not_isMoritaEquivalent_corner_fst_prod`

**Sources**: [Morita 1958](https://openalex.org/W1602931685), *Duality for modules and its applications to the theory of rings with minimum condition*; [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Tilting Realizations, Derived Morita Equivalence, and Abstract Tilting Equivalence

`PaperLib.RingTheory.Morita.TiltingComplex.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Morita/TiltingComplex/Defs.lean) · 16 public theorems · 14 definitions · 455 lines

We introduce the degree-zero tilting generator `T[0]` in `K^b(add(T))`, tilting realizations `PaperLib.RingTheory.Morita.TiltingRealization`, `R`-linear derived Morita equivalences `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence` and `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent` over an arbitrary commutative semiring `R`, and prove the abstract Rickard–Keller tilting realization theorem identifying `K^b(proj-(End T)ᵐᵒᵖ)` and `Perf((End T)ᵐᵒᵖ)` with `thick_C(T)` (and with `C` whenever `T` is tilting).

**Main declarations**

- `PaperLib.RingTheory.Morita.additiveClosureSingleZeroObj`, `PaperLib.RingTheory.Morita.isPretilting_additiveClosureSingleZero`, `PaperLib.RingTheory.Morita.isClassicalTriangulatedGenerator_additiveClosureSingleZero`, `PaperLib.RingTheory.Morita.isTilting_additiveClosureSingleZero`: the degree-zero tilting generator `T[0]` in `K^b(add(T))`.
- `PaperLib.RingTheory.Morita.TiltingRealization`, `PaperLib.RingTheory.Morita.TiltingRealization.endRingEquiv`, `PaperLib.RingTheory.Morita.TiltingRealization.endAlgEquiv`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent`, `PaperLib.RingTheory.Morita.isDerivedMoritaEquivalent_iff`: tilting realizations and `R`-linear derived Morita equivalences across arbitrary universes.
- `PaperLib.RingTheory.Morita.TiltingRealization.isShiftedHomBijective_singleZero`, `PaperLib.RingTheory.Morita.TiltingRealization.fullyFaithful`, `PaperLib.RingTheory.Morita.TiltingRealization.essImage_eq_triangEnvelope`, `PaperLib.RingTheory.Morita.TiltingRealization.equivTriangEnvelope`, `PaperLib.RingTheory.Morita.TiltingRealization.boundedProjectiveEquivTriangEnvelope`, `PaperLib.RingTheory.Morita.TiltingRealization.perfectEquivTriangEnvelope`, `PaperLib.RingTheory.Morita.TiltingRealization.isEquivalence`, `PaperLib.RingTheory.Morita.TiltingRealization.toEquivalence`, `PaperLib.RingTheory.Morita.TiltingRealization.equivBoundedProjective`, `PaperLib.RingTheory.Morita.TiltingRealization.equivPerfect`: abstract Rickard–Keller tilting realization theorem.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Beilinson 1978](https://doi.org/10.1007/bf01681436), *Coherent sheaves on Pⁿ and problems of linear algebra*


