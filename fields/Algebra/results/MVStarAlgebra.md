# MV Star Algebra

Area `PaperLib.Algebra.MVStarAlgebra` of DeepMind's PaperLib: 7 modules, 951 public theorems, 206 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 168 | MV*-Algebras, Orthogonal-Pair Bridge with MV-Algebras, and Symmetric Interval Models |
| `Completeness` | 71 | MV*-Algebra Terms, Subdirect Representation, and Equational Standard Completeness |
| `QuasiMVStar` | 230 | Quasi-MV* Algebras, Regular Subalgebras, Congruences, and Canonical Decomposition |
| `QuasiTermEquiv` | 39 | Mutual Term Equivalence Between Quasi-MV* Algebras and Quasi-Wajsberg* Algebras |
| `QuasiWajsbergStar` | 212 | Quasi-Wajsberg* Algebras |
| `TermEquiv` | 54 | Term Equivalence Between MV*-Algebras and Wajsberg* Algebras |
| `WajsbergStar` | 177 | Wajsberg* Algebras, the Standard Real Model, and Syntactic Terms |

### MV*-Algebras, Orthogonal-Pair Bridge with MV-Algebras, and Symmetric Interval Models

`PaperLib.Algebra.MVStarAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/Basic.lean) · 168 public theorems · 28 definitions · 1,488 lines

This module formalizes Lewin–Sagastume–Mikenberg's MV*-algebras (`MVStarAlgebra`), axiomatizing truncated arithmetic on $[-1, 1]$ with dedicated operation names (`msAdd`, `msNeg`, `msZero`, `msOne`) to avoid typeclass diamonds on `Set.Icc`, `Prod`, `Pi`, and `ℝ`.

**Main declarations**

- `MVStarAlgebra`, `MVStarAlgebra.ext_inst`, `MVStarAlgebra.ofInjective`, `MVStarAlgebra.posPart`, `MVStarAlgebra.negPart`, `MVStarAlgebra.msSup`, `MVStarAlgebra.msInf`, `MVStarAlgebra.msLe`.
- Core calculus: `MVStarAlgebra.posPart_add_negPart`, `MVStarAlgebra.msLe_refl`, `MVStarAlgebra.msLe_antisymm`, `MVStarAlgebra.msLe_trans`, `MVStarAlgebra.msLe_one`, `MVStarAlgebra.neg_one_msLe`, `MVStarAlgebra.msAdd_mono`, `MVStarAlgebra.msNeg_msLe_msNeg_iff`, `MVStarAlgebra.msLe_iff_zero_msLe_neg_add`, `MVStarAlgebra.zero_msLe_iff_posPart_eq`, `MVStarAlgebra.msLe_zero_iff_negPart_eq`, `MVStarAlgebra.zero_msLe_iff_negPart_eq_zero`, `MVStarAlgebra.posSet_eq_range_posPart`, `MVStarAlgebra.negSet_eq_range_negPart`, `MVStarAlgebra.posPart_add_of_pos`.
- Bridge with `MVAlgebra`: `MVStarPosCone`, `MVStarPosCone.instMVAlgebra`, `MVStarOrthogonalPair`, `MVStarOrthogonalPair.instMVStarAlgebra`, `MVHom.mapOrthogonalPair`, `MVHom.mapOrthogonalPair_injective`, `MVStarAlgebra.equivOrthogonalPairPosCone`.
- Morphisms, subalgebras, and products: `MVStarHom`, `MVStarEquiv`, `MVStarSubalgebra`, `Prod.instMVStarAlgebra`, `Pi.instMVStarAlgebra`, `ULift.instMVStarAlgebra`.
- Interval models & witnesses: `MVStarAlgebra.instMVStarAlgebraSymmIcc`, `MVStarOrthogonalPair.equivSymmInterval`, `StandardMVStar`, and `[Nontrivial]` witnesses.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*; [Giuntini, Ledda & Paoli 2007](https://doi.org/10.1007/s11225-007-9079-0), *Expanding Quasi-MV Algebras by a Quantum Operator*


### MV*-Algebra Terms, Subdirect Representation, and Equational Standard Completeness

`PaperLib.Algebra.MVStarAlgebra.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/Completeness.lean) · 71 public theorems · 16 definitions · 708 lines

This module introduces syntactic terms (`MVStarTerm`) in the language `(⊕, -, 0, 1)` of Lewin–Sagastume–Massey MV*-algebras, proves subdirect representation and separation of every `MVStarAlgebra` into symmetric intervals `[-u, u]` of nontrivial totally ordered abelian groups, and establishes the Lewin–Sagastume–Massey equational standard completeness theorem via piecewise-linear Fourier–Motzkin transfer over `ℚ`.

**Main declarations**

- `MVStarAlgebra.instFactZeroLeOneRat`, `ULift.mvStarHomUp`, `ULift.mvStarHomDown`: rational unit fact `Fact ((0 : ℚ) ≤ 1)` and universe-lifting MV*-homomorphisms.
- `MVStarTerm`, `posPart`, `negPart`, `sup`, `inf`, `iterNeg`, `evalOps`, `eval`, `bind`, `map`: first-order MV*-term syntax, raw operation evaluator (reusable by quasi-MV*-algebras), evaluation, substitution, and renaming with complete `@[simp, grind =]` APIs.
- `MVStarHom.map_eval`, `MVStarEquiv.map_eval`: morphism compatibility with term evaluation.
- `MVStarAlgebra.exists_subdirect_symmIcc_embedding`, `MVStarAlgebra.exists_totalAddCommGroup_hom_ne`, `MVStarTerm.exists_totalAddCommGroup_symmIcc_eval_ne`: subdirect representation and separation into symmetric intervals `Set.Icc (-u) u` of nontrivial totally ordered abelian groups.
- `MVStarTerm.eval_eq_tfae`, `forall_eval_eq_iff_symmIcc`, `forall_eval_eq_iff_standardMVStar`, `forall_eval_eq_iff_ratStandardMVStar`: 4-way universe-polymorphic `List.TFAE` standard completeness theorem and iff corollaries, plus witnesses `forall_eval_add_neg_eq_zero`, `forall_eval_posPart_add_negPart`, and `not_forall_eval_add_assoc`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Anderson & Feil 1988](https://doi.org/10.1007/978-94-009-2871-8), *Lattice-Ordered Groups*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*; [Mundici 1986](https://doi.org/10.1016/0022-1236(86)90015-7), *Interpretation of AF C*-algebras in Łukasiewicz sentential calculus*


### Quasi-MV* Algebras, Regular Subalgebras, Congruences, and Canonical Decomposition

`PaperLib.Algebra.MVStarAlgebra.QuasiMVStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/QuasiMVStar.lean) · 230 public theorems · 54 definitions · 1,311 lines

Formalizes Jiang–Chen's quasi-MV* algebras (`QuasiMVStarAlgebra`), the variety `QMV*` of algebras `(A, ⊕, -, ⁺, ⁻, 0, 1)` of type `⟨2, 1, 1, 1, 0, 0⟩` obeying `(QMV*1)`–`(QMV*14)`, using dedicated operation names (`qmvAdd`, `qmvNeg`, `qmvPos`, `qmvNegPart`, `qmvZero`, `qmvOne`) to avoid typeclass diamonds on `Set.Icc`, `Prod`, `Pi`, `ULift`, and `ℝ`.

**Main declarations**

- `QuasiMVStarAlgebra`, `ext_inst`, `ofInjective`, `ofFlat`.
- Derived ops & calculus: `qmvSup`, `qmvInf`, `qmvLe`, `IsRegular`, `regularSet`, `IsRegularAlgebra`, `IsFlat`, `qmvSup_self`, `qmvAdd_zero_right`, `qmvAdd_zero_left`, `qmvAdd_qmvZero_idem`, `qmvZero_qmvAdd`, `isRegular_qmvAdd`, `isRegular_qmvZero`, `isRegular_qmvOne`, `isRegular_neg_iff`, `qmvLe_refl`, `qmvLe_trans`, `qmvAdd_zero_eq_iff`, `isFlat_iff_qmvAdd_eq_zero`, `isFlat_iff_qmvAdd_zero_eq_zero`, `isFlat_iff_regular_eq_zero`.
- Regular subalgebra & `MVStarAlgebra` bridges: `MVStarAlgebra.toQuasiMVStarAlgebra`, `RegularSubalgebra`, `instMVStarAlgebraRegularSubalgebra`, `toMVStarAlgebraOfIsRegularAlgebra`, `regProjHom`, `regInclHom`.
- Morphisms, subalgebras, products, terms: `QuasiMVStarHom`, `QuasiMVStarEquiv`, `QuasiMVStarSubalgebra`, `Prod.instQuasiMVStarAlgebra`, `Pi.instQuasiMVStarAlgebra`, `ULift.instQuasiMVStarAlgebra`, `QuasiMVStarTerm`, `QuasiMVStarHom.map_eval`.
- Congruences, quotients, and `μ`/`τ` decomposition: `QuasiMVStarCon`, `Quotient`, `instQuasiMVStarAlgebraQuotient`, `mkHom`, `ker`, `liftHom`, `muCon`, `tauCon`, `muCon_iff_add_zero_eq`, `muCon_inf_tauCon`, `isRegularAlgebra_muQuotient`, `muQuotientMVStarAlgebra`, `muQuotientEquivRegular`, `muQuotientMVStarEquivRegular`, `isFlat_tauQuotient`, `subdirectEmbedHom`, `subdirectEmbedHom_injective`.
- Witnesses: `StandardMVStar`, `FlatStrongInt`, `FlatNonStrongInt`, diamond checks.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Giuntini, Ledda & Paoli 2007](https://doi.org/10.1007/s11225-007-9079-0), *Expanding Quasi-MV Algebras by a Quantum Operator*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*


### Mutual Term Equivalence Between Quasi-MV* Algebras and Quasi-Wajsberg* Algebras

`PaperLib.Algebra.MVStarAlgebra.QuasiTermEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/QuasiTermEquiv.lean) · 39 public theorems · 11 definitions · 565 lines

Formalizes Cai–Jiang–Chen's two-sided term equivalence between the varieties `QMV*` (`QuasiMVStarAlgebra`) and `QW*` (`QuasiWajsbergStarAlgebra`), together with the induced functorial bijections on homomorphisms, isomorphisms, subalgebras, and congruences, compatibility with the regular `MVStarAlgebra` ↔ `WajsbergStarAlgebra` equivalence and canonical `μ`/`τ` congruences, and coincidence on the standard real interval model `Set.Icc (-1 : ℝ) 1` and flat integer models.

**Main declarations**

- `QuasiMVStarAlgebra.toQuasiWajsbergStarAlgebra`: forward translation `f(A)` turning `(A, ⊕, -, ⁺, ⁻, 0, 1)` into `(A, →, ¬, ⁺, ⁻, 1)` via `x → y := (-x) ⊕ y` and `¬x := -x`, retaining `⁺`, `⁻`, `1`, with `@[simp, grind =]` coordinate and preservation lemmas (`qwsImp`, `qwsNeg`, `qwsPos`, `qwsNegPart`, `qwsOne`, `qwsZero`, `qwsSup`, `qwsInf`, `IsRegular`, `qwsLe`, `IsRegularAlgebra`, `IsFlat`).
- `QuasiWajsbergStarAlgebra.toQuasiMVStarAlgebra`: backward translation `g(W)` turning `(W, →, ¬, ⁺, ⁻, 1)` into `(W, ⊕, -, ⁺, ⁻, 0, 1)` via `0 := 1 → 1` (`= x → x`), `x ⊕ y := (¬x) → y`, and `-x := ¬x`, retaining `⁺`, `⁻`, `1`, with `@[simp, grind =]` coordinate and preservation lemmas (`qmvAdd`, `qmvNeg`, `qmvPos`, `qmvNegPart`, `qmvZero`, `qmvOne`, `qmvSup`, `qmvInf`, `IsRegular`, `qmvLe`, `IsRegularAlgebra`, `IsFlat`).
- `QuasiMVStarAlgebra.toQuasiMVStarAlgebra_toQuasiWajsbergStarAlgebra`, `QuasiWajsbergStarAlgebra.toQuasiWajsbergStarAlgebra_toQuasiMVStarAlgebra`, `quasiMVStarAlgebraEquivQuasiWajsbergStarAlgebra`: mutually inverse round-trip identities `gf(A) = A` and `fg(W) = W` and bundled equivalence `QuasiMVStarAlgebra A ≃ QuasiWajsbergStarAlgebra A`.
- `MVStarAlgebra.toQuasiWajsbergStarAlgebra_eq`, `WajsbergStarAlgebra.toQuasiMVStarAlgebra_eq`: commutation of the quasi-level and regular-level term equivalences.
- `QuasiMVStarHom.equivQuasiWajsbergStarHom`, `QuasiWajsbergStarHom.equivQuasiMVStarHom`, `QuasiMVStarEquiv.equivQuasiWajsbergStarEquiv`, `QuasiWajsbergStarEquiv.equivQuasiMVStarEquiv`, `QuasiMVStarSubalgebra.equivQuasiWajsbergStarSubalgebra`, `QuasiWajsbergStarCon.equivQuasiMVStarCon`: canonical bijections on homomorphisms, isomorphisms, subalgebras, and congruences, preserving `muCon` and `tauCon`.
- `StandardMVStar.toQuasiWajsbergStarAlgebra_eq`, `StandardWajsbergStar.toQuasiMVStarAlgebra_eq`, `FlatStrongInt.equivFlatStrongWSInt`, `FlatNonStrongInt.equivFlatNonStrongWSInt`: exact instance and isomorphism agreement on `[Nontrivial]` regular and flat models.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Giuntini, Ledda & Paoli 2007](https://doi.org/10.1007/s11225-007-9079-0), *Expanding Quasi-MV Algebras by a Quantum Operator*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*


### Quasi-Wajsberg* Algebras

`PaperLib.Algebra.MVStarAlgebra.QuasiWajsbergStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/QuasiWajsbergStar.lean) · 212 public theorems · 56 definitions · 1,480 lines

Formalizes Cai–Jiang–Chen's quasi-Wajsberg* algebras (`QuasiWajsbergStarAlgebra`), the variety `QW*` of algebras `(W, →, ¬, ⁺, ⁻, 1)` of type `⟨2, 1, 1, 1, 0⟩` obeying `(QW*1)`–`(QW*12)` with dedicated operation names (`qwsImp`, `qwsNeg`, `qwsPos`, `qwsNegPart`, `qwsOne`), together with their equational calculus, regular subalgebra `R(W)`, morphisms, subalgebras, products, syntactic terms, congruences (`μ` and `τ`), and regular/flat models.

**Main declarations**

- `QuasiWajsbergStarAlgebra`, `QuasiWajsbergStarAlgebra.ext_inst`, `QuasiWajsbergStarAlgebra.ofInjective`, `QuasiWajsbergStarAlgebra.ofFlat`.
- Derived operations & calculus: `qwsZero`, `qwsSup`, `qwsInf`, `qwsLe`, `IsRegular`, `regularSet`, `IsRegularAlgebra`, `IsFlat`, `IsDesignated`, `qwsNeg_qwsImp_comm`, `qwsImp_qwsNeg_comm`, `qwsImp_self_eq`, `qwsImp_self`, `qwsImp_self_qwsNeg_qwsImp`, `qwsZero_qwsImp_idem`, `isRegular_qwsImp`, `isRegular_qwsNeg_qwsImp`, `isRegular_qwsOne`, `isRegular_qwsZero`, `isRegular_neg_iff`, `qwsZero_qwsImp_eq_iff`, `qwsImp_eq_zero_of_isFlat`, `isFlat_iff_qwsImp_eq_zero`.
- Regular subalgebra & bridges: `WajsbergStarAlgebra.toQuasiWajsbergStarAlgebra`, `RegularSubalgebra`, `instWajsbergStarAlgebraRegularSubalgebra`, `toWajsbergStarAlgebraOfIsRegularAlgebra`, `regProjHom`, `regInclHom`.
- Morphisms, subalgebras, products: `QuasiWajsbergStarHom`, `QuasiWajsbergStarEquiv`, `QuasiWajsbergStarSubalgebra`, `Prod`/`Pi`/`ULift` instances.
- Syntactic terms: `QuasiWajsbergStarTerm`, `QuasiWajsbergStarTerm.eval`, `QuasiWajsbergStarTerm.bind`, `QuasiWajsbergStarTerm.map`, `QuasiWajsbergStarHom.map_eval`, `WajsbergStarTerm.evalQuasi`, `QuasiWajsbergStarHom.map_evalQuasi`.
- Congruences & `μ`/`τ` decomposition: `QuasiWajsbergStarCon`, `Quotient`, `mkHom`, `liftHom`, `ker`, `muCon`, `tauCon`, `muCon_inf_tauCon`, `muQuotientEquivRegular`, `muQuotientWajsbergStarEquivRegular`, `subdirectEmbedHom`, `subdirectEmbedHom_injective`.
- `[Nontrivial]` witnesses & diamond checks: `StandardWajsbergStar`, `FlatStrongWSInt`, `FlatNonStrongWSInt`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Jiang & Chen 2022](https://doi.org/10.1007/s00500-022-07223-4), *Quasi-MV* algebras: a generalization of MV*-algebras*; [Giuntini, Ledda & Paoli 2007](https://doi.org/10.1007/s11225-007-9079-0), *Expanding Quasi-MV Algebras by a Quantum Operator*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*


### Term Equivalence Between MV*-Algebras and Wajsberg* Algebras

`PaperLib.Algebra.MVStarAlgebra.TermEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/TermEquiv.lean) · 54 public theorems · 7 definitions · 675 lines

This module establishes the exact mutually inverse term equivalence between Lewin–Sagastume–Mikenberg's MV*-algebras (`MVStarAlgebra`) and Wajsberg* algebras (`WajsbergStarAlgebra`), together with the induced bijections on homomorphisms (`MVStarHom` ↔ `WajsbergStarHom`) and isomorphisms (`MVStarEquiv` ↔ `WajsbergStarEquiv`), coincidence on the standard real interval model `Set.Icc (-1 : ℝ) 1`, and complementary transported order and designation lemmas for arbitrary `WajsbergStarAlgebra` instances.

**Main declarations**

- `MVStarAlgebra.toWajsbergStarAlgebra`: forward translation `(B, ⊕, -, 0, 1) ↦ (B, →, ¬, 1)` with `x → y := (-x) ⊕ y`, plus `@[simp, grind =]` coordinate formulas for `wsImp`, `wsNeg`, `wsOne`, `wsZero`, `posPart`, `negPart`, `wsSup`, `wsLe`, and `IsDesignated`.
- `WajsbergStarAlgebra.toMVStarAlgebra`: backward translation `(M, →, ¬, 1) ↦ (M, ⊕, -, 0, 1)` with `x ⊕ y := (¬x) → y` and `0 := 1 → 1`, plus `@[simp, grind =]` coordinate formulas for `msAdd`, `msNeg`, `msZero`, `msOne`, `posPart`, `negPart`, `msSup`, and `msLe`.
- `MVStarAlgebra.toMVStarAlgebra_toWajsbergStarAlgebra`, `WajsbergStarAlgebra.toWajsbergStarAlgebra_toMVStarAlgebra`, `mvStarAlgebraEquivWajsbergStarAlgebra`: mutually inverse round-trip identities and bundled instance equivalence `MVStarAlgebra A ≃ WajsbergStarAlgebra A`.
- `MVStarHom.equivWajsbergStarHom`, `WajsbergStarHom.equivMVStarHom`, `MVStarEquiv.equivWajsbergStarEquiv`, `WajsbergStarEquiv.equivMVStarEquiv`: canonical functorial bijections on homomorphisms and isomorphisms.
- `StandardMVStar.toWajsbergStarAlgebra_eq`, `StandardWajsbergStar.toMVStarAlgebra_eq`: exact instance agreement on `Set.Icc (-1 : ℝ) 1`.
- Complementary transported `WajsbergStarAlgebra` lemmas (disjoint from `ChangStarLogic`): `posPart_idem`, `negPart_idem`, `isDesignated_iff_negPart_eq_zero`, `wsLe_zero_iff_negPart_eq`, `wsImp_mono`, `wsImp_self_posPart`, `wsImp_negPart_self`, `wsImp_self_negPart`, `not_isDesignated_wsNeg_one_of_nontrivial`, `wsOne_ne_wsZero_of_nontrivial`.
- Positive and negative `[Nontrivial]` witnesses on `Set.Icc (-1 : ℝ) 1`.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Jiang & Chen 2022](https://doi.org/10.1007/s00500-022-07223-4), *Quasi-MV* algebras: a generalization of MV*-algebras*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*


### Wajsberg* Algebras, the Standard Real Model, and Syntactic Terms

`PaperLib.Algebra.MVStarAlgebra.WajsbergStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MVStarAlgebra/WajsbergStar.lean) · 177 public theorems · 34 definitions · 1,117 lines

This module introduces Wajsberg* algebras (`WajsbergStarAlgebra`), the `(→, ¬, 1)` algebraic signature term-equivalent to Chang's `MV*`-algebras, independently of `MVStarAlgebra.Basic`. It develops the equational and join-semilattice calculus from `(W*1)`–`(W*11)`, homomorphisms (`WajsbergStarHom`) and isomorphisms (`WajsbergStarEquiv`), `Prod`, `Pi`, and `ULift` instances, the real model `StandardWajsbergStar := Set.Icc (-1 : ℝ) 1`, and the term algebra `WajsbergStarTerm V` with semantic consequence `WajsbergStarTerm.SemConsequence`.

**Main declarations**

- `WajsbergStarAlgebra`, `WajsbergStarAlgebra.ext_inst`: typeclass obeying `(W*1)`–`(W*11)`.
- `WajsbergStarAlgebra.wsZero`, `posPart`, `negPart`, `wsSup`, `wsLe`, `IsDesignated`: derived operations, partial order, and designated elements.
- `WajsbergStarHom`, `WajsbergStarEquiv`, `Prod.instWajsbergStarAlgebra`, `Pi.instWajsbergStarAlgebra`, `ULift.instWajsbergStarAlgebra`.
- `StandardWajsbergStar`, `StandardWajsbergStar.instWajsbergStarAlgebra`: canonical instance on `Set.Icc (-1 : ℝ) 1` where `IsDesignated x ↔ 0 ≤ (x : ℝ)`.
- `WajsbergStarTerm`, `evalOps`, `eval`, `bind`, `map`, `SemConsequence`: terms, substitution, evaluation, semantic consequence, and nontrivial positive/negative witnesses.

**Sources**: [Blyth 2005](https://doi.org/10.1007/b139095), *Lattices and Ordered Algebraic Structures*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Jiang & Chen 2022](https://doi.org/10.1007/s00500-022-07223-4), *Quasi-MV* algebras: a generalization of MV*-algebras*; [Martínez 1990](https://doi.org/10.1007/bf00401552), *The Priestley duality for Wajsberg algebras*; [Chang 1959](https://doi.org/10.1090/s0002-9947-1959-0122718-1), *A new proof of the completeness of the Łukasiewicz axioms*


