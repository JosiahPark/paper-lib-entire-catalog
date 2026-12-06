# Galois

Area `PaperLib.CategoryTheory.Galois` of DeepMind's PaperLib: 10 modules, 423 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 69 | Foundational API for Galois Categories, Intrinsic Degree, and Split-Trivial Objects |
| `Correspondence` | 62 | The Categorical Galois Correspondence for Connected and Galois Objects |
| `ExactFunctor` | 40 | Exact Functors Between Galois Categories and Homomorphisms of Fundamental Groups |
| `FixingSubgroup` | 37 | Automorphism Fixing Subgroups and Subobject Group Filter Bases |
| `GaloisClosure` | 58 | Intermediate Subgroup Quotients and Galois Closures in Galois Categories |
| `GrothendieckFiberProfinite/GaloisFiberFunctor` | 95 | Grothendieck Galois Categories, Profinite Fundamental Groups, and Fiber Functor Equivalence |
| `Over` | 23 | Slice Pre-Galois and Galois Categories, Pointed Slice Fiber Functors, and Base Change |
| `PreTannakian/DeligneReconstruction` | 5 | Deligne's Exterior-Power Tannakian Reconstruction Theorem |
| `Restriction/Basic` | 14 | Universe-Decoupled Profinite Continuous Actions, Coset Objects, and Open Subgroup Lifting |
| `Restriction/Dictionary` | 20 | Categorical Dictionary for Restriction of Finite Continuous Actions |

### Foundational API for Galois Categories, Intrinsic Degree, and Split-Trivial Objects

`PaperLib.CategoryTheory.Galois.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/Basic.lean) · 69 public theorems · 8 definitions · 911 lines

This module develops foundational categorical, arithmetic, and group-theoretic infrastructure for Grothendieck pre-Galois and Galois categories (`CategoryTheory.PreGaloisCategory`, `CategoryTheory.GaloisCategory`), building directly on Mathlib's Galois-category library and `TauCeti.CategoryTheory.Galois.{Connected,FiberFunctorIso,Transport}`:

1. **Fiber reflection dictionary, balancedness, strict initiality, and `(G3)` factorizations**: epimorphism reflection, set-theoretic fiber criteria for `Mono`/`Epi`/`IsIso`, natural-iso transport `FiberFunctor.of_iso`, `Balanced C`, strict initiality, `StrongEpiCategory C`, and `HasStrongEpiMonoFactorisations C` (recovering Lenstra's full axiom `(G3)`).
2. **Topological fundamental group, open stabilizers, intrinsic degree, and split-triviality**: `toAutContinuousMulEquiv : G ≃ₜ* Aut F`, open point stabilizers `openStabilizer : OpenSubgroup G` with conjugation, fiber-independent `GaloisCategory.degree`, and `IsSplitTrivial`.
3. **Degree arithmetic, fiber equicardinality, divisibility, and stabilizer index**: `card_fiber_eq_degree`, terminal/initial characterizations, finite (co)product formulas, equicardinality of morphism fibers between connected objects, degree divisibility, degree-equality isomorphism criteria, and stabilizer index `index_openStabilizer_eq_degree`.
4. **Automorphism order, `IsGalois` transport, split-trivial characterization, and $S_3$ witnesses**: `card_aut_dvd_degree`, `isGalois_iff_card_aut_eq_degree`, isomorphism and equivalence transport (`Functor.isGalois_obj_iff`), trivial-action characterization of split-trivial objects, and `[Nontrivial]` witnesses in `Action FintypeCat (Equiv.Perm (Fin 3))`.

**Main declarations**

- `FiberFunctor.mono_iff_injective`, `FiberFunctor.epi_iff_surjective`, `FiberFunctor.isIso_iff_bijective`, `FiberFunctor.of_iso`
- `GaloisCategory.instBalanced`, `GaloisCategory.isIso_of_isInitial`, `GaloisCategory.strongEpi_of_epi`, `GaloisCategory.instHasStrongEpiMonoFactorisations`
- `PreGaloisCategory.toAutContinuousMulEquiv`, `PreGaloisCategory.openStabilizer`, `GaloisCategory.degree`, `PreGaloisCategory.IsSplitTrivial`
- `GaloisCategory.card_fiber_eq_degree`, `GaloisCategory.card_fiber_preimage_mul_degree`, `GaloisCategory.degree_dvd_of_hom`, `GaloisCategory.isIso_iff_degree_eq_of_isConnected`, `PreGaloisCategory.index_openStabilizer_eq_degree`
- `PreGaloisCategory.card_aut_dvd_degree`, `PreGaloisCategory.isGalois_iff_card_aut_eq_degree`, `Functor.isGalois_obj_iff`, `PreGaloisCategory.isSplitTrivial_iff_forall_smul_eq`, `PreGaloisCategory.isSplitTrivial_iff_isTerminal`, `GaloisCategory.stdPermThreeAction`, `GaloisCategory.card_aut_stdPermThreeAction`, `GaloisCategory.regPermThreeAction`, `GaloisCategory.trivTwoPermThreeAction`

**Literature-linked results**

- *theorem, exact match* — Proves that a fiber functor reflects and detects monomorphisms, epimorphisms, and isomorphisms via injectivity, surjectivity, and bijectivity, and establishes strict initiality and strong epimorphisms. (5 declarations; Grothendieck 1971)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Borceux & Janelidze 2001](https://doi.org/10.1017/cbo9780511619939), *Galois Theories*


### The Categorical Galois Correspondence for Connected and Galois Objects

`PaperLib.CategoryTheory.Galois.Correspondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/Correspondence.lean) · 62 public theorems · 20 definitions · 1,201 lines

This module establishes Grothendieck's categorical Galois correspondence for a Galois category `C` equipped with a fiber functor `F : C ⥤ FintypeCat.{w}` and an arbitrary fundamental group `G` of `F` (`IsFundamentalGroup F G`), building on `PaperLib.CategoryTheory.Galois.Basic`, `PaperLib.CategoryTheory.Galois.Restriction.Basic`, and `Mathlib.CategoryTheory.Skeletal`:

1. **Subgroup lattice transport, pointed connected objects, Galois objects, and Galois kernels**: canonical order isomorphisms `openSubgroupOrderIsoAut : OpenSubgroup G ≃o OpenSubgroup (Aut F)` and `openNormalSubgroupOrderIsoAut : OpenNormalSubgroup G ≃o OpenNormalSubgroup (Aut F)`, the category `PointedConnectedObject F`, the full subcategory `GaloisObject C`, and the open normal subgroup `galoisKernel F G A : OpenNormalSubgroup G`.
2. **Categorical Galois correspondence for pointed and unpointed connected objects**: the equivalence `functorToContActionOfIsFundamentalGroup F G : C ⥤ ContAction FintypeCat.{w} G`, thinness of `PointedConnectedObject F`, stabilizer-inclusion criteria for pointed morphisms and isomorphisms, open-subgroup realization `pointedConnectedObjectOfOpenSubgroup`, the canonical order isomorphism `pointedGaloisCorrespondence : ThinSkeleton (PointedConnectedObject F) ≃o OpenSubgroup G` (and dual `pointedGaloisCorrespondenceOp`), and conjugacy characterizations for unpointed connected objects.
3. **Normal Galois correspondence and automorphism group quotients**: normality characterization `isGalois_iff_normal_openStabilizer`, point-independence `openStabilizer_eq_galoisKernel`, kernel inclusion/equality criteria between Galois objects, the canonical order isomorphism `normalGaloisCorrespondence : ThinSkeleton (GaloisObject C) ≃o OpenNormalSubgroup G`, and the finite group isomorphism `quotientGaloisKernelMulEquivAutOp : G ⧸ (galoisKernel F G A).toSubgroup ≃* (Aut A)ᵐᵒᵖ` of order `GaloisCategory.degree A`.
4. **Domain-authentic `[Nontrivial]` $S_3$ witnesses**: non-normal point stabilizer on `stdPermThreeAction` at `(0 : Fin 3)` versus normal trivial Galois kernel on `regPermThreeAction` with quotient of order `6`.

**Main declarations**

- `PreGaloisCategory.openSubgroupOrderIsoAut`, `PreGaloisCategory.openNormalSubgroupOrderIsoAut`
- `PreGaloisCategory.PointedConnectedObject`, `PreGaloisCategory.PointedGaloisObject.toPointedConnectedObject`, `PreGaloisCategory.GaloisObject`, `PreGaloisCategory.galoisKernel`
- `PreGaloisCategory.functorToContActionOfIsFundamentalGroup`, `PreGaloisCategory.PointedConnectedObject.nonempty_hom_iff_openStabilizer_le`, `PreGaloisCategory.PointedConnectedObject.nonempty_iso_iff_openStabilizer_eq`, `PreGaloisCategory.pointedConnectedObjectOfOpenSubgroup`, `PreGaloisCategory.pointedGaloisCorrespondence`, `PreGaloisCategory.pointedGaloisCorrespondenceOp`, `PreGaloisCategory.nonempty_hom_iff_exists_openStabilizer_le_conj`, `PreGaloisCategory.nonempty_iso_iff_exists_openStabilizer_eq_conj`
- `ContAction.isGalois_of_normal_stabilizer`, `PreGaloisCategory.isGalois_iff_normal_openStabilizer`, `PreGaloisCategory.openStabilizer_eq_galoisKernel`, `PreGaloisCategory.nonempty_hom_iff_galoisKernel_le`, `PreGaloisCategory.nonempty_iso_iff_galoisKernel_eq`, `PreGaloisCategory.galoisObjectOfOpenNormalSubgroup`, `PreGaloisCategory.normalGaloisCorrespondence`, `PreGaloisCategory.quotientGaloisKernelMulEquivAutOp`, `PreGaloisCategory.card_quotientGaloisKernel_eq_degree`
- `GaloisCategory.not_normal_openStabilizer_stdPermThreeAction`, `GaloisCategory.galoisKernel_regPermThreeAction_toSubgroup_eq_bot`, `GaloisCategory.card_quotientGaloisKernel_regPermThreeAction`, `GaloisCategory.exists_nontrivial_galois_correspondence_witness`

**Literature-linked results**

- *theorem, exact match* — Characterizes morphisms via inclusion of open stabilizers, proves a connected object is Galois iff its open stabilizer is normal, and equates intrinsic degree with subgroup index. (5 declarations; Szamuely 2009)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*


### Exact Functors Between Galois Categories and Homomorphisms of Fundamental Groups

`PaperLib.CategoryTheory.Galois.ExactFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/ExactFunctor.lean) · 40 public theorems · 6 definitions · 1,168 lines

This module formalizes exact functors between Grothendieck pre-Galois and Galois categories together with the dictionary relating categorical properties of an exact functor `P : D ⥤ C` to topological and group-theoretic properties of the induced continuous fundamental group homomorphism `piOne P α : Aut F →ₜ* Aut G` along a path `α : P ⋙ F ≅ G`:

1. **Exact functors and induced fundamental group homomorphisms**: `PreGaloisCategory.IsExactFunctor`, preservation of finite limits and universe-polymorphic finite-group quotients, closure under identity, composition, equivalences, natural isomorphisms, and `ContAction.res`, together with `piOneWhisker` and `piOne`.
2. **Fiber-functor characterizations, conservativity, and Grothendieck intertwining**: reflection of initial objects, `FiberFunctor (P ⋙ F)` (proved via `(G3)` direct-summand complements and pullback diagonals), `tfae_isExactFunctor`, reflection of isomorphisms, monomorphisms, and epimorphisms, faithfulness, degree preservation `GaloisCategory.degree_obj`, functoriality (`piOne_id`, `piOne_comp`, `piOne_trans`), and `functorToContActionCompIso`.
3. **Dictionary between exact functors and profinite group homomorphisms**: characterizations of surjectivity (`PreservesIsConnected P`, `P.Full`), injectivity (`IsClosedEmbedding`, monomorphic embeddings, strong-epi subquotients of Galois objects, and finite-group quotients of Galois subobjects), bijectivity (`P.IsEquivalence` and `piOneContinuousMulEquiv`), and triviality (`IsSplitTrivial (P.obj Y)`).
4. **Exactness criterion for sequences of fundamental groups** and **`[Nontrivial]` witnesses**: `comp_piOne_eq_one_iff_forall_isSplitTrivial`, `range_piOne_eq_ker_piOne_iff` for composable exact functors `E ⥤ D ⥤ C`, and domain-authentic `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `PreGaloisCategory.IsExactFunctor`, `PreGaloisCategory.IsExactFunctor.of_iso`, `PreGaloisCategory.isExactFunctor_of_fiberFunctor_comp`, `ContAction.instIsExactFunctorRes`
- `PreGaloisCategory.piOneWhisker`, `PreGaloisCategory.piOne`, `PreGaloisCategory.piOne_id`, `PreGaloisCategory.piOne_comp`, `PreGaloisCategory.piOne_trans`
- `PreGaloisCategory.instFiberFunctorComp`, `PreGaloisCategory.tfae_isExactFunctor`, `GaloisCategory.degree_obj`, `PreGaloisCategory.functorToContActionCompIso`
- `PreGaloisCategory.tfae_surjective_piOne`, `PreGaloisCategory.tfae_injective_piOne`, `PreGaloisCategory.isEquivalence_iff_bijective_piOne`, `PreGaloisCategory.piOneContinuousMulEquiv`, `PreGaloisCategory.piOne_eq_one_iff_forall_isSplitTrivial`
- `PreGaloisCategory.comp_piOne_eq_one_iff_forall_isSplitTrivial`, `PreGaloisCategory.range_piOne_eq_ker_piOne_iff`, `PreGaloisCategory.exists_nontrivial_isExactFunctor_not_isEquivalence`, `PreGaloisCategory.exists_nontrivial_not_isExactFunctor`

**Literature-linked results**

- *theorem, exact match* — Proves functoriality of π₁, characterizes exactness by composition with fiber functors, characterizes triviality of π₁(G) via split-trivial images, and proves Grothendieck's categorical exactness criterion for im(π₁) = ker(π₁). (5 declarations; Grothendieck 1971)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*


### Automorphism Fixing Subgroups and Subobject Group Filter Bases

`PaperLib.CategoryTheory.Galois.FixingSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/FixingSubgroup.lean) · 37 public theorems · 15 definitions · 596 lines

This module defines subgroups of categorical automorphisms fixing a morphism or subobject under postcomposition, proves their contravariant monotonicity under subobject factorization, and constructs topological group filter bases and group topologies on `Aut L` from upward-directed, `Aut L`-invariant families of monomorphisms over `L`, illustrated on `Type` by finite-domain monomorphisms into an arbitrary type `L` (Hausdorff topological group) and subsingleton-domain monomorphisms into `Fin 3` (downward-directed under pullback intersection, failing the filter-basis intersection axiom).

**Main definitions**

- `PaperLib.CategoryTheory.Aut.hom`, `PaperLib.CategoryTheory.Aut.inv`, `PaperLib.CategoryTheory.Aut.fixingSubgroup`: forward/inverse endomorphisms of an automorphism and the subgroup of automorphisms fixing a morphism under postcomposition.
- `PaperLib.CategoryTheory.MonoOver.instPreorder`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroup`: factorization preorder on `MonoOver L` and subobject fixing subgroups.
- `PaperLib.CategoryTheory.MonoOver.fixingSubgroupFilterBasis`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroupGroupFilterBasis`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroupTopology`: filter basis, group filter basis, and automorphism group topology induced by an upward-directed `Aut L`-invariant family of monomorphisms.
- `PaperLib.CategoryTheory.MonoOver.unitMonoOver`, `PaperLib.CategoryTheory.MonoOver.finiteDomainMonoOver`, `PaperLib.CategoryTheory.MonoOver.finiteDomainGroupFilterBasis`, `PaperLib.CategoryTheory.MonoOver.finiteDomainTopology`, `PaperLib.CategoryTheory.MonoOver.natFiniteGroupFilterBasis`, `PaperLib.CategoryTheory.MonoOver.natFiniteTopology`, `PaperLib.CategoryTheory.MonoOver.subsingletonMonoOverFinThree`: concrete families and topologies in `Type` illustrating Hausdorffness and the necessity of upward-directedness.

**Main results**

- `PaperLib.CategoryTheory.Aut.mem_fixingSubgroup_iff`, `PaperLib.CategoryTheory.Aut.fixingSubgroup_le_of_factors`, `PaperLib.CategoryTheory.Aut.conj_mem_fixingSubgroup_iff`, `PaperLib.CategoryTheory.Aut.fixingSubgroup_id`, `PaperLib.CategoryTheory.Aut.fixingSubgroup_comp_isIso`, `PaperLib.CategoryTheory.Aut.fixingSubgroup_of_iso`
- `PaperLib.CategoryTheory.MonoOver.le_def`, `PaperLib.CategoryTheory.MonoOver.le_iff`, `PaperLib.CategoryTheory.MonoOver.mem_fixingSubgroup_iff`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroup_antitone`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroup_eq_of_iso`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroup_mk`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroup_mk_id`, `PaperLib.CategoryTheory.MonoOver.mem_fixingSubgroup_map_iff`, `PaperLib.CategoryTheory.MonoOver.conj_mem_fixingSubgroup_iff`
- `PaperLib.CategoryTheory.MonoOver.mem_fixingSubgroupFilterBasis_iff`, `PaperLib.CategoryTheory.MonoOver.mem_fixingSubgroupGroupFilterBasis_iff`, `PaperLib.CategoryTheory.MonoOver.isTopologicalGroup_fixingSubgroupTopology`, `PaperLib.CategoryTheory.MonoOver.fixingSubgroup_mem_nhds_one`, `PaperLib.CategoryTheory.MonoOver.isOpen_fixingSubgroup`, `PaperLib.CategoryTheory.MonoOver.isClosed_fixingSubgroup`, `PaperLib.CategoryTheory.MonoOver.t2Space_fixingSubgroupTopology_iff`
- `PaperLib.CategoryTheory.MonoOver.isTopologicalGroup_finiteDomainTopology`, `PaperLib.CategoryTheory.MonoOver.t2Space_finiteDomainTopology`, `PaperLib.CategoryTheory.MonoOver.isTopologicalGroup_natFiniteTopology`, `PaperLib.CategoryTheory.MonoOver.t2Space_natFiniteTopology`, `PaperLib.CategoryTheory.MonoOver.exists_nontrivial_mem_pointFixingSubgroup_nat`, `PaperLib.CategoryTheory.MonoOver.subsingletonMonoOverFinThree_downward_directed`, `PaperLib.CategoryTheory.MonoOver.not_exists_filterBasis_subsingletonMonoOverFinThree`, `PaperLib.CategoryTheory.MonoOver.not_upward_directed_subsingletonMonoOverFinThree`

**Sources**: [Cameron 1990](https://doi.org/10.1017/cbo9780511549809), *Oligomorphic Permutation Groups*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; Hodges 1997, *A Shorter Model Theory*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Intermediate Subgroup Quotients and Galois Closures in Galois Categories

`PaperLib.CategoryTheory.Galois.GaloisClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/GaloisClosure.lean) · 58 public theorems · 16 definitions · 940 lines

This module develops the finite Galois theory of intermediate connected quotients of a Galois object and the existence, uniqueness, normal-core characterization, and factorial degree bound for Galois closures of connected objects in a Grothendieck Galois category (`CategoryTheory.GaloisCategory`), building on `PaperLib.CategoryTheory.Galois.{Basic,Correspondence}`:

1. **Relative automorphism groups, categorical subgroup quotients, and Galois closures**: `relAut f ≤ Aut A`, finiteness of hom-sets and automorphism groups in any Galois category, categorical quotients `galoisQuotient A H` with projection `galoisQuotientProj A H`, universal descent `galoisQuotientDesc`, and the domination predicate `IsGaloisClosure p`.
2. **Finite Galois theory of intermediate covers**: free and transitive fiber action (`relAutFiberEquiv`), degree/index formulas `card_relAut_mul_degree` and `index_relAut_eq_degree`, canonical quotient isomorphism `galoisQuotientRelAutIso : galoisQuotient A (relAut f) ≅ B`, normality criterion `isGalois_iff_relAut_normal`, quotient group isomorphism `quotientRelAutMulEquivAut`, and subgroup recovery `degree_galoisQuotient`, `relAut_galoisQuotientProj`, and `isGalois_galoisQuotient_iff_normal`.
3. **Galois closures via open normal cores and Poincaré's factorial bound**: `openNormalCore U : OpenNormalSubgroup G`, normal-core characterizations `isGaloisClosure_iff_galoisKernel_eq_normalCore` and `isGaloisClosure_iff_openStabilizer_eq_normalCore`, canonical `galoisClosure X` and `galoisClosureProj X`, unpointed and pointed uniqueness (`exists_iso_over`, `existsUnique_iso_over`), and degree bounds `degree_dvd` and `degree_dvd_factorial`.
4. **Domain-authentic `[Nontrivial]` $S_3$ witnesses**: `regToStdPermThreeHom : regPermThreeAction ⟶ stdPermThreeAction` (`σ ↦ σ 0`) attaining the sharp bound `6 = 3!`, alongside non-Galois and non-minimal negative witnesses.

**Main declarations**

- `PreGaloisCategory.relAut`, `PreGaloisCategory.galoisQuotient`, `PreGaloisCategory.galoisQuotientProj`, `PreGaloisCategory.galoisQuotientDesc`, `PreGaloisCategory.IsGaloisClosure`
- `PreGaloisCategory.relAutFiberEquiv`, `PreGaloisCategory.card_relAut_mul_degree`, `PreGaloisCategory.index_relAut_eq_degree`, `PreGaloisCategory.galoisQuotientRelAutHom`, `PreGaloisCategory.galoisQuotientRelAutIso`, `PreGaloisCategory.isGalois_iff_relAut_normal`, `PreGaloisCategory.ker_autMapHom_eq_relAut`, `PreGaloisCategory.quotientRelAutMulEquivAut`
- `PreGaloisCategory.instIsConnectedGaloisQuotient`, `PreGaloisCategory.degree_galoisQuotient`, `PreGaloisCategory.relAut_galoisQuotientProj`, `PreGaloisCategory.isGalois_galoisQuotient_iff_normal`
- `PreGaloisCategory.openNormalCore`, `PreGaloisCategory.isGaloisClosure_iff_galoisKernel_eq_normalCore`, `PreGaloisCategory.isGaloisClosure_iff_openStabilizer_eq_normalCore`, `PreGaloisCategory.galoisClosure`, `PreGaloisCategory.galoisClosureProj`, `PreGaloisCategory.isGaloisClosure_galoisClosureProj`, `PreGaloisCategory.exists_isGaloisClosure`, `PreGaloisCategory.IsGaloisClosure.exists_iso_over`, `PreGaloisCategory.IsGaloisClosure.existsUnique_iso_over`, `PreGaloisCategory.IsGaloisClosure.degree_dvd`, `PreGaloisCategory.IsGaloisClosure.degree_dvd_factorial`
- `GaloisCategory.regToStdPermThreeHom`, `GaloisCategory.isGaloisClosure_regToStdPermThreeHom`, `GaloisCategory.not_isGaloisClosure_id_stdPermThreeAction`

**Literature-linked results**

- *theorem, exact match* — Proves degree = index for intermediate quotients, normality characterization of Galois quotients, identification of Galois closures via normal cores, existence and pointed uniqueness, and the divisibility deg(A) ∣ (deg B)!. (6 declarations; Szamuely 2009)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*


### Grothendieck Galois Categories, Profinite Fundamental Groups, and Fiber Functor Equivalence

`PaperLib.CategoryTheory.Galois.GrothendieckFiberProfinite.GaloisFiberFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/GrothendieckFiberProfinite/GaloisFiberFunctor.lean) · 95 public theorems · 10 definitions · 1,274 lines

This module develops the unified Grothendieck–SGA 1 Exposé V framework for finite Galois categories, fiber functors, profinite automorphism groups realized as cofiltered inverse limits of finite discrete Galois automorphism groups, categorical equivalence with finite continuous `G`-sets, and basepoint-change uniqueness up to inner conjugation, building on canonical `Mathlib`, `TauCeti`, and `PaperLib` Galois-category carriers:

1. **Finite Galois fiber systems (`FiniteGaloisFiberSystem`)**: packages Grothendieck's categorical axioms `(G1)–(G6)` (finite limits, finite coproducts, finite-group quotients, monomorphism direct-summand splitting, and an exact conservative fiber functor `F : C ⥤ FintypeCat.{w}`), establishes equivalence with `PreGaloisCategory C` + `PreGaloisCategory.FiberFunctor F` (and `GaloisCategory C`), and derives strict initiality, balancedness, strong-epi/mono factorizations, and fiberwise reflection of monomorphisms, epimorphisms, and isomorphisms.
2. **Connected-component decompositions and degree arithmetic**: finite coproduct decomposition of every object into connected components with degree additivity, uniqueness of connected subobjects over a given fiber point, uniqueness of finite connected-component decompositions up to index permutation and componentwise isomorphism, and finite (co)product degree formulas.
3. **Galois coverings, Galois closures, and simply transitive actions**: existence of Galois covers and unique Galois closures for connected objects, simply transitive `Aut A`-action on `F.obj A`, and the cardinality criterion `IsGalois A ↔ Nat.card (Aut A) = Nat.card (F.obj A)`.
4. **Profinite cofiltered inverse limit identification (`profiniteAutEquivAutGaloisOp`, `profiniteAut_from_galoisObjects_cofiltered`)**: proves `IsCofiltered (PointedGaloisObject F)` (via `IsGalois (⊤_ C)`), endows `AutGalois F` with its natural subspace/product topology from finite discrete `Aut A.obj` with continuous surjective projections `AutGalois.π F A`, establishes `CompactSpace`, `T2Space`, `TotallyDisconnectedSpace`, and `IsTopologicalGroup` for both `Aut F` and `AutGalois F`, and constructs the continuous group isomorphism `Aut F ≃ₜ* (AutGalois F)ᵐᵒᵖ`.
5. **Equivalence with finite continuous `G`-sets (`finiteContinuousGSetsEquiv`, `finiteContinuousGSets_categoricalEquiv`)**: constructs `C ≌ ContAction FintypeCat.{w} (Aut F)`, transports it to any profinite fundamental group `G` (`IsFundamentalGroup F G`), and pairs it with the open-subgroup and open-normal-subgroup Galois correspondences.
6. **Basepoint-change isomorphism up to inner conjugation**: proves `Nonempty (F₁ ≅ F₂)` for any two fiber functors, constructs the continuous group isomorphism `basepointChangeAutEquiv : Aut F₁ ≃ₜ* Aut F₂` for each `e : F₁ ≅ F₂`, and proves that any two isomorphisms `e₁, e₂ : F₁ ≅ F₂` induce maps differing by an inner automorphism (both in `Aut F₂` and in `Aut F₁`).
7. **Non-vacuity and sharpness witnesses**: explicit `Action FintypeCat.{0} (Equiv.Perm (Fin 3))` witnesses (`stdPermThreeAction`, `regPermThreeAction`, `trivTwoPermThreeAction ≅ ⊤ ⨿ ⊤`) together with negative sharpness witnesses for both a non-conservative functor and a non-Galois category (`Discrete (Fin 2)`).

**Main declarations**

- `CategoryTheory.GaloisFractionJoyal.FiniteGaloisFiberSystem`
- `CategoryTheory.GaloisFractionJoyal.connected_components_decomp`
- `CategoryTheory.GaloisFractionJoyal.connected_components_decomp_unique`
- `CategoryTheory.GaloisFractionJoyal.profiniteAutEquivAutGaloisOp`
- `CategoryTheory.GaloisFractionJoyal.profiniteAut_from_galoisObjects_cofiltered`
- `CategoryTheory.GaloisFractionJoyal.finiteContinuousGSetsEquiv`
- `CategoryTheory.GaloisFractionJoyal.finiteContinuousGSets_categoricalEquiv`
- `CategoryTheory.GaloisFractionJoyal.nonempty_fiberFunctor_iso`
- `CategoryTheory.GaloisFractionJoyal.isIso_natTrans_of_fiberFunctor`
- `CategoryTheory.GaloisFractionJoyal.basepointChangeAutEquiv`
- `CategoryTheory.GaloisFractionJoyal.basepointChangeAutEquiv_unique_up_to_inner_aut`

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness of connected-component decompositions, simple transitivity of Aut(A) on fibers of Galois objects, profiniteness of Aut(F), existence of the equivalence C ≌ ContAction FintypeCat (Aut F), isomorphism of any two fiber functors, and uniqueness of basepoint-change isomorphisms up to inner automorphism. (8 declarations; Grothendieck 1971)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Borceux & Janelidze 2001](https://doi.org/10.1017/cbo9780511619939), *Galois Theories*


### Slice Pre-Galois and Galois Categories, Pointed Slice Fiber Functors, and Base Change

`PaperLib.CategoryTheory.Galois.Over` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/Over.lean) · 23 public theorems · 8 definitions · 1,040 lines

This module develops localization and slice Grothendieck Galois categories `CategoryTheory.Over X` for a pre-Galois or Galois category `C`, all proved under standard Lean axioms inside `PaperLib.CategoryTheory.Galois.Over`:

1. **Pointed slice fiber functors and base-change natural isomorphisms**: `PaperLib.CategoryTheory.Galois.Over.sliceFiberFunctor`, sending `Y : CategoryTheory.Over X` to the finite preimage `{y : F.obj Y.left // F.map Y.hom y = x}`, together with `PaperLib.CategoryTheory.Galois.Over.sliceFiberFunctorStarIso` (`Over.star X ⋙ sliceFiberFunctor F X x ≅ F` when `F` preserves binary products) and `PaperLib.CategoryTheory.Galois.Over.sliceFiberFunctorPullbackIso` (`Over.pullback f ⋙ sliceFiberFunctor F X x ≅ sliceFiberFunctor F Y (F.map f x)` when `F` preserves pullbacks).
2. **Slice pre-Galois structure and connectedness criterion for slice Galois categories**: the scoped `PreGaloisCategory (CategoryTheory.Over X)` structure, unconditional preservation of terminal objects, pullbacks, finite coproducts, epimorphisms, and finite-group quotients by `sliceFiberFunctor F X x`, isomorphism reflection and fiber-functor structure when `X` is connected, `PaperLib.CategoryTheory.Galois.Over.isConnected_iff_isConnected_left`, and `PaperLib.CategoryTheory.Galois.Over.galoisCategory_iff_isConnected`.
3. **Slice fundamental groups, categorical equivalence, and exactness of base change**: `IsFundamentalGroup` on `openStabilizer F G X x`, `PaperLib.CategoryTheory.Galois.Over.openStabilizerContinuousMulEquivAutSlice`, `PaperLib.CategoryTheory.Galois.Over.equivContActionOpenStabilizer`, exactness of `Over.star X` and `Over.pullback f`, and identification of `piOne (Over.star X) (sliceFiberFunctorStarIso F X x)` with the open stabilizer inclusion.
4. **Finite $S_3$ slice witnesses**: `PaperLib.CategoryTheory.Galois.Over.galoisCategory_over_stdPermThreeAction` with `[Nontrivial]` slice fundamental group of order `2`, and `PaperLib.CategoryTheory.Galois.Over.not_galoisCategory_over_trivTwoPermThreeAction`.

**Main definitions**

- `PaperLib.CategoryTheory.Galois.Over.sliceFiberFunctor`, `PaperLib.CategoryTheory.Galois.Over.sliceFiberStarEquiv`, `PaperLib.CategoryTheory.Galois.Over.sliceFiberFunctorStarIso`, `PaperLib.CategoryTheory.Galois.Over.sliceFiberPullbackEquiv`, `PaperLib.CategoryTheory.Galois.Over.sliceFiberFunctorPullbackIso`: pointed slice fiber functor and base-change natural isomorphisms along `Over.star` and `Over.pullback`.
- `PaperLib.CategoryTheory.Galois.Over.openStabilizerContinuousMulEquivAutSlice`, `PaperLib.CategoryTheory.Galois.Over.equivContActionOpenStabilizer`: topological group isomorphism `openStabilizer F G X x ≃ₜ* Aut (sliceFiberFunctor F X x)` and slice Galois equivalence `Over X ≌ ContAction FintypeCat.{w} (openStabilizer F G X x)`.

**Main results**

- `PaperLib.CategoryTheory.Galois.Over.instPreGaloisCategory`, `PaperLib.CategoryTheory.Galois.Over.instFiberFunctorSliceFiberFunctor`, `PaperLib.CategoryTheory.Galois.Over.instGaloisCategory`, `PaperLib.CategoryTheory.Galois.Over.isConnected_iff_isConnected_left`, `PaperLib.CategoryTheory.Galois.Over.galoisCategory_iff_isConnected`: slice pre-Galois axioms, slice fiber functor preservation and reflection, and connectedness characterization.
- `PaperLib.CategoryTheory.Galois.Over.instIsFundamentalGroupSliceFiberFunctor`, `PaperLib.CategoryTheory.Galois.Over.instIsExactFunctorStar`, `PaperLib.CategoryTheory.Galois.Over.instIsExactFunctorPullback`, `PaperLib.CategoryTheory.Galois.Over.piOne_overStar_toAut_eq_val`, `PaperLib.CategoryTheory.Galois.Over.range_piOne_overStar_eq_openStabilizer`, and `piOne_overStar_comp_openStabilizerContinuousMulEquivAutSlice` (in `PaperLib.CategoryTheory.Galois.Over`): open stabilizer as slice fundamental group, exactness of base change, and fundamental group image.
- `PaperLib.CategoryTheory.Galois.Over.galoisCategory_over_stdPermThreeAction`, `PaperLib.CategoryTheory.Galois.Over.card_aut_sliceFiberFunctor_stdPermThreeAction`, `PaperLib.CategoryTheory.Galois.Over.instNontrivialAutSliceFiberFunctorStdPermThreeAction`, `PaperLib.CategoryTheory.Galois.Over.not_galoisCategory_over_trivTwoPermThreeAction`: positive and negative $S_3$ slice witnesses.

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Deligne's Exterior-Power Tannakian Reconstruction Theorem

`PaperLib.CategoryTheory.Galois.PreTannakian.DeligneReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/PreTannakian/DeligneReconstruction.lean) · 5 public theorems · 0 definitions · 262 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module provides Deligne's exterior-power Tannakian reconstruction theorem for pre-Tannakian categories over an algebraically closed field of characteristic zero, together with unconditional base cases, sharpness counterexamples, and corollaries for categorical dimensions and symmetric-group tensor functors.

**Megatheorems (literature results taken as axioms)**

- `deligne_exteriorPower_tannakian_reconstruction` — Deligne's Exterior-Power Tannakian Reconstruction Theorem [Deligne 2002; Deligne 2007; Etingof, Gelaki, Nikshych & Ostrik 2015]

**Main declarations**

- `PaperLib.CategoryTheory.FGModuleCat.exists_comodule_realization`: realization in `FGModuleCat k` under standard Lean axioms.
- `PaperLib.CategoryTheory.FDRep.exists_comodule_realization`: realization in `FDRep k G` for any finite group `G` under standard Lean axioms.
- `PaperLib.CategoryTheory.SuperVecCat.not_exists_comodule_realization_oddLine_exact`: sharpness under standard Lean axioms refuting comodule realization for `oddLine k` in `SuperVecCat k`.
- `PaperLib.CategoryTheory.deligne_exteriorPower_tannakian_reconstruction`: Deligne's exterior-power Tannakian reconstruction theorem (`megatheorem`).
- `PaperLib.CategoryTheory.IsPreTannakian.exists_nat_scalarDim_eq_of_isZero_exteriorPowerObj`: `@[megatheorem_corollary]` proving `scalarDim k C X = d` for a unique `d < N`.
- `PaperLib.CategoryTheory.CommFrobeniusAlg.exists_fdRep_permFunctor_of_isZero_exteriorPowerObj`: `@[megatheorem_corollary]` lifting any commutative special Frobenius algebra with vanishing exterior power to a `k`-linear braided strong monoidal functor `FDRep k (Equiv.Perm (Fin n)) ⥤ C`.

**Literature-linked results**

- *theorem, exact match* — Deligne's exterior-power Tannakian reconstruction megatheorem: in a pre-Tannakian category over an algebraically closed field k of characteristic 0, any object X with Λ^N X = 0 for some N is realized inside FGComoduleCat k H for a finitely generated commutative Hopf algebra H. (1 declaration; Deligne 2002; Deligne 2007; Etingof, Gelaki, Nikshych & Ostrik 2015)
- *theorem, close match* — Non-negative integer categorical dimension and symmetric-group tensor functor corollaries of Deligne's theorem, unconditional finite-group/vector-space comodule realizations, and SuperVec_k odd-line sharpness. (5 declarations; Deligne 2007; Deligne 2002; Waterhouse 1979)

**Sources**: [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248), *Catégories tensorielles*; [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3), *Catégories tannakiennes*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Saavedra Rivano 1972](https://doi.org/10.1007/bfb0059108), *Catégories Tannakiennes*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Universe-Decoupled Profinite Continuous Actions, Coset Objects, and Open Subgroup Lifting

`PaperLib.CategoryTheory.Galois.Restriction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/Restriction/Basic.lean) · 14 public theorems · 6 definitions · 460 lines

This module establishes the foundational layer for restricting finite continuous actions along continuous homomorphisms between compact and profinite topological groups:

1. **Open subgroup pullback lifting (`ProfiniteGrp.*`)**: closed-embedding characterization of injectivity and pullback lifting of open and open normal subgroups along continuous homomorphisms from compact groups into profinite groups.
2. **Universe-decoupled fiber functor and connectedness (`ContAction.*`)**: the `FiberFunctor` instance on `forget₂ (ContAction FintypeCat.{u} G) FintypeCat.{u}` for decoupled universes `{G : Type u₁}` and `FintypeCat.{u}` (definitionally equal to the `TauCeti` instance at `u₁ = u`), together with the pretransitivity criterion for connectedness.
3. **Universe-polymorphic coset objects and fundamental group identification**: finite coset objects `ContAction.quotient.{u} U`, connectedness, Galois normality for open normal subgroups, orbit-stabilizer isomorphisms `ContAction.isoQuotientStabilizer`, and the universe-decoupled `IsFundamentalGroup` instance `ContAction.instIsFundamentalGroupForget₂`.

**Main declarations**

- `ProfiniteGrp.isClosedEmbedding_iff_injective`, `ProfiniteGrp.exists_openSubgroup_comap_eq_of_injective`, `ProfiniteGrp.exists_openNormalSubgroup_comap_le_of_injective`, `ProfiniteGrp.injective_iff_forall_exists_openSubgroup_comap_eq`, `ProfiniteGrp.exists_openSubgroup_comap_eq_iff_ker_le`, `ProfiniteGrp.forall_exists_openSubgroup_comap_eq_iff_ker_le_iInf`
- `ContAction.instFiberFunctorForget₂FintypeCat`, `ContAction.instMulActionForget₂Obj`, `ContAction.isConnected_obj_of_isConnected`, `ContAction.isPretransitive_of_isConnected_univ`, `ContAction.isConnected_iff_isPretransitive`
- `ContAction.quotient`, `ContAction.quotientEquiv`, `ContAction.card_quotient`, `ContAction.quotientEquiv_smul`, `ContAction.quotientEquiv_symm_smul`, `ContAction.isConnected_quotient`, `ContAction.isGalois_quotient_of_normal`, `ContAction.isoQuotientStabilizer`, `ContAction.isoQuotientStabilizer_hom_equiv_apply`
- `ContAction.eq_one_of_forall_smul_eq_univ`, `ContAction.instIsFundamentalGroupForget₂`

**Literature-linked results**

- *theorem, exact match* — Characterizes injectivity of continuous homomorphisms between compact and profinite groups via closed embeddings and pullback lifting of open subgroups, equates connectedness with pretransitivity, and proves connectedness/Galois normality of coset objects. (6 declarations; Szamuely 2009)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*


### Categorical Dictionary for Restriction of Finite Continuous Actions

`PaperLib.CategoryTheory.Galois.Restriction.Dictionary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Galois/Restriction/Dictionary.lean) · 20 public theorems · 2 definitions · 775 lines

This module establishes the Galois-category dictionary for the restriction functor `ContAction.res FintypeCat.{u} φ` along a continuous group homomorphism `φ : G →ₜ* H` between compact and profinite topological groups, building on `PaperLib.CategoryTheory.Galois.Restriction.Basic`:

1. **Monoid and topological-group restriction properties**: faithfulness (`instFaithfulRes`), isomorphism reflection (`instReflectsIsomorphismsRes`), and surjectivity/fullness implications for `PreservesIsConnected`.
2. **Surjectivity, injectivity, and equivalence dictionaries**: `tfae_surjective_res`, `forall_mono_res_iff_ker_le_iInf`, `tfae_injective_res`, and `isEquivalence_res_iff_bijective`.
3. **Triviality and exact-sequence criteria, with non-vacuity examples**: `eq_one_iff_forall_res_smul_eq`, `eq_one_iff_forall_isConnected_res_smul_eq`, `range_eq_ker_iff_forall_isConnected_mono_res`, and finite discrete 2-group examples.

**Main declarations**

- `ContAction.instFaithfulRes`, `ContAction.instReflectsIsomorphismsRes`, `ContAction.full_res_of_surjective`, `ContAction.preservesIsConnected_res_of_surjective`, `ContAction.preservesIsConnected_res_of_full`
- `ContAction.surjective_iff_preservesIsConnected_res`, `ContAction.surjective_iff_full_res`, `ContAction.full_res_iff_preservesIsConnected_res`, `ContAction.tfae_surjective_res`
- `ContAction.exists_mono_res_of_injective`, `ContAction.exists_galois_subquotient_res_of_injective`, `ContAction.forall_mono_res_iff_ker_le_iInf`, `ContAction.injective_iff_forall_mono_res`, `ContAction.injective_iff_forall_galois_subquotient_res`, `ContAction.tfae_injective_res`, `ContAction.isEquivalence_res_iff_bijective`
- `ContAction.eq_one_iff_forall_res_smul_eq`, `ContAction.eq_one_iff_forall_isConnected_res_smul_eq`, `ContAction.range_eq_ker_iff_forall_isConnected_mono_res`
- `ContAction.exists_nontrivial_injective_not_surjective_res`, `ContAction.exists_nontrivial_surjective_not_injective_res`, `ContAction.exists_nontrivial_exact_res`

**Literature-linked results**

- *theorem, exact match* — Proves the complete dictionary characterizing surjectivity (fullness / preservation of connectedness), injectivity (subobjects / Galois subquotients), bijectivity (equivalence), triviality, and exactness (im = ker) of continuous homomorphisms between profinite groups via ContAction.res. (9 declarations; Grothendieck 1971)

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*


