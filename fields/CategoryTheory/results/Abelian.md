# Abelian

Area `PaperLib.CategoryTheory.Abelian` of DeepMind's PaperLib: 43 modules, 1,878 public theorems, 555 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianHull` | 19 | The Freyd–Gruson Abelian Hull of an Additive Category |
| `BalancedPair` | 41 | Balanced Pairs, Admissibility, and Relative Exact Structures |
| `CleftExtension/Arrow` | 51 | Morphism Cleft Extensions and Non-Faithful First-Projection Counterexamples |
| `CleftExtension/Basic` | 45 | Cleft Extensions of Abelian Categories: Core Theory and Intertwining |
| `CotorsionPair` | 99 | Salce Cotorsion Pairs and Special Approximations |
| `DiamondCategory` | 86 | Diamond Categories, Epimorphism Quotient Posets, and the Categorical Moment Problem |
| `DiamondMomentConvergence` | 10 | Moment Convergence in Diamond Categories |
| `ExceptionalPair` | 55 | Exceptional Objects and Exceptional Pairs in Linear Abelian Categories |
| `GlobalDimension` | 47 | Global Homological Dimension of Abelian Categories |
| `GradedObject/Projective` | 24 | Finite-Support Biproduct Decompositions and Componentwise Projectivity in `GradedObject` |
| `GrobnerFunctor/Basic` | 55 | Gröbner Enrichments, Noetherian Free Representations, and Functor-Category Chain Conditions |
| `GrobnerFunctor/FreeCopower` | 48 | Outgoing Morphism Preorders, Functor-Category Subobjects, and Free Copower Representations |
| `GrothendieckSpectral/CartanEilenbergComposite` | 23 | Cartan–Eilenberg Resolutions and the Grothendieck Spectral Sequence |
| `LocallyFinite/Basic` | 57 | Locally Finite Abelian Categories: Chain Conditions and Serre Subobject Posets |
| `LocallyFinite/GabrielCompletion` | 14 | Subobject-Closed Embeddings, Indization, and Gabriel's Lex Completion |
| `LocallyFinite/SubobjectAB5` | 9 | Subobject (AB5), Directed Union Colimits, and Hom-Colimit Bijections |
| `LocallyFinite/Transfer` | 14 | Subquotient Closure, Functor-Category Transfer, and Separation Witnesses |
| `LocallyNoetherian` | 33 | Locally Noetherian Grothendieck Categories and Stenström's Theorem |
| `ModulePreradical` | 87 | Preradicals on Module Categories, Complete Lattice Structure, and Colon Products |
| `NoetherianObject` | 48 | Noetherian and Artinian Objects and Serre Subcategories |
| `ObjectLength/Basic` | 20 | Subobject Modularity and Jordan–Hölder Object Length |
| `ObjectLength/ModuleBridge` | 23 | Module-Category Length, Socle, and Radical Bridges and Separating Witnesses |
| `ObjectLength/Socle` | 40 | Categorical and Module Socle, Radical, Uniserial Objects, and Subobject-Closed Classes |
| `Preabelian/Basic` | 55 | Preabelian, Semi-Abelian, Integral, and Quasi-Abelian Categories |
| `Preabelian/Exactness` | 53 | Preabelian Exactness, Induced Kernel/Cokernel Maps, and Bimorphism Calculus of Fractions |
| `Preabelian/Hierarchy` | 23 | Rump's Hierarchy, Coimage–Image Comparison, Symmetry Theorem, and Witnesses |
| `Preabelian/Product` | 25 | Product Categories of Preabelian Categories |
| `Preabelian/Strictness` | 61 | Strict Morphisms, Normal Morphism Calculus, and Semi-Abelian Equivalences |
| `Preradical` | 74 | Subfunctors of the Identity, Preradicals, and Radicals |
| `PreradicalGenerators` | 47 | Alpha and Omega Prototype Preradicals and Commutation with Direct Sums |
| `Recollement/Basic` | 38 | Recollements of Abelian Categories |
| `Recollement/Ext` | 31 | Ext Transfer, Canonical Splittings, and Complex Horseshoe Lemmas |
| `Recollement/LocalizationSequences` | 11 | Localization Exact Sequences in Abelian Recollements |
| `RightAcyclic` | 23 | Right-Acyclic Objects and Canonical Acyclic Resolutions |
| `SerreQuotient` | 49 | Generated Serre Subcategories and Gabriel's Characterization of Serre Quotients |
| `Subquotient` | 40 | Subobject Image–Pullback Calculus and Subquotient Exactness in Abelian Categories |
| `SubquotientGenerator/Basic` | 23 | Subquotient Closure and Minimal Pairs for Exact Faithful Functors |
| `SubquotientGenerator/NatEndRestriction` | 8 | Natural Endomorphisms and Restriction Surjectivity on Subquotient Closures |
| `SubquotientGenerator/ProjectiveGenerator` | 14 | Projective Generator and Endomorphism-Opposite Fullness on Subquotient Closures |
| `TauTilting` | 72 | Support $\tau$-Tilting Subcategories and $\tau$-Cotorsion Torsion Triples |
| `TorsionPair` | 138 | Dickson Torsion Pairs, Torsion Theories, and Hereditary Torsion Classes |
| `WakamatsuTilting` | 65 | Resolution Hulls, Gorenstein Projectives, and Wakamatsu Tilting Subcategories |
| `WeightFiltration` | 80 | Pure Weight Filtrations and Strict Compatibility in Abelian Categories |

### The Freyd–Gruson Abelian Hull of an Additive Category

`PaperLib.CategoryTheory.Abelian.AbelianHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/AbelianHull.lean) · 19 public theorems · 17 definitions · 803 lines

For an additive category `C` (`[Preadditive C] [HasFiniteBiproducts C]`), Freyd and Gruson constructed the universal abelian category receiving `C` via the iterated finitely presented functor completion $$\mathrm{Ab}(C) := \mathrm{mod}((\mathrm{mod}\,C)^{\mathrm{op}})^{\mathrm{op}}.$$ Because `mod C = (TauCeti.isFinitelyPresentedFunctor C).FullSubcategory` is additive with cokernels, its opposite `(mod C)ᵒᵖ` is additive with kernels (and hence weak kernels), so `mod((mod C)ᵒᵖ)` and its opposite `AbelianHull C` are abelian categories by the Freyd–Auslander criterion. Moreover, even when `C` is a large category whose ambient presheaf category `Cᵒᵖ ⥤ AddCommGrpCat` is not locally `w`-small, the synthetic equivalence `RightFreyd C ≌ mod C` shows that `mod C` and `AbelianHull C` preserve local `w`-smallness for every universe `w`.

**Main definitions**

- `PaperLib.CategoryTheory.AbelianHull`: the Freyd–Gruson abelian hull `mod((mod C)ᵒᵖ)ᵒᵖ` of a preadditive category `C`.
- `PaperLib.CategoryTheory.AbelianHull.of`, `PaperLib.CategoryTheory.AbelianHull.fullyFaithfulOf`: the canonical fully faithful additive embedding `C ⥤ AbelianHull C`.
- `PaperLib.CategoryTheory.AbelianHull.precomp`, `PaperLib.CategoryTheory.AbelianHull.extend`: restriction `(AbelianHull C ⥤ₑ A) ⥤ (C ⥤+ A)` and exact extension `(C ⥤+ A) ⥤ (AbelianHull C ⥤ₑ A)`.
- `PaperLib.CategoryTheory.AbelianHull.ofCompExtendIso`, `PaperLib.CategoryTheory.AbelianHull.extendCompOfIso`, `PaperLib.CategoryTheory.AbelianHull.exactFunctorEquivalence`: unit/counit natural isomorphisms and the Freyd–Gruson universal equivalence `(AbelianHull C ⥤ₑ A) ≌ (C ⥤+ A)`.
- `PaperLib.CategoryTheory.AbelianHull.matSingleObjIntUnit`: rank-one free object in `AbelianHull (Mat_ (SingleObj ℤ))`.

**Main results**

- `PaperLib.CategoryTheory.AbelianHull.Arrow.instLocallySmall`, `PaperLib.CategoryTheory.AbelianHull.Preadditive.RightFreyd.instLocallySmall`, `PaperLib.CategoryTheory.AbelianHull.instLocallySmallFinitelyPresentedFunctor`, `PaperLib.CategoryTheory.locallySmall_finitelyPresentedFunctor_iff`: local `w`-smallness of `Arrow C`, `RightFreyd C`, and `mod C`, and equivalence `LocallySmall.{w} (mod C) ↔ LocallySmall.{w} C`.
- `PaperLib.CategoryTheory.AbelianHull.instAbelian`, `PaperLib.CategoryTheory.AbelianHull.fullyFaithfulOf_map_preimage`, `PaperLib.CategoryTheory.AbelianHull.locallySmall_iff`: global `Abelian` structure on `AbelianHull C`, full-faithfulness preimage equation, and local `w`-smallness invariance `LocallySmall.{w} (AbelianHull C) ↔ LocallySmall.{w} C`.
- `PaperLib.CategoryTheory.AbelianHull.additive_exactFunctor_obj`, `PaperLib.CategoryTheory.AbelianHull.preservesFiniteLimits_extendObj`, `PaperLib.CategoryTheory.AbelianHull.preservesFiniteColimits_extendObj`, `PaperLib.CategoryTheory.AbelianHull.extendCompOfIso_inv_naturality`, `PaperLib.CategoryTheory.AbelianHull.whiskerLeft_of_extendCompOfIso_inv_comp_ofCompExtendIso`, `PaperLib.CategoryTheory.AbelianHull.instIsEquivalencePrecomp`, `PaperLib.CategoryTheory.AbelianHull.instIsEquivalenceExtend`: additivity, exactness of the extension functor, unit naturality and triangle equations, and equivalence properties of `precomp` and `extend`.
- `PaperLib.CategoryTheory.AbelianHull.not_isZero_matSingleObjIntUnit`, `PaperLib.CategoryTheory.AbelianHull.instNontrivialEndMatSingleObjIntUnit`, `PaperLib.CategoryTheory.AbelianHull.instNontrivialMatSingleObjInt`: concrete non-vacuity witnesses on `AbelianHull (Mat_ (SingleObj ℤ))`.

**Literature-linked results**

- *theorem, exact match* — Freyd-Gruson abelian hull of an additive category and the universal equivalence between exact functors out of AbelianHull C and additive functors out of C. (3 declarations; Freyd 1966; Beligiannis 2000; Krause 2021)
- *theorem, exact match* — Local smallness invariance under finitely presented functor completion and exactness of the universal extension functor out of the Freyd-Gruson abelian hull. (4 declarations; Freyd 1966; Beligiannis 2000)

**Sources**: Freyd 1964, *Abelian categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Freyd 1966](https://doi.org/10.1007/978-3-642-99902-4_4), *Representations in Abelian Categories*; [Beligiannis 2000](https://doi.org/10.4310/hha.2000.v2.n1.a11), *On the Freyd categories of an additive category*


### Balanced Pairs, Admissibility, and Relative Exact Structures

`PaperLib.CategoryTheory.Abelian.BalancedPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/BalancedPair.lean) · 41 public theorems · 7 definitions · 1,309 lines

This module develops Chen's theory of balanced pairs $(\mathcal{X}, \mathcal{Y})$ in an abelian category $\mathcal{C}$, including balanced resolutions and coresolutions, admissibility and coadmissibility, the equivalence of the relative projective-pure and injective-pure exact structures, coproduct stability under Grothendieck's axiom AB4 and in module categories, and canonical witnesses.

**Main declarations**

- `CategoryTheory.Abelian.HasBalancedResolution`, `CategoryTheory.Abelian.HasBalancedCoresolution`: balanced left $\mathcal{X}$-resolutions and right $\mathcal{Y}$-coresolutions.
- `CategoryTheory.Abelian.IsBalancedPair`, `CategoryTheory.Abelian.IsBalancedPair.op`: Chen's balanced pair predicate and opposite duality.
- `CategoryTheory.Abelian.IsAdmissible`, `CategoryTheory.Abelian.IsCoadmissible`, `CategoryTheory.Abelian.IsBalancedPair.isAdmissible_iff_isCoadmissible`: epimorphism/monomorphism conditions on approximations and their equivalence on balanced pairs.
- `CategoryTheory.Abelian.IsBalancedPair.projectivePure_eq_injectivePure`, `CategoryTheory.Abelian.IsBalancedPair.exactStructure`, `CategoryTheory.Abelian.IsBalancedPair.enoughProjectives_exactStructure`, `CategoryTheory.Abelian.IsBalancedPair.enoughInjectives_exactStructure`, `CategoryTheory.Abelian.IsBalancedPair.isProjective_exactStructure_eq`, `CategoryTheory.Abelian.IsBalancedPair.isInjective_exactStructure_eq`, `CategoryTheory.Abelian.IsBalancedPair.conflation_exactStructure_iff_homExact`, `CategoryTheory.Abelian.IsBalancedPair.conflation_exactStructure_iff_homExact_right`: equality of the projective-pure and injective-pure exact structures and homological exactness.
- `CategoryTheory.Abelian.injectivePure_conflation_sigma`, `CategoryTheory.Abelian.IsBalancedPair.exactStructure_conflation_sigma`, `CategoryTheory.Abelian.hasExactColimitsOfShape_discrete_moduleCat`, `CategoryTheory.Abelian.IsBalancedPair.moduleCat_conflation_sigma`, `CategoryTheory.Abelian.IsBalancedPair.isClosedUnderColimitsOfShape_left`, `CategoryTheory.Abelian.IsBalancedPair.isClosedUnderLimitsOfShape_right`: coproduct stability of conflations under AB4 and in module categories.
- `CategoryTheory.Abelian.isBalancedPair_isProjective_isInjective`, `CategoryTheory.Abelian.isBalancedPair_isProjective_isInjective_intMod`, `CategoryTheory.Abelian.exists_balancedData_not_isStableUnderRetracts`: non-degenerate witness on $\mathbb{Z}$-modules and retract-stability necessity counterexample on $\mathbb{Q}$-vector spaces.

**Literature-linked results**

- *theorem, exact match* — Balanced resolutions/coresolutions, balanced pairs (X, Y), admissibility predicates, and the associated Quillen exact structure. (6 declarations; Chen 2010; Estrada, Pérez & Zhu 2019)
- *theorem, exact match* — Duality of balanced pairs, identification of relative projectives and injectives with X and Y, Hom-exact characterization of conflations, and coproduct stability under AB4. (7 declarations; Chen 2010; Estrada, Pérez & Zhu 2019)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Chen 2010](https://doi.org/10.1016/j.jalgebra.2010.09.002), *Homotopy equivalences induced by balanced pairs*; [Estrada, Pérez & Zhu 2019](https://doi.org/10.1017/s0013091519000270), *Balanced pairs, cotorsion triplets and quiver representations*


### Morphism Cleft Extensions and Non-Faithful First-Projection Counterexamples

`PaperLib.CategoryTheory.Abelian.CleftExtension.Arrow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/CleftExtension/Arrow.lean) · 51 public theorems · 13 definitions · 671 lines

Building on `PaperLib.CategoryTheory.Abelian.CleftExtension.Basic`, this module constructs the morphism cleft extension `(Discrete (Fin 2) ⥤ C, Fin 2 ⥤ C)` on any abelian category `C`, proving that its induced endofunctors `F` and `G` are nilpotent of sharp index `2` while `e` is neither full nor an equivalence whenever `C` has a nonzero object. It also constructs the non-faithful exact first-projection retraction `pairFstProj : (Discrete (Fin 2) ⥤ C) ⥤ C` and proves it admits no cleft extension structure whenever `C` has a nonzero object, with concrete instantiations on `ModuleCat.{0} ℤ`.

**Main definitions**

- `PaperLib.CategoryTheory.Abelian.arrowForget`, `PaperLib.CategoryTheory.Abelian.arrowZeroSection`, `PaperLib.CategoryTheory.Abelian.arrowLeftAdjoint`, `PaperLib.CategoryTheory.Abelian.arrowAdjunction`, `PaperLib.CategoryTheory.Abelian.arrowSectionIso`, `PaperLib.CategoryTheory.Abelian.arrowCleftExtension`: morphism cleft extension on `Fin 2 ⥤ C`.
- `PaperLib.CategoryTheory.Abelian.arrowCleftExtensionFObjOneIso`, `PaperLib.CategoryTheory.Abelian.pairFirst`, `PaperLib.CategoryTheory.Abelian.pairSecond`: degree-one kernel identification and concentrated pair objects on `Discrete (Fin 2) ⥤ C`.
- `PaperLib.CategoryTheory.Abelian.pairFstProj`, `PaperLib.CategoryTheory.Abelian.pairZeroExt`, `PaperLib.CategoryTheory.Abelian.pairZeroExtCompFstProjIso`, `PaperLib.CategoryTheory.Abelian.pairZeroExtAdj`: first-projection functor, zero-extension section, and left adjunction on `Discrete (Fin 2) ⥤ C`.

**Main results**

- `PaperLib.CategoryTheory.Abelian.isZero_arrowCleftExtension_F_obj_zero`, `PaperLib.CategoryTheory.Abelian.isZero_arrowCleftExtension_F_iter_two_obj`, `PaperLib.CategoryTheory.Abelian.isZero_arrowCleftExtension_G_iter_two_obj`, `PaperLib.CategoryTheory.Abelian.isNilpotent_arrowCleftExtension_F`, `PaperLib.CategoryTheory.Abelian.isNilpotent_arrowCleftExtension_G`: sharp index-two nilpotency of `F` and `G` for `arrowCleftExtension C`.
- `PaperLib.CategoryTheory.Abelian.not_isZero_arrowCleftExtension_F_obj_of_not_isZero`, `PaperLib.CategoryTheory.Abelian.not_isZero_arrowCleftExtension_G_obj_of_not_isZero`, `PaperLib.CategoryTheory.Abelian.not_full_arrowCleftExtension_e_of_not_isZero`, `PaperLib.CategoryTheory.Abelian.not_isEquivalence_arrowCleftExtension_e_of_not_isZero`: sharpness and non-fullness witnesses whenever `C` has a nonzero object, together with concrete instantiations on `ModuleCat.{0} ℤ`.
- `PaperLib.CategoryTheory.Abelian.preservesHomology_pairFstProj`, `PaperLib.CategoryTheory.Abelian.not_faithful_pairFstProj_of_not_isZero`, `PaperLib.CategoryTheory.Abelian.not_epi_pairZeroExtAdj_counit_of_not_isZero`, `PaperLib.CategoryTheory.Abelian.not_exists_cleftExtension_pairFstProj_of_not_isZero`: exactness yet non-faithfulness of `pairFstProj C` and non-existence of any cleft extension with retraction `pairFstProj C` whenever `C` has a nonzero object, instantiated on `ModuleCat.{0} ℤ`.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*


### Cleft Extensions of Abelian Categories: Core Theory and Intertwining

`PaperLib.CategoryTheory.Abelian.CleftExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/CleftExtension/Basic.lean) · 45 public theorems · 23 definitions · 787 lines

A cleft extension of an abelian category `B` by an abelian category `A` (Beligiannis; Green, Psaroudakis, and Solberg) equips a faithful right-exact right adjoint `e : A ⥤ B` and its left adjoint `l : B ⥤ A` with a section `i : B ⥤ A` (`i ⋙ e ≅ 𝟭 B`). This module develops the core theory of cleft extensions: epimorphic counits, nilpotent endofunctors, exactness of `e` and `i`, the kernel endofunctor `G : A ⥤ A`, the induced base endofunctor `F := i ⋙ G ⋙ e : B ⥤ B`, the biproduct splitting `l ⋙ e ≅ 𝟭 B ⊞ F`, intertwining of all iterates (`e ⋙ iter F n ≅ iter G n ⋙ e`), nilpotency equivalence, and right exactness of `F` and `G`. Morphism cleft extensions and non-faithful projection counterexamples are formalized in `PaperLib.CategoryTheory.Abelian.CleftExtension.Arrow`.

**Main declarations**

- `CategoryTheory.Adjunction.mapCounitSplitEpi`, `CategoryTheory.Adjunction.epi_counit_of_faithful_right`: split epimorphism `e.map (adj.counit.app X)` and epimorphism `adj.counit` when `e` is faithful.
- `CategoryTheory.Functor.IsNilpotent`: nilpotency `∃ n ≥ 1, ∀ X, IsZero ((PaperLib.CategoryTheory.Functor.iter H n).obj X)`.
- `CategoryTheory.Abelian.CleftExtension`, `CategoryTheory.Abelian.CleftExtension.refl`, `CategoryTheory.Abelian.preservesFiniteColimits_right_tfae`: cleft extensions, identity cleft extension, and exactness characterization for `e`.
- `CategoryTheory.Abelian.CleftExtension.G`, `CategoryTheory.Abelian.CleftExtension.F`, `CategoryTheory.Abelian.CleftExtension.compObjBiprodIso`, `CategoryTheory.Abelian.CleftExtension.compBiprodIso`, `CategoryTheory.Abelian.CleftExtension.intertwineIterIso`, `CategoryTheory.Abelian.CleftExtension.isNilpotent_F_iff_isNilpotent_G`: induced endofunctors, biproduct decomposition, iterate intertwining, and nilpotency equivalence.

**Literature-linked results**

- *theorem, exact match* — Cleft extension structure on abelian categories, nilpotent endofunctors, biproduct splitting isomorphism, and iterated intertwining isomorphism. (5 declarations; Beligiannis 2000; Beligiannis 2000)
- *theorem, exact match* — Exactness criteria for cleft extensions and equivalence of nilpotence between the induced endofunctors F and G. (4 declarations; Beligiannis 2000; Beligiannis 2000)

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Beligiannis 2000](https://doi.org/10.1080/00927870008827104), *Cleft extensions of abelian categories and applications to ring theory*; [Beligiannis 2000](https://doi.org/10.1016/s0022-4049(99)00091-2), *On the relative homology of cleft extensions of rings and abelian categories*


### Salce Cotorsion Pairs and Special Approximations

`PaperLib.CategoryTheory.Abelian.CotorsionPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/CotorsionPair.lean) · 99 public theorems · 20 definitions · 1,035 lines

This module develops Salce cotorsion pairs $(\mathcal{A}, \mathcal{B})$, special precovers, and special preenvelopes in abelian categories admitting $\mathrm{Ext}$ groups, building on `CategoryTheory.ObjectProperty.extLeftOrthogonal`, `extRightOrthogonal`, `posExtLeftOrthogonal`, and `posExtRightOrthogonal`.

**Main declarations**

- `CategoryTheory.Abelian.IsExtOrthogonal`: degree-$n$ $\mathrm{Ext}$-orthogonality predicate $\mathrm{Ext}^n_{\mathcal{C}}(X, Y) = 0$ on objects $X, Y \in \mathcal{C}$.
- `CategoryTheory.Abelian.SpecialPrecover`, `CategoryTheory.Abelian.HasSpecialPrecover`, `CategoryTheory.Abelian.SpecialPreenvelope`, `CategoryTheory.Abelian.HasSpecialPreenvelope`: bundled short-exact data and existence predicates for special $\mathcal{A}$-precovers $0 \to B_0 \to A_0 \to M \to 0$ and special $\mathcal{B}$-preenvelopes $0 \to M \to B^0 \to A^0 \to 0$ relative to $(\mathcal{A}, \mathcal{B})$.
- `CategoryTheory.ObjectProperty.IsClosedUnderKernelsOfEpi`, `CategoryTheory.ObjectProperty.IsClosedUnderCokernelsOfMono`: closure of an object property under kernels of epimorphisms and cokernels of monomorphisms.
- `CategoryTheory.Abelian.IsCotorsionPair`, `CategoryTheory.Abelian.IsCompleteCotorsionPair`, `CategoryTheory.Abelian.IsHereditaryCotorsionPair`: Salce cotorsion pairs $\mathcal{A} = {}^{\perp_1}\mathcal{B} \wedge \mathcal{B} = \mathcal{A}^{\perp_1}$ and their completeness and hereditariness predicates.
- `CategoryTheory.Abelian.intMod`, `CategoryTheory.Abelian.mulTwoIntHom`, `CategoryTheory.Abelian.modTwoIntCoker`, `CategoryTheory.Abelian.modTwoIntCokerIsoZMod`, `CategoryTheory.Abelian.not_isClosedUnderCokernelsOfMono_isProjective_ab`, `CategoryTheory.Abelian.not_isClosedUnderKernelsOfEpi_isInjective_ab`, `CategoryTheory.Abelian.not_isCompleteCotorsionPair_top_top_ab`, `CategoryTheory.Abelian.not_isHereditaryCotorsionPair_top_top_ab`: canonical $\mathbf{Ab} = \mathbb{Z}\text{-}\mathbf{Mod}$ witnesses separating projectivity, injectivity, closure properties, special approximations, and $\mathrm{Ext}^1$-orthogonality.

**Literature-linked results**

- *theorem, exact match* — Resolving/coresolving closure predicates under kernels of epimorphisms and cokernels of monomorphisms. (2 declarations; Salce 1979; Enochs & Jenda 2000; Göbel & Trlifaj 2006)
- *theorem, exact match* — Short-exact characterization of kernel-of-epi and cokernel-of-mono closure and trivial complete hereditary Salce cotorsion pairs (Proj, All) and (All, Inj) in Ab. (7 declarations; Salce 1979; Enochs & Jenda 2000; Göbel & Trlifaj 2006)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Salce 1979](https://openalex.org/W3002678754), *Cotorsion theories for abelian groups*


### Diamond Categories, Epimorphism Quotient Posets, and the Categorical Moment Problem

`PaperLib.CategoryTheory.Abelian.DiamondCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/DiamondCategory.lean) · 86 public theorems · 43 definitions · 1,484 lines

Flags: 3 formalization caveats

Develops outgoing epimorphism quotient posets, Sawin--Wood diamond categories, permanence under equivalences, Cartesian products, and structured objects, and Rota--Möbius moment uniqueness under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`EpiOut`, `id`, `comp`, `le_iff`, `epi_of_fac`, `existsUnique_of_le`, `antisymmRel_iff`, `EpiQuotient`, `mk`, `mk_def`, `mkHom`, `mkHom_def`, `ind`, `mk_le_mk_iff`, `mk_eq_mk_iff`, `mk_id`, `mkHom_id`, `TargetIso`, `targetIso_mk_iff`, `targetIso_mkHom_iff`, `targetIso_top_iff`, `targetIso_iff_exists_hom`, `TargetIso.congr_right`, `congrIso`, `congrIso_top`, `targetIso_congrIso_iff`, `isIso_of_epi_endomorphism`, `epiSubtypeEquivTargetIsoProdAut`, `natCard_epi_eq_mul_aut`, `iicOrderIso`, `iicOrderIso_symm_apply_coe`, `iicOrderIso_top`, `targetIso_iicOrderIso_symm_iff`, `iccOrderIso`, `finite_of_epiOut`, `mu_comp_eq_mu_top`, `mu_iicOrderIso_symm_eq_mu_top`, `IsDiamondCategory`, `latticeIcc`, `IsoClass` …

**Literature-linked results**

- *theorem, exact match* — Outgoing epimorphism quotient posets, epimorphism and automorphism counts, categorical moment functions, Mobius sums, and well-behaved moment growth predicate (Sawin-Wood). (8 declarations; Sawin & Wood 2022)
- *theorem, exact match* — Product stability of well-behaved moments, Rota-Mobius moment inversion formula, and uniqueness of probability measures on isomorphism classes determined by well-behaved categorical moments. (5 declarations; Sawin & Wood 2022)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Sawin & Wood 2022](https://doi.org/10.48550/arxiv.2210.06279), *The moment problem for random objects in a category*


### Moment Convergence in Diamond Categories

`PaperLib.CategoryTheory.Abelian.DiamondMomentConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/DiamondMomentConvergence.lean) · 10 public theorems · 0 definitions · 828 lines

This module establishes analytic and probabilistic convergence tools for the categorical moment method in diamond categories: discrete Scheffé convergence without countability assumptions, a Helly diagonal subsequence principle on countable union supports, Fatou's lemma for nonnegative series, tail tightness from finite moment covers, and the Sawin–Wood moment convergence theorem under quadratic epimorphism-count domination. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `CategoryTheory.tendsto_tsum_abs_sub_of_tendsto_of_tsum_eq`, `CategoryTheory.tendsto_tsum_abs_sub_of_tendsto_of_tsum_le`, `CategoryTheory.tendsto_tsum_subtype_of_tendsto_tsum_abs_sub`: discrete Scheffé convergence in `ℓ¹` and restricted-series convergence over arbitrary subtypes.
- `CategoryTheory.exists_subseq_tendsto_of_nonneg_le`, `CategoryTheory.summable_and_tsum_le_of_tendsto`: Helly diagonal subsequence extraction on countable union supports and the discrete Fatou upper bound.
- `CategoryTheory.isTight_of_moment_cover`: tail tightness from finite linear moment covers.
- `CategoryTheory.tendsto_of_tight_of_epiCount_sq_le_sum`, `CategoryTheory.tendsto_of_moment_cover_of_epiCount_sq_le_sum`: pointwise and `ℓ¹` convergence of mass functions with converging well-behaved moments under quadratic epimorphism-count domination.
- `CategoryTheory.exists_unique_pmf_and_tendsto_of_moment_cover_of_epiCount_sq_le_sum`: existence, uniqueness, and pointwise/`ℓ¹` convergence of the limit probability mass function from moment covers.
- `CategoryTheory.tendsto_discrete_bool_of_diamondMomentConvergence`: concrete non-vacuity witness on `Discrete Bool`.

**Literature-linked results**

- *theorem, exact match* — Sawin-Wood moment convergence theorem in diamond categories: existence, uniqueness, and weak convergence of random objects from converging well-behaved moments. (6 declarations; Sawin & Wood 2022)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Sawin & Wood 2022](https://doi.org/10.48550/arxiv.2210.06279), *The moment problem for random objects in a category*


### Exceptional Objects and Exceptional Pairs in Linear Abelian Categories

`PaperLib.CategoryTheory.Abelian.ExceptionalPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/ExceptionalPair.lean) · 55 public theorems · 12 definitions · 757 lines

In a `k`-linear abelian category `C` admitting `Ext` groups (`HasExt.{w} C`), an object `E : C` is *exceptional* over `k` (`PaperLib.CategoryTheory.Abelian.IsExceptionalObject`) if `c ↦ c • 𝟙 E` from `k` to `E ⟶ E` is bijective and `Ext.{w} E E i` vanishes for `i ≥ 1`. An ordered pair `(E, F)` is an *exceptional pair* (`PaperLib.CategoryTheory.Abelian.IsExceptionalPair`) if `E` and `F` are exceptional and `Ext.{w} F E i` vanishes for `i ≥ 0`, and *strongly exceptional* (`PaperLib.CategoryTheory.Abelian.IsStronglyExceptionalPair`) if moreover `Ext.{w} E F i` vanishes for `i ≥ 1`. Building on `PaperLib.CategoryTheory.Linear.ScalarEndomorphism` and `TauCeti.Algebra.Homology.Ext.Basic`, we establish scalar endomorphism equivalences, rank and morphism obstructions, isomorphism invariance, division-ring criteria, and module-category witnesses. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.Abelian.IsExceptionalObject`: predicate asserting that `c ↦ c • 𝟙 E` is bijective and `Ext.{w} E E i = 0` for all `i ≥ 1`.
- `PaperLib.CategoryTheory.Abelian.IsExceptionalPair`: predicate asserting that `E` and `F` are exceptional and `Ext.{w} F E i = 0` for all `i : ℕ`.
- `PaperLib.CategoryTheory.Abelian.IsStronglyExceptionalPair`: predicate asserting that `(E, F)` is an exceptional pair and `Ext.{w} E F i = 0` for all `i ≥ 1`.
- `PaperLib.CategoryTheory.Abelian.IsExceptionalObject.scalarLinearEquiv`: canonical `k`-linear equivalence `k ≃ₗ[k] (E ⟶ E)` for an exceptional object `E`.
- `PaperLib.CategoryTheory.Abelian.IsExceptionalObject.scalarEndAlgEquiv`: canonical `k`-algebra equivalence `End E ≃ₐ[k] k` over a commutative ring `k`.
- `PaperLib.ModuleCat.prodFstIdeal`, `PaperLib.ModuleCat.prodSndIdeal`, `PaperLib.ModuleCat.prodFstIdealEndLinearEquiv`, `PaperLib.ModuleCat.prodSndIdealEndLinearEquiv`: factor ideals `k × {0}` and `{0} × k` in `ModuleCat.{u} (k × k)` together with their constructive endomorphism `k`-linear equivalences.

**Main results**

- `PaperLib.CategoryTheory.Abelian.isExceptionalObject_of_projective`, `PaperLib.CategoryTheory.Abelian.isStronglyExceptionalPair_of_projective`: projective criteria for exceptional objects and strongly exceptional pairs.
- `PaperLib.CategoryTheory.Abelian.IsExceptionalObject.rank_end_eq_one`, `PaperLib.CategoryTheory.Abelian.IsExceptionalObject.finrank_end_eq_one`, `PaperLib.CategoryTheory.Abelian.IsExceptionalObject.scalarEndAlgEquiv_apply`, `PaperLib.CategoryTheory.Abelian.IsExceptionalObject.id_ne_zero`, `PaperLib.CategoryTheory.Abelian.not_isExceptionalPair_self`, `PaperLib.CategoryTheory.Abelian.IsExceptionalPair.hom_eq_zero`, `PaperLib.CategoryTheory.Abelian.IsExceptionalPair.isEmpty_iso`: scalar evaluation, rank, non-vanishing, and reverse-morphism obstructions.
- `PaperLib.CategoryTheory.Iso.isExceptionalObject_iff`, `PaperLib.CategoryTheory.Iso.isExceptionalPair_iff`, `PaperLib.CategoryTheory.Iso.isStronglyExceptionalPair_iff`: isomorphism invariance.
- `PaperLib.CategoryTheory.Abelian.isExceptionalObject_iff_finrank_eq_one`, `PaperLib.CategoryTheory.Abelian.isExceptionalObject_iff_id_ne_zero_and_finrank_eq_one`, `PaperLib.CategoryTheory.Abelian.isExceptionalObject_iff_id_ne_zero_and_rank_eq_one`: division-ring criteria.
- `PaperLib.ModuleCat.isExceptionalObject_self`, `PaperLib.ModuleCat.not_isExceptionalObject_prod_self`, `PaperLib.ModuleCat.isStronglyExceptionalPair_prodFstIdeal_prodSndIdeal`, `PaperLib.ModuleCat.exists_isExceptionalPair_and_not_isStronglyExceptionalPair`: concrete module-category examples and the `A₂` quiver path-algebra separation witness.

**Sources**: [Bondal & Van den Bergh 2003](https://doi.org/10.17323/1609-4514-2003-3-1-1-36), *Generators and representability of functors in commutative and noncommutative geometry*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Global Homological Dimension of Abelian Categories

`PaperLib.CategoryTheory.Abelian.GlobalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/GlobalDimension.lean) · 47 public theorems · 6 definitions · 969 lines

This module develops the global homological dimension of an arbitrary abelian category `C`, unifying its projective and injective supremum descriptions, `Ext`-vanishing characterizations, derived-functor vanishing and top-degree epimorphism theorems, categorical equivalence invariance, semisimple and hereditary criteria, and the concrete bridge to `TauCeti.globalDimension` on module categories `ModuleCat R`.

**Main definitions**

- `PaperLib.CategoryTheory.HasGlobalHomologicalDimLT`: strict upper bound `< m` on the global homological dimension of an abelian category `C`.
- `PaperLib.CategoryTheory.HasGlobalHomologicalDimLE`: non-strict upper bound `≤ n` on the global homological dimension of an abelian category `C`.
- `PaperLib.CategoryTheory.globalHomologicalDim`: `WithBot ℕ∞`-valued global homological dimension of an abelian category `C`.
- `PaperLib.CategoryTheory.IsHomologicallyHereditary`: predicate asserting that an abelian category has global homological dimension at most `1`.

**Main results**

- `PaperLib.CategoryTheory.hasGlobalHomologicalDimLT_iff_forall_hasInjectiveDimensionLT`, `PaperLib.CategoryTheory.hasGlobalHomologicalDimLE_iff_forall_hasInjectiveDimensionLE`, `PaperLib.CategoryTheory.hasGlobalHomologicalDimLT_iff_subsingleton_ext`, `PaperLib.CategoryTheory.globalHomologicalDim_eq_iSup_injectiveDimension`: unconditional projective–injective balance via derived-category `Ext`.
- `PaperLib.CategoryTheory.globalHomologicalDim_eq_bot_iff`, `PaperLib.CategoryTheory.globalHomologicalDim_le_natCast_iff`, `PaperLib.CategoryTheory.globalHomologicalDim_lt_natCast_iff`, `PaperLib.CategoryTheory.globalHomologicalDim_eq_natCast_iff`, `PaperLib.CategoryTheory.globalHomologicalDim_eq_top_iff`: Galois characterizations of `globalHomologicalDim` in `WithBot ℕ∞`.
- Single-degree `Ext` detection under enough injectives or enough projectives (`hasGlobalHomologicalDimLT_iff_subsingleton_ext_single_of_enoughInjectives`, `hasGlobalHomologicalDimLT_iff_subsingleton_ext_single_of_enoughProjectives` in `PaperLib.CategoryTheory`).
- `PaperLib.CategoryTheory.Functor.isZero_rightDerived_obj_of_hasInjectiveDimensionLE`, `PaperLib.CategoryTheory.Functor.isZero_rightDerived_obj_of_hasGlobalHomologicalDimLE`, `PaperLib.CategoryTheory.Functor.isZero_leftDerived_obj_of_hasProjectiveDimensionLE`, `PaperLib.CategoryTheory.Functor.isZero_leftDerived_obj_of_hasGlobalHomologicalDimLE`, `PaperLib.CategoryTheory.Functor.epi_rightDerived_map_g_of_hasInjectiveDimensionLE`, `PaperLib.CategoryTheory.Functor.epi_rightDerived_map_g_of_hasGlobalHomologicalDimLE`, `PaperLib.CategoryTheory.Functor.epi_map_g_of_hasGlobalHomologicalDimLE_zero`: derived-functor vanishing above the homological bound and top-degree right-exactness of `RⁿF`.
- `PaperLib.CategoryTheory.Equivalence.hasGlobalHomologicalDimLT_iff`, `PaperLib.CategoryTheory.Equivalence.hasGlobalHomologicalDimLE_iff`, `PaperLib.CategoryTheory.Equivalence.isHomologicallyHereditary_iff`, `PaperLib.CategoryTheory.Equivalence.globalHomologicalDim_eq`: invariance of global homological dimension under equivalences of abelian categories.
- `PaperLib.CategoryTheory.hasGlobalHomologicalDimLE_zero_tfae`, `PaperLib.CategoryTheory.isHomologicallyHereditary_iff_projective_of_mono`, `PaperLib.CategoryTheory.injective_of_epi_of_hasInjectiveDimensionLE_one`, `PaperLib.CategoryTheory.isHomologicallyHereditary_iff_injective_of_epi`: semisimple (`≤ 0`) splitting characterization and dual hereditary (`≤ 1`) criteria.
- `PaperLib.ModuleCat.globalHomologicalDim_eq_globalDimension`, `PaperLib.ModuleCat.globalHomologicalDim_rat`, `PaperLib.ModuleCat.globalHomologicalDim_int`, `PaperLib.ModuleCat.globalHomologicalDim_zmod_four`: agreement with `TauCeti.globalDimension` and concrete witnesses on `ℚ`, `ℤ`, and `ZMod 4`.

**Literature-linked results**

- *theorem, close match* — Equates projective and injective supremum characterizations of global homological dimension, characterizes Ext and derived-functor vanishing, and bridges to module-category global dimension. (6 declarations; Auslander 1955; Grothendieck 1957; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Auslander 1955](https://doi.org/10.1017/s0027763000023291), *On the Dimension of Modules and Algebras (III): Global Dimension*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Finite-Support Biproduct Decompositions and Componentwise Projectivity in `GradedObject`

`PaperLib.CategoryTheory.Abelian.GradedObject.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/GradedObject/Projective.lean) · 24 public theorems · 1 definitions · 408 lines

Building on the single-degree and cosingle-degree evaluation adjunctions from `PaperLib.CategoryTheory.Functor.GradedObject.Single`, this module establishes:

1. **Finite-support biproduct decomposition (`hasFiniteBiproducts`, `biproductSingleIso`)**: in a preadditive category `C` with finite biproducts, `GradedObject J C` admits finite biproducts computed pointwise (`hasFiniteBiproducts`), and every graded object `X` vanishing outside `s : Finset J` decomposes canonically as `⨁ i : s, (single (i : J)).obj (X i) ≅ X` (`biproductSingleIso`), characterizing `X.HasFiniteSupport` up to isomorphism (`hasFiniteSupport_iff_exists_biproduct_single_iso`).
2. **Componentwise monomorphisms, epimorphisms, projectivity, and injectivity**: componentwise characterizations of `Mono`, `Epi`, `Projective`, and `Injective` in `GradedObject J C` (`mono_iff_forall_mono`, `epi_iff_forall_epi`, `projective_single_iff`, `injective_cosingle_iff`, `injective_single_iff`, `projective_iff_forall_projective`, `injective_iff_forall_injective`), together with concrete positive and negative witnesses in `GradedObject ℤ (ModuleCat.{0} ℤ)`.

**Main definitions**

- `PaperLib.CategoryTheory.GradedObject.hasFiniteBiproducts`, `PaperLib.CategoryTheory.GradedObject.biproductSingleIso`: pointwise finite biproducts and the canonical finite-support biproduct decomposition into single-degree summands.
- `PaperLib.CategoryTheory.GradedObject.evalPreservesMonomorphisms`, `PaperLib.CategoryTheory.GradedObject.evalPreservesEpimorphisms`: preservation of monomorphisms and epimorphisms by degreewise evaluation functors.

**Main results**

- `PaperLib.CategoryTheory.GradedObject.biproductSingleIso_hom_eq`, `PaperLib.CategoryTheory.GradedObject.biproductSingleIso_inv_eq`, `PaperLib.CategoryTheory.GradedObject.ι_biproductSingleIso_hom`, `PaperLib.CategoryTheory.GradedObject.biproductSingleIso_inv_π`, `PaperLib.CategoryTheory.GradedObject.hasFiniteSupport_iff_exists_biproduct_single_iso`: structural identities and finite-support characterization via finite biproducts of single-degree objects.
- `PaperLib.CategoryTheory.GradedObject.epi_of_epi_apply`, `PaperLib.CategoryTheory.GradedObject.mono_iff_forall_mono`, `PaperLib.CategoryTheory.GradedObject.epi_iff_forall_epi`, `PaperLib.CategoryTheory.GradedObject.projective_of_projective_single`, `PaperLib.CategoryTheory.GradedObject.projective_single_iff`, `PaperLib.CategoryTheory.GradedObject.injective_of_injective_cosingle`, `PaperLib.CategoryTheory.GradedObject.injective_cosingle_iff`, `PaperLib.CategoryTheory.GradedObject.injective_single_iff`, `PaperLib.CategoryTheory.GradedObject.projective_of_forall_projective`, `PaperLib.CategoryTheory.GradedObject.projective_iff_forall_projective`, `PaperLib.CategoryTheory.GradedObject.injective_of_forall_injective`, `PaperLib.CategoryTheory.GradedObject.injective_iff_forall_injective`: componentwise mono/epi, projectivity, and injectivity characterizations.
- `PaperLib.CategoryTheory.GradedObject.projective_single_moduleCat_int`, `PaperLib.CategoryTheory.GradedObject.not_isZero_single_moduleCat_int`, `PaperLib.CategoryTheory.GradedObject.exists_projective_and_mem_essImage_single_int`, `PaperLib.CategoryTheory.GradedObject.not_projective_single_moduleCat_zmod_two`, `PaperLib.CategoryTheory.GradedObject.exists_mem_essImage_single_and_not_projective_int`, `PaperLib.CategoryTheory.GradedObject.exists_projective_and_not_mem_essImage_single_int`: nontrivial positive and negative witnesses in `GradedObject ℤ (ModuleCat.{0} ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Proves that finite support is equivalent to being a finite biproduct of single-degree objects, and proves componentwise characterizations of monomorphisms, epimorphisms, projective objects, and injective objects in GradedObject. (6 declarations; Năstăsescu & Van Oystaeyen 1982)

**Sources**: [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Gröbner Enrichments, Noetherian Free Representations, and Functor-Category Chain Conditions

`PaperLib.CategoryTheory.Abelian.GrobnerFunctor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/GrobnerFunctor/Basic.lean) · 55 public theorems · 24 definitions · 968 lines

Formalizes `GrobnerEnrichment`, Noetherianity of free copower representations (`\label{le:free}`), Birkhoff ideal embeddings (`\label{le:ring}`), Krause's `TFAE` characterizations of locally Noetherian and locally finite functor categories (`\label{th:repnoeth-general}`, `\label{th:locfinite}`), and `[Nontrivial]` separation witnesses.

**Main declarations**

- `GrobnerEnrichment`, `GrobnerEnrichment.ofDualWellOrder`, `compRightOrderEmbedding`, `ofRefinement`, `LinearOrder.exists_tailPivot_of_wellFoundedGT`.
- `tailProj`, `tailImage`, `tailImage_antitone_outMor`, `isNoetherianObject_freeRepFunctor_obj`.
- `lowerSetSubfunctor`, `lowerSetOrderEmbedding`, `posetIdealOrderEmbedding`, `ModuleCat.freeRepPosetIdealOrderEmbedding`.
- `isLocallyNoetherianCat_functor_of_isNoetherianPoset`, `isLocallyNoetherianAbelian_functor_of_isNoetherianPoset`, `isLocallyNoetherianAbelian_functor_tfae`, `isLocallyNoetherianCat_functor_tfae`, `isLocallyFiniteCat_functor_of_finite_outMor`, `isLocallyFiniteAbelian_functor_of_finite_outMor`, `finite_antisymmetrization_outMor_of_isLocallyFiniteAbelian`, `isLocallyFiniteAbelian_functor_tfae`, `isLocallyFiniteCat_functor_tfae`.
- Witnesses: `not_exists_orderEmbedding_posetIdeal_zmod_one`, `isLocallyFiniteCat_fin_two_zmod_two`, `isLocallyNoetherianCat_nat_zmod_two`, `not_isLocallyFiniteAbelian_nat_zmod_two`, `ParallelNatArrow`, `ChaoticNat`.

**Literature-linked results**

- *theorem, exact match* — Grobner ordering enrichment on outgoing morphism sets and tail projection maps on free copower representations. (3 declarations; Sam & Snowden 2016; Popescu 1973; Krause 2021)
- *theorem, exact match* — Chain-condition characterizations for functor categories C -> B (locally Noetherian and locally finite abelian/Grothendieck) and separating witnesses. (7 declarations; Sam & Snowden 2016; Gabriel 1962; Roos 1969; Krause 2021)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Sam & Snowden 2016](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Roos 1969](https://doi.org/10.1007/bfb0080772), *Locally Noetherian categories and generalized strictly linearly compact rings. Applications*


### Outgoing Morphism Preorders, Functor-Category Subobjects, and Free Copower Representations

`PaperLib.CategoryTheory.Abelian.GrobnerFunctor.FreeCopower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/GrobnerFunctor/FreeCopower.lean) · 48 public theorems · 16 definitions · 929 lines

This module develops the general categorical infrastructure for free copower representation functors `freeRepFunctor C B x : B ⥤ (C ⥤ B)` and subobject lattices in functor categories `C ⥤ B`:

1. **Left-divisibility preorder on outgoing morphisms (`CategoryTheory.OutMor`)**: equips `OutMor C x := Σ y : C, (x ⟶ y)` with the canonical left-divisibility preorder (`p ≤ q ↔ ∃ χ : q.1 ⟶ p.1, q.2 ≫ χ = p.2`) and top element `⟨x, 𝟙 x⟩`.
2. **Pointwise subobject lattice API and Grothendieck functor categories**: constructs the componentwise evaluation order embedding `Subobject.evalOrderEmbedding` on `Subobject (F : C ⥤ B)`, transfers `HasSubobjectLUB` and `HasSubobjectAB5` from `B` to `C ⥤ B`, and proves that evaluation preserves all subobject least upper bounds.
3. **Free copower representation functors and adjunction (`\label{eq:adj}`, `\label{le:gen}`)**: defines `freeRepFunctor C B x`, canonical coproduct inclusions `freeRepIncl`, the adjunction `freeRepAdjunction C B x : freeRepFunctor C B x ⊣ (evaluation C B).obj x`, separation transfer to `C ⥤ B`, and the Grothendieck abelian instance `IsGrothendieckAbelian.{w} (C ⥤ B)` for small `C : Type w`.
4. **Finite generation and finite length (`\label{le:fg}`)**: defines split-monic summand subobjects `subCoprod`, proves that `freeRepFunctor C B x` preserves `IsFGObject`, and proves that when `Finite (OutMor C x)`, `freeRepFunctor C B x` sends finite-length objects in `B` to finite-length objects in `C ⥤ B`.

**Main declarations**

- `CategoryTheory.OutMor`, `CategoryTheory.OutMor.instPreorder`, `CategoryTheory.OutMor.le_iff`, `CategoryTheory.OutMor.comp_le`, `CategoryTheory.OutMor.instOrderTop`
- `CategoryTheory.Subobject.eval`, `CategoryTheory.Subobject.eval_inf`, `CategoryTheory.Subobject.evalOrderEmbedding`, `CategoryTheory.Subobject.ofEvalFamily`, `CategoryTheory.Subobject.eval_ofEvalFamily`, `CategoryTheory.Subobject.map_pullback_arrow_eq_inf`, `CategoryTheory.Subobject.map_arrow_inf`, `CategoryTheory.instHasSubobjectLUBFunctor`, `CategoryTheory.Subobject.isLUB_iff_forall_eval_isLUB`, `CategoryTheory.instHasSubobjectAB5Functor`
- `CategoryTheory.Abelian.freeRepFunctor`, `CategoryTheory.Abelian.freeRepIncl`, `CategoryTheory.Abelian.freeRepAdjunction`, `CategoryTheory.Abelian.isSeparating_freeRepFunctor`, `CategoryTheory.Abelian.isSeparating_freeRepFunctor_family`, `CategoryTheory.Abelian.instIsGrothendieckAbelianFunctor`, `CategoryTheory.Abelian.isGrothendieckAbelian_functor_of_univLE`
- `CategoryTheory.Abelian.subCoprod`, `CategoryTheory.Abelian.isFGObject_freeRepFunctor_obj`, `CategoryTheory.Abelian.isFiniteLengthObject_freeRepFunctor_obj_of_finite_outMor`

**Literature-linked results**

- *theorem, exact match* — Outgoing morphism preorder, pointwise subobject evaluation, AB5 and Grothendieck abelian instances for functor categories, and support subcoproducts. (5 declarations; Sam & Snowden 2016; Gabriel 1962; Popescu 1973)
- *theorem, exact match* — Separating family of free copower representations, Grothendieck property of functor categories, finite generation, and finite length under finite outgoing morphism sets. (5 declarations; Sam & Snowden 2016; Gabriel 1962; Popescu 1973)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Sam & Snowden 2016](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*


### Cartan–Eilenberg Resolutions and the Grothendieck Spectral Sequence

`PaperLib.CategoryTheory.Abelian.GrothendieckSpectral.CartanEilenbergComposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/GrothendieckSpectral/CartanEilenbergComposite.lean) · 23 public theorems · 23 definitions · 1,216 lines

This module develops Cartan–Eilenberg injective resolutions, the first and second spectral sequences of a first-quadrant cohomological double complex, the two hypercohomology spectral sequences of a left-exact functor, and the Grothendieck composite-functor spectral sequence in arbitrary abelian categories under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.GrothendieckSpectral.totalCohomologyInt`, `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplexFirstSpectralSeq`, `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplexSecondSpectralSeq`, `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplexFirstFiltration`, `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplexSecondFiltration`, `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplexFirstConverges`, `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplexSecondConverges`: packaging the column-filtration and row-filtration spectral sequences of a first-quadrant cohomological bicomplex `K : HomologicalComplex₂ C (ComplexShape.up ℕ) (ComplexShape.up ℕ)` into `Algebra.SpectralConvergence.ConvergesToFiltered` converging to `H^{p+q}(Tot(K))`.
- `PaperLib.CategoryTheory.GrothendieckSpectral.coboundariesObj`, `PaperLib.CategoryTheory.GrothendieckSpectral.coboundariesToCycles`, `PaperLib.CategoryTheory.GrothendieckSpectral.XToCoboundariesSucc`, `PaperLib.CategoryTheory.GrothendieckSpectral.CartanEilenbergResolution`, `PaperLib.CategoryTheory.GrothendieckSpectral.cartanEilenbergResolutionOfEnoughInjectives`: coboundary/cycle short exact sequences and Cartan–Eilenberg injective resolutions of any nonnegatively graded cochain complex `K` in an abelian category with enough injectives via `PaperLib.CategoryTheory.InjectiveResolution.horseshoe`.
- `PaperLib.CategoryTheory.GrothendieckSpectral.mapBicomplex`, `PaperLib.CategoryTheory.GrothendieckSpectral.CartanEilenbergResolution.mapRowHomologyIso`, `PaperLib.CategoryTheory.GrothendieckSpectral.CartanEilenbergResolution.hypercohomologyFirstE2Iso`, and `PaperLib.CategoryTheory.GrothendieckSpectral.CartanEilenbergResolution.hypercohomologySecondE2Iso` give the hypercohomology spectral sequences and `E_2`-page identifications of `G(I)`.
- `PaperLib.CategoryTheory.GrothendieckSpectral.compositeRightDerivedInt`: the integer-graded abutment for the Grothendieck spectral sequence.

**Main results**

- `PaperLib.CategoryTheory.GrothendieckSpectral.doubleComplex_firstSecond_e2`: both spectral sequences of a first-quadrant cohomological double complex converge to `H^{p+q}(Tot(K))` with `I_2^{p,q} ≅ H_h^p(H_v^q(K))` and `II_2^{p,q} ≅ H_v^p(H_h^q(K))`.
- `PaperLib.CategoryTheory.GrothendieckSpectral.cartanEilenberg_exists_of_enoughInjectives`: existence of Cartan–Eilenberg injective resolutions whenever `C` has enough injectives.
- `PaperLib.CategoryTheory.GrothendieckSpectral.hypercohomology_firstSecond_converges`: the two hypercohomology spectral sequences of an additive functor `G` applied to a Cartan–Eilenberg resolution of `K`.
- `PaperLib.CategoryTheory.GrothendieckSpectral.grothendieck_compositeFunctor_converges`, `PaperLib.CategoryTheory.GrothendieckSpectral.grothendieck_fiveTerm_exact`: the Grothendieck composite-functor spectral sequence `E_2^{p,q} = (R^p G)((R^q F)(A)) ⇒ R^{p+q}(G ∘ F)(A)` and its low-degree five-term exact sequence.
- `PaperLib.CategoryTheory.GrothendieckSpectral.exists_nontrivial_grothendieck_compositeFunctor`: concrete non-degenerate witness in `ModuleCat.{0} ℚ`.

**Literature-linked results**

- *theorem, exact match* — First and second spectral sequences of a double complex, Cartan-Eilenberg injective resolutions, and composite derived-functor abutment. (5 declarations; Cartan & Eilenberg 1956; Grothendieck 1957; Weibel 1994)
- *theorem, exact match* — Existence of Cartan-Eilenberg resolutions, convergence of the two hypercohomology spectral sequences, Grothendieck's composite-functor spectral sequence R^p G (R^q F) => R^{p+q}(G o F), and the five-term low-degree exact sequence. (4 declarations; Grothendieck 1957; Cartan & Eilenberg 1956; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Cartan & Eilenberg 1956, *Homological algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Locally Finite Abelian Categories: Chain Conditions and Serre Subobject Posets

`PaperLib.CategoryTheory.Abelian.LocallyFinite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/LocallyFinite/Basic.lean) · 57 public theorems · 21 definitions · 875 lines

This module develops complete subobject suprema (`HasSubobjectLUB`), finitely generated objects via directed subobject unions (`IsFGObject`, `isFGObject`), general (non-cocomplete) Noetherian, length, locally Noetherian, and locally finite abelian categories (`IsNoetherianAbelianCat`, `IsLengthAbelianCat`, `IsLocallyNoetherianAbelian`, `IsLocallyFiniteAbelian`), Grothendieck locally finite abelian categories (`IsLocallyFiniteCat`), small filtered posets of Serre and finite-length subobjects (`SerreSubobject`, `FiniteLengthSubobject`), and `ModuleCat` chain-condition bridges.

**Main declarations**

- `CategoryTheory.HasSubobjectLUB`, `CategoryTheory.IsFGObject`, `CategoryTheory.isFGObject`, `CategoryTheory.IsFGObject.iff_of_subobjectOrderIso`, `CategoryTheory.IsNoetherianObject.isFGObject`, `CategoryTheory.isFGObject_of_epi`, `ModuleCat.isFGObject_iff`: subobject LUBs, finitely generated objects via directed subobject unions, quotient and equivalence permanence, and `Module.Finite`.
- `CategoryTheory.IsNoetherianAbelianCat`, `CategoryTheory.IsLengthAbelianCat`, `CategoryTheory.IsLocallyNoetherianAbelian`, `CategoryTheory.IsLocallyFiniteAbelian`, `CategoryTheory.IsLocallyFiniteCat`: general and Grothendieck locally Noetherian and locally finite abelian categories, separating characterizations, and equivalence invariance.
- `CategoryTheory.SerreSubobject`, `CategoryTheory.FiniteLengthSubobject`, `CategoryTheory.FiniteLengthSubobject.isColimitCocone`: small filtered posets of Serre and finite-length subobjects and filtered colimit presentations in locally finite Grothendieck categories.
- `ModuleCat.isLocallyNoetherianAbelian_iff`, `ModuleCat.isLocallyFiniteCat_iff`, `ModuleCat.isLocallyFiniteAbelian_iff`: module-category chain-condition equivalences via Hopkins–Levitzki.

**Literature-linked results**

- *theorem, exact match* — Subobject completeness, finitely generated objects, and the filtered poset and colimit cocone of finite-length subobjects. (5 declarations; Gabriel 1962; Popescu 1973; Stenström 1975; Krause 2021)
- *theorem, exact match* — Compact-top characterization of finitely generated objects, directed union exhaustion by finite-length subobjects, and module-category characterizations via Noetherian and Artinian rings. (6 declarations; Gabriel 1962; Popescu 1973; Stenström 1975; Krause 2021)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*


### Subobject-Closed Embeddings, Indization, and Gabriel's Lex Completion

`PaperLib.CategoryTheory.Abelian.LocallyFinite.GabrielCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/LocallyFinite/GabrielCompletion.lean) · 14 public theorems · 15 definitions · 972 lines

This module develops transfer of chain conditions, well-poweredness, subobject LUBs, `(AB5)`, and local Noetherianity/local finiteness along fully faithful monomorphism-preserving functors with subobject-closed essential image (`Functor.subobjectOrderIsoOfEssImage`), the equivalence `Ind D ≌ (Dᵒᵖ ⥤ₗ AddCommGrpCat)` and `Ind.noetherianEquivalence`, and Gabriel's left-exact completion `GabrielCompletion.{w} A = (NoetherianSmallModel.{w} A)ᵒᵖ ⥤ₗ AddCommGrpCat.{w}` with its exact fully faithful subobject-closed embedding `gabrielLexFunctor` and equivalence on Noetherian objects `gabrielNoetherianEquivalence`.

**Main declarations**

- `CategoryTheory.Functor.subobjectOrderIsoOfEssImage`, `CategoryTheory.Functor.isLocallyNoetherianAbelian_of_essImage`, `CategoryTheory.Functor.isLocallyFiniteAbelian_of_essImage`: subobject order isomorphism and chain-condition transfer across subobject-closed embeddings and functor-category whiskering.
- `CategoryTheory.indEquivLeftExactAddCommGrp`, `CategoryTheory.Ind.instIsClosedUnderSubobjectsEssImageYoneda`, `CategoryTheory.Ind.instIsLocallyNoetherianCat`, `CategoryTheory.Ind.instIsLocallyFiniteCat`, `CategoryTheory.Ind.mem_essImage_yoneda_of_isNoetherianObject`, `CategoryTheory.Ind.noetherianEquivalence`: `Ind` completion of small Noetherian and length abelian categories.
- `CategoryTheory.NoetherianSmallModel`, `CategoryTheory.GabrielCompletion`, `CategoryTheory.gabrielIndFunctor`, `CategoryTheory.gabrielLexFunctor`, `CategoryTheory.gabrielNoetherianEquivalence`: Gabriel's completion `Lex((Noeth A)ᵒᵖ, Ab)` and exact subobject-closed embedding for locally Noetherian abelian categories with subobject LUBs and `(AB5)`.

**Literature-linked results**

- *theorem, exact match* — Subobject order isomorphism along a subobject-closed embedding, Gabriel's left-exact embedding into Lex((Noeth A)^op, Ab), and equivalence on Noetherian objects. (3 declarations; Gabriel 1962; Popescu 1973; Krause 2021)
- *theorem, exact match* — Reflection of Noetherianity, finite length, subobject AB5, local Noetherianity, and local finiteness along exact fully faithful subobject-closed embeddings. (5 declarations; Gabriel 1962; Popescu 1973; Krause 2021)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*


### Subobject (AB5), Directed Union Colimits, and Hom-Colimit Bijections

`PaperLib.CategoryTheory.Abelian.LocallyFinite.SubobjectAB5` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/LocallyFinite/SubobjectAB5.lean) · 9 public theorems · 6 definitions · 418 lines

This module develops the subobject-lattice `(AB5)` exactness condition `HasSubobjectAB5` (directed suprema in `Subobject X` distributing over binary meets), its satisfaction by Grothendieck abelian categories, equivalence invariance, colimit presentations of directed subobject unions via graph subobjects in `X ⊞ Z`, factorization of morphisms out of finitely generated objects, and the hom-colimit and double limit-colimit isomorphisms in `AddCommGrpCat`.

**Main declarations**

- `CategoryTheory.HasSubobjectAB5`, `CategoryTheory.HasSubobjectAB5.of_orderIso`, `CategoryTheory.Equivalence.hasSubobjectAB5_iff`, `CategoryTheory.IsGrothendieckAbelian.instHasSubobjectAB5`: subobject `(AB5)`, transfer along objectwise subobject order isomorphisms and equivalences, and Grothendieck instance.
- `CategoryTheory.Subobject.hom_ext_of_isLUB_top`, `CategoryTheory.Subobject.isColimitDirectedCocone`: epimorphic jointness and colimit presentation of directed subobject unions under subobject LUBs and `(AB5)`.
- `CategoryTheory.IsFGObject.exists_factors_of_isLUB_top`, `CategoryTheory.IsFGObject.isColimitCoyonedaDirectedCocone`, `CategoryTheory.IsFGObject.isColimitPreadditiveCoyonedaDirectedCocone`, `CategoryTheory.IsFGObject.colimitPreadditiveCoyonedaIso`, `CategoryTheory.Subobject.homIsoLimitColimit`: factorization out of finitely generated objects and the hom-colimit / double limit-colimit isomorphisms.

**Literature-linked results**

- *theorem, exact match* — Subobject-lattice AB5 axiom, Grothendieck instance, directed union colimit, and Hom-colimit / double limit-colimit isomorphisms. (5 declarations; Grothendieck 1957; Gabriel 1962; Stenström 1975)
- *theorem, exact match* — Directed supremum-meet distributivity characterization of subobject AB5 and factorization of morphisms from finitely generated objects through a directed union. (4 declarations; Grothendieck 1957; Gabriel 1962; Stenström 1975)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*


### Subquotient Closure, Functor-Category Transfer, and Separation Witnesses

`PaperLib.CategoryTheory.Abelian.LocallyFinite.Transfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/LocallyFinite/Transfer.lean) · 14 public theorems · 3 definitions · 518 lines

This module develops Krause's essential-smallness reduction via `subquotientClosure`, derives universal and fixed-universe functor-category transfer of `IsLocallyNoetherianAbelian` and `IsLocallyFiniteAbelian` from Grothendieck categories via `GabrielCompletion`, and provides `[Nontrivial]` and separating witnesses over `ModuleCat`.

**Main declarations**

- `CategoryTheory.listBiprod`, `CategoryTheory.listBiprodAppendIso`, `CategoryTheory.subquotientClosure`, `CategoryTheory.instEssentiallySmallSubquotientClosure`: finite-biproduct subquotient closure and essential smallness for locally small well-powered abelian categories.
- `CategoryTheory.IsLocallyNoetherianAbelian.functor_of_grothendieck`, `CategoryTheory.IsLocallyFiniteAbelian.functor_of_grothendieck`, `CategoryTheory.IsLocallyNoetherianAbelian.functor_of_grothendieck_fixedUniv`, `CategoryTheory.IsLocallyFiniteAbelian.functor_of_grothendieck_fixedUniv`: functor-category transfer of local Noetherianity and local finiteness from Grothendieck categories.
- `CategoryTheory.isLocallyFiniteCat_zmod_two`, `CategoryTheory.isLocallyNoetherianAbelian_and_not_isLocallyFiniteAbelian_int`, `CategoryTheory.isFGObject_and_not_isNoetherianObject_nat_arrow_int`, `CategoryTheory.not_isFGObject_finsupp_nat_int`, `CategoryTheory.isLocallyFiniteAbelian_and_not_hasCoproducts_noeth_zmod_two`, `CategoryTheory.not_hasSubobjectAB5_moduleCat_int_op`: non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Finite-biproduct subquotient closure of a small object family and its essential smallness in a locally small well-powered abelian category. (3 declarations; Gabriel 1962; Popescu 1973; Krause 2021)
- *theorem, exact match* — Transfer of local Noetherianity and local finiteness to functor categories via Gabriel's completion, with separating witness ModuleCat Z. (5 declarations; Gabriel 1962; Popescu 1973; Krause 2021; Roos 1969)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Roos 1969](https://doi.org/10.1007/bfb0080772), *Locally Noetherian categories and generalized strictly linearly compact rings. Applications*


### Locally Noetherian Grothendieck Categories and Stenström's Theorem

`PaperLib.CategoryTheory.Abelian.LocallyNoetherian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/LocallyNoetherian.lean) · 33 public theorems · 12 definitions · 802 lines

This module formalizes the subobject-lattice form of Grothendieck's AB5 exactness axiom, locally Noetherian Grothendieck abelian categories (`CategoryTheory.IsLocallyNoetherianCat`), filtered colimit presentations of arbitrary objects by their Noetherian subobjects, Stenström's characterization of Noetherian objects as finitely presentable objects, and the characterization of locally Noetherian module categories together with the infinite-product counterexample `ModuleCat (ℕ → ℤ)`.

**Main declarations**

- `CategoryTheory.IsGrothendieckAbelian.iSup_monoOver_inf_eq`, `CategoryTheory.Subobject.monoOverFunctor`, `CategoryTheory.IsGrothendieckAbelian.biSup_inf_eq_of_antitone`: AB5 commutativity of filtered suprema of subobjects with binary intersections and antitone linear-order specialization.
- `CategoryTheory.IsLocallyNoetherianCat`, `CategoryTheory.isLocallyNoetherianCat_iff`, `CategoryTheory.IsLocallyNoetherianCat.exists_noetherian_comp_ne`, `CategoryTheory.isLocallyNoetherianCat_iff_exists_noetherian_comp_ne`: locally Noetherian Grothendieck abelian categories and their morphism-separation characterization.
- `CategoryTheory.IsLocallyNoetherianCat.of_isSeparating`, `CategoryTheory.IsLocallyNoetherianCat.of_isSeparating_family`, `CategoryTheory.Equivalence.isLocallyNoetherianCat_iff`, `CategoryTheory.IsLocallyNoetherianCat.isSeparating_noetherianSubobject`, `CategoryTheory.isLocallyNoetherianCat_iff_exists_small_separating_family`: equivalence invariance and small Noetherian separating families via Noetherian subobjects of a separator.
- `CategoryTheory.Subobject.eq_top_of_isSeparating_imageSubobject_le`, `CategoryTheory.NoetherianSubobject`, `CategoryTheory.NoetherianSubobject.diagram`, `CategoryTheory.NoetherianSubobject.cocone`, `CategoryTheory.NoetherianSubobject.iSup_toSubobject_eq_top`, `CategoryTheory.NoetherianSubobject.isColimitCocone`, `CategoryTheory.IsLocallyNoetherianCat.isNoetherianObject_of_isFinitelyPresentable`: filtered colimit presentation of every object by its small poset of Noetherian subobjects.
- `CategoryTheory.IsGrothendieckAbelian.exists_comp_map_eq_zero_of_isColimit`, `CategoryTheory.IsGrothendieckAbelian.exists_comp_map_eq_of_isColimit`, `CategoryTheory.IsLocallyNoetherianCat.exists_hom_of_isColimit`, `CategoryTheory.IsLocallyNoetherianCat.isNoetherianObject_iff_isFinitelyPresentable`: filtered injectivity, filtered surjectivity, and Stenström's equivalence between Noetherian and finitely presentable objects.
- `ModuleCat.homRingEquiv`, `ModuleCat.coyonedaObjSelfIsoForget`, `ModuleCat.isFinitelyPresentable_self`, `ModuleCat.isSeparator_self`, `ModuleCat.isLocallyNoetherianCat_iff`, `ModuleCat.isLocallyNoetherianCat_int`, `ModuleCat.prefixZeroIdeal`, `ModuleCat.prefixZeroIdeal_lt_succ`, `ModuleCat.not_isNoetherianRing_nat_arrow_int`, `ModuleCat.not_isLocallyNoetherianCat_nat_arrow_int`: corepresentability of the forgetful functor on `ModuleCat R`, locally Noetherian module categories, and the non-locally-Noetherian Grothendieck abelian category `ModuleCat (ℕ → ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Locally Noetherian Grothendieck abelian category predicate and the small filtered poset of Noetherian subobjects. (3 declarations; Gabriel 1962; Roos 1969; Stenström 1975)
- *theorem, exact match* — AB5 lattice distributivity, Stenstrom's equivalence between Noetherian and finitely presentable objects in locally Noetherian Grothendieck categories, and characterization of ModuleCat R. (5 declarations; Gabriel 1962; Roos 1969; Stenström 1975)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Roos 1969](https://doi.org/10.1007/bfb0080772), *Locally Noetherian categories and generalized strictly linearly compact rings. Applications*


### Preradicals on Module Categories, Complete Lattice Structure, and Colon Products

`PaperLib.CategoryTheory.Abelian.ModulePreradical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/ModulePreradical.lean) · 87 public theorems · 11 definitions · 941 lines

This module develops preradicals on the category `ModuleCat.{v} R` of left `R`-modules over an arbitrary associative unital ring `R` (not assumed commutative). We bridge Stenström's abelian preradicals `CategoryTheory.Abelian.Preradical (ModuleCat.{v} R)` with concrete functorial submodule assignments via `ModuleCat.preradicalSubmodule` and `ModuleCat.ofSubmoduleFamily`, introduce the bundled carrier `ModuleCat.ModulePreradical.{v, u} R`, establish its order isomorphism with `Subobject (𝟭 (ModuleCat.{v} R))` and its objectwise `CompleteLattice` structure, construct the composition product `ModulePreradical.comp` (`*`) and colon coproduct `ModulePreradical.colon` together with the natural quotient linear equivalence `((σ.colon τ) X ⧸ (σ X).comap ((σ.colon τ) X).subtype) ≃ₗ[R] τ (ModuleCat.of R (X ⧸ σ X))` and subobject compatibility with `Abelian.Preradical.colon`, and furnish `ModulePreradical` API for `ModuleCat.torsionPreradical A r` and `ModuleCat.imagePreradical A r` over any commutative ring `A` (Stenström, *Rings of Quotients*, Ch. VI; Bican--Kepka--Němec, *Rings, Modules, and Preradicals*, Ch. I).

**Main declarations**

- `ModuleCat.preradicalSubmodule`, `ModuleCat.ofSubmoduleFamily`, `ModuleCat.preradicalSubmodule_ofSubmoduleFamily`.
- `ModuleCat.ModulePreradical`, `ModuleCat.ModulePreradical.toAbelianPreradical`, `CategoryTheory.Abelian.Preradical.toModulePreradical`, `ModuleCat.ModulePreradical.orderIsoSubobjectId`.
- `ModuleCat.ModulePreradical.instCompleteLattice`, `ModuleCat.ModulePreradical.comp`, `ModuleCat.ModulePreradical.colon`, `ModuleCat.ModulePreradical.colonQuotientEquiv`, `ModuleCat.ModulePreradical.colon_toAbelianPreradical_subobject`.
- `ModuleCat.mem_toModulePreradical_torsionPreradical_iff`, `ModuleCat.toModulePreradical_torsionPreradical_mul_self`, `ModuleCat.toModulePreradical_torsionPreradical_colon`, `ModuleCat.toModulePreradical_torsionPreradical_zero`, `ModuleCat.toModulePreradical_imagePreradical_eq_top_of_divisionRing_ne_zero`, `ModuleCat.bot_lt_toModulePreradical_torsionPreradical_lt_colon`.

**Literature-linked results**

- *theorem, exact match* — Concrete module preradicals, complete lattice instance, and order isomorphism with categorical preradicals / Subobject (1_{ModuleCat R}). (5 declarations; Stenström 1975; Lambek 1971)
- *theorem, exact match* — Compatibility of colon products and idempotence across the equivalence between module preradicals and abelian preradicals. (2 declarations; Stenström 1975; Lambek 1971)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Lambek 1971](https://doi.org/10.1007/bfb0061029), *Torsion Theories, Additive Semantics, and Rings of Quotients*


### Noetherian and Artinian Objects and Serre Subcategories

`PaperLib.CategoryTheory.Abelian.NoetherianObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/NoetherianObject.lean) · 48 public theorems · 2 definitions · 936 lines

This module develops subobject factorization and kernel–image equality criteria, top-element attainment for directed families in well-founded posets, permanence of Noetherian and Artinian objects under epimorphic quotients, isomorphisms, equivalences, short exact sequences, finite biproducts, finite coproducts, and finite subobject suprema in abelian categories, and the module-theoretic characterization and separating witnesses in `ModuleCat R` and `ModuleCat ℤ`.

**Main declarations**

- `CategoryTheory.Subobject.mk_le_iff_factors`, `CategoryTheory.Subobject.arrow_factors_iff_le`, `CategoryTheory.Subobject.imageSubobject_arrow_comp_congr`, `CategoryTheory.Subobject.factors_of_comp_cokernel_π_eq_zero`, `CategoryTheory.Subobject.eq_of_le_of_inf_kernelSubobject_eq_of_imageSubobject_eq`: subobject factorization equivalences, cokernel-vanishing lift, and the kernel–image equality criterion.
- `Directed.exists_eq_top_of_unique_upperBound`, `Directed.exists_eq_top_of_iSup_eq_top`: attainment of `⊤` by nonempty upward-directed families in posets with `WellFoundedGT`.
- `CategoryTheory.Subobject.imageSubobject_pullback_arrow_comp_of_epi`, `CategoryTheory.Subobject.pullback_obj_injective_of_epi`, `CategoryTheory.isNoetherianObject_of_epi`, `CategoryTheory.isArtinianObject_of_epi`, `CategoryTheory.isNoetherianObject_iff_of_iso`, `CategoryTheory.isArtinianObject_iff_of_iso`, `CategoryTheory.Equivalence.isNoetherianObject_functor_obj_iff`, `CategoryTheory.Equivalence.isArtinianObject_functor_obj_iff`: epimorphic pullback injectivity and quotient, isomorphism, and equivalence permanence of Noetherian and Artinian objects.
- `CategoryTheory.ShortComplex.subobject`, `CategoryTheory.ShortComplex.subobjectHomOfLE`, `CategoryTheory.ShortComplex.ShortExact.subobject`, `CategoryTheory.ShortComplex.ShortExact.eq_of_le_of_pullback_eq_of_imageSubobject_eq`: induced subobject short exact sequences and five-lemma rigidity.
- `CategoryTheory.ShortComplex.ShortExact.isNoetherianObject_X₂_iff`, `CategoryTheory.ShortComplex.ShortExact.isArtinianObject_X₂_iff`, `CategoryTheory.instIsSerreClassIsNoetherianObject`, `CategoryTheory.instIsSerreClassIsArtinianObject`, `CategoryTheory.isNoetherianObject_biprod`, `CategoryTheory.isArtinianObject_biprod`, `CategoryTheory.isNoetherianObject_biproduct`, `CategoryTheory.isArtinianObject_biproduct`, `CategoryTheory.isNoetherianObject_coprod`, `CategoryTheory.isArtinianObject_coprod`, `CategoryTheory.isNoetherianObject_coproduct`, `CategoryTheory.isArtinianObject_coproduct`, `CategoryTheory.Subobject.epi_coprod_desc_ofLE_sup`, `CategoryTheory.Subobject.isNoetherianObject_sup`, `CategoryTheory.Subobject.isArtinianObject_sup`, `CategoryTheory.Subobject.isNoetherianObject_finsetSup`, `CategoryTheory.Subobject.isArtinianObject_finsetSup`, `CategoryTheory.Subobject.isNoetherianObject_iSup`, `CategoryTheory.Subobject.isArtinianObject_iSup`: Serre subcategory instances, finite biproduct and coproduct closure, and finite subobject supremum closure.
- `CategoryTheory.Subobject.kernelSubobject_cokernel_π`, `CategoryTheory.Subobject.imageSubobject_sup_arrow_comp_cokernel_π`: cokernel–kernel identity and supremum image criterion.
- `ModuleCat.isNoetherianObject_iff`, `ModuleCat.isArtinianObject_iff`, `ModuleCat.isNoetherianObject_of`, `ModuleCat.isArtinianObject_of`, `ModuleCat.isNoetherianObject_self`, `ModuleCat.isArtinianObject_self`, `ModuleCat.not_isArtinianObject_int`, `ModuleCat.isArtinianObject_pruferGroup`, `ModuleCat.not_isNoetherianObject_pruferGroup`, `ModuleCat.not_isNoetherianObject_finsupp_nat`, `ModuleCat.not_isArtinianObject_finsupp_nat`: characterizations and concrete separating witnesses in `ModuleCat R` and `ModuleCat ℤ`.

**Literature-linked results**

- *theorem, exact match* — Serre subcategory instances for Noetherian and Artinian objects in any abelian category. (6 declarations; Stenström 1975; Popescu 1973; Anderson & Fuller 1992)
- *theorem, exact match* — Kernel-image equality criterion for subobjects, identification with Noetherian/Artinian modules, and separation of Noetherian vs. Artinian via Z and the Prufer group. (5 declarations; Stenström 1975; Popescu 1973; Anderson & Fuller 1992)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Chatters & Hajarnavis 1980](https://openalex.org/W623892742), *Rings with chain conditions*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Subobject Modularity and Jordan–Hölder Object Length

`PaperLib.CategoryTheory.Abelian.ObjectLength.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/ObjectLength/Basic.lean) · 20 public theorems · 5 definitions · 370 lines

In an abelian category `C`, binary meets and joins equip `Subobject X` with a bounded modular lattice structure. This module develops finitary supremum and infimum attainment under chain conditions, Dedekind modularity of `Subobject X`, interval order isomorphisms along monomorphisms and epimorphisms, finite-length objects `IsFiniteLengthObject`, Jordan–Hölder object length `objectLength`, short exact additivity, the Serre class instance, and Grassmann modularity. Categorical socle, radical, uniserial/local/colocal objects, and subobject-closed classes live in `PaperLib.CategoryTheory.Abelian.ObjectLength.Socle`, and `ModuleCat` bridges and concrete separating witnesses live in `PaperLib.CategoryTheory.Abelian.ObjectLength.ModuleBridge`.

**Main declarations**

- `WellFoundedGT.exists_finset_isLUB`, `WellFoundedLT.exists_finset_isGLB`: finitary supremum and infimum attainment under ascending and descending chain conditions.
- `CategoryTheory.instIsModularLatticeSubobject`, `CategoryTheory.Subobject.mapOrderIsoIcc`, `CategoryTheory.Subobject.pullbackOrderIsoIcc`: modularity of `Subobject X` and monomorphic and epimorphic interval order isomorphisms preserving covering relations.
- `CategoryTheory.IsFiniteLengthObject`, `CategoryTheory.isFiniteLengthObject`, `CategoryTheory.objectLength`, `CategoryTheory.ShortComplex.ShortExact.objectLength_eq_add`, `CategoryTheory.instIsSerreClassIsFiniteLengthObject`, `CategoryTheory.objectLength_biprod`, `CategoryTheory.Subobject.objectLength_sup_add_objectLength_inf`: finite-length objects, Jordan–Hölder object length, short exact additivity, Serre class instance, and Grassmann modularity.

**Literature-linked results**

- *theorem, exact match* — Modular lattice instance on Subobject X, monomorphism/epimorphism interval order isomorphisms, finite-length objects, and Jordan-Holder object length. (7 declarations; Stenström 1975; Anderson & Fuller 1992)
- *theorem, exact match* — Composition-series characterization of finite-length objects, additivity of length along short exact sequences, and modular identity l(U v V) + l(U ^ V) = l(U) + l(V). (5 declarations; Stenström 1975; Anderson & Fuller 1992)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*


### Module-Category Length, Socle, and Radical Bridges and Separating Witnesses

`PaperLib.CategoryTheory.Abelian.ObjectLength.ModuleBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/ObjectLength/ModuleBridge.lean) · 23 public theorems · 3 definitions · 339 lines

Building on `PaperLib.CategoryTheory.Abelian.ObjectLength.Socle`, this module establishes the agreement between categorical object length, socle, radical, top quotient, and uniseriality in `ModuleCat R` and their module-theoretic counterparts, together with concrete separating witnesses over `ZMod 4`, `ℚ × ℚ`, and `ℤ`.

**Main declarations**

- `ModuleCat.instCompleteLatticeSubobject`, `ModuleCat.objectLength_eq_length`, `ModuleCat.isFiniteLengthObject_iff`, `ModuleCat.subobjectModule_socle`, `ModuleCat.subobjectModule_radical`, `ModuleCat.topQuotientIso`, `ModuleCat.isUniserialObject_iff`: bridges between categorical and module-theoretic invariants in `ModuleCat R`.
- `ModuleCat.zmod_four_submodule_eq`, `ModuleCat.objectLength_zmod_four`, `ModuleCat.isUniserialObject_zmod_four`, `ModuleCat.socle_rat_prod`, `ModuleCat.jacobson_rat_prod`, `ModuleCat.not_isUniserialObject_rat_prod`, `ModuleCat.not_isFiniteLengthObject_int`: concrete separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Complete lattice structure on Subobject in ModuleCat R and canonical isomorphism with the module top quotient M / rad(M). (2 declarations; Anderson & Fuller 1992; Stenström 1975)
- *theorem, exact match* — Identification of categorical length, finite length, socle, radical, and uniseriality with Mathlib module invariants. (6 declarations; Anderson & Fuller 1992; Stenström 1975)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*


### Categorical and Module Socle, Radical, Uniserial Objects, and Subobject-Closed Classes

`PaperLib.CategoryTheory.Abelian.ObjectLength.Socle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/ObjectLength/Socle.lean) · 40 public theorems · 12 definitions · 548 lines

Building on `PaperLib.CategoryTheory.Abelian.ObjectLength.Basic`, this module develops module and categorical socle, Jacobson radical, top quotient, uniserial, local, and colocal objects, disjoint biproduct joins, coatom simplicity, and the Galois closure of subobject-closed object classes in abelian categories.

**Main declarations**

- `TauCeti.socle_eq_sSup_isAtom`, `TauCeti.socle_eq_bot_iff_subsingleton`, `Module.jacobson_def`, `Module.map_jacobson_linearEquiv`, `Module.jacobson_eq_top_iff_subsingleton`, `Module.topQuotient`, `LinearEquiv.topQuotientEquiv`, `Module.IsUniserial`: module socle, Jacobson radical, top quotient, and uniserial modules.
- `CategoryTheory.Subobject.socle`, `CategoryTheory.Subobject.radical`, `CategoryTheory.topQuotient`, `CategoryTheory.IsUniserialObject`, `CategoryTheory.IsLocalObject`, `CategoryTheory.IsColocalObject`, `CategoryTheory.Subobject.biprodIsoSup`, `CategoryTheory.Subobject.simple_cokernel_arrow_iff_isCoatom`: categorical socle, radical, top quotient, disjoint biproduct joins, and uniserial/local/colocal criteria.
- `CategoryTheory.ObjectProperty.IsSubobjectClosedClass`, `CategoryTheory.ObjectProperty.subobjectClassClosure`, `CategoryTheory.ObjectProperty.subobjectClassClosure_le_iff`, `CategoryTheory.ObjectProperty.subobjectClassClosure_sup_iff`: subobject-closed classes and Galois subobject closure.

**Literature-linked results**

- *theorem, exact match* — Categorical socle (supremum of atoms), radical (infimum of coatoms), top quotient, uniserial/local/colocal objects, and subobject-closed class closure. (9 declarations; Anderson & Fuller 1992; Stenström 1975)
- *theorem, exact match* — Atom/coatom formulas for socle and radical and local/colocal properties of Noetherian/Artinian uniserial objects. (5 declarations; Anderson & Fuller 1992; Stenström 1975)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*


### Preabelian, Semi-Abelian, Integral, and Quasi-Abelian Categories

`PaperLib.CategoryTheory.Abelian.Preabelian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Preabelian/Basic.lean) · 55 public theorems · 14 definitions · 987 lines

This module introduces preabelian categories (`PaperLib.CategoryTheory.Preabelian.IsPreabelian`) on top of Mathlib's `Preadditive` categories, establishes biproduct kernel–cokernel characterizations of pullback and pushout squares, defines Rump's nine structural classes (`IsLeftSemiAbelian`, `IsRightSemiAbelian`, `IsSemiAbelian`, `IsLeftIntegral`, `IsRightIntegral`, `IsIntegral`, `IsLeftQuasiAbelian`, `IsRightQuasiAbelian`, `IsQuasiAbelian`), and proves opposite-category duality and equivalence invariance under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.Preabelian.IsPreabelian`: preadditive category with finite products, all kernels, and all cokernels.
- `PaperLib.CategoryTheory.Preabelian.IsPullback.isLimitKernelFork`, `PaperLib.CategoryTheory.Preabelian.IsPushout.isColimitCokernelCofork`: limit kernel fork and colimit cokernel cofork induced by a pullback or pushout square via binary biproducts.
- `PaperLib.CategoryTheory.Preabelian.IsLeftSemiAbelian`, `PaperLib.CategoryTheory.Preabelian.IsRightSemiAbelian`, `PaperLib.CategoryTheory.Preabelian.IsSemiAbelian`, `PaperLib.CategoryTheory.Preabelian.IsLeftIntegral`, `PaperLib.CategoryTheory.Preabelian.IsRightIntegral`, `PaperLib.CategoryTheory.Preabelian.IsIntegral`, `PaperLib.CategoryTheory.Preabelian.IsLeftQuasiAbelian`, `PaperLib.CategoryTheory.Preabelian.IsRightQuasiAbelian`, `PaperLib.CategoryTheory.Preabelian.IsQuasiAbelian`: Rump's nine stability classes.

**Main results**

- `PaperLib.CategoryTheory.Preabelian.isPreabelian_iff`, `PaperLib.CategoryTheory.Preabelian.IsPreabelian.of_hasBinaryBiproducts`, `PaperLib.CategoryTheory.Preabelian.instIsPreabelianOfAbelian`, `PaperLib.CategoryTheory.Preabelian.hasFiniteBiproducts`, `PaperLib.CategoryTheory.Preabelian.instIsPreabelianOpposite`, `PaperLib.CategoryTheory.Preabelian.isPreabelian_opposite_iff`: finite (co)limit inheritance and opposite duality for preabelian categories.
- `PaperLib.CategoryTheory.Preabelian.biprod_lift_desc_neg_eq_zero_iff`, `PaperLib.CategoryTheory.Preabelian.isPullback_iff_isLimit_kernelFork`, `PaperLib.CategoryTheory.Preabelian.isPushout_iff_isColimit_cokernelCofork`: biproduct kernel and cokernel characterizations of pullback and pushout squares.
- `PaperLib.CategoryTheory.Preabelian.isLeftSemiAbelian_opposite_iff` through `PaperLib.CategoryTheory.Preabelian.isQuasiAbelian_opposite_iff`, and `PaperLib.CategoryTheory.Equivalence.isPreabelian` through `PaperLib.CategoryTheory.Equivalence.isQuasiAbelian_iff`: opposite duality and equivalence invariance for preabelian categories and Rump's nine classes.

**Sources**: [Rump 2001](https://openalex.org/W2263868324), *Almost abelian categories*; [Schneiders 1999](https://doi.org/10.24033/msmf.389), *Quasi-abelian categories and sheaves*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Preabelian Exactness, Induced Kernel/Cokernel Maps, and Bimorphism Calculus of Fractions

`PaperLib.CategoryTheory.Abelian.Preabelian.Exactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Preabelian/Exactness.lean) · 53 public theorems · 5 definitions · 807 lines

This module develops induced kernel and cokernel morphisms on commutative squares together with their opposite duality, Yakovlev's self-dual characterization of exact composable pairs in preabelian categories, the Kopylov--Wegner exactness and monomorphism lemmas for semi-abelian categories, and the Banica--Popescu / Rump / Buan--Marsh characterization of integral semi-abelian categories via base-change stability and calculi of fractions for bimorphisms under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- All public declarations below live in `namespace PaperLib.CategoryTheory.Preabelian`:
- `kernelMapOfCommSq`, `cokernelMapOfCommSq`: induced kernel and cokernel morphisms on commutative squares.
- `IsPreabelianExact`, `IsPreabelianCoexact`: Yakovlev exactness and coexactness of composable pairs.
- `bimorphisms`: morphism property of morphisms that are both monomorphisms and epimorphisms.

**Main results**

- All public declarations below live in `namespace PaperLib.CategoryTheory.Preabelian`:
- `kernelMapOfCommSq_comp_ι`, `kernelMapOfCommSq_unique`, `kernelMapOfCommSq_id`, `kernelMapOfCommSq_comp`, `π_comp_cokernelMapOfCommSq`, `cokernelMapOfCommSq_unique`, `cokernelMapOfCommSq_id`, `cokernelMapOfCommSq_comp`, `kernelMapOfCommSq_op`, `cokernelMapOfCommSq_op`, `epi_kernelMapOfCommSq_op_iff`, `mono_kernelMapOfCommSq_op_iff`, `mono_cokernelMapOfCommSq_op_iff`, `epi_cokernelMapOfCommSq_op_iff`, `isIso_kernelMapOfCommSq_of_isPullback`, `isIso_cokernelMapOfCommSq_of_isPushout`: properties, functoriality, pullback/pushout isomorphism bridges, and opposite duality for induced kernel/cokernel maps.
- `isPreabelianExact_iff_isPreabelianCoexact`, `isPreabelianExact_op_iff_isPreabelianCoexact`, `isPreabelianExact_op_iff`, `isPreabelianCoexact_op_iff`, `isPreabelianExact_of_epi_comp_kernel`, `isPreabelianCoexact_of_cokernel_comp_mono`, `isPreabelianExact_iff_isLimit_of_normalMono`, `isPreabelianCoexact_iff_isColimit_of_normalEpi`: Yakovlev's self-duality equivalence and normality/factorization bridges.
- `mono_of_isColimit_cokernel_of_isPreabelianExact`, `epi_of_isLimit_kernel_of_isPreabelianCoexact`, `isPreabelianExact_of_isPreabelianCoexact_comp_normalMono`, `isPreabelianCoexact_of_isPreabelianExact_normalEpi_comp`: Kopylov--Wegner exactness and monomorphism/epimorphism transfer lemmas.
- `isStableUnderBaseChange_bimorphisms_iff_hasRightCalculusOfFractions`, `isStableUnderCobaseChange_bimorphisms_iff_hasLeftCalculusOfFractions`, `isLeftIntegral_iff_isStableUnderBaseChange_bimorphisms`, `isRightIntegral_iff_isStableUnderCobaseChange_bimorphisms`, `isIntegral_iff_isStableUnderBaseChange_bimorphisms`, `isIntegral_iff_hasCalculusOfFractions_bimorphisms`, `hasLeftCalculusOfFractions_bimorphisms_iff_hasRightCalculusOfFractions`: characterizations of integral semi-abelian categories via bimorphism base-change stability and calculi of fractions.

**Literature-linked results**

- *theorem, exact match* — Self-duality of exactness in preabelian categories and equivalence between Rump integrality, pullback/pushout stability of bimorphisms, and calculus of fractions for bimorphisms. (3 declarations; Rump 2001; Kopylov & Wegner 2012)

**Sources**: [Rump 2001](https://openalex.org/W2263868324), *Almost abelian categories*; [Kopylov & Wegner 2012](https://doi.org/10.1007/s10485-011-9249-0), *On the notion of a semi-abelian category in the sense of Palamodov*; [Schneiders 1999](https://doi.org/10.24033/msmf.389), *Quasi-abelian categories and sheaves*


### Rump's Hierarchy, Coimage–Image Comparison, Symmetry Theorem, and Witnesses

`PaperLib.CategoryTheory.Abelian.Preabelian.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Preabelian/Hierarchy.lean) · 23 public theorems · 11 definitions · 991 lines

This module establishes the structural hierarchy of preabelian categories under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Strict hierarchy inclusions: every abelian category is quasi-abelian and integral; every (left/right) quasi-abelian category is (left/right) semi-abelian; and every (left/right) integral category is (left/right) semi-abelian.
2. Coimage–image comparison and balanced abelianity criterion: in a left (respectively right) semi-abelian category, `Abelian.coimageImageComparison f` is a monomorphism (respectively epimorphism); consequently, a Rump semi-abelian category is abelian if and only if every monic-epic morphism is an isomorphism.
3. Rump's Symmetry Theorem: in a right semi-abelian left integral category, every pushout of a monomorphism is a monomorphism (`IsRightIntegral`); dually for `IsLeftIntegral`; hence for any Rump semi-abelian category, `IsLeftIntegral C ↔ IsRightIntegral C ↔ IsIntegral C`.
4. Separation and non-vacuity witnesses: `ModuleCat.{0} ℤ` as an abelian (hence quasi-abelian and integral) witness, and the full subcategory `TorsionFreeAb` of torsion-free abelian groups in `ModuleCat.{0} ℤ` as a nontrivial quasi-abelian and integral category that is not abelian (`IsEmpty (Abelian TorsionFreeAb)`), witnessed by `2 • 𝟙 ℤ`.

**Main definitions**

- `PaperLib.CategoryTheory.Preabelian.abelianOfIsSemiAbelianOfForallIsIso`: abelian structure on a balanced Rump semi-abelian category.
- `PaperLib.CategoryTheory.Preabelian.torsionFreeProperty`, `PaperLib.CategoryTheory.Preabelian.TorsionFreeAb`, `PaperLib.CategoryTheory.Preabelian.torsionFreeInt`: full subcategory of torsion-free abelian groups in `ModuleCat.{0} ℤ` and its `ℤ` object.

**Main results**

- `PaperLib.CategoryTheory.Preabelian.isQuasiAbelian_of_abelian`, `PaperLib.CategoryTheory.Preabelian.isIntegral_of_abelian`, `PaperLib.CategoryTheory.Preabelian.isLeftSemiAbelian_of_isLeftQuasiAbelian`, `PaperLib.CategoryTheory.Preabelian.isRightSemiAbelian_of_isRightQuasiAbelian`, `PaperLib.CategoryTheory.Preabelian.isSemiAbelian_of_isQuasiAbelian`, `PaperLib.CategoryTheory.Preabelian.isLeftSemiAbelian_of_isLeftIntegral`, `PaperLib.CategoryTheory.Preabelian.isRightSemiAbelian_of_isRightIntegral`, `PaperLib.CategoryTheory.Preabelian.isSemiAbelian_of_isIntegral`: hierarchy inclusions.
- `PaperLib.CategoryTheory.Preabelian.mono_coimageImageComparison_of_isLeftSemiAbelian`, `PaperLib.CategoryTheory.Preabelian.epi_coimageImageComparison_of_isRightSemiAbelian`, `PaperLib.CategoryTheory.Preabelian.nonempty_abelian_iff_forall_isIso_of_mono_of_epi`: coimage–image comparison and balanced abelianity criterion.
- `PaperLib.CategoryTheory.Preabelian.isRightIntegral_of_isRightSemiAbelian_of_isLeftIntegral`, `PaperLib.CategoryTheory.Preabelian.isLeftIntegral_of_isLeftSemiAbelian_of_isRightIntegral`, `PaperLib.CategoryTheory.Preabelian.isLeftIntegral_iff_isRightIntegral`, `PaperLib.CategoryTheory.Preabelian.isIntegral_iff_isLeftIntegral`, `PaperLib.CategoryTheory.Preabelian.isIntegral_iff_isRightIntegral`: Rump's Symmetry Theorem.
- `PaperLib.CategoryTheory.Preabelian.isQuasiAbelian_moduleCatInt`, `PaperLib.CategoryTheory.Preabelian.instIsQuasiAbelianTorsionFreeAb`, `PaperLib.CategoryTheory.Preabelian.instIsIntegralTorsionFreeAb`, `PaperLib.CategoryTheory.Preabelian.isEmpty_abelian_torsionFreeAb`: positive abelian witness (`ModuleCat.{0} ℤ`) and non-abelian quasi-abelian integral witness (`TorsionFreeAb`).

**Literature-linked results**

- *theorem, exact match* — Inclusions in Rump's hierarchy of preabelian categories, bimorphism property of the coimage-image comparison in semi-abelian categories, and non-abelian quasi-abelianity of torsion-free abelian groups. (6 declarations; Rump 2001; Rump 2008; Schneiders 1999)

**Sources**: [Rump 2001](https://openalex.org/W2263868324), *Almost abelian categories*; [Rump 2008](https://doi.org/10.1112/blms/bdn080), *A counterexample to Raikov's conjecture*; [Schneiders 1999](https://doi.org/10.24033/msmf.389), *Quasi-abelian categories and sheaves*


### Product Categories of Preabelian Categories

`PaperLib.CategoryTheory.Abelian.Preabelian.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Preabelian/Product.lean) · 25 public theorems · 6 definitions · 732 lines

This module establishes componentwise characterizations of monomorphisms, epimorphisms, isomorphisms, kernels, cokernels, images, coimages, normal morphisms, and strict morphisms in the binary Cartesian product `C × D` of categories, proves that `C × D` is preabelian if and only if both `C` and `D` are preabelian, and proves exact componentwise inheritance for all nine classes in Rump's hierarchy of preabelian categories (left, right, and two-sided semi-abelian, integral, and quasi-abelian categories).

**Main definitions**

- All public declarations live in `namespace PaperLib.CategoryTheory.Preabelian`:
- `Prod.kernelIsLimit`, `Prod.cokernelIsColimit`, `instIsPreabelianProd`: componentwise limit/colimit forks and the `IsPreabelian (C × D)` instance.
- `Prod.kernelIso`, `Prod.cokernelIso`, `Prod.imageIso`, `Prod.coimageIso`: canonical product isomorphisms for kernels, cokernels, images, and coimages.
- `instIsLeftSemiAbelianProd` through `instIsQuasiAbelianProd`: product instances for all nine Rump classes.

**Main results**

- All public declarations live in `namespace PaperLib.CategoryTheory.Preabelian`:
- `Prod.mono_iff`, `Prod.epi_iff`, `Prod.isIso_iff`, `isPreabelian_prod_iff`, `Prod.coimageImageComparison_eq`: componentwise morphism and preabelian characterizations.
- `Prod.nonempty_normalMono_iff`, `Prod.nonempty_normalEpi_iff`, `Prod.isStrictMorphism_iff`: componentwise normal and strict morphism equivalences.
- `isLeftSemiAbelian_prod_iff`, `isRightSemiAbelian_prod_iff`, `isSemiAbelian_prod_iff`, `isLeftIntegral_prod_iff`, `isRightIntegral_prod_iff`, `isIntegral_prod_iff`, `isLeftQuasiAbelian_prod_iff`, `isRightQuasiAbelian_prod_iff`, `isQuasiAbelian_prod_iff`: exact componentwise inheritance equivalences for all nine Rump classes.

**Literature-linked results**

- *theorem, close match* — Binary Cartesian product C × D inherits preabelian, integral, and quasi-abelian structures if and only if both factors do. (3 declarations; Rump 2001; Schneiders 1999)

**Sources**: [Rump 2001](https://openalex.org/W2263868324), *Almost abelian categories*; [Schneiders 1999](https://doi.org/10.24033/msmf.389), *Quasi-abelian categories and sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Strict Morphisms, Normal Morphism Calculus, and Semi-Abelian Equivalences

`PaperLib.CategoryTheory.Abelian.Preabelian.Strictness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Preabelian/Strictness.lean) · 61 public theorems · 25 definitions · 1,084 lines

This module develops the calculus of normal monomorphisms, normal epimorphisms, strict morphisms, semi-stable kernels and cokernels, Rump's equivalent characterizations of one- and two-sided semi-abelian categories, and the Kopylov--Wegner bicartesianness and permanence theorems in preabelian categories under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- All public declarations below live in `namespace PaperLib.CategoryTheory.Preabelian`:
- `kernelOpIso`, `cokernelOpIso`, `imageOpIso`, `coimageOpIso`: opposite canonical isomorphisms for kernels, cokernels, images, and coimages.
- `IsStrictMorphism`, `IsSemiStableKernel`, `IsSemiStableCokernel`: strict morphisms and semi-stable kernels and cokernels.
- `coimageIsoOfNormalEpiMonoFactorisation`, `imageIsoOfEpiNormalMonoFactorisation`, `kernelIsoOfIsPullback`, `cokernelIsoOfIsPushout`, `imageCompNormalMonoIso`, `coimageNormalEpiCompIso`: canonical uniqueness and transport isomorphisms for factorizations, pullbacks, pushouts, and normal compositions.

**Main results**

- All public declarations below live in `namespace PaperLib.CategoryTheory.Preabelian`:
- `coimageImageComparison_op`, `nonempty_normalMono_op_iff`, `nonempty_normalEpi_op_iff`, `isStrictMorphism_op_iff`, `isSemiStableKernel_iff_isSemiStableCokernel_op`, `isSemiStableCokernel_iff_isSemiStableKernel_op`: opposite duality laws.
- `nonempty_abelian_of_forall_isStrictMorphism`, `isNormalMonoCategory_and_isNormalEpiCategory_iff_forall_isStrictMorphism`, `nonempty_abelian_iff_forall_isStrictMorphism`: abelianity via universal strictness.
- `isStrictMorphism_iff_exists_normalEpi_normalMono`, `mono_factorThruCoimage`, `epi_factorThruImage`, `isRightSemiAbelian_iff_forall_epi_coimageImageComparison`, `isLeftSemiAbelian_iff_forall_mono_coimageImageComparison`, `isSemiAbelian_iff_forall_bimorphism_coimageImageComparison`, `isLeftSemiAbelian_iff_exists_normalEpi_mono`, `isRightSemiAbelian_iff_exists_epi_normalMono`: Rump's semi-abelian equivalences.
- `nonempty_normalMono_comp`, `nonempty_normalEpi_comp`, `isPullback_of_isPushout_of_normalMono`, `isPushout_of_isPullback_of_normalEpi`, `IsSemiStableKernel.of_comp_normalMono`, `IsSemiStableCokernel.of_normalEpi_comp`, `IsStrictMorphism.of_comp_normalMono`, `IsStrictMorphism.of_normalEpi_comp`, `IsSemiStableKernel.of_isRightQuasiAbelian`, `IsSemiStableCokernel.of_isLeftQuasiAbelian`: Kopylov--Wegner composition, bicartesianness, and permanence theorems.

**Literature-linked results**

- *theorem, exact match* — Characterization of abelian categories among preabelian categories via strictness of all morphisms, bicartesianness of pushouts along normal monomorphisms, and semi-stability in quasi-abelian categories. (3 declarations; Schneiders 1999; Rump 2001; Kopylov & Wegner 2012)

**Sources**: [Schneiders 1999](https://doi.org/10.24033/msmf.389), *Quasi-abelian categories and sheaves*; [Rump 2001](https://openalex.org/W2263868324), *Almost abelian categories*; [Kopylov & Wegner 2012](https://doi.org/10.1007/s10485-011-9249-0), *On the notion of a semi-abelian category in the sense of Palamodov*


### Subfunctors of the Identity, Preradicals, and Radicals

`PaperLib.CategoryTheory.Abelian.Preradical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Preradical.lean) · 74 public theorems · 39 definitions · 994 lines

This module develops subfunctors and quotient functors of `𝟭 C` via copointed and pointed endofunctors, proves unconditional idempotence coherence, constructs associated cokernel quotient functors and kernel subfunctors, establishes radical--idempotence duality and kernel--cokernel correspondence with functorial short exact sequences, bridges subfunctors of `𝟭 C` with Stenström preradicals (`CategoryTheory.Abelian.Preradical`), `Subobject (𝟭 C)`, and functorial objectwise subobjects, and proves two-way separation of idempotence and radicality over `ZMod 4`.

**Main declarations**

- `CategoryTheory.CopointedEndofunctor.IsSubfunctorOfId`, `IsIdempotentSubfunctor`, `map_counit_app`, `isIdempotentSubfunctor_iff_isIdempotent`, `cokernelQuotient`, `IsRadical`, `isRadical_iff_isIdempotent_cokernelQuotient`, `cokernelQuotientKernelSubfunctorIso`, `shortExactSequenceFunctor`, `thinSkeletonSubfunctorOrderIsoSubobjectId`.
- `CategoryTheory.PointedEndofunctor.IsQuotientFunctorOfId`, `IsIdempotentQuotientFunctor`, `map_unit_app`, `isIdempotentQuotientFunctor_iff_isIdempotent`, `kernelSubfunctor`, `kernelSubfunctorCokernelQuotientIso`.
- `CategoryTheory.Abelian.Preradical.subobjectIdOrderIsoSubobjectFamily`, `isIdempotent_tfae`, `isRadical_iff_forall_isZero`, `isRadical_iff_isIdempotent_quotient`.
- `ModuleCat.torsionPreradical`, `ModuleCat.imagePreradical`, `ModuleCat.not_isRadical_torsionPreradical_zmodFour_two`, `ModuleCat.not_isIdempotent_imagePreradical_zmodFour_two`, `ModuleCat.not_isIdempotentSubfunctor_imagePreradical_zmodFour_two`, `ModuleCat.not_isIdempotentQuotientFunctor_torsionPreradical_zmodFour_two`.

**Literature-linked results**

- *theorem, exact match* — Subfunctors of the identity via copointed endofunctors, idempotent subfunctors, and scalar image preradicals. (4 declarations; Stenström 1975; Lambek 1971)
- *theorem, exact match* — Idempotence coherence for subfunctors of the identity and Z/4Z witnesses separating idempotent preradicals from radicals. (6 declarations; Stenström 1975; Lambek 1971)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Lambek 1971](https://doi.org/10.1007/bfb0061029), *Torsion Theories, Additive Semantics, and Rings of Quotients*


### Alpha and Omega Prototype Preradicals and Commutation with Direct Sums

`PaperLib.CategoryTheory.Abelian.PreradicalGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/PreradicalGenerators.lean) · 47 public theorems · 11 definitions · 531 lines

This module develops Bican--Kepka--Němec trace (`α_N^M`) and reject (`ω_N^M`) prototype preradicals on `ModuleCat.{v} R` over an arbitrary associative unital ring `R` (not assumed commutative), establishes their Galois adjunctions and canonical join/meet generation `σ = ⨆ M, α_{σ(M)}^M = ⨅ M, ω_{σ(M)}^M`, characterizes the triviality criteria `alphaPreradical M N = ⊥` and `omegaPreradical M N = ⊤`, and proves unconditional commutation of module and abelian preradicals with arbitrary direct sums `⨁ i : ι, M i` (`{ι : Type w}`, `{M : ι → Type v}`) and binary products `M₁ × M₂`.

**Main definitions**

- `ModuleCat.alphaSubmodule`, `ModuleCat.omegaSubmodule`: trace and reject prototype submodules `α_N^M(W) = ⨆ f : M →ₗ[R] W, N.map f` and `ω_N^M(W) = ⨅ f : W →ₗ[R] M, N.comap f`.
- `ModuleCat.alphaPreradical`, `ModuleCat.omegaPreradical`: trace and reject prototype module preradicals on `ModuleCat.{v} R`.
- `ModuleCat.ModulePreradical.directSumEquivUlift`, `ModuleCat.ModulePreradical.directSumEquiv`, `ModuleCat.ModulePreradical.prodEquiv`, `ModuleCat.preradicalSubmoduleDirectSumEquiv`: canonical `R`-linear equivalences commuting module and abelian preradicals with arbitrary direct sums and binary products.

**Main results**

- `ModuleCat.alphaPreradical_le_iff`, `ModuleCat.le_omegaPreradical_iff`, `ModuleCat.galoisConnection_alphaPreradical`, `ModuleCat.galoisConnection_omegaPreradical`: Galois adjunctions between prototype preradicals and evaluation at `M`.
- `ModuleCat.alphaPreradical_self_apply`, `ModuleCat.omegaPreradical_self_apply`, `ModuleCat.alphaPreradical_eq_bot_iff`, `ModuleCat.omegaPreradical_eq_top_iff`, `ModuleCat.ModulePreradical.eq_iSup_alphaPreradical`, `ModuleCat.ModulePreradical.eq_iInf_omegaPreradical`: evaluation recovery, triviality characterizations, and canonical join/meet generation of every module preradical.
- `ModuleCat.ModulePreradical.mem_directSum_ulift_iff`, `ModuleCat.ModulePreradical.mem_directSum_iff`, `ModuleCat.ModulePreradical.directSum_eq_iSup_ulift`, `ModuleCat.ModulePreradical.directSum_eq_iSup`, `ModuleCat.ModulePreradical.mem_prod_iff`, `ModuleCat.ModulePreradical.prod_eq`, `ModuleCat.mem_preradicalSubmodule_directSum_iff`, `ModuleCat.preradicalSubmodule_directSum`, `ModuleCat.preradicalSubmodule_prod`: unconditional commutation of module and abelian preradicals with arbitrary direct sums and binary products.

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*


### Recollements of Abelian Categories

`PaperLib.CategoryTheory.Abelian.Recollement.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Recollement/Basic.lean) · 38 public theorems · 26 definitions · 1,040 lines

This module develops Franjou–Pirashvili's theory of recollements of abelian categories. A recollement `(A, B, C)` consists of six additive functors `iStar : B ⥤ A`, `iLowerStar : A ⥤ B`, `iShriek : B ⥤ A`, `jShriek : C ⥤ B`, `jStar : B ⥤ C`, `jLowerStar : C ⥤ B` forming adjoint triples `iStar ⊣ iLowerStar ⊣ iShriek` and `jShriek ⊣ jStar ⊣ jLowerStar` with `iLowerStar`, `jShriek`, and `jLowerStar` fully faithful and `iLowerStar.essImage X ↔ IsZero (jStar.obj X)`.

**Main declarations**

- `CategoryTheory.Abelian.Recollement`: bundled abelian recollement structure.
- `CategoryTheory.Abelian.Recollement.isZero_jStar_iLowerStar`, `CategoryTheory.Abelian.Recollement.iStarCompILowerStarIso`, `CategoryTheory.Abelian.Recollement.idIsoILowerStarCompIShriek`, `CategoryTheory.Abelian.Recollement.idIsoJShriekCompJStar`, `CategoryTheory.Abelian.Recollement.jStarCompJLowerStarIso`: basic vanishing and unit/counit isomorphisms.
- `CategoryTheory.Abelian.Recollement.op`: opposite abelian recollement on `(Aᵒᵖ, Bᵒᵖ, Cᵒᵖ)`.
- `CategoryTheory.Abelian.Recollement.isZero_iStar_jShriek`, `CategoryTheory.Abelian.Recollement.isZero_iShriek_jLowerStar`, `CategoryTheory.Abelian.Recollement.isZero_iShriek_jShriek`, `CategoryTheory.Abelian.Recollement.isZero_iStar_jLowerStar`: Franjou–Pirashvili vanishing lemmas.
- `Recollement.preservesFiniteLimits_jShriek_of_preservesFiniteLimits_iStar`, `Recollement.preservesFiniteColimits_jLowerStar_of_preservesFiniteColimits_iShriek`: exactness propagation for `jShriek` and `jLowerStar`.
- `CategoryTheory.Abelian.Recollement.shortExact_jShriek_iStar`, `CategoryTheory.Abelian.Recollement.shortExact_iShriek_jStar`: canonical short exact localization sequences.
- `CategoryTheory.Abelian.Recollement.IsGood`: predicate recording left exactness of `iStar` and right exactness of `iShriek`.
- `CategoryTheory.Abelian.Recollement.prod`, `CategoryTheory.Abelian.Recollement.isGood_prod`, `CategoryTheory.Abelian.Recollement.arrow`, `CategoryTheory.Abelian.Recollement.not_isGood_arrow_moduleCat_rat`: product recollement (good) and morphism-category recollement over `ModuleCat.{0} ℚ` (non-good with exact `iShriek`).

**Literature-linked results**

- *theorem, exact match* — Bundled abelian recollement structure and the canonical recollement on an arrow category. (2 declarations; Franjou & Pirashvili 2004; Beilinson, Bernstein, Deligne & Gabber 1982; Psaroudakis & Vitória 2013)
- *theorem, exact match* — Essential-image vanishing characterization j* X = 0 &lt;=> X in essImage(i_*), product stability of good recollements, and non-goodness of nontrivial arrow recollements. (4 declarations; Franjou & Pirashvili 2004; Psaroudakis & Vitória 2013)

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Franjou & Pirashvili 2004](https://doi.org/10.4171/dm/156), *Comparison of abelian categories recollements*; [Beilinson, Bernstein, Deligne & Gabber 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR751966), *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Psaroudakis & Vitória 2013](https://doi.org/10.1007/s10485-013-9323-x), *Recollements of Module Categories*


### Ext Transfer, Canonical Splittings, and Complex Horseshoe Lemmas

`PaperLib.CategoryTheory.Abelian.Recollement.Ext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Recollement/Ext.lean) · 31 public theorems · 21 definitions · 1,265 lines

This module develops homological properties of abelian recollements `CategoryTheory.Abelian.Recollement`: preservation of projective objects, degree-$n$ $\mathrm{Ext}$ equivalences and vanishing along the recollement adjunctions, canonical biproduct splittings of the localization short exact sequences in a good recollement, and the one-sided complex horseshoe lemmas in arbitrary abelian categories with $\mathrm{Ext}$ groups.

**Main declarations**

- `CategoryTheory.Abelian.Recollement.instPreservesProjectiveObjectsIStar`, `CategoryTheory.Abelian.Recollement.instPreservesProjectiveObjectsJShriek`, `Recollement.preservesProjectiveObjects_jStar_of_preservesFiniteColimits_iShriek`, `Recollement.preservesProjectiveObjects_iLowerStar_of_preservesFiniteColimits_iShriek`: preservation of projective objects across recollement functors.
- `CategoryTheory.Abelian.Recollement.IsGood.preservesFiniteLimits_jShriek`, `CategoryTheory.Abelian.Recollement.IsGood.preservesFiniteColimits_jLowerStar`, `CategoryTheory.Abelian.Recollement.iStarIsoIShriek`, `CategoryTheory.Abelian.Recollement.jShriekIsoJLowerStar`, `CategoryTheory.Abelian.Recollement.inverseImage_iStar_eq_inverseImage_iShriek`: exactness propagation and canonical functor isomorphisms in a good recollement.
- `CategoryTheory.Abelian.Recollement.extEquivIStar`, `CategoryTheory.Abelian.Recollement.extEquivIShriek`, `CategoryTheory.Abelian.Recollement.extEquivJShriek`, `CategoryTheory.Abelian.Recollement.extEquivJLowerStar`: additive $\mathrm{Ext}^n$ adjunction equivalences and vanishing criteria.
- `CategoryTheory.Abelian.Recollement.nonempty_splitting_jShriek_iStar`, `CategoryTheory.Abelian.Recollement.nonempty_splitting_iShriek_jStar`, `CategoryTheory.Abelian.Recollement.biprodJShriekIStarIso`, `CategoryTheory.Abelian.Recollement.biprodIShriekJStarIso`: canonical biproduct splittings of the two recollement short exact sequences in a good recollement.
- `CategoryTheory.Abelian.horseshoe_complex_right`, `CategoryTheory.Abelian.horseshoe_complex_left`: Peng–Zhu–Huang complex horseshoe lemmas for semi-infinite cochain and chain complexes under $\mathrm{Ext}^1$-vanishing hypotheses.

**Literature-linked results**

- *theorem, exact match* — Projective-preservation instances and canonical biproduct splitting isomorphisms in an abelian recollement. (4 declarations; Franjou & Pirashvili 2004; Psaroudakis & Vitória 2013; Wang, Luo, Liu et al. 2024)
- *theorem, exact match* — Ext-orthogonality transfer and vanishing across recollement functors and one-sided complex horseshoe lemmas. (5 declarations; Franjou & Pirashvili 2004; Psaroudakis & Vitória 2013; Wang, Luo, Liu et al. 2024)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Franjou & Pirashvili 2004](https://doi.org/10.4171/dm/156), *Comparison of abelian categories recollements*; [Psaroudakis & Vitória 2013](https://doi.org/10.1007/s10485-013-9323-x), *Recollements of Module Categories*; [Wang, Luo, Liu et al. 2024](https://doi.org/10.48550/arxiv.2409.07026), *Wakamatsu tilting subcategories and weak support tau-tilting subcategories in recollements*


### Localization Exact Sequences in Abelian Recollements

`PaperLib.CategoryTheory.Abelian.Recollement.LocalizationSequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Recollement/LocalizationSequences.lean) · 11 public theorems · 0 definitions · 361 lines

This module proves Psaroudakis–Vitória's four-term localization exact sequences (Psaroudakis and Vitória, 2014, Proposition 2.8) for an arbitrary abelian recollement `CategoryTheory.Abelian.Recollement A B C`, without assuming exactness of `iStar` or `iShriek` (`Recollement.IsGood`):

1. For every `X : B`, the unit `R.adjIStarILowerStar.unit.app X : X ⟶ i_* i^* X` is an epimorphism, the counit `R.adjILowerStarIShriek.counit.app X : i_* i^! X ⟶ X` is a monomorphism, and the middle pairs `j_! j^* X ⟶ X ⟶ i_* i^* X` and `i_* i^! X ⟶ X ⟶ j_* j^* X` are exact.
2. Consequently, there exist objects `M', N' : A` and exact four-term sequences `0 ⟶ i_* M' ⟶ j_! j^* X ⟶ X ⟶ i_* i^* X ⟶ 0` and `0 ⟶ i_* i^! X ⟶ X ⟶ j_* j^* X ⟶ i_* N' ⟶ 0`.
3. A general separation theorem in `Recollement.arrow D` (specialized to `ModuleCat.{0} ℚ`) shows that `M'` is necessarily nonzero for `X = (Q₀ ⟶ 0)` whenever `¬ IsZero Q₀`, demonstrating that the four-term sequence does not collapse to three terms when the recollement is not good.

**Main results**

- `CategoryTheory.Abelian.Recollement.epi_iStar_unit`, `CategoryTheory.Abelian.Recollement.mono_iShriek_counit`: universal epimorphism and monomorphism properties of the closed-functor unit and counit.
- `CategoryTheory.Abelian.Recollement.exact_jShriek_counit_iStar_unit`, `CategoryTheory.Abelian.Recollement.exact_iShriek_counit_jStar_unit`: exactness of the canonical three-term sequences in any abelian recollement.
- `CategoryTheory.Abelian.Recollement.isZero_jStar_kernel_jShriek_counit`, `CategoryTheory.Abelian.Recollement.isZero_jStar_cokernel_jStar_unit`, `CategoryTheory.Abelian.Recollement.exists_exact_jShriek_jStar_iStar`, `CategoryTheory.Abelian.Recollement.exists_exact_iShriek_jStar_jLowerStar`: Psaroudakis–Vitória's four-term localization exact sequences.
- `PaperLib.CategoryTheory.Abelian.Recollement.not_isZero_of_exact_jShriek_counit_arrow`, `PaperLib.CategoryTheory.Abelian.Recollement.exists_nonzero_kernel_arrow_of_not_isZero`, `CategoryTheory.Abelian.Recollement.exists_nonzero_kernel_arrow_moduleCat_rat`: non-good separation theorems on `Fin 2 ⥤ D` and `Fin 2 ⥤ ModuleCat.{0} ℚ`.

**Literature-linked results**

- *theorem, exact match* — Exactness of the canonical unit-counit sequences and Psaroudakis-Vitoria four-term localization exact sequences in any abelian recollement. (8 declarations; Psaroudakis & Vitória 2013; Franjou & Pirashvili 2004; Beilinson, Bernstein, Deligne & Gabber 1982)

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Psaroudakis & Vitória 2013](https://doi.org/10.1007/s10485-013-9323-x), *Recollements of Module Categories*; [Franjou & Pirashvili 2004](https://doi.org/10.4171/dm/156), *Comparison of abelian categories recollements*; [Beilinson, Bernstein, Deligne & Gabber 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR751966), *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*


### Right-Acyclic Objects and Canonical Acyclic Resolutions

`PaperLib.CategoryTheory.Abelian.RightAcyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/RightAcyclic.lean) · 23 public theorems · 4 definitions · 665 lines

Let `F : C ⥤ D` be an additive functor between abelian categories, where `C` admits injective resolutions. An object `X : C` is *right-acyclic* for `F` (`PaperLib.CategoryTheory.Functor.isRightAcyclic F X`) if every positive right derived functor vanishes on `X`, i.e., `IsZero ((F.rightDerived (n + 1)).obj X)` for all `n : ℕ`.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.isRightAcyclic`: object property of `F`-right-acyclic objects.
- `PaperLib.CategoryTheory.Functor.rightDerivedObjIsoOfIsRightAcyclic`, `PaperLib.CategoryTheory.Functor.rightDerivedIsoOfIsRightAcyclic`: canonical computation of right derived functors from `isRightAcyclic`-resolutions.
- `PaperLib.CategoryTheory.Functor.mulTwoZModShortComplex`: the multiplication-by-2 short exact sequence `0 ⟶ ℤ ⟶ ℤ ⟶ ZMod 2 ⟶ 0` in `ModuleCat.{0} ℤ`.

**Main results**

- `PaperLib.CategoryTheory.Functor.instIsClosedUnderIsomorphismsIsRightAcyclic`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_of_injective`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_of_isZero`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_zero`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_of_retract`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_biprod`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_pi`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_of_preservesHomology`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_iff_of_iso`: unconditional permanence and closure properties of `isRightAcyclic F`.
- `PaperLib.CategoryTheory.Functor.epi_map_g_of_shortExact_of_isZero_rightDerived_one`, `PaperLib.CategoryTheory.Functor.shortExact_map_of_shortExact_of_isZero_rightDerived_one`, `PaperLib.CategoryTheory.Functor.shortExact_map_of_isRightAcyclic`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_X₂_of_shortExact`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_X₃_of_shortExact`: short-exact preservation under `R¹F(X₁) = 0` and closure of `isRightAcyclic F` under extensions and cokernels of monomorphisms.
- `PaperLib.CategoryTheory.Functor.quasiIso_map_of_isRightAcyclic`, `PaperLib.CategoryTheory.Functor.rightDerivedObjIsoOfIsRightAcyclic_hom_comp_homologyMap`, `PaperLib.CategoryTheory.Functor.rightDerivedObjIsoOfIsRightAcyclic_hom_naturality`, `PaperLib.CategoryTheory.Functor.rightDerivedIsoOfIsRightAcyclic_app`: quasi-isomorphism and naturality properties for right-acyclic resolutions.
- `PaperLib.CategoryTheory.Functor.shortExact_mulTwoZModShortComplex`, `PaperLib.CategoryTheory.Functor.isRightAcyclic_linearCoyoneda_int_self`, `PaperLib.CategoryTheory.Functor.not_shortExact_map_linearCoyoneda_zmodTwo_mulTwo`, `PaperLib.CategoryTheory.Functor.not_isRightAcyclic_linearCoyoneda_zmodTwo_int`: concrete `ModuleCat ℤ` non-vacuity and sharpness theorems.

**Literature-linked results**

- *theorem, exact match* — Right-acyclicity predicate (R^n F(X) = 0 for all n >= 1) and canonical isomorphism computing right derived functors from a right-acyclic resolution. (3 declarations; Grothendieck 1957; Weibel 1994; Kashiwara & Schapira 2006)
- *theorem, exact match* — Short-exact preservation on right-acyclic objects, two-out-of-three closure in short exact sequences, and quasi-isomorphism invariance of acyclic resolutions. (5 declarations; Grothendieck 1957; Weibel 1994; Kashiwara & Schapira 2006)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Cartan & Eilenberg 1956, *Homological algebra*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*


### Generated Serre Subcategories and Gabriel's Characterization of Serre Quotients

`PaperLib.CategoryTheory.Abelian.SerreQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/SerreQuotient.lean) · 49 public theorems · 10 definitions · 842 lines

This module develops the Galois closure operator generating the smallest Serre subcategory containing an arbitrary object property in an abelian category, together with Gabriel's universal exact-functor characterization of Serre quotient localizations, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Generated Serre subcategory (`PaperLib.CategoryTheory.ObjectProperty.serreClosure`)**: In any abelian category `A`, Serre classes (`ObjectProperty.IsSerreClass`) are closed under binary and arbitrary infima (`instIsSerreClassInf`, `instIsSerreClassIInf`). For any `P : ObjectProperty A`, `P.serreClosure` is the infimum of all Serre classes containing `P`. It is itself a Serre class (`instIsSerreClassSerreClosure`) and forms an idempotent closure operator satisfying `P.serreClosure ≤ Q ↔ P ≤ Q` for every Serre class `Q`. In particular, for any exact functor `G : A ⥤ B` into an abelian category `B`, `P.serreClosure ≤ G.kernel ↔ P ≤ G.kernel` and `P.serreClosure.isoModSerre.IsInvertedBy G ↔ P ≤ G.kernel`.
2. **Gabriel's characterization of Serre quotients** (`isLocalization_isoModSerre_iff_forall_isExactQuotientFor`): For an exact functor `F : A ⥤ A'` between abelian categories and a Serre class `C : ObjectProperty A`, `PaperLib.CategoryTheory.ExactFunctor.precomp F B : (A' ⥤ₑ B) ⥤ (A ⥤ₑ B)` denotes precomposition with `F`, and `IsExactQuotientFor C F B` asserts that `precomp F B` is full and faithful with essential image `{G : A ⥤ₑ B | C ≤ G.obj.kernel}`. We prove that:
- if `F.IsLocalization C.isoModSerre`, then `IsExactQuotientFor C F B` holds for every abelian category `B` in an arbitrary universe (`isExactQuotientFor_of_isLocalization`);
- conversely, `IsExactQuotientFor C F A'` and `IsExactQuotientFor C F C.isoModSerre.Localization` alone imply `F.IsLocalization C.isoModSerre` (`isLocalization_isoModSerre_of_isExactQuotientFor`);
- consequently, `F.IsLocalization C.isoModSerre` is equivalent both to `∀ (B : Type (max w u₁ v₁ u₂ v₂)) [SmallCategory B] [Abelian B], IsExactQuotientFor C F B` and to `∃ E : C.isoModSerre.Localization ≌ A', Nonempty (C.isoModSerre.Q ⋙ E.functor ≅ F)`.
3. **Abelian-group separation witnesses (`AddCommGrpCat.{0}`)**: For `isoZMod2 : ObjectProperty AddCommGrpCat.{0}` given by `X ↦ Nonempty (X ≅ ZMod 2)`, the extension `0 ⟶ ZMod 2 ⟶ ZMod 4 ⟶ ZMod 2 ⟶ 0` places `ZMod 4` in `serreClosure isoZMod2` while `¬ isoZMod2 (AddCommGrpCat.of (ZMod 4))`, whereas comparison with the Serre class `PaperLib.AddCommGrpCat.isFiniteObj` of finite abelian groups shows `¬ serreClosure isoZMod2 ℤ`, witnessing both strict inclusions `isoZMod2 < serreClosure isoZMod2 < ⊤` and `IsZero < serreClosure isoZMod2 < ⊤`.

**Main definitions**

- `PaperLib.CategoryTheory.ObjectProperty.instIsSerreClassInf`, `PaperLib.CategoryTheory.ObjectProperty.instIsSerreClassIInf`, `PaperLib.CategoryTheory.ObjectProperty.serreClosure`, `PaperLib.CategoryTheory.ObjectProperty.instIsSerreClassSerreClosure`: infimum stability of Serre classes and the generated Serre subcategory `serreClosure P`.
- `PaperLib.CategoryTheory.ExactFunctor.precomp`, `PaperLib.CategoryTheory.ExactFunctor.postcomp`, `PaperLib.CategoryTheory.ExactFunctor.postcompEquiv`: precomposition and postcomposition functors on bundled exact functors `⥤ₑ` and equivalence transfer.
- `PaperLib.CategoryTheory.ObjectProperty.IsExactQuotientFor`, `PaperLib.CategoryTheory.ObjectProperty.IsExactQuotientFor.fullyFaithful`: Gabriel's universal exact-quotient property.
- `PaperLib.AddCommGrpCat.isFiniteObj`, `PaperLib.AddCommGrpCat.instIsSerreClassIsFiniteObj`, `PaperLib.CategoryTheory.ObjectProperty.isoZMod2`: Serre class of finite abelian groups and the isomorphism class of `ℤ/2ℤ`.

**Main results**

- `PaperLib.CategoryTheory.ObjectProperty.serreClosure_le_iff`, `PaperLib.CategoryTheory.ObjectProperty.serreClosure_le_kernel_iff`, `PaperLib.CategoryTheory.ObjectProperty.isoModSerre_serreClosure_isInvertedBy_iff`: Galois property, exact-kernel characterization, and `isoModSerre`-inversion characterization of `serreClosure`.
- `PaperLib.CategoryTheory.ObjectProperty.isExactQuotientFor_iff_of_equivalence`, `PaperLib.CategoryTheory.ObjectProperty.isExactQuotientFor_of_isLocalization`, `PaperLib.CategoryTheory.ObjectProperty.isLocalization_isoModSerre_of_isExactQuotientFor`, `PaperLib.CategoryTheory.ObjectProperty.isLocalization_isoModSerre_iff_forall_isExactQuotientFor`, `PaperLib.CategoryTheory.ObjectProperty.isLocalization_isoModSerre_iff_exists_equivalence`, `PaperLib.CategoryTheory.ObjectProperty.tfae_isLocalization_isoModSerre`: Gabriel's universal characterization of Serre quotient functors, together with the `serreClosure` essential-image criterion (`essImage_precomp_iff_le_kernel_of_isLocalization_serreClosure`).
- `PaperLib.CategoryTheory.ObjectProperty.serreClosure_isoZMod2_zmod4`, `PaperLib.CategoryTheory.ObjectProperty.not_isoZMod2_zmod4`, `PaperLib.CategoryTheory.ObjectProperty.isoZMod2_lt_serreClosure`, `PaperLib.CategoryTheory.ObjectProperty.isZero_lt_serreClosure_isoZMod2`, `PaperLib.CategoryTheory.ObjectProperty.not_serreClosure_isoZMod2_int`, `PaperLib.CategoryTheory.ObjectProperty.serreClosure_isoZMod2_lt_top`: concrete non-vacuity and strict lattice separation witnesses in `AddCommGrpCat.{0}`.

**Literature-linked results**

- *theorem, exact match* — Smallest Serre subcategory generated by an object property and the universal exact-quotient property for exact functors annihilating C. (4 declarations; Gabriel 1962; Popescu 1973; Kashiwara & Schapira 2006)
- *theorem, exact match* — Gabriel's universal characterization of Serre quotient localization functors via exact-functor factorization, with abelian-group separation witness. (5 declarations; Gabriel 1962; Popescu 1973; Kashiwara & Schapira 2006)

**Sources**: [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*


### Subobject Image–Pullback Calculus and Subquotient Exactness in Abelian Categories

`PaperLib.CategoryTheory.Abelian.Subquotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/Subquotient.lean) · 40 public theorems · 6 definitions · 780 lines

This module develops the general subobject direct/inverse-image calculus and the functorial and exactness theory of categorical subquotients `U / P := coker(P ↣ U)` in an arbitrary abelian category `C`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Direct and inverse image identities**: adjunction equivalence `CategoryTheory.Subobject.exists_le_iff_le_pullback`, supremum/bottom/zero/identity preservation, the exact round-trip formulas `CategoryTheory.Subobject.pullback_exists_eq_sup_kernelSubobject` ($f^{-1}(f(S)) = S \vee \mathrm{Ker}(f)$) and `CategoryTheory.Subobject.exists_pullback_eq_inf_imageSubobject` ($f(f^{-1}(T)) = T \wedge \mathrm{Im}(f)$) for arbitrary morphisms `f : X ⟶ Y`, and composite identities `CategoryTheory.Subobject.exists_kernelSubobject_comp` and `CategoryTheory.Subobject.pullback_imageSubobject_comp`.
2. **Subquotients and canonical morphisms**: `CategoryTheory.Subobject.subquotient`, `CategoryTheory.Subobject.subquotientπ`, `CategoryTheory.Subobject.subquotientDesc`, `CategoryTheory.Subobject.subobjectLift`, and `CategoryTheory.Subobject.subquotientMap`, together with uniqueness, functoriality (`subquotientMap_id`, `subquotientMap_comp`), and commuting-square compatibility (`subquotientMap_comm_of_commSq`).
3. **Exactness, epimorphism, monomorphism, and isomorphism criteria**: exact identifications of the pullback image and kernel of `CategoryTheory.Subobject.subquotientMap`, yielding `CategoryTheory.Subobject.epi_subquotientMap_iff`, `CategoryTheory.Subobject.mono_subquotientMap_iff`, `CategoryTheory.Subobject.isIso_subquotientMap_iff`, `CategoryTheory.Subobject.subquotientMap_comp_eq_zero_iff`, and `CategoryTheory.Subobject.shortComplex_subquotientMap_exact_iff` ($e(U) \vee Q = f^{-1}(R) \wedge V$).
4. **Concrete separation examples**: nontrivial positive and negative examples in `ModuleCat (ZMod 2)` separating exact vs. non-exact subquotient sequences and isomorphic vs. non-isomorphic canonical subquotient maps.

**Main definitions**

- `CategoryTheory.Subobject.subquotient`, `CategoryTheory.Subobject.subquotientπ`, `CategoryTheory.Subobject.subquotientDesc`, `CategoryTheory.Subobject.subquotientIsoOfEq`: categorical subquotient `U / P`, canonical quotient epimorphism, universal descent, and canonical equality isomorphism.
- `CategoryTheory.Subobject.subobjectLift`, `CategoryTheory.Subobject.subquotientMap`: unique subobject lift and canonical induced morphism `U / P ⟶ V / Q` between subquotients.

**Main results**

- `CategoryTheory.Subobject.exists_le_iff_le_pullback`, `CategoryTheory.Subobject.exists_sup_obj`, `CategoryTheory.Subobject.exists_bot_obj`, `CategoryTheory.Subobject.exists_top_eq_imageSubobject`, `CategoryTheory.Subobject.exists_zero_obj`, `CategoryTheory.Subobject.pullback_zero_obj`, `CategoryTheory.Subobject.exists_id_obj`, `CategoryTheory.Subobject.pullback_exists_eq_sup_kernelSubobject`, `CategoryTheory.Subobject.exists_pullback_eq_inf_imageSubobject`, `CategoryTheory.Subobject.exists_kernelSubobject_comp`, `CategoryTheory.Subobject.pullback_imageSubobject_comp`: subobject direct and inverse image calculus in abelian categories.
- `CategoryTheory.Subobject.isZero_subquotient_iff`, `CategoryTheory.Subobject.exists_arrow_kernelSubobject_subquotientπ`, `CategoryTheory.Subobject.subquotientMap_id`, `CategoryTheory.Subobject.subquotientMap_comp`, `CategoryTheory.Subobject.subquotientMap_comm_of_commSq`, `CategoryTheory.Subobject.subquotientMap_zero`: zero criterion, kernel identification, functoriality, and commuting-square compatibility.
- `CategoryTheory.Subobject.exists_arrow_pullback_subquotientπ_imageSubobject_subquotientMap`, `CategoryTheory.Subobject.exists_arrow_pullback_subquotientπ_kernelSubobject_subquotientMap`, `CategoryTheory.Subobject.epi_subquotientMap_iff`, `CategoryTheory.Subobject.mono_subquotientMap_iff`, `CategoryTheory.Subobject.isIso_subquotientMap_iff`, `CategoryTheory.Subobject.subquotientMap_comp_eq_zero_iff`, `CategoryTheory.Subobject.shortComplex_subquotientMap_exact_iff`, `CategoryTheory.Subobject.shortComplex_subquotientMap_exact_of_eq`: exactness, epimorphism, monomorphism, and isomorphism criteria for canonical subquotient maps.
- `CategoryTheory.Subobject.exists_nontrivial_exact_subquotient_sequence`, `CategoryTheory.Subobject.exists_nontrivial_not_exact_subquotient_sequence`: concrete positive and negative separation examples in `ModuleCat.{0} (ZMod 2)`.

**Literature-linked results**

- *theorem, exact match* — Categorical subquotient U / P, canonical projection, universal descent, and induced morphism between subquotients. (5 declarations; Freyd 1964; Kashiwara & Schapira 2006)
- *theorem, exact match* — Direct/inverse image identities and exact subobject criteria for epimorphism, monomorphism, isomorphism, and exactness of induced subquotient maps. (7 declarations; Freyd 1964; Kashiwara & Schapira 2006)

**Sources**: Freyd 1964, *Abelian categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Subquotient Closure and Minimal Pairs for Exact Faithful Functors

`PaperLib.CategoryTheory.Abelian.SubquotientGenerator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/SubquotientGenerator/Basic.lean) · 23 public theorems · 5 definitions · 749 lines

For an exact, faithful `k`-linear functor `F : C ⥤ FGModuleCat.{w} k` on an abelian category `C` over a field `k`, this module establishes reflection of isomorphisms, preservation of monomorphisms and epimorphisms, strict monotonicity and well-foundedness of `Module.finrank k` on `Subobject X`, the subquotient closure `subquotientProp Z` generated by an object `Z : C`, and the `(Module.finrank k (F.obj Z)) ^ 2` dimension bound on minimal pairs `(P, p)` in `⟨Z⟩`.

**Main declarations**

- `CategoryTheory.SubquotientGenerator.reflects_isomorphisms_of_exact_faithful`, `CategoryTheory.SubquotientGenerator.reflectsIsomorphisms_of_exact_faithful`, `CategoryTheory.SubquotientGenerator.preservesMonomorphisms_of_exact`, `CategoryTheory.SubquotientGenerator.preservesEpimorphisms_of_exact`, `CategoryTheory.SubquotientGenerator.strictMono_finrank_subobject`, `CategoryTheory.SubquotientGenerator.wellFoundedLT_subobject`, `CategoryTheory.SubquotientGenerator.exists_minimal_subobject_mem`: reflection of isomorphisms, exactness preservation, subobject finrank strict monotonicity, and minimal subobjects.
- `CategoryTheory.SubquotientGenerator.subquotientProp`, `CategoryTheory.SubquotientGenerator.subquotientProp_self`, `CategoryTheory.SubquotientGenerator.subquotientProp_biprod`, `CategoryTheory.SubquotientGenerator.subquotientProp_biproduct`, `CategoryTheory.SubquotientGenerator.subquotientProp_le_of_mem`, `CategoryTheory.SubquotientGenerator.listBiprodIsoFin`, `CategoryTheory.SubquotientGenerator.biprodPiEquiv`: subquotient closure generated by `Z : C`, its abelian closure properties, and finite-biproduct coordinate equivalences.
- `CategoryTheory.SubquotientGenerator.IsMinimalPair`, `CategoryTheory.SubquotientGenerator.isMinimalPair_of_minimal_subobject`, `CategoryTheory.SubquotientGenerator.exists_subquotient_finrank_le_of_isMinimalPair`, `CategoryTheory.SubquotientGenerator.finrank_le_sq_of_isMinimalPair`: minimal pairs `(P, p)` in `⟨Z⟩` and the `(finrank (F.obj Z)) ^ 2` dimension bound.

**Literature-linked results**

- *theorem, exact match* — Abelian subcategory &lt;Z> generated by finite biproducts and subquotients of Z, and minimal pairs (P, p) in &lt;Z> for Tannakian reconstruction. (2 declarations; Deligne & Milne 1982)
- *theorem, exact match* — Isomorphism reflection, strict monotonicity of fiber dimension on subobjects, and Deligne-Milne quadratic dimension bound dim_k F(P) &lt;= (dim_k F(Z))^2 for minimal pairs. (5 declarations; Deligne & Milne 1982)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*


### Natural Endomorphisms and Restriction Surjectivity on Subquotient Closures

`PaperLib.CategoryTheory.Abelian.SubquotientGenerator.NatEndRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/SubquotientGenerator/NatEndRestriction.lean) · 8 public theorems · 4 definitions · 713 lines

For an exact, faithful `k`-linear functor `F : C ⥤ FGModuleCat.{w} k` on an abelian category `C` over a field `k`, this module defines the `k`-algebra `NatEndOn P F` of natural endomorphisms of `F` restricted to an `ObjectProperty C` subcategory `P`, proves the algebra equivalence `NatEndOn (subquotientProp Z) F ≃ₐ[k] (End Q)ᵐᵒᵖ` for any universal minimal pair `(Q, q)` of `Z`, deduces finite-dimensionality of `NatEndOn (subquotientProp Z) F`, and proves surjectivity of the restriction homomorphism `NatEndOn (subquotientProp W) F →ₐ[k] NatEndOn (subquotientProp Z) F` whenever `Z ∈ ⟨W⟩`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.SubquotientGenerator.NatEndOn`: `k`-algebra `CategoryTheory.End (P.ι ⋙ F)` of natural endomorphisms of `F` restricted to `P : ObjectProperty C`.
- `CategoryTheory.SubquotientGenerator.natEndOnRestrict`: restriction `k`-algebra homomorphism `NatEndOn P₂ F →ₐ[k] NatEndOn P₁ F` along an inclusion `P₁ ≤ P₂`.
- `CategoryTheory.SubquotientGenerator.natEndOnEquivEndOp`: `k`-algebra isomorphism `NatEndOn (subquotientProp Z) F ≃ₐ[k] (End Q)ᵐᵒᵖ` for a universal minimal pair `(Q, q)` of `Z`.

**Main results**

- `CategoryTheory.SubquotientGenerator.natEndOnRestrict_app`: componentwise formula for `natEndOnRestrict`.
- `PaperLib.CategoryTheory.SubquotientGenerator.natEndOnEquivEndOp_apply`, `CategoryTheory.SubquotientGenerator.natEndOnEquivEndOp_symm_app`, `CategoryTheory.SubquotientGenerator.natEndOn_app_eq_endOpAction`: forward/inverse formulas and recovery of every component `η_Y` as the `(End Q)ᵐᵒᵖ`-action `endOpAction`.
- `CategoryTheory.SubquotientGenerator.finiteDimensional_natEndOn`: finite-dimensionality of `NatEndOn (subquotientProp Z) F` over `k`.
- `CategoryTheory.SubquotientGenerator.natEndOnRestrict_subquotientProp_surjective`: surjectivity of restriction `NatEndOn (subquotientProp W) F →ₐ[k] NatEndOn (subquotientProp Z) F` when `Z ∈ ⟨W⟩`.
- `CategoryTheory.SubquotientGenerator.nonvacuity_fgModuleCat_rat`: concrete witness in `FGModuleCat.{0} ℚ` with `W = ℚ²`, `Z = ℚ`, and `F = 𝟭`.

**Literature-linked results**

- *theorem, exact match* — Algebra of natural endomorphisms of a fiber functor restricted to an object property, restriction homomorphism, and k-algebra isomorphism with (End Q)^op. (3 declarations; Deligne & Milne 1982)
- *theorem, exact match* — Finite-dimensionality of End(F|_{&lt;Z>}) and surjectivity of restriction along inclusions of subquotient closures (key step in Tannakian coalgebra reconstruction). (3 declarations; Deligne & Milne 1982)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*


### Projective Generator and Endomorphism-Opposite Fullness on Subquotient Closures

`PaperLib.CategoryTheory.Abelian.SubquotientGenerator.ProjectiveGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/SubquotientGenerator/ProjectiveGenerator.lean) · 14 public theorems · 6 definitions · 659 lines

For an exact, faithful `k`-linear functor `F : C ⥤ FGModuleCat.{w} k` on an abelian category `C` and any object `Z : C`, this module constructs a universal minimal pair `(Q, q)` in `⟨Z⟩`, establishes the evaluation isomorphism `evalAtGen : (Q ⟶ Y) ≃ₗ[k] F.obj Y` for `Y ∈ ⟨Z⟩`, defines the canonical `(End Q)ᵐᵒᵖ`-action on `F.obj Y`, and proves `(End Q)ᵐᵒᵖ`-invariant submodule realization and fullness of `F` on `⟨Z⟩` for `(End Q)ᵐᵒᵖ`-equivariant linear maps.

**Main declarations**

- `CategoryTheory.SubquotientGenerator.IsUniversalMinimalPair`, `CategoryTheory.SubquotientGenerator.exists_universalMinimalPair`, `CategoryTheory.SubquotientGenerator.evalAtGen`, `CategoryTheory.SubquotientGenerator.evalAtGen_symm_map_hom`: maximal minimal pair `(Q, q)` and evaluation equivalence `(Q ⟶ Y) ≃ₗ[k] F.obj Y` on `⟨Z⟩`.
- `CategoryTheory.SubquotientGenerator.endOpAction`, `CategoryTheory.SubquotientGenerator.endOpAction_map_hom`, `CategoryTheory.SubquotientGenerator.exists_subobject_of_endOpInvariant`, `CategoryTheory.SubquotientGenerator.existsUnique_hom_of_endOpEquivariant`: `(End Q)ᵐᵒᵖ`-action, submodule realization, and fullness for equivariant maps.

**Literature-linked results**

- *theorem, exact match* — Universal minimal pair (Q, q) in &lt;Z>, evaluation isomorphism Hom(Q, X) ~= F(X), and induced (End Q)^op action on F(X). (3 declarations; Deligne & Milne 1982)
- *theorem, exact match* — Existence of a maximal/universal minimal pair in &lt;Z>, correspondence of (End Q)^op-invariant subspaces with subobjects, and fullness/faithfulness on (End Q)^op-equivariant maps. (3 declarations; Deligne & Milne 1982)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Popescu 1973](https://openalex.org/W1537260518), *Abelian categories with applications to rings and modules*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*


### Support $\tau$-Tilting Subcategories and $\tau$-Cotorsion Torsion Triples

`PaperLib.CategoryTheory.Abelian.TauTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/TauTilting.lean) · 72 public theorems · 8 definitions · 1,106 lines

This module formalizes the quotient closure `CategoryTheory.ObjectProperty.fac` ($\mathrm{Fac}(M)$), weak support $\tau$-tilting and support $\tau$-tilting subcategories (`CategoryTheory.Abelian.IsWeakSupportTauTilting`, `CategoryTheory.Abelian.IsSupportTauTilting`), $\tau$-cotorsion torsion triples (`CategoryTheory.Abelian.IsTauCotorsionTorsionTriple`), the Asadollahi–Sadeghi–Treffinger bijection between isomorphism- and retract-closed support $\tau$-tilting subcategories and $\tau$-cotorsion torsion triples in an abelian category with enough projectives, and concrete positive and sharpness witnesses over `ModuleCat.{0} ℚ` and `ModuleCat.{0} ℚ × ModuleCat.{0} ℚ`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.ObjectProperty.fac`: quotient closure $\mathrm{Fac}(M)$ of an object property `M : ObjectProperty C`.
- `CategoryTheory.Abelian.IsWeakSupportTauTilting`, `CategoryTheory.Abelian.IsSupportTauTilting`, `CategoryTheory.Abelian.IsTauCotorsionTorsionTriple`: weak support $\tau$-tilting and support $\tau$-tilting subcategories and $\tau$-cotorsion torsion triples.
- `CategoryTheory.Abelian.tauCotorsionTorsionTripleEquivSupportTauTilting`: Asadollahi–Sadeghi–Treffinger's Theorem 5.7 equivalence between isomorphism- and retract-closed support $\tau$-tilting subcategories and $\tau$-cotorsion torsion triples.
- `CategoryTheory.Abelian.zeroSndProdRat`, `CategoryTheory.Abelian.zeroFstProdRat`, `CategoryTheory.Abelian.diagZeroProdRat`: concrete witnesses on `ModuleCat.{0} ℚ × ModuleCat.{0} ℚ`.

**Main results**

- `CategoryTheory.ObjectProperty.fac_isoClosure`, `CategoryTheory.ObjectProperty.fac_eq_self_of_isClosedUnderQuotients`, `CategoryTheory.ObjectProperty.fac_fac`, `CategoryTheory.ObjectProperty.rightOrthogonal_fac`, `CategoryTheory.ObjectProperty.fac_strictMap_le`, `CategoryTheory.ObjectProperty.fac_map_le`, `CategoryTheory.ObjectProperty.IsLeftApproximation.fac_of_projective`: closure, orthogonality, functoriality, and projective left-approximation API for `ObjectProperty.fac`.
- `CategoryTheory.Abelian.IsSupportTauTilting.isDicksonTorsionPair_fac`, `CategoryTheory.Abelian.IsSupportTauTilting.extLeftOrthogonal_one_fac_inf_fac_eq_retractClosure`, `CategoryTheory.Abelian.IsSupportTauTilting.extLeftOrthogonal_one_fac_inf_fac_eq`, `CategoryTheory.Abelian.IsSupportTauTilting.isTauCotorsionTorsionTriple_fac`: forward direction of the Asadollahi–Sadeghi–Treffinger bijection.
- `CategoryTheory.Abelian.IsTauCotorsionTorsionTriple.isSupportTauTilting_inf`, `CategoryTheory.Abelian.IsTauCotorsionTorsionTriple.fac_inf_eq`, `CategoryTheory.Abelian.IsTauCotorsionTorsionTriple.rightOrthogonal_inf_eq`: converse direction of the Asadollahi–Sadeghi–Treffinger bijection.
- `CategoryTheory.Abelian.isSupportTauTilting_top_rat`, `CategoryTheory.Abelian.isTauCotorsionTorsionTriple_top_top_isZero_rat`, `CategoryTheory.Abelian.isSupportTauTilting_zeroSndProdRat`, `CategoryTheory.Abelian.isTauCotorsionTorsionTriple_zeroSndProdRat`, `CategoryTheory.Abelian.isSupportTauTilting_diagZeroProdRat`, `CategoryTheory.Abelian.extLeftOrthogonal_one_fac_inf_fac_ne_diagZeroProdRat`: positive witnesses and sharpness counterexample showing `IsStableUnderRetracts` cannot be omitted.

**Literature-linked results**

- *theorem, exact match* — Quotient closure Fac(M), weak and genuine support tau-tilting subcategories, tau-cotorsion torsion triples, and the Asadollahi-Sadeghi-Treffinger bijection. (5 declarations; Adachi, Iyama & Reiten 2012; Asadollahi, Sadeghi & Treffinger 2024; Wang, Luo, Liu et al. 2024)
- *theorem, exact match* — Torsion pair generated by Fac(M) and mutual inverse properties establishing the bijection between tau-cotorsion torsion triples and support tau-tilting subcategories. (4 declarations; Adachi, Iyama & Reiten 2012; Asadollahi, Sadeghi & Treffinger 2024; Wang, Luo, Liu et al. 2024)

**Sources**: [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2012](https://arxiv.org/abs/1210.1036), *\tau-tilting theory*; [Asadollahi, Sadeghi & Treffinger 2024](https://doi.org/10.4153/s0008414x24000221), *On tau-tilting subcategories*; [Wang, Luo, Liu et al. 2024](https://doi.org/10.48550/arxiv.2409.07026), *Wakamatsu tilting subcategories and weak support tau-tilting subcategories in recollements*


### Dickson Torsion Pairs, Torsion Theories, and Hereditary Torsion Classes

`PaperLib.CategoryTheory.Abelian.TorsionPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/TorsionPair.lean) · 138 public theorems · 28 definitions · 1,401 lines

This module develops Dickson torsion pairs `(T, F)`, torsion theories, and hereditary torsion classes in abelian categories, connecting Hom-orthogonality, canonical short exact decompositions, idempotent radicals and idempotent quotient functors, Dickson's closure theorem in well-powered categories with coproducts, the hereditary subobject intersection and left-exactness criteria, and the classical torsion decomposition in `ModuleCat ℤ`.

**Main declarations**

- `CategoryTheory.ShortComplex.ShortExact.isIso_g_of_f_eq_zero`, `isIso_f_of_g_eq_zero`: zero-arrow isomorphism criteria in short exact sequences.
- `CategoryTheory.Abelian.IsDicksonTorsionPair`, `IsDicksonTorsionClass`, `IsDicksonTorsionFreeClass`, `IsHereditaryTorsionPair`, `IsHereditaryTorsionClass`: Dickson torsion pairs, torsion / torsion-free classes, and hereditary torsion pairs / classes.
- `CategoryTheory.Abelian.IsDicksonTorsionPair.torsionPreradical`, `torsionSubfunctor`, `torsionFreeQuotientFunctor`, `CategoryTheory.Abelian.Preradical.isDicksonTorsionPair`, `CategoryTheory.CopointedEndofunctor.isDicksonTorsionPair`, `CategoryTheory.Abelian.Preradical.torsionSubfunctorIso`: functorial torsion decomposition, idempotent radical / quotient functor, converse bridges, and round-trip isomorphism.
- `CategoryTheory.Abelian.isDicksonTorsionPair_tfae_of_wellPowered`, `CategoryTheory.Abelian.IsDicksonTorsionPair.torsionSubobject_eq_sSup`, `isHereditary_tfae`: Dickson's closure theorem, supremum formula, and three-way hereditary characterization.
- `ModuleCat.isDicksonTorsionPair_of_exists_submodule`, `ModuleCat.intTorsionClass`, `ModuleCat.intTorsionFreeClass`, `ModuleCat.isHereditaryTorsionPair_int`, `ModuleCat.intDivisibleClass`, `ModuleCat.intReducedClass`, `ModuleCat.isDicksonTorsionPair_intDivisible`, `ModuleCat.not_isHereditaryTorsionPair_intDivisible`, `ModuleCat.not_isHereditaryTorsionClass_intDivisibleClass`: submodule criterion in `ModuleCat R`, classical hereditary torsion pair `(T_ℤ, F_ℤ)`, non-hereditary divisible--reduced Dickson torsion pair `(D_ℤ, R_ℤ)` on `ModuleCat ℤ`, and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Dickson torsion pairs, hereditary torsion pairs/classes, and canonical torsion / torsion-free decomposition objects. (7 declarations; Dickson 1966; Stenström 1975; Beligiannis & Reiten 2007; Happel, Reiten & SmaløSverre 1996)
- *theorem, exact match* — Dickson's closure characterization of torsion classes in well-powered abelian categories with coproducts, plus the divisible-reduced non-hereditary torsion pair in Ab. (4 declarations; Dickson 1966; Stenström 1975; Beligiannis & Reiten 2007)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Lambek 1971](https://doi.org/10.1007/bfb0061029), *Torsion Theories, Additive Semantics, and Rings of Quotients*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A torsion theory for Abelian categories*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*; [Happel, Reiten & SmaløSverre 1996](https://doi.org/10.1090/memo/0575), *Tilting in abelian categories and quasitilted algebras*


### Resolution Hulls, Gorenstein Projectives, and Wakamatsu Tilting Subcategories

`PaperLib.CategoryTheory.Abelian.WakamatsuTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/WakamatsuTilting.lean) · 65 public theorems · 11 definitions · 969 lines

This module develops positive $\mathrm{Ext}$-self-orthogonal subcategories, infinite right and left resolution hulls, relative right Gorenstein and Gorenstein projective subcategories, and Wakamatsu tilting pairs, subcategories, and modules in abelian categories admitting $\mathrm{Ext}$ groups, extending `CategoryTheory.ObjectProperty.posExtLeftOrthogonal`, `posExtRightOrthogonal`, `TauCeti.additiveClosure`, and `CategoryTheory.Abelian.IsCotorsionPair`.

**Main definitions**

- `CategoryTheory.ObjectProperty.IsPosExtSelfOrthogonal`: positive $\mathrm{Ext}$-self-orthogonality $\mathcal{W} \subseteq {}^{\perp_{\ge 1}}\mathcal{W}$ of a subcategory $\mathcal{W}$.
- `CategoryTheory.ObjectProperty.rightResolutionHull`, `CategoryTheory.ObjectProperty.leftResolutionHull`: infinite right and left resolution hulls $\mathcal{X}_{\mathcal{W}}$ and ${}_{\mathcal{C}}\mathcal{X}$.
- `CategoryTheory.ObjectProperty.rightGorenstein`, `CategoryTheory.Abelian.rightGorensteinProjective`: relative right Gorenstein subcategory $\mathrm{r}\mathbf{G}(\mathcal{W})$ and Gorenstein projective subcategory $\mathrm{GP}(\mathcal{B}) := \mathrm{r}\mathbf{G}(\mathrm{Proj}(\mathcal{B}))$.
- `CategoryTheory.Abelian.IsWakamatsuTiltingPair`, `CategoryTheory.Abelian.IsWakamatsuTiltingSubcategory`, `CategoryTheory.Abelian.IsWakamatsuTiltingModule`: Wakamatsu tilting pairs, subcategories, and modules relative to an object $R$.

**Main results**

- `TauCeti.strictMap_additiveClosure_le`, `TauCeti.map_additiveClosure_le`, `TauCeti.strictMap_additiveClosure_le_self_iff`: preservation of `TauCeti.additiveClosure` under additive functors.
- `CategoryTheory.ObjectProperty.posExtLeftOrthogonal_isoClosure`, `CategoryTheory.ObjectProperty.posExtRightOrthogonal_isoClosure`, `CategoryTheory.ObjectProperty.instIsClosedUnderKernelsOfEpiPosExtLeftOrthogonal`, `CategoryTheory.ObjectProperty.instIsClosedUnderCokernelsOfMonoPosExtRightOrthogonal`, `CategoryTheory.ObjectProperty.posExtLeftOrthogonal_strictMap_additiveClosure`: closure and additive-functor invariance of positive $\mathrm{Ext}$-orthogonals.
- `CategoryTheory.ObjectProperty.rightResolutionHull_eq_rightGorenstein`, `CategoryTheory.Abelian.rightGorensteinProjective_eq_rightResolutionHull`, `CategoryTheory.ObjectProperty.leftResolutionHull_isProjective_eq_top`: identification of relative right Gorenstein subcategories with right resolution hulls for self-orthogonal subcategories, and exhaustiveness of `leftResolutionHull (isProjective B)` under enough projectives.
- `CategoryTheory.ObjectProperty.rightResolutionHull_biprod`, `CategoryTheory.ObjectProperty.leftResolutionHull_biprod`, `CategoryTheory.ShortComplex.ShortExact.nonempty_retract_cokernel_comp`, `CategoryTheory.ObjectProperty.isStableUnderRetracts_rightResolutionHull`, `CategoryTheory.ObjectProperty.additiveClosure_le_rightResolutionHull_additiveClosure_iff`: binary biproduct and retract stability of resolution hulls.
- `CategoryTheory.Abelian.isWakamatsuTiltingSubcategory_iff_pair`, `CategoryTheory.Abelian.isWakamatsuTiltingSubcategory_iff_of_enoughProjectives`, `CategoryTheory.Abelian.isWakamatsuTiltingPair_isoClosure_iff`, `CategoryTheory.Abelian.isWakamatsuTiltingSubcategory_isProjective`, `CategoryTheory.Abelian.isWakamatsuTiltingModule_self`: characterizations and canonical examples of Wakamatsu tilting pairs, subcategories, and modules, with concrete witnesses and non-examples in `ModuleCat.{0} ℤ`.

**Literature-linked results**

- *theorem, exact match* — Positive Ext-self-orthogonality, left/right resolution hulls, relative Gorenstein subcategory, and Wakamatsu tilting pairs, subcategories, and modules. (7 declarations; Wakamatsu 1988; Mantese & Reiten 2004; Beligiannis & Reiten 2007; Wang, Luo, Liu et al. 2024)
- *theorem, exact match* — Identification of right Gorenstein projectives with the right resolution hull and characterizations of Wakamatsu tilting subcategories and modules. (5 declarations; Wakamatsu 1988; Mantese & Reiten 2004; Wang, Luo, Liu et al. 2024)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Wakamatsu 1988](https://doi.org/10.1016/0021-8693(88)90215-3), *On modules with trivial self-extensions*; [Mantese & Reiten 2004](https://doi.org/10.1016/j.jalgebra.2004.03.023), *Wakamatsu tilting modules*; [Beligiannis & Reiten 2007](https://doi.org/10.1090/memo/0883), *Homological and homotopical aspects of torsion theories*; [Wang, Luo, Liu et al. 2024](https://doi.org/10.48550/arxiv.2409.07026), *Wakamatsu tilting subcategories and weak support tau-tilting subcategories in recollements*


### Pure Weight Filtrations and Strict Compatibility in Abelian Categories

`PaperLib.CategoryTheory.Abelian.WeightFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Abelian/WeightFiltration.lean) · 80 public theorems · 20 definitions · 1,085 lines

This module develops finite increasing `ℤ`-indexed weight filtrations relative to upward weight-orthogonal Serre families in an arbitrary abelian category, abstracting Deligne's canonical weight filtration on mixed Hodge structures and mixed perverse sheaves. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.Abelian.WeightFiltration`: finite increasing `ℤ`-indexed weight filtration `W_• P` on `P : A` with monomorphisms `ι w : W w ⟶ P`, steps `step w`, and short exact sequences `0 ⟶ W (w - 1) ⟶ W w ⟶ gr w ⟶ 0`, vanishing below `wMin` and exhausting `P` from `wMax` upward.
- `PaperLib.CategoryTheory.Abelian.IsUpwardWeightOrthogonal`: upward weight orthogonality (`Hom(X, Y) = 0` for `w₁ < w₂`, `Φ w₁ X`, and `Φ w₂ Y`).
- `PaperLib.CategoryTheory.Abelian.IsWeightOrthogonalSerreFamily`: upward weight-orthogonal family of object properties closed under zero objects, subobjects, and quotients in every weight (extension closure is intentionally omitted, making the main theorems strictly more general than for classical Serre subcategories).
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.IsPure`: purity of a weight filtration relative to `Φ` (`Φ w (F.gr w)` for all `w : ℤ`).
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.IsStrictlyCompatible`: strict compatibility of a morphism `f : P ⟶ P'` with weight filtrations `(F, F')`.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.mapHom`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.grMap`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.isoW`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.isoGr`: canonical functorial filtered and graded morphisms and uniqueness isomorphisms between pure weight filtrations.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.pullback`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.pushforward`: induced weight filtrations along monomorphisms and epimorphisms.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.concentrated`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.twoStep`, `PaperLib.CategoryTheory.Abelian.pureGradedModFamily`, `PaperLib.CategoryTheory.Abelian.singleGradedMod`, `PaperLib.CategoryTheory.Abelian.gradedBiprodFiltration`: concentrated and `2`-step filtrations and graded `R`-module realizations in `Discrete ℤ ⥤ ModuleCat.{u} R`.

**Main results**

- `PaperLib.CategoryTheory.Abelian.WeightFiltration.isStrictlyCompatible_iff_imageSubobject_eq_inf`: equivalence of strict compatibility with the subobject-lattice identity `imageSubobject (F.ι w ≫ f) = imageSubobject f ⊓ Subobject.mk (F'.ι w)`.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.hom_eq_zero_of_isPure`: upward propagation of Hom-vanishing across pure weight-filtered pieces.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.existsUnique_mapHom`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.existsUnique_grMap`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.existsUnique_isoW_hom`: existence, uniqueness, additivity, and functoriality of induced filtered and graded morphisms between pure filtrations.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.isPure_pullback`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.isPure_pushforward`: preservation of purity under pullback along monomorphisms and pushforward along epimorphisms.
- `PaperLib.CategoryTheory.Abelian.WeightFiltration.isStrictlyCompatible_of_isPure`, `PaperLib.CategoryTheory.Abelian.WeightFiltration.imageSubobject_comp_eq_inf_of_isPure`: every morphism between pure weight-filtered objects is strictly compatible.
- `PaperLib.CategoryTheory.Abelian.isWeightOrthogonalSerreFamily_pureGradedModFamily`, `PaperLib.CategoryTheory.Abelian.isPure_gradedBiprodFiltration`, `PaperLib.CategoryTheory.Abelian.isStrictlyCompatible_gradedBiprodFiltration`, `PaperLib.CategoryTheory.Abelian.not_pureGradedModFamily_biprod`, `PaperLib.CategoryTheory.Abelian.not_isPure_concentrated_singleGradedMod`, and `WeightFiltration.not_isStrictlyCompatible_concentrated_id_of_not_isZero`: nontrivial graded-module realizations and sharpness counterexamples.

**Sources**: [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*; [Beilinson, Bernstein, Deligne & Gabber 1982](https://mathscinet.ams.org/mathscinet-getitem?mr=MR751966), *Analyse et topologie sur les espaces singuliers. I : Faisceaux pervers*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


