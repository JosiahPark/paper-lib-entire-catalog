# Infinity Category

Area `PaperLib.CategoryTheory.InfinityCategory` of DeepMind's PaperLib: 8 modules, 244 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cocartesian` | 22 | Cocartesian Edges and Cocartesian Fibrations |
| `EssentialImage` | 38 | Essential Surjectivity, Replete Subcategories, and Essential Image Factorizations |
| `GroupoidFibered` | 11 | Categories Fibered and Cofibered in Groupoids and Right/Left Fibrations of Nerves |
| `HomotopyAdjunction` | 52 | Homotopy Adjunctions in the Strict Bicategory of Quasicategories |
| `KanCore` | 50 | Joyal's Groupoid Criterion, Kan Cores, Mapping Spaces, and Conservative Maps |
| `OppositeDuality/Basic` | 33 | Opposite Duality of Horns, Fibrations, Equivalences, and Cores |
| `OppositeDuality/Coslice` | 23 | Left Fibrations, Coslices of Quasicategories, and Joyal's Special Final Outer Horn Theorem |
| `TerminalPermanence` | 15 | Trivial-Fibration Slice Criterion and Equivalence Permanence of Limits |

### Cocartesian Edges and Cocartesian Fibrations

`PaperLib.CategoryTheory.InfinityCategory.Cocartesian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/Cocartesian.lean) · 22 public theorems · 5 definitions · 836 lines

This module develops cocartesian edges and cocartesian fibrations of simplicial sets via opposite duality with cartesian fibrations, proves their coslice trivial-fibration characterization and base change/composition closure, and shows that cartesian and cocartesian lifts of equivalences between quasicategories are equivalences.

**Main declarations**

- `SSet.coslice.restrictionMap`, `SSet.Edge.IsCocartesian`, `SSet.Edge.isCocartesian_iff`, `SSet.CocartesianFibration`: coslice restriction morphism, cocartesian edges, and cocartesian fibrations.
- `SSet.cocartesianFibration_iff_cartesianFibration_op`, `SSet.Edge.IsCocartesian.of_isPullback`, `SSet.Edge.IsCocartesian.comp`, `SSet.CocartesianFibration.of_isPullback`, `SSet.CocartesianFibration.comp`: opposite duality, base change, and composition closure.
- `SSet.Edge.IsCartesian.isEquivalence_of_isEquivalence_map`, `SSet.Edge.IsCocartesian.isEquivalence_of_isEquivalence_map`, `SSet.CocartesianFibration.categoricalFibration`, `SSet.stdSimplex.not_cocartesianFibration_δ_one`: equivalence lifting and `Δ[1]` witnesses.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cisinski 2019](https://doi.org/10.1017/9781108588737), *Higher Categories and Homotopical Algebra*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Essential Surjectivity, Replete Subcategories, and Essential Image Factorizations

`PaperLib.CategoryTheory.InfinityCategory.EssentialImage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/EssentialImage.lean) · 38 public theorems · 9 definitions · 694 lines

This module develops the theory of essentially surjective morphisms of simplicial sets, replete full enhanced subcategories, and essential image factorizations of functors between quasicategories ($\infty$-categories).

**Main declarations**

- `SSet.IsEssentiallySurjective`, `SSet.isEssentiallySurjective_iff`: essential surjectivity of a morphism of simplicial sets, together with chosen witness accessors `SSet.IsEssentiallySurjective.chosenOrigin`, `SSet.IsEssentiallySurjective.chosenEdge`, and `SSet.IsEssentiallySurjective.isEquivalence_chosenEdge`.
- `SSet.IsReplete`, `SSet.isReplete_def`, `SSet.isReplete_iff`, `SSet.IsReplete.iff_of_isEquivalence`: replete vertex predicates and equivalence invariance.
- `SSet.essentialImagePred`, `SSet.essentialImage`, `SSet.mem_essentialImage_obj_zero_iff`: the essential image vertex predicate and full enhanced subcategory of `f : X ⟶ Y`.
- `SSet.IsEssentiallySurjective.of_isIso`, `SSet.IsEssentiallySurjective.comp`, `SSet.IsEssentiallySurjective.of_comp`, `SSet.QCat.isEssentiallySurjective_iff_of_iso`, `SSet.QCat.IsCategoricalEquivalence.isEssentiallySurjective`: categorical closure, right cancellation, `2`-isomorphism invariance in `QCat`, and essential surjectivity of categorical equivalences.
- `SSet.isEssentiallySurjective_iff_essSurj_mapHomotopyCategory`: a morphism into a quasicategory is essentially surjective if and only if its induced functor on homotopy categories is essentially surjective.
- `CategoryTheory.nerve.isEssentiallySurjective_nerveMap_iff`, `CategoryTheory.nerve.isFullyFaithful_nerveMap_iff`, `CategoryTheory.nerve.isEquivalence_iff_isFullyFaithful_and_isEssentiallySurjective_nerveMap`: exact nerve characterizations of essential surjectivity, full faithfulness, and categorical equivalence for functors between ordinary categories.
- `SSet.Edge.isEquivalence_map_fullEnhancedSubcategory_ι_iff`, `SSet.categoricalFibration_fullEnhancedSubcategory_ι_iff`: full enhanced subcategory inclusions reflect and preserve equivalences, and are categorical fibrations if and only if the defining vertex predicate is replete; complemented by complete-lattice and preimage closure of `SSet.IsReplete`.
- `SSet.toEssentialImage`, `SSet.toEssentialImage_ι`, `SSet.eq_toEssentialImage_of_comp_ι`, `SSet.essentialImage_eq_top_iff`, `SSet.isReplete_essentialImagePred`: the essential image factorization into an essentially surjective map followed by a fully faithful categorical fibration, together with `[Nontrivial]` separation witnesses on `SSet.coherentIso` and `CategoryTheory.nerve (CategoryTheory.Discrete Bool)`.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cisinski 2019](https://doi.org/10.1017/9781108588737), *Higher Categories and Homotopical Algebra*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Categories Fibered and Cofibered in Groupoids and Right/Left Fibrations of Nerves

`PaperLib.CategoryTheory.InfinityCategory.GroupoidFibered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/GroupoidFibered.lean) · 11 public theorems · 6 definitions · 748 lines

This module develops functors fibered and cofibered in groupoids between ordinary categories, establishes opposite duality between the two notions, characterizes right and left fibrations of nerves `nerveMap F : nerve C ⟶ nerve D` as functors fibered and cofibered in groupoids, connects discrete fibrations and discrete opfibrations to right and left fibrations of nerves, and exhibits a nontrivial separating witness on `SingleObj (Multiplicative ℤ) ⥤ Discrete PUnit.{1}`, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.InfinityCategory.IsFiberedInGroupoids`, `PaperLib.CategoryTheory.InfinityCategory.IsFiberedInGroupoids.chosenLiftObj`, `PaperLib.CategoryTheory.InfinityCategory.IsFiberedInGroupoids.chosenLiftHom`: functors fibered in groupoids and their chosen cartesian hom-lifts.
- `PaperLib.CategoryTheory.InfinityCategory.IsCofiberedInGroupoids`, `PaperLib.CategoryTheory.InfinityCategory.IsCofiberedInGroupoids.chosenLiftObj`, `PaperLib.CategoryTheory.InfinityCategory.IsCofiberedInGroupoids.chosenLiftHom`: functors cofibered in groupoids and their chosen cocartesian hom-lifts.

**Main results**

- `PaperLib.CategoryTheory.InfinityCategory.isFiberedInGroupoids_op_iff`, `PaperLib.CategoryTheory.InfinityCategory.isCofiberedInGroupoids_op_iff`, `PaperLib.CategoryTheory.InfinityCategory.instIsFiberedInGroupoidsOfIsDiscreteFibration`, `PaperLib.CategoryTheory.InfinityCategory.instIsCofiberedInGroupoidsOfIsDiscreteOpfibration`: opposite duality and inclusions from discrete fibrations and discrete opfibrations.
- `PaperLib.CategoryTheory.InfinityCategory.rightFibration_nerveMap_iff`, `PaperLib.CategoryTheory.InfinityCategory.leftFibration_nerveMap_iff`, `PaperLib.CategoryTheory.InfinityCategory.rightFibration_nerveMap_of_isDiscreteFibration`, `PaperLib.CategoryTheory.InfinityCategory.leftFibration_nerveMap_of_isDiscreteOpfibration`: exact characterizations of right and left fibrations of nerves and bridges from discrete (op)fibrations.
- `PaperLib.CategoryTheory.InfinityCategory.singleObjIntToUnit_right_and_left_not_discrete`: separation witness on `SingleObj (Multiplicative ℤ) ⥤ Discrete PUnit.{1}` whose nerve map is both a right and a left fibration without the functor being a discrete (op)fibration.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Homotopy Adjunctions in the Strict Bicategory of Quasicategories

`PaperLib.CategoryTheory.InfinityCategory.HomotopyAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/HomotopyAdjunction.lean) · 52 public theorems · 22 definitions · 985 lines

This module develops strict `2`-functoriality of the nerve and homotopy-category constructions between `Cat` and `SSet.QCat`, induced homotopy-category adjunctions, nerve adjunction lifting and reflection, and uniqueness of adjoints up to `2`-isomorphism and vertexwise equivalence:

1. `CategoryTheory.NatTrans.nerveMap` and `SSet.QCat.mapHomotopyCategoryNatTrans` act functorially and compatibly with whiskering, assembling into `SSet.QCat.nerveStrictPseudofunctor` and `SSet.QCat.hoStrictPseudofunctor`.
2. Internal adjunctions in `SSet.QCat` induce functor adjunctions on homotopy categories (`SSet.QCat.mapHomotopyCategoryAdjunction`), ordinary adjunctions lift to `SSet.QCat` (`CategoryTheory.Adjunction.toQCat`), and invertible counit or unit yields full faithfulness on homotopy categories.
3. Homotopy adjunctions on nerves match ordinary adjunctions (`CategoryTheory.Adjunction.ofQCat`, `SSet.QCat.nonempty_adjunction_homMk_nerveMap_iff`), adjoints in `SSet.QCat` are unique up to canonical `2`-isomorphism and vertexwise equivalence, and `[Nontrivial]` witnesses separate homotopy adjunctions from categorical equivalences and arbitrary morphism pairs.

**Main declarations**

- `CategoryTheory.NatTrans.nerveMap`, `CategoryTheory.Iso.nerveMap_hom`, `CategoryTheory.Iso.nerveMap_inv`, `SSet.QCat.mapHomotopyCategoryNatTrans`.
- `SSet.QCat.nerveStrictPseudofunctor`, `SSet.QCat.hoStrictPseudofunctor`.
- `SSet.QCat.mapHomotopyCategoryAdjunction`, `CategoryTheory.Adjunction.toQCat`, `SSet.QCat.fullyFaithfulMapHomotopyCategoryRight`, `SSet.QCat.fullyFaithfulMapHomotopyCategoryLeft`.
- `CategoryTheory.Adjunction.ofQCat`, `SSet.QCat.nonempty_adjunction_homMk_nerveMap_iff`, `SSet.QCat.rightAdjointUniqueIso`, `SSet.QCat.exists_isEquivalence_of_rightAdjoint`, `SSet.QCat.leftAdjointUniqueIso`, `SSet.QCat.exists_isEquivalence_of_leftAdjoint`.

**Sources**: [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2015](https://doi.org/10.1016/j.aim.2015.04.021), *The 2-category theory of quasi-categories*


### Joyal's Groupoid Criterion, Kan Cores, Mapping Spaces, and Conservative Maps

`PaperLib.CategoryTheory.InfinityCategory.KanCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/KanCore.lean) · 50 public theorems · 15 definitions · 961 lines

Joyal's groupoid criterion, maximal Kan cores and the coreflective adjunction `KanSSet ⥤ QCat`, Kan right/left mapping spaces and fibration fibers, and conservative maps of simplicial sets.

**Main declarations**

- `SSet.kanComplex_of_isEquivalence_edges`, `SSet.kanComplex_tfae`: Joyal's groupoid criterion.
- `SSet.core.isEquivalence_edge`, `SSet.core.kanComplex`, `SSet.core.isGreatest_kanComplex`, `SSet.CatInftyΔ.kanComplex_sHom`, `SSet.catInfty.quasicategory`, `SSet.KanSSet`, `SSet.KanSSet.toQCat`, `SSet.core.map`, `SSet.QCat.coreFunctor`, `SSet.KanSSet.toQCatCoreAdjunction`, `SSet.KanSSet.instCoreflectiveToQCat`: maximal Kan core, `catInfty`, and coreflective groupoid adjunction.
- `SSet.rightMappingSpace.kanComplex`, `SSet.leftMappingSpace`, `SSet.leftMappingSpace.obj₀Equiv`, `SSet.leftMappingSpace.map`, `SSet.leftMappingSpace.kanComplex`, `SSet.rightMappingSpace.π₀EquivHomotopyCategory`, `SSet.leftFibration_tfae_of_isTerminal`, `SSet.fiber.kanComplex_of_leftFibration`, `SSet.fiber.kanComplex_of_rightFibration`: Kan mapping spaces, `π₀` bijection, full/faithful `ho(f)`, and Kan fibers of left and right fibrations.
- `SSet.IsConservative`, `SSet.isConservative_iff_core_eq_preimage`, `SSet.isConservative_iff_reflectsIsomorphisms_mapHomotopyCategory`, `CategoryTheory.nerve.isConservative_nerveMap_iff`, `SSet.categoricalFibration_of_leftFibration`, `SSet.categoricalFibration_of_rightFibration`: conservative maps and `[Nontrivial]` witnesses.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cisinski 2019](https://doi.org/10.1017/9781108588737), *Higher Categories and Homotopical Algebra*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Opposite Duality of Horns, Fibrations, Equivalences, and Cores

`PaperLib.CategoryTheory.InfinityCategory.OppositeDuality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/OppositeDuality/Basic.lean) · 33 public theorems · 5 definitions · 507 lines

Mathlib's covariant involution `SSet.opFunctor : SSet ⥤ SSet` reverses the vertex order of every simplex and identifies the opposite of each standard simplex with itself via `SSet.stdSimplex.opIso`. Restricting standard-simplex reversal along `SSet.op_horn` identifies the opposite of the horn `Λ[n, i]` with the reversed horn `Λ[n, i.rev]` (`SSet.horn.opIso`), and in particular identifies the opposite of the final outer horn `Λ[n, Fin.last n]` with the initial outer horn `Λ[n, 0]` (`SSet.horn.opIsoLast`).

**Main declarations**

- `SSet.horn.opIso`, `SSet.horn.opIsoLast`, `SSet.horn.exists_extension_iff_op`, `SSet.horn.exists_extension_last_iff_op`: horn-reversal isomorphisms `(Λ[n, i])ᵒᵖ ≅ Λ[n, i.rev]` and `(Λ[n, Fin.last n])ᵒᵖ ≅ Λ[n, 0]` compatible with horn inclusions and edge reversal.
- `SSet.hasLiftingProperty_horn_ι_op_iff`, `SSet.opFunctor.rlp_monomorphisms_map_iff`, `SSet.innerFibration_op_iff`, `SSet.quasicategory_op_iff`, `SSet.kanComplex_op_iff`, `SSet.leftFibration_op_iff`, `SSet.rightFibration_op_iff`, `SSet.innerAnodyneExtensions_op_iff`, `SSet.leftAnodyneExtensions_op_iff`, `SSet.rightAnodyneExtensions_op_iff`: opposite duality for horn lifting, trivial fibrations, fibrations, quasicategories, Kan complexes, and anodyne extensions.
- `SSet.Edge.InvStruct.opEquiv`, `SSet.Edge.isEquivalence_opEquiv_iff`, `SSet.Edge.isEquivalence_mk'_opObjEquiv_symm_iff`, `SSet.Subcomplex.op_core`: opposite duality for edge inverse structures, equivalences, and cores.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cisinski 2019](https://doi.org/10.1017/9781108588737), *Higher Categories and Homotopical Algebra*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Left Fibrations, Coslices of Quasicategories, and Joyal's Special Final Outer Horn Theorem

`PaperLib.CategoryTheory.InfinityCategory.OppositeDuality.Coslice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/OppositeDuality/Coslice.lean) · 23 public theorems · 3 definitions · 703 lines

Building on the horn-reversal and opposite-duality foundation in `PaperLib.CategoryTheory.InfinityCategory.OppositeDuality.Basic`, this module develops the dual theory of left fibrations, coslices of quasicategories, and special final outer horns:

1. **Left fibrations and coslices of quasicategories**: left fibrations from quasicategories reflect equivalences (`SSet.Edge.isEquivalence_map_iff_of_leftFibration`) and lift equivalences with prescribed target (`SSet.LeftFibration.hasLift_of_isEquivalence`). For a quasicategory `C` and diagram `p : K ⟶ C`, the coslice projection `SSet.coslice.π p` and restriction along any monomorphism `j : L ⟶ K` are left fibrations (`SSet.coslice.leftFibration_π`, `SSet.coslice.leftFibration_map`), and `SSet.coslice p` is a quasicategory (`SSet.coslice.quasicategory`).
2. **Joyal's theorem on special final outer horns**: in a quasicategory `C`, every final outer horn `Λ[n + 2, Fin.last (n + 2)] ⟶ C` whose final edge `(n + 1) → (n + 2)` is an equivalence admits a filler (`SSet.Quasicategory.hornFilling_last`), and an edge of `C` is an equivalence if and only if all such final outer horns with that final edge admit fillers (`SSet.Edge.isEquivalence_iff_hornFilling_last`). Nontrivial witnesses on `Δ[1]` and `coherentIso` demonstrate both non-vacuity and sharpness of the equivalence hypothesis as well as strict separation between left and right fibrations.

**Main declarations**

- `SSet.Edge.exists_compStruct_of_hasLiftingProperty_horn₂₀`, `SSet.Edge.exists_edge_of_hasLiftingProperty_horn₁₀`, `SSet.Edge.isEquivalence_map_iff_of_leftFibration`, `SSet.LeftFibration.hasLift_of_isEquivalence`: horn-lifting forms, reflection, and target-prescribed lifting of equivalences along left fibrations.
- `SSet.join.yonedaEquiv_stdSimplexIso_inv_map_hom`: explicit vertex formula for `join.map` conjugated by `SSet.join.stdSimplexIso`.
- `SSet.slice.mapIso`, `SSet.slice.hasLiftingProperty_map_horn_ι`, `SSet.coslice.opCosliceToSlice`, `SSet.coslice.isIso_opCosliceToSlice`, `SSet.coslice.opCosliceToSlice_map`, `SSet.coslice.hasLiftingProperty_horn_ι_π`, `SSet.coslice.leftFibration_π`, `SSet.coslice.quasicategory`, `SSet.coslice.leftFibration_map`, `SSet.coslice.hasLift_of_isEquivalence`: natural opposite-duality identification of coslices with opposite slices, slice functoriality on isomorphisms, and left-fibration/quasicategory structure of coslices.
- `SSet.Quasicategory.hornFilling_last`, `SSet.Edge.isEquivalence_iff_hornFilling_last`: Joyal's special final outer horn theorem and characterization of equivalences.
- `SSet.stdSimplex.nontrivial_obj_zero`, `SSet.coherentIso.nontrivial_obj_zero`, `SSet.stdSimplex.exists_horn₂₂_no_filler`, `SSet.coherentIso.hornFilling_last`, `SSet.coslice.not_rightFibration_π_const_one`, `SSet.slice.not_leftFibration_π_const_zero`: `[Nontrivial]` non-vacuity and separating witnesses on `Δ[1]` and `coherentIso`.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cisinski 2019](https://doi.org/10.1017/9781108588737), *Higher Categories and Homotopical Algebra*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Trivial-Fibration Slice Criterion and Equivalence Permanence of Limits

`PaperLib.CategoryTheory.InfinityCategory.TerminalPermanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/InfinityCategory/TerminalPermanence.lean) · 15 public theorems · 3 definitions · 723 lines

This module establishes the trivial-fibration slice and coslice characterizations of terminal vertices, initial vertices, limit cones, and colimit cocones in simplicial sets, proves that all four universal predicates are replete (invariant under equivalence) in any quasicategory, and shows that terminal and initial vertices of a quasicategory represent terminal and initial objects in its homotopy category.

**Main declarations**

- `SSet.isTerminalVertex_iff_rlp_π`, `SSet.isInitialVertex_iff_rlp_π`, `SSet.slice.isLimit_iff_rlp_π`, `SSet.coslice.isColimit_iff_rlp_π`: trivial-fibration slice and coslice characterizations of terminal/initial vertices and limit/colimit cones.
- `SSet.isReplete_isTerminalVertex`, `SSet.isTerminalVertex_iff_of_isEquivalence`, `SSet.isReplete_isInitialVertex`, `SSet.isInitialVertex_iff_of_isEquivalence`, `SSet.slice.isReplete_isLimit`, `SSet.slice.isLimit_iff_of_isEquivalence`, `SSet.coslice.isReplete_isColimit`, `SSet.coslice.isColimit_iff_of_isEquivalence`: repleteness and equivalence invariance of terminal/initial vertices and limit/colimit cones in a quasicategory.
- `SSet.IsTerminalVertex.isTerminalHomotopyCategory`, `SSet.IsTerminalVertex.nonempty_isTerminal_homotopyCategory`, `SSet.IsInitialVertex.isInitialHomotopyCategory`, `SSet.IsInitialVertex.nonempty_isInitial_homotopyCategory`: terminal and initial vertices of a quasicategory represent terminal and initial objects in its homotopy category.
- `SSet.stdSimplex.rlp_π_const_one_and_not_rlp_π_const_zero`: nontrivial positive and negative witnesses for the slice trivial-fibration criterion on `Δ[1]`.

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cisinski 2019](https://doi.org/10.1017/9781108588737), *Higher Categories and Homotopical Algebra*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


