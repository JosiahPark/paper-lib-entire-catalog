# Coherent

Area `PaperLib.RingTheory.Coherent` of DeepMind's PaperLib: 5 modules, 162 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CardinalPresentability` | 64 | Cardinal Generation, Cardinal Presentability, and Cardinal-Coherent Rings |
| `Descent` | 19 | Colon Ideals, Chase's Criterion, Faithfully Flat Descent, and Zariski Locality of Coherence |
| `DirectLimit` | 46 | Coherence of Flat Directed Limits and Level Descent of Finite Presentations |
| `PrincipalProjective` | 14 | PF Rings and Principal-Projective (PP) Rings |
| `Semihereditary` | 19 | Left Hereditary and Left Semihereditary Rings |

### Cardinal Generation, Cardinal Presentability, and Cardinal-Coherent Rings

`PaperLib.RingTheory.Coherent.CardinalPresentability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Coherent/CardinalPresentability.lean) · 64 public theorems · 5 definitions · 1,007 lines

This module develops $\alpha$-generated and $\alpha$-presentable left $R$-modules, bridges $\alpha$-generation to `Submodule.spanRank`, proves Schanuel's lemma and product/quotient closure for regular cardinals $\alpha$, establishes the hierarchy and ideal criterion for $\alpha$-coherent, submodule-$\alpha$-coherent, and ideal-$\alpha$-coherent rings, and bridges the $\aleph_0$ specializations to `Module.Finite`, `Module.FinitePresentation`, `TauCeti.IsCoherentRing`, and `IsNoetherianRing`.

**Main declarations**

- `Module.IsCardinalGenerated`, `Module.IsCardinalPresentable`, `Module.isCardinalGenerated_iff_spanRank_lt`, `Submodule.isCardinalGenerated_iff_spanRank_lt`: cardinal generation and free presentations on $< \alpha$ generators/relations, and equivalence with `Submodule.spanRank` $< \alpha$.
- `Module.isCardinalPresentable_iff_isCardinalGenerated_of_projective`, `Module.IsCardinalGenerated.prod`, `Module.IsCardinalPresentable.prod`, `Module.IsCardinalPresentable.of_surjective`, `Module.IsCardinalPresentable.ker_isCardinalGenerated`: projective equivalence, product and quotient closure, and Schanuel's lemma for regular $\alpha$.
- `Ring.IsCardinalCoherent`, `Ring.IsCardinalSubmoduleCoherent`, `Ring.IsCardinalIdealCoherent`, `Ring.isCardinalCoherent_iff_forall_ideal`: cardinal coherence hierarchy, small-ring and projective-submodule criteria, and the ideal criterion.
- `Module.isCardinalGenerated_aleph0_iff`, `Submodule.isCardinalGenerated_aleph0_iff`, `Module.isCardinalPresentable_aleph0_iff`, `Ring.isCardinalIdealCoherent_aleph0_iff`, `Ring.isCardinalSubmoduleCoherent_aleph0_iff`, `Ring.isCardinalCoherent_aleph0_iff`: exact $\aleph_0$-bridges to `Module.Finite`, `Submodule.FG`, `Module.FinitePresentation`, `TauCeti.IsCoherentRing`, and `IsNoetherianRing`.

**Literature-linked results**

- *theorem, close match* — Ideal-theoretic criterion for cardinal coherence, containment of Noetherian rings, and equivalence with classical coherence at ℵ₀. (3 declarations; Glaz 1989; Lam 1999)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Colon Ideals, Chase's Criterion, Faithfully Flat Descent, and Zariski Locality of Coherence

`PaperLib.RingTheory.Coherent.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Coherent/Descent.lean) · 19 public theorems · 0 definitions · 585 lines

Building on `TauCeti.RingTheory.Coherent.Basic` and `TauCeti.RingTheory.Coherent.MvPolynomial`, this module develops ideal-theoretic characterizations, faithfully flat descent, Zariski local-to-global gluing, and concrete separation witnesses for coherent modules and coherent rings:

- **Colon ideals, Chase's criterion, and finite ring products**: over a left coherent ring `R`, the singleton colon ideal `N.colon {x}` of a finitely generated submodule `N` of a coherent module `M` is coherent (`TauCeti.IsCoherentRing.colon_singleton`), and over a coherent commutative ring the colon ideal `N.colon (K : Set M)` with respect to any finitely generated submodule `K` is coherent (`TauCeti.IsCoherentRing.colon_of_fg`). A commutative ring `R` is coherent if and only if the intersection of any two finitely generated ideals of `R` is finitely generated and every principal annihilator `Submodule.torsionBy R R a` is finitely generated (`TauCeti.isCoherentRing_iff_forall_fg_inf_and_annihilator`). For arbitrary (not necessarily commutative) rings, ring coherence is preserved and reflected by binary and finite indexed products (`TauCeti.isCoherentRing_prod_iff`, `TauCeti.IsCoherentRing.prod`, `TauCeti.isCoherentRing_pi_iff`, `TauCeti.IsCoherentRing.pi`).
- **Faithfully flat descent**: along a faithfully flat commutative `R`-algebra `S`, finite presentation (`Module.FinitePresentation.of_tensorProduct_of_faithfullyFlat`, `Module.finitePresentation_tensorProduct_iff_of_faithfullyFlat`) and module coherence (`Module.IsCoherent.of_tensorProduct_of_faithfullyFlat`) descend from `S ⊗[R] M` to `M`, and ring coherence descends from `S` to `R` (`TauCeti.IsCoherentRing.of_faithfullyFlat`). Since multivariate and univariate polynomial algebras are faithfully flat over their base ring (`MvPolynomial.faithfullyFlat`, `Polynomial.faithfullyFlat`), coherence of `MvPolynomial σ R` or `Polynomial R` descends to `R` (`TauCeti.IsCoherentRing.of_mvPolynomial`, `TauCeti.IsCoherentRing.of_polynomial`).
- **Zariski local-to-global principle**: over a commutative ring `R`, both `Module.IsCoherent R M` and `TauCeti.IsCoherentRing R` satisfy Zariski gluing across principal open coverings spanning the unit ideal (`Module.IsCoherent.of_localizationSpan'`, `Module.IsCoherent.of_localizationSpan`, `Module.isCoherent_iff_forall_localizationAway`, `TauCeti.IsCoherentRing.of_localizationSpan'`, `TauCeti.IsCoherentRing.of_localizationSpan`, `TauCeti.isCoherentRing_iff_forall_localizationAway`).
- **Non-vacuity and separation witnesses**: `MvPolynomial ℕ ℤ` is coherent yet non-Noetherian (`TauCeti.isCoherentRing_mvPolynomial_nat_int_and_not_noetherian`), whereas the trivial square-zero extension `TrivSqZeroExt ℤ (ℕ →₀ ℤ)` is a commutative ring failing coherence (`TauCeti.not_isCoherentRing_trivSqZeroExt_int_finsupp_nat`).

**Main declarations**

- `TauCeti.IsCoherentRing.colon_singleton`, `TauCeti.IsCoherentRing.colon_of_fg`: coherence of colon ideals of finitely generated submodules inside coherent modules.
- `TauCeti.isCoherentRing_iff_forall_fg_inf_and_annihilator`: Chase's ideal-intersection and principal-annihilator criterion for coherent commutative rings.
- `TauCeti.isCoherentRing_prod_iff`, `TauCeti.IsCoherentRing.prod`, `TauCeti.isCoherentRing_pi_iff`, `TauCeti.IsCoherentRing.pi`: binary and finite indexed ring products of coherent rings.
- `Module.FinitePresentation.of_tensorProduct_of_faithfullyFlat`, `Module.finitePresentation_tensorProduct_iff_of_faithfullyFlat`: faithfully flat descent and equivalence for finitely presented modules.
- `Module.IsCoherent.of_tensorProduct_of_faithfullyFlat`, `TauCeti.IsCoherentRing.of_faithfullyFlat`: faithfully flat descent for coherent modules and coherent commutative rings.
- `MvPolynomial.faithfullyFlat`, `Polynomial.faithfullyFlat`, `TauCeti.IsCoherentRing.of_mvPolynomial`, `TauCeti.IsCoherentRing.of_polynomial`: faithful flatness of polynomial algebras and polynomial descent of ring coherence.
- `Module.IsCoherent.of_localizationSpan'`, `Module.IsCoherent.of_localizationSpan`, `Module.isCoherent_iff_forall_localizationAway`: Zariski local-to-global principle for coherent modules.
- `TauCeti.IsCoherentRing.of_localizationSpan'`, `TauCeti.IsCoherentRing.of_localizationSpan`, `TauCeti.isCoherentRing_iff_forall_localizationAway`: Zariski local-to-global principle for coherent commutative rings.
- `TauCeti.isCoherentRing_mvPolynomial_nat_int_and_not_noetherian`, `TauCeti.not_isCoherentRing_trivSqZeroExt_int_finsupp_nat`: concrete separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Faithfully flat descent of finite presentation and coherence, Zariski locality, and coherence of the non-Noetherian polynomial ring ℤ[X₀, X₁, …]. (6 declarations; Glaz 1989; Chase 1960; Lam 1999)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Chase 1960](https://doi.org/10.1090/s0002-9947-1960-0120260-3), *Direct Products of Modules*


### Coherence of Flat Directed Limits and Level Descent of Finite Presentations

`PaperLib.RingTheory.Coherent.DirectLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Coherent/DirectLimit.lean) · 46 public theorems · 9 definitions · 1,245 lines

This module develops reusable noncommutative ring-theoretic infrastructure for coherence along directed colimits and level descent of finitely presented left modules:

- **Equational right-flatness (`RingHom.IsRightFlat`)**: for arbitrary associative unital rings `R` and `S`, a ring homomorphism `f : R →+* S` satisfies `f.IsRightFlat` if every relation `∑ k, b k * f (a k) = 0` in `S` lifts to `R`-relations `∑ k, r l k * a k = 0` whose images left-generate `b` over `S`. This predicate is closed under identities, compositions, bijective ring homomorphisms, and ring equivalences (`RingHom.IsRightFlat.id`, `RingHom.IsRightFlat.comp`, `RingHom.IsRightFlat.of_bijective`, `RingHom.IsRightFlat.of_ringEquiv`), and over commutative rings coincides with `Module.Flat` and `RingHom.Flat` (`RingHom.isRightFlat_algebraMap_iff_flat`, `RingHom.isRightFlat_iff_flat`).
- **Coherence of flat directed colimits and directed unions**: given a directed system of left coherent rings `(R i)` with right-flat transition homomorphisms `f hij : R i →+* R j` and a colimit cocone `φ i : R i →+* A`, every cocone map `φ i` is right-flat (`RingHom.IsRightFlat.of_directedColimit`) and `A` is left coherent (`TauCeti.IsCoherentRing.of_directedColimit`). Specializations cover Mathlib's noncommutative `DirectLimit` (`TauCeti.IsCoherentRing.of_directLimit`), directed unions of subrings (`TauCeti.IsCoherentRing.of_iSup_subring_eq_top`), and commutative `Ring.DirectLimit` with flat transitions (`TauCeti.IsCoherentRing.of_ringDirectLimit`).
- **Matrix presentations and level descent**: every matrix `P : Matrix (Fin m) (Fin n) R` defines a finitely presented left `R`-module `(Fin n → R) ⧸ P.rowSpan` with functorial base change along arbitrary ring homomorphisms (`Matrix.rowCokerMap`, `Matrix.rowCokerBaseChange`, `Matrix.rowCokerBaseChangeEquiv`). Over a directed colimit of rings, every finitely presented left `A`-module descends to a finite matrix presentation at some finite level `i₀` (`Module.FinitePresentation.exists_matrix_presentation_of_directedColimit`, `Module.FinitePresentation.exists_matrix_presentation_of_iSup_subring_eq_top`), and morphisms, equalities of morphisms, and isomorphisms between base-changed presentations descend to finite levels (`Matrix.exists_rowCokerBaseChange_of_directedColimit`, `Matrix.exists_rowCokerBaseChange_eq_of_directedColimit`, `Matrix.exists_rowCokerBaseChangeEquiv_of_directedColimit`).
- **Finite-presentation and coherence transfer along noncommutative finite extensions**: for any ring extension `[Module R S] [IsScalarTower R S S]` where `S` is finitely presented (in particular, finitely generated free) as a left `R`-module, a left `S`-module is finitely presented over `S` if and only if it is finitely presented over `R` (`Module.FinitePresentation.trans_ring`, `Module.finitePresentation_iff_of_ring_finitePresentation`, `Module.finitePresentation_iff_of_free_finite`), and left coherence transfers from `R` to `S` (`Module.IsCoherent.of_restrictScalars_finite`, `TauCeti.IsCoherentRing.of_finitePresentation_left`, `TauCeti.IsCoherentRing.of_free_finite_left`).
- **Nontrivial positive and negative witnesses**: `MvPolynomial ℕ ℤ` is proved coherent (and not Noetherian) directly as the flat directed union of finite-variable polynomial subrings (`TauCeti.isCoherentRing_mvPolynomial_nat_int_via_directLimit`), `(Int.castRingHom ℚ).IsRightFlat` witnesses a nontrivial right-flat map (`RingHom.isRightFlat_intCast_rat`), and `Int.castRingHom (ZMod n)` fails right-flatness for every `n > 1` (`RingHom.not_isRightFlat_intCast_zmod`, `RingHom.not_isRightFlat_intCast_zmod_two`).

**Main declarations**

- `RingHom.IsRightFlat`, `RingHom.IsRightFlat.id`, `RingHom.IsRightFlat.comp`, `RingHom.IsRightFlat.of_bijective`, `RingHom.IsRightFlat.of_ringEquiv`, `RingHom.isRightFlat_algebraMap_iff_flat`, `RingHom.isRightFlat_iff_flat`: equational right-flatness for general associative rings and equivalence with flatness in the commutative setting.
- `RingHom.IsRightFlat.of_directedColimit`, `TauCeti.IsCoherentRing.of_directedColimit`, `TauCeti.IsCoherentRing.of_directLimit`, `TauCeti.IsCoherentRing.of_iSup_subring_eq_top`, `TauCeti.IsCoherentRing.of_ringDirectLimit`: right-flatness of cocone maps and coherence of flat directed colimits and directed subring unions.
- `Matrix.rowSpan`, `Matrix.mem_rowSpan_iff_exists_vecMul`, `Matrix.rowSpan_fg`, `Matrix.finitePresentation_quotient_rowSpan`, `Matrix.rowCokerMap`, `Matrix.rowCokerMapOfEq`, `Matrix.rowCokerBaseChange`, `Matrix.rowCokerBaseChangeEquiv`: finite matrix presentations and functorial base change over noncommutative rings.
- `Module.FinitePresentation.exists_matrix_presentation_of_directedColimit`, `Module.FinitePresentation.exists_matrix_presentation_of_iSup_subring_eq_top`, `Matrix.exists_rowCokerBaseChange_of_directedColimit`, `Matrix.exists_rowCokerBaseChange_eq_of_directedColimit`, `Matrix.exists_rowCokerBaseChangeEquiv_of_directedColimit`: level descent for objects, morphisms, morphism equalities, and isomorphisms of finitely presented modules.
- `Module.FinitePresentation.trans_ring`, `Module.finitePresentation_iff_of_ring_finitePresentation`, `Module.finitePresentation_iff_of_free_finite`, `Module.IsCoherent.of_restrictScalars_finite`, `TauCeti.IsCoherentRing.of_finitePresentation_left`, `TauCeti.IsCoherentRing.of_free_finite_left`: finite-presentation equivalence and coherence transfer along noncommutative finite extensions.
- `RingHom.isRightFlat_intCast_rat`, `RingHom.not_isRightFlat_intCast_zmod`, `RingHom.not_isRightFlat_intCast_zmod_two`, `TauCeti.isCoherentRing_mvPolynomial_nat_int_via_directLimit`: nontrivial witnesses.

**Literature-linked results**

- *theorem, exact match* — Level descent of finite presentations along directed colimits and coherence of flat directed limits of coherent rings. (3 declarations; Glaz 1989; Chase 1960)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Chase 1960](https://doi.org/10.1090/s0002-9947-1960-0120260-3), *Direct Products of Modules*


### PF Rings and Principal-Projective (PP) Rings

`PaperLib.RingTheory.Coherent.PrincipalProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Coherent/PrincipalProjective.lean) · 14 public theorems · 2 definitions · 784 lines

This module develops the theory of commutative PF rings (`Ring.IsPFRing`, every principal ideal is flat) and commutative PP rings (`Ring.IsPPRing`, every principal ideal is projective; also called weak Baer or Rickart commutative rings), following Glaz (1989, Theorem 4.2.2(3); 2005):

1. **Definitions and hierarchy**: `Ring.IsPFRing` (`Ring.isPFRing_iff`), `Ring.IsPPRing` (`Ring.isPPRing_iff`), `Ring.IsSemihereditary.toIsPPRing`, `Ring.IsPPRing.toIsPFRing`, `Ring.isPPRing_of_isDomain`, and `Ring.isPFRing_of_weakGlobalDimension_le_one`, together with invariance under ring equivalences (`RingEquiv.isPFRing_iff`, `RingEquiv.isPPRing_iff`).
2. **Glaz Theorem 4.2.2(3) — local and global characterizations of PF rings**:
- Local criterion: over a commutative local ring `R`, `Ring.IsPFRing R ↔ IsDomain R` (`Ring.isPFRing_iff_isDomain`).
- Global stalk criteria and reducedness: `Ring.isPFRing_iff_forall_isMaximal_isDomain`, `Ring.isPFRing_iff_forall_isPrime_isDomain`, and `Ring.IsPFRing.isReduced`, together with localization permanence (`Localization.instIsPFRing`, `Ring.IsPFRing.of_isLocalization`).
3. **Glaz (2005) — PP and PF equivalences over Gaussian rings**:
- `Ring.isPFRing_iff_weakGlobalDimension_le_one_of_isGaussian`: over a Gaussian commutative ring `R`, `Ring.IsPFRing R ↔ Ring.weakGlobalDimension R ≤ 1`.
- `Ring.isPPRing_iff_isSemihereditary_of_isGaussian`: over a Gaussian commutative ring `R`, `Ring.IsPPRing R ↔ Ring.IsSemihereditary R`.
4. **Concrete benchmarks**:
- `Polynomial.isPPRing_int_and_not_isSemihereditary`: `ℤ[X]` is a PP ring (being an integral domain) that is not semihereditary.
- `ZMod.isGaussian_four_and_not_isPFRing`: `ZMod 4` is a Gaussian ring that is not a PF ring.

**Main declarations**

- `Ring.IsPFRing`, `Ring.isPFRing_iff`, `Ring.IsPPRing`, `Ring.isPPRing_iff`.
- `Ring.IsSemihereditary.toIsPPRing`, `Ring.IsPPRing.toIsPFRing`, `Ring.isPPRing_of_isDomain`, `Ring.isPFRing_of_weakGlobalDimension_le_one`.
- `RingEquiv.isPFRing_iff`, `RingEquiv.isPPRing_iff`, `Ring.IsPFRing.of_isLocalization`, `Localization.instIsPFRing`, `Localization.AtPrime.instIsPFRing`.
- `Ring.isPFRing_iff_isDomain`, `Ring.isPFRing_iff_forall_isMaximal_isDomain`, `Ring.isPFRing_iff_forall_isPrime_isDomain`, `Ring.IsPFRing.isReduced`.
- `Ring.isPFRing_iff_weakGlobalDimension_le_one_of_isGaussian`, `Ring.isPPRing_iff_isSemihereditary_of_isGaussian`.
- `Polynomial.isPPRing_int_and_not_isSemihereditary`, `ZMod.isGaussian_four_and_not_isPFRing`.

**Literature-linked results**

- *theorem, exact match* — Characterization of PF rings as locally integral domains and equivalence with weak global dimension ≤ 1 (resp. semiheredity for PP) among Gaussian rings. (4 declarations; Glaz 1989; Endō 1961)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Endō 1961](https://doi.org/10.2969/jmsj/01320109), *On semi-hereditary rings*


### Left Hereditary and Left Semihereditary Rings

`PaperLib.RingTheory.Coherent.Semihereditary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Coherent/Semihereditary.lean) · 19 public theorems · 2 definitions · 954 lines

This module develops the theory of left hereditary and left semihereditary rings, Kaplansky's projective-ideal characterizations, coherence of semihereditary rings, classical algebraic examples, and concrete separation witnesses.

**Main declarations**

- `Ring.IsHereditary`: `Prop`-valued typeclass asserting that every submodule of a projective left `R`-module is projective.
- `Ring.IsSemihereditary`: `Prop`-valued typeclass asserting that every finitely generated submodule of a projective left `R`-module is projective.
- `Ring.isSemihereditary_iff_forall_fg_ideal_projective`: a ring is left semihereditary if and only if every finitely generated left ideal is projective.
- `Ring.isHereditary_iff_forall_ideal_projective`: **Kaplansky's theorem** — a ring is left hereditary if and only if every left ideal is projective.
- `Ring.IsHereditary.projective_of_submodule'`, `Ring.IsSemihereditary.projective_of_fg_submodule'`: universe-polymorphic submodule projectivity over left hereditary and left semihereditary rings.
- `Ring.IsHereditary.toIsSemihereditary`, `Ring.IsSemihereditary.isCoherentRing`, `Ring.isHereditary_iff_isSemihereditary_of_isNoetherianRing`: hierarchy linking left hereditary, left semihereditary, left Noetherian, and left coherent rings.
- `RingEquiv.isHereditary_iff`, `RingEquiv.isSemihereditary_iff`, `Ring.isHereditary_prod_iff`, `Ring.isSemihereditary_prod_iff`: invariance under ring isomorphisms and characterization for binary ring products.
- `DivisionRing.isHereditary`, `IsPrincipalIdealRing.isHereditary`, `IsDedekindDomain.isHereditary`, `IsBezout.isSemihereditary`, `IsBezout.isCoherentRing`, `ValuationRing.isSemihereditary`, `ValuationRing.isCoherentRing`, `Pi.isSemihereditary_of_divisionRing`, `Pi.isCoherentRing_of_divisionRing`: classical instances and corollaries for division rings, principal ideal domains (and noncommutative principal left ideal domains), Dedekind domains, Bézout domains, valuation domains, and arbitrary products of division rings.
- `Ring.isHereditary_int_and_not_isField`, `Ring.isCoherentRing_zmod_four_and_not_isSemihereditary`, `Ring.not_isHereditary_zmod_four`, `Ring.isCoherentRing_mvPolynomial_fin_two_rat_and_not_isSemihereditary`, `Ring.isSemihereditary_nat_arrow_rat_and_not_noetherian`: concrete non-vacuity and strict separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Coincidence of hereditary and semihereditary rings in the Noetherian case and semiheredity/coherence of valuation and Bézout rings. (4 declarations; Lam 1999; Glaz 1989; Endō 1961)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Endō 1961](https://doi.org/10.2969/jmsj/01320109), *On semi-hereditary rings*


