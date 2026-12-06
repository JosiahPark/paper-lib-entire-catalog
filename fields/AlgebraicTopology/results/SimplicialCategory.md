# Simplicial Category

Area `PaperLib.AlgebraicTopology.SimplicialCategory` of DeepMind's PaperLib: 7 modules, 232 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DwyerKan/Closure` | 20 | Two-out-of-Six and Model-Categorical Closure of Dwyer–Kan Equivalences |
| `DwyerKan/Naturality` | 12 | Unit-Graded Enriched Natural Transformations, Equivalences, and Witnesses |
| `DwyerKan/Whiskering` | 30 | Vertex Whiskering and Mapping-Space Homotopy Invariance |
| `Homotopy/Basic` | 62 | Enriched Functors, Standard Simplicial Enrichments, and Elementary Homotopies |
| `Homotopy/Category` | 41 | The Homotopy Category Quotient Functor and Simplicial Homotopy Equivalences |
| `Homotopy/LocallyKan` | 7 | Locally Kan Simplicial Categories |
| `SimplicialNerve` | 60 | The Simplicial Nerve and Its Homotopy Category |

### Two-out-of-Six and Model-Categorical Closure of Dwyer–Kan Equivalences

`PaperLib.AlgebraicTopology.SimplicialCategory.DwyerKan.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/DwyerKan/Closure.lean) · 20 public theorems · 1 definitions · 447 lines

Combining mapping-space homotopy invariance (`DwyerKan.Whiskering`) with two-out-of-six for topological weak homotopy equivalences (`ContinuousMap.IsWeakHomotopyEquivalence.of_two_out_of_six_first`) and Kan–Quillen weak equivalences (`SSet.modelCategoryQuillen.weakEquivalence_of_two_out_of_six_first`), this module proves right cancellation (`CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_precomp`), two-out-of-six (`CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_two_out_of_six_first`), and retract stability (`CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_retract`) for Dwyer–Kan equivalences, packaged on `EnrichedCat.{v, v + 1, u} SSet.{v}` as `CategoryTheory.EnrichedCat.dwyerKanEquivalences`.

**Main declarations**

- `ContinuousMap.IsWeakHomotopyEquivalence.of_two_out_of_six_first`, `ContinuousMap.IsWeakHomotopyEquivalence.of_two_out_of_six_second`, `ContinuousMap.IsWeakHomotopyEquivalence.of_two_out_of_six_third`, `ContinuousMap.IsWeakHomotopyEquivalence.of_two_out_of_six_comp`, `SSet.modelCategoryQuillen.weakEquivalence_of_two_out_of_six_first`, `SSet.modelCategoryQuillen.weakEquivalence_of_two_out_of_six_second`, `SSet.modelCategoryQuillen.weakEquivalence_of_two_out_of_six_third`, `SSet.modelCategoryQuillen.weakEquivalence_of_two_out_of_six_comp`: two-out-of-six closure.
- `CategoryTheory.EnrichedFunctor.isDwyerKanEquivalence_iff`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_precomp`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.precomp_iff`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.postcomp_iff`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_two_out_of_six_first`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_two_out_of_six_second`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_two_out_of_six_third`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_two_out_of_six_comp`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_retract`, `CategoryTheory.EnrichedCat.dwyerKanEquivalences`, `CategoryTheory.EnrichedCat.dwyerKanEquivalences_of_two_out_of_six`, `CategoryTheory.EnrichedCat.isDwyerKanEquivalence_of_isIso`: model-categorical closure of Dwyer–Kan equivalences.

**Literature-linked results**

- *theorem, close match* — Two-out-of-six cancellation and retract closure for Dwyer-Kan equivalences of simplicially enriched categories. (6 declarations; Bergner 2007; Lurie 2009; Riehl 2014)
- *theorem, close match* — Two-out-of-six saturation for topological weak homotopy equivalences, Kan-Quillen weak equivalences, and the morphism property of Dwyer-Kan equivalences. (4 declarations; Hirschhorn 2003; Goerss & Jardine 2009)

**Sources**: [Bergner 2007](https://doi.org/10.1090/s0002-9947-06-03987-0), *A model category structure on the category of simplicial categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; Hirschhorn 2003, *Model Categories and Their Localizations*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Unit-Graded Enriched Natural Transformations, Equivalences, and Witnesses

`PaperLib.AlgebraicTopology.SimplicialCategory.DwyerKan.Naturality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/DwyerKan/Naturality.lean) · 12 public theorems · 5 definitions · 349 lines

Any unit-graded enriched natural transformation `α : TauCeti.UnitGradedNatTrans F G` induces a natural transformation `TauCeti.UnitGradedNatTrans.mapHomotopyCategory` (`F.mapHomotopyCategory ⟶ G.mapHomotopyCategory`). When its components project to isomorphisms in the homotopy category, `F` is a Dwyer–Kan equivalence if and only if `G` is (`TauCeti.UnitGradedNatTrans.isDwyerKanEquivalence_iff_of_unitGradedNatTrans`). Consequently every unit-graded homotopy equivalence, unit-graded equivalence, and enriched bicategorical equivalence lifting to unit-graded transformations is a Dwyer–Kan equivalence, while nontrivial codiscrete and discrete simplicial enrichments on `Bool` witness both non-bijective Dwyer–Kan equivalences and non-Dwyer–Kan enriched functors.

**Main declarations**

- `TauCeti.UnitGradedNatTrans.map_comp_vertexPostcomp_eq`, `TauCeti.UnitGradedNatTrans.mapHomotopyCategory`, `TauCeti.UnitGradedNatTrans.isIso_mapHomotopyCategory_of_forall_isIso`, `TauCeti.UnitGradedNatTrans.isDwyerKanEquivalence_iff_of_unitGradedNatTrans`: homotopy naturality and invariance of Dwyer–Kan equivalences under homotopy natural isomorphisms.
- `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_unitGradedHomotopyEquivalence`, `CategoryTheory.EnrichedFunctor.IsDwyerKanEquivalence.of_unitGradedEquivalence`, `CategoryTheory.EnrichedCat.isDwyerKanEquivalence_of_equivalence`: Dwyer–Kan equivalences from unit-graded and bicategorical enriched equivalences.
- `CategoryTheory.EnrichedCat.codiscreteBoolEnrichedCat`, `CategoryTheory.EnrichedCat.codiscreteBoolConstFalse`, `CategoryTheory.EnrichedCat.discreteBoolEnrichedCat`, `CategoryTheory.EnrichedCat.discreteBoolConstFalse`: nontrivial positive and negative witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Induced natural transformations on simplicial homotopy categories and invariance of Dwyer-Kan equivalences across homotopy-invertible enriched transformations. (3 declarations; Bergner 2007; Lurie 2009)
- *theorem, close match* — Every enriched equivalence or homotopy equivalence of simplicial categories is a Dwyer-Kan equivalence. (3 declarations; Bergner 2007; Riehl 2014)

**Sources**: [Bergner 2007](https://doi.org/10.1090/s0002-9947-06-03987-0), *A model category structure on the category of simplicial categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Vertex Whiskering and Mapping-Space Homotopy Invariance

`PaperLib.AlgebraicTopology.SimplicialCategory.DwyerKan.Whiskering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/DwyerKan/Whiskering.lean) · 30 public theorems · 6 definitions · 522 lines

For any simplicially enriched category `C` (`[EnrichedCategory SSet.{v} C]`), a vertex `u : (X ⟶[SSet.{v}] Y) _⦋0⦌` induces enriched precomposition and postcomposition morphisms `CategoryTheory.vertexPrecomp` and `CategoryTheory.vertexPostcomp` on mapping simplicial sets, recovering `CategoryTheory.eHomWhiskerRight` and `CategoryTheory.eHomWhiskerLeft` when `C` is a `SimplicialCategory`. Edges in `X ⟶[SSet.{v}] Y` give simplicial homotopies between the induced maps (`CategoryTheory.edgePrecompHomotopy`, `CategoryTheory.edgePostcompHomotopy`), so vertices representing the same morphism in `TauCeti.SimplicialHomotopyCategory` induce homotopic maps on geometric realizations, and homotopy equivalences induce Kan–Quillen weak equivalences on mapping simplicial sets.

**Main declarations**

- `CategoryTheory.vertexPrecomp`, `CategoryTheory.vertexPostcomp`, `CategoryTheory.edgePrecompHomotopy`, `CategoryTheory.edgePostcompHomotopy`: vertex whiskering and edge-induced simplicial homotopies on mapping simplicial sets.
- `CategoryTheory.homotopic_toTop_vertexPrecomp_of_homMk_eq`, `CategoryTheory.homotopic_toTop_vertexPostcomp_of_homMk_eq`, `CategoryTheory.toTopVertexPrecompHomotopyEquiv`, `CategoryTheory.toTopVertexPostcompHomotopyEquiv`, `CategoryTheory.weakEquivalence_vertexPrecomp_of_isIso_homMk`, `CategoryTheory.weakEquivalence_vertexPostcomp_of_isIso_homMk`, `CategoryTheory.isIso_homMk_unitHomEquiv_of_isIso`, `CategoryTheory.weakEquivalence_eHomWhiskerRight_of_isIso_homMk`, `CategoryTheory.weakEquivalence_eHomWhiskerLeft_of_isIso_homMk`: homotopy invariance and Kan–Quillen weak equivalences induced by homotopy equivalences.

**Literature-linked results**

- *theorem, close match* — Whiskering mapping simplicial sets by morphisms invertible in the simplicial homotopy category induces Kan-Quillen weak equivalences. (4 declarations; Bergner 2007; Lurie 2009)

**Sources**: [Bergner 2007](https://doi.org/10.1090/s0002-9947-06-03987-0), *A model category structure on the category of simplicial categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Dwyer & Kan 1980](https://doi.org/10.1016/0040-9383(80)90025-7), *Function complexes in homotopical algebra*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### Enriched Functors, Standard Simplicial Enrichments, and Elementary Homotopies

`PaperLib.AlgebraicTopology.SimplicialCategory.Homotopy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/Homotopy/Basic.lean) · 62 public theorems · 19 definitions · 701 lines

This module develops the foundational constructions on simplicially enriched ordinary categories (`CategoryTheory.SimplicialCategory`): the underlying ordinary functor of an enriched functor, standard discrete and topological simplicial enrichments (`DiscreteEnriched` and `TopCat.Simplicial`), elementary simplicial homotopies (`Homotopy`) with their whiskering and horizontal composition calculus, and concrete homotopy characterizations on `DiscreteEnriched C`, `SSet.{v}`, and `TopCat.{u}`.

**Main declarations**

- `CategoryTheory.EnrichedFunctor.toFunctor`: the underlying ordinary functor `C ⥤ D` of an enriched functor `F : EnrichedFunctor V C D` between `V`-enriched ordinary categories, preserving identities and composition strictly (`toFunctor_id`, `toFunctor_comp`).
- `CategoryTheory.SimplicialCategory.DiscreteEnriched`: wrapper equipping any ordinary category `C` with the discrete simplicial enrichment `sHom X Y = (Functor.const SimplexCategoryᵒᵖ).obj (X ⟶ Y)` and canonical equivalence `DiscreteEnriched.equiv : DiscreteEnriched C ≌ C`.
- `TopCat.Simplicial.instSimplicialCategory`: scoped `SimplicialCategory TopCat.{u}` instance with `n`-simplices `C(X × Convexity.StdSimplex ℝ (Fin (n.unop.len + 1)), Y)`.
- `CategoryTheory.SimplicialCategory.Homotopy`: elementary simplicial homotopies (`1`-simplices in `sHom X Y` with `d₁ = f` and `d₀ = g`), bundled edge and `Δ[1]` equivalences (`edgeEquiv`, `stdSimplexEquiv`), whiskering and horizontal composition (`refl`, `ofEq`, `whiskerLeft`, `whiskerRight`, `hcomp`, `map`), and concrete equivalences on `DiscreteEnriched C` (`DiscreteEnriched.homotopyEquivEq`), `SSet.{v}` (`ssetHomotopyEquiv`), and `TopCat.{u}` (`TopCat.simplicialHomotopyEquiv`).

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*


### The Homotopy Category Quotient Functor and Simplicial Homotopy Equivalences

`PaperLib.AlgebraicTopology.SimplicialCategory.Homotopy.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/Homotopy/Category.lean) · 41 public theorems · 9 definitions · 490 lines

This module constructs the canonical quotient functor `CategoryTheory.SimplicialCategory.toHomotopyCategory : C ⥤ TauCeti.SimplicialHomotopyCategory C`, proves that it is bijective on objects and full, establishes its universal property (`TauCeti.SimplicialHomotopyCategory.lift` and `liftEquiv`), characterizes equality of morphisms in the homotopy category for locally Kan simplicial categories and `TopCat.{u}`, and develops simplicial homotopy equivalences (`IsHomotopyEquiv` and `HomotopyEquiv`) together with their characterization as morphisms invertible in `TauCeti.SimplicialHomotopyCategory C`.

**Main declarations**

- `CategoryTheory.SimplicialCategory.toHomotopyCategory`, `CategoryTheory.SimplicialCategory.bijective_toHomotopyCategory_obj`, `CategoryTheory.SimplicialCategory.full_toHomotopyCategory`, `CategoryTheory.SimplicialCategory.essSurj_toHomotopyCategory`, `CategoryTheory.SimplicialCategory.toHomotopyCategory_map_eq_iff`, `CategoryTheory.SimplicialCategory.toHomotopyCategory_map_eq_iff_nonempty_homotopy`, `TopCat.toHomotopyCategory_map_eq_iff_homotopic`, `CategoryTheory.SimplicialCategory.toFunctor_comp_toHomotopyCategory`: canonical quotient functor to `TauCeti.SimplicialHomotopyCategory` and its basic properties.
- `TauCeti.SimplicialHomotopyCategory.lift`, `TauCeti.SimplicialHomotopyCategory.toHomotopyCategory_comp_lift`, `TauCeti.SimplicialHomotopyCategory.lift_unique`, `TauCeti.SimplicialHomotopyCategory.liftEquiv`: universal property of the homotopy category.
- `CategoryTheory.SimplicialCategory.IsHomotopyEquiv`, `CategoryTheory.SimplicialCategory.HomotopyEquiv`, `CategoryTheory.SimplicialCategory.isHomotopyEquiv_iff_exists_homotopyEquiv`, `CategoryTheory.SimplicialCategory.IsHomotopyEquiv.isIso_toHomotopyCategory_map`, `CategoryTheory.SimplicialCategory.isIso_toHomotopyCategory_map_iff_isHomotopyEquiv`: simplicial homotopy equivalences, closure properties, detection in the homotopy category, and nontrivial `SSet.{0}` witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterization of simplicial homotopy equivalences in a locally Kan simplicial category as morphisms becoming isomorphisms in the homotopy category. (3 declarations; Lurie 2009; Riehl & Verity 2022)

**Sources**: [Bergner 2007](https://doi.org/10.1090/s0002-9947-06-03987-0), *A model category structure on the category of simplicial categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*; [Dwyer & Kan 1980](https://doi.org/10.1016/0022-4049(80)90049-3), *Simplicial localizations of categories*


### Locally Kan Simplicial Categories

`PaperLib.AlgebraicTopology.SimplicialCategory.Homotopy.LocallyKan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/Homotopy/LocallyKan.lean) · 7 public theorems · 4 definitions · 259 lines

This module introduces locally Kan (Bergner-fibrant) simplicially enriched categories (`CategoryTheory.SimplicialCategory.IsLocallyKan`), proves that elementary simplicial homotopy is symmetric and transitive in any locally Kan simplicial category (`Homotopy.symm`, `Homotopy.trans`, `homotopySetoid`), equips `DiscreteEnriched C`, full subcategories of locally Kan simplicial categories, Kan complexes in `SSet.{v}`, and `TopCat.{u}` (with `TopCat.Simplicial`) with `IsLocallyKan` instances, and records nontrivial positive and negative witnesses including `not_isLocallyKan_sset`.

**Main declarations**

- `CategoryTheory.SimplicialCategory.IsLocallyKan`, `CategoryTheory.SimplicialCategory.isLocallyKan_iff`: simplicially enriched categories whose mapping simplicial sets are Kan complexes.
- `CategoryTheory.SimplicialCategory.Homotopy.symm`, `CategoryTheory.SimplicialCategory.Homotopy.nonempty_symm`, `CategoryTheory.SimplicialCategory.Homotopy.trans`, `CategoryTheory.SimplicialCategory.Homotopy.nonempty_trans`, `CategoryTheory.SimplicialCategory.homotopySetoid`: symmetry, transitivity, and equivalence relation structure for elementary simplicial homotopies in locally Kan simplicial categories.
- `TopCat.Simplicial.instIsLocallyKan`: scoped `IsLocallyKan TopCat.{u}` instance under the standard-simplex enrichment `TopCat.Simplicial`.
- `CategoryTheory.SimplicialCategory.isLocallyKan_discreteEnriched_bool`, `CategoryTheory.SimplicialCategory.nonempty_homotopy_const_stdSimplex_one_and_not_symm`, `CategoryTheory.SimplicialCategory.not_isLocallyKan_sset`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Definition of locally Kan simplicial categories (mapping spaces are Kan complexes) and symmetry/transitivity of elementary simplicial homotopy. (4 declarations; Bergner 2007; Lurie 2009; Cordier & Porter 1986)

**Sources**: [Bergner 2007](https://doi.org/10.1090/s0002-9947-06-03987-0), *A model category structure on the category of simplicial categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Cordier & Porter 1986](https://doi.org/10.1017/s0305004100065877), *Vogt's theorem on categories of homotopy coherent diagrams*


### The Simplicial Nerve and Its Homotopy Category

`PaperLib.AlgebraicTopology.SimplicialCategory.SimplicialNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialCategory/SimplicialNerve.lean) · 60 public theorems · 26 definitions · 1,100 lines

Building on Mathlib and `TauCeti`, this module proves `fromNerve_naturality` and constructs `edgeHomEquiv`; classifies `2`-simplices via `twoSimplexEquiv : SimplicialNerve C _⦋2⦌ ≃ HomotopyTriangle C` and `compStructEquivHomotopy`; constructs unconditional strict mutual inverses `toNerveHomotopyCategory` and `fromNerveHomotopyCategory` (`homotopyCategoryEquivalence`, `hoFunctorObjIso`); and proves `edgeMk_isEquivalence_tfae` on locally Kan `C`, with witnesses.

**Main declarations**

- `CategoryTheory.SimplicialThickening.Path.pair`, `CategoryTheory.SimplicialNerve.fromNerve_naturality`, `CategoryTheory.SimplicialNerve.edgeHomEquiv`.
- `CategoryTheory.SimplicialThickening.pathZeroTwoOrderIso`, `CategoryTheory.SimplicialNerve.HomotopyTriangle`, `CategoryTheory.SimplicialNerve.twoSimplexEquiv`, `CategoryTheory.SimplicialNerve.compStructEquivHomotopy`.
- `CategoryTheory.SimplicialNerve.homotopyCategoryEquivalence`, `CategoryTheory.SimplicialNerve.hoFunctorObjIso`, `CategoryTheory.SimplicialNerve.edgeMk_isEquivalence_tfae`.

**Literature-linked results**

- *theorem, exact match* — Comparison between the homotopy category of a simplicially enriched category and the homotopy category of its homotopy coherent (simplicial) nerve. (3 declarations; Cordier & Porter 1986; Lurie 2009)
- *theorem, exact match* — Cordier-Porter theorem that the simplicial nerve of a locally Kan simplicial category is a quasi-category whose equivalences match homotopy equivalences in C. (3 declarations; Cordier & Porter 1986; Lurie 2009; Riehl & Verity 2022)

**Sources**: [Cordier & Porter 1986](https://doi.org/10.1017/s0305004100065877), *Vogt's theorem on categories of homotopy coherent diagrams*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


