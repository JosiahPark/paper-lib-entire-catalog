# Leavitt Path Algebra

Area `PaperLib.Algebra.LeavittPathAlgebra` of DeepMind's PaperLib: 7 modules, 342 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic/BaseChange` | 17 | Functorial Ring Change and Universal Scalar Extension for Leavitt Path Algebras |
| `Basic/Family` | 25 | Cuntz--Krieger Families and Algebraic Consequences |
| `Basic/Paths` | 46 | Real and Ghost Paths, CK1 Contraction, and Ghost-Monomial Spanning |
| `Basic/Universal` | 57 | Quotient Presentation and Universal Property of Leavitt Path Algebras |
| `Examples` | 78 | Discrete, Laurent, Matrix, and Leavitt Module Models of Leavitt Path Algebras |
| `Grading` | 51 | The Canonical `ℤ`-Grading and Homogeneous Structure of Leavitt Path Algebras |
| `Involution` | 68 | Canonical Path-Reversal Involution and `⋆`-Algebra Universal Property of Leavitt Path Algebras |

### Functorial Ring Change and Universal Scalar Extension for Leavitt Path Algebras

`PaperLib.Algebra.LeavittPathAlgebra.Basic.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Basic/BaseChange.lean) · 17 public theorems · 7 definitions · 241 lines

For a quiver `E` with finite vertex set (permitting arbitrary, possibly infinite arrow sets and infinite emitters), this module establishes functorial coefficient ring change `TauCeti.LeavittPathAlgebra.mapRingHom` / `TauCeti.LeavittPathAlgebra.mapRingEquiv` along any ring homomorphism `f : R →+* S` between commutative rings, and constructs the canonical universal scalar-extension `S`-algebra isomorphism `TauCeti.LeavittPathAlgebra.scalarExtensionEquiv : S ⊗[R] leavittPathAlgebra R E ≃ₐ[S] leavittPathAlgebra S E` for any commutative `R`-algebra `S`.

**Main declarations**

- `TauCeti.LeavittPathAlgebra.mapRingHom`, `TauCeti.LeavittPathAlgebra.mapRingHom_unique`, `TauCeti.LeavittPathAlgebra.mapRingHom_id`, `TauCeti.LeavittPathAlgebra.mapRingHom_comp`, `TauCeti.LeavittPathAlgebra.mapRingEquiv`: functorial ring change along `R →+* S`.
- `TauCeti.LeavittPathAlgebra.scalarExtensionEquiv`: canonical `S`-algebra isomorphism `S ⊗[R] leavittPathAlgebra R E ≃ₐ[S] leavittPathAlgebra S E`.

**Literature-linked results**

- *theorem, exact match* — Uniqueness and functoriality of coefficient ring change and explicit action of the base-change equivalence. (3 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Cuntz--Krieger Families and Algebraic Consequences

`PaperLib.Algebra.LeavittPathAlgebra.Basic.Family` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Basic/Family.lean) · 25 public theorems · 6 definitions · 283 lines

For a quiver `E` with finite vertex set (permitting arbitrary, possibly infinite arrow types and infinite emitters) and a unital semiring `A`, this module defines Cuntz--Krieger `E`-families `TauCeti.CuntzKriegerFamily E A`, establishes their basic algebraic consequences (corner orthogonality, partial-isometry absorption, range idempotents, positive and reversed path evaluation, ring-homomorphism pushforward, and completeness of the vertex idempotents), and provides nontrivial positive and negative witnesses on `Quiver.DisjointTwoLoopsQuiver`.

**Main declarations**

- `TauCeti.CuntzKriegerFamily`, `TauCeti.CuntzKriegerFamily.ext_data`, `TauCeti.CuntzKriegerFamily.completeOrthogonalIdempotents`: Cuntz--Krieger `E`-families in unital semirings and completeness of their vertex idempotents.
- `TauCeti.CuntzKriegerFamily.realArrow_mul_ghostArrow_of_source_ne`, `TauCeti.CuntzKriegerFamily.realArrow_mul_ghostArrow_mul_realArrow`, `TauCeti.CuntzKriegerFamily.ghostArrow_mul_realArrow_mul_ghostArrow`, `TauCeti.CuntzKriegerFamily.isIdempotentElem_ghostArrow_mul_realArrow`, `TauCeti.CuntzKriegerFamily.rangeIdempotent_mul_of_ne`: partial-isometry and orthogonal range-idempotent laws.
- `TauCeti.CuntzKriegerFamily.realPath`, `TauCeti.CuntzKriegerFamily.ghostPath`, `TauCeti.CuntzKriegerFamily.map`: path evaluation and ring-homomorphism pushforward.
- `TauCeti.disjointTwoLoopsProdCKFamily`, `TauCeti.exists_cuntzKriegerFamily_disjointTwoLoopsQuiver`, `TauCeti.exists_not_cuntzKriegerFamily_disjointTwoLoopsQuiver`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Functoriality of Cuntz-Krieger families and completeness of the orthogonal vertex idempotents for finite vertex sets. (3 declarations; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2005)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Abrams & Aranda Pino 2005](https://doi.org/10.1016/j.jalgebra.2005.07.028), *The Leavitt path algebra of a graph*; [Cuntz & Krieger 1980](https://doi.org/10.1007/bf01390048), *A class of C*-algebras and topological Markov chains*


### Real and Ghost Paths, CK1 Contraction, and Ghost-Monomial Spanning

`PaperLib.Algebra.LeavittPathAlgebra.Basic.Paths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Basic/Paths.lean) · 46 public theorems · 5 definitions · 491 lines

This module develops positive and reversed path elements in both the doubled path algebra `TauCeti.pathAlgebra R (Quiver.Symmetrify E)` (`doubledRealPath`, `doubledGhostPath`) and the Leavitt path algebra `TauCeti.leavittPathAlgebra R E` (`LeavittPathAlgebra.realPath`, `LeavittPathAlgebra.ghostPath`), establishes the three-case CK1 path contraction and incomparable annihilation identities, and proves that `leavittPathAlgebra R E` is linearly spanned over `R` by ghost monomials `ȳ_μ x̄_ν` sharing a common target vertex.

**Main declarations**

- `TauCeti.doubledRealPath`, `TauCeti.doubledGhostPath`: positive and reversed path basis elements in `pathAlgebra R (Symmetrify E)`.
- `TauCeti.LeavittPathAlgebra.realPath`, `TauCeti.LeavittPathAlgebra.ghostPath`: positive and reversed path elements in `leavittPathAlgebra R E`.
- `TauCeti.LeavittPathAlgebra.realPath_mul_ghostPath_self`, `TauCeti.LeavittPathAlgebra.realPath_mul_ghostPath_comp_left`, `TauCeti.LeavittPathAlgebra.realPath_mul_ghostPath_comp_right`, `TauCeti.LeavittPathAlgebra.realPath_mul_ghostPath_eq_zero_of_incomparable`: three-case CK1 path contraction and incomparable path annihilation.
- `TauCeti.LeavittPathAlgebra.ghostMonomialSet`, `TauCeti.LeavittPathAlgebra.span_ghostMonomialSet`: ghost-monomial generating set and linear spanning theorem for `leavittPathAlgebra R E`.

**Literature-linked results**

- *theorem, exact match* — CK1 path contraction laws, orthogonality of incomparable paths, and the spanning theorem L_R(E) = span_R{alpha beta*}. (4 declarations; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2005)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Abrams & Aranda Pino 2005](https://doi.org/10.1016/j.jalgebra.2005.07.028), *The Leavitt path algebra of a graph*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Quotient Presentation and Universal Property of Leavitt Path Algebras

`PaperLib.Algebra.LeavittPathAlgebra.Basic.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Basic/Universal.lean) · 57 public theorems · 18 definitions · 593 lines

For a commutative ring `R` and a quiver `E` with finite vertex set (permitting arbitrary, possibly infinite arrow sets and infinite emitters), this module defines doubled-quiver arrow generators, the diagonal and off-diagonal CK1 relators and regular-vertex CK2 relators, the two-sided Cuntz--Krieger ideal `TauCeti.leavittIdeal R E` in `TauCeti.pathAlgebra R (Quiver.Symmetrify E)` under `TauCeti`'s later-factor-first multiplication, the quotient Leavitt path algebra `TauCeti.leavittPathAlgebra R E`, its canonical Cuntz--Krieger family, algebra generation, and its universal factorization equivalence `TauCeti.LeavittPathAlgebra.liftEquiv`.

**Main declarations**

- `TauCeti.doubledRealArrow`, `TauCeti.doubledGhostArrow`, `TauCeti.ckOneDiagRelator`, `TauCeti.ckOneOffDiagRelator`, `TauCeti.ckTwoRelator`, `TauCeti.ckRelatorSet`, `TauCeti.leavittIdeal`, `TauCeti.leavittPathAlgebra`: doubled-quiver arrow generators, Cuntz--Krieger relators, the two-sided Cuntz--Krieger ideal, and the quotient Leavitt path algebra.
- `TauCeti.LeavittPathAlgebra.mk`, `TauCeti.LeavittPathAlgebra.vertex`, `TauCeti.LeavittPathAlgebra.realArrow`, `TauCeti.LeavittPathAlgebra.ghostArrow`, `TauCeti.LeavittPathAlgebra.canonicalCKFamily`, `TauCeti.LeavittPathAlgebra.adjoin_generators`, `TauCeti.LeavittPathAlgebra.algHom_ext`, `TauCeti.LeavittPathAlgebra.leavittIdeal_le_ker_iff`, `TauCeti.LeavittPathAlgebra.lift`, `TauCeti.LeavittPathAlgebra.lift_unique`, `TauCeti.LeavittPathAlgebra.liftEquiv`: canonical generators, algebra generation, universal lifting, and the bijection with Cuntz--Krieger `E`-families.

**Literature-linked results**

- *theorem, exact match* — Generation by vertices and real/ghost arrows, ideal-kernel characterization, and uniqueness of the universal algebra homomorphism. (4 declarations; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2005)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Abrams & Aranda Pino 2005](https://doi.org/10.1016/j.jalgebra.2005.07.028), *The Leavitt path algebra of a graph*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Discrete, Laurent, Matrix, and Leavitt Module Models of Leavitt Path Algebras

`PaperLib.Algebra.LeavittPathAlgebra.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Examples.lean) · 78 public theorems · 28 definitions · 982 lines

This module establishes the four fundamental classification models for Leavitt path algebras over a commutative ring `R`: (1) finite sink-only quivers yield product algebras `E → R`; (2) the one-loop quiver yields `LaurentPolynomial R`, identifying each `d`-th homogeneous component with `R · T^d`; (3) `LineQuiver 2` yields `Matrix (Fin 2) (Fin 2) R`; and (4) the `n`-petal rose quiver `RoseQuiver n` realizes Leavitt's free-module isomorphism `L_R(1, n) ≃ L_R(1, n)^n`, its `ℕ →₀ R` shift-projection representation, and (for `n ≥ 2` over nontrivial `R`) failure of `InvariantBasisNumber`, `IsNoetherianRing`, and commutativity.

**Main declarations**

- `TauCeti.ckRelatorSet_eq_empty_of_forall_isSink`, `TauCeti.leavittIdeal_eq_bot_of_forall_isSink`, `TauCeti.sinkOnlyCKFamily`, `TauCeti.LeavittPathAlgebra.sinkOnlyAlgEquiv`: sink-only model.
- `TauCeti.isRegularVertex_oneLoop`, `TauCeti.oneLoopLaurentCKFamily`, `TauCeti.LeavittPathAlgebra.oneLoopGhostUnit`, `TauCeti.LeavittPathAlgebra.oneLoopLaurentAlgEquiv`, `TauCeti.LeavittPathAlgebra.grade_oneLoop_eq_span`, `TauCeti.LeavittPathAlgebra.map_grade_oneLoopLaurentAlgEquiv`, `TauCeti.LeavittPathAlgebra.gradeOneLoopLaurentEquiv`, `TauCeti.LeavittPathAlgebra.gradeOneLoopScalarEquiv`: Laurent polynomial model and homogeneous component identification for `OneLoop`.
- `TauCeti.lineTwoZero`, `TauCeti.lineTwoOne`, `TauCeti.lineTwoArrow`, `TauCeti.isRegularVertex_lineTwoZero`, `TauCeti.isSink_lineTwoOne`, `TauCeti.lineTwoMatrixCKFamily`, `TauCeti.LeavittPathAlgebra.lineTwoMatrixAlgEquiv`: `2 × 2` matrix model for `LineQuiver 2`.
- `TauCeti.RoseQuiver`, `TauCeti.RoseQuiver.petal`, `TauCeti.RoseQuiver.starEquivFin`, `TauCeti.leavittAlgebra`, `TauCeti.LeavittPathAlgebra.roseLeftModuleEquiv`, `TauCeti.LeavittPathAlgebra.roseRightModuleEquiv`, `TauCeti.LeavittPathAlgebra.roseShiftOp`, `TauCeti.LeavittPathAlgebra.roseProjOp`, `TauCeti.LeavittPathAlgebra.roseFinsuppCKFamily`, `TauCeti.LeavittPathAlgebra.roseFinsuppRep`, `TauCeti.LeavittPathAlgebra.instNontrivialRoseQuiver`, `TauCeti.LeavittPathAlgebra.not_invariantBasisNumber_roseQuiver`, `TauCeti.LeavittPathAlgebra.not_isNoetherianRing_roseQuiver`: Leavitt's algebra `L_R(1, n)`, free-module isomorphisms, `ℕ →₀ R` representation, and failure of IBN and Noetherianity.

**Literature-linked results**

- *theorem, exact match* — Leavitt's failure of invariant basis number, non-Noetherianity, and noncommutativity of L_R(1, d) for d >= 2. (4 declarations; Leavitt 1962; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2005)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Abrams & Aranda Pino 2005](https://doi.org/10.1016/j.jalgebra.2005.07.028), *The Leavitt path algebra of a graph*; [Leavitt 1962](https://doi.org/10.1090/s0002-9947-1962-0132764-x), *The Module Type of a Ring*


### The Canonical `ℤ`-Grading and Homogeneous Structure of Leavitt Path Algebras

`PaperLib.Algebra.LeavittPathAlgebra.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Grading.lean) · 51 public theorems · 6 definitions · 570 lines

For a commutative ring `R` and a quiver `E` with finite vertex set (permitting arbitrary, possibly infinite arrow sets and infinite emitters), this module equips the doubled path algebra `TauCeti.pathAlgebra R (Quiver.Symmetrify E)` and the Leavitt path algebra `TauCeti.leavittPathAlgebra R E` with their canonical internal `ℤ`-gradings. Assigning weight `-1` to each real arrow `e` and weight `+1` to each reversed ghost arrow `e*` (matching the net degree `|μ| - |ν|` on ghost monomials `ȳ_μ x̄_ν`) makes every Cuntz--Krieger relator homogeneous of degree `0`. Consequently, the two-sided Cuntz--Krieger ideal `TauCeti.leavittIdeal R E` is homogeneous, quotient descent equips `leavittPathAlgebra R E` with an internal `ℤ`-graded `R`-algebra structure, each homogeneous piece `LeavittPathAlgebra.grade R E n` is spanned over `R` by ghost monomials of net degree `n`, and universal lifts of graded Cuntz--Krieger families preserve homogeneous pieces.

**Main declarations**

- `TauCeti.leavittArrowWeight`, `TauCeti.addWeight_mapPath_leavittArrowWeight`, `TauCeti.addWeight_reverse_mapPath_leavittArrowWeight`: integer arrow weight on `Quiver.Symmetrify E` sending real arrows to `-1` and ghost arrows to `+1`, plus path weights.
- `TauCeti.doubledGrade`, `TauCeti.isInternal_doubledGrade`, `TauCeti.instGradedAlgebraDoubledGrade`: `ℤ`-graded pieces and `GradedAlgebra` instance on `pathAlgebra R (Symmetrify E)`.
- `TauCeti.ckRelatorSet_subset_doubledGrade_zero`, `TauCeti.isHomogeneousElem_of_mem_ckRelatorSet`, `TauCeti.isHomogeneous_leavittIdeal`: degree-`0` homogeneity of Cuntz--Krieger relators and homogeneity of `leavittIdeal R E`.
- `TauCeti.LeavittPathAlgebra.grade`, `TauCeti.LeavittPathAlgebra.isInternal_grade`, `TauCeti.LeavittPathAlgebra.instGradedAlgebra`, `TauCeti.LeavittPathAlgebra.ghostMonomialSetOfDeg`, `TauCeti.LeavittPathAlgebra.grade_eq_span_ghostMonomialSetOfDeg`: descended internal `ℤ`-grading on `leavittPathAlgebra R E` and spanning of each piece by net-degree-`n` ghost monomials.
- `TauCeti.CuntzKriegerFamily.IsGraded`, `TauCeti.LeavittPathAlgebra.isGraded_canonicalCKFamily`, `TauCeti.LeavittPathAlgebra.lift_mem_of_isGraded`, `TauCeti.LeavittPathAlgebra.map_grade_lift_le_of_isGraded`: graded Cuntz--Krieger `E`-families, degree-preserving universal lifting, and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Gradedness of the canonical Cuntz-Krieger family, spanning of degree-n homogeneous components, and graded universal lifting. (3 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Abrams & Aranda Pino 2005](https://doi.org/10.1016/j.jalgebra.2005.07.028), *The Leavitt path algebra of a graph*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Canonical Path-Reversal Involution and `⋆`-Algebra Universal Property of Leavitt Path Algebras

`PaperLib.Algebra.LeavittPathAlgebra.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LeavittPathAlgebra/Involution.lean) · 68 public theorems · 5 definitions · 717 lines

For a semiring or commutative ring `R` equipped with a ring involution `r ↦ star r` and a quiver `Q` with involutive arrow reversal (or the doubled quiver `Quiver.Symmetrify E` of a quiver `E`), this module equips `TauCeti.pathAlgebra` and `TauCeti.leavittPathAlgebra` with their canonical conjugate-linear path-reversal involutions, establishes partial-isometry and star-projection laws for self-adjoint Cuntz--Krieger families and canonical generators, and proves the universal `⋆`-algebra factorization property of `TauCeti.leavittPathAlgebra R E`.

**Main declarations**

- `TauCeti.PathAlgebra.instStar`, `TauCeti.PathAlgebra.instStarRing`, `TauCeti.PathAlgebra.instStarModule`, `TauCeti.PathAlgebra.star_single`: conjugate-linear path-reversal involution on `TauCeti.pathAlgebra k Q` and on `Quiver.Symmetrify E`.
- `TauCeti.CuntzKriegerFamily.IsSelfAdjoint`, `TauCeti.oneLoopScaledCKFamily`: self-adjoint Cuntz--Krieger `E`-families, star-projection and partial-isometry laws, and `ℚ`-witnesses.
- `TauCeti.star_mem_doubledGrade`, `TauCeti.star_mem_doubledGrade_iff`, `TauCeti.star_doubledGrade_iff`, `TauCeti.image_star_doubledGrade`: degree reversal of `doubledGrade R E` under `star`.
- `TauCeti.LeavittPathAlgebra.instIsStarClosedLeavittIdeal`, `TauCeti.LeavittPathAlgebra.instStarModule`, `TauCeti.LeavittPathAlgebra.mkStarAlgHom`, `TauCeti.LeavittPathAlgebra.isSelfAdjoint_canonicalCKFamily`, `TauCeti.LeavittPathAlgebra.star_mem_grade`, `TauCeti.LeavittPathAlgebra.star_mem_grade_iff`, `TauCeti.LeavittPathAlgebra.image_star_grade`: star-ring descent, canonical projections and partial isometries, ghost-monomial adjoint swap, and `ℤ`-grading degree reversal.
- `TauCeti.LeavittPathAlgebra.starAlgHom_ext`, `TauCeti.LeavittPathAlgebra.lift_map_star_iff_isSelfAdjoint`, `TauCeti.LeavittPathAlgebra.liftStarAlgHom`, `TauCeti.LeavittPathAlgebra.liftStarAlgEquiv`: universal `⋆`-algebra lifting and bijection with self-adjoint Cuntz--Krieger `E`-families.

**Literature-linked results**

- *theorem, exact match* — Partial-isometry law for path elements, degree reversal (L_n)* = L_{-n}, and the *-algebra universal property. (4 declarations; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2005)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Abrams & Aranda Pino 2005](https://doi.org/10.1016/j.jalgebra.2005.07.028), *The Leavitt path algebra of a graph*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


