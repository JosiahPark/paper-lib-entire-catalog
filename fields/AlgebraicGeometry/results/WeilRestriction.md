# Weil Restriction

Area `PaperLib.AlgebraicGeometry.WeilRestriction` of DeepMind's PaperLib: 10 modules, 192 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 18 | General Affine Weil Restriction and Global Scheme Representability |
| `Basic` | 44 | Scheme-Theoretic Weil Restriction: Functor, Universal Property, and Limits |
| `ComplexToReal` | 41 | Complex-to-Real Weil Restriction, Conjugate Schemes, and Base Change |
| `Existence` | 13 | Existence Criteria and Closed-Immersion Permanence for Scheme-Theoretic Weil Restrictions |
| `FiniteEtale` | 39 | Weil Restriction of Presheaves, Schemes, and Relative Cartier Divisors |
| `Gluing` | 6 | Zariski Sheaf Gluing and Open-Cover Charts for Weil Restrictions |
| `OpenLocus` | 7 | Arrow-Isomorphism Invariance and Open Subfunctors for Weil Restrictions |
| `Permanence` | 14 | Permanence Properties and Universally Injective Bases for Weil Restrictions |
| `Picard` | 5 | Weil Restriction of the Relative Picard Fppf Sheaf and Abel Map |
| `Proper` | 5 | Properness of Weil Restriction along Finite Étale Morphisms |

### General Affine Weil Restriction and Global Scheme Representability

`PaperLib.AlgebraicGeometry.WeilRestriction.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Affine.lean) · 18 public theorems · 23 definitions · 892 lines

Let `A → B` be a finite projective homomorphism of commutative rings (`[Module.Finite A B] [Module.Projective A B]`) and let `C` be an arbitrary `B`-algebra, with no finite-presentation restriction on `C`. This module constructs the affine Weil restriction algebra `GeneralWeilRestriction A B C` representing `T ↦ (C →ₐ[B] B ⊗[A] T)`, establishes its surjectivity and finite-type permanence properties, identifies it with `TauCeti.Algebra.WeilRestriction A B C` when `[Algebra.FinitePresentation B C]`, proves that `Spec (GeneralWeilRestriction A B C)` globally represents `weilRestrictionPresheaf` over all `Spec A`-schemes, and provides concrete `[Nontrivial]` witnesses over `DualNumber ℤ`.

**Main declarations**

- `AlgebraicGeometry.GeneralWeilRestriction`, `AlgebraicGeometry.GeneralWeilRestriction.universalPoint`, `AlgebraicGeometry.GeneralWeilRestriction.homEquiv`, `AlgebraicGeometry.GeneralWeilRestriction.range_le_iff_range_homEquiv_le`
- `AlgebraicGeometry.GeneralWeilRestriction.map`, `AlgebraicGeometry.GeneralWeilRestriction.map_surjective`, `AlgebraicGeometry.GeneralWeilRestriction.algebraMap_surjective_of_surjective`, `AlgebraicGeometry.GeneralWeilRestriction.instFiniteType`, `AlgebraicGeometry.GeneralWeilRestriction.equivWeilRestriction`, `AlgebraicGeometry.GeneralWeilRestriction.terminalAlgEquiv`, `AlgebraicGeometry.GeneralWeilRestriction.exists_finset_subset_lTensor_range`
- `AlgebraicGeometry.specGeneralWeilRestrictionIso`, `AlgebraicGeometry.isWeilRestriction_spec_generalWeilRestriction`, `AlgebraicGeometry.hasWeilRestriction_spec`, `AlgebraicGeometry.weilRestrictionSpecIso`, `AlgebraicGeometry.isWeilRestriction_spec_weilRestriction`
- `AlgebraicGeometry.instModuleFiniteDualNumber`, `AlgebraicGeometry.instModuleProjectiveDualNumber`, `AlgebraicGeometry.GeneralWeilRestriction.instNontrivialDualNumberInt`, `AlgebraicGeometry.instNontrivialWeilRestrictionDualNumberIntPoints`, `AlgebraicGeometry.instNontrivialWeilRestrictionDualNumberInt`

**Literature-linked results**

- *theorem, close match* — Universal adjunction, finite-type/surjectivity permanence, and global affine-scheme representability for Weil restrictions. (18 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010; Waterhouse 1979)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1986](https://zbmath.org/?q=an%3A0603.13001), *Commutative Ring Theory*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Scheme-Theoretic Weil Restriction: Functor, Universal Property, and Limits

`PaperLib.AlgebraicGeometry.WeilRestriction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Basic.lean) · 44 public theorems · 37 definitions · 1,308 lines

Given a morphism of schemes `g : S' ⟶ S` and an `S'`-scheme `X'`, the Weil restriction of `X'` along `g` represents the contravariant functor `(Over S)ᵒᵖ ⥤ Type u` sending an `S`-scheme `T` to `Hom_{S'}(T ×_S S', X')`. This module defines the Weil restriction presheaf, its representability predicates, the chosen representing scheme `weilRestriction g X'` together with its universal adjunction, counit, functoriality, fiber-product preservation, base-change compatibility, and the affine test criterion for natural isomorphisms into `weilRestrictionPresheaf g X'`.

**Main declarations**

- `AlgebraicGeometry.weilRestrictionPresheaf`, `AlgebraicGeometry.weilRestrictionPresheafMap`
- `AlgebraicGeometry.IsWeilRestriction`, `AlgebraicGeometry.HasWeilRestriction`, `AlgebraicGeometry.weilRestriction`
- `AlgebraicGeometry.weilRestrictionOverHomEquiv`, `AlgebraicGeometry.weilRestrictionHomEquiv`, `AlgebraicGeometry.weilRestrictionCounit`, `AlgebraicGeometry.weilRestrictionLift`, `AlgebraicGeometry.weilRestriction_hom_ext`
- `AlgebraicGeometry.weilRestrictionMap`, `AlgebraicGeometry.weilRestrictionCongrIso`, `AlgebraicGeometry.weilRestrictionIdIso`, `AlgebraicGeometry.weilRestrictionPullbackIso`, `AlgebraicGeometry.weilRestrictionBaseChangeIso`, `AlgebraicGeometry.weilRestrictionPrecompOfIsPullback`, `AlgebraicGeometry.weilRestrictionPrecomp`, `AlgebraicGeometry.weilRestrictionBasePullbackMap`, `AlgebraicGeometry.weilRestrictionSectionProj`, `AlgebraicGeometry.isIso_to_weilRestrictionPresheaf_of_isAffine`

**Literature-linked results**

- *theorem, close match* — Uniqueness, functoriality, fiber-product preservation, and base-change compatibility of scheme-theoretic Weil restrictions. (44 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010; Grothendieck 1960)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique. I*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Grothendieck 1960](https://openalex.org/W136099788), *Technique de descente et théorèmes d'existence en géométrie algébrique. I. Généralités. Descente par morphismes fidèlement plats*


### Complex-to-Real Weil Restriction, Conjugate Schemes, and Base Change

`PaperLib.AlgebraicGeometry.WeilRestriction.ComplexToReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/ComplexToReal.lean) · 41 public theorems · 24 definitions · 1,365 lines

For the finite étale quadratic extension `ℂ / ℝ`, the Weil restriction functor `Res_{ℂ/ℝ}` sends complex schemes `X` (for instance, quasi-projective `ℂ`-schemes) to real schemes `Res_{ℂ/ℝ} X` whose `ℝ`-points canonically identify with `X(ℂ)`. After base change back to `Spec ℂ`, the diagonal splitting `ℂ ⊗[ℝ] ℂ ≃ₐ[ℂ] (Fin 2 → ℂ)` induces a canonical `ℂ`-scheme isomorphism `(Res_{ℂ/ℝ} X) ×_{Spec ℝ} Spec ℂ ≅ X ×_{Spec ℂ} ({}^τ X)`, where `{}^τ X` is the complex conjugate scheme of `X`, under which the real locus embeds diagonally via `x ↦ (x, ι_X(x))`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.specComplexToReal`, `PaperLib.AlgebraicGeometry.specComplexConj`, `PaperLib.AlgebraicGeometry.specComplexConjIso`, `PaperLib.AlgebraicGeometry.specComplexConj_ne_id`
- `PaperLib.AlgebraicGeometry.isFinite_specComplexToReal`, `PaperLib.AlgebraicGeometry.flat_specComplexToReal`, `PaperLib.AlgebraicGeometry.locallyOfFinitePresentation_specComplexToReal`, `PaperLib.AlgebraicGeometry.etale_specComplexToReal`
- `PaperLib.AlgebraicGeometry.complexTensorComplexEquivFinTwo`, `PaperLib.AlgebraicGeometry.pullbackSpecComplexToRealIso`
- `PaperLib.AlgebraicGeometry.complexConjugateScheme`, `PaperLib.AlgebraicGeometry.complexConjugateSchemeFst`, `PaperLib.AlgebraicGeometry.complexConjugateSchemeMap`, `PaperLib.AlgebraicGeometry.complexConjugatePointEquiv`
- `PaperLib.AlgebraicGeometry.hasWeilRestriction_specComplexToReal_of_isQuasiProjective`, `PaperLib.AlgebraicGeometry.realWeilRestriction`, `PaperLib.AlgebraicGeometry.realWeilRestrictionRealPointsEquiv`, `PaperLib.AlgebraicGeometry.realWeilRestrictionBaseChangeIso`

**Literature-linked results**

- *theorem, close match* — Finite étale properties of Spec ℂ → Spec ℝ and canonical isomorphism (Res_{ℂ/ℝ} X) ×_{Spec ℝ} Spec ℂ ≅ X ×_{Spec ℂ} τX. (45 declarations; Weil 1982; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Weil 1982](https://doi.org/10.1007/978-1-4684-9156-2), *Adeles and Algebraic Groups*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Existence Criteria and Closed-Immersion Permanence for Scheme-Theoretic Weil Restrictions

`PaperLib.AlgebraicGeometry.WeilRestriction.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Existence.lean) · 13 public theorems · 0 definitions · 969 lines

Building on `PaperLib.AlgebraicGeometry.WeilRestriction.Gluing`, this module proves the Bosch–Lütkebohmert–Raynaud existence theorem along finite, flat, locally finitely presented morphisms `g : S' ⟶ S` whenever finite subsets of fibers over `S` lie in affine opens of `X'`, establishes homogeneous prime avoidance on `Proj 𝒜` and deduces unconditional existence for quasi-projective `S'`-schemes (`IsQuasiProjective (X' ↘ S')`), and proves that closed immersions are relatively representable and preserved by `weilRestrictionMap`.

**Main declarations**

- `AlgebraicGeometry.hasWeilRestriction_of_forall_finite_subset_affineOpen`, `AlgebraicGeometry.hasWeilRestriction_of_forall_finite_subset_affineOpen_of_isLocallyNoetherian`
- `AlgebraicGeometry.Proj.exists_isAffineOpen_subset_of_finite`, `AlgebraicGeometry.exists_isAffineOpen_subset_of_isImmersion`, `AlgebraicGeometry.exists_affineOpen_containing_finite_of_isQuasiProjective`, `AlgebraicGeometry.hasWeilRestriction_of_isQuasiProjective`, `AlgebraicGeometry.hasWeilRestriction_of_isQuasiProjective_of_isLocallyNoetherian`
- `AlgebraicGeometry.hasWeilRestriction_and_isClosedImmersion_of_codomain_self`, `AlgebraicGeometry.presheafClosedImmersion_weilRestrictionPresheafMap`, `AlgebraicGeometry.hasWeilRestriction_of_isClosedImmersion`, `AlgebraicGeometry.isClosedImmersion_weilRestrictionMap`

**Literature-linked results**

- *theorem, close match* — Bosch–Lütkebohmert–Raynaud existence theorem along finite flat locally finitely presented morphisms, quasi-projective existence, and closed-immersion preservation. (13 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010; Grothendieck 1960)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Grothendieck 1960](https://openalex.org/W136099788), *Technique de descente et théorèmes d'existence en géométrie algébrique. I. Généralités. Descente par morphismes fidèlement plats*


### Weil Restriction of Presheaves, Schemes, and Relative Cartier Divisors

`PaperLib.AlgebraicGeometry.WeilRestriction.FiniteEtale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/FiniteEtale.lean) · 39 public theorems · 21 definitions · 1,325 lines

Let `p : S' ⟶ S` be a morphism of schemes. The *Weil restriction* of a presheaf `F : (Over S')ᵒᵖ ⥤ C` along `p` is the presheaf `presheafWeilRestriction p F : (Over S)ᵒᵖ ⥤ C` obtained by precomposition with the base-change functor `(Over.pullback p).op`. When `F` is the functor of points `yoneda.obj X'` of an `S'`-scheme `X'`, representability of `weilRestrictionSchemeFunctor p X'` by an `S`-scheme `X` (expressed via a natural isomorphism `yoneda.obj X ≅ weilRestrictionSchemeFunctor p X'`) encodes Grothendieck's Weil restriction `Res_{S'/S}(X')`.

**Main declarations**

- `AlgebraicGeometry.presheafWeilRestriction`: Weil restriction `(Over.pullback p).op ⋙ F` of a presheaf along a scheme morphism `p : S' ⟶ S`.
- `AlgebraicGeometry.presheafWeilRestrictionMap`: functoriality of `presheafWeilRestriction` on natural transformations.
- `AlgebraicGeometry.weilRestrictionSchemeFunctor`: Weil restriction functor of points `T ↦ Hom_{S'}(T ×_S S', X')` of an `S'`-scheme `X'`.
- `AlgebraicGeometry.weilRestrictionMapOfIso`: induced morphism `X ⟶ Y` in `Over S` between representing schemes of Weil restrictions.
- `AlgebraicGeometry.weilRestrictionSchemeFunctorTerminalIso`: canonical identification `Res_{S'/S}(S') ≅ S`.
- `AlgebraicGeometry.presheafWeilRestrictionBaseChangeIso` and `AlgebraicGeometry.weilRestrictionBaseChangeIsoOfIso`: Weil restriction commutes with base change.
- `AlgebraicGeometry.weilRestrictionPullbackIsoOfIso`: Weil restriction commutes with fiber products.
- `AlgebraicGeometry.surjective_weilRestrictionMap_of_isFinite_etale` and `AlgebraicGeometry.surjective_hom_of_weilRestriction_isFinite_etale`: Weil restriction along a finite étale morphism preserves surjectivity.
- `AlgebraicGeometry.flat_of_comp_of_formallyUnramified`: if `g ≫ f` is flat and `f` is formally unramified and locally of finite type, then `g` is flat.
- `AlgebraicGeometry.relativeEffectiveCartierWeilRestrictionIso`: natural isomorphism `Div_{X/S} ≅ Res_{S'/S}(Div_{X/S'})`.
- `AlgebraicGeometry.weilRestrictionSplitFinTwoIso` and `AlgebraicGeometry.surjective_weilRestrictionMap_splitFinTwo_witness`: concrete non-vacuity witnesses for the split degree-two cover `Spec (Fin 2 → k) ⟶ Spec k`.

**Literature-linked results**

- *theorem, close match* — Adjunction and isomorphism theorems for presheaf, scheme, and relative effective Cartier divisor Weil restrictions along finite étale morphisms. (39 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010; Grothendieck 1960)

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique. I*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Grothendieck 1960](https://openalex.org/W136099788), *Technique de descente et théorèmes d'existence en géométrie algébrique. I. Généralités. Descente par morphismes fidèlement plats*


### Zariski Sheaf Gluing and Open-Cover Charts for Weil Restrictions

`PaperLib.AlgebraicGeometry.WeilRestriction.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Gluing.lean) · 6 public theorems · 8 definitions · 1,111 lines

This module establishes the Zariski sheaf property of `totalPresheaf g X'`, relative representability of `weilRestrictionToTotalPresheaf g j'` as an open immersion of presheaves along universally closed `g : S' ⟶ S`, Zariski gluing from open-locus covers and affine-open base covers, and open-cover chart families on `weilRestriction g X'`.

**Main declarations**

- `AlgebraicGeometry.totalPresheaf`, `AlgebraicGeometry.isSheaf_totalPresheaf`, `AlgebraicGeometry.hasWeilRestriction_of_isRepresentable_totalPresheaf`
- `AlgebraicGeometry.weilRestrictionToTotalPresheaf`, `AlgebraicGeometry.isOpenImmersion_presheaf_weilRestrictionToTotalPresheaf`
- `AlgebraicGeometry.hasWeilRestriction_of_openLocus_cover`, `AlgebraicGeometry.weilRestriction_iSup_opensRange_eq_top_of_openLocus_cover`, `AlgebraicGeometry.hasWeilRestriction_of_affineOpens_baseChange`

**Literature-linked results**

- *theorem, close match* — Zariski sheaf properties and open-cover gluing criteria for representability of Weil restrictions along universally closed morphisms. (6 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Arrow-Isomorphism Invariance and Open Subfunctors for Weil Restrictions

`PaperLib.AlgebraicGeometry.WeilRestriction.OpenLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/OpenLocus.lean) · 7 public theorems · 5 definitions · 578 lines

This module establishes arrow-isomorphism invariance of representability for scheme-theoretic Weil restrictions (`representableByOfArrowIso`, `hasWeilRestriction_of_arrowIso`, `weilRestrictionArrowIso`), constructs the open locus `weilRestrictionOpenLocus` where a section of `weilRestrictionPresheaf g X'` lands in an open subscheme `j' : U' ⟶ X'` along a universally closed morphism `g : S' ⟶ S`, and proves representability and open-immersion preservation for open subschemes (`hasWeilRestriction_of_isOpenImmersion`, `isOpenImmersion_weilRestrictionMap`).

**Main declarations**

- `AlgebraicGeometry.representableByOfArrowIso`, `AlgebraicGeometry.hasWeilRestriction_of_arrowIso`, `AlgebraicGeometry.weilRestrictionArrowIso`, `AlgebraicGeometry.weilRestrictionArrowIso_hom_over`, `AlgebraicGeometry.weilRestrictionArrowIso_inv_over`
- `AlgebraicGeometry.weilRestrictionOpenLocus`, `AlgebraicGeometry.mem_weilRestrictionOpenLocus_iff`, `AlgebraicGeometry.preimage_weilRestrictionOpenLocus`, `AlgebraicGeometry.weilRestrictionOpenLocus_eq_top_iff`
- `AlgebraicGeometry.hasWeilRestriction_of_isOpenImmersion`, `AlgebraicGeometry.isOpenImmersion_weilRestrictionMap`

**Literature-linked results**

- *theorem, close match* — Arrow-isomorphism invariance of representability and preservation of open immersions under Weil restriction along universally closed morphisms. (7 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010)

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique. I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Permanence Properties and Universally Injective Bases for Weil Restrictions

`PaperLib.AlgebraicGeometry.WeilRestriction.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Permanence.lean) · 14 public theorems · 0 definitions · 821 lines

This module establishes the Bosch–Lütkebohmert–Raynaud permanence properties for scheme-theoretic Weil restrictions along finite, flat, locally finitely presented morphisms `g : S' ⟶ S`: separatedness (`isSeparated_weilRestriction`), local finite type under finite-subset affine containment (`locallyOfFiniteType_weilRestriction`) and for quasi-projective schemes (`locallyOfFiniteType_weilRestriction_of_isQuasiProjective`), and unconditional representability, local finite type, quasi-compactness, and Noetherianity over universally injective (and in particular universal-homeomorphism or dual-number thickening) bases.

**Main declarations**

- `AlgebraicGeometry.isSeparated_weilRestriction`, `AlgebraicGeometry.isSeparated_weilRestriction_of_isLocallyNoetherian`
- `AlgebraicGeometry.locallyOfFiniteType_weilRestriction`, `AlgebraicGeometry.locallyOfFiniteType_weilRestriction_of_isQuasiProjective`, `AlgebraicGeometry.locallyOfFiniteType_weilRestriction_of_isLocallyNoetherian`, `AlgebraicGeometry.isLocallyNoetherian_weilRestriction`, `AlgebraicGeometry.isLocallyNoetherian_weilRestriction_of_isQuasiProjective`
- `AlgebraicGeometry.hasWeilRestriction_of_universallyInjective`, `AlgebraicGeometry.locallyOfFiniteType_weilRestriction_of_universallyInjective`, `AlgebraicGeometry.quasiCompact_weilRestriction_of_universallyInjective`, `AlgebraicGeometry.isNoetherian_weilRestriction_of_universallyInjective`
- `AlgebraicGeometry.hasWeilRestriction_of_isUniversalHomeomorphism`, `AlgebraicGeometry.locallyOfFiniteType_weilRestriction_of_isUniversalHomeomorphism`, `AlgebraicGeometry.quasiCompact_weilRestriction_of_isUniversalHomeomorphism`, `AlgebraicGeometry.isNoetherian_weilRestriction_of_isUniversalHomeomorphism`

**Literature-linked results**

- *theorem, close match* — Bosch–Lütkebohmert–Raynaud permanence of separatedness, local finite type, and local Noetherianity, plus representability along universally injective bases. (14 declarations; Bosch, Lütkebohmert & Raynaud 1990; Conrad, Gabber & Prasad 2010)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique. I*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Weil Restriction of the Relative Picard Fppf Sheaf and Abel Map

`PaperLib.AlgebraicGeometry.WeilRestriction.Picard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Picard.lean) · 5 public theorems · 10 definitions · 1,126 lines

Let `π' : X ⟶ S'` be a morphism of schemes and `η : S' ⟶ S` a finite étale morphism (in particular, the spectrum of a finite separable field extension `K / k`). This file proves that the relative Picard fppf sheaf of `π' ≫ η : X ⟶ S` is canonically isomorphic to the Weil restriction along `η` of the relative Picard fppf sheaf of `π' : X ⟶ S'`, and that this isomorphism intertwines the fppf Abel maps with the divisor Weil-restriction isomorphism `AlgebraicGeometry.relativeEffectiveCartierWeilRestrictionIso`.

**Main declarations**

- `AlgebraicGeometry.relativePicardAddPresheafToWeilRestriction`: natural transformation from the additive relative Picard presheaf of `π' ≫ η` to the Weil restriction along `η` of that of `π'`.
- `AlgebraicGeometry.relativePicardFppfSheafToWeilRestriction`: induced morphism of fppf sheaves of abelian groups on `Over S`.
- `AlgebraicGeometry.isIso_relativePicardFppfSheafToWeilRestriction`: when `η : S' ⟶ S` is finite étale, `relativePicardFppfSheafToWeilRestriction π' η` is an isomorphism of fppf sheaves.
- `AlgebraicGeometry.relativePicardFppfSheafWeilRestrictionSheafIso` and `AlgebraicGeometry.relativePicardFppfSheafWeilRestrictionIso`: sheaf-level and presheaf-level isomorphisms `Pic_{X/S} ≅ Res_{S'/S}(Pic_{X/S'})`.
- `AlgebraicGeometry.relativePicardFppfSheafWeilRestrictionIsoOfField`: specialization to a finite separable field extension `K / k`.
- `AlgebraicGeometry.abelMapFppf`: the fppf Abel map `Div_{X/S} ⟶ Pic_{X/S}` for any morphism of schemes.
- `AlgebraicGeometry.abelMapFppf_weilRestriction_comm`: compatibility of the fppf Abel map with Weil restriction of relative effective Cartier divisors and the relative Picard fppf sheaf.

**Literature-linked results**

- *theorem, close match* — Canonical isomorphism identifying the relative Picard fppf sheaf of X/S with the Weil restriction of Pic_{X/S'} along a finite étale morphism S' → S, compatible with Abel maps. (5 declarations; Bosch, Lütkebohmert & Raynaud 1990; Grothendieck 1960; Conrad, Gabber & Prasad 2010)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Grothendieck 1960](https://openalex.org/W136099788), *Technique de descente et théorèmes d'existence en géométrie algébrique. I. Généralités. Descente par morphismes fidèlement plats*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Properness of Weil Restriction along Finite Étale Morphisms

`PaperLib.AlgebraicGeometry.WeilRestriction.Proper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilRestriction/Proper.lean) · 5 public theorems · 8 definitions · 1,027 lines

This file proves that Weil restriction along a finite étale morphism preserves properness of scheme morphisms: if `p : S' ⟶ S` is finite and étale, and `f' : X' ⟶ Y'` is a proper morphism of `S'`-schemes whose Weil restrictions `X`, `Y` over `S` exist, then `weilRestrictionMapOfIso eX eY f'` is proper.

**Main declarations**

- `AlgebraicGeometry.isProper_pi_map`: a finite product morphism `Limits.Pi.map f` in `Over S` of proper morphisms over `S` is proper.
- `AlgebraicGeometry.weilRestrictionSplitFinIso`: for any commutative ring `A`, `n : ℕ`, and `X' : Over (Spec (.of (Fin n → A)))`, `∏ᶜ i, (Over.pullback (specPiEval (.of A) n i)).obj X'` represents `Res_{(Fin n → A)/A}(X')`.
- `AlgebraicGeometry.isProper_weilRestrictionMap_of_isFinite_etale`: Weil restriction along a finite étale morphism preserves `IsProper`.
- `AlgebraicGeometry.isProper_hom_of_weilRestriction_isFinite_etale`: if `p : S' ⟶ S` is finite étale and `X' ⟶ S'` is proper, then any representing scheme `X ⟶ S` of `Res_{S'/S}(X')` is proper over `S`.
- `AlgebraicGeometry.isProper_weilRestrictionMap_splitFinTwo_witness`: concrete non-vacuity witness over any field `k`.

**Literature-linked results**

- *theorem, close match* — Preservation and reflection of properness of scheme morphisms under Weil restriction along finite étale morphisms. (5 declarations; Conrad, Gabber & Prasad 2010; Bosch, Lütkebohmert & Raynaud 1990; Grothendieck 1960)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Grothendieck 1960](https://openalex.org/W136099788), *Technique de descente et théorèmes d'existence en géométrie algébrique. I. Généralités. Descente par morphismes fidèlement plats*


